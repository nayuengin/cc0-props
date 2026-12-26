"""Wheel-thrown porcelain toothbrush beaker with underglaze cobalt reeds."""
from pipeline.turned import turn, radial_lod, unwrap
from pipeline.pbr_materials import mat_ceramic

PROP_META = {
    "id": "toothbrush-holder", "category": "wellness", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "染付の歯ブラシ立て", "name_en": "Cobalt Porcelain Toothbrush Holder",
    "tags": ["歯ブラシ立て", "洗面台", "洗面所", "浴室", "磁器", "白磁", "藍色", "コップ", "染付",
             "bathroom", "porcelain", "toothbrush", "toothbrush holder", "washbasin", "vanity", "cup"],
    "description_ja": "白磁に藍色の縦縞を引いた、高さ9.3cmの歯ブラシ立てです。口が少し広がり、底には釉薬を掛けずに仕上げた高台があります。",
    "description_en": "A 93 mm porcelain toothbrush holder for a washstand, with tapered cobalt brush marks, a flared rim and an unglazed foot ring.",
    "collider_mode": "grounded_convex", "studio_backdrop": (.32, .365, .419),
    "closeup_targets": [
        ("Foot ring", (.004, -.02, .006), (.038, -.074, -.012)),
        ("Underglaze", (0, -.039, .066), (.027, -.057, .014)),
        ("Rolled lip", (0, -.036, .091), (.031, -.05, .046)),
        ("Interior", (0, 0, .056), (0, -.031, .187)),
    ],
    "cross_sections": [("Floor", "X", 0), ("Wall", "Y", .006)],
}

PROFILE = [
    (0, 3.6), (17, 3.6), (18.1, 3.25), (18.6, 2.55), (18.6, .9), (19.25, 0),
    (23.35, 0), (24, .75), (24, 4.9), (24.4, 6), (25.6, 6.8), (28.6, 7.92),
    (30.65, 9.43), (31.32, 11.35), (31.68, 15.4), (32, 19), (40.52, 81.4),
    (41, 85.2), (41.85, 88.2), (42, 90.32), (41.65, 91.6), (40.73, 92.6),
    (39.55, 93), (38.54, 92.63), (37.84, 91.75), (37.62, 90.4),
    (27.58, 19.2), (27.14, 16.9), (26.3, 15.22), (24.61, 13.91), (21.7, 13.2),
    (15, 12.9), (0, 12.85),
]


def reeds():
    mat = mat_ceramic("Painted porcelain", (.95,.92,.828))
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    base = bsdf.inputs['Base Color'].links[0].from_socket
    coord = nt.nodes.new("ShaderNodeTexCoord")
    xyz = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(coord.outputs["Object"], xyz.inputs[0])
    x, y, z = xyz.outputs

    def math(op, a, b=0):
        node = nt.nodes.new("ShaderNodeMath")
        node.operation = op
        nt.links.new(a, node.inputs[0])
        if isinstance(b, (float, int)):
            node.inputs[1].default_value = b
        else:
            nt.links.new(b, node.inputs[1])
        return node.outputs[0]

    # Taper each stroke and let its tip curve slightly before the ring.
    angle = math("ARCTAN2", y, x)
    height = math("MULTIPLY", math("SUBTRACT", z, .048), 30.7)
    phase = math("ADD", math("MULTIPLY", angle, 18), math("MULTIPLY", math("SINE", math("MULTIPLY", height, 3)), .12))
    mask = math("SUBTRACT", math("COSINE", phase), math("POWER", math("ABSOLUTE", height), 8))
    mask = math("ADD", mask, math("MULTIPLY", height, .24))
    ramp = nt.nodes.new("ShaderNodeMapRange")
    ramp.inputs["From Min"].default_value = .27
    ramp.inputs["From Max"].default_value = .5
    nt.links.new(mask, ramp.inputs["Value"])
    mix = nt.nodes.new("ShaderNodeMixRGB")
    nt.links.new(ramp.outputs[0], mix.inputs[0])
    nt.links.new(base, mix.inputs[1])
    mix.inputs[2].default_value = (.014,.084,.335,1)
    nt.links.new(mix.outputs[0], bsdf.inputs["Base Color"])
    return mat


def build():
    holder = turn("Porcelain beaker", PROFILE, 32, mat_ceramic("Ivory", (.95,.92,.828)))
    holder.data.materials.append(mat_ceramic("Biscuit", (.82,.757,.642), "matte"))
    holder.data.materials.append(reeds())
    holder.data.materials.append(mat_ceramic("Cobalt", (.011,.065,.245)))
    for f in holder.data.polygons:
        row = min(1+(i-1)//32 for i in f.vertices)
        f.material_index = 1 if row in (4,5,6) else 2 if 13 <= row < 17 else 3 if row == 12 or 18 <= row < 24 else 0
    return {"objects": [holder]}


def layout_uv0(opaque_objs):
    unwrap(opaque_objs[0], PROFILE, 32)


def layout_lod1_uv0(lod1_objs):
    radial_lod(lod1_objs[0], PROFILE, 24)
