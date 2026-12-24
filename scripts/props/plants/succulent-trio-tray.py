"""Succulent Trio on Cedar Tray. Original procedural CC0 1.0 prop; front faces -Y."""

import math
import random

import bmesh
from mathutils import Matrix, Vector

from pipeline.craft_lib import make_beveled_box, make_lathe, make_swept_tube, new_mesh_object
from pipeline.pbr_materials import mat_foliage, mat_soil, mat_stone, mat_wood

PROP_META = {
    "id": "succulent-trio-tray",
    "name_ja": "コンクリート鉢の多肉植物3点セット",
    "name_en": "Succulent Trio on Cedar Tray",
    "category": "plants",
    "budget_tier": "medium",
    "tex_res": 2048,
    "tags": [
        "多肉植物", "エケベリア", "ハオルチア", "金のなる木", "コンクリート鉢", "杉トレー", "窓辺", "観葉植物",
        "succulent", "echeveria", "haworthia", "jade plant", "concrete pot", "cedar tray", "windowsill", "plant",
    ],
    "description_ja": (
        "細長い杉のトレーに、六角・円筒・縦溝の3種類のコンクリート鉢を並べた多肉植物のセットです。"
        "くすんだセージ色のエケベリア、白い縞が入った青緑のハオルチア、葉の縁が赤く色づいた金のなる木を、"
        "化粧石と一緒に植え込んでいます。"
    ),
    "description_en": (
        "Three matte concrete mini pots (hexagonal, cylindrical and fluted) on a slender recessed cedar tray. "
        "They hold a dusty sage echeveria, a zebra-banded blue-green haworthia and a rose-edged jade plant, "
        "each dressed with pebbles."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("tray_corner_joint_ground", (0.150, -0.058, 0.014), (0.07, -0.14, 0.08)),
        ("echeveria_rosette", (-0.101, 0.0, 0.084), (-0.04, -0.14, 0.12)),
        ("haworthia_in_round_pot", (0.0, 0.0, 0.086), (0.03, -0.17, 0.07)),
        ("jade_fork_fluted_pot", (0.101, 0.0, 0.092), (0.06, -0.17, 0.06)),
    ],
    "cross_sections": [
        ("three_pots_lengthwise", "Y", 0.0),
        ("fluted_pot_and_tray_grooves", "X", 0.101),
    ],
}

POT_X = 0.101
POT_Z = 0.0112  # tray floor top is 0.012, so every pot settles 0.8 mm into the wood
SOIL = 0.055  # soil height at the pot wall, measured from the pot base
GOLDEN = math.radians(137.508)

# Leaf stations: (fraction of length, fraction of width, fraction of thickness). The first is buried in the
# stem; zero thickness adds margin points only, which rounds the outline for four triangles per station.
ECHEVERIA = (
    (-0.04, 0.34, 0.75), (0.34, 0.76, 1.0), (0.54, 0.97, 1.0), (0.64, 1.0, 0.0), (0.74, 0.92, 0.0),
    (0.83, 0.71, 0.56), (0.91, 0.36, 0.0),
)
HAWORTHIA = ((0.0, 0.80, 0.9), (0.30, 1.0, 1.0), (0.62, 0.74, 0.78), (0.85, 0.36, 0.42))
JADE = (
    (-0.05, 0.28, 0.65), (0.32, 0.80, 0.0), (0.55, 0.98, 1.0), (0.67, 1.0, 0.0), (0.78, 0.91, 0.0),
    (0.87, 0.70, 0.72), (0.945, 0.38, 0.0),
)
# Leaf sections: (fraction of half width, height in thicknesses, side); side 0 = top centre, 0.5 = margin, 1 = underside.
BOAT = ((-1.0, 0.0, 0.5), (0.0, 0.22, 0.0), (1.0, 0.0, 0.5), (0.5, -0.78, 1.0), (-0.5, -0.78, 1.0))
PLUMP = (
    (-1.0, 0.0, 0.5), (0.0, 0.42, 0.0), (1.0, 0.0, 0.5),
    (0.65, -0.41, 1.0), (0.0, -0.58, 1.0), (-0.65, -0.41, 1.0),
)


# --- geometry -------------------------------------------------------------------------------


def _polar(r, angle, z, x=0.0):
    return Vector((x + r * math.cos(angle), r * math.sin(angle), z))


def _loft(bm, rings, cap_start=True, cap_end=True, pole=None):
    """Bridge equal-count rings; ends close with an n-gon, or with a fan when `pole` is given."""
    rows = [[bm.verts.new(p) for p in ring] for ring in rings]
    n = len(rows[0])
    for lower, upper in zip(rows, rows[1:]):
        for i in range(n):
            j = (i + 1) % n
            bm.faces.new((lower[i], lower[j], upper[j], upper[i]))
    if cap_start:
        bm.faces.new(rows[0])
    if pole is not None:
        tip = bm.verts.new(pole)
        for i in range(n):
            bm.faces.new((rows[-1][i], rows[-1][(i + 1) % n], tip))
        rows.append([tip])
    elif cap_end:
        bm.faces.new(rows[-1])
    return rows


def _finish(name, bm, mat, smooth=35.0):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth)


def _tray(rail_mat, end_mat, peg_mat):
    """Rails with 5 mm housings for the end boards, a floor let 4 mm into grooves, pegged corners."""
    # Every floor edge is buried in a groove, so it needs no bevel.
    parts = [make_beveled_box("tray_floor", (0.312, 0.115, 0.008), center=(0, 0, 0.008), bevel=0.0, mat=rail_mat)]
    for side, s in (("front", -1), ("back", 1)):
        parts.append(
            make_beveled_box(f"tray_rail_{side}", (0.330, 0.009, 0.026), center=(0, s * 0.058, 0.013), bevel=0.0018, segments=2, mat=rail_mat)
        )
    # End boards sit 1 mm off the ground plane so their undersides never z-fight with the rails.
    for side, s in (("left", -1), ("right", 1)):
        parts.append(
            make_beveled_box(f"tray_end_{side}", (0.009, 0.117, 0.031), center=(s * 0.1565, 0, 0.0165), bevel=0.0018, segments=2, mat=end_mat)
        )
    bm = bmesh.new()
    for sx in (-1, 1):
        for sy in (-1, 1):
            ring = [(sx * 0.1565 + 0.0026 * math.cos(a), 0.0135 + 0.0026 * math.sin(a)) for a in (math.tau * i / 10 for i in range(10))]
            _loft(bm, [[Vector((px, sy * y, pz)) for px, pz in ring] for y in (0.046, 0.0634)])
    parts.append(_finish("tray_pegs", bm, peg_mat))
    return parts


def _hex_ring(radius, z, x):
    """Hexagon with flats facing +/-Y; each corner is softened by three points."""
    corners = [_polar(radius, k * math.pi / 3, z, x) for k in range(6)]
    ring = []
    for k, corner in enumerate(corners):
        a = corner.lerp(corners[k - 1], 0.16)
        b = corner.lerp(corners[(k + 1) % 6], 0.16)
        ring += [a, (a + 2 * corner + b) / 4, b]
    return ring


def _fluted_pot(bm, x):
    """Fourteen concave flutes (three columns each) that die out under a plain round lip."""
    outer = [
        [_polar(r - (depth if i % 3 else 0.0), math.tau * i / 42, POT_Z + z, x) for i in range(42)]
        for r, depth, z in (
            (0.0335, 0.0, 0.0), (0.0358, 0.0026, 0.0030), (0.0410, 0.0034, 0.0520),
            (0.0418, 0.0, 0.0552), (0.0422, 0.0, 0.0610), (0.0412, 0.0, 0.0625),
        )
    ]
    inner = [
        [_polar(r, math.tau * j / 21, POT_Z + z, x) for j in range(21)]
        for r, z in ((0.0364, 0.0625), (0.0352, 0.0610), (0.0290, 0.0095))
    ]
    lip_out = _loft(bm, outer, cap_end=False)[-1]
    lip_in = _loft(bm, inner, cap_start=False)[0]
    for j in range(21):
        a, b, c = lip_out[2 * j], lip_out[2 * j + 1], lip_out[(2 * j + 2) % 42]
        i0, i1 = lip_in[j], lip_in[(j + 1) % 21]
        for face in ((a, b, i0), (b, i1, i0), (b, c, i1)):
            bm.faces.new(face)


def _soil_core(bm, x, r_floor, r_top, n, mid_ratio=1.0):
    """Solid soil from pot floor to a mounded top, overlapping the wall so no gap can show."""

    def ring(r, z):
        return [_polar(r * (mid_ratio if i % 2 else 1.0), math.tau * i / n, POT_Z + z, x) for i in range(n)]

    _loft(
        bm,
        [ring(r_floor, 0.0080), ring(r_top, SOIL)],
        pole=Vector((x, 0.0, POT_Z + SOIL + 0.0032)),
    )


def _pebbles(bm, rng, x, count, r_in, r_out):
    """Seat flattened pebbles into the soil surface, rejecting overlapping positions."""
    placed = []
    for _ in range(5000):
        if len(placed) == count:
            return
        size = rng.uniform(0.0038, 0.0056)
        r = rng.uniform(r_in, r_out)
        p = _polar(r, rng.uniform(0.0, math.tau), POT_Z + SOIL + 0.0032 * (1.0 - r / 0.036) + 0.22 * size, x)
        if any((p - q).length < 0.88 * (size + other) for q, other in placed):
            continue
        placed.append((p, size))
        squash = Matrix.Diagonal((1.0, rng.uniform(0.74, 0.92), rng.uniform(0.52, 0.66), 1.0))
        pose = Matrix.Translation(p) @ Matrix.Rotation(rng.uniform(0.0, math.tau), 4, "Z") @ squash
        bmesh.ops.create_icosphere(bm, subdivisions=1, radius=size, matrix=pose)
    raise RuntimeError(f"could only seat {len(placed)} of {count} pebbles")


def _leaf(bm, layer, base, azimuth, elevation, length, width, thick, stations, curl, cup, section=BOAT):
    """Closed fleshy leaf ending in one apex vertex; stores (along, side) in the leaf_co attribute."""
    ca, sa = math.cos(azimuth), math.sin(azimuth)
    ce, se = math.cos(elevation), math.sin(elevation)
    along = Vector((ca * ce, sa * ce, se))
    across = Vector((-sa, ca, 0.0))
    normal = along.cross(across)  # upper face, turned towards the rosette centre

    def vert(u, w, t, x, z, side):
        hw = 0.5 * width * w
        lift = cup * hw if side == 0.5 else z * thick * t
        v = bm.verts.new(base + along * (length * u) + across * (x * hw) + normal * (curl * length * u * u + lift))
        v[layer] = (u, side, 0.0)
        return v

    # Rows run from apex to base; a margin-only row shares its inner points with the row nearer the apex.
    rows = [[vert(1.0, 0.0, 0.0, 0.0, 0.0, 0.5)] * len(section)]
    for station in reversed(stations[1:]):
        rows.append([
            vert(*station, *point) if station[2] or point[2] == 0.5 else shared
            for point, shared in zip(section, rows[-1])
        ])
    left, right = vert(*stations[0], *section[0]), vert(*stations[0], *section[2])
    keel = vert(*stations[0], 0.0, min(z for _, z, _ in section), 1.0)
    rows.append([left, left, right] + [keel] * (len(section) - 3))
    bm.faces.new((left, right, keel))
    for upper, lower in zip(rows, rows[1:]):
        for i in range(len(section)):
            j = (i + 1) % len(section)
            corners = list(dict.fromkeys((lower[i], lower[j], upper[j], upper[i])))  # shared points repeat
            if len(corners) > 2:
                bm.faces.new(corners)


def _leaf_mesh():
    bm = bmesh.new()
    return bm, bm.verts.layers.float_vector.new("leaf_co")


def _echeveria(x, mat):
    bm, layer = _leaf_mesh()
    for i in range(19):
        f = i / 18
        azimuth = i * GOLDEN + 0.4
        length = 0.040 - 0.027 * f**0.95
        _leaf(
            bm, layer, _polar(0.0055 - 0.004 * f, azimuth, POT_Z + 0.0600 + 0.0185 * f, x), azimuth,
            math.radians(10.0 + 66.0 * f**0.9), length, length * (0.58 + 0.14 * f), 0.0048 - 0.0018 * f,
            ECHEVERIA if i < 12 else (ECHEVERIA[0], *ECHEVERIA[2:]), curl=0.20, cup=0.24,
        )
    bmesh.ops.triangulate(bm, faces=bm.faces, quad_method="BEAUTY")  # keeps diagonals off the leaf outline
    # The tip rises between the innermost leaves, which would otherwise frame a black gap.
    crown = [Vector((x, 0.0, POT_Z + z)) for z in (0.046, 0.066, 0.0865)]
    return [
        _finish("echeveria_leaves", bm, mat, smooth=70.0),
        make_swept_tube("echeveria_crown", crown, [0.0068, 0.0058, 0.0020], ring_segs=8, mat=mat),
    ]


def _haworthia(x, mat):
    bm, layer = _leaf_mesh()
    for i in range(14):
        f = i / 13
        azimuth = i * GOLDEN + 1.1
        _leaf(
            bm, layer, _polar(0.0095 - 0.0075 * f, azimuth, POT_Z + 0.0545, x), azimuth,
            math.radians(40.0 + 44.0 * f**0.8), 0.049 + 0.002 * f, 0.0138 - 0.004 * f, 0.0060 - 0.0016 * f,
            HAWORTHIA, curl=0.12, cup=0.06,
        )
    return [_finish("haworthia_leaves", bm, mat, smooth=70.0)]


def _jade(x, stem_mat, leaf_mat):
    """Woody trunk forking into three branches; opposite leaf pairs start on the branch axis."""
    fork = Vector((x + 0.002, -0.001, POT_Z + 0.076))
    trunk = [
        Vector((x - 0.001, 0.001, POT_Z + 0.044)), Vector((x - 0.002, 0.001, POT_Z + 0.060)),
        fork, fork + Vector((0.0, 0.0, 0.005)),
    ]
    parts = [make_swept_tube("jade_trunk", trunk, [0.0060, 0.0051, 0.0044, 0.0034], ring_segs=10, mat=stem_mat)]
    bm, layer = _leaf_mesh()
    for k, (azimuth, reach, top) in enumerate(((200, 0.017, 0.092), (-38, 0.016, 0.0995), (84, 0.011, 0.1078))):
        end = _polar(reach, math.radians(azimuth), POT_Z + top, x)
        elbow = fork.lerp(end, 0.5) + _polar(0.003, math.radians(azimuth), -0.0015)
        parts.append(make_swept_tube(f"jade_branch_{k}", [fork, elbow, end], [0.0037, 0.0030, 0.0022], ring_segs=8, mat=stem_mat))
        low, high = elbow.lerp(end, 0.35), elbow.lerp(end, 0.85)
        for base, turn, pitch, length in (
            (low, 90, 8, 0.0230), (low, -90, 8, 0.0230),
            (high, 0, 28, 0.0240), (high, 180, 36, 0.0225),
            (end, 90, 62, 0.0175), (end, -90, 62, 0.0175),
        ):
            _leaf(
                bm, layer, base, math.radians(azimuth + turn), math.radians(pitch),
                length, length * 0.66, length * 0.25, JADE, curl=0.10, cup=0.05, section=PLUMP,
            )
    bmesh.ops.triangulate(bm, faces=bm.faces, quad_method="BEAUTY")  # keeps diagonals off the leaf outline
    parts.append(_finish("jade_leaves", bm, leaf_mat, smooth=70.0))
    return parts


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


def _place(nt, scale, offset=(0.0, 0.0, 0.0)):
    """Object-space position in metres, scaled per axis and then shifted."""
    node = nt.nodes.new("ShaderNodeMapping")
    node.inputs["Scale"].default_value = scale
    node.inputs["Location"].default_value = offset
    nt.links.new(nt.nodes.new("ShaderNodeTexCoord").outputs["Object"], node.inputs["Vector"])
    return node.outputs["Vector"]


def _noise(nt, vector, detail):
    """Smooth noise with one cell per unit of `vector`."""
    node = nt.nodes.new("ShaderNodeTexNoise")
    node.inputs["Scale"].default_value = 1.0
    node.inputs["Detail"].default_value = detail
    nt.links.new(vector, node.inputs["Vector"])
    return node.outputs["Fac"]


def _cedar(name, axis, pith, seed):
    """Straight-grained cedar: soft growth rings about 1.5-3.5 mm apart on every face, almost flat in the normal map.

    The library grain distorts a saw wave, whose ragged hard edges bake into stair-steps. Only that mask is replaced;
    the library still mixes the colours, maps the roughness and wears the edges.
    """
    mat = mat_wood(
        name, species="cedar", finish="satin", grain_axis=axis, seed=seed,
        color_override=((0.50, 0.28, 0.155), (0.22, 0.10, 0.045)),
    )
    nt = mat.node_tree
    library_mask = next(link.from_socket for link in nt.links if link.from_node.type == "MATH" and link.to_node.type == "MIX")
    bump = next(n for n in nt.nodes if n.type == "BUMP")

    def streaks(along, across, detail):
        return _noise(nt, _place(nt, [along if a == axis else across for a in "XYZ"], [seed * 7.3] * 3), detail)

    # Rings are cylinders around a pith line outside the tray, so they cross the faces of every board at a slant.
    radius = nt.nodes.new("ShaderNodeVectorMath")
    radius.operation = "LENGTH"
    nt.links.new(_place(nt, [0.0 if a == axis else 1.0 for a in "XYZ"], [-c for c in pith]), radius.inputs[0])
    drift = streaks(4.0, 200.0, 0.0)  # makes the ring pitch and the ring darkness irregular
    phase = _math(nt, "ADD", _math(nt, "MULTIPLY", radius.outputs["Value"], math.tau / 0.0016), _math(nt, "MULTIPLY", drift, 7.0))
    # The 2048 bake holds about 1.6 texels per mm, so a ring needs this near-sine profile to stay free of steps.
    late = _smoothstep(nt, _math(nt, "SINE", phase), -0.5, 1.0)
    rings = _math(nt, "MULTIPLY", late, _math(nt, "ADD", _math(nt, "MULTIPLY", drift, 0.75), 0.30))
    fibres = _math(nt, "MULTIPLY", streaks(9.0, 330.0, 2.0), 0.6)
    grain = _math(nt, "SUBTRACT", _math(nt, "ADD", fibres, 0.58), rings)

    for socket in [link.to_socket for link in library_mask.links]:
        nt.links.new(grain, socket)
    nt.links.new(grain, bump.inputs["Height"])
    bump.inputs["Strength"].default_value = 0.03
    return mat


def _overlay(mat, colour, build_factor):
    """Blend `colour` over the base colour; `build_factor` receives the leaf-local (along, side) coordinates."""
    nt = mat.node_tree
    base = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"]
    attribute = nt.nodes.new("ShaderNodeAttribute")
    attribute.attribute_name = "leaf_co"
    split = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(attribute.outputs["Vector"], split.inputs[0])
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    nt.links.new(build_factor(nt, split.outputs[0], split.outputs[1]), mix.inputs[0])
    if base.is_linked:
        nt.links.new(base.links[0].from_socket, mix.inputs[6])
    else:
        mix.inputs[6].default_value = base.default_value
    mix.inputs[7].default_value = (*colour, 1.0)
    nt.links.new(mix.outputs[2], base)
    return mat


def _blush_tip(nt, along, _side):
    return _math(nt, "MULTIPLY", _smoothstep(nt, along, 0.82, 1.0), 0.5)


def _zebra_bands(nt, along, side):
    wave = _math(nt, "SINE", _math(nt, "MULTIPLY", along, 55.0))
    return _math(nt, "MULTIPLY", _smoothstep(nt, wave, 0.35, 0.75), _smoothstep(nt, side, 0.45, 0.80))


def _rose_margin(nt, along, side):
    margin = _math(nt, "SUBTRACT", 1.0, _math(nt, "ABSOLUTE", _math(nt, "SUBTRACT", _math(nt, "MULTIPLY", side, 2.0), 1.0)))
    edge = _math(nt, "MULTIPLY", _smoothstep(nt, margin, 0.55, 1.0), _smoothstep(nt, along, 0.25, 0.75))
    tip = _math(nt, "MULTIPLY", _smoothstep(nt, along, 0.62, 1.0), 0.6)
    return _math(nt, "MAXIMUM", _math(nt, "MULTIPLY", edge, 0.85), tip)


def _soil_gaps(nt, _along, _side):
    """Dark gaps between 2-3 mm crumbs; the same noise raises the crumbs in the normal map."""
    crumbs = _smoothstep(nt, _noise(nt, _place(nt, (500.0, 500.0, 500.0)), 1.0), 0.34, 0.60)
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.5
    bump.inputs["Distance"].default_value = 0.0008
    nt.links.new(crumbs, bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED").inputs["Normal"])
    return _math(nt, "MULTIPLY", _math(nt, "SUBTRACT", 1.0, crumbs), 0.7)


def build() -> dict:
    cedar_rail = _cedar("cedar_rail", "X", (0.0, -0.22, -0.17), seed=1.0)
    cedar_end = _cedar("cedar_end", "Y", (0.03, 0.0, -0.15), seed=2.0)
    oak = mat_wood("oak_peg", species="oak", finish="satin", grain_axis="Y", seed=3.0)
    concrete_light = mat_stone("concrete_light", kind="concrete", color=(0.55, 0.54, 0.52), seed=4.0)
    concrete_dark = mat_stone("concrete_charcoal", kind="concrete", color=(0.20, 0.205, 0.215), seed=5.0)
    concrete_sand = mat_stone("concrete_sand", kind="concrete", color=(0.60, 0.53, 0.45), seed=6.0)
    soil = _overlay(mat_soil("potting_soil", seed=7.0), (0.018, 0.012, 0.008), _soil_gaps)
    pebble_white = mat_stone("pebble_white", kind="marble", color=(0.74, 0.72, 0.68), seed=8.0)
    pebble_grey = mat_stone("pebble_grey", kind="granite", color=(0.38, 0.36, 0.33), seed=9.0)
    bark = mat_wood("jade_bark", species="walnut", finish="matte", color_override=((0.33, 0.24, 0.15), (0.17, 0.11, 0.065)), seed=10.0)
    sage = _overlay(
        mat_foliage("echeveria_sage", color=(0.30, 0.40, 0.29), vein_color=(0.36, 0.45, 0.34), roughness=0.58, seed=11.0),
        (0.56, 0.24, 0.24), _blush_tip,
    )
    blue_green = _overlay(
        mat_foliage("haworthia_blue_green", color=(0.05, 0.17, 0.13), vein_color=(0.07, 0.21, 0.16), roughness=0.46, seed=12.0),
        (0.62, 0.68, 0.60), _zebra_bands,
    )
    jade_green = _overlay(
        mat_foliage("jade_rose_edge", color=(0.12, 0.30, 0.08), vein_color=(0.15, 0.34, 0.10), roughness=0.34, seed=13.0),
        (0.52, 0.07, 0.09), _rose_margin,
    )

    objects = _tray(cedar_rail, cedar_end, oak)

    bm = bmesh.new()
    _loft(bm, [
        _hex_ring(r, POT_Z + z, -POT_X)
        for r, z in (
            (0.0340, 0.0), (0.0358, 0.0020), (0.0430, 0.0600), (0.0420, 0.0620),
            (0.0378, 0.0620), (0.0368, 0.0605), (0.0312, 0.0090),
        )
    ])
    objects.append(_finish("pot_hexagonal", bm, concrete_light))
    objects.append(make_lathe(
        "pot_cylindrical",
        [
            (0.0325, 0.0), (0.0345, 0.0020), (0.0400, 0.0600), (0.0390, 0.0618),
            (0.0352, 0.0618), (0.0342, 0.0603), (0.0300, 0.0090),
        ],
        segments=32, center=(0.0, 0.0, POT_Z), close_bottom=True, close_top=True, mat=concrete_dark,
    ))
    bm = bmesh.new()
    _fluted_pot(bm, POT_X)
    objects.append(_finish("pot_fluted", bm, concrete_sand))

    bm = bmesh.new()
    _soil_core(bm, -POT_X, 0.0325, 0.0378, 12, mid_ratio=math.cos(math.pi / 6))
    _soil_core(bm, 0.0, 0.0312, 0.0352, 16)
    _soil_core(bm, POT_X, 0.0302, 0.0366, 16)
    objects.append(_finish("soil", bm, soil))

    rng = random.Random(41)
    for name, x, count, r_in, r_out, mat in (
        ("pebbles_hexagonal", -POT_X, 9, 0.019, 0.0262, pebble_white),
        ("pebbles_cylindrical", 0.0, 10, 0.018, 0.0280, pebble_white),
        ("pebbles_fluted", POT_X, 10, 0.012, 0.0286, pebble_grey),
    ):
        bm = bmesh.new()
        _pebbles(bm, rng, x, count, r_in, r_out)
        objects.append(_finish(name, bm, mat, smooth=60.0))

    objects += _echeveria(-POT_X, sage)
    objects += _haworthia(0.0, blue_green)
    objects += _jade(POT_X, bark, jade_green)
    return {"objects": objects, "glass_objects": []}
