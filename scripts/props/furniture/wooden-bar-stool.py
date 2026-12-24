"""Wooden bar stool with a brass foot ring (original procedural CC0 1.0 prop).

How the real object goes together:
  * A lathe-dished birch seat is pulled down onto a turned walnut ring collar by four screws
    that run up through the collar and 15 mm into the seat.
  * The collar underside is coned square to the leg splay, so every leg shoulder
    seats flat while its round tenon runs up into the ring.
  * The foot ring slides through four one-piece brass castings: a band riveted around the
    leg, a short flared neck, and a bored knuckle that carries the ring clear of the leg.
"""

import math

import bmesh
from mathutils import Matrix, Vector

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_metal, mat_rubber, mat_wood

PROP_META = {
    "id": "wooden-bar-stool",
    "name_ja": "真鍮フットリング木製バースツール",
    "name_en": "Wooden Bar Stool with Brass Ring",
    "category": "furniture",
    "budget_tier": "furniture",
    "tex_res": 2048,
    "tags": [
        "バースツール", "カウンターチェア", "ハイスツール", "スツール", "丸椅子", "椅子",
        "木製", "真鍮", "フットリング", "カフェ", "バー", "家具",
        "bar stool", "counter stool", "stool", "chair", "seat", "wood", "birch",
        "walnut", "brass", "foot ring", "cafe", "furniture",
    ],
    "description_ja": (
        "ゆるやかにくぼませたバーチ材の丸い座面と、外へ開いた4本の挽き物脚を組み合わせた、高さ75cmのバースツールです。"
        "脚は座面下のリングにほぞで差し込み、真鍮のフットリングは、リベット留めの巻き金具で各脚に固定しています。"
    ),
    "description_en": (
        "A 75 cm bar stool with a dished round birch seat and four splayed, lathe-turned walnut legs. "
        "The legs are tenoned into a ring collar under the seat, and a brushed brass foot ring is held "
        "to each leg by a riveted wrap-around bracket."
    ),
    "collider_mode": "boxes",
    "closeup_targets": [
        ("Bracket band and rivets", (0.146, -0.146, 0.288), (0.11, -0.25, 0.09)),
        ("Ring through bored knuckle", (0.136, -0.136, 0.287), (-0.19, 0.03, 0.15)),
        ("Leg tenon into ring collar", (0.086, -0.086, 0.672), (0.06, -0.29, -0.14)),
        ("Foot glide ground contact", (0.187, -0.187, 0.018), (0.08, -0.24, 0.05)),
    ],
    "cross_sections": [
        ("Seat dish, ring collar and tenon", "X", 0.082),
        ("Bracket wrap and foot ring", "Z", 0.2875),
    ],
}

# Leg axis in the (radius, height) half-plane, from the floor to the collar underside.
FOOT_R = 0.2675
COLLAR_R, COLLAR_Z = 0.1165, 0.682
SPLAY = math.atan2(FOOT_R - COLLAR_R, COLLAR_Z)
LEG_LEN = math.hypot(FOOT_R - COLLAR_R, COLLAR_Z)
LEG_ANGLES = tuple(math.radians(a) for a in (45, 135, 225, 315))

# The foot-ring centreline runs BRACKET_D inboard of the leg axis, square to it, which leaves
# the knuckle 1 mm clear of the band so only the neck joins them.
RING_Z, TUBE_R = 0.285, 0.008
BAND_R, KNUCKLE_R, KNUCKLE_HALF = 0.0170, 0.0110, 0.0160
BRACKET_D = BAND_R + KNUCKLE_R + 0.0010
BRACKET_S = RING_Z / math.cos(SPLAY) + BRACKET_D * math.tan(SPLAY)
RING_R = FOOT_R - RING_Z * math.tan(SPLAY) - BRACKET_D / math.cos(SPLAY)

# (radius, z) from dish centre, over the rolled rim, down the undercut to the flat base.
SEAT_PROFILE = (
    (0.0240, 0.7371), (0.0950, 0.7407), (0.1250, 0.7444), (0.1450, 0.7477), (0.1630, 0.7500),
    (0.1700, 0.7488), (0.1752, 0.7456), (0.1780, 0.7408), (0.1780, 0.7352), (0.1755, 0.7298),
    (0.1530, 0.7108),
)


def _cone_z(r):
    """Height of the collar underside, square to the leg axis."""
    return COLLAR_Z + (r - COLLAR_R) * math.tan(SPLAY)


# Closed (radius, z) section; the top edge is let 1 mm into the seat base.
COLLAR_LOOP = (
    (0.0840, 0.7118), (0.0840, 0.6778), (0.0866, _cone_z(0.0866)), (0.1430, _cone_z(0.1430)),
    (0.1472, 0.6908), (0.1490, 0.6955), (0.1490, 0.7118),
)

# (distance up the leg axis, radius): taper through the bracket, swell, bead and coves, tenon.
LEG_PROFILE = (
    (BRACKET_S, 0.0146), (0.4700, 0.0175), (0.6000, 0.0161),
    (0.6390, 0.0132), (0.6423, 0.0158), (0.6463, 0.0173), (0.6505, 0.0173), (0.6545, 0.0158),
    (0.6578, 0.0132), (0.6700, 0.0139), (0.6820, 0.0156), (LEG_LEN + 0.0010, 0.0164),
    (LEG_LEN + 0.0010, 0.0105), (LEG_LEN + 0.0240, 0.0105),
)

# Fastener head section as fractions of (radius, height). Every face stays within 45 degrees of
# the axis so the head unwraps as one island; steeper rims shrink below a texel and bake black.
DOME = ((1.0, 0.0), (0.68, 0.58), (0.27, 0.93))
SCREW_TIP_Z = 0.7260


def _turns(n):
    return (math.tau * i / n for i in range(n))


def _circle(r, z, n):
    return [Vector((r * math.cos(t), r * math.sin(t), z)) for t in _turns(n)]


def _floor_cut(r, height, n):
    """Leg-local circle slid along the leg axis onto the horizontal plane at `height`."""
    return [
        Vector((p.x, p.y, (height + p.y * math.sin(SPLAY)) / math.cos(SPLAY)))
        for p in _circle(r, 0.0, n)
    ]


def _ring_point(angle, r, t):
    """Point `r` off the foot-ring centreline at `angle`; `t` turns up from the outward horizontal."""
    out = RING_R + r * math.cos(t)
    return Vector((out * math.cos(angle), out * math.sin(angle), RING_Z + r * math.sin(t)))


def _ring_station(angle, r):
    return [_ring_point(angle, r, t) for t in _turns(10)]


def _leg_frame(angle):
    """Leg-local matrix: +Z climbs the leg axis, +Y points inboard toward the foot ring."""
    radial = Vector((math.cos(angle), math.sin(angle), 0.0))
    tangent = Vector((-radial.y, radial.x, 0.0))
    axis = Vector((0.0, 0.0, math.cos(SPLAY))) - radial * math.sin(SPLAY)
    frame = Matrix((tangent, axis.cross(tangent), axis)).transposed().to_4x4()
    frame.translation = radial * FOOT_R
    return frame


def _shell(bm, rings, wrap=False):
    """Bridge equal-count rings into one closed shell; `wrap` joins last to first, else cap both ends."""
    loops = [[bm.verts.new(p) for p in ring] for ring in rings]
    n = len(loops[0])
    for a, b in zip(loops, loops[1:] + (loops[:1] if wrap else [])):
        for i in range(n):
            j = (i + 1) % n
            bm.faces.new((a[i], a[j], b[j], b[i]))
    if not wrap:
        bm.faces.new(loops[0])
        bm.faces.new(loops[-1])


def _finish(name, bm, mat, frame=None, smooth=50.0):
    obj = new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth)
    if frame is not None:
        obj.matrix_world = frame
    return obj


def _skin(name, rings, mat, frame=None, wrap=False, smooth=50.0):
    bm = bmesh.new()
    _shell(bm, rings, wrap)
    return _finish(name, bm, mat, frame, smooth)


def _bridge(bm, a, b):
    """Zip two like-wound closed vertex loops together, always taking the shorter diagonal."""
    k = min(range(len(b)), key=lambda i: (b[i].co - a[0].co).length)
    a, b = a + a[:1], b[k:] + b[:k + 1]
    i = j = 0
    while i < len(a) - 1 or j < len(b) - 1:
        along_a = j == len(b) - 1 or (
            i < len(a) - 1 and (a[i + 1].co - b[j].co).length <= (b[j + 1].co - a[i].co).length
        )
        bm.faces.new((a[i], a[i + 1], b[j]) if along_a else (a[i], b[j + 1], b[j]))
        i, j = i + along_a, j + (not along_a)


def _sleeve(bm, at, n, r_out, half, chamfer, bore, window):
    """Chamfered sleeve, bored through, with an opening in its outer wall; returns the opening's loop.

    `at(radius, offset, turn)` places a point and turn 0 faces the opening. `bore` holds the two
    end loops of the hole. `window` is the opening's half-length on each facet line it crosses, as
    a fraction of the line, so its corners stay on the facets and the shading stays round.
    """
    m = len(window)
    rims = [
        [bm.verts.new(at(r, s, (i - (m - 1) / 2) * math.tau / n)) for i in range(n)]
        for r, s in ((r_out - chamfer, -half), (r_out, chamfer - half),
                     (r_out, half - chamfer), (r_out - chamfer, half))
    ]
    holes = [[bm.verts.new(p) for p in loop] for loop in bore]
    for a, b in (rims[:2], rims[2:], holes):
        for i in range(len(a)):
            bm.faces.new((a[i - 1], a[i], b[i], b[i - 1]))
    _bridge(bm, rims[0], holes[0])
    _bridge(bm, rims[3], holes[1])

    lo, hi = rims[1:3]
    near, far = (
        [bm.verts.new(a.co.lerp(b.co, 0.5 + side * w)) for a, b, w in zip(lo, hi, window)]
        for side in (-0.5, 0.5)
    )
    for i in range(n):
        j = (i + 1) % n
        if j and j < m:
            bm.faces.new((lo[i], lo[j], near[j], near[i]))
            bm.faces.new((far[i], far[j], hi[j], hi[i]))
        else:
            bm.faces.new([lo[i], lo[j], *near[j:j + 1], *far[j:j + 1], hi[j], hi[i], *far[i:i + 1], *near[i:i + 1]])
    return near + far[::-1]


def _build_bracket(k, angle, frame, brass):
    """One casting: band around the leg, short flared neck, bored knuckle around the foot ring."""
    def on_leg(r, s, turn):
        return frame @ Vector((r * math.sin(turn), r * math.cos(turn), BRACKET_S + s))

    def on_ring(r, s, turn):
        return _ring_point(angle + s / RING_R, r, SPLAY + turn)

    bm = bmesh.new()
    # The band's inner wall is buried in the leg, so ten sides are enough.
    band = _sleeve(
        bm, on_leg, 24, BAND_R, 0.0150, 0.0009,
        [[on_leg(0.0139, s, t) for t in _turns(10)] for s in (-0.0150, 0.0150)],
        (0.30, 0.52, 0.61, 0.61, 0.52, 0.30),
    )
    knuckle = _sleeve(
        bm, on_ring, 16, KNUCKLE_R, KNUCKLE_HALF, 0.0011,
        [_ring_station(angle + s / RING_R, TUBE_R + 0.0001) for s in (-KNUCKLE_HALF, KNUCKLE_HALF)],
        (0.50, 0.76, 0.76, 0.50),
    )
    _bridge(bm, band, knuckle[::-1])
    # Area-weighted normals would flatten the barrel beside the neck, where its facets differ in size.
    return new_mesh_object(f"bracket_{k}", bm, mat=brass, auto_smooth_deg=40.0, weighted_normal=False)


def _fastener(name, head_r, head_h, shank_r, shank_len, pos, normal, mat, n=10):
    """Domed head on a tapered shank that runs `shank_len` along -normal."""
    bm = bmesh.new()
    _shell(bm, [_circle(head_r * r, head_h * z, n) for r, z in DOME])
    _shell(bm, [_circle(shank_r * r, z, 5) for r, z in ((0.5, -shank_len), (1.0, head_h * 0.4))])
    frame = normal.to_track_quat("Z", "Y").to_matrix().to_4x4()
    frame.translation = pos
    return _finish(name, bm, mat, frame)


def _build_leg(k, angle, brass, rivet, rubber):
    frame = _leg_frame(angle)
    walnut = mat_wood(
        f"walnut_leg_{k}", species="walnut", finish="satin", wear=0.14, grain_axis="Z", seed=7.0 + 3.0 * k
    )
    leg_rings = [_floor_cut(0.0102, 0.0040, 18), _floor_cut(0.0116, 0.0058, 18)]
    leg_rings += [_circle(r, s, 18) for s, r in LEG_PROFILE]

    radial = Vector((math.cos(angle), math.sin(angle), 0.0))
    glide_at = Matrix.Translation(radial * (FOOT_R - 0.0040 * math.tan(SPLAY)))
    glide_rings = [_circle(r, z, 10) for r, z in ((0.0082, 0.0), (0.0094, 0.0012), (0.0094, 0.0062))]

    objs = [
        _skin(f"leg_{k}", leg_rings, walnut, frame=frame, smooth=38.0),
        _skin(f"glide_{k}", glide_rings, rubber, frame=glide_at),
        _build_bracket(k, angle, frame, brass),
    ]
    # Two rivets at 45 degrees either side of the outer face, bedded so the flat heads leave no gap.
    for i, side in enumerate((Vector((1, -1, 0)).normalized(), Vector((-1, -1, 0)).normalized())):
        seat_point = side * (BAND_R - 0.0007) + Vector((0.0, 0.0, BRACKET_S))
        objs.append(_fastener(
            f"rivet_{k}_{i}", 0.0042, 0.0022, 0.0018, 0.009,
            frame @ seat_point, frame.to_3x3() @ side, rivet,
        ))
    return objs


def build() -> dict:
    birch = mat_wood("birch_seat", species="birch", finish="satin", wear=0.12, grain_axis="X", seed=2.0)
    walnut = mat_wood("walnut_collar", species="walnut", finish="satin", wear=0.12, grain_axis="X", seed=5.0)
    brass = mat_metal("brushed_brass", kind="brass", roughness=0.32, wear=0.16, seed=1.0)
    rivet = mat_metal("rivet_brass", kind="aged_brass", wear=0.20, seed=3.0)
    rubber = mat_rubber("rubber_glide", seed=4.0)

    objs = [
        _skin("seat", [_circle(r, z, 48) for r, z in SEAT_PROFILE], birch, smooth=35.0),
        _skin("ring_collar", [_circle(r, z, 48) for r, z in COLLAR_LOOP], walnut, wrap=True),
    ]
    # One straight tube span hides in each knuckle; the other twelve per quarter carry the visible arc.
    hidden = KNUCKLE_HALF / RING_R
    stations = [a + hidden + i * (math.pi / 2 - 2 * hidden) / 12 for a in LEG_ANGLES for i in range(13)]
    objs.append(_skin("foot_ring", [_ring_station(a, TUBE_R) for a in stations], brass, wrap=True))
    for k, angle in enumerate(LEG_ANGLES):
        objs += _build_leg(k, angle, brass, rivet, rubber)

    # Seat screws driven square to the collar's coned underside, midway between the legs.
    for k, t in enumerate(_turns(4)):
        radial = Vector((math.cos(t), math.sin(t), 0.0))
        normal = radial * math.sin(SPLAY) - Vector((0.0, 0.0, math.cos(SPLAY)))
        head = radial * COLLAR_R + Vector((0.0, 0.0, COLLAR_Z)) - normal * 0.0003
        objs.append(_fastener(
            f"seat_screw_{k}", 0.0058, 0.0027, 0.0022, (SCREW_TIP_Z - head.z) / math.cos(SPLAY),
            head, normal, rivet, n=12,
        ))

    return {"objects": objs, "glass_objects": []}
