"""A miniature court carriage for the Doll Festival, with gilded plum boughs, spoked wheels and a pair of propped shafts."""
from math import cos, dist, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object

PROP_META = {
    "id": "hina-ox-cart", "category": "hinamatsuri", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "雛飾りの御所車", "name_en": "Hina Festival Ox Cart",
    "tags": ["ひな祭り", "雛飾り", "ひな道具", "hinamatsuri", "doll festival", "御所車", "牛車", "蒔絵", "ox cart", "lacquer"],
    "description_ja": "反り屋根と黒漆の車体に金の梅を描いた雛飾りの御所車です。透かしの車輪と二本の長柄を支える脚が付いています。",
    "description_en": "A miniature court carriage for the Doll Festival, with gilded plum boughs, spoked wheels and a pair of propped shafts.",
    "collider_mode": "boxes", "ao_samples": 512, "studio_backdrop": (.375, .347, .313),
    "closeup_targets": [
        ("Wheel", (-.052, -.061, .05), (.046, -.133, .05)),
        ("Eaves", (-.082, -.057, .129), (-.061, -.127, .048)),
        ("Shaft", (.082, -.038, .044), (.05, -.083, .046)),
    ],
}

SIZE, PAD, DENSITY = 1024, 8, 1.22


def cart(low=False):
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

    def box(x, y, w, d, z):
        return [add((x+u, y+v, z)) for u, v in ((-w, -d), (w, -d), (w, d), (-w, d))]

    def ring(x, y, r, z, n):
        return [add((x+r*cos(tau*i/n), y+r*sin(tau*i/n), z)) for i in range(n)]

    def wall(row, kind, w, h):
        tile(kind, w, h)(row, [(0, 0), (1, 0), (1, 1), (0, 1)], True)

    # Two openings at the front of the sill accept the shafts. The wheels
    # run on the same transverse axis, with real air between the spokes.
    sill = [[add((x, y, z)) for x, y in ((-54, -48), (54, -48), (54, 0),
                                         (54, 48), (-54, 48))] for z in (40, 61)]
    panel(sill[0][::-1], down, "black", 94, 76, centre=(0, 0, 40))
    wall(port(*sill, 4), "rail", 125, 30)
    for s in (-1, 1):
        shaft = [[add((x, s*38+y, z)) for y, z in ((-4.5, 45), (4.5, 45), (4.5, 55), (-4.5, 55))]
                 for x in (54, 128, 140, 171)]
        panel(port(*sill, 1 if s < 0 else 2), side, "rail", 68, 30, shaft[0])
        band(shaft, "shaft", 64, 152, skip={(1, 0)}, levels=[0, 74/117, 86/117, 1])
        wall(shaft[-1], "gold", 16, 16)
        foot = [box(134, s*38, 6, 4.5, 0), box(134, s*38, 5.4, 4.3, 6),
                box(134, s*38, 4, 3, 38), [shaft[1][0], shaft[2][0], shaft[2][1], shaft[1][1]]]
        band(foot, "foot", 62, 64)
        wall(foot[0][::-1], "gold", 15, 10)

        def axle(r, depth, spread=None, n=24):
            def theta(i):
                return (tau*(i//2)+(1 if i % 2 else -1)*spread)/12 if spread else tau*i/n
            return [add((-s*r*cos(theta(i)), s*depth, max(0, 50+r*sin(theta(i))))) for i in range(n)]

        arbor = [axle(7, y, n=8) for y in (48, 54)]
        panel(port(*sill, 0 if s < 0 else 3), lambda x, y, z: (-s*x, z),
              "rail", 128, 28, arbor[0])
        band(arbor, "gold", 51, 11)

        def wheel(depth):
            return (axle(50/cos(pi/24), depth, pi/2),
                    axle(43, depth, .54), axle(11, depth, 1.54))

        rear, face = wheel(54), wheel(63.5)
        openings = {(0, i) for i in range(0, 24, 2)}
        band([rear[0], face[0]], "tyre", 292, 19)
        band([face[1], rear[1]], "black", 205, 14, skip=openings)
        band([rear[2], face[2]], "gold", 90, 14, skip=openings)
        for rings, normal in ((rear, -s), (face, s)):
            draw = tile("wheel", 170, 170)
            for k in range(2):
                for i in range(0, 24, k+1):
                    q = port(rings[k], rings[k+1], i)
                    if rings is rear:
                        q.reverse()
                    draw(q, [(.5-normal*points[p][0]/100, points[p][2]/100) for p in q], True)
        # Give each blade its own thickness strip in the atlas.
        for i in range(24):
            q = [face[1][i], face[2][i], rear[2][i], rear[1][i]]
            wall(q if i % 2 == 0 else q[::-1], "black", 32, 9)
        panel(rear[2][::-1], lambda x, y, z: (s*x, z), "gold", 25, 25, arbor[1][::-1])
        n = 8 if low else 16
        hub = [axle(r, z, n=n) for r, z in
               ([(9, 63.5), (6, 67.5)] if low else [(9, 63.5), (8.5, 65), (6, 65.7), (5.2, 67.5)])]
        project = lambda x, y, z: (-s*x, z)
        panel(face[2], project, "gold", 32, 32, hub[0])
        band(hub, "gold", 74, 11)
        panel(hub[-1], project, "boss", 22, 22, centre=(0, s*67.5, 50))

    bottom, top = [box(0, 0, 50, 46, z) for z in (61, 132)]
    panel(sill[-1], up, "gold", 98, 95, bottom)
    for i, style in enumerate(("blind", "window", "spray", "window")):
        wall(port(bottom, top, i), style, 196 if i % 2 == 0 else 162, 142)

    # The upswept eaves and broad ridge share a continuous roof skin.
    profile = [(8, 165), (16, 162), (24, 157), (33, 151), (41, 146), (49, 144), (57, 144), (63, 146), (67, 150)]
    if low:
        profile = profile[::2]
    profile = [(-x, z) for x, z in profile[::-1]]+profile
    ys = [-62.5, -48, -8, 8, 62.5]
    width, depth, base = 134, 125, 132
    roof = [[add((x, y, z)) for x, z in profile] for y in ys]
    soffit = [[add((x, y, base)) if k in (0, len(profile)-1) or i in (0, 1, len(ys)-1) else None
               for k, (x, z) in enumerate(profile)] for i, y in enumerate(ys)]
    centre = len(profile)//2 - 1
    saddle = 2
    ridge = port(roof[saddle], roof[saddle+1], centre)
    draw = tile("roof", 202, 171)
    for i in range(len(roof)-1):
        for j in range(len(profile)-1):
            if i == saddle and j == centre:
                continue
            q = port(roof[i], roof[i+1], j)
            draw(q, [(.5+points[p][0]/width, .5+points[p][1]/depth) for p in q],
                 profile[j][1] == profile[j+1][1])
    for i in (0, -1):
        draw = tile("gable", 218, 56)
        for j in range(len(profile)-1):
            q = port(soffit[i], roof[i], j)
            if i == -1:
                q.reverse()
            draw(q, [(.5+points[p][0]/width*(1 if i == 0 else -1),
                      float(points[p][2] > base)) for p in q], True)
        draw = tile("edge", 160, 25)
        for j in range(len(ys)-1):
            q = [soffit[j][i], soffit[j+1][i], roof[j+1][i], roof[j][i]]
            if i == 0:
                q.reverse()
            draw(q, [(.5+points[p][1]/depth*(1 if i == -1 else -1),
                      float(points[p][2] > base)) for p in q], True)
    # Only keep the lower perimeter and the seam behind the tassels.
    start = 1
    rim = (soffit[start]+[r[-1] for r in soffit[start+1:-1]]+
           soffit[-1][::-1]+[r[0] for r in soffit[-2:start:-1]])
    panel(rim[::-1], down, "black", 141, 101, top[::-1])

    def tassel(x, y, upper):
        n = 5 if low else 8
        # A knotted cord, a turned head and a flared silk skirt.
        shape = [(5.6, 74), (5.5, 80), (4.4, 102), (2.5, 105), (4.1, 108), (3.4, 110), (1, 112), (1, 132)]
        if low:
            shape = [shape[i] for i in (0, 2, 3, 4, 6, 7)]
        shape[-1:-1] = [(1, 116), (3.1, 118.5), (2.8, 120.5), (1, 122)]
        rows = [ring(x, y, r, z, n) for r, z in shape]
        v = [(z-shape[0][1])/(shape[-1][1]-shape[0][1]) for _, z in shape]
        band(rows, "silk", 48, 86, levels=v)
        panel(rows[0][::-1], down, "red", 16, 16, centre=(x, y, shape[0][1]))
        panel(upper, down, "black", 72, 17, rows[-1][::-1])

    for a, b, x in ((0, centre+1, -54.5), (centre+1, len(profile)-1, 54.5)):
        tassel(x, -55.25, (soffit[0][a:b+1]+soffit[1][a:b+1][::-1])[::-1])

    n = 6 if low else 12
    crown = [ring(0, 0, r, z, n) for r, z in
             ([(7, 165), (5, 170), (2, 174)] if low else
              [(7, 165), (7.4, 166), (4.8, 167), (5, 170), (4.2, 172), (2, 174)])]
    panel(ridge, up, "gold", 25, 25, crown[0])
    band(crown, "gold", 57, 23)
    panel(crown[-1], up, "gold", 12, 12, centre=(0, 0, 174))

    points = [(x-52, y, z) for x, y, z in points]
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
    for kind, x, y, w, h in cart()[-1]:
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
                branch([(.155, .067), (.264, .25), (.45, .396), (.495, .535), (.683, .658),
                        (.76, .801), (.876, .862)], 5.)
                branch([(.443, .374), (.385, .569), (.257, .656), (.139, .835)], 2.75)
                branch([(.391, .363), (.635, .321), (.738, .382), (.861, .33)], 2.8)
                branch([(.554, .579), (.55, .726), (.46, .83)], 1.85)
                for a, b, r in ((.21, .72, .056), (.256, .568, .041), (.336, .641, .079),
                                (.444, .486, .06), (.322, .352, .046), (.577, .354, .077),
                                (.69, .397, .043), (.735, .236, .058), (.815, .357, .044),
                                (.553, .682, .059), (.662, .604, .082), (.75, .754, .061),
                                (.866, .825, .041), (.465, .826, .047), (.21, .266, .051)):
                    plum(a, b, sw*r, a*13)
        elif kind == "wheel":
            radius = np.hypot(u-.5, v-.5)
            foil(line(radius-.456, .02, sw))
            foil(line(radius-.485, .003, sw))
            foil((.111-radius)*sw+.5)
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
        elif kind in ("rail", "edge"):
            foil(line(np.minimum(v, 1-v)-.167, .048, sh))
            foil(line(np.minimum(u, 1-u), .087, sw))
        elif kind in ("silk", "red"):
            fibre = .84+.12*np.sin(tau*u*19)+.048*noise
            pigment(np.ones_like(u), fibre[..., None]*red, .454, 0, fibre*.47)
            if kind == "silk":
                foil(line(v-.536, .019, sh))
                foil(line(v-.623, .019, sh))
        elif kind == "foot":
            foil(line(np.minimum(v, 1-v), .258, sh))
        elif kind == "shaft":
            foil(line(v, .091, sh))
            foil(line(v-.999, .136, sh))
            foil(line(v-.684, .041, sh))
            foil(line(v-.833, .009, sh))
        rough[dst] += noise*.014
    dy, dx = np.gradient(height)
    normal = np.stack((-dx, -dy, np.ones_like(height)), axis=-1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    return np.dstack((colour, metal)), np.dstack((.5+.5*normal, rough))


def finishes():
    mat = bpy.data.materials.new("Black lacquer and gold")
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
        image = bpy.data.images.new("Ox cart "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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
    points, faces, _, _, _ = cart(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Ox cart", bm, mat, auto_smooth_deg=48)
    apply_all_modifiers(obj)
    return obj


def build():
    bpy.context.scene.render.bake.margin_type = 'EXTEND'
    boxes = [((-.052, 0, .086), (.108, .096, .092)),
             ((-.052, 0, .144), (.134, .125, .024)),
             ((-.052, 0, .165), (.029, .04, .018))]
    for s in (-1, 1):
        boxes.extend([((-.052, s*.059, .05), (.08, .017, .1)),
                      ((.0605, s*.038, .05), (.117, .009, .01)),
                      ((.082, s*.038, .0225), (.01, .008, .045))])
    return {"objects": [model(finishes())], "collider_boxes": boxes}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv, flat, _ = cart(low)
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
