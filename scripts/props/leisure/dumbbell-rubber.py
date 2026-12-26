"""Overmoulded hex weights on a knurled steel bar, resting on the two long flats."""
from math import sin, cos, radians, tau
import bpy
from pipeline.turned import turn, unwrap
from pipeline.craft_lib import apply_smooth_by_angle
from pipeline.pbr_materials import mat_metal, mat_rubber

PROP_META = {
    "id": "dumbbell-rubber", "category": "leisure", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "ラバー六角ダンベル", "name_en": "Rubber Hex Dumbbell",
    "tags": ["ダンベル", "トレーニング", "ジム", "スポーツ", "筋トレ", "運動", "フィットネス",
             "fitness", "dumbbell", "rubber", "gym", "weights", "sport", "exercise"],
    "description_ja": "両端に青緑のラインを入れた、幅26.6cmのダンベルです。六角形のおもりにはマットなゴムを使い、鋼の握りには細かな滑り止めを刻みました。",
    "description_en": "A 26.6 cm dumbbell with teal stripes on two hexagonal rubber weights, recessed end faces and a textured steel grip.",
    "collider_mode": "boxes",
    "closeup_targets": [
        ("Shoulder", (-.054, -.011, .057), (.039, -.063, .021)),
        ("Hatch on grip", (0, -.008, .057), (.002, -.055, .025)),
        ("Teal inlay", (.11, -.06, .054), (-.019, -.065, .031)),
        ("End recess", (.13, 0, .055), (.162, -.048, .008)),
    ],
    "cross_sections": [("Axis and grip", "Y", 0), ("Hex flats", "X", .099)],
}

# Half-section, from inset end to grip. The fourth value is the finish towards the centre.
END = [(0,133-3,1,0), (29,130,1,0), (31,130.3,1,0), (34,132.7,1,0),
       (35,133,1,0), (50,133,1,0), (53,132.1,1,0), (59.8,125,1,0),
       (61,122,1,0), (61,116,1,1), (61,110.5,1,0), (61,68,1,0), (60,65.2,1,0),
       (53,58,1,0), (50,57,1,0), (24,57,0,0), (21.5,55,0,0), (19,54,0,2),
       (17.6,53,0,2), (17.6,48,0,2), (15,46,0,3)]
ROWS = [(r,-x,h) for r,x,h,m in END] + [(r,x,h) for r,x,h,m in reversed(END)]
PROFILE = [(r,x) for r,x,h in ROWS]
HEIGHT = .061*cos(radians(28))/cos(radians(2))


def grip():
    mat = mat_metal("Diamond knurl", wear=.025, roughness=.37)
    nt = mat.node_tree
    coords = nt.nodes.new("ShaderNodeTexCoord")
    split = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(coords.outputs["Object"], split.inputs[0])

    def calc(fn, a, b):
        node = nt.nodes.new("ShaderNodeMath")
        node.operation = fn
        nt.links.new(a, node.inputs[0])
        if isinstance(b, (int, float)):
            node.inputs[1].default_value = b
        else:
            nt.links.new(b, node.inputs[1])
        return node.outputs[0]

    x, y, z = split.outputs
    axial = calc("MULTIPLY", x, tau/.004)
    angular = calc("MULTIPLY", calc("ARCTAN2", calc("SUBTRACT", z, HEIGHT), y), 24)
    ridges = [calc("COSINE", calc(op, axial, angular), 0) for op in ("ADD", "SUBTRACT")]
    bump = next(n for n in nt.nodes if n.type == "BUMP")
    nt.links.new(calc("MINIMUM", *ridges), bump.inputs["Height"])
    bump.inputs["Distance"].default_value = .00026
    bump.inputs["Strength"].default_value = .63
    return mat


def body(mat, n):
    ob = turn("Hex bar", PROFILE, n, mat)
    for v in ob.data.vertices:
        row, col = divmod(v.index-1, n)
        if v.index == 0 or row == len(ROWS)-2:
            v.co = (v.co.z, 0, HEIGHT)
            continue
        r, x, flat = ROWS[1+row]
        face, corner = divmod(col, n//6)
        a = ([-8, -2, 2, 8] if n == 24 else [-2, 2])[corner]
        if flat:
            angle = radians(60*face+a)
            r *= cos(radians(28))/cos(radians(30-abs(a)))/cos(radians(2))
        else:
            angle = tau * (col-(n//6-1)/2) / n
        v.co = (x*.001, .001*r*cos(angle), HEIGHT+.001*r*sin(angle))
    ob.data.update()
    apply_smooth_by_angle(ob, 41, weighted_normal=False)
    return ob


def build():
    ob = body(mat_rubber("Graphite", (.031, .036, .042)), 24)
    ob.data.materials.append(mat_rubber("Lagoon", (.013,.39,.36)))
    ob.data.materials.append(mat_metal("Collar", roughness=.21, wear=.05))
    ob.data.materials.append(grip())
    for p in ob.data.polygons:
        row = min(1+(i-1)//24 for i in p.vertices)
        p.material_index = END[min(row, len(ROWS)-2-row)][3]
    boxes = [((sign*.095,0,HEIGHT),(.076,.105,2*HEIGHT)) for sign in (-1,1)]
    boxes.append(((0,0,HEIGHT),(.114,.03,.03)))
    return {"objects": [ob], "collider_boxes": boxes}


def chart(ob, n):
    # Unwrap the two end disks in the axis frame.
    for v in ob.data.vertices:
        x, y, z = v.co
        v.co = (y, z-HEIGHT, x)
    unwrap(ob, PROFILE, n)
    for v in ob.data.vertices:
        y, z, x = v.co
        v.co = (x, y, z+HEIGHT)
    ob.data.update()


def layout_uv0(opaque_objs):
    chart(opaque_objs[0], 24)


def layout_lod1_uv0(lod1_objs):
    dup = lod1_objs[0]
    low = body(dup.data.materials[0], 12)
    for layer in dup.data.uv_layers:
        low.data.uv_layers.new(name=layer.name)
    chart(low, 12)
    dup.modifiers.clear()
    dup.data = low.data
    bpy.data.objects.remove(low, do_unlink=True)
