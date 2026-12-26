"""Three steamed rice layers pressed together, with rounded corners and recessed seams."""
import math

import bmesh

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_food

PROP_META = {
    "id": "hishi-mochi",
    "name_ja": "桃の節句の三色菱餅",
    "name_en": "Hishi Mochi · Three-Layer Rice Cake",
    "category": "hinamatsuri",
    "budget_tier": "small",
    "tex_res": 1024,
    "tags": ["ひな祭り", "雛祭り", "桃の節句", "菱餅", "ひしもち", "よもぎ", "和菓子", "春", "三色",
             "hinamatsuri", "hishi mochi", "doll festival", "rice cake", "wagashi", "spring"],
    "description_ja": "よもぎ色、白、桃色の餅を重ねた、幅13.2cmの菱餅です。角には丸みをつけ、三色の境目に浅いくびれを入れました。",
    "description_en": "A diamond of mugwort green, ivory and pink rice cake for the Doll Festival. The pressed layers meet at two shallow seams.",
    "studio_backdrop": (.30, .27, .32),
    "collider_mode": "grounded_convex",
    "closeup_targets": [
        ("Pressed layers", (0, -.042, .021), (.042, -.086, .011)),
        ("Soft long corner", (.06, 0, .023), (.064, -.057, .033)),
        ("Top edge", (0, .027, .043), (-.012, .061, .059)),
        ("Foot and underside", (0, -.033, .002), (.04, -.067, -.059)),
    ],
    "cross_sections": [("Short diagonal", "X", 0), ("Long diagonal", "Y", 0)],
}


def rice():
    mat = mat_food("Pounded rice", kind="dango", color=(1, .985, .97))
    tree = mat.node_tree
    bsdf = next(n for n in tree.nodes if n.type == 'BSDF_PRINCIPLED')
    bsdf.inputs["Roughness"].default_value = .57
    split = tree.nodes.new("ShaderNodeSeparateXYZ")
    coord = tree.nodes.new("ShaderNodeTexCoord")
    tree.links.new(coord.outputs["Generated"], split.inputs[0])
    tint = tree.nodes.new("ShaderNodeValToRGB")
    tree.links.new(split.outputs["Z"], tint.inputs[0])
    ramp = tint.color_ramp
    ramp.interpolation = 'CONSTANT'
    ramp.elements[0].color = (.32, .49, .093, 1)
    ramp.elements[1].position = 2 / 3
    ramp.elements[1].color = (.99, .395, .49, 1)
    ramp.elements.new(1 / 3).color = (1, .922, .767, 1)
    mix = tree.nodes.new("ShaderNodeMixRGB")
    mix.blend_type = 'MULTIPLY'
    mix.inputs[0].default_value = 1
    tree.links.new(bsdf.inputs["Base Color"].links[0].from_socket, mix.inputs[1])
    tree.links.new(tint.outputs[0], mix.inputs[2])
    tree.links.new(mix.outputs[0], bsdf.inputs["Base Color"])
    return mat


def build():
    # Offset the diamond's four corners along a circular arc at each section.
    alpha = math.atan2(63, 40)
    corners = [(63, 0, 0, alpha, 6), (0, 40, math.pi/2, math.pi/2-alpha, 4),
               (-63, 0, math.pi, alpha, 6), (0, -40, -math.pi/2, math.pi/2-alpha, 4)]
    boundary = []
    for x, y, axis, half, steps in corners:
        for i in range(steps + 1):
            a = axis + half * (2 * i / steps - 1)
            boundary.append((x, y, math.cos(a), math.sin(a)))
    sections = [(0, 1.2), (.18, 2), (.62, 2.63), (1.24, 2.95), (1.85, 3)]
    for z in (44/3, 88/3):
        sections.extend([(z - 1.2, 3), (z - .42, 2.83), (z, 2.18),
                         (z + .42, 2.83), (z + 1.2, 3)])
    sections.extend([(44-z, r) for z, r in reversed(sections[:5])])
    bm = bmesh.new()
    rings = [[bm.verts.new(((x+r*dx)*.001, (y+r*dy)*.001, z*.001))
              for x, y, dx, dy in boundary] for z, r in sections]
    for lower, upper in zip(rings, rings[1:]):
        for i in range(len(lower)):
            bm.faces.new((lower[i-1], lower[i], upper[i], upper[i-1]))
    bm.faces.new(list(reversed(rings[0])))
    bm.faces.new(rings[-1])
    cake = new_mesh_object("Hishi Mochi", bm, rice(), auto_smooth_deg=49, weighted_normal=False)
    return {"objects": [cake]}


def layout_uv0(opaque_objs):
    # Arc length keeps the four long cut faces at the same density.
    mesh = opaque_objs[0].data
    width = 24
    chain = [0]
    for i in range(width):
        chain.append(chain[-1] + (mesh.vertices[width*4+i].co -
                                   mesh.vertices[width*4+(i+1) % width].co).length)
    for face in mesh.polygons:
        corners = [idx % width for idx in face.vertices]
        for loop, idx, k in zip(face.loop_indices, face.vertices, corners):
            p = mesh.vertices[idx].co
            if abs(face.normal.z) > .99999:
                uv = ((.25 if p.z > .02 else .75) + 5.25*p.y,
                      .375 + (-5.25 if p.z > .02 else 5.25)*p.x)
            else:
                if k == 0 and width-1 in corners:
                    k = width
                uv = (.019 + .962 * chain[k] / chain[-1], .762 + 4.9*p.z)
            for layer in mesh.uv_layers:
                layer.data[loop].uv = uv
