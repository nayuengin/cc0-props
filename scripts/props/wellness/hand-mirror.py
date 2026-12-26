"""Gilt hand mirror with a chamfered lacquer grip and a plum branch in relief."""
from math import cos, dist, hypot, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief


PROP_META = {
    "id": "hand-mirror", "name_ja": "白梅の手鏡", "name_en": "White Plum Blossom Hand Mirror",
    "category": "wellness", "budget_tier": "small", "tex_res": 1024, "ao_samples": 512,
    "tags": ["手鏡", "化粧鏡", "鏡台", "身だしなみ", "洗面台", "和風", "白梅", "梅の花", "漆器",
             "hand mirror", "vanity", "makeup", "Japanese", "lacquer", "plum blossom", "gold"],
    "description_ja": "金の縁取りを施した直径13.2cmの手鏡です。濃紺の背に白梅の一枝を描きました。鏡面は銀色の金属素材で、リアルタイム反射機能はありません。",
    "description_en": "A 13.2 cm round hand mirror with a gilded rim and white plum blossoms on deep navy lacquer. The silver face uses a metallic finish. Real-time mirror reflections are not included.",
    "collider_mode": "convex", "studio_backdrop": (.235, .274, .298),
    "reflection_card": True,
    "closeup_targets": [
        ("Gilt rim", (.045, -.006, .221), (.041, -.058, .022)),
        ("Plum blossoms", (0, .006, .178), (.007, .126, .004)),
        ("Grip and bezel", (0, -.006, .112), (-.036, -.074, -.006)),
        ("Grip end", (0, 0, .005), (.034, .046, -.034)),
    ],
    "cross_sections": [("Neck", "X", .002), ("Bezel", "Z", .178)],
}

# Right contour of the lacquer panel in mm, starting just below the bezel.
GRIP = [(18.7,113), (15.3,109.75), (12.6,105.5), (10.6,100.3),
        (9.4,94), (8.95,86), (9.1,76), (9.86,63), (11.2,49), (12.7,34),
        (13.35,22), (13.3,15), (12.75,10.5), (11.53,6.8), (9.4,3.8),
        (6.8,1.95), (4.5,1.35)]
BEZEL = [(61.3,5.55,0), (61.95,5.55,5), (62.75,6.84,14), (64.65,7,24)]


def mirror(low):
    points, charts = [], {}
    n = 32 if low else 80
    cut = n//16

    def add(x, y, z):
        points.append((x,y,z))
        return len(points)-1

    def face(ids, uv, sign=1):
        charts[tuple(ids[::sign])] = dict(zip(ids, uv, strict=True))

    def circle(i, radius, y):
        a = tau*i/n
        return add(radius*sin(a), y, 176-radius*cos(a))

    def belt(inner, outer, start, end, v, w, sign=1):
        arc = [0]
        for a,b in zip(inner, inner[1:]):
            arc.append(arc[-1]+dist(points[a],points[b]))
        us = [start+(end-start)*s/arc[-1] for s in arc]
        for i,(u,t) in enumerate(zip(us, us[1:])):
            ids = inner[i],outer[i],outer[i+1],inner[i+1]
            face(ids, ((u,v),(u,w),(t,w),(t,v)), sign)

    # Offset the sides perpendicular to the grip curve, ending in a flat heel.
    outside = []
    for (x,z),(a,b),(c,d) in zip(GRIP, [(64.65*sin(tau/16),176-64.65*cos(tau/16))]+GRIP,
                                  GRIP[1:]+[(0,1.95)]):
        scale = 1.35/hypot(b-d,c-a)
        outside.append((x+(b-d)*scale,z+(c-a)*scale))

    walls = []
    for sign in (1,-1):
        cx = 258 if sign == 1 else 766
        v0 = 488 if sign == 1 else 417
        for r,depth,step in BEZEL:
            ring = [circle(i, r, -depth*sign) for i in range(n)]
            if not step:
                pole = add(0, -depth*sign, 176)
                for i in range(n):
                    ids = pole,ring[i-1],ring[i]
                    face(ids, [(cx+sign*3.9*points[j][0],760+3.9*(points[j][2]-176))
                               for j in ids], sign)
            else:
                belt(prev+[prev[0]], ring+[ring[0]], 16, 1008, v0-sign*last, v0-sign*step, sign)
            prev,last = ring,step

        # Leave the lower 45 degrees open into the grip. Both faces share
        # the ring's vertices, including the shallow arc beneath the glass.
        left,right = [[add(k*x,-7*sign,z) for x,z in GRIP] for k in (-1,1)]
        crown = [ring[i] for i in range(cut,-cut-1,-1)]

        def panel(ids):
            x = 16 if sign == 1 else 540
            face(ids, [(x+4*points[j][2],143-4*sign*points[j][0]) for j in ids], sign)

        centre = add(0,-7*sign,104)
        top = crown+left[:4]+right[:4][::-1]
        for i in range(len(top)):
            panel((centre,top[i-1],top[i]))
        for i in range(4,len(left)):
            panel((left[i-1],left[i],right[i],right[i-1]))

        edge = [circle(i,66,-5.65*sign) for i in range(cut,n-cut+1)]
        rim = [edge[-1]] + [add(k*x,-5.65*sign,z) for k in (-1,1)
                            for x,z in outside[::-k]] + [edge[0]]
        v = 383 if sign == 1 else 288
        belt(ring[cut:n-cut+1], edge, 16, 576, v, v-10*sign, sign)
        belt([ring[-cut]]+left+right[::-1]+[ring[cut]], rim, 604, 1008, v, v-10*sign, sign)
        walls.append((edge,rim))

    belt(walls[0][0], walls[1][0], 16, 576, 353, 318)
    belt(walls[0][1], walls[1][1], 604, 1008, 353, 318)
    return points,charts


def blossoms(colour, height, rough, metal):
    # Coordinates in mm seen from the back, with the pole at the centre of the disc.
    z,x = np.mgrid[:512,:512].astype(np.float32)+.5
    x,z = (x-254)/3.9,(z-248)/3.9

    def paint(coverage, rgb, relief, roughness, foil):
        idx = coverage>0
        a = coverage[idx]
        colour[idx] += a[:,None]*(rgb-colour[idx])
        for field,value in ((height,relief),(rough,roughness),(metal,foil)):
            field[idx] += a*((value if np.isscalar(value) else value[idx])-field[idx])

    def ink(distance, rgb, relief=.23, roughness=.275, foil=.84):
        paint(np.clip(.5-3.9*distance,0,1), rgb, relief, roughness, foil)

    gold = (.96,.637,.203)
    umber = (.456,.211,.055)
    cream = (.972,.936,.82)
    bark,heart,vein = (np.full_like(x,128) for _ in range(3))
    for branch in [
            [(-47,-46,3.1),(-35,-36,2.68),(-24,-33,2),(-14,-23,1.4),(-7,-9,1.5),
             (5,3,1.22),(17,9,.95),(28,17,.72),(35,22,.55),(43,32,.12)],
            [(-33,-35,1.6),(-29,-27,1.42),(-29,-13,1.05),(-35,2,.73),(-37,16,.45),(-40,24,.14)],
            [(-29,-26,.89),(-24,-15,.61),(-22,-5,.18)],
            [(-21,-30,.8),(-15,-17,.52),(-16,-8,.19)],
            [(-10,-15,1.2),(0,-14,.9),(13,-15,.67),(24,-14,.47),(33,-17,.16)],
            [(1,-1,1.06),(6,17,.91),(11,27,.78),(12,35,.54),(20,50,.13)],
            [(10,25,.55),(9,33,.37),(6,39,.19)],
            [(-37,13,.43),(-32,9,.55),(-30,7,.18)],
            [(13,36,.45),(16,37,.15)],
            [(-28,-35,.82),(-20,-35,.61),(-14,-37,.19)]]:
        for (a,b,r),(c,d,s) in zip(branch,branch[1:]):
            t = np.clip(((x-a)*(c-a)+(z-b)*(d-b))/((c-a)**2+(d-b)**2),0,1)
            radius = r+t*(s-r)
            h,k = x-a-t*(c-a),z-b-t*(d-b)
            bark = np.minimum(bark,np.hypot(h,k)-radius)
            heart = np.minimum(heart,np.hypot(h+.12*radius,k-.18*radius)-.67*radius)
            vein = np.minimum(vein,np.hypot(h+.42*radius,k-.3*radius)-.12*radius)
    ink(bark, umber)
    ink(heart, (.834,.464,.118), .32)
    ink(vein, gold, .35)

    for a,b,r in [(-35,5,2.4),(-31,8,3.2),(-39,19,1.4),(6.5,37,3.3),
                  (16,37,2.8),(20,49,1.5),(28,-15,1.7),(-17,-36.3,1.6)]:
        ink(np.hypot(x-a,z-b)-r, gold)
        ink(np.hypot(x-a+.1*r,z-b-.23*r)-.79*r, cream, .44, .234, .06)
        ink(np.hypot(x-a-.48*r,z-b+.58*r)-.33*r, (.73,.383,.082), .51)

    for a,b,r,phase in [(-10,-10,14,.08),(-32,-10,7.6,.44),(4.7,19,8.3,.63),
                        (27.5,17.5,10.3,.95),(14,-14,7.5,.06)]:
        h,k = (x-a)/r,(z-b)/r
        radial = np.hypot(h,k)
        for p in range(5):
            ang = phase+tau*p/5+.052*sin(p*4+phase)
            u = (cos(ang)*h+sin(ang)*k)/(1+.04*cos(3*p+phase))
            v = cos(ang)*k-sin(ang)*h
            edge = np.hypot((u-.52)/.50, v/(.247+.205*np.maximum(u,0)))
            # A warm outline and a cooler pearl centre on each raised petal.
            ink((edge-1)*r*.43, (.765,.585,.293), .36, .252, .57)
            lift = np.clip(1-edge**2,0,1)
            ink((edge-.94)*r*.43, cream, .37+.26*lift, .227, .071)
            paint(lift*np.clip(u*1.85,0,1), (.956,.98,.997), .37+.26*lift, .184, .12)
            paint(.42*lift*np.exp(-v*v*125), (.931,.697,.39), .38+.245*lift, .245, .13)
        ink((radial-.248)*r, (.725,.415,.094), .49)
        for j in range(13):
            theta = phase+tau*j/13
            length = r*(.356+.041*sin(2*j))
            dx,dz = cos(theta),sin(theta)
            t = np.clip((x-a)*dx+(z-b)*dz,0,length)
            ink(np.hypot(x-a-t*dx,z-b-t*dz)-.119, gold, .55)
            ink(np.hypot(x-a-length*dx,z-b-length*dz)-.041*r, umber, .56)
        ink((radial-.131)*r, gold, .6)
        ink((radial-.07)*r, cream, .67, .29, .17)


def finish():
    v,u = np.mgrid[:1024,:1024].astype(np.float32)+.5
    fine = np.random.default_rng(462).standard_normal(v.shape).astype(np.float32)
    # The outer bevel is gold throughout. The narrow spine of the handle
    # shares its navy finish with the grip and the back of the mirror.
    navy = (v < 267) | ((u>590) & (v>308) & (v<363)) | ((u>=512) & (v>505))
    silver = (u<512) & (v>505)
    satin = .01*np.sin(2.235*v)+.013*fine
    colour = np.array((.935,.592,.18),np.float32)*(1+satin[...,None])
    height = .008*fine
    rough = .205+satin
    metal = np.full_like(fine,.97)
    colour[navy] = (.012,.021,.055)*(1+.014*fine[navy,None])
    metal[navy] = .016
    rough[navy] = .211+.006*fine[navy]
    colour[silver] = (.832,.846,.869)
    height[silver] = 0
    rough[silver] = .109
    metal[silver] = .993
    seal = (v >= 483) & (v < 505)
    colour[seal] = (.037,.042,.064)
    rough[seal],metal[seal] = .311,.188
    blossoms(colour[512:,512:],height[512:,512:],rough[512:,512:],metal[512:,512:])
    return mat_relief("Silver and plum blossom lacquer", colour, height, rough, metal)


def frame(mat, low=False):
    points, charts = mirror(low)
    bm = bmesh.new()
    vs = [bm.verts.new(tuple(t*.001 for t in p)) for p in points]
    for ids in charts:
        bm.faces.new([vs[i] for i in ids])
    return new_mesh_object("Plum blossom mirror", bm, mat, auto_smooth_deg=38, weighted_normal=False)


def build():
    return {"objects": [frame(finish())]}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, charts = mirror(low)
    lookup = {frozenset(face): chart for face,chart in charts.items()}
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(lookup)
    bpy.context.scene.render.bake.margin_type = "EXTEND"
    normals = [(0,0,0)]*len(mesh.loops)
    for face in mesh.polygons:
        chart = lookup[frozenset(face.vertices)]
        # Keep both discs and both grip panels flat. The spun bevels need
        # radial normals to carry narrow highlights all the way around the rim.
        flat = abs(face.normal.y) > .999999 or max(points[i][2] for i in face.vertices) <= 1.35
        round_edge = all(v>=417 or (u<=576 and 288<=v<=383) for u,v in chart.values())
        for loop,i in zip(face.loop_indices, face.vertices):
            u,v = chart[i]
            for layer in mesh.uv_layers:
                layer.data[loop].uv = u/1024, v/1024
            if flat:
                normals[loop] = tuple(face.normal)
            elif round_edge:
                x,_,z = points[i]
                z -= 176
                nx,ny,nz = face.normal
                scale = hypot(nx,nz)/hypot(x,z)
                if x*nx+z*nz < 0:
                    scale = -scale
                normals[loop] = x*scale,ny,z*scale
    mesh.normals_split_custom_set(normals)
    mesh.update()


def layout_lod1_uv0(lod1_objs):
    obj = lod1_objs[0]
    reduced = frame(obj.data.materials[0], True)
    for layer in obj.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    obj.modifiers.clear()
    obj.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, True)


def build_colliders(col):
    objects = []

    def hull(points):
        bm = bmesh.new()
        for p in points:
            bm.verts.new(tuple(t*.001 for t in p))
        bmesh.ops.convex_hull(bm, input=bm.verts[:])
        name = f"UCX_hand-mirror_{len(objects)+1:02d}"
        objects.append(new_mesh_object(name, bm, col=col, weighted_normal=False))

    # The flat chord at the neck is also the top of the handle proxy.
    arc = [(66*sin(tau*i/32),176-66*cos(tau*i/32)) for i in range(2,31)]
    hull([(x,y,z) for x,z in arc for y in (-7,7)])
    for band in [[(4.5,0),(10.4,3),(14,10),(14.7,22),(10.3,86)],
                 [(10.3,86),(14.7,107)], [(14.7,107),arc[0]]]:
        hull([(s*r,y*(6.5 if z else 5.65),z) for r,z in band for s in (-1,1) for y in (-1,1)])
    return objects
