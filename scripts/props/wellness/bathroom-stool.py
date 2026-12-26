"""Hinoki bath stool. The seat, two splayed cheeks and through rail share their joinery."""
from math import asin, cos, dist, pi, sin

import bmesh
import bpy
from mathutils import Vector

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_wood


PROP_META = {
    "id": "bathroom-stool", "category": "wellness", "budget_tier": "furniture", "tex_res": 2048,
    "name_ja": "ひのきの風呂椅子", "name_en": "Hinoki Bath Stool",
    "tags": ["風呂椅子", "風呂いす", "腰掛け", "ひのき", "檜", "木製", "洗い場", "浴室", "銭湯",
             "温泉", "旅館", "bath", "stool", "seat", "bathhouse", "wood", "onsen", "Japanese", "spa"],
    "description_ja": "銭湯や旅館の洗い場に置く、高さ18.4cmのひのきの風呂椅子です。厚い座板の角を丸く仕上げ、裾の広がった二枚の板脚に貫を通しました。",
    "description_en": "An 18.4 cm Japanese cypress stool for a bathhouse or shower. A thick, rounded seat rests on splayed wooden legs with arched feet and a through-tenoned stretcher.",
    "ao_samples": 512, "studio_backdrop": (.225, .273, .283),
    "closeup_targets": [
        ("Rounded seat", (.152, -.085, .166), (.085, -.078, .054)),
        ("Through tenon", (.145, 0, .078), (.085, -.046, .012)),
        ("Arch and sole", (-.154, -.037, .009), (-.078, -.037, -.019)),
        ("Rail shoulder", (.107, -.012, .086), (-.093, -.114, -.006)),
    ],
    "cross_sections": [("Through rail", "Y", .003), ("Arch", "X", .13)],
}

H = 142
SPLAY = 30/H
TAPER = 20/H


def center(z):
    return 141-SPLAY*z


def flank(z):
    return 94-TAPER*z


def arc(a, b, n):
    return [a+(b-a)*i/n for i in range(n+1)]


def corners(w, h, r, n):
    # Four counterclockwise fillets, starting at the bottom left.
    return [[(sx*(w-r)+r*cos(a), sy*(h-r)+r*sin(a))
             for a in arc(i*pi/2, (i+1)*pi/2, n)]
            for i, (sx,sy) in enumerate(((-1,-1),(1,-1),(1,1),(-1,1)), 2)]


def sole(inset, n):
    # The 5 mm radius at either mouth is tangent to the 34 mm arch and floor.
    foot = [(-74+inset, H), (-flank(45)+inset, 45)]
    foot += [(6-flank(6)-(6-inset)*cos(a), 6-(6-inset)*sin(a)) for a in arc(0, pi/2, n)]
    angle = asin(5/39)
    toe = [(-39*cos(angle)+(5-inset)*cos(a), 5+(5-inset)*sin(a))
           for a in arc(-pi/2, -angle, n)]
    arch = [(-(34+inset)*cos(a), (34+inset)*sin(a)) for a in arc(angle, pi-angle, 6*n)[1:-1]]
    return foot+toe+arch+[(-y,z) for y,z in reversed(foot+toe)], len(foot)


def stool(low):
    n = 3 if low else 5
    points, charts, material = [], {}, []

    def vertex(x, y, z):
        points.append((x,y,z))
        return len(points)-1

    def face(ids, uv, board, sign=1):
        charts[tuple(ids[::sign])] = dict(zip(ids, uv, strict=True))
        material.append(board)

    def lengths(path, start=16, end=1008):
        run = [0]
        for a,b in zip(path, path[1:]):
            run.append(run[-1]+dist(a,b))
        return [start+(end-start)*d/run[-1] for d in run]

    def belt(a, b, us, v, w, board, sign=1):
        for i,(x,y) in enumerate(zip(us, us[1:])):
            j = (i+1)%len(a)
            if sign < 0:
                x,y = us[0]+us[-1]-x, us[0]+us[-1]-y
            face((a[i],a[j],b[j],b[i]), ((x,v),(y,v),(y,w),(x,w)), board, sign)

    def panel(outer, inner, draw, extra=()):
        # Keep the entire edge of each socket. The extra bottom samples meet the arch.
        for i in range(4):
            a, b = outer[i], inner[i]
            j = (i+1)%4
            u = v = 0
            while u+1 < len(a) or v+1 < len(b):
                if (u+1)*len(b) < (v+1)*len(a):
                    draw((a[u], a[u+1], b[v]))
                    u += 1
                else:
                    draw((a[u], b[v+1], b[v]))
                    v += 1
            if i == 0 and extra:
                chain = [a[-1], *extra, outer[j][0]]
                mid = len(chain)//2
                for k,p in enumerate(chain[:-1]):
                    draw((p, chain[k+1], b[-1] if k < mid else inner[j][0]))
                draw((chain[mid], inner[j][0], b[-1]))
            else:
                draw((a[-1], outer[j][0], inner[j][0], b[-1]))

    # Roll the seat edge around the corners. The underside has two open slots
    # that share their perimeters with the tops of the two cheeks.
    profile = [(9*(1-sin(a)), 9*(1-cos(a)), 9*a) for a in arc(0, pi/2, n)]
    profile += [(d, 42-z, 24+9*pi-s) for d,z,s in reversed(profile)]
    for k,(d,z,s) in enumerate(profile):
        groups = [[vertex(x,y,H+z) for x,y in c] for c in corners(165-d, 97-d, 20-d, 2*n)]
        front, back = vertex(0,d-97,H+z), vertex(0,97-d,H+z)
        bl,br,tr,tl = groups
        row = [front]+br+tr+[back]+tl+bl
        if k == 0:
            underside = [[bl,[front],[back],tl], [[front],br,tr,[back]]]
            us = lengths([points[i] for i in row+[row[0]]])
        else:
            belt(prior, row, us, v, 306+1.37*s, 0)
        prior,v = row,306+1.37*s
    pole = vertex(0,0,184)
    for i in range(len(row)):
        vs = (row[i-1], row[i], pole)
        face(vs, [(240+1.37*points[j][0],155+1.37*points[j][1]) for j in vs], 0)

    def under(ids):
        face(ids, [(784+1.37*points[i][0],155-1.37*points[i][1]) for i in ids], 0, -1)

    sockets = []
    for side,sign in enumerate((-1,1)):
        roll = [(16-3.4*(1-cos(a)), 3.4*(1-sin(a)), 3.4*a) for a in arc(0,pi/2,n)]
        roll = [(-d,r,s) for d,r,s in roll]+[(d,r,25.2+3.4*pi-s) for d,r,s in reversed(roll)]
        paths = []
        us = lengths(sole(0,n)[0])
        for d,inset,s in roll:
            outline, first = sole(inset,n)
            row = [vertex(sign*(center(z)+d),y,z) for y,z in outline]
            v = 649+92*side+1.88*s
            if paths:
                belt(paths[-1],row,us,prev,v,1+side,sign)
            paths.append(row)
            prev = v
        fronts = [path[0] for path in paths[::sign]]
        backs = [path[-1] for path in paths[::sign]]
        panel(underside[side], [fronts[:n+1], fronts[n+1:], backs[n+1:][::-1], backs[:n+1][::-1]], under)

        for outside,path in enumerate((paths[0],paths[-1])):
            direction = sign*(1 if outside else -1)
            offset = 16 if outside else -16
            def stud(y, z, lip=0):
                return vertex(sign*(center(z)+offset+lip),y,z)
            def draw(ids):
                x = 134+252*(side*2+outside)
                face(ids, [(x+direction*1.22*points[i][1],530+1.22*(points[i][2]-71)) for i in ids],
                     1+side, direction)

            # Split the lower part of each cheek above the arch. The same
            # samples span the arc and the upper line, including the toe returns.
            arc_ids = path[first:-first]
            mid = [stud(points[i][1],45) for i in arc_ids]
            for i in range(len(mid)-1):
                draw((arc_ids[i], arc_ids[i+1], mid[i+1], mid[i]))
            for i in range(1,first):
                draw((path[i],path[i+1],mid[0]))
                draw((path[-2-i],path[-1-i],mid[-1]))
            cut = (8.5,12.5,2.2) if outside else (12,16,3.4)
            hole = [[stud(y,78+z) for y,z in c] for c in corners(*cut, n)]
            panel([[path[1]],[path[-2]],[path[-1]],[path[0]]], hole, draw, mid)
            start = sum(hole, [])
            if not outside:
                sockets.append(start)
                continue

            # A slightly proud, eased tenon end. End grain continues the stretcher.
            us = lengths([points[i] for i in start+[start[0]]], 700, 1008)
            v = 845+side*29
            for inset, lip, width in ((0,1.25,8), (.92,2.17,9)):
                end = [stud(y,78+z,lip) for c in corners(8.5-inset,12.5-inset,2.2-inset,n) for y,z in c]
                belt(start,end,us,v,v+width,3,sign)
                start,v = end,v+width
            pole = stud(0,78,2.17)
            for i in range(len(end)):
                vs = (end[i-1],end[i],pole)
                face(vs, [(770+side*160+sign*3.95*points[q][1],953+3.95*(points[q][2]-78))
                          for q in vs], 3, sign)

    # The ends of this rail are cut at the leg angle, including the rounded edges.
    left,right = sockets
    us = lengths([points[i] for i in left+[left[0]]], 1007, 842)
    for i,(u,v) in enumerate(zip(us,us[1:])):
        j = (i+1)%len(left)
        vs = (left[i],left[j],right[j],right[i])
        face(vs, ((16,u),(16,v),(661,v),(661,u)), 3)
    return points, charts, material


def hinoki(name, axis, heart, lean=0):
    wood = mat_wood(name, "birch", grain_axis=axis, wear=.035,
                    color_override=((.823,.621,.361),(.551,.311,.121)))
    nodes = wood.node_tree.nodes
    wave = next(n for n in nodes if n.type == "TEX_WAVE")
    pores = next(n for n in nodes if n.type == "TEX_NOISE")
    bump = next(n for n in nodes if n.type == "BUMP")
    # Rotate the annual rings and the longitudinal fibres together, in scaled object space.
    for node in (wave, pores):
        placement = node.inputs["Vector"].links[0].from_node
        scale = Vector(placement.inputs["Scale"].default_value)
        unit = Vector((1,0,0) if axis == "X" else (0,0,1))
        rotation = (scale*(unit+Vector((lean,0,0)))).rotation_difference(unit)
        placement.inputs["Rotation"].default_value = rotation.to_euler("XYZ")
        placement.inputs["Location"].default_value = -(rotation @ (scale*Vector(heart)))
    wave.wave_profile = "SIN"
    wave.inputs["Scale"].default_value = 4.55
    wave.inputs["Distortion"].default_value = 6.1
    wave.inputs["Detail"].default_value = 2.6
    wave.inputs["Detail Scale"].default_value = .95
    ring = wave.outputs["Fac"].links[0].to_node
    ring.inputs["From Min"].default_value = .016
    ring.inputs["From Max"].default_value = .23
    ring.inputs["To Min"].default_value = .255
    pores.inputs["Scale"].default_value = 5.1
    pores.inputs["Detail"].default_value = 2.4
    bump.inputs["Strength"].default_value = .031
    bump.inputs["Distance"].default_value = .0005
    for node in nodes:
        if node.type == "MAP_RANGE" and abs(node.inputs["To Min"].default_value-.62) < 1e-5:
            node.inputs["To Min"].default_value = .485
            node.inputs["To Max"].default_value = .373
    return wood


def timber(mat, low=False):
    points, charts, material = stool(low)
    bm = bmesh.new()
    vs = [bm.verts.new(tuple(t*.001 for t in p)) for p in points]
    for face,board in zip(charts, material, strict=True):
        f = bm.faces.new([vs[i] for i in face])
        f.material_index = 0 if low else board
    return new_mesh_object("Hinoki stool", bm, mat, auto_smooth_deg=46, weighted_normal=False)


def build():
    obj = timber(hinoki("Seat", "X", (0,-.014,.118)))
    obj.data.materials.append(hinoki("Left leg", "Z", (-.097,.019,0), SPLAY))
    obj.data.materials.append(hinoki("Right leg", "Z", (.103,-.012,0), -SPLAY))
    obj.data.materials.append(hinoki("Stretcher", "X", (0,.019,.053)))
    return {"objects": [obj]}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, charts, _ = stool(low)
    lookup = {frozenset(face): chart for face,chart in charts.items()}
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(lookup)
    bpy.context.scene.render.bake.margin_type = "EXTEND"
    axes = [Vector(t).normalized() for t in ((1,0,0),(0,1,0),(0,0,1),
            (1,0,SPLAY), (1,0,-SPLAY), (0,1,TAPER), (0,1,-TAPER))]
    normals = [(0,0,0)]*len(mesh.loops)
    for face in mesh.polygons:
        chart = lookup[frozenset(face.vertices)]
        aligned = next((a for a in axes if abs(a.dot(face.normal)) > .999999), None)
        for loop,i in zip(face.loop_indices, face.vertices):
            x,y = chart[i]
            for layer in mesh.uv_layers:
                layer.data[loop].uv = x/1024, y/1024
            if aligned is not None:
                normals[loop] = tuple(aligned if aligned.dot(face.normal)>0 else -aligned)
    mesh.normals_split_custom_set(normals)
    mesh.update()


def layout_lod1_uv0(lod1_objs):
    obj = lod1_objs[0]
    reduced = timber(obj.data.materials[0], True)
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
        name = f"UCX_bathroom-stool_{len(objects)+1:02d}"
        objects.append(new_mesh_object(name, bm, col=col, weighted_normal=False))

    hull([(x,y,z) for c in corners(165,97,20,1) for x,y in c for z in (H,184)])
    for s in (-1,1):
        hull([(s*(center(z)+d),y*flank(z),z) for d in (-16,16) for y in (-1,1) for z in (37,H)])
        for side in (-1,1):
            hull([(s*(center(z)+d),side*y,z) for z in (0,37) for d in (-16,16) for y in (35,flank(z))])
    hull([(s*(center(z)-16),y,z) for z in (62,94) for y in (-12,12) for s in (-1,1)])
    return objects
