#!/usr/bin/env python3
"""Validate raw review_rN.json integrity, sync latest review_rN.json -> review.json, and generate review.md.

Fail-closed guarantees:
- Validates raw review_rN.json target prop_id, round number (must equal latest evidence round),
  mandatory 6 evidence PNGs inspected & present, exact findings -> severity_counts recount
  (no unknown severities, no declared vs actual mismatch), and raw review_rN.json mtime freshness
  against script, build artifacts (FBX/GLB/metrics.json), and evidence_raw/rN/.
- Refuses to emit verdict="PASS" if ANY integrity check fails or actual S0+S1+S2 > 0, writing
  verdict="REJECT" (with integrity_errors) and exiting non-zero.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
VALID_SEVERITIES = ("S0", "S1", "S2", "S3")
REQUIRED_EVIDENCE = (
    "01_hero_blind.png",
    "02_multiview_sheet.png",
    "03_clay_wire_sheet.png",
    "04_closeup_joints.png",
    "05_cross_section.png",
    "06_export_reimport_compare.png",
)


def fmt_ts(ts: float) -> str:
    return datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M:%S")


def _is_exact_int(val: Any) -> bool:
    return isinstance(val, int) and not isinstance(val, bool)


def recount_findings(raw: dict[str, Any]) -> tuple[dict[str, int], list[str]]:
    """Recount S0..S3 strictly from findings list and verify exact parity with declared severity_counts."""
    errors: list[str] = []
    actual = {k: 0 for k in VALID_SEVERITIES}

    findings = raw.get("findings")
    if not isinstance(findings, list):
        errors.append("findings is missing or not a list")
        return actual, errors

    for idx, f in enumerate(findings):
        if not isinstance(f, dict):
            errors.append(f"finding[{idx}] is not an object")
            continue
        sev = f.get("severity")
        if sev not in actual:
            errors.append(f"finding[{idx}] ({f.get('id', '?')}) has invalid severity {sev!r}")
        else:
            actual[sev] += 1

    declared = raw.get("severity_counts")
    if not isinstance(declared, dict):
        errors.append("severity_counts is missing or not an object")
    else:
        for k in VALID_SEVERITIES:
            v = declared.get(k)
            if not _is_exact_int(v) or v < 0:
                errors.append(f"severity_counts.{k} is missing or invalid ({v!r})")
            elif v != actual[k]:
                errors.append(
                    f"severity_counts.{k} mismatch: declared={v} != actual findings count={actual[k]}"
                )
    return actual, errors


def validate_raw_review(
    repo_root: Path,
    pid: str,
    raw_path: Path,
    expected_round: int,
) -> tuple[dict[str, Any] | None, dict[str, int], list[str]]:
    """Validate a raw review_rN.json file against target ID, round, findings, artifacts, and evidence."""
    errors: list[str] = []
    actual = {k: 0 for k in VALID_SEVERITIES}

    if not raw_path.is_file():
        return None, actual, [f"missing raw review file {raw_path.name}"]

    try:
        raw = json.loads(raw_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return None, actual, [f"invalid JSON in {raw_path.name}: {exc}"]
    if not isinstance(raw, dict):
        return None, actual, [f"{raw_path.name} root is not a JSON object"]

    if raw.get("prop_id") != pid:
        errors.append(f"{raw_path.name}: prop_id={raw.get('prop_id')!r} != target {pid!r}")

    raw_round = raw.get("round")
    if not _is_exact_int(raw_round) or raw_round != expected_round:
        errors.append(f"{raw_path.name}: round={raw_round!r} != expected {expected_round}")

    verdict = raw.get("verdict")
    if verdict not in ("PASS", "REJECT"):
        errors.append(f"{raw_path.name}: invalid verdict {verdict!r}")

    actual, count_errs = recount_findings(raw)
    errors.extend(count_errs)

    s012 = actual["S0"] + actual["S1"] + actual["S2"]
    if verdict == "PASS" and s012 > 0:
        errors.append(
            f"{raw_path.name}: verdict is PASS but actual findings contain S0-S2 defects ({actual})"
        )

    # Check evidence rounds & mandatory 6 PNGs on disk + in evidence_inspected
    pdir = repo_root / "reviews" / pid
    ev_dir = pdir / "evidence_raw"
    ev_rounds = (
        sorted(
            int(d.name[1:])
            for d in ev_dir.iterdir()
            if d.is_dir() and d.name.startswith("r") and d.name[1:].isdigit()
        )
        if ev_dir.is_dir()
        else []
    )
    if not ev_rounds:
        errors.append(f"no evidence_raw/r* directory found for {pid}")
    elif expected_round != max(ev_rounds):
        errors.append(f"review round r{expected_round} != latest evidence round r{max(ev_rounds)}")

    ev_round_dir = ev_dir / f"r{expected_round}"
    ev_files = [f for f in ev_round_dir.iterdir() if f.is_file()] if ev_round_dir.is_dir() else []
    ev_names = {f.name for f in ev_files}
    missing_disk = [req for req in REQUIRED_EVIDENCE if req not in ev_names]
    if missing_disk:
        errors.append(f"missing evidence PNGs in evidence_raw/r{expected_round}: {missing_disk}")

    inspected = raw.get("evidence_inspected")
    if not isinstance(inspected, list):
        errors.append(f"{raw_path.name}: evidence_inspected missing or not a list")
    else:
        inspected_basenames = {Path(str(x)).name for x in inspected}
        missing_insp = [req for req in REQUIRED_EVIDENCE if req not in inspected_basenames]
        if missing_insp:
            errors.append(f"{raw_path.name}: evidence_inspected missing required images: {missing_insp}")

    # Strict timestamp freshness on raw review_rN.json against script, build artifacts, and evidence
    t_raw = raw_path.stat().st_mtime

    scripts = list((repo_root / "scripts" / "props").glob(f"*/{pid}.py"))
    if len(scripts) != 1:
        errors.append(f"expected 1 prop script for {pid}, found {len(scripts)}")
    else:
        t_sp = scripts[0].stat().st_mtime
        if t_raw < t_sp:
            errors.append(
                f"stale {raw_path.name} ({fmt_ts(t_raw)}) older than script ({fmt_ts(t_sp)})"
            )

    adir = repo_root / "assets" / "props" / pid
    art_paths = [adir / f"{pid}.fbx", adir / f"{pid}.glb", adir / "metrics.json"]
    missing_art = [p.name for p in art_paths if not p.is_file()]
    if missing_art:
        errors.append(f"missing build artifacts for {pid}: {missing_art}")
    else:
        newest_art = max(p.stat().st_mtime for p in art_paths)
        if t_raw < newest_art:
            errors.append(
                f"stale {raw_path.name} ({fmt_ts(t_raw)}) older than build artifacts ({fmt_ts(newest_art)})"
            )

    if ev_files:
        newest_ev = max(f.stat().st_mtime for f in ev_files)
        if t_raw < newest_ev:
            errors.append(
                f"stale {raw_path.name} ({fmt_ts(t_raw)}) older than evidence_raw/r{expected_round} ({fmt_ts(newest_ev)})"
            )

    return raw, actual, errors


def render_review_md(prop_id: str, rounds: list[dict]) -> str:
    latest = rounds[-1]
    lines = [
        f"# Independent Adversarial 3D Review — `{prop_id}`",
        "",
        f"- **Final Verdict**: **{latest.get('verdict', 'UNKNOWN')}** (Round {latest.get('round', len(rounds))})",
        f"- **Reviewer**: `{latest.get('reviewer_model', 'claude-opus-5-6 (effort:max, independent)')}`",
        f"- **Latest Severity Counts**: `S0={latest.get('severity_counts', {}).get('S0', 0)}` / "
        f"`S1={latest.get('severity_counts', {}).get('S1', 0)}` / "
        f"`S2={latest.get('severity_counts', {}).get('S2', 0)}` / "
        f"`S3={latest.get('severity_counts', {}).get('S3', 0)}`",
        "",
    ]

    for r in rounds:
        rn = r.get("round", "?")
        sc = r.get("severity_counts", {})
        lines.extend([
            f"## Round {rn} — {r.get('verdict', 'UNKNOWN')}",
            "",
            f"- **Reviewed At**: `{r.get('reviewed_at', '')}`",
            f"- **Severity**: `S0={sc.get('S0', 0)}`, `S1={sc.get('S1', 0)}`, `S2={sc.get('S2', 0)}`, `S3={sc.get('S3', 0)}`",
            f"- **Blind Identification**: {r.get('blind_identification', '')}",
            f"- **Summary**: {r.get('summary', '')}",
            "",
            "### Structural Review",
            "",
        ])
        sr = r.get("structural_review", {})
        for k in ("fastening", "load_path", "stability", "material_grain_direction"):
            if k in sr:
                lines.append(f"- **{k}**: {sr[k]}")
        lines.append("")

        parts = r.get("parts_checked", [])
        if parts:
            lines.extend(["### Parts Checked", "", "| ID | Part | Status |", "|---|---|---|"])
            for p in parts:
                lines.append(f"| {p.get('id','')} | {p.get('name','')} | {p.get('status','')} |")
            lines.append("")

        joints = r.get("joints_checked", [])
        if joints:
            lines.extend(["### Joints Checked", "", "| ID | Pair | Intent | Status | Note |", "|---|---|---|---|---|"])
            for j in joints:
                note = str(j.get("note", "")).replace("|", "/")
                lines.append(f"| {j.get('id','')} | {j.get('pair','')} | {j.get('intent','')} | {j.get('status','')} | {note} |")
            lines.append("")

        findings = r.get("findings", [])
        if findings:
            lines.extend(["### Findings", ""])
            for f in findings:
                lines.append(f"- **{f.get('id','')} [{f.get('severity','')}]** — `{f.get('location','')}`")
                lines.append(f"  - *Observed*: {f.get('observed','')}")
                lines.append(f"  - *Impact*: {f.get('impact','')}")
                lines.append(f"  - *Fix*: {f.get('fix_instruction','')}")
            lines.append("")
        else:
            lines.extend(["### Findings", "", "No defects found (`S0=0, S1=0, S2=0`).", ""])

    return "\n".join(lines).rstrip() + "\n"


def sync_prop_review(
    repo_root: Path,
    prop_dir: Path,
    requested_round: int | None = None,
) -> tuple[str, str, dict[str, int], list[str]] | None:
    round_files = []
    for f in prop_dir.glob("review_r*.json"):
        m = re.match(r"review_r(\d+)\.json$", f.name)
        if m:
            round_files.append((int(m.group(1)), f))
    if not round_files:
        return None
    round_files.sort(key=lambda x: x[0])

    if requested_round is not None:
        matching = [(rn, f) for rn, f in round_files if rn == requested_round]
        if not matching:
            return prop_dir.name, "REJECT", {k: 0 for k in VALID_SEVERITIES}, [
                f"requested round r{requested_round} not found"
            ]
        latest_round, latest_path = matching[0]
        if latest_round != round_files[-1][0]:
            return prop_dir.name, "REJECT", {k: 0 for k in VALID_SEVERITIES}, [
                f"requested round r{latest_round} is not latest review_r{round_files[-1][0]}.json"
            ]
    else:
        latest_round, latest_path = round_files[-1]

    raw, actual_counts, errors = validate_raw_review(repo_root, prop_dir.name, latest_path, latest_round)
    if raw is None:
        return prop_dir.name, "REJECT", actual_counts, errors

    # Build synced payload strictly from raw; NEVER emit PASS if any error or actual S0-S2 > 0
    synced = dict(raw)
    synced["severity_counts"] = dict(actual_counts)
    s012 = actual_counts["S0"] + actual_counts["S1"] + actual_counts["S2"]
    if errors or s012 > 0:
        synced["verdict"] = "REJECT"
        if errors:
            synced["integrity_errors"] = list(errors)
    else:
        synced["verdict"] = "PASS" if raw.get("verdict") == "PASS" else "REJECT"

    rounds = []
    for rn, f in round_files:
        if rn == latest_round:
            rounds.append(synced)
        else:
            try:
                rounds.append(json.loads(f.read_text(encoding="utf-8")))
            except Exception:
                pass

    (prop_dir / "review.json").write_text(json.dumps(synced, indent=2, ensure_ascii=False), encoding="utf-8")
    (prop_dir / "review.md").write_text(render_review_md(prop_dir.name, rounds), encoding="utf-8")
    return prop_dir.name, synced["verdict"], actual_counts, errors


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("props", nargs="*", help="Optional positional prop IDs")
    ap.add_argument("--prop", dest="prop_opt", default="", help="Single prop ID to finalize")
    ap.add_argument("--round", dest="round_opt", type=int, default=None, help="Expected latest round number")
    ap.add_argument("--repo-root", default="", help="Override repository root (for isolated verification tests)")
    args = ap.parse_args()

    repo_root = Path(args.repo_root).resolve() if args.repo_root else REPO_ROOT
    rev_root = repo_root / "reviews"

    targets: list[str] = []
    if args.prop_opt:
        targets.append(args.prop_opt)
    targets.extend(args.props)
    if not targets:
        targets = [d.name for d in sorted(rev_root.iterdir()) if d.is_dir()]

    had_error = False
    for pid in targets:
        pdir = rev_root / pid
        if not pdir.is_dir():
            print(f"{pid}: REJECT [ERROR] review directory not found", file=sys.stderr)
            had_error = True
            continue
        res = sync_prop_review(repo_root, pdir, requested_round=args.round_opt)
        if res:
            name, verdict, sc, errs = res
            suffix = f" [INTEGRITY_ERROR: {'; '.join(errs)}]" if errs else ""
            print(
                f"{name}: {verdict} (S0={sc.get('S0',0)} S1={sc.get('S1',0)} "
                f"S2={sc.get('S2',0)} S3={sc.get('S3',0)}){suffix}"
            )
            if errs:
                had_error = True
                for e in errs:
                    print(f"  [INTEGRITY_ERROR] {name}: {e}", file=sys.stderr)
    return 1 if had_error else 0


if __name__ == "__main__":
    raise SystemExit(main())
