#!/usr/bin/env python3
"""Parallel Opus 5.6 max orchestrator (memory-safe --output-format json, zero base64 stream bloat)."""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import subprocess
import sys
import threading
import time
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
USAGE_LOG = REPO_ROOT / ".tmp" / "opus_usage.jsonl"
LOGS_DIR = REPO_ROOT / ".tmp" / "logs"
EMPTY_MCP = REPO_ROOT / ".tmp" / "empty_mcp.json"
_LAUNCH_LOCK = threading.Lock()
_LAST_LAUNCH_TS = 0.0

SYSTEM_OVERRIDE = (
    "REPO OVERRIDE (HIGHEST PRIORITY): You are a direct Opus 5.6 max worker orchestrated by the lead coordinator. "
    "NEVER run agy, codex, claude, grok, orca, or yomiyasu commands in Bash. "
    "Do NOT waste turns reading BRIEF.md, REPORT.md, or unrelated repo files. "
    "Keep reasoning focused and actionable: author/fix/review promptly, verify accurately, and stop cleanly."
)


def run_single_opus(job: dict) -> dict:
    job_id = job["id"]
    role = job.get("role", "worker")
    prompt_text = job["prompt"]
    timeout_sec = int(job.get("timeout_sec", 1500))
    disallowed = job.get("disallowed_tools", "Agent,WebSearch,WebFetch,Skill")

    EMPTY_MCP.parent.mkdir(parents=True, exist_ok=True)
    if not EMPTY_MCP.exists():
        EMPTY_MCP.write_text('{"mcpServers":{}}\n', encoding="utf-8")

    cmd = [
        "claude",
        "-p",
        "--model", "claude-opus-5-6",
        "--effort", "max",
        "--permission-mode", "bypassPermissions",
        "--no-session-persistence",
        "--strict-mcp-config",
        "--mcp-config", str(EMPTY_MCP),
        "--setting-sources", "local",
        "--output-format", "json",
        "--append-system-prompt", SYSTEM_OVERRIDE,
    ]
    if disallowed:
        cmd.extend(["--disallowedTools", disallowed])

    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    err_path = LOGS_DIR / f"{job_id}.err"
    out_path = LOGS_DIR / f"{job_id}.out.json"

    env = dict(os.environ)
    env.pop("CLAUDECODE", None)

    # Stagger concurrent Claude CLI startups by 4s to avoid Windows startup lock / token race
    global _LAST_LAUNCH_TS
    with _LAUNCH_LOCK:
        wait_s = 4.0 - (time.time() - _LAST_LAUNCH_TS)
        if wait_s > 0:
            time.sleep(wait_s)
        _LAST_LAUNCH_TS = time.time()

    t0 = time.time()
    try:
        with err_path.open("w", encoding="utf-8", errors="replace") as err_fh:
            p = subprocess.Popen(
                cmd,
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=err_fh,
                text=True,
                encoding="utf-8",
                errors="replace",
                cwd=str(REPO_ROOT),
                env=env,
            )
            try:
                stdout_raw, _ = p.communicate(input=prompt_text, timeout=timeout_sec)
            except subprocess.TimeoutExpired:
                # Kill entire process tree on Windows so no orphaned child processes (e.g. blender) survive
                subprocess.run(
                    ["taskkill", "/T", "/F", "/PID", str(p.pid)],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
                try:
                    p.communicate(timeout=5)
                except Exception:
                    pass
                raise
        elapsed = round(time.time() - t0, 1)
        stdout = (stdout_raw or "").strip()
        stderr_text = err_path.read_text(encoding="utf-8", errors="replace").strip() if err_path.is_file() else ""
        if stdout:
            out_path.write_text(stdout, encoding="utf-8", errors="replace")

        parsed = {}
        if stdout:
            try:
                parsed = json.loads(stdout)
            except json.JSONDecodeError:
                for line in reversed(stdout.splitlines()):
                    s = line.strip()
                    if s.startswith("{") and s.endswith("}"):
                        try:
                            parsed = json.loads(s)
                            break
                        except json.JSONDecodeError:
                            continue

        is_error = bool(parsed.get("is_error")) or p.returncode != 0
        result_text = str(parsed.get("result", stdout[-1500:]))
        combined_err = (result_text + " " + stderr_text).lower()
        rate_limited = any(
            k in combined_err
            for k in ("rate limit", "quota", "limit reached", "overloaded", "429", "usage limit")
        )

        outcome = "rate_limited" if rate_limited else ("error" if is_error else "ok")
        usage_record = {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "job_id": job_id,
            "role": role,
            "outcome": outcome,
            "returncode": p.returncode,
            "elapsed_sec": elapsed,
            "timeout_sec": timeout_sec,
            "is_error": is_error,
            "timed_out": False,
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
            "role": role,
            "outcome": outcome,
            "ok": not is_error and not rate_limited,
            "timed_out": False,
            "rate_limited": rate_limited,
            "elapsed_sec": elapsed,
            "cost_usd": usage_record["cost_usd"],
            "num_turns": usage_record["num_turns"],
            "result": result_text[-2000:],
            "stderr": stderr_text[-500:],
        }
    except subprocess.TimeoutExpired:
        stderr_text = err_path.read_text(encoding="utf-8", errors="replace").strip() if err_path.is_file() else ""
        usage_record = {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "job_id": job_id,
            "role": role,
            "outcome": "timeout",
            "returncode": -9,
            "elapsed_sec": round(time.time() - t0, 1),
            "timeout_sec": timeout_sec,
            "is_error": True,
            "timed_out": True,
            "rate_limited": False,
            "cost_usd": 0.0,
            "num_turns": 0,
            "usage": {},
            "model_usage": {},
        }
        USAGE_LOG.parent.mkdir(parents=True, exist_ok=True)
        with USAGE_LOG.open("a", encoding="utf-8") as f:
            f.write(json.dumps(usage_record, ensure_ascii=False) + "\n")
        return {
            "id": job_id,
            "role": role,
            "outcome": "timeout",
            "ok": False,
            "timed_out": True,
            "rate_limited": False,
            "elapsed_sec": timeout_sec,
            "cost_usd": 0.0,
            "num_turns": 0,
            "result": f"TIMEOUT after {timeout_sec}s",
            "stderr": stderr_text[-500:],
        }


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--jobs-file", required=True)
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
            status = (
                "OK" if res["ok"]
                else ("TIMEOUT" if res.get("timed_out") else ("RATE_LIMITED" if res["rate_limited"] else "FAIL"))
            )
            print(
                f"[{status}] {res['id']} ({res['role']}) | {res['elapsed_sec']}s | "
                f"turns={res['num_turns']} | ${res['cost_usd']:.2f}",
                flush=True,
            )

    results.sort(key=lambda r: r["id"])
    Path(args.out_file).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out_file).write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")

    ok_count = sum(1 for r in results if r["ok"])
    to_count = sum(1 for r in results if r.get("timed_out"))
    rl_count = sum(1 for r in results if r["rate_limited"])
    err_count = len(results) - ok_count - to_count - rl_count
    total_cost = sum(r["cost_usd"] for r in results)
    print(f"BATCH DONE: ok={ok_count}/{len(results)}, timeout={to_count}, error={err_count}, rate_limited={rl_count}, total=${total_cost:.2f}")
    return 0 if rl_count == 0 else 42


if __name__ == "__main__":
    raise SystemExit(main())
