"""Twenty-four roasted beans, with a separate toasted skin for each seed."""
from math import cos, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief


PROP_META = {
    "id":"setsubun-soybeans", "category":"setsubun", "budget_tier":"small", "tex_res":1024,
    "name_ja":"豆まきの福豆", "name_en":"Loose Roasted Soybeans",
    "tags":["節分","豆まき","福豆","炒り豆","大豆","豆","食べ物","setsubun","roasted soybeans","beans","food","mamemaki"],
    "description_ja":"豆まき用の炒り大豆をひとつかみ。24粒の福豆を小さな山に盛りました。粒ごとに焼き色や皮のしわ、へその形が違います。",
    "description_en":"A handful of 24 roasted soybeans for Setsubun. Each golden seed has its own fine wrinkles, toast marks and a small brown hilum.",
    "collider_mode":"grounded_convex", "studio_backdrop":(.19,.147,.11), "ao_samples":512,
    "closeup_targets":[
        ("Toasted skins", (.001,-.002,.015), (.006,-.011,.021)),
        ("Front seeds", (-.009,-.012,.004), (-.011,-.026,.006)),
        ("Outer layer", (.019,.01,.005), (.016,.018,.006)),
    ],
    "cross_sections":[("Layers","Y",-.001),("Support","Z",.006)],
}


def kernels():
    # The rotated middle layer seats on four points. Each contact on it is
    # the midpoint of an edge, shared by both levels of detail.
    rng = np.random.default_rng(21355)
    layers = [ [(i,j) for j in (-2,0,2) for i in (-4,-2,0,2,4)],
               [(i,j) for j in (-1,1) for i in (-3,-1,1,3) if (i,j)!=(3,1)],
               [(-2,0),(0,0)] ]
    r = np.array([5.08,4.28,3.86])
    step = .78*(1+cos(tau/16))/2**.5
    pieces = {}
    for level, row in enumerate(layers):
        for i,j in row:
            center = np.array((i*step,j*step,.96+level*1.26))
            center[:2] += rng.uniform(-.047,.047,2)
            phase = rng.uniform(0,tau)
            angle = tau/16 if level==1 else 0
            rings = []
            for k,(z,a) in enumerate([(-.96,.275),(-.63,.78),(0,.99),(.63,.78),(.963,.275)]):
                ring = []
                for t in range(8):
                    u = angle+t*tau/8
                    if k in (0,2,4):
                        u += .14*cos(phase)
                    reach = a*(1+.023*cos(2*u-phase)+.02*sin(3*u+phase))
                    p = center+(reach*cos(u)+.065*z*cos(phase),reach*sin(u)+.072*z*sin(phase),z)
                    if k==4 or (k==0 and level):
                        p[2] += .018*cos(u+phase)
                    ring.append(p)
                rings.append(ring)
            pieces[i,j,level] = np.array(rings)

    for (i,j,level), seed in pieces.items():
        if level!=1:
            continue
        for idx,(dx,dy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
            for h,b,a in ((0,1,3),(2,3,1)):
                neighbour = pieces.get((i+dx,j+dy,h))
                if neighbour is not None:
                    neighbour[a,(2*idx+5)%8] = seed[b,2*idx:2*idx+2].mean(axis=0)
    v = np.array(list(pieces.values()))*r
    v[...,0] += .19*v[...,1]
    v[...,1] -= .08*v[...,0]
    # The loose corner bean has no load above it. Turn its long axis away
    # from the pile, retaining the short flattened contact patch underneath.
    corner = v[14,...,:2]
    pivot = corner.mean((0,1))
    a = .92
    corner[:] = (corner-pivot) @ [[cos(a),-sin(a)],[sin(a),cos(a)]]+pivot+(2.72,4.53)
    v[...,:2] -= (v[...,:2].max((0,1,2))+v[...,:2].min((0,1,2)))*.5
    assert len(v)==24 and abs(v[...,2].min())<1e-7
    return v


def hulls(low=False):
    vertices, faces, uv = [], [], []
    for n,seed in enumerate(kernels()):
        x = 256*(n%4)
        y = 170*(n//4)
        rows = []
        for j,ring in enumerate(seed):
            ids = {}
            for k in range(8):
                if low and j in (0,4) and k%2:
                    continue
                ids[k] = len(vertices)
                vertices.append(ring[k])
            rows.append(ids)
        for j,ids in ((0,rows[0]),(4,rows[4])):
            keys = list(ids)[::1 if j else -1]
            center = len(vertices)
            vertices.append(seed[j].mean(0))
            xx,yy = x+(194 if j else 57),y+24
            for k,t in zip(keys,keys[1:]+keys[:1]):
                faces.append([center,ids[k],ids[t]])
                uv.append([(xx,yy)]+[(xx+14*cos(tau*h/8), yy+(14 if j else -14)*sin(tau*h/8)) for h in (k,t)])
        for j in range(4):
            a,b = rows[j],rows[j+1]
            for i in range(8):
                corners = [(j,i),(j,i+1),(j+1,i+1),(j+1,i)]
                poly,coords = [],[]
                for h,k in corners:
                    if k%8 in rows[h]:
                        poly.append(rows[h][k%8])
                        coords.append((x+12+29*k,y+55+26*h))
                faces.append(poly)
                uv.append(coords)
                if len(a)!=len(b) and i%2==0:
                    h = j if len(a)==4 else j+1
                    bridge = [(h,i),(h,i+2),(2*j+1-h,i+1)][::1 if h==j else -1]
                    faces.append([rows[u][k%8] for u,k in bridge])
                    uv.append([(x+12+29*k,y+55+26*u) for u,k in bridge])
    return np.asarray(vertices),faces,uv


def shape(mat,low=False):
    points,faces,atlas = hulls(low)
    bm = bmesh.new()
    layer = bm.loops.layers.float_vector.new("SeedCoat")
    vertices = [bm.verts.new(p*.001) for p in points]
    for face,chart in zip(faces,atlas,strict=True):
        poly = [vertices[i] for i in face]
        lookup = dict(zip(poly,chart,strict=True))
        for loop in bm.faces.new(poly).loops:
            loop[layer] = (*lookup[loop.vert],0)
    return new_mesh_object("Roasted soybeans",bm,mat,auto_smooth_deg=97,weighted_normal=False)


def finish():
    rng = np.random.default_rng(392)
    y,x = np.mgrid[:1024,:1024].astype(np.float32)+.5
    n = np.minimum(23,x.astype(int)//256+4*(y.astype(int)//170))
    u = (x%256-12)*tau/232
    v = (y%170-107)/52
    def pick(lo,hi):
        return rng.uniform(lo,hi,24).astype(np.float32)[n]
    fleck = rng.standard_normal(x.shape,dtype=np.float32)
    swirl = np.sin(3*u+2*v+pick(-3,3))
    mottles = np.cos(6*u-8*v+swirl)+np.cos(13*u+4*v+2*swirl)+np.sin(8*u+15*v+pick(-3,3))
    grooves = np.exp(-np.square(3.7*np.sin(13*u+5*v+2.4*swirl+.3*mottles+.14*fleck)))
    pits = np.maximum(fleck-1.8,0)
    belt = np.clip((1.03-np.abs(v))*3,0,1)
    tone = pick(.81,1.04) + .023*fleck + (.041*mottles+.054*swirl-.062*grooves-.13*pits)*belt
    colour = np.stack((.926*tone, .53*tone**1.44,.17*tone**1.84),axis=-1)
    # The elongated hilum has a raised rim and recessed seam.
    a = u-pick(.84,5.44)
    b = v-pick(-.51,.62)
    phi = pick(-.86,.86)
    s = (a*np.cos(phi)+b*np.sin(phi))/pick(.24,.37)
    t = (-a*np.sin(phi)+b*np.cos(phi)+.023*np.sin(3*s))/.128
    r = np.hypot(s,t)+.035*fleck
    scar = np.clip((1-r)*6,0,1)*belt
    lip = np.exp(-np.square(6*(r-1.12)))*belt
    slit = np.exp(-np.square(4*(t+.12)))*scar
    colour *= (1+.125*lip-scar)[...,None]
    colour += np.array([.291,.102,.028])*(scar*(1+.054*fleck)-.78*slit)[...,None]
    relief = -.32*scar-.23*slit+.33*lip+.041*fleck+(.095*mottles-.19*grooves-.09*pits)*belt
    roughness = .51+.022*fleck+.07*scar+.047*grooves*belt
    assert np.isfinite(colour).all()
    return mat_relief("Dry roasted soybean skins",colour.clip(0,1),relief,roughness)


def build():
    return {"objects":[shape(finish())]}


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    chart = mesh.attributes["SeedCoat"]
    for layer in mesh.uv_layers:
        for item,sample in zip(layer.data,chart.data,strict=True):
            u,v,_ = sample.vector
            item.uv = u/1024,v/1024
    mesh.attributes.remove(chart)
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
