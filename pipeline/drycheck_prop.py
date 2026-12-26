"""Ultra-fast (2-4s) Blender geometry, grounding, stability, UV, and budget dry-check (no Cycles baking/rendering).

Usage:
  & "C:\\Program Files\\Blender Foundation\\Blender 4.5\\blender.exe" `
    --background --factory-startup --python-exit-code 1 `
    --python pipeline/drycheck_prop.py -- --script scripts/props/kitchen/ceramic-mug-cobalt.py
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import site
import sys
from pathlib import Path

_user_site = site.getusersitepackages()
if _user_site and _user_site not in sys.path:
    sys.path.append(_user_site)

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from pipeline.build_prop import compute_detailed_metrics
from pipeline.craft_lib import clear_scene, normalize_prop, unwrap_prop_uvs


def main() -> int:
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--script", required=True)
    args = p.parse_args(argv)

    script_path = Path(args.script).resolve()
    spec = importlib.util.spec_from_file_location("prop_module", script_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load prop script: {script_path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    meta = dict(mod.PROP_META)
    prop_id = meta["id"]

    clear_scene()
    res = mod.build()
    opaque_objs = list(res.get("objects", []))
    glass_objs = list(res.get("glass_objects", []))
    all_objs = opaque_objs + glass_objs
    if not all_objs:
        raise RuntimeError(f"{prop_id}: build() returned no objects")

    normalize_prop(all_objs, prop_id)
    unwrap_prop_uvs(opaque_objs, island_margin=0.014)
    if hasattr(mod, "layout_uv0"):
        mod.layout_uv0(opaque_objs)
    if glass_objs:
        unwrap_prop_uvs(glass_objs, island_margin=0.02)

    m = compute_detailed_metrics(all_objs, meta)
    out = {
        "prop_id": prop_id,
        "parts": len(m["parts"]),
        "triangles": m["triangles"],
        "budget_range_tris": m["budget_range_tris"],
        "dimensions_m": m["dimensions_m"],
        "grounded_ok": m["grounded_ok"],
        "centered_ok": m["centered_ok"],
        "stable_ok": m["stable_ok"],
        "stability_margin_m": m["stability_margin_m"],
        "non_manifold_edges": m["non_manifold_edges"],
        "degenerate_faces": m["degenerate_faces"],
        "missing_material_faces": m["missing_material_faces"],
        "hard_gate_pass": m["hard_gate_pass"],
        "hard_gate_errors": m["hard_gate_errors"],
    }
    print(json.dumps(out, ensure_ascii=False))
    return 0 if m["hard_gate_pass"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
