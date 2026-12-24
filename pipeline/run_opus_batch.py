#!/usr/bin/env python3
"""Parallel Opus 5.6 max orchestrator for Prop Production and Strictly Isolated Adversarial Review.

Runs `claude -p --model claude-opus-5-6 --effort max --dangerously-skip-permissions --no-session-persistence --output-format json`
across concurrent workers while tracking token usage, cost, and rate-limit events.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
USAGE_LOG = REPO_ROOT / ".tmp" / "opus_usage.jsonl"


def run_single_opus(job: dict) -> dict:
    """Execute one headless Opus 5.6 max subagent job with prompt via stdin."""
    job_id = job["id"]
    prompt_text = job["prompt"]
    timeout_sec = int(job.get("timeout_sec", 900))
    cwd = str(REPO_ROOT)

    cmd = [
        "claude",
        "-p",
        "--model", "claude-opus-5-6",
        "--effort", "max",
        "--dangerously-skip-permissions",
        "--no-session-persistence",
        "--output-format", "json",
    ]
    if job.get("disallowed_tools"):
        cmd.extend(["--disallowed-tools", job["disallowed_tools"]])

    t0 = time.time()
    try:
        proc = subprocess.run(
            cmd,
            input=prompt_text,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            cwd=cwd,
            timeout=timeout_sec,
        )
        elapsed = round(time.time() - t0, 1)
        stdout = proc.stdout.strip()
        stderr = proc.stderr.strip()

        parsed = {}
        if stdout:
            # Find last JSON line/object
            try:
                parsed = json.loads(stdout)
            except json.JSONDecodeError:
                for line in reversed(stdout.splitlines()):
                    line = line.strip()
                    if line.startswith("{") and line.endswith("}"):
                        try:
                            parsed = json.loads(line)
                            break
                        except json.JSONDecodeError:
                            continue

        is_error = bool(parsed.get("is_error")) or proc.returncode != 0
        result_text = parsed.get("result", stdout[-1500:])
        rate_limited = any(
            k in (str(result_text) + " " + stderr).lower()
            for k in ("rate limit", "quota", "limit reached", "overloaded", "429", "usage limit")
        )

        usage_record = {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "job_id": job_id,
            "role": job.get("role", "worker"),
            "returncode": proc.returncode,
            "elapsed_sec": elapsed,
            "is_error": is_error,
            "rate_limited": rate_limited,
            "cost_usd": parsed.get("total_cost_usd", 0.0),
            "num_turns": parsed.get("num_turns", 0),
            "usage": parsed.get("usage", {}),
            "model_usage": parsed.get("modelUsage", {}),
        }
        USAGE_LOG.parent.mkdir(parents=True, exist_ok=True)
        with USAGE_LOG.open("a", encoding="utf-8") as f:
            f.write(json.dumps(usage_record, ensure_ascii=False) + "\n")

        return {
            "id": job_id,
            "role": job.get("role", "worker"),
            "ok": not is_error and not rate_limited,
            "rate_limited": rate_limited,
            "elapsed_sec": elapsed,
            "cost_usd": usage_record["cost_usd"],
            "num_turns": usage_record["num_turns"],
            "result": result_text,
            "stderr": stderr[-600:] if stderr else "",
        }
    except subprocess.TimeoutExpired:
        return {
            "id": job_id,
            "role": job.get("role", "worker"),
            "ok": False,
            "rate_limited": False,
            "elapsed_sec": timeout_sec,
            "cost_usd": 0.0,
            "num_turns": 0,
            "result": f"TIMEOUT after {timeout_sec}s",
            "stderr": "",
        }


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--jobs-file", required=True, help="JSON file containing list of {id, role, prompt, timeout_sec}")
    p.add_argument("--concurrency", type=int, default=4)
    p.add_argument("--out-file", required=True)
    args = p.parse_args()

    jobs = json.loads(Path(args.jobs_file).read_text(encoding="utf-8"))
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.concurrency)) as ex:
        fut_map = {ex.submit(run_single_opus, j): j["id"] for j in jobs}
        for fut in concurrent.futures.as_completed(fut_map):
            res = fut.result()
            results.append(res)
            status = "OK" if res["ok"] else ("RATE_LIMITED" if res["rate_limited"] else "FAIL")
            print(
                f"[{status}] {res['id']} ({res['role']}) | {res['elapsed_sec']}s | turns={res['num_turns']} | ${res['cost_usd']:.2f}",
                flush=True,
            )

    results.sort(key=lambda r: r["id"])
    Path(args.out_file).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out_file).write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")

    ok_count = sum(1 for r in results if r["ok"])
    rl_count = sum(1 for r in results if r["rate_limited"])
    total_cost = sum(r["cost_usd"] for r in results)
    print(f"BATCH DONE: {ok_count}/{len(results)} OK, {rl_count} rate_limited, total=${total_cost:.2f}")
    return 0 if rl_count == 0 else 42


if __name__ == "__main__":
    raise SystemExit(main())
