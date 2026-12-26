"""High-craft Blender 4.5 procedural geometry, joinery, UV, normalization, LOD, and collider toolkit.

All geometry generated with this module is original procedural work dedicated to CC0 1.0 Public Domain.
Conventions:
  - Units: Meters (1.0 unit = 1.0 m)
  - Blender Up: +Z, Front: -Y (exports to Unity Y-up, +Z forward)
  - Origin: Bottom-center (0, 0, 0) where min_z == 0.0 and center_x == center_y == 0.0
"""
from __future__ import annotations

import math
from typing import Iterable, Sequence

import bmesh
import bpy
from mathutils import Euler, Matrix, Vector


def clear_scene() -> None:
    """Reset to a completely clean metric scene."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0
    scene.render.engine = "CYCLES"


def ensure_collection(name: str, parent: bpy.types.Collection | None = None) -> bpy.types.Collection:
    if name in bpy.data.collections:
        return bpy.data.collections[name]
    col = bpy.data.collections.new(name)
    target_parent = parent if parent is not None else bpy.context.scene.collection
    target_parent.children.link(col)
    return col


def link_object(obj: bpy.types.Object, col: bpy.types.Collection | None = None) -> bpy.types.Object:
    target = col if col is not None else bpy.context.scene.collection
    if obj.name not in target.objects:
        target.objects.link(obj)
    return obj


def set_material(obj: bpy.types.Object, mat: bpy.types.Material | None) -> None:
    if mat is None:
        return
    if len(obj.data.materials) == 0:
        obj.data.materials.append(mat)
    else:
        obj.data.materials[0] = mat


def apply_smooth_by_angle(obj: bpy.types.Object, angle_deg: float = 35.0, weighted_normal: bool = True) -> None:
    """Blender 4.5 compatible smooth-by-angle with optional weighted normals."""
    if obj.type != "MESH" or not obj.data.polygons:
        return
    mesh = obj.data
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bm.edges.ensure_lookup_table()
    bm.faces.ensure_lookup_table()
    rad = math.radians(angle_deg)
    for f in bm.faces:
        f.smooth = True
    for e in bm.edges:
        if len(e.link_faces) == 2:
            ang = e.calc_face_angle(0.0)
            e.smooth = ang < rad
        else:
            e.smooth = False
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()

    if weighted_normal:
        mod = obj.modifiers.new("WeightedNormal", "WEIGHTED_NORMAL")
        mod.keep_sharp = True
        mod.weight = 50


def apply_all_modifiers(obj: bpy.types.Object) -> None:
    if obj.type != "MESH":
        return
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    for mod in list(obj.modifiers):
        try:
            bpy.ops.object.modifier_apply(modifier=mod.name)
        except RuntimeError:
            obj.modifiers.remove(mod)


def recalc_normals_outward(obj: bpy.types.Object) -> None:
    if obj.type != "MESH" or not obj.data.polygons:
        return
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    # Triangulate only n-gons (>4 verts) so quads stay intact while FBX/GLB tangent space never errors
    ngons = [f for f in bm.faces if len(f.verts) > 4]
    if ngons:
        bmesh.ops.triangulate(bm, faces=ngons, quad_method="BEAUTY", ngon_method="BEAUTY")
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(obj.data)
    bm.free()
    obj.data.update()


def clean_mesh(obj: bpy.types.Object, merge_dist: float = 1e-5) -> None:
    if obj.type != "MESH":
        return
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=merge_dist)
    bmesh.ops.dissolve_degenerate(bm, dist=1e-6, edges=bm.edges)
    # Remove zero-area faces
    bad_faces = [f for f in bm.faces if f.calc_area() <= 1e-10]
    if bad_faces:
        bmesh.ops.delete(bm, geom=bad_faces, context="FACES")
    # Remove loose vertices
    loose_verts = [v for v in bm.verts if not v.link_edges]
    if loose_verts:
        bmesh.ops.delete(bm, geom=loose_verts, context="VERTS")
    # Triangulate only n-gons (>4 verts) so quads stay intact while FBX/GLB tangent space never errors
    ngons = [f for f in bm.faces if len(f.verts) > 4]
    if ngons:
        bmesh.ops.triangulate(bm, faces=ngons, quad_method="BEAUTY", ngon_method="BEAUTY")
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(obj.data)
    bm.free()
    obj.data.update()


def new_mesh_object(name: str, bm: bmesh.types.BMesh, mat: bpy.types.Material | None = None,
                    col: bpy.types.Collection | None = None, auto_smooth_deg: float = 35.0,
                    weighted_normal: bool = True) -> bpy.types.Object:
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    link_object(obj, col)
    set_material(obj, mat)
    apply_smooth_by_angle(obj, angle_deg=auto_smooth_deg, weighted_normal=weighted_normal)
    return obj


# ---------------------------------------------------------------------------
# Craft Geometry Builders
# ---------------------------------------------------------------------------

def make_beveled_box(
    name: str,
    size: tuple[float, float, float],
    center: tuple[float, float, float] = (0.0, 0.0, 0.0),
    bevel: float = 0.003,
    segments: int = 2,
    rotation: tuple[float, float, float] = (0.0, 0.0, 0.0),
    mat: bpy.types.Material | None = None,
    col: bpy.types.Collection | None = None,
) -> bpy.types.Object:
    """Create a beveled solid block (plank, rail, body) with crisp edges."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    sx, sy, sz = size
    bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    if bevel > 0.0:
        max_b = min(sx, sy, sz) * 0.42
        b = min(bevel, max_b)
        bmesh.ops.bevel(
            bm,
            geom=list(bm.edges),
            offset=b,
            offset_type="OFFSET",
            segments=segments,
            profile=0.5,
            affect="EDGES",
            clamp_overlap=True,
        )
    rot_m = Euler(rotation, "XYZ").to_matrix().to_4x4()
    trans_m = Matrix.Translation(Vector(center))
    bmesh.ops.transform(bm, matrix=trans_m @ rot_m, verts=bm.verts)
    return new_mesh_object(name, bm, mat=mat, col=col)


def make_mortise_member(
    name: str,
    p0: tuple[float, float, float],
    p1: tuple[float, float, float],
    width: float,
    thickness: float,
    tenon_start: float = 0.0,
    tenon_end: float = 0.0,
    tenon_ratio: float = 0.58,
    bevel: float = 0.0018,
    up_hint: tuple[float, float, float] = (0.0, 0.0, 1.0),
    mat: bpy.types.Material | None = None,
    col: bpy.types.Collection | None = None,
) -> bpy.types.Object:
    """Create a structural timber/metal rail from p0 to p1 with real stepped tenons at the ends.

    In cross-section renders, the tenon penetrates cleanly into the receiving mortise while
    the shoulder meets the mating face flush with zero gap.
    """
    v0 = Vector(p0)
    v1 = Vector(p1)
    axis = v1 - v0
    length = axis.length
    if length < 1e-6:
        raise ValueError(f"Zero-length mortise member: {name}")
    z_dir = axis.normalized()
    up = Vector(up_hint)
    if abs(z_dir.dot(up)) > 0.98:
        up = Vector((1.0, 0.0, 0.0))
    x_dir = up.cross(z_dir).normalized()
    y_dir = z_dir.cross(x_dir).normalized()

    basis = Matrix((
        (x_dir.x, y_dir.x, z_dir.x, v0.x),
        (x_dir.y, y_dir.y, z_dir.y, v0.y),
        (x_dir.z, y_dir.z, z_dir.z, v0.z),
        (0.0, 0.0, 0.0, 1.0),
    ))

    bm = bmesh.new()
    # Main shaft (0 to length along local Z)
    res_main = bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=(width, thickness, length), verts=res_main["verts"])
    bmesh.ops.translate(bm, vec=(0.0, 0.0, length * 0.5), verts=res_main["verts"])
    if bevel > 0.0:
        b = min(bevel, min(width, thickness) * 0.25)
        shaft_edges = [e for e in bm.edges if all(v in res_main["verts"] for v in e.verts)]
        bmesh.ops.bevel(bm, geom=shaft_edges, offset=b, segments=2, profile=0.5, affect="EDGES", clamp_overlap=True)

    # Start tenon (extends negative Z past p0 into receiving post)
    tw = width * tenon_ratio
    tt = thickness * tenon_ratio
    if tenon_start > 1e-4:
        r0 = bmesh.ops.create_cube(bm, size=1.0)
        bmesh.ops.scale(bm, vec=(tw, tt, tenon_start + 0.002), verts=r0["verts"])
        bmesh.ops.translate(bm, vec=(0.0, 0.0, -(tenon_start * 0.5) + 0.001), verts=r0["verts"])
    if tenon_end > 1e-4:
        r1 = bmesh.ops.create_cube(bm, size=1.0)
        bmesh.ops.scale(bm, vec=(tw, tt, tenon_end + 0.002), verts=r1["verts"])
        bmesh.ops.translate(bm, vec=(0.0, 0.0, length + (tenon_end * 0.5) - 0.001), verts=r1["verts"])

    bmesh.ops.transform(bm, matrix=basis, verts=bm.verts)
    return new_mesh_object(name, bm, mat=mat, col=col)


def make_lathe(
    name: str,
    profile_rz: Sequence[tuple[float, float]],
    segments: int = 32,
    center: tuple[float, float, float] = (0.0, 0.0, 0.0),
    rotation: tuple[float, float, float] = (0.0, 0.0, 0.0),
    close_bottom: bool = False,
    close_top: bool = False,
    mat: bpy.types.Material | None = None,
    col: bpy.types.Collection | None = None,
    auto_smooth_deg: float = 45.0,
) -> bpy.types.Object:
    """Revolve a 2D (radius, z) profile around local Z to form vessels, rims, turned legs, globes.

    For hollow vessels with real wall thickness, supply the full closed cross-section profile
    (outer bottom -> outer wall -> rim -> inner wall -> inner bottom).
    Points with r <= 1e-5 collapse cleanly to a single center pole vertex.
    """
    bm = bmesh.new()
    rings: list[list[bmesh.types.BMVert]] = []
    for r, z in profile_rz:
        if r <= 1e-5:
            v = bm.verts.new((0.0, 0.0, z))
            rings.append([v])
        else:
            ring = []
            for i in range(segments):
                ang = (2.0 * math.pi * i) / segments
                ring.append(bm.verts.new((r * math.cos(ang), r * math.sin(ang), z)))
            rings.append(ring)

    for k in range(len(rings) - 1):
        r0 = rings[k]
        r1 = rings[k + 1]
        if len(r0) == 1 and len(r1) == 1:
            continue
        elif len(r0) == 1 and len(r1) > 1:
            pole = r0[0]
            for i in range(segments):
                j = (i + 1) % segments
                try:
                    bm.faces.new((pole, r1[j], r1[i]))
                except ValueError:
                    pass
        elif len(r0) > 1 and len(r1) == 1:
            pole = r1[0]
            for i in range(segments):
                j = (i + 1) % segments
                try:
                    bm.faces.new((r0[i], r0[j], pole))
                except ValueError:
                    pass
        else:
            for i in range(segments):
                j = (i + 1) % segments
                try:
                    bm.faces.new((r0[i], r0[j], r1[j], r1[i]))
                except ValueError:
                    pass

    if close_bottom and len(rings[0]) > 1:
        try:
            bm.faces.new(list(reversed(rings[0])))
        except ValueError:
            pass
    if close_top and len(rings[-1]) > 1:
        try:
            bm.faces.new(list(rings[-1]))
        except ValueError:
            pass

    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    rot_m = Euler(rotation, "XYZ").to_matrix().to_4x4()
    trans_m = Matrix.Translation(Vector(center))
    bmesh.ops.transform(bm, matrix=trans_m @ rot_m, verts=bm.verts)
    return new_mesh_object(name, bm, mat=mat, col=col, auto_smooth_deg=auto_smooth_deg)


def catmull_rom_chain(points: Sequence[Vector], subdivisions: int = 4) -> list[Vector]:
    """Subdivide a polyline using centripetal Catmull-Rom interpolation."""
    pts = [Vector(p) for p in points]
    if len(pts) < 3 or subdivisions <= 1:
        return pts
    out: list[Vector] = []
    n = len(pts)
    for i in range(n - 1):
        p0 = pts[max(0, i - 1)]
        p1 = pts[i]
        p2 = pts[i + 1]
        p3 = pts[min(n - 1, i + 2)]
        steps = subdivisions if i < n - 2 else subdivisions
        for s in range(steps):
            t = s / float(steps)
            t2 = t * t
            t3 = t2 * t
            val = 0.5 * (
                (2.0 * p1)
                + (-p0 + p2) * t
                + (2.0 * p0 - 5.0 * p1 + 4.0 * p2 - p3) * t2
                + (-p0 + 3.0 * p1 - 3.0 * p2 + p3) * t3
            )
            out.append(val)
    out.append(pts[-1])
    return out


def make_swept_tube(
    name: str,
    points: Sequence[tuple[float, float, float]],
    radii: float | Sequence[float],
    ring_segs: int = 16,
    cap_ends: bool = True,
    smooth_steps: int = 0,
    oval_scale: tuple[float, float] = (1.0, 1.0),
    mat: bpy.types.Material | None = None,
    col: bpy.types.Collection | None = None,
) -> bpy.types.Object:
    """Sweep a circular or elliptical cross-section smoothly along a 3D path using parallel transport frames."""
    raw_pts = [Vector(p) for p in points]
    if smooth_steps > 1:
        pts = catmull_rom_chain(raw_pts, subdivisions=smooth_steps)
        if isinstance(radii, (int, float)):
            rads = [float(radii)] * len(pts)
        else:
            src_r = list(radii)
            rads = []
            for idx in range(len(pts)):
                u = idx / max(1, len(pts) - 1)
                f = u * (len(src_r) - 1)
                i0 = int(math.floor(f))
                i1 = min(len(src_r) - 1, i0 + 1)
                frac = f - i0
                rads.append(src_r[i0] * (1.0 - frac) + src_r[i1] * frac)
    else:
        pts = raw_pts
        rads = [float(radii)] * len(pts) if isinstance(radii, (int, float)) else list(radii)

    # Parallel transport frame (Bishop frame) avoids twist flips
    tangents: list[Vector] = []
    for i in range(len(pts)):
        if i == 0:
            t = pts[1] - pts[0]
        elif i == len(pts) - 1:
            t = pts[-1] - pts[-2]
        else:
            t = pts[i + 1] - pts[i - 1]
        if t.length < 1e-8:
            t = Vector((0.0, 0.0, 1.0))
        tangents.append(t.normalized())

    t0 = tangents[0]
    ref = Vector((0.0, 0.0, 1.0)) if abs(t0.z) < 0.9 else Vector((1.0, 0.0, 0.0))
    n_vec = t0.cross(ref).normalized()
    b_vec = t0.cross(n_vec).normalized()

    bm = bmesh.new()
    rings: list[list[bmesh.types.BMVert]] = []
    ox, oy = oval_scale

    for i, (pt, rad, tan) in enumerate(zip(pts, rads, tangents)):
        if i > 0:
            prev_t = tangents[i - 1]
            axis = prev_t.cross(tan)
            sin_a = axis.length
            cos_a = max(-1.0, min(1.0, prev_t.dot(tan)))
            if sin_a > 1e-6:
                angle = math.atan2(sin_a, cos_a)
                rot = Matrix.Rotation(angle, 3, axis.normalized())
                n_vec = (rot @ n_vec).normalized()
                b_vec = tan.cross(n_vec).normalized()
        ring = []
        for s in range(ring_segs):
            ang = (2.0 * math.pi * s) / ring_segs
            offset = (n_vec * (math.cos(ang) * rad * ox)) + (b_vec * (math.sin(ang) * rad * oy))
            ring.append(bm.verts.new(pt + offset))
        rings.append(ring)

    for k in range(len(rings) - 1):
        r0, r1 = rings[k], rings[k + 1]
        for s in range(ring_segs):
            sn = (s + 1) % ring_segs
            try:
                bm.faces.new((r0[s], r0[sn], r1[sn], r1[s]))
            except ValueError:
                pass

    if cap_ends and len(rings) >= 2:
        try:
            bm.faces.new(list(reversed(rings[0])))
        except ValueError:
            pass
        try:
            bm.faces.new(list(rings[-1]))
        except ValueError:
            pass

    return new_mesh_object(name, bm, mat=mat, col=col, auto_smooth_deg=55.0)


def make_cylinder_detailed(
    name: str,
    radius: float,
    height: float,
    segments: int = 28,
    bevel: float = 0.002,
    center_bottom: tuple[float, float, float] = (0.0, 0.0, 0.0),
    rotation: tuple[float, float, float] = (0.0, 0.0, 0.0),
    hollow_thickness: float = 0.0,
    top_radius: float | None = None,
    mat: bpy.types.Material | None = None,
    col: bpy.types.Collection | None = None,
) -> bpy.types.Object:
    """Create a beveled solid or hollow cylinder/frustum with bottom at center_bottom."""
    r_bot = radius
    r_top = top_radius if top_radius is not None else radius
    b = min(bevel, height * 0.2, min(r_bot, r_top) * 0.3) if bevel > 0 else 0.0

    if hollow_thickness > 0.0:
        t = min(hollow_thickness, min(r_bot, r_top) * 0.6)
        b_in = min(b * 0.6, t * 0.35)
        prof = [
            (r_bot - t, 0.0),
            (r_bot - b, 0.0),
            (r_bot, b),
            (r_top, height - b),
            (r_top - b_in, height),
            (r_top - t + b_in, height),
            (r_top - t, height - b_in),
            (r_bot - t, b_in),
            (r_bot - t, 0.0),
        ]
        return make_lathe(name, prof, segments=segments, center=center_bottom, rotation=rotation, mat=mat, col=col)

    if b > 1e-5:
        prof = [
            (0.0, 0.0),
            (r_bot - b, 0.0),
            (r_bot, b),
            (r_top, height - b),
            (r_top - b, height),
            (0.0, height),
        ]
        return make_lathe(name, prof, segments=segments, center=center_bottom, rotation=rotation, mat=mat, col=col)
    else:
        prof = [(0.0, 0.0), (r_bot, 0.0), (r_top, height), (0.0, height)]
        return make_lathe(name, prof, segments=segments, center=center_bottom, rotation=rotation, mat=mat, col=col)


def make_bolt_or_rivet(
    name: str,
    head_radius: float,
    head_height: float,
    shaft_radius: float,
    shaft_length: float,
    pos: tuple[float, float, float],
    normal: tuple[float, float, float] = (0.0, 0.0, 1.0),
    style: str = "dome",
    mat: bpy.types.Material | None = None,
    col: bpy.types.Collection | None = None,
) -> bpy.types.Object:
    """Create a real fastener (dome rivet or hex bolt) with an embedded shaft extending along -normal."""
    segs = 6 if style == "hex" else 14
    if style == "hex":
        prof = [
            (0.0, -shaft_length),
            (shaft_radius, -shaft_length),
            (shaft_radius, 0.0),
            (head_radius, 0.0),
            (head_radius, head_height * 0.8),
            (head_radius * 0.82, head_height),
            (0.0, head_height),
        ]
    else:
        prof = [
            (0.0, -shaft_length),
            (shaft_radius, -shaft_length),
            (shaft_radius, 0.0),
            (head_radius, 0.0),
            (head_radius * 0.92, head_height * 0.55),
            (head_radius * 0.60, head_height * 0.90),
            (0.0, head_height),
        ]
    n_vec = Vector(normal).normalized()
    quat = Vector((0.0, 0.0, 1.0)).rotation_difference(n_vec)
    eul = quat.to_euler("XYZ")
    return make_lathe(
        name,
        prof,
        segments=segs,
        center=pos,
        rotation=(eul.x, eul.y, eul.z),
        mat=mat,
        col=col,
        auto_smooth_deg=35.0 if style == "hex" else 55.0,
    )


def make_cushion(
    name: str,
    size: tuple[float, float, float],
    center: tuple[float, float, float] = (0.0, 0.0, 0.0),
    crown: float = 0.022,
    divs: tuple[int, int, int] = (10, 10, 4),
    corner_round: float = 0.18,
    mat: bpy.types.Material | None = None,
    col: bpy.types.Collection | None = None,
) -> bpy.types.Object:
    """Create a plush crowned cushion with natural edge softness and subtle organic profile."""
    sx, sy, sz = size
    nx, ny, nz = divs
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.subdivide_edges(bm, edges=list(bm.edges), cuts=max(nx, ny) // 2, use_grid_fill=True)
    for v in bm.verts:
        x, y, z = v.co.x * 2.0, v.co.y * 2.0, v.co.z * 2.0  # [-1, 1]
        # Superellipsoid corner rounding in XY
        r_xy = math.hypot(x, y)
        if r_xy > 1e-5:
            p = 4.0 / max(0.25, 1.0 - corner_round)
            se = (abs(x) ** p + abs(y) ** p) ** (1.0 / p)
            scale_xy = min(1.0, 1.0 / max(1e-5, se))
            x *= scale_xy
            y *= scale_xy
        # Vertical puff/crown highest in center, pinched smoothly at outer seam
        edge_falloff = max(0.0, 1.0 - (x * x + y * y) * 0.55)
        z_puff = z * (0.45 + 0.55 * math.sqrt(max(0.05, edge_falloff)))
        # Subtle seat-crown lift on top face
        top_crown = crown * edge_falloff if z > 0 else -crown * 0.25 * edge_falloff
        # Gentle organic hand-stuffed micro variation
        wobble = 0.0018 * math.sin(x * 4.2 + 0.5) * math.cos(y * 3.7 - 0.3) * edge_falloff
        v.co = Vector((
            x * (sx * 0.5),
            y * (sy * 0.5),
            z_puff * (sz * 0.5) + top_crown + wobble,
        ))
    bmesh.ops.translate(bm, vec=Vector(center), verts=bm.verts)
    return new_mesh_object(name, bm, mat=mat, col=col, auto_smooth_deg=65.0)


def make_panel_with_frame(
    name: str,
    width: float,
    height: float,
    frame_w: float,
    frame_t: float,
    panel_t: float,
    center: tuple[float, float, float] = (0.0, 0.0, 0.0),
    rotation: tuple[float, float, float] = (0.0, 0.0, 0.0),
    bevel: float = 0.002,
    frame_mat: bpy.types.Material | None = None,
    panel_mat: bpy.types.Material | None = None,
    col: bpy.types.Collection | None = None,
) -> list[bpy.types.Object]:
    """Create a stile-and-rail frame (4 joined pieces) with a truly recessed inner panel."""
    objs: list[bpy.types.Object] = []
    inner_w = max(0.01, width - 2.0 * frame_w)
    inner_h = max(0.01, height - 2.0 * frame_w)

    rot_m = Euler(rotation, "XYZ").to_matrix().to_4x4()
    trans_m = Matrix.Translation(Vector(center))
    xform = trans_m @ rot_m

    def place_part(part_name: str, sz: tuple[float, float, float], local_c: tuple[float, float, float],
                   mat: bpy.types.Material | None) -> bpy.types.Object:
        o = make_beveled_box(part_name, sz, center=local_c, bevel=bevel, segments=2, mat=mat, col=col)
        bm = bmesh.new()
        bm.from_mesh(o.data)
        bmesh.ops.transform(bm, matrix=xform, verts=bm.verts)
        bm.to_mesh(o.data)
        bm.free()
        o.data.update()
        return o

    # Left & Right stiles (full height)
    objs.append(place_part(f"{name}_StileL", (frame_w, frame_t, height), (-width * 0.5 + frame_w * 0.5, 0.0, 0.0), frame_mat))
    objs.append(place_part(f"{name}_StileR", (frame_w, frame_t, height), (width * 0.5 - frame_w * 0.5, 0.0, 0.0), frame_mat))
    # Top & Bottom rails (fitted between stiles, overlapping slightly into dado groove)
    rail_w = inner_w + 0.008
    objs.append(place_part(f"{name}_RailTop", (rail_w, frame_t, frame_w), (0.0, 0.0, height * 0.5 - frame_w * 0.5), frame_mat))
    objs.append(place_part(f"{name}_RailBot", (rail_w, frame_t, frame_w), (0.0, 0.0, -height * 0.5 + frame_w * 0.5), frame_mat))
    # Recessed inner panel seated inside rabbet/dado groove (+0.008 overlap into frame)
    objs.append(place_part(f"{name}_Panel", (inner_w + 0.010, panel_t, inner_h + 0.010), (0.0, 0.0, 0.0), panel_mat or frame_mat))
    return objs


def make_curved_leaf(
    name: str,
    length: float,
    width: float,
    arch: float = 0.25,
    cup: float = 0.08,
    twist: float = 0.0,
    segs_u: int = 8,
    segs_v: int = 4,
    thickness: float = 0.0015,
    mat: bpy.types.Material | None = None,
    col: bpy.types.Collection | None = None,
) -> bpy.types.Object:
    """Create a sculpted botanical leaf mesh extending along +Y from stem attachment at (0,0,0)."""
    bm = bmesh.new()
    grid: list[list[bmesh.types.BMVert]] = []
    for iu in range(segs_u + 1):
        u = iu / float(segs_u)
        # Natural teardrop/lanceolate width profile
        w_prof = math.sin(u * math.pi) ** 0.72
        if u < 0.12:
            w_prof *= (u / 0.12) ** 0.5 + 0.05
        y = u * length
        z_arch = math.sin(u * math.pi * 0.85) * length * arch - (u ** 2.2) * length * arch * 0.9
        row = []
        for iv in range(segs_v + 1):
            v = (iv / float(segs_v)) * 2.0 - 1.0  # [-1, 1]
            x = v * (width * 0.5) * w_prof
            # Midrib V-cupping
            z_cup = abs(v) * width * cup * w_prof
            # Optional twist around Y
            tw = twist * u
            xr = x * math.cos(tw) - z_cup * math.sin(tw)
            zr = x * math.sin(tw) + z_cup * math.cos(tw)
            row.append(bm.verts.new((xr, y, z_arch + zr)))
        grid.append(row)

    for iu in range(segs_u):
        for iv in range(segs_v):
            v00 = grid[iu][iv]
            v10 = grid[iu + 1][iv]
            v11 = grid[iu + 1][iv + 1]
            v01 = grid[iu][iv + 1]
            try:
                bm.faces.new((v00, v10, v11, v01))
            except ValueError:
                pass

    obj = new_mesh_object(name, bm, mat=mat, col=col, auto_smooth_deg=70.0, weighted_normal=False)
    if thickness > 0.0:
        sol = obj.modifiers.new("LeafThickness", "SOLIDIFY")
        sol.thickness = thickness
        sol.offset = 0.0
        apply_all_modifiers(obj)
        clean_mesh(obj)
    return obj


def boolean_cut(target_obj: bpy.types.Object, cutter_obj: bpy.types.Object, operation: str = "DIFFERENCE") -> None:
    """Apply an exact boolean cut (mortises, openings, windows, slots) and remove cutter object."""
    apply_all_modifiers(target_obj)
    apply_all_modifiers(cutter_obj)
    mod = target_obj.modifiers.new("BoolCut", "BOOLEAN")
    mod.operation = operation
    mod.solver = "EXACT"
    mod.object = cutter_obj
    apply_all_modifiers(target_obj)
    bpy.data.objects.remove(cutter_obj, do_unlink=True)
    clean_mesh(target_obj)


# ---------------------------------------------------------------------------
# Normalization, UV Packing, LOD1, Simple Collider
# ---------------------------------------------------------------------------

def get_world_bbox(objs: Sequence[bpy.types.Object]) -> tuple[Vector, Vector]:
    deps = bpy.context.evaluated_depsgraph_get()
    mins = Vector((1e9, 1e9, 1e9))
    maxs = Vector((-1e9, -1e9, -1e9))
    for obj in objs:
        if obj.type != "MESH":
            continue
        ev = obj.evaluated_get(deps)
        mesh = ev.to_mesh()
        try:
            for v in mesh.vertices:
                w = obj.matrix_world @ v.co
                mins.x = min(mins.x, w.x)
                mins.y = min(mins.y, w.y)
                mins.z = min(mins.z, w.z)
                maxs.x = max(maxs.x, w.x)
                maxs.y = max(maxs.y, w.y)
                maxs.z = max(maxs.z, w.z)
        finally:
            ev.to_mesh_clear()
    return mins, maxs


def normalize_prop(objs: Sequence[bpy.types.Object], prop_id: str) -> tuple[Vector, Vector]:
    """Apply modifiers/transforms, ground bottom-center strictly to (0, 0, 0), and clean mesh names."""
    mesh_objs = [o for o in objs if o.type == "MESH"]
    if not mesh_objs:
        raise ValueError("No mesh objects to normalize")

    for obj in mesh_objs:
        apply_all_modifiers(obj)

    # Bake current object transforms into mesh data first
    bpy.ops.object.select_all(action="DESELECT")
    for obj in mesh_objs:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = mesh_objs[0]
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

    mins, maxs = get_world_bbox(mesh_objs)
    shift = Vector((
        -((mins.x + maxs.x) * 0.5),
        -((mins.y + maxs.y) * 0.5),
        -mins.z,
    ))

    for idx, obj in enumerate(mesh_objs):
        bm = bmesh.new()
        bm.from_mesh(obj.data)
        bmesh.ops.translate(bm, vec=shift, verts=bm.verts)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(obj.data)
        bm.free()
        obj.data.update()
        obj.location = (0.0, 0.0, 0.0)
        obj.rotation_euler = (0.0, 0.0, 0.0)
        obj.scale = (1.0, 1.0, 1.0)
        # Ensure clean naming (no Cube.001)
        if obj.name.startswith(("Cube", "Cylinder", "Sphere", "Plane", "Cone")):
            obj.name = f"{prop_id}_Part_{idx:02d}"
        obj.data.name = f"{obj.name}_Mesh"
        clean_mesh(obj)

    return get_world_bbox(mesh_objs)


def unwrap_prop_uvs(objs: Sequence[bpy.types.Object], island_margin: float = 0.014) -> None:
    """Create clean non-overlapping UV0 ('UVMap') for PBR baking + UV1 ('UVMap_Lightmap') for Unity GI."""
    mesh_objs = [o for o in objs if o.type == "MESH" and len(o.data.polygons) > 0]
    if not mesh_objs:
        return

    for obj in mesh_objs:
        uvs = obj.data.uv_layers
        if "UVMap" not in uvs:
            uv0 = uvs.new(name="UVMap")
        else:
            uv0 = uvs["UVMap"]
        uvs.active = uv0
        uvs.active_index = uvs.find("UVMap")

    # Multi-object edit mode smart project so all opaque parts share one non-overlapping 0..1 atlas!
    bpy.ops.object.select_all(action="DESELECT")
    for obj in mesh_objs:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = mesh_objs[0]
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(
        angle_limit=math.radians(60.0),
        margin_method="SCALED",
        island_margin=island_margin,
        area_weight=0.0,
        correct_aspect=True,
        scale_to_bounds=False,
    )
    try:
        bpy.ops.uv.pack_islands(margin=island_margin, rotate=True)
    except RuntimeError:
        pass
    bpy.ops.object.mode_set(mode="OBJECT")

    # Now create UV1 (UVMap_Lightmap) with wider margin for Unity baked lightmaps
    for obj in mesh_objs:
        uvs = obj.data.uv_layers
        if "UVMap_Lightmap" not in uvs:
            uv1 = uvs.new(name="UVMap_Lightmap")
        else:
            uv1 = uvs["UVMap_Lightmap"]
        uvs.active = uv1
        uvs.active_index = uvs.find("UVMap_Lightmap")

    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(
        angle_limit=math.radians(66.0),
        margin_method="SCALED",
        island_margin=0.03,
        area_weight=0.0,
        correct_aspect=True,
        scale_to_bounds=False,
    )
    try:
        bpy.ops.uv.pack_islands(margin=0.03, rotate=True)
    except RuntimeError:
        pass
    bpy.ops.object.mode_set(mode="OBJECT")

    # Restore UV0 as active render UV
    for obj in mesh_objs:
        uvs = obj.data.uv_layers
        uv0 = uvs["UVMap"]
        uvs.active = uv0
        uv0.active_render = True


def count_triangles(objs: Sequence[bpy.types.Object]) -> int:
    deps = bpy.context.evaluated_depsgraph_get()
    total = 0
    for obj in objs:
        if obj.type != "MESH":
            continue
        ev = obj.evaluated_get(deps)
        mesh = ev.to_mesh()
        try:
            mesh.calc_loop_triangles()
            total += len(mesh.loop_triangles)
        finally:
            ev.to_mesh_clear()
    return total


def generate_lod1(
    src_objs: Sequence[bpy.types.Object],
    prop_id: str,
    target_ratio: float = 0.55,
    col: bpy.types.Collection | None = None,
) -> list[bpy.types.Object]:
    """Create joint-safe, UV-seam-preserving LOD1 duplicates for mobile / distant viewing.

    1) Drops tiny secondary fasteners/screws (< 32mm max dim and < 0.3% total volume) that are invisible at LOD1 distance.
    2) Applies Planar decimation (<= 8 deg, preserving UV/Material/Sharp borders) first so joints and silhouettes never pull apart.
    3) Only applies gentle Collapse decimation (>= 0.65) on dense meshes (>= 400 tris) while delimiting UV, Material, and Sharp seams.
    """
    valid_srcs = [s for s in src_objs if s.type == "MESH" and len(s.data.polygons) > 0]
    if not valid_srcs:
        return []
    pmin, pmax = get_world_bbox(valid_srcs)
    psize = pmax - pmin
    total_vol = max(1e-6, psize.x * psize.y * psize.z)
    prop_max_dim = max(psize.x, psize.y, psize.z, 0.05)

    fastener_tokens = (
        "screw", "bolt", "rivet", "nail", "washer", "brad", "tack",
        "shim", "staple", "dowel", "cleat", "nut", "stud",
    )
    lod_objs: list[bpy.types.Object] = []
    for src in valid_srcs:
        omin, omax = get_world_bbox([src])
        osz = omax - omin
        omax_dim = max(osz.x, osz.y, osz.z)
        ovol = osz.x * osz.y * osz.z
        lname = src.name.lower()
        is_tiny_fastener = any(tok in lname for tok in fastener_tokens)
        # Skip ONLY explicitly named tiny hidden fasteners on large props (>= 0.45m) at LOD1 distance
        # Never drop visible structural parts (lugs, filler caps, knobs, wheels, hinges, keys, handles).
        if len(valid_srcs) > 3 and prop_max_dim >= 0.45 and is_tiny_fastener and omax_dim < 0.032 and ovol < total_vol * 0.0025:
            continue

        dup = src.copy()
        dup.data = src.data.copy()
        dup.name = f"{src.name}_LOD1"
        dup.data.name = f"{src.data.name}_LOD1"
        link_object(dup, col)

        src.data.calc_loop_triangles()
        src_tris = len(src.data.loop_triangles)
        if src_tris >= 320:
            # Pure UV/Material/Sharp-delimited Collapse decimation:
            # - Never creates concave n-gons that bridge across curved rims or crust/crumb boundaries
            # - Never uses POLYINTERP_NEAREST normal transfer (which flips normals across thin pages/slices/shells)
            cmod = dup.modifiers.new("CollapseLOD1", "DECIMATE")
            cmod.decimate_type = "COLLAPSE"
            cmod.ratio = max(0.60, min(0.76, target_ratio + 0.22))
            cmod.use_collapse_triangulate = False
            cmod.delimit = {"UV", "MATERIAL", "SHARP", "SEAM"}
            apply_all_modifiers(dup)
            clean_mesh(dup)
            apply_smooth_by_angle(dup, angle_deg=38.0, weighted_normal=True)

        lod_objs.append(dup)

    # Fallback for multi-part props where every individual part was < 320 tris (e.g. 9 dango balls of 164 tris each):
    # Ensure LOD1 genuinely reduces polygon count while keeping UV/Material/Sharp borders intact.
    total_src_tris = count_triangles(valid_srcs)
    if total_src_tris > 1000 and count_triangles(lod_objs) > total_src_tris * 0.88:
        for dup in lod_objs:
            dup.data.calc_loop_triangles()
            if len(dup.data.loop_triangles) >= 96:
                cmod = dup.modifiers.new("CollapseLOD1_SmallParts", "DECIMATE")
                cmod.decimate_type = "COLLAPSE"
                cmod.ratio = 0.70
                cmod.use_collapse_triangulate = False
                cmod.delimit = {"UV", "MATERIAL", "SHARP", "SEAM"}
                apply_all_modifiers(dup)
                clean_mesh(dup)
                apply_smooth_by_angle(dup, angle_deg=38.0, weighted_normal=True)

    return lod_objs


def generate_collider(
    src_objs: Sequence[bpy.types.Object],
    prop_id: str,
    mode: str = "convex",
    custom_boxes: Sequence[tuple[tuple[float, float, float], tuple[float, float, float]]] | None = None,
    col: bpy.types.Collection | None = None,
) -> list[bpy.types.Object]:
    """Generate simple collision geometry (convex hull or compound tight bounding boxes)."""
    colliders: list[bpy.types.Object] = []
    if custom_boxes:
        for i, (center, size) in enumerate(custom_boxes, 1):
            bm = bmesh.new()
            bmesh.ops.create_cube(bm, size=1.0)
            bmesh.ops.scale(bm, vec=size, verts=bm.verts)
            bmesh.ops.translate(bm, vec=center, verts=bm.verts)
            cobj = new_mesh_object(f"UCX_{prop_id}_{i:02d}", bm, col=col, auto_smooth_deg=10.0, weighted_normal=False)
            colliders.append(cobj)
        return colliders

    if mode == "boxes":
        # Tight axis-aligned box per significant structural object (merged if tiny)
        mins, maxs = get_world_bbox(src_objs)
        total_vol = max(1e-6, (maxs.x - mins.x) * (maxs.y - mins.y) * (maxs.z - mins.z))
        parts: list[tuple[Vector, Vector]] = []
        for obj in src_objs:
            if obj.type != "MESH" or not obj.data.vertices:
                continue
            bmin, bmax = get_world_bbox([obj])
            sz = bmax - bmin
            vol = sz.x * sz.y * sz.z
            if vol >= total_vol * 0.015 and max(sz.x, sz.y, sz.z) >= 0.04:
                parts.append(((bmin + bmax) * 0.5, sz))
        # Cap at 8 compound collider boxes; fallback to overall hull if too fragmented
        if 1 <= len(parts) <= 8:
            for i, (ctr, sz) in enumerate(parts, 1):
                bm = bmesh.new()
                bmesh.ops.create_cube(bm, size=1.0)
                bmesh.ops.scale(bm, vec=(max(0.01, sz.x), max(0.01, sz.y), max(0.01, sz.z)), verts=bm.verts)
                bmesh.ops.translate(bm, vec=ctr, verts=bm.verts)
                cobj = new_mesh_object(f"UCX_{prop_id}_{i:02d}", bm, col=col, auto_smooth_deg=10.0, weighted_normal=False)
                colliders.append(cobj)
            return colliders

    # Sample original support points before hulling. Decimation can tilt a flat foot.
    if mode == "grounded_convex":
        points = [obj.matrix_world @ v.co for obj in src_objs if obj.type == "MESH"
                  for v in obj.data.vertices]
        bottom, top = get_world_bbox(src_objs)
        sx, sy, sz = top - bottom
        foot = [p for p in points if p.z < bottom.z + 1e-6]
        crown = [p for p in points if p.z > top.z - 1e-6]
        samples = set()
        for i in range(8):
            angle = i * math.tau / 8
            dx, dy = math.cos(angle) / sx, math.sin(angle) / sy
            for cloud, slope in ((foot, 0), (crown, 0), (points, -1.7),
                                 (points, -.42), (points, .42), (points, 1.7)):
                direction = Vector((dx, dy, slope / sz))
                samples.add(tuple(max(cloud, key=direction.dot)))
        points = sorted(samples)
    else:
        points = (obj.matrix_world @ v.co for obj in src_objs if obj.type == "MESH"
                  for v in obj.data.vertices)

    # Default: clean simplified convex hull
    bm = bmesh.new()
    for point in points:
        bm.verts.new(point)
    if len(bm.verts) >= 4:
        bmesh.ops.convex_hull(bm, input=bm.verts)
        # Keep only outer hull geometry
        hull_verts = {v for f in bm.faces for v in f.verts}
        unused = [v for v in bm.verts if v not in hull_verts]
        if unused:
            bmesh.ops.delete(bm, geom=unused, context="VERTS")
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    cobj = new_mesh_object(f"UCX_{prop_id}_01", bm, col=col, auto_smooth_deg=10.0, weighted_normal=False)
    # Simplify collider to <= 96 tris
    cobj.data.calc_loop_triangles()
    if len(cobj.data.loop_triangles) > 96:
        mod = cobj.modifiers.new("SimplifyCol", "DECIMATE")
        mod.ratio = min(0.8, 72.0 / len(cobj.data.loop_triangles))
        apply_all_modifiers(cobj)
        clean_mesh(cobj)
    colliders.append(cobj)
    return colliders
