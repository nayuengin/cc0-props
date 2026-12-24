#!/usr/bin/env python3
"""Atomic cross-process fail-closed PC-wide Blender/Angelo launcher guard (max 2 total PC-wide including children).

Holds an exclusive cross-process file lock BEFORE spawning blender.exe so concurrent drychecks
and builds can never race past the PC-wide check simultaneously (zero TOCTOU), and refuses to
launch if live process count cannot be verified.

Usage:
  python pipeline/run_blender_guarded.py --slots 1 -- --python pipeline/drycheck_prop.py -- --script ...
  python pipeline/run_blender_guarded.py --slots 2 -- --python pipeline/build_prop.py -- --script ... --round 2
"""
from __future__ import annotations

import argparse
import msvcrt
import subprocess
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from pipeline.gpu_lock import LOCK_DIR, ProcessCountError, wait_for_pc_blender_slots

BLENDER_EXE = r"C:\Program Files\Blender Foundation\Blender 4.5\blender.exe"


def main() -> int:
    if "--" in sys.argv:
        idx = sys.argv.index("--")
        own_argv = sys.argv[1:idx]
        blender_args = sys.argv[idx + 1 :]
    else:
        own_argv = sys.argv[1:]
        blender_args = []

    ap = argparse.ArgumentParser()
    ap.add_argument("--slots", type=int, default=1, help="Blender slots needed (1 for drycheck, 2 for build_prop+reimport)")
    ap.add_argument("--max-pc-total", type=int, default=2, help="PC-wide cap on blender.exe + angelo.exe")
    ap.add_argument("--timeout", type=int, default=2400)
    ap.add_argument("--max-probe-failures", type=int, default=20)
    args = ap.parse_args(own_argv)

    LOCK_DIR.mkdir(parents=True, exist_ok=True)
    lock_path = LOCK_DIR / "workspace_blender_serial.lock"
    fh = open(lock_path, "a+b")
    locked = False
    try:
        # 1. Serialize all workspace Blender invocations (zero TOCTOU between drycheck & build)
        while not locked:
            try:
                fh.seek(0)
                msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
                locked = True
            except OSError:
                time.sleep(1.0)

        # 2. Fail-closed PC-wide blender.exe + angelo.exe verification immediately before launch
        try:
            wait_for_pc_blender_slots(
                slots_needed=args.slots,
                max_pc_total=args.max_pc_total,
                exclude_self=False,
                poll_sec=3.0,
                max_consecutive_failures=args.max_probe_failures,
            )
        except ProcessCountError as exc:
            print(f"[run_blender_guarded] REFUSED LAUNCH: {exc}", file=sys.stderr, flush=True)
            return 2

        cmd = [BLENDER_EXE, "--background", "--factory-startup", "--python-exit-code", "1", *blender_args]
        proc = subprocess.Popen(cmd)
        try:
            return proc.wait(timeout=args.timeout)
        except subprocess.TimeoutExpired:
            subprocess.run(["taskkill", "/T", "/F", "/PID", str(proc.pid)], capture_output=True)
            proc.wait()
            return 124
    finally:
        if locked:
            try:
                fh.seek(0)
                msvcrt.locking(fh.fileno(), msvcrt.LK_UNLCK, 1)
            except OSError:
                pass
        fh.close()


if __name__ == "__main__":
    raise SystemExit(main())
