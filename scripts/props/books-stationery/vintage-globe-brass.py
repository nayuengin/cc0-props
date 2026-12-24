"""Vintage brass desktop globe: walnut pedestal, turned stem, riveted fork, semi-meridian arm, parchment map."""
from __future__ import annotations

import math

import bmesh
import bpy
from mathutils import Matrix

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_fabric, mat_metal, mat_paper, mat_wood

PROP_META = {
    "id": "vintage-globe-brass",
    "name_ja": "真鍮子午線リングの卓上地球儀",
    "name_en": "Vintage Brass Desktop Globe",
    "category": "books-stationery",
    "budget_tier": "medium",
    "tex_res": 2048,
    "tags": [
        "地球儀", "卓上", "真鍮", "アンティーク", "書斎", "ウォールナット", "教室",
        "globe", "desktop", "brass", "vintage", "study", "walnut", "classroom",
    ],
    "description_ja": (
        "ウォールナットの挽物台座に真鍮の支柱と子午線アームを組み、地軸を23.5度傾けた卓上地球儀です。"
        "羊皮紙色の大陸と落ち着いた青緑の海に細い経緯線を引き、アームには緯度の目盛りを付けました。"
        "書斎や教室の机に置きやすい大きさです。"
    ),
    "description_en": (
        "A desktop globe with its axis tilted 23.5 degrees on a turned walnut pedestal. A riveted brass fork "
        "carries the graduated semi-meridian arm, and the matte parchment map shows stylised continents, "
        "muted teal seas and a fine graticule. Sized for a study or classroom desk."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("base_ground_contact", (-0.0075, -0.074, 0.010), (0.07, -0.17, 0.07)),
        ("fork_rivet_and_south_pivot", (-0.028, -0.004, 0.106), (-0.05, -0.19, 0.02)),
        ("north_pole_pivot", (0.0395, 0.0, 0.326), (0.06, -0.14, 0.06)),
        ("map_surface", (-0.0075, -0.100, 0.225), (0.04, -0.17, 0.03)),
    ],
    "cross_sections": [
        ("polar_axis_pins_and_stem", "Y", 0.0),
        ("fork_rivet_and_base_tenon", "X", -0.0075),
    ],
}

TILT = math.radians(23.5)
GLOBE_R = 0.103
ARC_IN, ARC_OUT = 0.1075, 0.1180
ARC_MID = (ARC_IN + ARC_OUT) / 2
ARC_HALF_Y = 0.0035
# The arm only bulges past the globe on +X, so the assembly is shifted to keep its bounding box centred.
CX = -(ARC_OUT - GLOBE_R) / 2
CZ = 0.2183
RIVET_Z = CZ - ARC_MID
POLAR = Matrix.Translation((CX, 0.0, CZ)) @ Matrix.Rotation(TILT, 4, "Y")

# Longitude that faces the front (-Y) is 20 E: Africa and Europe centred, both Atlantic coasts in view.
FRONT_LON_DEG = 20.0

# Continents as spherical discs: (latitude, longitude, angular radius) in degrees.
LAND = (
    # North America
    (65, -153, 6.5), (60.5, -156, 3), (64, -137, 6), (57, -127, 6), (64, -121, 8), (58, -113, 10),
    (65, -105, 6.5), (66, -92, 4), (53, -100, 8), (49.5, -88, 5.5), (52, -73, 7), (58, -71, 4),
    (54, -62, 4), (48, -67.5, 3.4), (48.8, -56, 1.9), (45, -116, 7.5), (45, -103, 9), (37, -113, 7.5),
    (36, -101, 8.5), (40, -90, 7.5), (41, -79, 5.5), (44, -71.5, 3), (34, -86, 5), (31.5, -96, 4),
    (29.5, -82.2, 1.6), (27, -81.2, 1.4), (30, -114.3, 1.6), (26, -112, 1.4), (28.5, -106, 5),
    (23.5, -102.5, 4), (19.5, -100, 3.6), (17.5, -95.5, 2.2), (19.5, -89, 2.1), (15.5, -90.5, 2.1),
    (14, -86.5, 2.3), (11, -84.6, 1.7), (8.8, -81, 1.5), (22.2, -79.5, 1.4), (20.8, -76.8, 1.3),
    (19, -71, 1.6), (71, -110, 4.5), (69, -72, 4.5), (65.5, -67, 2.5), (72.5, -82, 3), (80, -80, 5),
    (76, -95, 4), (63.5, -46.5, 3.2), (69, -45, 6), (75, -42, 8), (80.5, -38, 6), (65, -18.5, 2.3),
    # South America
    (8, -73, 3.3), (7.5, -65, 4.2), (4.5, -72, 6), (4, -59, 4.5), (-1, -77.5, 3.4), (-3, -68, 8),
    (-3.5, -57, 8), (-6, -48, 6.5), (-6.5, -40, 5), (-11, -43, 6.2), (-9.5, -75.5, 3.8), (-12, -64, 8),
    (-14, -52, 9), (-18, -44, 4.8), (-15.5, -72, 2.6), (-20, -62, 6.5), (-23.5, -53.5, 6),
    (-28.5, -62.5, 7), (-29.5, -54.5, 4.2), (-35, -65, 6), (-36.5, -60, 3.2), (-40.5, -68.5, 4.2),
    (-45.5, -70, 3.4), (-50, -71, 2.6), (-53.5, -70, 1.7),
    # Europe
    (40, -4, 4.3), (47, 2.5, 4.2), (51, 10, 4.3), (52, 20, 4.8), (44.5, 20, 4.3), (39.5, 22, 2),
    (44.5, 10.5, 2), (42, 13.2, 1.5), (39.5, 16.2, 1.4), (52.3, -1.3, 2.3), (56.4, -4, 2), (53.2, -8, 1.8),
    (60.5, 9, 3), (60, 14.5, 2.8), (64, 14.5, 3), (67, 18, 2.8), (69, 24, 3), (63.5, 27, 3.6),
    (50, 31, 6), (57, 40, 11), (65, 45, 6), (39, 31, 3), (39, 37, 3.2), (40, 44, 4),
    # Africa
    (33, 0, 4), (32.5, 8, 3.5), (29, -6, 4.5), (23, -11, 5.5), (18, -9, 6.5), (10.5, -9, 5.5),
    (7.5, -6, 3), (9, 3, 5), (10.5, 9, 5.5), (25, 4, 9), (26.5, 17, 6.5), (16, 15, 9), (25.5, 29.5, 5.3),
    (16, 30, 8), (7, 28, 8), (9, 39, 5.5), (6.5, 45.5, 3), (10.3, 48.8, 2), (2, 43.5, 2), (0, 37.5, 4),
    (4.5, 13, 4.5), (-1, 19, 8.5), (-6, 34.5, 5), (-12, 18, 6), (-13, 27, 7), (-15.5, 37, 3.5),
    (-21.5, 18, 5.5), (-20, 27, 6.5), (-29, 23, 5.8), (-28.5, 29.5, 3), (-16.5, 48.3, 1.9),
    (-20, 46.6, 2.3), (-23.6, 45.3, 1.8),
    # Northern and central Asia
    (61, 62, 12), (66, 80, 9), (58, 88, 14), (65, 105, 12), (72, 102, 5), (62, 125, 12), (67, 140, 8),
    (65, 155, 6.5), (66.5, 170, 5), (58.5, 161, 2.6), (54, 159, 2.1), (52, 133, 6), (50.5, 143, 1.6),
    (73.5, 56, 2), (48, 68, 12), (41, 62, 7), (44, 88, 9), (42, 105, 12), (45, 124, 7.5),
    # Middle East and south Asia
    (33.5, 40, 4.5), (32.5, 54, 7), (31, 66, 6.5), (26, 44, 7.5), (20, 48, 6.5), (15.5, 45.5, 3.3),
    (22, 56, 3), (25, 78, 7.5), (19, 78, 5.5), (13.5, 77.5, 3.2), (9.7, 77.6, 1.7), (24.5, 90, 4),
    (7.6, 80.7, 1.5),
    # East and southeast Asia
    (34, 88, 10), (30, 105, 8), (30, 115, 6.5), (25, 113, 5), (37, 114, 6.5), (37.5, 127.5, 1.9),
    (35.3, 128, 1.5), (43.3, 142.8, 1.9), (39.5, 140.8, 1.6), (36.2, 138.3, 1.9), (34.7, 134.8, 1.5),
    (32.7, 131, 1.5), (23.7, 121, 1.3), (23, 98, 4), (19, 102, 4.5), (15, 102.5, 3.8), (12.5, 106.5, 2.4),
    (21, 106, 2.6), (6.8, 100.6, 1.5), (4, 102.3, 1.8), (3.3, 98, 1.7), (0.3, 101.3, 2), (-3, 104, 2),
    (-7, 108, 1.5), (-7.5, 111.8, 1.5), (1, 114, 4), (4.5, 116.5, 1.9), (-2, 120.6, 1.7), (16.8, 121.2, 1.7),
    (12, 122.8, 1.3), (8, 125, 1.6), (-2.5, 133.5, 1.7), (-4.5, 138.5, 2.8), (-6.3, 143.5, 2.8), (-9, 148, 1.5),
    # Oceania and Antarctica
    (-26, 120, 6.5), (-20, 123, 4.5), (-22.5, 133, 8), (-15, 133, 3), (-29, 133, 3.5), (-23, 144, 6.5),
    (-16.5, 143.3, 2.4), (-30, 148, 6.5), (-35.5, 145, 3.8), (-31, 118.5, 3.8), (-42, 146.6, 1.6),
    (-38.5, 176, 1.8), (-42.3, 172.5, 1.5), (-44.7, 169.3, 1.6), (-90, 0, 17), (-76, 20, 9), (-75, 60, 9),
    (-74, 100, 9), (-74, 135, 8), (-80, -100, 9), (-70, -65, 3.5),
)
# Seas the discs above would otherwise fill in.
WATER = (
    (60, -85, 6.5), (53.5, -80.5, 2.5), (45, -85, 2.2), (25, -91, 6.5), (39, 5, 4), (35, 18, 4.5), (34, 29, 4),
    (43.3, 34, 3.2), (42, 50.5, 3), (58, 20, 2.4), (62, 19.5, 1.8), (20, 38.5, 1.6), (25, 35.5, 1.2),
    (15.5, 41.5, 1.2), (27, 51, 1.8), (36, 123, 2.6), (-14, 139, 3), (10, 101, 2),
)

INK = (0.085, 0.045, 0.022, 1.0)
EQUATOR_RED = (0.270, 0.055, 0.030, 1.0)
MARK_BLACK = (0.030, 0.022, 0.016, 1.0)


def _unit(lat_deg: float, lon_deg: float) -> tuple[float, float, float]:
    lat, lon = math.radians(lat_deg), math.radians(lon_deg)
    return (math.cos(lat) * math.cos(lon), math.cos(lat) * math.sin(lon), math.sin(lat))


def _node(nt: bpy.types.NodeTree, kind: str) -> bpy.types.Node:
    return next(n for n in nt.nodes if n.type == kind)


def _shader_tools(nt: bpy.types.NodeTree) -> tuple:
    """Node builders bound to one tree: calc, ramp, mix, soft_line, noise."""

    def wire(sock, value) -> None:
        if isinstance(value, bpy.types.NodeSocket):
            nt.links.new(value, sock)
        else:
            sock.default_value = value

    def calc(operation: str, *values):
        node = nt.nodes.new("ShaderNodeMath")
        node.operation = operation
        for sock, value in zip(node.inputs, values):
            wire(sock, value)
        return node.outputs[0]

    def ramp(fac, stops):
        node = nt.nodes.new("ShaderNodeValToRGB")
        elements = node.color_ramp.elements
        for element, (pos, rgb) in ((elements[0], stops[0]), (elements[1], stops[-1])):
            element.position = pos
            element.color = (*rgb, 1.0)
        for pos, rgb in stops[1:-1]:
            elements.new(pos).color = (*rgb, 1.0)
        nt.links.new(fac, node.inputs[0])
        return node.outputs[0]

    def mix(fac, col_a, col_b, blend: str = "MIX"):
        node = nt.nodes.new("ShaderNodeMix")
        node.data_type = "RGBA"
        node.blend_type = blend
        wire(node.inputs[0], fac)
        wire(node.inputs[6], col_a)
        wire(node.inputs[7], col_b)
        return node.outputs[2]

    def soft_line(dist, inner: float, outer: float):
        node = nt.nodes.new("ShaderNodeMapRange")
        node.interpolation_type = "SMOOTHSTEP"
        for sock, value in zip(node.inputs, (dist, inner, outer, 1.0, 0.0)):
            wire(sock, value)
        return node.outputs[0]

    def noise(vector, scale: float, detail: float, roughness: float):
        node = nt.nodes.new("ShaderNodeTexNoise")
        nt.links.new(vector, node.inputs["Vector"])
        node.inputs["Scale"].default_value = scale
        node.inputs["Detail"].default_value = detail
        node.inputs["Roughness"].default_value = roughness
        return node.outputs[0]

    return calc, ramp, mix, soft_line, noise


def _globe_map_material() -> bpy.types.Material:
    """Paper material whose colour is a shader-built world map evaluated on the sphere normal.

    The normal of a sphere is its direction from the centre, so the map stays registered when the
    mesh is later translated or joined.
    """
    mat = mat_paper("GlobeMapPaper", color=(0.72, 0.60, 0.40), seed=3.0)
    nt = mat.node_tree
    bsdf = _node(nt, "BSDF_PRINCIPLED")
    calc, ramp, mix, soft_line, noise = _shader_tools(nt)

    # World normal -> globe frame: undo the axial tilt, then spin to the chosen front longitude.
    coord = nt.nodes.new("ShaderNodeTexCoord")
    mapping = nt.nodes.new("ShaderNodeMapping")
    mapping.inputs["Rotation"].default_value = (0.0, -TILT, math.radians(FRONT_LON_DEG + 90.0))
    nt.links.new(coord.outputs["Normal"], mapping.inputs["Vector"])
    direction = mapping.outputs["Vector"]

    def disc(lat: float, lon: float, radius: float):
        """Signed chord distance to a spherical disc, negative inside."""
        node = nt.nodes.new("ShaderNodeVectorMath")
        node.operation = "DISTANCE"
        nt.links.new(direction, node.inputs[0])
        node.inputs[1].default_value = _unit(lat, lon)
        return calc("SUBTRACT", node.outputs["Value"], 2.0 * math.sin(math.radians(radius) / 2.0))

    field = disc(*LAND[0])
    for blob in LAND[1:]:
        field = calc("SMOOTH_MIN", field, disc(*blob), 0.045)
    for blob in WATER:
        field = calc("SMOOTH_MAX", field, calc("MULTIPLY", disc(*blob), -1.0), 0.025)

    # Octaves finer than a texel only alias into ragged ink. Wobble that eats into land is damped so it cannot
    # pit the continents with specks.
    coast_noise = noise(direction, 5.5, 4.0, 0.58)
    wobble = calc("MULTIPLY_ADD", coast_noise, 0.095, -0.0475)
    coast = calc("ADD", field, calc("MINIMUM", wobble, calc("MULTIPLY", wobble, 0.4)))
    chart = ramp(calc("MULTIPLY_ADD", coast, 3.125, 0.5), (
        (0.000, (0.520, 0.350, 0.175)),
        (0.300, (0.640, 0.490, 0.270)),
        (0.472, (0.760, 0.640, 0.400)),
        (0.484, INK[:3]),
        (0.504, INK[:3]),
        (0.518, (0.390, 0.500, 0.420)),
        (0.640, (0.165, 0.305, 0.300)),
        (1.000, (0.085, 0.190, 0.215)),
    ))
    tint = ramp(noise(direction, 1.9, 3.0, 0.5), (
        (0.34, (0.80, 0.98, 0.72)),
        (0.47, (1.00, 0.97, 0.90)),
        (0.62, (1.00, 0.78, 0.62)),
    ))
    is_land = calc("LESS_THAN", coast, 0.0)
    chart = mix(calc("MULTIPLY_ADD", is_land, 0.55, 0.30), chart, tint, "MULTIPLY")

    xyz = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(direction, xyz.inputs[0])
    lat = calc("ARCSINE", xyz.outputs["Z"])
    lon = calc("ARCTAN2", xyz.outputs["Y"], xyz.outputs["X"])
    half_step = math.radians(7.5)
    to_parallel = calc("ABSOLUTE", calc("WRAP", lat, half_step, -half_step))
    to_meridian = calc("MULTIPLY", calc("ABSOLUTE", calc("WRAP", lon, half_step, -half_step)), calc("COSINE", lat))
    graticule = soft_line(calc("MINIMUM", to_parallel, to_meridian), 0.0028, 0.0064)
    chart = mix(calc("MULTIPLY", graticule, 0.50), chart, INK)
    chart = mix(soft_line(calc("ABSOLUTE", lat), 0.0060, 0.0100), chart, EQUATOR_RED)

    nt.links.new(chart, bsdf.inputs["Base Color"])
    nt.links.new(calc("MULTIPLY_ADD", coast_noise, 0.16, 0.50), bsdf.inputs["Roughness"])
    return mat


def _turned_walnut() -> bpy.types.Material:
    """Library walnut retuned for a 156 mm turned disc: fine, quiet grain under a smooth satin finish."""
    mat = mat_wood("GlobeWalnut", species="walnut", finish="satin", wear=0.12, grain_axis="X",
                   color_override=((0.185, 0.106, 0.056), (0.122, 0.068, 0.035)), seed=11.0)
    nt = mat.node_tree
    bsdf = _node(nt, "BSDF_PRINCIPLED")
    calc = _shader_tools(nt)[0]

    # Rings repeat every 0.0262 / Scale metres, so 15 gives 1.7 mm; the long, shallow distortion varies the spacing.
    wave = _node(nt, "TEX_WAVE")
    for socket, value in (("Scale", 15.0), ("Distortion", 12.0), ("Detail", 3.0), ("Detail Scale", 0.2)):
        wave.inputs[socket].default_value = value
    # A pith 0.3 m away, low and to the front, makes the rings cross the top and the rim at a slant: 2-3 mm on both.
    grain = wave.inputs["Vector"].links[0].from_node
    grain.inputs["Location"].default_value = (5.0, 2.9, 2.2)
    grain.inputs["Scale"].default_value = (3.0, 12.0, 12.0)

    _node(nt, "BUMP").inputs["Strength"].default_value = 0.01
    # The library's satin spans 0.28-0.62; a filled and polished turning stays within 0.30-0.40.
    library_roughness = bsdf.inputs["Roughness"].links[0].from_socket
    nt.links.new(calc("MULTIPLY_ADD", library_roughness, 0.295, 0.217), bsdf.inputs["Roughness"])
    return mat


def _graduated_brass() -> bpy.types.Material:
    """Arm brass with blackened latitude lines engraved every 15 degrees, long ones every 30."""
    mat = mat_metal("GlobeBrassGraduated", kind="aged_brass", wear=0.20, seed=5.0)
    nt = mat.node_tree
    bsdf = _node(nt, "BSDF_PRINCIPLED")
    calc, _, mix, soft_line, _ = _shader_tools(nt)

    # Object space -> arm frame (the inverse of POLAR): origin at the globe centre, z through the north pole.
    coord = nt.nodes.new("ShaderNodeTexCoord")
    mapping = nt.nodes.new("ShaderNodeMapping")
    mapping.vector_type = "TEXTURE"
    mapping.inputs["Location"].default_value = (CX, 0.0, CZ)
    mapping.inputs["Rotation"].default_value = (0.0, TILT, 0.0)
    nt.links.new(coord.outputs["Object"], mapping.inputs["Vector"])
    xyz = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(mapping.outputs["Vector"], xyz.inputs[0])
    x, z = xyz.outputs["X"], xyz.outputs["Z"]

    step = math.radians(15.0)
    colatitude = calc("ARCTAN2", x, z)
    across = calc("SUBTRACT", calc("SQRT", calc("MULTIPLY_ADD", x, x, calc("MULTIPLY", z, z))), ARC_MID)
    to_line = calc("MULTIPLY", calc("ABSOLUTE", calc("WRAP", colatitude, step / 2, -step / 2)), ARC_MID)
    is_long = calc("LESS_THAN", calc("ABSOLUTE", calc("WRAP", colatitude, step, -step)), step / 2)

    # The lines end 1 mm short of the chamfers and leave out the rounded ends around the pivots.
    mark = soft_line(to_line, 0.00025, 0.00055)
    for gate in (
        calc("GREATER_THAN", across, calc("MULTIPLY", is_long, -0.0032)),
        calc("LESS_THAN", across, 0.0032),
        calc("LESS_THAN", calc("ABSOLUTE", calc("SUBTRACT", colatitude, math.pi / 2)), math.radians(80.0)),
    ):
        mark = calc("MULTIPLY", mark, gate)

    brass_color, brass_roughness, brass_normal = (
        bsdf.inputs[socket].links[0].from_socket for socket in ("Base Color", "Roughness", "Normal")
    )
    groove = nt.nodes.new("ShaderNodeBump")
    groove.invert = True
    groove.inputs["Strength"].default_value = 0.5
    groove.inputs["Distance"].default_value = 0.0002
    nt.links.new(mark, groove.inputs["Height"])
    nt.links.new(brass_normal, groove.inputs["Normal"])
    nt.links.new(mix(mark, brass_color, MARK_BLACK), bsdf.inputs["Base Color"])
    nt.links.new(calc("MAXIMUM", brass_roughness, calc("MULTIPLY", mark, 0.60)), bsdf.inputs["Roughness"])
    nt.links.new(groove.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def _placed(obj: bpy.types.Object, matrix: Matrix) -> bpy.types.Object:
    obj.data.transform(matrix)
    return obj


def _skin(bm: bmesh.types.BMesh, loops: list) -> None:
    """Bridge consecutive vertex loops and cap both ends into one closed solid.

    Neighbouring loops have equal vertex counts or differ 2:1, where each coarse edge takes a fan of three triangles.
    """
    for a, b in zip(loops, loops[1:]):
        fine, coarse = (a, b) if len(a) >= len(b) else (b, a)
        ratio = len(fine) // len(coarse)
        for i, start in enumerate(coarse):
            end = coarse[(i + 1) % len(coarse)]
            arc = [fine[(ratio * i + k) % len(fine)] for k in range(ratio + 1)]
            if ratio == 1:
                bm.faces.new((start, end, arc[1], arc[0]))
            else:
                for corners in ((start, arc[1], arc[0]), (start, end, arc[1]), (end, arc[2], arc[1])):
                    bm.faces.new(corners)
    bm.faces.new(loops[0])
    bm.faces.new(loops[-1])


def _meridian_arm(mat: bpy.types.Material) -> bpy.types.Object:
    """Chamfered flat bar swept pole to pole; both ends round off concentric with the pivot pins."""
    half_w = (ARC_OUT - ARC_IN) / 2
    stations = [(math.radians(a), half_w) for a in (7.5 * i for i in range(25))]
    for beta in (math.radians(b) for b in (28, 56, 82)):
        overrun, w = half_w * math.sin(beta) / ARC_MID, half_w * math.cos(beta)
        stations = [(-overrun, w), *stations, (math.pi + overrun, w)]

    bm = bmesh.new()
    loops = []
    h = ARC_HALF_Y
    for theta, w in stations:
        c = min(0.0010, 0.6 * w)
        section = (
            (-w + c, -h), (w - c, -h), (w, -h + c), (w, h - c),
            (w - c, h), (-w + c, h), (-w, h - c), (-w, -h + c),
        )
        loops.append([
            bm.verts.new(((ARC_MID + u) * math.sin(theta), y, (ARC_MID + u) * math.cos(theta)))
            for u, y in section
        ])
    _skin(bm, loops)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return _placed(new_mesh_object("MeridianArm", bm, mat), POLAR)


def _fork_tine(side: int, mat: bpy.types.Material) -> bpy.types.Object:
    """Round-topped cheek: its foot sits inside the stem collar and its inner face bites 0.5 mm into the arm."""
    radius, foot = 0.0080, 0.0945
    bm = bmesh.new()
    loops = []
    for y, inset in ((ARC_HALF_Y - 0.0005, 0.0), (0.0066, 0.0), (0.0074, 0.0009)):
        r = radius - inset
        outline = [(r * math.cos(math.radians(a)), RIVET_Z + r * math.sin(math.radians(a))) for a in range(0, 181, 20)]
        outline += [(-r, foot), (r, foot)]
        loops.append([bm.verts.new((CX + x, side * y, z)) for x, z in outline])
    _skin(bm, loops)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return new_mesh_object("ForkTineFront" if side < 0 else "ForkTineBack", bm, mat)


def _turned(name: str, groups: list, mat: bpy.types.Material, matrix: Matrix) -> bpy.types.Object:
    """Closed lathe solid from (segments, [(radius, z), ...]) groups; hidden shanks run at half the count."""
    bm = bmesh.new()
    _skin(bm, [
        [
            bm.verts.new((radius * math.cos(math.tau * i / segments), radius * math.sin(math.tau * i / segments), z))
            for i in range(segments)
        ]
        for segments, points in groups
        for radius, z in points
    ])
    return _placed(new_mesh_object(name, bm, mat, auto_smooth_deg=45.0), matrix)


def _globe_sphere(mat: bpy.types.Material) -> bpy.types.Object:
    """Geodesic sphere: even triangles hold every outline near 6.6 degrees per step without crowding the poles."""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=1, radius=GLOBE_R)
    bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=9, use_grid_fill=True)
    for vert in bm.verts:
        vert.co = vert.co.normalized() * GLOBE_R
    return _placed(new_mesh_object("GlobeSphere", bm, mat), POLAR)


def build() -> dict:
    walnut = _turned_walnut()
    brass = mat_metal("GlobeBrass", kind="aged_brass", wear=0.20, seed=5.0)
    felt = mat_fabric("GlobeBaseFelt", color=(0.040, 0.085, 0.055), weave="velvet", seed=2.0)

    foot = Matrix.Translation((CX, 0.0, 0.0))
    felt_pad = _turned("FeltPad", [(24, [(0.0700, 0.0), (0.0700, 0.0030)])], felt, foot)

    # Bullnose, quirk, cove sweeping up to the neck, then a bead under the brass flange. The count halves on the
    # near-flat lip of the cove, where the longer edges lie in the surface instead of on an outline.
    cove = [
        (0.0694 - 0.0394 * math.sin(p), 0.0160 + 0.0162 * (1.0 - math.cos(p)))
        for p in (math.radians(a) for a in (0, 22.5, 45, 67.5, 90))
    ]
    pedestal = _turned("WalnutPedestal", [
        (44, [(0.0735, 0.0012), (0.0768, 0.0032), (0.0780, 0.0072), (0.0766, 0.0112), (0.0726, 0.0138), cove[0]]),
        (22, [*cove[1:], (0.0322, 0.0332), (0.0326, 0.0350), (0.0312, 0.0369), (0.0286, 0.0378)]),
    ], walnut, foot)

    # 19 mm tenon in the pedestal, flange, ball knop, then a collar that seats the arm and the fork.
    knop = [(0.0120 * math.cos(a), 0.0640 + 0.0120 * math.sin(a))
            for a in (math.radians(d) for d in (-58, -30, 0, 30, 58))]
    stem = _turned("BrassStem", [
        (9, [(0.0050, 0.0185), (0.0050, 0.0371)]),
        (18, [
            (0.0190, 0.0371), (0.0190, 0.0394), (0.0168, 0.0410), (0.0098, 0.0428), (0.0063, 0.0484),
            *knop,
            (0.0056, 0.0825), (0.0098, 0.0908), (0.0136, 0.0938), (0.0142, 0.0966),
            (0.0134, 0.0996), (0.0116, 0.1010),
        ]),
    ], brass, foot)

    rivet = _turned("ForkRivet", [
        (12, [(0.0014, -0.0098), (0.0032, -0.0089), (0.0042, -0.0072)]),
        (6, [(0.0020, -0.0070), (0.0020, 0.0070)]),
        (12, [(0.0042, 0.0072), (0.0032, 0.0089), (0.0014, 0.0098)]),
    ], brass, Matrix.Translation((CX, 0.0, RIVET_Z)) @ Matrix.Rotation(math.pi / 2, 4, "X"))

    # Each pivot is one turned piece: a bushing plugged 6 mm into the globe, a shaft across the gap and
    # through the arm, then the outer nut or finial.
    pin = [
        (9, [(0.0105, 0.0970)]),
        (18, [(0.0105, 0.1032), (0.0088, 0.1044)]),
        (9, [(0.0020, 0.1048), (0.0020, 0.1174)]),
    ]
    ball = [(0.0060 * math.cos(a), 0.1262 + 0.0060 * math.sin(a))
            for a in (math.radians(d) for d in (-50, -25, 0, 25, 50, 72))]
    north_pin = _turned("NorthPivotFinial", [
        *pin, (18, [(0.0064, 0.1174), (0.0064, 0.1198), *ball[:-1]]), (9, ball[-1:]),
    ], brass, POLAR)
    south_pin = _turned("SouthPivotNut", [
        *pin, (18, [(0.0064, 0.1174), (0.0064, 0.1202), (0.0046, 0.1222)]),
    ], brass, POLAR @ Matrix.Rotation(math.pi, 4, "X"))

    return {
        "objects": [
            felt_pad, pedestal, stem, _fork_tine(-1, brass), _fork_tine(1, brass), rivet,
            _meridian_arm(_graduated_brass()), north_pin, south_pin, _globe_sphere(_globe_map_material()),
        ],
        "glass_objects": [],
    }
