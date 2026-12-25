#!/usr/bin/env python3
"""Deterministic pre-publish integrity check across scripts, builds, re-imports, raw & synced independent reviews, Unity 2022.3, ledger, and catalog."""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from pipeline.finalize_review import VALID_SEVERITIES, recount_findings, validate_raw_review


def fmt_ts(ts: float) -> str:
    return datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M:%S")


def check_prop_integrity(
    repo_root: Path,
    pdir: Path,
    unity_map: dict[str, dict],
    require_pass: bool = False,
) -> tuple[bool, list[str]]:
    """Return (is_checked_target, errors) for one prop review directory.

    When require_pass=True (explicit --prop target mode), missing review.json or non-PASS verdict
    (e.g. REJECT) is reported as an explicit integrity error instead of silently skipped.
    """
    errors: list[str] = []
    pid = pdir.name
    rj = pdir / "review.json"
    if not rj.is_file():
        if require_pass:
            return True, [f"{pid}: missing review.json for explicitly requested prop"]
        return False, errors

    try:
        rev = json.loads(rj.read_text(encoding="utf-8"))
    except Exception as exc:
        return True, [f"{pid}: invalid JSON in review.json: {exc}"]

    if rev.get("verdict") != "PASS":
        if require_pass:
            errs = [f"{pid}: explicitly requested prop is not PASS (verdict={rev.get('verdict')!r})"]
            if rev.get("integrity_errors"):
                errs.append(f"{pid}: integrity_errors={rev.get('integrity_errors')}")
            return True, errs
        return False, errors

    # 1. Verify review.json itself (prop_id, round, findings recount, zero S0-S2, no integrity_errors)
    if rev.get("prop_id") != pid:
        errors.append(f"{pid}: review.json prop_id={rev.get('prop_id')!r} != {pid!r}")
    if rev.get("integrity_errors"):
        errors.append(f"{pid}: review.json contains integrity_errors={rev.get('integrity_errors')}")

    rev_actual, rev_cnt_errs = recount_findings(rev)
    for e in rev_cnt_errs:
        errors.append(f"{pid}: review.json {e}")
    if rev_actual["S0"] + rev_actual["S1"] + rev_actual["S2"] > 0:
        errors.append(f"{pid}: review.json actual findings contain non-zero S0-S2: {rev_actual}")

    rev_round = rev.get("round")
    if not isinstance(rev_round, int) or isinstance(rev_round, bool) or rev_round <= 0:
        errors.append(f"{pid}: review.json has invalid round {rev_round!r}")
        return True, errors

    # 2. Verify raw review_rN.json exists, is latest round, passes full raw validation, and matches review.json
    raw_rounds = []
    for f in pdir.glob("review_r*.json"):
        m = re.match(r"review_r(\d+)\.json$", f.name)
        if m:
            raw_rounds.append((int(m.group(1)), f))
    raw_rounds.sort(key=lambda x: x[0])

    if not raw_rounds:
        errors.append(f"{pid}: missing raw review_r*.json")
    else:
        max_raw_round = raw_rounds[-1][0]
        if rev_round != max_raw_round:
            errors.append(f"{pid}: review.json round r{rev_round} != latest raw review_r{max_raw_round}.json")

    raw_path = pdir / f"review_r{rev_round}.json"
    raw, raw_actual, raw_errs = validate_raw_review(repo_root, pid, raw_path, rev_round)
    for e in raw_errs:
        errors.append(f"{pid}: {e}")

    if raw is not None:
        if raw.get("verdict") != "PASS":
            errors.append(f"{pid}: raw {raw_path.name} verdict={raw.get('verdict')!r} != review.json PASS")
        if raw_actual["S0"] + raw_actual["S1"] + raw_actual["S2"] > 0:
            errors.append(f"{pid}: raw {raw_path.name} actual findings contain non-zero S0-S2: {raw_actual}")
        for field in ("prop_id", "round", "verdict", "severity_counts", "findings", "evidence_inspected", "reviewed_at"):
            if rev.get(field) != raw.get(field):
                errors.append(f"{pid}: review.json.{field} differs from raw {raw_path.name}.{field}")
        if rj.stat().st_mtime + 1.0 < raw_path.stat().st_mtime:
            errors.append(
                f"{pid}: review.json ({fmt_ts(rj.stat().st_mtime)}) older than raw {raw_path.name} ({fmt_ts(raw_path.stat().st_mtime)})"
            )

    # 3. Verify script, build artifacts, reimport, timestamps, and Unity 2022.3 record
    matches = list((repo_root / "scripts" / "props").glob(f"*/{pid}.py"))
    if len(matches) != 1:
        errors.append(f"{pid}: expected 1 script, found {len(matches)}")
        return True, errors
    sp = matches[0]
    adir = repo_root / "assets" / "props" / pid
    glb = adir / f"{pid}.glb"
    fbx = adir / f"{pid}.fbx"
    met = adir / "metrics.json"
    upkg = adir / f"{pid}.unitypackage"
    for req in (glb, fbx, met, upkg):
        if not req.is_file():
            errors.append(f"{pid}: missing deliverable {req.name}")
    if not (glb.is_file() and fbx.is_file() and met.is_file()):
        return True, errors

    m = json.loads(met.read_text(encoding="utf-8"))
    if not (m.get("hard_gate_pass") and m.get("grounded_ok") and m.get("stable_ok")):
        errors.append(f"{pid}: metrics hard_gate/grounded/stable failed")
    reimp = m.get("reimport") or {}
    if not (reimp.get("fbx", {}).get("ok") and reimp.get("glb", {}).get("ok")):
        errors.append(f"{pid}: reimport fbx/glb not ok")

    t_sp = sp.stat().st_mtime
    t_glb = glb.stat().st_mtime
    t_fbx = fbx.stat().st_mtime
    t_met = met.stat().st_mtime
    t_rev = rj.stat().st_mtime

    if t_sp > min(t_glb, t_fbx, t_met) + 2.0:
        errors.append(f"{pid}: stale build (script {fmt_ts(t_sp)} > build {fmt_ts(min(t_glb, t_fbx, t_met))})")
    if max(t_glb, t_fbx, t_met) > t_rev + 2.0:
        errors.append(f"{pid}: stale review.json (build {fmt_ts(max(t_glb, t_fbx, t_met))} > review {fmt_ts(t_rev)})")

    tex_m = [tp.stat().st_mtime for tp in (adir / "textures").glob("*.png")] if (adir / "textures").is_dir() else []
    newest_src = max([t_fbx, t_glb, t_met] + tex_m)
    if upkg.is_file() and upkg.stat().st_mtime < newest_src - 2.0:
        errors.append(f"{pid}: stale .unitypackage ({fmt_ts(upkg.stat().st_mtime)} < asset {fmt_ts(newest_src)})")

    u = unity_map.get(pid)
    if not u or not (
        u.get("ok")
        and u.get("hasUV0")
        and u.get("hasUV2")
        and u.get("hasValidNormals")
        and u.get("groundedOk")
        and u.get("unityPackageExported")
    ):
        errors.append(f"{pid}: Unity 2022.3 verification missing or failed in docs/unity-verification.json")

    return True, errors


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo-root", default="", help="Override repository root (for isolated verification tests)")
    ap.add_argument("--prop", nargs="*", default=[], help="Optional subset of prop IDs to audit")
    ap.add_argument("--skip-catalog-check", action="store_true", help="Skip global catalog.json / cc0-provenance.json parity check")
    args = ap.parse_args()

    repo_root = Path(args.repo_root).resolve() if args.repo_root else REPO_ROOT

    unity_path = repo_root / "docs" / "unity-verification.json"
    unity_map: dict[str, dict] = {}
    if unity_path.is_file():
        ud = json.loads(unity_path.read_text(encoding="utf-8-sig"))
        for r in ud.get("results", []):
            pid = r.get("propId")
            if pid:
                unity_map[pid] = r

    errors: list[str] = []
    pass_ids: list[str] = []

    rev_root = repo_root / "reviews"
    explicit_mode = bool(args.prop)
    dirs = [rev_root / pid for pid in args.prop] if explicit_mode else sorted(d for d in rev_root.iterdir() if d.is_dir())
    checked_count = 0
    for pdir in dirs:
        if not pdir.is_dir():
            errors.append(f"{pdir.name}: review directory not found")
            if explicit_mode:
                checked_count += 1
            continue
        is_checked, prop_errs = check_prop_integrity(repo_root, pdir, unity_map, require_pass=explicit_mode)
        if is_checked:
            checked_count += 1
            if not explicit_mode or not prop_errs:
                pass_ids.append(pdir.name)
            errors.extend(prop_errs)

    if not args.skip_catalog_check and not explicit_mode:
        cat_p = repo_root / "site" / "src" / "data" / "catalog.json"
        if cat_p.is_file():
            cat = json.loads(cat_p.read_text(encoding="utf-8"))
            cat_ids = sorted(p["id"] for p in cat.get("props", []))
            if cat_ids != sorted(pass_ids):
                errors.append(f"catalog.json mismatch: catalog={len(cat_ids)} vs PASS={len(pass_ids)}")

        led_p = repo_root / "ledger" / "cc0-provenance.json"
        if led_p.is_file():
            led = json.loads(led_p.read_text(encoding="utf-8"))
            led_ids = sorted(e["id"] for e in led.get("entries", []))
            if led_ids != sorted(pass_ids):
                errors.append(f"cc0-provenance.json mismatch: ledger={len(led_ids)} vs PASS={len(pass_ids)}")

    label = f"{checked_count} target prop(s) checked" if explicit_mode else f"{len(pass_ids)} PASS props checked"
    print(f"PUBLISH INTEGRITY AUDIT: {label} | {len(errors)} errors")
    for e in errors:
        print(f"  [ERROR] {e}")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
