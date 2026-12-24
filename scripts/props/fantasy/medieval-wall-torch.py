"""Forged iron medieval wall torch: original procedural geometry, CC0 1.0."""
import math

import bmesh
from mathutils import Vector

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import _add_obj_coord, _init_mat, _mix_color

PROP_META = {
    "id": "medieval-wall-torch",
    "name_ja": "鍛鉄ウォールトーチ（壁掛け松明）",
    "name_en": "Forged Iron Medieval Wall Torch",
    "category": "fantasy",
    "budget_tier": "small",
    "tex_res": 2048,
    "tags": [
        "松明", "たいまつ", "ウォールトーチ", "壁掛け", "中世", "ダンジョン", "城", "照明", "鍛鉄",
        "torch", "wall torch", "sconce", "medieval", "dungeon", "castle", "light", "wrought iron",
    ],
    "description_ja": (
        "菱形の鍛鉄プレートを4本の角頭ボルトで壁に留めた、中世風の壁掛け松明です。リベット留めの2つのリング金具が、"
        "焦げたオーク材の柄を斜め前へ傾けて支えています。先端の火受けかごには松脂を染み込ませた布を巻き、"
        "その上に暖かく光る炎を立体で造形しました。"
    ),
    "description_en": (
        "A medieval wall torch: a pointed diamond backplate of forged iron held by four square-headed bolts, twin "
        "riveted ring brackets gripping a charred oak shaft that leans out from the wall, and an iron ember basket "
        "packed with pitch-soaked cloth under a sculpted, warmly glowing flame."
    ),
    "collider_mode": "convex",
    "wall_mounted": True,
    "closeup_targets": [
        ("backplate_bolts_wall_contact", (0.030, 0.112, 0.180), (0.24, -0.34, 0.10)),
        ("lower_ring_arm_ferrule", (0.0, 0.050, 0.090), (0.30, -0.20, 0.05)),
        ("upper_ring_arm_rivets", (0.0, 0.040, 0.272), (0.30, -0.18, 0.10)),
        ("ember_basket_flame", (0.0, -0.066, 0.425), (0.18, -0.36, 0.12)),
    ],
    "cross_sections": [
        ("shaft_cup_bracket_side", "X", 0.002),
        ("ember_basket_front", "Y", -0.060),
    ],
}

UP = Vector((0.0, 0.0, 1.0))
WALL_Y = 0.120  # back face of the plate, flush to the wall

# Torch frame: s runs up the leaning shaft, BACK is the radial direction facing the wall.
LEAN = math.radians(20.0)
BUTT = Vector((0.0, 0.067, 0.032))
AXIS = Vector((0.0, -math.sin(LEAN), math.cos(LEAN)))
SIDE = Vector((1.0, 0.0, 0.0))
BACK = Vector((0.0, math.cos(LEAN), math.sin(LEAN)))


def _axial(r, angle, s):
    return BUTT + AXIS * s + SIDE * (r * math.cos(angle)) + BACK * (r * math.sin(angle))


def _bridge(bm, a, b):
    """Skin two closed loops; one may be a whole multiple coarser (a thinned hidden row, or a single apex vertex)."""
    fine, coarse = (a, b) if len(a) >= len(b) else (b, a)
    step = len(fine) // len(coarse)
    for i, near in enumerate(coarse):
        run = [fine[(i * step + k) % len(fine)] for k in range(step + 1)]
        for p, q in zip(run[:-2], run[1:-1]):
            bm.faces.new((p, q, near))
        last = (run[-2], run[-1], coarse[(i + 1) % len(coarse)], near)
        bm.faces.new(last if len(coarse) > 1 else last[:3])


def _shell(name, loops, mat, smooth=35.0, ring=False):
    """Skin closed loops into a watertight shell; ring=True joins the last loop back to the first."""
    bm = bmesh.new()
    rows = [[bm.verts.new(p) for p in loop] for loop in loops]
    for a, b in zip(rows, rows[1:] + rows[:1] if ring else rows[1:]):
        _bridge(bm, a, b)
    if not ring:
        for cap in (rows[0], rows[-1]):
            if len(cap) > 2:
                bm.faces.new(cap)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth)


def _turned(name, profile, segs, mat, smooth=50.0, ring=False):
    """Revolve (r, s, thin) rows about the shaft axis; thin divides the segments of rows buried out of sight."""
    loops = [[_axial(r, k * math.tau * thin / segs, s) for k in range(segs // thin)] for r, s, thin in profile]
    return _shell(name, loops, mat, smooth, ring)


def _inset(outline, d):
    """Mitre-offset a counter-clockwise outline inward by d."""
    pts = [Vector(p) for p in outline]
    out = []
    for i, p in enumerate(pts):
        a = (p - pts[i - 1]).normalized()
        b = (pts[(i + 1) % len(pts)] - p).normalized()
        na, nb = Vector((-a.y, a.x)), Vector((-b.y, b.x))
        out.append(p + (na + nb) * (d / max(0.4, 1.0 + na.dot(nb))))
    return out


def _plaque(name, outline, y_back, y_front, bevel, mat):
    """Wall-parallel (x, z) plate with a hammered chamfer around its visible front."""
    loops = [
        [Vector((x, y, z)) for x, z in pts]
        for pts, y in ((outline, y_back), (outline, y_front + bevel), (_inset(outline, bevel * 1.5), y_front))
    ]
    return _shell(name, loops, mat)


def _backplate(iron, head_iron):
    """Diamond plate with hollow-ground sides, pinned by four pyramid-headed bolts.

    The bolts are named anchors because LOD1 drops small parts called bolt or rivet, and these are the wall fixing.
    """
    centre = Vector((0.0, 0.180))
    tips = [Vector(p) for p in ((0.0, 0.0), (0.080, 0.180), (0.0, 0.360), (-0.080, 0.180))]
    outline = []
    for a, b in zip(tips, tips[1:] + tips[:1]):
        pull = ((a + b) / 2).lerp(centre, 0.30)
        outline += [a.lerp(pull, t).lerp(pull.lerp(b, t), t) for t in (0.0, 0.33, 0.67)]
    parts = [_plaque("torch_backplate", outline, WALL_Y, WALL_Y - 0.007, 0.002, iron)]
    for i, (x, z, twist) in enumerate(((0.0, 0.042, 4), (0.056, 0.180, -7), (0.0, 0.318, -5), (-0.056, 0.180, 9))):
        def square(half, y):
            turns = (math.radians(45 + twist + 90 * k) for k in range(4))
            return [Vector((x + half * math.cos(a), y, z + half * math.sin(a))) for a in turns]

        loops = [square(0.0098, WALL_Y - 0.004), square(0.0092, WALL_Y - 0.0125), [Vector((x, WALL_Y - 0.0160, z))]]
        parts.append(_shell(f"torch_wall_head_anchor_{i}", loops, head_iron, smooth=10.0))
    return parts


def _ring_bracket(tag, s, foot_z, bends, iron, head_iron):
    """Riveted foot, tapering forged arm and a hoop that grips the shaft 1 mm under its surface."""
    foot = [(-0.012, foot_z - 0.026), (0.012, foot_z - 0.026), (0.012, foot_z + 0.026), (-0.012, foot_z + 0.026)]
    grip = [(0.0160, s - 0.008, 4), (0.0225, s - 0.008, 1), (0.0225, s + 0.008, 1), (0.0160, s + 0.008, 4)]
    start = Vector((0.0, 0.1105, foot_z))
    end = _axial(0.0195, math.pi / 2, s)
    arm = []
    for t in (k / bends for k in range(bends + 1)):
        p = start.lerp(end, t)
        p.z = start.z + (end.z - start.z) * t * t * (3.0 - 2.0 * t)
        w, h = 0.0070 - 0.0022 * t, 0.0066 - 0.0022 * t
        arm.append([p + Vector((x, 0.0, z)) for x, z in ((-w, -h), (w, -h), (w, h), (-w, h))])
    parts = [
        _plaque(f"torch_{tag}_bracket_foot", foot, WALL_Y - 0.0055, WALL_Y - 0.0120, 0.0015, iron),
        _shell(f"torch_{tag}_bracket_arm", arm, iron),
        _turned(f"torch_{tag}_bracket_ring", grip, 28, iron, smooth=35.0, ring=True),
    ]
    for up in (-1, 1):
        def dome(r, y):
            return [
                Vector((r * math.cos(k * math.tau / 10), y, foot_z + 0.0175 * up + r * math.sin(k * math.tau / 10)))
                for k in range(10 if r else 1)
            ]

        loops = [dome(0.0060, WALL_Y - 0.0112), dome(0.0046, WALL_Y - 0.0148), dome(0.0, WALL_Y - 0.0164)]
        parts.append(_shell(f"torch_{tag}_peened_head_{up}", loops, head_iron, smooth=60.0))
    return parts


def _shaft(oak):
    """Hand-drawn oak pole: a long even taper with one soft, one-sided knot eased over five loops."""
    loops = []
    for s in (-0.002, 0.115, 0.150, 0.167, 0.184, 0.214, 0.366):
        swell = 0.0024 * math.exp(-(((s - 0.167) / 0.019) ** 2))
        loops.append([
            _axial(0.0168 + 0.0034 * s + swell * (0.5 + 0.5 * math.cos(a + 1.05)) ** 2, a, s)
            for a in (k * math.tau / 18 for k in range(18))
        ])
    return _shell("torch_oak_shaft", loops, oak, smooth=50.0)


def _ember_basket(iron):
    """Socketed cup with a real wall, plus five claw straps forged up its flank."""
    cup = [
        (0.0165, 0.306, 4), (0.0228, 0.306, 1), (0.0238, 0.330, 1), (0.0390, 0.3415, 1),
        (0.0490, 0.358, 1), (0.0530, 0.3745, 1), (0.0490, 0.3765, 1), (0.0165, 0.343, 4),
    ]
    parts = [_turned("torch_ember_cup", cup, 28, iron, smooth=40.0, ring=True)]
    for i in range(5):
        a = math.radians(72 * i - 90)
        across = BACK * math.cos(a) - SIDE * math.sin(a)
        loops = []
        for r, s, w, t in ((0.0492, 0.358, 0.0058, 0.0020), (0.0538, 0.3755, 0.0052, 0.0020), (0.0560, 0.397, 0.0038, 0.0017)):
            loops.append([_axial(r + dr, a, s) + across * dw for dr, dw in ((-t, -w), (-t, w), (t, w), (t, -w))])
        loops.append([_axial(0.0500, a, 0.418)])
        parts.append(_shell(f"torch_basket_claw_{i}", loops, iron))
    return parts


def _pitch_cloth(mat):
    """Wrapped head seated on the bowl wall and swelling over the rim; the buried end rows are thinned."""
    wraps = (
        (0.0330, 0.3590, 0.0, 8), (0.0494, 0.3765, 0.0, 16), (0.0470, 0.3905, 0.0022, 16),
        (0.0360, 0.4035, 0.0020, 16), (0.0150, 0.4110, 0.0, 8),
    )
    loops = [
        [
            _axial(r * (1.0 + 0.022 * math.sin(5 * a + 1.7 * i)), a, s + tilt * math.sin(a + 0.6))
            for a in (k * math.tau / count for k in range(count))
        ]
        for i, (r, s, tilt, count) in enumerate(wraps)
    ]
    return _shell("torch_pitch_cloth", loops, mat, smooth=60.0)


def _tongue(name, stations, sides, flatten, mat):
    """Flame tongue through (x, y, z, r) stations; the oval section turns as it climbs, so its edges flow in a helix."""
    loops = []
    for i, (x, y, z, r) in enumerate(stations):
        loop = []
        for k in range(sides if r > 1e-5 else 1):
            a = k * math.tau / sides
            reach = r * (1.0 + flatten * math.cos(2 * a))
            loop.append(Vector((x + reach * math.cos(a + 0.17 * i), y + reach * math.sin(a + 0.17 * i), z)))
        loops.append(loop)
    return _shell(name, loops, mat, smooth=70.0)


def _flame(core, lick):
    """Teardrop core on an S-curve with two tongues forking out of its flanks; every root is a point buried below."""
    spine = []
    for t in (0.0, 0.06, 0.14, 0.22, 0.30, 0.39, 0.48, 0.58, 0.68, 0.78, 0.88, 1.0):
        sway = math.tau * t
        spine.append((
            0.010 * t * math.sin(sway), -0.069 - 0.006 * t * math.sin(sway - 0.9), 0.392 + 0.168 * t,
            0.0365 * abs(math.sin(math.pi * t ** 0.46)) ** 1.2,
        ))
    parts = [_tongue("torch_flame_core", spine, 12, 0.13, core)]
    forks = (
        (-0.55, ((0.0080, 0.406, 0.0), (0.0210, 0.423, 0.0125), (0.0310, 0.440, 0.0125),
                 (0.0375, 0.458, 0.0090), (0.0385, 0.476, 0.0048), (0.0330, 0.500, 0.0))),
        (2.45, ((0.0080, 0.412, 0.0), (0.0200, 0.431, 0.0120), (0.0285, 0.450, 0.0115),
                (0.0335, 0.470, 0.0080), (0.0335, 0.490, 0.0043), (0.0275, 0.515, 0.0))),
    )
    for i, (heading, stations) in enumerate(forks):
        path = []
        for k, (reach, z, r) in enumerate(stations):
            swirl = heading + 0.10 * k
            path.append((0.002 + reach * math.cos(swirl), -0.070 + reach * math.sin(swirl), z, r))
        parts.append(_tongue(f"torch_flame_lick_{i}", path, 8, 0.20, lick))
    return parts


def _math(nt, operation, a, b=0.0):
    """Math node; a and b may each be a socket or a number."""
    node = nt.nodes.new("ShaderNodeMath")
    node.operation = operation
    for socket, value in zip(node.inputs, (a, b)):
        if isinstance(value, (int, float)):
            socket.default_value = value
        else:
            nt.links.new(value, socket)
    return node.outputs["Value"]


def _vmath(nt, operation, a, b=None):
    """Vector Math node on socket a; b may be a socket or a constant tuple."""
    node = nt.nodes.new("ShaderNodeVectorMath")
    node.operation = operation
    nt.links.new(a, node.inputs[0])
    if isinstance(b, tuple):
        node.inputs[1].default_value = b
    elif b is not None:
        nt.links.new(b, node.inputs[1])
    return node.outputs["Value" if operation in {"DOT_PRODUCT", "LENGTH"} else "Vector"]


def _step(nt, value, lo, hi, out_lo=0.0, out_hi=1.0):
    """Smoothstep remap of a scalar socket; lo may exceed hi for a falling edge."""
    node = nt.nodes.new("ShaderNodeMapRange")
    node.interpolation_type = "SMOOTHSTEP"
    for key, number in zip(("From Min", "From Max", "To Min", "To Max"), (lo, hi, out_lo, out_hi)):
        node.inputs[key].default_value = number
    nt.links.new(value, node.inputs["Value"])
    return node.outputs["Result"]


def _noise(nt, vec, scale, detail=2.0):
    node = nt.nodes.new("ShaderNodeTexNoise")
    node.inputs["Scale"].default_value = scale
    node.inputs["Detail"].default_value = detail
    nt.links.new(vec, node.inputs["Vector"])
    return node.outputs["Fac"]


def _split(nt, vec):
    node = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(vec, node.inputs["Vector"])
    return tuple(node.outputs)


def _torch_coord(nt, stretch=(1.0, 1.0, 1.0), pith=(0.0, 0.0), skew=0.0):
    """Object space turned into the torch frame (x, toward the wall, up the shaft from the butt), then stretched."""
    turn = nt.nodes.new("ShaderNodeMapping")
    turn.inputs["Rotation"].default_value = (skew - LEAN, skew, 0.0)
    turn.inputs["Location"].default_value = (pith[0], pith[1] - BUTT.dot(BACK), -BUTT.dot(AXIS))
    nt.links.new(nt.nodes.new("ShaderNodeTexCoord").outputs["Object"], turn.inputs["Vector"])
    return _vmath(nt, "MULTIPLY", turn.outputs["Vector"], stretch)


def _wire(nt, bsdf, color, rough, height, depth, normal=None):
    """Feed colour, roughness and a relief of depth metres per unit height into the surface."""
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 1.0
    bump.inputs["Distance"].default_value = depth
    nt.links.new(height, bump.inputs["Height"])
    if normal is not None:
        nt.links.new(normal, bump.inputs["Normal"])
    nt.links.new(color, bsdf.inputs["Base Color"])
    nt.links.new(rough, bsdf.inputs["Roughness"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])


def _forged_iron(name, dent, depth, bright, seed):
    """Hammered gunmetal iron: softly clouded fire scale, soot in the recesses, arrises burnished by handling.

    The dents drive relief and roughness only: tinted, they read as printed spots instead of catching the light.
    Edges and recesses are ray-traced per texel (Bevel, AO): Pointiness is per vertex and washes flat on a low-poly part.
    """
    mat, nt, bsdf, _ = _init_mat(name)
    vec = _add_obj_coord(nt, seed=seed)
    grit = _noise(nt, vec, 420.0)
    wobble = _math(nt, "MULTIPLY", _math(nt, "SUBTRACT", _noise(nt, vec, 1.3 / dent), 0.5), 0.25)
    relief = _math(nt, "MULTIPLY", grit, 0.12)
    # Broad blows overlap under small sharp ones; the surface cuts each 3D cell off-centre, so every dent differs.
    for cell, reach, weight in ((dent * 1.9, 0.60, 1.6), (dent, 0.45, 1.0)):
        hammer = nt.nodes.new("ShaderNodeTexVoronoi")
        hammer.feature = "SMOOTH_F1"
        hammer.inputs["Scale"].default_value = 1.0 / cell
        hammer.inputs["Smoothness"].default_value = 0.35
        nt.links.new(vec, hammer.inputs["Vector"])
        bowl = _step(nt, _math(nt, "ADD", hammer.outputs["Distance"], wobble), 0.0, reach)
        relief = _math(nt, "ADD", relief, _math(nt, "MULTIPLY", bowl, weight))

    rounded = nt.nodes.new("ShaderNodeBevel")
    rounded.samples = 16
    rounded.inputs["Radius"].default_value = 0.0015
    shading = nt.nodes.new("ShaderNodeNewGeometry").outputs["Normal"]
    crevice = nt.nodes.new("ShaderNodeAmbientOcclusion")
    crevice.samples = 16
    crevice.inputs["Distance"].default_value = 0.012
    openness = crevice.outputs["AO"]
    worn = _step(nt, _vmath(nt, "DOT_PRODUCT", rounded.outputs["Normal"], shading), 0.985, 0.88)
    worn = _math(nt, "MULTIPLY", worn, _step(nt, openness, 0.55, 0.85))
    worn = _math(nt, "MULTIPLY", worn, _step(nt, grit, 0.32, 0.54))

    tone = _step(nt, _noise(nt, vec, 26.0, detail=5.0), 0.32, 0.68)
    color = _mix_color(nt, tone, tuple(0.66 * c for c in bright), bright)
    color = _mix_color(nt, _step(nt, openness, 0.95, 0.45, 0.0, 0.8), color, (0.022, 0.017, 0.014))
    color = _mix_color(nt, worn, color, (0.32, 0.315, 0.305))
    rough = _math(nt, "ADD", _step(nt, tone, 0.0, 1.0, 0.38, 0.28), _math(nt, "MULTIPLY", grit, 0.10))
    rough = _math(nt, "ADD", rough, _math(nt, "MULTIPLY", relief, 0.025))
    rough = _math(nt, "SUBTRACT", rough, _math(nt, "MULTIPLY", worn, 0.10))
    bsdf.inputs["Metallic"].default_value = 0.9
    _wire(nt, bsdf, color, rough, relief, depth, rounded.outputs["Normal"])
    return mat


def _charred_oak(name):
    """Oak pole: smooth growth bands round an off-axis pith, fine fibre, scorched black toward the basket."""
    mat, nt, bsdf, _ = _init_mat(name)
    grain = _torch_coord(nt, stretch=(1.0, 1.0, 0.15), pith=(0.014, 0.020), skew=0.06)
    rings = nt.nodes.new("ShaderNodeTexWave")
    rings.wave_type, rings.rings_direction = "RINGS", "Z"
    for key, number in (("Scale", 80.0), ("Distortion", 2.4), ("Detail", 1.0), ("Detail Scale", 0.35)):
        rings.inputs[key].default_value = number
    nt.links.new(grain, rings.inputs["Vector"])
    fibre = _noise(nt, _vmath(nt, "MULTIPLY", grain, (1.0, 1.0, 0.4)), 420.0, detail=3.0)
    latewood = _step(nt, rings.outputs["Fac"], 0.55, 0.95, 0.0, 0.55)
    tone = _math(nt, "SUBTRACT", _step(nt, fibre, 0.30, 0.66, 0.55, 1.0), latewood)
    color = _mix_color(nt, tone, (0.030, 0.018, 0.011), (0.140, 0.082, 0.043))
    along = _split(nt, _torch_coord(nt))[2]
    scorch = _step(nt, _math(nt, "ADD", along, _math(nt, "MULTIPLY", fibre, 0.05)), 0.250, 0.335, 0.0, 0.9)
    color = _mix_color(nt, scorch, color, (0.012, 0.010, 0.009))
    _wire(nt, bsdf, color, _step(nt, tone, 0.0, 1.0, 0.84, 0.60), tone, 0.00025)
    return mat


def _pitch_burlap(name):
    """Burlap strips wound in a climbing spiral: lapped ragged edges, glossy tar, embers round the flame root."""
    mat, nt, bsdf, _ = _init_mat(name)
    local = _torch_coord(nt)
    x, back, along = _split(nt, local)
    radius = _vmath(nt, "LENGTH", _vmath(nt, "MULTIPLY", local, (1.0, 1.0, 0.0)))
    climb = _math(nt, "SUBTRACT", along, _math(nt, "MULTIPLY", radius, 0.6))
    turn = _math(nt, "ARCTAN2", back, x)
    ragged = _noise(nt, local, 520.0)
    soak = _noise(nt, local, 60.0)

    # One 12.5 mm strip per turn; lap runs 0..1 from a strip's exposed edge to where the next one covers it.
    winding = _math(nt, "ADD", _math(nt, "MULTIPLY", climb, 80.0), _math(nt, "DIVIDE", turn, math.tau))
    lap = _math(nt, "FRACT", _math(nt, "ADD", winding, _math(nt, "MULTIPLY", ragged, 0.30)))
    warp = _math(nt, "SINE", _math(nt, "MULTIPLY", turn, 120.0))
    weave = _math(nt, "MULTIPLY", warp, _math(nt, "SINE", _math(nt, "MULTIPLY", climb, 2600.0)))

    dry = _math(nt, "MULTIPLY", _step(nt, weave, -1.0, 1.0), _step(nt, soak, 0.42, 0.60, 1.0, 0.25))
    color = _mix_color(nt, dry, (0.016, 0.012, 0.009), (0.120, 0.076, 0.040))
    fringe = _math(nt, "MULTIPLY", _step(nt, lap, 0.05, 0.12), _step(nt, lap, 0.32, 0.14))
    fringe = _math(nt, "MULTIPLY", fringe, _step(nt, ragged, 0.44, 0.58, 0.0, 0.85))
    color = _mix_color(nt, fringe, color, (0.230, 0.160, 0.095))
    color = _mix_color(nt, _step(nt, lap, 0.0, 0.07), (0.006, 0.005, 0.004), color)

    lifted = _math(nt, "SUBTRACT", 1.0, _math(nt, "MULTIPLY", lap, 0.6))
    lifted = _math(nt, "MULTIPLY", lifted, _step(nt, lap, 0.0, 0.12))
    height = _math(nt, "ADD", lifted, _math(nt, "MULTIPLY", weave, 0.10))
    _wire(nt, bsdf, color, _step(nt, soak, 0.42, 0.60, 0.88, 0.30), height, 0.0013)

    glow = _step(nt, _math(nt, "ADD", climb, _math(nt, "MULTIPLY", ragged, 0.010)), 0.383, 0.397)
    nt.links.new(_mix_color(nt, glow, (0.0, 0.0, 0.0), (0.50, 0.05, 0.002)), bsdf.inputs["Emission Color"])
    bsdf.inputs["Emission Strength"].default_value = 1.0
    return mat


def _fire(name, root_z, tip_z, seed):
    """Fire that ramps from a deep orange root through gold to a pale tip, streaked along the draught.

    The baked emission is doubled on export, so the stops stay dim and saturated to keep their hue once tone-mapped.
    """
    mat, nt, bsdf, _ = _init_mat(name)
    rise = _split(nt, _add_obj_coord(nt))[2]
    streak = _noise(nt, _add_obj_coord(nt, scale=(55.0, 55.0, 9.0), seed=seed), 1.0)
    streak = _math(nt, "MULTIPLY", _math(nt, "SUBTRACT", streak, 0.5), 0.55)
    stops = (
        (0.00, (0.26, 0.016, 0.0005)), (0.22, (0.50, 0.060, 0.0015)), (0.48, (0.72, 0.185, 0.006)),
        (0.76, (0.84, 0.360, 0.030)), (1.00, (1.00, 0.720, 0.280)),
    )
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    bands = ramp.color_ramp.elements
    while len(bands) < len(stops):
        bands.new(0.5)
    for band, (position, rgb) in zip(bands, stops):
        band.position, band.color = position, (*rgb, 1.0)
    nt.links.new(_math(nt, "ADD", _step(nt, rise, root_z, tip_z), streak), ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Emission Color"])
    nt.links.new(_mix_color(nt, 0.6, ramp.outputs["Color"], (0.0, 0.0, 0.0)), bsdf.inputs["Base Color"])
    bsdf.inputs["Emission Strength"].default_value = 1.0
    bsdf.inputs["Roughness"].default_value = 1.0
    return mat


def build() -> dict:
    iron = _forged_iron("torch_forged_iron", dent=0.011, depth=0.0010, bright=(0.165, 0.167, 0.175), seed=0.2)
    head_iron = _forged_iron("torch_head_iron", dent=0.006, depth=0.0003, bright=(0.250, 0.240, 0.225), seed=0.5)
    oak = _charred_oak("torch_charred_oak")
    burlap = _pitch_burlap("torch_pitch_cloth")
    core = _fire("torch_flame_core", root_z=0.400, tip_z=0.556, seed=0.3)
    lick = _fire("torch_flame_lick", root_z=0.420, tip_z=0.600, seed=0.7)

    ferrule = [(0.0110, -0.0215, 2), (0.0200, -0.0060, 1), (0.0200, 0.0160, 1)]
    parts = _backplate(iron, head_iron)
    parts += _ring_bracket("lower", 0.085, 0.112, 2, iron, head_iron)
    parts += _ring_bracket("upper", 0.255, 0.268, 4, iron, head_iron)
    parts.append(_shaft(oak))
    parts.append(_turned("torch_butt_ferrule", ferrule, 26, iron))
    parts += _ember_basket(iron)
    parts.append(_pitch_cloth(burlap))
    parts += _flame(core, lick)
    return {"objects": parts, "glass_objects": []}
