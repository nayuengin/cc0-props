"""Low maple footstool with charcoal upholstery and a loop of bridle leather."""
from math import cos, sin, radians, dist
from mathutils import Vector
from pipeline.craft_lib import apply_smooth_by_angle
from pipeline.pbr_materials import mat_wood, mat_leather, mat_fabric, mat_rubber
from pipeline.turned import turn, unwrap, radial_lod

PROP_META = {
    "id": "office-footrest", "name_ja": "カエデの丸い足置き", "name_en": "Maple Office Footstool",
    "category": "office", "budget_tier": "furniture", "tex_res": 2048,
    "tags": ["オフィス","足置き","スツール","フットレスト","木製","椅子","家具","office","footstool",
             "footrest","ottoman","maple","furniture","upholstery"],
    "description_ja": "カエデの胴に、縁取りのあるチャコールグレーの布張りクッションを載せた高さ27cmの足置きです。側面には革の持ち手を付けました。",
    "description_en": "A 27 cm footstool with a maple drum, a hand loop of saddle leather and a charcoal fabric cushion with a piped edge.",
    "collider_mode": "grounded_convex",
    "closeup_targets": [
        ("Strap roots",(-.168,-.10,.135),(-.133,-.117,.03)),
        ("Cushion piping",(.05,-.184,.218),(.10,-.137,.061)),
        ("Maple edge",(.107,-.148,.046),(.082,-.18,.009)),
        ("Inset foot",(.0,-.156,.011),(.061,-.179,-.108)),
    ],
    "cross_sections":[("Upholstered crown","X",0),("Handle", "Y",-.106)],
}

PROFILE = [
    (0,3), (137,3), (141,0), (155,0), (157,1.8), (157,4), (158,5.4), (158,15),
    (156,17), (155,20), (183,20), (188,21), (191,23), (192,26.5), (192,192),
    (191.75,195), (190,197.5), (187,199), (177,199), (177,201), (184,201.7),
    (189,204), (192.8,207.7), (194,213), (192,215.2), (194.2,216.2),
    (195,218), (194.3,219.8), (192.2,220.9), (194,225), (194,229.5),
    (192,238), (187,246), (179,253), (168,257.5), (155,260.4),
    (133,263.8), (107,266), (74,268.3), (41,269.5), (0,270),
]
PATH = [(178,84),(194,84),(208,85),(218,89),(227,97),(233,109),
        (236,123),(237,136),(235,150),(230,161),(222,170),
        (213,175),(202,177),(194,177),(178,177)]
STRIP = [(-9,-2.6),(9,-2.6),(11,-1.4),(11,1.4),(9,2.6),(-9,2.6),(-11,1.4),(-11,-1.4)]
S = [0]
for a, b in zip(PATH, PATH[1:]):
    S.append(S[-1]+dist(a,b))
LOOP = [(0,0)] + [(12,s) for s in S] + [(0,S[-1])]
SHIFT = Vector()


def build():
    base = mat_wood("Maple", species="birch", grain_axis="X", wear=.05, finish="satin")
    drum = turn("Maple footstool", PROFILE, 64, base, 36)
    drum.data.materials.append(mat_rubber("Grip ring", (.023,.02,.016)))
    drum.data.materials.append(mat_fabric("Coal",(.071,.076,.084),"linen"))
    drum.data.materials.append(mat_fabric("Welt",(.034,.037,.04),"canvas"))
    for face in drum.data.polygons:
        i = min(1+(v-1)//64 for v in face.vertices)
        face.material_index = 1 if 1<=i<5 or i==18 else 3 if 24<=i<28 else 2 if i>=19 else 0
    loop = turn("Bridle leather", LOOP, 8, mat_leather("Saddle",(.235,.068,.024),wear=.09))
    angle = radians(210)
    for v in loop.data.vertices:
        i, j = divmod(v.index-1,8)
        u, w = STRIP[j] if 0<=i<len(PATH) else (0,0)
        i = min(len(PATH)-1,max(i,0))
        r,z = PATH[i]
        a = Vector(PATH[min(i+1,len(PATH)-1)]) - Vector(PATH[max(0,i-1)])
        a.normalize()
        r, z = r-a.y*w, z+a.x*w
        v.co = ((r*cos(angle)-u*sin(angle))*.001, (r*sin(angle)+u*cos(angle))*.001, z*.001)
    loop.data.update()
    apply_smooth_by_angle(loop, 39, weighted_normal=False)
    return {"objects":[drum,loop]}


def pack(ob, sx, u):
    for layer in ob.data.uv_layers:
        for loop in layer.data:
            loop.uv.x = u+sx*loop.uv.x


def layout_uv0(opaque_objs):
    global SHIFT
    drum, handle = opaque_objs
    SHIFT = drum.data.vertices[0].co - Vector((0,0,.003))
    for v in drum.data.vertices:
        v.co -= SHIFT
    unwrap(drum, PROFILE, 64)
    for v in drum.data.vertices:
        v.co += SHIFT
    drum.data.update()
    pack(drum,.868,0)
    old = [v.co.copy() for v in handle.data.vertices]
    for v in handle.data.vertices:
        i, j = divmod(v.index-1,8)
        u, w = STRIP[j] if 0<=i<len(PATH) else (0,0)
        v.co = (.001*u, .001*w, 0)
    unwrap(handle, LOOP, 8)
    for v,co in zip(handle.data.vertices,old):
        v.co = co
    handle.data.update()
    pack(handle,.128,.872)


def layout_lod1_uv0(lod1_objs):
    drum = lod1_objs[0]
    radial_lod(drum, PROFILE, 36, 36)
    for v in drum.data.vertices:
        v.co += SHIFT
    drum.data.update()
    pack(drum,.868,0)
