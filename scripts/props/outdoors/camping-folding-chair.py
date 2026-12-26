"""Olive sling chair with a pivoted metal frame, beech arms and leather corners."""
from math import cos, dist, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object

PROP_META = {
    "id": "camping-folding-chair", "category": "outdoors", "budget_tier": "furniture", "tex_res": 2048,
    "name_ja": "木の肘掛け付きキャンプチェア", "name_en": "Folding Camp Chair",
    "tags": ["アウトドア", "キャンプ", "椅子", "折りたたみ椅子", "キャンバス", "木製肘掛け",
             "outdoors", "camping", "folding chair", "canvas", "armrest"],
    "description_ja": "オリーブ色の帆布を交差した金属フレームで支えるキャンプチェアです。左右の肘掛けは明るい木目で、座面の手前は革と真鍮の鋲で補強されています。",
    "description_en": "A low camp chair with an olive canvas sling, beech armrests and crossed metal supports. Brass rivets secure leather reinforcements at the front corners.",
    "collider_mode": "compound", "ao_samples": 512, "studio_backdrop": (.287, .278, .265),
    "closeup_targets": [
        ("Leather", (.197, -.19, .264), (.16, -.14, .092)),
        ("Pivot", (.254, 0, .24), (.139, -.085, .055)),
        ("Armrest", (-.247, .113, .408), (-.147, -.117, .183)),
        ("Top hem", (0, .219, .613), (.051, -.294, .131)),
    ],
    "cross_sections": [("Brace", "X", .22), ("Sling", "X", .091)],
}
SIZE = PROP_META["tex_res"]


def camping(low=False, sling_only=False):
    points, faces, charts, flat = [], [], [], set()
    steps = 1 if low else 2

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
                level = all(points[p][2] == points[a[i]][2] for p in (a[j], b[i], b[j]))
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

    def side(x, y, z):
        return y, z

    def inside(x, y, z):
        return -y, z

    def front(x, y, z):
        return x, z

    # Successive cross sections of the sling. Each has a hem on both
    # edges. The seat sags under its own weight but the edges stay taut.
    # y, z, normal angle, half-thickness, sag, width at the side seams
    sections = [
        (-230, 263, 0, 10, 21, 208), (-225, 263, 0, 17, 22, 208),
        (-213, 263, 0, 20, 23, 208), (-171, 263, 0, 20, 27, 208),
        (-140, 263, 0, 17, 30, 208), (-122, 262, 0, 13, 32, 208),
        (-77, 260, 0, 11, 34, 208), (-17, 256, 0, 11, 34, 208),
        (28, 254, .08, 11, 31, 208), (51, 257, .32, 11, 27, 208),
        (70, 269, .76, 11, 23, 208), (87, 293, 1.04, 11, 16, 208),
        (95, 312, 1.11, 12, 12, 208), (106, 333, 1.13, 15, 10, 208),
        (127, 380, 1.16, 15, 8, 208), (144, 420, 1.16, 13, 7, 208),
        (161, 462, 1.17, 12, 7, 218), (185, 522, 1.17, 12, 8, 224),
        (211, 587, 1.17, 12, 10, 224), (220, 610, 1.17, 12, 11, 224),
        (222, 613, 1.17, 15, 11, 224), (235, 646, 1.17, 15, 12, 224),
        (237, 652, 1.17, 12, 12, 224), (238, 657, 1.17, 5, 12, 224)]
    xs = [69, 135, 170, 202, 208] if low else [35, 70, 105, 136, 153, 170, 202, 208]
    xs = [-v for v in xs[::-1]]+[0]+xs
    top, base = [], []
    travel = [0.]
    for k, (y, z, a, d, sag, w) in enumerate(sections):
        if k:
            travel.append(travel[-1]+dist(sections[k-1][:2], (y, z)))
        for sign, mesh in ((1, top), (-1, base)):
            row = []
            for x in xs:
                fullness = max(0., 1-(x/170)**2)
                hem = 1 if abs(x) == 202 else (.80 if abs(x) == 208 else .59)
                if (k < 5 and abs(x) >= 170) or k == len(sections)-1:
                    hem = 1
                dy = sign*d*hem*sin(a)
                dz = sign*d*hem*cos(a)
                if k == len(sections)-1:
                    dz = sign*3
                row.append(add((w*x/208, y-dy+10*fullness*sin(a), z+dz-sag*fullness)))
            mesh.append(row)
    if sling_only:
        return [[[points[index] for index in row] for row in skin] for skin in (top, base)], xs
    for upper, rows, fabric in ((True, top, "canvas"), (False, base, "underside")):
        draw = tile(fabric, 572, 1116)
        for k, (a, b) in enumerate(zip(rows, rows[1:])):
            v, t = travel[k]/travel[-1], travel[k+1]/travel[-1]
            for j in range(len(xs)-1):
                if not upper and k == 2 and j in (1, len(xs)-3):
                    continue
                q, r = [(x+208)/416 for x in xs[j:j+2]]
                f = port(a, b, j)
                if upper:
                    draw(f, [(q, v), (r, v), (r, t), (q, t)])
                else:
                    draw(f[::-1], [(q, 1-t), (r, 1-t), (r, 1-v), (q, 1-v)])

    # Bind the leading and upper edges and leave the two rear sockets
    # and front rivet openings free for the fasteners below.
    for k in (0, -1):
        draw = tile("turn" if k else "leading", 572, 32)
        for j in range(len(xs)-1):
            u, v = [(x+208)/416 for x in xs[j:j+2]]
            a, b = (base, top) if k == 0 else (top, base)
            draw(port(a[k], b[k], j), [(u, 0), (v, 0), (v, 1), (u, 1)])
    for ix in (0, -1):
        for start, end, kind, w in ((0, 4, "leather", 144), (4, 23, "binding", 1028)):
            draw = tile(kind, w, 51)
            for k in range(start, end):
                if k in (2, 3, 13, 17):
                    continue
                u, v = [(travel[j]-travel[start])/(travel[end]-travel[start]) for j in (k, k+1)]
                q = [base[k][ix], base[k+1][ix], top[k+1][ix], top[k][ix]]
                if ix == 0:
                    draw(q[::-1], [(u, 0), (v, 0), (v, 1), (u, 1)])
                else:
                    draw(q, [(u, 0), (v, 0), (v, 1), (u, 1)])

    # Front cross-brace pivot with four individual tube seats.
    centre = []
    for z, w, d in ((121, 19, 9), (125, 23, 12), (147, 23, 12),
                    (169, 23, 12), (173, 19, 9)):
        centre.append([add((x, y, z)) for x, y in rectangle(0, -176, w, d, 4)])
    right, left, nose = 2*steps+1, 4*steps+3, steps
    band(centre, "frame", 124, 61, guide=2,
         skip={(k, i) for k in (1, 2) for i in (right, left, nose)})
    panel(centre[0][::-1], down, "frame", 47, 25, centre=(0, -176, 121))
    panel(centre[-1], up, "frame", 47, 25, centre=(0, -176, 173))
    centre_f = [centre[k][nose+1] for k in (1, 2, 3)]+[centre[k][nose] for k in (3, 2, 1)]
    n = 8 if low else 16
    cap = [[add((r*cos(tau*i/n), y, 147+r*sin(tau*i/n))) for i in range(n)]
           for r, y in ((12, -188), (11, -191), (6, -191), (5, -194))]
    panel(centre_f, front, "frame", 56, 61, cap[0])
    band(cap, "rivet", 111, 29)
    panel(cap[-1], front, "steel", 19, 19, centre=(0, -194, 147))

    branch_start, first_chart = len(points), len(charts)
    # Two opposing diagonals stand in different planes. Wide flats at the
    # crossing support a real spacer, a steel pin and its outboard head.
    def rail(x, sign):
        def profile(z, w, d, r):
            return [add((u, v, z)) for u, v in rectangle(x, sign*(z-240), w, d, r)]

        lower_z = 44 if sign > 0 else 140
        leg = [profile(*spec) for spec in (
            (0, 13, 20, 9), (4, 15, 20, 10), (24, 15, 20, 10),
            (28, 13, 17, 8), (30, 10, 14, 9),
            (lower_z-4, 10, 14, 9), (lower_z, 12, 19, 5),
            (lower_z+36, 12, 19, 5), (lower_z+40, 10, 14, 9),
            (217, 10, 14, 9), (221, 12, 20, 5), (259, 12, 20, 5), (263, 10, 14, 9),
            (334, 10, 14, 9), (338, 12, 20, 5), (376, 12, 20, 5), (380, 10, 14, 9),
            (387, 10, 14, 9), (390, 11, 16, 7), (397, 10, 14, 7))]
        panel(leg[0][::-1], down, "boot", 39, 55, centre=(x, -sign*240, 0))
        band(leg[:5], "boot", 144, 65, guide=1)
        holes = {(6, left), (10, right), (14, left)} if sign > 0 else {(6, 3*steps+2), (10, left), (10, right)}
        for a, b, finish, h in ((4, 5, "frame", 26 if sign > 0 else 169), (5, 8, "hardware", 89),
                                 (8, 9, "frame", 219 if sign > 0 else 68), (9, 12, "hardware", 84),
                                 (12, 13, "frame", 138), (13, 16, "hardware", 84),
                                 (16, 19, "hardware", 49)):
            band(leg[a:b+1], finish, 111, h, skip={(k-a, i) for k, i in holes if a <= k < b})
        return leg

    inner = rail(224, 1)
    outer = rail(254, -1)

    def pin(x, y, z, r, h=None):
        return [add((x, y+r*cos(i*tau/n), z+(h or r)*sin(i*tau/n))) for i in range(n)]

    def button(edge, x, y, z, r, finish, material):
        rows = [pin(x+offset, y, z, radius*r) for radius, offset in
                ((1, 0), (1, 1.5), (.79, 2.8), (.45, 3.5))]
        panel(edge, side, finish, 52, 53, rows[0])
        band(rows, material, 65, 18)
        panel(rows[-1], side, material, 19, 19, centre=(x+3.7, y, z), plane=False)

    pivot = [pin(x, 0, 240, r) for x, r in ((236, 9), (238, 10), (240, 10), (242, 9))]
    panel(port(inner[10], inner[11], right), side, "hardware", 62, 64, pivot[0])
    panel(port(outer[10], outer[11], left), inside, "hardware", 62, 64, pivot[-1][::-1])
    band(pivot, "steel", 89, 18)
    button(port(outer[10], outer[11], right), 266, 0, 240, 9, "hardware", "rivet")
    for k, y in ((2, -197), (3, -155)):
        edge = [base[k][-1], base[k+1][-1], top[k+1][-1], top[k][-1]]
        button(edge, 208, y, 264, 5.7, "leather", "brass")

    # The back sleeve is fixed to the inside rail, clear of the moving
    # outer leg. Both ends of the short ferrule share the socket edges.
    sleeve = [base[13][-1], base[14][-1], top[14][-1], top[13][-1]]
    tie = [pin(208, 117, 357, 9), pin(212, 117, 357, 9)]
    panel(sleeve, side, "binding", 52, 76, tie[0])
    band(tie, "steel", 66, 16)
    panel(port(inner[14], inner[15], left), inside, "hardware", 62, 61, tie[-1][::-1])

    lower = [pin(23, -176, 136, 6.5, 8), pin(212, -178, 62, 6.5, 8)]
    panel(port(centre[1], centre[2], right), side, "frame", 27, 43, lower[0])
    band(lower, "frame", 68, 277)
    panel(port(inner[6], inner[7], left), inside, "hardware", 61, 68, lower[1][::-1])

    # Roll the upper diagonal around to meet the flat leather seat patch.
    upper = [pin(23, -176, 158, 6.5, 8)]
    for x, y, z, angle in ((160, -189, 211, .36), (177, -191, 218, .52),
                            (184, -192, 225, .98), (186, -192, 233, pi/2),
                            (186, -192, 243, pi/2)):
        ring = []
        for i in range(n):
            u, v = 7.2*cos(tau*i/n), 7.2*sin(tau*i/n)
            ring.append(add((x-v*sin(angle), y+u, z+v*cos(angle))))
        upper.append(ring)
    panel(port(centre[2], centre[3], right), side, "frame", 27, 42, upper[0])
    band(upper[:2], "frame", 67, 197)
    band(upper[1:], "hardware", 71, 66)
    tab = port(base[2], base[3], len(xs)-3)
    panel(tab[::-1], down, "leather", 48, 69, upper[-1][::-1])

    # Bookmatched arms. The seam across the underside separates the
    # forward and rear sockets without introducing an internal face.
    rests = []
    for w, d, radius, z in ((32, 191, 17, 397), (35, 194, 20, 401),
                             (35, 194, 20, 414), (33, 192, 19, 420), (28, 187, 16, 423)):
        row = [add((u, v, z)) for u, v in rectangle(245, 0, w, d, radius)]
        row.insert(2*steps+2, add((245+w, 0, z)))
        row.insert(3*steps+4, add((239, d, z)))
        row.append(add((245-w, 0, z)))
        rests.append(row)
    # The back stay goes through the arm. Seat the lower and upper tubes
    # in separate annular patches on the underside and crown of the wood.
    def stay(x, y, z, angle=0.):
        return [add((x+7.5*cos(tau*i/n)*cos(angle), y+7.5*sin(tau*i/n),
                     z+7.5*cos(tau*i/n)*sin(angle))) for i in range(n)]

    ankle = [add((254+6.4*cos(tau*i/n), 101+5.3*sin(tau*i/n), 158-5.3*sin(tau*i/n)))
             for i in range(n)]
    seat = port(outer[6], outer[7], 3*steps+2)
    panel(seat, lambda x, y, z: (-x, z), "hardware", 28, 51, ankle)
    tube = [ankle, stay(254, 105, 172), stay(254, 162, 387), stay(254, 165, 397)]
    band(tube[:2], "hardware", 55, 25)
    band(tube[1:3], "frame", 58, 274)
    band(tube[2:], "hardware", 56, 21)
    stem = [stay(*p) for p in ((254, 172, 423), (254, 175, 435), (254, 194, 532),
                              (251, 197, 544, .48), (245, 199, 554, .88),
                              (235, 201, 560, 1.27), (224, 202, 562, pi/2))]
    band(stem[:2], "hardware", 58, 21)
    band(stem[1:3], "frame", 63, 133)
    band(stem[2:], "frame", 63, 76)
    anchor = [base[17][-1], base[18][-1], top[18][-1], top[17][-1]]
    panel(anchor, side, "binding", 62, 91, stem[-1][::-1])

    split, divide = 2*steps+3, 3*steps+4
    seam = add((239, 0, 397))
    forward = rests[0][:split]+[seam, rests[0][-1]]
    rear = [seam]+rests[0][divide:]
    stay_patch = rests[0][split-1:divide+1]+[seam]
    panel(forward[::-1], down, "wood", 95, 251, outer[-1][::-1])
    panel(rear[::-1], down, "wood", 42, 254, inner[-1][::-1])
    panel(stay_patch[::-1], down, "wood", 56, 254, tube[-1][::-1])
    band(rests, "edge", 939, 48, guide=1, plane={steps, 2*steps+1, 2*steps+2, 3*steps+3,
                                                  3*steps+4, 4*steps+5, 4*steps+6})
    panel(rests[-1], up, "wood", 117, 552, stem[0])

    # Reflect the hardware and weld it to the opposite side of the sling.
    lookup = {tuple(round(x, 6) for x in p): i for i, p in enumerate(points[:branch_start])}
    opposite = {}
    for i, (x, y, z) in enumerate(points[:branch_start]):
        opposite[i] = lookup[tuple(round(u, 6) for u in (-x, y, z))]
    for i in range(branch_start, len(points)):
        x, y, z = points[i]
        opposite[i] = add((-x, y, z))
    for kind, w, h, island in charts[first_chart:]:
        draw = tile(kind, w, h)
        for index, coords in island:
            f = faces[index]
            draw(tuple(opposite[i] for i in f[::-1]), [(1-u, v) for u, v in coords[::-1]],
                 frozenset(f) in flat)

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
        "frame": ((.573, .575, .565), .611, .317, .031),
        "hardware": ((.359, .362, .358), .66, .364, .048),
        "steel": ((.151, .163, .164), .681, .387, .035),
        "rivet": ((.269, .274, .273), .765, .279, .049),
        "brass": ((.531, .301, .114), .655, .295, .053),
        "boot": ((.018, .019, .018), 0, .648, .133),
        "wood": ((.584, .31, .115), .006, .419, .06),
        "edge": ((.515, .251, .078), .006, .439, .056),
        "canvas": ((.165, .16, .087), 0, .711, .15),
        "underside": ((.149, .144, .079), 0, .739, .158),
        "leading": ((.142, .138, .073), 0, .683, .154),
        "turn": ((.142, .138, .073), 0, .683, .154),
        "binding": ((.112, .109, .059), 0, .627, .147),
        "leather": ((.245, .093, .041), 0, .492, .148),
    }
    rng = np.random.default_rng(93157)
    colour = np.empty((SIZE, SIZE, 3), np.float32)
    metal = np.zeros((SIZE, SIZE), np.float32)
    rough, height = np.empty_like(metal), np.empty_like(metal)
    colour[:] = table["frame"][0]
    height[:] = 0
    rough[:] = .49
    for kind, x, y, w, h in camping()[-1]:
        v, u = np.indices((h, w), dtype=np.float32)+.5
        grain = rng.random(u.shape, dtype=np.float32)-.5
        fleck = grain+.52*np.roll(grain, 1, 0)+.69*np.roll(grain, 1, 1)
        rgb, metallic, sheen, relief = table[kind]
        lum = 1+.092*fleck
        bump = relief*fleck
        if kind in ("wood", "edge"):
            s, t = (u, v) if kind == "wood" else (v, u)
            swirl = np.sin(t*.041+s*.097)+4.6*np.sin(t*.012+s*.072)+.65*np.sin(t*.022)
            rings = np.sin(s*.545+swirl)+.41*np.sin(s*1.321+.7*swirl)
            lum += .088*rings-.044*np.maximum(0, -rings)**4
            bump += .051*rings
        if kind in ("canvas", "underside", "turn", "binding"):
            weave = np.sin(u*1.995)*np.cos(v*2.143)
            lum += .143*weave+.034*fleck
            bump += .214*weave
        if kind in ("canvas", "underside"):
            a = abs((u-12)/(w-24)-.5)*2
            t = (v-12)/(h-24)
            if kind == "underside":
                t = 1-t
            corner = np.maximum(.818-a, (t-.099)*3-.103*(a-.818))
            leather = corner < 0
            colour_patch = np.asarray(rgb, np.float32) * lum[..., None]
            colour_patch[leather] = (np.asarray(table["leather"][0], np.float32)
                                      *(1+.168*fleck[leather, None]))
            bump[leather] = .176*fleck[leather]
            # A recessed stitch groove, broken thread highlights and a
            # transverse folded hem just below the top of the sling.
            seams = ((abs(a-.827)*(w-24)*.5, v, ~leather),
                     (abs(t-.954)*(h-24), u, ~leather),
                     (abs(corner+.027)*(w-24)*.5, u+v, leather))
            for offset, along, mask in seams:
                groove = np.exp(-.55*offset*offset)*mask
                thread = np.clip(1.4+np.sin(.887*along)*1.7, 0, 1)*groove
                colour_patch *= 1-.47*groove[..., None]
                colour_patch += thread[..., None]*np.array((.259, .221, .134), np.float32)
                bump += .52*thread-.47*groove
            sheen = np.where(leather, .492, sheen)
        area = np.s_[y:y+h, x:x+w]
        if kind in ("canvas", "underside"):
            colour[area] = colour_patch
        else:
            colour[area] = lum[..., None]*np.asarray(rgb, np.float32)
        if kind == "leading":
            leather = abs((u-12)/(w-24)-.5)*2 > .818
            colour[area][leather] = (np.asarray(table["leather"][0], np.float32)
                                     *(1+.168*fleck[leather, None]))
            sheen = np.where(leather, .492, sheen)
        metal[area] = metallic
        rough[area] = sheen+.05*grain
        height[area] = bump

    dy, dx = np.gradient(height)
    normal = np.stack((-dx, -dy, np.ones_like(height)), axis=-1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    return np.dstack((colour, metal)), np.dstack((.5+.5*normal, rough))


def finishes():
    mat = bpy.data.materials.new("Olive duck and beech")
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
        image = bpy.data.images.new("Camp chair "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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
    points, faces, _, _, _ = camping(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Camp chair", bm, mat, auto_smooth_deg=48)
    apply_all_modifiers(obj)
    return obj


def build():
    return {"objects": [model(finishes())]}


def build_colliders(col):
    # Sweep convex prisms between horizontal sections to keep the spaces
    # between crossed legs clear with only twelve triangles per member.
    spans = []
    for sign in (-1, 1):
        spans.append(((245*sign, 0, 397), (245*sign, 0, 423), 34, 191))
        for x, slope in ((224*sign, 1), (254*sign, -1)):
            spans.append(((x, -240*slope, 0), (x, -212*slope, 28), 14, 20))
            spans.append(((x, -212*slope, 28), (x, 157*slope, 397), 11, 15))
        spans.append(((254*sign, 101, 158), (254*sign, 199, 551), 8, 10))
        spans.append(((211*sign, -178, 62), (-185*sign, -192, 235), 17, 8))

    bodies = []
    for i, (bottom, top, w, d) in enumerate(spans, 1):
        bm = bmesh.new()
        a, b = [[bm.verts.new(((x+u)*.001, (y+v)*.001, z*.001))
                 for u, v in ((-w, -d), (w, -d), (w, d), (-w, d))] for x, y, z in (bottom, top)]
        bm.faces.new(a[::-1])
        bm.faces.new(b)
        for j in range(4):
            bm.faces.new((a[j-1], a[j], b[j], b[j-1]))
        obj = new_mesh_object(f"UCX_camping-folding-chair_{i:02d}", bm, col=col, weighted_normal=False)
        obj.modifiers.clear()
        bodies.append(obj)
    # Follow the loaded seat across the sling and around the lumbar bend.
    # Hulls share edge samples so an object can pass smoothly between them.
    skins, xs = camping(sling_only=True)
    cuts = [xs.index(x) for x in (-208, -170, -70, 0, 70, 170, 208)]
    for l, r in zip(cuts, cuts[1:]):
        for first, last in ((0, 5), (5, 8), (8, 10), (10, 13), (13, 23)):
            bm = bmesh.new()
            verts = [bm.verts.new(tuple(.001*v for v in row[j]))
                     for skin in skins for row in skin[first:last+1] for j in range(l, r+1)]
            bmesh.ops.convex_hull(bm, input=verts)
            bmesh.ops.delete(bm, geom=[v for v in verts if v.is_valid and not v.link_faces],
                             context='VERTS')
            obj = new_mesh_object(f"UCX_camping-folding-chair_{len(bodies)+1:02d}", bm,
                                  col=col, weighted_normal=False)
            obj.modifiers.clear()
            bodies.append(obj)
    return bodies


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv, flat, _ = camping(low)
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
