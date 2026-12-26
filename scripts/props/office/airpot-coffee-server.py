"""Tabletop coffee airpot. A spun steel flask, polymer pump and a swept outlet with a recessed bore."""
from math import sin, cos, radians
import bpy
import numpy as np

from pipeline.turned import turn, unwrap
from pipeline.pbr_materials import mat_relief, mat_plastic
from pipeline.craft_lib import make_lathe, make_beveled_box, apply_smooth_by_angle

PROP_META = {
    "id": "airpot-coffee-server", "name_ja": "卓上コーヒーポット", "name_en": "Pump Coffee Airpot",
    "category": "office", "budget_tier": "small", "tex_res": 1024, "ao_samples": 256,
    "tags": ["コーヒー", "保温ポット", "エアーポット", "給湯室", "オフィス", "喫茶店", "会議室",
             "coffee dispenser", "vacuum flask", "pump", "steel", "buffet", "cafe", "office"],
    "description_ja": "会議室や給湯室に置く、高さ33.5cmの卓上ポットです。ステンレスの胴には横方向の細い研磨跡を入れ、上部に押し板と下向きの注ぎ口を付けました。",
    "description_en": "A 33.5 cm pump flask for a meeting room or coffee station. The brushed steel body sits between a rubber foot and a molded lid with a push plate. Static model.",
    "closeup_targets": [
        ("Pump seat", (.022,-.008,.328), (.042,-.066,.042)),
        ("Spout root", (.014,-.047,.278), (.071,-.023,.012)),
        ("Outlet", (0,-.087,.245), (.024,-.043,-.075)),
        ("Lower cuff", (.026,-.042,.021), (.019,-.053,.018)),
    ],
    "cross_sections": [("Bore", "X", .0002), ("Socket", "Z", .275)],
}

BODY = [(0,0), (65,0), (68,.8), (70,2.5), (71,6), (73,7),
        (73,21), (72,23), (70,23.5), (70,247), (72,247.5), (73,249),
        (73,281), (72.3,282), (71.2,282.3), (71.2,284), (72.6,284.8),
        (72.6,287), (69.3,311), (67.1,315), (61,318), (40,324),
        (36,324), (36,330), (34,333), (30,335), (0,335)]
# Distance from centre, height, angle from horizontal, two local radii. The last three rows turn inward.
SPOUT = [(60,278,0,0,0), (60,278,0,18,19), (74,278,0,18,19),
         (76,278,0,16.5,17), (85,278,0,14.4,15), (91,277,10,13.6,14),
         (99,274,29,12.7,13), (105.3,269,48,12,12.4), (109.5,263,66,11.5,12),
         (111.6,255,85,11,11.4), (112,251,90,11,11), (112,247,90,11,11),
         (112,245,90,9.5,9.5), (112,245,90,6.7,6.7), (112,246,90,6,6),
         (112,254,90,6,6), (112,255,90,5,5), (112,255,90,0,0)]
TUBE = [(r, i*5) for i, (_, _, _, r, _) in enumerate(SPOUT)]
N = ((32,12), (20,8))


def brushed():
    rng = np.random.default_rng(6248)
    fine = rng.normal(size=(1024,1024)).astype(np.float32)
    grain = rng.uniform(-1, 1, (1024,1)).astype(np.float32) + fine*.21
    steel = np.array([.57,.554,.532], np.float32)*(1+.052*grain[...,None])
    return mat_relief("Spun steel", steel, .087*grain, .343+.058*grain, .96)


def position(ob, i, n):
    for v in ob.data.vertices:
        if not i:
            v.co.y += .025
        else:
            row = 1+(v.index-1)//n
            d,h,angle,r,b = SPOUT[row]
            t = radians(angle)
            y = (v.co.y*b/r) if r else 0
            v.co = (v.co.x, (25-d)*.001-y*sin(t), h*.001+y*cos(t))
    ob.data.update()
    apply_smooth_by_angle(ob, 39, weighted_normal=False)


def build():
    mat = mat_plastic("Graphite", color=(.021,.024,.029), roughness=.43)
    pot = turn("Flask", BODY, 32, mat)
    pot.data.materials.append(brushed())
    for f in pot.data.polygons:
        f.material_index = int(min(1+(k-1)//32 for k in f.vertices) == 8)
    objects = [pot,turn("Pouring lip", TUBE, 12, mat)]
    for i, ob in enumerate(objects):
        position(ob, i, N[0][i])
    return {"objects": objects}


def layout_uv0(opaque_objs, low=False):
    for i, ob in enumerate(opaque_objs):
        n = N[low][i]
        profile = TUBE if i else BODY
        mesh = ob.data
        if low:
            part = turn("Reduced", profile, n, mesh.materials[0])
            for layer in mesh.uv_layers:
                part.data.uv_layers.new(name=layer.name)
            ob.modifiers.clear()
            ob.data = mesh = part.data
            bpy.data.objects.remove(part, do_unlink=True)
        else:
            for v in mesh.vertices:
                if i:
                    row = 1+(v.index-1)//n
                    d,h,a,r,b = SPOUT[row]
                    v.co = (v.co.x, ((25-d)*.001-v.co.y)*sin(radians(a))
                            + (v.co.z-h*.001)*cos(radians(a)), TUBE[row][1]*.001)
                else:
                    v.co.y -= .025
        unwrap(ob, profile, n)
        position(ob, i, n)
        for layer in mesh.uv_layers:
            for item in layer.data:
                u,v = item.uv
                item.uv = (.759+.234*u,.01+.619*v) if i else (.75*u,v)
        normals = [(0,0,0)]*len(mesh.loops)
        for f in mesh.polygons:
            if abs(f.normal.z) > .999999:
                for j in f.loop_indices:
                    normals[j] = tuple(f.normal)
        mesh.normals_split_custom_set(normals)
        mesh.update()


def layout_lod1_uv0(lod1_objs):
    layout_uv0(lod1_objs, True)


def build_colliders(col):
    flask = make_lathe("UCX_airpot-coffee-server_01", [(.069,0), (.073,.01), (.073,.301), (.04,.335)],
                       12, close_bottom=True, close_top=True, col=col)
    flask.modifiers.clear()
    for v in flask.data.vertices:
        v.co.y += .025
    flask.data.update()
    spout = make_beveled_box("UCX_airpot-coffee-server_02", (.029,.057,.039),
                             (0,-.068,.270), rotation=(.32,0,0), bevel=0, col=col)
    spout.modifiers.clear()
    return [flask, spout]
