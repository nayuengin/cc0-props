"""Japanese votive plaque with a rounded cord hole and a printed branch of plum."""
from math import atan2, cos, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object

PROP_META = {
    "id": "wooden-ema-board", "category": "new-year", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "初日の出と梅の絵馬", "name_en": "First Sunrise Ema Plaque",
    "tags": ["絵馬", "初詣", "正月", "神社", "梅", "初日の出", "祈願", "木札", "桧",
             "ema", "shrine", "new year", "plum blossom", "sunrise", "wooden plaque", "cypress"],
    "description_ja": "初日の出と紅白の梅を描いた幅14.8cmの絵馬です。裏は木目を生かした無地で、上部に直径1cmの紐通し穴があります。紐は付いていません。",
    "description_en": "A 14.8 cm wide cypress prayer plaque with red and white plum blossoms and the first sunrise of the year. The back is blank. A 1 cm hole is ready for a cord.",
    "collider_mode": "grounded_convex", "studio_backdrop": (.224, .201, .18),
    "closeup_targets": [
        ("Plum branch", (-.026, -.004, .029), (.003, -.091, .011)),
        ("Sun and ridge", (.031, -.004, .059), (.041, -.077, .019)),
        ("Cord hole", (0, 0, .083), (-.009, -.041, .002)),
        ("Cut end", (.072, 0, .043), (.067, -.031, -.02)),
    ],
    "cross_sections": [("Cord hole", "X", .001), ("Base bevel", "Z", .0006)],
}
SIZE = PROP_META["tex_res"]
# Centres of the corner radii in the plane of the plaque, in millimetres.
CORNERS = [(-68.1, 3), (68.1, 3), (71, 67), (0, 93), (-71, 67)]
BORE_Z = 83


def board(low=False):
    points, faces, uv = [], [], []

    def add(x, z, depth):
        points.append((x, -depth, z))
        return len(points)-1

    def face(f, coords):
        faces.append(f)
        uv.append([(u/SIZE, v/SIZE) for u, v in coords])

    def plane(f, front):
        if front:
            face(f, [(512+6.2*points[i][0], 405+6.2*points[i][2]) for i in f])
        else:
            f = f[::-1]
            face(f, [(300+3.66*points[i][0], 373-3.66*points[i][2]) for i in f])

    def bridge(outer, inner, front):
        # Partition the flat board at angular bisectors around the eccentric hole.
        def angle(i):
            return atan2(points[i][2]-BORE_Z, points[i][0]) % tau

        a, b = sorted(outer, key=angle), sorted(inner, key=angle)
        events = []
        for side, row in enumerate((a, b)):
            for j in range(len(row)):
                t, end = angle(row[j-1]), angle(row[j])
                events.append(((t+(end-t) % tau/2) % tau, side, j))
        events.sort()
        i, k = [next(j for _, s, j in reversed(events) if s == side) for side in range(2)]
        for _, side, j in events:
            if side:
                plane((a[i], b[j], b[k]), front)
                k = j
            else:
                plane((a[i], a[j], b[k]), front)
                i = j

    def strip(a, b, x0, x1, y0, y1):
        face((a[0], a[1], b[1], b[0]), [(x0, y0), (x1, y0), (x1, y1), (x0, y1)])

    steps = 4 if low else 8
    normals = [atan2(p[0]-c[0], c[1]-p[1]) for p, c in zip(CORNERS[-1:]+CORNERS, CORNERS)]
    corners = []
    for j, (x, z) in enumerate(CORNERS):
        a = normals[j]
        da = (normals[(j+1) % 5]-a) % tau
        angles = [a+da*i/steps for i in range(steps+1)]
        # Include the extrema of the tip and sides at both resolutions.
        if j >= 2:
            angles[{2: 1, 3: steps//2, 4: -2}[j]] = (j-2)*pi/2
        corners.extend((x, z, t) for t in angles)

    fillet = 2 if low else 4
    sides, holes = [], []
    for front in (False, True):
        direction = 1 if front else -1
        for i in range(fillet+1):
            angle = .5*pi*i/fillet
            r, d = 1.8+1.2*cos(angle), 3.3+1.2*sin(angle)
            outer = [add(x+r*cos(t), z+r*sin(t), direction*d) for x, z, t in corners]
            if not i:
                sides.append(outer)
            else:
                for j in range(len(outer)):
                    plane((prev[j-1], prev[j], outer[j], outer[j-1]), front)
            prev = outer

        count = 20 if low else 32
        for i in range(fillet+1):
            angle = .5*pi*i/fillet
            r, d = 5+.78*(1-sin(angle)), 3.72+.78*cos(angle)
            row = [add(r*cos(tau*j/count), BORE_Z+r*sin(tau*j/count), direction*d) for j in range(count)]
            if not i:
                bridge(outer, row, front)
            else:
                for j in range(count):
                    plane((prev[j-1], prev[j], row[j], row[j-1]), front)
            prev = row
        holes.append(row)

    # Keep one end-grain strip per cut. The seam falls on the rounded corner.
    for side in range(5):
        start = side*(steps+1)+steps//2
        idx = [(start+i) % len(corners) for i in range(steps+2)]
        run = [0.]
        for i, j in zip(idx, idx[1:]):
            x, _, z = points[sides[0][i]]
            u, _, w = points[sides[0][j]]
            run.append(run[-1]+np.hypot(x-u, z-w))
        y = 19+63*side
        for k, (i, j) in enumerate(zip(idx, idx[1:])):
            x0, x1 = [604+400*t/run[-1] for t in run[k:k+2]]
            strip(*[(row[i], row[j]) for row in sides], x0, x1, y, y+38)
    for j in range(count):
        k = (j+1) % count
        strip(*[(row[j], row[k]) for row in holes[::-1]], 604+234*j/count, 604+234*(j+1)/count, 336, 378)
    return points, faces, uv


def print_layer():
    paint = np.zeros((1024, 1904, 4), np.float32)
    x = ((np.arange(1904, dtype=np.float32)+.5)/2-476)/6.2
    y = ((np.arange(1024, dtype=np.float32)+.5)/2-14)/6.2
    bark, bark_light = (.078, .029, .014), (.293, .112, .043)
    plum, rose, pink = (.662, .038, .049), (.92, .126, .11), (.991, .381, .261)
    white, amber, ochre = (.985, .904, .699), (.965, .596, .124), (.492, .204, .029)

    def brush(tint, *path):
        for (ax, ay, ra), (bx, by, rb) in zip(path, path[1:]):
            pad = max(ra, rb)+.3
            i, j = np.searchsorted(x, [min(ax, bx)-pad, max(ax, bx)+pad])
            a, b = np.searchsorted(y, [min(ay, by)-pad, max(ay, by)+pad])
            u, w = x[None, i:j]-ax, y[a:b, None]-ay
            dx, dy = bx-ax, by-ay
            t = np.clip((u*dx+w*dy)/max(dx*dx+dy*dy, 1e-6), 0, 1)
            distance = np.hypot(u-t*dx, w-t*dy)-ra-(rb-ra)*t
            cover = np.clip(.5-6*distance, 0, 1)[..., None]
            patch = paint[a:b, i:j]
            patch += (np.array((*tint, 1), np.float32)-patch)*cover

    def dot(tint, u, v, r):
        brush(tint, (u, v, r), (u, v, r))

    # A vermilion disc with the pigment lightening near its lower edge.
    dot(ochre, 32.6, 58.1, 17.43)
    dot(white, 32.6, 58.1, 17.14)
    tone = np.clip((y[:, None]-41.5)/33.2, 0, 1)
    disc = np.clip(.5+6.2*(16.79-np.hypot(x[None, :]-32.6, y[:, None]-58.1)), 0, 1)
    sunrise = (1-tone)*np.array((.987, .348, .083, 1), np.float32)+tone*np.array((.635, .043, .015, 1), np.float32)
    paint += (sunrise[:, None, :]-paint)*disc[..., None]

    brush(bark, (-76, 4, 3.7), (-61, 12.5, 2.56), (-57, 17.9, 2.52), (-51.3, 20.7, 1.92),
          (-43, 21.3, 1.46), (-31, 19.45, 1.32), (-23, 16.76, 1.28), (-14.5, 16.18, 1.21),
          (-6, 19, 1.16), (4.1, 19.34, 1.02), (14, 24, .91), (21, 24.58, .76),
          (32, 26.18, .51), (42, 29.35, .25))
    brush(bark_light, (-73, 6.4, .41), (-61.7, 13.5, .42), (-57.6, 18.55, .6), (-51.14, 21.62, .08))
    brush(bark, (-58.6, 16.1, 1.77), (-49.7, 24.18, 1.41), (-44, 31.2, 1.46),
          (-44.7, 41, 1.27), (-48.4, 47.6, 1.07), (-50, 57, .89), (-54.4, 65.65, .23))
    brush(bark_light, (-43.7, 33.41, .3), (-44.1, 40.2, .38), (-47.7, 47.19, .14))
    brush(bark, (-45.92, 28.7, 1.36), (-37, 30, 1.37), (-28, 33.4, 1.12), (-22.48, 39.33, 1.17),
          (-14.16, 46.15, .75), (-5.8, 47.68, .69), (2, 51.5, .44), (5.4, 55.1, .14))
    brush(bark, (-23.5, 38.61, .98), (-19, 47, .84), (-18.1, 57.65, .23))
    brush(bark, (-62, 12.2, 1.6), (-57.77, 19.27, 1.29), (-58.98, 31.49, .46))
    for p, q, r in [((-47, 44), (-51, 42), (-53, 42)), ((-44, 38), (-43, 44), (-41, 47)),
                    ((-49.3, 54), (-50, 55), (-55, 56)), ((-48.6, 52.4), (-45, 56), (-45, 59)),
                    ((-12.9, 46.44), (-12.2, 43), (-9.9, 40.44)), ((1.38, 51.3), (-2, 52), (-4.6, 54)),
                    ((-4.65, 48), (.87, 46), (4.6, 46)), ((-37.5, 20.4), (-33, 16), (-30.3, 13.8)),
                    ((-26.36, 17.86), (-20, 12.35), (-15.08, 7.98)), ((-5, 18), (4, 14), (12, 11)),
                    ((13, 23.54), (17, 27), (21, 33)), ((22.18, 24.82), (27, 23.5), (32, 21.41))]:
        brush(bark, (*p, .67), (*q, .55), (*r, .31))

    for j, (a, b, r, t) in enumerate([(-53, 42, 3.47, 2.85), (-41, 47, 3.52, 1), (-55, 56, 2.99, 2.46),
                                      (-45, 59, 2.32, 1.21), (-54.4, 65.6, 1.89, 2.27), (-9.9, 40.44, 3.72, -.5),
                                      (-4.6, 54, 2.65, 2), (4.6, 46, 3.31, -.25), (5.51, 54.72, 2.23, .79),
                                      (-18.1, 57.65, 4.62, 1.22), (-30.3, 13.8, 3.6, -.66), (-15, 7.98, 2.96, -.74),
                                      (12, 11, 3.21, -.42), (21, 33, 4.33, .85), (32, 21.41, 3.52, -.4), (42, 29, 4, .43)]):
        c, s = r*cos(t), r*sin(t)
        dot(bark, a-.35*c, b-.35*s, .64*r)
        dot(plum, a+.12*c, b+.12*s, .88*r)
        dot(rose if j % 4 else pink, a+.41*c, b+.41*s, .72*r)
        dot(pink if j % 4 else white, a+.55*c-.17*s, b+.55*s+.17*c, .36*r)
        dot(bark_light, a-.21*c-.42*s, b-.21*s+.42*c, .23*r)

    def flower(a, b, r, t, edge, core, pollen):
        petals = [(a+.571*r*cos(t+tau*j/5), b+.571*r*sin(t+tau*j/5)) for j in range(5)]
        for cx, cy in petals:
            dot(edge, cx, cy, .506*r)
        for cx, cy in petals:
            dot(core, cx, cy, .456*r)
        dot(core, a, b, .5*r)
        for k in range(10):
            ray = t+tau*k/10
            c, s = cos(ray), sin(ray)
            reach = r*(.448 if k % 2 else .568)
            tip = (a+c*reach, b+s*reach)
            brush(pollen, (a, b, .145), (*tip, .122))
            dot(pollen, *tip, .54)
        dot(pollen, a, b, 1.51)
        dot(amber, a, b, .97)
        dot(white, a-.14, b+.17, .49)

    flower(-59.4, 32.2, 7.37, .33, plum, rose, amber)
    flower(-31.55, 31.64, 10.07, .12, ochre, white, ochre)
    flower(-6.55, 20.89, 9.56, .54, plum, rose, amber)
    return paint.reshape(512, 2, 952, 2, 4).mean(axis=(1, 3))


def pine_maps():
    v, u = np.indices((SIZE, SIZE), np.float32)+.5
    rng = np.random.default_rng(314)
    noise = rng.random(v.shape, dtype=np.float32)-.5
    rear = v < 391
    x = np.where(rear, (u-300)/3.66, (u-512)/6.2)
    y = np.where(rear, (373-v)/3.66+2.18, (v-405)/6.2)
    cuts = rear & (u > 582)
    side = np.floor((v-7)/63)
    end = cuts & ((side == 1) | (side == 4))
    x[cuts] = ((v[cuts]-37-63*side[cuts])*.181)
    y[cuts] = ((u[cuts]-604)*np.where(end[cuts], .171, .079)+side[cuts]*15)
    g = y+.364*np.cos(x*.059+y*.041)+.12*np.sin(y*.469-.12*x)+.02*x
    g[end] += .044*x[end]**2
    rings = (.5+.5*np.cos(2.397*g+.862*np.cos(.629*g)))**8
    grain = .099*np.sin(1.426*g)+.181*rings+.03*np.sin(9.38*g+.261*np.cos(.423*x))
    grain += .136*noise+.099*end
    colour = np.array((.91, .662, .386), np.float32)-grain[..., None]*np.array((.345, .492, .366), np.float32)
    height = -.073*rings+.043*noise
    rough = .517+.166*grain
    art = print_layer()
    coverage = art[..., 3]
    area = np.s_[391:903, 36:988]
    colour[area] *= (1-coverage[..., None])
    colour[area] += art[..., :3]*(1-.091*np.maximum(0, grain[area][..., None]))
    rough[area] -= .182*coverage
    height[area] += .144*coverage
    dy, dx = np.gradient(height)
    n = np.stack((-dx, -dy, np.ones_like(dx)), axis=-1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    return np.dstack((colour, np.zeros_like(u))), np.dstack((.5+.5*n, rough))


def pine():
    mat = bpy.data.materials.new("Printed Japanese cypress")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    normal = nt.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "UVMap"
    nt.links.new(normal.outputs[0], bsdf.inputs["Normal"])
    for pixels, channel, socket in zip(pine_maps(), ("Metallic", "Roughness"),
                                       (bsdf.inputs["Base Color"], normal.inputs["Color"])):
        image = bpy.data.images.new("Ema "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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


def ema(mat, low=False):
    points, faces, _ = board(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Ema", bm, mat, auto_smooth_deg=42)
    apply_all_modifiers(obj)
    return obj


def build():
    return {"objects": [ema(pine())]}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv = board(low)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    charts = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    for f in mesh.polygons:
        chart = charts[frozenset(f.vertices)]
        for loop, vertex in zip(f.loop_indices, f.vertices):
            for layer in mesh.uv_layers:
                layer.data[loop].uv = chart[vertex]


def layout_lod1_uv0(lod1_objs):
    target = lod1_objs[0]
    reduced = ema(target.data.materials[0], low=True)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, low=True)
