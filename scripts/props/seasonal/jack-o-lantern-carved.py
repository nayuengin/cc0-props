"""Hollow carved jack-o'-lantern with a notched lid and lit candle. Original procedural work, CC0 1.0."""

import math
from bisect import bisect_right

import bmesh
import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
from mathutils.interpolate import poly_3d_calc

from pipeline.craft_lib import boolean_cut, make_lathe, make_swept_tube, new_mesh_object
from pipeline.pbr_materials import mat_emissive, mat_fabric, mat_food

PROP_META = {
    "id": "jack-o-lantern-carved",
    "name_ja": "彫刻ジャック・オー・ランタン",
    "name_en": "Carved Halloween Jack-o-Lantern",
    "category": "seasonal",
    "budget_tier": "medium",
    "tex_res": 2048,
    "tags": [
        "ハロウィン", "かぼちゃ", "ジャック・オー・ランタン", "ランタン", "キャンドル", "秋", "季節",
        "halloween", "pumpkin", "jack-o-lantern", "lantern", "candle", "autumn", "seasonal",
    ],
    "description_ja": (
        "中身をくり抜き、三角の目と鼻、ギザギザの口を彫り抜いたハロウィンのかぼちゃランタンです。"
        "切り口には厚みのある淡い果肉が見え、中では火の灯ったキャンドルが温かく光ります。"
        "切り欠きで向きが合うふたは別体で、ねじれたヘタが付いています。"
    ),
    "description_en": (
        "A hollow carved pumpkin lantern with triangular eyes, a nose and a jagged grin cut right through "
        "a thick shell, exposing pale flesh. A lit wax pillar candle glows on the inner floor, and the "
        "separate lid is keyed by a notch and topped with a gnarled, curving stem."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("carved_face_walls", (0.0, -0.120, 0.105), (0.13, -0.34, 0.05)),
        ("lid_seam_notch_and_stem", (0.025, -0.035, 0.226), (0.12, -0.22, 0.15)),
        ("candle_through_mouth", (0.0, -0.060, 0.072), (0.02, -0.32, 0.0)),
        ("ground_contact_ribs", (0.050, -0.085, 0.014), (0.14, -0.30, 0.05)),
    ],
    "cross_sections": [
        ("shell_wall_lid_seat_and_candle", "X", 0.0),
        ("side_walls_and_stem_socket", "Y", 0.0),
    ],
}

SKIN, CAVITY, CUT = 0, 1, 2

GIRTH, HALF_H, SQUARENESS = 0.140, 0.118, 2.3
WALL = 0.017
FLOOR_Z = 0.024
KNIFE_DEPTH = 0.036

# Low enough that rim, wick and flame all sit inside the grin when seen from the front.
CANDLE_AT = (0.0, -0.014, 0.0)
WAX_TOP = 0.0505
FLAME_FOOT, FLAME_TIP = 0.0548, 0.0780
FLAME = (0.001, -0.014, 0.067)
GLOW_REACH = 0.095

# Nine uneven lobes with a crest dead ahead (-Y) so the nose sits on a full rib.
LOBE_JITTER = (0.0, 1.8, -1.6, 2.1, -1.9, 1.4, -1.5, 1.7, 0.0)
GROOVES = [math.radians(40 * k - 70 + j) for k, j in enumerate(LOBE_JITTER)]
GROOVES.append(GROOVES[0] + math.tau)
# Columns crowd toward the creases so each step turns the surface by a similar angle.
COLUMNS = [
    a + q * (b - a)
    for a, b in zip(GROOVES, GROOVES[1:])
    for q in (0.0, 0.07, 0.19, 0.36, 0.50, 0.64, 0.81, 0.93)
]
NOTCH_COLUMNS = (3, 4, 5)
# The hidden lip keeps every column around the notch and every second one elsewhere.
LIP_COLUMNS = [i for i in range(len(COLUMNS)) if i < 8 or i % 2 == 0]


def profile_row(turn_deg, radius, half_height, lift):
    """(r, z, nr, nz) on a superellipse where the outward normal has turned that far up from straight down."""
    turn = math.radians(turn_deg)
    nr, nz = math.sin(turn), -math.cos(turn)
    er, ez = nr * radius, abs(nz) * half_height
    k = 1 / (SQUARENESS - 1)
    span = (er ** (SQUARENESS * k) + ez ** (SQUARENESS * k)) ** (1 / SQUARENESS)
    return radius * er**k / span, lift + math.copysign(half_height * ez**k / span, nz), nr, nz


# No silhouette bend exceeds 8.5 degrees; steps tighten at the flat widest band, where chords run longest.
BODY_TURNS = (12, 20, 28, 36, 44, 52, 60.5, 69, 77, 84, 90, 96, 102.5, 110, 117.5, 125, 132.5, 140, 148, 156)
LIFT = -profile_row(BODY_TURNS[0], GIRTH, HALF_H, 0.0)[1]
# A zero normal keeps ribs out of this ring, so the underside closes with a flat cap.
UNDER_ROW = (0.024, 0.0065, 0.0, 0.0)
BODY_ROWS = [profile_row(turn, GIRTH, HALF_H, LIFT) for turn in BODY_TURNS]
CROWN_ROWS = [
    BODY_ROWS[-1],
    (0.0550, 0.2254, 0.21, 0.978),
    (0.0400, 0.2275, -0.03, 1.0),
    (0.0275, 0.2250, -0.37, 0.929),
    (0.0185, 0.2192, -0.50, 0.866),
]
INNER_ROWS = [profile_row(turn, GIRTH - WALL, HALF_H - 0.018, LIFT) for turn in (150, 120, 90, 60, 30)]
INNER_ROWS.append((0.040, FLOOR_Z, 0.0, 0.0))

# Face outlines in front view (x, z), counter-clockwise, with the inset reached at full knife depth.
MOUTH_HALF = [
    (0.0180, 0.0409), (0.0325, 0.0627), (0.0600, 0.0697), (0.0886, 0.1070),
    (0.0690, 0.0956), (0.0567, 0.0791), (0.0370, 0.0831), (0.0200, 0.0643),
]
MOUTH = [(0.0, 0.0520), *MOUTH_HALF, (0.0, 0.0780), *((-x, z) for x, z in reversed(MOUTH_HALF))]
FACE = [
    ([(-0.0750, 0.1300), (-0.0240, 0.1210), (-0.0450, 0.1720)], 0.0050),
    ([(0.0235, 0.1225), (0.0755, 0.1290), (0.0470, 0.1705)], 0.0050),
    ([(-0.0135, 0.0985), (0.0135, 0.0975), (0.0010, 0.1220)], 0.0042),
    (MOUTH, 0.0036),
]


def groove(theta):
    """1 in the crease between two lobes, 0 on a lobe's crest."""
    theta = (theta - GROOVES[0]) % math.tau + GROOVES[0]
    k = min(bisect_right(GROOVES, theta), len(GROOVES) - 1) - 1
    q = (theta - GROOVES[k]) / (GROOVES[k + 1] - GROOVES[k])
    return 1 - max(0.0, math.sin(math.pi * q)) ** 0.7


def skin_point(row, theta, rib_scale=1.0):
    """Push a profile row in along its normal by the rib depth, with a slightly lopsided girth."""
    r, z, nr, nz = row
    sink = 0.0105 * (r / GIRTH) ** 0.75 * groove(theta) * rib_scale
    reach = (r - nr * sink) * (1 + 0.010 * math.sin(2 * theta + 0.6) + 0.007 * math.sin(3 * theta + 2.0))
    return Vector((1.01 * reach * math.cos(theta), 1.015 * reach * math.sin(theta), z - nz * sink))


def crown_row(radius):
    """Profile row interpolated on the crown at a given radius."""
    for wide, narrow in zip(CROWN_ROWS, CROWN_ROWS[1:]):
        if narrow[0] <= radius <= wide[0]:
            f = (wide[0] - radius) / (wide[0] - narrow[0])
            return tuple(a + f * (b - a) for a, b in zip(wide, narrow))
    raise ValueError(f"radius {radius} is off the crown")


def skin_radius(theta, z):
    """Horizontal distance from the axis to the ribbed skin."""
    points = [skin_point(row, theta) for row in BODY_ROWS]
    for low, high in zip(points, points[1:]):
        if low.z <= z <= high.z:
            return low.lerp(high, (z - low.z) / (high.z - low.z)).xy.length
    raise ValueError(f"height {z} is off the body")


def inset(outline, amounts):
    """Shrink a counter-clockwise outline by per-corner mitred offsets, capped so acute corners survive."""
    points = [Vector(p) for p in outline]
    moved = []
    for i, (p, amount) in enumerate(zip(points, amounts)):
        into = (p - points[i - 1]).normalized()
        out = (points[(i + 1) % len(points)] - p).normalized()
        left = Vector((-into.y, into.x))
        mitre = (left + Vector((-out.y, out.x))).normalized()
        moved.append(p + mitre * amount * min(1 / max(mitre.dot(left), 1e-3), 2.5))
    return moved


def lid_cut():
    """Matching (rim edge, rim lip, lid edge, lid lip) rings of the slanted, notched knife cut."""
    plan = []
    for i, theta in enumerate(COLUMNS):
        radius = 0.068 if i in NOTCH_COLUMNS else 0.055
        plan.append(Vector((radius * math.cos(theta), radius * math.sin(theta))))

    def on_crown(outline):
        return [skin_point(crown_row(p.length), math.atan2(p.y, p.x)) for p in outline]

    # The hand-cut kerf wanders from 2.4 mm to a near-touching 0.8 mm at the skin.
    kerf = [0.0016 + 0.0008 * math.sin(3 * theta + 1.0) for theta in COLUMNS]
    rim_edge, lid_edge = on_crown(plan), on_crown(inset(plan, kerf))
    rim_lip, lid_lip = [], []
    for i in LIP_COLUMNS:
        outward = plan[i].normalized().to_3d()
        lip = rim_edge[i] - outward * 0.013 - Vector((0.0, 0.0, 0.0185))
        rim_lip.append(lip)
        # At the lip the kerf closes to a 0.8 mm bite, where the lid rests.
        lid_lip.append(lip + outward * 0.0008)
    return rim_edge, rim_lip, lid_edge, lid_lip


def add_ring(bm, points):
    return [bm.verts.new(p) for p in points]


def row_ring(bm, row, columns=COLUMNS, rib_scale=1.0):
    return add_ring(bm, [skin_point(row, theta, rib_scale) for theta in columns])


def bridge(bm, wide, narrow, slot):
    """Join two rings; a sparser `narrow` ring is zipped onto the wide columns that share its angles."""
    count = len(wide)
    anchors = range(count)
    if len(narrow) < count:
        aims = [v.co.xy.normalized() for v in wide]
        anchors = [max(range(count), key=lambda i, aim=v.co.xy.normalized(): aims[i].dot(aim)) for v in narrow]
    for k, start in enumerate(anchors):
        n0, n1 = narrow[k], narrow[(k + 1) % len(narrow)]
        span = (anchors[(k + 1) % len(narrow)] - start) % count
        run = [wide[(start + i) % count] for i in range(span + 1)]
        if span == 1:
            faces = [(*run, n1, n0)]
        else:
            faces = [(run[i], run[i + 1], n0 if i < span // 2 else n1) for i in range(span)]
            faces.append((run[span // 2], n1, n0))
        for verts in faces:
            bm.faces.new(verts).material_index = slot


def mark_seams(bm):
    """Split UV islands wherever two materials meet, so no texel is shared across a cut edge."""
    for edge in bm.edges:
        edge.seam = len({f.material_index for f in edge.link_faces}) > 1


def to_object(name, bm, mats):
    """Object with one slot per pumpkin material (skin, cavity, cut) from a closed bmesh."""
    mark_seams(bm)
    obj = new_mesh_object(name, bm, mat=mats[0], weighted_normal=False)
    for mat in mats[1:]:
        obj.data.materials.append(mat)
    return obj


def reference_skin():
    """Uncut ribbed skin as (verts, tris, smooth normals), the shading source for body and lid."""
    bm = bmesh.new()
    rings = [row_ring(bm, row) for row in (UNDER_ROW, *BODY_ROWS, *CROWN_ROWS[1:])]
    for low, high in zip(rings, rings[1:]):
        bridge(bm, low, high, SKIN)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    bm.verts.index_update()
    bm.normal_update()
    verts = [v.co.copy() for v in bm.verts]
    normals = [v.normal.copy() for v in bm.verts]
    tris = [[v.index for v in f.verts] for f in bm.faces]
    bm.free()
    return verts, tris, normals


def shade_from(obj, reference):
    """Give skin corners the uncut pumpkin's normals so carving leaves no shading dents."""
    verts, tris, normals = reference
    tree = BVHTree.FromPolygons(verts, tris)
    mesh = obj.data
    custom = [(0.0, 0.0, 0.0)] * len(mesh.loops)
    for poly in mesh.polygons:
        if poly.material_index != SKIN:
            continue
        for corner in poly.loop_indices:
            co = mesh.vertices[mesh.loops[corner].vertex_index].co
            tri = tris[tree.find_nearest(co)[2]]
            weights = poly_3d_calc([verts[i] for i in tri], co)
            custom[corner] = sum((normals[i] * w for i, w in zip(tri, weights)), Vector()).normalized()
            assert custom[corner].dot(poly.normal) > 0, "skin shading points into the pumpkin"
    mesh.normals_split_custom_set(custom)
    return obj


def add_knife_cut(bm, outline, taper):
    """Loft one hole from flat blade strokes that share one aim and close in evenly with depth."""
    rind = []
    for x, z in outline:
        aim = math.asin(x / GIRTH) - math.pi / 2
        reach = skin_radius(aim, z)
        rind.append(Vector((reach * math.cos(aim), reach * math.sin(aim), z)))
    inward = -sum(rind, Vector()).xy.normalized().to_3d()
    across = inward.cross(Vector((0.0, 0.0, 1.0)))
    flat = [Vector((p.dot(across), p.z)) for p in rind]
    closing = [m - p for p, m in zip(flat, inset(flat, [taper] * len(flat)))]
    rings = []
    for depth in (-0.030, KNIFE_DEPTH):
        part = depth / KNIFE_DEPTH
        rings.append(add_ring(bm, [
            p + inward * depth + across * (c.x * part) + Vector((0.0, 0.0, c.y * part))
            for p, c in zip(rind, closing)
        ]))
    bridge(bm, *rings, CUT)
    caps = [bm.faces.new(ring) for ring in rings]
    for cap in caps:
        cap.material_index = CUT
    bmesh.ops.triangulate(bm, faces=caps)


def build_shell(mats, reference):
    """Ribbed lathe of closed outer and inner profiles with the face cut right through it."""
    rim_edge, rim_lip, _, _ = lid_cut()
    bm = bmesh.new()
    under = row_ring(bm, UNDER_ROW, COLUMNS[::4])
    bm.faces.new(under).material_index = SKIN
    outer = [row_ring(bm, row) for row in BODY_ROWS] + [add_ring(bm, rim_edge)]
    bridge(bm, outer[0], under, SKIN)
    for low, high in zip(outer, outer[1:]):
        bridge(bm, low, high, SKIN)
    lip = add_ring(bm, rim_lip)
    bridge(bm, outer[-1], lip, CUT)
    inner = [row_ring(bm, row, COLUMNS[::4], 0.4) for row in INNER_ROWS]
    for high, low in zip([lip, *inner], inner):
        bridge(bm, high, low, CAVITY)
    bm.faces.new(inner[-1]).material_index = CAVITY
    raw = to_object("pumpkin_shell_raw", bm, mats)

    knife = bmesh.new()
    for outline, taper in FACE:
        add_knife_cut(knife, outline, taper)
    carved = boolean_cut(raw, to_object("face_knife", knife, mats)) or raw

    bm = bmesh.new()
    bm.from_mesh(carved.data)
    bpy.data.objects.remove(carved, do_unlink=True)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=2e-5)
    bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=2e-5)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    # Four holes through one closed shell means genus 4, i.e. V - E + F = -6.
    euler = len(bm.verts) - len(bm.edges) + len(bm.faces)
    assert euler == -6, f"face is not cut cleanly through the shell (Euler {euler})"
    return shade_from(to_object("pumpkin_shell", bm, mats), reference)


def build_lid(mats, reference):
    """Lid plug sharing the shell's ribs, notch and slanted seat."""
    _, _, edge, lip = lid_cut()
    bm = bmesh.new()
    rim, seat = add_ring(bm, edge), add_ring(bm, lip)
    crown, dimple = (row_ring(bm, row, COLUMNS[::2]) for row in CROWN_ROWS[2:4])
    foot = row_ring(bm, CROWN_ROWS[4], COLUMNS[::4])
    plug = row_ring(bm, (0.026, 0.1985, 0.0, 0.0), COLUMNS[::4])
    for wide, narrow in ((rim, crown), (crown, dimple), (dimple, foot)):
        bridge(bm, wide, narrow, SKIN)
    bm.faces.new(foot).material_index = SKIN
    bridge(bm, rim, seat, CUT)
    bridge(bm, seat, plug, CAVITY)
    bm.faces.new(plug).material_index = CAVITY
    return shade_from(to_object("pumpkin_lid", bm, mats), reference)


def build_stem(bark, cut_end):
    """Five-ridged stem that flares into the lid's dimple, twists, leans and ends in a clean cut."""
    spine = [
        (0.0000, 0.0000, 0.2130, 0.0295, 0.20), (0.0005, 0.0005, 0.2255, 0.0188, 0.18),
        (0.0015, 0.0010, 0.2340, 0.0155, 0.16), (0.0040, 0.0022, 0.2440, 0.0140, 0.14),
        (0.0080, 0.0035, 0.2545, 0.0132, 0.13), (0.0135, 0.0045, 0.2645, 0.0130, 0.12),
        (0.0200, 0.0050, 0.2735, 0.0131, 0.12), (0.0270, 0.0050, 0.2815, 0.0138, 0.13),
        (0.0335, 0.0045, 0.2875, 0.0152, 0.14),
    ]
    centres = [Vector(s[:3]) for s in spine]
    bm = bmesh.new()
    # (cos, sin) around the flutes plus length in mean radii: the frame the bark's fibres are drawn in.
    fibre = bm.verts.layers.float_vector.new("fibre")
    rings, length = [], 0.0
    for i, (*_, radius, ridge) in enumerate(spine):
        before = centres[max(i - 1, 0)]
        length += (centres[i] - before).length / 0.014
        along = (centres[min(i + 1, len(spine) - 1)] - before).normalized()
        across = (Vector((1.0, 0.0, 0.0)) - along * along.x).normalized()
        beside = along.cross(across)
        ring = []
        for j in range(20):
            psi = math.tau * j / 20
            knot = 0.045 * math.sin(2 * psi + 1.7 * i) if i else 0.0
            reach = radius * (1 + ridge * math.cos(5 * psi) + knot)
            swing = psi + 0.10 * i
            vert = bm.verts.new(centres[i] + (across * math.cos(swing) + beside * math.sin(swing)) * reach)
            vert[fibre] = (math.cos(psi), math.sin(psi), length)
            ring.append(vert)
        rings.append(ring)
    for low, high in zip(rings, rings[1:]):
        bridge(bm, low, high, 0)
    bm.faces.new(rings[0])
    hollow = bm.verts.new(centres[-1] - along * 0.0018)
    hollow[fibre] = (0.0, 0.0, length)
    for j in range(20):
        bm.faces.new((rings[-1][j], rings[-1][(j + 1) % 20], hollow)).material_index = 1
    mark_seams(bm)
    stem = new_mesh_object("pumpkin_stem", bm, mat=bark)
    stem.data.materials.append(cut_end)
    return stem


def build_candle(wax, wick_mat, flame_mat):
    """Burnt-down pillar candle bedded on the cavity floor, with runs of wax and a leaning flame."""
    side, top = 0.0190, WAX_TOP
    pillar = make_lathe(
        "candle_wax",
        [
            (side, FLOOR_Z - 0.0015), (side, top - 0.0020), (side - 0.0014, top),
            (side - 0.0036, top - 0.0006), (0.0125, top - 0.0044), (0.0055, top - 0.0052),
        ],
        segments=18, close_bottom=True, close_top=True, mat=wax,
    )
    for v in pillar.data.vertices:
        if v.co.z > top - 0.0030:
            theta = math.atan2(v.co.y, v.co.x)
            v.co.z += 0.0014 * math.sin(2 * theta + 0.5) + 0.0007 * math.sin(5 * theta)
    parts = [pillar]
    for label, theta, end, bulb in (("a", -2.05, 0.033, 0.0029), ("b", -1.05, 0.039, 0.0025)):
        points = [
            Vector((math.cos(theta) * r, math.sin(theta) * r, z))
            for r, z in ((side - 0.0025, top), (side - 0.0002, top - 0.0045), (side + 0.0002, (top + end) / 2), (side, end))
        ]
        parts.append(make_swept_tube(
            f"candle_run_{label}", points, [0.0016, 0.0022, 0.0020, bulb], ring_segs=8, mat=wax,
        ))
    base = top - 0.0052
    parts.append(make_swept_tube(
        "candle_wick",
        [Vector((0.0, 0.0, base - 0.0040)), Vector((0.0, 0.0, base + 0.0060)), Vector((0.0014, 0.0, base + 0.0130))],
        [0.0011, 0.0011, 0.0009], ring_segs=5, mat=wick_mat,
    ))
    flame = make_lathe(
        "candle_flame",
        [
            (0.0012, 0.0), (0.0040, 0.0028), (0.0056, 0.0075), (0.0052, 0.0125),
            (0.0032, 0.0180), (0.0006, FLAME_TIP - FLAME_FOOT),
        ],
        segments=10, center=(0.0, 0.0, FLAME_FOOT), close_bottom=True, close_top=True, mat=flame_mat,
    )
    for v in flame.data.vertices:
        rise = (v.co.z - FLAME_FOOT) / (FLAME_TIP - FLAME_FOOT)
        v.co.x += 0.0035 * rise * rise
    parts.append(flame)
    for part in parts:
        part.data.transform(Matrix.Translation(CANDLE_AT))
    return parts


def principled(mat):
    return next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")


def wire(mat, node, sockets):
    """Link or set each listed input of a shader node."""
    for key, value in sockets.items():
        if isinstance(value, bpy.types.NodeSocket):
            mat.node_tree.links.new(value, node.inputs[key])
        else:
            node.inputs[key].default_value = value


def add_node(mat, kind, sockets, **settings):
    """Create a shader node, wire its listed inputs and return its outputs."""
    node = mat.node_tree.nodes.new("ShaderNode" + kind)
    for name, value in settings.items():
        setattr(node, name, value)
    wire(mat, node, sockets)
    return node.outputs


def add_candle_glow(mat):
    """Bake the flame's light into the flesh: strongest level with the flame, dying away above, below and behind."""
    place = add_node(mat, "TexCoord", {})["Object"]
    to_flame = add_node(mat, "VectorMath", {0: FLAME, 1: place}, operation="SUBTRACT")["Vector"]
    distance = add_node(mat, "VectorMath", {0: to_flame}, operation="LENGTH")["Value"]
    aim = add_node(mat, "VectorMath", {0: to_flame}, operation="NORMALIZE")["Vector"]
    climb = add_node(mat, "SeparateXYZ", {0: aim})["Z"]
    normal = add_node(mat, "NewGeometry", {})["Normal"]
    facing = add_node(mat, "VectorMath", {0: aim, 1: normal}, operation="DOT_PRODUCT")["Value"]
    near = add_node(mat, "Math", {0: GLOW_REACH, 1: distance}, operation="DIVIDE")["Value"]
    light = add_node(mat, "Math", {0: near, 1: 3.0}, operation="POWER")["Value"]
    # Grazing walls, the ceiling a slim flame barely lights, and the floor in the candle's own shadow.
    for value, dark, lit in ((facing, -0.30, 1.0), (climb, -0.85, -0.05), (climb, 0.70, 0.15)):
        fade = add_node(
            mat, "MapRange", {"Value": value, "From Min": dark, "From Max": lit}, interpolation_type="SMOOTHSTEP",
        )["Result"]
        light = add_node(mat, "Math", {0: light, 1: fade}, operation="MULTIPLY")["Value"]
    tint = add_node(mat, "VectorMath", {0: (1.0, 0.45, 0.11), 3: light}, operation="SCALE")["Vector"]
    wire(mat, principled(mat), {"Emission Color": tint, "Emission Strength": 1.0})
    return mat


def emit_by_height(mat, low, high):
    """Blend the baked emission colour between two (height, colour) stops."""
    place = add_node(mat, "TexCoord", {})["Object"]
    height = add_node(mat, "SeparateXYZ", {0: place})["Z"]
    rise = add_node(
        mat, "MapRange", {"Value": height, "From Min": low[0], "From Max": high[0]}, interpolation_type="SMOOTHSTEP",
    )["Result"]
    span = Vector(high[1]) - Vector(low[1])
    tint = add_node(mat, "VectorMath", {0: rise, 1: span, 2: low[1]}, operation="MULTIPLY_ADD")["Vector"]
    wire(mat, principled(mat), {"Emission Color": tint})
    return mat


def add_freckles(mat):
    """Fleck the rind with pale lenticels and let its sheen wander a little."""
    shader = principled(mat)
    base = shader.inputs["Base Color"].links[0].from_socket
    place = add_node(mat, "TexCoord", {})["Object"]
    patch = add_node(mat, "TexNoise", {"Vector": place, "Scale": 45.0, "Detail": 3.0})["Fac"]
    spot = add_node(mat, "TexVoronoi", {"Vector": place, "Scale": 160.0})["Distance"]
    fleck = add_node(mat, "MapRange", {"Value": spot, "From Min": 0.26, "From Max": 0.10})["Result"]
    fleck = add_node(mat, "Math", {0: fleck, 1: patch}, operation="MULTIPLY")["Value"]
    tint = add_node(mat, "VectorMath", {0: fleck, 1: (0.12, 0.20, 0.06), 2: base}, operation="MULTIPLY_ADD")["Vector"]
    sheen = add_node(
        mat, "MapRange", {"Value": patch, "From Min": 0.3, "From Max": 0.7, "To Min": 0.36, "To Max": 0.54},
    )["Result"]
    wire(mat, shader, {"Base Color": tint, "Roughness": sheen})
    return mat


def mat_stem(name, light, dark, seed):
    """Dry stem tissue with soft streaks that follow the flutes through the mesh's `fibre` coordinates."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    along = add_node(mat, "Attribute", {}, attribute_name="fibre")["Vector"]
    strand = add_node(
        mat, "VectorMath", {0: along, 1: (4.0, 4.0, 0.45), 2: (seed, seed, seed)}, operation="MULTIPLY_ADD",
    )["Vector"]
    streak = add_node(mat, "TexNoise", {"Vector": strand, "Scale": 1.0, "Detail": 3.0})["Fac"]
    tone = add_node(
        mat, "MapRange", {"Value": streak, "From Min": 0.28, "From Max": 0.72}, interpolation_type="SMOOTHSTEP",
    )["Result"]
    span = Vector(light) - Vector(dark)
    colour = add_node(mat, "VectorMath", {0: tone, 1: span, 2: dark}, operation="MULTIPLY_ADD")["Vector"]
    relief = add_node(mat, "Bump", {"Strength": 0.35, "Distance": 0.0008, "Height": streak})["Normal"]
    wire(mat, principled(mat), {"Base Color": colour, "Roughness": 0.80, "Normal": relief})
    return mat


def build() -> dict:
    pumpkin = (
        add_freckles(mat_food("pumpkin_skin", kind="pumpkin", color=(0.76, 0.21, 0.02), seed=2.0)),
        # Scraped cavity flesh is deeper than the fresh cuts, so light does not even out by bouncing around inside.
        add_candle_glow(mat_food("pumpkin_cavity", kind="crumb", color=(0.64, 0.31, 0.08), seed=5.0)),
        add_candle_glow(mat_food("pumpkin_cut_flesh", kind="cream", color=(0.90, 0.64, 0.28), seed=7.0)),
    )
    bark = mat_stem("stem_bark", light=(0.36, 0.33, 0.16), dark=(0.18, 0.155, 0.07), seed=3.0)
    cut_end = mat_stem("stem_cut", light=(0.60, 0.53, 0.33), dark=(0.45, 0.38, 0.21), seed=8.0)
    # Only the last 12 mm of wax glows, which leaves ordinary shading to round off the pillar below.
    wax = emit_by_height(
        mat_emissive("candle_wax", strength=0.45, base_color=(0.90, 0.80, 0.60)),
        (WAX_TOP - 0.012, (0.0, 0.0, 0.0)), (WAX_TOP, (1.0, 0.62, 0.30)),
    )
    wick_mat = mat_fabric("candle_wick", color=(0.03, 0.025, 0.02), weave="linen", seed=1.0)
    flame_mat = emit_by_height(
        mat_emissive("candle_flame", color=(1.0, 0.56, 0.16), strength=6.0),
        (FLAME_FOOT, (1.0, 0.86, 0.50)), (FLAME_TIP, (1.0, 0.42, 0.08)),
    )

    reference = reference_skin()
    objects = [
        build_shell(pumpkin, reference),
        build_lid(pumpkin, reference),
        build_stem(bark, cut_end),
        *build_candle(wax, wick_mat, flame_mat),
    ]
    return {"objects": objects, "glass_objects": []}
