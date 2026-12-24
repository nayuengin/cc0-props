"""Nordic Oak Dining Table - original procedural prop, CC0 1.0.

Load path: glued-up top -> mitred apron frame -> leg shoulders -> brass levellers.
Each leg is one piece: the apron bears on its shoulder while a notched post rises
inside the mitred corner, where a bent steel brace plate and two bolts clamp it.
"""

import math
from bisect import bisect
from itertools import accumulate

import bmesh
from mathutils import Vector

from pipeline.craft_lib import (
    make_beveled_box,
    make_bolt_or_rivet,
    make_cylinder_detailed,
    make_lathe,
    make_mortise_member,
    new_mesh_object,
)
from pipeline.pbr_materials import WOOD_PALETTES, mat_metal, mat_wood

PROP_META = {
    "id": "nordic-dining-table",
    "name_ja": "北欧オークダイニングテーブル",
    "name_en": "Nordic Oak Dining Table",
    "category": "furniture",
    "budget_tier": "furniture",
    "tex_res": 2048,
    "tags": [
        "ダイニングテーブル", "テーブル", "食卓", "机", "北欧", "オーク", "無垢材", "木製", "家具", "インテリア",
        "dining table", "table", "nordic", "scandinavian", "oak", "solid wood", "wooden", "furniture", "brass",
    ],
    "description_ja": (
        "オークの無垢板を6枚はぎ合わせた、北欧スタイルの4人掛けダイニングテーブルです。"
        "天板の裏を縁に向かって斜めに削いで、薄く軽やかに見せています。"
        "先細りの楕円脚を、留め継ぎの幕板に鋼の隅金具とボルトで固定し、脚先には真鍮のアジャスターを付けています。"
    ),
    "description_en": (
        "Four-seat Nordic dining table in solid oak. Six edge-joined boards with fine V-groove seams form a top "
        "whose underside is bevelled to a slim edge, carried on a recessed mitred apron. Splayed, tapered oval legs "
        "are bolted to steel corner brace plates and stand on adjustable brass levelling feet."
    ),
    "collider_mode": "boxes",
    "closeup_targets": [
        ("corner_brace_underside", (0.600, -0.280, 0.665), (-0.24, 0.21, -0.20)),
        ("miter_and_leg_shoulder", (0.640, -0.318, 0.640), (0.24, -0.30, -0.05)),
        ("brass_leveller_ground", (0.693, -0.368, 0.032), (0.15, -0.22, 0.08)),
        ("board_seams_and_edge", (0.715, -0.350, 0.732), (0.24, -0.22, 0.17)),
    ],
    "cross_sections": [
        ("leg_post_and_boards", "X", 0.607),
        ("mitred_frame_plan", "Z", 0.688),
    ],
}

# Metres. Corner parts are authored for +X+Y and mirrored to the other three.
TOP_L, TOP_W, TOP_Z = 1.50, 0.85, 0.74
UNDER_Z = 0.712  # tabletop underside = apron top = top of the leg posts
SHOULDER_Z = 0.634  # apron bottom = leg shoulder
APRON_X, APRON_Y, APRON_T = 0.655, 0.330, 0.024
INNER_X, INNER_Y = APRON_X - APRON_T, APRON_Y - APRON_T
ARRIS, CORNER_EASE = 0.0018, 0.0032  # eased rail edges; width planed off each face where two rails meet
CORNERS = ((1, 1), (-1, 1), (-1, -1), (1, -1))

# Slab profile from top face to underside: (edge inset, drop, plan corner radius).
SLAB = (
    (0.0030, 0.0000, 0.0210),
    (0.0009, 0.0009, 0.0231),
    (0.0000, 0.0030, 0.0240),
    (0.0000, 0.0125, 0.0240),
    (0.0014, 0.0143, 0.0226),
    (0.0560, 0.0280, 0.0060),
)
BOARDS = (0.137, 0.150, 0.138, 0.145, 0.152, 0.128)
BOARD_TONE = (1.00, 0.91, 1.07, 0.96, 1.10, 0.93)
BOARD_LEAN = (0.66, -0.72, 0.70, -0.64, 0.74, -0.68)  # heart side alternates, ring spacing stays within 8 %
SEAM_HALF, SEAM_DEPTH = 0.0015, 0.0011  # V-groove on each glue line
RING_SHIFT = {"X": 3.17, "Y": 7.31, "Z": 1.93}  # how far mat_wood moves its ring centre per unit of seed

LEG_TOP, LEG_FOOT = (0.614, 0.296), (0.696, 0.371)  # leg axis at the shoulder and at the floor
LEG_LEVELS = (0.045, 0.12, 0.22, 0.33, 0.43, 0.51, 0.565, 0.603, 0.6322)
LEG_SEGS, FERRULE_SEGS = 20, 32
FERRULE = ((0.0215, 0.0002), (0.0228, 0.0014), (0.0588, 0.0014), (0.0600, 0.0003))  # (z, grow over the wood)

BRACE_K, BRACE_T = 0.880, 0.003  # the plate lies on the plan line x + y = BRACE_K
# Post plan: notched against both rails, with a 45-degree flat that seats the brace plate.
POST = (
    (INNER_X, INNER_Y),
    (0.583, INNER_Y),
    (0.583, BRACE_K - 0.583),
    (BRACE_K - 0.270, 0.270),
    (INNER_X, 0.270),
)


def skin(rings):
    """Closed bmesh through equal-count rings, capped at both ends."""
    bm = bmesh.new()
    loops = [[bm.verts.new(p) for p in ring] for ring in rings]
    for lower, upper in zip(loops, loops[1:]):
        for i in range(len(lower)):
            j = (i + 1) % len(lower)
            bm.faces.new((lower[i], lower[j], upper[j], upper[i]))
    bm.faces.new(loops[0][::-1])
    bm.faces.new(loops[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return bm


def prism(name, plan, z0, z1, ease, mat):
    """Vertical extrusion of a plan polygon with every arris eased."""
    bm = skin([[(x, y, z) for x, y in plan] for z in (z0, z1)])
    bmesh.ops.bevel(bm, geom=bm.edges[:], offset=ease, segments=1, affect="EDGES")
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=50.0)


def slab_ring(inset, drop, radius, seg=4):
    """Rounded-rectangle outline of the tabletop at one level of its edge profile."""
    hx, hy = TOP_L / 2 - inset - radius, TOP_W / 2 - inset - radius
    ring = []
    for quarter, (sx, sy) in enumerate(CORNERS):
        for k in range(seg + 1):
            a = math.radians(90 * (quarter + k / seg))
            ring.append((sx * hx + radius * math.cos(a), sy * hy + radius * math.sin(a), TOP_Z - drop))
    return ring


def ring_seed(axis, at, lean):
    """Seed that makes the growth rings cross the point `at` at a chosen angle.

    mat_wood uses its seed to move the ring centre, so an arbitrary seed also changes how coarse the grain looks.
    """
    a, b = (i for i in "XYZ" if i != axis)
    at = dict(zip("XYZ", at))
    return 12.0 * (lean * at[b] - at[a]) / (RING_SHIFT[a] - lean * RING_SHIFT[b])


def make_tabletop():
    """One glued-up panel: a V-groove marks each glue line and every board keeps its own oak.

    A single solid has no hidden board-to-board faces, so that texture space goes to the visible oak instead.
    """
    bm = skin([slab_ring(*level) for level in SLAB])
    seams = [w - TOP_W / 2 for w in accumulate(BOARDS[:-1])]
    for seam in seams:
        for y in (seam - SEAM_HALF, seam + SEAM_HALF, seam):
            cut = bmesh.ops.bisect_plane(
                bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], dist=1e-6, plane_co=(0, y, 0), plane_no=(0, 1, 0),
            )
        bm.normal_update()
        bottom = [v for v in cut["geom_cut"] if isinstance(v, bmesh.types.BMVert)]
        # Shallower across the board ends: a steeper groove there unwraps into slivers thinner than a texel.
        for v, co in [(v, v.co - v.normal * SEAM_DEPTH * max(0.6, abs(v.normal.z))) for v in bottom]:
            v.co = co
    for f in bm.faces:
        f.material_index = bisect(seams, f.calc_center_median().y)

    light, dark = WOOD_PALETTES["oak"][:2]
    oaks = []
    for i, (width, tone, lean) in enumerate(zip(BOARDS, BOARD_TONE, BOARD_LEAN)):
        middle = (0.0, sum(BOARDS[:i]) + width / 2 - TOP_W / 2, TOP_Z)
        oaks.append(mat_wood(
            f"oak_board_{i}", species="oak", finish="satin", wear=0.10, grain_axis="X",
            color_override=(tuple(c * tone for c in light), tuple(c * tone for c in dark)),
            seed=ring_seed("X", middle, lean),
        ))
    top = new_mesh_object("tabletop", bm, mat=oaks[0], auto_smooth_deg=50.0)
    for mat in oaks[1:]:
        top.data.materials.append(mat)
    return top


def rail_outline(u, v, ease):
    """Plan of a mitred rail of half-length u whose outer face lies at v.

    The mitre edges stay sharp, so two rails close along the whole joint. The outer corner is planed off square to the
    mitre as one arris shared by both rails; `ease` moves only the show faces in.
    """
    k = CORNER_EASE / 2 + ease * math.sqrt(0.5)
    end = [(u - 2 * k + ease, v - ease), (u - k, v - k), (u - APRON_T + ease, v - APRON_T + ease)]
    return end + [(-a, b) for a, b in reversed(end)]


def wood_screw(name, length, pos, normal, mat):
    """Oval-head screw with a countersunk neck and a pointed shank."""
    profile = ((0.0, -length), (0.0020, -0.0030), (0.0047, 0.0), (0.0033, 0.0015), (0.0, 0.0023))
    turn = Vector((0.0, 0.0, 1.0)).rotation_difference(Vector(normal)).to_euler()
    return make_lathe(name, profile, segments=12, center=pos, rotation=turn, mat=mat, auto_smooth_deg=55.0)


def make_apron(oak_x, oak_y, steel):
    """Mitred frame, tenoned centre rail, and the buttons that hold the top down."""
    parts = []
    levels = ((SHOULDER_Z, ARRIS), (SHOULDER_Z + ARRIS, 0.0), (UNDER_Z, 0.0))
    mid_z = (SHOULDER_Z + UNDER_Z) / 2
    for s, tag in ((-1, "a"), (1, "b")):
        long_rail = skin([[(u, s * v, z) for u, v in rail_outline(APRON_X, APRON_Y, e)] for z, e in levels])
        short_rail = skin([[(s * v, u, z) for u, v in rail_outline(APRON_Y, APRON_X, e)] for z, e in levels])
        # Each rail gets its own oak, set to the ring spacing of the tabletop boards on its outer face.
        for name, bm, axis, at in (
            (f"rail_long_{tag}", long_rail, "X", (0.0, s * APRON_Y, mid_z)),
            (f"rail_short_{tag}", short_rail, "Y", (s * APRON_X, 0.0, mid_z)),
        ):
            mat = mat_wood(
                f"oak_{name}", species="oak", finish="satin", wear=0.10, grain_axis=axis, seed=ring_seed(axis, at, 1.46),
            )
            parts.append(new_mesh_object(name, bm, mat=mat, auto_smooth_deg=50.0))

    parts.append(make_mortise_member(
        "centre_rail", (0, -INNER_Y, UNDER_Z - 0.017), (0, INNER_Y, UNDER_Z - 0.017),
        0.034, 0.034, tenon_start=0.014, tenon_end=0.014, mat=oak_y,
    ))

    # Buttons reach 6 mm into the rails and are screwed up into the boards.
    seats = [(x, s * (INNER_Y - 0.009), 0, s) for x in (-0.30, 0.30) for s in (-1, 1)]
    seats += [(s * (INNER_X - 0.009), 0.0, s, 0) for s in (-1, 1)]
    for i, (x, y, nx, ny) in enumerate(seats):
        size = (0.030 if nx else 0.036, 0.030 if ny else 0.036, 0.016)
        parts.append(make_beveled_box(
            f"button_{i}", size, center=(x, y, UNDER_Z - 0.008), bevel=0.0015, segments=1, mat=oak_y if ny else oak_x,
        ))
        parts.append(wood_screw(
            f"button_screw_{i}", 0.024, (x - 0.003 * nx, y - 0.003 * ny, UNDER_Z - 0.016), (0, 0, -1), steel,
        ))
    return parts


def leg_ring(z, grow=0.0, segs=LEG_SEGS):
    """Level slice of the splayed leg: squared under the apron, round-oval below."""
    s = 1.0 - z / SHOULDER_Z
    taper = 1.0 - s ** 1.25
    cx, cy = (top + (foot - top) * s for top, foot in zip(LEG_TOP, LEG_FOOT))
    a, b = 0.0180 + 0.0180 * taper + grow, 0.0155 + 0.0145 * taper + grow
    square = max(0.0, 1.0 - s / 0.24)
    power = 2.0 / (2.2 + 2.3 * square * square * (3.0 - 2.0 * square))
    ring = []
    for i in range(segs):
        c, n = math.cos(math.tau * i / segs), math.sin(math.tau * i / segs)
        ring.append((cx + math.copysign(abs(c) ** power, c) * a, cy + math.copysign(abs(n) ** power, n) * b, z))
    return ring


def post_ring(shoulder, z):
    """Pull the shoulder ring in to the convex post outline, keeping its corners exact."""
    cx, cy = LEG_TOP
    edges = [(p[0] - cx, p[1] - cy, q[0] - p[0], q[1] - p[1]) for p, q in zip(POST, POST[1:] + POST[:1])]
    bearings = [math.atan2(y - cy, x - cx) for x, y, _ in shoulder]
    ring = []
    for ang in bearings:
        dx, dy = math.cos(ang), math.sin(ang)
        reach = min((px * ey - py * ex) / (dx * ey - dy * ex) for px, py, ex, ey in edges if dx * ey - dy * ex > 1e-9)
        ring.append((cx + reach * dx, cy + reach * dy, z))
    for x, y in POST:
        ang = math.atan2(y - cy, x - cx)
        nearest = min(range(LEG_SEGS), key=lambda i: abs(math.remainder(bearings[i] - ang, math.tau)))
        ring[nearest] = (x, y, z)
    return ring


def make_corner(sx, sy, oak, steel, brass):
    """One leg with ferrule and leveller, plus the brace plate that clamps its post."""
    tag = ("r" if sx > 0 else "l") + ("b" if sy > 0 else "f")

    def mirrored(rings):
        return [[(x * sx, y * sy, z) for x, y, z in ring] for ring in rings]

    shoulder = leg_ring(SHOULDER_Z, grow=-0.0018)
    leg = [leg_ring(z) for z in LEG_LEVELS]
    leg += [shoulder, post_ring(shoulder, SHOULDER_Z), post_ring(shoulder, UNDER_Z)]
    parts = [
        new_mesh_object(f"leg_{tag}", skin(mirrored(leg)), mat=oak, auto_smooth_deg=40.0),
        new_mesh_object(
            f"ferrule_{tag}", skin(mirrored([leg_ring(z, grow, FERRULE_SEGS) for z, grow in FERRULE])),
            mat=brass, auto_smooth_deg=50.0,
        ),
    ]

    base_z = FERRULE[0][0]
    s = 1.0 - base_z / SHOULDER_Z
    fx, fy = (sign * (top + (foot - top) * s) for sign, top, foot in zip((sx, sy), LEG_TOP, LEG_FOOT))
    pad = [(0.0158, 0.0), (0.0180, 0.0018), (0.0180, 0.0060), (0.0164, 0.0076), (0.0080, 0.0094)]
    # The stem runs 30 mm up through the ferrule and 7 mm into the leg.
    thread = [(0.0054, 0.0080), (0.0060, 0.0098), (0.0054, 0.0110), (0.0060, 0.0122), (0.0054, 0.0134), (0.0060, 0.0146),
              (0.0054, 0.0158), (0.0054, 0.0520)]
    parts += [
        make_lathe(f"foot_pad_{tag}", pad, segments=28, center=(fx, fy, 0), close_bottom=True, close_top=True, mat=brass),
        make_lathe(f"foot_stem_{tag}", thread, segments=10, center=(fx, fy, 0), close_bottom=True, close_top=True, mat=brass),
        make_cylinder_detailed(
            f"foot_nut_{tag}", 0.0088, 0.005, segments=6, bevel=0.0007, center_bottom=(fx, fy, base_z - 0.005), mat=brass,
        ),
    ]

    t, e = BRACE_T, BRACE_T * (math.sqrt(2) - 1)
    bx, by = BRACE_K - INNER_Y, BRACE_K - INNER_X  # where the diagonal meets each rail
    plan = (
        (bx - 0.026, INNER_Y), (bx, INNER_Y), (INNER_X, by), (INNER_X, by - 0.026),
        (INNER_X - t, by - 0.026), (INNER_X - t, by - e), (bx - e, INNER_Y - t), (bx - 0.026, INNER_Y - t),
    )
    parts.append(prism(f"brace_{tag}", [(x * sx, y * sy) for x, y in plan], 0.645, 0.701, 0.0007, steel))

    d = math.sqrt(0.5)
    mx, my = (bx + INNER_X) / 2 - t * d, (by + INNER_Y) / 2 - t * d
    for k, z in enumerate((0.658, 0.688)):
        parts.append(make_bolt_or_rivet(
            f"leg_bolt_{tag}{k}", 0.0075, 0.0055, 0.004, 0.030,
            (mx * sx, my * sy, z), normal=(-d * sx, -d * sy, 0), style="hex", mat=steel,
        ))
    flanges = (((bx - 0.0135) * sx, (INNER_Y - t) * sy, 0, -sy), ((INNER_X - t) * sx, (by - 0.0135) * sy, -sx, 0))
    for k, (x, y, nx, ny) in enumerate(flanges):
        parts.append(wood_screw(f"brace_screw_{tag}{k}", 0.016, (x, y, 0.673), (nx, ny, 0), steel))
    return parts


def build() -> dict:
    assert abs(sum(BOARDS) - TOP_W) < 1e-9, "board widths must add up to the tabletop width"

    oak_x = mat_wood("oak_rail_x", species="oak", finish="satin", wear=0.10, grain_axis="X", seed=31.0)
    oak_y = mat_wood("oak_rail_y", species="oak", finish="satin", wear=0.10, grain_axis="Y", seed=37.0)
    oak_z = mat_wood("oak_leg", species="oak", finish="satin", wear=0.10, grain_axis="Z", seed=43.0)
    steel = mat_metal("brace_steel", kind="brushed_steel", wear=0.12, seed=5.0)
    brass = mat_metal("leveller_brass", kind="brass", wear=0.12, seed=9.0)

    objects = [make_tabletop()] + make_apron(oak_x, oak_y, steel)
    for sx, sy in CORNERS:
        objects += make_corner(sx, sy, oak_z, steel, brass)
    return {"objects": objects, "glass_objects": []}
