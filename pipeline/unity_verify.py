#!/usr/bin/env python3
"""Run real Unity 2022.3.22f1 headless batchmode verification and export .unitypackage prefabs.

Usage:
  python pipeline/unity_verify.py --props oak-cafe-chair ceramic-mug-speckled
  python pipeline/unity_verify.py --all-passed
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
UNITY_EXE = Path(r"C:\Program Files\Unity\Hub\Editor\2022.3.22f1\Editor\Unity.exe")
UNITY_PROJ = REPO_ROOT / ".local-unity-verify"
EDITOR_SCRIPT_SRC = REPO_ROOT / "pipeline" / "unity_editor" / "CC0PropVerifier.cs"


def init_unity_project() -> None:
    editor_dir = UNITY_PROJ / "Assets" / "Editor"
    editor_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(EDITOR_SCRIPT_SRC, editor_dir / "CC0PropVerifier.cs")
    # Minimal ProjectSettings so Unity opens cleanly without prompts
    ps = UNITY_PROJ / "ProjectSettings"
    ps.mkdir(parents=True, exist_ok=True)
    pv = ps / "ProjectVersion.txt"
    if not pv.is_file():
        pv.write_text("m_EditorVersion: 2022.3.22f1\n", encoding="utf-8")


def stage_prop(prop_id: str) -> tuple[str, str, str]:
    asset_dir = REPO_ROOT / "assets" / "props" / prop_id
    meta = json.loads((asset_dir / "meta.json").read_text(encoding="utf-8"))
    category = meta["category"]

    dest = UNITY_PROJ / "Assets" / "CC0Props" / category / prop_id
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True, exist_ok=True)

    for suffix in (f"{prop_id}.fbx", f"{prop_id}_lod1.fbx", f"{prop_id}_collider.fbx"):
        src = asset_dir / suffix
        if src.is_file():
            shutil.copy2(src, dest / suffix)

    tex_src = asset_dir / "textures"
    tex_dst = dest / "textures"
    tex_dst.mkdir(parents=True, exist_ok=True)
    for tname in ("albedo.png", "normal.png", "metallic_smoothness.png", "ao.png", "emission.png"):
        tp = tex_src / tname
        if tp.is_file():
            shutil.copy2(tp, tex_dst / tname)

    out_pkg = asset_dir / f"{prop_id}.unitypackage"
    return prop_id, category, str(out_pkg)


def write_markdown_report(report: dict, md_path: Path) -> None:
    lines = [
        "# Unity 2022.3 Real Import Verification Record",
        "",
        f"- **Unity Version**: `{report.get('unityVersion', 'unknown')}`",
        f"- **Verified At (UTC)**: `{report.get('verifiedAtUtc', '')}`",
        f"- **Passed / Total**: `{report.get('passedProps', 0)} / {report.get('totalProps', 0)}`",
        "",
        "| Prop ID | Category | Tris | Dimensions (m) | Grounded (`min.y ≈ 0`) | UV0/UV2 | Normals | LOD1 | Collider | `.unitypackage` | Status |",
        "|---|---|---:|---|---|---|---|---|---|---|---|",
    ]
    for r in report.get("results", []):
        dims = r.get("dimensionsM") or [0, 0, 0]
        dim_s = f"{dims[0]:.3f}×{dims[1]:.3f}×{dims[2]:.3f}"
        pkg_kb = f"{r.get('unityPackageBytes', 0) / 1024:.0f} KB" if r.get("unityPackageExported") else "NO"
        lines.append(
            f"| `{r['propId']}` | {r['category']} | {r['triangleCount']:,} | {dim_s} | "
            f"{'PASS' if r['groundedOk'] else 'FAIL'} | "
            f"{'Y' if r['hasUV0'] else 'N'}/{'Y' if r['hasUV2'] else 'N'} | "
            f"{'PASS' if r['hasValidNormals'] else 'FAIL'} | "
            f"{'Y' if r['hasLod1'] else '-'} | {'Y' if r['hasCollider'] else '-'} | "
            f"{pkg_kb} | **{'PASS' if r['ok'] else 'FAIL'}** |"
        )
    md_path.parent.mkdir(parents=True, exist_ok=True)
    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--props", nargs="*", default=[])
    p.add_argument("--all-passed", action="store_true")
    p.add_argument(
        "--incremental",
        action="store_true",
        help="Reuse existing valid Unity verification results whose .unitypackage is newer than FBX/textures; verify only new or stale props.",
    )
    args = p.parse_args()

    if not UNITY_EXE.is_file():
        print(f"Unity 2022.3.22f1 not found at {UNITY_EXE}", file=sys.stderr)
        return 1

    prop_ids = list(args.props)
    if args.all_passed:
        for rev_json in sorted((REPO_ROOT / "reviews").glob("*/review.json")):
            data = json.loads(rev_json.read_text(encoding="utf-8"))
            if data.get("verdict") == "PASS":
                prop_ids.append(rev_json.parent.name)
    prop_ids = sorted(set(prop_ids))
    if not prop_ids:
        print("No props specified for Unity verification.")
        return 0

    report_json = REPO_ROOT / "docs" / "unity-verification.json"
    report_md = REPO_ROOT / "docs" / "unity-verification.md"
    reused: dict[str, dict] = {}
    if args.incremental and report_json.is_file():
        prev = json.loads(report_json.read_text(encoding="utf-8-sig"))
        prev_map = {r["propId"]: r for r in prev.get("results", []) if r.get("ok")}
        to_run = []
        for pid in prop_ids:
            rec = prev_map.get(pid)
            adir = REPO_ROOT / "assets" / "props" / pid
            upkg = adir / f"{pid}.unitypackage"
            fbx = adir / f"{pid}.fbx"
            glb = adir / f"{pid}.glb"
            tex_m = [tp.stat().st_mtime for tp in (adir / "textures").glob("*.png")] if (adir / "textures").is_dir() else []
            fbxs = [fp.stat().st_mtime for fp in adir.glob("*.fbx")]
            newest_src = max([glb.stat().st_mtime] + fbxs + tex_m) if (fbx.is_file() and glb.is_file()) else float("inf")
            if rec and rec.get("unityPackageExported") and upkg.is_file() and upkg.stat().st_mtime >= newest_src - 2.0:
                reused[pid] = rec
            else:
                to_run.append(pid)
        print(f"Incremental mode: reusing {len(reused)} already-fresh Unity PASS results, verifying {len(to_run)} new/stale props.")
        prop_ids_to_run = to_run
    else:
        prop_ids_to_run = prop_ids

    if not prop_ids_to_run:
        merged_results = [reused[pid] for pid in prop_ids if pid in reused]
        merged = {
            "unityVersion": "2022.3.22f1",
            "verifiedAtUtc": json.loads(report_json.read_text(encoding="utf-8-sig")).get("verifiedAtUtc", ""),
            "totalProps": len(merged_results),
            "passedProps": sum(1 for r in merged_results if r.get("ok")),
            "results": merged_results,
        }
        report_json.write_text(json.dumps(merged, indent=2, ensure_ascii=False), encoding="utf-8")
        write_markdown_report(merged, report_md)
        print(f"All {len(merged_results)} props already fresh in Unity verification.")
        return 0

    init_unity_project()
    manifest_lines = []
    for pid in prop_ids_to_run:
        entry = stage_prop(pid)
        manifest_lines.append("|".join(entry))

    manifest_path = UNITY_PROJ / "manifest.txt"
    manifest_path.write_text("\n".join(manifest_lines) + "\n", encoding="utf-8")

    run_id = time.time_ns()
    partial_report = UNITY_PROJ / f"unity-verification-{run_id}.json"
    log_path = UNITY_PROJ / f"unity_verify-{run_id}.log"

    cmd = [
        str(UNITY_EXE),
        "-batchmode",
        "-quit",
        "-nographics",
        "-projectPath", str(UNITY_PROJ),
        "-executeMethod", "CC0PropVerifier.VerifyAndExportAll",
        "-manifest", str(manifest_path),
        "-report", str(partial_report),
        "-logFile", str(log_path),
    ]
    print(f"Running Unity 2022.3.22f1 verification on {len(prop_ids_to_run)} props...")
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode or not partial_report.is_file():
        print(f"Unity failed (rc={proc.returncode}). Tail of log:", file=sys.stderr)
        if log_path.is_file():
            tail = log_path.read_text(encoding="utf-8", errors="ignore").splitlines()[-50:]
            print("\n".join(tail), file=sys.stderr)
        return 1

    run_report = json.loads(partial_report.read_text(encoding="utf-8-sig"))
    run_map = {r["propId"]: r for r in run_report.get("results", [])}
    if sorted(run_map) != prop_ids_to_run or len(run_map) != len(run_report["results"]):
        raise ValueError("Unity did not return exactly one result for each requested model")
    for pid, rec in run_map.items():
        adir = REPO_ROOT / "assets" / "props" / pid
        metrics = json.loads((adir / "metrics.json").read_text(encoding="utf-8"))
        x, y, z = metrics["dimensions_m"]
        if (len(rec["dimensionsM"]) != 3 or
                not all(abs(a-b) <= 0.0001 for a, b in zip(rec["dimensionsM"], (x, z, y))) or
                rec["triangleCount"] != metrics["triangles"] or
                rec["hasLod1"] != metrics["has_lod1"] or
                not rec["hasUV2"] or not rec["hasCollider"] or not rec["materialsBound"] or
                (adir / f"{pid}.unitypackage").stat().st_size != rec["unityPackageBytes"]):
            raise ValueError(f"Unity import disagrees with exported geometry or package for {pid}")
    merged_results = []
    for pid in prop_ids:
        if pid in run_map:
            merged_results.append(run_map[pid])
        elif pid in reused:
            merged_results.append(reused[pid])

    new_report = {
        "unityVersion": run_report.get("unityVersion", "2022.3.22f1"),
        "verifiedAtUtc": run_report.get("verifiedAtUtc", ""),
        "totalProps": len(merged_results),
        "passedProps": sum(1 for r in merged_results if r.get("ok")),
        "results": merged_results,
    }
    report_json.write_text(json.dumps(new_report, indent=2, ensure_ascii=False), encoding="utf-8")

    # Update each prop's meta.json with unity_verified + unitypackage format
    for r in run_map.values():
        meta_p = REPO_ROOT / "assets" / "props" / r["propId"] / "meta.json"
        if meta_p.is_file():
            m = json.loads(meta_p.read_text(encoding="utf-8"))
            m["unity_verified"] = bool(r["ok"])
            m["unity_version"] = new_report.get("unityVersion", "2022.3.22f1")
            if r.get("unityPackageExported") and "unitypackage" not in m.get("formats", []):
                m.setdefault("formats", []).append("unitypackage")
            meta_p.write_text(json.dumps(m, indent=2, ensure_ascii=False), encoding="utf-8")

    write_markdown_report(new_report, report_md)
    print(f"Unity Verification complete: {new_report['passedProps']}/{new_report['totalProps']} PASSED.")
    return 0 if new_report["passedProps"] == new_report["totalProps"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
