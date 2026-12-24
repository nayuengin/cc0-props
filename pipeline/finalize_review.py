#!/usr/bin/env python3
"""Sync latest review_rN.json -> review.json and generate clean multi-round Markdown review.md."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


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


def sync_prop_review(prop_dir: Path) -> tuple[str, str, dict] | None:
    round_files = []
    for f in prop_dir.glob("review_r*.json"):
        m = re.match(r"review_r(\d+)\.json$", f.name)
        if m:
            round_files.append((int(m.group(1)), f))
    if not round_files:
        return None
    round_files.sort(key=lambda x: x[0])
    rounds = [json.loads(f.read_text(encoding="utf-8")) for _, f in round_files]
    latest = rounds[-1]

    # Enforce strict programmatic verdict consistency: PASS ONLY if S0+S1+S2 == 0!
    sc = latest.get("severity_counts", {})
    s012 = int(sc.get("S0", 0)) + int(sc.get("S1", 0)) + int(sc.get("S2", 0))
    if s012 > 0:
        latest["verdict"] = "REJECT"
    (prop_dir / "review.json").write_text(json.dumps(latest, indent=2, ensure_ascii=False), encoding="utf-8")
    (prop_dir / "review.md").write_text(render_review_md(prop_dir.name, rounds), encoding="utf-8")
    return prop_dir.name, latest.get("verdict", "UNKNOWN"), sc


def main() -> int:
    rev_root = REPO_ROOT / "reviews"
    targets = sys.argv[1:] if len(sys.argv) > 1 else [d.name for d in sorted(rev_root.iterdir()) if d.is_dir()]
    for pid in targets:
        pdir = rev_root / pid
        if not pdir.is_dir():
            continue
        res = sync_prop_review(pdir)
        if res:
            name, verdict, sc = res
            print(f"{name}: {verdict} (S0={sc.get('S0',0)} S1={sc.get('S1',0)} S2={sc.get('S2',0)} S3={sc.get('S3',0)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
