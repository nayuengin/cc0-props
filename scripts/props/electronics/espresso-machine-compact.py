"""Compact stainless espresso machine - original procedural CC0 1.0 prop.

Units are metres, the front faces -Y and the rubber feet rest on z=0. The body
sits slightly left of centre so the steam wand completes the footprint on +X.
"""
import math

import bmesh
import bpy
from mathutils import Vector

from pipeline.craft_lib import make_lathe, make_swept_tube, new_mesh_object
from pipeline.pbr_materials import (
    mat_emissive,
    mat_glass,
    mat_metal,
    mat_plastic,
    mat_rubber,
    mat_wood,
)

PROP_META = {
    "id": "espresso-machine-compact",
    "name_ja": "ステンレス・コンパクトエスプレッソマシン",
    "name_en": "Compact Stainless Espresso Machine",
    "category": "electronics",
    "budget_tier": "medium",
    "tex_res": 2048,
    "tags": [
        "エスプレッソマシン", "コーヒー", "キッチン家電", "カフェ", "ステンレス",
        "espresso machine", "coffee", "kitchen appliance", "cafe", "stainless steel",
    ],
    "description_ja": (
        "ヘアライン仕上げのステンレスでできた、卓上サイズのエスプレッソマシンです。"
        "ウォールナットの持ち手が付いた2口のポルタフィルター、首の動くスチームワンド、"
        "圧力計、3連のトグルスイッチと表示灯を備え、天面にはカップを温めるためのレールを巡らせています。"
    ),
    "description_en": (
        "A countertop espresso machine in brushed stainless steel with a locked-in dual-spout "
        "portafilter, a turned walnut handle, a ball-jointed steam wand, a recessed pressure gauge, "
        "three chrome toggles with indicator lights, and a cup-warming rail on top."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("drip_tray_and_feet", (-0.012, -0.095, 0.035), (0.16, -0.28, 0.16)),
        ("group_head_portafilter", (-0.012, -0.045, 0.165), (0.20, -0.26, 0.03)),
        ("gauge_and_toggles", (-0.012, -0.073, 0.251), (0.07, -0.29, 0.06)),
        ("steam_wand_ball_joint", (0.104, -0.045, 0.205), (0.20, -0.20, 0.06)),
    ],
    "cross_sections": [
        ("brew_axis_section", "X", -0.0115),
        ("spout_and_tray_section", "Y", -0.0175),
    ],
}

CX = -0.012  # centre line of the body and brew group
FRONT = -0.073  # outer face of the control fascia
GROUP_Y = -0.018  # brew axis
WAND = [Vector(p) for p in (
    (0.1040, -0.034, 0.236), (0.1150, -0.036, 0.205), (0.1135, -0.050, 0.150), (0.1085, -0.080, 0.086),
)]
HANDLE_DROP = math.radians(8.0)  # portafilter handle tilt towards the user
# generate_lod1 collapses parts of 320+ tris and copies the others untouched, provided that alone saves 12 %.
# These parts carry the reduction so that panels, group head, cup rail and wand keep their LOD0 mesh and normals.
LOD1_CARRIERS = {"base_housing", "pressure_gauge", "toggle_switches", "indicator_lamps", "walnut_handle"}


def _rect(u0, u1, v0, v1, radius, segs):
    return [(u, v, radius, segs) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]


def _rounded_loop(corners, inset=0.0):
    """Round a CCW polygon of (u, v, radius, segments) corners, offset inward by `inset`."""
    points = []
    for i, (u, v, radius, segs) in enumerate(corners):
        corner = Vector((u, v))
        d_in = (corner - Vector(corners[i - 1][:2])).normalized()
        d_out = (Vector(corners[(i + 1) % len(corners)][:2]) - corner).normalized()
        turn = math.atan2(d_in.x * d_out.y - d_in.y * d_out.x, d_in.dot(d_out))
        side = math.copysign(1.0, turn)  # +1 convex corner, -1 concave corner
        to_centre = Vector((-d_in.y, d_in.x)) * side
        centre = corner - d_in * radius * math.tan(abs(turn) / 2) + to_centre * radius
        start = math.atan2(-to_centre.y, -to_centre.x)
        for k in range(segs + 1):
            a = start + turn * k / segs
            points.append(centre + Vector((math.cos(a), math.sin(a))) * (radius - inset * side))
    return points


def _skin(bm, loops, closed=False):
    """Bridge equal-length point loops into one watertight shell."""
    rows = [[bm.verts.new(p) for p in loop] for loop in loops]
    count = len(rows[0])
    pairs = list(zip(rows, rows[1:]))
    if closed:
        pairs.append((rows[-1], rows[0]))
    else:
        bm.faces.new(rows[0])
        bm.faces.new(rows[-1])
    for a, b in pairs:
        for i in range(count):
            j = (i + 1) % count
            bm.faces.new((a[i], a[j], b[j], b[i]))


def _box(bm, centre, hx, hy, hz):
    """Oriented box from its centre and three half-axis vectors."""
    c, hx, hy, hz = (Vector(v) for v in (centre, hx, hy, hz))
    ring = (-hx - hy, hx - hy, hx + hy, -hx + hy)
    _skin(bm, [[c + r - hz for r in ring], [c + r + hz for r in ring]])


def _tube(points, radii, sides, up, closed=False):
    """Point loops of a round tube; `up` seeds a twist-free frame."""
    points = [Vector(p) for p in points]
    last = len(points) - 1
    ref, loops = Vector(up), []
    for i, (p, r) in enumerate(zip(points, radii)):
        ahead = points[(i + 1) % len(points)] if closed or i < last else p
        behind = points[i - 1] if closed or i > 0 else p
        tangent = (ahead - behind).normalized()
        ref = (ref - tangent * ref.dot(tangent)).normalized()
        side = tangent.cross(ref)
        loops.append([
            p + (ref * math.cos(a) + side * math.sin(a)) * r
            for a in (math.tau * k / sides for k in range(sides))
        ])
    return loops


def _bored(loops, ratio, depth):
    """Open the last end of a tube: inner lip plus a blind bore of `depth`."""
    end = sum(loops[-1], Vector()) / len(loops[-1])
    before = sum(loops[-2], Vector()) / len(loops[-2])
    back = (before - end).normalized() * depth
    lip = [end + (p - end) * ratio for p in loops[-1]]
    return loops + [lip, [p + back for p in lip]]


def _finish(name, bm, mat, smooth=35.0):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth)


def _join(name, parts):
    with bpy.context.temp_override(active_object=parts[0], selected_editable_objects=parts):
        bpy.ops.object.join()
    parts[0].name = name
    return parts[0]


def _wand_point(t):
    s = 1.0 - t
    return WAND[0] * s**3 + WAND[1] * 3 * s * s * t + WAND[2] * 3 * s * t * t + WAND[3] * t**3


def _body(steel, rubber, black):
    feet = []
    for i, x in enumerate((CX - 0.086, CX + 0.086)):
        for j, y in enumerate((-0.076, 0.118)):
            feet.append(make_lathe(
                f"foot_{i}{j}", [(0, 0), (0.0130, 0), (0.0122, 0.0145), (0, 0.0145)],
                segments=15, center=(x, y, 0), mat=rubber))

    # Base casting: outer wall, top edge, rim and the black-lined drip well are one shell.
    outer = _rect(CX - 0.108, CX + 0.108, -0.098, 0.140, 0.014, 5)
    well = _rect(CX - 0.090, CX + 0.090, -0.088, 0.034, 0.008, 5)
    well_floor = 0.030
    bm = bmesh.new()
    _skin(bm, [
        [(x, y, z) for x, y in _rounded_loop(corners, inset)]
        for corners, inset, z in (
            (outer, 0.0, 0.0100), (outer, 0.0, 0.0508), (outer, 0.0032, 0.0540),
            (well, 0.0, 0.0540), (well, 0.0, well_floor),
        )
    ])
    for face in bm.faces:
        if any(abs(v.co.z - well_floor) < 1e-6 for v in face.verts):
            face.material_index = 1
    base = _finish("base_housing", bm, steel, smooth=40.0)  # hard 45 degree chamfer, the way LOD1 re-shades it
    base.data.materials.append(black)
    parts = [_join("base_housing", [base, *feet])]

    # Column and overhanging head: one folded-sheet profile extruded across X. The flush loop inside the hem leaves
    # the side panels touching coplanar faces only, so they shade as one plane however they get triangulated.
    profile = [
        (0.0450, 0.048, 0.006, 1), (0.1365, 0.048, 0.006, 1), (0.1365, 0.306, 0.016, 4),
        (-0.0700, 0.306, 0.022, 7), (-0.0700, 0.208, 0.008, 3), (0.0450, 0.208, 0.012, 3),
    ]
    x0, x1, hem, flush = CX - 0.1045, CX + 0.1045, 0.0030, 0.0054
    bm = bmesh.new()
    _skin(bm, [
        [(x, y, z) for y, z in _rounded_loop(profile, inset)]
        for x, inset in ((x0, flush), (x0, hem), (x0 + hem, 0.0), (x1 - hem, 0.0), (x1, hem), (x1, flush))
    ])
    parts.append(_finish("column_and_head", bm, steel, smooth=50.0))

    # Lift-out grate: frame seated 2 mm into the rim, slats tenoned 3 mm into the frame.
    frame = _rect(CX - 0.094, CX + 0.094, -0.092, 0.038, 0.010, 3)
    opening = _rect(CX - 0.083, CX + 0.083, -0.081, 0.027, 0.004, 3)
    bm = bmesh.new()
    _skin(bm, [
        [(x, y, z) for x, y in _rounded_loop(corners, inset)]
        for corners, inset, z in (
            (frame, 0.0, 0.0520), (frame, 0.0, 0.0565), (frame, 0.0012, 0.0578),
            (opening, 0.0, 0.0578), (opening, 0.0, 0.0520),
        )
    ], closed=True)
    slats, slat_w = 12, 0.0075
    gap = (0.166 - slats * slat_w) / (slats + 1)
    for i in range(slats):
        x = CX - 0.083 + gap + slat_w / 2 + i * (slat_w + gap)
        _box(bm, (x, -0.027, 0.05485), (slat_w / 2, 0, 0), (0, 0.057, 0), (0, 0, 0.00235))
    parts.append(_finish("drip_tray_grate", bm, steel))
    return parts


def _controls(chrome, black, ivory, red, lamps, glass):
    parts = []

    def on_fascia(name, profile, x, z, segments, mat, lean=0.0, smooth=50.0):
        """Lathe pointing out of the fascia; positive `lean` tips the axis downwards."""
        return make_lathe(name, profile, segments=segments, center=(x, FRONT, z),
                          rotation=(math.radians(90.0 + lean), 0.0, 0.0), mat=mat, auto_smooth_deg=smooth)

    plate = _rect(CX - 0.097, CX + 0.097, 0.2185, 0.2835, 0.006, 2)
    bm = bmesh.new()
    _skin(bm, [
        [(x, y, z) for x, z in _rounded_loop(plate, inset)]
        for inset, y in ((0.0, -0.0660), (0.0, FRONT + 0.0012), (0.0012, FRONT))
    ])
    parts.append(_finish("control_fascia", bm, black))

    # Gauge: the bezel steps down 7.5 mm onto the dial as one shell, the lens edge is let into its wall.
    gx, gz = CX - 0.066, 0.251
    gauge = on_fascia("pressure_gauge", [(0, 0.0010), (0.0200, 0.0010), (0.0200, 0.0062), (0.0235, 0.0085),
                                         (0.0255, 0.0055), (0.0255, -0.0040), (0, -0.0040)], gx, gz, 30, chrome)
    gauge.data.materials.append(ivory)
    for face in gauge.data.polygons:
        if all(abs(gauge.data.vertices[v].co.y - (FRONT - 0.0010)) < 1e-6 for v in face.vertices):
            face.material_index = 1
    bm = bmesh.new()
    for i in range(7):
        a = math.radians(225.0 - 45.0 * i)
        out, along = Vector((math.cos(a), 0, math.sin(a))), Vector((-math.sin(a), 0, math.cos(a)))
        _box(bm, Vector((gx, FRONT - 0.0011, gz)) + out * 0.0165, out * 0.0018, along * 0.0005, (0, 0.0004, 0))
    parts.append(_finish("gauge_ticks", bm, black))
    a = math.radians(73.0)
    out, along = Vector((math.cos(a), 0, math.sin(a))), Vector((-math.sin(a), 0, math.cos(a)))
    bm = bmesh.new()
    _box(bm, Vector((gx, FRONT - 0.0024, gz)) + out * 0.0050, out * 0.0085, along * 0.0006, (0, 0.0003, 0))
    parts.append(_finish("gauge_needle", bm, red))
    hub = on_fascia("gauge_hub", [(0, 0), (0.0022, 0), (0.0022, 0.0032), (0, 0.0036)], gx, gz, 8, black)
    parts.append(_join("pressure_gauge", [gauge, hub]))
    lens = on_fascia("gauge_lens", [(0, 0.0048), (0.0206, 0.0048), (0.0206, 0.0056), (0, 0.0060)], gx, gz, 14, glass)

    switches, lights = [], []
    for i, (lamp, lean) in enumerate(zip(lamps, (-20.0, 20.0, 20.0))):
        x = CX + 0.028 + (i - 1) * 0.037
        switches += [
            on_fascia(f"toggle_nut_{i}", [(0, -0.0030), (0.0078, -0.0030), (0.0078, 0.0026), (0.0068, 0.0036), (0, 0.0036)],
                      x, 0.2395, 6, chrome),
            on_fascia(f"toggle_collar_{i}", [(0, 0.0020), (0.0050, 0.0020), (0.0050, 0.0070), (0, 0.0070)],
                      x, 0.2395, 8, chrome),
            on_fascia(f"toggle_lever_{i}",
                      [(0, 0.0030), (0.0020, 0.0030), (0.0034, 0.0185), (0.0028, 0.0212), (0, 0.0222)],
                      x, 0.2395, 8, chrome, lean),
        ]
        lights += [
            on_fascia(f"lamp_bezel_{i}", [(0, -0.0020), (0.0062, -0.0020), (0.0062, 0.0022), (0, 0.0022)],
                      x, 0.2705, 14, chrome),
            on_fascia(f"lamp_lens_{i}", [(0, 0.0010), (0.0045, 0.0010), (0.0036, 0.0048), (0, 0.0062)],
                      x, 0.2705, 14, lamp, smooth=60.0),
        ]
    parts += [_join("toggle_switches", switches), _join("indicator_lamps", lights)]
    return parts, [lens]


def _brew_group(chrome, walnut):
    axis = (CX, GROUP_Y, 0.0)
    parts = [
        make_lathe("group_head", [(0, 0.1780), (0.0358, 0.1780), (0.0372, 0.1797), (0.0372, 0.1975),
                                  (0.0415, 0.2045), (0.0415, 0.2125), (0, 0.2125)],
                   segments=30, center=axis, mat=chrome),
        make_lathe("portafilter_basket", [(0, 0.1475), (0.0165, 0.1475), (0.0300, 0.1525), (0.0345, 0.1610),
                                          (0.0345, 0.1835), (0, 0.1835)],
                   segments=30, center=axis, mat=chrome),
        make_lathe("spout_boss", [(0, 0.1370), (0.0080, 0.1370), (0.0105, 0.1400), (0.0105, 0.1495), (0, 0.1495)],
                   segments=12, center=axis, mat=chrome),
    ]
    bm = bmesh.new()
    for s in (-1, 1):
        # Bayonet ears bridge the basket collar and the underside of the group.
        _box(bm, (CX + s * 0.0365, GROUP_Y, 0.1762), (0.0045, 0, 0), (0, 0.0070, 0), (0, 0, 0.0028))
        path = [
            (CX + s * (0.004 + 0.014 * math.sin(a)), GROUP_Y, 0.130 + 0.014 * math.cos(a))
            for a in (math.radians(15 * k) for k in range(1, 7))
        ] + [(CX + s * 0.018, GROUP_Y, 0.1215)]
        _skin(bm, _bored(_tube(path, [0.0056] * 6 + [0.0052], 8, (0, 1, 0)), 0.70, 0.0060))
    parts.append(_finish("bayonet_and_spouts", bm, chrome, smooth=50.0))

    # The wood is seated 5 mm inside the ferrule.
    root = (CX, GROUP_Y - 0.030, 0.1690)
    lean = (math.radians(90.0) + HANDLE_DROP, 0.0, 0.0)
    parts.append(make_lathe(
        "handle_neck", [(0, 0), (0.0090, 0), (0.0058, 0.0115), (0.0058, 0.0175),
                        (0.0105, 0.0200), (0.0105, 0.0275), (0, 0.0275)],
        segments=14, center=root, rotation=lean, mat=chrome))
    # One continuous turning: a cosine swell runs tangentially into the rounded butt. With 20 sides the facets repeat
    # every quarter turn, so the 60 degree smart unwrap can cut straight strips along the grain.
    swell = [(0.0097 + 0.00225 * (1.0 - math.cos(math.pi * k / 6)), 0.0225 + 0.0090 * k) for k in range(7)]
    butt = [(0.0142 * math.cos(a), 0.0765 + 0.0161 * math.sin(a)) for a in (math.radians(18 * k) for k in range(1, 5))]
    parts.append(make_lathe("walnut_handle", [(0, 0.0225), *swell, *butt, (0, 0.0926)],
                            segments=20, center=root, rotation=lean, mat=walnut))
    return parts


def _steam_wand(chrome, rubber):
    side = CX + 0.1045
    outward = (0.0, math.pi / 2, 0.0)
    # Only the exposed 125 degrees of the ball are modelled; the flat back is buried in the socket.
    ball = [(0.0072 * math.sin(a), 0.0072 * math.cos(a)) for a in map(math.radians, (125, 100, 75, 50, 25))]
    parts = [
        make_lathe("wand_socket", [(0, -0.0040), (0.0115, -0.0040), (0.0115, 0.0035), (0.0085, 0.0080), (0, 0.0080)],
                   segments=18, center=(side, WAND[0].y, WAND[0].z), rotation=outward, mat=chrome),
        make_lathe("wand_ball", [(0, ball[0][1]), *ball, (0, 0.0072)],
                   segments=12, center=tuple(WAND[0]), rotation=outward, mat=chrome),
        make_swept_tube("wand_tube", [tuple(_wand_point(k / 5)) for k in range(6)], [0.0042] * 6,
                        ring_segs=8, mat=chrome),
        make_swept_tube("wand_grip", [tuple(_wand_point(t)) for t in (0.42, 0.435, 0.53, 0.63, 0.725, 0.74)],
                        [0.0056, 0.0075, 0.0077, 0.0077, 0.0075, 0.0056], ring_segs=8, mat=rubber),
    ]
    tip, aim = WAND[3], (WAND[3] - WAND[2]).normalized()
    bm = bmesh.new()
    _skin(bm, _bored(_tube([tip + aim * d for d in (-0.0030, 0.0020, 0.0095, 0.0130)],
                           [0.0050, 0.0061, 0.0056, 0.0036], 8, (0, 1, 0)), 0.50, 0.0040))
    parts.append(_finish("wand_nozzle", bm, chrome, smooth=50.0))
    return parts


def _cup_rail(steel, chrome):
    rail = _rounded_loop(_rect(CX - 0.092, CX + 0.092, -0.040, 0.112, 0.024, 6))
    bm = bmesh.new()
    _skin(bm, _tube([(x, y, 0.336) for x, y in rail], [0.004] * len(rail), 5, (0, 0, 1), closed=True), closed=True)
    parts = [_finish("cup_rail", bm, chrome, smooth=80.0)]
    for i, x in enumerate((CX - 0.092, CX + 0.092)):
        for j, y in enumerate((-0.006, 0.078)):
            parts.append(make_lathe(
                f"rail_post_{i}{j}", [(0, 0.3030), (0.0066, 0.3030), (0.0032, 0.3100), (0.0032, 0.3340), (0, 0.3340)],
                segments=8, center=(x, y, 0), mat=chrome, auto_smooth_deg=50.0))
    bm = bmesh.new()
    for i in range(5):
        _box(bm, (CX, -0.020 + 0.028 * i, 0.3064), (0.070, 0, 0), (0, 0.0025, 0), (0, 0, 0.0016))
    parts.append(_finish("cup_warmer_ribs", bm, steel))
    return parts


def _rear_panel(steel, black, chrome):
    inlet = _rect(CX + 0.040, CX + 0.072, 0.072, 0.098, 0.004, 1)
    bm = bmesh.new()
    _skin(bm, [
        [(x, y, z) for x, z in _rounded_loop(inlet, inset)]
        for inset, y in ((0.0, 0.1330), (0.0, 0.1400), (0.0032, 0.1400), (0.0032, 0.1370))
    ])
    parts = [_finish("power_inlet", bm, black)]
    bm = bmesh.new()
    for dx, dz in ((-0.007, -0.003), (0.0, 0.004), (0.007, -0.003)):
        _box(bm, (CX + 0.056 + dx, 0.1378, 0.085 + dz), (0.0010, 0, 0), (0, 0.0014, 0), (0, 0, 0.0025))
    parts.append(_finish("inlet_pins", bm, chrome))
    bm = bmesh.new()
    a = math.radians(35.0)
    for i in range(4):
        _box(bm, (CX, 0.1362, 0.239 + 0.011 * i), (0.055, 0, 0),
             (0, 0.0032 * math.cos(a), -0.0032 * math.sin(a)), (0, 0.0009 * math.sin(a), 0.0009 * math.cos(a)))
    parts.append(_finish("rear_louvres", bm, steel))
    return parts


def _turned_walnut():
    """Walnut for a 28 mm turning; mat_wood lays its growth rings out for furniture boards."""
    mat = mat_wood("espresso_walnut", species="walnut", finish="satin", wear=0.0, grain_axis="Y", seed=7.0,
                   color_override=((0.235, 0.135, 0.072), (0.060, 0.032, 0.017)))
    tree = mat.node_tree
    wave = next(node for node in tree.nodes if node.type == "TEX_WAVE")
    # 2.6 mm rings that wander gently; the stock 6 mm rings with heavy distortion read as blotches at this size.
    for socket, value in (("Scale", 10.0), ("Distortion", 2.5), ("Detail", 2.0), ("Detail Scale", 1.0)):
        wave.inputs[socket].default_value = value
    # Pith 60 mm below the handle: the sides show straight edge-on lines, the butt shows arcs.
    wave.inputs["Vector"].links[0].from_node.inputs["Location"].default_value = (-0.16, 0.0, -1.43)
    for mapping in [node for node in tree.nodes if node.type == "MAPPING"]:
        align = tree.nodes.new("ShaderNodeVectorRotate")  # grain follows the tilted handle, not world Y
        align.rotation_type = "X_AXIS"
        align.inputs["Angle"].default_value = -HANDLE_DROP
        tree.links.new(mapping.inputs["Vector"].links[0].from_socket, align.inputs["Vector"])
        tree.links.new(align.outputs["Vector"], mapping.inputs["Vector"])
    return mat


def _check_lod1_split(objects):
    """Fail the build if generate_lod1 would reach past the carriers into the panels, cup rail or group head."""
    tris = {obj.name: sum(len(face.vertices) - 2 for face in obj.data.polygons) for obj in objects}
    collapsed = {name for name, count in tris.items() if count >= 320}
    saved, total = 0.33 * sum(tris[name] for name in collapsed), sum(tris.values())
    if collapsed != LOD1_CARRIERS or saved < 0.125 * total:
        raise ValueError(f"LOD1 split broken: {sorted(collapsed)} save {saved:.0f} of {total} tris")


def build() -> dict:
    steel = mat_metal("espresso_brushed_steel", kind="brushed_steel", wear=0.08, seed=3.0)
    chrome = mat_metal("espresso_chrome", kind="chrome", wear=0.05, seed=5.0)
    walnut = _turned_walnut()
    rubber = mat_rubber("espresso_rubber", seed=9.0)
    black = mat_plastic("espresso_black_fascia", color=(0.022, 0.023, 0.026), roughness=0.32, seed=11.0)
    ivory = mat_plastic("espresso_dial_ivory", color=(0.86, 0.83, 0.74), roughness=0.45, seed=13.0)
    red = mat_plastic("espresso_needle_red", color=(0.55, 0.04, 0.03), roughness=0.40, seed=15.0)
    glass = mat_glass("espresso_gauge_glass", alpha=0.18)
    lamps = [
        mat_emissive("espresso_lamp_green", color=(0.20, 1.00, 0.35), strength=2.5),
        mat_emissive("espresso_lamp_amber", color=(1.00, 0.55, 0.12), strength=2.5),
        mat_emissive("espresso_lamp_red", color=(1.00, 0.14, 0.08), strength=2.5),
    ]
    controls, glass_objects = _controls(chrome, black, ivory, red, lamps, glass)
    opaque = (
        _body(steel, rubber, black) + controls + _brew_group(chrome, walnut) + _steam_wand(chrome, rubber)
        + _cup_rail(steel, chrome) + _rear_panel(steel, black, chrome)
    )
    _check_lod1_split(opaque + glass_objects)
    return {"objects": opaque, "glass_objects": glass_objects}
