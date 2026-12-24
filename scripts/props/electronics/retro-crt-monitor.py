"""90s retro beige CRT monitor. Original procedural geometry, CC0 1.0.

Metres, front faces -Y, pedestal rests on z=0.
"""
from __future__ import annotations

import itertools
import math
import sys
from pathlib import Path

import bmesh
import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from pipeline.craft_lib import boolean_cut, new_mesh_object  # noqa: E402
from pipeline.pbr_materials import mat_emissive, mat_metal, mat_plastic  # noqa: E402

PROP_META = {
    "id": "retro-crt-monitor",
    "name_ja": "90年代レトロCRTモニター",
    "name_en": "90s Retro Beige CRT Monitor",
    "category": "electronics",
    "budget_tier": "medium",
    "tex_res": 1024,
    "tags": [
        "CRTモニター", "ブラウン管", "レトロ", "90年代", "パソコン", "ディスプレイ", "オフィス", "家電",
        "crt", "monitor", "retro", "90s", "computer", "beige", "display", "office",
    ],
    "description_ja": (
        "暖かみのあるベージュの筐体が懐かしい、90年代風のデスクトップCRTモニターです。"
        "深く奥まったベゼルの中に、ゆるやかに膨らんだ暗色ガラスの画面を収めました。"
        "前面下部には電源ボタンと緑のランプ、明るさ・コントラストのつまみを並べ、"
        "後方へすぼまる背面には、放熱スリットと電源・VGA端子のくぼみまで立体で作り込んでいます。"
        "首振り台座付きで、レトロな部屋や昔のオフィスの机にそのまま置けます。"
    ),
    "description_en": (
        "A warm-beige 1990s-style desktop CRT monitor. A subtly convex, dark tinted glass tube sits deep "
        "inside the bezel, with a power button, green power LED and brightness/contrast dials along the chin. "
        "The tapered rear housing has real cut-through cooling slots and a recessed power/VGA port bay, and "
        "the case rests on a tilt-and-swivel pedestal. Ready for retro bedrooms, offices and computer labs."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("chin_controls", (0.100, -0.206, 0.088), (0.07, -0.25, 0.09)),
        ("tilt_collar_ground_contact", (0.0, -0.110, 0.030), (0.16, -0.30, 0.03)),
        ("rear_port_bay", (0.0, 0.200, 0.128), (0.10, 0.26, 0.08)),
        ("side_and_top_louvers", (0.130, 0.025, 0.262), (0.52, 0.35, 0.33)),
    ],
    # Offsets of a fraction of a millimetre keep the cut planes off vertex planes. The Y cut runs through a
    # louver row, so it shows the baffles behind the slots together with the tilt joint.
    "cross_sections": [
        ("knob_tube_vents_inlet", "X", 0.0533),
        ("tilt_joint_and_side_baffles", "Y", -0.0081),
    ],
}

FINE, COARSE = 8, 2  # corner segments: visible contours (11.25 deg per bend) / hidden inner skins

FRONT, REAR = -0.2050, 0.2095  # bezel face plane / rear cap plane
SEAT = -0.1700  # back edge of the recess wall that clamps the tube
MOUTH = 0.0165  # recess flare between the tube seat and the bezel face
ZC = 0.23325  # screen centre height
CHIN_Z = 0.0833
KNOB_XS, LED_X, POWER_X = (0.053, 0.088), 0.1225, 0.157
BAY_Z, IEC_X, VGA_X = 0.1260, 0.046, -0.036
VENT_Y = 0.030  # centre of the side and top louver banks
GLASS_R, GLASS_Y = 1.100, -0.1918  # faceplate radius of curvature / its foremost point
GLASS_T, GLASS_GAP = 0.0030, 0.0025  # faceplate thickness / constant air gap to the tube face
PEDESTAL_Y = -0.030  # under the front-heavy centre of mass

# (y, half width, z bottom, z top, corner radius) at both ends of the planar rear taper
TAPER_A = (-0.0540, 0.1986, 0.0570, 0.3836, 0.0225)
TAPER_B = (0.1200, 0.1242, 0.0570, 0.3120, 0.0300)

AX, AY, AZ = Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1))


# --- rings -----------------------------------------------------------------

def _rr(y, hw, zb, zt, r, segs=FINE):
    """Rounded rectangle in the XZ plane: 4 corners x (segs + 1) points."""
    pts = []
    for cx, cz, a0 in ((hw - r, zt - r, 0), (r - hw, zt - r, 90), (r - hw, zb + r, 180), (hw - r, zb + r, 270)):
        for i in range(segs + 1):
            a = math.radians(a0 + 90.0 * i / segs)
            pts.append((cx + r * math.cos(a), y, cz + r * math.sin(a)))
    return pts


def _window(y, d, segs=FINE):
    """Screen opening at the tube seat, grown outwards by d."""
    return _rr(y, 0.150 + d, 0.1215 - d, 0.3450 + d, 0.016 + d, segs)


def _circle(x, y, z, r, n, axis="Y", flute=0.0):
    pts = []
    for i in range(n):
        a = math.tau * i / n
        q = r - (flute if i % 2 else 0.0)
        u, v = q * math.cos(a), q * math.sin(a)
        pts.append((x + u, y, z + v) if axis == "Y" else (x + u, y + v, z))
    return pts


def _stadium(y, r, segs=10):
    """Outline of the recessed control strip, concentric with the first knob and the power button."""
    pts = []
    for cx, a0 in ((POWER_X, -90), (KNOB_XS[0], 90)):
        for i in range(segs + 1):
            a = math.radians(a0 + 180.0 * i / segs)
            pts.append((cx + r * math.cos(a), y, CHIN_Z + r * math.sin(a)))
    return pts


def _bay_ring(y, cx, pts):
    return [(cx + x, y, BAY_Z + z) for x, z in pts]


def _rect(y, w, h, cx=0.0, cz=BAY_Z):
    return [(cx + x, y, cz + z) for x, z in ((w, h), (-w, h), (-w, -h), (w, -h))]


def _iec(y, grow=0.0):
    """C14 inlet outline: two chamfered corners."""
    w, h, c = 0.0140 + grow, 0.0100 + grow, 0.0050
    return _bay_ring(y, IEC_X, ((w, -h), (w, h - c), (w - c, h), (c - w, h), (-w, h - c), (-w, -h)))


def _dsub(y, grow=0.0):
    """DE-15 D-shell outline."""
    t, b, h, c = 0.0086 + grow, 0.0074 + grow, 0.0042 + grow, 0.0016
    return _bay_ring(y, VGA_X, (
        (t - c, h), (t, h - c), (b, c - h), (b - c, -h), (c - b, -h), (-b, c - h), (-t, h - c), (c - t, h)))


# --- solids ----------------------------------------------------------------

def _bridge_corners(bm, a, b):
    """Join two rounded rectangles whose corners have different segment counts."""
    if len(a) < len(b):
        a, b = b, a
    sa, sb = len(a) // 4 - 1, len(b) // 4 - 1
    for c in range(4):
        ia, ib = c * (sa + 1), c * (sb + 1)
        for i in range(sa):
            j0, j1 = (i * sb + sa // 2) // sa, ((i + 1) * sb + sa // 2) // sa
            bm.faces.new([a[ia + i], a[ia + i + 1], b[ib + j1]] + ([b[ib + j0]] if j0 != j1 else []))
        bm.faces.new((a[ia + sa], a[(ia + sa + 1) % len(a)], b[(ib + sb + 1) % len(b)], b[ib + sb]))


def _skin(bm, rings, closed=False, tip=None, rim=None):
    """Skin consecutive rings into a watertight solid; open stacks are capped, fanned to `tip` or sewn to `rim`."""
    loops = [[bm.verts.new(p) for p in ring] for ring in rings] + ([rim] if rim else [])
    for a, b in zip(loops, loops[1:] + (loops[:1] if closed else [])):
        if len(a) != len(b):
            _bridge_corners(bm, a, b)
            continue
        for i in range(len(a)):
            j = (i + 1) % len(a)
            bm.faces.new((a[i], a[j], b[j], b[i]))
    if closed:
        return
    first, last = loops[0], loops[-1]
    bm.faces.new(first)
    if rim:
        return
    if tip is None:
        bm.faces.new(last)
        return
    apex = bm.verts.new(tip)
    for i, v in enumerate(last):
        bm.faces.new((v, last[(i + 1) % len(last)], apex))


def _box(bm, centre, axes, half):
    vs = [
        bm.verts.new(Vector(centre) + sum((axes[k] * half[k] * s[k] for k in range(3)), Vector()))
        for s in itertools.product((-1, 1), repeat=3)
    ]
    for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)):
        bm.faces.new([vs[i] for i in f])


def _solid(name, bm, mat, smooth=35.0):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    assert all(e.is_manifold for e in bm.edges), f"{name}: open or non-manifold edge"
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth)


def _raw(name, bm):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    return obj


def _carve(name, bm, tools):
    """Subtract tool solids before shading, so sharp edges and normals see the final topology."""
    body = _raw(f"{name}_raw", bm)
    scrap = [body.name]
    for i, tool_bm in enumerate(tools):
        tool = _raw(f"{name}_tool{i}", tool_bm)
        scrap.append(tool.name)
        boolean_cut(body, tool)
    out = bmesh.new()
    out.from_object(body, bpy.context.evaluated_depsgraph_get())
    for obj in filter(None, map(bpy.data.objects.get, scrap)):
        bpy.data.objects.remove(obj, do_unlink=True)
    bmesh.ops.remove_doubles(out, verts=out.verts, dist=1e-6)
    return out


# --- case ------------------------------------------------------------------

def _bezel(mat):
    rings = [
        _rr(-0.1315, 0.2042, 0.0568, 0.3892, 0.0172),
        _rr(-0.1325, 0.2050, 0.0560, 0.3900, 0.0180),
    ]
    for i in range(5):  # 8 mm round-over onto the face
        a = math.radians(22.5 * i)
        d = 0.0008 + 0.008 * (1.0 - math.cos(a))
        rings.append(_rr(FRONT + 0.008 * (1.0 - math.sin(a)), 0.2050 - d, 0.0560 + d, 0.3900 - d, 0.0180 - d))
    turn = math.pi / 2 - math.atan2(MOUTH, SEAT - FRONT)
    lip = 0.005  # fillet where the face rolls into the recess
    for i in range(4):
        a = turn * i / 3
        rings.append(_window(FRONT + lip * (1.0 - math.cos(a)), MOUTH + lip * (math.tan(turn / 2) - math.sin(a))))
    rings += [
        _window(SEAT, 0.0),
        _window(SEAT, 0.0085, COARSE),
        _window(-0.1925, 0.0191, COARSE),
        _rr(-0.1925, 0.2000, 0.0610, 0.3850, 0.0130, COARSE),
        _rr(-0.1315, 0.2000, 0.0610, 0.3850, 0.0130, COARSE),
    ]
    bm = bmesh.new()
    _skin(bm, rings, closed=True)

    strip = bmesh.new()  # 2.5 mm deep control strip with drafted walls
    _skin(strip, [_stadium(FRONT + 0.0025, 0.0110), _stadium(FRONT - 0.0040, 0.0149)])
    well = bmesh.new()  # clearance well around the power button
    _skin(well, [_circle(POWER_X, y, CHIN_Z, 0.0093, 24) for y in (-0.2035, -0.1985)])
    return _solid("crt_bezel", _carve("crt_bezel", bm, [strip, well]), mat)


def _side_vents(s):
    """Centre of a side louver bank on the case surface, and the taper direction its slots step along."""
    (ya, wa, *_), (yb, wb, *_) = TAPER_A, TAPER_B
    k = (VENT_Y - ya) / (yb - ya)
    return Vector((s * (wa + (wb - wa) * k), VENT_Y, 0.215)), Vector((s * (wb - wa), yb - ya, 0)).normalized()


def _vent_tool():
    """All louver slots plus the port bay opening as one multi-island cutter."""
    bm = bmesh.new()
    (ya, _, _, ta, _), (yb, _, _, tb, _) = TAPER_A, TAPER_B
    width, pitch, deep = 0.0028, 0.0135, 0.009

    slope = Vector((0, yb - ya, tb - ta)).normalized()
    mid = Vector((0, VENT_Y, ta + (tb - ta) * (VENT_Y - ya) / (yb - ya)))
    for row, x in itertools.product(range(-3, 4), (-0.0465, 0.0465)):
        _box(bm, mid + AX * x + slope * (row * pitch), (AX, slope, AX.cross(slope)), (0.040, width, deep))

    for s in (-1, 1):
        mid, slope = _side_vents(s)
        for row in range(-3, 4):
            _box(bm, mid + slope * (row * pitch), (AZ, slope, AZ.cross(slope)), (0.050, width, deep))

    for row in range(-2, 3):
        _box(bm, (0, REAR, 0.215 + row * pitch), (AX, AZ, AY), (0.060, width, deep))
    _box(bm, (0, REAR, BAY_Z), (AX, AZ, AY), (0.070, 0.024, deep))
    return bm


def _housing(mat):
    rings = []
    for deg in (90, 60, 30, 0):  # 6 mm round-over from the rear cap
        a = math.radians(deg)
        d = 0.006 * (1.0 - math.cos(a))
        rings.append(_rr(REAR - 0.006 * (1.0 - math.sin(a)), 0.1166 - d, 0.0785 + d, 0.3048 - d, 0.0260 - d))
    rings += [
        _rr(0.1340, 0.1206, 0.0595, 0.3086, 0.0300),
        _rr(*TAPER_B),
        _rr(*TAPER_A),
        _rr(-0.0700, 0.2020, 0.0570, 0.3870, 0.0200),
        _rr(-0.1280, 0.2040, 0.0570, 0.3890, 0.0170),
        # tongue: 3 mm parting groove, then 18 mm buried in the bezel skirt
        _rr(-0.1300, 0.2020, 0.0590, 0.3870, 0.0150),
        _rr(-0.1500, 0.2020, 0.0590, 0.3870, 0.0150, COARSE),
        # inner skin, about 4 mm wall
        _rr(-0.1500, 0.1975, 0.0635, 0.3825, 0.0110, COARSE),
        _rr(-0.0550, 0.1945, 0.0620, 0.3795, 0.0190, COARSE),
        _rr(0.1240, 0.1185, 0.0620, 0.3058, 0.0260, COARSE),
        _rr(0.2050, 0.1122, 0.0830, 0.3004, 0.0220, COARSE),
    ]
    bm = bmesh.new()
    _skin(bm, rings)
    return _solid("crt_housing", _carve("crt_housing", bm, [_vent_tool()]), mat)


def _baffles(mat):
    """Dark shields 15 mm behind the side louvers, rooted 2 mm deep in the case floor.

    A slot passes rays up to 55 degrees off the wall normal, so 65 mm either side of the bank blocks every view.
    """
    bm = bmesh.new()
    for s in (-1, 1):
        mid, slope = _side_vents(s)
        inward = slope.cross(AZ) * -s
        centre = mid + inward * 0.020
        centre.z = 0.180
        _box(bm, centre, (AZ, slope, inward), (0.120, 0.067, 0.001))
    return _solid("crt_vent_baffles", bm, mat)


def _pedestal(mat):
    def turned(name, profile, closed):
        bm = bmesh.new()
        _skin(bm, [_circle(0.0, PEDESTAL_Y, z, r, 32, axis="Z") for r, z in profile], closed=closed)
        return _solid(name, bm, mat, smooth=46.0)

    foot = [(0.1180, 0.0), (0.1215, 0.0045), (0.12074, 0.01098), (0.11871, 0.01339), (0.11572, 0.01469)]
    ball = [(0.1 * math.sin(a), 0.1 * math.cos(a) - 0.036) for a in map(math.radians, (55.6, 46.5, 37.5, 15.0))]
    # The collar grips the ball at its lower lip and is rooted 3 mm into the case floor.
    collar = [(0.0645, 0.0390), (0.0735, 0.0390), (0.0765, 0.0415), (0.0850, 0.0600), (0.0560, 0.0600)]
    return [
        turned("crt_swivel_base", foot + ball, closed=False),
        turned("crt_tilt_collar", collar, closed=True),
    ]


# --- picture tube ----------------------------------------------------------

def _screen_y(x, z):
    """Front of the faceplate, the paraboloid that fits a sphere of radius GLASS_R."""
    return GLASS_Y + (x * x + (z - ZC) ** 2) / (2.0 * GLASS_R)


def _panel(bm, depth):
    """Curved grid `depth` behind the faceplate front, reaching 8 mm into the recess wall; returns its rim.

    The rim runs like `_rr`, from the middle of the +X side, so `_bridge_corners` can sew it to a coarse ring.
    """
    nx, nz, hw, hh, r = 8, 4, 0.158, 0.11975, 0.024
    grid = {}
    for i, j in itertools.product(range(nx + 1), range(nz + 1)):
        x, z = hw * (2 * i / nx - 1), hh * (2 * j / nz - 1)
        side, top = i in (0, nx), j in (0, nz)
        if side and top:  # 45 degree point of the rounded corner
            x, z = x - math.copysign(0.2929 * r, x), z - math.copysign(0.2929 * r, z)
        elif top and i in (1, nx - 1):  # both ends of the corner arc
            x = math.copysign(hw - r, x)
        elif side and j in (1, nz - 1):
            z = math.copysign(hh - r, z)
        grid[i, j] = bm.verts.new((x, _screen_y(x, ZC + z) + depth, ZC + z))
    for i, j in itertools.product(range(nx), range(nz)):
        bm.faces.new((grid[i, j], grid[i + 1, j], grid[i + 1, j + 1], grid[i, j + 1]))
    return (
        [grid[nx, j] for j in range(nz // 2, nz)] + [grid[i, nz] for i in range(nx, 0, -1)]
        + [grid[0, j] for j in range(nz, 0, -1)] + [grid[i, 0] for i in range(nx)]
        + [grid[nx, j] for j in range(nz // 2)]
    )


def _tube(mat):
    """Phosphor face, funnel and neck; the face repeats the faceplate curve, so the air gap is constant."""
    neck = (0.019, ZC - 0.019, ZC + 0.019, 0.017, COARSE)
    bm = bmesh.new()
    _skin(bm, [
        _rr(0.1500, *neck),
        _rr(0.0200, *neck),
        _rr(-0.0500, 0.066, ZC - 0.056, ZC + 0.056, 0.045, COARSE),
        _rr(-0.1300, 0.128, ZC - 0.096, ZC + 0.096, 0.045, COARSE),
    ], rim=_panel(bm, GLASS_T + GLASS_GAP))
    return _solid("crt_picture_tube", bm, mat)


def _glass(mat):
    """Convex faceplate of constant thickness whose rim is buried in the recess wall on all four sides."""
    bm = bmesh.new()
    front, back = _panel(bm, 0.0), _panel(bm, GLASS_T)
    for i in range(len(front)):
        j = (i + 1) % len(front)
        bm.faces.new((front[i], front[j], back[j], back[i]))
    return _solid("crt_faceplate_glass", bm, mat)


def _mat_screen():
    """Opaque polished glass over a warm phosphor. Free of procedural noise, so only reflections break it up."""
    mat = bpy.data.materials.new("crt_tinted_glass")
    mat.use_nodes = True
    nodes, link = mat.node_tree.nodes, mat.node_tree.links.new
    bsdf = next(n for n in nodes if n.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Roughness"].default_value = 0.06
    # Metallic is the only baked channel that raises F0; 0.7 gives the 8 % that faceplate and tube reflect together.
    bsdf.inputs["Metallic"].default_value = 0.70

    # Squared distance from the screen centre: 0 in the middle, 1 in the darker corners.
    coord, centred = nodes.new("ShaderNodeTexCoord"), nodes.new("ShaderNodeMapping")
    centred.inputs["Location"].default_value = (0.0, 0.0, -ZC / 0.150)
    centred.inputs["Scale"].default_value = (1 / 0.200, 0.0, 1 / 0.150)
    fade, tint = nodes.new("ShaderNodeVectorMath"), nodes.new("ShaderNodeMix")
    fade.operation = "DOT_PRODUCT"
    tint.data_type = "RGBA"
    tint.inputs["A"].default_value = (0.104, 0.100, 0.088, 1.0)
    tint.inputs["B"].default_value = (0.046, 0.046, 0.043, 1.0)
    link(coord.outputs["Object"], centred.inputs["Vector"])
    for socket in fade.inputs[:2]:
        link(centred.outputs["Vector"], socket)
    link(fade.outputs["Value"], tint.inputs["Factor"])
    link(tint.outputs["Result"], bsdf.inputs["Base Color"])
    return mat


# --- controls and ports ----------------------------------------------------

def _controls(plastic, mark, led):
    objs = []
    for i, (x, deg) in enumerate(zip(KNOB_XS, (-38.0, 24.0))):
        bm = bmesh.new()
        _skin(bm, [
            _circle(x, -0.1985, CHIN_Z, 0.0082, 24, flute=0.0007),
            _circle(x, -0.2090, CHIN_Z, 0.0079, 24, flute=0.0007),
            _circle(x, -0.2100, CHIN_Z, 0.0068, 24),
        ])
        objs.append(_solid(f"crt_dial_{i}", bm, plastic))
        a = math.radians(deg)
        up, side = Vector((math.sin(a), 0, math.cos(a))), Vector((math.cos(a), 0, -math.sin(a)))
        bm = bmesh.new()
        _box(bm, Vector((x, -0.2090, CHIN_Z)) + up * 0.0033, (side, AY, up), (0.0009, 0.0015, 0.0030))
        objs.append(_solid(f"crt_dial_mark_{i}", bm, mark))

    bm = bmesh.new()
    _skin(bm, [
        _circle(POWER_X, -0.1955, CHIN_Z, 0.0082, 24),
        _circle(POWER_X, -0.2062, CHIN_Z, 0.0082, 24),
        _circle(POWER_X, -0.2070, CHIN_Z, 0.0073, 24),
    ], tip=(POWER_X, -0.2062, CHIN_Z))
    objs.append(_solid("crt_power_button", bm, plastic))

    bm = bmesh.new()
    _skin(bm, [
        _circle(LED_X, -0.1990, CHIN_Z, 0.0028, 12),
        _circle(LED_X, -0.2046, CHIN_Z, 0.0028, 12),
        _circle(LED_X, -0.2056, CHIN_Z, 0.0019, 12),
    ], tip=(LED_X, -0.2060, CHIN_Z))
    objs.append(_solid("crt_power_led", bm, led, smooth=60.0))
    return objs


def _ports(steel, bright, black, blue):
    tray = bmesh.new()  # flange captured inside the rear wall, floor 17 mm below the rear face
    _skin(tray, [
        _rect(0.1890, 0.0725, 0.0265), _rect(0.2072, 0.0725, 0.0265),
        _rect(0.2072, 0.0675, 0.0215), _rect(0.1925, 0.0675, 0.0215),
    ])

    inlet = bmesh.new()
    _skin(inlet, [_iec(0.1905), _iec(0.2035), _iec(0.2035, -0.0022), _iec(0.1945, -0.0022)])
    pins = bmesh.new()
    for x, z in ((-0.0070, -0.0015), (0.0070, -0.0015), (0.0, 0.0030)):
        _box(pins, (IEC_X + x, 0.1962, BAY_Z + z), (AX, AY, AZ), (0.0010, 0.0047, 0.0020))

    shell = bmesh.new()
    _skin(shell, [_dsub(0.1905), _dsub(0.1990), _dsub(0.1990, -0.0008), _dsub(0.1935, -0.0008)])
    _box(shell, (VGA_X, 0.1928, BAY_Z), (AX, AY, AZ), (0.0160, 0.0010, 0.0062))
    for s in (-1, 1):  # hex jack posts
        _skin(shell, [_circle(VGA_X + s * 0.0125, y, BAY_Z, 0.0026, 6) for y in (0.1905, 0.1975)])

    insert, holes = bmesh.new(), bmesh.new()
    _skin(insert, [_dsub(0.1912, -0.0005), _dsub(0.1975, -0.0005)])
    for row, col in itertools.product((-1, 0, 1), range(-2, 3)):
        x = VGA_X + col * 0.0023 + (0.0006 if row else -0.0006)
        _skin(holes, [_circle(x, y, BAY_Z + row * 0.0019, 0.00065, 3) for y in (0.1950, 0.1985)])

    return [
        _solid("crt_port_tray", tray, steel),
        _solid("crt_power_inlet", inlet, black),
        _solid("crt_power_pins", pins, bright),
        _solid("crt_vga_shell", shell, bright),
        _solid("crt_vga_insert", _carve("crt_vga_insert", insert, [holes]), blue),
    ]


def build() -> dict:
    bezel = mat_plastic("crt_beige_bezel", color=(0.70, 0.62, 0.47), roughness=0.42, seed=1.0)
    shell = mat_plastic("crt_beige_shell", color=(0.66, 0.575, 0.425), roughness=0.48, seed=2.0)
    taupe = mat_plastic("crt_taupe_controls", color=(0.235, 0.205, 0.165), roughness=0.40, seed=3.0)
    ivory = mat_plastic("crt_ivory_mark", color=(0.82, 0.80, 0.74), roughness=0.45, seed=4.0)
    phosphor = mat_plastic("crt_phosphor", color=(0.042, 0.050, 0.046), roughness=0.34, seed=5.0)
    black = mat_plastic("crt_black_inlet", color=(0.022, 0.022, 0.024), roughness=0.46, seed=6.0)
    blue = mat_plastic("crt_vga_blue", color=(0.020, 0.075, 0.36), roughness=0.44, seed=7.0)
    steel = mat_metal("crt_port_steel", kind="brushed_steel", color=(0.40, 0.41, 0.43), seed=8.0)
    aluminum = mat_metal("crt_badge_aluminum", kind="aluminum", seed=9.0)
    led = mat_emissive("crt_led_green", color=(0.18, 1.0, 0.30), strength=3.5)

    # Blank nameplate: no lettering, 1 mm proud and rooted 3 mm into the chin.
    badge = bmesh.new()
    _skin(badge, [
        _rect(y, 0.0230 - inset, 0.0055 - inset, -0.150, CHIN_Z)
        for y, inset in ((-0.2020, 0.0), (-0.2054, 0.0), (-0.2060, 0.0006))
    ])

    return {
        "objects": [
            _bezel(bezel), _housing(shell), _baffles(black), *_pedestal(shell),
            _tube(phosphor), _glass(_mat_screen()),
            _solid("crt_blank_badge", badge, aluminum),
            *_controls(taupe, ivory, led), *_ports(steel, aluminum, black, blue),
        ],
    }
