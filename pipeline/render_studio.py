"""Cycles OptiX studio preview & adversarial-review evidence renderer.

Produces:
  1) Site editorial previews (WebP): hero, front, back, side, top, closeup
  2) Adversarial review evidence pack (PNG):
     - 01_hero_blind.png
     - 02_multiview_sheet.png (Front, Back, Left, Right, Top, Bottom-3/4 + mm/px + scale caption)
     - 03_clay_wire_sheet.png (Clay untextured, Wireframe overlay, UV Checker, Face Orientation/Normals)
     - 04_closeup_joints.png  (4 macro closeups: ground contact z=0 + prop-specific joinery/details)
     - 05_cross_section.png   (True geometric bisect cutaway along X=0 & Y=0 with solid cut-face cap)
     - contact_sheet.webp     (Compact review summary sheet for git archive)
"""
from __future__ import annotations

import math
from pathlib import Path
from typing import Sequence

import bmesh
import bpy
from mathutils import Vector
from PIL import Image, ImageDraw, ImageFont

from pipeline.craft_lib import get_world_bbox
from pipeline.pbr_materials import configure_cycles_gpu


def _load_font(size: int = 16):
    for candidate in (
        "C:/Windows/Fonts/consola.ttf",
        "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ):
        if Path(candidate).is_file():
            try:
                return ImageFont.truetype(candidate, size)
            except OSError:
                pass
    return ImageFont.load_default()


def _setup_studio_world(scene: bpy.types.Scene, bg_rgb: tuple[float, float, float] = (0.86, 0.85, 0.82),
                        strength: float = 0.72) -> None:
    world = bpy.data.worlds.new("StudioWorld")
    scene.world = world
    world.use_nodes = True
    nt = world.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")
    bg_cam = nt.nodes.new("ShaderNodeBackground")
    bg_cam.inputs["Color"].default_value = (*bg_rgb, 1.0)
    bg_cam.inputs["Strength"].default_value = 1.0

    # Warm-cool soft studio lighting environment (gradient sky) for lighting/reflections
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs["Vector"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.25
    ramp.color_ramp.elements[0].color = (0.42, 0.41, 0.40, 1.0)
    ramp.color_ramp.elements[1].position = 0.85
    ramp.color_ramp.elements[1].color = (0.98, 0.96, 0.93, 1.0)
    nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])

    bg_env = nt.nodes.new("ShaderNodeBackground")
    nt.links.new(ramp.outputs["Color"], bg_env.inputs["Color"])
    bg_env.inputs["Strength"].default_value = strength

    lp = nt.nodes.new("ShaderNodeLightPath")
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs["Fac"])
    nt.links.new(bg_env.outputs["Background"], mix.inputs[1])
    nt.links.new(bg_cam.outputs["Background"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])


def _setup_studio_lights_and_floor(
    scene: bpy.types.Scene,
    center: Vector,
    radius: float,
    floor_color: tuple[float, float, float] = (0.82, 0.81, 0.78),
    add_floor: bool = True,
) -> list[bpy.types.Object]:
    created: list[bpy.types.Object] = []
    d = max(0.35, radius * 3.2)

    def add_area(name: str, offset: tuple[float, float, float], energy: float,
                 size: float, color: tuple[float, float, float]) -> bpy.types.Object:
        ldata = bpy.data.lights.new(name, type="AREA")
        ldata.energy = energy * (d * d)
        ldata.size = size * d
        ldata.color = color
        lobj = bpy.data.objects.new(name, ldata)
        scene.collection.objects.link(lobj)
        lobj.location = center + Vector(offset) * d
        direction = center - lobj.location
        lobj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
        created.append(lobj)
        return lobj

    # 3-point editorial museum lighting: crisp warm key, subtle cool fill, sculptural rim
    add_area("KeyLight", (0.95, -1.05, 1.15), energy=3.8, size=0.72, color=(1.0, 0.965, 0.91))
    add_area("FillLight", (-1.15, -0.75, 0.68), energy=0.72, size=1.15, color=(0.88, 0.93, 1.0))
    add_area("RimLight", (-0.35, 1.18, 0.95), energy=2.1, size=0.58, color=(1.0, 0.99, 0.96))

    if add_floor:
        # Subtle seamless studio floor at exact z = 0.0 (shadow catcher / neutral matte plinth)
        bm = bmesh.new()
        r_fl = max(3.0, radius * 14.0)
        bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=r_fl)
        mesh = bpy.data.meshes.new("StudioFloor_Mesh")
        bm.to_mesh(mesh)
        bm.free()
        fl = bpy.data.objects.new("StudioFloor", mesh)
        fl.location = (center.x, center.y, -0.0002)
        scene.collection.objects.link(fl)
        mat = bpy.data.materials.new("StudioFloor_Mat")
        mat.use_nodes = True
        bsdf = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        bsdf.inputs["Base Color"].default_value = (*floor_color, 1.0)
        bsdf.inputs["Roughness"].default_value = 0.92
        fl.data.materials.append(mat)
        fl.is_shadow_catcher = False
        created.append(fl)

    return created


def _make_camera(scene: bpy.types.Scene, name: str = "StudioCam") -> bpy.types.Object:
    cdata = bpy.data.cameras.new(name)
    cobj = bpy.data.objects.new(name, cdata)
    scene.collection.objects.link(cobj)
    scene.camera = cobj
    return cobj


def _aim_camera(cam: bpy.types.Object, location: Vector, target: Vector,
                lens: float = 55.0, ortho_scale: float | None = None) -> None:
    cam.location = location
    direction = target - location
    cam.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    if ortho_scale is not None:
        cam.data.type = "ORTHO"
        cam.data.ortho_scale = ortho_scale
    else:
        cam.data.type = "PERSP"
        cam.data.lens = lens
    cam.data.clip_start = 0.005
    cam.data.clip_end = 100.0


def _render_to(scene: bpy.types.Scene, path: Path, width: int, height: int, samples: int = 24) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    scene.render.resolution_x = width
    scene.render.resolution_y = height
    scene.render.resolution_percentage = 100
    scene.cycles.samples = samples
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.03
    scene.cycles.max_bounces = 4
    scene.cycles.diffuse_bounces = 2
    scene.cycles.glossy_bounces = 2
    scene.cycles.transmission_bounces = 4
    scene.cycles.use_denoising = True
    try:
        scene.cycles.denoiser = "OPENIMAGEDENOISE"
        if hasattr(scene.cycles, "denoising_use_gpu"):
            scene.cycles.denoising_use_gpu = False
    except Exception:
        pass
    vts = [i.identifier for i in scene.view_settings.bl_rna.properties["view_transform"].enum_items]
    scene.view_settings.view_transform = "AgX" if "AgX" in vts else "Filmic"
    if scene.view_settings.view_transform == "AgX":
        try:
            scene.view_settings.look = "AgX - Medium High Contrast"
        except Exception:
            pass
    scene.view_settings.exposure = 0.30
    ext = path.suffix.lower()
    if ext == ".webp":
        scene.render.image_settings.file_format = "WEBP"
        scene.render.image_settings.quality = 88
    else:
        scene.render.image_settings.file_format = "PNG"
        scene.render.image_settings.color_mode = "RGB"
    scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)


def _compose_grid(tiles: list[tuple[Path, str]], out_path: Path, cols: int,
                  header: str = "", bg=(242, 240, 236)) -> None:
    imgs = [(Image.open(p).convert("RGB"), label) for p, label in tiles if p.is_file()]
    if not imgs:
        return
    tw, th = imgs[0][0].size
    rows = math.ceil(len(imgs) / cols)
    pad = 12
    lbl_h = 26
    hdr_h = 38 if header else 0
    W = cols * tw + (cols + 1) * pad
    H = hdr_h + rows * (th + lbl_h) + (rows + 1) * pad
    canvas = Image.new("RGB", (W, H), bg)
    draw = ImageDraw.Draw(canvas)
    f_hdr = _load_font(17)
    f_lbl = _load_font(14)

    if header:
        draw.rectangle([(0, 0), (W, hdr_h)], fill=(24, 24, 24))
        draw.text((pad, 9), header, fill=(245, 243, 238), font=f_hdr)

    for idx, (im, label) in enumerate(imgs):
        r = idx // cols
        c = idx % cols
        x0 = pad + c * (tw + pad)
        y0 = hdr_h + pad + r * (th + lbl_h + pad)
        if im.size != (tw, th):
            im = im.resize((tw, th), Image.Resampling.LANCZOS)
        canvas.paste(im, (x0, y0))
        draw.rectangle([(x0, y0 + th), (x0 + tw, y0 + th + lbl_h)], fill=(32, 32, 32))
        draw.text((x0 + 8, y0 + th + 5), label, fill=(240, 238, 234), font=f_lbl)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    if out_path.suffix.lower() == ".webp":
        canvas.save(out_path, format="WEBP", quality=84, method=4)
    else:
        canvas.save(out_path, format="PNG", optimize=True)


def _create_override_materials() -> dict[str, bpy.types.Material]:
    mats = {}

    # 1. Neutral clay
    m_clay = bpy.data.materials.new("__OVR_Clay__")
    m_clay.use_nodes = True
    bsdf = next(n for n in m_clay.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Base Color"].default_value = (0.64, 0.63, 0.61, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.55
    mats["clay"] = m_clay

    # 2. Wireframe overlay
    m_wire = bpy.data.materials.new("__OVR_Wire__")
    m_wire.use_nodes = True
    nt = m_wire.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    wf = nt.nodes.new("ShaderNodeWireframe")
    wf.use_pixel_size = True
    wf.inputs["Size"].default_value = 1.15
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.inputs["A"].default_value = (0.78, 0.77, 0.75, 1.0)
    mix.inputs["B"].default_value = (0.06, 0.08, 0.12, 1.0)
    nt.links.new(wf.outputs["Fac"], mix.inputs["Factor"])
    nt.links.new(mix.outputs["Result"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.72
    mats["wire"] = m_wire

    # 3. UV Checker
    m_uv = bpy.data.materials.new("__OVR_UV__")
    m_uv.use_nodes = True
    nt = m_uv.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    chk = nt.nodes.new("ShaderNodeTexChecker")
    chk.inputs["Scale"].default_value = 16.0
    chk.inputs["Color1"].default_value = (0.14, 0.42, 0.72, 1.0)
    chk.inputs["Color2"].default_value = (0.90, 0.88, 0.82, 1.0)
    nt.links.new(tc.outputs["UV"], chk.inputs["Vector"])
    nt.links.new(chk.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.55
    mats["uv"] = m_uv

    # 4. Backface / Normal Orientation check (blue = outward front, bright red = inverted back!)
    m_norm = bpy.data.materials.new("__OVR_Backface__")
    m_norm.use_nodes = True
    nt = m_norm.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    geom = nt.nodes.new("ShaderNodeNewGeometry")
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.inputs["A"].default_value = (0.20, 0.48, 0.84, 1.0)  # Front = Blue
    mix.inputs["B"].default_value = (0.95, 0.12, 0.10, 1.0)  # Back = Red (defect if visible!)
    nt.links.new(geom.outputs["Backfacing"], mix.inputs["Factor"])
    nt.links.new(mix.outputs["Result"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.50
    mats["backface"] = m_norm

    # 5. Cut-cap highlight for cross-sections (bright vermilion)
    m_cap = bpy.data.materials.new("__OVR_CutCap__")
    m_cap.use_nodes = True
    bsdf = next(n for n in m_cap.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Base Color"].default_value = (0.88, 0.24, 0.12, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.65
    mats["cut_cap"] = m_cap

    return mats


def _build_bisected_copies(
    src_objs: Sequence[bpy.types.Object],
    plane_co: tuple[float, float, float],
    plane_no: tuple[float, float, float],
    cap_mat: bpy.types.Material,
) -> list[bpy.types.Object]:
    """Create non-destructive bisected copies with filled cut caps to inspect internal joinery & wall thickness."""
    copies: list[bpy.types.Object] = []
    scene = bpy.context.scene
    pco = Vector(plane_co)
    pno = Vector(plane_no).normalized()

    for src in src_objs:
        if src.type != "MESH" or not src.data.polygons:
            continue
        bm = bmesh.new()
        bm.from_mesh(src.data)
        bmesh.ops.transform(bm, matrix=src.matrix_world, verts=bm.verts)
        geom = list(bm.verts) + list(bm.edges) + list(bm.faces)
        res = bmesh.ops.bisect_plane(
            bm,
            geom=geom,
            dist=1e-5,
            plane_co=pco,
            plane_no=pno,
            clear_outer=True,
            clear_inner=False,
        )
        # Try to fill cut boundary loops with cut-cap material index 1
        cut_edges = [g for g in res.get("geom_cut", []) if isinstance(g, bmesh.types.BMEdge)]
        new_faces = []
        if cut_edges:
            try:
                fill_res = bmesh.ops.contextual_create(bm, geom=cut_edges)
                new_faces = [f for f in fill_res.get("faces", []) if isinstance(f, bmesh.types.BMFace)]
            except Exception:
                new_faces = []

        if len(bm.faces) == 0:
            bm.free()
            continue

        # Assign material index 0 to original, 1 to cut cap
        for f in bm.faces:
            f.material_index = 0
        for f in new_faces:
            if f.is_valid:
                f.material_index = 1

        mesh = bpy.data.meshes.new(f"__SECT_{src.name}")
        bm.to_mesh(mesh)
        bm.free()
        mesh.update()

        obj = bpy.data.objects.new(f"__SECT_{src.name}", mesh)
        scene.collection.objects.link(obj)
        orig_mat = src.data.materials[0] if len(src.data.materials) > 0 else None
        obj.data.materials.append(orig_mat)
        obj.data.materials.append(cap_mat)
        copies.append(obj)

    return copies


def render_prop_showcase_and_evidence(
    prop_objs: Sequence[bpy.types.Object],
    prop_id: str,
    preview_dir: Path,
    evidence_dir: Path,
    review_contact_path: Path,
    closeup_targets: Sequence[tuple[str, tuple[float, float, float], tuple[float, float, float]]] | None = None,
    cross_sections: Sequence[tuple[str, str, float]] | None = None,
    backdrop: tuple[float, float, float] | None = None,
    reflection_card: bool = False,
) -> dict[str, str]:
    """Render both WebP showcase previews and full PNG adversarial-review evidence pack."""
    configure_cycles_gpu()
    scene = bpy.context.scene
    mins, maxs = get_world_bbox(prop_objs)
    size = maxs - mins
    center = (mins + maxs) * 0.5
    max_dim = max(size.x, size.y, size.z, 0.05)
    radius = max(0.04, size.length * 0.5)

    # Choose clean warm architectural alabaster studio backdrop
    _setup_studio_world(scene, bg_rgb=backdrop or (0.94, 0.93, 0.90), strength=0.65)
    studio_objs = _setup_studio_lights_and_floor(scene, center, radius, floor_color=backdrop or (0.90, 0.89, 0.86), add_floor=True)
    if backdrop:
        bpy.data.objects["StudioFloor"].scale.xy = (8, 8)
    cam = _make_camera(scene, "StudioCam")

    tmp_dir = evidence_dir / "_tiles"
    tmp_dir.mkdir(parents=True, exist_ok=True)
    preview_dir.mkdir(parents=True, exist_ok=True)

    # Frustum-fit distance for 55mm lens (vFOV ~ 24.6 deg) with generous top/bottom gallery margin
    dist = max(0.28, radius * 4.35, max_dim * 2.80)
    ortho_sc = max_dim * 1.42

    # 1. Hero 3/4 view (Blender front is -Y, so hero sits at +X, -Y, +Z)
    hero_loc = center + Vector((0.72, -0.88, 0.42)).normalized() * dist
    _aim_camera(cam, hero_loc, center, lens=55.0)
    hero_webp = preview_dir / "hero.webp"
    if reflection_card:
        # A long softbox reflected by a front-facing mirror. Keep the neutral inspection views unchanged.
        light = bpy.data.lights.new("ReflectionCard", type="AREA")
        light.shape = "RECTANGLE"
        light.size, light.size_y = radius*.94, radius*2.4
        light.energy = radius**2*14
        light.color = (.88, .94, 1.0)
        card = bpy.data.objects.new("ReflectionCard", light)
        scene.collection.objects.link(card)
        card.location = center + Vector((-1.57, -1.72, -.14))*radius
        card.rotation_euler = (math.pi/2, -.35, 0)
        card.visible_diffuse = False
    _render_to(scene, hero_webp, 960, 720, samples=32)
    if reflection_card:
        bpy.data.objects.remove(card, do_unlink=True)
        bpy.data.lights.remove(light)
    hero_png = evidence_dir / "01_hero_blind.png"
    Image.open(hero_webp).convert("RGB").save(hero_png, format="PNG", optimize=True)

    # 2. Site Multi-Angle Previews + 6-View Evidence Sheet
    views = [
        ("front", Vector((0.0, -1.0, 0.0)), "Front (-Y / Unity +Z)", preview_dir / "front.webp"),
        ("back", Vector((0.0, 1.0, 0.0)), "Back (+Y)", preview_dir / "back.webp"),
        ("right", Vector((1.0, 0.0, 0.0)), "Right (+X)", preview_dir / "side.webp"),
        ("left", Vector((-1.0, 0.0, 0.0)), "Left (-X)", None),
        ("top", Vector((0.0, -0.02, 1.0)).normalized(), "Top (+Z)", preview_dir / "top.webp"),
        ("low34", Vector((-0.65, -0.70, -0.62)).normalized(), "Underside 3/4", None),
    ]
    mv_tiles: list[tuple[Path, str]] = []
    mm_per_px = (ortho_sc * 1000.0) / 480.0
    for key, dir_v, label, site_out in views:
        fl_obj = bpy.data.objects.get("StudioFloor")
        if fl_obj:
            fl_obj.hide_render = (key == "low34")
        if key == "low34":
            _aim_camera(cam, center + dir_v * (dist * 1.05), center, lens=50.0)
            tile_label = f"{label} (floor hidden)"
        else:
            _aim_camera(cam, center + dir_v * (max_dim * 3.0), center, ortho_scale=ortho_sc)
            tile_label = f"{label} ({mm_per_px:.2f} mm/px)"
        tile_path = tmp_dir / f"mv_{key}.png"
        _render_to(scene, tile_path, 480, 480, samples=16)
        mv_tiles.append((tile_path, tile_label))
        if site_out is not None:
            if fl_obj:
                fl_obj.hide_render = False
            if key in ("front", "back", "right"):
                cam_p = center + (dir_v + Vector((0.0, 0.0, 0.16))).normalized() * (dist * 1.02)
                _aim_camera(cam, cam_p, center, lens=55.0)
            else:
                _aim_camera(cam, center + Vector((0.0, -0.25, 1.0)).normalized() * (dist * 1.05), center, lens=55.0)
            _render_to(scene, site_out, 640, 480, samples=20)

    fl_obj = bpy.data.objects.get("StudioFloor")
    if fl_obj:
        fl_obj.hide_render = False

    hdr_mv = (
        f"{prop_id} | Size: {size.x*1000:.0f}x{size.y*1000:.0f}x{size.z*1000:.0f} mm | "
        f"min_z={mins.z*1000:.2f}mm | Studio floor at z=-0.2mm (unsuitable alone for contact; see closeup)"
    )
    mv_sheet = evidence_dir / "02_multiview_sheet.png"
    _compose_grid(mv_tiles, mv_sheet, cols=3, header=hdr_mv)

    # 3. Clay, Wireframe, UV Checker, Backface/Normal Sheet
    ovr_mats = _create_override_materials()
    saved_mats = {o.name: list(o.data.materials) for o in prop_objs}
    diag_tiles: list[tuple[Path, str]] = []
    _aim_camera(cam, hero_loc, center, lens=55.0)
    for key, label in (
        ("clay", "Untextured Clay (Silhouette & Shading)"),
        ("wire", "Wireframe Overlay (Topology)"),
        ("uv", "UV0 Checker (Stretch & Seams)"),
        ("backface", "Normals (Blue=Out, Red=INVERTED)"),
    ):
        for o in prop_objs:
            o.data.materials.clear()
            o.data.materials.append(ovr_mats[key])
        tp = tmp_dir / f"diag_{key}.png"
        _render_to(scene, tp, 520, 390, samples=14)
        diag_tiles.append((tp, label))

    # Restore original materials
    for o in prop_objs:
        o.data.materials.clear()
        for m in saved_mats[o.name]:
            o.data.materials.append(m)

    diag_sheet = evidence_dir / "03_clay_wire_sheet.png"
    _compose_grid(diag_tiles, diag_sheet, cols=2, header=f"{prop_id} | Geometry, Topology, UV0 & Normal Verification")

    # 4. Macro Close-ups (Ground contact z=0 + custom joinery/detail targets)
    targets = list(closeup_targets or [])
    # Always ensure exact base/ground contact closeup is included!
    base_target = (
        "base-ground-contact",
        (center.x, mins.y + size.y * 0.25, mins.z + min(0.06, size.z * 0.12)),
        (size.x * 0.65, -max(0.18, max_dim * 0.95), min(0.10, size.z * 0.22) + 0.02),
    )
    if not any("ground" in t[0].lower() or "base" in t[0].lower() for t in targets):
        targets.insert(0, base_target)
    # Fill up to 4 informative macro targets if fewer supplied
    defaults = [
        ("upper-detail-front", (center.x, center.y, mins.z + size.z * 0.72), (max_dim * 0.62, -max_dim * 0.78, max_dim * 0.25)),
        ("side-joint-macro", (mins.x + size.x * 0.78, center.y, center.z), (max_dim * 0.85, -max_dim * 0.55, max_dim * 0.18)),
        ("rear-detail-macro", (center.x, maxs.y - size.y * 0.25, center.z + size.z * 0.12), (-max_dim * 0.55, max_dim * 0.88, max_dim * 0.28)),
    ]
    for d_t in defaults:
        if len(targets) >= 4:
            break
        targets.append(d_t)
    targets = targets[:4]

    cu_tiles: list[tuple[Path, str]] = []
    for idx, (lbl, tgt, offset) in enumerate(targets):
        t_v = Vector(tgt)
        c_v = t_v + Vector(offset)
        if fl_obj:
            fl_obj.hide_render = c_v.z < fl_obj.location.z
        _aim_camera(cam, c_v, t_v, lens=85.0)
        tp = tmp_dir / f"cu_{idx:02d}.png"
        _render_to(scene, tp, 640, 480, samples=24)
        cu_tiles.append((tp, f"Macro {idx+1}: {lbl}"))
        if idx == min(1, len(targets) - 1):
            Image.open(tp).convert("RGB").save(preview_dir / "closeup.webp", format="WEBP", quality=88, method=4)

    if fl_obj:
        fl_obj.hide_render = False
    cu_sheet = evidence_dir / "04_closeup_joints.png"
    _compose_grid(cu_tiles, cu_sheet, cols=2, header=f"{prop_id} | Macro Close-Up Inspection (Ground Contact & Joints)")

    # 5. True Cross-Section Structural Cutaway (X=0 and Y=0 planes)
    sections = list(cross_sections or [("Cut Y=0 (Front Section)", "Y", 0.0), ("Cut X=0 (Side Section)", "X", 0.0)])
    sect_tiles: list[tuple[Path, str]] = []
    for o in prop_objs:
        o.hide_render = True

    for idx, (lbl, axis, pos_val) in enumerate(sections[:2]):
        if axis.upper() == "Y":
            pco = (0.0, pos_val, 0.0)
            pno = (0.0, -1.0, 0.0)  # Cut away front (-Y) half to reveal interior!
            cam_dir = Vector((0.18, -1.0, 0.15)).normalized()
        elif axis.upper() == "X":
            pco = (pos_val, 0.0, 0.0)
            pno = (1.0, 0.0, 0.0)   # Cut away right (+X) half!
            cam_dir = Vector((1.0, -0.20, 0.15)).normalized()
        else:
            pco = (0.0, 0.0, pos_val)
            pno = (0.0, 0.0, 1.0)
            cam_dir = Vector((0.15, -0.25, 1.0)).normalized()

        cut_objs = _build_bisected_copies(prop_objs, pco, pno, ovr_mats["cut_cap"])
        _aim_camera(cam, center + cam_dir * (dist * 0.92), center, lens=55.0)
        tp = tmp_dir / f"sect_{idx:02d}.png"
        _render_to(scene, tp, 560, 480, samples=20)
        sect_tiles.append((tp, f"Section: {lbl} (Orange = Cut Solid)"))
        for co in cut_objs:
            bpy.data.objects.remove(co, do_unlink=True)

    for o in prop_objs:
        o.hide_render = False

    sect_sheet = evidence_dir / "05_cross_section.png"
    _compose_grid(sect_tiles, sect_sheet, cols=2, header=f"{prop_id} | Structural Cross-Section (Wall Thickness, Joinery & Cavities)")

    # Compact contact sheet committed into reviews/<id>/contact_sheet.webp
    _compose_grid(
        [
            (hero_png, "Hero 3/4"),
            (tmp_dir / "mv_front.png", "Front Ortho"),
            (tmp_dir / "diag_clay.png", "Clay"),
            (tmp_dir / "diag_wire.png", "Wireframe"),
            (tmp_dir / "cu_00.png", "Ground / Macro 1"),
            (tmp_dir / "sect_00.png", "Cross-Section"),
        ],
        review_contact_path,
        cols=3,
        header=f"{prop_id} | QA Summary Sheet ({size.x*1000:.0f}x{size.y*1000:.0f}x{size.z*1000:.0f} mm)",
    )

    # Clean up studio helper objects so saved scene stays pure
    for so in studio_objs + [cam]:
        if so.name in bpy.data.objects:
            bpy.data.objects.remove(so, do_unlink=True)

    return {
        "hero_webp": str(hero_webp),
        "hero_blind": str(hero_png),
        "multiview_sheet": str(mv_sheet),
        "clay_wire_sheet": str(diag_sheet),
        "closeup_joints": str(cu_sheet),
        "cross_section": str(sect_sheet),
        "review_contact_sheet": str(review_contact_path),
    }
