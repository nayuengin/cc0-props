"""Mid-century walnut sideboard.

Mitred case on an apron underframe, two bypass tambour doors in brass-lined grooves,
three graduated drawers. Original procedural geometry, CC0 1.0.
Units are metres and the front faces -Y.
"""

import math

import bmesh
import bpy
from mathutils import Vector

from pipeline.craft_lib import boolean_cut, new_mesh_object
from pipeline.pbr_materials import mat_fabric, mat_metal, mat_rubber, mat_wood

PROP_META = {
    "id": "midcentury-sideboard",
    "name_ja": "ミッドセンチュリー・サイドボード",
    "name_en": "Mid-Century Walnut Sideboard",
    "category": "furniture",
    "budget_tier": "furniture",
    "tex_res": 2048,
    "tags": [
        "サイドボード", "キャビネット", "収納", "リビング", "ミッドセンチュリー", "北欧",
        "ウォールナット", "木製家具", "引き出し", "引き戸", "真鍮", "オフィス", "会議室", "書類収納",
        "sideboard", "credenza", "cabinet", "storage", "mid-century", "walnut",
        "furniture", "drawer", "sliding door", "tambour", "brass", "office", "meeting room", "file storage",
    ],
    "description_ja": (
        "オフィスの書類やリビングの小物をしまうのに向いた、幅142cmのウォールナット製サイドボードです。"
        "左側は縦桟の引き違い戸、右側は下段ほど深くなる3段の引き出しです。"
        "真鍮の引き手と脚先の金具が木目に映えます。扉と引き出しは閉じた状態で固定されています。"
    ),
    "description_en": (
        "A 142 cm walnut credenza for office files or living room storage. Two slatted sliding doors "
        "sit beside three drawers that get deeper toward the bottom. Brass pulls and matching caps on "
        "the tapered legs stand out against the walnut grain. The doors and drawers are fixed closed."
    ),
    "collider_mode": "boxes",
    "closeup_targets": [
        ("miter_corner", (-0.690, -0.210, 0.738), (-0.20, -0.34, 0.20)),
        ("door_overlap_track", (-0.190, -0.185, 0.295), (0.16, -0.34, 0.20)),
        ("pulls_and_reveals", (0.325, -0.195, 0.525), (-0.16, -0.46, 0.14)),
        ("ferrule_ground_contact", (0.562, -0.168, 0.050), (0.20, -0.36, 0.10)),
    ],
    "cross_sections": [
        ("drawer_boxes_and_pull_posts", "X", 0.419),
        ("bypass_doors_in_tracks", "X", -0.235),
    ],
}

W, D, H = 1.42, 0.44, 0.76

# Case boards are described by thickness measured from their outer face.
CASE_Z0 = 0.255
T = 0.022
LIP_T = 0.0104  # left at the front edge by the splayed bevel
RABBET_T = 0.010  # left behind the back-panel rabbet
CORNER_R = 0.006
EASE = 0.0012
SPLAY_Y = -0.200
BACK_Y = 0.206
IN_X = W / 2 - T
IN_Z0, IN_Z1 = CASE_Z0 + T, H - T
DIVIDER_X0, DIVIDER_X1 = 0.242, 0.260
DIVIDER_Y0 = SPLAY_Y + 0.002
DADO = 0.006

FACE_Y = -0.190  # set back so the bar pulls stay inside the case depth
REVEAL = 0.003
DOOR_T = 0.018
DOOR_STEP = 0.023  # front face to rear face: the doors pass with 5 mm to spare
FRAME = 0.040
DOOR_W = (DIVIDER_X0 + IN_X - 0.004 + FRAME) / 2  # closed doors overlap by one stile
DOOR_Z0, DOOR_Z1 = IN_Z0 + 0.0025, IN_Z1 - REVEAL
PULL_Z = (DOOR_Z0 + DOOR_Z1) / 2

TRACK_W = 0.010
TRACK_DEPTH = 0.0065
TOP_TRACK_DEPTH = 0.009  # deeper than the bottom one so a door can be lifted out
LINER_T = 0.001
TRACK_YS = (FACE_Y + DOOR_T / 2, FACE_Y + DOOR_STEP + DOOR_T / 2)
TRACK_X0, TRACK_X1 = -IN_X + 0.001, DIVIDER_X0 - 0.001

SLATS = 22
SLAT_GAP = 0.003
SLAT_SWEEP = math.radians(56)
PANEL_FACE, PANEL_BACK = 0.003, 0.012
PANEL_LAP = 0.006
HOUSING = 0.005  # cleats and runners are let this far into the uprights they hang on

DRAWER_HEIGHTS = (0.166, 0.149, 0.134)  # bottom to top
BAR_Y = -0.2125

LEG_X, LEG_Y = 0.520, 0.140
LEG_SPLAY = (CASE_Z0 * math.tan(math.radians(12)), CASE_Z0 * math.tan(math.radians(8)))
APRON_Z0 = 0.207
HEAD = 0.022  # half-width of square leg heads

RING_BASIS = {
    "X": ((0, 1, 0), (0, 0, 1)),
    "Y": ((1, 0, 0), (0, 0, 1)),
    "Z": ((1, 0, 0), (0, 1, 0)),
}


def finish(name, bm, mat, smooth=50.0, weighted=True):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth, weighted_normal=weighted)


def loft(bm, loops):
    """Add one closed solid to a BMesh, sharing the rim vertices with the caps."""
    rings = [[bm.verts.new(p) for p in loop] for loop in loops]
    for a, b in zip(rings, rings[1:]):
        for i in range(len(a)):
            j = (i + 1) % len(a)
            bm.faces.new((a[i], a[j], b[j], b[i]))
    bm.faces.new(rings[0])
    bm.faces.new(rings[-1])


def skin(name, loops, mat, **shading):
    bm = bmesh.new()
    loft(bm, loops)
    return finish(name, bm, mat, **shading)


def box(name, lo, hi, mat, bevel=0.0):
    """Member between two corners; bevel=0 is for parts buried inside others."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co = [hi[i] if v.co[i] > 0 else lo[i] for i in range(3)]
    if bevel > 0:
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bevel, segments=1, profile=0.5, affect="EDGES")
    return finish(name, bm, mat)


def mill(obj, lo, hi, operation="DIFFERENCE"):
    """Cut a rectangular socket, or grow an integral tenon through its shoulder."""
    cutter = box("Joinery_Tool", lo, hi, obj.data.materials[0])
    boolean_cut(obj, cutter, operation=operation)
    obj.data.set_sharp_from_angle(angle=math.radians(50))


def turned(name, axis, stations, mat, segs=16):
    """Round solid through [(centre, radius)] rings square to a world axis.

    A splayed leg is therefore sheared, not tilted, and its foot stays flat on the floor.
    """
    u, v = (Vector(b) for b in RING_BASIS[axis])
    angles = [2 * math.pi * i / segs for i in range(segs)]
    loops = [[Vector(c) + r * (math.cos(a) * u + math.sin(a) * v) for a in angles] for c, r in stations]
    return skin(name, loops, mat)


def obround(cx, y, half_w, steps=12):
    """Vertical slot outline for the finger pulls; every width shares the same end centres."""
    arc = [math.pi * i / steps for i in range(steps + 1)]
    top = [(cx + half_w * math.cos(a), y, PULL_Z + 0.0375 + half_w * math.sin(a)) for a in arc]
    bottom = [(cx - half_w * math.cos(a), y, PULL_Z - 0.0375 - half_w * math.sin(a)) for a in arc]
    return top + bottom


def inner_face():
    """Inside face of a case board, front to back. Track grooves stop short of the mitres."""
    steps = [(-D / 2, LIP_T - EASE), (-D / 2 + EASE, LIP_T), (SPLAY_Y, T)]
    return steps + [(BACK_Y, T), (BACK_Y, RABBET_T), (D / 2 - EASE, RABBET_T), (D / 2, RABBET_T - EASE)]


def case_board(name, place, half_len, inner, mat):
    """Board mitred at both ends; place(length, depth, y) maps board space to world."""
    bm = bmesh.new()

    def vert(length, depth, y):
        return bm.verts.new(place(length, depth, y))

    y0, y1 = inner[0][0], inner[-1][0]
    outer_rings = []
    for y, inset in ((y0, EASE), (y0 + EASE, 0.0), (y1 - EASE, 0.0), (y1, EASE)):
        r = CORNER_R - inset
        ring = []
        for side, degrees in ((-1, 45), (-1, 22.5), (-1, 0), (1, 0), (1, 22.5), (1, 45)):
            a = math.radians(degrees)
            length = half_len - CORNER_R + r * math.sin(a)
            ring.append(vert(side * length, CORNER_R - r * math.cos(a), y))
        outer_rings.append(ring)
    inner_pairs = [[vert(side * (half_len - t), t, y) for side in (-1, 1)] for y, t in inner]

    for a, b in zip(outer_rings, outer_rings[1:]):
        for i in range(len(a) - 1):
            bm.faces.new((a[i], a[i + 1], b[i + 1], b[i]))
    for a, b in zip(inner_pairs, inner_pairs[1:]):
        bm.faces.new((a[0], a[1], b[1], b[0]))
    for end in (0, -1):
        bm.faces.new(outer_rings[end] + inner_pairs[end][::-1])
        bm.faces.new([ring[end] for ring in outer_rings] + [pair[end] for pair in reversed(inner_pairs)])
    return finish(name, bm, mat, smooth=30.0)


def build_case(m):
    mid_z, half_h = (CASE_Z0 + H) / 2, (H - CASE_Z0) / 2
    lap = RABBET_T + 0.0003
    top = case_board("Case_Top", lambda s, t, y: (s, y, H - t), W / 2, inner_face(), m["Top"])
    bottom = case_board("Case_Bottom", lambda s, t, y: (s, y, CASE_Z0 + t), W / 2, inner_face(), m["X"])
    left = case_board("Case_Left", lambda s, t, y: (t - W / 2, y, mid_z + s), half_h, inner_face(), m["Left"])
    right = case_board("Case_Right", lambda s, t, y: (W / 2 - t, y, mid_z + s), half_h, inner_face(), m["Right"])
    lo, hi = (DIVIDER_X0, DIVIDER_Y0, IN_Z0 - DADO), (DIVIDER_X1, BACK_Y, IN_Z1 + DADO)
    divider = box("Divider", lo, hi, m["Z"], 0.0012)
    # Both stopped dadoes open into the back rabbet. The divider slides in from the rear.
    mill(bottom, lo, (DIVIDER_X1, BACK_Y + 0.002, IN_Z0 + 0.002))
    mill(top, (DIVIDER_X0, DIVIDER_Y0, IN_Z1 - 0.002), (DIVIDER_X1, BACK_Y + 0.002, IN_Z1 + DADO))
    parts = [
        top, bottom, left, right, divider,
        box("Back_Panel", (lap - W / 2, BACK_Y, CASE_Z0 + lap), (W / 2 - lap, 0.214, H - lap), m["X"], 0.0008),
        box("Shelf", (-IN_X, -0.135, 0.500), (DIVIDER_X0, 0.200, 0.516), m["X"], 0.0010),
    ]
    for side, panel, x in (("L", left, -IN_X - HOUSING), ("R", divider, DIVIDER_X0 - 0.015)):
        lo, hi = (x, -0.120, 0.486), (x + HOUSING + 0.015, 0.190, 0.500)
        mill(panel, lo, hi)
        parts.append(box(f"Shelf_Cleat_{side}", lo, hi, m["birch"]))

    floor, lip = IN_Z0 - TRACK_DEPTH, IN_Z0 + 0.0003
    for i, y in enumerate(TRACK_YS):
        a, b = TRACK_W / 2, TRACK_W / 2 - LINER_T
        mill(bottom, (TRACK_X0, y - a, floor), (TRACK_X1, y + a, IN_Z0 + 0.002))
        mill(top, (TRACK_X0, y - a, IN_Z1 - 0.002), (TRACK_X1, y + a, IN_Z1 + TOP_TRACK_DEPTH))
        channel = [
            (y - a, lip), (y - a, floor), (y + a, floor), (y + a, lip),
            (y + b, lip), (y + b, floor + LINER_T), (y - b, floor + LINER_T), (y - b, lip),
        ]
        loops = [[(x, cy, cz) for cy, cz in channel] for x in (TRACK_X0, TRACK_X1)]
        parts.append(skin(f"Track_Liner_{i}", loops, m["brass"]))

    divider_x = (DIVIDER_X0 + DIVIDER_X1) / 2
    screws = [(x, z) for z in (CASE_Z0 + 0.016, H - 0.016) for x in (-0.60, -0.18, 0.17, 0.60)]
    screws += [(x, mid_z) for x in (0.016 - W / 2, divider_x, W / 2 - 0.016)]
    for i, (x, z) in enumerate(screws):
        screw = [((x, 0.190, z), 0.0013), ((x, 0.2142, z), 0.0038), ((x, 0.2154, z), 0.0034)]
        parts.append(turned(f"Back_Screw_{i}", "Y", screw, m["brass"], segs=6))
    z = IN_Z0 + REVEAL
    for i, height in enumerate(DRAWER_HEIGHTS):
        parts += build_drawer(i, z, z + height, m, divider, right)
        z += height + REVEAL
    return parts


def tambour(tag, x0, x1, face, m):
    """The flat back of each wooden slat is glued to the face of a canvas-covered panel."""
    pitch = (x1 - x0) / SLATS
    radius = (pitch - SLAT_GAP) / (2 * math.sin(SLAT_SWEEP))
    crown = face + PANEL_FACE
    base = crown + radius * (1 - math.cos(SLAT_SWEEP))
    ends = (DOOR_Z0 + FRAME - PANEL_LAP, DOOR_Z1 - FRAME + PANEL_LAP)
    parts = []
    for side, first in (("L", 0), ("R", SLATS // 2)):
        bm = bmesh.new()
        for i in range(first, first + SLATS // 2):
            centre = x0 + (i + 0.5) * pitch
            profile = []
            for k in (-1, -0.5, 0, 0.5, 1):
                a = k * SLAT_SWEEP
                profile.append((centre + radius * math.sin(a), crown + radius * (1 - math.cos(a))))
            loft(bm, [[(x, y, z) for x, y in profile] for z in ends])
        parts.append(finish(f"{tag}_Tambour_{side}", bm, m["Z"], weighted=False))
    lo = (x0 - PANEL_LAP, base, ends[0])
    hi = (x1 + PANEL_LAP, face + PANEL_BACK, ends[1])
    parts.append(box(f"{tag}_Tambour_Backing", lo, hi, m["canvas"]))
    return parts, base


def build_door(tag, x0, face, pull_x, m):
    """Stile-and-rail door with integral guide tongues and stopped panel grooves."""
    x1, back, mid = x0 + DOOR_W, face + DOOR_T, face + DOOR_T / 2
    left, right = x0 + FRAME, x1 - FRAME
    parts, base = tambour(tag, left, right, face, m)
    stiles = []
    for side, sx, edge, direction in (("L", x0, left, -1), ("R", right, right, 1)):
        section = [(sx, back), (sx, face + 0.001), (sx + 0.001, face),
                   (sx + FRAME - 0.001, face), (sx + FRAME, face + 0.001), (sx + FRAME, back)]
        stile = skin(f"{tag}_Stile_{side}", [[(x, y, z) for x, y in section] for z in (DOOR_Z0, DOOR_Z1)], m["Z"])
        # Only the flat backing enters the vertical grooves.
        slot_x = sorted((edge - direction * 0.002, edge + direction * PANEL_LAP))
        mill(stile, (slot_x[0], base, DOOR_Z0 + FRAME - PANEL_LAP),
             (slot_x[1], face + PANEL_BACK, DOOR_Z1 - FRAME + PANEL_LAP))
        if sx < pull_x < sx + FRAME:
            recess = [obround(pull_x, y, 0.0087, steps=8) for y in (face - 0.005, face + 0.0105)]
            boolean_cut(stile, skin(f"{tag}_Recess", recess, m["Z"]))
            stile.data.set_sharp_from_angle(angle=math.radians(50))
        stiles.append(stile)
    parts.extend(stiles)

    for side, z, sign, tip in (
        ("Bottom", DOOR_Z0, 1, IN_Z0 - TRACK_DEPTH + LINER_T),
        ("Top", DOOR_Z1, -1, IN_Z1 + 0.005),
    ):
        inner, seat = z + sign * FRAME, z + sign * (FRAME - PANEL_LAP)
        section = [
            (face + 0.001, z), (mid - 0.0032, z), (mid - 0.0032, tip),
            (mid + 0.0032, tip), (mid + 0.0032, z), (back, z), (back, inner),
            (face + PANEL_BACK, inner), (face + PANEL_BACK, seat), (face + PANEL_FACE, seat),
            (face + PANEL_FACE, inner), (face + 0.001, inner), (face, inner - sign * 0.001), (face, z + sign * 0.001),
        ]
        loops = [[(x, y, height) for y, height in section] for x in (left, right)]
        rail = skin(f"{tag}_Rail_{side}", loops, m["X"])
        # Opposite shoulders are both part of the rail, with 14 mm projecting into each stile.
        z0, z1 = sorted((z + sign * 0.008, z + sign * 0.030))
        for stile, x, d in zip(stiles, (left, right), (-1, 1)):
            xa, xb = sorted((x - d * 0.002, x + d * 0.014))
            lo, hi = (xa, mid - 0.003, z0), (xb, mid + 0.003, z1)
            mill(rail, lo, hi, "UNION")
            mill(stile, lo, hi)
        parts.append(rail)

    # Flush cup, so the rear door can slide behind the front one: (half width, depth from face).
    cup = (
        (0.0085, 0.0100), (0.0085, 0.0), (0.0110, 0.0), (0.0106, -0.0012),
        (0.0084, -0.0012), (0.0070, 0.0068), (0.0052, 0.0084),
    )
    parts.append(skin(f"{tag}_Finger_Pull", [obround(pull_x, face + dy, hw) for hw, dy in cup], m["brass"]))
    return parts


def pull_post(name, x, z, inside, mat):
    """Post, turned rosette, keyed shank and inner retaining head as a continuous fitting."""
    bm = bmesh.new()

    def ring(y, radius, n):
        angles = [2 * math.pi * i / n for i in range(n)]
        return [bm.verts.new((x + radius * math.cos(a), y, z + radius * math.sin(a))) for a in angles]

    rings = [
        ring(BAR_Y, 0.0032, 8), ring(FACE_Y - 0.0028, 0.0032, 8),
        ring(FACE_Y - 0.0028, 0.0068, 16), ring(FACE_Y - 0.0014, 0.0082, 16), ring(FACE_Y, 0.0082, 16),
        ring(FACE_Y, 0.0022, 8), ring(inside, 0.0022, 8), ring(inside, 0.0043, 8), ring(inside + 0.0016, 0.0043, 8),
    ]
    for a, b in zip(rings, rings[1:]):
        if len(a) > len(b):
            a, b = b, a
        for i in range(len(a)):
            j = (i + 1) % len(a)
            if len(a) == len(b):
                bm.faces.new((a[i], a[j], b[j], b[i]))
            else:
                bm.faces.new((a[i], a[j], b[2 * i + 1]))
                bm.faces.new((a[j], b[2 * j], b[2 * i + 1]))
                bm.faces.new((a[i], b[2 * i + 1], b[2 * i]))
    bm.faces.new(rings[0])
    bm.faces.new(rings[-1])
    return finish(name, bm, mat)


def build_drawer(index, z0, z1, m, divider, right):
    x0, x1 = DIVIDER_X1 + REVEAL, IN_X - REVEAL
    front_back = FACE_Y + 0.020
    tag = f"Drawer_{index}"
    front = box(f"{tag}_Front", (x0, FACE_Y, z0), (x1, front_back, z1), m["X"], 0.0016)
    housing_y = front_back - 0.0055

    def rect(inset, z):
        a, b = x0 + 0.003 + inset, x1 - 0.003 - inset
        c, d = housing_y + inset, 0.190 - inset
        return [(a, c, z), (b, c, z), (b, d, z), (a, d, z)]

    floor, rim, wall = z0 + 0.012, z1 - 0.024, 0.011
    tray = [rect(0.0, floor), rect(0.0, rim), rect(wall, rim), rect(wall, floor + 0.006)]
    body = skin(f"{tag}_Box", tray, m["birch"])
    mill(front, (x0 + 0.003, housing_y, floor), (x1 - 0.003, front_back + 0.002, rim))
    parts = [front, body]
    for side, panel, rx in (("L", divider, DIVIDER_X1 - HOUSING), ("R", right, IN_X - 0.016)):
        lo, hi = (rx, front_back + 0.002, floor - 0.010), (rx + 0.016 + HOUSING, 0.195, floor)
        mill(panel, lo, hi)
        parts.append(box(f"{tag}_Runner_{side}", lo, hi, m["birch"]))

    xc, zc = (x0 + x1) / 2, (z0 + z1) / 2
    profile = ((-0.075, 0.003), (-0.073, 0.005), (0.073, 0.005), (0.075, 0.003))
    bar = turned(f"{tag}_Bar", "X", [((xc + dx, BAR_Y, zc), r) for dx, r in profile], m["brass"], segs=12)
    parts.append(bar)
    for side, px in (("L", xc - 0.055), ("R", xc + 0.055)):
        inside = housing_y + wall
        for target, start, end, radius in (
            (bar, BAR_Y, BAR_Y + 0.007, 0.0032),
            (front, FACE_Y - 0.002, inside + 0.002, 0.0022),
            (body, FACE_Y - 0.002, inside + 0.002, 0.0022),
        ):
            tool = turned("Post_Bore", "Y", [((px, y, zc), radius) for y in (start, end)], target.data.materials[0], segs=8)
            boolean_cut(target, tool)
            target.data.set_sharp_from_angle(angle=math.radians(50))
        parts.append(pull_post(f"{tag}_Post_{side}", px, zc, inside, m["brass"]))
    return parts


def build_leg(tag, sx, sy, m):
    """Turn the taper and brass foot as a continuous profile below a square mortised head."""
    heart = (sx * (LEG_X - 0.045), sy * (LEG_Y - 0.020), APRON_Z0)
    lean = (-sx * LEG_SPLAY[0] / APRON_Z0, -sy * LEG_SPLAY[1] / APRON_Z0, 0.0)
    wood = walnut(f"Leg_{tag}", "Z", heart, lean, seed=6.0 + sx + 2 * sy)
    x, y = sx * LEG_X, sy * LEG_Y

    def centre(z):
        return x + lean[0] * (z - APRON_Z0), y + lean[1] * (z - APRON_Z0), z

    angles = [(i + 0.5) * math.pi / 6 for i in range(12)]
    profile = (
        (0.0034, 0.0088), (0.0045, 0.0100), (0.042, 0.0126), (0.0432, 0.0134),
        (0.0458, 0.0134), (0.0472, 0.0124), (0.0472, 0.0119), (0.130, 0.0176), (0.200, 0.0211),
    )
    loops = []
    for z, r in profile:
        cx, cy, _ = centre(z)
        loops.append([(cx + r * math.cos(a), cy + r * math.sin(a), z) for a in angles])
    # Three points round each eased corner. The flats between them receive both aprons.
    corner = [(HEAD, HEAD - 0.005), (HEAD - 0.0015, HEAD - 0.0015), (HEAD - 0.005, HEAD)]
    outline = []
    for _ in range(4):
        outline.extend(corner)
        corner = [(-v, u) for u, v in corner]
    loops.extend([[(x + u, y + v, z) for u, v in outline] for z in (APRON_Z0, CASE_Z0)])
    leg = skin(f"Leg_{tag}_Brass_Foot", loops, wood)
    leg.data.materials.append(m["brass"])
    for poly in leg.data.polygons:
        if poly.center.z <= 0.04721:
            poly.material_index = 1
    glide = [(centre(z), 0.0078) for z in (0.0, 0.0034)]
    return leg, turned(f"Glide_{tag}", "Z", glide, m["glide"], segs=12)


def build_base(m):
    parts, heads, long_aprons = [], {}, {}
    for tag, sx, sy in (("FL", -1, -1), ("FR", 1, -1), ("BL", -1, 1), ("BR", 1, 1)):
        leg, glide = build_leg(tag, sx, sy, m)
        heads[sx, sy] = leg
        parts.extend((leg, glide))

    def rail(name, axis, centre, half_length, z0, sockets, depth):
        def point(length, across, height):
            if axis == "X":
                return length, centre + across, height
            return centre + across, length, height

        section = [(-0.010, CASE_Z0), (0.010, CASE_Z0), (0.010, z0 + 0.002),
                   (0.008, z0), (-0.008, z0), (-0.010, z0 + 0.002)]
        loops = [[point(u, v, z) for v, z in section] for u in (-half_length, half_length)]
        beam = skin(name, loops, m[axis])
        for side in (-1, 1):
            a, b = sorted((side * (half_length - 0.002), side * (half_length + depth)))
            lo, hi = point(a, -0.004, z0 + 0.007), point(b, 0.004, CASE_Z0 - 0.007)
            mill(beam, lo, hi, "UNION")
            mill(sockets[side], lo, hi)
        parts.append(beam)
        return beam

    # A 13 mm tenon on each adjacent flat leaves 5 mm of wood between their paths.
    for tag, sy in (("Front", -1), ("Back", 1)):
        sockets = {s: heads[s, sy] for s in (-1, 1)}
        long_aprons[sy] = rail(f"Apron_{tag}", "X", sy * LEG_Y, LEG_X - HEAD, APRON_Z0, sockets, 0.013)
    for tag, sx in (("Left", -1), ("Right", 1)):
        sockets = {s: heads[sx, s] for s in (-1, 1)}
        rail(f"Apron_{tag}", "Y", sx * LEG_X, LEG_Y - HEAD, APRON_Z0 + 0.005, sockets, 0.013)
        rail_z = APRON_Z0 + 0.008
        rail(f"Cross_Rail_{tag}", "Y", sx * 0.180, LEG_Y - 0.010, rail_z, long_aprons, 0.009)
        for side, sy in (("Front", -0.075), ("Back", 0.075)):
            # Countersunk from below, 12 mm into the case bottom.
            screw = ((rail_z - 0.0003, 0.0036), (rail_z + 0.0004, 0.0043), (rail_z + 0.0040, 0.0021),
                     (CASE_Z0 + 0.012, 0.0016))
            rings = [((sx * 0.180, sy, z), r) for z, r in screw]
            parts.append(turned(f"Case_Screw_{tag}_{side}", "Z", rings, m["brass"], segs=6))
    return parts


def walnut(name, grain, heart, lean, seed):
    """Satin walnut with dark latewood and elongated open pores, both following the cut."""
    mat = mat_wood("Walnut_" + name, species="walnut", finish="satin", wear=0.08, grain_axis=grain,
                   seed=seed, color_override=((0.184, 0.102, 0.053), (0.066, 0.032, 0.015)))
    nodes = mat.node_tree.nodes
    wave = next(n for n in nodes if n.type == "TEX_WAVE")
    pores = next(n for n in nodes if n.type == "TEX_NOISE")
    bump = next(n for n in nodes if n.type == "BUMP")
    i = "XYZ".index(grain)
    axis, unit = Vector(lean), Vector((0.0, 0.0, 0.0))
    axis[i] = unit[i] = 1.0

    # Rotate in each texture's scaled space so the pores run down the splayed legs too.
    for texture in (wave, pores):
        place = texture.inputs["Vector"].links[0].from_node
        scale = Vector(place.inputs["Scale"].default_value)
        if texture == pores:
            scale[i] = 5.6
            place.inputs["Scale"].default_value = scale
        turn = (scale * axis).rotation_difference(unit)
        place.inputs["Rotation"].default_value = turn.to_euler("XYZ")
        if texture == wave:
            place.inputs["Location"].default_value = -(turn @ (scale * Vector(heart)))

    # Narrow the troughs of the distorted rings instead of shading whole bands.
    wave.wave_profile = "SIN"
    wave.inputs["Scale"].default_value = math.pi / (10 * 12.0 * 0.0105)
    wave.inputs["Distortion"].default_value = 17.0
    wave.inputs["Detail"].default_value = 3.0
    wave.inputs["Detail Scale"].default_value = 0.85
    latewood = wave.outputs["Fac"].links[0].to_node
    latewood.inputs["From Min"].default_value = 0.035
    latewood.inputs["From Max"].default_value = 0.33
    latewood.inputs["To Min"].default_value = 0.18

    # Limit the noise to scales that survive the atlas bake. Only pores drive relief.
    pores.inputs["Scale"].default_value = 3.8
    pores.inputs["Detail"].default_value = 1.5
    pores.inputs["Roughness"].default_value = 0.48
    mask = bump.inputs["Height"].links[0].from_node
    mask.inputs["From Min"].default_value = 0.31
    mask.inputs["From Max"].default_value = 0.48
    tint = next(link.to_node for link in mask.outputs[0].links if link.to_node.type == "MAP_RANGE")
    tint.inputs["To Min"].default_value = 0.13
    mix = latewood.outputs[0].links[0].to_node
    roughness = next(link.to_node for link in mix.outputs[0].links if link.to_node.type == "MAP_RANGE")
    roughness.inputs["To Min"].default_value = 0.45
    roughness.inputs["To Max"].default_value = 0.36
    bump.inputs["Strength"].default_value = 0.022
    bump.inputs["Distance"].default_value = 0.0005
    return mat


def build():
    m = {
        "Top": walnut("Top", "X", (0.0, -0.04, 0.742), (0.0, 0.036, 0.020), 3.0),
        "X": walnut("Grain_X", "X", (0.0, -0.19, 0.84), (0.0, 0.028, 0.009), 4.0),
        "Y": walnut("Grain_Y", "Y", (0.19, 0.0, 0.16), (0.015, 0.0, 0.022), 6.0),
        "Z": walnut("Grain_Z", "Z", (-0.78, -0.182, 0.0), (0.013, 0.026, 0.0), 7.0),
        "Left": walnut("Side_L", "Z", (-0.698, 0.07, 0.50), (0.065, -0.034, 0.0), 5.0),
        "Right": walnut("Side_R", "Z", (0.700, -0.06, 0.50), (-0.048, 0.023, 0.0), 8.0),
    }
    m["birch"] = mat_wood("Birch_Interior", species="birch", finish="matte", wear=0.06, grain_axis="Y", seed=7.0)
    m["brass"] = mat_metal("Brushed_Brass", kind="brass", roughness=0.34, wear=0.12, seed=2.0)
    m["glide"] = mat_rubber("Floor_Glide")
    m["canvas"] = mat_fabric("Tambour_Canvas", color=(0.030, 0.026, 0.023), weave="canvas")

    objects = build_case(m) + build_base(m)
    front_x0, rear_x0 = 0.002 - IN_X, DIVIDER_X0 - 0.002 - DOOR_W
    objects += build_door("Door_Front", front_x0, FACE_Y, front_x0 + FRAME / 2, m)
    objects += build_door("Door_Rear", rear_x0, FACE_Y + DOOR_STEP, rear_x0 + DOOR_W - FRAME / 2, m)

    boxes = [((0, 0, (CASE_Z0+H)/2), (W, D, H-CASE_Z0))]
    for sx in [-1, 1]:
        for sy in [-1, 1]:
            boxes.append(((sx*.545, sy*.157, CASE_Z0/2), (.098, .078, CASE_Z0)))
    return {"objects": objects, "glass_objects": [], "collider_boxes": boxes}


def _collar_uv(mesh, tile_centre, size):
    """Open the four bands of the raised brass lip into a single strip."""
    uv = mesh.uv_layers["UVMap"].data
    # The last two rings have the same height. The inner one meets the wood.
    rows = {0.042: 0, 0.0432: 1, 0.0458: 2, 0.0472: 3}
    strip = {}
    for height, row in rows.items():
        ring = [v for v in mesh.vertices if abs(v.co.z - height) < 1e-6]
        centre = sum((v.co for v in ring), Vector()) / len(ring)
        for v in ring:
            offset = v.co - centre
            sector = math.floor(math.atan2(offset.y, offset.x) * 6 / math.pi) % 12
            inner = row == 3 and offset.length < 0.01215
            strip[v.index] = (sector, row + int(inner))

    # Four pixels even for the 0.5 mm return. Both ends land on texel centres.
    x, y = (math.floor(c * size) + 0.5 for c in tile_centre)
    for face in mesh.polygons:
        if not all(i in strip for i in face.vertices):
            continue
        corners = [strip[i] for i in face.vertices]
        wrap = max(u for u, v in corners) == 11
        for i, (u, v) in zip(face.loop_indices, corners):
            if wrap and u == 0:
                u = 12
            uv[i].uv = ((x + 1.5 * (u - 6)) / size, (y + 4 * (v - 2)) / size)


def _split_bar_sockets(mesh):
    """Fix the diagonal through the reflex corner of each concave socket face for FBX."""
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bm.normal_update()
    for face in bm.faces[:]:
        if len(face.verts) == 4:
            for loop in face.loops:
                if not loop.is_convex:
                    bmesh.utils.face_split(face, loop.vert, loop.link_loop_next.link_loop_next.vert)
                    break
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()


def layout_uv0(opaque_objs):
    # A shelf of enlarged islands keeps narrow brass edges and track liners above
    # the bake's pixel footprint. Preserve each large panel's original unwrap.
    from bpy_extras.mesh_utils import mesh_linked_uv_islands
    size = PROP_META["tex_res"]
    narrow = []
    for ob in opaque_objs:
        mesh = ob.data
        uv = mesh.uv_layers["UVMap"].data
        for island in mesh_linked_uv_islands(mesh):
            loops = [uv[i] for face in island for i in mesh.polygons[face].loop_indices]
            lo = Vector((min(p.uv.x for p in loops), min(p.uv.y for p in loops)))
            extent = Vector((max(p.uv.x for p in loops), max(p.uv.y for p in loops))) - lo
            if min(extent) * size < 5 or max(extent) * size < 16:
                narrow.append((loops, lo, extent))
            else:
                for p in loops:
                    p.uv.y = .76 * p.uv.y + .24

    legs = [ob for ob in opaque_objs if ob.name.startswith("Leg_")]
    columns = math.ceil(math.sqrt((len(narrow) + len(legs)) / .235))
    pitch = 1 / columns
    assert pitch * size >= 24
    print("UV detail islands", len(narrow), "pitch", pitch * size)
    for index, (loops, lo, extent) in enumerate(narrow):
        origin = Vector((index % columns, index // columns))
        for p in loops:
            rel = p.uv - lo
            local = Vector((rel.x / max(extent.x, 1e-8), rel.y / max(extent.y, 1e-8)))
            p.uv = (origin + Vector((.25, .25)) + local * .5) * pitch

    # The lightmap projection folds each brass ferrule lip over the shaft.
    # Reuse the separated detail charts, including the enlarged lip edges.
    for ob in opaque_objs:
        channels = ob.data.uv_layers
        for target, source in zip(channels["UVMap_Lightmap"].data, channels["UVMap"].data):
            target.uv = source.uv
        if ob.name.endswith("_Bar"):
            _split_bar_sockets(ob.data)

    # Keep the lightmap intact. Give the colour atlas separate, padded brass
    # strips and extend each island's own edge across its bake margin.
    bpy.context.scene.render.bake.margin_type = "EXTEND"
    for i, leg in enumerate(legs, start=len(narrow)):
        centre = ((i % columns + .5) * pitch, (i // columns + .5) * pitch)
        _collar_uv(leg.data, centre, size)


def _winding(verts):
    """Order a ring or rectangle in the XZ plane, facing the front."""
    centre = sum((v.co for v in verts), Vector()) / len(verts)
    return sorted(verts, key=lambda v: math.atan2(v.co.z - centre.z, v.co.x - centre.x))


def _flush_drawer_hardware(mesh, post):
    """Omit the concealed bolts and their bores without moving any remaining vertices."""
    bm = bmesh.new()
    bm.from_mesh(mesh)
    uv = bm.loops.layers.uv["UVMap"]
    lightmap = bm.loops.layers.uv["UVMap_Lightmap"]
    caps = []
    if post:
        # Reuse the eight-corner end chart of the removed retaining head to
        # close the small opening at the back of the rosette.
        end = max(v.co.y for v in bm.verts)
        chart = {loop.vert: loop[uv].uv.copy() for f in bm.faces
                 if all(v.co.y > end - 1e-6 for v in f.verts) for loop in f.loops}
        coords = [chart[v] for v in reversed(_winding(chart))]
        hidden = [v for v in bm.verts if v.co.y > FACE_Y + 1e-6]
        bmesh.ops.delete(bm, geom=hidden, context="VERTS")
        rim = {v for e in bm.edges if e.is_boundary for v in e.verts}
        assert len(rim) == len(coords) == 8
        caps.append((list(reversed(_winding(rim))), coords))
    else:
        # The two bores are the only vertices within 60 mm of the centreline.
        # Each pierced plane is a single affine chart. Its original corners
        # give the unperforated board the same UVs all the way to the bevels.
        cx = (min(v.co.x for v in bm.verts) + max(v.co.x for v in bm.verts)) / 2
        holes = [v for v in bm.verts if abs(v.co.x - cx) < .060]
        planes = sorted({round(v.co.y, 6) for v in holes})
        assert len(planes) == 2
        for y in planes:
            chart = {loop.vert: loop[uv].uv.copy() for f in bm.faces
                     if all(abs(v.co.y - y) < 1e-6 for v in f.verts)
                     for loop in f.loops if loop.vert not in holes}
            assert len(chart) == 4
            corners = _winding(chart)
            if y == planes[1]:
                corners.reverse()
            caps.append((corners, [chart[v] for v in corners]))
        bmesh.ops.delete(bm, geom=holes, context="VERTS")

    for verts, coords in caps:
        chart = dict(zip(verts, coords))
        face = bm.faces.new(verts)
        for loop in face.loops:
            loop[uv].uv = loop[lightmap].uv = chart[loop.vert]
        if len(verts) > 4:
            bmesh.ops.triangulate(bm, faces=[face])
    assert all(e.is_manifold for e in bm.edges)
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()


def layout_lod1_uv0(lod1_objs):
    """Preserve the baked form and its seats. Reduce only concealed fastening detail."""
    for obj in list(lod1_objs):
        name = obj.name.removesuffix("_LOD1")
        if name.startswith(("Back_Screw_", "Case_Screw_")):
            lod1_objs.remove(obj)
            bpy.data.objects.remove(obj, do_unlink=True)
            continue
        obj.modifiers.clear()
        obj.data = bpy.data.objects[name].data.copy()
        if name.startswith("Drawer_") and name.endswith(("_Front", "_Box", "_Post_L", "_Post_R")):
            _flush_drawer_hardware(obj.data, post="_Post_" in name)
