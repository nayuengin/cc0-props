"""Cross-process slot lock + fail-closed PC-wide Blender/Angelo concurrency guard (max 2 total including children)."""
from __future__ import annotations

import contextlib
import msvcrt
import os
import subprocess
import sys
import time
from pathlib import Path
from typing import Iterator

LOCK_DIR = Path(__file__).resolve().parent.parent / ".tmp" / "gpu_slots"


class ProcessCountError(RuntimeError):
    """Raised when live PC-wide Blender/Angelo process count cannot be reliably queried."""


class SlotWaitTimeoutError(TimeoutError):
    """Raised when PC-wide Blender/Angelo slots do not become available within wait_timeout_sec."""


def count_pc_blender_angelo(exclude_pid: int | None = None, timeout_sec: float = 10.0) -> int:
    """Count running blender.exe and angelo.exe processes across the entire PC.

    Strictly fail-closed: raises ProcessCountError on tasklist timeout, OS error,
    or non-zero exit code instead of treating a failed probe as 0 processes.
    """
    total = 0
    for img in ("blender.exe", "angelo.exe"):
        try:
            r = subprocess.run(
                ["tasklist", "/FI", f"IMAGENAME eq {img}", "/FO", "CSV", "/NH"],
                capture_output=True,
                text=True,
                timeout=timeout_sec,
            )
        except subprocess.TimeoutExpired as exc:
            raise ProcessCountError(f"tasklist timed out after {timeout_sec}s while checking {img}") from exc
        except OSError as exc:
            raise ProcessCountError(f"tasklist OS error while checking {img}: {exc}") from exc

        if r.returncode != 0:
            err_detail = (r.stderr or r.stdout or "").strip()[:200]
            raise ProcessCountError(f"tasklist exited with rc={r.returncode} for {img}: {err_detail}")

        stdout = r.stdout or ""
        if not stdout.strip() and (r.stderr or "").strip():
            raise ProcessCountError(f"tasklist returned empty stdout with stderr for {img}: {r.stderr.strip()[:200]}")

        for line in stdout.splitlines():
            line = line.strip()
            if not line or not line.startswith('"'):
                continue
            parts = [p.strip('"') for p in line.split('","')]
            if len(parts) >= 2 and parts[0].lower() == img:
                try:
                    pid = int(parts[1])
                except ValueError:
                    continue
                if exclude_pid is not None and pid == exclude_pid:
                    continue
                total += 1
    return total


def wait_for_pc_blender_slots(
    slots_needed: int = 2,
    max_pc_total: int = 2,
    exclude_self: bool = False,
    poll_sec: float = 3.0,
    max_consecutive_failures: int = 20,
    wait_timeout_sec: float | None = None,
    count_fn=None,
) -> float:
    """Wait politely until PC-wide blender.exe + angelo.exe count leaves `slots_needed` free slots.

    Fail-closed: probe failures NEVER count as free slots; holds launch and retries until a
    valid count is obtained, or raises ProcessCountError if failures persist.
    Raises SlotWaitTimeoutError if wait_timeout_sec elapses before slots become free.
    Returns total seconds spent waiting.
    """
    my_pid = os.getpid() if exclude_self else None
    counter = count_fn if count_fn is not None else count_pc_blender_angelo
    consecutive_failures = 0
    t0 = time.monotonic()
    while True:
        try:
            running = counter(exclude_pid=my_pid)
            consecutive_failures = 0
        except ProcessCountError as exc:
            consecutive_failures += 1
            print(
                f"[gpu_lock] WARNING: failed to verify PC Blender/Angelo count "
                f"({consecutive_failures}/{max_consecutive_failures}): {exc}. Holding launch.",
                file=sys.stderr,
                flush=True,
            )
            if consecutive_failures >= max_consecutive_failures:
                raise ProcessCountError(
                    f"Aborted launch after {consecutive_failures} consecutive process-count probe failures: {exc}"
                ) from exc
            if wait_timeout_sec is not None and (time.monotonic() - t0) >= wait_timeout_sec:
                raise SlotWaitTimeoutError(
                    f"Timed out after {time.monotonic() - t0:.1f}s waiting for PC Blender/Angelo probe & {slots_needed} free slots"
                ) from exc
            time.sleep(poll_sec)
            continue

        if running + slots_needed <= max_pc_total:
            return time.monotonic() - t0

        elapsed = time.monotonic() - t0
        if wait_timeout_sec is not None and elapsed >= wait_timeout_sec:
            raise SlotWaitTimeoutError(
                f"Timed out after {elapsed:.1f}s waiting for {slots_needed} free PC Blender/Angelo slots "
                f"(last observed running={running}, cap={max_pc_total})"
            )
        sleep_s = poll_sec if wait_timeout_sec is None else min(poll_sec, max(0.05, wait_timeout_sec - elapsed))
        time.sleep(sleep_s)


@contextlib.contextmanager
def acquire_gpu_slot(max_slots: int = 1, poll_sec: float = 0.5, *, with_reimport: bool = True) -> Iterator[int]:
    LOCK_DIR.mkdir(parents=True, exist_ok=True)
    acquired_fh = None
    acquired_slot = -1
    try:
        while acquired_fh is None:
            for slot in range(max_slots):
                lock_path = LOCK_DIR / f"slot_{slot}.lock"
                fh = open(lock_path, "a+b")
                try:
                    fh.seek(0)
                    msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
                    acquired_fh = fh
                    acquired_slot = slot
                    break
                except OSError:
                    fh.close()
            if acquired_fh is None:
                time.sleep(poll_sec)
        wait_for_pc_blender_slots(slots_needed=2 if with_reimport else 1,
                                  max_pc_total=2, exclude_self=True, poll_sec=3.0)
        yield acquired_slot
    finally:
        if acquired_fh is not None:
            try:
                acquired_fh.seek(0)
                msvcrt.locking(acquired_fh.fileno(), msvcrt.LK_UNLCK, 1)
            except OSError:
                pass
            acquired_fh.close()
