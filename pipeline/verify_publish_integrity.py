#!/usr/bin/env python3
"""Deterministic pre-publish integrity check across scripts, builds, re-imports, independent reviews, Unity 2022.3, ledger, and catalog."""
from __future__ import annotations

import json
import sys
from datetime import datetime
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def fmt_ts(ts: float) -> str:
    return datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M:%S")


def main() -> int:
    unity_path = REPO_ROOT / "docs" / "unity-verification.json"
    unity_map: dict[str, dict] = {}
    if unity_path.is_file():
        ud = json.loads(unity_path.read_text(encoding="utf-8-sig"))
        for r in ud.get("results", []):
            pid = r.get("propId")
            if pid:
                unity_map[pid] = r

    errors: list[str] = []
    pass_ids: list[str] = []

    for pdir in sorted((REPO_ROOT / "reviews").iterdir()):
        rj = pdir / "review.json"
        if not rj.is_file():
            continue
        rev = json.loads(rj.read_text(encoding="utf-8"))
        if rev.get("verdict") != "PASS":
            continue
        pid = pdir.name
        pass_ids.append(pid)

        counts = rev.get("severity_counts", {})
        if any(int(counts.get(k, 99)) != 0 for k in ("S0", "S1", "S2")):
            errors.append(f"{pid}: non-zero S0-S2 in PASS review: {counts}")

        matches = list((REPO_ROOT / "scripts" / "props").glob(f"*/{pid}.py"))
        if len(matches) != 1:
            errors.append(f"{pid}: expected 1 script, found {len(matches)}")
            continue
        sp = matches[0]
        adir = REPO_ROOT / "assets" / "props" / pid
        glb = adir / f"{pid}.glb"
        fbx = adir / f"{pid}.fbx"
        met = adir / "metrics.json"
        upkg = adir / f"{pid}.unitypackage"
        for req in (glb, fbx, met, upkg):
            if not req.is_file():
                errors.append(f"{pid}: missing deliverable {req.name}")
        if not (glb.is_file() and fbx.is_file() and met.is_file()):
            continue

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
            errors.append(f"{pid}: stale review (build {fmt_ts(max(t_glb, t_fbx, t_met))} > review {fmt_ts(t_rev)})")

        rev_round = int(rev.get("round", 0) or 0)
        ev_dir = pdir / "evidence_raw"
        ev_rounds = [int(d.name[1:]) for d in ev_dir.iterdir() if d.is_dir() and d.name.startswith("r") and d.name[1:].isdigit()] if ev_dir.is_dir() else []
        if not ev_rounds or rev_round != max(ev_rounds):
            errors.append(f"{pid}: review round {rev_round} != max evidence round {ev_rounds}")
        else:
            ev_files = [f for f in (ev_dir / f"r{rev_round}").iterdir() if f.is_file()]
            if not ev_files or max(f.stat().st_mtime for f in ev_files) > t_rev + 2.0:
                errors.append(f"{pid}: evidence r{rev_round} newer than review.json")

        tex_m = [tp.stat().st_mtime for tp in (adir / "textures").glob("*.png")] if (adir / "textures").is_dir() else []
        newest_src = max([t_fbx, t_glb, t_met] + tex_m)
        if upkg.is_file() and upkg.stat().st_mtime < newest_src - 2.0:
            errors.append(f"{pid}: stale .unitypackage ({fmt_ts(upkg.stat().st_mtime)} < asset {fmt_ts(newest_src)})")
        u = unity_map.get(pid)
        if not u or not (u.get("ok") and u.get("hasUV0") and u.get("hasUV2") and u.get("hasValidNormals") and u.get("groundedOk") and u.get("unityPackageExported")):
            errors.append(f"{pid}: Unity 2022.3 verification missing or failed in docs/unity-verification.json")

    cat_p = REPO_ROOT / "site" / "src" / "data" / "catalog.json"
    if cat_p.is_file():
        cat = json.loads(cat_p.read_text(encoding="utf-8"))
        cat_ids = sorted(p["id"] for p in cat.get("props", []))
        if cat_ids != sorted(pass_ids):
            errors.append(f"catalog.json mismatch: catalog={len(cat_ids)} vs PASS={len(pass_ids)}")

    led_p = REPO_ROOT / "ledger" / "cc0-provenance.json"
    if led_p.is_file():
        led = json.loads(led_p.read_text(encoding="utf-8"))
        led_ids = sorted(e["id"] for e in led.get("entries", []))
        if led_ids != sorted(pass_ids):
            errors.append(f"cc0-provenance.json mismatch: ledger={len(led_ids)} vs PASS={len(pass_ids)}")

    print(f"PUBLISH INTEGRITY AUDIT: {len(pass_ids)} PASS props checked | {len(errors)} errors")
    for e in errors:
        print(f"  [ERROR] {e}")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
