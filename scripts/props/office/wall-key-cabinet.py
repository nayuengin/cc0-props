"""Closed wall key cabinet with folded edges and three-knuckle hinges."""
from math import asin, atan2, cos, dist, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object

PROP_META = {
    "id": "wall-key-cabinet", "category": "office", "budget_tier": "furniture", "tex_res": 2048,
    "name_ja": "壁掛けキーボックス", "name_en": "Wall Key Cabinet",
    "tags": ["オフィス", "事務所", "玄関", "鍵", "鍵箱", "壁掛け", "収納", "キーボックス", "真鍮",
             "office", "key cabinet", "key box", "locker", "lock", "steel", "brass", "wall"],
    "description_ja": "幅40cm、高さ28cmの壁掛け用の鍵箱です。グレージュの鋼板に真鍮の錠と蝶番を合わせました。扉は閉じた状態で固定しています。",
    "description_en": "A wall-mounted steel key cabinet with a warm grey finish, a brass lock and two barrel hinges. The door is fixed shut. The case measures 40 by 28 cm.",
    "collider_mode": "boxes", "ao_samples": 512, "studio_backdrop": (.149, .164, .187),
    "closeup_targets": [
        ("Keyway", (.122, -.048, .072), (.033, -.112, .027)),
        ("Lower hinge", (-.168, -.044, .078), (.064, -.106, .026)),
        ("Door reveal", (.182, -.038, .265), (.065, -.094, .04)),
        ("Wall fixing", (-.183, .049, .265), (-.042, .076, .021)),
        ("Bottom", (-.173, .013, .005), (-.104, -.063, -.058)),
    ],
    "cross_sections": [("Barrel seat", "Z", .079), ("Keyway", "X", .1225)],
}
SIZE = PROP_META["tex_res"]
DRIVES = (pi/4, -.205, .205, 0)
HINGES = (78, 202)
LOCK_X, LOCK_Z = 122, 72


def cabinet(low=False):
    points, faces, uv = [], [], []
    steps = 3 if low else 6

    def add(p):
        points.append(p)
        return len(points)-1

    def patch(f, coords):
        faces.append(f)
        uv.append([(u/SIZE, v/SIZE) for u, v in coords])

    def rect(w, h, r, depth):
        # Rounded rectangles in the upright plane, seen from the front.
        row = []
        for k, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
            for j in range(steps+1):
                t = pi+.5*pi*(k+j/steps)
                x, y = sx*(w-r)+r*cos(t), 140+sy*(h-r)+r*sin(t)
                p = (x, -depth, y)
                row.append(add(p))
        return row

    def plane(x, y, scale, axis=2, cx=0, cy=0, reverse=False):
        def project(i):
            a, b, z = points[i]
            if axis != 2:
                a, b = axis*a, z
            return x+scale*(a-cx), y+scale*(cy-b if reverse else b-cy)

        def draw(f):
            if reverse:
                f = f[::-1]
            patch(f, [project(i) for i in f])
        return draw

    def plate(a, b, draw):
        for i in range(len(a)):
            draw((a[i-1], a[i], b[i], b[i-1]))

    def cap(row, p, draw):
        centre = add(p)
        for j in range(len(row)):
            draw((row[j-1], row[j], centre))

    def bridge(a, b, cx, cy, draw):
        def angle(i):
            x, _, z = points[i]
            return atan2(z-cy, x-cx) % tau

        events = []
        for side, ring in enumerate((a, b)):
            for j in range(len(ring)):
                t = angle(ring[j-1])
                span = (angle(ring[j])-t) % tau
                events.append(((t+span/2) % tau, side, j))
        events.sort()
        i, k = [next(j for _, s, j in reversed(events) if s == side) for side in range(2)]
        for _, side, j in events:
            if side:
                draw((a[i], b[j], b[k]))
                k = j
            else:
                draw((a[i], a[j], b[k]))
                i = j

    def band(a, b, x, width, v0, v1, guide=None, skip=(), path=None):
        walk = path if path is not None else list(range(len(a)))+[0]
        edges = list(zip(walk, walk[1:]))
        src = a if guide is None else guide
        length = [0.]
        for i, j in edges:
            length.append(length[-1]+dist(points[src[i]], points[src[j]]))
        for k, (i, j) in enumerate(edges):
            if i in skip:
                continue
            q, r = [x+width*d/length[-1] for d in length[k:k+2]]
            if path is not None and (i == 1 or j == len(a)-2):
                # The chord endpoints slide when the hinge radius changes.
                patch((a[i], a[j], b[j]), [(q, v0), (r, v0), (r, v1)])
                patch((b[j], b[i], a[i]), [(r, v1), (q, v1), (q, v0)])
            else:
                patch((a[i], a[j], b[j], b[i]), [(q, v0), (r, v0), (r, v1), (q, v1)])

    def rim(width, height, r, d):
        ring = rect(width, height, r, d)
        row = []
        for k, (sx, sz) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
            horizontal = add((sx*154, -d, 140+sz*height))
            vertical = add((sx*width, -d, 140+sz*102))
            start, end = (horizontal, vertical) if k % 2 else (vertical, horizontal)
            row.extend([start]+ring[k*(steps+1):(k+1)*(steps+1)]+[end])
        for z in reversed(HINGES):
            row.extend([add((-width, -d, z+28)), add((-width, -d, z-28))])
        return row

    def frame(outer, inner, rear):
        # Split the four corner lands from the frame to inset the screw heads.
        draw = plane(1534 if rear else 514, 362, 2.4, 1, 0, 140, rear)
        stride = steps+3
        for i in range(4*stride-1, len(outer)):
            j = (i+1) % len(outer)
            draw((outer[i], outer[j], inner[j], inner[i]))
        for k, (cx, cz) in enumerate(((-183, 14.7), (183, 14.7), (183, 265.3), (-183, 265.3))):
            a, b = k*stride, (k+1)*stride
            cell = outer[a:b]+inner[a:b][::-1]
            if k:
                draw((outer[a-1], outer[a], inner[a], inner[a-1]))
            # Countersunk from behind so the back sits flush against a wall.
            heights = (-50, -47.7, -48.4, -49.31, -49.68, -49.68, -47.87) if rear else (
                37.6, 36.7, 38.45, 39.75, 40.12, 40.12, 38.31)
            angles = (0, .205, pi/4, pi/2-.205) if low else (
                0, .205, .5, pi/4, pi/2-.5, pi/2-.205)
            detail = plane(156+248*(k+4*rear), 1885, 12, 1, cx, cz, rear)
            for j, (radius, depth) in enumerate(zip((7.6, 6.61, 6.27, 5.81, 4.82, 3.64, 3.11), heights)):
                loop = []
                for q in range(4):
                    for t in angles:
                        r = radius if j < 5 else radius*.206/max(min(cos(t), sin(t)), .206)
                        angle = q*pi/2+t+DRIVES[(k+rear) % 4]
                        loop.append(add((cx+r*cos(angle), -depth, cz+r*sin(angle))))
                if j:
                    plate(prev, loop, detail)
                else:
                    bridge(cell, loop, cx, cz, draw)
                prev = loop
            cap(prev, (cx, -depth, cz), detail)

    # Rolled cabinet corners and continuous beads around both edges.
    sides = [(196.4, 136.4, 6.4, -50, 735), (198.9, 138.9, 8.9, -48.97, 740),
             (200, 140, 10, -46.4, 745), (200, 140, 10, 34, 880),
             (198.9, 138.9, 8.9, 36.57, 885), (196.4, 136.4, 6.4, 37.6, 890)]
    rear = previous = rim(*sides[0][:4])
    v = sides[0][4]
    for w, h, r, d, target in sides[1:]:
        row = rim(w, h, r, d)
        band(previous, row, 24, 2000, v, target, rear)
        previous, v = row, target
    back = rim(171, 122, 7, -50)
    frame(rear, back, True)
    draw = plane(1534, 362, 2.4, 1, 0, 140, True)
    for args in [(170, 121, 6, -48.95), (168, 119, 4, -48.95)]:
        inner = rim(*args)
        plate(back, inner, draw)
        back = inner
    cap(back, (0, 48.95, 140), draw)

    # The seam floor has two openings to receive the barrels' stems.
    profile = [(172, 124, 9, 37.6, 925), (170.5, 122.5, 7.5, 36.8, 935),
               (169.6, 121.6, 6.6, 33, 960), (166.4, 118.4, 3.4, 33, 988),
               (165.8, 117.8, 2.8, 37.5, 1015), (164.6, 116.6, 1.6, 38.6, 1025)]
    start = outer = rim(*profile[0][:4])
    frame(previous, start, False)
    v = profile[0][4]
    roots = []
    for j, (w, h, r, d, target) in enumerate(profile[1:], 1):
        inner = rim(w, h, r, d)
        gaps = (len(start)-2, len(start)-4) if j == 3 else ()
        band(outer, inner, 24, 2000, v, target, start, gaps)
        for i in gaps:
            roots.append((outer[i+1], inner[i+1], outer[i], inner[i]))
        outer, v = inner, target
    door = outer

    for k, (cz, stem) in enumerate(zip(HINGES, roots)):
        # Each knuckle has a pair of turned shoulders. Leave a flat chord
        # behind the barrel and extend this stem down into the door reveal.
        x, y = -168, -44.6
        arc_steps = 10 if low else 20
        side = [(-28, 4.1), (-27.38, 5.08), (-26.6, 5.4),
                (-10.43, 5.4), (-9.98, 4.72), (-9.35, 4.72), (-8.94, 5.4)]
        if low:
            side = [side[j] for j in (0, 2, 3, 4, 6)]
        shape = side+[(-h, r) for h, r in reversed(side)]
        edges = [[], []]
        for j, (h, r) in enumerate(shape):
            arc = []
            angles = [asin(1.6/r)]+[pi/6+5*pi*t/(3*arc_steps) for t in range(arc_steps+1)]
            angles.append(tau-angles[0])
            for a in angles:
                arc.append(add((x-r*sin(a), y+r*cos(a), cz+h)))
            arc.insert(0, add((x-1.6, -37.4, cz+h)))
            arc.append(add((x+1.6, -37.4, cz+h)))
            edges[0].append(arc[0])
            edges[1].append(arc[-1])
            height = 1390+8*h
            if j:
                u = 685+k*332
                band(prev, arc, u, 282, level, height, guide, path=list(range(len(arc))))
            else:
                guide = arc
            if j in (0, len(shape)-1):
                top = int(j > 0)
                draw = plane(1420+148*(2*k+top), 1115, 5.2, 2, x, y, not top)
                cap(arc+[stem[1+2*top], stem[2*top]], (x, y, cz+h), draw)
            prev, level = arc, height
        for side_id, edge in enumerate(edges):
            # Bring the two sides of the hinge right down to the seam floor.
            loop = [stem[side_id]]+edge+[stem[side_id+2]]
            centre = add((x+3.2*side_id-1.6, -36.5, cz))
            for j in range(len(loop)):
                f = (loop[j-1], loop[j], centre)
                if side_id:
                    f = f[::-1]
                u = 1402+117*(2*k+side_id)
                s = 7 if side_id else -7
                patch(f, [(u+s*(points[i][1]+36.5), 1390+7*(points[i][2]-cz)) for i in f])

    # The brass escutcheon, narrow cylinder and recessed keyway.
    x, z = LOCK_X, LOCK_Z
    n = 28 if low else 56
    draw = plane(340, 1380, 12, 1, x, z)
    shell = [(24.3, 38.6), (23.1, 37.7), (22.7, 40.45), (22, 45.4), (21, 47.16),
             (19.85, 47.9), (16.8, 48.04), (16.13, 47.26), (15.73, 46.75),
             (15.19, 48.7), (14.46, 49.61), (13.31, 50)]
    if low:
        shell = [shell[i] for i in (0, 1, 3, 5, 6, 8, 9, 11)]
    for j, (radius, d) in enumerate(shell):
        row = [add((x+radius*cos(tau*i/n), -d, z+radius*sin(tau*i/n))) for i in range(n)]
        if j:
            plate(prev, row, draw)
        else:
            bridge(door, row, x, z, plane(514, 362, 2.4, 1, 0, 140))
        prev = row
    for j, (radius, half, length, d) in enumerate(((5.95, 1.97*5.95/5.16, 14.5, 50),
                                                   (5.16, 1.97, 13.83, 49.25),
                                                   (5.16, 1.97, 13.83, 39.4))):
        a = asin(half/radius)
        n_key = 12 if low else 24
        row = []
        for i in range(n_key+1):
            t = a+(tau-2*a)*i/n_key
            row.append(add((x+radius*sin(t), -d, z+3.9-radius*cos(t))))
        row.extend([add((x-half, -d, z+3.9-length)), add((x+half, -d, z+3.9-length))])
        if j == 0:
            bridge(prev, row, x, z+3.9, draw)
        elif j == 1:
            plate(prev, row, draw)
        else:
            band(prev, row, 697, 630, 1659, 1748)
            cap(row, (x, -d, z+3.9), plane(1888, 1379, 9, 1, x, z))
        prev = row

    return points, faces, uv


def brass_maps():
    rng = np.random.default_rng(12831)
    v, u = np.indices((SIZE, SIZE), dtype=np.float32)+.5
    noise = rng.random(u.shape, dtype=np.float32)-.5
    peel = noise.copy()
    for axis in (0, 1):
        peel = .25*(2*peel+np.roll(peel, 1, axis)+np.roll(peel, -1, axis))
    # Satin oven-cured enamel, with a very shallow orange-peel finish.
    colour = np.array((.372, .332, .283), np.float32)*(1+.063*peel[..., None]+.023*noise[..., None])
    rough = .389+.068*peel+.026*noise
    metal = np.full_like(u, .074)
    height = .119*peel+.021*noise
    gasket = np.clip((40-abs(v-974))/22, 0, 1)
    colour *= (1-.901*gasket[..., None])
    rough += .245*gasket
    # Turned hardware. Curved tool traces on the escutcheon change to
    # circumferential lines where the barrel charts unwrap into strips.
    lock = np.hypot(u-340, v-1380)
    screw = np.hypot((u-32) % 248-124, v-1885)
    cut = np.where(v > 1771, screw, np.where(u < 657, lock, v))
    turn = np.sin(1.822*cut+.43*np.sin(.159*cut))+.51*np.cos(2.34*cut)
    grain = .021*turn+.064*noise
    hardware = v > 1040
    tint = np.array((.778, .473, .152), np.float32)
    colour[hardware] = tint*(1+grain[hardware, None])
    metal[hardware] = .887
    rough[hardware] = .286+.66*grain[hardware]
    height[hardware] = .008*turn[hardware]+.019*noise[hardware]
    groove = np.clip(1-abs(lock-190)/7.6, 0, 1)
    groove += np.clip(1-abs(lock-277)/10, 0, 1)
    groove += np.clip(1-abs(screw-80)/8.6, 0, 1)
    colour *= 1-.437*groove[..., None]
    rough += .173*groove
    # Detailing at the feet of the recessed cross-head drives.
    for k in range(8):
        rear = k >= 4
        a = DRIVES[(k+rear) % 4]
        cx = 156+248*k
        area = np.s_[1837:1933, cx-48:cx+48]
        x, y = u[area]-cx, v[area]-1885
        if rear:
            y = -y
        s, t = abs(cos(a)*x+sin(a)*y), abs(cos(a)*y-sin(a)*x)
        patina = np.clip(8.5-np.minimum(s, t), 0, 1)*np.clip(39-np.maximum(s, t), 0, 1)
        colour[area] *= 1-.511*patina[..., None]
        rough[area] += .114*patina
    dark = ((u > 670) & (u < 1350) & (v > 1639) & (v < 1760)) | (
        (u > 1811) & (v > 1210) & (v < 1500))
    colour[dark] = np.array((.029, .019, .014), np.float32)*(1+.18*noise[dark, None])
    metal[dark] = .537
    rough[dark] = .585+.086*noise[dark]
    dy, dx = np.gradient(height)
    normal = np.stack((-dx, -dy, np.ones_like(u)), axis=-1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    return np.dstack((colour, metal)), np.dstack((.5+.5*normal, rough))


def brass():
    mat = bpy.data.materials.new("Warm enamel and turned brass")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    normal = nt.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "UVMap"
    nt.links.new(normal.outputs[0], bsdf.inputs["Normal"])
    for pixels, channel, socket in zip(brass_maps(), ("Metallic", "Roughness"),
                                       (bsdf.inputs["Base Color"], normal.inputs["Color"])):
        image = bpy.data.images.new("Key cabinet "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
        image.colorspace_settings.name = "Non-Color"
        image.alpha_mode = "CHANNEL_PACKED"
        image.pixels.foreach_set(pixels.ravel())
        image.update()
        tex = nt.nodes.new("ShaderNodeTexImage")
        tex.image = image
        nt.links.new(uv.outputs[0], tex.inputs["Vector"])
        nt.links.new(tex.outputs["Color"], socket)
        nt.links.new(tex.outputs["Alpha"], bsdf.inputs[channel])
    return mat


def safe(mat, low=False):
    points, faces, _ = cabinet(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Key cabinet", bm, mat, auto_smooth_deg=44)
    apply_all_modifiers(obj)
    return obj


def build():
    boxes = [((0, .00595, .140), (.400, .0881, .280)),
             ((.001*LOCK_X, -.04405, .001*LOCK_Z), (.041, .0119, .041))]
    for z in HINGES:
        boxes.append(((-.168, -.04405, .001*z), (.0108, .0119, .056)))
    return {"objects": [safe(brass())], "collider_boxes": boxes}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv = cabinet(low)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    charts = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    normals = [(0., 0., 0.)]*len(mesh.loops)
    for f in mesh.polygons:
        chart = charts[frozenset(f.vertices)]
        # Keep the broad panels planar even where the edge fillets are smooth.
        depth = {round(points[i][1], 3) for i in f.vertices}
        panel = len(depth) == 1 and depth.pop() in (-37.6, -38.6, 50.)
        for loop, vertex in zip(f.loop_indices, f.vertices):
            for layer in mesh.uv_layers:
                layer.data[loop].uv = chart[vertex]
            if panel:
                normals[loop] = (0, 1 if f.normal.y > 0 else -1, 0)
    mesh.normals_split_custom_set(normals)
    mesh.update()


def layout_lod1_uv0(lod1_objs):
    target = lod1_objs[0]
    reduced = safe(target.data.materials[0], low=True)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, low=True)
