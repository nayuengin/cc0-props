"""Wide-mouthed specimen jar, with a separate glass wall and a paper label."""
from math import pi, sin, cos
import bpy
import bmesh
from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_glass, mat_paper, mat_plastic
from pipeline.turned import turn, unwrap

PROP_META = {
    "id": "specimen-jar", "name_ja": "広口の標本瓶", "name_en": "Wide-Mouth Specimen Jar",
    "category": "laboratory", "budget_tier": "small", "tex_res": 1024,
    "tags": ["瓶", "ガラス", "試料", "理科室", "標本", "薬品棚", "実験室", "容器", "ジャー",
             "lab", "biology", "jar", "glass", "science", "specimen", "sample", "container"],
    "description_ja": "橙色のふたが付いた空の標本瓶です。広い口と厚いガラス底、正面に沿う無地のラベルを備えています。",
    "description_en": "An empty glass specimen jar for a classroom or museum shelf. A ribbed orange cap closes the wide neck. The blank label follows the curve of the glass.",
    "collider_mode": "grounded_convex", "studio_backdrop": (.16, .25, .31),
    "closeup_targets": [
        ("Grip ridges", (.031, -.027, .099), (.049, -.046, .015)),
        ("Neck clearance", (-.018, -.031, .086), (-.026, -.048, -.029)),
        ("Label edge", (.032, -.027, .04), (.057, -.022, .012)),
        ("Foot", (0, -.035, .002), (.023, -.052, -.04)),
    ],
    "cross_sections": [("Lid and rim", "X", .001), ("Paper and wall", "Z", .042)],
}

GLASS = [(0, 1.8), (33, 1.8), (36, 0), (39, 0), (42, 2), (43, 5),
         (43, 74), (42, 77), (37, 82), (37, 100.1), (33.8, 100.1),
         (33.8, 81), (39.5, 75), (39.5, 8), (36, 6.5), (0, 6.5)]
LID = [(0, 100), (38, 100), (38, 88), (41.65, 88), (41.65, 105.8),
       (41.5, 107.4), (39.5, 108), (0, 108)]
N = 28


def lid(material, n):
    obj = turn("Fluted cap", LID, n, material, 29)
    for i in range(0, n, 2):
        for ring in (2, 3):
            v = obj.data.vertices[1 + ring*n + i]
            v.co.x *= 43/41.65
            v.co.y *= 43/41.65
    for edge in obj.data.edges:
        if all(2*n < i <= 4*n for i in edge.vertices):
            edge.use_edge_sharp = True
    obj.data.update()
    return obj


def label(material=None):
    bm = bmesh.new()
    rows = []
    for k in range(-4, 5):
        a = 2*pi*k/N
        edge = [(42.94, 25), (43.29, 25), (43.29, 56), (42.94, 56)]
        row = [bm.verts.new((r*.001*sin(a), -r*.001*cos(a), z*.001)) for r, z in edge]
        if rows:
            for i in range(4):
                bm.faces.new([rows[-1][i-1], rows[-1][i], row[i], row[i-1]])
        rows.append(row)
    bm.faces.new(rows[0])
    bm.faces.new(rows[-1])
    return new_mesh_object("Paper label", bm, material or mat_paper("Ivory label", (.93, .915, .84)), weighted_normal=False)


def build():
    cap = lid(mat_plastic("Tangerine", (.96, .173, .023), roughness=.4), 80)
    glass = turn("Wide mouth glass", GLASS, N, mat_glass("Glass"), 38)
    return {"objects": [cap, label()], "glass_objects": [glass]}


def layout_uv0(opaque_objs, low=False):
    cap, strip = opaque_objs
    unwrap(cap, LID, 40 if low else 80)
    for layer in cap.data.uv_layers:
        for loop in layer.data:
            loop.uv.y = .343+.65*loop.uv.y
    for f in strip.data.polygons:
        sectors = [i // 4 for i in f.vertices]
        sides = {i % 4 for i in f.vertices}
        for vi, li in zip(f.vertices, f.loop_indices):
            s, t = divmod(vi, 4)
            if min(sectors) == max(sectors):
                x = .934+.033*(s>0)+.013*(t in (1, 2))
                y = .026+.222*(t >= 2)
            elif sides in ({0, 3}, {1, 2}):
                x = .016+.459*(0 in sides)+.054*s
                y = .019+.213*(t >= 2)
            else:
                x = .016+.109*s
                y = .26+.034*(t >= 2)+.016*(t in (1, 2))
            for layer in strip.data.uv_layers:
                layer.data[li].uv = (x, y)


def layout_lod1_uv0(lod1_objs):
    cap, strip, glass = lod1_objs
    for obj, replacement in ((cap, lid(cap.data.materials[0], 40)),
                             (glass, turn("Glass body", GLASS, N, glass.data.materials[0], 38)),
                             (strip, label(strip.data.materials[0]))):
        for layer in obj.data.uv_layers:
            replacement.data.uv_layers.new(name=layer.name)
        obj.modifiers.clear()
        obj.data = replacement.data
        bpy.data.objects.remove(replacement, do_unlink=True)
    unwrap(glass, GLASS, N)
    layout_uv0([cap, strip], True)
    # Center the glass and lid with the 0.29 mm projection of the label, as on LOD0.
    for obj in lod1_objs:
        for v in obj.data.vertices:
            v.co.y += .000145
