"""Master Prop Builder, PBR Baker, Exporter, Deterministic Validator & Evidence Renderer.

Usage:
  & "C:\\Program Files\\Blender Foundation\\Blender 4.5\\blender.exe" `
    --background --factory-startup --python-exit-code 1 `
    --python pipeline/build_prop.py -- --script scripts/props/furniture/oak-cafe-chair.py --round 1
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import math
import site
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

_user_site = site.getusersitepackages()
if _user_site and _user_site not in sys.path:
    sys.path.append(_user_site)

import bmesh
import bpy
from mathutils import Vector

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from pipeline.craft_lib import (
    clear_scene,
    count_triangles,
    ensure_collection,
    generate_collider,
    generate_lod1,
    get_world_bbox,
    normalize_prop,
    unwrap_prop_uvs,
)
from pipeline.gpu_lock import acquire_gpu_slot
from pipeline.pbr_materials import bake_prop_pbr
from pipeline.render_studio import render_prop_showcase_and_evidence


BUDGET_LIMITS = {
    "small": (150, 2000),
    "medium": (400, 5000),
    "furniture": (600, 8000),
    "large": (1000, 15000),
}


def parse_args() -> argparse.Namespace:
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--script", required=True, help="Path to prop generator script")
    p.add_argument("--round", type=int, default=1, help="Review round number for evidence directory")
    p.add_argument("--skip-reimport", action="store_true")
    return p.parse_args(argv)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _convex_hull_2d(pts: list[tuple[float, float]]) -> list[tuple[float, float]]:
    pts = sorted(set((round(x, 5), round(y, 5)) for x, y in pts))
    if len(pts) <= 2:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower: list[tuple[float, float]] = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper: list[tuple[float, float]] = []
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def _point_in_hull_margin(pt: tuple[float, float], hull: list[tuple[float, float]]) -> float:
    """Signed minimum distance from pt to convex hull boundary (>0 inside, <0 outside)."""
    if len(hull) < 3:
        return -1.0
    min_d = 1e9
    n = len(hull)
    for i in range(n):
        a = hull[i]
        b = hull[(i + 1) % n]
        ex, ey = b[0] - a[0], b[1] - a[1]
        elen = math.hypot(ex, ey)
        if elen < 1e-8:
            continue
        # Left normal (inward for CCW hull)
        nx, ny = -ey / elen, ex / elen
        d = (pt[0] - a[0]) * nx + (pt[1] - a[1]) * ny
        min_d = min(min_d, d)
    return min_d


def compute_detailed_metrics(objs: list[bpy.types.Object], meta: dict[str, Any]) -> dict[str, Any]:
    deps = bpy.context.evaluated_depsgraph_get()
    mins, maxs = get_world_bbox(objs)
    size = maxs - mins

    total_verts = 0
    total_polys = 0
    total_tris = 0
    invalid_verts = 0
    degenerate_faces = 0
    zero_edges = 0
    non_manifold_edges = 0
    boundary_edges = 0
    loose_verts = 0
    missing_mat_faces = 0
    uv_layers_min = 99
    parts_summary = []

    # Approximate COM (area-weighted vertex average) and ground contact support polygon
    com_sum = Vector((0.0, 0.0, 0.0))
    com_weight = 0.0
    contact_pts: list[tuple[float, float]] = []
    contact_thresh = mins.z + max(0.003, size.z * 0.008)

    for o in objs:
        ev = o.evaluated_get(deps)
        mesh = ev.to_mesh()
        try:
            mesh.calc_loop_triangles()
            bm = bmesh.new()
            bm.from_mesh(mesh)
            bm.verts.ensure_lookup_table()
            bm.edges.ensure_lookup_table()
            bm.faces.ensure_lookup_table()

            v_inv = sum(1 for v in mesh.vertices if not all(math.isfinite(c) for c in v.co))
            d_f = sum(1 for f in bm.faces if f.calc_area() <= 1e-10)
            z_e = sum(1 for e in bm.edges if e.calc_length() <= 1e-8)
            nm_e = sum(1 for e in bm.edges if not e.is_manifold and not e.is_boundary)
            b_e = sum(1 for e in bm.edges if e.is_boundary)
            l_v = sum(1 for v in bm.verts if not v.link_edges)

            for f in bm.faces:
                a = f.calc_area()
                c = o.matrix_world @ f.calc_center_median()
                com_sum += c * a
                com_weight += a
            for v in bm.verts:
                w = o.matrix_world @ v.co
                if w.z <= contact_thresh:
                    contact_pts.append((w.x, w.y))

            bm.free()

            slots = [s.material.name if s.material else None for s in o.material_slots]
            m_miss = sum(1 for p in mesh.polygons if p.material_index >= len(slots) or slots[p.material_index] is None)
            smooth_p = sum(1 for p in mesh.polygons if p.use_smooth)
            o_verts = len(mesh.vertices)
            o_polys = len(mesh.polygons)
            o_tris = len(mesh.loop_triangles)
            o_uvs = len(mesh.uv_layers)

            total_verts += o_verts
            total_polys += o_polys
            total_tris += o_tris
            invalid_verts += v_inv
            degenerate_faces += d_f
            zero_edges += z_e
            non_manifold_edges += nm_e
            boundary_edges += b_e
            loose_verts += l_v
            missing_mat_faces += m_miss
            uv_layers_min = min(uv_layers_min, o_uvs)
        finally:
            ev.to_mesh_clear()

        ob_min, ob_max = get_world_bbox([o])
        parts_summary.append({
            "name": o.name,
            "triangles": o_tris,
            "vertices": o_verts,
            "uv_layers": o_uvs,
            "smooth_ratio": round(smooth_p / max(1, o_polys), 4),
            "materials": [s for s in slots if s],
            "bbox_min_m": [round(float(x), 4) for x in ob_min],
            "bbox_max_m": [round(float(x), 4) for x in ob_max],
        })

    com = (com_sum / com_weight) if com_weight > 1e-8 else (mins + maxs) * 0.5
    hull = _convex_hull_2d(contact_pts)
    stability_margin_m = _point_in_hull_margin((com.x, com.y), hull)

    tier = meta.get("budget_tier", "small")
    min_t, max_t = BUDGET_LIMITS.get(tier, (150, 2000))
    within_budget = (total_tris <= max_t)
    grounded_ok = abs(mins.z) <= 0.001
    centered_ok = abs((mins.x + maxs.x) * 0.5) <= 0.002 and abs((mins.y + maxs.y) * 0.5) <= 0.002
    wall_mounted = bool(meta.get("wall_mounted", False))
    stable_ok = wall_mounted or (stability_margin_m >= -0.005)

    hard_gate_errors = []
    if total_tris == 0:
        hard_gate_errors.append("Empty mesh (0 triangles)")
    if invalid_verts > 0:
        hard_gate_errors.append(f"{invalid_verts} non-finite vertices")
    if missing_mat_faces > 0:
        hard_gate_errors.append(f"{missing_mat_faces} faces missing material")
    if uv_layers_min < 1:
        hard_gate_errors.append("Missing UV0 layer")
    if not within_budget:
        hard_gate_errors.append(f"Triangles {total_tris} exceeds {tier} budget ceiling {max_t}")
    if not grounded_ok:
        hard_gate_errors.append(f"Not grounded at z=0 (min_z={mins.z:.5f}m)")
    if not centered_ok:
        hard_gate_errors.append("Not centered at X=0, Y=0")

    return {
        "prop_id": meta["id"],
        "budget_tier": tier,
        "budget_range_tris": [min_t, max_t],
        "triangles": total_tris,
        "polygons": total_polys,
        "vertices": total_verts,
        "invalid_vertices": invalid_verts,
        "degenerate_faces": degenerate_faces,
        "zero_length_edges": zero_edges,
        "non_manifold_edges": non_manifold_edges,
        "boundary_edges": boundary_edges,
        "loose_vertices": loose_verts,
        "missing_material_faces": missing_mat_faces,
        "uv_layers_min": 0 if uv_layers_min == 99 else uv_layers_min,
        "bbox_min_m": [round(float(x), 5) for x in mins],
        "bbox_max_m": [round(float(x), 5) for x in maxs],
        "dimensions_m": [round(float(x), 5) for x in size],
        "center_of_mass_m": [round(float(x), 5) for x in com],
        "stability_margin_m": round(float(stability_margin_m), 5),
        "wall_mounted": wall_mounted,
        "grounded_ok": grounded_ok,
        "centered_ok": centered_ok,
        "stable_ok": stable_ok,
        "within_budget": within_budget,
        "hard_gate_pass": len(hard_gate_errors) == 0,
        "hard_gate_errors": hard_gate_errors,
        "parts": parts_summary,
    }


def make_export_merged_copy(
    opaque_objs: list[bpy.types.Object],
    glass_objs: list[bpy.types.Object],
    prop_id: str,
    suffix: str = "",
    col: bpy.types.Collection | None = None,
) -> list[bpy.types.Object]:
    """Create 1-draw-call merged copies (1 opaque mesh + optional 1 glass mesh) for optimal Unity/game-engine export."""
    out: list[bpy.types.Object] = []

    def join_group(objs: list[bpy.types.Object], name: str) -> bpy.types.Object | None:
        valid = [o for o in objs if o.type == "MESH" and len(o.data.polygons) > 0]
        if not valid:
            return None
        dups = []
        for o in valid:
            d = o.copy()
            d.data = o.data.copy()
            d.hide_viewport = False
            d.hide_render = True
            (col or bpy.context.scene.collection).objects.link(d)
            dups.append(d)
        bpy.ops.object.select_all(action="DESELECT")
        for d in dups:
            d.select_set(True)
        bpy.context.view_layer.objects.active = dups[0]
        if len(dups) > 1:
            bpy.ops.object.join()
        merged = bpy.context.view_layer.objects.active
        merged.name = name
        merged.data.name = f"{name}_Mesh"
        return merged

    m_op = join_group(opaque_objs, f"{prop_id}{suffix}")
    if m_op:
        out.append(m_op)
    m_gl = join_group(glass_objs, f"{prop_id}_Glass{suffix}")
    if m_gl:
        out.append(m_gl)
    return out


def export_selected_fbx(objs: list[bpy.types.Object], out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.hide_viewport = False
        o.hide_set(False)
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.export_scene.fbx(
        filepath=str(out_path),
        use_selection=True,
        global_scale=1.0,
        apply_unit_scale=True,
        apply_scale_options="FBX_SCALE_ALL",
        use_space_transform=True,
        bake_space_transform=True,
        object_types={"MESH"},
        use_mesh_modifiers=True,
        mesh_smooth_type="FACE",
        use_tspace=True,
        axis_forward="-Z",
        axis_up="Y",
        path_mode="RELATIVE",
        embed_textures=False,
        bake_anim=False,
    )


def export_selected_glb(objs: list[bpy.types.Object], out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.hide_viewport = False
        o.hide_set(False)
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.export_scene.gltf(
        filepath=str(out_path),
        export_format="GLB",
        use_selection=True,
        export_yup=True,
        export_apply=True,
        export_texcoords=True,
        export_normals=True,
        export_tangents=True,
        export_materials="EXPORT",
        export_image_format="AUTO",
        export_animations=False,
    )


def write_prop_docs(asset_dir: Path, meta: dict[str, Any], metrics: dict[str, Any], has_lod1: bool, has_emission: bool) -> None:
    dims = metrics["dimensions_m"]
    readme = f"""# {meta['name_en']} ({meta['name_ja']})

- **License**: CC0 1.0 Universal (Public Domain) — Commercial use OK, modification OK, no attribution required.
- **Category**: {meta['category']}
- **Dimensions**: {dims[0]:.3f} m (W) x {dims[1]:.3f} m (D) x {dims[2]:.3f} m (H)
- **Triangles (LOD0)**: {metrics['triangles']:,} tris
- **Origin / Pivot**: Bottom-center (0, 0, 0) — drop directly onto floors/tables
- **Scale & Axis**: 1.0 meter scale, Unity Y-up, +Z forward

## Unity Quick Setup

### Option A: Ready-to-Use UnityPackage (Recommended)
1. Drag `{meta['id']}.unitypackage` into your Unity 2022.3+ project.
2. Drag the Prefab from `Assets/CC0Props/{meta['category']}/{meta['id']}/` directly into your scene.
   - Standard PBR Material, Normal Map, MetallicSmoothness, AO, Collider, and LODGroup are pre-configured.

### Option B: Manual FBX + PBR Setup
1. Import `{meta['id']}.fbx`{f', `{meta["id"]}_lod1.fbx`' if has_lod1 else ''}, `{meta['id']}_collider.fbx`, and `textures/`.
2. Texture import settings:
   - `albedo.png`: sRGB ON
   - `normal.png`: Texture Type = **Normal map**
   - `metallic_smoothness.png`: sRGB **OFF** (RGB = Metallic, Alpha = Smoothness)
   - `ao.png`: sRGB **OFF**
   {"- `emission.png`: sRGB ON" if has_emission else ""}
3. Create a **Standard** (or **URP / HDRP / custom PBR**) material:
   - Albedo -> `albedo.png`
   - Metallic -> `metallic_smoothness.png` (Smoothness Source: Metallic Alpha, Smoothness = 1.0)
   - Normal Map -> `normal.png`
   - Occlusion -> `ao.png`
   {"- Emission -> `emission.png` (enable Emission)" if has_emission else ""}
4. Collider: Attach `{meta['id']}_collider.fbx` as a Convex `MeshCollider` (or add BoxColliders matching its sub-parts) and disable its MeshRenderer.
"""
    (asset_dir / "README_Unity.txt").write_text(readme, encoding="utf-8")
    license_src = REPO_ROOT / "LICENSE"
    if license_src.is_file():
        (asset_dir / "LICENSE_CC0.txt").write_text(license_src.read_text(encoding="utf-8"), encoding="utf-8")


def main() -> int:
    args = parse_args()
    script_path = Path(args.script).resolve()
    spec = importlib.util.spec_from_file_location("prop_module", script_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load prop script: {script_path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    meta: dict[str, Any] = dict(mod.PROP_META)
    prop_id = meta["id"]
    tier_default_res = 2048 if meta.get("budget_tier") in ("furniture", "large") else 1024
    tex_res = int(meta.get("tex_res", tier_default_res))
    if meta.get("budget_tier") in ("furniture", "large") and tex_res < 2048:
        tex_res = 2048

    asset_dir = REPO_ROOT / "assets" / "props" / prop_id
    tex_dir = asset_dir / "textures"
    preview_dir = asset_dir / "previews"
    review_dir = REPO_ROOT / "reviews" / prop_id
    evidence_dir = review_dir / "evidence_raw" / f"r{args.round}"
    blend_dir = REPO_ROOT / ".tmp" / "blends"
    for d in (asset_dir, tex_dir, preview_dir, review_dir, evidence_dir, blend_dir):
        d.mkdir(parents=True, exist_ok=True)

    # 1. Build clean procedural geometry
    clear_scene()
    res = mod.build()
    opaque_objs = list(res.get("objects", []))
    glass_objs = list(res.get("glass_objects", []))
    all_objs = opaque_objs + glass_objs
    if not all_objs:
        raise RuntimeError(f"{prop_id}: build() returned no objects")

    # 2. Normalize bottom-center (0, 0, 0) & apply all transforms/modifiers
    normalize_prop(all_objs, prop_id)

    # 3. Unwrap UV0 (color atlas) + UV1 (lightmap)
    unwrap_prop_uvs(opaque_objs, island_margin=0.014)
    if hasattr(mod, "layout_uv0"):
        mod.layout_uv0(opaque_objs)
    if glass_objs:
        unwrap_prop_uvs(glass_objs, island_margin=0.02)

    # A separate reimport run reserves its own slot after this process exits.
    with acquire_gpu_slot(max_slots=1, with_reimport=not args.skip_reimport):
        baked_maps = bake_prop_pbr(opaque_objs, prop_id, tex_dir, resolution=tex_res,
                                   ao_samples=meta.get("ao_samples", 16))

        # 5. Measure authoritative LOD0 metrics
        metrics = compute_detailed_metrics(all_objs, meta)

        # 6. Generate LOD1 (for props > 1,000 tris) & Collider
        lod_col = ensure_collection("LOD1")
        col_col = ensure_collection("Collider")
        lod1_objs: list[bpy.types.Object] = []
        if metrics["triangles"] > 1000:
            lod1_objs = generate_lod1(all_objs, prop_id, target_ratio=0.45, col=lod_col)
            if hasattr(mod, "layout_lod1_uv0"):
                mod.layout_lod1_uv0(lod1_objs)
            lod1_tris = count_triangles(lod1_objs)
        else:
            lod1_tris = 0

        if hasattr(mod, "build_colliders"):
            collider_objs = mod.build_colliders(col_col)
        else:
            collider_objs = generate_collider(
                all_objs,
                prop_id,
                mode=meta.get("collider_mode", "convex"),
                custom_boxes=res.get("collider_boxes"),
                col=col_col,
            )
        collider_tris = count_triangles(collider_objs)

        # 7. Create 1-draw-call merged copies for FBX/LOD1/GLB export (keeping individual parts intact for cross-section renders!)
        exp_col = ensure_collection("_ExportMerged")
        export_lod0 = make_export_merged_copy(opaque_objs, glass_objs, prop_id, suffix="", col=exp_col)
        export_lod1 = (
            make_export_merged_copy(
                [o for o in lod1_objs if not any(g.name in o.name for g in glass_objs)],
                [o for o in lod1_objs if any(g.name in o.name for g in glass_objs)],
                prop_id,
                suffix="_LOD1",
                col=exp_col,
            )
            if lod1_objs
            else []
        )

        fbx_path = asset_dir / f"{prop_id}.fbx"
        glb_path = asset_dir / f"{prop_id}.glb"
        col_path = asset_dir / f"{prop_id}_collider.fbx"
        lod1_path = asset_dir / f"{prop_id}_lod1.fbx"

        export_selected_fbx(export_lod0, fbx_path)
        export_selected_glb(export_lod0, glb_path)
        export_selected_fbx(collider_objs, col_path)
        if export_lod1:
            export_selected_fbx(export_lod1, lod1_path)
        elif lod1_path.is_file():
            lod1_path.unlink()

        # Clean up temporary merged export copies and hide LOD1/Collider before saving main blend
        for o in export_lod0 + export_lod1:
            bpy.data.objects.remove(o, do_unlink=True)
        for o in lod1_objs + collider_objs:
            o.hide_render = True
            o.hide_viewport = True

        # Save packed editable .blend locally
        bpy.ops.file.pack_all()
        blend_path = blend_dir / f"{prop_id}.blend"
        bpy.ops.wm.save_as_mainfile(filepath=str(blend_path))

        # Remove LOD1/Collider objects before studio rendering so they cannot appear in renders
        for o in lod1_objs + collider_objs:
            bpy.data.objects.remove(o, do_unlink=True)

        # 8. Render Showcase WebPs + Full Adversarial Review Evidence Pack
        render_paths = render_prop_showcase_and_evidence(
            prop_objs=all_objs,
            prop_id=prop_id,
            preview_dir=preview_dir,
            evidence_dir=evidence_dir,
            review_contact_path=review_dir / "contact_sheet.webp",
            closeup_targets=meta.get("closeup_targets"),
            cross_sections=meta.get("cross_sections"),
            backdrop=meta.get("studio_backdrop"),
            reflection_card=meta.get("reflection_card", False),
        )

        # 9. Fresh-process re-import verification (FBX, LOD1, GLB)
        reimp_json = evidence_dir / "reimport_metrics.json"
        reimp_png = evidence_dir / "06_export_reimport_compare.png"
        reimport_data = {}
        if not args.skip_reimport:
            cmd = [
                bpy.app.binary_path,
                "--background", "--factory-startup", "--python-exit-code", "1",
                "--python", str(REPO_ROOT / "pipeline" / "reimport_verify.py"),
                "--",
                "--prop-id", prop_id,
                "--fbx", str(fbx_path),
                "--glb", str(glb_path),
                "--out-json", str(reimp_json),
                "--out-png", str(reimp_png),
            ]
            if lod1_objs:
                cmd.extend(["--lod1", str(lod1_path)])
            proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="ignore")
            if proc.returncode != 0:
                raise RuntimeError(f"Re-import verification failed for {prop_id}:\n{proc.stderr[-1000:]}")
            reimport_data = json.loads(reimp_json.read_text(encoding="utf-8"))

    # 10. Assemble complete metadata + metrics + SHA-256 hashes
    has_emission = "emission" in baked_maps
    write_prop_docs(asset_dir, meta, metrics, has_lod1=bool(lod1_objs), has_emission=has_emission)

    full_metrics = {
        **metrics,
        "built_at_utc": datetime.now(timezone.utc).isoformat(),
        "blender_version": bpy.app.version_string,
        "texture_resolution": tex_res,
        "has_lod1": bool(lod1_objs),
        "lod1_triangles": lod1_tris,
        "collider_triangles": collider_tris,
        "collider_mode": meta.get("collider_mode", "convex"),
        "has_glass": bool(glass_objs),
        "has_emission": has_emission,
        "files": {
            "fbx": {"name": fbx_path.name, "bytes": fbx_path.stat().st_size, "sha256": sha256_file(fbx_path)},
            "glb": {"name": glb_path.name, "bytes": glb_path.stat().st_size, "sha256": sha256_file(glb_path)},
            "collider": {"name": col_path.name, "bytes": col_path.stat().st_size, "sha256": sha256_file(col_path)},
            **({"lod1": {"name": lod1_path.name, "bytes": lod1_path.stat().st_size, "sha256": sha256_file(lod1_path)}} if lod1_objs else {}),
        },
        "textures": {k: {"name": p.name, "bytes": p.stat().st_size} for k, p in baked_maps.items()},
        "reimport": reimport_data,
    }
    (asset_dir / "metrics.json").write_text(json.dumps(full_metrics, indent=2, ensure_ascii=False), encoding="utf-8")

    # Public prop catalog descriptor (meta.json)
    prop_catalog_meta = {
        "id": prop_id,
        "name_ja": meta["name_ja"],
        "name_en": meta["name_en"],
        "category": meta["category"],
        "budget_tier": meta["budget_tier"],
        "tags": meta.get("tags", []),
        "description_ja": meta.get("description_ja", ""),
        "description_en": meta.get("description_en", ""),
        "license": "CC0-1.0",
        "triangles": metrics["triangles"],
        "lod1_triangles": lod1_tris,
        "collider_triangles": collider_tris,
        "dimensions_m": metrics["dimensions_m"],
        "texture_resolution": tex_res,
        "has_lod1": bool(lod1_objs),
        "has_glass": bool(glass_objs),
        "has_emission": has_emission,
        "formats": ["fbx", "glb", "collider"] + (["lod1"] if lod1_objs else []),
        "pbr_maps": sorted(baked_maps.keys()),
        "script_path": script_path.relative_to(REPO_ROOT).as_posix(),
        "hard_gate_pass": metrics["hard_gate_pass"],
    }
    (asset_dir / "meta.json").write_text(json.dumps(prop_catalog_meta, indent=2, ensure_ascii=False), encoding="utf-8")

    print(json.dumps({
        "prop_id": prop_id,
        "triangles": metrics["triangles"],
        "lod1_triangles": lod1_tris,
        "dimensions_m": metrics["dimensions_m"],
        "grounded_ok": metrics["grounded_ok"],
        "stable_ok": metrics["stable_ok"],
        "hard_gate_pass": metrics["hard_gate_pass"],
        "hard_gate_errors": metrics["hard_gate_errors"],
        "evidence_dir": evidence_dir.relative_to(REPO_ROOT).as_posix(),
    }, ensure_ascii=False))
    return 0 if metrics["hard_gate_pass"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
