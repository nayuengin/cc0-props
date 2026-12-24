"""Espresso-stained wooden bar stool with an aged brass foot ring (original procedural CC0 1.0 prop).

Finish edition of `wooden-bar-stool`: the geometry is the same, so carry any geometry fix across.

How the real object goes together:
  * A lathe-dished ash seat is pulled down onto a turned ash ring collar by four screws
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
    "id": "wooden-bar-stool-espresso",
    "name_ja": "木製バースツール（エスプレッソ）",
    "name_en": "Wooden Bar Stool (Espresso)",
    "category": "furniture",
    "budget_tier": "furniture",
    "tex_res": 2048,
    "tags": [
        "バースツール", "カウンターチェア", "ハイスツール", "スツール", "丸椅子", "椅子",
        "木製", "アッシュ材", "エスプレッソ", "ダークブラウン", "真鍮", "フットリング", "カフェ", "バー", "家具",
        "bar stool", "counter stool", "stool", "chair", "seat", "wood", "ash", "espresso",
        "dark wood", "brass", "foot ring", "cafe", "furniture",
    ],
    "description_ja": (
        "深いエスプレッソ色に染めたアッシュ材の、高さ75cmのバースツールです。"
        "ゆるやかにくぼませた丸い座面と4本の挽き物脚は、導管の凹凸を残したまま、半つやのラッカーで仕上げています。"
        "フットリングと巻き金具は、経年で色の落ち着いたヘアライン仕上げの真鍮製で、濃い色のリベットで脚に留めています。"
    ),
    "description_en": (
        "A 75 cm bar stool in open-pore ash, stained a deep espresso and finished in satin lacquer. "
        "The dished round seat stands on four splayed, lathe-turned legs, tied together by an aged, "
        "brushed brass foot ring whose wrap-around brackets are fixed with darker rivets."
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
# Radius the leg gains per metre it climbs at the bracket; the band tapers to match.
LEG_TAPER = 0.0116

# (radius, z) from dish centre, over the rolled rim, down the undercut to the flat base.
SEAT_PROFILE = (
    (0.0240, 0.7371), (0.1100, 0.7422), (0.1630, 0.7500),
    (0.1700, 0.7488), (0.1752, 0.7456), (0.1780, 0.7408), (0.1780, 0.7352), (0.1755, 0.7298),
    (0.1530, 0.7108),
)


def _cone_z(r):
    """Height of the collar underside, square to the leg axis."""
    return COLLAR_Z + (r - COLLAR_R) * math.tan(SPLAY)


# Closed (radius, z) section; the top edge is let 1 mm into the seat base.
COLLAR_LOOP = (
    (0.0840, 0.7118), (0.0866, _cone_z(0.0866)), (0.1430, _cone_z(0.1430)),
    (0.1472, 0.6908), (0.1490, 0.6955), (0.1490, 0.7118),
)

# (distance up the leg axis, radius): taper through the bracket, swell, bead and coves, tenon.
LEG_PROFILE = (
    (0.4700, 0.0170), (0.6000, 0.0161),
    (0.6390, 0.0132), (0.6417, 0.0155), (0.6449, 0.0169), (0.6484, 0.0174), (0.6519, 0.0169), (0.6551, 0.0155),
    (0.6578, 0.0132), (0.6820, 0.0156), (LEG_LEN + 0.0010, 0.0164),
    (LEG_LEN + 0.0010, 0.0105), (LEG_LEN + 0.0240, 0.0105),
)

# Fastener head section as fractions of (radius, height). Every face stays within 45 degrees of
# the axis so the head unwraps as one island; steeper rims shrink below a texel and bake black.
DOME = ((1.0, 0.0), (0.68, 0.58), (0.27, 0.93))
SCREW_TIP_Z = 0.7260

# Linear-RGB stain: warm umber on the smooth grain, charcoal where the open pores drink it in.
UMBER, CHARCOAL = (0.086, 0.045, 0.024), (0.022, 0.0125, 0.0085)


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
    """Join rings into one closed shell; `wrap` joins last to first, else cap both ends."""
    loops = [[bm.verts.new(p) for p in ring] for ring in rings]
    for a, b in zip(loops, loops[1:] + (loops[:1] if wrap else [])):
        n = len(a)
        if n != len(b):
            _bridge(bm, a, b)
            continue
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


def _sleeve(bm, at, n, r_out, half, bevel, waist, window):
    """Sleeve bevelled down onto the part it grips, with an opening in its wall; returns the opening's loop.

    `at(radius, offset, turn)` places a point and turn 0 faces the opening. Each bevel ends in an
    `n`-sided lip against the gripped part, which hides that part's coarser outline. From both lips
    the bore narrows to `waist`, a loop buried in the part. `window` is the opening's half-length on
    each facet line it crosses, as a fraction of the line, so its corners stay on the facets and the
    shading stays round.
    """
    m = len(window)
    rims = [
        [bm.verts.new(at(r, s, (i - (m - 1) / 2) * math.tau / n)) for i in range(n)]
        for r, s in ((r_out - bevel, -half), (r_out, bevel - half),
                     (r_out, half - bevel), (r_out - bevel, half))
    ]
    for a, b in (rims[:2], rims[2:]):
        for i in range(n):
            bm.faces.new((a[i - 1], a[i], b[i], b[i - 1]))
    hole = [bm.verts.new(p) for p in waist]
    _bridge(bm, rims[0], hole)
    _bridge(bm, rims[3], hole)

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
        r += s * LEG_TAPER
        return frame @ Vector((r * math.sin(turn), r * math.cos(turn), BRACKET_S + s))

    def on_ring(r, s, turn):
        return _ring_point(angle + s / RING_R, r, SPLAY + turn)

    bm = bmesh.new()
    # 30 and 24 sides hold every rim within 0.1 mm of a true circle. The lips land between the corner
    # and flat radii of the leg (15.0, 14.7 mm) and the ring tube (8.0, 7.6 mm), so no gap tops 0.3 mm.
    band = _sleeve(
        bm, on_leg, 30, BAND_R, 0.0150, 0.0020,
        [on_leg(0.0145, 0.0, t) for t in _turns(8)],
        (0.35, 0.55, 0.64, 0.67, 0.64, 0.55, 0.35),
    )
    knuckle = _sleeve(
        bm, on_ring, 24, KNUCKLE_R, KNUCKLE_HALF, 0.0031,
        [on_ring(0.0068, 0.0, t) for t in _turns(8)],
        (0.61, 0.79, 0.85, 0.79, 0.61),
    )
    _bridge(bm, band, knuckle[::-1])
    # Area-weighted normals would flatten the barrel beside the neck, where its facets differ in size.
    return new_mesh_object(f"bracket_{k}", bm, mat=brass, auto_smooth_deg=40.0, weighted_normal=False)


def _fastener(name, head_r, head_h, pos, normal, mat, shank=None):
    """Domed head, plus a tapered shank along -normal when `shank` gives its (radius, length)."""
    bm = bmesh.new()
    _shell(bm, [_circle(head_r * r, head_h * z, 12) for r, z in DOME])
    if shank is not None:
        shank_r, shank_len = shank
        _shell(bm, [_circle(shank_r * r, z, 3) for r, z in ((0.5, -shank_len), (1.0, head_h * 0.4))])
    frame = normal.to_track_quat("Z", "Y").to_matrix().to_4x4()
    frame.translation = pos
    return _finish(name, bm, mat, frame)


def _principled(mat):
    return next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")


def _espresso_ash(name, grain_axis, seed):
    """Open-pore ash, stained espresso, under satin lacquer held to roughness 0.32-0.42."""
    mat = mat_wood(
        name, finish="satin", wear=0.14, grain_axis=grain_axis, color_override=(UMBER, CHARCOAL), seed=seed
    )
    nt, bsdf = mat.node_tree, _principled(mat)
    # mat_wood spans 0.28 on smooth grain to 0.62 in the pores, which is too chalky for lacquer.
    band = nt.nodes.new("ShaderNodeMapRange")
    for socket, value in (("From Min", 0.28), ("From Max", 0.62), ("To Min", 0.32), ("To Max", 0.42)):
        band.inputs[socket].default_value = value
    rough = bsdf.inputs["Roughness"]
    nt.links.new(rough.links[0].from_socket, band.inputs["Value"])
    nt.links.new(band.outputs["Result"], rough)
    # Unfilled pores sit a little deeper than the helper's planed-panel relief of 0.06.
    bsdf.inputs["Normal"].links[0].from_node.inputs["Strength"].default_value = 0.10
    return mat


def _aged_brass(name, kind, color, roughness, wear, seed):
    """Brass under a thin patina film, so slightly less than fully metallic."""
    mat = mat_metal(name, kind=kind, color=color, roughness=roughness, wear=wear, seed=seed)
    _principled(mat).inputs["Metallic"].default_value = 0.92
    return mat


def _build_leg(k, angle, brass, rivet, rubber):
    frame = _leg_frame(angle)
    wood = _espresso_ash(f"espresso_ash_leg_{k}", grain_axis="Z", seed=7.0 + 3.0 * k)
    leg_rings = [_floor_cut(0.0102, 0.0040, 16), _floor_cut(0.0116, 0.0058, 16)]
    leg_rings += [_circle(r, s, 16) for s, r in LEG_PROFILE[:-2]]
    # The tenon is hidden inside the collar, so six sides carry it.
    leg_rings += [_circle(r, s, 6) for s, r in LEG_PROFILE[-2:]]

    radial = Vector((math.cos(angle), math.sin(angle), 0.0))
    glide_at = Matrix.Translation(radial * (FOOT_R - 0.0040 * math.tan(SPLAY)))
    glide_rings = [_circle(r, z, 16) for r, z in ((0.0082, 0.0), (0.0094, 0.0012), (0.0094, 0.0062))]

    objs = [
        _skin(f"leg_{k}", leg_rings, wood, frame=frame, smooth=38.0),
        _skin(f"glide_{k}", glide_rings, rubber, frame=glide_at),
        _build_bracket(k, angle, frame, brass),
    ]
    # Two rivets at 45 degrees either side of the outer face, sunk 1 mm so the skirt stays buried all
    # round the curved band. A shank would be hidden in the leg, so the head is the whole part.
    for i, side in enumerate((Vector((1, -1, 0)).normalized(), Vector((-1, -1, 0)).normalized())):
        seat_point = side * (BAND_R - 0.0010) + Vector((0.0, 0.0, BRACKET_S))
        objs.append(_fastener(
            f"rivet_{k}_{i}", 0.0046, 0.0024, frame @ seat_point, frame.to_3x3() @ side, rivet,
        ))
    return objs


def build() -> dict:
    seat_wood = _espresso_ash("espresso_ash_seat", grain_axis="X", seed=2.0)
    collar_wood = _espresso_ash("espresso_ash_collar", grain_axis="X", seed=5.0)
    # The brushed_steel preset supplies the directional brush marks; the colour turns it to brass.
    # shortcut: the marks run along world Y on every part, map them around the ring if a close-up needs it.
    brass = _aged_brass("aged_brushed_brass", "brushed_steel", (0.62, 0.43, 0.16), 0.26, wear=0.22, seed=1.0)
    rivet = _aged_brass("darkened_brass", "aged_brass", (0.42, 0.28, 0.11), 0.30, wear=0.26, seed=3.0)
    rubber = mat_rubber("rubber_glide", seed=4.0)

    # The first ring only bounds the flat middle of the dish and is never an outline, so 12 sides do.
    seat_rings = [_circle(r, z, 48 if i else 12) for i, (r, z) in enumerate(SEAT_PROFILE)]
    objs = [
        _skin("seat", seat_rings, seat_wood, smooth=35.0),
        _skin("ring_collar", [_circle(r, z, 48) for r, z in COLLAR_LOOP], collar_wood, wrap=True),
    ]
    # One straight tube span hides in each knuckle; the other nineteen per quarter carry the visible arc.
    hidden = KNUCKLE_HALF / RING_R
    stations = [a + hidden + i * (math.pi / 2 - 2 * hidden) / 19 for a in LEG_ANGLES for i in range(20)]
    objs.append(_skin("foot_ring", [_ring_station(a, TUBE_R) for a in stations], brass, wrap=True))
    for k, angle in enumerate(LEG_ANGLES):
        objs += _build_leg(k, angle, brass, rivet, rubber)

    # Seat screws driven square to the collar's coned underside, midway between the legs.
    for k, t in enumerate(_turns(4)):
        radial = Vector((math.cos(t), math.sin(t), 0.0))
        normal = radial * math.sin(SPLAY) - Vector((0.0, 0.0, math.cos(SPLAY)))
        head = radial * COLLAR_R + Vector((0.0, 0.0, COLLAR_Z)) - normal * 0.0003
        objs.append(_fastener(
            f"seat_screw_{k}", 0.0058, 0.0027, head, normal, rivet,
            shank=(0.0022, (SCREW_TIP_Z - head.z) / math.cos(SPLAY)),
        ))

    return {"objects": objs, "glass_objects": []}
