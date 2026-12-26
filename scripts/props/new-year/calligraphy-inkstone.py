"""Slate suzuri with a sloping grinding field that feeds a deep rounded well."""
from math import cos, sin, pi
import bmesh
from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_stone

PROP_META = {
    "id": "calligraphy-inkstone", "name_ja": "書き初めの角硯", "name_en": "Suzuri Inkstone for Kakizome",
    "category": "new-year", "budget_tier": "small", "tex_res": 1024,
    "tags": ["正月", "新年", "書き初め", "書初め", "習字", "書道", "すずり", "硯", "墨",
             "calligraphy", "inkstone", "suzuri", "new year", "kakizome", "slate"],
    "description_ja": "書き初めに使う、長辺14.6cmの角硯です。墨をする左側の丘から、右端の深い海へなだらかな傾斜をつけました。",
    "description_en": "A slate inkstone for the first calligraphy of the year. The broad grinding bed slopes into a rounded ink reservoir at the right.",
    "collider_mode": "grounded_convex",
    "closeup_targets": [
        ("Base bevel", (-.066, -.031, .004), (-.035, -.043, .018)),
        ("Well wall", (.056, -.019, .014), (-.034, -.016, .06)),
        ("Grinding slope", (.018, 0, .017), (-.072, .014, .045)),
        ("Slate edge", (-.064, .029, .022), (.028, .043, .027)),
    ],
    "cross_sections": [("Bed and well", "Y", 0), ("Well thickness", "X", .046)],
}

# Left, right, half-width, corner radius, Z. The projected loops are strictly nested.
ROWS = [
    (-70.6,70.6,35.6,9.6,0), (-71.8,71.8,36.8,10.8,.28),
    (-72.6,72.6,37.6,11.6,1), (-73,73,38,12,2.3),
    (-73,73,38,12,21.5), (-72.76,72.76,37.76,11.76,22.3),
    (-72.22,72.22,37.22,11.22,22.84), (-71.5,71.5,36.5,10.5,23),
    (-68.1,68.1,33.1,8.1,23), (-67.2,67.2,32.2,7.8,22.64),
    (-66.55,66.55,31.55,7.7,21.5), (-65.5,65.5,30.5,7.7,20.7),
    (-63.8,64.9,29.9,7.8,20.5), (8,64.25,29.25,8.2,19.75),
    (13,63.5,28.5,8.6,18.8), (16,62.8,27.8,8.8,16.7),
    (20,61.8,26.8,9.1,11.4), (23,60.7,25.7,9.4,9.25),
    (26,59,24,9.7,8.15), (28,57,22,10,7.8), (31,54,19,10,7.7),
]


def outline(row):
    left, right, h, r, z = row
    for j, (x, y) in enumerate(((right-r,h-r),(left+r,h-r),(left+r,-h+r),(right-r,-h+r))):
        for k in range(6):
            angle = (j + k/5) * pi/2
            yield ((x+r*cos(angle))*.001, (y+r*sin(angle))*.001, z*.001)


def build():
    bm = bmesh.new()
    loops = [[bm.verts.new(v) for v in outline(row)] for row in ROWS]
    for a, b in zip(loops, loops[1:]):
        for i in range(24):
            bm.faces.new((a[i-1], a[i], b[i], b[i-1]))
    bm.faces.new(loops[0][::-1])
    bm.faces.new(loops[-1])
    stone = mat_stone("Black slate", "slate", color=(.068, .067, .077))
    bump = next(n for n in stone.node_tree.nodes if n.type == 'BUMP')
    bump.inputs["Distance"].default_value = .00021
    body = new_mesh_object("Suzuri", bm, stone, auto_smooth_deg=39, weighted_normal=False)
    return {"objects": [body]}


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    perimeter = [0]
    for i in range(24):
        perimeter.append(perimeter[-1] + (mesh.vertices[72+i].co - mesh.vertices[72+(i+1)%24].co).length)
    for f in mesh.polygons:
        cols = [i % 24 for i in f.vertices]
        rows = [i // 24 for i in f.vertices]
        for loop, idx, k in zip(f.loop_indices, f.vertices, cols):
            p = mesh.vertices[idx].co
            if min(rows) >= 4:
                uv = (.5+6.58*p.x, .724+6.58*p.y)
            elif max(rows) == 0:
                uv = (.5+4.38*p.x, .175-4.38*p.y)
            else:
                if k == 0 and 23 in cols:
                    k = 24
                uv = (.017+.966*perimeter[k]/perimeter[-1], .354+4.3*p.z)
            for channel in mesh.uv_layers:
                channel.data[loop].uv = uv
