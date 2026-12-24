"""Wood clipboard with a spring clip and five fanned sheets. CC0 1.0, fully procedural.

The reader sits at -Y, the clip is at the +Y end, and the board rests on z = 0.
"""
import math
import sys
from pathlib import Path

import bmesh
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from pipeline.craft_lib import boolean_cut, new_mesh_object  # noqa: E402
from pipeline.pbr_materials import (  # noqa: E402
    _add_obj_coord, _init_mat, _mix_color, mat_metal, mat_paper, mat_wood,
)

PROP_META = {
    "id": "clipboard-notes",
    "name_ja": "木製クリップボードと書類束",
    "name_en": "Wood Clipboard with Document Stack",
    "category": "books-stationery",
    "budget_tier": "small",
    "tex_res": 2048,
    "tags": [
        "クリップボード", "書類", "文房具", "オフィス", "紙",
        "clipboard", "document", "stationery", "office", "paper",
    ],
    "description_ja": (
        "角を丸めた樺合板の板に、ばね式のスチールクリップを真鍮リベット2本で留めたクリップボードです。"
        "クリップの窓からコイルばねが見え、少しずつずらして重ねたクリーム色の書類5枚を挟んでいます。"
    ),
    "description_en": (
        "A round-cornered birch-plywood clipboard with a spring-hinged brushed-steel clip held by two brass rivets. "
        "The coil spring shows through a window in the lever, and the jaw grips five lightly fanned cream sheets."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("spring-window-and-lever", (0.0, 0.130, 0.018), (0.055, -0.085, 0.100)),
        ("brass-rivet-and-hinge-pin", (0.058, 0.135, 0.010), (0.085, -0.060, 0.060)),
        ("jaw-lip-gripping-sheets", (0.040, 0.109, 0.008), (0.060, -0.110, 0.050)),
        ("fanned-corner-and-ground-contact", (0.098, -0.142, 0.005), (0.075, -0.095, 0.050)),
    ],
    "cross_sections": [
        ("spring-pin-and-jaw", "X", 0.0),
        ("rivets-into-board", "Y", 0.140),
    ],
}

BOARD_W, BOARD_L, BOARD_T = 0.230, 0.320, 0.005
TOTAL_H = 0.032
# The chamfers stay inside the 1 mm face veneers, so all four glue lines run along the upright edge.
CHAMFER_RUN, CHAMFER_RISE = 0.0008, 0.0006
PLIES = 5
GLUE_LINE = 0.18  # half-width of a glue line, as a share of one ply
GRAIN_TIGHTEN = 2.4

# Thicker than real paper so that five layers still read at prop scale.
SHEET_T = 0.0004
# Smaller than SHEET_T, so neighbouring sheets overlap instead of leaving a gap.
SHEET_PITCH = 0.00036
# Sheet edges slope 0.3 mm over their 0.4 mm height, which keeps them in the UV island of the sheet face beside
# them. An upright edge would get its own island, too narrow to catch a texel centre, and would bake black.
EDGE_RUN = 0.0003
SHEET_W, SHEET_FRONT, SHEET_REAR = 0.190, 0.254, 0.0105  # front/rear reach from the jaw line
STACK_Z = BOARD_T - 0.00005
FAN_DEG = (1.6, 1.1, 0.5, 0.1, -0.5)  # bottom to top
TOP_LAYER = len(FAN_DEG) - 1
# Every sheet also lies this far right of and in front of the one above it, so parallel edges never cross.
SLIP_X, SLIP_Y = 0.0008, 0.0016
PAPER_TOP = STACK_Z + TOP_LAYER * SHEET_PITCH + SHEET_T
CURL_N, CURL_STRIP, CURL_DEG = 6, 0.0053, 3.5

PRINT_LEFT = -0.072
# (distance from the jaw line, bar height, right end): a heading, then text rows
PRINT = [(-0.034, 0.0034, -0.012)] + [
    (-0.058 - 0.0165 * i, 0.0014, right)
    for i, right in enumerate((0.068, 0.072, 0.061, 0.021, 0.070, 0.066, 0.072, 0.058, -0.006))
]

PLATE_T = 0.0012
PLATE_HW, TAB_HW, TIP_R = 0.050, 0.029, 0.0057
LEVER_DEG = 26.0
CLIP_REAR_Y = 0.158
BASE_TOP = 0.0062
COIL_R, WIRE_R, COIL_PITCH = 0.0041, 0.00135, 0.00285
SPRING_S = 0.010  # where the coil touches the lever, measured along the flat lever strip
SPRING_LEG_DEG = 12.0
RIVET_X, RIVET_Y = 0.0637, 0.140


def _arc(cx, cy, r, a0, a1, n):
    angles = [math.radians(a0 + (a1 - a0) * i / n) for i in range(n + 1)]
    return [(cx + r * math.cos(a), cy + r * math.sin(a)) for a in angles]


def _circle(cx, cy, r, n):
    return _arc(cx, cy, r, 0, 360, n)[:-1]


def _rounded_rect(w, l, r, n, cy=0.0):
    x, y = w / 2 - r, l / 2 - r
    return (_arc(x, cy + y, r, 0, 90, n) + _arc(-x, cy + y, r, 90, 180, n)
            + _arc(-x, cy - y, r, 180, 270, n) + _arc(x, cy - y, r, 270, 360, n))


def _miter(p, q, r):
    """Left-hand offset at q that shifts both adjoining segments by exactly one unit."""
    d0 = (Vector(q) - Vector(p)).normalized()
    d1 = (Vector(r) - Vector(q)).normalized()
    return Vector((-(d0.y + d1.y), d0.x + d1.x)) / (1.0 + d0.dot(d1))


def _finish(name, bm, mats, smooth):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    slots = [f.material_index for f in bm.faces]
    obj = new_mesh_object(name, bm, mat=mats[0], auto_smooth_deg=smooth)
    for mat in mats[1:]:
        obj.data.materials.append(mat)
    obj.data.polygons.foreach_set("material_index", slots)
    return obj


def _loft(name, rings, mats, bands=None, smooth=35.0):
    """Closed solid through equal-length point rings; bands gives the material slot of each side band."""
    bm = bmesh.new()
    loops = [[bm.verts.new(p) for p in ring] for ring in rings]
    bm.faces.new(loops[0])
    bm.faces.new(loops[-1])
    for b, (lo, hi) in enumerate(zip(loops, loops[1:])):
        for i in range(len(lo)):
            face = bm.faces.new((lo[i - 1], lo[i], hi[i], hi[i - 1]))
            face.material_index = bands[b] if bands else 0
    return _finish(name, bm, mats, smooth)


def _prism(name, outline, levels, axis, mats, bands=None, smooth=35.0):
    """Extrude a CCW outline through (position, inset) levels along Z, or along X for side plates."""
    n = len(outline)
    rings = []
    for w, inset in levels:
        ring = []
        for i, q in enumerate(outline):
            u, v = Vector(q) + _miter(outline[i - 1], q, outline[(i + 1) % n]) * inset
            ring.append((u, v, w) if axis == "Z" else (w, u, v))
        rings.append(ring)
    return _loft(name, rings, mats, bands, smooth)


def _bend(a0, a1, radius, n):
    """Chord steps (length, heading in degrees) that turn from a0 to a1."""
    turn = (a1 - a0) / n
    chord = 2 * radius * math.sin(math.radians(abs(turn)) / 2)
    return [(chord, a0 + (i + 0.5) * turn) for i in range(n)]


def _walk(steps):
    pts = [(0.0, 0.0)]
    for length, deg in steps:
        a = math.radians(deg)
        pts.append((pts[-1][0] + length * math.cos(a), pts[-1][1] + length * math.sin(a)))
    return pts


def _clip_profile():
    """Mid-surface rows (y, z) of the one-piece jaw and lever, plus the row where the flat lever starts.

    The lever length is solved so that the lip bites the top sheet and the tab tops out at TOTAL_H.
    """
    front = ([(0.0012, -35), (0.0018, -35)] + _bend(-35, 48, 0.0032, 6)
             + [(0.005, 48)] + _bend(48, LEVER_DEG, 0.010, 2))
    tip = _bend(LEVER_DEG, 2, 0.009, 3) + [(0.0008, 2), (0.0008, 2), (0.0004, 2)]
    lip_z = PAPER_TOP - 0.00014 + PLATE_T / 2
    low = min(z for _, z in _walk(front))
    rise = TOTAL_H - PLATE_T / 2 * math.cos(math.radians(2)) - lip_z
    fixed = _walk(front + tip)[-1][1] - low
    lever = (rise - fixed) / math.sin(math.radians(LEVER_DEG))
    rows = _walk(front + [(lever, LEVER_DEG)] + tip)
    dy, dz = CLIP_REAR_Y - rows[-1][0], lip_z - low
    return [(y + dy, z + dz) for y, z in rows], len(front)


def _clip_plate(rows, k, mat):
    """Pressed-steel jaw and lever: bent strips around one flat strip that carries the spring window."""
    half = [0.0468, 0.0490] + [PLATE_HW] * (k - 1)
    for p in rows[k + 1:]:
        gap = max(0.0, TIP_R - math.dist(p, rows[-1]))
        half.append(TAB_HW - TIP_R + math.sqrt(TIP_R ** 2 - gap ** 2))

    bm = bmesh.new()

    def pair(x, p, n):
        """Top and bottom vertices of one plate point."""
        return bm.verts.new((x, p[0] + n.x, p[1] + n.y)), bm.verts.new((x, p[0] - n.x, p[1] - n.y))

    before = tuple(2 * a - b for a, b in zip(rows[0], rows[1]))
    after = tuple(2 * a - b for a, b in zip(rows[-1], rows[-2]))
    padded = [before, *rows, after]
    normals = [_miter(*padded[i:i + 3]) * (PLATE_T / 2) for i in range(len(rows))]
    right = [pair(w, p, n) for w, p, n in zip(half, rows, normals)]
    left = [pair(-w, p, n) for w, p, n in zip(half, rows, normals)]

    a = math.radians(LEVER_DEG)
    flat_n = Vector((-math.sin(a), math.cos(a))) * (PLATE_T / 2)

    def on_flat(x, s):
        return pair(x, (rows[k][0] + s * math.cos(a), rows[k][1] + s * math.sin(a)), flat_n)

    # Rounded shoulders where the wide jaw steps in to the finger tab.
    shoulder = _arc(0.0455, 0.0165, 0.0045, 0, 90, 4) + _arc(0.0325, 0.0245, 0.0035, 270, 180, 3)
    side_r = [on_flat(x, s) for x, s in shoulder]
    side_l = [on_flat(-x, s) for x, s in shoulder]
    wx, c, s0, s1 = 0.0105, 0.0015, SPRING_S - 0.0063, SPRING_S + 0.0063
    window = [on_flat(x, s) for x, s in (
        (c - wx, s0), (wx - c, s0), (wx, s0 + c), (wx, s1 - c),
        (wx - c, s1), (c - wx, s1), (-wx, s1 - c), (-wx, s0 + c))]

    panels = [(left[i], right[i], right[i + 1], left[i + 1]) for i in range(len(rows) - 1) if i != k]
    panels.append((left[k], right[k], window[1], window[0]))
    panels.append((right[k], *side_r, right[k + 1], left[k + 1], *reversed(side_l), left[k],
                   window[0], *reversed(window[1:])))
    for panel in panels:
        for face in (0, 1):
            bm.faces.new([v[face] for v in panel])
    outline = [*right[:k + 1], *side_r, *right[k + 1:], *reversed(left[k + 1:]), *reversed(side_l),
               *reversed(left[:k + 1])]
    for loop in (outline, window):
        for i in range(len(loop)):
            bm.faces.new((loop[i - 1][0], loop[i][0], loop[i][1], loop[i - 1][1]))
    return _finish("clipboard_clip_plate", bm, [mat], 35.0)


def _spring(pin, mat):
    """Torsion spring wound on the pin: one leg presses the base plate, the other lifts the lever."""
    start, end = -90.0 - SPRING_LEG_DEG, 90.0 + LEVER_DEG - 360.0 * 5
    # Finer steps over the crown that shows through the window, coarser ones underneath.
    stops = [360 * t + a for t in range(-5, 1) for a in (-8, 20, 48, 76, 104, 132, 160, 188, 229, 270, 311)]
    phis = [start, *sorted((a for a in stops if end < a < start), reverse=True), end]

    def section(phi, slide=0.0):
        """Wire section at a coil angle, slid along the tangent to form the straight legs."""
        a = math.radians(phi)
        out = Vector((0.0, math.cos(a), math.sin(a)))
        along = Vector((0.0, math.sin(a), -math.cos(a)))
        x = COIL_PITCH * ((start - phi) - (start - end) / 2) / 360.0
        centre = Vector((x, *pin)) + out * COIL_R + along * slide
        ring = [math.tau * j / 5 for j in range(5)]
        return [centre + (out * math.cos(t) + Vector((math.sin(t), 0.0, 0.0))) * WIRE_R for t in ring]

    drop = pin[1] + COIL_R * math.sin(math.radians(start)) - (BASE_TOP + WIRE_R - 0.0003)
    lower_leg = section(start, -drop / math.sin(math.radians(SPRING_LEG_DEG)))
    upper_leg = section(end, 0.0138)
    return _loft("clipboard_spring", [lower_leg, *map(section, phis), upper_leg], [mat], smooth=80.0)


def _fan(u, v, layer, lip_y):
    """Point of one sheet: turned about the middle of the jaw line, then slipped out from under the sheet above."""
    a, below = math.radians(FAN_DEG[layer]), TOP_LAYER - layer
    return (u * math.cos(a) - v * math.sin(a) + below * SLIP_X,
            lip_y + u * math.sin(a) + v * math.cos(a) - below * SLIP_Y)


def _lower_sheets(lip_y, mat):
    """Four lower sheets fused into one solid, which removes hidden faces that would waste texture space.

    Each sheet leans back and to the left by EDGE_RUN: its exposed right and front edges face up, its overhung
    left and rear edges face down, and the whole stack unwraps into one island per side without overlaps.
    """
    hw = SHEET_W / 2
    corners = ((hw, -SHEET_FRONT), (hw, SHEET_REAR), (-hw, SHEET_REAR), (-hw, -SHEET_FRONT))
    sheets = []
    for i in range(TOP_LAYER):
        z = STACK_Z + i * SHEET_PITCH
        foot = [_fan(u, v, i, lip_y) for u, v in corners]
        sheets.append(_loft(f"clipboard_sheet_{i}", [
            [(x, y, z) for x, y in foot],
            [(x - EDGE_RUN, y + EDGE_RUN, z + SHEET_T) for x, y in foot],
        ], [mat]))
    for sheet in sheets[1:]:
        boolean_cut(sheets[0], sheet, operation="UNION")
    # The overlap leaves a 0.04 mm step wherever two sheet edges cross; collapse each to one vertex.
    # Flat shading because edges created by the union carry no sharp flag.
    bm = bmesh.new()
    bm.from_mesh(sheets[0].data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0001)
    for face in bm.faces:
        face.smooth = False
    bm.to_mesh(sheets[0].data)
    bm.free()
    return sheets[0]


def _top_sheet(lip_y, mats):
    """Top sheet as one solid: the print bars are faces of it, and the front-right corner curls up."""
    hw, front = SHEET_W / 2, -SHEET_FRONT
    z_low = STACK_Z + TOP_LAYER * SHEET_PITCH
    diag = math.sqrt(2)
    bm = bmesh.new()

    def vert(u, v, dz):
        curled = ((u - hw) - (v - front)) / diag + CURL_N * CURL_STRIP
        shift = lift = 0.0
        for j in range(CURL_N):
            step = min(CURL_STRIP, max(0.0, curled - j * CURL_STRIP))
            a = math.radians((j + 0.5) * CURL_DEG)
            shift += step * (math.cos(a) - 1.0)
            lift += step * math.sin(a)
        x, y = _fan(u + shift / diag, v - shift / diag, TOP_LAYER, lip_y)
        return bm.verts.new((x, y, z_low + lift + dz))

    def pair(u, v):
        """Top and bottom vertices of an outline point; the top one is set in so that the cut edge faces up."""
        du = EDGE_RUN * ((u == -hw) - (u == hw))
        dv = EDGE_RUN * ((v == front) - (v == SHEET_REAR))
        return vert(u + du, v + dv, SHEET_T), vert(u, v, 0.0)

    cuts = [CURL_STRIP * diag * j for j in range(CURL_N, 0, -1)]
    rear_l, front_l, rear_r = pair(-hw, SHEET_REAR), pair(-hw, front), pair(hw, SHEET_REAR)
    along_front = [pair(hw - c, front) for c in cuts]
    along_right = [pair(hw, front + c) for c in cuts]
    corner = pair(hw, front)

    bars = [[vert(u, v, SHEET_T) for u, v in (
        (PRINT_LEFT, mid + h / 2), (PRINT_LEFT, mid - h / 2), (right, mid - h / 2), (right, mid + h / 2))]
        for mid, h, right in PRINT]
    for bar in bars:
        bm.faces.new(bar).material_index = 1
    for bar, below in zip(bars, bars[1:]):
        bm.faces.new((bar[1], below[0], below[3], bar[2]))
    bm.faces.new([rear_l[0], front_l[0], *(v for bar in reversed(bars) for v in (bar[1], bar[0]))])
    bm.faces.new([bars[0][0], *(v for bar in bars for v in (bar[3], bar[2])), bars[-1][1],
                  front_l[0], along_front[0][0], along_right[0][0], rear_r[0], rear_l[0]])
    bm.faces.new([p[1] for p in (rear_l, front_l, along_front[0], along_right[0], rear_r)])

    for face in (0, 1):
        for i in range(CURL_N - 1):
            bm.faces.new((along_front[i][face], along_front[i + 1][face],
                          along_right[i + 1][face], along_right[i][face]))
        bm.faces.new((along_front[-1][face], corner[face], along_right[-1][face]))
    outline = [rear_l, front_l, *along_front, corner, *reversed(along_right), rear_r]
    for i in range(len(outline)):
        bm.faces.new((outline[i - 1][0], outline[i][0], outline[i][1], outline[i - 1][1]))
    return _finish("clipboard_sheet_top", bm, mats, 35.0)


def _mat_ply_edge():
    """Cut edge of the plywood: colour follows height alone, so each ply line runs level around the whole board."""
    mat, nt, bsdf, _ = _init_mat("clipboard_ply_edge")
    long_grain, cross_grain, glue = (0.66, 0.54, 0.38, 1.0), (0.40, 0.28, 0.165, 1.0), (0.15, 0.09, 0.05, 1.0)
    height = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(_add_obj_coord(nt, scale=(1.0, 1.0, 1.0 / BOARD_T)), height.inputs["Vector"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    nt.links.new(height.outputs["Z"], ramp.inputs["Fac"])
    stops = ramp.color_ramp.elements
    stops[0].color = stops[1].color = long_grain
    for i in range(1, PLIES):
        under, over = (long_grain, cross_grain) if i % 2 else (cross_grain, long_grain)
        for offset, color in ((-GLUE_LINE, under), (0.0, glue), (GLUE_LINE, over)):
            stops.new((i + offset) / PLIES).color = color
    # Faint fibres, drawn out along the plies.
    fibre = nt.nodes.new("ShaderNodeTexNoise")
    fibre.inputs["Scale"].default_value = 1.0
    fibre.inputs["Detail"].default_value = 3.0
    nt.links.new(_add_obj_coord(nt, scale=(45.0, 45.0, 1400.0), seed=5.0), fibre.inputs["Vector"])
    shaded = _mix_color(nt, fibre.outputs["Fac"], ramp.outputs["Color"], (0.72, 0.70, 0.66), blend_type="MULTIPLY")
    nt.links.new(shaded, bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.66
    return mat


def build() -> dict:
    birch = mat_wood("clipboard_birch", species="birch", finish="satin", wear=0.10, grain_axis="Y", seed=3.0,
                     color_override=((0.70, 0.58, 0.42), (0.46, 0.35, 0.22)))
    # mat_wood spaces its rings and pores for furniture; a board held in the hand needs them closer together.
    for node in birch.node_tree.nodes:
        if node.type == "MAPPING":
            x, y, z = node.inputs["Scale"].default_value
            node.inputs["Scale"].default_value = (x * GRAIN_TIGHTEN, y, z * GRAIN_TIGHTEN)
    steel = mat_metal("clipboard_brushed_steel", kind="brushed_steel", wear=0.12, seed=2.0)
    spring_steel = mat_metal("clipboard_spring_steel", kind="brushed_steel", color=(0.30, 0.31, 0.34),
                             roughness=0.30, wear=0.08, seed=7.0)
    brass = mat_metal("clipboard_brass", kind="brass", wear=0.12, seed=4.0)
    paper = mat_paper("clipboard_paper_top", color=(0.88, 0.85, 0.77), seed=1.0)
    paper_low = mat_paper("clipboard_paper_stack", color=(0.83, 0.78, 0.68), seed=6.0)
    ink = mat_paper("clipboard_ink", color=(0.11, 0.13, 0.17), seed=1.0)

    rows, k = _clip_profile()
    lip_y = min(rows, key=lambda p: p[1])[0]
    a = math.radians(LEVER_DEG)
    # The upper spring leg bites 0.25 mm into the lever, which fixes the pin position.
    reach = COIL_R + WIRE_R - 0.00025 + PLATE_T / 2

    def on_lever(s, below=0.0):
        y0, z0 = rows[k]
        return (y0 + s * math.cos(a) + below * math.sin(a), z0 + s * math.sin(a) - below * math.cos(a))

    pin = on_lever(SPRING_S, reach)

    objs = [
        _prism("clipboard_board", _rounded_rect(BOARD_W, BOARD_L, 0.016, 8),
               [(0.0, CHAMFER_RUN), (CHAMFER_RISE, 0.0), (BOARD_T - CHAMFER_RISE, 0.0), (BOARD_T, CHAMFER_RUN)],
               "Z", [birch, _mat_ply_edge()], bands=(0, 1, 0), smooth=55.0),
        _prism("clipboard_base_plate", _rounded_rect(0.150, 0.0335, 0.007, 4, cy=0.14025),
               [(BOARD_T - 0.0003, 0.0), (BASE_TOP - 0.0004, 0.0), (BASE_TOP, 0.0004)],
               "Z", [steel], smooth=50.0),
        _prism("clipboard_hinge_pin", _circle(*pin, 0.003, 10), [(-0.0525, 0.0), (0.0525, 0.0)],
               "X", [spring_steel], smooth=50.0),
        _spring(pin, spring_steel),
        _clip_plate(rows, k, steel),
    ]

    lug = [(pin[0] + 0.0075, 0.0052), *_arc(*pin, 0.0056, -8, 188, 10), (pin[0] - 0.0068, 0.0052)]
    cheek = [on_lever(0.0175), on_lever(0.0042), *_arc(*pin, 0.005, 200, 345, 4)]
    for tag, side in (("l", -1), ("r", 1)):
        objs += [
            _prism(f"clipboard_lug_{tag}", lug, [(side * 0.0508, 0.0), (side * 0.0522, 0.0)], "X", [steel]),
            _prism(f"clipboard_cheek_{tag}", cheek, [(side * 0.0484, 0.0), (side * 0.0496, 0.0)], "X", [steel]),
            _prism(f"clipboard_pin_head_{tag}", _circle(*pin, 0.004, 20),
                   [(side * 0.0520, 0.0), (side * 0.0537, 0.0016)], "X", [spring_steel], smooth=50.0),
            _prism(f"clipboard_rivet_head_{tag}", _circle(side * RIVET_X, RIVET_Y, 0.0046, 20),
                   [(BASE_TOP - 0.0002, 0.0), (BASE_TOP + 0.0007, 0.0003), (BASE_TOP + 0.0016, 0.0018)],
                   "Z", [brass], smooth=50.0),
            _prism(f"clipboard_rivet_shank_{tag}", _circle(side * RIVET_X, RIVET_Y, 0.0022, 6),
                   [(0.0014, 0.0), (BASE_TOP + 0.0004, 0.0)], "Z", [brass]),
        ]

    papers = [_lower_sheets(lip_y, paper_low), _top_sheet(lip_y, [paper, ink])]
    # Smart UV gives faces more than 60 degrees off the sheet plane an island of their own; see EDGE_RUN.
    assert all(abs(p.normal.z) > 0.55 for sheet in papers for p in sheet.data.polygons), "paper edge too steep"
    return {"objects": objs + papers, "glass_objects": []}
