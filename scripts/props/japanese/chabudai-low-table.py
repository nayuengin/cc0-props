"""Round walnut chabudai low table: original procedural geometry, CC0 1.0."""

import math

import bmesh
from mathutils import Vector

from pipeline.craft_lib import make_beveled_box, new_mesh_object
from pipeline.pbr_materials import WOOD_PALETTES, mat_metal, mat_wood

PROP_META = {
    "id": "chabudai-low-table",
    "name_ja": "丸型ウォールナットちゃぶ台",
    "name_en": "Round Walnut Chabudai Low Table",
    "category": "japanese",
    "budget_tier": "furniture",
    "tex_res": 1024,
    "tags": [
        "ちゃぶ台", "座卓", "丸テーブル", "ウォールナット", "折りたたみ脚", "和室", "昭和",
        "chabudai", "low table", "round table", "walnut", "folding legs", "japanese",
    ],
    "description_ja": (
        "直径85cm、高さ33cmの丸いちゃぶ台です。ウォールナットの板を矧ぎ合わせた天板は縁をなだらかに丸め、"
        "裏側を輪形の幕板と二本の桟で支えています。外側へゆるく弧を描く四本の脚は、真鍮のピンを通した"
        "木の継ぎ手を軸に内側へ畳む構造で、斜めの支え棒で固定します。モデルは脚を開いた状態です。"
    ),
    "description_en": (
        "A round chabudai, 85 cm across and 33 cm high. The edge-glued walnut top has a soft bullnose rim and is "
        "carried by a circular apron and two battens. Four bowed, tapered legs pivot on brass pins in wooden "
        "knuckle blocks and are held open by diagonal lock struts. Modelled with the legs open."
    ),
    "collider_mode": "boxes",
    "closeup_targets": [
        ("folding_knuckle_and_brass_pin", (-0.205, -0.205, 0.252), (0.16, -0.26, -0.05)),
        ("strut_foot_hinge_plate_and_screws", (-0.209, 0.209, 0.150), (-0.019, -0.214, 0.012)),
        ("lock_strut_and_keeper", (0.165, -0.165, 0.235), (-0.18, -0.20, -0.13)),
    ],
    "cross_sections": [
        ("apron_and_batten_housing", "X", 0.055),
        ("leg_knuckle_and_strut", "Y", -0.205),
    ],
}

TAU = math.tau
TOP_SEGS, UNDER_Z = 64, 0.304
BOARD_JOINTS = (-0.255, -0.085, 0.085, 0.255)
APRON_R, APRON_T, APRON_Z = 0.345, 0.018, 0.268
HOUSED = UNDER_Z + 0.004  # depth to which every under-top part is let into the top

# Leg-local axes: r outward, t across the leg, z up. Pivot-to-foot (256 mm) is shorter than the
# pivot radius, so the four legs fold flat toward the centre without meeting.
PIVOT = (0.290, 0.256)
LEG_CURVE = (PIVOT, (0.316, 0.180), (0.344, 0.092), (0.322, 0.0))
LEG_STEPS = 12
TONGUE_R, TONGUE_HALF = 0.0175, 0.0132
CHEEK_R, CHEEK_IN, CHEEK_OUT = 0.026, 0.014, 0.031
STRUT_HALF, STRUT_W = 0.0085, 0.0075
STRUT_PIN_Z, STRUT_END = 0.150, (0.183, 0.2994)
PLATE_T, PLATE_PROUD = 0.0020, 0.0003  # brass stock, and the part of it left above the leg face
SCREW_R, SLOT_HALF = 0.0027, 0.00045


def _arc(start, stop, steps):
    """Angles in radians from `start` to `stop` degrees, both ends included."""
    return [math.radians(start + (stop - start) * k / steps) for k in range(steps + 1)]


def _unit(a, b):
    size = math.hypot(a, b)
    return a / size, b / size


def _finish(name, bm, mat, smooth):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth)


def _strips(bm, loops):
    """Quad strips between consecutive closed loops of equal length."""
    for a, b in zip(loops, loops[1:]):
        for k in range(len(a)):
            n = (k + 1) % len(a)
            bm.faces.new((a[k], b[k], b[n], a[n]))


def _loft(name, rings, mat, smooth=50.0):
    bm = bmesh.new()
    loops = [[bm.verts.new(p) for p in ring] for ring in rings]
    _strips(bm, loops)
    bm.faces.new(loops[0])
    bm.faces.new(loops[-1])
    return _finish(name, bm, mat, smooth)


def _inset(points, d):
    """Mitred inward offset of a simple polygon of either winding."""
    pairs = list(zip(points, points[1:] + points[:1]))
    turn = math.copysign(d, sum(a[0] * b[1] - b[0] * a[1] for a, b in pairs))
    edges = [_unit(b[0] - a[0], b[1] - a[1]) for a, b in pairs]
    moved = []
    for (px, py), e0, e1 in zip(points, edges[-1:] + edges[:-1], edges):
        nx, ny = -(e0[1] + e1[1]), e0[0] + e1[0]
        k = 2.0 * turn / (nx * nx + ny * ny)
        moved.append((px + nx * k, py + ny * k))
    return moved


def _plate(name, outline, half, bevel, place, mat):
    """Extrude a 2D outline to +-half with bevelled rims; `place(a, b, w)` lifts it to world."""
    inner = _inset(outline, bevel)
    layers = ((inner, -half), (outline, bevel - half), (outline, half - bevel), (inner, half))
    return _loft(name, [[place(a, b, w) for a, b in pts] for pts, w in layers], mat)


def _pin(name, half_profile, segs, place, mat):
    """Turned pin, symmetric about the joint: (axial, radius) from the pole of the head inward."""
    bm = bmesh.new()
    pole, body = half_profile[0][0], half_profile[1:]
    stations = [(-w, r) for w, r in body] + [(w, r) for w, r in reversed(body)]
    loops = [
        [bm.verts.new(place(r * math.cos(TAU * k / segs), r * math.sin(TAU * k / segs), w)) for k in range(segs)]
        for w, r in stations
    ]
    _strips(bm, loops)
    for w, ring in ((-pole, loops[0]), (pole, loops[-1])):
        hub = bm.verts.new(place(0.0, 0.0, w))
        for k, v in enumerate(ring):
            bm.faces.new((hub, v, ring[(k + 1) % segs]))
    return _finish(name, bm, mat, 40.0)


def _screw(name, seat, turn, place, mat):
    """Raised countersunk wood screw: slotted crown on a flush rim, tapering to a point inside the leg."""
    bm = bmesh.new()

    def half_ring(radius, lift, start, steps):
        slot = math.degrees(math.asin(SLOT_HALF / radius))
        return [
            bm.verts.new(place(radius * math.cos(a + turn), seat + radius * math.sin(a + turn), lift))
            for a in _arc(start + slot, start + 180 - slot, steps)
        ]

    rim = []
    for start in (0, 180):
        low, top = half_ring(SCREW_R, 0.0001, start, 5), half_ring(0.6 * SCREW_R, 0.0007, start, 3)
        bm.faces.new((low[0], low[1], top[0]))
        for k in range(3):
            bm.faces.new((low[k + 1], low[k + 2], top[k + 1], top[k]))
        bm.faces.new((low[4], low[5], top[3]))
        bm.faces.new(top)
        bm.faces.new((low[0], top[0], top[3], low[5]))  # wall of the slot
        rim += low
    bm.faces.new((rim[0], rim[5], rim[6], rim[11]))  # floor of the slot
    tip = bm.verts.new(place(0.0, seat, -0.010))
    for a, b in zip(rim, rim[1:] + rim[:1]):
        bm.faces.new((a, b, tip))
    return _finish(name, bm, mat, 35.0)


def _ring(bm, r, z, segs):
    return [bm.verts.new((r * math.cos(TAU * k / segs), r * math.sin(TAU * k / segs), z)) for k in range(segs)]


def _tabletop(boards):
    """Edge-glued top: a soft round-over above, a longer sweep below, one material per board."""
    rim = [(0.415 + 0.010 * math.sin(a), 0.3195 + 0.0105 * math.cos(a)) for a in _arc(0, 90, 4)]
    # Equal tangent steps, not equal ellipse angles, keep the tight nose of the sweep from faceting.
    sweep = [math.atan2(0.0155 * math.sin(a), 0.032 * math.cos(a)) for a in _arc(90 / 5, 90, 4)]
    rim += [(0.393 + 0.032 * math.cos(a), 0.3195 - 0.0155 * math.sin(a)) for a in sweep]
    bm = bmesh.new()
    loops = [_ring(bm, r, z, TOP_SEGS) for r, z in rim]
    _strips(bm, loops)
    bm.faces.new(loops[0])
    bm.faces.new(loops[-1])
    for y in BOARD_JOINTS:
        bmesh.ops.bisect_plane(
            bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], dist=1e-6, plane_co=(0.0, y, 0.0), plane_no=(0.0, 1.0, 0.0),
        )
    for face in bm.faces:
        board = sum(face.calc_center_median().y > y for y in BOARD_JOINTS)
        face.material_index = board % len(boards)
    top = _finish("walnut_tabletop", bm, boards[0], 35.0)
    for mat in boards[1:]:
        top.data.materials.append(mat)
    assert {p.material_index for p in top.data.polygons} == set(range(len(boards))), "boards lost their material"
    return top


def _apron(mat):
    """Bent ring let 5 mm into the underside, with softened lower edges."""
    inner, low, lip = APRON_R - APRON_T, APRON_Z, 0.0045
    soft = lip * (1.0 - math.sqrt(0.5))
    section = (
        (APRON_R, UNDER_Z + 0.005), (inner, UNDER_Z + 0.005), (inner, low + lip),
        (inner + lip, low), (APRON_R - lip, low), (APRON_R - soft, low + soft), (APRON_R, low + lip),
    )
    bm = bmesh.new()
    loops = [_ring(bm, r, z, 64) for r, z in section]
    _strips(bm, loops + loops[:1])
    return _finish("under_apron_ring", bm, mat, 50.0)


def _leg_section(t):
    """Bowed centreline (r, z) and half-thickness, tapering from knuckle to foot."""
    k = ((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3)
    r, z = (sum(w * p[axis] for w, p in zip(k, LEG_CURVE)) for axis in (0, 1))
    return r, z, 0.0195 - 0.0070 * t


def _leg_height(t):
    return _leg_section(t)[1]


def _leg_lean(t):
    """Angle of the centreline from vertical."""
    k = ((1 - t) ** 2, 2 * t * (1 - t), t * t)
    dr, dz = (sum(w * (b[axis] - a[axis]) for w, a, b in zip(k, LEG_CURVE, LEG_CURVE[1:])) for axis in (0, 1))
    return math.atan2(dr, -dz)


def _leg_at(measure, value):
    """Curve parameter where `measure`, which must fall steadily from knuckle to foot, reaches `value`."""
    low, high = 0.0, 1.0
    for _ in range(40):
        mid = (low + high) / 2
        low, high = (mid, high) if measure(mid) > value else (low, mid)
    return low


def _leg_inner_face(z):
    r, _, half = _leg_section(_leg_at(_leg_height, z))
    return r - half


def _round_rect(a, b, corner):
    return [
        (sa * (a - corner) + corner * math.cos(w), sb * (b - corner) + corner * math.sin(w))
        for (sa, sb), start in zip(((1, 1), (-1, 1), (-1, -1), (1, -1)), (0, 90, 180, 270))
        for w in _arc(start, start + 90, 2)
    ]


def _leg(name, at, mat):
    """Tongue rounded about the pin, crisp shoulder under the knuckle, bowed taper, flat chamfered foot."""
    rings = []

    def ring(r, z, a, b, corner):
        rings.append([at(r + u, v, z) for u, v in _round_rect(a, b, corner)])

    for a in _arc(76, 0, 2):
        ring(PIVOT[0], PIVOT[1] + TONGUE_R * math.sin(a), TONGUE_R * math.cos(a), TONGUE_HALF, 0.0015)
    r, z, _ = _leg_section(0.115)
    ring(r, z, TONGUE_R, TONGUE_HALF, 0.0015)
    # Equal turns between rings, not equal lengths: the bend tightens toward the foot.
    start, stop = _leg_lean(0.125), _leg_lean(_leg_at(_leg_height, 0.0025))
    bow = [_leg_section(_leg_at(_leg_lean, start + (stop - start) * k / LEG_STEPS)) for k in range(LEG_STEPS + 1)]
    for side in (-1, 1):
        chords = [math.atan2(r1 - r0 + side * (h1 - h0), z0 - z1) for (r0, z0, h0), (r1, z1, h1) in zip(bow, bow[1:])]
        kink = max(abs(a - b) for a, b in zip(chords, chords[1:]))
        assert kink < math.radians(3.0), f"leg outline kinks by {math.degrees(kink):.2f} degrees"
    for r, z, half in bow:
        ring(r, z, half, half, 0.0055)
    ring(r, 0.0, half - 0.002, half - 0.002, 0.0035)
    return _loft(name, rings, mat)


def _leg_set(tag, azimuth, leg_wood, block_wood, brass):
    """One folding leg with its knuckle cheeks, brass pivot, hinged lock strut and notched keeper."""
    c, s = math.cos(azimuth), math.sin(azimuth)

    def at(r, t, z):
        return Vector((r * c - t * s, r * s + t * c, z))

    parts = [_leg(f"leg_{tag}", at, leg_wood)]

    r0, z0 = PIVOT
    tab = APRON_R - APRON_T + 0.003
    cheek = [(tab, HOUSED), (r0 - CHEEK_R, HOUSED)]
    cheek += [(r0 + CHEEK_R * math.cos(a), z0 + CHEEK_R * math.sin(a)) for a in _arc(180, 360, 12)]
    cheek += [(r0 + CHEEK_R, APRON_Z + 0.003), (tab, APRON_Z + 0.003)]
    middle, half = (CHEEK_IN + CHEEK_OUT) / 2, (CHEEK_OUT - CHEEK_IN) / 2
    for k, side in (("a", -1), ("b", 1)):
        parts.append(_plate(
            f"knuckle_cheek_{tag}_{k}", cheek, half, 0.002,
            lambda r, z, w, side=side: at(r, side * middle + w, z), block_wood,
        ))
    parts.append(_pin(f"knuckle_pin_{tag}", (
        (0.0350, 0.0), (0.0342, 0.0050), (0.0322, 0.0068), (0.0322, 0.0095), (0.0305, 0.0095), (0.0305, 0.0040),
    ), 16, lambda a, b, w: at(r0 + a, w, z0 + b), brass))

    def in_plane(r, z, w):
        return at(r, w, z)

    face = _leg_inner_face(STRUT_PIN_Z)
    hinge_r = face - 0.0145
    (r1, z1), (r2, z2) = ((_leg_inner_face(z), z) for z in (STRUT_PIN_Z - 0.018, STRUT_PIN_Z + 0.018))
    ur, uz = _unit(r2 - r1, z2 - z1)

    def on_plate(a, b, w):
        """Hinge plate axes: a across the leg, b up its inner face, w out of the exposed brass."""
        w += PLATE_PROUD
        return at((r1 + r2) / 2 + ur * b - uz * w, a, (z1 + z2) / 2 + uz * b + ur * w)

    tall = math.hypot(r2 - r1, z2 - z1) / 2
    plate = [(-0.0085, -tall), (0.0085, -tall), (0.0085, tall), (-0.0085, tall)]
    parts.append(_plate(
        f"hinge_plate_{tag}", plate, PLATE_T / 2, 0.0003, lambda a, b, w: on_plate(a, b, w - PLATE_T / 2), brass,
    ))
    for k, seat, turn in (("low", -0.0125, 0.5), ("high", 0.0125, -0.9)):
        parts.append(_screw(f"hinge_screw_{tag}_{k}", seat, azimuth + turn, on_plate, brass))
    # The rounded strut foot closes over the lug's inner lower corner; its wood is thinnest at mid-facet.
    toe_r, toe_z = 0.0035, 0.0058
    assert STRUT_HALF * math.cos(math.pi / 16) - math.hypot(toe_r, toe_z) >= 0.0015, "hinge lug breaks out of the strut foot"
    lug = [
        (hinge_r - toe_r, STRUT_PIN_Z - toe_z), (face + 0.006, STRUT_PIN_Z - 0.0065),
        (face + 0.006, STRUT_PIN_Z + 0.0065), (hinge_r - 0.006, STRUT_PIN_Z + 0.006),
    ]
    parts.append(_plate(f"hinge_lug_{tag}", lug, 0.0025, 0.0006, in_plane, brass))

    dr, dz = _unit(STRUT_END[0] - hinge_r, STRUT_END[1] - STRUT_PIN_Z)
    strut = [
        (hinge_r + STRUT_HALF * (math.cos(a) * dr - math.sin(a) * dz), STRUT_PIN_Z + STRUT_HALF * (math.cos(a) * dz + math.sin(a) * dr))
        for a in _arc(90, 270, 8)
    ]
    strut += [(STRUT_END[0] - k * dz * STRUT_HALF, STRUT_END[1] + k * dr * STRUT_HALF) for k in (-1, 1)]
    parts.append(_plate(f"lock_strut_{tag}", strut, STRUT_W, 0.0015, in_plane, leg_wood))
    parts.append(_pin(f"strut_pin_{tag}", (
        (0.0094, 0.0), (0.0089, 0.0030), (0.0073, 0.0048),
    ), 12, lambda a, b, w: at(hinge_r + a, w, STRUT_PIN_Z + b), brass))

    # The inner corner of the strut end bears on the back wall of the keeper notch.
    stop = STRUT_END[0] - abs(dz) * STRUT_HALF + 0.0008
    gap, wide = STRUT_W + 0.0003, 0.0215
    keeper = [
        (0.158, -wide), (0.215, -wide), (0.215, -gap), (stop, -gap),
        (stop, gap), (0.215, gap), (0.215, wide), (0.158, wide),
    ]
    parts.append(_plate(
        f"strut_keeper_{tag}", keeper, 0.0145, 0.002, lambda r, t, w: at(r, t, HOUSED - 0.0145 + w), block_wood,
    ))
    return parts


def build() -> dict:
    light, dark, _ = WOOD_PALETTES["walnut"]
    boards = [
        mat_wood(
            f"chabudai_walnut_board_{k}", species="walnut", finish="satin", wear=0.10, grain_axis="X", seed=seed,
            color_override=tuple(tuple(c * tone for c in shade) for shade in (light, dark)),
        )
        for k, seed, tone in (("a", 2.0, 1.0), ("b", 9.0, 0.90), ("c", 21.0, 1.08))
    ]
    frame_wood = mat_wood("chabudai_walnut_frame", species="walnut", finish="satin", wear=0.12, grain_axis="X", seed=31.0)
    batten_wood = mat_wood("chabudai_walnut_batten", species="walnut", finish="matte", wear=0.10, grain_axis="Y", seed=37.0)
    leg_wood = mat_wood("chabudai_walnut_leg", species="walnut", finish="satin", wear=0.14, grain_axis="Z", seed=43.0)
    brass = mat_metal("chabudai_aged_brass", kind="aged_brass", wear=0.16, seed=47.0)

    parts = [_tabletop(boards), _apron(frame_wood)]
    for tag, x in (("left", -0.055), ("right", 0.055)):
        parts.append(make_beveled_box(
            f"batten_{tag}", (0.036, 0.6524, 0.018), center=(x, 0.0, HOUSED - 0.009), bevel=0.0025, segments=1, mat=batten_wood,
        ))
    for tag, degrees in (("rear_right", 45), ("rear_left", 135), ("front_left", 225), ("front_right", 315)):
        parts += _leg_set(tag, math.radians(degrees), leg_wood, frame_wood, brass)
    return {"objects": parts, "glass_objects": []}
