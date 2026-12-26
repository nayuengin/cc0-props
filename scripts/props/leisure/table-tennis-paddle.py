"""Flared shakehand paddle. All coordinates prior to placement are in mm."""
from math import atan, atan2, cos, dist, sin, pi

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief


PROP_META = {
    "id":"table-tennis-paddle", "category":"leisure", "budget_tier":"small", "tex_res":1024,
    "name_ja":"卓球ラケット", "name_en":"Table Tennis Paddle",
    "tags":["卓球","卓球ラケット","ラケット","ピンポン","シェークハンド","スポーツ","体育館",
            "table tennis","ping pong","paddle","racket","sport","gym"],
    "description_ja":"表に赤、裏に黒のラバーを貼ったシェークハンドの卓球ラケットです。グリップは手元に向かって広がり、中央に濃い色の木を挟んでいます。",
    "description_en":"A shakehand paddle with red and black rubber faces, a laminated blade and a dark strip of wood down the flared handle.",
    "collider_mode":"compound", "ao_samples":384, "studio_backdrop":(.23,.268,.265),
    "closeup_targets":[
        ("Blade laminate", (.074,.041,.009), (.071,-.018,.014)),
        ("Spliced grip", (0,-.086,.026), (.04,-.045,.056)),
        ("Shoulder", (.009,-.022,.019), (-.039,-.034,.032)),
        ("Black rubber", (.003,.05,.002), (.02,.044,-.065)),
    ],
    "cross_sections":[("Core and grip","X",.0015),("Rubber","Y",.036)],
}


def blade(low=False):
    points,faces,charts,flat = [],[],[],set()

    def point(x,y,z):
        points.append((x,y,z))
        return len(points)-1

    def face(ids,uv,planar=False):
        faces.append(list(ids))
        charts.append(list(uv))
        if planar:
            flat.add(frozenset(ids))

    def belt(row,nxt,v,w,lengths):
        arc = 12+1000*np.asarray(lengths)/lengths[-1]
        for i in range(len(row)):
            j = (i+1)%len(row)
            u,t = arc[i:i+2]
            face([row[i],row[j],nxt[j],nxt[i]],[(u,v),(t,v),(t,w),(u,w)])

    def distances(row):
        return np.cumsum([0]+[dist(a,b) for a,b in zip(row,row[1:]+row[:1])])

    # Split at the widest station so both meshes keep the same span.
    n,q = (8,5) if low else (13,8)
    start = atan2(-65/85,(1-(65/85)**2)**.5)
    angles = [start*(1-i/q) for i in range(q)]+[pi*i/(2*n) for i in range(n)]
    arc = angles+[pi/2]+[pi-t for t in reversed(angles)]
    head = [(75.18*cos(a),43+84.68*sin(a)) for a in arc]
    flank = [(-32,-24.3),(-21,-27.6)]
    side = [(-15.9,-32),(-14.7,-38.5),(-13.6,-56),(-13.5,-78),(-14.5,-98),
            (-16.9,-119),(-16.9,-124),(-16,-126.6),(-13.4,-127.68)]
    if low:
        side = [p for i,p in enumerate(side) if i not in (1,4,7)]
    handle = side+[(-x,y) for x,y in reversed(side)]
    contour = head+flank+handle+[(-x,y) for x,y in reversed(flank)]
    path = distances(contour)
    cap = distances(head)
    offset = []
    for i,p in enumerate(contour):
        a = np.subtract(p,contour[i-1])
        b = np.subtract(contour[(i+1)%len(contour)],p)
        a /= np.linalg.norm(a)
        b /= np.linalg.norm(b)
        dx,dy = .32*(a+b)/(1+a@b)
        offset.append((p[0]+dy,p[1]-dx))

    grip_height = 13.
    for sign in (-1,1):
        bevel = [point(x,y,sign*2.68) for x,y in offset]
        edge = [point(x,y,sign*3) for x,y in contour]
        if sign<0:
            bottom = bevel
        else:
            belt(bottom,bevel,639,663,path)
        belt(bevel,edge,651+12*sign,651+15*sign,path)

        # Exposed wood between the grip and rubber.
        def plank(ids,planar=False):
            u = 252 if sign<0 else 772
            uv = [(u+sign*2.84*points[i][0],700+(points[i][1]+128)*2.84) for i in ids]
            face(ids,uv,planar)

        h = len(head)
        wood = edge[h-1:h+3]+edge[-3:]+[edge[0]]
        # A fan with shared edges extends through both slender shoulders.
        mid = point(0,-25.4,3*sign)
        for i,x in enumerate(wood):
            plank([wood[i-1],x,mid],True)

        # Two thin sponge and rubber layers meet at a gently rolled edge.
        prev = edge[:h]
        v = 520 if sign<0 else 578
        for z,f,w in [(3.19,.997,5),(4.78,.997,20),(6.36,.997,35),(6.65,.993,40)]:
            row = [point(x*f,43+(y-43)*f,sign*z) for x,y in head]
            belt(prev,row,v,w+(520 if sign<0 else 578),cap)
            v = w+(520 if sign<0 else 578)
            prev = row
        center = point(0,43,sign*6.65)
        for i,x in enumerate(row):
            tri = [row[i-1],x,center]
            face(tri,[(256*sign+512+sign*3.09*points[j][0],247+3.09*(points[j][1]-52))
                      for j in tri],True)

        prev = edge[h+2:-2]
        assert len(prev)==len(handle)
        scales = [(.991, .995, 4.8),(.958,.974,7.9),(.846,.941,10.5),(.685,.888,12.1),
                  (.52,.809,12.68),(.32,.736,grip_height)]
        if low:
            scales = [scales[k] for k in (1,2,4,5)]
        for a,b,z in scales:
            row = [point(x*a,-80+(y+80)*b,sign*z) for x,y in handle]
            for i,x in enumerate(row):
                plank([prev[i-1],prev[i],x,row[i-1]])
            prev = row
        for i in range(len(side)-1):
            plank([row[i],row[i+1],row[-2-i],row[-1-i]],True)

    data = np.array(points)
    # Find the common tangent of the blade rim and handle on the table.
    grip = data[:,1]<-28
    slope = 0.
    for _ in range(5):
        gap = data[:,2]-data[:,1]*slope
        a,b = (data[mask][gap[mask].argmin()] for mask in (grip,~grip))
        slope = (b[2]-a[2])/(b[1]-a[1])
    t = atan(slope)
    data[:,1:] = data[:,1:] @ np.array([[cos(t),-sin(t)],[sin(t),cos(t)]])
    data[:,:2] -= .5*(data[:,:2].min(0)+data[:,:2].max(0))
    data[:,2] -= data[:,2].min()
    assert np.count_nonzero(data[:,2]<1e-6)>=3
    return data, faces, charts, flat, grip


def shape(mat,low=False):
    points,faces,atlas,planar,_ = blade(low)
    bm = bmesh.new()
    layer = bm.loops.layers.float_vector.new("PaddleFinish")
    vs = [bm.verts.new(p*.001) for p in points]
    for ids,coords in zip(faces,atlas,strict=True):
        v = [vs[i] for i in ids]
        uv = dict(zip(v,coords,strict=True))
        for loop in bm.faces.new(v).loops:
            loop[layer] = (*uv[loop.vert], int(frozenset(ids) in planar))
    return new_mesh_object("Five ply paddle",bm,mat,auto_smooth_deg=43,weighted_normal=False)




def finish():
    y,x = np.mgrid[:1024,:1024].astype(np.float32)+.5
    noise = np.random.default_rng(714).normal(0,1,x.shape).astype(np.float32)
    red = np.where(y<511,x>512,y>569)
    dark = np.array([.016,.019,.024],np.float32)
    vermilion = np.array([.635,.016,.024],np.float32)
    colour = np.where(red[:,:,None],vermilion,dark)
    foam = ((y>=511)&(y<540))|((y>=569)&(y<598))
    colour[foam] = (.89,.492,.214)
    rough = .64+noise*.016
    rough[foam] = .79
    height = .028*noise
    height[foam] *= 2.6
    colour *= (1+.026*noise[:,:,None])

    # Five alternating plies and inlaid ash lines along both grip scales.
    u = np.abs(np.where(x>512,x-772,x-252))
    v = np.abs(y-651)
    ply = y<683
    band = np.where(ply,(v>4.6)&(v<8.8),(u<12)&(y<972))
    key = ~ply&(u>7)&(u<9)&(y<972)
    grain = np.where(ply,y,x)+.52*np.sin(.062*np.where(ply,x,y))+.1*noise
    fibre = .049*np.sin(2.6*grain)+.074*np.sin(.46*grain)+.042*np.cos(.7*grain)
    ash = np.where(band[:,:,None],(.104,.046,.025),(.71,.454,.233))
    ash[key] = (.91,.738,.441)
    wood = y>625
    colour[wood] = (ash*(1+fibre+.016*noise)[:,:,None])[wood]
    height[wood] = (.17*fibre+.013*noise)[wood]
    rough[wood] = (.43+.34*fibre+.009*noise)[wood]
    return mat_relief("Paddle",colour.clip(0,1),height,rough)


def build():
    return {"objects":[shape(finish())]}


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    chart = mesh.attributes["PaddleFinish"]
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
    lower = shape(ob.data.materials[0], True)
    for layer in ob.data.uv_layers:
        lower.data.uv_layers.new(name=layer.name)
    lower.data.uv_layers["UVMap"].active_render = True
    ob.modifiers.clear()
    ob.data = lower.data
    bpy.data.objects.remove(lower, do_unlink=True)
    layout_uv0(lod1_objs)


def hulls():
    points,_,_,_,grip = blade(True)
    for mask,n in [(~grip,13),(grip,10)]:
        cloud = points[mask]
        sel = set(np.flatnonzero(cloud[:,2]<1e-6))
        for t in np.arange(n)*(2*pi/n):
            xy = cloud[:,:2] @ (np.array([sin(t),cos(t)])/np.ptp(cloud[:,:2],axis=0))
            for s in (1,-1):
                sel.add(int((xy+s*cloud[:,2]/48).argmax()))
        neck = points[(points[:,1]>-25.6)&(points[:,1]<-25.1)&(np.abs(points[:,0])<.001)]
        assert len(neck)==2
        if n==10:
            sel.add(int(cloud[:,2].argmax()))
        yield np.unique(np.vstack((cloud[sorted(sel)],neck)),axis=0)


def build_colliders(col):
    result = []
    for k, cloud in enumerate(hulls(), 1):
        bm = bmesh.new()
        for p in cloud:
            bm.verts.new(tuple(x*.001 for x in p))
        bmesh.ops.convex_hull(bm, input=bm.verts[:])
        loose = [v for v in bm.verts if not v.link_faces]
        if loose:
            bmesh.ops.delete(bm, geom=loose, context="VERTS")
        result.append(new_mesh_object(f"UCX_{PROP_META['id']}_{k:02d}", bm, col=col,
                                      auto_smooth_deg=10, weighted_normal=False))
    return result
