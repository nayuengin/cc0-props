"""Aluminum 65% mechanical keyboard - original procedural CC0 prop.

Authoring convention: the board is modelled in millimetres in a flat "typing
plane" frame (x = width, v = depth from the front edge, w = height above the
case bottom) and tilted 6 degrees into world metres by the BOARD matrix. Only the
parts that touch the desk (bar foot, pads, cable end) are modelled world-aligned.
"""
import math
from typing import NamedTuple

import bmesh
import bpy
import numpy as np
from mathutils import Matrix, Vector

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_fabric, mat_metal, mat_plastic, mat_rubber

PROP_META = {
    "id": "mechanical-keyboard-65",
    "name_ja": "アルミ削り出し65%メカニカルキーボード",
    "name_en": "Aluminum 65% Mechanical Keyboard",
    "category": "electronics",
    "budget_tier": "medium",
    "tex_res": 2048,
    "tags": [
        "キーボード", "メカニカルキーボード", "65%", "アルミ削り出し", "レトロ",
        "真鍮ノブ", "デスク", "PC周辺機器", "ゲーミング",
        "keyboard", "mechanical keyboard", "65 percent", "aluminum", "retro",
        "brass knob", "desk", "computer", "gaming",
    ],
    "description_ja": (
        "ダークグレーのアルマイト仕上げを施した、アルミ削り出しケースの65%メカニカルキーボード。"
        "オフホワイトのキーキャップに朱色のEscとEnterを合わせ、右上には真鍮のローレットノブを配置。"
        "真鍮のバーフットで6度の傾斜をつけ、背面のUSB-C端子には短い編組ケーブルを接続しています。"
    ),
    "description_en": (
        "Compact 65% mechanical keyboard with a machined, dark-gray anodized aluminum case. "
        "Sculpted off-white keycaps with vermilion Esc and Enter accents, a knurled brass volume "
        "knob, a brass bar foot that sets a 6-degree typing angle, and a recessed rear USB-C port "
        "with a short braided cable ending in a brass aviator connector."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("knurled_knob_pocket_bezel", (0.138, 0.032, 0.027), (0.050, -0.075, 0.075)),
        ("usb_c_port_braided_cable", (-0.078, 0.051, 0.019), (-0.040, 0.080, 0.046)),
        ("esc_sculpted_rows", (-0.136, 0.024, 0.028), (-0.052, -0.085, 0.078)),
        ("bar_foot_ground_contact", (0.146, 0.034, 0.010), (0.085, 0.060, 0.016)),
    ],
    "cross_sections": [
        ("usb_port_and_switch_rows", "X", -0.088),
        ("knob_pocket_and_foot", "X", 0.145),
    ],
}

# --- Board layout, millimetres -------------------------------------------------
U = 19.05
KEY_GAP = 1.0
CASE_W, CASE_D, CASE_T = 320.0, 107.5, 16.5
CHAMFER = 2.0
SPLIT_W = 4.2
CORNER_SEGS = 8
FIELD_W, FIELD_D = 16.0 * U, 5.0 * U
FIELD_X0 = -FIELD_W / 2.0
FIELD_V0 = (CASE_D - FIELD_D) / 2.0
WELL_MARGIN = 0.5
WELL_FLOOR = 9.5
KEY_BASE = 13.1

KNOB_X, KNOB_V = 145.0, 94.0
KNOB_TEETH = 30
KNOB_TOP = 24.6
POCKET_R = 9.0
POCKET_FLOOR = CASE_T - 2.2

PORT_X, PORT_W = -88.0, 9.4
PORT_DEPTH = 3.2
CABLE_V = CASE_D + 6.2
CABLE_R = 2.35
DESK_REAR_Y = 59.0

TILT = math.radians(6.0)
BOARD_Y0 = -59.0 + (CASE_T - CHAMFER) * math.sin(TILT)
BOARD_Z0 = 1.0
MM = Matrix.Scale(0.001, 4)
BOARD = (
    MM
    @ Matrix.Translation((0.0, BOARD_Y0, BOARD_Z0))
    @ Matrix.Rotation(TILT, 4, "X")
)

# Rear row to front row: (cap height, top pitch in degrees toward the typist).
ROW_SCULPT = ((9.9, 5.0), (8.6, 2.5), (7.8, 0.0), (7.9, -3.0), (8.2, -5.0))
CAP_EDGE = 0.95
CAP_CORNER = 1.8  # a smaller cut collapses before the edge bevel in LOD1 and ragged corners follow
CAP_SMOOTH_DEG = 60.0
CAP_TOP_SHIFT = 0.3

# Texels per millimetre before the final fit into the atlas: legends get the pixels,
# the case underside and faces sealed inside the assembly get almost none.
TEXELS_LEGEND = 10.5
TEXELS_DETAIL = 6.0
TEXELS_BODY = 4.0
TEXELS_PLAIN = 2.5
TEXELS_UNDERSIDE = 1.0
TEXELS_UNSEEN = 0.5
ISLAND_MARGIN_PX = 2.0

ROWS = (
    (("ESC", 1), *((c, 1) for c in "1234567890-="), ("BACK", 2)),
    (("TAB", 1.5), *((c, 1) for c in "QWERTYUIOP[]"), ("\\", 1.5), ("DEL", 1)),
    (("CAPS", 1.75), *((c, 1) for c in "ASDFGHJKL;'"), ("ENTER", 2.25), ("PGUP", 1)),
    (("SHIFT", 2.25), *((c, 1) for c in "ZXCVBNM,./"), ("SHIFT", 1.75), ("UP", 1), ("PGDN", 1)),
    (
        ("CTRL", 1.25), ("SUPER", 1.25), ("ALT", 1.25), ("SPACE", 6.25),
        ("ALT", 1), ("FN", 1), ("CTRL", 1), ("LEFT", 1), ("DOWN", 1), ("RIGHT", 1),
    ),
)
ACCENT_KEYS = frozenset({"ESC", "ENTER"})
HOMING_KEYS = frozenset({"F", "J"})

# --- Original single-stroke legend font on a 4 x 6 grid --------------------------
# "x,y x,y|..." are polylines; a leading "~" marks a smooth curve's control points.
GLYPHS = {
    "A": "0,0 2,6 4,0|0.75,2 3.25,2",
    "B": "2.4,6 0,6 0,0 2.5,0|0,3.15 2.5,3.15|~2.4,6 3.8,6 3.8,3.15 2.4,3.15|~2.5,3.15 4.1,3.15 4.1,0 2.5,0",
    "C": "~4,4.5 4,6 2.1,6 0,6 0,3 0,0 2.1,0 4,0 4,1.5",
    "D": "1.8,6 0,6 0,0 1.8,0|~1.8,6 4.1,6 4.1,3 4.1,0 1.8,0",
    "E": "3.9,6 0,6 0,0 3.9,0|0,3.1 3.3,3.1",
    "F": "3.9,6 0,6 0,0|0,3.1 3.3,3.1",
    "G": "~4,4.5 4,6 2.1,6 0,6 0,3 0,0 2.1,0 4,0 4,1.6|4,1.6 4,2.8 2.4,2.8",
    "H": "0,0 0,6|4,0 4,6|0,3 4,3",
    "I": "2,0 2,6|0.9,0 3.1,0|0.9,6 3.1,6",
    "J": "3.4,6 3.4,1.8|~3.4,1.8 3.4,0 1.7,0 0,0 0,1.7",
    "K": "0,0 0,6|4,6 0,2.4|1.5,3.7 4,0",
    "L": "0,6 0,0 3.8,0",
    "M": "0,0 0,6 2,2.6 4,6 4,0",
    "N": "0,0 0,6 4,0 4,6",
    "O": "~2,6 4,6 4,3 4,0 2,0 0,0 0,3 0,6 2,6",
    "P": "2.2,6 0,6 0,0|0,2.7 2.2,2.7|~2.2,6 4.1,6 4.1,2.7 2.2,2.7",
    "Q": "~2,6 4,6 4,3 4,0 2,0 0,0 0,3 0,6 2,6|2.5,1.6 4.2,-0.2",
    "R": "2.2,6 0,6 0,0|0,2.7 2.2,2.7|~2.2,6 4.1,6 4.1,2.7 2.2,2.7|2.1,2.7 4.1,0",
    "S": "~3.9,4.7 3.9,6 2,6 0.1,6 0.1,4.5 0.1,3.3 2,3 4,2.7 4,1.5 4,0 2,0 0,0 0,1.4",
    "T": "0,6 4,6|2,6 2,0",
    "U": "0,6 0,2|~0,2 0,0 2,0 4,0 4,2|4,2 4,6",
    "V": "0,6 2,0 4,6",
    "W": "-0.3,6 0.9,0 2,4 3.1,0 4.3,6",
    "X": "0,0 4,6|0,6 4,0",
    "Y": "0,6 2,3 4,6|2,3 2,0",
    "Z": "0,6 4,6 0,0 4,0",
    "1": "0.8,4.8 2.2,6 2.2,0|0.8,0 3.6,0",
    "2": "~0.1,4.4 0.1,6 2,6 3.9,6 3.9,4.4 3.9,3.3 2.6,2.2|2.6,2.2 0,0 4,0",
    "3": "~0.2,4.8 0.2,6 2,6 3.8,6 3.8,4.6 3.8,3.2 1.7,3.2|~1.7,3.2 4,3.2 4,1.6 4,0 2,0 0,0 0,1.4",
    "4": "3,0 3,6 0,1.9 4.2,1.9",
    "5": "3.7,6 0.5,6 0.3,3.2|~0.3,3.2 1,3.8 2.1,3.8 4,3.8 4,1.9 4,0 2,0 0.2,0 0,1.2",
    "6": "~3.7,5 3.5,6 2.2,6 0,6 0,2.4|~0,2.4 0,0 2,0 4,0 4,1.9 4,3.7 2,3.7 0.3,3.7 0,2.2",
    "7": "0,6 4,6 1.4,0",
    "8": "~2,6 3.7,6 3.7,4.6 3.7,3.2 2,3.2 0.3,3.2 0.3,4.6 0.3,6 2,6|~2,3.2 4,3.2 4,1.6 4,0 2,0 0,0 0,1.6 0,3.2 2,3.2",
    "9": "~0.3,1 0.5,0 1.8,0 4,0 4,3.6|~4,3.6 4,6 2,6 0,6 0,4.1 0,2.3 2,2.3 3.7,2.3 4,3.8",
    "0": "~2,6 4,6 4,3 4,0 2,0 0,0 0,3 0,6 2,6|1.5,1.9 2.5,4.1",
    "-": "0.5,3 3.5,3",
    "=": "0.4,4.1 3.6,4.1|0.4,1.9 3.6,1.9",
    "[": "2.9,6.2 1.1,6.2 1.1,-0.2 2.9,-0.2",
    "]": "1.1,6.2 2.9,6.2 2.9,-0.2 1.1,-0.2",
    "\\": "0.5,6.1 3.5,-0.1",
    ";": "2.1,4.2 2.1,4.2|2.2,1.3 1.5,-0.5",
    "'": "2,6 2,4.1",
    ",": "2.3,1.2 1.5,-0.7",
    ".": "2,0.5 2,0.5",
    "/": "0.5,-0.1 3.5,6.1",
}
ICONS = {
    "BACK": "0,3 7.5,3|2.1,5.1 0,3 2.1,0.9",
    "TAB": "0,3 5,3|3.1,4.9 5,3 3.1,1.1|6.9,5.2 6.9,0.8",
    "CAPS": "2.6,6.4 0,3.7 1.5,3.7 1.5,2 3.7,2 3.7,3.7 5.2,3.7 2.6,6.4|1.4,0 3.8,0",
    "ENTER": "5.6,5.2 5.6,2 0,2|2.1,4.1 0,2 2.1,-0.1",
    "SHIFT": "2.7,6 0,3 1.5,3 1.5,0 3.9,0 3.9,3 5.4,3 2.7,6",
    "PGUP": "0,3 2.4,5.4 4.8,3|0,0 2.4,2.4 4.8,0",
    "PGDN": "0,5.4 2.4,3 4.8,5.4|0,2.4 2.4,0 4.8,2.4",
    "UP": "2.2,0 2.2,6|0,3.8 2.2,6 4.4,3.8",
    "DOWN": "2.2,0 2.2,6|0,2.2 2.2,0 4.4,2.2",
    "LEFT": "0,2.2 6,2.2|2.2,4.4 0,2.2 2.2,0",
    "RIGHT": "0,2.2 6,2.2|3.8,4.4 6,2.2 3.8,0",
    "SUPER": "2.6,5.2 0,2.6 2.6,0 5.2,2.6 2.6,5.2",
}
WORDS = frozenset({"ESC", "DEL", "FN", "ALT", "CTRL"})
LEGEND_MIN_TEXELS_PER_MM = 8.0  # below this the word legends smear at macro range
LEGEND_PX_PER_MM = 12.0


class Key(NamedTuple):
    label: str
    units: float
    row: int
    x: float
    v: float


def _layout():
    keys = []
    for row, entries in enumerate(ROWS):
        v = FIELD_V0 + FIELD_D - (row + 0.5) * U
        cursor = 0.0
        for label, units in entries:
            keys.append(Key(label, units, row, FIELD_X0 + (cursor + units / 2.0) * U, v))
            cursor += units
    return keys


# --- 2D outlines and bmesh helpers ---------------------------------------------
def _rounded_rect(x0, x1, y0, y1, radius, segs):
    """Counter-clockwise outline starting at the lower-right corner arc."""
    corners = (
        (x1 - radius, y0 + radius, -90.0),
        (x1 - radius, y1 - radius, 0.0),
        (x0 + radius, y1 - radius, 90.0),
        (x0 + radius, y0 + radius, 180.0),
    )
    return [
        (
            cx + radius * math.cos(math.radians(start + 90.0 * i / segs)),
            cy + radius * math.sin(math.radians(start + 90.0 * i / segs)),
        )
        for cx, cy, start in corners
        for i in range(segs + 1)
    ]


def _fillet_square_corners(points, radius, segs):
    """Round every 90-degree corner (convex or concave) of a closed outline."""
    out = []
    count = len(points)
    for i, point in enumerate(points):
        corner = Vector(point)
        to_prev = (Vector(points[i - 1]) - corner).normalized()
        to_next = (Vector(points[(i + 1) % count]) - corner).normalized()
        center = corner + (to_prev + to_next) * radius
        for k in range(segs + 1):
            t = math.pi / 2.0 * k / segs
            p = center - (to_next * math.cos(t) + to_prev * math.sin(t)) * radius
            out.append((p.x, p.y))
    return out


def _circle(cx, cy, radius, segs):
    return [
        (cx + radius * math.cos(math.tau * i / segs), cy + radius * math.sin(math.tau * i / segs))
        for i in range(segs)
    ]


def _uv_layer(bm):
    layers = bm.loops.layers.uv
    return layers.get("UVMap") or layers.new("UVMap")


def _bridge(bm, lower, upper, skip=(), density=None):
    """Quad band between two loops; given a density it unrolls into one UV strip."""
    uv = _uv_layer(bm)
    count, run = len(lower), 10.0
    for i in range(count):
        if i in skip:
            continue
        j = (i + 1) % count
        face = bm.faces.new((lower[i], lower[j], upper[j], upper[i]))
        if density is None:
            continue
        step = (lower[j].co - lower[i].co).length
        rise = (upper[i].co - lower[i].co).length
        corners = ((run, 10.0), (run + step, 10.0), (run + step, 10.0 + rise), (run, 10.0 + rise))
        for loop, (u, v) in zip(face.loops, corners):
            loop[uv].uv = (u * density, v * density)
        run += step


def _planar_unwrap(bm, density, axis=None):
    """Map every face without a strip UV along its dominant axis, in millimetres * density."""
    uv = _uv_layer(bm)
    for face in bm.faces:
        if any(loop[uv].uv.length_squared > 0.0 for loop in face.loops):
            continue
        normal = face.normal
        main = axis
        if main is None:
            main = max(range(3), key=lambda i: (round(abs(normal[i]), 3), i))
        positive = normal[main] > 0.0
        a, b = ((1, 2), (0, 2), (0, 1))[main]
        scale = density(face) if callable(density) else density
        mirror = scale if positive != (main == 1) else -scale
        shift = 1000.0 * (1 + 2 * main + positive)
        for loop in face.loops:
            co = loop.vert.co
            loop[uv].uv = (co[a] * mirror + shift, co[b] * scale + shift)


def _pack_authored_uvs(objects):
    """Fit all islands into one atlas, then hide the faces.

    Edit-mode operators skip hidden geometry, so the generic unwrap that runs on
    every prop keeps this layout. Its island margin grows with the island count and
    would leave the ~500 keycap islands too few pixels for readable legends.
    """
    tex_res = PROP_META["tex_res"]
    for obj in objects:
        loops = obj.data.uv_layers["UVMap"].data
        texels = np.empty(len(loops) * 2, dtype=np.float32)
        loops.foreach_get("uv", texels)
        loops.foreach_set("uv", texels / tex_res)
    settings = bpy.context.scene.tool_settings
    previous_sync = settings.use_uv_select_sync
    settings.use_uv_select_sync = True
    bpy.ops.object.select_all(action="DESELECT")
    for obj in objects:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = objects[0]
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    # The densities are absolute, so ADD hits the margin in one pass; FRACTION repeats the pack.
    bpy.ops.uv.pack_islands(
        rotate=True, rotate_method="CARDINAL", scale=True,
        margin_method="ADD", margin=ISLAND_MARGIN_PX / tex_res, shape_method="CONCAVE",
    )
    bpy.ops.object.mode_set(mode="OBJECT")
    settings.use_uv_select_sync = previous_sync
    for obj in objects:
        for elements in (obj.data.vertices, obj.data.edges, obj.data.polygons):
            elements.foreach_set("hide", [True] * len(elements))


def _legend_texels_per_mm(caps):
    """Baked density of the cap tops; every island shares one pack scale, so one face is enough."""
    mesh = caps.data
    face = next(poly for poly in mesh.polygons if poly.normal.z > 0.98)
    corners = [mesh.uv_layers["UVMap"].data[i].uv for i in face.loop_indices]
    uv_area = abs(sum(a.cross(b) for a, b in zip(corners, corners[1:] + corners[:1]))) / 2.0
    return math.sqrt(uv_area / face.area) * PROP_META["tex_res"] / 1000.0


def _fill(bm, loops, normal):
    """Triangulate a planar region bounded by the first loop, minus the others."""
    edges = []
    for loop in loops:
        for i, vert in enumerate(loop):
            pair = (vert, loop[(i + 1) % len(loop)])
            edges.append(bm.edges.get(pair) or bm.edges.new(pair))
    bmesh.ops.triangle_fill(
        bm, use_beauty=True, use_dissolve=False, edges=edges, normal=Vector(normal)
    )


def _box(bm, center, size, spin=0.0):
    matrix = (
        Matrix.Translation(center)
        @ Matrix.Rotation(spin, 4, "Z")
        @ Matrix.Diagonal((*size, 1.0))
    )
    return bmesh.ops.create_cube(bm, size=1.0, matrix=matrix)["verts"]


def _lathe_x(bm, axis, profile, segs, density, fluted=frozenset(), flute_ratio=0.88):
    """Closed solid of revolution around an x-parallel axis; profile = (x, radius)."""
    uv = _uv_layer(bm)
    rings, travel = [], [10.0]
    for index, (x, radius) in enumerate(profile):
        ring = []
        for k in range(segs):
            scale = flute_ratio if index in fluted and k % 2 == 0 else 1.0
            angle = math.tau * k / segs
            ring.append(bm.verts.new((
                x,
                axis[0] + radius * scale * math.cos(angle),
                axis[1] + radius * scale * math.sin(angle),
            )))
        rings.append(ring)
        if index:
            travel.append(travel[-1] + math.dist(profile[index - 1], profile[index]))
    arc = math.tau * max(radius for _, radius in profile) / segs
    for i in range(len(rings) - 1):
        for k in range(segs):
            corners = ((i, k), (i, k + 1), (i + 1, k + 1), (i + 1, k))
            face = bm.faces.new([rings[r][c % segs] for r, c in corners])
            for loop, (r, c) in zip(face.loops, corners):
                loop[uv].uv = ((10.0 + c * arc) * density, travel[r] * density)
    bm.faces.new(rings[0])
    bm.faces.new(rings[-1])


def _finish(name, bm, mat, matrix, density, smooth_deg=35.0, uv_axis=None):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    _planar_unwrap(bm, density, uv_axis)
    bm.transform(matrix)
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth_deg)


# --- Case ----------------------------------------------------------------------
def _well_outline(grow):
    """L-shaped key well: the top-right unit stays solid as the knob deck."""
    side = FIELD_W / 2.0 + WELL_MARGIN + grow
    front = FIELD_V0 - WELL_MARGIN - grow
    rear = FIELD_V0 + FIELD_D + WELL_MARGIN + grow
    notch_x = FIELD_W / 2.0 - U + WELL_MARGIN + grow
    notch_v = FIELD_V0 + FIELD_D - U + WELL_MARGIN + grow
    corners = (
        (-side, front), (side, front), (side, notch_v),
        (notch_x, notch_v), (notch_x, rear), (-side, rear),
    )
    return _fillet_square_corners(corners, 1.5, 2)


def _case_texels(face):
    center, normal = face.calc_center_median(), face.normal
    in_port = CASE_D - PORT_DEPTH - 0.01 < center.y < CASE_D - 0.01
    if in_port and abs(center.x - PORT_X) < 9.0:
        return TEXELS_BODY
    if normal.z > 0.6:
        if center.z < WELL_FLOOR + 0.1:
            return TEXELS_UNSEEN
        return TEXELS_BODY
    if normal.z < -0.6:
        return TEXELS_UNDERSIDE
    outward = normal.x * center.x + normal.y * (center.y - CASE_D / 2.0)
    return TEXELS_BODY if outward > 0.0 else TEXELS_PLAIN


def _build_case(mat):
    bm = bmesh.new()
    half = CASE_W / 2.0

    def ring(inset, w, radius):
        outline = _rounded_rect(
            -half + inset, half - inset, inset, CASE_D - inset, radius, CORNER_SEGS
        )
        return [bm.verts.new((x, v, w)) for x, v in outline]

    def flat_loop(outline, w):
        return [bm.verts.new((x, v, w)) for x, v in outline]

    def port_loop(half_x, half_w, radius, v):
        outline = _rounded_rect(
            PORT_X - half_x, PORT_X + half_x, PORT_W - half_w, PORT_W + half_w, radius, 3
        )
        return [bm.verts.new((x, v, w)) for x, w in outline]

    # Bottom case tapers inward; the top case overhangs it by a 0.9 mm seam step.
    base = ring(5.5, 0.0, 3.5)
    seam_in = ring(0.9, SPLIT_W, 6.1)
    seam_out = ring(0.0, SPLIT_W, 7.0)
    shoulder = ring(0.0, CASE_T - CHAMFER, 7.0)
    bezel = ring(CHAMFER, CASE_T, 5.0)
    rear_quad = 2 * (CORNER_SEGS + 1) - 1
    bm.faces.new(base)
    _bridge(bm, base, seam_in)
    _bridge(bm, seam_in, seam_out)
    _bridge(bm, seam_out, shoulder, skip={rear_quad})
    _bridge(bm, shoulder, bezel)

    # Key well with a broken (micro-chamfered) edge, and the tapered knob pocket.
    well_top = flat_loop(_well_outline(0.5), CASE_T)
    well_lip = flat_loop(_well_outline(0.0), CASE_T - 0.5)
    well_low = flat_loop(_well_outline(0.0), WELL_FLOOR)
    pocket_top = flat_loop(_circle(KNOB_X, KNOB_V, POCKET_R + 0.5, KNOB_TEETH), CASE_T)
    pocket_low = flat_loop(_circle(KNOB_X, KNOB_V, POCKET_R - 0.3, KNOB_TEETH), POCKET_FLOOR)
    _bridge(bm, well_top, well_lip)
    _bridge(bm, well_lip, well_low)
    _bridge(bm, pocket_top, pocket_low, density=TEXELS_BODY)
    _fill(bm, (bezel, well_top, pocket_top), (0.0, 0.0, 1.0))
    _fill(bm, (well_low,), (0.0, 0.0, 1.0))
    bm.faces.new(pocket_low)

    # Recessed USB-C opening carved into the rear wall.
    port_rim = port_loop(8.2, 4.1, 3.9, CASE_D)
    port_lip = port_loop(7.6, 3.5, 3.3, CASE_D - 0.6)
    port_low = port_loop(7.6, 3.5, 3.3, CASE_D - PORT_DEPTH)
    rear_face = (
        seam_out[rear_quad], seam_out[rear_quad + 1],
        shoulder[rear_quad + 1], shoulder[rear_quad],
    )
    _fill(bm, (rear_face, port_rim), (0.0, 1.0, 0.0))
    _bridge(bm, port_rim, port_lip)
    _bridge(bm, port_lip, port_low)
    bm.faces.new(port_low)
    return _finish("kb_case", bm, mat, BOARD, _case_texels)


# --- Keycaps and switches --------------------------------------------------------
def _octagon(half_x, half_v, cut):
    return (
        (half_x - cut, -half_v), (half_x, -half_v + cut),
        (half_x, half_v - cut), (half_x - cut, half_v),
        (-half_x + cut, half_v), (-half_x, half_v - cut),
        (-half_x, -half_v + cut), (-half_x + cut, -half_v),
    )


def _add_keycap(bm, key):
    """Closed keycap: square skirt, rounded shoulder ring and a scooped top."""
    height, pitch = ROW_SCULPT[key.row]
    slope = math.tan(math.radians(pitch))
    base_x = (key.units * U - KEY_GAP) / 2.0
    base_v = (U - KEY_GAP) / 2.0
    top_x, top_v = base_x - 2.65, 6.4

    def plane(v):
        return KEY_BASE + height + slope * (v - CAP_TOP_SHIFT)

    def shoulder_drop(run, pitch_toward_side):
        # Bisecting the side/top angle keeps both shoulder edges equally soft.
        lean = math.degrees(math.atan2(run, height - 0.8))
        return CAP_EDGE * math.tan(math.radians((90.0 - lean - pitch_toward_side) / 2.0))

    front_edge = top_v + CAP_EDGE - CAP_TOP_SHIFT
    rear_edge = top_v + CAP_EDGE + CAP_TOP_SHIFT
    front = shoulder_drop(base_v - front_edge, pitch)
    rear = shoulder_drop(base_v - rear_edge, -pitch)
    side = shoulder_drop(base_x - top_x - CAP_EDGE, 0.0)
    drops = (front, side, side, rear, rear, side, side, front)

    def vert(x, v, w):
        return bm.verts.new((key.x + x, key.v + v, w))

    skirt = [
        vert(sx * base_x, sv * base_v, KEY_BASE)
        for sx, sv in ((1, -1), (1, 1), (-1, 1), (-1, -1))
    ]
    outline = _octagon(top_x + CAP_EDGE, top_v + CAP_EDGE, CAP_CORNER + 0.6)
    shoulder = [
        vert(x, v + CAP_TOP_SHIFT, plane(v + CAP_TOP_SHIFT) - drop)
        for (x, v), drop in zip(outline, drops)
    ]
    rim = [
        vert(x, v + CAP_TOP_SHIFT, plane(v + CAP_TOP_SHIFT))
        for x, v in _octagon(top_x, top_v, CAP_CORNER)
    ]

    bm.faces.new(skirt)
    for i in range(4):
        near, far = 2 * i, 2 * i + 1
        bm.faces.new((skirt[i], shoulder[far], shoulder[near]))
        bm.faces.new((skirt[i], skirt[(i + 1) % 4], shoulder[(far + 1) % 8], shoulder[far]))
    _bridge(bm, shoulder, rim)

    # Finger scoop; the space bar is crowned the other way, like the real part.
    scoop = -0.55 if key.label == "SPACE" else 0.75
    floor = plane(CAP_TOP_SHIFT) - scoop
    reach = max(top_x - 6.4, 0.0)
    if reach < 1.0:
        center = vert(0.0, CAP_TOP_SHIFT, floor)
        for i in range(8):
            bm.faces.new((rim[i], rim[(i + 1) % 8], center))
        return
    right = vert(reach, CAP_TOP_SHIFT, floor)
    left = vert(-reach, CAP_TOP_SHIFT, floor)
    for i in range(3):
        bm.faces.new((rim[i], rim[i + 1], right))
        bm.faces.new((rim[i + 4], rim[i + 5], left))
    bm.faces.new((rim[3], rim[4], left, right))
    bm.faces.new((rim[7], rim[0], right, left))


def _crisp_cap_corners(mesh):
    """Crease the skirt corners: shoulder and corner angles overlap near 45 degrees,
    so a smoothing angle alone would either facet the shoulder or puff up the sides."""
    to_board = BOARD.inverted()
    heights = [(to_board @ vert.co).z for vert in mesh.vertices]
    for edge in mesh.edges:
        low, high = sorted(heights[i] for i in edge.vertices)
        if low < KEY_BASE + 0.01 and high > KEY_BASE + 1.0:
            edge.use_edge_sharp = True


def _build_keycaps(name, keys, mat, top_texels=TEXELS_LEGEND):
    def texels(face):
        if face.normal.z > 0.6:
            return top_texels
        return TEXELS_PLAIN if face.normal.z > -0.5 else TEXELS_UNSEEN

    bm = bmesh.new()
    for key in keys:
        _add_keycap(bm, key)
        if key.label in HOMING_KEYS:
            top = KEY_BASE + ROW_SCULPT[key.row][0]
            _box(bm, (key.x, key.v - 4.3, top - 0.2), (3.8, 0.75, 0.75))
    # Planar legend coordinates survive joins and re-unwrapping of the atlas UVs.
    layer = bm.verts.layers.float_vector.new("legend_uv")
    for vert in bm.verts:
        vert[layer] = Vector((
            (vert.co.x - FIELD_X0) / FIELD_W, (vert.co.y - FIELD_V0) / FIELD_D, 0.0
        ))
    obj = _finish(name, bm, mat, BOARD, texels, CAP_SMOOTH_DEG)
    _crisp_cap_corners(obj.data)
    return obj


def _build_switch_rows(keys, mat):
    """Switch housings carry each keycap row down onto the plate."""
    bm = bmesh.new()
    low, high = WELL_FLOOR - 0.3, KEY_BASE + 0.3
    for row in range(len(ROWS)):
        members = [key for key in keys if key.row == row]
        x0 = members[0].x - 4.5
        x1 = members[-1].x + 4.5
        _box(
            bm,
            ((x0 + x1) / 2.0, members[0].v, (low + high) / 2.0),
            (x1 - x0, 9.0, high - low),
        )
    return _finish("kb_switch_rows", bm, mat, BOARD, TEXELS_UNSEEN)


# --- Legends -------------------------------------------------------------------
def _smooth_curve(points, steps=6):
    """Quadratic B-spline through the control-leg midpoints, clamped at both ends."""
    curve = [points[0]]
    for (px, py), (cx, cy), (nx, ny) in zip(points, points[1:], points[2:]):
        for i in range(steps + 1):
            t = i / steps
            a, b, c = (1.0 - t) ** 2 / 2.0, t * t / 2.0, 0.5 + t * (1.0 - t)
            curve.append((a * px + c * cx + b * nx, a * py + c * cy + b * ny))
    curve.append(points[-1])
    return curve


def _parse_strokes(text):
    strokes = []
    for stroke in text.split("|"):
        points = [
            tuple(float(n) for n in pair.split(",")) for pair in stroke.lstrip("~").split(" ")
        ]
        strokes.append(_smooth_curve(points) if stroke.startswith("~") else points)
    return strokes


def _legend_strokes(key):
    """Return (polylines in field millimetres, stroke half-width) for one key."""
    if key.label == "SPACE":
        return [], 0.0
    cx, cy = key.x - FIELD_X0, key.v - FIELD_V0 + CAP_TOP_SHIFT
    if key.label in ICONS:
        strokes, scale, half = _parse_strokes(ICONS[key.label]), 1.0, 0.54
        xs = [x for stroke in strokes for x, _ in stroke]
        ys = [y for stroke in strokes for _, y in stroke]
        mid_x, mid_y = (min(xs) + max(xs)) / 2.0, (min(ys) + max(ys)) / 2.0
    elif key.label in WORDS:
        advance = 6.2
        strokes = [
            [(x + i * advance, y) for x, y in stroke]
            for i, char in enumerate(key.label)
            for stroke in _parse_strokes(GLYPHS[char])
        ]
        scale, half = (0.46, 0.33) if len(key.label) > 3 else (0.56, 0.39)
        mid_x, mid_y = ((len(key.label) - 1) * advance + 4.0) / 2.0, 3.0
    else:
        strokes, scale, half = _parse_strokes(GLYPHS[key.label]), 1.08, 0.58
        mid_x, mid_y = 2.0, 3.0
    placed = [
        [(cx + (x - mid_x) * scale, cy + (y - mid_y) * scale) for x, y in stroke]
        for stroke in strokes
    ]
    return placed, half


def _legend_mask(keys):
    """Rasterize every legend into one anti-aliased coverage mask."""
    px = LEGEND_PX_PER_MM
    width, height = round(FIELD_W * px), round(FIELD_D * px)
    mask = np.zeros((height, width), dtype=np.float32)
    for key in keys:
        strokes, half = _legend_strokes(key)
        pad = half + 1.0 / px
        for stroke in strokes:
            for (ax, ay), (bx, by) in zip(stroke, stroke[1:]):
                x0 = max(int((min(ax, bx) - pad) * px), 0)
                x1 = min(int((max(ax, bx) + pad) * px) + 1, width)
                y0 = max(int((min(ay, by) - pad) * px), 0)
                y1 = min(int((max(ay, by) + pad) * px) + 1, height)
                gx = (np.arange(x0, x1) + 0.5) / px
                gy = ((np.arange(y0, y1) + 0.5) / px)[:, None]
                dx, dy = bx - ax, by - ay
                t = np.clip(
                    ((gx - ax) * dx + (gy - ay) * dy) / max(dx * dx + dy * dy, 1e-9), 0.0, 1.0
                )
                dist = np.hypot(gx - (ax + t * dx), gy - (ay + t * dy))
                cover = np.clip((half - dist) * px + 0.5, 0.0, 1.0)
                mask[y0:y1, x0:x1] = np.maximum(mask[y0:y1, x0:x1], cover)
    return _gray_image("kb_legend_mask", mask)


def _gray_image(name, values):
    height, width = values.shape
    pixels = np.ones((height, width, 4), dtype=np.float32)
    pixels[..., :3] = values[..., None]
    image = bpy.data.images.new(name, width, height, alpha=False)
    image.colorspace_settings.name = "Non-Color"
    image.pixels.foreach_set(pixels.ravel())
    image.pack()
    return image


def _braid_tile(size=64):
    """Tileable over-under weave (2 x 2 strands); value = strand height."""
    axis = (np.arange(size) + 0.5) / size * 2.0
    p, q = np.meshgrid(axis, axis)
    over = (np.floor(p) + np.floor(q)) % 2 == 0
    across = np.where(over, q % 1.0, p % 1.0)
    along = np.where(over, p % 1.0, q % 1.0)
    height = np.sin(np.pi * across) ** 0.6 * (0.7 + 0.3 * np.sin(np.pi * along))
    return _gray_image("kb_braid_tile", height.astype(np.float32))


def _principled(mat):
    return next(node for node in mat.node_tree.nodes if node.type == "BSDF_PRINCIPLED")


def _attribute_image(tree, attribute, image, extension):
    coords = tree.nodes.new("ShaderNodeAttribute")
    coords.attribute_name = attribute
    texture = tree.nodes.new("ShaderNodeTexImage")
    texture.image = image
    texture.extension = extension
    tree.links.new(coords.outputs["Vector"], texture.inputs["Vector"])
    return texture.outputs["Color"]


def _mix_base_color(mat, low, high, factor):
    """Blend the material's own base color toward `low`/`high` tints by an image factor."""
    tree = mat.node_tree
    base = _principled(mat).inputs["Base Color"]
    mix = tree.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    slots = {6: low, 7: high}
    for index, tint in slots.items():
        if tint is not None:
            mix.inputs[index].default_value = (*tint, 1.0)
        elif base.is_linked:
            tree.links.new(base.links[0].from_socket, mix.inputs[index])
        else:
            mix.inputs[index].default_value = base.default_value
    tree.links.new(factor, mix.inputs[0])
    tree.links.new(mix.outputs[2], base)


def _print_legends(mat, image, ink):
    factor = _attribute_image(mat.node_tree, "legend_uv", image, "CLIP")
    _mix_base_color(mat, None, ink, factor)


def _weave_strands(mat, shadow):
    tree = mat.node_tree
    height = _attribute_image(tree, "braid_uv", _braid_tile(), "REPEAT")
    _mix_base_color(mat, shadow, None, height)
    normal = _principled(mat).inputs["Normal"]
    bump = tree.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.7
    bump.inputs["Distance"].default_value = 0.0004
    if normal.is_linked:
        tree.links.new(normal.links[0].from_socket, bump.inputs["Normal"])
    tree.links.new(height, bump.inputs["Height"])
    tree.links.new(bump.outputs["Normal"], normal)


# --- Volume knob -----------------------------------------------------------------
def _build_knob(mat_brass, mat_mark):
    """Knurled grip under a turned, dished cap that overhangs the flutes by 0.2 mm.

    generate_lod1 collapses parts of 320 triangles and up, and a collapsed flute or dish
    step shows as dark facets on polished brass; two lighter shells pass through intact.
    """
    grip = bmesh.new()
    count = KNOB_TEETH * 2

    def knurl_ring(w):
        return [
            grip.verts.new((
                KNOB_X + r * math.cos(math.tau * k / count),
                KNOB_V + r * math.sin(math.tau * k / count),
                w,
            ))
            for k in range(count)
            for r in ((8.0,) if k % 2 == 0 else (7.45,))
        ]

    low, high = knurl_ring(POCKET_FLOOR - 0.3), knurl_ring(KNOB_TOP - 0.9)
    grip.faces.new(low)
    _bridge(grip, low, high, density=TEXELS_DETAIL)
    grip.faces.new(high)

    cap = bmesh.new()
    rings = [
        [
            cap.verts.new((x, v, KNOB_TOP - drop))
            for x, v in _circle(KNOB_X, KNOB_V, radius, KNOB_TEETH)
        ]
        for radius, drop in ((8.2, 1.0), (7.0, 0.0), (5.5, 0.0), (5.0, 0.5))
    ]
    cap.faces.new(rings[0])
    for outer, inner in zip(rings, rings[1:]):
        _bridge(cap, outer, inner)
    cap.faces.new(rings[-1])

    def texels(face):
        return TEXELS_DETAIL if face.normal.z > 0.0 else TEXELS_UNSEEN

    mark = bmesh.new()
    spin = math.radians(35.0)
    offset = Matrix.Rotation(spin, 2) @ Vector((0.0, 6.25))
    _box(
        mark,
        (KNOB_X + offset.x, KNOB_V + offset.y, KNOB_TOP - 0.15),
        (0.9, 1.4, 0.5),
        spin,
    )
    return [
        _finish("kb_knob_grip", grip, mat_brass, BOARD, TEXELS_UNSEEN),
        _finish("kb_knob_cap", cap, mat_brass, BOARD, texels, uv_axis=2),
        _finish("kb_knob_mark", mark, mat_mark, BOARD, TEXELS_DETAIL),
    ]


# --- USB-C cable -----------------------------------------------------------------
def _add_port_prism(bm, half_x, half_w, radius, v0, v1, segs):
    outline = _rounded_rect(
        PORT_X - half_x, PORT_X + half_x, PORT_W - half_w, PORT_W + half_w, radius, segs
    )
    near = [bm.verts.new((x, v0, w)) for x, w in outline]
    far = [bm.verts.new((x, v1, w)) for x, w in outline]
    _bridge(bm, near, far)
    bm.faces.new(near)
    bm.faces.new(far)


def _build_plug(mat_body, mat_shell, mat_sleeve):
    shell = bmesh.new()
    _add_port_prism(shell, 4.15, 1.25, 1.2, CASE_D - PORT_DEPTH - 1.7, CASE_D - 2.2, 1)

    body = bmesh.new()
    _add_port_prism(body, 5.5, 2.25, 2.1, CASE_D - 2.6, CASE_D + 3.4, 2)
    block = _box(body, (PORT_X + 2.3, CABLE_V, PORT_W), (16.6, 7.4, 6.8))
    edges = list(dict.fromkeys(edge for vert in block for edge in vert.link_edges))
    bmesh.ops.bevel(body, geom=edges, offset=1.5, segments=2, profile=0.5, affect="EDGES")

    sleeve = bmesh.new()
    _lathe_x(
        sleeve,
        (CABLE_V, PORT_W),
        ((PORT_X + 9.6, 3.05), (PORT_X + 18.2, 2.85), (PORT_X + 18.9, 2.2)),
        12,
        TEXELS_DETAIL,
    )
    return [
        _finish("kb_usb_shell", shell, mat_shell, BOARD, TEXELS_PLAIN),
        _finish("kb_usb_plug", body, mat_body, BOARD, TEXELS_DETAIL, 40.0),
        _finish("kb_usb_sleeve", sleeve, mat_sleeve, BOARD, TEXELS_PLAIN, 50.0),
    ]


def _cable_path(start, end):
    """Level exit, one relaxed S-shaped droop, level entry: bends stay under 12 deg."""
    steps = 10
    curve = []
    for i in range(steps + 1):
        t = i / steps
        ease = t * t * (3.0 - 2.0 * t)
        curve.append(Vector((
            start.x + (end.x - start.x) * t,
            start.y + (end.y - start.y) * ease,
            start.z + (end.z - start.z) * ease,
        )))
    lead = Vector((5.0, 0.0, 0.0))
    return [start - lead, *curve, end + lead]


def _build_braided_cable(points, mat):
    segs, strands, pitch = 10, 10, 1.5
    bm = bmesh.new()
    uv = _uv_layer(bm)
    layer = bm.loops.layers.float_vector.new("braid_uv")
    width = math.tau * CABLE_R / segs
    rings, arc = [], [0.0]
    for a, b in zip(points, points[1:]):
        arc.append(arc[-1] + (b - a).length)
    for i, point in enumerate(points):
        tangent = (points[min(i + 1, len(points) - 1)] - points[max(i - 1, 0)]).normalized()
        side = Vector((0.0, 1.0, 0.0))
        side = (side - tangent * side.dot(tangent)).normalized()
        up = tangent.cross(side)
        rings.append([
            bm.verts.new(
                point
                + side * (CABLE_R * math.cos(math.tau * k / segs))
                + up * (CABLE_R * math.sin(math.tau * k / segs))
            )
            for k in range(segs)
        ])
    for i in range(len(rings) - 1):
        for k in range(segs):
            corners = ((i, k), (i + 1, k), (i + 1, k + 1), (i, k + 1))
            face = bm.faces.new([rings[r][c % segs] for r, c in corners])
            for loop, (r, c) in zip(face.loops, corners):
                along, around = arc[r] / pitch, c * strands / segs
                loop[layer] = Vector((along + around, along - around, 0.0)) / 2.0
                loop[uv].uv = (
                    (10.0 + c * width) * TEXELS_LEGEND, (10.0 + arc[r]) * TEXELS_LEGEND
                )
    bm.faces.new(rings[0])
    bm.faces.new(rings[-1])
    return _finish("kb_braided_cable", bm, mat, MM, TEXELS_PLAIN, 50.0)


def _build_aviator(x0, axis, mat_brass, mat_sleeve, mat_insert):
    """Detachable aviator connector that terminates the short cable on the desk."""
    sleeve = bmesh.new()
    _lathe_x(sleeve, axis, ((x0, 2.2), (x0 + 0.7, 2.85), (x0 + 9.0, 3.05)), 12, TEXELS_DETAIL)

    shell = bmesh.new()
    profile = (
        (8.0, 4.2), (12.2, 4.2), (13.2, 5.0), (19.6, 5.0),
        (20.1, 5.9), (28.3, 5.9), (28.9, 4.4), (24.2, 4.4),
    )
    _lathe_x(shell, axis, [(x0 + x, r) for x, r in profile], 20, TEXELS_DETAIL, frozenset({4, 5}))

    insert = bmesh.new()
    _lathe_x(insert, axis, ((x0 + 23.9, 4.0), (x0 + 25.0, 4.0)), 10, TEXELS_PLAIN)
    pins = bmesh.new()
    for k in range(4):
        angle = math.radians(45.0 + 90.0 * k)
        _box(
            pins,
            (x0 + 26.2, axis[0] + 2.1 * math.cos(angle), axis[1] + 2.1 * math.sin(angle)),
            (3.4, 0.95, 0.95),
        )
    return [
        _finish("kb_aviator_sleeve", sleeve, mat_sleeve, MM, TEXELS_PLAIN, 50.0),
        _finish("kb_aviator_shell", shell, mat_brass, MM, TEXELS_PLAIN),
        _finish("kb_aviator_insert", insert, mat_insert, MM, TEXELS_BODY),
        _finish("kb_aviator_pins", pins, mat_brass, MM, TEXELS_BODY),
    ]


# --- Desk contact ------------------------------------------------------------------
def _case_bottom_z(y):
    return BOARD_Z0 + (y - BOARD_Y0) * math.tan(TILT)


def _build_bar_foot(mat):
    """Full-width brass bar with rounded lower edges, seated into the case bottom."""
    y0, y1, bottom, radius = 26.4, 39.6, 1.1, 3.6
    profile = [(y1, _case_bottom_z(y1) + 0.6), (y0, _case_bottom_z(y0) + 0.6)]
    for cy, start in ((y0 + radius, 180.0), (y1 - radius, 270.0)):
        for i in range(5):
            angle = math.radians(start + 90.0 * i / 4)
            profile.append((cy + radius * math.cos(angle), bottom + radius + radius * math.sin(angle)))
    mid_y = (y0 + y1) / 2.0
    mid_z = (bottom + _case_bottom_z(mid_y)) / 2.0
    bm = bmesh.new()
    rings = []
    for x, scale in ((-150.0, 0.86), (-149.0, 1.0), (149.0, 1.0), (150.0, 0.86)):
        rings.append([
            bm.verts.new((x, mid_y + (y - mid_y) * scale, mid_z + (z - mid_z) * scale))
            for y, z in profile
        ])
    for lower, upper in zip(rings, rings[1:]):
        _bridge(bm, lower, upper)
    bm.faces.new(rings[0])
    bm.faces.new(rings[-1])
    return _finish(
        "kb_bar_foot", bm, mat, MM,
        lambda face: TEXELS_UNSEEN if face.normal.z > 0.6 else TEXELS_PLAIN,
    )


def _build_rubber(mat):
    bm = bmesh.new()
    _box(bm, (0.0, 33.0, 0.8), (286.0, 6.4, 1.6))
    for side in (-1.0, 1.0):
        _box(bm, (side * 118.0, -44.5, 1.5), (44.0, 7.0, 3.0))
    return _finish(
        "kb_rubber_pads", bm, mat, MM,
        lambda face: TEXELS_UNSEEN if face.normal.z > 0.6 else TEXELS_PLAIN,
    )


def _build_case_bolts(mat):
    """Hex bolts clamp the two case halves; each head is seated into the bottom plate."""
    bm = bmesh.new()
    for x in (-128.0, 128.0):
        for v in (30.0, 74.0):
            bmesh.ops.create_cone(
                bm, cap_ends=True, segments=6, radius1=2.5, radius2=2.9, depth=1.8,
                matrix=Matrix.Translation((x, v, -0.4)),
            )
    return _finish("kb_case_bolts", bm, mat, BOARD, TEXELS_BODY)


def build() -> dict:
    case_metal = mat_metal(
        "kb_case_anodized", kind="aluminum", color=(0.125, 0.130, 0.142),
        roughness=0.38, wear=0.07, seed=3.0,
    )
    brass = mat_metal("kb_brass", kind="brass", roughness=0.27, wear=0.10, seed=5.0)
    steel = mat_metal("kb_plug_shell", kind="brushed_steel", seed=8.0)
    ivory = mat_plastic("kb_keycap_ivory", color=(0.83, 0.78, 0.66), roughness=0.46, seed=1.0)
    vermilion = mat_plastic(
        "kb_keycap_vermilion", color=(0.70, 0.075, 0.026), roughness=0.44, seed=2.0
    )
    mark = mat_plastic("kb_knob_mark", color=(0.70, 0.075, 0.026), roughness=0.44, seed=2.0)
    plug = mat_plastic("kb_plug_ivory", color=(0.83, 0.78, 0.66), roughness=0.40, seed=11.0)
    black = mat_plastic("kb_switch_black", color=(0.035, 0.036, 0.040), roughness=0.5, seed=4.0)
    rubber = mat_rubber("kb_rubber", seed=6.0)
    sleeve = mat_rubber("kb_heatshrink", color=(0.60, 0.060, 0.022), seed=7.0)
    braid = mat_fabric("kb_braided_sleeve", color=(0.76, 0.71, 0.59), weave="canvas", seed=9.0)

    keys = _layout()
    legends = _legend_mask(keys)
    _print_legends(ivory, legends, (0.040, 0.042, 0.048))
    _print_legends(vermilion, legends, (0.90, 0.87, 0.79))
    _weave_strands(braid, (0.30, 0.255, 0.185))

    flute_reach = 5.9 * math.cos(math.tau / 20.0)
    connector_axis = (DESK_REAR_Y - flute_reach, 5.9)
    exit_point = BOARD @ Vector((PORT_X + 17.5, CABLE_V, PORT_W)) * 1000.0
    entry_point = Vector((PORT_X + 65.5, *connector_axis))

    objects = [
        _build_case(case_metal),
        _build_keycaps(
            "kb_keycaps_ivory", [k for k in keys if k.label not in ACCENT_KEYS | {"SPACE"}], ivory
        ),
        _build_keycaps("kb_keycaps_accent", [k for k in keys if k.label in ACCENT_KEYS], vermilion),
        _build_keycaps(
            "kb_spacebar", [k for k in keys if k.label == "SPACE"], ivory, TEXELS_BODY
        ),
        _build_switch_rows(keys, black),
        *_build_knob(brass, mark),
        *_build_plug(plug, steel, sleeve),
        _build_braided_cable(_cable_path(exit_point, entry_point), braid),
        *_build_aviator(PORT_X + 64.0, connector_axis, brass, sleeve, black),
        _build_bar_foot(brass),
        _build_rubber(rubber),
        _build_case_bolts(steel),
    ]
    _pack_authored_uvs(objects)
    density = _legend_texels_per_mm(objects[1])
    assert density >= LEGEND_MIN_TEXELS_PER_MM, f"legends get only {density:.1f} texels/mm"
    return {"objects": objects, "glass_objects": []}
