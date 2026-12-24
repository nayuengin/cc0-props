"""Sculpted ceramic vase with botanical stems. Original procedural geometry, CC0 1.0."""

import math
from bisect import bisect_left
from itertools import accumulate, chain

import bmesh
from mathutils import Vector

from pipeline.craft_lib import catmull_rom_chain, new_mesh_object
from pipeline.pbr_materials import _add_obj_coord, _init_mat, _mix_color, mat_ceramic, mat_wood

PROP_META = {
    "id": "dried-reed-ceramic-vase",
    "name_ja": "マット陶器フラワーベースとドライ枝",
    "name_en": "Sculpted Ceramic Vase with Botanical Stems",
    "category": "plants",
    "budget_tier": "medium",
    "tex_res": 2048,
    "tags": [
        "花瓶", "フラワーベース", "ドライフラワー", "ユーカリ", "陶器", "インテリア",
        "vase", "stoneware", "amphora", "dried stems", "eucalyptus", "decor",
    ],
    "description_ja": (
        "砂色のマットな炻器で作った双耳のアンフォラ型フラワーベースです。"
        "口縁から底まで実際の肉厚があり、高台は素焼きのまま残しています。"
        "ドライユーカリ4本と実付きの枝3本を、内底から口縁にもたせて左右非対称に生けました。"
    ),
    "description_en": (
        "Twin-handled amphora vase in matte sand stoneware with real wall thickness from lip to floor "
        "and an unglazed foot ring. Four dried eucalyptus stems and three seed-pod stems stand on the "
        "inner floor, lean on the lip and fan out asymmetrically."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("foot-ring-ground-contact", (0.0, -0.040, 0.022), (0.06, -0.20, 0.07)),
        ("handle-luted-joints", (0.060, 0.0, 0.200), (0.10, -0.24, 0.07)),
        ("mouth-lip-and-stems", (0.0, 0.0, 0.262), (0.05, -0.20, 0.15)),
        ("leaves-and-seed-pods", (0.0, 0.0, 0.420), (0.06, -0.34, 0.06)),
    ],
    "cross_sections": [
        ("Cut Y=0 (wall, handles, lip)", "Y", 0.0),
        ("Cut X=0 (wall, floor, stems)", "X", 0.0),
    ],
}

SEG = 40  # 9 deg per facet on every visible vase contour
SEG_HALF = 20  # foot underside and throat
SEG_INNER = 10  # hidden cavity below the neck

FOOT_RECESS = ((0.0300, 0.0045), (0.0345, 0.0))
GLAZE_LINE_Z = 0.0100
FOOT_RING = ((0.0430, 0.0), (0.0420, GLAZE_LINE_Z))
# The glaze starts 0.7 mm proud of the clay: that ledge is the colour border and splits the UV islands there.
OUTLINE = (
    (0.0427, GLAZE_LINE_Z),
    (0.0535, 0.0340),
    (0.0626, 0.0610),
    (0.0698, 0.1003),
    (0.0692, 0.1303),
    (0.0639, 0.1537),
    (0.0548, 0.1737),
    (0.0419, 0.1915),
    (0.0344, 0.2079),
    (0.0306, 0.2245),
    (0.0301, 0.2425),
    (0.0329, 0.2583),
)
BODY_SPANS = 18
LIP = ((0.0331, 0.2608), (0.0319, 0.2631), (0.0297, 0.2642), (0.0274, 0.2634), (0.0262, 0.2614))
THROAT = (0.0254, 0.2500)
INNER = ((0.0228, 0.2240), (0.0560, 0.1480), (0.0560, 0.0640), (0.0340, 0.0140))

HANDLE_LOW, HANDLE_HIGH = 0.1585, 0.2385  # wall heights of the two luted joints
HANDLE_SPANS = 16
HANDLE_SIDES = 10
HANDLE_END = (0.0041, 0.0066)  # half thickness / half width where the strap meets its pads
# (growth of the strap section, lift above the wall): concave fillet, thin pad, then an edge sunk under the wall
HANDLE_FLARE = ((0.0005, 0.0036), (0.0018, 0.0013), (0.0038, 0.0003), (0.0066, -0.0004))

LIP_CONTACT = (0.0249, 0.2605)  # stem axis radius / height where each stem rests on the lip
STEM_BASE = (0.0220, 0.0130)  # 1 mm into the inner floor
STEM_SWIRL = math.radians(140.0)  # hand-tied spiral keeps crossing stems apart inside the vase

# azimuth at the lip (deg), tip azimuth (deg), tip radius, tip height
STEMS = (
    (-8.0, 2.0, 0.094, 0.372),
    (42.0, 38.0, 0.046, 0.493),
    (95.0, 98.0, 0.090, 0.424),
    (150.0, 150.0, 0.078, 0.462),
    (200.0, 188.0, 0.091, 0.404),
    (252.0, 262.0, 0.088, 0.352),
    (305.0, 300.0, 0.070, 0.436),
)
# stem -> (position along stem, side, length, width, spread deg, roll deg)
LEAVES = {
    1: (
        (0.34, 1, 0.044, 0.021, 52.0, 14.0),
        (0.56, -1, 0.041, 0.020, 50.0, -12.0),
        (0.78, 1, 0.034, 0.016, 44.0, 10.0),
        (1.00, -1, 0.029, 0.012, 8.0, 0.0),
    ),
    3: (
        (0.38, -1, 0.042, 0.021, 54.0, -14.0),
        (0.62, 1, 0.038, 0.018, 48.0, 12.0),
        (1.00, 1, 0.032, 0.014, 10.0, 0.0),
    ),
    4: (
        (0.36, 1, 0.040, 0.020, 52.0, 16.0),
        (0.64, -1, 0.036, 0.017, 46.0, -10.0),
        (1.00, -1, 0.031, 0.013, 6.0, 8.0),
    ),
    6: (
        (0.32, -1, 0.043, 0.021, 50.0, 12.0),
        (0.52, 1, 0.040, 0.019, 52.0, -14.0),
        (0.76, -1, 0.034, 0.016, 44.0, 10.0),
        (1.00, 1, 0.030, 0.013, 8.0, 0.0),
    ),
}
# stem -> (position along stem, side, length, radius, spread deg)
PODS = {
    0: ((0.58, 1, 0.017, 0.0052, 48.0), (0.80, -1, 0.016, 0.0048, 46.0), (1.0, 1, 0.020, 0.0058, 0.0)),
    2: ((0.70, -1, 0.017, 0.0052, 48.0), (1.0, 1, 0.020, 0.0060, 0.0)),
    5: ((0.52, -1, 0.017, 0.0052, 50.0), (0.76, 1, 0.016, 0.0048, 46.0), (1.0, 1, 0.020, 0.0058, 0.0)),
}


def _ring(bm, radius, z, count):
    return [
        bm.verts.new((radius * math.cos(2 * math.pi * i / count), radius * math.sin(2 * math.pi * i / count), z))
        for i in range(count)
    ]


def _bridge(bm, ring_a, ring_b):
    """Join two rings whose vertex counts are equal or an integer multiple apart."""
    if len(ring_a) == len(ring_b):
        n = len(ring_a)
        for i in range(n):
            j = (i + 1) % n
            bm.faces.new((ring_a[i], ring_a[j], ring_b[j], ring_b[i]))
        return
    fine, coarse = (ring_a, ring_b) if len(ring_a) > len(ring_b) else (ring_b, ring_a)
    k = len(fine) // len(coarse)
    half = (k + 1) // 2
    for i, c0 in enumerate(coarse):
        c1 = coarse[(i + 1) % len(coarse)]
        run = [fine[(i * k + j) % len(fine)] for j in range(k + 1)]
        for j in range(k):
            bm.faces.new((run[j], run[j + 1], c0 if j < half else c1))
        bm.faces.new((run[half], c1, c0))


def _finish(name, bm, mat, smooth_deg):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth_deg, weighted_normal=False)


def _skin(bm, rings):
    """Bridge consecutive rings and cap both ends."""
    for a, b in zip(rings, rings[1:]):
        _bridge(bm, a, b)
    bm.faces.new(rings[0])
    bm.faces.new(rings[-1])


def _spindle(bm, start, rings, end):
    """Closed skin from a point through equal rings to a point; returns its vertices in input order."""
    verts = [bm.verts.new(p) for p in (start, *chain.from_iterable(rings), end)]
    n = len(rings[0])
    loops = [verts[1 + i * n:1 + (i + 1) * n] for i in range(len(rings))]
    for a, b in zip(loops, loops[1:]):
        _bridge(bm, a, b)
    for tip, loop in ((verts[0], loops[0]), (verts[-1], loops[-1])):
        for i in range(n):
            bm.faces.new((tip, loop[i], loop[(i + 1) % n]))
    return verts


def _tube(bm, points, radii, count, ref):
    """Rings along a path; radii are (across ref, along ref) half-widths per point."""
    dirs = [(b - a).normalized() for a, b in zip(points, points[1:])]
    rings = []
    for i, p in enumerate(points):
        t = (dirs[max(i - 1, 0)] + dirs[min(i, len(dirs) - 1)]).normalized()
        v = (ref - t * ref.dot(t)).normalized()
        u = t.cross(v)
        ru, rv = radii[i]
        rings.append([
            bm.verts.new(p + u * (ru * math.cos(2 * math.pi * k / count)) + v * (rv * math.sin(2 * math.pi * k / count)))
            for k in range(count)
        ])
    return rings


def _resample(dense, count):
    """Pick count + 1 points so every span covers an equal share of arc length and of turning."""
    spans = [b - a for a, b in zip(dense, dense[1:])]
    turns = [0.0] + [a.angle(b) for a, b in zip(spans, spans[1:])]
    length, turning = sum(s.length for s in spans), sum(turns)
    reach = [0.0, *accumulate(s.length / length + t / turning for s, t in zip(spans, turns))]
    return [dense[bisect_left(reach, reach[-1] * (k / count))] for k in range(count + 1)]


BODY = _resample(catmull_rom_chain([Vector((r, 0.0, z)) for r, z in OUTLINE], 40), BODY_SPANS)


def _radius(z):
    a, b = next((a, b) for a, b in zip(BODY, BODY[1:]) if z <= b.z)
    return a.x + (b.x - a.x) * (z - a.z) / (b.z - a.z)


def _wall(y, z):
    """Point and outward normal on the +X side of the glazed wall."""
    r = _radius(z)
    rise = (_radius(z + 0.004) - _radius(z - 0.004)) / 0.008
    x = math.sqrt(r * r - y * y)
    return Vector((x, y, z)), Vector((x / r, y / r, -rise)).normalized()


def _vase_body(glaze, raw_clay):
    bm = bmesh.new()
    outer = (*FOOT_RING, *((p.x, p.z) for p in BODY), *LIP)
    sections = ((FOOT_RECESS, SEG_HALF), (outer, SEG), ((THROAT,), SEG_HALF), (INNER, SEG_INNER))
    _skin(bm, [_ring(bm, r, z, count) for profile, count in sections for r, z in profile])
    body = _finish("vase_body", bm, glaze, 50.0)
    body.data.materials.append(raw_clay)
    for poly in body.data.polygons:
        if poly.center.z < GLAZE_LINE_Z - 0.001:
            poly.material_index = 1
    return body


def _handle(name, sign, glaze):
    """Strap handle leaving the wall square at both ends, each flared into a pad that follows the wall."""
    low, low_out = _wall(0.0, HANDLE_LOW)
    high, high_out = _wall(0.0, HANDLE_HIGH)
    c0, c1 = low + low_out * 0.036, high + high_out * 0.056
    dense = [
        low * (1 - t) ** 3 + c0 * (3 * t * (1 - t) ** 2) + c1 * (3 * t * t * (1 - t)) + high * t ** 3
        for t in (k / 160 for k in range(161))
    ]
    arc = _resample([p for p in dense if min((p - low).length, (p - high).length) > 0.0075], HANDLE_SPANS)
    swell = [(2 * k / HANDLE_SPANS - 1) ** 4 for k in range(HANDLE_SPANS + 1)]
    radii = [(0.0036 + 0.0005 * e, 0.0058 + 0.0008 * e) for e in swell]
    bm = bmesh.new()

    def pad(z_mid, up, growth, lift):
        ring = []
        for k in range(HANDLE_SIDES):
            a = 2 * math.pi * k / HANDLE_SIDES
            point, normal = _wall(
                (HANDLE_END[1] + growth) * math.sin(a), z_mid + up * (HANDLE_END[0] + growth) * math.cos(a)
            )
            ring.append(bm.verts.new(point + normal * lift))
        return ring

    _skin(bm, [
        *(pad(HANDLE_LOW, 1, *flare) for flare in reversed(HANDLE_FLARE)),
        *_tube(bm, arc, radii, HANDLE_SIDES, Vector((0.0, 1.0, 0.0))),
        *(pad(HANDLE_HIGH, -1, *flare) for flare in HANDLE_FLARE),
    ])
    for vert in bm.verts:
        vert.co.x *= sign
    # 80 deg keeps the fillet smooth but stops the buried end cap from darkening the pad edge
    return _finish(name, bm, glaze, 80.0)


def _polar(azimuth, radius, z):
    return Vector((radius * math.cos(azimuth), radius * math.sin(azimuth), z))


def _stem_curve(spec):
    """Return base point, lip point and the Bezier evaluator for the part above the lip."""
    lip_az, tip_az, tip_r, tip_z = spec
    az = math.radians(lip_az)
    base = _polar(az + STEM_SWIRL, *STEM_BASE)
    lip = _polar(az, *LIP_CONTACT)
    tip = _polar(math.radians(tip_az), tip_r, tip_z)
    ctrl = lip + (lip - base).normalized() * ((tip - lip).length * 0.52)

    def at(t):
        point = lip * (1 - t) ** 2 + ctrl * (2 * t * (1 - t)) + tip * t ** 2
        tangent = ((ctrl - lip) * (1 - t) + (tip - ctrl) * t).normalized()
        return point, tangent

    return base, at


FACING = Vector((0.0, -0.72, 0.69))  # blades turn toward the viewer and the light


def _branch_dir(tangent, side, spread_deg):
    lateral = tangent.cross(FACING).normalized() * side
    a = math.radians(spread_deg)
    return (tangent * math.cos(a) + lateral * math.sin(a)).normalized()


# (position along the midrib, half-width factor): tapered base, full middle, acute tip = 12-point outline
LEAF_STATIONS = ((0.10, 0.16), (0.26, 0.72), (0.48, 1.0), (0.72, 0.72), (0.90, 0.30))
LEAF_AXES = "leaf_axes"  # per vertex (along the midrib, across in half-widths), read by the vein shader


def _leaf(bm, axes, base, axis, length, width, roll_deg):
    """Closed thin blade: both halves cupped up from a raised midrib, tip curling back."""
    normal = (FACING - axis * FACING.dot(axis)).normalized()
    side = axis.cross(normal)
    roll = math.radians(roll_deg)

    def at(u, w, lift):
        a = roll * (0.4 + u)
        s = side * math.cos(a) + normal * math.sin(a)
        n = normal * math.cos(a) - side * math.sin(a)
        return base + axis * (length * u) + s * w + n * (lift - 0.20 * length * u * u)

    half = width * 0.5
    rings, marks = [], [(0.0, 0.0, 0.0)]
    for u, factor in LEAF_STATIONS:
        edge = half * factor
        rib = 0.0007 * (1.0 - 0.5 * u)
        section = (
            (-edge, 0.22 * edge), (-rib, 0.0003), (0.0, 0.0008), (rib, 0.0003), (edge, 0.22 * edge), (0.0, -0.0005),
        )
        rings.append([at(u, w, lift) for w, lift in section])
        marks += [(u, w / half, 0.0) for w, _ in section]
    marks.append((1.0, 0.0, 0.0))
    for vert, mark in zip(_spindle(bm, at(0.0, 0.0, 0.0), rings, at(1.0, 0.0, 0.0)), marks):
        vert[axes] = mark


POD_PROFILE = ((0.10, 0.50), (0.28, 0.92), (0.50, 1.0), (0.70, 0.74), (0.84, 0.28))  # round body, short beak


def _pod(bm, base, axis, length, radius):
    a = axis.orthogonal().normalized()
    b = axis.cross(a)
    spokes = [a * math.cos(math.pi * k / 3) + b * math.sin(math.pi * k / 3) for k in range(6)]
    rings = [[base + axis * (length * u) + s * (radius * f) for s in spokes] for u, f in POD_PROFILE]
    _spindle(bm, base, rings, base + axis * length)


def _leaf_material():
    """Dried eucalyptus: a midrib and fine side veins drawn along each leaf's own axes."""
    mat, nt, bsdf, _ = _init_mat("dried_eucalyptus")

    def calc(operation, a, b=0.0):
        node = nt.nodes.new("ShaderNodeMath")
        node.operation = operation
        for socket, value in zip(node.inputs, (a, b)):
            if isinstance(value, float):
                socket.default_value = value
            else:
                nt.links.new(value, socket)
        return node.outputs["Value"]

    def line(distance, reach):
        """1 on the line itself, falling to 0 at `reach`."""
        return calc("MAXIMUM", calc("SUBTRACT", 1.0, calc("DIVIDE", distance, reach)), 0.0)

    marks = nt.nodes.new("ShaderNodeAttribute")
    marks.attribute_name = LEAF_AXES
    axes = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(marks.outputs["Vector"], axes.inputs["Vector"])
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 70.0
    nt.links.new(_add_obj_coord(nt, seed=5.0), noise.inputs["Vector"])
    mottle = noise.outputs["Fac"]

    across = calc("ABSOLUTE", axes.outputs["Y"])
    sweep = calc("MULTIPLY", calc("POWER", across, 1.4), 2.2)  # side veins bend toward the tip
    stagger = calc("MULTIPLY", calc("LESS_THAN", axes.outputs["Y"], 0.0), 0.5)  # and alternate left / right
    phase = calc("SUBTRACT", calc("MULTIPLY", axes.outputs["X"], 10.0), sweep)
    phase = calc("ADD", calc("ADD", phase, stagger), calc("MULTIPLY", mottle, 0.6))
    veins = calc("MULTIPLY", line(calc("PINGPONG", phase, 0.5), 0.16), 0.65)
    lines = calc("MAXIMUM", veins, line(across, 0.13))

    blade = _mix_color(nt, mottle, (0.33, 0.36, 0.25), (0.43, 0.44, 0.31))
    color = _mix_color(nt, calc("MULTIPLY", lines, 0.8), blade, (0.58, 0.55, 0.39))
    nt.links.new(color, bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.62
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.6
    bump.inputs["Distance"].default_value = 0.0004
    nt.links.new(lines, bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def _botanicals():
    stem_bm, leaf_bm, pod_bm = bmesh.new(), bmesh.new(), bmesh.new()
    axes = leaf_bm.verts.layers.float_vector.new(LEAF_AXES)
    for idx, spec in enumerate(STEMS):
        base, at = _stem_curve(spec)
        points = [base] + [at(k / 6)[0] for k in range(7)]
        # 308 triangles for all stems: LOD1 decimates parts from 320 up, which would flatten tubes this thin
        radii = [(r, r) for r in (0.0019, 0.0018, 0.0017, 0.0016, 0.0015, 0.0013, 0.0011, 0.0009)]
        _skin(stem_bm, _tube(stem_bm, points, radii, 3, Vector((0.35, 0.94, 0.0))))
        for t, side, length, width, spread, roll in LEAVES.get(idx, ()):
            point, tangent = at(t)
            axis = _branch_dir(tangent, side, spread)
            _leaf(leaf_bm, axes, point - tangent * 0.0015, axis, length, width, roll)
        for t, side, length, radius, spread in PODS.get(idx, ()):
            point, tangent = at(t)
            axis = _branch_dir(tangent, side, spread)
            _pod(pod_bm, point - tangent * 0.0020, axis, length, radius)
    twig = mat_wood(
        "dried_twig", finish="matte", color_override=((0.36, 0.25, 0.14), (0.22, 0.14, 0.075)), seed=3.0
    )
    husk = mat_wood(
        "seed_husk", finish="matte", color_override=((0.34, 0.15, 0.07), (0.17, 0.07, 0.035)), seed=7.0
    )
    return [
        _finish("stems", stem_bm, twig, 180.0),
        _finish("leaves", leaf_bm, _leaf_material(), 75.0),
        _finish("seed_pods", pod_bm, husk, 180.0),
    ]


def build() -> dict:
    glaze = mat_ceramic("sand_stoneware", color=(0.62, 0.53, 0.41), glaze="matte", seed=1.0)
    raw_clay = mat_ceramic("raw_clay_foot", color=(0.42, 0.28, 0.18), glaze="terracotta", seed=2.0)
    objects = [
        _vase_body(glaze, raw_clay),
        _handle("handle_right", 1.0, glaze),
        _handle("handle_left", -1.0, glaze),
        *_botanicals(),
    ]
    return {"objects": objects, "glass_objects": []}
