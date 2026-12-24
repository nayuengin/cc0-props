"""Wooden desk organizer with stationery: original procedural CC0 1.0 prop.

Authoring units are millimetres, scaled by MM on the way into Blender. The front faces -Y.
"""
import math

import bmesh
from mathutils import Matrix, Vector

from pipeline.craft_lib import make_beveled_box, new_mesh_object
from pipeline.pbr_materials import (
    mat_fabric,
    mat_metal,
    mat_paper,
    mat_plastic,
    mat_rubber,
    mat_wood,
)

PROP_META = {
    "id": "wooden-desk-organizer",
    "name_ja": "木製デスクオーガナイザーと文具セット",
    "name_en": "Wooden Desk Organizer with Stationery",
    "category": "books-stationery",
    "budget_tier": "medium",
    "tex_res": 2048,
    "tags": [
        "文房具", "卓上収納", "ペン立て", "引き出し", "鉛筆", "定規", "メモ帳", "ウォールナット",
        "stationery", "desk organizer", "pencil holder", "drawer", "pencil", "ruler", "notepad", "walnut",
    ],
    "description_ja": (
        "あられ組みで仕上げた、ウォールナット材の卓上収納です。高さの違う3段の仕切りと、"
        "真鍮のつまみが付いた小さな引き出しを備えています。六角軸の鉛筆4本、"
        "縁を斜めに削いだ真鍮の定規、メモ帳が入っています。"
    ),
    "description_en": (
        "A finger-jointed walnut desk caddy with three stepped compartments and a small birch drawer "
        "on a turned brass knob. It holds four sharpened hexagonal pencils, a bevel-edged brass ruler "
        "and a small notepad."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("finger_joints_ground_contact", (-0.1165, -0.034, 0.030), (-0.105, -0.145, 0.050)),
        ("drawer_cavity_brass_knob", (0.012, -0.047, 0.028), (0.050, -0.110, 0.145)),
        ("pencil_tips_ferrule_eraser", (-0.064, 0.045, 0.150), (-0.030, -0.185, 0.045)),
        ("notepad_beveled_ruler", (0.060, 0.038, 0.118), (0.045, -0.175, 0.080)),
    ],
    "cross_sections": [
        ("drawer_knob_and_three_tiers", "X", 0.0007),
        ("front_finger_joints_and_drawer_box", "Y", -0.0315),
    ],
}

MM = 0.001
TOUCH = 0.03  # overlap that keeps resting contacts closed

# Carcass: every tier is a whole number of 8 mm fingers.
PITCH, BOARD = 8.0, 7.0
OUT_X, IN_X = 119.5, 112.5
FRONT, BACK = -35.0, 64.5
PROUD, EASE = 0.1, 0.8
LAP = EASE + TOUCH  # how much tighter a side notch is cut where its finger has an eased arris
REAR_TOP = 112.0
WELL_FRONT, WELL_BACK, WELL_FLOOR = 30.0, 57.5, 7.9
DIVIDER_TOP = 108.0
TRAY_FLOOR = 45.6

# Light and dark walnut, deeper than the library pair because `wood` spreads the light tone evenly.
WALNUT = ((0.165, 0.092, 0.048), (0.055, 0.029, 0.015))

# Pencil section: flat distance, half width of a flat between eased corners, cone radius per mm.
FLAT, HALF, TAPER = 3.45, 1.64, 0.176
FERRULE_R, FERRULE_END = 3.93, 17.4


def across_x(a, b, depth):
    return Vector((a, depth, b)) * MM


def along_y(a, b, depth):
    return Vector((depth, a, b)) * MM


def board(name, outline, place, near, far, mat, eased=(), tips=None):
    """Extrude a closed outline into a board.

    `eased` lists outline edges whose arrises are chamfered on both faces;
    `tips` = (axis, coordinates) finds the finger ends, which are pillowed proud of the joint.
    """
    bm = bmesh.new()
    count = len(outline)
    rows = [[bm.verts.new(place(a, b, depth)) for a, b in outline] for depth in (near, far)]
    for row in rows:
        bm.faces.new(row)
    for i in range(count):
        j = (i + 1) % count
        bm.faces.new((rows[0][i], rows[0][j], rows[1][j], rows[1][i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if eased:
        arrises = [bm.edges.get((row[i], row[(i + 1) % count])) for row in rows for i in eased]
        bmesh.ops.bevel(bm, geom=arrises, offset=EASE * MM, offset_type="OFFSET", segments=1,
                        profile=0.5, affect="EDGES", clamp_overlap=True)
    if tips:
        axis, stops = tips
        bm.normal_update()
        ends = [f for f in bm.faces if abs(f.normal[axis]) > 0.99
                and any(abs(f.calc_center_median()[axis] / MM - stop) < 0.01 for stop in stops)]
        bmesh.ops.inset_individual(bm, faces=ends, thickness=0.6 * MM, depth=PROUD * MM,
                                   use_even_offset=True)
    return new_mesh_object(name, bm, mat)


def slab(name, x, y, z, mat, eased=()):
    """Rectangular board from (low, high) extents; edge 2 is the top."""
    outline = [(x[0], z[0]), (x[1], z[0]), (x[1], z[1]), (x[0], z[1])]
    return board(name, outline, across_x, y[0], y[1], mat, eased)


def comb(runs, full, cut):
    """Finger line climbing in z: each (low, high, long) run sits at `full` when long, else `cut`."""
    return [(full if long else cut, z) for low, high, long in runs for z in (low, high)]


def mirrored(edge, middle=()):
    """Close a right-hand finger line with its mirror image."""
    return [*edge, *middle, *((-x, z) for x, z in reversed(edge))]


def step(y, z):
    """Rounded riser that drops one 24 mm tier, 11.25 degrees per segment."""
    turns = [math.radians(11.25 * i) for i in range(9)]
    crown = [(y - 8 * math.sin(t), z - 8 + 8 * math.cos(t)) for t in turns]
    cove = [(y - 16 + 8 * math.cos(t), z - 16 - 8 * math.sin(t)) for t in turns]
    return crown + cove


def loft(name, rings, mat, smooth=40.0):
    """Skin rings of world points into a watertight solid; a one-point ring closes as a fan."""
    bm = bmesh.new()
    rows = [[bm.verts.new(p) for p in ring] for ring in rings]
    for low, high in zip(rows, rows[1:]):
        count = max(len(low), len(high))
        for i in range(count):
            j = (i + 1) % count
            loop = (low[i % len(low)], low[j % len(low)], high[j % len(high)], high[i % len(high)])
            bm.faces.new(tuple(dict.fromkeys(loop)))
    for row in (rows[0], rows[-1]):
        if len(row) > 2:
            bm.faces.new(row)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return new_mesh_object(name, bm, mat, auto_smooth_deg=smooth)


def basis(origin, xdir, zdir):
    """Matrix taking millimetre part coordinates, with +Z along `zdir`, into the scene."""
    z = zdir.normalized()
    x = (xdir - xdir.dot(z) * z).normalized()
    frame = Matrix((x, z.cross(x), z)).transposed().to_4x4()
    frame.translation = origin
    return Matrix.Scale(MM, 4) @ frame


def circle(frame, radius, z, count):
    return [frame @ Vector((radius * math.cos(a), radius * math.sin(a), z))
            for a in (math.tau * i / count for i in range(count))]


def turned(name, frame, profile, count, mat):
    """Lathe-turned solid from (radius, height) pairs."""
    return loft(name, [circle(frame, r, z, count) for r, z in profile], mat, smooth=50.0)


def strokes(name, lines, mat):
    """Enamel strokes: slim triangular prisms (start, stop, half width, lift) let into a surface."""
    bm = bmesh.new()
    for start, stop, half, lift in lines:
        ends = [[bm.verts.new(p + offset) for offset in (-half - lift, half - lift, lift)]
                for p in (start, stop)]
        for end in ends:
            bm.faces.new(end)
        for i in range(3):
            j = (i + 1) % 3
            bm.faces.new((ends[0][i], ends[0][j], ends[1][j], ends[1][i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return new_mesh_object(name, bm, mat, auto_smooth_deg=20.0)


def pencil(tag, frame, length, paint, cedar, stock, fine_tip=True, fine_end=True):
    """Sharpened hexagonal pencil along local +Z with the eraser end at the origin.

    The end that is buried in the well is built coarse (`fine_* = False`).
    """
    cuts = 5 if fine_tip else 2
    flats = [[Matrix.Rotation(k * math.pi / 3, 3, "Z")
              @ Vector((FLAT, HALF * (2 * i / (cuts - 1) - 1), 0)) for i in range(cuts)]
             for k in range(6)]
    shoulder = length - FLAT / TAPER

    def axis(z):
        return frame @ Vector((0, 0, z))

    def cone(p, radius):
        side = p.xy.normalized() * radius
        return frame @ Vector((side.x, side.y, length - radius / TAPER))

    # Painted shaft: where the cone cuts each flat it leaves the scalloped paint line.
    bm = bmesh.new()
    foot = [[bm.verts.new(frame @ Vector((p.x, p.y, FERRULE_END - 2.4))) for p in (flat[0], flat[-1])]
            for flat in flats]
    crest = [[bm.verts.new(cone(p, p.length)) for p in flat] for flat in flats]
    hub = bm.verts.new(axis(shoulder + 2))
    for k in range(6):
        after = (k + 1) % 6
        bm.faces.new([*foot[k], *reversed(crest[k])])
        bm.faces.new([foot[k][1], foot[after][0], crest[after][0], crest[k][-1]])
    rim = sum(crest, [])
    for a, b in zip(rim, rim[1:] + rim[:1]):
        bm.faces.new((a, b, hub))
    bm.faces.new(sum(foot, []))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    shaft = new_mesh_object(f"{tag}_shaft", bm, paint)

    points = [p for flat in flats for p in flat]
    wood = loft(f"{tag}_cedar", [[axis(shoulder - 6)], [cone(p, p.length) for p in points],
                                 [cone(p, 1.05) for p in points]], cedar)
    lead_base = length - 1.05 / TAPER
    lead = loft(f"{tag}_lead", [[axis(lead_base - 2.5)], circle(frame, 1.10, lead_base, 12),
                                [axis(length)]], stock["lead"])

    if fine_end:
        count = 18
        ferrule = [(3.5, 5.2), (FERRULE_R, 5.7), (FERRULE_R, 9.2), (3.58, 10.2), (FERRULE_R, 11.2),
                   (FERRULE_R, FERRULE_END)]
        eraser = [(1.9, 0), (2.9, 0.35), (3.3, 1.3), (3.3, 8)]
    else:
        count = 12
        ferrule = [(4.0, 5.7), (4.0, FERRULE_END)]
        eraser = [(2.8, 0), (3.3, 0.7), (3.3, 8)]
    return [shaft, wood, lead,
            turned(f"{tag}_ferrule", frame, ferrule, count, stock["brass"]),
            turned(f"{tag}_eraser", frame, eraser, count, stock["rubber"])]


def standing(x, lean, sway, length, tip_up=True):
    """Seat a pencil on the well floor with one flat on the back panel (lean > 0) or the divider."""
    lean, sway = math.radians(lean), math.radians(sway)
    up = Vector((math.sin(sway), math.sin(lean) * math.cos(sway), math.cos(lean) * math.cos(sway)))
    toward = Vector((0, math.copysign(1, lean), 0))
    flat = (toward - toward.dot(up) * up).normalized()
    edge_y, edge_z = (WELL_BACK, REAR_TOP - EASE) if lean > 0 else (WELL_FRONT, DIVIDER_TOP - EASE)
    foot_radius = 2.8 if tip_up else 0.0
    z = WELL_FLOOR + foot_radius * math.sqrt(1 - up.z ** 2) - TOUCH
    rise = edge_z - z
    y = edge_y - (FLAT - TOUCH - rise * (up.x / up.z * flat.x + flat.z)) / flat.y
    assert WELL_FRONT + 4.1 < y < WELL_BACK - 4.1, "pencil foot misses the well"
    foot = Vector((x, y, z))
    return basis(foot, flat, up) if tip_up else basis(foot + up * length, flat, -up)


def lying(x, y, yaw, length):
    """Lay a pencil on the tray: it bears on the ferrule and on the far end of one painted flat."""
    drop = (FERRULE_R - FLAT) / (length - FLAT / TAPER - FERRULE_END)
    yaw = math.radians(yaw)
    along = Vector((math.cos(yaw), math.sin(yaw), -drop)).normalized()
    origin = Vector((x, y, 0)) - along * length / 2
    origin.z = TRAY_FLOOR + FERRULE_R + FERRULE_END * drop - TOUCH
    return basis(origin, Vector((0, 0, -1)), along)


def leaning(floor, arris, lean, tilt=0.0, half=0.0):
    """Axes and seat of a flat item standing on `floor` with its rear face on a level (y, z) arris.

    `tilt` rolls it onto its right-hand corner; `half` is its half width.
    """
    lean, tilt = math.radians(lean), math.radians(tilt)
    across = Vector((math.cos(tilt), -math.sin(tilt) * math.sin(lean), -math.sin(tilt) * math.cos(lean)))
    up = Vector((math.sin(tilt), math.cos(tilt) * math.sin(lean), math.cos(tilt) * math.cos(lean)))
    z = floor - TOUCH - half * across.z
    y = arris[0] + TOUCH - (arris[1] - z) * math.tan(lean)
    return across, up, y, z


def build_carcass(side_mat, long_mat, inner_mat):
    rear_runs = [(i * PITCH, (i + 1) * PITCH, i % 2 == 0) for i in range(14)]
    rear = comb(rear_runs, BACK, BACK - BOARD)
    crest = step(24, REAR_TOP) + step(-4, 88)
    # Rail, lip and back carry their eased arrises right through the joint. Cutting the side notches tight
    # there buries every chamfer in solid wood, so no corner is left open.
    nose = comb([(0, 8 - LAP, False), (8 - LAP, 40 + LAP, True), (40 + LAP, 48, False), (48, 56, True),
                 (56, 64, False)], FRONT, FRONT + BOARD)[::-1]
    nose[:2] = [(y - LAP, z) for y, z in nose[:2]]
    rear[-2:] = [(y + LAP, z) for y, z in rear[-2:]]
    crest_edges = range(len(rear) - 1, len(rear) + len(crest))
    parts = [board(f"side_{tag}", rear + crest + nose, along_y, sign * IN_X, sign * OUT_X, side_mat,
                   crest_edges, (1, (FRONT, BACK)))
             for tag, sign in (("left", -1), ("right", 1))]

    ends = (0, (-OUT_X, OUT_X))
    edge = comb([(low, high, not long) for low, high, long in rear_runs], OUT_X, IN_X)
    parts.append(board("back_panel", mirrored(edge), across_x, BACK - BOARD, BACK, long_mat,
                       [len(edge) - 1], ends))
    edge = comb([(40, 48, True), (48, 56, False), (56, 64, True)], OUT_X, IN_X)
    scoop = [(x, 64 - 4.25 * (1 + math.cos(math.pi * x / 55))) for x in range(55, -56, -11)]
    lip = mirrored(edge, scoop)
    lip_edges = [*range(len(edge) - 1, len(edge) + len(scoop)), len(lip) - 1]
    parts.append(board("front_lip", lip, across_x, FRONT, FRONT + BOARD, long_mat, lip_edges, ends))
    parts.append(board("front_rail", mirrored([(OUT_X, 0), (OUT_X, 8)]), across_x, FRONT, FRONT + BOARD,
                       long_mat, [1], ends))

    # Panels and dividers run 2.5-3 mm into the grooves of the boards around them.
    housed = (-IN_X - 3, IN_X + 3)
    return parts + [
        slab("base_panel", housed, (FRONT + 4, WELL_BACK + 3), (2.5, WELL_FLOOR), inner_mat),
        slab("tray_floor", housed, (FRONT + 4, 27.5), (40.6, TRAY_FLOOR), inner_mat),
        slab("divider_rear", housed, (25, WELL_FRONT), (WELL_FLOOR - 2.5, DIVIDER_TOP), inner_mat, [2]),
        slab("divider_front", housed, (-3, 2), (TRAY_FLOOR - 2.5, 84), inner_mat, [2]),
    ]


def build_drawer(front_mat, side_mat, box_mat, brass):
    """Inset drawer standing 18 mm open; it bears on the front rail and base panel."""
    face = FRONT - 18
    centre_z = 24.05
    side = [(face + 4, 7.95), (face + 58, 7.95), (face + 58, 34.5), (face + 4, 34.5)]
    knob = basis(Vector((0, face, centre_z)), Vector((1, 0, 0)), Vector((0, -1, 0)))
    knob_profile = [(5.3, -0.4), (5.3, 0.8), (3.5, 1.9), (2.7, 3.4), (3.0, 5.0), (4.35, 6.45),
                    (5.85, 7.45), (6.4, 8.2), (6.5, 8.8), (6.35, 9.45), (5.85, 10.2), (4.35, 11.25),
                    (1.9, 12.0)]
    return [
        make_beveled_box("drawer_front", (223.6 * MM, BOARD * MM, 30.7 * MM),
                         center=(0, (face + BOARD / 2) * MM, centre_z * MM), bevel=0.9 * MM, segments=1,
                         mat=front_mat),
        board("drawer_side_left", side, along_y, -111.5, -106.5, side_mat, [2]),
        board("drawer_side_right", side, along_y, 106.5, 111.5, side_mat, [2]),
        slab("drawer_back", (-109, 109), (face + 52, face + 56.5), (11.2, 32), box_mat),
        slab("drawer_bottom", (-109, 109), (face + 4.5, face + 54), (10, 12.4), box_mat),
        turned("knob", knob, knob_profile, 24, brass),
        turned("knob_shank", knob, [(2.0, -5.5), (2.0, 0.2)], 8, brass),
    ]


def build_ruler(brass, enamel):
    """15 cm brass rule leaning into the rear right corner, graduated on its bevelled left edge."""
    length, half, bore_z = 155, 13, 146
    arris = (WELL_BACK, REAR_TOP - EASE)
    across, up, y, z = leaning(WELL_FLOOR, arris, 7.5, tilt=4, half=half)
    reach = (arris[1] - z - half * across.z) / up.z
    x = IN_X + TOUCH - half * across.x - reach * up.x
    frame = basis(Vector((x, y, z)), across, up)

    section = [(half, 0), (half, -1.6), (12.6, -2.0), (-5.5, -2.0), (-half, -0.5), (-half, 0)]
    bore = [(3.5 + 2.6 * math.cos(a), bore_z + 2.6 * math.sin(a))
            for a in (math.tau * i / 20 for i in range(20))]
    bm = bmesh.new()
    rows = [[bm.verts.new(frame @ Vector((w, d, s))) for w, d in section] for s in (0, bore_z, length)]
    rims = [[bm.verts.new(frame @ Vector((w, d, s))) for w, s in bore] for d in (-2.0, 0)]
    bm.faces.new(rows[0])
    bm.faces.new(rows[2])
    for low, high in zip(rows, rows[1:]):
        for i in (0, 1, 3, 4):
            bm.faces.new((low[i], low[i + 1], high[i + 1], high[i]))
    # Front and rear faces are split level with the hanging hole so the bore stays a true opening.
    for rim, a, b in ((rims[0], 2, 3), (rims[1], 0, 5)):
        bm.faces.new([rows[0][a], rows[0][b], rows[1][b], *rim[10:], rim[0], rows[1][a]])
        bm.faces.new([rows[2][b], rows[2][a], rows[1][a], *rim[:11], rows[1][b]])
    for i in range(20):
        j = (i + 1) % 20
        bm.faces.new((rims[0][i], rims[0][j], rims[1][j], rims[1][i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])

    turn = frame.to_3x3()
    half_width, lift = turn @ Vector((0, 0, 0.5)), turn @ Vector((-0.022, -0.108, 0))
    ticks = [tuple(frame @ Vector((w, -0.5 - 0.2 * (w + half), 2.5 + 5 * i)) for w in (-12.7, stop))
             + (half_width, lift)
             for i in range(31) for stop in ((-6.3 if i % 2 == 0 else -8.5),)]
    return [new_mesh_object("ruler", bm, brass, auto_smooth_deg=9.0), strokes("ruler_scale", ticks, enamel)]


def build_notepad(ivory, sage, kraft, linen, ink):
    """Tape-bound pad of slightly slipped sheaves, leaning on the rear divider."""
    across, up, y, z = leaning(TRAY_FLOOR, (25, DIVIDER_TOP - EASE), 10)
    pad = basis(Vector((8, y, z)), across, up)

    def slipped(degrees, slide):
        middle = Matrix.Translation((0, 0, 39))
        return (pad @ Matrix.Translation((slide, 0, 0)) @ middle
                @ Matrix.Rotation(math.radians(degrees), 4, "Y") @ middle.inverted())

    def sheaf(name, frame, half, low, high, rear, front, mat):
        corners = ((-half, low), (half, low), (half, high), (-half, high))
        return loft(name, [[frame @ Vector((w, d, s)) for w, s in corners] for d in (rear, front)], mat)

    top = slipped(-0.9, -0.5)
    tape = [(0.25, 68.5), (0.25, 77.8), (-0.65, 78.7), (-8.05, 78.7), (-8.95, 77.8), (-8.95, 68.5)]
    half_width, lift = pad.to_3x3() @ Vector((0, 0, 0.4)), pad.to_3x3() @ Vector((0, -0.07, 0))
    rules = [(top @ Vector((-31, -8.6, s)), top @ Vector((31, -8.6, s)), half_width, lift)
             for s in range(10, 60, 8)]
    return [
        sheaf("pad_board", pad, 37, 0, 78, 0, -1.3, kraft),
        sheaf("pad_sheaf_rear", pad, 36, 0.6, 77, -1.2, -4.6, ivory),
        sheaf("pad_sheaf_middle", slipped(0.7, 0.5), 36, 0.6, 76.6, -4.5, -6.4, sage),
        sheaf("pad_sheaf_front", top, 36, 0.8, 76.8, -6.3, -8.6, ivory),
        loft("pad_tape", [[pad @ Vector((w, d, s)) for d, s in tape] for w in (-37.3, 37.3)], linen),
        strokes("pad_rules", rules, ink),
    ]


def wood(name, species, grain, seed, **extra):
    """Library wood retuned from furniture scale to 7 mm boards: thin growth lines, fine pores, flat faces.

    Rings centred far off at 45 degrees cross upright and level faces alike, about 2.5 mm apart. Each is a
    narrow dark line on an even ground; the library's tone ramp across the whole ring reads as slats.
    """
    mat = mat_wood(name, species=species, grain_axis=grain, seed=seed,
                   color_override=WALNUT if species == "walnut" else None, **extra)
    nt = mat.node_tree
    rings, pores, bump = (next(n for n in nt.nodes if n.type == kind)
                          for kind in ("TEX_WAVE", "TEX_NOISE", "BUMP"))
    layout = rings.inputs["Vector"].links[0].from_node
    line, pore = (n.outputs["Fac"].links[0].to_node for n in (rings, pores))
    tone = line.outputs["Result"].links[0].to_node
    sheen, shade = (next(k.to_node for k in n.outputs[0].links if k.to_node.type == "MAP_RANGE")
                    for n in (tone, pore))
    figure, facing, size, split, ends = (nt.nodes.new(f"ShaderNode{kind}") for kind in (
        "TexNoise", "NewGeometry", "VectorMath", "SeparateXYZ", "MapRange"))

    rings.wave_profile = "SIN"
    size.operation = "ABSOLUTE"
    gloss = (sheen.inputs["To Min"].default_value + sheen.inputs["To Max"].default_value) / 2
    for node, values in (
        (layout, {"Location": (5.0 + seed,) * 3}),
        (rings, {"Scale": 15.0, "Distortion": 12.0, "Detail": 2.0, "Detail Scale": 0.3}),
        (line, {"From Min": 0.0, "From Max": 0.5, "To Max": 0.85}),
        (figure, {"Scale": 5.0}),
        # Pores of about 0.6 x 10 mm: anything finer than a texel would bake to a flat average.
        (pores, {"Scale": 18.0, "Detail": 1.0, "Roughness": 0.5}),
        (pore, {"From Min": 0.34, "From Max": 0.42}),
        (shade, {"To Min": 0.3}),
        (ends, {"From Min": 0.7, "From Max": 0.95, "To Min": 1.0, "To Max": 0.55}),
        (sheen, {"To Min": gloss + 0.05, "To Max": gloss - 0.05}),
        (bump, {"Strength": 0.03}),
    ):
        for key, value in values.items():
            node.inputs[key].default_value = value

    # Lines fade in and out along the board instead of repeating evenly.
    nt.links.new(layout.outputs["Vector"], figure.inputs["Vector"])
    nt.links.new(figure.outputs["Fac"], line.inputs["To Min"])
    # End grain drinks more oil, and its darker tone keeps the flush finger ends legible.
    nt.links.new(facing.outputs["Normal"], size.inputs[0])
    nt.links.new(size.outputs["Vector"], split.inputs["Vector"])
    nt.links.new(split.outputs[grain], ends.inputs["Value"])
    nt.links.new(ends.outputs["Result"], shade.inputs["To Max"])
    return mat


def build():
    brass = mat_metal("polished_brass", kind="brass", wear=0.12, seed=2.0)
    objects = build_carcass(wood("walnut_side", "walnut", "Y", 1.0), wood("walnut_long", "walnut", "X", 4.0),
                            wood("walnut_inner", "walnut", "X", 7.0, wear=0.08))
    objects += build_drawer(wood("walnut_drawer", "walnut", "X", 11.0),
                            wood("birch_side", "birch", "Y", 3.0, finish="matte"),
                            wood("birch_box", "birch", "X", 5.0, finish="matte"), brass)
    objects += build_ruler(mat_metal("ruler_brass", kind="brass", roughness=0.34, wear=0.10, seed=6.0),
                           mat_plastic("scale_enamel", color=(0.03, 0.025, 0.02), roughness=0.5))
    objects += build_notepad(mat_paper("paper_ivory", seed=1.0),
                             mat_paper("paper_sage", color=(0.50, 0.62, 0.50), seed=2.0),
                             mat_paper("paper_kraft", color=(0.42, 0.27, 0.15), seed=3.0),
                             mat_fabric("tape_linen", color=(0.30, 0.045, 0.04), weave="linen"),
                             mat_paper("rule_ink", color=(0.20, 0.36, 0.54), seed=4.0))

    stock = {
        "brass": brass,
        "lead": mat_plastic("graphite", color=(0.055, 0.055, 0.06), roughness=0.34),
        "rubber": mat_rubber("eraser_pink", color=(0.80, 0.30, 0.30)),
    }
    cedar = wood("cedar_upright", "cedar", "Z", 2.0, finish="matte", wear=0.05)
    cedar_flat = wood("cedar_flat", "cedar", "X", 8.0, finish="matte", wear=0.05)
    mustard, teal, brick, navy = (
        mat_plastic(f"paint_{name}", color=color, roughness=0.28, seed=seed)
        for seed, (name, color) in enumerate((
            ("mustard", (0.78, 0.42, 0.04)), ("teal", (0.02, 0.16, 0.15)),
            ("brick", (0.50, 0.045, 0.03)), ("navy", (0.025, 0.055, 0.19)))))
    objects += pencil("pencil_navy", standing(-84, 6.5, -4, 173.3), 173.3, navy, cedar, stock, fine_end=False)
    objects += pencil("pencil_brick", standing(-68, -6.5, 2.5, 158), 158, brick, cedar, stock, fine_end=False)
    objects += pencil("pencil_teal", standing(-50, 6, 6, 165, tip_up=False), 165, teal, cedar, stock,
                      fine_tip=False)
    objects += pencil("pencil_mustard", lying(6, -15.5, 3.2, 156), 156, mustard, cedar_flat, stock)
    return {"objects": objects, "glass_objects": []}
