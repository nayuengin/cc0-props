"""Compact laser printer with a deep output shelf and two paper guides."""
from math import cos, dist, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object

PROP_META = {
    "id": "laser-printer", "category": "office", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "卓上レーザープリンター", "name_en": "Desktop Laser Printer",
    "tags": ["オフィス", "事務所", "事務機器", "プリンター", "印刷機", "レーザープリンター", "書類", "卓上",
             "office", "desktop", "laser printer", "printing", "paper", "equipment"],
    "description_ja": "白い筐体に水色のボタンが2つ並ぶ卓上レーザープリンターです。前面には引き手の付いた給紙トレーと黒い排紙口があり、背面には通気溝が並びます。",
    "description_en": "A white desktop laser printer with two pale blue buttons, a recessed drawer pull and a black output shelf. A row of narrow cooling vents runs across the back.",
    "collider_mode": "boxes", "ao_samples": 768, "studio_backdrop": (.265, .253, .244),
    "closeup_targets": [
        ("Controls", (.125, -.09, .195), (.051, -.077, .099)),
        ("Drawer", (.001, -.159, .054), (-.029, -.112, .054)),
        ("Paper guides", (-.076, -.084, .093), (.046, -.165, .046)),
        ("Vents", (.01, .16, .125), (.035, .115, .037)),
    ],
    "cross_sections": [("Tray", "X", .001), ("Paper guide", "X", -.0776)],
}
SIZE = PROP_META["tex_res"]
BUTTON_X = (102, 144)
VENTS = 18


def roof(y):
    return 218+.124*(y-139)


def printer(low=False):
    points, faces, uv = [], [], []
    flat = set()
    steps = 1 if low else 3

    def add(p):
        points.append(p)
        return len(points)-1

    def patch(f, coords, planar=False):
        if planar:
            flat.add(frozenset(f))
        faces.append(f)
        uv.append([(u/SIZE, v/SIZE) for u, v in coords])

    def rect(cx, cy, w, h, r, depth, n=steps):
        row = []
        for k, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
            for j in range(n+1):
                t = pi+.5*pi*(k+j/n)
                x, y = cx+sx*(w-r)+r*cos(t), cy+sy*(h-r)+r*sin(t)
                row.append(add((x, y, depth)))
        return row

    def plane(x, y, scale, axis=2, cx=0, cy=0, reverse=False, planar=True):
        def project(i):
            a, b, z = points[i]
            if axis == 1:
                b = z
            return x+scale*(a-cx), y+scale*(cy-b if reverse else b-cy)

        def draw(f):
            if reverse:
                f = f[::-1]
            patch(f, [project(i) for i in f], planar)
        return draw

    def plate(a, b, draw):
        for i in range(len(a)):
            draw((a[i-1], a[i], b[i], b[i-1]))

    def cap(row, p, draw):
        centre = add(p)
        for j in range(len(row)):
            draw((row[j-1], row[j], centre))

    def bridge(a, b, draw, axis=2):
        # Stitch the two perimeters from their closest pair. Select the
        # shortest diagonals among paths whose triangles all face outward.
        def xy(i):
            x, y, z = points[i]
            return (x, z) if axis == 1 else (x, y)

        _, p, q = min((dist(xy(x), xy(y)), i, j) for i, x in enumerate(a) for j, y in enumerate(b))
        a, b = a[p:]+a[:p+1], b[q:]+b[:q+1]
        cost = {(0, 0): 0.}
        prev = {}
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                if (i, j) not in cost:
                    continue
                for u, v in ((i+1, j), (i, j+1)):
                    if u == len(a) or v == len(b):
                        continue
                    z = a[u] if u > i else b[v]
                    ax, ay = xy(x)
                    bx, by = xy(z)
                    cx, cy = xy(y)
                    score = cost[i, j]+dist(xy(a[u]), xy(b[v]))
                    if (bx-ax)*(cy-ay)-(by-ay)*(cx-ax) > 1e-6 and score < cost.get((u, v), float("inf")):
                        cost[u, v] = score
                        prev[u, v] = (i, j), (x, z, y)
        step = (len(a)-1, len(b)-1)
        while step != (0, 0):
            step, face = prev[step]
            draw(face)

    def band(a, b, x, width, v0, v1, guide=None, skip=(), flats=()):
        walk = list(range(len(a)))+[0]
        edges = list(zip(walk, walk[1:]))
        src = a if guide is None else guide
        length = [0.]
        for i, j in edges:
            length.append(length[-1]+dist(points[src[i]], points[src[j]]))
        for k, (i, j) in enumerate(edges):
            if i in skip:
                continue
            q, r = [x+width*d/length[-1] for d in length[k:k+2]]
            patch((a[i], a[j], b[j], b[i]), [(q, v0), (r, v0), (r, v1), (q, v1)], i in flats)


    def fascia(x, z, w, h, r, y, n=steps):
        row = rect(x, z, w, h, r, y, n)
        for i in row:
            a, b, d = points[i]
            points[i] = (a, d, b)
        return row

    # A rounded shell with a plane pitched up towards the back.
    levels = [(194, 141, 13, 5, 12), (201, 148, 18, 7, 18),
              (205, 152, 22, 12, 25), (205, 152, 22, 156, 151),
              (204, 151, 22, -21, 165), (201, 147, 21, -11.5, 176),
              (195, 141, 19, -4.2, 185), (184, 131, 14, 0, 195)]
    if low:
        levels = [levels[i] for i in (0, 2, 3, 4, 5, 7)]
    first = steps+1
    last = 3*(first+1)-1
    for j, (w, h, r, z, v) in enumerate(levels):
        row = rect(0, 8, w, h, r, z, first)
        if z <= 0:
            for i in row:
                x, y, _ = points[i]
                points[i] = (x, y, roof(y)+z)
        if not j:
            base = row
        else:
            openings = (first, last) if z == 156 else ()
            if openings:
                front = [prev[first], prev[first+1], row[first+1], row[first]]
                back = [prev[last+1], prev[last], row[last], row[last+1]]
            band(prev, row, 12, 1000, level, v, base, openings,
                 range(first, len(row), first+1) if z == 156 else ())
        prev, level = row, v

    # The two buttons have independent sockets, shoulders and legends.
    top = plane(255, 377, 1.25, 2, 0, 8)
    grid = [[add((x, y, roof(y))) for x in (78, 123, 166)] for y in (-113, -72)]
    bridge(row, grid[0]+grid[1][::-1], top)
    n = 12 if low else 20
    for j, cx in enumerate(BUTTON_X):
        square = grid[0][j:j+2]+grid[1][j:j+2][::-1]
        key_uv = (617+125*j, 90, 3.18, 2, cx, -92)
        button = plane(*key_uv, planar=False)
        profile = [(16.1, 0), (14.85, 1.25), (14.34, 5.8), (12.75, 7)]
        for k, (r, z) in enumerate(profile):
            row = []
            for i in range(n):
                y = -92+r*sin(tau*i/n)
                row.append(add((cx+r*cos(tau*i/n), y, roof(y)+z)))
            if k == 1:
                band(prev, row, 547+232*j, 208, 990, 1011)
            elif k == 2:
                band(prev, row, 54, 224, 48+58*j, 70+58*j)
            elif k:
                plate(prev, row, button)
            else:
                bridge(square, row, top)
            prev = row
        cap(row, (cx, -92, roof(-92)+7), plane(*key_uv))

    # Each rear vent has a shallow lip, tapered walls and a dark back.
    rear = plane(239, 644, 10/8.5, 1, 0, 84, True)
    boundaries = [8.5*(i-VENTS/2) for i in range(VENTS+1)]
    grid = [[add((x, 160, z)) for x in boundaries] for z in (103, 143)]
    bridge(back, grid[0]+grid[1][::-1], rear, 1)
    for j in range(VENTS):
        x = boundaries[j]+4.25
        square = grid[0][j:j+2]+grid[1][j:j+2][::-1]
        for k, (y, w, h) in enumerate(((160, 2.51, 12.75), (155.4, 1.53, 11.69))):
            shape = [(-w, 1-h), (0, -h), (w, 1-h), (w, h-1), (0, h), (-w, h-1)]
            if low:
                shape = [shape[i] for i in (0, 2, 3, 5)]
            ring = [add((x+a, y, 123+b)) for a, b in shape]
            if k:
                plate(prev, ring, rear)
            else:
                bridge(square, ring, rear, 1)
            prev = ring
        cap(ring, (x, 155.4, 123), rear)

    # One lower opening for the paper cassette and a wider recessed
    # delivery shelf above it. The drawer projects past the shell.
    face = plane(744, 648, 1.37, 1, 0, 84)
    corners = [[add((x, -144, z)) for x in (-168, 168)] for z in (13, 77, 154)]
    bridge(front, corners[0]+[corners[1][1]]+corners[2][::-1]+[corners[1][0]], face, 1)
    edge = fascia(0, 45, 157.5, 31, 6.5, -144)
    bridge(corners[0]+corners[1][::-1], edge, face, 1)
    track = fascia(0, 45, 155, 28.5, 4, -141.8)
    plate(edge, track, face)
    lip = fascia(0, 45, 155, 28.5, 4, -157.5)
    band(track, lip, 12, 450, 864, 880, flats=range(steps, len(lip), steps+1))
    drawer = fascia(0, 45, 152.5, 26, 1.5, -160)
    tray = plane(237, 804, 1.404, 1, 0, 45)
    plate(lip, drawer, tray)
    recess = fascia(0, 54, 45, 8.7, 7.86, -160)
    bridge(drawer, recess, tray, 1)
    for r, y in ((1.5, -158.4), (3.8, -147.5)):
        ring = fascia(0, 54, 45-r, 8.7-r, 7.86-r, y)
        plate(recess, ring, tray)
        recess = ring
    cap(recess, (0, -147.5, 54), tray)

    # The output shelf is a continuous return of the moulded front.
    # Share the two guide ribs with its floor.
    mouth = fascia(0, 115, 157, 36.5, 12, -144, first)
    bridge(corners[1]+corners[2][::-1], mouth, face, 1)
    throat = fascia(0, 115, 154, 33.5, 9, -141, first)
    plate(mouth, throat, face)
    end = fascia(0, 115, 154, 33.5, 9, -29, first)
    band(throat, end, 477, 535, 763, 849, skip=(first,), flats=range(first, len(end), first+1))
    terminal = plane(746, 922, 1.49, 1, 0, 115)
    slit = fascia(0, 110, 136, 5.46, 5, -29)
    bridge(end, slit, terminal, 1)
    return_lip = fascia(0, 110, 133.74, 3.2, 2.74, -12)
    plate(slit, return_lip, terminal)
    cap(return_lip, (0, -12, 110), terminal)
    floor = plane(237, 951, 1.02, 2, 0, -85)
    guide_grid = [[add((x, y, 81.5)) for x in (-129, 0, 129)] for y in (-133, -37)]
    panel = [throat[first], throat[first+1], end[first+1], end[first]]
    bridge(panel, guide_grid[0]+guide_grid[1][::-1], floor)
    for j, x in enumerate((-78, 78)):
        square = guide_grid[0][j:j+2]+guide_grid[1][j:j+2][::-1]
        for k, (r, z) in enumerate(((0, 81.5), (1.34, 88), (2.94, 89.7))):
            rail = rect(x, -85, 7.1-r, 42-r, 5.21-r, z, 1 if low else 2)
            if k:
                for i in rail:
                    a, y, _ = points[i]
                    points[i] = (a, y, z+.079*(y+85))
                plate(prev, rail, floor)
            else:
                bridge(square, rail, floor)
            prev = rail
        cap(rail, (x, -85, 89.7), floor)

    # Keep the four rubber feet joined to the bottom skin.
    bottom = plane(759, 377, 1.135, 2, 0, 8, True)
    pads = [add((x, y, 5)) for x, y in ((-185, -123), (0, -123), (185, -123), (185, 8),
                                         (185, 139), (0, 139), (-185, 139), (-185, 8))]
    bridge(base, pads, bottom)
    origin = add((0, 8, 5))
    n = 6 if low else 10
    for k, (x, y) in enumerate(((-163, -103), (163, -103), (163, 119), (-163, 119))):
        rubber = plane(40+396*(k%2), 922+58*(k//2), 1.4, 2, x, y, True)
        pad = [pads[k*2-1], pads[k*2], pads[k*2+1], origin]
        for j, (r, z) in enumerate(((15, 5), (13.5, 0))):
            ring = [add((x+r*cos(tau*i/n), y+r*sin(tau*i/n), z)) for i in range(n)]
            if j:
                plate(prev, ring, rubber)
            else:
                bridge(pad, ring, bottom)
            prev = ring
        cap(ring, (x, y, 0), rubber)
    return points, faces, uv, flat

def enamel_maps():
    rng = np.random.default_rng(32198)
    v, u = np.indices((SIZE, SIZE), dtype=np.float32)+.5
    grain = rng.random(u.shape, dtype=np.float32)-.5
    fleck = grain+.52*np.roll(grain, 1, 0)+.69*np.roll(grain, 1, 1)
    colour = np.array((.792, .758, .713), np.float32)*(1+.034*fleck[..., None])
    metal = np.full_like(u, .018)
    rough = .412+.076*grain
    height = .076*grain+.024*fleck

    def finish(where, rgb, metallic, sheen, texture):
        colour[where] = np.array(rgb, np.float32)*(1+.069*fleck[where, None])
        metal[where] = metallic
        rough[where] = sheen+.063*grain[where]
        height[where] = texture*fleck[where]

    def rim(x, y, w, h, r):
        a, b = abs(x)-w+r, abs(y)-h+r
        return np.hypot(np.maximum(a, 0), np.maximum(b, 0))+np.minimum(np.maximum(a, b), 0)-r

    # Satin blue caps, dark seating rings and two shallow engraved marks.
    for j in range(len(BUTTON_X)):
        x, y = (u-617-125*j)/3.18, (v-90)/3.18
        radius = np.hypot(x, y)
        finish(radius < 17.2, (.19, .543, .724), .097, .218, .033)
        if j == 0:
            arc = np.abs(np.hypot(x, y+.6)-5.26)
            arc[(y > 2) & (abs(x) < 2.11)] = 20.
            switch = np.hypot(x, y-np.clip(y, 1, 6.8))
            mark = np.minimum(arc, switch)
        else:
            page = abs(rim(x, y, 4.72, 6.11, 1.12))
            line = np.hypot(x-np.clip(x, -2.16, 2.16), y-2.48)
            mark = np.minimum(page, line)
        ink = np.clip(3.18*(.84-mark), 0, 1)
        colour += np.array((.488, .272, .13), np.float32)*ink[..., None]
        height -= .248*ink

    # Slightly cooler graphite in the delivery area, a glossy runner on
    # each guide and a deep return where the sheet leaves the rollers.
    inside = ((u >= 468) & (v > 754)) | (v > 891)
    finish(inside, (.042, .041, .046), .095, .392, .068)
    x, y = (u-237)/1.02, (v-951)/1.02
    rail = rim(abs(x)-78, y, 6, 41, 4)
    finish(rail < .8, (.102, .104, .108), .246, .281, .037)
    polish = np.exp(-((abs(x)-78)/3.67)**2)*np.exp(-(y/37)**8)
    rough -= .091*polish
    x, z = (u-746)/1.49, (v-922)/1.49+115
    feed = rim(x, z-110, 136, 5.46, 5)
    finish(feed < .24, (.009, .009, .011), .168, .37, .05)

    # The drawer is a warmer moulding with a recessed hand grip.
    cassette = (u < 468) & (v > 751) & (v < 891)
    finish(cassette, (.493, .435, .369), .024, .424, .063)
    x, z = (u-237)/1.404, (v-804)/1.404+45
    grip = rim(x, z-54, 45, 8.7, 7.86)
    dip = np.clip(-grip/3.8, 0, 1)
    colour *= (1-.424*dip)[..., None]
    rough -= .074*np.exp(-(grip/2.3)**2)

    # Reveals around the front openings share the panel projection.
    x, z = (u-744)/1.37, (v-648)/1.37+84
    slot = rim(x, z-115, 157, 36.5, 12)
    drawer = rim(x, z-45, 157.5, 31, 6.5)
    finish(slot < -.43, (.042, .041, .046), .095, .392, .068)
    finish(drawer < .13, (.024, .023, .025), .012, .512, .065)

    # Vertical cooling louvers in the rear panel and soft rubber feet.
    x, z = (u-239)*.85, (644-v)*.85+84
    dx = abs(x % 8.5-4.25)
    vent = np.maximum(dx-2.51, abs(z-123)-12.75+dx/2.51)
    opening = np.clip((.42-vent)/.85, 0, 1)*(abs(x) < 4.25*VENTS)
    colour *= 1-.953*opening[..., None]
    rough += .085*opening
    finish(((u < 68) | ((u > 407) & (u < 465))) & (v > 891), (.017, .017, .019), 0, .677, .129)
    finish((u > 42) & (u < 290) & (v < 139) & (v > 37), (.19, .543, .724), .097, .218, .033)
    finish((u > 531) & (v > 981), (.105, .244, .314), .127, .321, .038)

    dy, dx = np.gradient(height)
    normal = np.stack((-dx, -dy, np.ones_like(u)), axis=-1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    return np.dstack((colour, metal)), np.dstack((.5+.5*normal, rough))


def enamel():
    mat = bpy.data.materials.new("Warm white housing and blue keys")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    normal = nt.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "UVMap"
    nt.links.new(normal.outputs[0], bsdf.inputs["Normal"])
    for pixels, channel, socket in zip(enamel_maps(), ("Metallic", "Roughness"),
                                       (bsdf.inputs["Base Color"], normal.inputs["Color"])):
        image = bpy.data.images.new("Laser printer "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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


def model(mat, low=False):
    points, faces, _, _ = printer(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Laser printer", bm, mat, auto_smooth_deg=48)
    apply_all_modifiers(obj)
    return obj


def build():
    boxes = [((0, .008, .043), (.407, .304, .076)),
             ((0, -.152, .045), (.31, .016, .057)),
             ((0, .0655, .115), (.41, .189, .068)),
             ((0, .008, .1645), (.404, .304, .031)),
             ((0, .036, .186), (.396, .234, .012)),
             ((0, .073, .198), (.386, .16, .012)),
             ((0, .112, .2105), (.352, .078, .013))]
    for sign in (-1, 1):
        boxes.append(((.1795*sign, -.0865, .115), (.051, .115, .068)))
        for y in (-.103, .119):
            boxes.append(((.163*sign, y, .0025), (.024, .024, .005)))
    return {"objects": [model(enamel())], "collider_boxes": boxes}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv, flat = printer(low)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    charts = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    normals = [tuple(c.vector) for c in mesh.corner_normals]
    for f in mesh.polygons:
        chart = charts[frozenset(f.vertices)]
        planar = frozenset(f.vertices) in flat
        for loop, vertex in zip(f.loop_indices, f.vertices):
            if planar:
                normals[loop] = tuple(f.normal)
            for layer in mesh.uv_layers:
                layer.data[loop].uv = chart[vertex]
    mesh.normals_split_custom_set(normals)
    mesh.update()


def layout_lod1_uv0(lod1_objs):
    target = lod1_objs[0]
    reduced = model(target.data.materials[0], low=True)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, low=True)
