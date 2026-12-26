"""A spherical cut with two independent seed layouts, a striped rind and a flat footing."""
from math import acos, asin, atan2, cos, sin

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id":"watermelon-wedge", "category":"food", "budget_tier":"small", "tex_res":1024,
    "name_ja":"ひと切れのスイカ", "name_en":"Watermelon Wedge",
    "tags":["すいか", "スイカ", "西瓜", "果物", "フルーツ", "断面", "夏", "デザート", "海の家", "食べ物",
            "fruit", "watermelon", "melon", "slice", "summer", "picnic", "dessert", "food"],
    "description_ja":"幅20cmに切った夏のスイカです。赤い果肉に黒い種が並び、裏返すと濃い緑の縞が見えます。皮の底を平らに切って、ひと切れで立つようにしました。",
    "description_en":"A 20 cm slice of watermelon with deep red flesh, dark seeds and a striped green rind. The bottom is trimmed flat so the wedge stands on its own.",
    "collider_mode":"grounded_convex",
    "closeup_targets":[
        ("Seeds",(-.021,-.027,.05),(.021,-.118,.04)),
        ("Rind",(.069,-.027,.03),(.087,-.063,.024)),
        ("Tip",(.003,-.004,.112),(.039,-.083,.021)),
        ("Stripes and sole",(.047,.008,.003),(.067,-.012,-.106)),
    ],
    "cross_sections":[("Cut", "X", 0), ("Foot", "Y", 0)],
}

R, H = 133.4, 126
SIDE, ANGLE = asin(100/R), atan2(41,H)


def wedge(mat, low=False):
    bm = bmesh.new()
    chart = bm.loops.layers.float_vector.new("Cut")
    rows, steps = (10,12) if low else (18,23)
    tip = bm.verts.new((0,0,H*.001))

    def draw(vs, project):
        for loop in bm.faces.new(vs).loops:
            x,y,z = (1000*c for c in loop.vert.co)
            loop[chart] = (*project(x,y,z),0)

    rings = []
    for j in range(rows+1):
        b = ANGLE*(2*j/rows-1)
        flat = acos(H/(R*cos(b)))
        row = []
        for i in range(-steps, steps+1):
            a = 0 if not i else np.sign(i)*(flat+(SIDE-flat)*(abs(i)-1)/(steps-1))
            x = R*sin(a)
            z = 0 if abs(i)<=1 else H-R*cos(a)*cos(b)
            row.append(bm.verts.new((x*.001,(H-z)*sin(b)/cos(b)*.001,z*.001)))
        rings.append(row)
    # Split the curved, non-planar quads along the same diagonal at both export sites.
    for bottom,top in zip(rings,rings[1:]):
        for i in range(steps*2):
            a,b,c,d = bottom[i],bottom[i+1],top[i+1],top[i]
            for vs in ((a,b,d),(b,c,d)):
                draw(vs,lambda x,y,z: (512+4.92*x,143+3*y))
        for k,i in enumerate((0,-1)):
            draw([bottom[i],top[i],tip],lambda x,y,z: (813+5.6*y,313+353*k+3.28*abs(x)))
    for k,row in enumerate((rings[0],rings[-1])):
        for a,b in zip(row,row[1:]):
            draw([a,b,tip],lambda x,y,z: (301+(1-2*k)*2.78*x,312+353*k+2.6*z))
    return new_mesh_object("Watermelon",bm,mat,auto_smooth_deg=19,weighted_normal=False)


def fruit():
    v,u = np.mgrid[:1024,:1024].astype(np.float32)+.5
    rng = np.random.default_rng(1563)
    grain = rng.standard_normal(u.shape,dtype=np.float32)
    def cloud(n):
        a = rng.standard_normal((n+1,n+1),dtype=np.float32)
        s = np.arange(1024)*n/1024
        i = s.astype(int)
        p = (s-i).astype(np.float32)
        p = p*p*(3-2*p)
        b = a[:,i]*(1-p)+a[:,i+1]*p
        return b[i]*(1-p[:,None])+b[i+1]*p[:,None]

    blot, fibre, fleck = cloud(29), cloud(94), cloud(274)
    def mix(a,b,t):
        return a+(b-a)*t[...,None]
    x = (u-301)/2.78
    row = (v>652)
    d = np.hypot(x,(H-(v-312-353*row)/2.6)/cos(ANGLE))
    end = u>608
    d[end] = (v[end]-313-353*row[end])*R/328
    juicy = np.sin(2.4*x+.18*d+blot+fibre)
    rgb = np.empty((*u.shape,3),np.float32)
    rgb[:] = (.756,.024,.016)
    rgb *= (1+.061*blot+.048*fibre+.049*fleck+.03*grain)[...,None]
    rgb += (.008*np.maximum(juicy+.18*fibre,0)**5+.005*fleck)[...,None]
    h = .081*grain+.116*fleck+.036*juicy+.082*fibre
    rough = .376+.021*grain+.036*fleck
    border = d+.71*blot+.33*fibre+.18*grain
    rgb = mix(rgb,(.918,.667,.394),np.clip((border-105)/17,0,1)**1.47)
    rgb = mix(rgb,(.773,.873,.394),np.clip((border-118)/10,0,1))
    rgb = mix(rgb,(.16,.365,.021),np.clip((border-128)/4,0,1))
    rgb = mix(rgb,(.014,.088,.008),np.clip((d-131)/1.3,0,1))
    for index,(cx,cy,ang,sz) in enumerate([
        (-56,53,-.68,1),(-32,72,-.48,.94),(-22,40,-.24,1.1),
        (2,61,.13,.95),(20,82,.31,.83),(30,40,.32,.93),(50,56,.72,1.07),
        (-52,48,-.63,.97),(-27,67,-.47,.9),(-7,41,.22,1.03),
        (5,82,.07,.88),(20,57,.41,1.02),(41,46,.57,.98),(57,58,.65,.91),
    ]):
        second = index>=7
        du,dv = x-cx,(v-312-353*second)/2.6-cy
        s = (dv*cos(ang)-du*sin(ang))/(sz*5.8)
        t = (du*cos(ang)+dv*sin(ang))/(sz*3.18)
        r = np.hypot(t/np.clip(1-.253*s,.48,1.25),s)
        a = np.clip(4.9-4.4*r,0,1)
        edge = np.exp(-((r-1.14)*3.2)**2)
        rgb *= (1-.5*edge[...,None])
        ink = np.array([.038,.012,.004])+.068*np.exp(-2.4*((t+.35)**2+(s-.14)**2))[...,None]
        rgb = mix(rgb,ink,a)
        rough += a*(.236-rough)
        h += -1.29*edge+2.13*np.maximum(0,1-r*r)
    skin = v<287
    phase = (u-512)*.039+np.sin(v*.017)+.46*blot+.24*fibre+.12*fleck
    stripe = np.clip(2.84*np.cos(phase)+.72,0,1)
    green = np.full_like(rgb,(.012,.068,.011))
    green = mix(green,(.124,.308,.024),stripe)
    rgb[skin] = (green*(1+.16*blot+.11*fibre+.067*fleck+.03*grain)[...,None])[skin]
    h[skin] = (.037*grain+.05*fleck+.14*blot+.14*stripe)[skin]
    rough[skin] = (.29+.031*fibre+.006*grain)[skin]
    return mat_relief("Melon skin and flesh",rgb,h,rough)


def build():
    return {"objects":[wedge(fruit())]}


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    cut = mesh.attributes["Cut"]
    for layer in mesh.uv_layers:
        for uv,item in zip(layer.data,cut.data,strict=True):
            u,v,_ = item.vector
            uv.uv = u/1024,v/1024
    mesh.attributes.remove(cut)
    for f in mesh.polygons:
        if abs(f.normal.z)>.999999 or abs(f.normal.y)>.95:
            f.use_smooth = False
    mesh.update()


def layout_lod1_uv0(lod1_objs):
    ob = lod1_objs[0]
    reduced = wedge(ob.data.materials[0],True)
    for layer in ob.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    ob.modifiers.clear()
    ob.data = reduced.data
    bpy.data.objects.remove(reduced,do_unlink=True)
    layout_uv0(lod1_objs)
