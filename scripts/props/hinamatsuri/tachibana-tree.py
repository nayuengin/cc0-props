"""A miniature tachibana citrus tree with three orange fruits and five-petalled white flowers in a slatted wooden planter."""
from math import cos, dist, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object

PROP_META = {
    "id": "tachibana-tree", "category": "hinamatsuri", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "雛飾りの右近の橘", "name_en": "Hina Festival Tachibana Tree",
    "tags": ["ひな祭り", "雛飾り", "ひな道具", "hinamatsuri", "doll festival", "橘", "みかん", "花", "植物", "tachibana", "citrus", "tree"],
    "description_ja": "木の格子に植えた雛飾りの橘です。濃緑の葉の間に白い五弁の花が咲き、橙色の実が三つなっています。",
    "description_en": "A miniature tachibana citrus tree with three orange fruits and five-petalled white flowers in a slatted wooden planter.",
    "collider_mode": "boxes", "ao_samples": 512, "studio_backdrop": (.375, .347, .313),
    "closeup_targets": [
        ("Fruit", (0, -.033, .122), (.047, -.088, .046)),
        ("Blossom", (-.036, -.025, .125), (-.062, -.093, .025)),
        ("Planter", (0, -.023, .039), (.058, -.103, .049)),
    ],
}

SIZE, PAD, DENSITY = 1024, 8, 1.0


def tachibana(low=False, fruit_normals=None):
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

    def box(x, y, w, d, z):
        return [add((x+u, y+v, z)) for u, v in ((-w, -d), (w, -d), (w, d), (-w, d))]

    def wall(row, kind, w, h):
        tile(kind, w, h)(row, [(0, 0), (1, 0), (1, 1), (0, 1)], True)

    # The fluted boards are cut into all four sides. Both ledges close
    # against the full profile of the boards, including the slot bottoms.
    sole = [[add((x, y, 4)) for x in (-36, 0, 36)] for y in (-36, 0, 36)]
    for i, y in enumerate((-27, 27)):
        for j, x in enumerate((-27, 27)):
            foot = [box(x, y, 7.3, 7.3, z) for z in (0, 4)]
            wall(foot[0][::-1], "wood", 18, 18)
            band(foot, "foot", 78, 9)
            panel(port(sole[i], sole[i+1], j)[::-1], down, "wood", 46, 46, foot[-1][::-1])
    base = sole[0]+[sole[1][2]]+sole[2][::-1]+[sole[1][0]]

    def turn(profile, z):
        return [add((a*u+b*d, b*u-a*d, z)) for a, b in ((1, 0), (0, 1), (-1, 0), (0, -1))
                for u, d in profile]

    slots = (-20, -12, -4, 4, 12, 20)
    section = [(-32, 32)]+[(x+u, d) for x in slots
                           for u, d in [(-1.55, 32), (0, 28.6), (1.55, 32)]]
    lattice = [turn(section, z) for z in (11, 39)]
    band(lattice, "lattice", 614, 47, plane=range(76))
    sill = turn([(-36, 36), (0, 36)], 11)
    band([base, sill], "rail", 438, 14)
    cap = [box(0, 0, 35, 35, z) for z in (39, 46)]
    for row, edge, direction in ((sill, lattice[0], 1), (cap[0], lattice[1], -1)):
        notch = [k for k in range(len(edge)) if k % 19 in (2, 5, 8, 11, 14, 17)]
        loop = [p for i, p in enumerate(edge) if i not in notch]
        project = lambda x, y, z: (x, y*direction)
        panel(row[::direction], project, "wood", 98, 98, loop[::direction])
        draw = tile("foot", 98, 98)
        for i in notch:
            q = [edge[i-1], edge[i+1], edge[i]][::direction]
            draw(q, [(.5+points[p][0]/68, .5+direction*points[p][1]/68) for p in q], True)
    band(cap, "rail", 438, 14)
    rim = [box(0, 0, 28, 28, z) for z in (46, 41)]
    panel(cap[-1], up, "wood", 108, 108, rim[0])
    band(rim, "foot", 256, 11)

    # The trunk feeds each spray through a separate opening between two
    # consecutive nodes. The wood, petioles and blades form a single shell.
    trunk = [[add((x+r*cos(tau*(i-.5)/8), y+r*sin(tau*(i-.5)/8), z)) for i in range(8)]
             for x, y, z, r in ((0, 0, 41, 8.5), (-1, 1, 55, 7.3), (1, 1, 66, 6.7),
                                (0, 2, 80, 6), (-2, 1, 93, 5.8), (1, 1, 105, 5.2),
                                (0, 0, 118, 4.3), (-1, 1, 129, 3.5), (1, 0, 136, 2.9))]
    panel(rim[-1], up, "soil", 104, 104, trunk[0])

    def unit(a):
        return a/np.linalg.norm(a)

    def centre(q):
        return np.mean([points[i] for i in q], axis=0)

    def orient(q, frame):
        # Cyclically match the four corners of a shoot to its parent.
        return min([q[i:]+q[:i] for i in range(4)],
                   key=lambda f: sum(dist(points[a], b)**2 for a, b in zip(f, frame)))

    def square(c, u, v, r):
        return [c+r*d for d in (-u-v, u-v, u+v, -u+v)]

    def leaf(q, end, width=9.2):
        c = centre(q)
        a = np.array(end)-c
        axis = unit(a)
        # Fold the blade along the midrib. Both the exposed and underside
        # of each leaf have dedicated islands, with the tip at the top.
        normal = unit(np.array([.33*c[0], .85*c[1]+(-16 if c[1] < 6 else 16), 15.]))
        u = unit(np.cross(normal, axis))
        v = np.cross(axis, u)
        pa, pb, pc, pd = [np.asarray(points[p]) for p in q]
        out = unit(np.cross(pc-pa, pd-pb))
        curve = min(4, .128*np.linalg.norm(a))
        rows, levels = [], [0.]
        for t, scale in ([(.43, 1)] if low else [(.43, 1), (.76, .74)]):
            mid = c+a*t+v*curve*4*t*(1-t)+(out-axis)*6.5*(1-t)
            frame = [mid-u*width*scale, mid-.9*v, mid+u*width*scale, mid+2.1*v]
            if not rows:
                rows.append(orient(q, frame))
            rows.append([add(p) for p in frame])
            levels.append(t)
        tip = add(end)
        for i in (0, 2):
            draw = tile("underside" if i == 0 else "leaf", 46, 76)
            for j in (i, i+1):
                left, right = .5*(j-i), .5*(j-i+1)
                for k, (ra, rb) in enumerate(zip(rows, rows[1:])):
                    y, z = levels[k:k+2]
                    quad = port(ra, rb, j)
                    st = [(left, y), (right, y), (right, z), (left, z)]
                    # Resolve the twist where the square petiole meets the blade.
                    if k == 0:
                        abc = np.asarray([points[p] for p in quad])
                        e = np.roll(abc, -1, axis=0)-abc
                        normals = np.cross(np.roll(e, 1, axis=0), e)
                        normals /= np.linalg.norm(normals, axis=1, keepdims=True)
                        d = int(normals[1]@normals[3] > normals[0]@normals[2])
                        for r in (d, d+2):
                            order = (r-1, r, (r+1) % 4)
                            draw([quad[i] for i in order], [st[i] for i in order])
                    else:
                        draw(quad, st)
                draw((rows[-1][j], rows[-1][(j+1) % 4], tip),
                     [(left, levels[-1]), (right, levels[-1]), (.5, 1)])

    def neck(q, circle, kind):
        # Join a square stalk to its flared end without duplicating vertices.
        n = len(circle)
        q = orient(q, [points[circle[round(j*n/4)]] for j in range(4)])
        draw = tile(kind, 38, 23)
        i = k = 0
        while i < 4 or k < n:
            a, b = i/4, k/n
            if i < 4 and (k == n or (i+.5)/4 <= (k+.5)/n):
                draw((q[i], q[(i+1) % 4], circle[k % n]), [(a, 0), (a+.25, 0), (b, 1)])
                i += 1
            else:
                draw((q[i % 4], circle[(k+1) % n], circle[k]), [(a, 0), ((k+1)/n, 1), (b, 1)])
                k += 1

    def citrus(q, end):
        c = np.array(end)
        axis = unit(c-centre(q))
        u = unit(np.cross((0, 0, 1), axis))
        v = np.cross(axis, u)
        n = 8 if low else 12
        start = len(points)
        rows = []
        angles = [13, 47, 96, 143] if low else [13, 46, 80, 114, 147]
        for t in angles:
            theta = t*pi/180
            rows.append([add(c-10.8*cos(theta)*axis+
                             11.4*sin(theta)*(u*cos(tau*j/n)+v*sin(tau*j/n))) for j in range(n)])
        neck(q, rows[0], "calyx")
        band(rows, "fruit", 157, 62, levels=[(a-13)/134 for a in angles])
        panel(rows[-1], lambda *p: (u@p, v@p), "peel", 36, 36, centre=c+axis*10.8, plane=False)

        # Use the ellipsoid gradient so the zest has continuous highlights
        # across both the equator and the polar cap at each level of detail.
        if fruit_normals is not None:
            for p in range(start, len(points)):
                d = points[p]-c
                fruit_normals[p] = tuple(unit(d+axis*(d@axis)*((11.4/10.8)**2-1)))

    def blossom(q, end):
        c = np.array(end)
        axis = unit(np.array([.004*c[0], np.sign(c[1]), .51]))
        u = unit(np.cross((0, 0, 1), axis))
        v = np.cross(axis, u)
        frame = square(c-axis*3.6, u, v, 1.17)
        stalk = [add(p) for p in frame]
        band([orient(q, frame), stalk], "twig", 28, 42)
        n = 3
        petals = []
        for z, w in ((-.9, .94), (.6, 1.)):
            row = []
            for i in range(5*n):
                theta = tau*i/(5*n)
                r = 7.4 if i % n else 4.15
                row.append(add(c+w*r*(u*cos(theta)+v*sin(theta))+axis*z))
            petals.append(row)
        neck(stalk, petals[0], "white")
        band(petals, "white", 83, 9)
        panel(petals[-1], lambda *p: (u@p, v@p), "bloom", 55, 55,
              centre=c-.6*axis, plane=False)

    openings = set()

    def outlet(i, j):
        openings.add((i, j))
        return port(trunk[i], trunk[i+1], j)

    def spray(i, j, end, tips):
        q = outlet(i, j)
        c = centre(q)
        a = np.array(end)-c
        u = unit(np.cross((0, 0, 1), a))
        v = np.cross(unit(a), u)
        rows = [[add(p) for p in square(c+t*a, u, v, r)] for t, r in ((.64, 2.6), (1, 2))]
        band([q, rows[0]], "twig", 54, 57)
        for k, (organ, target) in enumerate(tips):
            organ(port(*rows, k) if k < 4 else rows[1], target)

    # The two lower sprays fan out almost horizontally above the planter.
    spray(1, 4, (-33, 5, 79), [
        (leaf, (-36, 3, 56)), (leaf, (-48, -23, 69)), (leaf, (-35, 8, 105)),
        (leaf, (-35, 29, 80)), (leaf, (-67, 4, 67))])
    spray(1, 0, (35, 3, 80), [
        (leaf, (36, 2, 58)), (leaf, (36, 28, 81)), (leaf, (45, 6, 103)),
        (leaf, (49, -21, 70)), (leaf, (67, 5, 67))])
    spray(2, 2, (0, 19, 93), [
        (leaf, (0, 36, 64)), (leaf, (-24, 25, 94)), (leaf, (1, 6, 112)),
        (leaf, (26, 26, 96)), (leaf, (6, 48, 94))])
    rear_tip = len(points)-1
    leaf(outlet(1, 6), (2, -27, 61), 7.9)
    spray(3, 5, (-31, -14, 107), [
        (citrus, (-32, -24, 91)), (leaf, (-14, -31, 114)), (blossom, (-36, -25, 125)),
        (leaf, (-52, 8, 115)), (leaf, (-61, -21, 97))])
    spray(3, 7, (32, -14, 113), [
        (citrus, (36, -28, 98)), (leaf, (51, 12, 117)), (blossom, (32, -24, 128)),
        (leaf, (17, -31, 121)), (leaf, (62, -17, 105))])
    spray(5, 3, (-22, 11, 126), [
        (leaf, (-28, 14, 99)), (leaf, (-14, -13, 132)), (blossom, (-24, 23, 138)),
        (leaf, (-33, 36, 117)), (leaf, (-54, 15, 126))])
    spray(5, 1, (24, 9, 127), [
        (leaf, (21, 12, 99)), (leaf, (31, 36, 121)), (leaf, (39, 10, 149)),
        (leaf, (26, -12, 139)), (leaf, (56, 14, 128))])
    spray(6, 6, (0, -23, 131), [
        (leaf, (-2, -16, 95)), (leaf, (25, -20, 126)), (leaf, (6, -24, 148)),
        (leaf, (-22, -30, 135)), (citrus, (0, -37, 122))])
    leaf(outlet(7, 4), (-20, 3, 157))
    leaf(outlet(7, 0), (21, -3, 153))
    leaf(outlet(2, 5), (-23, -24, 82))
    leaf(outlet(2, 7), (25, -21, 85))
    leaf(outlet(3, 6), (14, -26, 96))
    # Balance the canopy about the planter, even as the fruit tessellation changes.
    points[rear_tip] = (6, -min(p[1] for p in points), 94)
    panel(trunk[-1], up, "twig", 18, 18, centre=(1, 0, 136))
    band(trunk, "bark", 108, 192, skip=openings)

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
    for kind, x, y, w, h in tachibana()[-1]:
        dst = np.s_[y:y+h, x:x+w]
        v, u = np.mgrid[:h, :w]
        sw, sh = w-2*PAD, h-2*PAD
        u = np.clip((u+.5-PAD)/sw, 0, 1)
        v = np.clip((v+.5-PAD)/sh, 0, 1)
        noise = rng.standard_normal(u.shape)
        if kind in ("wood", "lattice", "rail", "foot"):
            # Long grain follows the timber of the posts and the two rails.
            s, t = (u, v) if kind == "lattice" else (v, u)
            width = sw if kind == "lattice" else sh
            warp = .7*np.sin(4*t+7*s)+.53*np.cos(9*t-21*s)
            fibre = np.sin(.83*s*width+warp)+.46*np.cos(2.41*s*width+warp)
            grain = 1+.062*fibre+.028*noise
            if kind == "lattice":
                half = np.hypot(1.55, 3.4)
                pitch = 8+2*(half-1.55)
                pos = (u*4 % 1)*(16+6*pitch)
                d = np.minimum.reduce([np.abs(pos-8-(i+.5)*pitch) for i in range(6)])
                grain *= .23+.77*np.clip(d/half, 0, 1)
            rgb = grain[..., None]*(.681, .386, .159)
            if kind == "rail":
                xpin = np.minimum(u*4 % 1, 1-u*4 % 1)
                radius = np.hypot((xpin-.097)*sw/4, (v-.5)*sh)
                pin = np.clip(2.3-radius, 0, 1)
                rgb += pin[..., None]*((.646, .332, .073)-rgb)
                metal[dst] = .64*pin
                height[dst] += .33*pin
            rough[dst] = .484+.019*noise
            height[dst] += .027*fibre
        elif kind in ("twig", "bark", "soil"):
            texture = .21*noise
            if kind != "soil":
                t = sw*u*.812+np.sin(6*v+19*u)+.57*np.sin(14*v+4*u)
                texture += .22*np.sin(t)+.185*np.cos(1.94*t)
            base = (.138, .057, .019) if kind != "soil" else (.042, .022, .009)
            rgb = (1+np.clip(texture, -.64, .68))[..., None]*base
            height[dst] += .29*texture
            rough[dst] = .73+.033*noise
        elif kind in ("underside", "leaf"):
            side = np.abs(u-.5)
            midrib = np.clip(1.81-side*sw, 0, 1)
            veins = np.cos(tau*(v-.51*side+.24*side**2)*6)**12
            variation = rng.uniform(.81, 1.16)
            base = (.047, .131, .017) if kind == "underside" else (.031, .104, .009)
            leaf = variation*(.81+.29*v+.16*veins+.018*noise)
            rgb = leaf[..., None]*base
            rgb += midrib[..., None]*(.088, .083, .012)
            rough[dst] = (.431 if kind == "underside" else .31)+.011*noise
            height[dst] = .166*midrib+.065*veins+.008*noise
        elif kind in ("fruit", "peel", "calyx"):
            pits = np.clip(-.78-noise, 0, 1)
            rgb = (1-.078*pits+.014*noise)[..., None]*(.927, .329, .006)
            if kind != "peel":
                d = np.ones_like(u) if kind == "calyx" else np.clip((.029+.041*np.cos(tau*6*u)-v)*sh+.5, 0, 1)
                rgb += d[..., None]*((.083, .158, .017)-rgb)
            rough[dst] = .344+.022*noise
            height[dst] = -.164*pits
        else:
            rgb = np.ones((h, w, 3))*(.956, .928, .818)
            if kind == "bloom":
                t = np.arctan2(v-.5, u-.5)
                r = np.hypot(u-.5, v-.5)
                pollen = np.clip((.146+.029*np.sin(10*t)-r)*sw+.5, 0, 1)
                rgb += pollen[..., None]*((.939, .421, .024)-rgb)
                height[dst] = .22*pollen+.04*np.sin(10*t)
            rough[dst] = .46
        colour[dst] = np.clip(rgb, 0, 1)
    dy, dx = np.gradient(height)
    normal = np.stack((-dx, -dy, np.ones_like(height)), axis=-1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    return np.dstack((colour, metal)), np.dstack((.5+.5*normal, rough))


def finishes():
    mat = bpy.data.materials.new("Tachibana foliage and cypress")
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
        image = bpy.data.images.new("Tachibana tree "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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
    points, faces, _, _, _ = tachibana(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Tachibana tree", bm, mat, auto_smooth_deg=48)
    apply_all_modifiers(obj)
    return obj


def build():
    bpy.context.scene.render.bake.margin_type = 'EXTEND'
    boxes = [((0, 0, .025), (.072, .072, .042)),
             ((0, 0, .06), (.015, .015, .028)),
             ((0, 0, .096), (.105, .059, .05)),
             ((0, 0, .13), (.068, .048, .027))]
    for x in (-.027, .027):
        for y in (-.027, .027):
            boxes.append(((x, y, .002), (.0146, .0146, .004)))
    return {"objects": [model(finishes())], "collider_boxes": boxes}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    fruit_normals = {}
    points, faces, uv, flat, _ = tachibana(low, fruit_normals)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    charts = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    normals = [tuple(c.vector) for c in mesh.corner_normals]
    for f in mesh.polygons:
        chart = charts[frozenset(f.vertices)]
        planar = frozenset(f.vertices) in flat
        for loop, vertex in zip(f.loop_indices, f.vertices):
            if all(v in fruit_normals for v in f.vertices):
                normals[loop] = fruit_normals[vertex]
            elif planar or f.normal.dot(normals[loop]) <= 0:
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
