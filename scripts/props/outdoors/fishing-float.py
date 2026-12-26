"""A hand-painted float laid on its side. The doubled wire is set into the heel."""
from math import cos, sin, radians
import bpy
from pipeline.craft_lib import apply_smooth_by_angle
from pipeline.pbr_materials import mat_metal, mat_plastic
from pipeline.turned import turn, unwrap

PROP_META = {
    "id": "fishing-float", "name_ja": "朱の穂先の釣りウキ", "name_en": "Vermilion Fishing Float",
    "category": "outdoors", "budget_tier": "small", "tex_res": 1024,
    "tags": ["釣り", "浮き", "ウキ", "釣具", "アウトドア", "fishing", "float", "bobber", "angling", "tackle", "outdoors"],
    "description_ja": "白いしずく形の胴に黒と黄色の帯を入れた全長12.8cmのウキです。真鍮の糸通しと朱色の穂先が見えるように横に寝かせてあります。",
    "description_en": "A 128 mm fishing float with a white body, black and yellow bands and a vermilion tip. Laid on its side with a brass wire eye at the heel.",
    "collider_mode": "grounded_convex", "studio_backdrop": (.27,.35,.39),
    "closeup_targets": [
        ("Brass line eye", (-.058,0,.0123), (.003,-.025,.003)),
        ("Heel and shoulder", (-.031,0,.013), (.008,-.044,.016)),
        ("Painted neck", (.019,0,.016), (-.017,-.045,.01)),
        ("Antenna", (.050,0,.0123), (.008,-.035,.009)),
    ],
    "cross_sections": [("Bent wire", "Y", 0), ("Belly", "X", -.011)],
}

# Radius and longitudinal coordinate, mm.
PROFILE = [
    (0,-55.8), (2.6,-55.8), (3.0,-55.2), (3.18,-53.7), (3.18,-51.1),
    (3.32,-50.7), (3.32,-49.25), (3.1,-48.95), (3.1,-41),
    (3.5,-38.8), (5,-36.25), (7.24,-32.7), (9.5,-28), (11.5,-22),
    (12.6,-17), (13,-12), (13,1), (12.2,6), (11.25,9), (9.44,13.5),
    (6.7,19), (4.04,24.6), (2.78,28.8), (2.48,33), (2.48,39.6),
    (2.54,42.5), (2.1,56.3), (1.74,62.1), (1.38,63.37), (.86,63.85), (0,64),
]
HEIGHT = .0123
ARC = [radians(30+i*(300/14)) for i in range(15)]
PATH = [(-52.15,1.43),(-56.37,1.43)] + [(-60.1+3.25*cos(a),3.25*sin(a)) for a in ARC] + [
    (-56.37,-1.43),(-52.15,-1.43)]
WIRE = [(0,0)] + [(.65,k) for k in range(len(PATH))] + [(0,len(PATH)-1)]


def form(mat, n):
    body = turn("Float", PROFILE, n, mat)
    for v in body.data.vertices:
        x,y,z = v.co
        v.co = z,x,max(0,HEIGHT+y)
    body.data.update()
    apply_smooth_by_angle(body, 38, weighted_normal=False)
    return body


def build():
    ink = mat_plastic("Ink lacquer", (.008,.011,.017), roughness=.26)
    body = form(ink, 28)
    for name, color in [("Ivory", (.87,.84,.72)), ("Citron", (.97,.67,.006)), ("Poppy", (.91,.047,.006))]:
        body.data.materials.append(mat_plastic(name, color, roughness=.265))
    brass = mat_metal("Wire", "brass", roughness=.25, wear=.045)
    body.data.materials.append(brass)
    for f in body.data.polygons:
        i = min(1+(v-1)//28 for v in f.vertices)
        f.material_index = 4 if i == 5 else 1 if 10<=i<18 else 2 if 19<=i<21 else 3 if i>=24 else 0
    eye = turn("Line eye", WIRE, 8, brass)
    for v in eye.data.vertices:
        u,t,k = v.co
        i = round(k*1000)
        x,z = PATH[i]
        a = radians(90 if i<2 else 270) if i<2 or i>16 else ARC[i-2]
        v.co = (x*.001 + u*cos(a), t, HEIGHT+z*.001 + u*sin(a))
    eye.data.update()
    apply_smooth_by_angle(eye, 54, weighted_normal=False)
    return {"objects":[body,eye]}


def chart(obj, n, wire=False):
    # Axial fans only need projection on their two end faces.
    restore = [v.co.copy() for v in obj.data.vertices]
    for v in obj.data.vertices:
        x,y,z = v.co
        v.co = (z-HEIGHT-(.00143 if x<-.052 and z>HEIGHT else -.00143),y,x) if wire else (y,z-HEIGHT,x)
    unwrap(obj, WIRE if wire else PROFILE, n)
    for v,co in zip(obj.data.vertices,restore):
        v.co = co
    obj.data.update()
    for layer in obj.data.uv_layers:
        for loop in layer.data:
            loop.uv.x = .87+.13*loop.uv.x if wire else .86*loop.uv.x


def layout_uv0(opaque_objs):
    chart(opaque_objs[0], 28)
    chart(opaque_objs[1], 8, True)


def layout_lod1_uv0(lod1_objs):
    dup = lod1_objs[0]
    low = form(dup.data.materials[0], 20)
    for layer in dup.data.uv_layers:
        low.data.uv_layers.new(name=layer.name)
    chart(low, 20)
    dup.modifiers.clear()
    dup.data = low.data
    bpy.data.objects.remove(low, do_unlink=True)

