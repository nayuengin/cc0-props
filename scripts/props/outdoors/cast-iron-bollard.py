"""Sand-cast street post. Raised beads are part of the casting, with no loose spheres."""
from math import cos, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import make_lathe, new_mesh_object
from pipeline.pbr_materials import mat_relief


PROP_META = {
    "id": "cast-iron-bollard", "category": "outdoors", "budget_tier": "medium", "tex_res": 1024,
    "name_ja": "金帯の鋳鉄製車止め", "name_en": "Cast Iron Street Bollard",
    "tags": ["車止め", "ボラード", "街路", "歩道", "公園", "街並み", "鋳鉄", "金帯", "屋外",
             "bollard", "street", "pavement", "park", "cast iron", "traffic", "post", "urban"],
    "description_ja": "歩道や広場に並べる、深い青緑の車止めです。高さは76.6cm。足元には鋳物の玉飾りを巡らせ、丸い頭の下に金色の帯を二本入れました。",
    "description_en": "A 76.6 cm cast iron bollard for sidewalks and squares. A beaded foot, two narrow gold bands and a domed cap stand out against deep blue-green paint.",
    "ao_samples": 256, "studio_backdrop": (.46, .44, .393),
    "closeup_targets": [
        ("Crown", (0, 0, .697), (.18, -.348, .15)),
        ("Gold bands", (0, -.07, .61), (-.13, -.187, .057)),
        ("Cast beads", (0, -.145, .093), (.064, -.155, .049)),
        ("Ground arris", (.085, -.138, .015), (.093, -.156, -.048)),
    ],
    "cross_sections": [("Casting", "X", .013), ("Bead relief", "Z", .092)],
}

# Radius in millimetres, height, print coordinate, relief depth. Give the
# short curved mouldings more texels than the straight central shaft.
PROFILE = [
    (165,0,184,0), (169,2,189,0), (170,6,194,0), (170,54,232,0),
    (169,59,237,0), (166,63,242,0), (161,65,248,0), (143,65,265,0),
    (136,68,272,0), (132,74,279,0), (134,78,284,6), (135,84,295,14),
    (135,92,305,18), (135,101,316,14), (134,107,327,6), (130,111,333,0),
    (121,112,342,0), (119,116,347,0), (126,119,355,0), (129,124,361,0),
    (129,137,374,0), (125,144,381,0), (116,150,390,0), (107,157,401,0),
    (101,171,414,0), (99,186,426,0), (69,551,691,0),
    (69,562,701,0), (72,565,706,0), (76,567,711,0), (77,570,715,0),
    (77,584,730,0), (74,587,735,0), (68,590,742,0),
    (68,608,763,0), (74,611,770,0), (77,614,775,0),
    (77,628,791,0), (74,631,796,0), (68,634,802,0),
    (69,646,817,0), (73,650,824,0), (84,654,836,0), (87,659,842,0),
    (87,669,853,0), (84,674,860,0), (81,676,864,0), (81,690,878,0),
    (79,704,892,0), (74,719,908,0), (66,732,923,0), (55,744,941,0),
    (43,753,958,0), (29,760,976,0), (15,764.5,996,0),
]


def casting(mat, low=False):
    bm = bmesh.new()
    chart = bm.loops.layers.float_vector.new("Casting")
    def vertex(x, y, z):
        return bm.verts.new((.001*x, .001*y, .001*z))

    def face(corners):
        mapping = dict(corners)
        for loop in bm.faces.new(list(mapping)).loops:
            loop[chart] = (*mapping[loop.vert], 0)

    for k, (r, z, v, depth) in enumerate(PROFILE):
        if low and k in (1, 4, 6, 8, 10, 14, 17, 19, 21, 23, 25, 28, 30, 37, 41, 43, 46, 48, 50, 52):
            continue
        n = (64 if low else 128) if depth else (20 if low else 32)
        ring = []
        for i in range(n):
            theta = tau*i/n
            radius = r + depth*(.5+.5*cos(16*theta))**.66
            ring.append(vertex(radius*sin(theta), -radius*cos(theta), z))
        if k:
            i = j = 0
            while i < m or j < n:
                d = (i+1)*n-(j+1)*m
                row = [(last[i % m], (16+992*i/m, before))]
                if d <= 0:
                    i += 1
                    row.append((last[i % m], (16+992*i/m, before)))
                if d >= 0:
                    row.append((ring[(j+1) % n], (16+992*(j+1)/n, v)))
                row.append((ring[j % n], (16+992*j/n, v)))
                j += int(d >= 0)
                face(row)
        else:
            bottom = ring
        last, m, before = ring, n, v

    for row, x, z, scale in [(bottom, 100, 0, 426), (ring, 290, 766, 4600)]:
        pole = vertex(0, 0, z)
        for i in range(len(row)):
            tri = [row[i-1], row[i], pole]
            if z == 0:
                tri.reverse()
            face([(p, (x + scale*p.co.x, 87 + scale*p.co.y*(1 if z else -1))) for p in tri])
    return new_mesh_object("Cast iron", bm, mat, auto_smooth_deg=42, weighted_normal=False)


def finish():
    y, x = np.mgrid[:1024,:1024].astype(np.float32)+.5
    grain = np.random.default_rng(73).normal(0,1,x.shape).astype(np.float32)
    sand = (np.roll(grain,1,0)+np.roll(grain,1,1)+np.roll(grain,-1,1)+np.roll(grain,-1,0))*.25
    colour = np.array([.014, .056, .064],np.float32)*(1+.072*grain+.112*sand)[...,None]
    shine = np.maximum(np.clip(13-abs(y-722.5),0,1), np.clip(13.5-abs(y-783),0,1))
    colour += (np.array([.961,.553,.135],np.float32)*(1+.028*grain[...,None])-colour)*shine[...,None]
    rough = .332 + .043*sand + .024*grain - .071*shine
    height = (.174*grain+.22*sand)*(1-.79*shine)
    return mat_relief("Blue green enamel and gilt bands",colour.clip(0,1),height,rough,.165+.68*shine)


def build():
    return {"objects":[casting(finish())]}


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    chart = mesh.attributes["Casting"]
    for layer in mesh.uv_layers:
        for item, sample in zip(layer.data, chart.data, strict=True):
            u,v,_ = sample.vector
            item.uv = u/1024,v/1024
    mesh.attributes.remove(chart)
    for f in mesh.polygons:
        if abs(f.normal.z)>.999999:
            f.use_smooth = False
    mesh.update()


def layout_lod1_uv0(lod1_objs):
    ob = lod1_objs[0]
    lower = casting(ob.data.materials[0], True)
    for layer in ob.data.uv_layers:
        lower.data.uv_layers.new(name=layer.name)
    lower.data.uv_layers["UVMap"].active_render = True
    ob.modifiers.clear()
    ob.data = lower.data
    bpy.data.objects.remove(lower, do_unlink=True)
    layout_uv0(lod1_objs)


def build_colliders(col):
    result = []
    for i, profile in enumerate([[(.17,0),(.17,.063),(.128,.146)],[(.108,.146),(.069,.56)],
                                 [(.078,.56),(.087,.68),(.048,.766)]]):
        ob = make_lathe(f"UCX_cast-iron-bollard_{i+1:02d}",profile,segments=8,close_bottom=True,
                        close_top=True,col=col)
        ob.modifiers.clear()
        result.append(ob)
    return result
