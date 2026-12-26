"""Upholstered office chair with a five-star base and ten rolling tyres."""
from math import cos, dist, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object

PROP_META = {
    "id": "swivel-task-chair", "category": "office", "budget_tier": "furniture", "tex_res": 2048,
    "name_ja": "肘掛け付き回転椅子", "name_en": "Swivel Task Chair",
    "tags": ["オフィス", "回転椅子", "事務椅子", "デスクチェア", "肘掛け", "キャスター", "腰当て",
             "office", "swivel chair", "task chair", "armrest", "lumbar", "caster"],
    "description_ja": "くすんだ緑の座面と腰当てを備えた、ハイバックの事務椅子です。左右の肘掛けは背もたれにつながり、五本の脚の先に双輪のキャスターが付いています。",
    "description_en": "A high-backed desk chair with a sage seat and lumbar pad, curved armrests and a five-spoke base on twin-wheel casters.",
    "collider_mode": "boxes", "ao_samples": 512, "studio_backdrop": (.30, .291, .28),
    "closeup_targets": [
        ("Caster", (0, -.301, .063), (.12, -.109, .052)),
        ("Lumbar pad", (-.064, .071, .546), (.111, -.323, .118)),
        ("Arm", (.259, -.094, .63), (.203, -.225, .13)),
        ("Lift", (.032, -.014, .209), (.132, -.229, .044)),
    ],
    "cross_sections": [("Seat", "X", .012), ("Wheel", "X", .019)],
}
SIZE = PROP_META["tex_res"]
RADIUS = (330-25*sin(pi/10))/cos(pi/10)-31
CENTRE_Y = (RADIUS+31-max(287, (RADIUS+31)*cos(pi/5)+25*sin(pi/5)))/2
ANGLES = [tau*i/5-pi/2 for i in range(5)]


def chair(low=False):
    points, faces, charts, flat = [], [], [], set()
    steps = 1 if low else 3

    def add(p):
        points.append(p)
        return len(points)-1

    def tile(kind, width, height):
        island = []
        charts.append((kind, width, height, island))

        def draw(f, uv, plane=False):
            island.append((len(faces), uv))
            faces.append(tuple(f))
            if plane:
                flat.add(frozenset(f))
        return draw

    def rectangle(x, y, w, h, r, n=steps):
        row = []
        for k, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
            for j in range(n+1):
                a = pi+.5*pi*(k+j/n)
                row.append((x+sx*(w-r)+r*cos(a), y+sy*(h-r)+r*sin(a)))
        return row

    def band(rows, kind, w, h, skip=(), plane=(), guide=0):
        draw = tile(kind, w, h)
        src = [points[j] for j in rows[guide]]
        arc = [0]
        for a, b in zip(src, src[1:]+src[:1]):
            arc.append(arc[-1]+dist(a, b))
        for k, (a, b) in enumerate(zip(rows, rows[1:])):
            v, t = k/(len(rows)-1), (k+1)/(len(rows)-1)
            for i in range(len(src)):
                if (k, i) in skip:
                    continue
                j = (i+1) % len(src)
                q, r = arc[i]/arc[-1], arc[i+1]/arc[-1]
                draw((a[i], a[j], b[j], b[i]), [(q, v), (r, v), (r, t), (q, t)], i in plane or all(points[p][2] == points[a[i]][2]
                               for p in (a[j], b[i], b[j])))

    def panel(outer, project, kind, w, h, hole=None, centre=None, plane=True):
        # The same projection drives the face winding and the UVs. Around
        # openings, take the shortest path of outward-facing triangles.
        xy = {i: project(*points[i]) for i in outer+(hole or [])}
        xmin, ymin = map(min, zip(*xy.values()))
        xmax, ymax = map(max, zip(*xy.values()))
        draw = tile(kind, w, h)

        def face(f):
            draw(f, [((xy[i][0]-xmin)/(xmax-xmin), (xy[i][1]-ymin)/(ymax-ymin))
                     for i in f], plane)

        if hole is None:
            c = add(centre)
            xy[c] = project(*centre)
            for j in range(len(outer)):
                face((outer[j-1], outer[j], c))
            return

        _, p, q = min((dist(xy[x], xy[y]), i, j)
                      for i, x in enumerate(outer) for j, y in enumerate(hole))
        a, b = outer[p:]+outer[:p+1], hole[q:]+hole[:q+1]
        cost, prev = {(0, 0): 0.}, {}
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                if (i, j) not in cost:
                    continue
                for u, v in ((i+1, j), (i, j+1)):
                    if u == len(a) or v == len(b):
                        continue
                    z = a[u] if u > i else b[v]
                    ax, ay = xy[x]
                    bx, by = xy[z]
                    cx, cy = xy[y]
                    score = cost[i, j]+dist(xy[a[u]], xy[b[v]])
                    if (bx-ax)*(cy-ay)-(by-ay)*(cx-ax) > 1e-6 and score < cost.get((u, v), float("inf")):
                        cost[u, v] = score
                        prev[u, v] = (i, j), (x, z, y)
        step = (len(a)-1, len(b)-1)
        while step != (0, 0):
            step, f = prev[step]
            face(f)

    def port(a, b, i):
        j = (i+1) % len(a)
        return [a[i], a[j], b[j], b[i]]

    def up(x, y, z):
        return x, y

    def down(x, y, z):
        return x, -y

    # Five flat sockets on the central casting accept the tapered spokes.
    hub = [[add((53*cos(a-pi/5), 53*sin(a-pi/5), z)) for a in ANGLES] for z in (79, 155)]
    panel(hub[0][::-1], down, "frame", 74, 74, centre=(0, 0, 79))
    for k, a in enumerate(ANGLES):
        c, s = cos(a), sin(a)

        def radial(r, t, z):
            return c*r-s*t, s*r+c*t, z

        def view(x, y, z):
            return y*c-x*s, z

        def spoke(r, z, w, h, b):
            return [add(radial(r, t, level)) for t, level in rectangle(0, z, w, h, b)]

        r = RADIUS
        stem = [spoke(*p) for p in ((53*cos(pi/5), 119, 27, 30, 7), (60, 119, 27, 29, 7),
                                    (97, 115, 25, 24, 6), (r-13, 88, 19, 13, 5),
                                    (r+13, 88, 19, 13, 5), (r+17, 88, 16, 10, 4))]
        panel(port(*hub, k), view, "frame", 48, 55, stem[0])
        band(stem, "frame", 152, 212, skip={(3, steps)}, plane={steps, 3*steps+2}, guide=2)
        panel(stem[-1], view, "frame", 32, 22, centre=radial(r+17, 0, 88))

        # The pivot joins the underside of the spoke to a flat on the axle.
        core = [[add(radial(r-u, t, z)) for u, z in rectangle(0, 31, 14, 17, 5)]
                for t in (-7, 7)]
        top = 3*steps+2
        band(core, "frame", 78, 19, skip={(0, top)})
        neck = port(stem[3], stem[4], steps)
        lower = port(*core, top)
        lower = [lower[j] for j in (0, 3, 2, 1)]
        joint = [[add(radial(r+u, t, z)) for u, t in [(-b, -b), (-b, b), (b, b), (b, -b)]]
                 for b, z in ((9, 69), (5, 66), (5, 52))]
        band([neck, *joint, lower], "frame", 70, 31)

        n = 8 if low else 20
        for sign in (-1, 1):
            def wheel(radius, width):
                row = []
                for i in range(n):
                    theta = (i+.5)*tau/n
                    u = radius*cos(theta)/cos(pi/n)
                    row.append(add(radial(r-sign*u, width*sign, max(0, 31+radius*sin(theta)/cos(pi/n)))))
                return row

            def end(x, y, z):
                return -sign*(x*c+y*s), z

            ring = [wheel(*pair) for pair in ((22, 7), (28, 7), (31, 10), (31, 25), (28, 28),
                                             (24, 28), (22, 26), (10, 26), (9, 27))]
            inner = core[1] if sign == 1 else core[0][::-1]
            panel(ring[0][::-1], lambda x, y, z: (sign*(x*c+y*s), z), "rim", 43, 43, inner[::-1])
            band(ring[:6], "tyre", 121, 31, guide=2)
            band(ring[5:], "rim", 91, 21)
            panel(ring[-1], end, "catch", 21, 21, centre=radial(r, sign*27, 31))

    # A stepped gas lift with a short polished piston and tilt housing.
    def circle(radius, z):
        n = 12 if low else 24
        return [add((radius*cos(tau*i/n), radius*sin(tau*i/n), z)) for i in range(n)]

    lift = [circle(*spec) for spec in ((39, 155), (35, 159), (35, 228), (33, 232), (24, 232),
                                      (24, 285), (35, 285), (38, 290), (38, 304),
                                      (75, 304), (81, 310), (81, 333))]
    panel(hub[1], up, "frame", 77, 77, lift[0])
    band(lift[:5], "frame", 178, 80)
    band(lift[4:6], "steel", 121, 51)
    band(lift[5:], "frame", 270, 77, guide=-1)

    def slice_xy(y, w, d, b, z, n=steps):
        return [add((u, v, z)) for u, v in rectangle(0, y, w, d, b, n)]

    # Divide the top of the pan into two sockets, leaving room for the
    # fabric at the back of the seat to roll away from the backrest.
    def pan(w, d, b, z):
        ring = slice_xy(-14, w, d, b, z)
        i = 2*steps+2
        ring.insert(i, add((w, 92, z)))
        ring.append(add((-w, 92, z)))
        return ring

    base = [pan(*spec) for spec in ((185, 179, 52, 333), (229, 218, 70, 341),
                                    (229, 218, 70, 368))]
    right, left = 2*steps+1, 4*steps+5
    panel(base[0][::-1], down, "frame", 236, 219, lift[-1][::-1])
    band(base, "frame", 823, 37, skip={(1, right), (1, left)})
    start = right+2
    front = base[2][:start]+[base[2][-1]]
    rear = base[2][start-1:]
    cushion = [slice_xy(*spec) for spec in (
        (-72, 207, 155, 52, 368), (-69, 229, 170, 66, 376),
        (-64, 241, 184, 75, 397), (-64, 241, 184, 75, 415),
        (-64, 235, 178, 71, 434), (-64, 218, 161, 62, 448),
        (-64, 175, 126, 59, 457), (-64, 97, 71, 39, 460))]
    panel(front, up, "frame", 272, 190, cushion[0])
    band(cushion[:3], "sage", 1160, 74, guide=2)
    band(cushion[2:4], "welt", 1160, 24)
    band(cushion[3:6], "sage", 1160, 92)
    band(cushion[5:], "sage", 1050, 156)
    panel(cushion[-1], up, "sage", 198, 144, centre=(0, -64, 460))

    # Curved spine, with a recessed attachment for each arm and a large
    # central opening that is closed by the padded lumbar insert.
    back = [slice_xy(*spec) for spec in (
        (151, 136, 30, 18, 368), (171, 181, 35, 23, 376),
        (187, 206, 40, 26, 397), (191, 215, 43, 25, 447),
        (158, 224, 41, 23, 567), (155, 226, 42, 21, 676),
        (160, 226, 42, 24, 708), (184, 223, 40, 28, 795),
        (245, 216, 36, 25, 965), (251, 207, 35, 25, 997),
        (252, 186, 30, 22, 1014), (252, 149, 22, 17, 1020))]
    panel(rear, up, "frame", 254, 68, back[0])
    rear_right, rear_left = 2*steps+1, 4*steps+3
    gaps = {(4, rear_right), (4, rear_left)} | {(k, steps) for k in range(3, 6)}
    band(back, "coal", 966, 608, skip=gaps, guide=5)
    panel(back[-1], up, "coal", 254, 41, centre=(0, 252, 1020))
    edge = [back[i][steps+1] for i in range(3, 7)]+[back[i][steps] for i in range(6, 2, -1)]
    pad = []
    for w, h, r, d in ((171, 94, 52, 0), (188, 102, 59, 16), (192, 104, 59, 32),
                       (188, 101, 56, 53), (168, 91, 48, 74), (114, 61, 33, 89)):
        ring = []
        for x, z in rectangle(0, 580, w, h, r):
            y = 118-.146*(z-580)+.00063*(z-580)**2-d+.00027*x*x
            ring.append(add((x, y, z)))
        pad.append(ring)
    panel(edge, lambda x, y, z: (x, z), "coal", 361, 253, hole=pad[0], plane=False)
    band(pad[:3], "welt", 778, 60)
    band(pad[2:], "sage", 872, 131)
    panel(pad[-1], lambda x, y, z: (x, z), "sage", 222, 127, centre=(0, 24, 580), plane=False)

    # Transport each racetrack section around the outboard bend, up the
    # front stanchion and back into the shell. Mirror the winding as well.
    for sign, seat_edge, spine_edge in ((1, right, rear_right), (-1, left, rear_left)):
        rail = []

        def cross(x, y, z, u, v, w, h, r):
            row = [add((sign*(x+i*u[0]+j*v[0]), y+i*u[1]+j*v[1], z+i*u[2]+j*v[2]))
                   for i, j in rectangle(0, 0, w, h, r)]
            rail.append(row if sign > 0 else row[::-1])

        for x, y, z, a in ((229, -43, 355, 0), (251, -43, 355, 0), (264, -43, 359, .45),
                            (272, -43, 369, 1.02), (275, -43, 383, pi/2)):
            cross(x, y, z, (0, 1, 0), (-sin(a), 0, cos(a)), 24, 11, 7)
        for y, z, a, w, h in ((-49, 405, -.28, 22, 11), (-111, 600, -.28, 21, 14),
                              (-117, 626, 0, 20, 24), (-114, 640, .52, 16, 33),
                              (-104, 648, 1.17, 15, 36), (-84, 651, pi/2, 15, 37),
                              (-18, 655, pi/2, 15, 37), (74, 654, pi/2, 14, 33)):
            cross(275, y, z, (0, cos(a), -sin(a)), (-1, 0, 0), w, h, 10)
        for x, y, z, a, h in ((275, 111, 651, 0, 26), (272, 132, 649, .38, 18),
                              (262, 146, 646, .92, 15), (247, 153, 643, pi/2, 14),
                              (225.32, 154, 639, pi/2, 14)):
            cross(x, y, z, (0, 0, -1), (-cos(a), -sin(a), 0), 13, h, 9)

        def side(x, y, z):
            return sign*y, z

        panel(port(base[1], base[2], seat_edge), side, "frame", 161, 26, rail[0])
        band(rail[:8], "frame", 119, 293, guide=5)
        band(rail[7:14], "rest", 182, 248, guide=4)
        band(rail[13:], "frame", 99, 112, guide=2)
        panel(port(back[4], back[5], spine_edge), side, "coal", 61, 112,
              rail[-1][::-1], plane=False)

    points = [(x, y+CENTRE_Y, z) for x, y, z in points]

    uv, regions = [None]*len(faces), []
    # Identical reservations at both detail levels keep each part in its
    # original baked swatch. Extend the finish into the gutter on each side.
    x = y = row = 0
    pad = 12
    for kind, w, h, island in sorted(charts, key=lambda t: -t[2]):
        if x+w+2*pad > SIZE:
            x, y, row = 0, y+row, 0
        assert y+h+2*pad <= SIZE, (kind, x, y, w, h)
        regions.append((kind, x, y, w+2*pad, h+2*pad))
        for index, coords in island:
            uv[index] = [((x+pad+w*u)/SIZE, (y+pad+h*v)/SIZE) for u, v in coords]
        x += w+2*pad
        row = max(row, h+2*pad)
    return points, faces, uv, flat, regions


def finishes_maps():
    table = {
        "frame": ((.020, .022, .027), .094, .394, .065),
        "coal": ((.038, .041, .045), 0, .624, .17),
        "rest": ((.029, .032, .036), 0, .47, .096),
        "sage": ((.230, .379, .331), 0, .677, .159),
        "welt": ((.184, .309, .267), 0, .59, .14),
        "steel": ((.424, .46, .505), .78, .256, .034),
        "tyre": ((.016, .016, .018), 0, .624, .103),
        "rim": ((.056, .061, .065), .11, .355, .054),
        "catch": ((.133, .146, .164), .35, .363, .034),
    }
    rng = np.random.default_rng(49393)
    colour = np.empty((SIZE, SIZE, 3), np.float32)
    metal = np.zeros((SIZE, SIZE), np.float32)
    rough, height = np.empty_like(metal), np.empty_like(metal)
    colour[:] = table["frame"][0]
    height[:] = 0
    rough[:] = .49
    for kind, x, y, w, h in chair()[-1]:
        v, u = np.indices((h, w), dtype=np.float32)+.5
        grain = rng.random(u.shape, dtype=np.float32)-.5
        fleck = grain+.52*np.roll(grain, 1, 0)+.69*np.roll(grain, 1, 1)
        rgb, metallic, sheen, relief = table[kind]
        lum = 1+.092*fleck
        bump = relief*fleck
        if kind in ("sage", "welt", "coal"):
            weave = np.sin((u+v)*2.09)*np.sin((u-v)*1.557)
            lum += .094*weave+.046*fleck
            bump += .166*weave
            if kind == "welt":
                seam = np.exp(-((v-h/2)/1.31)**2)
                thread = (np.sin(u*.91) > -.32)*seam
                lum += .59*thread-.29*seam
                bump += .44*thread-.49*seam
        area = np.s_[y:y+h, x:x+w]
        colour[area] = lum[..., None]*np.asarray(rgb, np.float32)
        metal[area] = metallic
        rough[area] = sheen+.05*grain
        height[area] = bump

    dy, dx = np.gradient(height)
    normal = np.stack((-dx, -dy, np.ones_like(height)), axis=-1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    return np.dstack((colour, metal)), np.dstack((.5+.5*normal, rough))


def finishes():
    mat = bpy.data.materials.new("Sage cloth and graphite hardware")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    normal = nt.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "UVMap"
    nt.links.new(normal.outputs[0], bsdf.inputs["Normal"])
    for pixels, channel, socket in zip(finishes_maps(), ("Metallic", "Roughness"),
                                       (bsdf.inputs["Base Color"], normal.inputs["Color"])):
        image = bpy.data.images.new("Task chair "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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
    points, faces, _, _, _ = chair(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Task chair", bm, mat, auto_smooth_deg=48)
    apply_all_modifiers(obj)
    return obj


def build():
    boxes = [((0, -.064, .405), (.465, .351, .11)),
             ((0, .17, .56), (.428, .086, .367)),
             ((0, .095, .58), (.362, .109, .18)),
             ((0, .203, .831), (.426, .085, .199)),
             ((0, .247, .961), (.392, .068, .118)),
             ((0, 0, .316), (.146, .151, .052)),
             ((0, 0, .184), (.081, .081, .211))]
    for sign in (-1, 1):
        boxes.append(((.274*sign, .012, .65), (.062, .268, .033)))
        boxes.append(((.274*sign, -.078, .506), (.032, .069, .271)))
    for a in ANGLES:
        boxes.append(((.001*RADIUS*cos(a), .001*RADIUS*sin(a), .042), (.056, .056, .084)))
        for r, z in ((.103, .116), (.188, .101), (.269, .089)):
            boxes.append(((r*cos(a), r*sin(a), z), (.082, .081, .039)))
    boxes = [((x, y+.001*CENTRE_Y, z), size) for (x, y, z), size in boxes]
    return {"objects": [model(finishes())], "collider_boxes": boxes}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv, flat, _ = chair(low)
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
