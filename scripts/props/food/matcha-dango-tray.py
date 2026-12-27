"""Three-Color Hanami Dango on Tray.

Original procedural geometry and materials, dedicated to the public domain (CC0 1.0).
Units are metres. The front faces -Y and the runner feet stand on z=0.
"""
import math

import bmesh
import bpy
import numpy as np
from mathutils import Vector

from pipeline.craft_lib import apply_smooth_by_angle, boolean_cut, new_mesh_object
from pipeline.pbr_materials import mat_food, mat_paper, mat_wood

PROP_META = {
    "id": "matcha-dango-tray",
    "name_ja": "杉の小盆にのせた三色団子",
    "name_en": "Three-Color Hanami Dango on Tray",
    "category": "food",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 1024,
    "tags": [
        "団子", "三色団子", "花見", "和菓子", "木皿", "懐紙", "竹串",
        "dango", "hanami", "wagashi", "mochi", "cedar tray", "japanese food",
    ],
    "description_ja": (
        "桜色・白・抹茶色の三色団子を平たい持ち手の竹串に通し、二つ折りの懐紙を敷いた"
        "杉の角盆にのせた花見団子。盆の縁は留め継ぎで、底に低い桟足が付いている。"
    ),
    "description_en": (
        "A bamboo skewer of pink, white and matcha dango on folded kaishi paper "
        "in a cedar tray with a mitred lip, walnut corner keys and low runner feet."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("skewer_tip_and_dango", (-0.065, 0.000, 0.030), (-0.075, -0.115, 0.075)),
        ("paddle_resting_on_lip", (0.113, 0.003, 0.025), (0.075, -0.100, 0.065)),
        ("miter_corner_ground_contact", (0.111, -0.038, 0.012), (0.085, -0.105, 0.040)),
        ("kaishi_fold_under_dango", (-0.030, -0.022, 0.018), (0.030, -0.120, 0.070)),
    ],
    "cross_sections": [
        ("skewer_through_dango", "Y", 0.0),
        ("lip_board_feet", "X", -0.066),
    ],
}

HX, HY = 0.120, 0.041  # tray half extents
LIP_TOP = 0.0250
BOARD_Z0, BOARD_TOP = 0.0085, 0.0155
PAPER_TOP = 0.0166

# Lip cross-section as (distance in from the outer face, height).
LIP_PROFILE = (
    (0.0012, 0.0060),
    (0.0000, 0.0072),
    (0.0000, LIP_TOP - 0.0016),
    (0.0014, LIP_TOP),
    (0.0062, LIP_TOP),
    (0.0074, LIP_TOP - 0.0014),
    (0.0090, BOARD_TOP),
    (0.0050, BOARD_TOP),
    (0.0050, BOARD_Z0),
    (0.0090, BOARD_Z0),
    (0.0090, 0.0060),
)

DANGO_RH, DANGO_RV = 0.0168, 0.0162
DANGO_SCALE = np.array((DANGO_RH, DANGO_RH, DANGO_RV))
DANGO_X = (-0.064, -0.033, -0.002)  # tip side to handle side
MOCHI_STEP = math.radians(14.0)  # spacing outside the finer shoulder and cheek arcs
RELAX_STEPS = 200

YAW = math.radians(1.2)
# Skewer stations as (x, half width, half thickness): point, shaft, flat paddle.
SKEWER = (
    (-0.0865, 0.0, 0.0),
    (-0.0770, 0.0017, 0.0014),
    (0.0620, 0.0017, 0.0014),
    (0.0770, 0.0043, 0.0014),
    (0.1120, 0.0046, 0.0014),
    (0.1165, 0.0036, 0.0014),
    (0.1182, 0.0018, 0.0013),
)
AXIS_Z = PAPER_TOP + DANGO_RV - 0.0010
# Each skewer slopes just enough for its paddle to lie on the right-hand lip.
AXIS_SLOPE = (AXIS_Z - (LIP_TOP + 0.0014)) / (0.1165 - DANGO_X[0])


def loft(name, rings, mat):
    """Closed solid skinned through equal-length vertex rings, with capped ends."""
    bm = bmesh.new()
    rows = [[bm.verts.new(p) for p in ring] for ring in rings]
    for a, b in zip(rows, rows[1:]):
        for i in range(len(a)):
            j = (i + 1) % len(a)
            bm.faces.new((a[i], a[j], b[j], b[i]))
    bm.faces.new(rows[0][::-1])
    bm.faces.new(rows[-1])
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-6)  # a zero-size end ring closes to a point
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return new_mesh_object(name, bm, mat=mat)


def rect(cx, hx, hy, z):
    return [(cx - hx, -hy, z), (cx + hx, -hy, z), (cx + hx, hy, z), (cx - hx, hy, z)]


def make_tray(cedar_x, cedar_y, walnut):
    """Board housed 4 mm into four mitred lip members, on two runner feet."""
    corners = ((-1, -1), (1, -1), (1, 1), (-1, 1))
    objs = [loft("board", [rect(0.0, HX - 0.005, HY - 0.005, z) for z in (BOARD_Z0, BOARD_TOP)], cedar_x)]
    slots = []
    for k, start in enumerate(corners):
        end = corners[(k + 1) % 4]
        rings = [[(sx * (HX - u), sy * (HY - u), z) for u, z in LIP_PROFILE] for sx, sy in (start, end)]
        objs.append(loft(f"lip_{k}", rings, cedar_x if k % 2 == 0 else cedar_y))
        # Thin walnut key let into the corner across the mitre.
        sx, sy = start
        out_x, out_y = sx * (HX + 0.0001), sy * (HY + 0.0001)
        key = ((out_x, out_y), (sx * (HX - 0.011), out_y), (out_x, sy * (HY - 0.011)))
        slots.append([[(x, y, z) for x, y in key] for z in (0.0174, 0.0190)])
        objs.append(loft(f"corner_key_{k}", slots[-1], walnut))
    rails = objs[1::2]
    for k, rings in enumerate(slots):
        for rail in (rails[k - 1], rails[k]):
            boolean_cut(rail, loft("key_slot", rings, cedar_x))
    for rail in rails:
        apply_smooth_by_angle(rail)
    for k, cx in enumerate((-0.072, 0.072)):
        rings = [rect(cx, 0.0064, 0.0290, z) for z in (0.0, BOARD_Z0 + 0.0010)]
        boolean_cut(objs[0], loft("runner_slot", rings, cedar_x))
        objs.append(loft(f"runner_foot_{k}", rings, cedar_y))
    apply_smooth_by_angle(objs[0])
    return objs


def make_kaishi(paper):
    """Sheet folded along the front; the upper leaf stops a few millimetres short on the three open sides."""
    c, s = math.cos(math.radians(1.2)), math.sin(math.radians(1.2))
    # (height above the board, inset at the left, right, back, front fold). The edges slope at 45 degrees so
    # they unwrap with the top face instead of becoming UV strips thinner than a texel, which bake black.
    levels = (
        (0.0, 0.0, 0.0, 0.0, 0.0005),
        (0.0005, 0.0006, 0.0006, 0.0006, 0.0),
        (0.00065, 0.0028, 0.0042, 0.0048, 0.00015),
        (PAPER_TOP - BOARD_TOP, 0.0033, 0.0047, 0.0053, 0.0006),
    )
    rings = []
    for z, left, right, back, front in levels:
        x0, x1, y0, y1 = left - 0.078, 0.078 - right, front - 0.025, 0.027 - back
        corners = ((x0, y0), (x1, y0), (x1, y1), (x0, y1))
        rings.append([(x * c - y * s - 0.022, x * s + y * c, BOARD_TOP + z) for x, y in corners])
    return loft("kaishi", rings, paper)


def axis_point(x, row_y, yaw):
    reach = x - DANGO_X[1]
    return Vector((
        DANGO_X[1] + reach * math.cos(yaw),
        row_y + reach * math.sin(yaw),
        AXIS_Z - AXIS_SLOPE * (x - DANGO_X[0]),
    ))


def make_skewer(name, row_y, yaw, mat):
    side = Vector((-math.sin(yaw), math.cos(yaw), 0.0))
    rings = []
    for x, w, t in SKEWER:
        c = 0.45 * min(w, t)  # eased upper edges
        section = ((-w, -t), (w, -t), (w, t - c), (w - c, t), (c - w, t), (-w, t - c))
        centre = axis_point(x, row_y, yaw)
        rings.append([centre + side * y + Vector((0.0, 0.0, z)) for y, z in section])
    return loft(name, rings, mat)


def rim_ring(normal, height):
    """Circle on the unit sphere where the paper or the next ball cuts it."""
    radius = math.sqrt(1.0 - height * height)
    count = max(14, round(math.tau * radius / MOCHI_STEP))
    u = np.cross(normal, (0.0, 1.0, 0.0))
    u /= np.linalg.norm(u)
    a = math.tau * np.arange(count) / count
    return height * normal + radius * (np.outer(np.cos(a), u) + np.outer(np.sin(a), np.cross(normal, u)))


def spread_points(cuts, rims, index):
    """Unit-sphere points spaced evenly over the visible skin, so an outline has no wide flat from any side."""
    count = round(4.0 * math.pi / (math.sqrt(0.75) * MOCHI_STEP ** 2))
    k = np.arange(count) + 0.5
    z = 1.0 - 2.0 * k / count
    r, turn = np.sqrt(1.0 - z * z), math.pi * (3.0 - math.sqrt(5.0)) * k
    pts = np.stack((r * np.cos(turn), r * np.sin(turn), z), axis=1)
    profile = np.empty((0, 3))
    # Carry the continuous rounded shoulder of the dough into the flattened
    # base. Attach a second arc across the broad free end of the skewer.
    arcs = [((0.0, -0.142, 0.088), 84, True)]
    if index == 0:
        arcs.append(((-0.140, -0.115, 0.105), 72, False))
    for pole, segments, lower in arcs:
        axis = (np.array(pole) - axis_point(DANGO_X[index], 0, YAW)) / DANGO_SCALE
        h = 1 / np.linalg.norm(axis)
        axis *= h
        u = np.cross(axis, (0.0, 0.0, 1.0))
        u /= np.linalg.norm(u)
        a = np.arange(segments) * math.tau / segments
        arc = axis * h + math.sqrt(1 - h*h) * (
            np.outer(np.cos(a), u) + np.outer(np.sin(a), np.cross(axis, u)))
        if lower:
            arc = arc[arc[:, 2] < -0.15]
        if len(profile):
            arc = arc[np.linalg.norm(arc[:, None] - profile, axis=2).min(axis=1) > 0.055]
        profile = np.concatenate((profile, arc))
        pts = pts[np.linalg.norm(pts[:, None] - arc, axis=2).min(axis=1) > MOCHI_STEP * 0.66]
    for normal, height in cuts:
        limit = math.cos(math.acos(height) + 0.55 * MOCHI_STEP)
        pts = pts[pts @ normal < limit]
        profile = profile[profile @ normal < math.cos(math.acos(height) + 0.045)]
    rims = np.concatenate((rims, profile))
    for i in range(RELAX_STEPS):  # points repel each other and the fixed rims
        gap = pts[:, None] - np.concatenate((pts, rims))
        d2 = (gap ** 2).sum(axis=2)
        d2[d2 == 0.0] = np.inf
        push = (gap / d2[..., None] ** 2.5).sum(axis=1)
        push -= (push * pts).sum(axis=1, keepdims=True) * pts
        reach = 0.12 * MOCHI_STEP * (1.0 - i / RELAX_STEPS)
        pts = pts + push * reach / np.linalg.norm(push, axis=1).max()
        pts /= np.linalg.norm(pts, axis=1, keepdims=True)
    return np.concatenate((pts, profile))


def make_dango_chain(name, row_y, yaw, mats):
    """Three mochi pressed together as one closed skin, flat on the paper, with no faces hidden between them."""
    floor = PAPER_TOP
    centres = [np.array(axis_point(x, row_y, yaw)) / DANGO_SCALE for x in DANGO_X]  # unit-sphere space
    cuts = [[(np.array((0.0, 0.0, -1.0)), c[2] - floor / DANGO_RV)] for c in centres]
    rims = [[rim_ring(*cut)] for (cut,) in cuts]
    for a in (0, 1):  # neighbours share the rim where they touch
        offset = centres[a + 1] - centres[a]
        half = np.linalg.norm(offset) / 2.0
        normal = offset / (2.0 * half)
        ring = rim_ring(normal, half)
        cuts[a].append((normal, half))
        cuts[a + 1].append((-normal, half))
        rims[a].append(ring)
        rims[a + 1].append(ring - offset)

    bm = bmesh.new()
    for i, centre in enumerate(centres):
        pts = [spread_points(cuts[i], np.concatenate(rims[i]), i)] + rims[i]
        rows = [[bm.verts.new(p) for p in ((centre + part) * DANGO_SCALE).tolist()] for part in pts]
        hull = bmesh.ops.convex_hull(bm, input=[v for row in rows for v in row])["geom"]
        faces = [f for f in hull if isinstance(f, bmesh.types.BMFace)]
        for f in faces:
            f.material_index = i
        contacts = [set(row) for row in rows[2:]]
        hidden = [f for f in faces if any(contact.issuperset(f.verts) for contact in contacts)]
        bmesh.ops.delete(bm, geom=hidden, context="FACES")
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-6)
    if not all(e.is_manifold for e in bm.edges) or min(v.co.z for v in bm.verts) < floor - 1e-6:
        raise RuntimeError(f"{name}: mochi skin is open or sinks through the paper")
    obj = new_mesh_object(name, bm, mat=mats[0], auto_smooth_deg=60.0, weighted_normal=False)
    for mat in mats[1:]:
        obj.data.materials.append(mat)
    return obj


def straight_grain(name, axis, seed, species="cedar", finish="satin"):
    """Quarter-sawn wood: fine, soft growth lines running true along each member.

    The stock rings are centred so that they graze the lip faces, which leaves one ragged light/dark edge along
    each lip. Centring them far off at 45 degrees makes them cross upright and level faces alike.
    """
    mat = mat_wood(name, species=species, finish=finish, wear=0.035, grain_axis=axis, seed=seed)
    wave = next(n for n in mat.node_tree.nodes if n.type == "TEX_WAVE")
    wave.wave_profile = "SIN"
    wave.inputs["Scale"].default_value = 15.0  # a line about every 2.5 mm
    wave.inputs["Distortion"].default_value = 9.0  # uneven yearly growth
    wave.inputs["Detail"].default_value = 2.0
    wave.inputs["Detail Scale"].default_value = 0.3
    mapping = wave.inputs["Vector"].links[0].from_node
    mapping.inputs["Location"].default_value = (5.0, 5.0, 5.0)
    mapping.inputs["Scale"].default_value["XYZ".index(axis)] = 0.4  # keeps the lines straight along the member
    band = wave.outputs["Fac"].links[0].to_node
    band.inputs["From Min"].default_value = 0.0
    band.inputs["From Max"].default_value = 0.7
    band.inputs["To Min"].default_value = 0.45 if species == "cedar" else 0.70
    if species != "cedar":
        wave.inputs["Distortion"].default_value = 1.5
        wave.inputs["Scale"].default_value = 22.0
    return mat


def layout_uv0(opaque_objs):
    """Separate the groove walls from the visible rail faces in both atlases."""
    bpy.ops.object.select_all(action="DESELECT")
    for obj in opaque_objs:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = opaque_objs[0]
    for channel, margin in enumerate((0.009, 0.016)):
        for obj in opaque_objs:
            obj.data.uv_layers.active_index = channel
        for rail in opaque_objs[1:9:2]:
            mesh = rail.data
            uv = mesh.uv_layers.active.data
            planes = {}
            for face in mesh.polygons:
                normal = face.normal
                key = tuple(round(v, 4) for v in normal) + (round(face.center.dot(normal), 5),)
                if key not in planes:
                    u = normal.orthogonal().normalized()
                    planes[key] = (u, normal.cross(u), len(planes))
                u, v, index = planes[key]
                for loop in face.loop_indices:
                    point = mesh.vertices[mesh.loops[loop].vertex_index].co
                    uv[loop].uv = (index + point.dot(u), point.dot(v))
        bpy.ops.object.mode_set(mode="EDIT")
        bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.uv.select_all(action="SELECT")
        bpy.ops.uv.average_islands_scale()
        bpy.ops.uv.pack_islands(margin=margin, rotate=True)
        bpy.ops.object.mode_set(mode="OBJECT")
    for obj in opaque_objs:
        obj.data.uv_layers.active_index = 0


def layout_lod1_uv0(lod1_objs):
    # Restore the flat contact patches after edge collapse in the lighter mesh.
    mochi = lod1_objs[-1].data
    for vert in mochi.vertices:
        if abs(vert.co.z - PAPER_TOP) < 0.0002:
            vert.co.z = PAPER_TOP
    mochi.update()


def build() -> dict:
    cedar_x = straight_grain("tray_cedar_long", "X", seed=1.0)
    cedar_y = straight_grain("tray_cedar_short", "Y", seed=2.0)
    walnut = straight_grain("corner_key_walnut", "X", 3.0, "walnut")
    bamboo = straight_grain("skewer_bamboo", "X", 4.0, "bamboo", "matte")
    paper = mat_paper("kaishi_paper", color=(0.90, 0.89, 0.85), seed=5.0)
    dango_mats = (
        mat_food("dango_sakura", kind="dango", color=(0.86, 0.42, 0.50), seed=6.0),
        mat_food("dango_ivory", kind="dango", color=(0.88, 0.84, 0.74), seed=7.0),
        mat_food("dango_matcha", kind="dango", color=(0.36, 0.47, 0.14), seed=8.0),
    )

    objs = make_tray(cedar_x, cedar_y, walnut)
    objs.append(make_kaishi(paper))
    objs.append(make_skewer("skewer", 0.0, YAW, bamboo))
    objs.append(make_dango_chain("dango", 0.0, YAW, dango_mats))
    return {"objects": objs, "glass_objects": []}
