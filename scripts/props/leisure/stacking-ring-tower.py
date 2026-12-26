"""Stacking toy with a socketed knob, a beech spindle and four loose wooden rings."""
from math import cos, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief


PROP_META = {
    "id":"stacking-ring-tower", "category":"leisure", "budget_tier":"small", "tex_res":1024,
    "name_ja":"木の輪積みおもちゃ", "name_en":"Wooden Stacking Rings",
    "tags":["輪積み", "輪っか", "木のおもちゃ", "知育玩具", "おもちゃ", "子ども部屋", "木製", "ブナ",
            "toy", "wood", "stacking rings", "nursery", "playroom", "toddler", "pastel"],
    "description_ja":"ブナの台に、青緑、若草、黄、珊瑚色の輪を重ねた木のおもちゃです。高さは19.4cmで、軸の先には、差し込み式の丸いつまみが付いています。",
    "description_en":"A 19.4 cm wooden stacking toy with a removable beech knob. Four painted rings in turquoise, green, yellow and coral fit around a central wooden post.",
    "ao_samples":512, "studio_backdrop":(.39,.343,.302),
    "closeup_targets":[
        ("Beech base", (.015,-.073,.018), (.04,-.12,.024)),
        ("Ring junction", (0,-.063,.061), (.082,-.095,-.003)),
        ("Knob and top ring", (0,-.012,.154), (.011,-.052,-.007)),
        ("Bearing plane", (.052,-.05,.001), (.052,-.106,-.076)),
    ],
    "cross_sections":[("Spindle and bores", "X", .0001), ("Top ring", "Z", .139)],
}

# A blind socket seats on the spindle end. The knob lifts off vertically.
POST = [(74,0,182), (78,1.5,191), (80,6,201), (80,22,235),
        (78,27,245), (73,29,254), (10,29,331), (10,170,382)]
KNOB = [(10.45,170,398), (10.45,154,414), (13,154,418), (18.6,158,429),
        (23.1,165,445), (24,172,459), (21,181,474), (14.5,189,492), (7,193,505)]


def shape(mat, low=False):
    bm = bmesh.new()
    layer = bm.loops.layers.float_vector.new("RingPrint")

    def join(verts, uvs):
        chart = dict(zip(verts,uvs,strict=True))
        for l in bm.faces.new(verts).loops:
            l[layer] = (*chart[l.vert],0)

    def shell(rows, caps=None):
        n = 12 if low else (16 if caps else 20)
        closed = caps is None
        rings = []
        for r,z,v in rows:
            rings.append([bm.verts.new((.001*r*cos(tau*i/n),.001*r*sin(tau*i/n),.001*z)) for i in range(n)])
        for k in range(len(rows)-1+int(closed)):
            lo, hi = rings[k], rings[(k+1)%len(rows)]
            a = rows[k][2]
            b = rows[k+1][2] if k+1<len(rows) else a+9
            for i in range(n):
                j = (i+1)%n
                u, w = 16+992*i/n, 16+992*(i+1)/n
                join([lo[i],lo[j],hi[j],hi[i]],[(u,a),(w,a),(w,b),(u,b)])
        if not closed:
            for ring,z,x,radius,sign in [(rings[0],*caps[0],-1), (rings[-1],*caps[1],1)]:
                # Keep the two flat bearing faces in contact without giving
                # cleanup a coincident centre vertex to weld across parts.
                offset = .00135*sign if z==170 else 0
                pole = bm.verts.new((offset,0,z*.001))
                for i in range(n):
                    tri = [ring[i-1],ring[i],pole][::sign]
                    join(tri, [(x+74000*p.co.x/radius,88+sign*74000*p.co.y/radius) for p in tri])

    shell(POST, [(0,106,74), (170,478,10)])
    shell(KNOB, [(170,666,10.45), (194,290,7)])
    for k,r in enumerate((70,60,50,40)):
        z,v = 29+31*k, 532+122*k
        # A tapered bore with at least 1.5 mm radial clearance.
        shell([(11.5,z,v), (r-10,z,v+15), (r-4,z+2,v+24), (r-1,z+7,v+34),
               (r,z+15.5,v+47), (r-1,z+24,v+60), (r-4,z+29,v+70),
               (r-10,z+31,v+79), (12.1,z+31,v+94)])
    return new_mesh_object("Stacking rings",bm,mat,auto_smooth_deg=43,weighted_normal=False)


def finish():
    y,x = np.mgrid[:1024,:1024].astype(np.float32)+.5
    fleck = np.random.default_rng(113).normal(0,1,x.shape).astype(np.float32)
    # Turned grain wraps around the sides. End grain is visible under the base.
    phase = tau*(x-16)/992
    knot = (3.6*np.sin(phase*5+y*.034)+2.4*np.cos(phase*9-y*.026))
    radius = np.hypot((x-99)*.84,y-103)
    t = np.where(y<171,radius+.93*np.sin(x*.097), y+knot)
    lines = np.cos(.49*t+.42*np.sin(.21*t)+.09*fleck)
    pore = np.cos(1.42*t+.92*np.sin(.18*t))
    grain = .058*lines+.025*pore+.021*fleck
    rgb = np.array([.748,.463,.231],np.float32)*(1+grain[...,None])
    rough = .326+.035*lines+.012*fleck
    ht = .061*lines+.03*pore+.027*fleck
    for k,colour in enumerate([(.039,.49,.51),(.349,.655,.089),(.99,.605,.04),(.904,.128,.095)]):
        mask = (y>518+122*k)&(y<=640+122*k)
        rgb[mask] = np.array(colour,np.float32)*(1+.014*fleck[mask,None])
        rough[mask] = .223+.008*fleck[mask]
        ht[mask] = .012*fleck[mask]
    return mat_relief("Lacquered rings and beech",rgb.clip(0,1),ht,rough)


def build():
    return {"objects":[shape(finish())]}


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    chart = mesh.attributes["RingPrint"]
    for layer in mesh.uv_layers:
        for item,sample in zip(layer.data,chart.data,strict=True):
            u,v,_ = sample.vector
            item.uv = u/1024,v/1024
    mesh.attributes.remove(chart)
    for f in mesh.polygons:
        if abs(f.normal.z)>.999999:
            f.use_smooth = False
    mesh.update()


def layout_lod1_uv0(lod1_objs):
    ob = lod1_objs[0]
    lower = shape(ob.data.materials[0], True)
    for layer in ob.data.uv_layers:
        lower.data.uv_layers.new(name=layer.name)
    lower.data.uv_layers["UVMap"].active_render = True
    ob.modifiers.clear()
    ob.data = lower.data
    bpy.data.objects.remove(lower, do_unlink=True)
    layout_uv0(lod1_objs)


def build_colliders(col):
    from pipeline.craft_lib import make_lathe
    ob = make_lathe("UCX_stacking-ring-tower_01",[(.079,0),(.079,.024),(.04,.149),(.022,.183),(.01,.194)],
                    segments=10,close_bottom=True,close_top=True,col=col)
    ob.modifiers.clear()
    return [ob]
