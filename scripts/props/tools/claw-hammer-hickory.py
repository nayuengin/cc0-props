"""Hickory handle claw hammer. Original procedural geometry, CC0 1.0."""

import math

import bmesh
import bpy
from mathutils import Matrix, Vector

from pipeline.craft_lib import make_beveled_box, new_mesh_object
from pipeline.pbr_materials import mat_metal, mat_wood

PROP_META = {
    "id": "claw-hammer-hickory",
    "name_ja": "ヒッコリー柄クローハンマー",
    "name_en": "Hickory Handle Claw Hammer",
    "category": "tools",
    "budget_tier": "small",
    "tex_res": 1024,
    "tags": [
        "ハンマー", "金槌", "釘抜き", "大工道具", "工具", "木柄",
        "hammer", "claw hammer", "hickory", "carpentry", "hand tool", "workshop",
    ],
    "description_ja": (
        "横に寝かせて置いた大工用クローハンマーです。中細りのヒッコリー柄が鍛造ヘッドの穴を貫通し、"
        "上端に木と鋼のくさびが見えます。八角の打撃部と、二股に割れた湾曲した釘抜き爪は磨き仕上げで、"
        "打撃部・爪先・柄尻の3点で接地します。"
    ),
    "description_en": (
        "Carpenter's claw hammer lying on its side. The waisted hickory handle runs right through the eye "
        "of the forged head and shows its wooden and steel wedges at the top. The octagonal poll and the "
        "split, curved nail-pulling claws are ground bright; poll, claw tip and butt all touch the ground."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("eye-tenon-and-steel-wedge", (-0.160, -0.014, 0.018), (-0.19, -0.07, 0.10)),
        ("octagonal-striking-poll", (-0.148, -0.058, 0.017), (0.09, -0.17, 0.08)),
        ("split-nail-claws", (-0.145, 0.040, 0.018), (-0.10, 0.12, 0.15)),
        ("butt-ground-contact", (0.150, -0.014, 0.012), (0.09, -0.17, 0.05)),
    ],
    "cross_sections": [
        ("Cut Y=-0.014 (eye, tenon, wedge)", "Y", -0.014),
        ("Cut X=-0.148 (poll, neck, eye, claw root)", "X", -0.148),
    ],
}

X_HEAD = -0.148  # head axis; "up" (toward the wedge end) is -X
Y_EYE = -0.014
EYE_HALF = (0.0125, 0.0091)
EYE_SEG = 24
HANDLE_SEG = 30
OCT = 2.0 - math.sqrt(2.0)  # corner cut that makes a square a regular octagon

# striking poll and neck: position along the head, half width (regular octagon)
POLL = (
    (-0.0668, 0.0146), (-0.0647, 0.0167), (-0.0525, 0.0170), (-0.0495, 0.0158),
    (-0.0455, 0.0130), (-0.0415, 0.0112), (-0.0375, 0.0107),
)
# eye block and claw root: top (s, u), bottom (s, u), half width, corner cut
BLOCK = (
    ((-0.0345, 0.0112), (-0.0345, -0.0112), 0.0112, 0.0062),
    ((-0.0322, 0.0126), (-0.0322, -0.0126), 0.0128, 0.0054),
    ((-0.0300, 0.0140), (-0.0300, -0.0140), 0.0146, 0.0044),
    ((-0.0285, 0.0145), (-0.0285, -0.0145), 0.0152, 0.0036),
    ((0.0020, 0.0145), (0.0020, -0.0145), 0.0152, 0.0036),
    ((0.0075, 0.0144), (0.0058, -0.0080), 0.0150, 0.0034),
    ((0.0117, 0.0141), (0.0098, -0.0030), 0.0148, 0.0032),
    ((0.0159, 0.0136), (0.0142, 0.0004), 0.0147, 0.0030),
    ((0.0201, 0.0129), (0.0190, 0.0021), 0.0147, 0.0028),
)
EYE_FRONT = len(POLL) + 3  # ring index where the flat eye block starts
CROTCH = ((0.0249, 0.0118), (0.0245, 0.0022), 0.0148, 0.0026)
# claw arc: angle (deg), thickness, half spread, corner cut, half slot, slot bevel
CLAW_ARC = (0.0040, 0.0145, 0.0806)  # start s, start u, radius of the outer curve
CLAWS = (
    (22.0, 0.0086, 0.0151, 0.0022, 0.0009, 0.0010),
    (29.0, 0.0069, 0.0156, 0.0018, 0.0018, 0.0013),
    (36.0, 0.0052, 0.0162, 0.0014, 0.0027, 0.0014),
    (42.0, 0.0038, 0.0168, 0.0010, 0.0035, 0.0013),
    (47.0, 0.0027, 0.0173, 0.0007, 0.0041, 0.0010),
    (52.0, 0.0017, 0.0177, 0.0004, 0.0046, 0.0006),
)
# x, half width along the strike, half thickness, centre-line offset
HANDLE = (
    (-0.1645, 0.0116, 0.0082, 0.0),
    (-0.1636, 0.0127, 0.0093, 0.0),
    (-0.1338, 0.0129, 0.0095, 0.0),
    (-0.1337, 0.0146, 0.0106, 0.0),  # shoulder seated 0.2 mm into the head
    (-0.1150, 0.0150, 0.0116, 0.0),
    (-0.0850, 0.0138, 0.0110, -0.0004),
    (-0.0550, 0.0127, 0.0104, -0.0008),
    (-0.0200, 0.0133, 0.0110, -0.0006),
    (0.0200, 0.0154, 0.0125, 0.0002),
    (0.0600, 0.0168, 0.0136, 0.0010),
    (0.0950, 0.0165, 0.0134, 0.0008),
    (0.1230, 0.0159, 0.0129, 0.0004),
    (0.1440, 0.0170, 0.0137, 0.0010),
    (0.1550, 0.0177, 0.0142, 0.0016),
    (0.1600, 0.0173, 0.0138, 0.0016),
    (0.1632, 0.0158, 0.0125, 0.0016),
    (0.1646, 0.0138, 0.0108, 0.0016),
    (0.1650, 0.0116, 0.0090, 0.0016),
)


def _bridge(bm, ring_a, ring_b, skip=()):
    """Join two rings whose vertex counts are equal or an integer multiple apart."""
    if len(ring_a) == len(ring_b):
        n = len(ring_a)
        for i in range(n):
            if i not in skip:
                j = (i + 1) % n
                bm.faces.new((ring_a[i], ring_a[j], ring_b[j], ring_b[i]))
        return
    fine, coarse = (ring_a, ring_b) if len(ring_a) > len(ring_b) else (ring_b, ring_a)
    k = len(fine) // len(coarse)
    half = (k + 1) // 2
    for i, c0 in enumerate(coarse):
        c1 = coarse[(i + 1) % len(coarse)]
        run = [fine[(i * k + j) % len(fine)] for j in range(k + 1)]
        for j in range(k):
            bm.faces.new((run[j], run[j + 1], c0 if j < half else c1))
        bm.faces.new((run[half], c1, c0))


def _head_point(s, u, z=0.0):
    return Vector((X_HEAD - u, s, z))


def _octagon(top, bottom, half_width, cut):
    """Eight section corners; 7-0 is the top flat and 3-4 the bottom flat."""
    t, b = _head_point(*top), _head_point(*bottom)
    mid, up, hu = (t + b) * 0.5, (t - b).normalized(), (t - b).length * 0.5
    w = half_width
    section = (
        (hu, w - cut), (hu - cut, w), (cut - hu, w), (-hu, w - cut),
        (-hu, cut - w), (cut - hu, -w), (hu - cut, -w), (hu, cut - w),
    )
    return [mid + up * a + Vector((0.0, 0.0, z)) for a, z in section]


def _beveled(corners, bevel):
    points = []
    for i, p in enumerate(corners):
        for q in (corners[i - 1], corners[(i + 1) % 8]):
            points.append(p + (q - p).normalized() * bevel)
    return points


def _eye_loop(bm, u, start_deg, step_deg):
    return [
        bm.verts.new(_head_point(
            Y_EYE + EYE_HALF[0] * math.cos(math.radians(start_deg + step_deg * j)),
            u,
            EYE_HALF[1] * math.sin(math.radians(start_deg + step_deg * j)),
        ))
        for j in range(EYE_SEG)
    ]


def _claw_loop(bm, sign, station):
    """Six-sided prong section; the slot is wider on the outer curve so it bites nail heads."""
    deg, thick, spread, cut, slot, slot_bevel = station
    s0, u0, radius = CLAW_ARC
    a = math.radians(deg)
    top = (s0 + radius * math.sin(a), u0 - radius * (1.0 - math.cos(a)))
    bottom = (top[0] - thick * math.sin(a), top[1] - thick * math.cos(a))
    corners = _octagon(top, bottom, spread, cut)[:4]
    pts = [_head_point(*top, slot + slot_bevel), *corners, _head_point(*bottom, slot)]
    return [bm.verts.new((p.x, p.y, sign * p.z)) for p in pts]


def _head(forged, polished):
    bm = bmesh.new()
    sections = [_beveled(_octagon((s, h), (s, -h), h, h * OCT), 0.0012) for s, h in POLL]
    sections += [_beveled(_octagon(*spec), 0.0009) for spec in BLOCK]
    rings = [[bm.verts.new(p) for p in pts] for pts in sections]
    for i, (a, b) in enumerate(zip(rings, rings[1:])):
        _bridge(bm, a, b, skip=(7, 15) if i == EYE_FRONT else ())

    face_centre = bm.verts.new(_head_point(-0.0675, 0.0))  # slightly crowned striking face
    for i in range(16):
        bm.faces.new((rings[0][i], rings[0][(i + 1) % 16], face_centre))

    # through eye: both flats are pierced by an oval loop joined by the bore wall
    front, back = rings[EYE_FRONT], rings[EYE_FRONT + 1]
    step = 360.0 / EYE_SEG
    upper = _eye_loop(bm, 0.0145, 225.0, -step)
    lower = _eye_loop(bm, -0.0145, 135.0, step)
    _bridge(bm, upper, [front[15], front[0], back[0], back[15]])
    _bridge(bm, lower, [front[7], front[8], back[8], back[7]])
    _bridge(bm, upper, [lower[(EYE_SEG // 4 - j) % EYE_SEG] for j in range(EYE_SEG)])

    # crotch: the section splits into two closed loops that share one edge
    crotch = [bm.verts.new(p) for p in _octagon(*CROTCH)]
    mid_top = bm.verts.new(_head_point(*CROTCH[0]))
    mid_bottom = bm.verts.new(_head_point(*CROTCH[1]))
    mids = {7: [mid_top], 3: [mid_bottom]}
    last = rings[-1]
    for i in range(8):
        j = (i + 1) % 8
        bm.faces.new((last[2 * i], last[2 * i + 1], crotch[i]))
        bm.faces.new([last[2 * i + 1], last[2 * j], crotch[j], *mids.get(i, []), crotch[i]])
    for sign, order in ((1.0, (0, 1, 2, 3)), (-1.0, (7, 6, 5, 4))):
        loop = [mid_top, *(crotch[k] for k in order), mid_bottom]
        for station in CLAWS:
            following = _claw_loop(bm, sign, station)
            _bridge(bm, loop, following)
            loop = following
        bm.faces.new(loop)

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    head = new_mesh_object("forged_head", bm, mat=forged, auto_smooth_deg=38.0, weighted_normal=True)
    head.data.materials.append(polished)
    for poly in head.data.polygons:
        if poly.center.y < -0.0500 or poly.center.y > 0.0240:
            poly.material_index = 1
    # bright/dark borders must be UV island edges; inside an island they bake as texel stair-steps
    bm = bmesh.new()
    bm.from_mesh(head.data)
    for edge in bm.edges:
        edge.seam = len({face.material_index for face in edge.link_faces}) > 1
    bm.to_mesh(head.data)
    bm.free()
    return head


def _handle(hickory):
    bm = bmesh.new()
    power = 2.0 / 2.3  # slightly squared oval, the way a turned and shaved handle feels
    rings = []
    for x, hy, hz, offset in HANDLE:
        ring = []
        for k in range(HANDLE_SEG):
            c = math.cos(2.0 * math.pi * k / HANDLE_SEG)
            s = math.sin(2.0 * math.pi * k / HANDLE_SEG)
            ring.append(bm.verts.new((
                x,
                Y_EYE + offset + hy * math.copysign(abs(c) ** power, c),
                hz * math.copysign(abs(s) ** power, s),
            )))
        rings.append(ring)
    for a, b in zip(rings, rings[1:]):
        _bridge(bm, a, b)
    bm.faces.new(rings[0])
    bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return new_mesh_object("hickory_handle", bm, mat=hickory, auto_smooth_deg=40.0, weighted_normal=False)


def _lay_on_ground(objects):
    """Tilt the hammer onto its three real contact points: poll, claw tip and butt."""
    for obj in objects:
        obj.data.transform(obj.matrix_basis)
        obj.matrix_basis = Matrix.Identity(4)
    points = [v.co.copy() for obj in objects for v in obj.data.vertices]
    zones = (
        [p for p in points if p.x < -0.12 and p.y < -0.045],
        [p for p in points if p.y > 0.045],
        [p for p in points if p.x > 0.11],
    )
    rot = Matrix.Identity(3)
    for _ in range(8):
        a, b, c = (min((rot @ p for p in zone), key=lambda q: q.z) for zone in zones)
        normal = (b - a).cross(c - a).normalized()
        if normal.z < 0.0:
            normal.negate()
        rot = normal.rotation_difference(Vector((0.0, 0.0, 1.0))).to_matrix() @ rot
    lift = -min((rot @ p).z for p in points)
    placement = Matrix.Translation((0.0, 0.0, lift)) @ rot.to_4x4()
    for obj in objects:
        obj.data.transform(placement)


def build() -> dict:
    # pad islands with their own colour; the default copies the other steel across the seam
    bpy.context.scene.render.bake.margin_type = "EXTEND"
    forged = mat_metal("forged_steel", kind="forged_iron", wear=0.24, seed=1.0)
    polished = mat_metal("ground_steel", kind="brushed_steel", roughness=0.24, wear=0.16, seed=2.0)
    hickory = mat_wood(
        "hickory", finish="satin", wear=0.18, grain_axis="X",
        color_override=((0.58, 0.41, 0.23), (0.36, 0.22, 0.11)), seed=3.0,
    )
    wedge_wood = mat_wood("wedge_wood", species="walnut", finish="matte", grain_axis="X", seed=4.0)
    objects = [
        _head(forged, polished),
        _handle(hickory),
        make_beveled_box(
            "wooden_wedge", (0.0140, 0.0216, 0.0020), center=(-0.1577, Y_EYE, 0.0),
            bevel=0.0003, segments=1, mat=wedge_wood,
        ),
        make_beveled_box(
            "steel_wedge", (0.0140, 0.0026, 0.0124), center=(-0.1581, Y_EYE, 0.0),
            bevel=0.0004, segments=1, rotation=(math.radians(32.0), 0.0, 0.0), mat=polished,
        ),
    ]
    _lay_on_ground(objects)
    return {"objects": objects, "glass_objects": []}
