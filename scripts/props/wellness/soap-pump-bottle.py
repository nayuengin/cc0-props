"""Fluted slipware with a pressed chrome pump and a swept, recessed outlet."""
from math import cos, radians, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief


PROP_META = {
    "id": "soap-pump-bottle", "name_ja": "しのぎのソープディスペンサー",
    "name_en": "Fluted Ceramic Soap Dispenser", "category": "wellness",
    "budget_tier": "small", "tex_res": 1024, "ao_samples": 512,
    "tags": ["ソープディスペンサー", "ハンドソープ", "せっけん", "洗面台", "手洗い", "浴室",
             "ポンプ", "陶器", "しのぎ", "liquid soap", "pump", "ceramic", "bathroom", "sink", "vanity"],
    "description_ja": "丸みのある白い陶器に縦の溝を刻み、裾に青緑の線を引いたハンドソープ用のボトルです。高さは15.6cmで、銀色のポンプの先が左に伸びています。",
    "description_en": "A 15.6 cm ceramic hand soap bottle with sixteen vertical flutes, a teal stripe around the foot and a curved chrome spout pointing left. Static model.",
    "collider_mode": "compound", "studio_backdrop": (.21, .265, .30),
    "closeup_targets": [
        ("Nozzle bore", (-.047, 0, .143), (-.03, -.016, -.034)),
        ("Pump socket", (-.005, -.002, .149), (-.022, -.05, .012)),
        ("Glazed shoulder", (.019, -.015, .104), (.036, -.051, .017)),
        ("Foot ring", (0, -.029, .003), (-.03, -.045, -.041)),
    ],
    "cross_sections": [("Bent outlet", "Y", .0001), ("Fluting", "Z", .044)],
}

# Radius, height, depth of cut in mm, and the row of the rolled texture.
CLAY = [(23.5, 2, 0, 236), (25.5, 0, 0, 249), (29, 0, 0, 266), (30.6, 1, 0, 275),
        (34, 8, 0, 310), (39.6, 20, .92, 371), (43, 37, 1.34, 452),
        (42.5, 51, 1.32, 517), (39.1, 65, 1.24, 584), (32.9, 78, 1.06, 651),
        (23, 96, .68, 747), (20.2, 104, .31, 786), (18.5, 106, 0, 798)]
PUMP = [(16.9, 106, 839), (18, 107, 844), (18, 121, 884), (16.9, 122.1, 889),
        (9.1, 122.1, 912), (9.1, 129, 932), (11.6, 129, 940),
        (11.6, 145.9, 975), (11.6, 149.2, 983), (11.6, 152.5, 991),
        (11.6, 155.2, 1000), (10.7, 156, 1008)]
# Distance from centre, height, inclination, radius, distance along the spout chart.
SPOUT = [(13, 149.2, 0, 3.07, 263), (14.5, 149.2, 0, 2.75, 280),
         (38, 149.2, 0, 2.75, 493), (44, 148.8, 9, 2.75, 549),
         (48.7, 147.5, 23, 2.75, 595), (54, 143.8, 42, 2.75, 655),
         (54.3, 143.53, 42, 2.47, 663), (54.3, 143.53, 42, 1.69, 672),
         (53.9, 143.89, 42, 1.44, 680), (49.96, 147.44, 42, 1.44, 732)]


def dispenser(low):
    points, charts = [], {}
    n = 16 if low else 24

    def add(x, y, z):
        points.append((x, y, z))
        return len(points)-1

    def face(vs, uv):
        charts[tuple(vs)] = dict(zip(vs, uv, strict=True))

    def strip(a, b, start, end, v, w, omit=()):
        for i in range(len(a)):
            if i in omit:
                continue
            j = (i+1) % len(a)
            u, t = [start+(end-start)*k/len(a) for k in (i, i+1)]
            face((a[i], a[j], b[j], b[i]), ((u,v), (t,v), (t,w), (u,w)))

    def cap(row, z, x, y, scale, normal):
        pole = add(0, 0, z)
        for i in range(len(row)):
            vs = (row[i-1], row[i], pole)[::normal]
            face(vs, [(x+scale*points[k][0], y+normal*scale*points[k][1]) for k in vs])

    body = []
    for r, z, depth, v in CLAY:
        row = []
        for i in range(2*n):
            t = tau*i/(2*n)
            radius = r - depth*(.5 - .5*cos(16*t))
            row.append(add(radius*cos(t), radius*sin(t), z))
        if body:
            strip(body, row, 16, 1008, prev, v)
        else:
            cap(row, z, 110, 110, 4, -1)
        body, prev = row, v

    # The smaller turned collar shares the entire ceramic land. A rectangular
    # opening in the pump barrel leads directly into the circular nozzle.
    head = []
    m = n//2
    for k, (r, z, v) in enumerate(PUMP):
        row = [add(r*cos(tau*i/n), r*sin(tau*i/n), z) if (k,i) != (8,m) else None
               for i in range(n)]
        if head:
            strip(head[-1], row, 16, 722, PUMP[k-1][2], v, (m-1,m) if k in (8,9) else ())
        else:
            for i in range(n):
                a, b, c = [body[(2*i+j) % (2*n)] for j in range(3)]
                d, e = row[(i+1) % n], row[i]
                u, w = 16+706*i/n, 16+706*(i+1)/n
                face((a,b,e), ((u,830), ((u+w)/2,830), (u,v)))
                face((b,c,d), (((u+w)/2,830), (w,830), (w,v)))
                face((b,d,e), (((u+w)/2,830), (w,v), (u,v)))
        head.append(row)
    cap(head[-1], 156, 873, 919, 8, 1)

    row = [head[k][m+i] for k,i in [(9,0),(9,-1),(8,-1),(7,-1),(7,0),(7,1),(8,1),(9,1)]]
    u = 240
    for d, z, angle, r, w in SPOUT:
        a = radians(angle)
        ring = []
        for i in range(8):
            t = tau*i/8
            ring.append(add(-d-r*cos(t)*sin(a), r*sin(t), z+r*cos(t)*cos(a)))
        # The two axes of the nozzle chart run along and around the tube.
        for i in range(8):
            j = (i+1) % 8
            v = 204-i*23
            face((row[i], row[j], ring[j], ring[i]), ((u,v), (u,v-23), (w,v-23), (w,v)))
        row, u = ring, w
    plug = add(-d, 0, z)

    def bore(i):
        return 873+66*cos(tau*i/8), 110+66*sin(tau*i/8)

    for i in range(8):
        face((row[i-1], row[i], plug), (bore(i-1), bore(i), (873,110)))
    # Match the bottom-centre origin used for the complete object, including its spout.
    offset = -.5*(min(x for x,y,z in points)+43)
    return [(x+offset, y, z) for x,y,z in points], charts


def finish():
    y, x = np.mgrid[:1024, :1024].astype(np.float32)+.5
    fine = np.random.default_rng(315).standard_normal(x.shape).astype(np.float32)
    metal = (y >= 814) | ((x >= 222) & (y < 220))
    flute = np.cos(tau*16*(x-16)/992)
    depth = np.interp(y, [row[3] for row in CLAY], [row[2] for row in CLAY]).astype(np.float32)
    tint = .992+.003*fine + depth*.011*flute
    colour = np.array([.917,.848,.706], np.float32)*tint[...,None]
    # A hand-dipped celadon line and the narrow undipped foot.
    teal = (y >= 282) & (y < 305)
    colour[teal] = (.025,.249,.228)*(1+.024*fine[teal,None])
    bisque = (y>248) & (y<267)
    colour[bisque] *= .87
    rough = np.where(bisque, .51+.024*fine, .207+.009*fine)
    height = .008*fine + .37*depth*flute
    brush = .018*np.sin(2.21*y)+.014*fine
    colour[metal] = (.626,.631,.654)*(1+brush[metal,None])
    rough[metal] = .215+brush[metal]
    height[metal] = .18*brush[metal]
    colour[(x>753) & (y<220)] *= .14
    return mat_relief("Ivory glaze and chrome", colour, height, rough, .978*metal)


def bottle(mat, low=False):
    points, charts = dispenser(low)
    bm = bmesh.new()
    vs = [bm.verts.new(tuple(t*.001 for t in p)) for p in points]
    for face in charts:
        bm.faces.new([vs[i] for i in face])
    return new_mesh_object("Fluted dispenser", bm, mat, auto_smooth_deg=49, weighted_normal=False)


def build():
    return {"objects": [bottle(finish())]}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, charts = dispenser(low)
    lookup = {frozenset(face): chart for face,chart in charts.items()}
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(lookup)
    bpy.context.scene.render.bake.margin_type = "EXTEND"
    normals = [(0,0,0)]*len(mesh.loops)
    for face in mesh.polygons:
        chart = lookup[frozenset(face.vertices)]
        flat = (abs(face.normal.z) > .999999 or all(663 <= x <= 672 for x,y in chart.values())
                or all(x > 753 and y < 220 for x,y in chart.values()))
        barrel = all(y >= 844 for x,y in chart.values()) and abs(face.normal.z) < 1e-6
        for loop,i in zip(face.loop_indices, face.vertices):
            x,y = chart[i]
            for layer in mesh.uv_layers:
                layer.data[loop].uv = x/1024, y/1024
            if flat:
                normals[loop] = tuple(face.normal)
            elif barrel:
                # Keep straight reflections on the barrel around the spout socket.
                angle = tau*(x-16)/706
                normals[loop] = (cos(angle), sin(angle), 0)
    mesh.normals_split_custom_set(normals)
    mesh.update()


def layout_lod1_uv0(lod1_objs):
    obj = lod1_objs[0]
    reduced = bottle(obj.data.materials[0], True)
    for layer in obj.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    obj.modifiers.clear()
    obj.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, True)


def build_colliders(col):
    bodies = []
    points, _ = dispenser(False)
    cx = max(x for x,y,z in points)-43

    def hull(cloud):
        bm = bmesh.new()
        verts = [bm.verts.new(((cx+x)*.001, y*.001, z*.001)) for x,y,z in cloud]
        bmesh.ops.convex_hull(bm, input=verts)
        loose = [v for v in bm.verts if not v.link_faces]
        if loose:
            bmesh.ops.delete(bm,geom=loose,context="VERTS")
        bodies.append(new_mesh_object(f"UCX_soap-pump-bottle_{len(bodies)+1:02d}",bm,
                                      col=col,weighted_normal=False))

    for levels in [[(29,0),(39.6,20),(43,42),(39,65),(18.5,106)],
                   [(18,106),(18,122),(11.6,130),(11.6,156)]]:
        hull([(r*cos(tau*j/8),r*sin(tau*j/8),z) for r,z in levels for j in range(8)])
    # Keep the opening under the outlet clear for a hand.
    hull([(-d-r*cos(t)*sin(radians(a)),r*sin(t),z+r*cos(t)*cos(radians(a)))
          for d,z,a,r in [(10,149.2,0,3.1),(43,149,8,2.75),(54.3,143.53,42,2.65)]
          for t in (0,tau/4,tau/2,3*tau/4)])
    return bodies
