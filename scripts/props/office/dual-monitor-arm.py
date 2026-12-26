"""Two articulated monitor brackets on a screw-operated desk clamp."""
from math import cos, dist, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object

PROP_META = {
    "id": "dual-monitor-arm", "category": "office", "budget_tier": "furniture", "tex_res": 2048,
    "name_ja": "2画面用モニターアーム", "name_en": "Dual Monitor Arm",
    "tags": ["オフィス", "モニターアーム", "デュアルモニター", "ディスプレイ", "取付金具", "クランプ",
             "office", "dual monitor", "display mount", "desk clamp", "bracket"],
    "description_ja": "黒い支柱から銀色のアームが左右に伸びる、クランプ式のモニター金具です。両端の取付板には、75mmと100mmの間隔でねじ穴が並びます。",
    "description_en": "Two silver arms on a black post with a screw clamp for a 27 mm desktop. Both mounting plates have 75 mm and 100 mm hole patterns.",
    "collider_mode": "boxes", "ao_samples": 512, "studio_backdrop": (.265, .253, .244),
    "closeup_targets": [
        ("Plate", (.38, -.105, .386), (.092, -.181, .09)),
        ("Wrist", (-.37, -.052, .38), (-.14, .167, .101)),
        ("Clamp", (0, .052, .068), (.238, -.066, .055)),
        ("Elbow", (.19, -.012, .27), (.079, -.187, .114)),
    ],
    "cross_sections": [("Screw", "X", .002), ("Wrist", "X", .38)],
}
SIZE = PROP_META["tex_res"]
CENTRE_Y = 52  # Rear of clamp at +66, face of mounting plate at -170.


def bracket(low=False):
    points, faces, charts, flat = [], [], [], set()
    steps = 1 if low else 3

    def add(p):
        points.append(p)
        return len(points)-1

    def tile(kind, width, height):
        width, height = round(1.2*width), round(1.2*height)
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
                level = any(all(points[p][axis] == points[a[i]][axis] for p in (a[j], b[i], b[j]))
                            for axis in range(3))
                draw((a[i], a[j], b[j], b[i]), [(q, v), (r, v), (r, t), (q, t)], i in plane or level)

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

    sides = 8 if low else 20

    def circle(radius, z, x=0, y=0, n=sides):
        return [add((x+radius*cos(i*tau/n), y+radius*sin(i*tau/n), z)) for i in range(n)]

    def block(w, d, r, z, y=0):
        return [add((u, v, z)) for u, v in rectangle(0, y, w, d, r)]

    # The spindle runs through the lower jaw. A 27 mm desktop fits between
    # the top of the pressure disc at 88 and the rubber pad at 115.
    # Long T-handle below the screw. Its broad underside also supports the
    # bracket on a shelf when it is not attached to a desk.
    knob = [block(*spec) for spec in ((19, 61, 16, 0), (22, 64, 18, 3),
                                      (22, 64, 18, 14), (19, 61, 16, 18))]
    panel(knob[0][::-1], down, "frame", 58, 162, centre=(0, 0, 0))
    band(knob[:2], "frame", 341, 17)
    band(knob[1:3], "grip", 356, 21)
    band(knob[2:], "frame", 339, 18)
    boss = [circle(15, 18), circle(12, 21), circle(7, 21)]
    panel(knob[-1], up, "frame", 58, 162, boss[0])
    band(boss, "post", 131, 18)

    def spindle(first, z):
        rings = [first]+[circle(*spec) for spec in ((7, z+2), (7.5, z+4), (7.5, z+16),
                                                      (7, z+18), (7, z+20))]
        band(rings[:3], "steel", 72, 20)
        band(rings[2:4], "screw", 74, 31)
        band(rings[3:], "steel", 72, 20)
        return rings[-1]

    def jaw(w, d, r, z, y, cut):
        row = block(w, d, r, z, y)
        i = 2*steps+2
        row.insert(i, add((w, cut, z)))
        row.append(add((-w, cut, z)))
        return row

    foot = [jaw(*spec, 17, 36) for spec in ((33, 44, 7, 41), (36, 47, 10, 44),
                                            (36, 47, 10, 55), (34, 45, 8, 57))]
    panel(foot[0][::-1], down, "frame", 116, 142, spindle(boss[-1], 21)[::-1])
    band(foot, "frame", 388, 33, guide=1)
    split = 2*steps+3
    lead = circle(7, 57)
    panel(foot[-1][:split]+[foot[-1][-1]], up, "frame", 91, 97, lead)
    pad = [spindle(lead, 57)]+[circle(*spec) for spec in ((12, 77), (13, 79), (23, 80),
                                                        (26, 83), (26, 86), (24, 88))]
    band(pad[:5], "steel", 204, 44, guide=4)
    band(pad[4:], "rubber", 206, 21)
    panel(pad[-1], up, "rubber", 82, 82, centre=(0, 0, 88))
    neck = [block(30, 10, 4, z, 49) for z in (57, 115)]
    panel(foot[-1][split-1:], up, "frame", 94, 44, neck[0])
    band(neck, "frame", 191, 92)
    flange = [jaw(*spec, 0, 35) for spec in ((61, 62, 22, 115), (65, 66, 25, 118),
                                            (65, 66, 25, 131), (61, 62, 22, 134))]
    panel((flange[0][:split]+[flange[0][-1]])[::-1], down, "rubber", 171, 133,
          centre=(0, -7, 115))
    panel(flange[0][split-1:][::-1], down, "frame", 177, 48, neck[-1][::-1])
    band(flange, "frame", 641, 45)

    # Round post, locking sleeve and two opposed mortises for the lower arms.
    post = [circle(*spec) for spec in ((32, 134), (30, 139), (24, 139), (24, 186), (26, 186),
                                      (27, 190), (27, 195))]
    panel(flange[-1], up, "frame", 194, 194, post[0])
    band(post, "post", 247, 92)
    collar = [block(46, 36, 11, 195), block(50, 39, 12, 199),
              block(50, 39, 12, 245), block(46, 36, 11, 249)]
    panel(collar[0][::-1], down, "frame", 130, 110, post[-1][::-1])
    right, left, front = 2*steps+1, 4*steps+3, steps
    band(collar, "frame", 457, 87, skip={(1, right), (1, left)}, guide=1)
    mast = [circle(*spec, n=12 if low else sides) for spec in ((24, 249), (24, 478), (23, 480), (24, 482),
                                      (24, 486), (21, 490))]
    panel(collar[-1], up, "frame", 130, 110, mast[0])
    band(mast[:2], "post", 226, 357)
    band(mast[1:], "frame", 221, 26)
    panel(mast[-1], up, "frame", 71, 71, centre=(0, 0, 490))

    # Build the right arm out to its mounting holes, then reflect this
    # branch, reversing the faces and U direction together.
    branch_start, first_chart = len(points), len(charts)

    def across(x, y, z):
        return y, z

    def inward(x, y, z):
        return -y, z

    def face_on(x, y, z):
        return x, z

    def behind(x, y, z):
        return -x, z

    def beam(path, length):
        rows = [[add((x, u, v)) for u, v in rectangle(y, z, w, h, 7)] for x, y, z, w, h in path]
        band(rows[:2], "satin", 237, 23)
        band(rows[1:-1], "alloy", 264, length, plane={steps, 2*steps+1, 3*steps+2, 4*steps+3})
        band(rows[-2:], "satin", 236, 21)
        return rows[0], rows[-1]

    def hinge(x, y, z, edges):
        rows = [[add((u, v, z+h)) for u, v in rectangle(x, y, w, w, b)]
                for w, b, h in ((27, 10, -24), (31, 13, -20), (31, 13, 20), (27, 10, 24))]
        band(rows, "alloy", 312, 85, skip={(1, i) for i in edges}, guide=1)
        return rows

    root = port(collar[1], collar[2], right)
    receive = port(collar[1], collar[2], left)
    start, end = beam(((50, -3, 222, 21, 18), (57, -4, 223, 23, 20),
                       (77, -12, 228, 23, 20), (142, -41, 242, 21, 19),
                       (154, -46, 245, 18, 17), (161, -48, 246, 16, 16)), 208)
    panel(root, across, "frame", 85, 72, start)
    h1 = hinge(192, -48, 246, [left])
    panel(port(h1[1], h1[2], left), inward, "alloy", 58, 67, end[::-1])
    bush = [circle(r, z, 192, -48) for r, z in ((21, 222), (19, 220), (10, 220), (8, 218))]
    panel(h1[0][::-1], down, "alloy", 98, 98, bush[0][::-1])
    band([q[::-1] for q in bush], "satin", 210, 28)
    panel(bush[-1][::-1], down, "steel", 32, 32, centre=(192, -48, 218))
    pin = [circle(r, z, 192, -48) for r, z in ((23, 270), (22, 272), (22, 277), (23, 279))]
    panel(h1[3], up, "alloy", 86, 86, pin[0])
    band(pin, "frame", 222, 22)
    h2 = hinge(192, -48, 303, [right])
    panel(h2[0][::-1], down, "alloy", 85, 85, pin[-1][::-1])
    screw = [circle(r, z, 192, -48) for r, z in ((19, 327), (17, 329), (8, 329))]
    panel(h2[3], up, "alloy", 85, 85, screw[0])
    band(screw, "satin", 165, 27)
    panel(screw[-1], up, "steel", 33, 33, centre=(192, -48, 329))

    start, end = beam(((223, -48, 303, 16, 16), (231, -50, 306, 19, 20),
                       (244, -56, 313, 23, 23), (328, -91, 374, 23, 23),
                       (342, -98, 383, 19, 19), (349, -100, 386, 16, 16)), 257)
    panel(port(h2[1], h2[2], right), across, "alloy", 59, 67, start)
    head = hinge(380, -100, 386, (left, front))
    panel(port(head[1], head[2], left), inward, "alloy", 59, 66, end[::-1])
    panel(head[0][::-1], down, "satin", 92, 92, centre=(380, -100, 362))
    panel(head[3], up, "satin", 92, 92, centre=(380, -100, 410))

    def swivel(r, y, n=sides):
        return [add((380+r*cos(tau*i/n), y, 386+r*sin(tau*i/n))) for i in range(n)]

    boss = [swivel(*spec) for spec in ((15, -131), (15, -151), (21, -151),
                                       (25, -155), (25, -159), (32, -161))]
    panel(port(head[1], head[2], front), face_on, "alloy", 61, 68, boss[0])
    band(boss[:3], "steel", 154, 22, guide=2)
    band(boss[2:], "frame", 262, 34, guide=2)

    # Each quarter of the plate has two countersunk through-holes. The
    # radial split between them is a shared edge, including on the back.
    outer, inner = [], []
    arc = 4 if low else 8
    for inset, y in ((1.5, -161), (0, -162.5), (0, -168.5), (1.5, -170)):
        row = []
        for k in range(4):
            a = pi/4+k*pi/2
            c, s = cos(a), sin(a)
            radius = 15-inset
            flank = [(30-inset/2, -30+inset/2), (36, -24+inset), (42, -20+inset),
                     (52, -16+inset), (62, -15+inset)]
            end_arc = [(50*2**.5+radius*sin(j*pi/arc), -radius*cos(j*pi/arc))
                       for j in range(arc+1)]
            profile = flank+end_arc+[(a, -b) for a, b in reversed(flank[1:])]
            for u, v in profile:
                row.append(add((380+u*c-v*s, y, 386+u*s+v*c)))
        outer.append(row)
    band(outer, "frame", 808, 25, guide=1)
    inner.append(boss[-1])
    inner.append(swivel(34, -170))
    stride, quarter = len(outer[0])//4, sides//4
    for k in range(4):
        holes = []
        for pitch in (37.5, 50):
            x0, z0 = 380+pitch*(1 if k in (0, 3) else -1), 386+pitch*(1 if k < 2 else -1)
            bore = []
            n = 6 if low else 8
            for radius, depth in ((4, -161), (3, -162), (3, -168.5), (4.5, -170)):
                bore.append([add((x0+radius*cos(tau*i/n), depth, z0+radius*sin(tau*i/n)))
                             for i in range(n)])
            band(bore[::-1], "frame", 39, 22)
            holes.append(bore)
        for j in (0, -1):
            rim = [outer[j][i % (4*stride)] for i in range(k*stride, (k+1)*stride+1)]
            hub = [inner[j][i % sides] for i in range(k*quarter, (k+1)*quarter+1)]
            near = rim[:5]+rim[-5:]+hub[::-1]
            far = rim[4:-4]
            for region, socket, width in ((near, holes[0], 93), (far, holes[1], 58)):
                if j == 0:
                    panel(region[::-1], behind, "frame", width, width, socket[j][::-1])
                else:
                    panel(region, face_on, "frame", width, width, socket[j])

    # Recess the washer and hex head. The broad seating plane at -170
    # must bear against a flat display back without touching the fastener.
    disk = [inner[-1]]+[swivel(*spec) for spec in ((32, -170), (30.5, -168.5), (30.5, -165),
                                                   (29.5, -164), (13, -164), (11, -164.65))]
    band(disk, "post", 290, 48)
    fastener = [disk[-1], swivel(10, -165.6), swivel(9, -166), swivel(6, -166, 6), swivel(6, -168.5, 6)]
    band(fastener[:3], "steel", 87, 20)
    panel(fastener[2], face_on, "steel", 32, 32, fastener[3])
    band(fastener[3:], "satin", 49, 15, plane=range(6))
    panel(fastener[4], face_on, "satin", 25, 25, centre=(380, -168.5, 386))

    opposite = dict(zip(root, [receive[i] for i in (1, 0, 3, 2)]))
    for i in range(branch_start, len(points)):
        x, y, z = points[i]
        opposite[i] = add((-x, y, z))
    for kind, w, h, island in charts[first_chart:]:
        draw = tile(kind, w, h)
        for index, coords in island:
            f = faces[index]
            draw(tuple(opposite[i] for i in f[::-1]), [(1-u, v) for u, v in coords[::-1]],
                 frozenset(f) in flat)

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
        "frame": ((.019, .021, .025), .21, .389, .053),
        "post": ((.032, .036, .041), .314, .336, .052),
        "grip": ((.029, .031, .034), .087, .475, .144),
        "screw": ((.29, .315, .348), .775, .278, .037),
        "steel": ((.315, .336, .37), .73, .278, .031),
        "alloy": ((.611, .619, .628), .673, .323, .029),
        "satin": ((.46, .482, .504), .63, .348, .04),
        "rubber": ((.013, .014, .016), .01, .68, .11),
    }
    rng = np.random.default_rng(2298)
    colour = np.empty((SIZE, SIZE, 3), np.float32)
    metal = np.zeros((SIZE, SIZE), np.float32)
    rough, height = np.empty_like(metal), np.empty_like(metal)
    colour[:] = table["frame"][0]
    height[:] = 0
    rough[:] = .49
    for kind, x, y, w, h in bracket()[-1]:
        v, u = np.indices((h, w), dtype=np.float32)+.5
        grain = rng.random(u.shape, dtype=np.float32)-.5
        fleck = grain+.52*np.roll(grain, 1, 0)+.69*np.roll(grain, 1, 1)
        rgb, metallic, sheen, relief = table[kind]
        lum = 1+.092*fleck
        bump = relief*fleck
        if kind in ("alloy", "satin", "post"):
            brush = rng.random((1, w), dtype=np.float32)-.5
            lum += brush*.088
            bump += brush*.067
        if kind == "screw":
            crest = np.cos(tau*((v-12)*4/(h-24)-(u-12)/(w-24)))
            lum += .52*crest
            bump += .93*crest
        if kind == "grip":
            rib = np.cos(tau*(u-12)*74/(w-24))
            lum += .255*rib
            bump += .281*rib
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
    mat = bpy.data.materials.new("Brushed aluminium and black enamel")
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
        image = bpy.data.images.new("Monitor bracket "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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
    points, faces, _, _, _ = bracket(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Monitor bracket", bm, mat, auto_smooth_deg=48)
    apply_all_modifiers(obj)
    return obj


def build():
    boxes = [((0, .052, .009), (.040, .122, .018)),
             ((0, .052, .0475), (.014, .014, .059)),
             ((0, .052, .0825), (.048, .048, .011)),
             ((0, .069, .049), (.068, .092, .016)),
             ((0, .101, .086), (.060, .020, .058)),
             ((0, .052, .1245), (.127, .127, .019)),
             ((0, .052, .312), (.046, .046, .356)),
             ((0, .052, .222), (.095, .073, .054))]
    for sign in (-1, 1):
        for x, y, z, w, d, h in ((.38, -.1135, .386, .126, .009, .126),
                                  (.38, -.048, .386, .058, .058, .046),
                                  (.38, -.093, .386, .035, .034, .035),
                                  (.192, .004, .2745, .058, .058, .105),
                                  (.0745, .041, .228, .055, .045, .039),
                                  (.133, .018, .24, .064, .043, .038),
                                  (.244, -.004, .313, .046, .045, .047),
                                  (.286, -.0215, .344, .045, .046, .056),
                                  (.33, -.039, .375, .047, .045, .049)):
            boxes.append(((sign*x, y, z), (w, d, h)))
    return {"objects": [model(finishes())], "collider_boxes": boxes}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv, flat, _ = bracket(low)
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
