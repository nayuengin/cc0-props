"""Two open-backed hand drums with four tension lugs apiece and a fitted bridge."""
from math import sin, cos, tau, pi

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief


PROP_META = {
    "id":"bongo-drums", "category":"leisure", "budget_tier":"small", "tex_res":1024,
    "name_ja":"木胴のボンゴ", "name_en":"Wooden Bongo Drums",
    "tags":["ボンゴ","打楽器","ラテン音楽","楽器","木製","太鼓","音楽室","スタジオ",
            "bongos","percussion","music","drum","hand drum","instrument","studio","wood"],
    "description_ja":"大きさの違う二つの太鼓を、胴に沿って削った木材でつなぎました。胴の下は空洞で、打面の縁に沿って四つずつ締め金具が並びます。",
    "description_en":"A pair of open-bottomed drums with amber staves and pale hide heads. A shaped wooden bridge joins the two shells, each with four metal tension lugs.",
    "studio_backdrop":(.26,.298,.331), "ao_samples":768,
    "closeup_targets":[
        ("Tension shoe",(-.135,-.05,.05),(-.083,-.068,.022)),
        ("Crown",(.149,-.047,.138),(.058,-.071,.029)),
        ("Bridge",(.015,-.012,.076),(.001,-.104,-.026)),
        ("Inner wall",(-.092,.043,.019),(.014,-.044,-.101)),
    ],
    "cross_sections":[("Bridge saddles","Y",.001),("Tension rail","Z",.046)],
}
SHELLS = [(-85,84,169),(102,67,151)]


def wood(r,h,z):
    return r-23+13*(z-17)/(h-42)


def drums(material,low=False):
    n = 12 if low else 20
    bm = bmesh.new()
    layer = bm.loops.layers.float_vector.new("Staves")

    def vertex(x,y,z):
        return bm.verts.new((.001*x,.001*y,.001*z))

    def face(vs,uv):
        for l,p in zip(bm.faces.new(vs).loops,uv,strict=True):
            l[layer] = (*p,0)

    def belt(a,b,u0,u1,v0,v1):
        for i in range(len(a)):
            j = (i+1)%len(a)
            face([a[i],a[j],b[j],b[i]],
                 [(u0[i],v0),(u0[i+1],v0),(u1[i+1],v1),(u1[i],v1)])

    def shell(k,x,r,h):
        profile = [(r-17,h-4,13),(r-21,h-12,21),(r-33,15,105),(r-33,2,116),
                   (r-31,0,119),(r-24,0,127),(r-22,2,131),(r-22,15,149),
                   (r-23,17,152),(r-10,h-25,296),(r-1,h-25,307),(r,h-23,310),
                   (r,h-10,329),(r-1,h-8,332),(r-2,h-7,334),(r-3,h-2,341),(r-6,h,345)]
        u = [14+634*i/n for i in range(n+1)]
        for j,(radius,z,v) in enumerate(profile):
            vs = [vertex(x-radius*sin(tau*i/n),radius*cos(tau*i/n),z) for i in range(n)]
            if j:
                belt(prev,vs,u,u,last,v+346*k)
            else:
                bottom = vs
            prev,last = vs,v+346*k
        for ring,x0,y0,size,sign in [(bottom,758+178*k,736,79-10*k,-1),(vs,842,172+k*321,151-22*k,1)]:
            face(ring,[(x0-size*sin(tau*i/n),y0+sign*size*cos(tau*i/n)) for i in range(n)])

    def lug(k,j,x,r,h):
        angle = tau*(j+.5)/4
        base = (k*4+j)*124+15
        # The rear faces lie on matching planar facets of the stave and hoop.
        d = cos(pi/n)
        rows = [(42,wood(r,h,42)*d,13,7.25,852),
                (58,wood(r,h,58)*d,13,7.25,884),
                (58,wood(r,h,58)*d+4,6,3,894),
                (h-23,r*d+4,6,3,950),
                (h-23,r*d,13,7.25,960),
                (h-10,r*d,13,7.25,992)]
        for idx,(z,rho,l,w,v) in enumerate(rows):
            cut = min(w*.4,2.3)
            outline = [(0,-w),(l-cut,-w),(l,-w+cut),(l,w-cut),(l-cut,w),(0,w)]
            u = [0,23,31,71,79,102,115] if w>4 else [27,36,40,62,66,75,88]
            if low:
                outline = [(0,-w),(l,-w),(l,w),(0,w)]
                u = [0,31,71,102,115] if w>4 else [27,40,62,75,88]
            uv = [base+a for a in u]
            vs = [vertex(x+(rho+t)*cos(angle)-s*sin(angle),(rho+t)*sin(angle)+s*cos(angle),z)
                  for t,s in outline]
            if idx:
                belt(prev,vs,old,uv,last,v)
            if idx in (0,5):
                face(vs,[(base+59+1.12*t,(1007 if idx else 835)+s) for t,s in outline])
            prev,old,last = vs,uv,v

    for k,(x,r,h) in enumerate(SHELLS):
        shell(k,x,r,h)
        for j in range(4):
            lug(k,j,x,r,h)

    # At fixed y the surface is a straight generator on each half-facet.
    # Split the connector at y=0 so the saddle fits at both angular resolutions.
    def ends(y,z):
        return [x+sgn*(wood(r,h,z)-abs(y)*sin(pi/n)/cos(pi/n))
                for sgn,(x,r,h) in zip((1,-1),SHELLS)]
    points = {}
    for i,y in enumerate((-14,0,14)):
        for j,z in enumerate((51,103)):
            for k,x in enumerate(ends(y,z)):
                points[i,j,k] = vertex(x,y,z)
    for side in range(2):
        for i in (0,1):
            cycle = [(i,0),(i+1,0),(i+1,1),(i,1)]
            face([points[p,z,side] for p,z in cycle],[(278+side*84+31*p,717+88*z) for p,z in cycle])
            face([points[p,side,q] for p,q in cycle],
                 [(462+side*88+31*p,717+1.05*(25+1000*points[p,side,q].co.x)) for p,q in cycle])
        cycle = [(0,0),(0,1),(1,1),(1,0)]
        face([points[2*side,z,q] for z,q in cycle],
             [(14+side*129+1.32*(25+1000*points[2*side,z,q].co.x),717+88*z) for z,q in cycle])
    return new_mesh_object("Paired bongos",bm,material,auto_smooth_deg=34,weighted_normal=False)


def finish():
    v,u = np.mgrid[:1024,:1024].astype(np.float32)+.5
    fleck = np.random.default_rng(918).standard_normal(u.shape,dtype=np.float32)
    oak = np.array([.571,.201,.047],np.float32)
    pigment = (u-14)*(10/634)
    grain = pigment+.0082*np.cos(v*.041+u*.19)+.017*np.cos(v*.052+u*.03)
    brush = grain*193+.63*np.sin(u*.11)
    stria = .058*np.sin(grain*96)+.035*np.cos(brush)
    joint = np.exp(-(np.sin(pi*pigment)*23)**2)
    rgb = oak*(1+.051*fleck+stria-.51*joint+.125*np.sin(np.floor(pigment)*4.1))[...,None]
    ht = .037*fleck+.021*np.cos(brush)-.36*joint
    # The bridge is a single piece of maple. Its grain follows the long axis
    # on both the front and the narrower top, independent of triangulation.
    bridge = (v>705)&(v<823)&(u<661)
    across = (u>=260)&(u<444)
    top = u>=444
    length = np.where(top,(v-717)/1.05,(u-14-129*(u>134))/1.32)
    band = np.where(top,(u-462-88*(u>535))/2.21,(v-717)*52/88)
    line = band+.33*np.sin(.084*length+.073*band)+.18*np.sin(.043*length)
    line = np.where(across,np.hypot(.57*(u-310),v-750),line)
    stripe = .072*np.cos(1.64*line+.59*np.sin(.24*line))+.052*np.sin(.56*line)
    rgb[bridge] = oak*(1.02+.04*fleck+stripe)[bridge,None]
    ht[bridge] = (.02*fleck+.18*stripe)[bridge]
    rough = .33+.025*fleck
    metal = np.zeros_like(u)
    roll = v%346
    iron = ((u<661)&(v<705)&(((roll>=108)&(roll<151))|((roll>=299)&(roll<=333))))|(v>823)
    scuff = .049*fleck+.031*np.cos(v*1.61+np.sin(.031*u))
    rgb[iron] = np.array([.56,.493,.408])*(1+scuff[iron,None])
    metal[iron] = .905
    ht[iron] = .013*fleck[iron]
    rough[iron] = .25+.017*fleck[iron]
    # Stamped hexagonal nuts and the circular ends of the tension pins.
    dx = (u-4)%124-62
    for y in (868,976):
        dy = v-y
        d = np.maximum(abs(dx),abs(dx)*.5+.8660254*abs(dy))
        r = np.hypot(dx,dy)
        nut = np.clip(12.45-d,0,1)
        axle = np.clip(6.1-r,0,1)
        ht += 1.33*nut+.73*axle
        rgb *= (1-.62*np.exp(-((d-12.7)/1.15)**2)-.69*np.exp(-((r-6.3)/1.05)**2))[...,None]
    # A thin stretched head with subtle mottling, pale on both faces.
    skin = ((u>=661)&(v<823))|((u<661)&(v<705)&(roll>333))
    bloom = .021*fleck+.013*np.sin(.085*u+.02*v)+.018*np.cos(.047*v+.73*np.sin(.036*u))
    rgb[skin] = np.array([.911,.791,.588])*(1+bloom[skin,None])
    ht[skin] = .032*fleck[skin]
    rough[skin] = .531+.024*fleck[skin]
    return mat_relief("Oxide, maple and hide",rgb.clip(0,1),ht,rough,metal)


def build():
    return {"objects":[drums(finish())]}


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    paint = mesh.attributes["Staves"]
    for layer in mesh.uv_layers:
        for uv,p in zip(layer.data,paint.data,strict=True):
            u,v,_ = p.vector
            uv.uv = u/1024,v/1024
    mesh.attributes.remove(paint)
    for f in mesh.polygons:
        if max(abs(f.normal.z),abs(f.normal.x),abs(f.normal.y))>.999999:
            f.use_smooth = False
    mesh.update()


def layout_lod1_uv0(lod1_objs):
    ob = lod1_objs[0]
    reduced = drums(ob.data.materials[0],True)
    for layer in ob.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    ob.modifiers.clear()
    ob.data = reduced.data
    bpy.data.objects.remove(reduced,do_unlink=True)
    layout_uv0(lod1_objs)


def build_colliders(col):
    from pipeline.craft_lib import make_lathe
    bodies = []
    for k,(x,r,h) in enumerate(SHELLS):
        ob = make_lathe(f"UCX_bongo-drums_{k+1:02d}",[((r-22)*.001,0),(r*.001,(h-18)*.001),
                        ((r-3)*.001,h*.001)],segments=12,close_bottom=True,close_top=True,col=col)
        ob.modifiers.clear()
        for v in ob.data.vertices:
            v.co.x += .001*x
        bodies.append(ob)
    bm = bmesh.new()
    for y in (-.014,.014):
        for z in (.051,.103):
            for x in (-.021,.055):
                bm.verts.new((x,y,z))
    bmesh.ops.convex_hull(bm,input=bm.verts[:])
    bodies.append(new_mesh_object("UCX_bongo-drums_03",bm,col=col,weighted_normal=False))
    return bodies
