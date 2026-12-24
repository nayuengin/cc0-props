"""Strawberry shortcake slice on a porcelain plate with a cake fork. Original procedural work, CC0 1.0."""

import math

import bmesh
from mathutils import Matrix, Vector

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_ceramic, mat_foliage, mat_food, mat_metal

PROP_META = {
    "id": "strawberry-shortcake-slice",
    "name_ja": "苺ショートケーキ（皿・フォーク付き）",
    "name_en": "Strawberry Shortcake Slice & Fork",
    "category": "food",
    "budget_tier": "small",
    "tex_res": 2048,
    "tags": [
        "ショートケーキ", "苺", "ケーキ", "スイーツ", "カフェ", "皿", "フォーク",
        "strawberry shortcake", "cake", "dessert", "sweets", "cafe", "plate", "fork",
    ],
    "description_ja": (
        "白磁の皿に載せた苺のショートケーキ。3段のスポンジの間に生クリームと苺を2層はさみ、"
        "絞りクリームの上にヘタ付きの苺を丸ごと一粒飾りました。皿の縁にはケーキフォークを添えています。"
    ),
    "description_en": (
        "Japanese strawberry shortcake on white porcelain: three sponge layers, two layers of whipped cream "
        "and sliced strawberries, piped rosettes, a whole strawberry with its calyx and a steel cake fork."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("strawberry_on_rosette", (0.003, 0.003, 0.078), (0.05, -0.13, 0.06)),
        ("sponge_cream_strawberry_layers", (-0.006, -0.018, 0.036), (0.03, -0.17, 0.04)),
        ("fork_tines_on_rim", (-0.068, -0.052, 0.018), (-0.05, -0.13, 0.07)),
        ("plate_foot_ground_contact", (0.040, -0.070, 0.008), (0.07, -0.17, 0.04)),
    ],
    "cross_sections": [
        ("cake_layers_and_plate", "Y", 0.004),
        ("strawberry_and_rosette", "X", 0.003),
    ],
}

# (radius, z, segments); radius 0 is a pole. Runs from the underside out over the rim into the well.
PLATE = [
    (0.0, 0.0030, 1), (0.0480, 0.0030, 24), (0.0490, 0.0, 24), (0.0525, 0.0, 24), (0.0548, 0.0028, 36),
    (0.0915, 0.0146, 36), (0.0950, 0.0172, 36), (0.0938, 0.0184, 36),
    (0.0660, 0.0086, 36), (0.0600, 0.0068, 36), (0.0, 0.0068, 1),
]
WELL_Z = 0.0068
RIM_TOP = 0.0184

CAKE_R = 0.094
CAKE_ANGLE = math.radians(45.0)
CAKE_TIP = Vector((-0.054, -0.018, WELL_Z - 0.0002))
COAT = 0.0035
SPONGE, CREAM = 0, 1
CREAM_COLOR = (0.93, 0.90, 0.83)
LOW, HIGH = 0.0157, 0.0351  # mid heights of the two filling layers
# (height, outward bulge, material of the band above): 3 sponges, 2 cream layers, top frosting.
CAKE_ROWS = [
    (0.0000, 0.0, SPONGE), (0.0120, 0.0, CREAM), (LOW, 0.0004, CREAM),
    (0.0194, 0.0, SPONGE), (0.0314, 0.0, CREAM), (HIGH, 0.0004, CREAM),
    (0.0388, 0.0, SPONGE), (0.0508, 0.0, CREAM), (0.0540, 0.0003, CREAM), (0.0548, -0.0008, None),
]
CAKE_TOP = CAKE_TIP.z + CAKE_ROWS[-1][0]
FRUIT_HALF = 0.0030  # fruit ends here, so a film of cream stays between it and the sponge
# Berries sliced by the knife: (cut face, distance from the tip, height, half length, half height, tilt in degrees,
# heart). Heart 0 is an oval; higher values sharpen one end and notch the other. A centre on the edge of a layer
# leaves half a berry lying on the sponge.
BERRY_SECTIONS = [
    (0, 0.0205, LOW, 0.0039, 0.0030, 0.0, 0.0),
    (0, 0.0385, LOW, 0.0074, 0.0030, 5.0, 0.48),
    (0, 0.0585, LOW - FRUIT_HALF, 0.0082, 0.0060, 0.0, 0.0),
    (0, 0.0745, LOW - 0.0004, 0.0027, 0.0037, -80.0, 0.80),
    (0, 0.0850, LOW + 0.0002, 0.0035, 0.0028, 20.0, 0.0),
    (0, 0.0270, HIGH - FRUIT_HALF, 0.0070, 0.0058, 0.0, 0.0),
    (0, 0.0415, HIGH, 0.0033, 0.0031, 0.0, 0.0),
    (0, 0.0580, HIGH, 0.0078, 0.0031, 176.0, 0.52),
    (0, 0.0785, HIGH + FRUIT_HALF, 0.0078, 0.0057, 0.0, 0.0),
    (1, 0.0300, LOW, 0.0072, 0.0030, -4.0, 0.45),
    (1, 0.0455, LOW, 0.0035, 0.0030, 0.0, 0.0),
    (1, 0.0635, LOW - FRUIT_HALF, 0.0085, 0.0059, 0.0, 0.0),
    (1, 0.0810, LOW - 0.0004, 0.0027, 0.0036, -97.0, 0.80),
    (1, 0.0225, HIGH + 0.0004, 0.0027, 0.0035, 82.0, 0.75),
    (1, 0.0420, HIGH - FRUIT_HALF, 0.0078, 0.0060, 0.0, 0.0),
    (1, 0.0600, HIGH, 0.0047, 0.0029, 10.0, 0.0),
    (1, 0.0775, HIGH, 0.0070, 0.0031, 183.0, 0.48),
]

BERRY_H = 0.0262
BERRY = [
    (0.0036, 0.0010), (0.0074, 0.0050), (0.0104, 0.0108), (0.0119, 0.0165),
    (0.0117, 0.0210), (0.0098, 0.0243), (0.0062, 0.0259),
]

FORK_X0, FORK_Y = 0.0785, -0.048
FORK_PITCH = 0.0141  # dips the tines until the outer one lies on the rim
# (distance from the handle end, half width, centre height, thickness)
FORK_HANDLE = [
    (0.0000, 0.0020, 0.0192, 0.0020), (0.0018, 0.0038, 0.0192, 0.0020), (0.0055, 0.0047, 0.0192, 0.0020),
    (0.0105, 0.0050, 0.0192, 0.0020), (0.0300, 0.0044, 0.0203, 0.0020), (0.0600, 0.0031, 0.0216, 0.0021),
    (0.0850, 0.0025, 0.0212, 0.0021), (0.1000, 0.0032, 0.0196, 0.0019), (0.1070, 0.0054, 0.0187, 0.0017),
    (0.1140, 0.0081, 0.0178, 0.0016),
]
FORK_TINE = [
    (0.1205, 0.0021, 0.0174, 0.0016), (0.1325, 0.0018, 0.0178, 0.0016),
    (0.1435, 0.0015, 0.0190, 0.0016), (0.1550, 0.0007, 0.0216, 0.0013),
]
TINE_PITCH = 0.0069


# ---------------------------------------------------------------- materials

def _principled(mat):
    return next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")


def _feed(nt, socket, value):
    if isinstance(value, (int, float, tuple)):
        socket.default_value = value
    else:
        nt.links.new(value, socket)


def _math(nt, op, a, b=0.0):
    node = nt.nodes.new("ShaderNodeMath")
    node.operation = op
    _feed(nt, node.inputs[0], a)
    _feed(nt, node.inputs[1], b)
    return node.outputs[0]


def _remap(nt, value, lo, hi, out_lo=0.0, out_hi=1.0):
    node = nt.nodes.new("ShaderNodeMapRange")
    for i, v in enumerate((value, lo, hi, out_lo, out_hi)):
        _feed(nt, node.inputs[i], v)
    return node.outputs[0]


def _blend(nt, fac, a, b):
    node = nt.nodes.new("ShaderNodeMix")
    node.data_type = "RGBA"
    _feed(nt, node.inputs[0], fac)
    _feed(nt, node.inputs[6], a)
    _feed(nt, node.inputs[7], b)
    return node.outputs[2]


def _emboss(nt, bsdf, height, distance, strength):
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = strength
    bump.inputs["Distance"].default_value = distance
    nt.links.new(height, bump.inputs["Height"])
    nt.links.new(bsdf.inputs["Normal"].links[0].from_socket, bump.inputs["Normal"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])


def _sponge_material():
    """Golden genoise with fine, uneven air pores."""
    mat = mat_food("M_Sponge", kind="crumb", color=(0.84, 0.58, 0.24), seed=1.0)
    nt, bsdf = mat.node_tree, _principled(mat)
    base = bsdf.inputs["Base Color"].links[0].from_socket
    coord = nt.nodes.new("ShaderNodeTexCoord")
    cells = nt.nodes.new("ShaderNodeTexVoronoi")
    cells.inputs["Scale"].default_value = 760.0
    nt.links.new(coord.outputs["Object"], cells.inputs["Vector"])
    size = nt.nodes.new("ShaderNodeSeparateColor")
    nt.links.new(cells.outputs["Color"], size.inputs["Color"])
    radius = _remap(nt, size.outputs["Red"], 0.0, 1.0, 0.10, 0.46)
    pore = _remap(nt, _math(nt, "DIVIDE", cells.outputs["Distance"], radius), 0.0, 1.0, 1.0, 0.0)
    nt.links.new(_blend(nt, _math(nt, "MULTIPLY", pore, 0.55), base, (0.58, 0.31, 0.095, 1.0)),
                 bsdf.inputs["Base Color"])
    _emboss(nt, bsdf, _math(nt, "SUBTRACT", 1.0, pore), 0.0004, 0.5)
    return mat


def _berry_skin_material():
    """Glossy red skin with achenes laid out in staggered rows around the berry's own axis."""
    seeds, pitch = 9, 0.0043
    mat = mat_food("M_StrawberrySkin", kind="strawberry", color=(0.56, 0.018, 0.016), seed=2.0)
    nt, bsdf = mat.node_tree, _principled(mat)
    base = bsdf.inputs["Base Color"].links[0].from_socket
    local = nt.nodes.new("ShaderNodeAttribute")
    local.attribute_name = "lp"
    xyz = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(local.outputs["Vector"], xyz.inputs[0])
    x, y, z = xyz.outputs
    level = _math(nt, "DIVIDE", z, pitch)
    turn = _math(nt, "MULTIPLY", _math(nt, "ARCTAN2", y, x), seeds / math.tau)
    turn = _math(nt, "ADD", turn, _math(nt, "MULTIPLY", _math(nt, "FLOOR", level), 0.5))
    girth = _math(nt, "SQRT", _math(nt, "ADD", _math(nt, "MULTIPLY", x, x), _math(nt, "MULTIPLY", y, y)))
    across = _math(nt, "MULTIPLY", _math(nt, "SUBTRACT", _math(nt, "FRACT", turn), 0.5), girth)
    across = _math(nt, "MULTIPLY", across, math.tau / seeds / 0.00066)
    along = _math(nt, "MULTIPLY", _math(nt, "SUBTRACT", _math(nt, "FRACT", level), 0.5), pitch / 0.00102)
    dist = _math(nt, "SQRT", _math(nt, "ADD", _math(nt, "MULTIPLY", across, across),
                                   _math(nt, "MULTIPLY", along, along)))
    achene = _remap(nt, dist, 0.80, 1.15, 1.0, 0.0)
    nt.links.new(_blend(nt, achene, base, (0.74, 0.47, 0.12, 1.0)), bsdf.inputs["Base Color"])
    dimple = _math(nt, "ADD", _remap(nt, dist, 1.0, 2.3), _math(nt, "MULTIPLY", achene, 0.6))
    _emboss(nt, bsdf, dimple, 0.0008, 0.65)
    bsdf.inputs["Roughness"].default_value = 0.20
    return mat


def _section(nt, cut, side, s, z, half_len, half_height, tilt, heart):
    """Shape field of one sliced berry: 0 at its core, 1 on the skin."""
    place = nt.nodes.new("ShaderNodeMapping")
    place.vector_type = "TEXTURE"
    place.inputs["Location"].default_value = (s, z, side * 2 - 1)
    place.inputs["Rotation"].default_value = (0.0, 0.0, math.radians(tilt))
    place.inputs["Scale"].default_value = (half_len, half_height, 0.05)
    nt.links.new(cut, place.inputs["Vector"])
    xyz = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(place.outputs[0], xyz.inputs[0])
    p, q, off_face = xyz.outputs
    shape = nt.nodes.new("ShaderNodeCombineXYZ")
    p = _math(nt, "ADD", p, _math(nt, "MULTIPLY", _math(nt, "ABSOLUTE", q), heart))
    for socket, value in zip(shape.inputs, (p, q, off_face)):
        nt.links.new(value, socket)
    length = nt.nodes.new("ShaderNodeVectorMath")
    length.operation = "LENGTH"
    nt.links.new(shape.outputs[0], length.inputs[0])
    return length.outputs["Value"]


def _filling_material():
    """Whipped cream with the strawberry sections a knife leaves flush in both cut faces."""
    mat = mat_food("M_FruitCream", kind="cream", color=CREAM_COLOR, seed=4.0)
    nt, bsdf = mat.node_tree, _principled(mat)
    base = bsdf.inputs["Base Color"].links[0].from_socket
    cut = nt.nodes.new("ShaderNodeAttribute")
    cut.attribute_name = "cut"
    ripple = nt.nodes.new("ShaderNodeTexNoise")
    ripple.normalize = False
    ripple.inputs["Scale"].default_value = 230.0
    nt.links.new(cut.outputs["Vector"], ripple.inputs["Vector"])
    warp = nt.nodes.new("ShaderNodeVectorMath")
    warp.operation = "MULTIPLY_ADD"
    nt.links.new(ripple.outputs["Color"], warp.inputs[0])
    warp.inputs[1].default_value = (0.0012, 0.0005, 0.0)
    nt.links.new(cut.outputs["Vector"], warp.inputs[2])
    xyz = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(warp.outputs[0], xyz.inputs[0])

    dist, level = 10.0, 1.0
    for section in BERRY_SECTIONS:
        dist = _math(nt, "MINIMUM", dist, _section(nt, warp.outputs[0], *section))
    for middle in (LOW, HIGH, 0.0545):
        level = _math(nt, "MINIMUM", level, _math(nt, "ABSOLUTE", _math(nt, "SUBTRACT", xyz.outputs[1], middle)))

    fruit = _math(nt, "MULTIPLY", _remap(nt, dist, 0.95, 1.05, 1.0, 0.0),
                  _remap(nt, level, FRUIT_HALF - 0.0002, FRUIT_HALF + 0.0001, 1.0, 0.0))
    flesh = _blend(nt, _remap(nt, dist, 0.20, 0.72), (0.90, 0.60, 0.48, 1.0), (0.68, 0.055, 0.038, 1.0))
    flesh = _blend(nt, _remap(nt, dist, 0.78, 0.94), flesh, (0.50, 0.012, 0.012, 1.0))
    color = _blend(nt, _remap(nt, dist, 1.0, 1.14, 0.28, 0.0), base, (0.90, 0.50, 0.44, 1.0))
    color = _blend(nt, fruit, color, flesh)
    # The bake does not smooth material borders, so the cream fades to sponge colour just before the edge.
    crumb = _math(nt, "MULTIPLY", _remap(nt, level, 0.00325, 0.00355), _math(nt, "ABSOLUTE", xyz.outputs[2]))
    nt.links.new(_blend(nt, crumb, color, (0.77, 0.53, 0.22, 1.0)), bsdf.inputs["Base Color"])
    _feed(nt, bsdf.inputs["Roughness"], _remap(nt, fruit, 0.0, 1.0, bsdf.inputs["Roughness"].default_value, 0.20))
    return mat


# ---------------------------------------------------------------- geometry helpers

def _polar(r, a, z):
    return Vector((r * math.cos(a), r * math.sin(a), z))


def _bridge(bm, lower, upper):
    """Join two evenly spaced closed rings; densities may differ and a single vertex acts as a pole."""
    n, m = len(lower), len(upper)
    if n == m:
        for i in range(n):
            j = (i + 1) % n
            bm.faces.new((lower[i], lower[j], upper[j], upper[i]))
        return
    if n == 1 or m == 1:
        ring, pole = (upper, lower[0]) if n == 1 else (lower, upper[0])
        for i, v in enumerate(ring):
            bm.faces.new((v, ring[(i + 1) % len(ring)], pole))
        return
    i = j = 0
    while i < n or j < m:
        if j == m or (i < n and (i + 1) * m <= (j + 1) * n):
            bm.faces.new((lower[i], lower[(i + 1) % n], upper[j % m]))
            i += 1
        else:
            bm.faces.new((lower[i % n], upper[(j + 1) % m], upper[j]))
            j += 1


def _finish(name, bm, mat, smooth):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth)


# ---------------------------------------------------------------- parts

def _plate(mat):
    bm = bmesh.new()
    rings = [[bm.verts.new(_polar(r, math.tau * i / n, z)) for i in range(n)] for r, z, n in PLATE]
    for lower, upper in zip(rings, rings[1:]):
        _bridge(bm, lower, upper)
    return _finish("PorcelainPlate", bm, mat, 50.0)


def _side_frame(side):
    """Direction along a cut face and its outward normal."""
    a = CAKE_ANGLE * side
    sign = 1.0 if side else -1.0
    return _polar(1.0, a, 0.0), Vector((-math.sin(a), math.cos(a), 0.0)) * sign


def _cake(sponge, cream):
    """Wedge body as one closed mesh; layers are material bands and 'cut' maps the knife faces for the fruit."""
    bm = bmesh.new()
    cut = bm.loops.layers.float_vector.new("cut")
    up = Vector((0.0, 0.0, 1.0))
    nose = -_polar(1.0, CAKE_ANGLE / 2, 0.0)
    tip = [bm.verts.new(CAKE_TIP + nose * off * 1.3 + up * z) for z, off, _ in CAKE_ROWS]
    reach = (0.0, 0.026, 0.050, 0.072, CAKE_R - COAT)
    grids = []
    for side in (0, 1):
        along, out = _side_frame(side)
        columns = [tip]
        for c, s in enumerate(reach[1:]):
            columns.append([
                bm.verts.new(CAKE_TIP + along * s + out * off
                             + up * (z + (0.0005 * math.sin(2.3 * c + 1.7 * k + 2.0 * side) if 0 < k < 8 else 0.0)))
                for k, (z, off, _) in enumerate(CAKE_ROWS)
            ])
        for c, (near, far) in enumerate(zip(columns, columns[1:])):
            for k, (_, _, band) in enumerate(CAKE_ROWS[:-1]):
                face = bm.faces.new((near[k], far[k], far[k + 1], near[k + 1]))
                face.material_index = band
                for loop, col, row in zip(face.loops, (c, c + 1, c + 1, c), (k, k, k + 1, k + 1)):
                    loop[cut] = (reach[col], CAKE_ROWS[row][0], side * 2 - 1)
        grids.append(columns)

    steps = [CAKE_ANGLE * i / 5 for i in range(6)]
    back = [[bm.verts.new(CAKE_TIP + _polar(r, a, z)) for a in steps]
            for r, z in ((CAKE_R, 0.0), (CAKE_R, 0.0500), (CAKE_R - 0.0011, 0.0535))]
    crown = [bm.verts.new(CAKE_TIP + _polar(CAKE_R - 0.0038, a, CAKE_ROWS[-1][0])) for a in steps[1:-1]]
    back.append([grids[0][-1][-1], *crown, grids[1][-1][-1]])
    faces = [(lo[i], lo[i + 1], hi[i + 1], hi[i]) for lo, hi in zip(back, back[1:]) for i in range(5)]
    for side, end in ((0, 0), (1, 5)):
        faces.append((*grids[side][-1], back[2][end], back[1][end], back[0][end]))
    for level, arc in ((0, back[0]), (-1, crown)):
        faces.append((tip[level], *[c[level] for c in grids[0][1:]], *arc,
                      *[c[level] for c in reversed(grids[1][1:])]))
    for corners in faces:
        bm.faces.new(corners).material_index = CREAM
    obj = _finish("CakeWedge", bm, sponge, 40.0)
    obj.data.materials.append(cream)
    return obj


def _rosette(bm, x, y, radius, lobes, steps, profile, peak, phase=0.0):
    """Star-tip piped dollop: rounded lobes wind around the axis as they rise and close in a soft, curled peak."""
    n = lobes * steps
    center = Vector((x, y, CAKE_TOP))
    rings = [
        [bm.verts.new(center + _polar(radius * k * (1.0 - groove * (1.0 - math.sin(math.pi * (i % steps) / steps))),
                                      phase + twist + math.tau * i / n, z)) for i in range(n)]
        for k, z, groove, twist in profile
    ]
    bm.faces.new(rings[0])
    for lower, upper in zip(rings, rings[1:]):
        _bridge(bm, lower, upper)
    _bridge(bm, rings[-1], [bm.verts.new(center + _polar(0.08 * radius, phase, peak))])


def _on_cake(dist, degrees):
    p = CAKE_TIP + _polar(dist, math.radians(degrees), 0.0)
    return p.x, p.y


def _rosettes(mat):
    """Kept as one object: above 320 triangles LOD1 thins the cream and leaves the cake, berry and fork whole."""
    bm = bmesh.new()
    # (radius factor, height, groove depth, twist)
    nest = [(0.94, -0.0008, 0.10, 0.0), (1.0, 0.0026, 0.17, 0.13),
            (0.86, 0.0064, 0.18, 0.34), (0.56, 0.0086, 0.16, 0.64)]
    kiss = [(0.94, -0.0008, 0.12, 0.0), (1.0, 0.0022, 0.20, 0.16),
            (0.80, 0.0056, 0.23, 0.46), (0.42, 0.0086, 0.22, 0.92)]
    _rosette(bm, *_on_cake(0.062, 22.5), 0.0146, 8, 4, nest, 0.0060)
    _rosette(bm, *_on_cake(0.079, 8.0), 0.0088, 6, 3, kiss, 0.0124, 0.3)
    _rosette(bm, *_on_cake(0.079, 37.0), 0.0088, 6, 3, kiss, 0.0124, 1.9)
    # Short diagonals follow the twisted lobes; long ones would crease across them.
    bmesh.ops.triangulate(bm, faces=bm.faces, quad_method="SHORT_EDGE")
    obj = _finish("PipedRosettes", bm, mat, 180.0)
    for edge in obj.data.edges:  # only the buried bases are sharp, so the lobes shade as soft cream
        edge.use_edge_sharp = all(obj.data.vertices[i].co.z < CAKE_TOP for i in edge.vertices)
    return obj


def _berry_place():
    """Tip pressed into the nest rosette, crown leaning a little toward the viewer."""
    x, y = _on_cake(0.062, 22.5)
    pivot = Matrix.Translation((0.0, 0.0, 0.0065))
    return (Matrix.Translation((x, y, CAKE_TOP + 0.0026)) @ pivot
            @ Matrix.Rotation(math.radians(12.0), 4, "X") @ pivot.inverted())


def _berry(mat):
    bm = bmesh.new()
    local = bm.verts.layers.float_vector.new("lp")
    n = 20
    rings = [[bm.verts.new((0.0, 0.0, 0.0))]]
    rings += [[bm.verts.new(_polar(r, math.tau * i / n, z)) for i in range(n)] for r, z in BERRY]
    rings.append([bm.verts.new((0.0, 0.0, BERRY_H - 0.0010))])
    for lower, upper in zip(rings, rings[1:]):
        _bridge(bm, lower, upper)
    for v in bm.verts:
        v[local] = v.co
    bm.transform(_berry_place())
    return _finish("WholeStrawberry", bm, mat, 60.0)


def _calyx(mat):
    """Seven folded sepals in one thin closed shell, rooted in the crown, plus a cut stem."""
    bm = bmesh.new()
    count = 7
    half = math.pi / count
    top, root = bm.verts.new((0.0, 0.0, 0.0272)), bm.verts.new((0.0, 0.0, 0.0244))
    notches = [bm.verts.new(_polar(0.0026, math.tau * i / count - half, 0.0256)) for i in range(count)]
    for i in range(count):
        a = math.tau * i / count
        lift = 0.0014 if i % 2 else 0.0
        reach = 0.0122 - 0.0012 * (i % 3)
        left, right = notches[i], notches[(i + 1) % count]
        edge_l = bm.verts.new(_polar(0.0068, a - 0.32, 0.0262 + 0.4 * lift))
        edge_r = bm.verts.new(_polar(0.0068, a + 0.32, 0.0262 + 0.4 * lift))
        point = bm.verts.new(_polar(reach, a + 0.06, 0.0246 + 1.6 * lift))
        for z, hub in ((0.0271, top), (0.0263, root)):
            rib = bm.verts.new(_polar(0.0062, a, z + 0.4 * lift))
            for p, q in ((hub, left), (left, edge_l), (edge_l, point), (point, edge_r), (edge_r, right), (right, hub)):
                bm.faces.new((p, q, rib))
    stem = [[bm.verts.new(_polar(r, math.tau * i / 5, z) + Vector((dx, 0.0, 0.0))) for i in range(5)]
            for r, z, dx in ((0.0012, 0.0258, 0.0), (0.0009, 0.0290, 0.0004), (0.0011, 0.0318, 0.0012))]
    bm.faces.new(stem[0])
    bm.faces.new(stem[-1])
    for lower, upper in zip(stem, stem[1:]):
        _bridge(bm, lower, upper)
    bm.transform(_berry_place())
    return _finish("StrawberryCalyx", bm, mat, 50.0)


def _fork_ring(bm, s, half, z, thick, y):
    """Six-point section: full width at mid height, eased toward the top and bottom faces."""
    x, ease, t = FORK_X0 - s, min(0.0005, 0.35 * half), thick / 2
    z -= 0.0002 + FORK_PITCH * s
    section = ((-half, 0.0), (-half + ease, t), (half - ease, t), (half, 0.0), (half - ease, -t), (-half + ease, -t))
    return [bm.verts.new((x, y + dy, z + dz)) for dy, dz in section]


def _fork(mat):
    """Cake fork bridging the plate: handle end and outer tine both rest on the raised rim."""
    bm = bmesh.new()
    handle = [_fork_ring(bm, *row, FORK_Y) for row in FORK_HANDLE]
    tines = [[_fork_ring(bm, *row, FORK_Y + TINE_PITCH * k) for row in FORK_TINE] for k in (-1, 0, 1)]
    for strip in (handle, *tines):
        for a, b in zip(strip, strip[1:]):
            _bridge(bm, a, b)
    bm.faces.new(handle[0])
    neck, roots = handle[-1], [t[0] for t in tines]
    for tine in tines:
        bm.faces.new(tine[-1])
    bm.faces.new((neck[1], *[r[i] for r in roots for i in (1, 2)], neck[2]))
    bm.faces.new((neck[5], *[r[i] for r in roots for i in (5, 4)], neck[4]))
    first, last = roots[0], roots[-1]
    for quad in ((neck[0], neck[1], first[1], first[0]), (neck[5], neck[0], first[0], first[5]),
                 (neck[2], neck[3], last[3], last[2]), (neck[3], neck[4], last[4], last[3])):
        bm.faces.new(quad)
    for a, b in zip(roots, roots[1:]):
        bm.faces.new((a[2], a[3], b[0], b[1]))
        bm.faces.new((a[3], a[4], b[5], b[0]))
    return _finish("CakeFork", bm, mat, 70.0)


def build() -> dict:
    porcelain = mat_ceramic("M_Porcelain", color=(0.90, 0.90, 0.88), glaze="porcelain", seed=1.0)
    cream = mat_food("M_WhippedCream", kind="cream", color=CREAM_COLOR, seed=4.0)
    leaf = mat_foliage("M_Calyx", color=(0.13, 0.33, 0.07), seed=5.0)
    steel = mat_metal("M_ForkSteel", kind="brushed_steel", wear=0.04, seed=6.0)
    return {
        "objects": [
            _plate(porcelain),
            _cake(_sponge_material(), _filling_material()),
            _rosettes(cream),
            _berry(_berry_skin_material()),
            _calyx(leaf),
            _fork(steel),
        ],
        "glass_objects": [],
    }
