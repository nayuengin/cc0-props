"""A coopered Japanese bath pail. The two tension bands stand proud of the staves."""
from math import pi
from pipeline.pbr_materials import mat_wood, mat_metal
from pipeline.turned import turn, unwrap, radial_lod

PROP_META = {
    "id": "bath-water-bucket", "name_ja": "真鍮たがの湯桶", "name_en": "Brass-Bound Wooden Bath Pail",
    "category": "wellness", "budget_tier": "small", "tex_res": 1024, "ao_samples": 2048,
    "tags": ["湯桶", "風呂桶", "手桶", "銭湯", "浴室", "温泉", "旅館", "木桶", "真鍮", "和風",
             "bath", "onsen", "pail", "barrel", "spa", "Japanese", "wood", "brass"],
    "description_ja": "銭湯や旅館の洗い場に置く木の湯桶です。口に向かって少し広がる二十四枚の板を、上下二本の真鍮のたがで締めています。",
    "description_en": "A traditional Japanese wash pail for a bathhouse or hot spring. Two raised brass hoops bind twenty-four pale wooden staves around a recessed base.",
    "collider_mode": "grounded_convex", "studio_backdrop": (.21, .27, .29),
    "closeup_targets": [
        ("End grain", (.05, -.096, .142), (.057, -.082, .063)),
        ("Tension band", (-.04, -.104, .118), (.082, -.121, .037)),
        ("Inner seam", (0, .085, .015), (.034, -.025, .21)),
        ("Recess", (.056, -.047, .003), (.035, -.054, -.15)),
    ],
    "cross_sections": [("Wall and foot", "X", .004), ("Upper hoop", "Z", .118)],
}

PROFILE = [(0, 4), (93, 4), (95, 3), (96, 0), (104, 0), (105, 1.5),
           (106, 19), (107.4, 19), (108, 29), (106.6, 29),
           (111.8, 113), (113.2, 113), (113.82, 123), (112.42, 123),
           (114, 143.6), (112.6, 145), (105.6, 145), (104, 143.6),
           (96.2, 16.5), (95, 14.5), (92, 14), (0, 14)]


def stave():
    mat = mat_wood("Pale hinoki", "birch", wear=.019, grain_axis="Z",
                   color_override=((.812, .61, .365), (.624, .4, .206)))
    nt = mat.node_tree
    for node in nt.nodes:
        # Planed staves retain their grain without a sawtooth jump through the long wall.
        if node.type == 'TEX_WAVE':
            node.wave_profile = 'SIN'
            node.inputs["Scale"].default_value = 4.5
            node.inputs["Distortion"].default_value = 3.2
        if node.type == 'MAP_RANGE' and abs(node.inputs["To Min"].default_value-.62) < 1e-5:
            node.inputs["To Min"].default_value = .495
            node.inputs["To Max"].default_value = .39
    def calc(op, a, b):
        n = nt.nodes.new("ShaderNodeMath")
        n.operation = op
        nt.links.new(a, n.inputs[0])
        if isinstance(b, (int, float)):
            n.inputs[1].default_value = b
        else:
            nt.links.new(b, n.inputs[1])
        return n.outputs[0]
    xyz = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(nt.nodes.new("ShaderNodeTexCoord").outputs["Object"], xyz.inputs[0])
    angle = calc("ARCTAN2", xyz.outputs[1], xyz.outputs[0])
    index = calc("MULTIPLY", angle, 12/pi)
    phase = calc("FRACT", index, 0)
    half = calc("SUBTRACT", phase, .5)
    edge = calc("MAXIMUM", calc("SUBTRACT", calc("ABSOLUTE", half, 0), .453), 0)
    seam = calc("MULTIPLY", edge, 13)
    tone = calc("MULTIPLY", calc("SINE", calc("MULTIPLY", calc("FLOOR", index, 0), 13*pi/12), 0), .065)
    factor = calc("SUBTRACT", calc("ADD", tone, .933), seam)
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    base = bsdf.inputs["Base Color"]
    mix = nt.nodes.new("ShaderNodeMixRGB")
    mix.blend_type = 'MULTIPLY'
    mix.inputs[0].default_value = 1
    nt.links.new(base.links[0].from_socket, mix.inputs[1])
    nt.links.new(factor, mix.inputs[2])
    nt.links.new(mix.outputs[0], base)
    return mat


def build():
    pail = turn("Hinoki pail", PROFILE, 48, stave(), 28)
    pail.data.materials.append(mat_metal("Tension hoops", "brass", roughness=.28, wear=.11))
    pail.data.materials.append(mat_wood("Cypress floor", "birch", grain_axis="X", wear=.06,
                                       color_override=((.812, .61, .365), (.624, .4, .206))))
    for f in pail.data.polygons:
        row = min(1+(i-1)//48 for i in f.vertices)
        if row in (6, 7, 8, 10, 11, 12):
            f.material_index = 1
        elif row in (0, 1, 19, 20):
            f.material_index = 2
    return {"objects": [pail]}


def layout_uv0(opaque_objs):
    unwrap(opaque_objs[0], PROFILE, 48)


def layout_lod1_uv0(lod1_objs):
    radial_lod(lod1_objs[0], PROFILE, 24, 28)
