"""Linen Wood-Frame Lounge Chair: original procedural CC0 geometry (metres, front faces -Y)."""

from math import atan, cos, pi, radians, sin, sqrt, tan

import bmesh
from mathutils import Vector
from mathutils.geometry import intersect_line_line

from pipeline.craft_lib import make_beveled_box, make_bolt_or_rivet, new_mesh_object
from pipeline.pbr_materials import mat_fabric, mat_metal, mat_wood

PROP_META = {
    "id": "lounge-armchair-linen",
    "name_ja": "リネン木枠ラウンジアームチェア",
    "name_en": "Linen Wood-Frame Lounge Chair",
    "category": "furniture",
    "budget_tier": "furniture",
    "tex_res": 1024,
    "tags": [
        "アームチェア", "ラウンジチェア", "椅子", "北欧", "オーク", "リネン", "クッション", "家具",
        "armchair", "lounge chair", "scandinavian", "oak", "linen", "cushion", "seating", "furniture",
    ],
    "description_ja": (
        "座面を低く抑えた北欧スタイルのラウンジアームチェアです。後方へゆるやかに下がるオーク材の肘掛けは、"
        "前脚の通しほぞをウォールナットのくさびで締め、後脚には隠しほぞで組んでいます。"
        "すのこ状の座面と背の横桟が、玉縁仕上げの厚いオートミール色のリネンクッションを支えます。"
    ),
    "description_en": (
        "Low-slung Scandinavian lounge armchair in satin oak. The sculpted, sloping armrests are held by "
        "walnut-wedged through-tenons at the front legs and blind tenons at the rear posts, while a slatted "
        "seat deck and back rails carry thick, welted cushions in warm oatmeal linen."
    ),
    "collider_mode": "boxes",
    "closeup_targets": [
        ("front_foot_ground_contact", (0.306, -0.322, 0.03), (0.26, -0.40, 0.16)),
        ("arm_front_leg_through_tenon", (0.31, -0.291, 0.556), (0.20, -0.28, 0.24)),
        ("arm_rear_post_joint", (0.306, 0.262, 0.505), (0.36, -0.04, 0.20)),
        ("rear_rail_slats_post_joints", (0.24, 0.30, 0.30), (0.10, 0.50, 0.12)),
    ],
    "cross_sections": [
        ("cushions_on_slat_deck", "X", 0.013),
        ("side_frame_tenons", "X", 0.306),
    ],
}

X, Y = Vector((1, 0, 0)), Vector((0, 1, 0))
SIDE_X = 0.306  # centre plane of each side frame
SEAT_TILT, BACK_TILT = radians(7), radians(18)
SEAT_BACK = Vector((0, cos(SEAT_TILT), -sin(SEAT_TILT)))  # rearward along the deck
SEAT_UP = Vector((0, sin(SEAT_TILT), cos(SEAT_TILT)))
BACK_UP = Vector((0, sin(BACK_TILT), cos(BACK_TILT)))
BACK_FWD = Vector((0, -cos(BACK_TILT), sin(BACK_TILT)))  # out of the backrest, toward the sitter

DECK = Vector((0, -0.331, 0.265))  # front edge of the plane through the slat tops
KNEE = Vector((0, 0.219, 0.270))  # rear-leg rake turns into back lean here
FRONT_FOOT, REAR_FOOT = Vector((0, -0.324, 0)), Vector((0, 0.319, 0))
FRONT_UP = (Vector((0, -0.291, 0.5465)) - FRONT_FOOT).normalized()
REAR_UP = (KNEE - REAR_FOOT).normalized()

REST = 0.002  # back-slat front faces, measured from KNEE along BACK_FWD
HALF_W = 0.274  # cushion half width
SEAT_D, SEAT_T = 0.526, 0.125
BACK_H, BACK_T = 0.444, 0.105
SQUASH = 0.001  # cushions settle this far into what carries them


def meet(a, along_a, b, along_b):
    """Crossing point of two centre lines lying in the same side plane."""
    return intersect_line_line(a, a + along_a, b, b + along_b)[0]


RAIL = DECK - SEAT_UP * 0.018
FRONT_JOINT = meet(RAIL, SEAT_BACK, FRONT_FOOT, FRONT_UP)
REAR_JOINT = meet(RAIL, SEAT_BACK, REAR_FOOT, REAR_UP)


def perp(direction):
    """Rearward normal of a member running along `direction` in the side plane."""
    return Vector((0, direction.z, -direction.y))


def section(ha, hb, r, corner, edge=1):
    """Rounded-rectangle outline: `corner` segments per corner, `edge` per straight side."""
    signs = ((1, 1), (-1, 1), (-1, -1), (1, -1), (1, 1))
    pts = []
    for n, ((a0, b0), (a1, b1)) in enumerate(zip(signs, signs[1:])):
        for i in range(corner + edge):
            turn = pi / 2 * (n + min(i, corner) / corner)
            f = max(0, i - corner) / edge
            pts.append((
                (a0 + (a1 - a0) * f) * (ha - r) + r * cos(turn),
                (b0 + (b1 - b0) * f) * (hb - r) + r * sin(turn),
            ))
    return pts


def skin(name, rings, mat, smooth=50.0):
    """Closed surface through equal-length point rings, capped at both ends."""
    bm = bmesh.new()
    loops = [[bm.verts.new(p) for p in ring] for ring in rings]
    for lo, hi in zip(loops, loops[1:]):
        for i in range(len(lo)):
            bm.faces.new((lo[i - 1], lo[i], hi[i], hi[i - 1]))
    bm.faces.new(loops[0][::-1])
    bm.faces.new(loops[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth)


def loft(name, stations, corner, mat):
    """Timber member through (centre, axis_a, axis_b, half_a, half_b, corner_radius) stations."""
    return skin(
        name,
        [[c + a * u + b * v for u, v in section(ha, hb, r, corner)] for c, a, b, ha, hb, r in stations],
        mat,
    )


def front_leg(name, side, mat):
    """Tapered leg whose tenon runs right through the armrest and stands just proud of it."""
    rows = (  # height, half width, half depth, corner radius
        (0.0, 0.0125, 0.0135, 0.004),
        (0.003, 0.0145, 0.0155, 0.005),
        (0.235, 0.019, 0.0215, 0.0075),
        (0.40, 0.018, 0.0205, 0.0075),
        (0.5385, 0.0155, 0.0175, 0.006),
        (0.5385, 0.0105, 0.0125, 0.003),
        (0.5617, 0.0105, 0.0125, 0.003),
        (0.5625, 0.0097, 0.0117, 0.0025),
    )
    foot = side + FRONT_FOOT
    return loft(name, [(foot + FRONT_UP * (z / FRONT_UP.z), X, Y, hx, hy, r) for z, hx, hy, r in rows], 3, mat)


def rear_post(name, side, mat):
    """One-piece rear leg and back stile with a steam-bent knee and a domed top."""
    lean = perp(BACK_UP)
    low, high = KNEE - REAR_UP * 0.09, KNEE + BACK_UP * 0.09
    st = [
        (REAR_FOOT, Y, 0.0125, 0.0145, 0.004),
        (REAR_FOOT + REAR_UP * (0.003 / REAR_UP.z), Y, 0.0145, 0.0165, 0.005),
        (KNEE - REAR_UP * 0.19, perp(REAR_UP), 0.0168, 0.0195, 0.006),
    ]
    for i in range(7):
        t = i / 6
        c = low * (1 - t) ** 2 + KNEE * (2 * t * (1 - t)) + high * t**2
        heading = ((KNEE - low) * (1 - t) + (high - KNEE) * t).normalized()
        st.append((c, perp(heading), 0.018, 0.0215, 0.006))
    st.append((KNEE + BACK_UP * 0.28, lean, 0.0175, 0.019, 0.006))
    for deg in (0, 30, 58, 80):
        k = cos(radians(deg))
        st.append((KNEE + BACK_UP * (0.470 + 0.015 * sin(radians(deg))), lean, 0.0165 * k, 0.0165 * k, 0.006 * k))
    return loft(name, [(side + c, X, b, hx, hy, r) for c, b, hx, hy, r in st], 2, mat)


def armrest(name, sx, mat):
    """Paddle-shaped arm that slopes and narrows back to a blind tenon in the rear post."""

    def station(y, half_w, half_t, x):
        c = Vector((sx * x, y, 0.5465 - 0.178 * (y + 0.256) ** 2))
        up = Vector((0, 0.356 * (y + 0.256), 1)).normalized()
        return (c, X, up, half_w, half_t, min(0.0125, 0.9 * half_t, 0.9 * half_w))

    st = []
    for a in map(radians, (5, 14, 24, 35, 46, 57, 68, 79)):  # elliptical in plan, half-round in side view
        run = 0.045 * (1 - cos(a))
        tip = min(run, 0.015)
        st.append(station(-0.379 + run, 0.0365 * sin(a), sqrt(tip * (0.030 - tip)), 0.3135))
    for y in (-0.334, -0.22, -0.10, 0.02, 0.15, 0.277):
        t = (y + 0.334) / 0.611
        t = t * t * (3 - 2 * t)
        st.append(station(y, 0.0365 - 0.0205 * t, 0.015, 0.3135 - 0.0075 * t))
    # Shoulder is cut parallel to the raked post, and 2 mm shy of its sides so no faces coincide.
    c = st[-1][0]
    st[-1] = (c, X, BACK_UP, 0.016, 0.0151, 0.0125)
    tenon = (X, BACK_UP, 0.008, 0.009, 0.002)
    return loft(name, st + [(c, *tenon), (c - BACK_FWD * 0.020, *tenon)], 3, mat)


def side_rail(name, side, mat):
    """Seat rail tenoned into both legs; the rear shoulder is mitred to the leg's rake."""
    front = side + FRONT_JOINT + SEAT_BACK * 0.0175
    rear = side + REAR_JOINT - SEAT_BACK * 0.020
    mitred = 0.026 / REAR_UP.dot(SEAT_UP)
    return loft(name, [
        (front - SEAT_BACK * 0.028, X, SEAT_UP, 0.007, 0.016, 0.002),
        (front, X, SEAT_UP, 0.007, 0.016, 0.002),
        (front, X, SEAT_UP, 0.012, 0.026, 0.005),
        (rear, X, REAR_UP, 0.012, mitred, 0.005),
        (rear, X, REAR_UP, 0.007, 0.018, 0.002),
        (rear + SEAT_BACK * 0.028, X, REAR_UP, 0.007, 0.018, 0.002),
    ], 2, mat)


def cross_member(name, c, up, half_t, span, half_len, r, mat, corner=2, arch=(0.0, 0.0), tenon=None):
    """Left-right member covering `span` along `up`; edges arch at mid-span, optional stub tenons."""
    across = X.cross(up)
    segs = 6 if any(arch) else 1
    st = []
    for i in range(segs + 1):
        x = half_len * (2 * i / segs - 1)
        rise = 1 - (x / half_len) ** 2
        lo, hi = span[0] + arch[0] * rise, span[1] + arch[1] * rise
        st.append((c + X * x + up * ((lo + hi) / 2), across, up, half_t, (hi - lo) / 2, r))
    if tenon:
        length, tenon_t, tenon_h = tenon
        stub = (across, up, tenon_t, tenon_h, 0.002)
        left, right = st[0][0], st[-1][0]
        st = [(left - X * length, *stub), (left, *stub), *st, (right, *stub), (right + X * length, *stub)]
    return loft(name, st, corner, mat)


def cushion(name, length, thick, crown, crown_span, centre, bow, place, mat):
    """Welted box cushion in (p across, q along, h thick) space, set on the chair by `place`.

    The crown dies out at q = crown_span, leaving a flat landing behind it; `bow` swells the free end.
    """
    welt = ((0.0, 0.001), (0.0015, -0.0035), (0.0065, -0.0035), (0.008, 0.001))
    profile = [(0.0, 0.014), (0.0035, 0.0045)]  # (height, inset from the outline)
    profile += [(0.010 + h, d) for h, d in welt]
    profile.append((thick * 0.47, -0.0025))
    profile += [(thick - 0.030 + h, d) for h, d in welt]
    first_crowned = len(profile)
    for k in range(1, 9):  # equal 11.25-degree turns keep the soft shoulder free of facets
        a = atan(0.022 / 0.034 * tan(pi / 16 * k))
        profile.append((thick - 0.022 + 0.022 * sin(a), 0.001 + 0.034 * (1 - cos(a))))
    loops = [
        (h, [(p, q + length / 2) for p, q in section(HALF_W - d, length / 2 - d, 0.055 - d, 8, 3)])
        for h, d in profile
    ]
    rim = loops[-1][1]
    loops += [(thick, [(p * f, centre + (q - centre) * f) for p, q in rim]) for f in (0.77, 0.47, 0.19)]

    def point(p, q, h, crowned):
        u, v = p / HALF_W, 2 * q / length - 1
        if crowned:
            h += crown * (1 - u * u) * max(0.0, 1 - (2 * q / crown_span - 1) ** 2)
        free_end = max(0.0, v if bow > 0 else -v)
        return place(p * (1 + 0.003 / HALF_W * (1 - v * v)), q + bow * free_end * (1 - u * u), h)

    rings = [[point(p, q, h, i >= first_crowned) for p, q in pts] for i, (h, pts) in enumerate(loops)]
    return skin(name, rings, mat, smooth=75.0)


def build() -> dict:
    oak_x, oak_y, oak_z = (
        mat_wood(f"oak_grain_{axis}", species="oak", finish="satin", wear=0.10, grain_axis=axis, seed=seed)
        for axis, seed in (("X", 1.0), ("Y", 2.0), ("Z", 3.0))
    )
    walnut = mat_wood("walnut_wedge", species="walnut", finish="satin", wear=0.06, grain_axis="Z", seed=4.0)
    brass = mat_metal("aged_brass_bolt", kind="aged_brass", wear=0.12, seed=5.0)
    linen = mat_fabric("oatmeal_linen", color=(0.64, 0.55, 0.43), weave="linen", seed=6.0)

    objs = []
    for tag, sx in (("L", -1), ("R", 1)):
        side = X * (SIDE_X * sx)
        objs += [
            front_leg(f"front_leg_{tag}", side, oak_z),
            rear_post(f"rear_post_{tag}", side, oak_z),
            side_rail(f"side_rail_{tag}", side, oak_y),
            armrest(f"armrest_{tag}", sx, oak_y),
            make_beveled_box(
                f"tenon_wedge_{tag}", (0.019, 0.0026, 0.013), center=(side.x, -0.290, 0.5564),
                bevel=0.0003, segments=1, mat=walnut,
            ),
        ]
        for where, joint, half in (("front", FRONT_JOINT, 0.019), ("rear", REAR_JOINT, 0.0179)):
            objs.append(make_bolt_or_rivet(
                f"{where}_rail_bolt_{tag}", 0.0075, 0.003, 0.0035, 0.012,
                pos=(sx * (SIDE_X + half - 0.0006), joint.y, joint.z), normal=(sx, 0, 0), style="dome", mat=brass,
            ))

    # Stub tenons stop at x = 0.298, clear of the side-rail tenons that start at 0.299 in the same legs.
    objs += [
        cross_member("front_rail", FRONT_JOINT, SEAT_UP, 0.012, (-0.032, 0.018), 0.290, 0.006, oak_x,
                     arch=(0.010, 0.0), tenon=(0.008, 0.007, 0.016)),
        cross_member("rear_rail", REAR_JOINT, REAR_UP, 0.011, (-0.024, 0.024), 0.291, 0.006, oak_x,
                     tenon=(0.007, 0.0065, 0.015)),
        cross_member("crest_rail", KNEE + BACK_UP * 0.436 + BACK_FWD * (REST - 0.008), BACK_UP, 0.008,
                     (-0.030, 0.026), 0.300, 0.006, oak_x, arch=(0.0, 0.012)),
    ]
    for i in range(3):
        c = KNEE + BACK_UP * (0.02 + 0.14 * i) + BACK_FWD * (REST - 0.007)
        objs.append(cross_member(f"back_slat_{i}", c, BACK_UP, 0.007, (-0.024, 0.024), 0.300, 0.005, oak_x))
    for i in range(6):
        c = DECK + SEAT_BACK * (0.088 + 0.079 * i) - SEAT_UP * 0.007
        objs.append(cross_member(f"seat_slat_{i}", c, SEAT_BACK, 0.007, (-0.025, 0.025), 0.304, 0.003, oak_x, corner=1))

    # Both cushions are sheared by the seat/back angle difference, so their meeting faces are parallel.
    shear = tan(BACK_TILT - SEAT_TILT)
    rest = KNEE + BACK_FWD * (REST - SQUASH)
    seat_top = DECK + SEAT_UP * (SEAT_T - SQUASH)
    landing = (seat_top - rest).dot(SEAT_UP) / BACK_UP.dot(SEAT_UP) + 0.003

    def on_deck(p, q, h):
        return DECK + X * p + SEAT_BACK * (q + shear * h * q / SEAT_D) + SEAT_UP * (h - SQUASH)

    def on_back(p, q, h):
        return rest + X * p + BACK_UP * (landing + q - shear * h * (1 - q / BACK_H)) + BACK_FWD * h

    cushions = [
        cushion("seat_cushion", SEAT_D, SEAT_T, 0.022, 0.431, 0.23, -0.005, on_deck, linen),
        cushion("back_cushion", BACK_H, BACK_T, 0.024, BACK_H, 0.21, 0.006, on_back, linen),
    ]

    def reach(parts):
        """Largest |x| over the given parts."""
        return max(abs((o.matrix_basis @ v.co).x) for o in parts for v in o.data.vertices)

    leg_in, leg_out = SIDE_X - 0.019, SIDE_X + 0.019
    bolts = [o for o in objs if "bolt" in o.name]
    assert reach(cushions) < leg_in - 0.004, "cushions clip the legs"
    assert leg_out + 0.001 < reach(bolts) < leg_out + 0.003, "bolt heads must sit proud, facing out"

    return {"objects": objs + cushions, "glass_objects": []}
