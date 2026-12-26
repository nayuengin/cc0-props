"""Maple clock with integral hands, raised copper indices and a recessed hanger."""
from math import acos, asin, atan2, ceil, cos, dist, pi, sin, sqrt, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object

PROP_META = {
    "id": "wall-clock-office", "category": "office", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "カエデの掛け時計", "name_en": "Maple Wall Clock",
    "tags": ["オフィス", "会議室", "時計", "掛け時計", "壁掛け", "アナログ時計", "木目", "カエデ", "銅",
             "office", "meeting room", "wall clock", "analog clock", "maple", "wood grain", "copper"],
    "description_ja": "カエデの木目に銅色の目盛と赤い秒針が映える直径30cmの掛け時計です。針は10時8分35秒で固定。背面に壁掛け用の穴と4本のねじがあります。",
    "description_en": "A 30 cm maple clock with copper indices and a red second hand. The three hands are fixed at 10:08:35. A keyhole hanger and four screws are set into the black back plate.",
    "collider_mode": "grounded_convex", "studio_backdrop": (.305, .315, .331),
    "closeup_targets": [
        ("Three hands and spindle", (0, -.018, .15), (.056, -.088, .032)),
        ("Copper index and rim", (.116, -.012, .15), (-.02, -.077, .035)),
        ("Hanger recess", (0, .024, .249), (.012, .079, .024)),
        ("Back plate screw", (.092, .024, .228), (.023, .061, -.015)),
        ("Foot of the rim", (0, 0, .003), (-.041, -.091, -.042)),
    ],
    "cross_sections": [("Hanger", "X", .001), ("Hand clearances", "Z", .15)],
}
SIZE = PROP_META["tex_res"]
# The rim follows a rounded profile from the wall towards the viewer.
RIM = [
    (147, -24, 14), (149.18, -23.16, 18), (150, -21, 22),
    (150, 21, 91), (149.18, 23.16, 95), (147, 24, 99),
    (141.12, 24, 109), (138.96, 23.14, 113), (138.1, 21, 117), (138.1, 9.5, 136),
]
SPINDLE = [(10, 9.5), (10, 11.6), (10, 14.3), (10, 15.35), (10, 17.65), (10, 18.7),
           (10, 20.05), (8.8, 21), (4.1, 21), (4.1, 22.1), (3.65, 22.55)]
SECONDS = 10*3600+8*60+35
# Seconds per revolution, root half-width, tip half-width, hand length.
HANDS = [(43200, 4.65, 4.2, 82), (3600, 3.24, 3.12, 116), (60, 1.08, .91, 98)]


def clock(low=False):
    # Local coordinates are right, up and depth from the centre in millimetres.
    points, faces, uv = [], [], []

    def add(x, y, z):
        points.append((x, y, z))
        return len(points)-1

    def patch(f, coords):
        faces.append(f)
        uv.append([(u/SIZE, v/SIZE) for u, v in coords])

    def plane(f, x=316, y=458, scale=2.18, back=False, cx=0, cy=0):
        if back:
            f = f[::-1]
        patch(f, [(x+scale*(points[i][0]-cx), y+(-scale if back else scale)*(points[i][1]-cy)) for i in f])

    def strip(a, b, x, width, v0, v1, skip=None, closed=True, guide=None):
        length = [0]
        count = len(a) if closed else len(a)-1
        path = guide if guide is not None else [points[i] for i in a]
        for k in range(count):
            length.append(length[-1]+dist(path[k], path[(k+1) % len(a)]))
        for k in range(count):
            if k != skip:
                j = (k+1) % len(a)
                u, w = [x+width*s/length[-1] for s in length[k:k+2]]
                patch((a[k], a[j], b[j], b[k]), [(u, v0), (w, v0), (w, v1), (u, v1)])

    def bridge(outer, inner, cx, cy, back=True):
        # Advance either loop at the bisector of each edge's angular interval.
        def angle(i):
            return atan2(points[i][1]-cy, points[i][0]-cx) % tau

        a, b = sorted(outer, key=angle), sorted(inner, key=angle)
        events = []
        for side, row in enumerate((a, b)):
            for i in range(len(row)):
                x, y = angle(row[i-1]), angle(row[i])
                events.append(((x+(y-x) % tau/2) % tau, side, i))
        events.sort()
        i, k = [next(j for _, s, j in reversed(events) if s == side) for side in range(2)]
        for _, side, j in events:
            if side:
                f, k = (a[i], b[j], b[k]), j
            else:
                f, i = (a[i], a[j], b[k]), j
            if back:
                plane(f, 818, 351, 1.31, True)
            else:
                plane(f)

    # Replace the bottom arc with a 31 mm chord. Keep its position in both meshes.
    n = 36 if low else 48
    foot = .104
    angles = [tau*i/n-pi/2 for i in range(n)]
    angles[1], angles[-1] = -pi/2+foot, 3*pi/2-foot
    for j, (r, d, v) in enumerate(RIM):
        row = [add(r*cos(a), -r*cos(foot) if k in (1, n-1) else r*sin(a), d)
               for k, a in enumerate(angles) if k]
        if j == 0:
            rear = row
        else:
            strip(prev, row, 12, 1000, RIM[j-1][2], v)
        prev = row
    bezel = row

    def span(ring, k, j):
        return [ring[i % len(ring)] for i in range(k-1, j+(len(ring) if j < k else 0))]

    # Partition the rear plate around four countersunk screws and the hanging slot.
    centre = add(0, 0, -24)
    cuts = [n-1, n//4, round(.42*n), round(.58*n), 3*n//4, n-1]
    segments = [span(rear, i, j)+[centre] for i, j in zip(cuts, cuts[1:])]
    slot = segments.pop(2)
    for k, (sector, (x, y)) in enumerate(zip(segments, [(92, -78), (92, 78), (-92, 78), (-92, -78)])):
        s = 6 if low else 8
        for i, (r, d) in enumerate([(5.92, -24), (5.04, -23.03), (4.22, -23.95)]):
            row = [add(x+r*cos(tau*j/s), y+r*sin(tau*j/s), d) for j in range(s)]
            if not i:
                bridge(sector, row, x, y)
            else:
                for j in range(s):
                    plane((prev[j-1], prev[j], row[j], row[j-1]), 670+94*k, 694, 6.32, True, x, y)
            prev = row
        pole = add(x, y, -23.95)
        for j in range(s):
            plane((row[j-1], row[j], pole), 670+94*k, 694, 6.32, True, x, y)

    # The opening admits a screw head through its large end. Behind the narrower
    # stem the cavity widens again, leaving a 3.5 mm thick retaining lip.
    count = 4 if low else 6
    radius, neck, hang_y = 11.68, 4.78, 93
    turn = acos(neck/radius)
    arc = [pi-turn+(pi+2*turn)*j/(2*count) for j in range(2*count+1)]
    outline = [(radius*cos(t), radius*sin(t)) for t in arc]
    outline.extend((neck*cos(pi*j/count), 19+neck*sin(pi*j/count)) for j in range(count+1))
    wall = []
    for x, y in outline:
        a = atan2(y, x)
        r = 8.5*sin(a)+sqrt(22.4**2-(8.5*cos(a))**2)
        wall.append((r*cos(a), r*sin(a)))
    for i, (outline_xy, d) in enumerate([(outline, -24), (outline, -20.5), (wall, -20.5), (wall, -7.65)]):
        row = [add(x, hang_y+y, d) for x, y in outline_xy]
        if i == 0:
            bridge(slot, row, 0, hang_y)
        else:
            strip(row, prev, 636, 286, [0, 600, 579, 556][i], [0, 610, 600, 579][i], guide=wall)
        prev = row
    pole = add(0, hang_y+8.5, -7.65)
    for i in range(len(row)):
        plane((row[i-1], row[i], pole), 971, 583, 1.2, True, 0, hang_y+8.5)

    # Build the twelve copper indices directly out of the wooden dial.
    limits = [int((k+.5)*n/12+.5) for k in range(12)]
    inner = [add(65*cos(angles[j]), 65*sin(angles[j]), 9.5) for j in limits]
    for k in range(12):
        t = k*pi/6-pi/2
        arc = span(bezel, limits[k-1], limits[k])
        x = 16+83*k
        for j, (w, r, s, d) in enumerate([(2.6, 101, 124, 9.5), (2.6, 101, 124, 11), (2.05, 101.55, 123.45, 11.55)]):
            corners = [(r, -w), (s, -w), (s, w), (r, w)]
            row = [add(a*cos(t)-b*sin(t), a*sin(t)+b*cos(t), d) for a, b in corners]
            if not j:
                plane((inner[k-1], arc[0], row[1], row[0]))
                plane((arc[-1], inner[k], row[3], row[2]))
                plane((inner[k], inner[k-1], row[0], row[3]))
                mid = len(arc)//2
                for i in range(len(arc)-1):
                    plane((arc[i], arc[i+1], row[1 if i < mid else 2]))
                plane((arc[mid], row[2], row[1]))
            elif j == 1:
                strip(prev, row, x, 70, 782, 788)
            else:
                strip(prev, row, x, 70, 788, 791)
            prev = row
        patch(row, [(x+4+(a-101)*2.62, 811+b*2.62) for a, b in corners])

    # Position each hand at its exact time. Its root replaces a side face of
    # the spindle so all three hands share welded edges with the central boss.
    bearings = []
    for period, half, _, _ in HANDS:
        t = (pi/2-tau*(SECONDS % period)/period) % tau
        h = asin(half/10)
        bearings.append((t-h, t+h))
    directions = []
    ordered = sorted(bearings)
    for j, (a, b) in enumerate(ordered):
        directions.append(a)
        gap = (ordered[(j+1) % 3][0]-b) % tau
        count = ceil(gap/(.79 if low else .56))
        directions.extend(b+i*gap/count for i in range(count))

    def hand(k, i, bottom, top):
        a, b = bearings[k]
        _, _, w, reach = HANDS[k]
        t = (a+b)/2
        cut = min(.93, w*.66)
        edge = [(reach-cut, -w), (reach, -w+cut), (reach, w-cut), (reach-cut, w)]
        x = 14+333*k
        rows = []
        for j, ring in enumerate((bottom, top)):
            d = points[ring[i]][2]
            tip = [add(u*cos(t)-v*sin(t), u*sin(t)+v*cos(t), d) for u, v in edge]
            path = [ring[i], *tip, ring[(i+1) % len(ring)]]
            rows.append(path)

            def planar(indices):
                f = [path[p] for p in (indices if j else indices[::-1])]
                coords = []
                for vertex in f:
                    u, v, _ = points[vertex]
                    coords.append((x+2.39*(u*cos(t)+v*sin(t)),
                                   855+36*j+(1 if j else -1)*2.39*(v*cos(t)-u*sin(t))))
                patch(f, coords)

            planar((0, 1, 4, 5))
            planar((1, 2, 3, 4))
        strip(*rows, x, 311, 921, 931, closed=False)

    for j, (r, d) in enumerate(SPINDLE):
        row = [add(r*cos(t), r*sin(t), d) for t in directions]
        if not j:
            bridge(inner, row, 0, 0, False)
        elif j <= 8:
            skip = None
            if j in (2, 4, 6):
                k = j//2-1
                skip = directions.index(bearings[k][0])
                hand(k, skip, prev, row)
            strip(prev, row, 16, 343, 954+6*(j-1), 954+6*j, skip=skip)
        else:
            strip(prev, row, 717, 192, 954+22*(j-9), 954+22*(j-8))
        prev = row
    pole = add(0, 0, d)
    for j in range(len(row)):
        plane((row[j-1], row[j], pole), 964, 978, 7)

    height = 150*cos(foot)
    return [(x, -d, y+height) for x, y, d in points], faces, uv


def maple_maps():
    v, u = np.indices((SIZE, SIZE), np.float32)+.5
    grain = np.random.default_rng(124).standard_normal(v.shape, dtype=np.float32)

    # A fine, near-straight cut across the face, curling into the turned rim.
    angle = (u-12)*(tau/1000)
    curl = np.where(v < 147,
                    2*np.sin(3*angle+v*.032)+1.19*np.cos(7*angle-v*.047)+.51*np.sin(11*angle),
                    .57*np.sin(angle*2+v*.026)+.24*np.sin(5*angle-v*.012))
    figure = v*.51+curl+.64*np.cos(.131*v+.24*curl)+2.9*np.sin(.045*v)
    fibre = .63*np.sin(figure)+.37*np.sin(2.33*figure+.09*curl)
    lines = np.maximum(0, np.sin(1.49*figure+.15*fibre))**6
    shade = .045*fibre-.092*lines+.023*np.cos(figure*.27)+.012*grain
    tint = np.array([.786, .513, .269], np.float32)
    colour = tint*(1+shade[..., None]*np.array([.61, 1, 1.37], np.float32))
    metal = np.zeros_like(v)
    rough = .377+.027*lines+.009*grain
    height = .021*fibre-.064*lines+.008*grain
    colour[v < 147] *= [1, .929, .858]
    rough[v < 147] -= .057

    # A relief line at the junction between the black plate and the wood.
    radius = np.hypot(u-818, v-351)/1.31
    plate = (u > 621) & (v > 147) & (v < 551)
    black = plate & (radius <= 139.3)
    colour[black] = np.array([.0264, .0262, .0286], np.float32)*(1+.079*grain[black, None])
    rough[black] = .64+.018*grain[black]
    height[black] = .027*grain[black]
    line = np.exp(-((radius-139.3)/.87)**2)
    colour[plate] *= 1-.64*line[plate, None]
    height[plate] -= .436*line[plate]
    hanger = (u > 621) & (v >= 551) & (v < 634)
    colour[hanger] = (.0062, .0068, .0073)
    rough[hanger] = .69
    height[hanger] = .019*grain[hanger]

    # Each screw receives its own cross recess, rotated independently.
    for i, t in enumerate((.19, -.48, .69, .86)):
        tile = np.s_[648:740, 624+94*i:716+94*i]
        x, y = (u[tile]-(670+94*i))/6.32, (v[tile]-694)/6.32
        a, b = abs(x*cos(t)-y*sin(t)), abs(x*sin(t)+y*cos(t))
        head = np.clip(.5+6*(4.51-np.hypot(x, y)), 0, 1)
        slot = np.clip(.5-5*np.maximum(np.minimum(a, b)-.61, np.maximum(a, b)-2.93), 0, 1)
        shine = head*(1-.935*slot)
        colour[tile] = .013+np.array([.453, .423, .374], np.float32)*shine[..., None]
        rough[tile] = .55-.259*shine
        metal[tile] = .74*head
        height[tile] = -.846*slot+.008*grain[tile]

    copper = (v >= 771) & (v < 830)
    brushed = 1+.028*grain+.03*np.cos(2.12*v)
    colour[copper] = np.array([.636, .223, .074], np.float32)*brushed[copper, None]
    metal[copper] = .647
    rough[copper] = .341+.017*grain[copper]
    height[copper] = .012*grain[copper]
    hands = v >= 830
    red = hands & (u > 669)
    colour[hands] = (.0092, .011, .0132)
    colour[red] = (.653, .0193, .0097)
    metal[hands] = .13
    rough[hands] = .318+.009*grain[hands]
    rough[red] -= .047
    height[hands] = .004*grain[hands]
    dy, dx = np.gradient(height)
    normal = np.stack((-dx, -dy, np.ones_like(dx)), axis=-1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    return np.dstack((colour, metal)), np.dstack((.5+.5*normal, rough))


def maple():
    mat = bpy.data.materials.new("Maple, copper and enamel")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    normal = nt.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "UVMap"
    nt.links.new(normal.outputs[0], bsdf.inputs["Normal"])
    for pixels, channel, socket in zip(maple_maps(), ("Metallic", "Roughness"),
                                       (bsdf.inputs["Base Color"], normal.inputs["Color"])):
        image = bpy.data.images.new("Wall Clock "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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


def timepiece(mat, low=False):
    points, faces, _ = clock(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Wall Clock", bm, mat, auto_smooth_deg=53)
    apply_all_modifiers(obj)
    return obj


def build():
    return {"objects": [timepiece(maple())]}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv = clock(low)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    charts = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    for f in mesh.polygons:
        chart = charts[frozenset(f.vertices)]
        for loop, vertex in zip(f.loop_indices, f.vertices):
            for layer in mesh.uv_layers:
                layer.data[loop].uv = chart[vertex]


def layout_lod1_uv0(lod1_objs):
    target = lod1_objs[0]
    reduced = timepiece(target.data.materials[0], low=True)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, low=True)
