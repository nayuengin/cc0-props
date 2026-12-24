"""Vintage portable cassette radio - original procedural geometry, CC0 1.0.

Units are metres. The front faces -Y, the feet rest on z = 0 and the cabinet is
centred on x = 0. Everything visible is modelled: the bezel perforations, deck
window, dial recess and key slot are real openings with wall thickness.
"""
import math
import os
import sys

import bmesh
from mathutils import Vector

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from pipeline.craft_lib import new_mesh_object  # noqa: E402
from pipeline.pbr_materials import (  # noqa: E402
    mat_fabric,
    mat_glass,
    mat_metal,
    mat_paper,
    mat_plastic,
    mat_rubber,
)

PROP_META = {
    "id": "vintage-cassette-radio",
    "name_ja": "レトロ・ラジカセ（ポータブルカセットラジオ）",
    "name_en": "Vintage Portable Cassette Radio",
    "category": "electronics",
    "budget_tier": "medium",
    "tex_res": 1024,
    "tags": [
        "ラジカセ", "カセットラジオ", "カセットテープ", "ラジオ", "レトロ", "昭和", "家電",
        "オーディオ", "スピーカー", "アンテナ",
        "boombox", "cassette radio", "cassette player", "portable stereo", "radio",
        "retro", "vintage", "80s", "electronics", "speaker",
    ],
    "description_ja": (
        "ブラシ仕上げの銀色パネルと、つや消しチャコールの筐体を組み合わせた、1980年代風の"
        "ポータブルカセットラジオです。左右のスピーカーは穴あきリングの奥にコーンが沈み、"
        "カセット扉の窓からは2つのリールが見えます。オレンジの指針が付いた選局目盛り、"
        "ピアノ式の操作キー6個、ローレット加工のつまみ2個、上面の金具を軸に倒せる金属ハンドル、"
        "角の回転台座に付いた伸縮アンテナを、すべて立体で作っています。"
    ),
    "description_en": (
        "A 1980s-style portable cassette radio with a brushed-silver baffle set in a matte-charcoal "
        "cabinet. Recessed driver cones sit behind perforated speaker bezels, the deck window shows "
        "both tape reels, and the tuning scale carries an orange needle. Six piano-style transport "
        "keys, two knurled knobs, a folding metal carry handle on hinge lugs and a telescopic chrome "
        "antenna on a corner swivel are all modelled as real geometry."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("cassette_window_and_keys", (0.000, -0.048, 0.074), (0.055, -0.200, 0.065)),
        ("perforated_bezel_cone", (0.1365, -0.050, 0.0775), (-0.070, -0.160, 0.050)),
        ("handle_hinge_antenna_swivel", (-0.165, 0.015, 0.200), (-0.085, -0.125, 0.085)),
        ("rubber_foot_ground_contact", (-0.165, -0.046, 0.014), (-0.090, -0.150, 0.030)),
    ],
    "cross_sections": [
        ("deck_dial_keys_section", "X", 0.0110),
        ("speaker_driver_section", "Z", 0.0830),
    ],
}

# Cabinet
HW = 0.2100
ZB, ZT = 0.0080, 0.1900
ZC, HH = (ZB + ZT) / 2.0, (ZT - ZB) / 2.0
CORNER = 0.0100
Y_LIP = -0.0500       # front rim of the cabinet
Y_FACE = -0.0484      # baffle and control panel sit 1.6 mm behind the rim
Y_LEDGE = -0.0448     # rabbet shoulder that carries both panels
Y_PANEL_BACK = Y_LEDGE + 0.0001
Y_BACK = 0.0620
Z_SPLIT = 0.1420      # joint between the speaker baffle and the control panel

# Front layout
SPK_X, SPK_Z = 0.1365, 0.0775
SPK_SEG = 36
SPK_HOLES = 16
# Perforation outline as (tangential, radial) offsets: a slot with clipped ends
PERFORATION = ((0.0060, 0.0), (0.0037, 0.0029), (-0.0037, 0.0029),
               (-0.0060, 0.0), (-0.0037, -0.0029), (0.0037, -0.0029))
DECK_Z = 0.0930
HUB_X, HUB_Z = 0.02125, 0.0945
KEY_Z = 0.0320
CTRL_Z = 0.1645
KNOB_X = 0.1765

# Handle hinge axis and antenna axis
PIVOT_X, PIVOT_Y, PIVOT_Z = 0.1500, -0.0060, 0.1990
ANT_Y, ANT_Z = 0.0455, 0.1985


# ---------------------------------------------------------------- 2D outlines
def rect(u0, u1, v0, v1):
    return [(u1, v1), (u0, v1), (u0, v0), (u1, v0)]


def rrect(hu, hv, radius, cu=0.0, cv=0.0, seg=2):
    """Counter-clockwise rounded rectangle."""
    pts = []
    for su, sv, start in ((1, 1, 0.0), (-1, 1, 90.0), (-1, -1, 180.0), (1, -1, 270.0)):
        for i in range(seg + 1):
            a = math.radians(start + 90.0 * i / seg)
            pts.append((cu + su * (hu - radius) + radius * math.cos(a),
                        cv + sv * (hv - radius) + radius * math.sin(a)))
    return pts


def circle(radius, count, cu=0.0, cv=0.0, phase=0.0):
    return [(cu + radius * math.cos(phase + math.tau * i / count),
             cv + radius * math.sin(phase + math.tau * i / count)) for i in range(count)]


def offset_loop(pts, distance):
    """Grow (positive) or shrink (negative) a counter-clockwise loop with mitred corners."""
    out = []
    count = len(pts)
    for i in range(count):
        p0, p1, p2 = Vector(pts[i - 1]), Vector(pts[i]), Vector(pts[(i + 1) % count])
        e1, e2 = (p1 - p0).normalized(), (p2 - p1).normalized()
        n1, n2 = Vector((e1.y, -e1.x)), Vector((e2.y, -e2.x))
        q = p1 + (n1 + n2) * (distance / (1.0 + n1.dot(n2)))
        out.append((q.x, q.y))
    return out


# --------------------------------------------------------------- bmesh helpers
def verts_xz(bm, pts, y):
    return [bm.verts.new((x, y, z)) for x, z in pts]


def bridge(bm, a, b):
    count = len(a)
    for i in range(count):
        j = (i + 1) % count
        bm.faces.new((a[i], a[j], b[j], b[i]))


def fill(bm, loops, normal):
    """Triangulate a planar region: the first loop is the outline, the rest are holes."""
    if len(loops) == 1:
        bm.faces.new(loops[0])
        return
    edges = []
    for loop in loops:
        for i, vert in enumerate(loop):
            pair = (vert, loop[(i + 1) % len(loop)])
            edges.append(bm.edges.get(pair) or bm.edges.new(pair))
    bmesh.ops.triangle_fill(bm, use_beauty=True, use_dissolve=False, edges=edges, normal=normal)


def finish(name, bm, mat, smooth=35.0, ref=None):
    """Orient the faces and create the object; `ref` is the facing side of an open surface."""
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if ref is not None:
        bm.normal_update()
        flux = sum((f.normal * f.calc_area() for f in bm.faces), Vector())
        if flux.dot(Vector(ref)) < 0.0:
            bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth, weighted_normal=True)


def paint(obj, mat, predicate):
    """Assign a second material to the polygons selected by predicate(centre, normal)."""
    obj.data.materials.append(mat)
    slot = len(obj.data.materials) - 1
    for poly in obj.data.polygons:
        if predicate(poly.center, poly.normal):
            poly.material_index = slot


def plate(name, outline, holes, y_front, y_back, mat, chamfer=0.0, hole_chamfers=None, smooth=35.0):
    """Closed plate with real openings; chamfers break the edges on the y_front side."""
    bm = bmesh.new()
    into = 1.0 if y_back > y_front else -1.0
    chamfers = [chamfer] + list(hole_chamfers or [0.0] * len(holes))
    fronts, backs = [], []
    for index, (pts, cut) in enumerate(zip([outline, *holes], chamfers)):
        back = verts_xz(bm, pts, y_back)
        if cut > 0.0:
            front = verts_xz(bm, offset_loop(pts, -cut if index == 0 else cut), y_front)
            edge = verts_xz(bm, pts, y_front + into * cut)
            bridge(bm, front, edge)
            bridge(bm, edge, back)
        else:
            front = verts_xz(bm, pts, y_front)
            bridge(bm, front, back)
        fronts.append(front)
        backs.append(back)
    fill(bm, fronts, (0.0, -into, 0.0))
    fill(bm, backs, (0.0, into, 0.0))
    return finish(name, bm, mat, smooth)


def add_prism_x(bm, profile, x0, x1):
    """Closed prism along X from a (y, z) profile."""
    a = [bm.verts.new((x0, y, z)) for y, z in profile]
    b = [bm.verts.new((x1, y, z)) for y, z in profile]
    bridge(bm, a, b)
    bm.faces.new(a)
    bm.faces.new(b)


def boxes(name, specs, mat):
    """Closed boxes given as (x0, x1, y0, y1, z0, z1), merged into one object."""
    bm = bmesh.new()
    for x0, x1, y0, y1, z0, z1 in specs:
        add_prism_x(bm, [(y0, z0), (y1, z0), (y1, z1), (y0, z1)], x0, x1)
    return finish(name, bm, mat)


def tray(name, bounds, y_front, y_back, wall, floor_t, mat):
    """Open-fronted box with real wall and floor thickness."""
    x0, x1, z0, z1 = bounds
    bm = bmesh.new()
    rim_out = verts_xz(bm, rect(x0, x1, z0, z1), y_front)
    back = verts_xz(bm, rect(x0, x1, z0, z1), y_back)
    inner = rect(x0 + wall, x1 - wall, z0 + wall, z1 - wall)
    rim_in = verts_xz(bm, inner, y_front)
    floor = verts_xz(bm, inner, y_back - floor_t)
    bridge(bm, rim_out, back)
    bridge(bm, rim_out, rim_in)
    bridge(bm, rim_in, floor)
    bm.faces.new(back)
    bm.faces.new(floor)
    return finish(name, bm, mat)


def revolve(name, profile, origin, axis, segs, mat, smooth=40.0, caps=(True, True), ref=None):
    """Turn a (radius, distance along axis) profile; a zero radius closes to a pole."""
    axis = Vector(axis).normalized()
    seed = Vector((0.0, 0.0, 1.0)) if abs(axis.x) > 0.5 else Vector((1.0, 0.0, 0.0))
    u = (seed - axis * seed.dot(axis)).normalized()   # same vertex phase as circle() in XZ
    v = axis.cross(u)
    bm = bmesh.new()
    rings = []
    for radius, t in profile:
        centre = Vector(origin) + axis * t
        if radius <= 0.0:
            rings.append([bm.verts.new(centre)])
        else:
            rings.append([bm.verts.new(centre + u * a + v * b) for a, b in circle(radius, segs)])
    for a, b in zip(rings, rings[1:]):
        if len(b) == 1:
            for i in range(segs):
                bm.faces.new((a[i], a[(i + 1) % segs], b[0]))
        else:
            bridge(bm, a, b)
    if caps[0]:
        bm.faces.new(rings[0])
    if caps[1] and len(rings[-1]) > 1:
        bm.faces.new(rings[-1])
    return finish(name, bm, mat, smooth, ref)


def sweep_xz(name, stations, y, segs, mat, smooth=60.0, caps=True):
    """Oval bar along a path in the XZ plane; stations are (x, z, half_xz, half_y)."""
    bm = bmesh.new()
    rings = []
    last = len(stations) - 1
    for i, (x, z, half_in, half_y) in enumerate(stations):
        before, after = stations[max(i - 1, 0)], stations[min(i + 1, last)]
        tangent = Vector((after[0] - before[0], after[1] - before[1])).normalized()
        rings.append([
            bm.verts.new((x - tangent.y * half_in * a, y + half_y * b, z + tangent.x * half_in * a))
            for a, b in circle(1.0, segs)
        ])
    for a, b in zip(rings, rings[1:]):
        bridge(bm, a, b)
    if caps:
        bm.faces.new(rings[0])
        bm.faces.new(rings[-1])
    return finish(name, bm, mat, smooth)


def decals(name, polygons, mat):
    """Thin printed marks; each polygon is wound counter-clockwise towards the viewer."""
    bm = bmesh.new()
    for pts in polygons:
        bm.faces.new([bm.verts.new(p) for p in pts])
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=35.0, weighted_normal=False)


# ------------------------------------------------------------------ materials
def make_materials():
    return {
        "shell": mat_plastic("radio_shell_charcoal", color=(0.050, 0.052, 0.057), roughness=0.54, seed=1.0),
        "panel": mat_plastic("radio_panel_charcoal", color=(0.026, 0.027, 0.030), roughness=0.40, seed=2.0),
        "black": mat_plastic("radio_recess_black", color=(0.012, 0.012, 0.013), roughness=0.62, seed=3.0),
        "silver": mat_metal("radio_brushed_silver", kind="aluminum", roughness=0.34, wear=0.10, seed=4.0),
        "brushed": mat_metal("radio_baffle_brushed", kind="brushed_steel", color=(0.68, 0.685, 0.69),
                             roughness=0.33, wear=0.04, seed=17.0),
        "gunmetal": mat_metal("radio_bezel_gunmetal", kind="brushed_steel", color=(0.27, 0.28, 0.30),
                              roughness=0.40, wear=0.08, seed=5.0),
        "chrome": mat_metal("radio_chrome", kind="chrome", wear=0.06, seed=6.0),
        "steel": mat_metal("radio_handle_steel", kind="brushed_steel", roughness=0.28, wear=0.12, seed=7.0),
        "rubber": mat_rubber("radio_rubber", color=(0.030, 0.031, 0.033), seed=8.0),
        "cone": mat_paper("radio_cone_paper", color=(0.085, 0.082, 0.078), seed=9.0),
        "cloth": mat_fabric("radio_acoustic_cloth", color=(0.010, 0.010, 0.011), weave="linen", seed=10.0),
        "ivory": mat_plastic("radio_ivory", color=(0.82, 0.77, 0.64), roughness=0.46, seed=11.0),
        "white": mat_plastic("radio_hub_white", color=(0.86, 0.85, 0.81), roughness=0.40, seed=12.0),
        "tape": mat_plastic("radio_tape_brown", color=(0.095, 0.048, 0.028), roughness=0.30, seed=13.0),
        "orange": mat_plastic("radio_accent_orange", color=(0.90, 0.21, 0.025), roughness=0.38, seed=14.0),
        "red": mat_plastic("radio_record_red", color=(0.66, 0.030, 0.022), roughness=0.36, seed=15.0),
        "ink": mat_plastic("radio_print_ink", color=(0.030, 0.030, 0.034), roughness=0.55, seed=16.0),
        "glass": mat_glass("radio_window_clear", color=(0.16, 0.18, 0.18), roughness=0.05, alpha=0.10),
    }


# --------------------------------------------------------------------- cabinet
def build_cabinet(m):
    bm = bmesh.new()

    def ring(inset, y, seg=6):
        return verts_xz(bm, rrect(HW - inset, HH - inset, CORNER - inset, 0.0, ZC, seg), y)

    cavity_front = ring(0.0042, Y_LEDGE, 2)
    cavity_back = ring(0.0042, Y_BACK - 0.0040, 2)
    skin = [
        ring(0.0024, Y_LEDGE), ring(0.0024, Y_LIP), ring(0.0, Y_LIP + 0.0014),
        ring(0.0, 0.0055), ring(0.0012, 0.0062),   # moulded seam between the cabinet halves
        ring(0.0012, 0.0560), ring(0.0030, 0.0603), ring(0.0070, Y_BACK),
    ]
    fill(bm, [skin[0], cavity_front], (0.0, -1.0, 0.0))
    bridge(bm, cavity_front, cavity_back)
    bm.faces.new(cavity_back)
    for a, b in zip(skin, skin[1:]):
        bridge(bm, a, b)
    hatch_rim = verts_xz(bm, rect(-0.0800, 0.0800, 0.0280, 0.0860), Y_BACK)
    hatch_floor = verts_xz(bm, rect(-0.0800, 0.0800, 0.0280, 0.0860), Y_BACK - 0.0022)
    fill(bm, [skin[-1], hatch_rim], (0.0, 1.0, 0.0))
    bridge(bm, hatch_rim, hatch_floor)
    bm.faces.new(hatch_floor)
    objs = [finish("radio_cabinet", bm, m["shell"], smooth=50.0)]

    for sx in (-1, 1):
        for y in (-0.0395, 0.0470):
            bm = bmesh.new()
            rings = [
                [bm.verts.new((u, v, z)) for u, v in rrect(0.0140 - d, 0.0082 - d, 0.0034, sx * 0.1790, y, 1)]
                for d, z in ((0.0, 0.0108), (0.0014, 0.0))
            ]
            for a, b in zip(rings, rings[1:]):
                bridge(bm, a, b)
            bm.faces.new(rings[-1])
            objs.append(finish("radio_foot", bm, m["rubber"], ref=(0.0, 0.0, -1.0)))

    # Battery hatch with a ribbed thumb latch, spec plate and cabinet screws
    objs.append(plate("radio_battery_hatch", rect(-0.0793, 0.0793, 0.0287, 0.0853), [],
                      Y_BACK + 0.0004, Y_BACK - 0.0024, m["shell"], chamfer=0.0008))
    objs.append(boxes("radio_hatch_latch", [
        (-0.0120, 0.0120, Y_BACK, Y_BACK + 0.0014, z, z + 0.0016) for z in (0.0735, 0.0768, 0.0801)
    ], m["shell"]))
    objs.append(boxes("radio_spec_plate", [
        (-0.0360, 0.0360, Y_BACK - 0.0004, Y_BACK + 0.0006, 0.1120, 0.1400)
    ], m["silver"]))
    y_print = Y_BACK + 0.0009
    objs.append(decals("radio_spec_print", [
        [(x1, y_print, z), (x0, y_print, z), (x0, y_print, z + 0.0014), (x1, y_print, z + 0.0014)]
        for x0, x1, z in ((-0.0320, 0.0080, 0.1346), (-0.0320, 0.0320, 0.1298),
                          (-0.0320, 0.0320, 0.1258), (-0.0320, 0.0200, 0.1218), (-0.0320, 0.0260, 0.1178))
    ], m["ink"]))
    for sx in (-1, 1):
        for z in (0.0260, 0.1700):
            objs.append(revolve("radio_cabinet_screw", [(0.0038, -0.0004), (0.0030, 0.0012)],
                                (sx * 0.1860, Y_BACK, z), (0.0, 1.0, 0.0), 8, m["steel"], smooth=50.0,
                                caps=(False, True), ref=(0.0, 1.0, 0.0)))
    return objs


# --------------------------------------------------------------- front panels
def build_panels(m):
    hw, zb, zt, r = HW - 0.0014, ZB + 0.0014, ZT - 0.0014, CORNER - 0.0014

    def corner(cx, cz, start):
        return [(cx + r * math.cos(math.radians(start + 30.0 * i)),
                 cz + r * math.sin(math.radians(start + 30.0 * i))) for i in range(4)]

    baffle = [(hw, Z_SPLIT - 0.0003), (-hw, Z_SPLIT - 0.0003),
              *corner(-(hw - r), zb + r, 180.0), *corner(hw - r, zb + r, 270.0)]
    control = [*corner(hw - r, zt - r, 0.0), *corner(-(hw - r), zt - r, 90.0),
               (-hw, Z_SPLIT + 0.0003), (hw, Z_SPLIT + 0.0003)]
    speaker_holes = [circle(0.0562, 10, sx * SPK_X, SPK_Z) for sx in (-1, 1)]
    deck_hole = rrect(0.0620, 0.0405, 0.0046, 0.0, DECK_Z, 1)
    key_hole = rrect(0.0665, 0.0130, 0.0020, 0.0, KEY_Z, 1)
    dial_hole = rrect(0.1150, 0.0155, 0.0025, 0.0, CTRL_Z, 1)
    return [
        plate("radio_baffle", baffle, [*speaker_holes, deck_hole, key_hole], Y_FACE, Y_PANEL_BACK,
              m["brushed"], hole_chamfers=[0.0, 0.0, 0.0008, 0.0007]),
        plate("radio_control_panel", control, [dial_hole], Y_FACE, Y_PANEL_BACK,
              m["panel"], hole_chamfers=[0.0009]),
    ]


# -------------------------------------------------------------------- speakers
def build_speaker(m, side):
    cx, cz = side * SPK_X, SPK_Z
    y_top, y_base = Y_FACE - 0.0058, Y_FACE + 0.0005
    tag = "l" if side < 0 else "r"
    bm = bmesh.new()

    def ring(radius, y):
        return verts_xz(bm, circle(radius, SPK_SEG, cx, cz), y)

    foot, crest = ring(0.0590, y_base), ring(0.0568, y_top)
    bore_top, bore_low = ring(0.0402, y_top), ring(0.0390, y_base)
    hole_tops = []
    for i in range(SPK_HOLES):
        a = math.tau * (i + 0.5) / SPK_HOLES
        mid = Vector((cx + 0.0485 * math.cos(a), cz + 0.0485 * math.sin(a)))
        radial, tangent = Vector((math.cos(a), math.sin(a))), Vector((-math.sin(a), math.cos(a)))
        outline = []
        for t, s in PERFORATION:
            q = mid + tangent * t + radial * s
            outline.append((q.x, q.y))
        top = verts_xz(bm, outline, y_top)
        bridge(bm, top, verts_xz(bm, outline, y_base - 0.0010))
        hole_tops.append(top)
    bridge(bm, foot, crest)
    fill(bm, [crest, bore_top, *hole_tops], (0.0, -1.0, 0.0))
    bridge(bm, bore_top, bore_low)
    bezel = finish("radio_speaker_bezel_" + tag, bm, m["gunmetal"], ref=(0.0, -1.0, 0.0))
    paint(bezel, m["chrome"],
          lambda c, n: abs(n.y) < 0.9 and math.hypot(c.x - cx, c.z - cz) > 0.0565)
    paint(bezel, m["panel"],
          lambda c, n: abs(n.y) < 0.9 and math.hypot(c.x - cx, c.z - cz) < 0.0405)

    origin, axis = (cx, 0.0, cz), (0.0, 1.0, 0.0)
    front = {"caps": (False, False), "ref": (0.0, -1.0, 0.0)}
    return [
        bezel,
        revolve("radio_bezel_cloth_" + tag, [(0.0575, y_base - 0.0010), (0.0385, y_base - 0.0010)],
                origin, axis, 16, m["cloth"], **front),
        revolve("radio_speaker_surround_" + tag,
                [(0.0400, -0.0474), (0.0361, -0.0504), (0.0324, -0.0460)],
                origin, axis, SPK_SEG, m["rubber"], smooth=89.0, **front),
        revolve("radio_speaker_cone_" + tag,
                [(0.0124, -0.0278), (0.0356, -0.0454), (0.0124, -0.0296), (0.0, -0.0296)],
                origin, axis, 18, m["cone"], caps=(True, False)),
        revolve("radio_speaker_dust_cap_" + tag, [(0.0136, -0.0298), (0.0096, -0.0344), (0.0, -0.0364)],
                origin, axis, 16, m["silver"], smooth=60.0, **front),
        revolve("radio_speaker_magnet_" + tag, [(0.0200, -0.0300), (0.0200, -0.0130)],
                origin, axis, 8, m["steel"], smooth=50.0),
    ]


# --------------------------------------------------------------- cassette deck
def build_deck(m):
    objs = [
        # The well rim overlaps the back of the door, so the closed door rests on it
        tray("radio_deck_well", (-0.0650, 0.0650, 0.0495, 0.1365), Y_PANEL_BACK - 0.0002, -0.0280,
             0.0050, 0.0021, m["black"]),
        plate("radio_deck_door", rrect(0.0614, 0.0399, 0.0043, 0.0, DECK_Z, 1),
              [rrect(0.0450, 0.0205, 0.0030, 0.0, HUB_Z, 1)], -0.0476, -0.0444, m["panel"],
              chamfer=0.0009, hole_chamfers=[0.0012]),
    ]

    slot = []
    for sx, start in ((1, -90.0), (-1, 90.0)):
        for i in range(8):
            a = math.radians(start + 180.0 * i / 7)
            slot.append((sx * 0.0220 + 0.0118 * math.cos(a), HUB_Z + 0.0118 * math.sin(a)))
    shell = rect(-0.0506, 0.0506, DECK_Z - 0.0319, DECK_Z + 0.0319)
    objs.append(plate("radio_cassette_front", shell, [slot], -0.0425, -0.0396, m["ivory"]))
    objs.append(plate("radio_cassette_back", shell, [], -0.0328, -0.0299, m["black"]))
    objs.append(decals("radio_cassette_stripe_orange", [
        [(-0.0440, -0.0427, z0), (0.0440, -0.0427, z0), (0.0440, -0.0427, z1), (-0.0440, -0.0427, z1)]
        for z0, z1 in ((0.1085, 0.1112), (0.0770, 0.0797))
    ], m["orange"]))
    objs.append(decals("radio_cassette_stripe_brown", [
        [(-0.0440, -0.0427, z0), (0.0440, -0.0427, z0), (0.0440, -0.0427, z1), (-0.0440, -0.0427, z1)]
        for z0, z1 in ((0.1122, 0.1136), (0.0748, 0.0762))
    ], m["tape"]))

    for tag, cx, pack in (("l", -HUB_X, 0.0205), ("r", HUB_X, 0.0128)):
        origin, axis = (cx, 0.0, HUB_Z), (0.0, 1.0, 0.0)
        objs.append(revolve("radio_tape_pack_" + tag,
                            [(0.0070, -0.0391), (pack, -0.0391), (pack, -0.0327)],
                            origin, axis, 16, m["tape"], caps=(False, False), ref=(0.0, -1.0, 0.0)))
        bm = bmesh.new()
        rim = verts_xz(bm, circle(0.0088, 16, cx, HUB_Z), -0.0396)
        # Six drive teeth point inwards, as on a real cassette hub
        teeth = []
        for i in range(6):
            a = math.tau * i / 6 + 0.25
            for da, r in ((-0.36, 0.0060), (0.0, 0.0040)):
                teeth.append((cx + r * math.cos(a + da), HUB_Z + r * math.sin(a + da)))
        inner = verts_xz(bm, teeth, -0.0396)
        fill(bm, [rim, inner], (0.0, -1.0, 0.0))
        bridge(bm, inner, verts_xz(bm, teeth, -0.0340))
        objs.append(finish("radio_tape_hub_" + tag, bm, m["white"], ref=(0.0, -1.0, 0.0)))
        objs.append(revolve("radio_deck_spindle_" + tag, [(0.0026, -0.0296), (0.0026, -0.0380)],
                            origin, axis, 6, m["chrome"], caps=(False, True), ref=(0.0, -1.0, 0.0)))

    glass = plate("radio_deck_window", rect(-0.0453, 0.0453, HUB_Z - 0.0208, HUB_Z + 0.0208), [],
                  -0.0462, -0.0450, m["glass"])
    return objs, [glass]


# ---------------------------------------------------------------- tuning scale
def build_dial(m):
    objs = [boxes("radio_dial_plate", [
        (-0.1175, 0.1175, Y_PANEL_BACK - 0.0002, -0.0425, CTRL_Z - 0.0180, CTRL_Z + 0.0180)
    ], m["ivory"])]

    y = Y_PANEL_BACK - 0.0005

    def bar(x0, x1, z0, z1):
        return [(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)]

    x0, x1 = -0.0930, 0.1070
    marks = [bar(x0, x1, CTRL_Z - 0.0006, CTRL_Z + 0.0006)]
    for i in range(21):   # upper band
        x = x0 + (x1 - x0) * i / 20
        half, height = (0.0007, 0.0080) if i % 5 == 0 else (0.0005, 0.0045)
        marks.append(bar(x - half, x + half, CTRL_Z + 0.0022, CTRL_Z + 0.0022 + height))
    for i in range(17):   # lower band
        x = x0 + (x1 - x0) * i / 16
        half, height = (0.0007, 0.0080) if i % 4 == 0 else (0.0005, 0.0045)
        marks.append(bar(x - half, x + half, CTRL_Z - 0.0022 - height, CTRL_Z - 0.0022))

    # Band letters (FM / AM) built from 1 mm strokes, 5 mm tall
    def stroke(z, pts):
        return [(-0.1100 + u * 0.001, y, z + v * 0.001) for u, v in pts]

    def letters(z, first):
        if first == "F":
            out = [stroke(z, rect(0.0, 1.0, 0.0, 5.0)), stroke(z, rect(1.0, 3.8, 4.0, 5.0)),
                   stroke(z, rect(1.0, 3.2, 1.9, 2.9))]
        else:
            out = [stroke(z, [(0.0, 0.0), (1.05, 0.0), (2.4, 4.4), (2.4, 5.0), (1.85, 5.0)]),
                   stroke(z, [(3.75, 0.0), (4.8, 0.0), (2.95, 5.0), (2.4, 5.0), (2.4, 4.4)]),
                   stroke(z, [(1.42, 1.2), (3.38, 1.2), (3.07, 2.2), (1.73, 2.2)])]
        return out + [stroke(z, rect(6.2, 7.2, 0.0, 5.0)), stroke(z, rect(10.2, 11.2, 0.0, 5.0)),
                      stroke(z, [(7.2, 5.0), (7.2, 3.4), (8.7, 1.4), (10.2, 3.4), (10.2, 5.0), (8.7, 3.0)])]

    marks += letters(CTRL_Z + 0.0036, "F") + letters(CTRL_Z - 0.0086, "A")
    objs.append(decals("radio_dial_marks", marks, m["ink"]))

    # The needle runs into the slot edges above and below, where its carriage rides
    objs.append(boxes("radio_dial_needle", [
        (0.0352, 0.0370, -0.0464, -0.0454, CTRL_Z - 0.0163, CTRL_Z + 0.0163)
    ], m["orange"]))
    glass = plate("radio_dial_window", rect(-0.1152, 0.1152, CTRL_Z - 0.0157, CTRL_Z + 0.0157), [],
                  -0.0477, -0.0469, m["glass"])
    return objs, [glass]


# -------------------------------------------------------------- transport keys
KEY_PROFILE = [   # (y, z), from the hinge side over the finger scoop and back underneath
    (-0.0446, 0.0428), (-0.0496, 0.0428), (-0.0528, 0.0364), (-0.0592, 0.0312),
    (-0.0608, 0.0282), (-0.0590, 0.0250), (-0.0446, 0.0212),
]
KEY_PITCH, KEY_WIDTH = 0.0217, 0.0205


def build_keys(m):
    objs = [boxes("radio_key_slot", [
        (-0.0685, 0.0685, Y_PANEL_BACK - 0.0002, -0.0425, KEY_Z - 0.0150, KEY_Z + 0.0150)
    ], m["black"])]

    bevel = 0.0007
    softened = {1, 2, 3, 4}
    inset = [(y, z) for y, z in offset_loop(KEY_PROFILE, -bevel)]
    if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(KEY_PROFILE, KEY_PROFILE[1:] + KEY_PROFILE[:1])) < 0:
        inset = [(y, z) for y, z in offset_loop(KEY_PROFILE, bevel)]
    count = len(KEY_PROFILE)
    centres = [(i - 2.5) * KEY_PITCH for i in range(6)]
    for i, xc in enumerate(centres):
        bm = bmesh.new()
        sides = []
        for direction in (-1, 1):
            x_end = xc + direction * KEY_WIDTH / 2.0
            cap, edge = [], []
            for k in range(count):
                if k in softened:
                    cap.append(bm.verts.new((x_end, *inset[k])))
                    edge.append(bm.verts.new((x_end - direction * bevel, *KEY_PROFILE[k])))
                else:
                    vert = bm.verts.new((x_end, *KEY_PROFILE[k]))
                    cap.append(vert)
                    edge.append(vert)
            bm.faces.new(cap)
            for k in range(count):
                ring = [cap[k], cap[(k + 1) % count], edge[(k + 1) % count], edge[k]]
                unique = list(dict.fromkeys(ring))
                if len(unique) > 2:
                    bm.faces.new(unique)
            sides.append(edge)
        bridge(bm, sides[0], sides[1])
        objs.append(finish("radio_transport_key_%d" % (i + 1), bm, m["silver"], smooth=32.0))

    # Symbols lie on the sloping finger scoop between profile points 2 and 3
    (ya, za), (yb, zb) = KEY_PROFILE[2], KEY_PROFILE[3]
    run = Vector((yb - ya, zb - za)).normalized()
    normal = Vector((run.y, -run.x))
    if normal.x > 0.0:
        normal = -normal
    mid = Vector(((ya + yb) / 2.0, (za + zb) / 2.0)) + normal * 0.0002

    def symbol(key, shape):
        return [(centres[key] + u * 0.001, mid.x - run.x * v * 0.001, mid.y - run.y * v * 0.001)
                for u, v in shape]

    def triangle_left(u):
        return [(u + 1.4, -1.8), (u + 1.4, 1.8), (u - 1.4, 0.0)]

    def triangle_right(u):
        return [(u - 1.4, -1.8), (u + 1.4, 0.0), (u - 1.4, 1.8)]

    objs.append(decals("radio_key_symbol_record", [symbol(0, circle(2.0, 10))], m["red"]))
    objs.append(decals("radio_key_symbols", [
        symbol(1, [(-1.7, -2.1), (2.1, 0.0), (-1.7, 2.1)]),
        symbol(2, triangle_left(-1.5)), symbol(2, triangle_left(1.5)),
        symbol(3, triangle_right(-1.5)), symbol(3, triangle_right(1.5)),
        symbol(4, rect(-1.8, 1.8, -1.8, 1.8)),
        symbol(5, rect(-1.9, -0.6, -1.8, 1.8)), symbol(5, rect(0.6, 1.9, -1.8, 1.8)),
    ], m["ink"]))
    return objs


# -------------------------------------------------------------- knobs, switches
def build_knob(m, side, pointer_deg):
    cx, cz = side * KNOB_X, CTRL_Z
    tag = "volume" if side < 0 else "tuning"
    teeth = 18
    bm = bmesh.new()

    def knurl(y):
        return [bm.verts.new((cx + r * math.cos(a), y, cz + r * math.sin(a))) for r, a in (
            (0.0150 if i % 2 == 0 else 0.0138, math.tau * i / (2 * teeth)) for i in range(2 * teeth))]

    foot, shoulder = knurl(Y_FACE + 0.0004), knurl(-0.0633)
    crown = verts_xz(bm, circle(0.0127, teeth, cx, cz), -0.0645)
    bridge(bm, foot, shoulder)
    for i in range(teeth):
        peak, valley, following = shoulder[2 * i], shoulder[2 * i + 1], shoulder[(2 * i + 2) % (2 * teeth)]
        c0, c1 = crown[i], crown[(i + 1) % teeth]
        for tri in ((peak, valley, c0), (valley, following, c1), (valley, c1, c0)):
            bm.faces.new(tri)
    bm.faces.new(crown)
    knob = finish("radio_knob_" + tag, bm, m["silver"], smooth=30.0, ref=(0.0, -1.0, 0.0))

    a = math.radians(pointer_deg)
    along, across = Vector((math.cos(a), math.sin(a))), Vector((-math.sin(a), math.cos(a)))
    outline = []
    for r, w in ((0.0118, 0.0008), (0.0040, 0.0008), (0.0040, -0.0008), (0.0118, -0.0008)):
        q = Vector((cx, cz)) + along * r + across * w
        outline.append((q.x, q.y))
    pointer = plate("radio_knob_pointer_" + tag, outline, [], -0.0650, -0.0640, m["orange"])
    return [knob, pointer]


def build_small_controls(m):
    return [
        boxes("radio_band_switch_plate", [
            (-0.1475, -0.1295, Y_FACE - 0.0006, Y_FACE + 0.0004, CTRL_Z - 0.0040, CTRL_Z + 0.0040)
        ], m["black"]),
        boxes("radio_band_switch_slider", [
            (-0.1455, -0.1395, Y_FACE - 0.0030, Y_FACE - 0.0004, CTRL_Z - 0.0027, CTRL_Z + 0.0027)
        ], m["silver"]),
        revolve("radio_power_lamp", [(0.0026, 0.0), (0.0019, -0.0014), (0.0, -0.0019)],
                (0.1385, Y_FACE + 0.0002, CTRL_Z), (0.0, 1.0, 0.0), 10, m["red"], smooth=60.0,
                caps=(False, False), ref=(0.0, -1.0, 0.0)),
    ]


# ------------------------------------------------------------ handle, antenna
def build_handle(m):
    top, bend = 0.2328, 0.0200
    bar = (0.0037, 0.0051)
    path = [(-PIVOT_X, 0.1926, *bar)]
    for i in range(9):
        a = math.radians(180.0 - 90.0 * i / 8)
        path.append((-PIVOT_X + bend + bend * math.cos(a), top - bend + bend * math.sin(a), *bar))
    path += [(-x, z, a, b) for x, z, a, b in reversed(path)]
    objs = [
        sweep_xz("radio_handle_bar", path, PIVOT_Y, 8, m["steel"]),
        sweep_xz("radio_handle_grip", [
            (-0.0690, top, 0.0034, 0.0048), (-0.0662, top, 0.0072, 0.0086),
            (0.0662, top, 0.0072, 0.0086), (0.0690, top, 0.0034, 0.0048),
        ], PIVOT_Y, 12, m["rubber"], smooth=40.0, caps=False),
    ]
    lug = [(PIVOT_Y + 0.0076 * math.cos(math.radians(30.0 * i)),
            PIVOT_Z + 0.0076 * math.sin(math.radians(30.0 * i))) for i in range(7)]
    lug += [(PIVOT_Y - 0.0076, ZT - 0.0014), (PIVOT_Y + 0.0076, ZT - 0.0014)]
    for sx in (-1, 1):
        bm = bmesh.new()
        for offset in (-0.0060, 0.0060):
            x = sx * PIVOT_X + offset
            add_prism_x(bm, lug, x - 0.0014, x + 0.0014)
        objs.append(finish("radio_handle_lugs", bm, m["shell"]))
        objs.append(revolve("radio_handle_pin", [(0.0032, -0.0062), (0.0032, 0.0082), (0.0024, 0.0090)],
                            (sx * PIVOT_X, PIVOT_Y, PIVOT_Z), (sx, 0.0, 0.0), 10, m["chrome"],
                            caps=(False, True)))
    return objs


def build_antenna(m):
    x0 = -0.1870
    cradle = [(ANT_Y - 0.0054, 0.1880), (ANT_Y + 0.0054, 0.1880), (ANT_Y + 0.0054, 0.2008),
              (ANT_Y + 0.0034, 0.2008), (ANT_Y + 0.0032, 0.1960), (ANT_Y - 0.0032, 0.1960),
              (ANT_Y - 0.0034, 0.2008), (ANT_Y - 0.0054, 0.2008)]
    bm = bmesh.new()
    add_prism_x(bm, cradle, 0.0060, 0.0160)
    return [
        revolve("radio_antenna", [
            (0.0034, 0.0), (0.0034, 0.2220), (0.0026, 0.2220), (0.0026, 0.2620),
            (0.0018, 0.2620), (0.0018, 0.2960), (0.0031, 0.2975), (0.0031, 0.3045),
        ], (x0, ANT_Y, ANT_Z), (1.0, 0.0, 0.0), 8, m["chrome"], smooth=50.0),
        revolve("radio_antenna_swivel", [
            (0.0088, 0.1880), (0.0060, 0.1924), (0.0058, 0.2022), (0.0044, 0.2038),
        ], (x0, ANT_Y, 0.0), (0.0, 0.0, 1.0), 12, m["steel"], smooth=35.0, caps=(False, True)),
        finish("radio_antenna_clip", bm, m["shell"]),
    ]


def build() -> dict:
    m = make_materials()
    objects = build_cabinet(m) + build_panels(m)
    for side in (-1, 1):
        objects += build_speaker(m, side)
    deck, deck_glass = build_deck(m)
    dial, dial_glass = build_dial(m)
    objects += deck + dial + build_keys(m)
    objects += build_knob(m, -1, 125.0) + build_knob(m, 1, 62.0) + build_small_controls(m)
    objects += build_handle(m) + build_antenna(m)
    return {"objects": objects, "glass_objects": deck_glass + dial_glass}
