"""A single molded shell with painted rings and a recessed, flat bearing rim."""

from math import atan2, tau

from pipeline.craft_lib import make_lathe
from pipeline.pbr_materials import mat_plastic

PROP_META = {
    "id": "bowling-pin",
    "name_ja": "赤い二本線のボウリングピン",
    "name_en": "Twin Stripe Bowling Pin",
    "category": "leisure",
    "budget_tier": "small",
    "tex_res": 1024,
    "tags": ["ボウリング", "ボーリング", "ピン", "スポーツ", "レジャー", "ゲーム", "遊び",
             "bowling", "pin", "tenpin", "sports", "leisure", "arcade"],
    "description_ja": "白いボディに赤い帯を2本あしらった、高さ38.1cmのボウリングピンです。底面の中央を浅くくぼませ、黒い縁で床に接する形にしました。",
    "description_en": "A 38.1 cm tenpin with a glossy ivory finish and two red neck stripes. A dark, flat rim surrounds a shallow recess in the sole.",
    "collider_mode": "grounded_convex",
    "studio_backdrop": (.26, .295, .355),
    "closeup_targets": [
        ("Ground contact", (0, -.027, .011), (.066, -.2, .030)),
        ("Painted bands", (0, 0, .265), (.080, -.285, .062)),
        ("Crown curvature", (0, -.015, .359), (-.09, -.225, .105)),
        ("Contact ring and recess", (0, 0, .001), (.04, -.08, -.195)),
    ],
    "cross_sections": [("Neck and foot", "X", 0), ("Bearing surface", "Y", -.014)],
}


def layout_uv0(opaque_objs):
    # The straight vertical coordinate keeps all four paint edges level even after LOD reduction.
    mesh = opaque_objs[0].data
    uv = mesh.uv_layers["UVMap"].data
    for face in mesh.polygons:
        pts = [mesh.vertices[i].co for i in face.vertices]
        crown = min(p.z for p in pts) >= .359999
        if crown or max(p.z for p in pts) <= .002601:
            for i, p in zip(face.loop_indices, pts):
                uv[i].uv = (.145 + 3.5 * p.x, .75 + 3.5 * p.y if crown else .25 - 3.5 * p.y)
        else:
            us = [round((atan2(p.x, -p.y) / tau + .5) * 32) % 32 / 32 for p in pts]
            if max(us) - min(us) > .5:
                us = [u + 1 if u < .5 else u for u in us]
            for i, p, u in zip(face.loop_indices, pts, us):
                uv[i].uv = (.294 + .686 * u, .024 + .952 * (p.z - .0006) / .3594)


def build():
    # Radius and height in mm, from the recessed sole to the pole of the crown.
    profile = [
        (0, 2.6), (19, 2.6), (20.5, 2.1), (21.5, .45), (22.2, 0), (27.5, 0),
        (28.7, .6), (30.6, 4.2), (31.2, 6.8), (31.6, 7.3), (32.1, 7.8),
        (37.8, 20), (47, 43), (54.6, 67), (59.4, 90), (61, 111), (60.1, 131),
        (56.3, 151), (50, 171), (40.1, 193), (31.5, 215), (26.5, 235),
        (24.8, 255), (25.5, 275), (29.7, 297), (34.6, 319), (36, 337),
        (35.3, 349), (32.2, 360), (26.9, 369), (19.6, 375.7), (10.2, 379.7), (0, 381),
    ]
    ivory = (.86, .827, .755)
    red = (.675, .026, .017)
    shell = mat_plastic("Lacquered maple shell", (1, 1, 1), roughness=.24)
    tree = shell.node_tree
    bsdf = next(n for n in tree.nodes if n.type == 'BSDF_PRINCIPLED')
    height = tree.nodes.new("ShaderNodeSeparateXYZ")
    coord = tree.nodes.new("ShaderNodeTexCoord")
    tree.links.new(coord.outputs['Object'], height.inputs[0])
    def paint_edge(edge, below, above):
        # Local coordinates keep the 0.7 mm feather independent of the ramp lookup resolution.
        fade = tree.nodes.new("ShaderNodeMapRange")
        fade.inputs['From Min'].default_value = edge - .00035
        fade.inputs['From Max'].default_value = edge + .00035
        tree.links.new(height.outputs['Z'], fade.inputs['Value'])
        paint = tree.nodes.new("ShaderNodeMixRGB")
        tree.links.new(fade.outputs[0], paint.inputs[0])
        if isinstance(below, tuple):
            paint.inputs[1].default_value = (*below, 1)
        else:
            tree.links.new(below, paint.inputs[1])
        paint.inputs[2].default_value = (*above, 1)
        return paint.outputs[0]

    stripes = paint_edge(.0073, (.022, .019, .017), ivory)
    for mm, color in [(245, red), (258, ivory), (270, red), (283, ivory)]:
        stripes = paint_edge(mm * .001, stripes, color)
    # Keep the enamel's micro-roughness and contact shading under the painted design.
    mix = tree.nodes.new("ShaderNodeMixRGB")
    mix.blend_type = "MULTIPLY"
    mix.inputs[0].default_value = 1
    tree.links.new(bsdf.inputs["Base Color"].links[0].from_socket, mix.inputs[1])
    tree.links.new(stripes, mix.inputs[2])
    tree.links.new(mix.outputs[0], bsdf.inputs["Base Color"])
    pin = make_lathe("Tenpin", [(r * .001, z * .001) for r, z in profile],
                     segments=32, mat=shell, auto_smooth_deg=33)
    pin.modifiers.clear()  # Preserve the continuous changing curvature of the neck.
    return {"objects": [pin]}


def layout_lod1_uv0(lod1_objs):
    # Decimation interpolates old UVs even when the neck vertices move vertically.
    mesh = lod1_objs[0].data
    uv = mesh.uv_layers["UVMap"].data
    for loop in mesh.loops:
        co = mesh.vertices[loop.vertex_index].co
        if .16 <= co.z <= .34 and uv[loop.index].uv.x >= .28:
            uv[loop.index].uv.y = .024 + .952 * (co.z - .0006) / .3594
