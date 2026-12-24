"""Pothos Plant in Woven Basket. Original procedural CC0 1.0 prop; front faces -Y."""

import math
import random

import bmesh
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

from pipeline.craft_lib import make_lathe, new_mesh_object
from pipeline.pbr_materials import mat_fabric, mat_foliage, mat_plastic, mat_soil

PROP_META = {
    "id": "woven-basket-pothos",
    "name_ja": "編みカゴ鉢のポトス観葉植物",
    "name_en": "Pothos Plant in Woven Basket",
    "category": "plants",
    "budget_tier": "medium",
    "tex_res": 2048,
    "tags": [
        "ポトス", "観葉植物", "編みカゴ", "シーグラス", "鉢カバー", "つる植物", "インテリア", "北欧",
        "pothos", "houseplant", "woven basket", "seagrass", "planter", "trailing vine", "variegated", "interior",
    ],
    "description_ja": (
        "シーグラスを巻き上げて編んだ、持ち手つきのカゴに入ったポトスです。"
        "縄を巻いた縁の内側には育苗ポットと土が見え、ハート形の斑入りの葉22枚が、"
        "こんもりと茂りながら縁を越えて垂れ下がります。"
    ),
    "description_en": (
        "A lush pothos in a coiled seagrass planter basket with a rope-laid rim and twin loop handles. "
        "The nursery pot and soil show inside the rim, and 22 heart-shaped variegated leaves mound up and trail over the edge."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("basket_base_ground", (0.0, -0.098, 0.020), (0.07, -0.22, 0.07)),
        ("rim_rope_vine_contact", (0.045, -0.095, 0.160), (0.02, -0.24, 0.01)),
        ("side_handle_socket", (0.110, -0.052, 0.148), (0.20, -0.06, 0.05)),
        ("leaf_petiole_joints", (0.0, -0.050, 0.268), (0.05, -0.22, 0.12)),
    ],
    "cross_sections": [
        ("basket_pot_soil", "Y", 0.0),
        ("handle_ends_in_basket_wall", "X", 0.106),
    ],
}

COILS, BASKET_H = 6, 0.160
COIL_H = BASKET_H / COILS
STITCHES = 36  # whole number per turn, so the pattern closes without a seam
SEGMENTS = 28  # shared by the basket wall and the rim rope, so their facets line up
UP = Vector((0.0, 0.0, 1.0))
PETIOLE_SPANS = 3
STALK_END = 0.0019  # stalk radius at the leaf; a thinner UV strip can fall between texels and stay unbaked (black)

# The handle ends lie along the top coil on this circle. Cord turns (degrees each) start BIND_START off the handle axis.
LAY_R, LAY_Z = 0.1204, 0.1467
BIND_START, BIND_TURN = 20.0, 4.3

# Half of a heart-shaped blade in units of blade length: x runs to the tip, y to the margin.
# N/T are the notch and tip, e* the margin, m* the midrib, q* the raised blade between them.
BLADE = {
    "N": (0.0, 0.0), "m0": (0.20, 0.0), "m1": (0.45, 0.0), "m2": (0.72, 0.0), "T": (1.0, 0.0),
    "e0": (-0.075, 0.060), "e1": (-0.140, 0.150), "e2": (-0.150, 0.255), "e3": (-0.100, 0.355), "e4": (0.005, 0.432),
    "e5": (0.150, 0.470), "e6": (0.320, 0.462), "e7": (0.505, 0.402), "e8": (0.690, 0.275), "e9": (0.855, 0.092),
    "q0": (0.03, 0.235), "q1": (0.36, 0.25),
}
UPPER = (
    "N e0 q0", "e0 e1 q0", "e1 e2 q0", "e2 e3 q0", "e3 e4 q0", "e4 e5 q0", "e5 q1 q0", "N q0 m0", "q0 q1 m0",
    "e5 e6 q1", "e6 e7 q1", "q1 e7 m2", "q1 m2 m1", "q1 m1 m0", "e7 e8 m2", "e8 e9 m2", "e9 T m2",
)
LOWER = (  # no q*: the triangles saved here pay for the rounder margin
    "N e0 m0", "e0 e1 m0", "e1 e2 m0", "e2 e3 m0", "e3 e4 m0", "e4 e5 m0", "e5 m1 m0",
    "e5 e6 m1", "e6 e7 m1", "e7 m2 m1", "e7 e8 m2", "e8 e9 m2", "e9 T m2",
)

# Trailing vines: (azimuth deg, height of the hanging end). Handles sit at 0 and 180 deg, bound out to 35 deg either side.
VINES = ((-125, 0.118), (-80, 0.104), (-43, 0.124), (62, 0.110), (112, 0.120))


# --- geometry -------------------------------------------------------------------------------


def _polar(r, degrees, z):
    a = math.radians(degrees)
    return Vector((r * math.cos(a), r * math.sin(a), z))


def _spline(ctrl, count):
    """Sample a uniform Catmull-Rom curve through `ctrl` at `count` even parameters."""
    pts = [2 * ctrl[0] - ctrl[1], *ctrl, 2 * ctrl[-1] - ctrl[-2]]
    out = []
    for i in range(count):
        f = i * (len(ctrl) - 1) / (count - 1)
        k = min(int(f), len(ctrl) - 2)
        t = f - k
        p0, p1, p2, p3 = pts[k:k + 4]
        out.append(0.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t**2 + (3 * p1 - p0 - 3 * p2 + p3) * t**3))
    return out


def _skin(rings, closed=False, tip=None):
    """Join equal rings into a tube, quads first; a `tip` draws the far end out to a point instead of a flat cap."""
    n = len(rings[0])
    verts = [v for ring in rings for v in ring]
    faces = []
    for i in range(len(rings) if closed else len(rings) - 1):
        lower, upper = i * n, (i + 1) % len(rings) * n
        faces += [(lower + j, lower + (j + 1) % n, upper + (j + 1) % n, upper + j) for j in range(n)]
    if closed:
        return verts, faces
    last = len(verts) - n
    faces.append(tuple(range(n)))
    if tip is None:
        faces.append(tuple(range(last, last + n)))
    else:
        verts.append(tip)
        faces += [(last + j, last + (j + 1) % n, last + n) for j in range(n)]
    return verts, faces


def _sweep(path, radii, n, up, closed=False, tip=None):
    """Sweep a round n-gon along `path`."""
    points = path if tip is None else [*path, tip]
    rings = []
    for i, (p, radius) in enumerate(zip(path, radii)):
        ahead = points[(i + 1) % len(points)] if closed else points[min(i + 1, len(points) - 1)]
        behind = points[i - 1] if closed else points[max(i - 1, 0)]
        tangent = (ahead - behind).normalized()
        up = (up - tangent * up.dot(tangent)).normalized()
        side = tangent.cross(up)
        rings.append([p + (up * math.cos(a) + side * math.sin(a)) * radius for a in (math.tau * j / n for j in range(n))])
    return _skin(rings, closed, tip)


def _corners(spans, n, phase):
    """`phase(ring, side)` at the corners of every quad from _skin. Per corner, so it can wrap without a seam."""
    return [[phase(i, j), phase(i, j + 1), phase(i + 1, j + 1), phase(i + 1, j)] for i in range(spans) for j in range(n)]


def _rope(path, radii, n, turns, yarns, closed=False):
    """Three-strand rope as a plain round tube; the lay is a (strand, yarn) phase that the maps turn into relief."""
    stops = [0.0]
    for a, b in zip(path, path[1:] + path[:1] if closed else path[1:]):
        stops.append(stops[-1] + (b - a).length)

    def phase(i, j):
        return 3 * (j / n + turns * stops[i] / stops[-1]), yarns * j / n, 0.0

    return (*_sweep(path, radii, n, UP, closed), _corners(len(stops) - 1, n, phase))


def _blade(base, azimuth, pitch, roll, size, leaf_id):
    """Heart leaf as a closed lens: the upper and lower faces share only the margin."""
    a, p = math.radians(azimuth), math.radians(pitch)
    along = Vector((math.cos(a) * math.cos(p), math.sin(a) * math.cos(p), math.sin(p)))
    side = Matrix.Rotation(math.radians(roll), 3, along) @ Vector((-math.sin(a), math.cos(a), 0.0))
    normal = along.cross(side)
    verts, coords, index = [], [], {}

    def vert(name, mirrored, under):
        key = (name, mirrored and name[0] in "eq", under and name[0] == "m")
        if key not in index:
            x, reach = BLADE[name]
            y = -reach if key[1] else reach
            lift = 0.18 * reach - 0.21 * x * x + 0.05 * y * math.sin(5.0 * x + 1.7 * leaf_id) + (0.006 if name[0] == "q" else 0.0)
            index[key] = len(verts)
            verts.append(base + (along * x + side * y + normal * lift) * size - normal * (0.0012 if key[2] else 0.0))
            coords.append((x, y, float(leaf_id)))
        return index[key]

    upper, lower = (
        [tuple(vert(name, mirrored, under) for name in tri.split()) for tri in tris for mirrored in (False, True)]
        for under, tris in ((False, UPPER), (True, LOWER))
    )
    return verts, upper, lower, coords, along, normal


def _stalk(route, joint, tip, azimuth):
    """One control point makes a petiole that climbs and arches over; several make a trailing vine."""
    side = _polar(1.0, azimuth + 90, 0.0)
    if len(route) > 1:
        return _sweep(_spline([*route, joint], 11), [0.0028 + (STALK_END - 0.0028) * i / 10 for i in range(11)], 5, side, tip=tip)
    start = route[0]
    knee = start.lerp(joint, 0.3)
    knee.z = max(start.z, joint.z) + 0.006
    ts = [i / PETIOLE_SPANS for i in range(PETIOLE_SPANS + 1)]
    path = [start * (1 - t) ** 2 + knee * (2 * t * (1 - t)) + joint * t**2 for t in ts]
    return _sweep(path, [0.0022 + (STALK_END - 0.0022) * t for t in ts], 4, side, tip=tip)


def _fit_leaf(leaf_id, spec, blades, blockers):
    """Return the pose closest to `spec` that cuts through nothing and has its stalk seated in the blade."""
    azimuth, radius, height, pitch, roll, size, route = spec
    for lift in (0.0, 0.006, -0.006, 0.012, -0.012, 0.018):
        for turn in (0, 5, -5, 10, -10):
            for tilt in (0, -7, 7):
                az = azimuth + turn
                base = _polar(radius, az, height + lift)
                verts, upper, lower, coords, along, normal = _blade(base, az, pitch + tilt, roll, size, leaf_id)
                blade_tree = BVHTree.FromPolygons(verts, upper + lower)
                if any(blade_tree.overlap(other) for other in blades + blockers):
                    continue
                upper_tree, lower_tree = (BVHTree.FromPolygons(verts, faces) for faces in (upper, lower))
                # The stalk passes just under the notch, then tapers away inside the blade along the midrib.
                joint = base - normal * (STALK_END + 0.0003)
                for depth in (0.0005, 0.0007, 0.0003):
                    tip = base + along * (0.16 * size) - normal * (0.0067 * size + depth)
                    stalk = _stalk(route, joint, tip, az)
                    stalk_tree = BVHTree.FromPolygons(*stalk)
                    seated = stalk_tree.overlap(lower_tree) and not stalk_tree.overlap(upper_tree)
                    if seated and not any(stalk_tree.overlap(other) for other in blades):
                        return verts, upper + lower, coords, stalk, blade_tree, stalk_tree
    raise RuntimeError(f"leaf {leaf_id} has no collision-free pose near its target")


def _emit(bm, verts, faces, layer=None, corners=()):
    """Add one mesh to `bm`, storing `corners` in the face-corner `layer`, and return its new vertices."""
    made = [bm.verts.new(v) for v in verts]
    added = [bm.faces.new([made[i] for i in face]) for face in faces]
    for face, values in zip(added, corners):
        for loop, value in zip(face.loops, values):
            loop[layer] = value
    return made


def _object(name, meshes, mat, smooth):
    bm = bmesh.new()
    layer = bm.loops.layers.float_vector.new("rope_co")
    for verts, faces, corners in meshes:
        _emit(bm, verts, faces, layer, corners)
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth)


def _basket(mat):
    """Coiled wall with real thickness: grooves between six bundles outside, smooth lining inside."""

    def wall(z, bulge=0.0):
        s = z / BASKET_H
        return 0.088 + 0.100 * s - 0.084 * s * s + bulge, z

    profile = []
    for k in range(COILS):
        z = k * COIL_H
        profile += [wall(z), wall(z + 0.27 * COIL_H, 0.0055), wall(z + 0.73 * COIL_H, 0.0055)]
    profile += [(0.094, BASKET_H), (0.106, 0.085), (0.080, 0.012)]  # the rim rope covers the top edge
    return make_lathe("basket_body", profile, segments=SEGMENTS, close_bottom=True, close_top=True, mat=mat, auto_smooth_deg=45.0)


def _handle(sign):
    """Loop handle that leaves the top coil at a tangent; both ends stay flat on the coil inside their binding."""
    half = [_polar(LAY_R, BIND_START + BIND_TURN * turn, LAY_Z) for turn in (2.5, 0.0)]
    half += [Vector(p) for p in ((0.1235, 0.0340, 0.1500), (0.1375, 0.0300, 0.1575), (0.1515, 0.0235, 0.1655), (0.1640, 0.0120, 0.1722))]
    path = [*half, Vector((0.1675, 0.0, 0.1742)), *(Vector((p.x, -p.y, p.z)) for p in reversed(half))]
    radii = [0.0066, *[0.0074] * (len(path) - 2), 0.0066]  # the binding squeezes the hidden ends
    return _rope([Vector((sign * p.x, p.y, p.z)) for p in path], radii, 7, turns=4, yarns=16)


def _binding(handle_azimuth, side):
    """Three turns of cord round one handle end, each stitched into the coil; the last closes over the cut end."""
    stations = [(k + t, 0.0103 if t else 0.0085, 0.0) for k in range(3) for t in (0.0, 0.25, 0.75)]
    stations.append((3.35, 0.0055, 0.0065))
    rings = []
    for turn, reach, inset in stations:
        azimuth = handle_azimuth + side * (BIND_START + BIND_TURN * turn)
        ring = [_polar(0.101, azimuth, LAY_Z)]  # inside the basket wall, behind the rope
        for a in (math.radians(d) for d in (-75, -25, 25, 75)):
            ring.append(_polar(LAY_R - inset + reach * math.cos(a), azimuth, LAY_Z + reach * math.sin(a)))
        rings.append(ring)
    around = (0.0, 5.9, 7.9, 10.0, 12.1, 18.0)  # yarns passed on the way round one turn

    def phase(i, j):
        turn = min(stations[i][0], 3.0)
        return turn, around[j] + 2.35 * turn, 0.0

    return (*_skin(rings), _corners(len(rings) - 1, 5, phase))


def _plant():
    """Leaf poses, lowest first: five draped vines with two leaves each, then twelve crown leaves."""
    rng = random.Random(22)
    trailing, crown = [], []
    for k, (azimuth, end_z) in enumerate(VINES):
        ctrl = [
            _polar(r, azimuth + 4.0 * math.sin(1.3 * i + k), z)
            for i, (r, z) in enumerate((
                (0.030, 0.146), (0.056, 0.181), (0.080, 0.187), (0.101, 0.1757),
                (0.121, 0.158), (0.134, 0.5 * (0.158 + end_z)), (0.143, end_z),
            ))
        ]
        away = 7 if math.cos(math.radians(azimuth)) * math.sin(math.radians(azimuth)) > 0 else -7  # lean off the handles
        trailing.append((azimuth, 0.153, end_z - 0.012, -58, rng.uniform(-8, 8), rng.uniform(0.079, 0.085), ctrl))
        crown.append((azimuth + away, 0.100, 0.214, -32, rng.uniform(-8, 8), rng.uniform(0.084, 0.091), [ctrl[2]]))
    for azimuth in (4, 176):  # low leaves that close the gap above each handle
        crown.append((azimuth, 0.076, 0.224, -12, rng.uniform(-6, 6), 0.086, [_polar(0.034, azimuth, 0.146)]))
    for i in range(5):
        azimuth = -100 + i * 72
        crown.append((azimuth, 0.052, 0.254 + 0.006 * (i % 2), -24, rng.uniform(-10, 10), rng.uniform(0.088, 0.096), [_polar(0.022, azimuth, 0.146)]))
    for i in range(4):
        azimuth = -60 + i * 90
        crown.append((azimuth, 0.026, 0.288 + 0.009 * (i % 2), -15, rng.uniform(-10, 10), rng.uniform(0.080, 0.087), [_polar(0.012, azimuth, 0.146)]))
    crown.append((-80, -0.014, 0.322, -20, 5.0, 0.068, [_polar(0.002, 100, 0.146)]))
    return trailing + crown


# --- shading --------------------------------------------------------------------------------


def _math(nt, operation, a, b=None):
    node = nt.nodes.new("ShaderNodeMath")
    node.operation = operation
    for socket, value in zip(node.inputs, (a, b)):
        if isinstance(value, (int, float)):
            socket.default_value = value
        elif value is not None:
            nt.links.new(value, socket)
    return node.outputs[0]


def _smoothstep(nt, value, lo, hi):
    node = nt.nodes.new("ShaderNodeMapRange")
    node.interpolation_type = "SMOOTHSTEP"
    nt.links.new(value, node.inputs[0])
    node.inputs[1].default_value = lo
    node.inputs[2].default_value = hi
    return node.outputs[0]


def _split(nt, vector):
    node = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(vector, node.inputs[0])
    return node.outputs


def _overlay(mat, colour, build_factor, relief=0.0):
    """Blend `colour` over the base colour by a procedural factor, optionally raising it by `relief` metres."""
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    factor = build_factor(nt)
    base = bsdf.inputs["Base Color"]
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    nt.links.new(factor, mix.inputs[0])
    if base.is_linked:
        nt.links.new(base.links[0].from_socket, mix.inputs[6])
    else:
        mix.inputs[6].default_value = base.default_value
    mix.inputs[7].default_value = (*colour, 1.0)
    nt.links.new(mix.outputs[2], base)
    if relief:
        normal = bsdf.inputs["Normal"]
        bump = nt.nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = 0.6
        bump.inputs["Distance"].default_value = relief
        nt.links.new(factor, bump.inputs["Height"])
        if normal.is_linked:
            nt.links.new(normal.links[0].from_socket, bump.inputs["Normal"])
        nt.links.new(bump.outputs["Normal"], normal)
    return mat


def _coil_stitches(nt):
    """Slanted binding stitches around each coil, staggered by half a pitch from row to row."""
    x, y, z = _split(nt, nt.nodes.new("ShaderNodeTexCoord").outputs["Object"])
    row = _math(nt, "DIVIDE", z, COIL_H)
    turn = _math(nt, "MULTIPLY", _math(nt, "ARCTAN2", y, x), STITCHES / math.tau)
    offset = _math(nt, "ADD", _math(nt, "MULTIPLY", _math(nt, "FLOOR", row), 0.5), _math(nt, "MULTIPLY", row, 0.35))
    phase = _math(nt, "FRACT", _math(nt, "ADD", turn, offset))
    return _math(nt, "MULTIPLY", _smoothstep(nt, phase, 0.02, 0.10), _smoothstep(nt, phase, 0.40, 0.32))


def _attribute(nt, name):
    node = nt.nodes.new("ShaderNodeAttribute")
    node.attribute_name = name
    return _split(nt, node.outputs["Vector"])


def _strands(nt):
    """Rounded strand profile: 1 along the crest, 0 in the groove."""
    strand, _, _ = _attribute(nt, "rope_co")
    across = _math(nt, "SUBTRACT", _math(nt, "MULTIPLY", _math(nt, "FRACT", strand), 2.0), 1.0)
    return _math(nt, "SUBTRACT", 1.0, _math(nt, "MULTIPLY", across, across))


def _yarns(nt):
    """Fine yarns that break at every strand and fade out in its groove."""
    strand, yarn, _ = _attribute(nt, "rope_co")
    shifted = _math(nt, "ADD", yarn, _math(nt, "DIVIDE", _math(nt, "FLOOR", strand), 3.0))
    wave = _math(nt, "SINE", _math(nt, "MULTIPLY", shifted, math.tau))
    return _math(nt, "MULTIPLY", _math(nt, "MULTIPLY", _math(nt, "ADD", wave, 1.0), 0.25), _strands(nt))


def _rope_material(name, crest, groove, relief, seed):
    laid = _overlay(mat_fabric(name, color=groove, weave="tatami", seed=seed), crest, _strands, relief=relief)
    return _overlay(laid, tuple(1.35 * c for c in crest), _yarns, relief=0.0012)


def _midrib(nt):
    """Pale rib along the fold, tapering towards the tip."""
    x, y, _ = _attribute(nt, "leaf_co")
    return _smoothstep(nt, _math(nt, "ADD", _math(nt, "ABSOLUTE", y), _math(nt, "MULTIPLY", x, 0.010)), 0.020, 0.008)


def _variegation(nt):
    """Cream marbling that streaks along the side veins, seeded per leaf through leaf_co.z."""
    x, y, leaf_id = _attribute(nt, "leaf_co")
    vein = _math(nt, "SUBTRACT", x, _math(nt, "MULTIPLY", _math(nt, "ABSOLUTE", y), 0.8))
    combine = nt.nodes.new("ShaderNodeCombineXYZ")
    for socket, value, scale in zip(combine.inputs, (vein, y, leaf_id), (9.0, 2.4, 3.7)):
        nt.links.new(_math(nt, "MULTIPLY", value, scale), socket)
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 1.0
    noise.inputs["Detail"].default_value = 3.0
    nt.links.new(combine.outputs[0], noise.inputs["Vector"])
    return _math(nt, "MULTIPLY", _smoothstep(nt, noise.outputs[0], 0.54, 0.65), 0.85)


def build() -> dict:
    coiled = _overlay(
        mat_fabric("seagrass_coil", color=(0.56, 0.40, 0.20), weave="tatami", seed=1.0),
        (0.32, 0.19, 0.08), _coil_stitches, relief=0.0016,
    )
    rope = _rope_material("seagrass_rope", crest=(0.54, 0.375, 0.18), groove=(0.20, 0.115, 0.05), relief=0.005, seed=2.0)
    cord = _rope_material("binding_cord", crest=(0.38, 0.235, 0.105), groove=(0.11, 0.06, 0.025), relief=0.0012, seed=7.0)
    leaf = mat_foliage("pothos_leaf", color=(0.090, 0.270, 0.060), vein_color=(0.115, 0.305, 0.075), roughness=0.34, seed=3.0)
    leaf = _overlay(_overlay(leaf, (0.68, 0.70, 0.36), _variegation), (0.34, 0.50, 0.18), _midrib)
    stem = mat_foliage("pothos_stem", color=(0.200, 0.330, 0.090), roughness=0.45, seed=4.0)

    basket = _basket(coiled)
    rim_path = [_polar(0.099, 360 * i / SEGMENTS, 0.163) for i in range(SEGMENTS)]
    rim = _rope(rim_path, [0.0108] * SEGMENTS, 8, turns=9, yarns=24, closed=True)
    handles = [_handle(1), _handle(-1)]
    bindings = [_binding(azimuth, side) for azimuth in (0, 180) for side in (1, -1)]

    shell = basket.data
    blockers = [BVHTree.FromPolygons([v.co for v in shell.vertices], [tuple(p.vertices) for p in shell.polygons])]
    blockers += [BVHTree.FromPolygons(verts, faces) for verts, faces, _ in (rim, *handles, *bindings)]
    blades, stalks = [], []
    leaves = bmesh.new()
    layer = leaves.verts.layers.float_vector.new("leaf_co")
    for leaf_id, spec in enumerate(_plant()):
        verts, faces, coords, stalk, blade_tree, stalk_tree = _fit_leaf(leaf_id, spec, blades, blockers)
        for vert, value in zip(_emit(leaves, verts, faces), coords):
            vert[layer] = value
        stalks.append((*stalk, ()))
        blades.append(blade_tree)
        blockers.append(stalk_tree)
    assert len(blades) == 22, "the brief asks for exactly 22 leaves"

    objects = [
        basket,
        _object("basket_rim_rope", [rim], rope, 180.0),
        _object("basket_handles", handles, rope, 180.0),
        _object("handle_bindings", bindings, cord, 70.0),  # keeps the crease between turns, rounds everything else
        make_lathe(
            "nursery_pot", [(0.066, 0.0115), (0.0855, 0.1650), (0.0825, 0.1650), (0.0630, 0.0145)],
            segments=22, close_bottom=True, close_top=True,
            mat=mat_plastic("nursery_pot_plastic", color=(0.300, 0.125, 0.065), roughness=0.50, seed=5.0),
        ),
        make_lathe(
            "soil", [(0.0640, 0.0140), (0.0822, 0.1500), (0.0450, 0.1560)],
            segments=16, close_bottom=True, close_top=True, mat=mat_soil("potting_soil", seed=6.0),
        ),
        _object("pothos_stems", stalks, stem, 60.0),
        new_mesh_object("pothos_leaves", leaves, mat=leaf, auto_smooth_deg=60.0),
    ]
    return {"objects": objects, "glass_objects": []}
