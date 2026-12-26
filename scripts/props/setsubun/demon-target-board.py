"""A painted target disk resting on a three-legged festival easel."""
from math import cos, sin, tau, dist, radians

import bmesh
import bpy
import numpy as np
from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id":"demon-target-board","category":"setsubun","budget_tier":"small","tex_res":1024,
    "name_ja":"豆まき用の鬼の的","name_en":"Oni Bean-Throwing Target",
    "tags":["豆まき","節分","鬼","的当て","的","木製","赤鬼","遊び","福豆",
            "setsubun","oni","target","easel","bean throwing","festival","game"],
    "description_ja":"赤と白の同心円の真ん中に、小さな赤鬼を描いた豆まきの的です。直径30cmの木の円板を三脚に載せました。",
    "description_en":"A little red ogre marks the centre of this bean-throwing target. The 30 cm wooden disc rests on the ledge of a three-legged easel.",
    "ao_samples":512, "studio_backdrop":(.291,.285,.269), "collider_mode":"custom",
    "closeup_targets":[
        ("Oni",(0,-.066,.213),(.006,-.104,.036)),
        ("Lip",(-.025,-.09,.074),(.046,-.063,.033)),
        ("Bracket",(.012,-.009,.265),(.026,.102,.023)),
        ("Foot",(.134,-.082,.008),(.063,.034,-.033))
    ]
}

T = radians(17)
S,C = sin(T),cos(T)
D = S/C


def world(x,y,z):
    return (.001*x,.001*(y*C+z*S-104),.001*(z*C-y*S))


def timbers():
    def chamfer(w,h,e=1.4):
        return [(-w+e,-h),(w-e,-h),(w,-h+e),(w,h-e),(w-e,h),(-w+e,h),(-w,h-e),(-w,-h+e)]
    for sign in (-1,1):
        def front(a,b,z):
            y = b+23
            z = D*y if z is None else z
            return (sign*(25+(294-z)*.39)+a,y,z)
        yield [[front(a,b,z) for a,b in chamfer(11,11)] for z in (None,294)]

    # The rear leg has a flat shoulder against the back of the crosspiece.
    foot = []
    for a,b in chamfer(11,11):
        y = (23+b+.79*272)/(1+.79*D)
        foot.append((a,y,D*y))
    yield [foot]+[[(a,23+b,z) for a,b in chamfer(11,11)] for z in (272,294)]
    for y,z,w,d,h in [(-9,63,150,21,9),(6,282,52,6,24)]:
        yield [[(x,y+a,z+b) for a,b in chamfer(d,h)] for x in (-w,w)]


def disc(r,y,n):
    return [(r*sin(tau*j/n),y,222+r*cos(tau*j/n)) for j in range(n)]


_shift = 0.0


def make(mat,low=False):
    bm = bmesh.new()
    atlas = bm.loops.layers.float_vector.new("Layout")

    def face(vs,uv,flat=False):
        coords = dict(zip(vs,uv,strict=True))
        for corner in bm.faces.new(vs).loops:
            corner[atlas] = (*coords[corner.vert],float(flat))

    def rings(rows):
        return [[bm.verts.new(world(x,y,z)) for x,y,z in row] for row in rows]

    def join(rows,us,vs):
        assert len(rows)==len(vs) and len(us)==len(rows[0])+1
        for i,(a,b) in enumerate(zip(rows,rows[1:])):
            v,w = vs[i:i+2]
            for j,(u,t) in enumerate(zip(us,us[1:])):
                k = (j+1)%len(a)
                face([a[j],a[k],b[k],b[j]],[(u,v),(t,v),(t,w),(u,w)])


    n = 40 if low else 64
    disk = [disc(r,y,n) for r,y in [(148,-18),(149.4,-17.4),(150,-16),(150,-2),
                                      (149.4,-.6),(148,0)]]
    shell = rings(disk)
    join(shell,np.linspace(16,1008,n+1),[443,449,455,479,485,491])
    for k,cx in [(0,255),(-1,769)]:
        face(shell[k],[(cx+x*1.56,763+(z-222)*1.56) for x,y,z in disk[k]],True)

    for k,wood in enumerate(timbers()):
        boards = rings(wood)
        top = 16+105*min(k,3)
        start = 16 if k<4 else 516
        finish = 407 if k<4 else 635
        outline = wood[-1]
        perim = np.cumsum([0]+[dist(a,b) for a,b in zip(outline,outline[1:]+outline[:1])])
        track = np.cumsum([0]+[dist(a[0],b[0]) for a,b in zip(wood,wood[1:])])
        for j,(row,nxt) in enumerate(zip(boards,boards[1:])):
            u0,u1 = start+(finish-start)*track[j:j+2]/track[-1]
            for i in range(8):
                v0,v1 = top+85*perim[i:i+2]/perim[-1]
                h = (i+1)%8
                face([row[i],nxt[i],nxt[h],row[h]],[(u0,v0),(u1,v0),(u1,v1),(u0,v1)],True)
        for side in (0,-1):
            center = (441 if k<4 else 662)-side*39
            p = np.array(wood[side])[:,[0,1] if k<3 else ([1,2] if k==4 else [2,1])]
            face(boards[side],p-p.mean(0)+[center,top+42],True)

    # Three hinge screws on the back, two screw heads at the front.
    n = 10 if low else 16
    for k,(x,y,z,sgn) in enumerate([(-29,34,284,1),(0,34,284,1),(29,34,284,1),
                                    (-115,-30,63,-1),(115,-30,63,-1)]):
        rows = [[(x+r*sin(tau*i/n),y+sgn*d,z+r*cos(tau*i/n)) for i in range(n)]
                for r,d in [(6.5,0),(7,.45),(7,1.4),(6.5,2.35),(5.2,2.9)]]
        studs = rings(rows)
        cy = 47+k*80
        join(studs,np.linspace(757,859,n+1),[cy-18,cy-12,cy-3,cy+8,cy+18])
        for side,cx in ((0,902),(-1,975)):
            face(studs[side],[(cx+(a-x)*3.8,cy+(c-z)*3.8) for a,b,c in rows[side]],True)
    global _shift
    if not low:
        values = [v.co.y for v in bm.verts]
        _shift = (min(values)+max(values))*.5
    bmesh.ops.translate(bm,vec=(0,-_shift,0),verts=list(bm.verts))
    return new_mesh_object("FestivalTarget",bm,mat,auto_smooth_deg=42,weighted_normal=False)


def finish():
    v,u = np.mgrid[:1024,:1024].astype(np.float32)+.5
    grain = np.random.default_rng(73).standard_normal(v.shape,dtype=np.float32)
    arc = v+.00005*(u-410)**2+4*np.sin(u*.008+.024*v)+.16*grain
    fibre = np.sin(arc*1.31)*np.sin(arc*2.71)
    late = (.5+.5*np.sin(.37*arc+.8*np.cos(arc*.024)))**5
    wood = 1+.029*grain+.045*fibre-.156*late
    def tint(factor,tone):
        return factor[...,None]*np.array(tone,np.float32)
    colour = tint(wood,(.72,.457,.218))
    bump = .056*fibre+.034*grain-.091*late
    rough = .466+.027*grain+.064*late
    metal = (u>730)&(v<425)
    cut = (abs((v-7)%80-40)<1.75)&(abs(u-975)<14)
    colour[metal] = tint(.98+.019*grain-.64*cut,(.525,.323,.107))[metal]
    rough[metal] = .304+.027*grain[metal]
    bump[metal] = -.97*cut[metal]+.013*grain[metal]

    x,y = u-255,v-763
    d = np.hypot(x,y)
    ochre = (.928,.767,.486)
    vermilion = (.682,.037,.018)
    soot = (.018,.009,.007)
    rings = (d>184)|((d>89)&(d<138))
    front = d<245
    colour[front] = (tint(rings,vermilion)+tint(~rings,ochre))[front]
    a = abs(x)
    def paint(mask,c):
        colour[mask] = c
    def roundel(r,z,w,h):
        return ((a-r)/w)**2+((y-z)/h)**2<=1
    # Mirrored brush shapes for the curling brows, horns, tusks and fringe.
    paint(roundel(0,-4,62,60)|roundel(61,-8,12,15),soot)
    paint(roundel(0,-5,58,55)|roundel(60,-9,9,11),vermilion)
    for r,z in [(0,43),(23,43),(43,36),(51,19)]:
        paint(roundel(r,z,14,13),soot)
    for shrink,c in [(0,soot),(3,(.993,.558,.038))]:
        paint((y>31+shrink)&(y<73-shrink)&
              (abs(a-24-.39*y)<.46*(73-y)-shrink),c)
    paint(roundel(26,1,18,11),soot)
    paint(roundel(26,1,14,8),ochre)
    paint(roundel(22,2,6,8),soot)
    paint((a>3)&(a<49)&(abs(y-.365*a-4)<6.7),soot)
    paint(roundel(0,-13,10,6),(.395,.016,.005))
    paint(roundel(0,-38,39,13)&(y>-41),soot)
    paint((y>-39)&(y<-15)&(abs(a-24-.084*y)<.27*(-y-15)),ochre)
    colour[front] *= (.943+.022*grain+.025*fibre-.045*late)[front,None]
    bump[front] *= .57
    rough[front] = .426+.017*grain[front]
    return mat_relief("Oni, beech and brass",colour.clip(0,1),bump,rough,metal.astype(np.float32))


def build():
    bpy.context.scene.render.bake.margin_type = "EXTEND"
    return {"objects":[make(finish())]}


def build_colliders(col):
    pieces = list(timbers())
    rear = pieces.pop(2)
    pieces.extend([rear[:2],rear[1:], [disc(150,y,24) for y in (-18,0)]])
    result = []
    for i,rows in enumerate(pieces):
        bm = bmesh.new()
        verts = [bm.verts.new(world(*p)) for row in rows for p in row]
        bmesh.ops.convex_hull(bm,input=verts)
        bmesh.ops.translate(bm,vec=(0,-_shift,0),verts=list(bm.verts))
        result.append(new_mesh_object(f"UCX_demon-target-board_{i+1:02d}",bm,
                                      col=col,weighted_normal=False))
    return result


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    chart = mesh.attributes["Layout"]
    for layer in mesh.uv_layers:
        for item,sample in zip(layer.data,chart.data,strict=True):
            u,v,_ = sample.vector
            item.uv = u/1024,v/1024
    for f in mesh.polygons:
        if chart.data[f.loop_start].vector.z>.5:
            f.use_smooth = False
    mesh.attributes.remove(chart)
    mesh.update()


def layout_lod1_uv0(lod1_objs):
    ob = lod1_objs[0]
    lower = make(ob.data.materials[0], True)
    for layer in ob.data.uv_layers:
        lower.data.uv_layers.new(name=layer.name)
    lower.data.uv_layers["UVMap"].active_render = True
    ob.modifiers.clear()
    ob.data = lower.data
    bpy.data.objects.remove(lower, do_unlink=True)
    layout_uv0(lod1_objs)
