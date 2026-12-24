"""Iron-bound oak treasure chest: hollow planked body, staved barrel lid, forged strapping.

Original procedural geometry and materials, CC0 1.0. Front faces -Y; the skids rest on z=0.
"""
from __future__ import annotations

import math
import random

import bmesh
import bpy
from mathutils import Vector
from mathutils.geometry import tessellate_polygon

from pipeline.craft_lib import clean_mesh, make_beveled_box, new_mesh_object, unwrap_prop_uvs
from pipeline.pbr_materials import _init_mat, _mix_color

PROP_META = {
    "id": "iron-bound-treasure-chest",
    "name_ja": "鍛鉄バンド付き木製宝箱",
    "name_en": "Iron-Bound Oak Treasure Chest",
    "category": "fantasy",
    "budget_tier": "furniture",
    "tex_res": 2048,
    "tags": [
        "宝箱", "木箱", "鍛鉄", "オーク材", "南京錠", "ファンタジー", "ダンジョン", "収納",
        "treasure chest", "oak", "wrought iron", "padlock", "fantasy", "dungeon", "loot", "storage",
    ],
    "description_ja": (
        "厚いオーク板を組んだ胴に、細長い板を弧状に並べたかまぼこ形の蓋を載せ、鍛鉄の帯と丸鋲で締めた宝箱です。"
        "胴と蓋は実際に中空で、正面に鍵穴付きの座金と掛け金と錠前、両側面に鉄輪の取っ手、背面に帯蝶番を備えています。"
    ),
    "description_en": (
        "A thick-walled oak chest with a staved barrel-vault lid, bound in forged iron straps and domed rivets. "
        "Body and lid are genuinely hollow; the front carries a keyhole escutcheon, hinged hasp and padlock, "
        "the sides have drop-ring handles in riveted loops, and the rear has strap hinges."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("lock_hasp_padlock", (0.0, -0.205, 0.225), (0.12, -0.34, 0.10)),
        ("side_drop_ring_handle", (0.335, 0.0, 0.175), (0.32, -0.20, 0.12)),
        ("rear_strap_hinge", (0.150, 0.205, 0.285), (0.14, 0.32, 0.14)),
        ("ground_skid_and_corner_iron", (0.270, -0.190, 0.045), (0.22, -0.32, 0.10)),
    ],
    "cross_sections": [
        ("lock_staple_and_lid_vault", "X", 0.0),
        ("walls_floor_and_handle_loops", "Y", 0.0),
    ],
}

# Oak carcass: outer half-width / half-depth, wall underside, lid seam, board thickness.
HX, HY = 0.325, 0.195
Z_BASE, Z_SEAM = 0.022, 0.282
BOARD = 0.020

# Lid vault: a circular arc springing from the lid rails. ARC is shared by staves and ribs so their chords match.
SPRING, CROWN = 0.318, 0.472
RISE = CROWN - SPRING
LID_R = (HY**2 + RISE**2) / (2 * RISE)
LID_ZC = CROWN - LID_R
SPAN = math.asin(HY / LID_R)
ARC = [SPAN * (i / 7 - 1) for i in range(15)]

RIB_X, RIB_W = 0.150, 0.034

# `wear` across a flat bar, from one seated edge over the face to the other. It runs from -1 to 1 between the
# chamfers, so its size tells the shader how close any point of the face is to a rubbed edge.
STRIP = (0.0, -1.0, -1.0, 1.0, 1.0, 0.0)
GROOVE = (1.0, 1.0, 0.0)  # oak boards: dirty in the V-groove, clean on the face

# Linear texture scale of each surface in view. Oak detail runs along the grain, so the boards are packed short
# and wide: the width of a fibre needs the texels, its length does not.
OAK_ALONG, OAK_ACROSS = 0.7, 2.4
SHARE = {
    "chest_strapping": 1.2, "chest_escutcheon": 1.9, "chest_hasp": 1.9, "chest_padlock_body": 1.9, "chest_rivets": 1.6,
}


def start_mesh():
    """Empty BMesh carrying `wear`: 1 on a rubbed iron edge or deep in an oak groove, 0 on open faces."""
    bm = bmesh.new()
    bm.loops.layers.float.new("wear")
    return bm


def worn_face(bm, verts, wear):
    layer, grade = bm.loops.layers.float["wear"], dict(zip(verts, wear))
    for loop in bm.faces.new(verts).loops:
        loop[layer] = grade[loop.vert]


def stitch(bm, a, b, wear_a=None, wear_b=None):
    wear_a, wear_b = wear_a or [0.0] * len(a), wear_b or [0.0] * len(b)
    for j in range(len(a)):
        k = (j + 1) % len(a)
        worn_face(bm, (a[j], a[k], b[k], b[j]), (wear_a[j], wear_a[k], wear_b[k], wear_b[j]))


def loft(bm, rings, closed=False, wear=None):
    """Skin equal-length point rings; an open loft is capped at both ends. `wear` has one row per ring."""
    vs = [[bm.verts.new(p) for p in ring] for ring in rings]
    rows = list(zip(vs, wear or [None] * len(vs)))
    for (a, wear_a), (b, wear_b) in zip(rows, rows[1:] + rows[:1] if closed else rows[1:]):
        stitch(bm, a, b, wear_a, wear_b)
    if not closed:
        bm.faces.new(vs[0])
        bm.faces.new(vs[-1])


def inset(loop, d):
    """Offset a counter-clockwise (u, v) loop inward by d with mitred corners."""
    out = []
    for i, (u, v) in enumerate(loop):
        (pu, pv), (nu, nv) = loop[i - 1], loop[(i + 1) % len(loop)]
        a = Vector((pv - v, u - pu)).normalized()
        b = Vector((v - nv, nu - u)).normalized()
        m = (a + b) * (d / (1.0 + a.dot(b)))
        out.append((u + m.x, v + m.y))
    return out


def fill_pierced(bm, outer, hole, verts):
    loops = [[Vector((u, v, 0.0)) for u, v in loop] for loop in (outer, hole)]
    for tri in tessellate_polygon(loops):
        bm.faces.new([verts[i] for i in tri])


def slab(bm, to3d, outline, levels, hole=None, floor=None, wear=(0.0, 1.0, 1.0)):
    """Extrude a CCW outline through (height, inset) levels; a hole goes right through unless floor is given."""
    rings = [[bm.verts.new(to3d(u, v, w)) for u, v in inset(outline, d)] for w, d in levels]
    for i, (a, b) in enumerate(zip(rings, rings[1:])):
        stitch(bm, a, b, [wear[i]] * len(a), [wear[i + 1]] * len(b))
    if hole is None:
        bm.faces.new(rings[0])
        bm.faces.new(rings[-1])
        return
    (w0, d0), (w1, d1) = levels[0], levels[-1]
    rim = [bm.verts.new(to3d(u, v, w1)) for u, v in hole]
    base = [bm.verts.new(to3d(u, v, w0 if floor is None else floor)) for u, v in hole]
    stitch(bm, rim, base)
    fill_pierced(bm, inset(outline, d1), hole, rings[-1] + rim)
    if floor is None:
        fill_pierced(bm, inset(outline, d0), hole, rings[0] + base)
    else:
        bm.faces.new(rings[0])
        bm.faces.new(base)


def on_x(s):
    """(y, z, height above the oak) on the left (-1) or right (+1) side."""
    return lambda u, v, w: Vector((s * (HX + w), u, v))


def on_y(s):
    """(x, z, height above the oak) on the front (-1) or rear (+1)."""
    return lambda u, v, w: Vector((u, s * (HY + w), v))


def rect(u0, v0, u1, v1):
    return [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]


def mirrored(half):
    """Close a right-hand outline (bottom to top) into a symmetric CCW loop."""
    return half + [(-u, v) for u, v in reversed(half) if u > 0.0]


def keyhole(v, r, drop, neck, foot, steps=10):
    a = math.asin(neck / r)
    bow = [a + (math.tau - 2 * a) * i / steps for i in range(steps + 1)]
    return [(r * math.sin(t), v - r * math.cos(t)) for t in bow] + [(-foot, v - drop), (foot, v - drop)]


def lid_point(t, w):
    """(y, z) at angle t from vertical, w above the stave surface."""
    return ((LID_R + w) * math.sin(t), LID_ZC + (LID_R + w) * math.cos(t))


def strap(bm, x, stations, edge=0.0012):
    """Flat bar in the YZ plane. Stations are (seated yz, outer yz, width), so joggles never lift off the oak."""
    rings = []
    for seat, outer, width in stations:
        seat, outer = Vector((0.0, *seat)), Vector((0.0, *outer))
        lip = outer - (outer - seat).normalized() * edge
        h = width / 2
        section = ((-h, seat), (-h, lip), (edge - h, outer), (h - edge, outer), (h, lip), (h, seat))
        rings.append([p + Vector((x + u, 0.0, 0.0)) for u, p in section])
    loft(bm, rings, wear=[STRIP] * len(rings))


def band(bm, z0, z1, t=0.0045, edge=0.0012, r=0.007, front=1.0):
    """Continuous perimeter hoop bent round the carcass corners; front > 1 widens the rubbed edges there."""
    section = ((-0.002, z0), (t - edge, z0), (t, z0 + edge), (t, z1 - edge), (t - edge, z1), (-0.002, z1))
    rings, wear = [], []
    for q, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        for k in range(4):
            a = math.pi / 2 * (q + k / 3)
            n = Vector((math.cos(a), math.sin(a), 0.0))
            pivot = Vector((sx * (HX - r), sy * (HY - r), 0.0))
            rings.append([pivot + n * (r + w) + Vector((0.0, 0.0, z)) for w, z in section])
            wear.append([g * (front if sy < 0 else 1.0) for g in STRIP])
    loft(bm, rings, closed=True, wear=wear)


def corner_iron(bm, sx, sy, t=0.003, leg=0.036, edge=0.001, r=0.007):
    """Angle iron trapped under the hoops at one vertical corner."""
    end, seat = r - leg, r - 0.003
    bend = [((r + t) * math.sin(a), (r + t) * math.cos(a)) for a in (math.pi / 6 * k for k in range(4))]
    section = (
        [(end, seat), (end, r + t - edge), (end + edge, r + t)]
        + bend
        + [(r + t, end + edge), (r + t - edge, end), (seat, end), (seat, seat)]
    )
    wear = (0.0, -1.0, -1.0, 0.0, 0.95, 0.95, 0.0, 1.0, 1.0, 0.0, 0.0)  # both free edges and the bend itself
    rings = [[Vector((sx * (HX - r + a), sy * (HY - r + b), z)) for a, b in section] for z in (0.030, 0.275)]
    loft(bm, rings, wear=[wear] * 2)


def end_rib(bm, s, edge=0.0012):
    """L-section rib wrapping the lid edge: strap over the staves, flange down the gable."""
    frames = [(Vector((0.0, *lid_point(t, 0.0))), Vector((0.0, math.sin(t), math.cos(t))), 0.0050) for t in ARC]
    for i in (0, -1):
        frames[i] = (*frames[i][:2], 0.0035)
    tail = [(Vector((0.0, f * HY, 0.300)), Vector((0.0, f, 0.0)), 0.0030) for f in (-1.0, 1.0)]
    rings = []
    for p, n, h in (tail[0], *frames, tail[1]):
        section = (
            (-0.034, -0.0015), (-0.034, h - edge), (edge - 0.034, h), (h - edge, h), (h, h - edge),
            (h, -0.030), (-0.0035, -0.030), (-0.0035, -0.0015),
        )
        rings.append([p + n * w + Vector((s * (HX + u), 0.0, 0.0)) for u, w in section])
    loft(bm, rings, wear=[(0.0, -1.0, -1.0, 1.0, 1.0, -1.0, 0.0, 0.0)] * len(rings))


def tube(bm, pts, radii, normal, sides, wear, closed=False):
    """Round bar along a planar path; `normal` is the path-plane normal, so rings never twist."""
    normal = Vector(normal)
    last = len(pts) - 1
    rings = []
    for i, (p, r) in enumerate(zip(pts, radii)):
        ahead = pts[(i + 1) % len(pts)] if closed or i < last else p
        behind = pts[i - 1] if closed or i > 0 else p
        side = (ahead - behind).normalized().cross(normal)
        turns = [math.tau * k / sides for k in range(sides)]
        rings.append([p + (side * math.cos(a) + normal * math.sin(a)) * r for a in turns])
    loft(bm, rings, closed, [[w] * sides for w in wear])


def staple(bm, centre, out, across, leg, bend_r, wire_r, sides, steps=10, wear=0.85):
    """U-shaped bar: two legs joined by a half circle that bulges along `out`."""
    centre, out, across = Vector(centre), Vector(out), Vector(across)
    bend = [
        centre + (out * math.sin(t) - across * math.cos(t)) * bend_r
        for t in (math.pi * i / steps for i in range(steps + 1))
    ]
    pts = [bend[0] - out * leg, *bend, bend[-1] - out * leg]
    tube(bm, pts, [wire_r] * len(pts), out.cross(across), sides, [wear] * len(pts))


def barrel(bm, x, y, z, length, r, sides):
    """Three-knuckle hinge barrel along X."""
    h, k, g = length / 2, length / 6, 0.0012
    half = [(h, 0.70), (h - 0.0015, 1.0), (k + g, 1.0), (k, 0.80), (k - g, 1.0)]
    rows = [(-u, q) for u, q in half] + half[::-1]
    turns = [math.tau * i / sides for i in range(sides)]
    rings = [[Vector((x + u, y + r * q * math.cos(a), z + r * q * math.sin(a))) for a in turns] for u, q in rows]
    loft(bm, rings, wear=[[0.85 if q == 1.0 else 0.0] * sides for _, q in rows])


def rivet(bm, pos, normal, r=0.0066, h=0.0036, sides=7):
    """Domed head whose rim is sunk 2 mm into the part it fastens."""
    pos, n = Vector(pos), Vector(normal).normalized()
    t = n.orthogonal().normalized()
    b = n.cross(t)
    turns = [math.tau * i / sides for i in range(sides)]
    rim, crown = (
        [bm.verts.new(pos + n * w + (t * math.cos(a) + b * math.sin(a)) * q) for a in turns]
        for w, q in ((-0.002, r), (0.62 * h, 0.74 * r))
    )
    tip = bm.verts.new(pos + n * h)
    stitch(bm, rim, crown, [0.0] * sides, [0.8] * sides)
    bm.faces.new(rim)
    for i in range(sides):
        worn_face(bm, (crown[i], crown[(i + 1) % sides], tip), (0.8, 0.8, 1.0))


def finish(name, bm, mat, smooth=50.0):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return new_mesh_object(name, bm, mat, auto_smooth_deg=smooth)


def build_oak():
    long_grain, cross_grain = start_mesh(), start_mesh()
    face = [(-BOARD, 0.0), (-0.003, 0.0), (0.0, 0.003)]
    pitch = (Z_SEAM - Z_BASE) / 3
    end = HX - 0.002

    # Three boards per wall, lapped 1.2 mm so the V-grooves never open into the hollow interior.
    for i in range(3):
        z0 = Z_BASE + i * pitch - (0.0006 if i else 0.0)
        z1 = Z_BASE + (i + 1) * pitch + (0.0006 if i < 2 else 0.0)
        lock_bore = keyhole(0.1580, 0.0070, 0.0195, 0.0040, 0.0060) if i == 1 else None
        slab(long_grain, on_y(-1), rect(-end, z0, end, z1), face, lock_bore, wear=GROOVE)
        slab(long_grain, on_y(1), rect(-end, z0, end, z1), face, wear=GROOVE)
        for s in (-1, 1):
            slab(cross_grain, on_x(s), rect(-0.179, z0, 0.179, z1), face, wear=GROOVE)
    floor = [(0.0235, 0.0), (0.038, 0.0)]
    slab(long_grain, lambda u, v, w: Vector((u, v, w)), rect(-0.309, -0.179, 0.309, 0.179), floor, wear=GROOVE)

    # Lid rails, plus a dust lip fixed inside the body that rises into the closed lid.
    lip = [(-0.030, 0.0), (-0.0185, 0.0)]
    for s in (-1, 1):
        slab(long_grain, on_y(s), rect(-end, Z_SEAM - 0.0005, end, 0.322), face, wear=GROOVE)
        slab(long_grain, on_y(s), rect(-0.3065, 0.262, 0.3065, 0.297), lip, wear=GROOVE)
        slab(cross_grain, on_x(s), rect(-0.1665, 0.262, 0.1665, 0.297), lip, wear=GROOVE)

    # Flat-backed staves with chamfered long edges.
    groove = 0.0032
    for i in range(7):
        a, b = ARC[2 * i] - 0.0015, ARC[2 * i + 2] + 0.0015
        turn = groove / LID_R
        section = [
            lid_point(a, -groove), lid_point(a + turn, 0.0), lid_point(ARC[2 * i + 1], 0.0),
            lid_point(b - turn, 0.0), lid_point(b, -groove), lid_point(b, -0.016), lid_point(a, -0.016),
        ]
        loft(long_grain, [[Vector((x, y, z)) for y, z in section] for x in (-HX, HX)],
             wear=[(1.0, 0.0, 0.0, 0.0, 1.0, 1.0, 1.0)] * 2)

    # Two-board gables housed 3 mm into the staves and 4 mm into the rails.
    r = LID_R - 0.013

    def arch(t0, t1, n):
        return [(r * math.sin(t), LID_ZC + r * math.cos(t)) for t in (t0 + (t1 - t0) * i / n for i in range(n + 1))]

    foot = math.asin(0.179 / r)
    low, high = (math.acos((z - LID_ZC) / r) for z in (0.3686, 0.3674))
    lower = [(-0.179, Z_SEAM - 0.0005), (0.179, Z_SEAM - 0.0005), *arch(foot, low, 2), *arch(-low, -foot, 2)]
    gable = [(-0.0235, 0.0), (-0.0045, 0.0), (-0.0015, 0.003)]
    for s in (-1, 1):
        slab(cross_grain, on_x(s), lower, gable, wear=GROOVE)
        slab(cross_grain, on_x(s), arch(high, -high, 10), gable, wear=GROOVE)
    return long_grain, cross_grain


def build_strapping():
    bm = start_mesh()
    band(bm, 0.0215, 0.0555)
    band(bm, 0.2500, 0.2815)
    band(bm, 0.2825, 0.3140, front=1.5)  # hands lift the lid here

    # One strap per side: down the front, under the floor, up the rear to the hinge.
    drop = [
        ((0.193, 0.2805), (0.2040, 0.2805)), ((0.193, 0.2485), (0.2040, 0.2485)),
        ((0.193, 0.2415), (0.2000, 0.2415)), ((0.193, 0.0640), (0.2000, 0.0640)),
        ((0.193, 0.0570), (0.2040, 0.0570)), ((0.193, 0.0260), (0.2040, 0.0225)),
        ((0.1925, 0.0250), (0.1995, 0.0175)),
    ]
    leg = [((0.193, 0.2835), (0.2040, 0.2835)), ((0.193, 0.3170), (0.2037, 0.3170))]
    vault = [(lid_point(t, -0.0015), lid_point(t, 0.005)) for t in ARC[1:-1]]

    def to_front(stations):
        return [((-yi, zi), (-yo, zo)) for (yi, zi), (yo, zo) in stations]

    body_run = [(*st, RIB_W) for st in (*to_front(drop), *drop[::-1])]
    lid_run = [(*st, RIB_W) for st in (*to_front(leg), *vault, *leg[::-1])]
    for s in (-1, 1):
        strap(bm, s * RIB_X, body_run)
        strap(bm, s * RIB_X, lid_run)
        end_rib(bm, s)
        barrel(bm, s * RIB_X, 0.2045, Z_SEAM, 0.036, 0.0075, 9)
        for f in (-1, 1):
            corner_iron(bm, s, f)
        pad = [(0.026, 0.172), (0.036, 0.182), (0.036, 0.228), (0.026, 0.238)]
        slab(bm, on_x(s), mirrored(pad), [(-0.002, 0.0), (0.0038, 0.0), (0.0050, 0.0012)])
    return bm


def build_lock_plates():
    """The escutcheon, and the lid leaf with its hinged and slotted hasp."""
    plate, hasp = start_mesh(), start_mesh()
    shield = [
        (0.0, 0.1130), (0.0155, 0.1205), (0.0300, 0.1330), (0.0420, 0.1495),
        (0.0495, 0.1680), (0.0520, 0.1860), (0.0520, 0.2795),
    ]
    slab(plate, on_y(-1), mirrored(shield), [(-0.002, 0.0), (0.0050, 0.0), (0.0065, 0.0015)],
         keyhole(0.1580, 0.0058, 0.0180, 0.0028, 0.0046))
    leaf = [((-0.193, 0.2975), (-0.2035, 0.2975), 0.050), ((-0.193, 0.3170), (-0.2032, 0.3170), 0.050)]
    leaf += [
        (lid_point(t, -0.0015), lid_point(t, 0.0045), w)
        for t, w in ((ARC[1], 0.050), (-0.995, 0.046), (-0.880, 0.034), (-0.815, 0.014))
    ]
    strap(hasp, 0.0, leaf)
    barrel(hasp, 0.0, -0.2045, 0.2945, 0.054, 0.0058, 10)
    tongue = [(0.024 * math.sin(t), 0.2475 - 0.024 * math.cos(t)) for t in (math.pi / 14 * i for i in range(8))]
    slot = [(0.003, 0.2325), (0.005, 0.2345), (0.005, 0.2615), (0.003, 0.2635)]
    slab(hasp, on_y(-1), mirrored([*tongue, (0.024, 0.2945)]), [(0.0040, 0.0), (0.0100, 0.0), (0.0112, 0.0012)],
         mirrored(slot))
    return plate, hasp


def build_padlock_body():
    bm = start_mesh()
    belly = [(0.027 * math.sin(t), 0.1990 - 0.0272 * math.cos(t)) for t in (math.pi / 12 * i for i in range(7))]
    shoulder = [(0.021 + 0.006 * math.cos(t), 0.216 + 0.006 * math.sin(t)) for t in (math.pi / 6 * i for i in range(4))]
    # The cover plate is 1.3 mm smaller than the case all round, so the step between them reads as the seam.
    levels = [(0.0062, 0.0015), (0.0077, 0.0), (0.0206, 0.0), (0.0206, 0.0013), (0.0246, 0.0013), (0.0262, 0.0029)]
    slab(bm, on_y(-1), mirrored(belly + shoulder), levels, keyhole(0.1990, 0.0038, 0.0120, 0.0018, 0.0032),
         floor=0.0180, wear=(0.0, 0.0, 1.0, 0.0, 1.0, 1.0))
    return bm


def build_bars():
    """Drop rings with their loops, the lock staple and the padlock shackle."""
    bm = start_mesh()
    lean = math.radians(4.2)
    turns = [math.tau * i / 28 for i in range(28)]
    for s in (-1, 1):
        staple(bm, (s * 0.3425, 0.0, 0.205), (s, 0, 0), (0, 0, 1), 0.034, 0.012, 0.005, 8)
        # The ring hangs on the lower leg of its loop and leans back until it touches the oak.
        up = Vector((s * math.sin(lean), 0.0, math.cos(lean)))
        across = Vector((0.0, 1.0, 0.0))
        pts = [Vector((s * 0.3352, 0.0, 0.1585)) + (across * math.cos(a) + up * math.sin(a)) * 0.045 for a in turns]
        grip = [0.62 - 0.42 * math.sin(a) for a in turns]  # polished where a hand closes round it
        tube(bm, pts, [0.0065 - 0.0007 * math.sin(a) for a in turns], across.cross(up), 8, grip, closed=True)
    staple(bm, (0.0, -0.2165, 0.248), (0, -1, 0), (0, 0, 1), 0.034, 0.0095, 0.0032, 8, steps=8)
    staple(bm, (0.0, -0.2112, 0.2313), (0, 0, 1), (1, 0, 0), 0.0193, 0.0135, 0.0036, 8, wear=0.92)
    return bm


def build_rivets():
    bm = start_mesh()
    small = {"r": 0.0044, "h": 0.0026, "sides": 8}
    for s in (-1, 1):
        for i, t in enumerate(ARC[1::2]):
            y, z = lid_point(t, 0.005)
            normal = (0.0, math.sin(t), math.cos(t))
            rivet(bm, (s * RIB_X, y, z), normal)
            if i % 2 == 0:
                rivet(bm, (s * (HX - 0.016), y, z), normal)
        for t in (-0.90, 0.0, 0.90):
            rivet(bm, (s * (HX + 0.005), *lid_point(t, -0.015)), (s, 0, 0))
        rivet(bm, (s * RIB_X, -0.204, 0.300), (0, -1, 0))
        for f in (-1, 1):
            for z, y in ((0.0385, 0.204), (0.150, 0.200), (0.2645, 0.204)):
                rivet(bm, (s * RIB_X, f * y, z), (0, f, 0))
            for z in (0.0385, 0.2655, 0.2985):
                rivet(bm, (s * 0.296, f * 0.1995, z), (0, f, 0))
                rivet(bm, (s * 0.3295, f * 0.166, z), (s, 0, 0))
            for z in (0.181, 0.229):
                rivet(bm, (s * 0.330, f * 0.027, z), (s, 0, 0), **small)
        rivet(bm, (s * 0.043, -0.2015, 0.2705), (0, -1, 0), **small)
        rivet(bm, (s * 0.043, -0.2015, 0.1900), (0, -1, 0), **small)
        rivet(bm, (s * 0.0165, -0.2034, 0.3095), (0, -1, 0), **small)
    rivet(bm, (0.0, -0.2015, 0.1235), (0, -1, 0), **small)
    return bm


def season(bm, axis, rng):
    """Cut every loose board from a log of its own, so figure and shade change from board to board.

    `grain` holds a vertex's place in that log: the distance along it, then the offset from its heart.
    """
    log, shade = bm.verts.layers.float_vector.new("grain"), bm.verts.layers.float.new("tone")
    along = Vector((1.0 - axis, axis, 0.0))
    done = set()
    for seed in bm.verts:
        if seed in done:
            continue
        done.add(seed)
        board = [seed]
        for vert in board:  # grows while it is walked
            for edge in vert.link_edges:
                near = edge.other_vert(vert)
                if near not in done:
                    done.add(near)
                    board.append(near)
        centre = sum((v.co for v in board), Vector()) / len(board)
        if axis == 1:
            out = Vector((math.copysign(1.0, centre.x), 0.0, 0.0))
        elif centre.z < SPRING and abs(centre.y) > 0.1:
            out = Vector((0.0, math.copysign(1.0, centre.y), 0.0))
        else:
            out = Vector((0.0, centre.y, centre.z - LID_ZC)).normalized()
        # A heart straight behind the face draws cathedral arches; one well off to the side draws straight lines.
        heart = centre - out * rng.uniform(0.025, 0.060) + out.cross(along) * rng.uniform(-0.055, 0.055)
        flip, start, value = rng.choice((-1.0, 1.0)), rng.uniform(0.0, 40.0), rng.uniform(-1.0, 1.0)
        for vert in board:
            p = vert.co - heart
            vert[log] = (flip * p[axis] + start, p[1 - axis], p.z)
            vert[shade] = value


def add_node(nt, kind, inputs, **props):
    node = nt.nodes.new(kind)
    for key, value in props.items():
        setattr(node, key, value)
    for socket, value in inputs.items():
        if isinstance(value, bpy.types.NodeSocket):
            nt.links.new(value, node.inputs[socket])
        else:
            node.inputs[socket].default_value = value
    return node


def calc(nt, operation, *values):
    return add_node(nt, "ShaderNodeMath", dict(enumerate(values)), operation=operation).outputs[0]


def weighted(nt, base, *terms):
    """base + the sum of socket * weight."""
    for socket, weight in terms:
        base = calc(nt, "MULTIPLY_ADD", socket, weight, base)
    return base


def ease(nt, value, low, high):
    """Smoothstep from 0 at low to 1 at high; the soft shoulders keep edges from stair-stepping once baked."""
    return add_node(
        nt, "ShaderNodeMapRange", {"Value": value, "From Min": low, "From Max": high}, interpolation_type="SMOOTHSTEP",
    ).outputs["Result"]


def scaled(nt, vector, factor):
    return add_node(nt, "ShaderNodeVectorMath", {0: vector, 1: factor}, operation="MULTIPLY").outputs[0]


def streaks(nt, coords, cells_per_metre, detail=1.0):
    """0..1 noise with its own cell count per axis; a low count draws long fibres along that axis."""
    return add_node(
        nt, "ShaderNodeTexNoise", {"Vector": scaled(nt, coords, cells_per_metre), "Scale": 1.0, "Detail": detail}
    ).outputs["Fac"]


def attribute(nt, name, output="Fac"):
    return add_node(nt, "ShaderNodeAttribute", {}, attribute_name=name).outputs[output]


def openness(nt, distance, samples=16):
    """1 on open faces, falling towards 0 where another part stands within `distance`."""
    return add_node(nt, "ShaderNodeAmbientOcclusion", {"Distance": distance}, samples=samples).outputs["AO"]


def closeness(nt, point, spot, radius):
    """1 at `spot`, easing to 0 at `radius` from it."""
    gap = add_node(nt, "ShaderNodeVectorMath", {0: point, 1: spot}, operation="DISTANCE").outputs["Value"]
    return ease(nt, gap, radius, 0.0)


def drive(nt, bsdf, colour, rough, height, depth):
    bump = add_node(nt, "ShaderNodeBump", {"Height": height, "Strength": 1.0, "Distance": depth})
    for key, socket in (("Base Color", colour), ("Roughness", rough), ("Normal", bump.outputs["Normal"])):
        nt.links.new(socket, bsdf.inputs[key])


def aged_oak(name):
    """Ring-porous oak: growth rings round each board's own heart, open pores, fibres and ray flecks."""
    mat, nt, bsdf, _ = _init_mat(name)
    log = attribute(nt, "grain", "Vector")
    along, p, q = add_node(nt, "ShaderNodeSeparateXYZ", {0: log}).outputs
    radius = calc(nt, "SQRT", calc(nt, "MULTIPLY_ADD", p, p, calc(nt, "MULTIPLY", q, q)))
    sway = streaks(nt, log, (4.5, 20.0, 20.0))
    # The slope along the log closes the rings into arches; rings are 4.2 mm apart.
    ring = calc(nt, "FRACT", calc(nt, "DIVIDE", weighted(nt, radius, (along, 0.045), (sway, 0.014)), 0.0042))
    early = calc(nt, "MULTIPLY", ease(nt, ring, 0.0, 0.16), ease(nt, ring, 0.60, 0.24))
    late = calc(nt, "MULTIPLY", ease(nt, ring, 0.45, 0.88), ease(nt, ring, 1.0, 0.90))

    fibre = streaks(nt, log, (9.0, 520.0, 520.0))
    blotch = streaks(nt, log, (3.0, 14.0, 14.0), 2.0)
    # Pores: dashes of about 0.5 x 8 mm, crowded into the start of each ring.
    cell = add_node(nt, "ShaderNodeTexVoronoi", {"Vector": scaled(nt, log, (75.0, 850.0, 850.0)), "Scale": 1.0})
    pores = ease(nt, weighted(nt, 0.30, (cell.outputs["Distance"], 1.0), (early, -0.30)), 0.40, 0.18)
    turn = calc(nt, "MULTIPLY", calc(nt, "ARCTAN2", p, q), 0.06)
    polar = add_node(nt, "ShaderNodeCombineXYZ", {0: radius, 1: turn, 2: along}).outputs[0]
    rays = ease(nt, streaks(nt, polar, (75.0, 950.0, 55.0), 0.0), 0.66, 0.80)

    tone = weighted(
        nt, 0.105, (fibre, 0.55), (blotch, 0.40), (late, -0.17), (early, -0.07), (pores, -0.34), (rays, 0.13),
    )
    ramp = add_node(nt, "ShaderNodeValToRGB", {"Fac": tone})
    stops = ramp.color_ramp.elements
    stops[0].color = (0.045, 0.022, 0.010, 1.0)
    stops[1].position, stops[1].color = 0.85, (0.540, 0.375, 0.210, 1.0)
    stops.new(0.30).color = (0.155, 0.085, 0.038, 1.0)
    stops.new(0.52).color = (0.345, 0.212, 0.104, 1.0)
    shade = add_node(
        nt, "ShaderNodeVectorMath", {0: attribute(nt, "tone"), 1: (0.18, 0.16, 0.12), 2: (1.0, 1.0, 1.0)},
        operation="MULTIPLY_ADD",
    ).outputs[0]
    colour = scaled(nt, ramp.outputs["Color"], shade)

    # Dirt settles in the grooves, and wet iron stains the tannin in oak black along every fitting.
    stain = ease(nt, weighted(nt, -0.15, (openness(nt, 0.012), 1.0), (blotch, 0.30)), 0.93, 0.62)
    dirt = calc(nt, "MULTIPLY", ease(nt, attribute(nt, "wear"), 0.15, 0.90), 0.75)
    dirt = calc(nt, "MAXIMUM", dirt, calc(nt, "MULTIPLY", stain, 0.6))
    colour = _mix_color(nt, dirt, colour, (0.040, 0.030, 0.024))

    rough = weighted(nt, 0.66, (tone, -0.16), (pores, 0.10), (rays, -0.07), (dirt, 0.10))
    drive(nt, bsdf, colour, rough, weighted(nt, 1.0, (pores, -0.75), (early, -0.12), (fibre, -0.25)), 8e-5)
    return mat


def forged_iron(name, tone, polish, cell):
    """Dark forged iron of one even tone; its hammer blows, about `cell` wide, show in the normal map and sheen only.

    `polish` is how much the whole part is handled. At 0 only the lower corners of the chest and the lip of its lid
    are rubbed bright.
    """
    mat, nt, bsdf, _ = _init_mat(name)
    bsdf.inputs["Metallic"].default_value = 1.0
    co = add_node(nt, "ShaderNodeNewGeometry", {}).outputs["Position"]  # the wear below sits at fixed places
    drift = add_node(nt, "ShaderNodeTexNoise", {"Vector": co, "Scale": 30.0, "Detail": 1.0}).outputs["Color"]
    bent = add_node(nt, "ShaderNodeVectorMath", {0: drift, 1: (0.010,) * 3, 2: co}, operation="MULTIPLY_ADD").outputs[0]
    # Smooth F1 rounds the ridges where blows overlap. Keep its cells out of the colour: there they read as cowhide.
    reach = add_node(
        nt, "ShaderNodeTexVoronoi", {"Vector": bent, "Scale": 1.0 / cell, "Smoothness": 0.4}, feature="SMOOTH_F1",
    ).outputs["Distance"]
    grit, haze = streaks(nt, co, (380.0,) * 3, 2.0), streaks(nt, co, (11.0,) * 3, 4.0)

    clean = ease(nt, haze, 0.28, 0.72)
    # Scale survives only where nothing rubs it off: round the rivets and within a few millimetres of a lap.
    crust = ease(nt, weighted(nt, -0.04, (openness(nt, 0.008, samples=64), 1.0), (grit, 0.08)), 1.005, 0.90)

    # The chest is set down on its lower corners and opened by the front lip of the lid (long in X, shallow in Z).
    folded = add_node(nt, "ShaderNodeVectorMath", {0: co}, operation="ABSOLUTE").outputs[0]
    corners = closeness(nt, folded, (0.328, 0.198, 0.022), 0.12)
    lip = closeness(nt, scaled(nt, co, (0.2, 1.0, 2.0)), (0.0, -0.200, 0.565), 0.08)
    worn = calc(nt, "MAXIMUM", calc(nt, "MAXIMUM", corners, lip), polish)
    edge = calc(nt, "ABSOLUTE", attribute(nt, "wear"))
    # Adding `worn` before the threshold tapers the width of the rubbed edge, not just its brightness.
    rub = ease(nt, weighted(nt, -1.4, (edge, 1.0), (worn, 0.5), (grit, 0.3), (haze, 1.5)), 0.78, 1.02)
    rub = calc(nt, "MULTIPLY", rub, worn)

    colour = _mix_color(nt, clean, tuple(0.84 * c for c in tone), tone)
    colour = _mix_color(nt, calc(nt, "MULTIPLY", crust, 0.70), colour, (0.040, 0.036, 0.033))
    colour = _mix_color(nt, rub, colour, (0.560, 0.550, 0.530))
    rough = weighted(nt, 0.55, (reach, -0.08), (clean, -0.06), (crust, 0.10), (rub, -0.16), (grit, 0.12))
    rough = add_node(nt, "ShaderNodeClamp", {"Value": rough, "Min": 0.34, "Max": 0.72}).outputs[0]
    # Squared distance is a shallow dish; this depth leaves ridges 0.2-0.4 mm high between blows.
    height = calc(nt, "MULTIPLY_ADD", reach, reach, calc(nt, "MULTIPLY", grit, 0.03))
    drive(nt, bsdf, colour, rough, height, 0.10 * cell)
    return mat


def in_view(c, n):
    """Whether a face lies on the outside of the closed chest, not inside it or pressed against another part."""
    lid, radial = c.z > SPRING, Vector((0.0, c.y, c.z - LID_ZC))
    girth, side = radial.length - LID_R if lid else abs(c.y) - HY, abs(c.x) - HX
    if side > girth:
        out = Vector((math.copysign(1.0, c.x), 0.0, 0.0))
    else:
        out = radial.normalized() if lid else Vector((0.0, math.copysign(1.0, c.y), 0.0))
    return max(side, girth) > -0.0035 and n.dot(out) > -0.5


def texture_share(name, c, n):
    if name == "chest_bars":
        return 1.7
    if name.startswith("chest_skid"):
        return 1.3 if abs(n.z) < 0.5 else 0.15
    if name.startswith("chest_oak"):
        return 0.3  # the hollow inside and the joints
    return SHARE[name] if in_view(c, n) else 0.15


def lay_out_atlas(parts):
    """Spend the texture on the surfaces in view, then lock the layout.

    The shared unwrap gives the hollow inside and the backs of the straps as many texels as the oak in view,
    which left the boards with 1.5 mm texels.
    """
    for part in parts:
        clean_mesh(part)  # split n-gons first: faces created later would miss this layout
    unwrap_prop_uvs(parts)

    def corners(mesh, face):
        return [mesh.uv_layers["UVMap"].uv[i].vector.copy() for i in face.loop_indices]

    uv_area = area = 0.0
    for part in parts:
        for face in part.data.polygons:
            ring = corners(part.data, face)
            uv_area += abs(sum(a.cross(b) for a, b in zip(ring, ring[1:] + ring[:1]))) / 2
            area += face.area
    per_metre = math.sqrt(uv_area / area)

    boards = []
    for part in parts:
        mesh, uv = part.data, part.data.uv_layers["UVMap"].uv
        axis = {"chest_oak_boards_long": 0, "chest_oak_boards_cross": 1}.get(part.name)
        for face in mesh.polygons:
            c, n = face.center, face.normal
            if axis is None or abs(n[axis]) > 0.5 or not in_view(c, n):
                share = texture_share(part.name, c, n)
                for i in face.loop_indices:
                    uv[i].vector *= share
                continue
            boards.append((face.area, mesh, face))
            lid = axis == 0 and c.z > SPRING
            turn = 1.0 if lid or (n.x if axis else -n.y) > 0.0 else -1.0  # keeps every island unmirrored
            for i in face.loop_indices:
                p = mesh.vertices[mesh.loops[i].vertex_index].co
                girth = LID_R * math.atan2(p.y, p.z - LID_ZC) if lid else p.z
                uv[i].vector = Vector((turn * p[axis] * OAK_ALONG, girth * OAK_ACROSS)) * per_metre

    tools = bpy.context.scene.tool_settings
    sync, tools.use_uv_select_sync = tools.use_uv_select_sync, True
    bpy.ops.object.select_all(action="DESELECT")
    for part in parts:
        part.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    # 6 px of padding at 2048; quarter turns only, so the grain stays parallel to the texel rows.
    bpy.ops.uv.pack_islands(rotate=True, rotate_method="CARDINAL", margin_method="FRACTION", margin=0.003)
    bpy.ops.object.mode_set(mode="OBJECT")
    tools.use_uv_select_sync = sync
    for part in parts:  # Edit Mode skips hidden faces, so the pipeline's own unwrap leaves this layout alone
        part.data.polygons.foreach_set("hide", [True] * len(part.data.polygons))

    # All islands share one pack scale, so the largest board tells whether the fibres resolve.
    _, mesh, face = max(boards, key=lambda item: item[0])
    ring, points = corners(mesh, face), [mesh.vertices[v].co for v in face.vertices]
    across = max((ring[k] - ring[k - 1]).length / (points[k] - points[k - 1]).length for k in range(len(ring)))
    texel = 1000.0 / (across * PROP_META["tex_res"])
    assert texel < 0.60, f"1 mm oak fibres need crisp texels across the grain, got {texel:.3f} mm per texel"


def build() -> dict:
    oak = aged_oak("chest_oak")
    strap_iron = forged_iron("chest_strap_iron", (0.155, 0.157, 0.162), polish=0.0, cell=0.018)
    plate_iron = forged_iron("chest_plate_iron", (0.078, 0.080, 0.085), polish=0.0, cell=0.015)
    worn_iron = forged_iron("chest_worn_iron", (0.217, 0.210, 0.200), polish=1.0, cell=0.011)
    lock_iron = forged_iron("chest_lock_iron", (0.164, 0.140, 0.115), polish=0.9, cell=0.012)

    rng = random.Random(11)
    long_grain, cross_grain = build_oak()
    season(long_grain, 0, rng)
    season(cross_grain, 1, rng)
    escutcheon, hasp = build_lock_plates()
    objects = [
        finish("chest_oak_boards_long", long_grain, oak),
        finish("chest_oak_boards_cross", cross_grain, oak),
        finish("chest_strapping", build_strapping(), strap_iron),
        finish("chest_escutcheon", escutcheon, plate_iron),
        finish("chest_hasp", hasp, worn_iron),
        finish("chest_padlock_body", build_padlock_body(), lock_iron),
        finish("chest_bars", build_bars(), worn_iron, smooth=80.0),
        finish("chest_rivets", build_rivets(), worn_iron, smooth=80.0),
    ]
    for s in (-1, 1):
        skid = make_beveled_box(
            f"chest_skid_{'l' if s < 0 else 'r'}", (0.050, 0.372, 0.030), center=(s * 0.240, 0.0, 0.015),
            bevel=0.004, segments=1, mat=oak,
        )
        bm = bmesh.new()
        bm.from_mesh(skid.data)
        season(bm, 1, rng)
        bm.to_mesh(skid.data)
        bm.free()
        objects.append(skid)
    lay_out_atlas(objects)
    return {"objects": objects, "glass_objects": []}
