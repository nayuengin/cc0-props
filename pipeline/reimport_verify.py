"""Fresh-process re-import verification & 3-panel visual comparison for exported FBX, LOD1, and GLB.

Invoked automatically by build_prop.py in an isolated Blender subprocess so exported artifacts are
verified independently without sharing any in-memory state with the authoring session.
"""
from __future__ import annotations

import argparse
import json
import math
import site
import sys
from pathlib import Path

_user_site = site.getusersitepackages()
if _user_site and _user_site not in sys.path:
    sys.path.append(_user_site)

import bmesh
import bpy
from mathutils import Vector

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from pipeline.craft_lib import get_world_bbox
from pipeline.pbr_materials import configure_cycles_gpu
from pipeline.render_studio import (
    _aim_camera,
    _compose_grid,
    _make_camera,
    _render_to,
    _setup_studio_lights_and_floor,
    _setup_studio_world,
)


def parse_args() -> argparse.Namespace:
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--prop-id", required=True)
    p.add_argument("--fbx", required=True)
    p.add_argument("--lod1", default="")
    p.add_argument("--glb", required=True)
    p.add_argument("--out-json", required=True)
    p.add_argument("--out-png", required=True)
    return p.parse_args(argv)


def import_and_measure(filepath: Path, label: str, tile_out: Path) -> dict:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0
    configure_cycles_gpu()

    ext = filepath.suffix.lower()
    if ext == ".fbx":
        if hasattr(bpy.ops.wm, "fbx_import"):
            bpy.ops.wm.fbx_import(filepath=str(filepath))
        else:
            bpy.ops.import_scene.fbx(filepath=str(filepath))
    elif ext in (".glb", ".gltf"):
        bpy.ops.import_scene.gltf(filepath=str(filepath))
    else:
        raise ValueError(f"Unsupported format: {ext}")

    mesh_objs = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    if not mesh_objs:
        return {"ok": False, "error": "No meshes after re-import"}

    deps = bpy.context.evaluated_depsgraph_get()
    total_verts = 0
    total_tris = 0
    invalid_verts = 0
    uv_layers_min = 99
    missing_mat_faces = 0
    materials = set()

    for o in mesh_objs:
        ev = o.evaluated_get(deps)
        mesh = ev.to_mesh()
        try:
            mesh.calc_loop_triangles()
            total_verts += len(mesh.vertices)
            total_tris += len(mesh.loop_triangles)
            invalid_verts += sum(1 for v in mesh.vertices if not all(math.isfinite(c) for c in v.co))
            uv_layers_min = min(uv_layers_min, len(mesh.uv_layers))
            slots = [s.material.name if s.material else None for s in o.material_slots]
            for s in slots:
                if s:
                    materials.add(s)
            missing_mat_faces += sum(
                1 for p in mesh.polygons if p.material_index >= len(slots) or slots[p.material_index] is None
            )
        finally:
            ev.to_mesh_clear()

    mins, maxs = get_world_bbox(mesh_objs)
    size = maxs - mins
    center = (mins + maxs) * 0.5
    radius = max(0.04, size.length * 0.5)
    max_dim = max(size.x, size.y, size.z, 0.05)
    dist = max(0.26, radius * 3.85, max_dim * 2.45)

    _setup_studio_world(scene, bg_rgb=(0.89, 0.88, 0.85), strength=0.72)
    _setup_studio_lights_and_floor(scene, center, radius, floor_color=(0.84, 0.83, 0.80), add_floor=True)
    cam = _make_camera(scene, "ReimpCam")
    hero_loc = center + Vector((0.72, -0.88, 0.42)).normalized() * dist
    _aim_camera(cam, hero_loc, center, lens=55.0)
    _render_to(scene, tile_out, 440, 380, samples=16)

    return {
        "ok": True,
        "file": filepath.name,
        "file_bytes": filepath.stat().st_size,
        "mesh_objects": len(mesh_objs),
        "vertices": total_verts,
        "triangles": total_tris,
        "invalid_vertices": invalid_verts,
        "uv_layers_min": 0 if uv_layers_min == 99 else uv_layers_min,
        "missing_material_faces": missing_mat_faces,
        "materials": sorted(materials),
        "bbox_min_m": [round(float(x), 5) for x in mins],
        "bbox_max_m": [round(float(x), 5) for x in maxs],
        "dimensions_m": [round(float(x), 5) for x in size],
    }


def main() -> int:
    args = parse_args()
    out_png = Path(args.out_png)
    tmp_dir = out_png.parent / "_reimp_tiles"
    tmp_dir.mkdir(parents=True, exist_ok=True)

    results = {}
    tiles = []

    fbx_p = Path(args.fbx)
    t_fbx = tmp_dir / "reimp_fbx.png"
    results["fbx"] = import_and_measure(fbx_p, "FBX LOD0", t_fbx)
    tiles.append((t_fbx, f"Re-import FBX ({results['fbx'].get('triangles', 0)} tris)"))

    if args.lod1 and Path(args.lod1).is_file():
        lod_p = Path(args.lod1)
        t_lod = tmp_dir / "reimp_lod1.png"
        results["lod1"] = import_and_measure(lod_p, "FBX LOD1", t_lod)
        tiles.append((t_lod, f"Re-import LOD1 ({results['lod1'].get('triangles', 0)} tris)"))

    glb_p = Path(args.glb)
    t_glb = tmp_dir / "reimp_glb.png"
    results["glb"] = import_and_measure(glb_p, "GLB", t_glb)
    tiles.append((t_glb, f"Re-import GLB ({results['glb'].get('triangles', 0)} tris)"))

    _compose_grid(tiles, out_png, cols=len(tiles), header=f"{args.prop_id} | Independent Fresh-Process Re-Import Comparison")

    out_json = Path(args.out_json)
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
