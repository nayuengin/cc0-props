"""Two-hole desk punch with a raised U-shaped lever and a black chip tray."""
from math import cos, dist, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object

PROP_META = {
    "id": "two-hole-punch", "category": "office", "budget_tier": "small", "tex_res": 1024, "ao_samples": 768,
    "name_ja": "赤い二穴パンチ", "name_en": "Red Two-Hole Punch",
    "tags": ["オフィス", "事務所", "文具", "穴あけパンチ", "二穴パンチ", "書類", "卓上", "赤",
             "office", "stationery", "desk", "hole punch", "paper", "red"],
    "description_ja": "赤いコの字形のレバーを持ち上げた状態の二穴パンチです。8cm間隔で並ぶ2本の抜き刃の下に、紙を差し込む隙間があります。黒い台座の底は抜きくずの受け皿です。",
    "description_en": "A desk punch with a raised red U-shaped lever. Two steel cutters sit 8 cm apart above the paper slot and a black chip tray.",
    "collider_mode": "boxes", "ao_samples": 768, "studio_backdrop": (.364, .34, .309),
    "closeup_targets": [
        ("Punch", (-.04, -.012, .022), (-.022, -.041, -.004)),
        ("Rivet", (.055, -.015, .046), (.047, -.013, .016)),
        ("Support", (-.04, .011, .037), (.025, .047, .016)),
        ("Chip tray", (.051, -.037, .007), (.031, -.047, .019)),
    ],
    "cross_sections": [("Cutter", "X", .0404), ("Paper channel", "Y", -.0112)],
}
SIZE = PROP_META["tex_res"]
SLOPE = 39*pi/180
C, S = cos(SLOPE), sin(SLOPE)


def punch(low=False):
    points, faces, uv = [], [], []
    steps = 1 if low else 2

    def add(p):
        points.append(p)
        return len(points)-1

    def patch(f, coords):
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

    def plane(x, y, scale, axis=2, cx=0, cy=0, reverse=False):
        def project(i):
            a, b, z = points[i]
            if axis == 0:
                a, b = b, z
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

    def bridge(a, b, draw, axis=2):
        # Stitch the two perimeters from their closest pair. Select the
        # shortest diagonals among paths whose triangles all face outward.
        def xy(i):
            x, y, z = points[i]
            return (x, y) if axis == 2 else (y, z)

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

    def band(a, b, x, width, v0, v1, guide=None, skip=()):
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
            patch((a[i], a[j], b[j], b[i]), [(q, v0), (r, v0), (r, v1), (q, v1)])

    def inset(profile, radius):
        def normal(a, b):
            length = dist(a, b)
            return (a[1]-b[1])/length, (b[0]-a[0])/length

        for a, b, c in zip(profile[-1:]+profile[:-1], profile, profile[1:]+profile[:1]):
            u, v = normal(a, b), normal(b, c)
            scale = radius/(1+u[0]*v[0]+u[1]*v[1])
            yield b[0]+scale*(u[0]+v[0]), b[1]+scale*(u[1]+v[1])

    def fill(row, draw):
        # Remove short ears first, keeping all the edge subdivisions.
        def cross(i, j, k):
            x, z, _ = points[i]
            u, v, _ = points[j]
            a, b, _ = points[k]
            return (u-x)*(b-z)-(v-z)*(a-x)

        ids = row[:]
        while len(ids) > 3:
            candidates = []
            for i, j, k in zip(ids[-1:]+ids[:-1], ids, ids[1:]+ids[:1]):
                if cross(i, j, k) <= 1e-6:
                    continue
                if all(min(cross(i, j, q), cross(j, k, q), cross(k, i, q)) < -1e-6
                       for q in ids if q not in (i, j, k)):
                    candidates.append((dist(points[i], points[k]), (i, j, k)))
            _, face = min(candidates)
            draw(face)
            ids.remove(face[1])
        draw(tuple(ids))

    # Lower tray, recessed parting line and a rounded steel deck.
    skirt = [(1.62, 0, 360), (0, 1.55, 366), (0, 6.33, 380), (.86, 7.04, 384),
             (.35, 7.7, 388), (.35, 13.4, 402), (1.07, 14.89, 406), (2.43, 15.5, 411)]
    if low:
        skirt = [skirt[i] for i in (0, 1, 2, 3, 4, 5, 7)]
    for j, (shrink, h, v) in enumerate(skirt):
        row = rect(0, 0, 67.5-shrink, 38-shrink, 7-shrink, h, n=2 if low else 3)
        # Subdivide the four straight edges for the four mounting sites.
        stride = len(row)//4
        for i in range(len(row), 0, -stride):
            a, b = points[row[i-1]], points[row[i % len(row)]]
            row.insert(i, add(tuple(.5*(p+q) for p, q in zip(a, b))))
        if j:
            band(prev, row, 12, 1000, level, v, bottom)
        else:
            bottom = row
            cap(row, (0, 0, h), plane(764, 265, 2.25, reverse=True))
        prev, level = row, v
    deck = plane(245, 247, 2.75)
    centre = add((0, 0, h))
    stride = len(row)//4
    quarters = []
    for i in range(4):
        start = i*stride
        quarters.append([row[start-1]]+row[start:start+stride]+[centre])

    # An uninterrupted space below the deck connects both die openings.
    circuit = [(-62, -32), (0, -32), (62, -32), (62, 32), (0, 32), (-62, 32)]
    floor = [add((x, y, 1.65)) for x, y in circuit]
    ceiling = [add((x, y, 9.6)) for x, y in circuit]
    cap(floor, (0, 0, 1.65), plane(518, 194, 1.1))
    band(ceiling, floor, 440, 156, 328, 341)
    bays = [[ceiling[i] for i in indices] for indices in ((0, 1, 4, 5), (1, 2, 3, 4))]

    # A moulded lever rises to the rear. Its front is open between
    # the punches and the two outside walls carry riveted pin heads.
    def arc(x, y, r, start, stop, n):
        return [(x+r*cos((start+(stop-start)*i/n)*pi/2), y+r*sin((start+(stop-start)*i/n)*pi/2))
                for i in range(n+1)]

    half = [(0, 10)]+arc(18, 3.5, 6.5, 1, 0, steps+1)+[(24.5, 0)]
    half += arc(30.5, -22, 6, 2, 3, steps+1)+arc(49.5, -22, 6, 3, 4, steps+1)
    half += [(55.5, 0)]+arc(40, 24.5, 15.5, 0, 1, 2*steps+1)+[(18, 40), (0, 40)]
    outline = half+[(-x, t) for x, t in half[-2:0:-1]]
    levels = [(0, 3.6, 78), (1.12, 1.02, 86), (4.11, 0, 93),
              (16, 0, 121), (18.84, .82, 128), (20.83, 2.91, 135), (21.6, 5.08, 141)]
    if low:
        levels = [levels[i] for i in (0, 2, 3, 5, 6)]
    origin = 86-max((40-r)*S+h*C for h, r, _ in levels)
    outside = half.index((55.5, 0))
    inside = half.index((24.5, 0))
    total = len(outline)
    edges = []
    for j, (h, r, v) in enumerate(levels):
        row = [add((x, C*t-S*h, origin+S*t+C*h)) for x, t in inset(outline, r)]
        if j:
            skip = (outside-1, total-outside) if h == 16 else ()
            band(prev, row, 12, 1000, level, v, underside, skip)
            if skip:
                for sign in (-1, 1):
                    a, b = sign*(outside-1), sign*outside
                    edges.append([prev[a], prev[b], row[b], row[a]])
        else:
            underside = row
        prev, level = row, v
    fill(row, plane(244, 579, 3.65, 2, 0, -10))
    under = plane(753, 573, 3.62, 2, 0, 2, True)
    for k, sign in enumerate((-1, 1)):
        # Each pin lies in a recess cut into the cheek of the lever.
        y0, z0 = -11*C-10*S, origin-11*S+10*C
        face = plane(163+395*k, 39, 2.44, 0, y0, z0, not k)
        pin = plane(790+125*k, 39, 6.12, 0, y0, z0, not k)
        n = 8 if low else 16
        profile = [(4.94, 55.5), (4.36, 54.99), (4.09, 56.62), (3.4, 57.24)]
        if low:
            profile.pop(1)
        for j, (r, d) in enumerate(profile):
            circle = [add((sign*d, y0+r*cos(tau*i/n), z0+r*sin(tau*i/n))) for i in range(n)]
            if j:
                plate(prev, circle, pin)
            else:
                bridge(edges[k], circle, face, 0)
            prev = circle
        cap(circle, (sign*57.39, y0, z0), pin)

        # Divide each half of the underside into two mounting faces and
        # the centre of the bridge, keeping a shared edge at each joint.
        side = [underside[sign*i] for i in range(len(half))]
        front = side[inside:outside+1]
        rear = side[1:inside+1]+side[outside:-1]
        inside_face = [side[0], side[1], side[-2], side[-1]]
        if not k:
            front.reverse()
            rear.reverse()
            inside_face.reverse()
        under(inside_face)
        x = 40*sign

        # The rear strut runs through to the inclined mounting plane.
        # This leaves an open paper path below the suspended cutting edge.
        post = rect(x, 10, 9.4, 6.8, 2.75, 15.5)
        bridge(quarters[3-k], post, deck)
        foot = rect(x, 10, 8.23, 5.63, 1.58, 17.8)
        support = rect(x, 10, 8.23, 5.63, 1.58, 0)
        for i in support:
            a, b, _ = points[i]
            points[i] = (a, b, origin+S*b/C)
        bridge(rear, support, under)
        band(post, foot, 12+235*k, 213, 711, 722, post)
        band(foot, support, 12+235*k, 213, 722, 842, post)

        n = 10 if low else 15

        def cylinder(radius, height, slope=0):
            ring = []
            for i in range(n):
                angle = tau*i/n
                y = -11+radius*sin(angle)
                ring.append(add((x+radius*cos(angle), y, height+slope*y)))
            return ring

        # Steel die with a recessed throat in the chip tray.
        top = plane(116+222*k, 932, 7.46, 2, x, -11)
        die = cylinder(9.71, 15.5)
        bridge(quarters[k], die, deck)
        prev = die
        for r, z in ((9, 18.66), (4.55, 18.66), (3.91, 9.6)):
            ring = cylinder(r, z)
            plate(prev, ring, top)
            prev = ring
        bridge(bays[k], ring, plane(518, 278, 1.1, reverse=True))

        # The hollow-ground punch sits directly over its receiver.
        nib = plane(603+241*k, 784, 8.36, 2, x, -11, True)
        rim = cylinder(7.31, 25.85)
        stem = cylinder(7.31, origin, S/C)
        bridge(front, stem, under)
        band(rim, stem, 513+243*k, 221, 878, 996)
        prev = rim
        cutter = [(6.54, 25.15), (3.32, 25.15), (2.96, 22.96), (2.17, 23.88)]
        for r, z in cutter[1 if low else 0:]:
            ring = cylinder(r, z)
            plate(prev, ring, nib)
            prev = ring
        cap(ring, (x, -11, 24.52), nib)
    return points, faces, uv


def lacquer_maps():
    rng = np.random.default_rng(26794)
    v, u = np.indices((SIZE, SIZE), dtype=np.float32)+.5
    noise = rng.random(u.shape, dtype=np.float32)-.5
    fleck = noise+np.roll(noise, 1, 0)+np.roll(noise, 1, 1)
    colour = np.array((.401, .027, .041), np.float32)*(1+.041*fleck[..., None])
    metal = np.full_like(u, .096)
    # Slightly smoother in the hand rest across the raised end.
    palm = np.exp(-((u-244)/152)**2-((v-636)/41)**2)
    rough = .281+.044*noise-.06*palm
    height = .031*noise+.014*fleck

    # Powder-coated chip tray and deck. A narrow, darker return marks
    # the top of the tray where it meets the pressed metal base.
    base = (v >= 146) & (v < 423)
    line = np.exp(-((v-384)/2.73)**2)
    finish = 1+.067*fleck-.61*line
    colour[base] = np.array((.047, .046, .053), np.float32)*finish[base, None]
    metal[base] = .177
    rough[base] = .414+.057*noise[base]+.096*line[base]
    height[base] = .093*noise[base]-.106*line[base]

    # Darkened steel uprights, circular tool marks on the die inserts,
    # the relieved tips of the punches and the end faces of the pins.
    strut = (u < 466) & (v > 702) & (v < 849)
    colour[strut] = np.array((.143, .138, .145), np.float32)*(1+.051*fleck[strut, None])
    metal[strut] = .612
    rough[strut] = .336+.055*noise[strut]
    rivet = (v < 73) & (u > 675)
    die = (u < 465) & (v >= 849)
    tip = (u > 465) & (v >= 702) & (v < 860)
    steel = rivet | die | ((v > 702) & (u >= 465))
    radius = np.hypot((u-5) % 222-111, v-932)
    radius[tip] = np.hypot((u[tip]-482.5) % 241-120.5, v[tip]-784)
    radius[rivet] = np.hypot((u[rivet]-727.5) % 125-62.5, v[rivet]-39)
    brush = np.where(rivet | die | tip, np.sin(radius*2.154),
                     np.sin(v*1.747+.016*u)+.57*np.cos(2.66*v-.011*u))
    tool = .042*brush+.043*noise
    recess = .44*rivet*np.exp(-((radius-27)/2.6)**2)
    recess += .91*die*np.clip((35-radius)/5.5, 0, 1)
    recess += .6*tip*np.clip((24-radius)/4, 0, 1)
    colour[steel] = np.array((.657, .652, .633), np.float32)*(1+tool[steel, None]-recess[steel, None])
    metal[steel] = .878
    rough[steel] = .287+.68*tool[steel]+.249*recess[steel]
    height[steel] = .019*brush[steel]+.016*noise[steel]
    dy, dx = np.gradient(height)
    normal = np.stack((-dx, -dy, np.ones_like(u)), axis=-1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    return np.dstack((colour, metal)), np.dstack((.5+.5*normal, rough))


def lacquer():
    mat = bpy.data.materials.new("Cherry red enamel and turned steel")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    normal = nt.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "UVMap"
    nt.links.new(normal.outputs[0], bsdf.inputs["Normal"])
    for pixels, channel, socket in zip(lacquer_maps(), ("Metallic", "Roughness"),
                                       (bsdf.inputs["Base Color"], normal.inputs["Color"])):
        image = bpy.data.images.new("Hole punch "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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


def handle(mat, low=False):
    points, faces, _ = punch(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Hole punch", bm, mat, auto_smooth_deg=48)
    apply_all_modifiers(obj)
    return obj


def build():
    boxes = [((0, 0, .00775), (.135, .076, .0155)),
             ((0, .012, .073), (.103, .018, .026)),
             ((0, .0245, .068), (.099, .011, .018))]
    for s in (-1, 1):
        x = .04*s
        boxes.extend([((x, -.011, .017), (.018, .018, .003)),
                      ((x, -.011, .031), (.014, .014, .014)),
                      ((x, .01, .03475), (.016, .0115, .0385)),
                      ((x, -.0225, .041), (.029, .021, .02)),
                      ((x, -.0075, .0505), (.031, .018, .024)),
                      ((x, .006, .062), (.031, .016, .023))])
    return {"objects": [handle(lacquer())], "collider_boxes": boxes}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv = punch(low)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    charts = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    normals = [tuple(c.vector) for c in mesh.corner_normals]
    for f in mesh.polygons:
        chart = charts[frozenset(f.vertices)]
        x, y, z = points[f.vertices[0]]
        flat = ((abs(f.normal.x) > .999999 and round(abs(x), 3) in (24.5, 31.77, 48.23, 55.5, 67.15, 67.5))
                or (abs(f.normal.y) > .999999 and round(abs(y), 3) in (4.37, 15.63, 37.65, 38))
                or (abs(f.normal.z) > .999999 and round(z, 3) in (0, 1.65, 9.6, 15.5, 18.66, 25.15))
                or abs(C*f.normal.z-S*f.normal.y) > .999999
                or abs(C*f.normal.y+S*f.normal.z) > .999999)
        for loop, vertex in zip(f.loop_indices, f.vertices):
            if flat:
                normals[loop] = tuple(f.normal)
            for layer in mesh.uv_layers:
                layer.data[loop].uv = chart[vertex]
    mesh.normals_split_custom_set(normals)
    mesh.update()


def layout_lod1_uv0(lod1_objs):
    target = lod1_objs[0]
    reduced = handle(target.data.materials[0], low=True)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, low=True)
