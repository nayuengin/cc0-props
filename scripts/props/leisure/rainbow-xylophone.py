"""Child-size inclined xylophone with softly rounded keys and brass retaining pins."""
from math import cos, sin, tau, radians, dist, atan2

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief


PROP_META = {
    "id":"rainbow-xylophone", "category":"leisure", "budget_tier":"small", "tex_res":1024,
    "name_ja":"虹色の木琴", "name_en":"Rainbow Xylophone",
    "tags":["木琴", "打楽器", "楽器", "音楽", "虹色", "木製", "おもちゃ", "子ども部屋", "知育玩具",
            "toy", "rainbow", "xylophone", "percussion", "instrument", "music", "playroom", "wood"],
    "description_ja":"赤から紫まで、長さの違う七枚の音板を並べた幅26.5cmの木琴です。手前が低い木の台に、丸い真鍮のピンで音板を留めました。",
    "description_en":"Seven painted bars, from a long red key to a short violet one, sit on a sloping wooden frame. Two rounded brass pins hold each bar in place.",
    "ao_samples":512,"studio_backdrop":(.375,.333,.277),
    "closeup_targets":[
        ("Pins",(-.068,-.045,.057),(.013,-.062,.071)),
        ("Shoulder",(-.117,.033,.069),(-.082,.064,.045)),
        ("Foot",(.126,-.071,.014),(.065,-.093,-.002)),
        ("Crosspiece",(0,-.041,.046),(.033,-.057,-.092)),
    ],
    "cross_sections":[("Pins", "X", -.0681), ("Cheeks", "Y", -.044)],
}
C, S = cos(radians(16)), sin(radians(16))


def tilt(x,t,h):
    return x,t*C-h*S,67+t*S+h*C


def cheek_profile():
    # Open housings cut through the sloping edge. Both rails bear on the flats 14 mm below.
    points = [(-91,14),(91,14),(94,15),(95,18),(95,89),(94,92),
              (92,93.12),(89,67+89*S/C)]
    for t in (43,-43):
        points.extend(tilt(0,t+u,h)[1:] for u,h in
                      ((8.12,0),(8.12,-13),(7.12,-14),(-7.12,-14),(-8.12,-13),(-8.12,0)))
    return points+[(-91,67-91*S/C),(-94,39),(-95,36),(-95,18),(-94,15)]


def frame(mat, low=False):
    bm = bmesh.new()
    layer = bm.loops.layers.float_vector.new("Paint")
    def vertex(x,y,z):
        return bm.verts.new((.001*x,.001*y,.001*z))

    def face(vs,uvs):
        for loop,uv in zip(bm.faces.new(vs).loops,uvs,strict=True):
            loop[layer] = (*uv,0)

    def wrap(a,b,u,w,v0,v1):
        arc = [0]
        for i in range(len(a)):
            arc.append(arc[-1]+dist(a[i].co,a[(i+1)%len(a)].co))
        for i in range(len(a)):
            j = (i+1)%len(a)
            p,q = (u+w*d/arc[-1] for d in arc[i:i+2])
            face((a[i],a[j],b[j],b[i]),[(p,v0),(q,v0),(q,v1),(p,v1)])

    def disk(ring, center, uv):
        for i in range(len(ring)):
            vs = (ring[i-1],ring[i],center)
            face(vs,[uv(v) for v in vs])

    def corners(w,d,r,n,split):
        for i,(sx,sy) in enumerate(((-1,-1),(1,-1),(1,1),(-1,1))):
            for j in range(n+1):
                a = tau*(2+i+j/n)/4
                yield sx*(w-r)+r*cos(a),sy*(d-r)+r*sin(a)
            if split and i%2:
                yield sx*w,0

    def annulus(outer, inner, xy, uv):
        # Both loops are convex, ordered counterclockwise. Advance the outer
        # polygon whenever the supporting vertex changes on the next edge.
        def support(i):
            a,b = xy(inner[i-1])
            c,d = xy(inner[i])
            return max(range(len(outer)),key=lambda k:
                       xy(outer[k])[0]*(d-b)-xy(outer[k])[1]*(c-a))
        start = current = support(0)
        advanced = 0
        for i,p in enumerate(inner):
            while current != support((i+1)%len(inner)):
                tri = (outer[current],outer[(current+1)%len(outer)],p)
                face(tri,[uv(k) for k in tri])
                current = (current+1)%len(outer)
                advanced += 1
            tri = (outer[current],inner[(i+1)%len(inner)],p)
            face(tri,[uv(k) for k in tri])
        assert start == current and advanced == len(outer)

    def square(r):
        return [(-r,-r),(r,-r),(r,r),(-r,r)]

    def key(k):
        x = 34*(k-3)
        length = 87-4*k
        local = {}
        def add(a,b,z):
            p = vertex(*tilt(x+a,b,z))
            local[p] = a,b
            return p

        def printed(p):
            a,b = local[p]
            return 39+143*k+1.76*a,177+1.76*b

        def back(p):
            a,b = local[p]
            return 103+143*k+1.47*a,177-1.47*b

        rows = [(0,.6,0),(8.5,0,15),(10,1.4,20)]
        if low:
            rows.pop(1)
        for j,(h,m,v) in enumerate(rows):
            outer = [add(a,b,h) for a,b in corners(15.5-m,length-m,3.6-m,1,True)]
            if j:
                wrap(prior,outer,14,996,349+31*k+pv,349+31*k+v)
            else:
                base = outer
            prior,pv = outer,v

        for j,mid in enumerate((-43,43)):
            slot = 2*k+j
            # Real clearance holes through the key, narrower interference-fit
            # mortises in the rails. The head bears on the face around each hole.
            lower, upper = [[add(a,mid+b,h) for a,b in square(1.97)] for h in (0,10)]
            wrap(lower,upper,642+53*k,38,830+26*j,844+26*j)
            for outline,hole,uv in ((base,lower,back),(outer,upper,printed)):
                boundary = [p for p in outline if mid*local[p][1]>=0]
                boundary.sort(key=lambda p:atan2(local[p][1]-mid,local[p][0]))
                annulus(boundary,hole,local.get,uv)

            foot, neck = [[add(a,mid+b,h) for a,b in square(1.55)] for h in (-9.5,10)]
            u = 14+71*slot
            wrap(foot,neck,u,33,982,1009)
            face(foot,[(u+53+3*a,995+3*b) for a,b in square(1.55)])
            n = 6 if low else 9
            def crown(p):
                a,b = local[p]
                return u+16+2.83*a,950+2.83*(b-mid)

            def shoulder(p):
                a,b = local[p]
                return u+55+1.75*a,950+1.75*(b-mid)

            for j,(r,h) in enumerate(((5.4,10),(4.65,12.42))):
                rim = [add(r*cos(tau*i/n),mid+r*sin(tau*i/n),h) for i in range(n)]
                if j:
                    for i in range(n):
                        vs = [prev[i-1],prev[i],rim[i],rim[i-1]]
                        face(vs,[crown(p) for p in vs])
                else:
                    annulus(rim,neck,local.get,shoulder)
                prev = rim
            disk(rim,add(0,mid,14.03),crown)

    for i in range(7):
        key(i)

    def prism(xs, profile, centers, uv0, uv1, scale=1.26):
        lower = []
        for x,(u,v) in zip(xs,centers):
            vs = [vertex(x,y,z) for y,z in profile]
            cy,cz = np.mean(profile,axis=0)
            coords = [(u+(y-cy)*scale,v+(z-cz)*scale) for y,z in profile]
            face(vs,coords)
            lower.append(vs)
        wrap(*lower,*uv0,*uv1)

    for k,sign in enumerate((-1,1)):
        # Feet seat against the horizontal bottom of each cheek.
        prism((119*sign,132.5*sign),cheek_profile(),
              [(132+250*(i+2*k),620) for i in range(2)],
              (14,610),(691+32*k,708+32*k),1.19)

    def end_caps(n):
        return [(672+60*j,710+78*n) for j in range(6)]

    def rail(k,mid):
        # Each rail spans both cheeks and shows a slightly recessed end on either side.
        local = {}
        def add(a,b,h):
            p = vertex(*tilt(a,mid+b,h))
            local[p] = a,b
            return p
        x = [-132.25,-85,-51,-17,17,51,85,132.25]
        u0 = 14+311*k
        def top(p):
            a,b = local[p]
            return u0+(a+132.25)*1.08,834+b

        front, rear = [[add(a,b,0) for a in x] for b in (-8,8)]
        section = [(-8,0),(-8,-13),(-7,-14),(7,-14),(8,-13),(8,0)]
        edges = []
        for j,i in enumerate((0,-1)):
            u,v = end_caps(0)[2*k+j]
            row = [front[i]]+[add(x[i],b,h) for b,h in section[1:-1]]+[rear[i]]
            face(row,[(u+2.21*b,v+2.21*(h+7)) for b,h in section])
            edges.append(row)
        arc = (0,13,14.4,28.4,29.8,42.8)
        distances = {p:d for edge in edges for p,d in zip(edge,arc)}
        distances.update((p,0) for p in front)
        distances.update((p,42.8) for p in rear)
        for i in range(5):
            a,b = [row[max(i,1)] for row in edges]
            if i in (0,4):
                high = front if i==0 else rear
                vs = [a,b]+high[::-1]
            else:
                vs = [a,b,edges[1][i+1],edges[0][i+1]]
            face(vs,[(top(p)[0],756+1.29*distances[p]) for p in vs])
        for j in range(7):
            slot = j*2+k
            hole,blind = [[add(34*(j-3)+a,b,h) for a,b in square(1.55)] for h in (0,-9.9)]
            outline = [front[j],front[j+1],rear[j+1],rear[j]]
            annulus(outline,hole,local.get,top)
            u = 14+71*slot
            wrap(hole,blind,u,36,895,916)
            face(blind,[(u+53+3*a,906+3*b) for a,b in square(1.55)])

    for k,sign in enumerate((-1,1)):
        rail(k,43*sign)
        for j,s in enumerate((-1,1)):
            leg = [(72*s+y,7+z) for y,z in corners(10.5,7,1.45,1,False)]
            cx = sign*125.75
            index = 2*k+j
            all_ends = end_caps(0)[4:]+end_caps(1)
            prism((cx-6,cx+6),leg,all_ends[2*index:2*index+2],
                  (14+155*index,137),(856,878),1.48)
    return new_mesh_object("Sloped xylophone",bm,mat,auto_smooth_deg=36,weighted_normal=False)

def finish():
    v,u = np.mgrid[:1024,:1024].astype(np.float32)+.5
    grain = np.random.default_rng(641).standard_normal(u.shape,dtype=np.float32)
    band = v+1.71*np.sin(.013*u+.25*np.cos(.04*v))+.65*np.sin(.04*u+.035*v)
    line = .48*np.cos(1.6*band)+.28*np.cos(2.94*band)+.51*np.cos(.63*band)
    h = .048*grain+.024*line
    rgb = np.array([.755,.496,.254])*(1+.036*grain+.063*line)[...,None]
    metal = np.zeros_like(u)
    rough = .394+.011*line+.026*grain
    palette = [(.567,.022,.019),(.875,.157,.014),(.969,.603,.009),
               (.27,.499,.023),(.02,.281,.13),(.014,.207,.556),(.236,.078,.434)]
    for k,colour in enumerate(palette):
        key = ((v<340)&(np.abs(u-(81+143*k))<=71.5)) | ((v>=340)&(abs(v-(359+31*k))<15.5))
        key |= (v>818)&(v<881)&(abs(u-661-53*k)<26)
        rgb[key] = np.array(colour)*(1+.032*grain[key]+.013*line[key])[:,None]
        h[key] = .023*grain[key]
        rough[key] = .281+.009*grain[key]
    mask = v>925
    rgb[mask] = np.array([.964,.541,.108])*(1+.008*grain[mask])[:,None]
    rough[mask] = .205
    metal[mask] = .831
    h[mask] = .016*grain[mask]
    # Slotted brass caps on the exposed rail ends.
    for j in range(4):
        du = (u-(672+60*j))/2.21
        dv = (v-710)/2.21
        r = np.hypot(du,dv)
        a = np.clip(2*(4.85-r),0,1)
        slot = np.clip(2*(.95-abs(.6*du-.8*dv)),0,1)*np.clip(3.54-r,0,1)
        h += a*(.96+.41*np.maximum(1-r/6,0))-1.38*slot
        rgb += (np.array([.61,.326,.09])-rgb)*a[...,None]
        rgb *= 1-.73*slot[...,None]
        metal += a*.77
    return mat_relief("Rainbow and maple",rgb,h,rough,metal)


def build():
    return {"objects":[frame(finish())]}


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    paint = mesh.attributes["Paint"]
    for layer in mesh.uv_layers:
        for uv,p in zip(layer.data,paint.data,strict=True):
            u,v,_ = p.vector
            uv.uv = (u/1024,v/1024)
    mesh.attributes.remove(paint)
    for f in mesh.polygons:
        n = f.normal
        if max(abs(n.x),abs(n.y),abs(n.z),abs(C*n.z-S*n.y),abs(C*n.y+S*n.z))>.999999:
            f.use_smooth = False
    mesh.update()


def layout_lod1_uv0(lod1_objs):
    ob = lod1_objs[0]
    reduced = frame(ob.data.materials[0],True)
    for layer in ob.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    ob.modifiers.clear()
    ob.data = reduced.data
    bpy.data.objects.remove(reduced,do_unlink=True)
    layout_uv0(lod1_objs)


def build_colliders(col):
    obs = []
    def shell(pts):
        bm = bmesh.new()
        for p in pts:
            bm.verts.new(tuple(c*.001 for c in p))
        bmesh.ops.convex_hull(bm,input=bm.verts[:])
        obs.append(new_mesh_object(f"UCX_rainbow-xylophone_{len(obs)+1:02d}",bm,col=col,weighted_normal=False))
    for sign in (-1,1):
        for side in (-72,72):
            shell([(125.75*sign+x,side+y,z) for x in (-6,6) for y in (-9,9) for z in (0,14)])
        shell([(sign*x,y,z) for x in (119,132.5) for y in (-95,95) for z in (14,66+y*S/C)])
        shell([tilt(x,sign*43+y,h) for x in (-132.25,132.25) for y in (-8,8) for h in (-14,0)])
    for k in range(7):
        half = 87-4*k
        pts = [tilt(34*(k-3)+x,y,h) for x in (-15.5,15.5) for y in (-half,half) for h in (0,10)]
        pts.extend(tilt(34*(k-3),y,14.03) for y in (-43,43))
        shell(pts)
    return obs
