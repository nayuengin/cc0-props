"""A miniature black lacquer palanquin with a bamboo blind, gilded plum sprays and two knotted silk tassels."""
from math import cos, dist, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object

PROP_META = {
    "id": "hina-palanquin", "category": "hinamatsuri", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "雛飾りの御駕籠", "name_en": "Hina Festival Palanquin",
    "tags": ["ひな祭り", "雛飾り", "ひな道具", "hinamatsuri", "doll festival", "御駕籠", "駕籠", "簾", "梅", "palanquin", "lacquer"],
    "description_ja": "簾を下ろした黒漆の御駕籠です。背には金の梅を描き、担ぎ棒の両端には赤い飾り結びと房を下げました。",
    "description_en": "A miniature black lacquer palanquin with a bamboo blind, gilded plum sprays and two knotted silk tassels.",
    "collider_mode": "boxes", "ao_samples": 512, "studio_backdrop": (.375, .347, .313),
    "closeup_targets": [
        ("Cord", (.071, 0, .093), (.055, -.086, .017)),
        ("Plum", (.004, .036, .059), (-.049, .112, .038)),
        ("Crest", (0, 0, .132), (.048, -.094, .052)),
    ],
}

SIZE, PAD, DENSITY = 1024, 8, 1.09


def palanquin(low=False):
    points, faces, charts, flat = [], [], [], set()

    def add(p):
        points.append(p)
        return len(points)-1

    def tile(kind, width, height):
        width, height = round(width*DENSITY), round(height*DENSITY)
        island = []
        charts.append((kind, width, height, island))

        def draw(f, uv, plane=False):
            island.append((len(faces), uv))
            faces.append(tuple(f))
            if plane:
                flat.add(frozenset(f))
        return draw

    def band(rows, kind, w, h, skip=(), plane=(), levels=None):
        draw = tile(kind, w, h)
        src = [points[j] for j in rows[0]]
        arc = [0]
        for a, b in zip(src, src[1:]+src[:1]):
            arc.append(arc[-1]+dist(a, b))
        for k, (a, b) in enumerate(zip(rows, rows[1:])):
            v, t = k/(len(rows)-1), (k+1)/(len(rows)-1)
            if levels is not None:
                v, t = levels[k:k+2]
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

    def side(x, y, z):
        return y, z

    def inside(x, y, z):
        return -y, z

    def box(x, y, w, d, z):
        return [add((x+u, y+v, z)) for u, v in ((-w, -d), (w, -d), (w, d), (-w, d))]

    def ring(x, y, r, z, n):
        return [add((x+r*cos(tau*i/n), y+r*sin(tau*i/n), z)) for i in range(n)]

    def wall(row, kind, w, h):
        tile(kind, w, h)(row, [(0, 0), (1, 0), (1, 1), (0, 1)], True)

    # Four inset feet meet the bottom plate in individual mortises.
    sole = [[add((x, y, 11)) for x in (-51, 0, 51)] for y in (-38, 0, 38)]
    for i, y in enumerate((-29, 29)):
        for j, x in enumerate((-41, 41)):
            foot = [box(x, y, r, r, z) for z, r in
                    ([(0, 5.4), (11, 6)] if low else [(0, 5.4), (1.6, 5.9), (9, 5.6), (11, 6)])]
            wall(foot[0][::-1], "gold", 19, 19)
            band(foot, "gold", 72, 22)
            panel(port(sole[i], sole[i+1], j)[::-1], down, "black", 77, 52, foot[-1][::-1])
    base = sole[0]+[sole[1][2]]+sole[2][::-1]+[sole[1][0]]
    bead = [base]+[[add((x, y, z)) for x, y in
                    ((-w, -d), (0, -d), (w, -d), (w, 0), (w, d), (0, d), (-w, d), (-w, 0))]
                   for w, d, z in [(52, 39, 12.5), (52, 39, 16), (50.5, 37.5, 17.5)]]
    band(bead, "moulding", 512, 19)
    bottom, top = [box(0, 0, 49, 36.5, z) for z in (17.5, 98)]
    panel(bead[-1], up, "gold", 110, 79, bottom)

    # The gilt frames protrude slightly from the corner posts. Recess the
    # screens inside the frame so the rolls of bamboo sit behind the lip.
    for i, style in enumerate(("blind", "window", "spray", "window")):
        x, y = ((1, 0), (0, 1), (-1, 0), (0, -1))[i]
        width, depth = (49, 36.5) if x else (36.5, 49)
        project = lambda a, b, z: (x*a+y*b, z)
        frames = []
        for m, e in ((3, 0), (4, 1), (5.3, 1), (6.4, -1.3)):
            a, d = width-m, depth+e
            frames.append([add((x*u+y*d, y*u-x*d, z)) for u, z in
                           ((-a, 17.5+m), (a, 17.5+m), (a, 98-m), (-a, 98-m))])
        panel(port(bottom, top, i), project, "casing", 114, 109, frames[0])
        band(frames, "edging", 348, 14, plane=(0, 1, 2, 3))
        wall(frames[-1], style, 254 if x else 174, 204)

    # The upswept eaves and broad ridge share a continuous roof skin.
    profile = [(13, 124), (18, 123), (26, 120), (34, 114), (40, 109), (47, 106), (53, 105), (60, 105), (65, 107)]
    if low:
        profile = profile[::2]
    profile = [(-x, z) for x, z in profile[::-1]]+profile
    ys = [-41, -9, 9, 41]
    width, depth, base = 130, 82, 98
    roof = [[add((x, y, z)) for x, z in profile] for y in ys]
    soffit = [[add((x, y, base)) if k in (0, len(profile)-1) or i in (0, len(ys)-1) else None
               for k, (x, z) in enumerate(profile)] for i, y in enumerate(ys)]
    centre = len(profile)//2 - 1
    saddle = 1
    ridge = port(roof[saddle], roof[saddle+1], centre)
    draw = tile("roof", 234, 150)
    for i in range(len(roof)-1):
        for j in range(len(profile)-1):
            if i == saddle and j == centre:
                continue
            q = port(roof[i], roof[i+1], j)
            draw(q, [(.5+points[p][0]/width, .5+points[p][1]/depth) for p in q],
                 profile[j][1] == profile[j+1][1])
    for i in (0, -1):
        draw = tile("gable", 256, 60)
        for j in range(len(profile)-1):
            q = port(soffit[i], roof[i], j)
            if i == -1:
                q.reverse()
            draw(q, [(.5+points[p][0]/width*(1 if i == 0 else -1),
                      float(points[p][2] > base)) for p in q], True)
        draw = tile("edge", 138, 17)
        for j in range(len(ys)-1):
            q = [soffit[j][i], soffit[j+1][i], roof[j+1][i], roof[j][i]]
            if i == 0:
                q.reverse()
            draw(q, [(.5+points[p][1]/depth*(1 if i == -1 else -1),
                      float(points[p][2] > base)) for p in q], True)
    # Only keep the lower perimeter and the seam around the cabin.
    start = 0
    rim = (soffit[start]+[r[-1] for r in soffit[start+1:-1]]+
           soffit[-1][::-1]+[r[0] for r in soffit[-2:start:-1]])
    panel(rim[::-1], down, "black", 141, 101, top[::-1])

    # The centre of the beam fits into the raised saddle. Two smaller
    # bores take the suspending cords clear of the edge of the roof.
    socket = box(0, 0, 10, 4.3, 125)
    band([ridge, socket], "gold", 88, 13, plane=(0, 1, 2, 3))
    xs = [-102.5, -100, -84, -78, -59, -12, 12, 59, 78, 84, 100, 102.5]
    beam = []
    for x in xs:
        r = 6.25 if 84 <= abs(x) <= 100 else 6
        k = r-1.3
        beam.append([add((x, y, 131+z)) for y, z in
                     ((-k, -r), (k, -r), (r, -k), (r, k), (k, r), (-k, r), (-r, k), (-r, -k))])
    band(beam, "pole", 72, 324, skip={(3, 0), (5, 0), (7, 0), (5, 4)},
         levels=[(x+102.5)/205 for x in xs])
    panel(beam[0][::-1], inside, "boss", 22, 22, centre=(-102.5, 0, 131))
    panel(beam[-1], side, "boss", 22, 22, centre=(102.5, 0, 131))
    panel(port(beam[5], beam[6], 0), down, "gold", 38, 18, socket[::-1])

    # A fluted, flame-shaped finial widens just above the carrying pole.
    crown = []
    outline = [(8, 3.8, 137), (10, 6, 139), (7, 5.4, 141), (12, 4.7, 143),
               (10, 4.3, 146), (5.2, 4, 148), (6, 4.3, 151), (4.8, 3.5, 153), (2, 2, 155)]
    if low:
        outline = [outline[i] for i in (0, 2, 3, 5, 6, 8)]
    n = 8 if low else 16
    for a, b, z in outline:
        crown.append([add((a*cos(tau*j/n), b*sin(tau*j/n),
                           z+(1.5*cos(2*tau*j/n) if z in (143, 146) else 0))) for j in range(n)])
    panel(port(beam[5], beam[6], 4), up, "gold", 39, 19, crown[0])
    band(crown, "finial", 106, 51, levels=[(z-137)/18 for a, b, z in outline])
    panel(crown[-1], up, "gold", 11, 11, centre=(0, 0, 156), plane=False)

    def tassel(x, upper):
        # Each bow returns to the same knot through a second opening.
        knot = [box(x, 0, 2, 1.65, z) for z in (91.4, 93.4, 95.4, 97.4)]
        band(knot, "red", 33, 15, skip={(0, 1), (2, 1), (0, 3), (2, 3)})
        for s, face in ((-1, 3), (1, 1)):
            rows = [port(knot[2], knot[3], face)]
            path = [(3.9, 96.6, .1, 1.05), (6.5, 96.35, .41, 1), (8.1, 95.4, .98, .5),
                    (8.6, 93.7, 1, 0), (8, 91.8, .65, -.67), (6.1, 91.2, -.09, -1),
                    (3.8, 91.9, -.3, -.89)]
            if low:
                path = [path[i] for i in (1, 3, 5)]
            for d, z, dx, dz in path:
                rows.append([add((x+s*(d+t*dx), s*y, z+t*dz)) for t, y in
                             ((-1, -1.02), (-1, 1.02), (1, 1.02), (1, -1.02))])
            rows.append(port(knot[0], knot[1], face)[::-1])
            band(rows, "red", 21, 47)

        n = 6 if low else 10
        shape = [(7.5, 50), (7.3, 56), (5.7, 80), (3.1, 84), (5.1, 87),
                 (4.6, 89), (1.3, 90), (1.3, 91.4)]
        if low:
            shape = [shape[i] for i in (0, 2, 3, 4, 6, 7)]
        skirt = [ring(x, 0, r, z, n) for r, z in shape]
        panel(skirt[0][::-1], down, "red", 22, 22, centre=(x, 0, 50))
        band(skirt, "silk", 83, 92, levels=[(z-50)/41.4 for _, z in shape])
        panel(knot[0][::-1], down, "red", 11, 10, skirt[-1][::-1])
        cord = [ring(x, 0, 1.3, z, n) for z in (97.4, 125)]
        panel(knot[-1], up, "red", 11, 10, cord[0])
        band(cord, "red", 19, 42)
        panel(upper, down, "black", 36, 18, cord[-1][::-1])

    for x, i in ((-70, 3), (70, 7)):
        tassel(x, port(beam[i], beam[i+1], 0))

    uv, regions = [None]*len(faces), []
    # Identical reservations at both detail levels keep each part in its
    # original baked swatch. Extend the finish into the gutter on each side.
    x = y = row = 0
    pad = PAD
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
    colour = np.zeros((SIZE, SIZE, 3), dtype=np.float32)
    rough = np.full((SIZE, SIZE), .32, dtype=np.float32)
    metal = np.zeros_like(rough)
    height = np.zeros_like(rough)
    rng = np.random.default_rng(1756)
    for kind, x, y, w, h in palanquin()[-1]:
        dst = np.s_[y:y+h, x:x+w]
        v, u = np.mgrid[:h, :w]
        sw, sh = w-2*PAD, h-2*PAD
        u = np.clip((u+.5-PAD)/sw, 0, 1)
        v = np.clip((v+.5-PAD)/sh, 0, 1)
        noise = rng.standard_normal(u.shape)

        def pigment(mask, tint, polish=.3, alloy=0., relief=0.):
            blend = np.clip(mask, 0, 1)
            colour[dst] += blend[..., None]*(tint-colour[dst])
            metal[dst] += blend*(alloy-metal[dst])
            rough[dst] += blend*(polish-rough[dst])
            height[dst] += blend*(relief-height[dst])

        def line(d, r, scale):
            return np.clip(.5+(r-np.abs(d))*scale, 0, 1)

        def foil(mask, weight=1.):
            glint = 1+.032*noise+.055*np.sin(41*u+23*v)
            pigment(mask, np.minimum(1., glint[..., None]*(.88, .493, .107)*weight), .295, .82, .29)

        def plum(xpos, ypos, r, angle=0):
            a, b = (u-xpos)*sw/r, (v-ypos)*sh/r
            t = np.arctan2(b, a)+angle
            d = np.hypot(a, b)
            petal = .87+.135*np.cos(5*t)-.045*np.cos(10*t)
            foil(.5+(petal-d)*r)
            core = .29+.105*np.cos(10*t)
            pigment((core-d)*r+.45, (.34, .067, .016), .38, .48, .18)
            foil((.13-d)*r+.5, 1.06)

        def branch(nodes, width):
            for (a, b), (c, d) in zip(nodes, nodes[1:]):
                dx, dy = sw*(c-a), sh*(d-b)
                t = np.clip(((u-a)*sw*dx+(v-b)*sh*dy)/(dx*dx+dy*dy), 0, 1)
                j = np.hypot(sw*(u-a)-t*dx, sh*(v-b)-t*dy)
                foil(width*(1-.4*t)+.5-j, .87)
                width *= .78

        red = (.46, .013, .008)
        pigment(np.ones_like(u), (.012, .009, .011), .23, .025)
        if kind in ("spray", "blind", "window"):
            border = np.minimum(np.minimum(u, 1-u)*sw, np.minimum(v, 1-v)*sh)
            pigment(line(border-7, 2, 1), (.202, .017, .009))
            foil(line(border-5, 1.2, 1))
            foil(line(border-11, .7, 1))
            sx, sy = np.minimum(u, 1-u)*sw, np.minimum(v, 1-v)*sh
            foil((sx < .12*sw) & (sy < .09*sh))
            pigment(line(np.hypot(sx-13, sy-7), 2, 1), (.383, .138, .041))
            if kind != "spray":
                inlay = np.minimum((.335-np.abs(u-.5))*sw, (.228-np.abs(v-.665))*sh)
                foil(inlay+4)
                weave = .87+.12*np.sin(tau*v*41)+.027*np.cos(tau*u*26)
                pigment(inlay, weave[..., None]*(.832, .499, .158), .54, 0, .075*weave)
                pigment((inlay > 0) & (np.cos(tau*(u-.5)*9) > .93), (.38, .16, .034), .42)
                cords = line(np.abs(u-.5)-.272, .016, sw)
                pigment(cords*((v > .343) & (v < .925)), red, .32, 0, .36)
                foil(cords*line(v-.453, .011, sh))
                branch([(.16, .146), (.38, .17), (.579, .296), (.78, .244)], 2.25)
                branch([(.44, .196), (.36, .302), (.25, .335)], 1.6)
                for a, b, r in ((.237, .21, .037), (.322, .307, .048), (.512, .25, .061),
                                (.61, .317, .042), (.72, .235, .054), (.789, .156, .028)):
                    plum(a, b, r*sw, 6*a)
                for a in (.228, .772):
                    pigment(line(u-a, .023, sw)*line(v-.306, .052, sh), red)
                    foil(line(u-a, .023, sw)*line(v-.348, .009, sh))
            else:
                branch([(.122, .049), (.264, .298), (.45, .396), (.495, .535), (.683, .658),
                        (.76, .801), (.876, .862)], 5.)
                branch([(.443, .374), (.385, .569), (.257, .656), (.139, .835)], 2.75)
                branch([(.391, .363), (.635, .321), (.738, .382), (.861, .33)], 2.8)
                branch([(.277, .29), (.186, .408), (.195, .531)], 1.8)
                branch([(.693, .437), (.799, .552), (.854, .606)], 1.6)
                plum(.206, .461, .044*sw, .61)
                plum(.789, .524, .049*sw, .41)
                plum(.854, .606, .03*sw, .7)
                branch([(.554, .579), (.55, .726), (.46, .83)], 1.85)
                for a, b, r in ((.21, .72, .056), (.256, .568, .041), (.336, .641, .079),
                                (.444, .486, .06), (.322, .352, .046), (.577, .354, .077),
                                (.69, .397, .043), (.735, .236, .058), (.815, .357, .044),
                                (.553, .682, .059), (.662, .604, .082), (.75, .754, .061),
                                (.866, .825, .041), (.465, .826, .047), (.21, .266, .051)):
                    plum(a, b, sw*r, a*13)
        elif kind in ("boss", "gold"):
            foil(np.ones_like(u))
            if kind == "boss":
                foil(line(np.hypot(u-.5, v-.5)-.342, .065, sw), .67)
        elif kind == "gable":
            foil(line(v-.86, .063, sh))
            foil(line(v-.72, .022, sh))
            foil(line(v-.083, .039, sh))
            branch([(.236, .36), (.39, .46), (.581, .312), (.762, .49)], 1.7)
            for a, b, r in ((.31, .467, .109), (.374, .353, .097), (.502, .432, .193),
                            (.642, .436, .11), (.714, .382, .085)):
                plum(a, b, sh*r, 23*a)
            foil(line(np.minimum(u, 1-u), .04, sw))
        elif kind == "roof":
            seam = np.sin(tau*u*17)**10
            height[dst] += .12*seam
            foil(line(np.minimum(u, 1-u)-.026, .012, sw))
            foil(line(np.minimum(v, 1-v)-.031, .013, sh))
        elif kind == "edge":
            foil(line(np.minimum(v, 1-v)-.167, .048, sh))
            foil(line(np.minimum(u, 1-u), .087, sw))
        elif kind in ("silk", "red"):
            fibre = .84+.12*np.sin(tau*u*19)+.048*noise
            pigment(np.ones_like(u), fibre[..., None]*red, .454, 0, fibre*.47)
            if kind == "silk":
                foil(line(v-.806, .02, sh))
                foil(line(v-.94, .024, sh))
        elif kind == "finial":
            groove = np.sin(tau*u*8)**6
            foil(np.ones_like(u))
            height[dst] -= .23*groove
            colour[dst] *= (1-.27*groove)[..., None]
        elif kind == "pole":
            d = np.minimum(v, 1-v)
            foil(line(d, .097, sh))
            foil(line(d-.117, .005, sh))
            pigment(line(d-.161, .014, sh), red, .32, 0, .3)
            foil(line(d-.161, .0045, sh))
            groove = np.sin(tau*u*6)**4*np.sin(tau*d*11)**2
            height[dst] -= .32*groove*(d < .094)
        elif kind == "casing":
            foil(line(np.minimum(v, 1-v), .032, sh))
            pigment(line(np.minimum(u, 1-u)-.016, .006, sw), (.23, .009, .005))
        elif kind == "edging":
            pigment(line(v-.812, .178, sh), (.21, .014, .005), .25)
            foil(line(v-.49, .154, sh))
        elif kind == "moulding":
            d = np.abs((u+.125) % .25-.125)
            foil(line(d, .045, sw))
            foil(line(v-.5, .055, sh))
            pigment(line(d-.023, .004, sw)*line(v-.5, .093, sh), (.373, .121, .012), .4, .62)
        rough[dst] += noise*.014
    dy, dx = np.gradient(height)
    normal = np.stack((-dx, -dy, np.ones_like(height)), axis=-1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    return np.dstack((colour, metal)), np.dstack((.5+.5*normal, rough))


def finishes():
    mat = bpy.data.materials.new("Lacquer and gold leaf")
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
        image = bpy.data.images.new("Palanquin "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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
    points, faces, _, _, _ = palanquin(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Palanquin", bm, mat, auto_smooth_deg=48)
    apply_all_modifiers(obj)
    return obj


def build():
    bpy.context.scene.render.bake.margin_type = 'EXTEND'
    boxes = [((0, 0, .0545), (.102, .076, .087)),
             ((0, 0, .104), (.13, .082, .012)),
             ((0, 0, .1175), (.059, .082, .015)),
             ((0, 0, .131), (.205, .012, .012)),
             ((0, 0, .1465), (.016, .01, .019))]
    for s in (-1, 1):
        boxes.append(((s*.07, 0, .074), (.013, .013, .048)))
        for y in (-.029, .029):
            boxes.append(((s*.041, y, .0055), (.011, .011, .011)))
    return {"objects": [model(finishes())], "collider_boxes": boxes}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv, flat, _ = palanquin(low)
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
