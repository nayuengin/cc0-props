#!/usr/bin/env python3
"""Atomic cross-process fail-closed PC-wide Blender/Angelo launcher guard (max 2 total PC-wide including children).

Holds an exclusive cross-process file lock BEFORE spawning blender.exe so concurrent drychecks
and builds can never race past the PC-wide check simultaneously (zero TOCTOU), refuses to
launch if live process count cannot be verified, and strictly separates slot-wait timeout
(--wait-timeout) from post-launch execution timeout (--exec-timeout).

Exit codes:
  0   : child process succeeded
  2   : ProcessCountError (fail-closed refusal — count could not be verified)
  124 : post-launch execution timeout (child tree killed)
  125 : slot-wait timeout (slots did not become available; child never launched)
  other : child process exit code

Usage:
  python pipeline/run_blender_guarded.py --slots 1 -- --python pipeline/drycheck_prop.py -- --script ...
  python pipeline/run_blender_guarded.py --slots 2 --wait-timeout 3600 --exec-timeout 1800 -- --python pipeline/build_prop.py -- --script ... --round 2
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

from pipeline.gpu_lock import (
    LOCK_DIR,
    ProcessCountError,
    SlotWaitTimeoutError,
    wait_for_pc_blender_slots,
)

BLENDER_EXE = r"C:\Program Files\Blender Foundation\Blender 4.5\blender.exe"


def run_guarded(
    cmd: list[str],
    *,
    slots: int = 1,
    max_pc_total: int = 2,
    wait_timeout: float = 3600.0,
    exec_timeout: float = 1800.0,
    max_probe_failures: int = 20,
    yield_sec: float = 0.0,
    poll_sec: float = 3.0,
    lock_dir: Path | None = None,
    count_fn=None,
) -> int:
    """Acquire workspace serial lock + PC-wide slots (bounded by wait_timeout), then run cmd (bounded independently by exec_timeout)."""
    ldir = lock_dir if lock_dir is not None else LOCK_DIR
    ldir.mkdir(parents=True, exist_ok=True)

    # Cooperative pre-launch yield for 2-slot builds so waiting peer jobs on the host can enter cleanly
    if slots >= 2 and yield_sec > 0:
        print(
            f"[run_blender_guarded] Cooperative yield {yield_sec:.0f}s before 2-slot launch so peer jobs can enter...",
            file=sys.stderr,
            flush=True,
        )
        time.sleep(yield_sec)

    wait_start = time.monotonic()
    lock_path = ldir / "workspace_blender_serial.lock"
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
                elapsed = time.monotonic() - wait_start
                if wait_timeout > 0 and elapsed >= wait_timeout:
                    print(
                        f"[run_blender_guarded] WAIT TIMEOUT after {elapsed:.1f}s waiting for workspace serial lock.",
                        file=sys.stderr,
                        flush=True,
                    )
                    return 125
                time.sleep(min(1.0, poll_sec))

        # 2. Fail-closed PC-wide blender.exe + angelo.exe verification immediately before launch
        remaining_wait = max(0.05, wait_timeout - (time.monotonic() - wait_start)) if wait_timeout > 0 else None
        try:
            wait_for_pc_blender_slots(
                slots_needed=slots,
                max_pc_total=max_pc_total,
                exclude_self=False,
                poll_sec=poll_sec,
                max_consecutive_failures=max_probe_failures,
                wait_timeout_sec=remaining_wait,
                count_fn=count_fn,
            )
        except ProcessCountError as exc:
            print(f"[run_blender_guarded] REFUSED LAUNCH: {exc}", file=sys.stderr, flush=True)
            return 2
        except SlotWaitTimeoutError as exc:
            print(f"[run_blender_guarded] WAIT TIMEOUT: {exc}", file=sys.stderr, flush=True)
            return 125

        waited_s = time.monotonic() - wait_start
        print(
            f"[run_blender_guarded] Acquired {slots} slot(s) after {waited_s:.1f}s wait; "
            f"launching process (exec_timeout={exec_timeout:.0f}s).",
            file=sys.stderr,
            flush=True,
        )

        # 3. Post-launch execution timer starts ONLY AFTER slots are acquired and child spawns!
        proc = subprocess.Popen(cmd)
        try:
            return proc.wait(timeout=exec_timeout)
        except subprocess.TimeoutExpired:
            print(
                f"[run_blender_guarded] EXEC TIMEOUT after {exec_timeout:.1f}s post-launch; killing PID {proc.pid} tree.",
                file=sys.stderr,
                flush=True,
            )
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
    ap.add_argument("--wait-timeout", type=float, default=3600.0, help="Max seconds to wait for free PC slots (does NOT consume exec-timeout)")
    ap.add_argument("--exec-timeout", type=float, default=None, help="Max seconds for Blender execution AFTER launch")
    ap.add_argument("--timeout", type=float, default=1800.0, help="Deprecated alias for --exec-timeout")
    ap.add_argument("--max-probe-failures", type=int, default=20)
    ap.add_argument(
        "--yield-sec",
        type=float,
        default=-1.0,
        help="Cooperative pause (seconds) before 2-slot launches so other host jobs are never starved (default: 15s for --slots>=2, 0s for --slots=1).",
    )
    args = ap.parse_args(own_argv)

    LOCK_DIR.mkdir(parents=True, exist_ok=True)
    yield_sec = args.yield_sec
    if yield_sec < 0:
        yield_cfg = LOCK_DIR / "yield_sec.txt"
        if args.slots >= 2 and yield_cfg.is_file():
            try:
                yield_sec = max(0.0, float(yield_cfg.read_text(encoding="utf-8").strip()))
            except ValueError:
                yield_sec = 15.0
        else:
            yield_sec = 15.0 if args.slots >= 2 else 0.0

    exec_timeout = args.exec_timeout if args.exec_timeout is not None else args.timeout
    cmd = [BLENDER_EXE, "--background", "--factory-startup", "--python-exit-code", "1", *blender_args]
    return run_guarded(
        cmd,
        slots=args.slots,
        max_pc_total=args.max_pc_total,
        wait_timeout=args.wait_timeout,
        exec_timeout=exec_timeout,
        max_probe_failures=args.max_probe_failures,
        yield_sec=yield_sec,
    )


if __name__ == "__main__":
    raise SystemExit(main())
