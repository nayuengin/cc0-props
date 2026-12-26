"""Desk telephone with a cradled receiver, coiled flex and a twelve-key dial."""
from math import cos, dist, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object

PROP_META = {
    "id": "landline-office-phone", "category": "office", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "オフィスの固定電話", "name_en": "Office Desk Phone",
    "tags": ["オフィス", "事務所", "受付", "電話機", "固定電話", "受話器", "プッシュホン", "卓上",
             "office", "reception", "telephone", "landline", "phone", "desk", "handset"],
    "description_ja": "アイボリーの卓上電話です。青い液晶の下に12個のダイヤルボタンが並び、黒い受話器から本体の左側へカールコードが伸びています。",
    "description_en": "An ivory desk phone with a pale blue display, twelve raised dial keys and a black handset connected to the left side by a coiled cord.",
    "collider_mode": "boxes", "ao_samples": 640, "studio_backdrop": (.246, .249, .261),
    "closeup_targets": [
        ("Dial", (.037, -.016, .061), (.044, -.062, .083)),
        ("Display", (.037, .056, .076), (-.038, -.062, .102)),
        ("Cord", (-.083, -.072, .026), (-.052, -.069, .041)),
        ("Cradle", (-.063, -.038, .056), (-.088, .007, .019)),
    ],
    "cross_sections": [("Handset", "X", -.0546), ("Keypad", "X", .0364)],
}
SIZE = PROP_META["tex_res"]
HX = -54
KEY_X = (1, 37, 73)
KEY_Y = (-48, -23.5, -.5, 22.5)


def deck(y):
    return 58+.35*y


def telephone(low=False, cable_normals=None):
    points, faces, uv = [], [], []
    flat = set()
    steps = 1 if low else 2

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
            if axis == 0:
                a, b = b, z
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
            return ((y, z), (x, z), (x, y))[axis]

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

    def band(a, b, x, width, v0, v1, guide=None, skip=(), flats=(), mids=None):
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
            if mids and i in mids:
                m, mid = mids[i], (.5*(q+r), v0)
                patch((a[i], m, b[i]), [(q, v0), mid, (q, v1)], True)
                patch((m, b[j], b[i]), [mid, (r, v1), (q, v1)], True)
                patch((m, a[j], b[j]), [mid, (r, v0), (r, v1)], True)
            else:
                patch((a[i], a[j], b[j], b[i]), [(q, v0), (r, v0), (r, v1), (q, v1)], i in flats)


    def pitched(row):
        for i in row:
            x, y, offset = points[i]
            points[i] = (x, y, deck(y)+offset)
        return row

    # One wedge-shaped housing. Open the left side for the cord socket.
    levels = [(4, 5, 876), (1, 7, 881), (0, 11, 889),
              (0, -7, 996), (1.8, -2.3, 1005), (6, 0, 1013)]
    if low:
        levels.pop(1)
        levels.pop(-2)
    for j, (r, h, v) in enumerate(levels):
        row = rect(8.5, 9, 96.5-r, 83-r, 14-r, h, steps+1)
        if j == 0:
            bottom = row
            stride = len(bottom)//4
            halves = []
            for k in range(4):
                a, b = points[bottom[k*stride-1]], points[bottom[k*stride]]
                halves.append(add(tuple((x+y)*.5 for x, y in zip(a, b))))
            mids = {(k*stride-1) % len(row): m for k, m in enumerate(halves)}
        else:
            if h <= 0:
                pitched(row)
            last = len(row)-1
            open_side = h == -7
            if open_side:
                socket = [prev[0], prev[last], row[last], row[0]]
            band(prev, row, 12, 1000, level, v, bottom, (last,) if open_side else (),
                 range(steps+1, len(row), steps+2), mids if j == 1 else None)
        level, prev = v, row

    # Subdivide the top into sockets sharing their boundary edges.
    top = plane(218, 210, 2.16)
    grid = [pitched([add((x, y, 0)) for x in (-77, -20, 19, 55, 94)])
            for y in (-62, -35, -12, 11, 34, 79)]
    outline = grid[0]+[r[-1] for r in grid[1:-1]]+grid[-1][::-1]+[r[0] for r in grid[-2:0:-1]]
    bridge(row, outline, top)

    def cell(x, y):
        return grid[y][x:x+2]+grid[y+1][x:x+2][::-1]

    for j in (1, 2, 3):
        top(cell(0, j))
    for j, y in enumerate(KEY_Y):
        for k, x in enumerate(KEY_X):
            foot = pitched(rect(x, y, 14, 9.1, 4.9, 0, 1))
            bridge(cell(k+1, j), foot, top)
            key = plane(560+170*k, 74+109*j, 5, 2, x, y)
            if not low:
                wall = pitched(rect(x, y, 13.16, 8.26, 4.06, 4.48, 1))
                plate(foot, wall, key)
                foot = wall
            face = pitched(rect(x, y, 11.74, 6.84, 2.64, 5.76, 1))
            plate(foot, face, key)
            cap(face, (x, y, deck(y)+5.76), key)

    frame = pitched(rect(37, 56.5, 46, 19, 5, 0))
    bridge(grid[4][1:]+grid[5][:0:-1], frame, top)
    for inset, offset in ((1.4, .91), (3.4, -1.5)):
        glass = pitched(rect(37, 56.5, 46-inset, 19-inset, 5-inset, offset))
        plate(frame, glass, top)
        frame = glass
    cap(glass, (37, 56.5, deck(56.5)-1.5), top)

    # Split the underside at the four rubber bosses.
    under = plane(204, 563, 1.29, 2, 8.5, 9, True)
    centre = add((8.5, 9, 5))
    for k, (x, y) in enumerate(((-65, -53), (82, -53), (82, 71), (-65, 71))):
        sector = [halves[k]]+bottom[k*stride:(k+1)*stride]+[halves[(k+1) % 4], centre]
        n = 6 if low else 8
        pad = [add((x+10*cos(tau*i/n), y+10*sin(tau*i/n), 5)) for i in range(n)]
        sole = [add((x+8.12*cos(tau*i/n), y+8.12*sin(tau*i/n), 0)) for i in range(n)]
        bridge(sector, pad, under)
        # Give the rubber a separate island far enough inside the dark field
        # to avoid filtering housing colour onto the feet on either mesh.
        rubber = plane(44, 474+59*k, 2.02, 2, x, y, True)
        plate(pad, sole, rubber)
        cap(sole, (x, y, 0), rubber)

    # The receiver is lofted from the earpiece towards the mouthpiece.
    # Two short collars join openings in its underside to the dial deck.
    profile = [(78, 19, 92, 111), (75, 24, 89, 116),
               (68, 26, 86, 118), (44, 26, 78, 116), (33, 24, 82, 113),
               (4, 22.5, 79, 104), (-23, 24, 64, 89), (-38, 26, 49, 80),
               (-57, 26, 42, 69), (-63, 24, 41, 65), (-66, 20, 43, 60)]
    if low:
        profile = [profile[i] for i in (0, 2, 3, 4, 5, 7, 8, 10)]
    for j, (y, w, z0, z1) in enumerate(profile):
        ring = rect(HX, .5*(z0+z1), w, .5*(z1-z0), min(w-17, .42*(z1-z0)), y)
        for i in ring:
            x, z, t = points[i]
            points[i] = (x, t, z)
        v = 485+2.49*(78-y)
        if not j:
            cap(ring, (HX, y, .5*(z0+z1)), plane(96, 781, 3.73, 1, HX, 101.5, True))
        else:
            opening = y in (44, -57)
            band(prev, ring, 461, 550, level, v, guide,
                 (steps,) if opening else ())
            if opening:
                seat = [ring[steps], ring[steps+1], prev[steps+1], prev[steps]]
                collar = pitched([add((points[i][0], points[i][1], 0)) for i in seat])
                cell_y = 4 if y == 44 else 0
                bridge(cell(0, cell_y), collar, top)
                band(collar, seat, 17+189*(y == 44), 174, 701, 726, flats=range(4))
        if j == 0:
            guide = ring
        prev, level = ring, v
    mouth = ring

    # Parallel-transport the section of the flex around a quarter circle.
    # At both ends the outer wall shares a ring with its socket.
    path = [(HX, -66, 52), (HX, -70, 52), (HX, -76, 48), (HX, -80, 40)]
    count = 40 if low else 48
    turn = 24.4*pi/2
    for j in range(count+1):
        t = j/count
        run, spin = (39+turn)*t, pi+8*tau*t
        angle = max(0, min(pi/2, (run-19)/24.4))
        radius = 24.4+4.36*cos(spin)
        path.append((-73+max(0, 19-run)-radius*sin(angle),
                     -61.4+max(0, run-19-turn)-radius*cos(angle), 31-10*t+4.36*sin(spin)))
    path += [(-95.4, -36, 16), (-95, -30, 14.9), (-92, -26, 15), (-88, -26, 15)]
    n = 4 if low else 5
    direction = np.array([1., 0., 0.])
    start = len(points)
    for j, p in enumerate(path):
        axis = np.subtract(path[min(j+1, len(path)-1)], path[max(0, j-1)], dtype=float)
        axis /= np.linalg.norm(axis)
        if j:
            turn_axis = np.cross(tangent, axis)
            bend = np.cross(turn_axis, direction)
            direction += bend+np.cross(turn_axis, bend)/(1+np.dot(tangent, axis))
        tangent = axis
        up = np.cross(axis, direction)
        width = 3.03 if j in (0, 1, len(path)-1, len(path)-2) else 2.28
        ring = [add(tuple(p+width*(direction*cos(tau*i/n)+up*sin(tau*i/n)))) for i in range(n)]
        if cable_normals is not None:
            for i in ring:
                cable_normals[i] = tuple((points[i]-np.asarray(p))/width)
        if not j:
            bridge(mouth, ring, plane(293, 781, 3.76, 1, HX, 51.5), 1)
        else:
            band(prev, ring, 391, 46, 444+406*(j-1)/(len(path)-1), 444+406*j/(len(path)-1))
        prev = ring
    # Allow for the different section counts when fitting the cable
    # into the 210 x 184 footprint. Neither socket moves.
    for axis, edge, limit in ((0, -88, -105), (1, -74, -92)):
        scale = (limit-edge)/(min(p[axis] for p in points[start:])-edge)
        for i in range(start, len(points)):
            p = list(points[i])
            if p[axis] < edge:
                p[axis] = edge+scale*(p[axis]-edge)
                points[i] = tuple(p)
    bridge(socket, ring, plane(907, 984, 1.05, 0, 9, 0, True), 0)
    return points, faces, uv, flat

def resin_maps():
    rng = np.random.default_rng(38504)
    v, u = np.indices((SIZE, SIZE), dtype=np.float32)+.5
    grain = rng.random(u.shape, dtype=np.float32)-.5
    fleck = grain+.54*np.roll(grain, 1, 0)+.54*np.roll(grain, 1, 1)
    colour = np.array((.756, .683, .542), np.float32)*(1+.043*fleck[..., None])
    metal = np.zeros_like(u)
    rough = .386+.071*grain
    height = .078*grain+.018*fleck

    def finish(mask, tint, sheen, texture):
        colour[mask] = np.array(tint, np.float32)*(1+.071*fleck[mask, None])
        rough[mask] = sheen+.077*grain[mask]
        height[mask] = texture*fleck[mask]

    # Parting line at the shallow lower rim and the return beside the jack.
    line = np.exp(-((v-889)/1.32)**2)
    jack = (u > 820) & (v > 894)
    line[jack] = np.exp(-((v[jack]-972.45)/1.34)**2)
    colour *= 1-.49*line[..., None]
    height -= .268*line
    receiver = ((u > 450) & (v > 470) | (u < 383) & (v > 697)) & (v < 865)
    finish(receiver, (.034, .035, .042), .417, .091)
    hand = np.exp(-((u-831)/91)**2-((v-681)/94)**2)
    rough -= .104*hand
    cord = (u > 380) & (u < 447) & (v > 428) & (v < 863)
    finish(cord, (.023, .024, .028), .323, .06)
    finish((u>14) & (u<74) & (v>441) & (v<682), (.018, .019, .021), .671, .14)

    # The dipped lip borders the blue LCD. Segment strokes and the
    # printed legends on the dial use only locally constructed paths.
    def sdf(x, y, w, h, r):
        a, b = abs(x)-w+r, abs(y)-h+r
        return np.hypot(np.maximum(a, 0), np.maximum(b, 0))+np.minimum(np.maximum(a, b), 0)-r

    sx, sy = u-218-2.16*37, v-210-2.16*56.5
    glass = sdf(sx, sy, 92, 33.7, 4)
    pane = glass < .6
    border = np.exp(-((glass-1.9)/2.46)**2)
    colour *= 1-.69*border[..., None]
    finish(pane, (.255, .5, .626), .176, .004)
    colour[pane] *= (1-.0023*sy[pane, None]-.273*border[pane, None])

    def stroke(x, y, paths, radius):
        field = np.full_like(x, 100.)
        for path in paths:
            for (a, b), (c, d) in zip(path, path[1:]):
                t = np.clip(((x-a)*(c-a)+(y-b)*(d-b))/((c-a)**2+(d-b)**2), 0, 1)
                field = np.minimum(field, np.hypot(x-a-t*(c-a), y-b-t*(d-b)))
        return np.clip(.5+radius-field, 0, 1)

    bars = [((-6, 13), (6, 13)), ((8, 11), (8, 2)), ((8, -2), (8, -11)),
            ((6, -13), (-6, -13)), ((-8, -11), (-8, -2)), ((-8, 2), (-8, 11)),
            ((-6, 0), (6, 0))]
    region = np.s_[296:370, 202:396]
    x, y = sx[region], sy[region]
    readout = np.zeros_like(x)
    for dx, digits in ((-12, "12"), (12, "01643"), (44, "012345"), (68, "012345")):
        readout += stroke(x-dx, y, [bars[int(i)] for i in digits], 1.37)
    readout += (abs(x-28) < 1.7) & (abs(abs(y)-5) < 2.2)
    for i in range(4):
        readout += (abs(x+76-6*i) < 1.86) & (abs(y+10-2.1*i) < 3+2.1*i)
    colour[region] *= 1-.487*readout[..., None]

    oval = [(10*cos(tau*i/24), 16*sin(tau*i/24)) for i in range(25)]
    six = [(7, 15), (3, 16), (-3, 14), (-8, 8), (-10, 0), (-9, -10),
           (-5, -15), (2, -16), (8, -13), (10, -6), (8, 0), (2, 3), (-4, 2), (-9, -3)]
    symbols = [
        [[(-12, 6), (12, -6)], [(-12, -6), (12, 6)], [(0, -13), (0, 13)]],
        [oval],
        [[(-13, 5), (13, 5)], [(-13, -5), (13, -5)], [(-8, -15), (-3, 15)], [(3, -15), (8, 15)]],
        [[(-10, 16), (10, 16), (0, -5), (-3, -16)]],
        [[(9*cos(tau*i/16), b+8*sin(tau*i/16)) for i in range(17)] for b in (-8, 8)],
        [[(-x, -y) for x, y in six]],
        [[(6, -16), (6, 16), (-12, -5), (12, -5)]],
        [[(9, 16), (-7, 16), (-9, 2), (-2, 4), (5, 3), (10, -2), (10, -9),
          (6, -14), (1, -16), (-5, -15), (-10, -12)]],
        [six],
        [[(-6, 10), (2, 16), (2, -16)], [(-5, -16), (9, -16)]],
        [[(-10, 10), (-6, 15), (0, 16), (6, 15), (10, 10), (9, 4), (5, -1),
          (-10, -16), (10, -16)]],
        [[(-10, 12), (-5, 16), (4, 16), (9, 12), (9, 6), (5, 2), (-1, 1),
          (5, 0), (10, -5), (10, -10), (6, -15), (-2, -16), (-10, -13)]],
    ]
    for index, path in enumerate(symbols):
        j, k = divmod(index, 3)
        x, y = 560+170*k, 74+109*j
        region = np.s_[y-51:y+51, x-78:x+78]
        a, b = u[region]-x, v[region]-y
        rim = sdf(a, b, 70, 45.5, 24.5)
        shade = np.clip(.35*(rim+3.8), 0, 1)
        ink = stroke(a, b, path, 2.22)
        colour[region] *= (1.105-.846*shade-.995*ink+.006*fleck[region])[..., None]
        height[region] += .24*ink
        rough[region] -= .101*np.exp(-.00063*(a*a+b*b))
        # Reveal the dark perimeter of the recess on the housing too.
        a = u-218-2.16*KEY_X[k]
        b = v-210-2.16*KEY_Y[j]
        rim = sdf(a, b, 30.24, 19.656, 10.584)
        colour *= 1-.664*np.exp(-(rim/1.72)**2)[..., None]

    dy, dx = np.gradient(height)
    normal = np.stack((-dx, -dy, np.ones_like(u)), axis=-1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    return np.dstack((colour, metal)), np.dstack((.5+.5*normal, rough))


def resin():
    mat = bpy.data.materials.new("Ivory resin, LCD and graphite handset")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    normal = nt.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "UVMap"
    nt.links.new(normal.outputs[0], bsdf.inputs["Normal"])
    for pixels, channel, socket in zip(resin_maps(), ("Metallic", "Roughness"),
                                       (bsdf.inputs["Base Color"], normal.inputs["Color"])):
        image = bpy.data.images.new("Desk telephone "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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
    points, faces, _, _ = telephone(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Desk telephone", bm, mat, auto_smooth_deg=48)
    apply_all_modifiers(obj)
    return obj


def build():
    boxes = [((.0085, .009, .018), (.193, .166, .026))]
    for i in range(8):
        y = -63.625+20.75*i
        h = deck(y)-31
        boxes.append(((.0085, .001*y, .031+.0005*h), (.19, .02075, .001*h)))
    for x in (-.065, .082):
        for y in (-.053, .071):
            boxes.append(((x, y, .0025), (.016, .016, .005)))
    for y, z, h in ((-48, 55, 30), (-20, 71, 35), (8, 89, 26), (36, 94, 35), (64, 101, 34)):
        boxes.append(((-.054, .001*y, .001*z), (.046, .028, .001*h)))
    boxes.extend([((-.095, -.052, .021), (.014, .043, .018)),
                  ((-.066, -.083, .03), (.034, .014, .02)),
                  ((-.087, -.074, .025), (.014, .014, .017))])
    return {"objects": [model(resin())], "collider_boxes": boxes}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    cable = {}
    points, faces, uv, flat = telephone(low, cable)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    charts = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    normals = [tuple(c.vector) for c in mesh.corner_normals]
    for f in mesh.polygons:
        chart = charts[frozenset(f.vertices)]
        planar = frozenset(f.vertices) in flat
        for loop, vertex in zip(f.loop_indices, f.vertices):
            if planar:
                normals[loop] = tuple(f.normal)
            elif vertex in cable:
                normals[loop] = cable[vertex]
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
