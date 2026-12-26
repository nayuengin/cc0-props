"""A single shaped maple board with a vermilion grip and a hand-drawn spring bird."""
from math import atan, cos, hypot, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object

PROP_META = {
    "id": "hagoita-paddle", "category": "new-year", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "紅梅と小鳥の羽子板", "name_en": "Plum and Songbird Hagoita Paddle",
    "tags": ["正月", "羽子板", "羽根つき", "羽根突き", "梅", "小鳥", "紅梅", "木のおもちゃ", "昔遊び",
             "new year", "hagoita", "hanetsuki", "paddle", "songbird", "plum blossom", "maple"],
    "description_ja": "紅梅の枝に小鳥がとまる、長さ30cmの羽子板です。カエデの板に朱色の柄を合わせ、裏には木目を残しました。",
    "description_en": "A 30 cm maple paddle for the Japanese New Year game of hanetsuki, with a songbird among plum blossoms, a vermilion grip and a plain wood back.",
    "collider_mode": "grounded_convex", "studio_backdrop": (.34, .335, .36),
    "closeup_targets": [
        ("Songbird", (.018, .05, .016), (.024, -.027, .107)),
        ("Plum and stamens", (-.016, .094, .016), (-.017, -.05, .1)),
        ("Grip and shoulder", (0, -.046, .011), (.049, -.067, .068)),
        ("Back and end grain", (.04, .118, .003), (.072, .038, -.07)),
    ],
    "cross_sections": [("Handle to blade", "X", 0), ("Blade edge", "Y", .113)],
}
SIZE = PROP_META["tex_res"]
SCALE = 3.08


def outline(low):
    """Half perimeter, with its outward normals. Match the shoulder tangents."""
    angle = atan(.155)
    end = (62+8*cos(angle), 142-8*sin(angle))
    shoulder = (end[0]-.155*(end[1]+7), -7)
    for t in np.linspace(-pi/2, 0, 5 if low else 8):
        yield 12.5+5*cos(t), -145+5*sin(t), cos(t), sin(t)

    def cubic(a, b, c, d, steps):
        for t in np.linspace(0, 1, steps, endpoint=False):
            s = 1-t
            x, y = [s**3*p+3*s*s*t*q+3*s*t*t*r+t**3*u for p, q, r, u in zip(a, b, c, d)]
            dx, dy = [s*s*(q-p)+2*s*t*(r-q)+t*t*(u-r) for p, q, r, u in zip(a, b, c, d)]
            length = hypot(dx, dy)
            yield x, y, dy/length, -dx/length

    yield from cubic((17.5, -56), (17.5, -37), (25, -27), (40, -19), 7 if low else 11)
    yield from cubic((40, -19), (44.5, -16.6), (shoulder[0]-.775, -12), shoulder, 4 if low else 7)
    yield *shoulder, cos(angle), -sin(angle)
    for t in [-angle]+list(np.linspace(0, pi/2, 6 if low else 10)):
        yield 62+8*cos(t), 142+8*sin(t), cos(t), sin(t)


def paddle(low=False):
    half = list(outline(low))
    path = half+[(-x, y, -nx, ny) for x, y, nx, ny in reversed(half)]
    n = len(path)
    radius = 2.42
    profile = [(radius*sin(a), radius*(1-cos(a)), radius*a)
               for a in np.linspace(0, pi/2, 4 if low else 6)]
    rows = profile+[(radius, 8, radius*pi/2+8-radius)]+[(x, 16-z, s) for x, z, s in reversed(profile)]
    points, flat, faces, charts = [], [], [], []
    for offset, height, length in rows:
        for x, y, nx, ny in path:
            points.append((x+nx*(offset-radius), y+ny*(offset-radius), height))
            flat.append((x+nx*(length-radius), y+ny*(length-radius)))

    def quad(face, top):
        faces.append(face)
        charts.append([(((256 if top else 768)+(1 if top else -1)*flat[i][0]*SCALE)/SIZE,
                        (512+flat[i][1]*SCALE)/SIZE) for i in face])

    # A pair of continuous charts meets at the centre of the rolled edge.
    for j in range(len(rows)-1):
        for k in range(n):
            a, b = n*j+k, n*j+(k+1) % n
            quad((a, b, b+n, a+n), j >= len(profile))
    last = (len(rows)-1)*n
    for k in range(len(half)-1):
        face = (k, k+1, n-2-k, n-1-k)
        quad(face[::-1], False)
        quad(tuple(last+i for i in face), True)
    return points, faces, charts


def painting():
    """Vermilion blossoms and a perched bird. Coordinates follow the face in mm."""
    x = (np.arange(SIZE, dtype=np.float32)*.5+.25-256)/SCALE
    y = (np.arange(SIZE*2, dtype=np.float32)*.5+.25-512)/SCALE
    paint = np.zeros((len(y), len(x), 4), np.float32)
    bark = (.124, .054, .018)
    ink = (.033, .014, .007)
    red = (.677, .011, .012)
    cream = (.992, .889, .628)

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

    def shape(tint, start, *curves, stroke=0):
        boundary = [start]
        for c in curves:
            if len(c) == 2:
                boundary.append(c)
                continue
            a, b = boundary[-1]
            for t in np.arange(1, 25)/24:
                s = 1-t
                boundary.append((a*s**3+3*c[0]*s*s*t+3*c[2]*s*t*t+c[4]*t**3,
                                 b*s**3+3*c[1]*s*s*t+3*c[3]*s*t*t+c[5]*t**3))
        boundary.append(start)
        # Fill each row between crossings of the closed Bezier path.
        first, last = np.array(boundary[:-1]), np.array(boundary[1:])
        lo, hi = np.searchsorted(y, [first[:, 1].min(), first[:, 1].max()])
        for row in range(lo, hi):
            mask = (first[:, 1] <= y[row]) != (last[:, 1] <= y[row])
            p = first[mask]
            d = last[mask]-p
            cuts = np.sort(p[:, 0]+d[:, 0]*(y[row]-p[:, 1])/d[:, 1])
            for i, j in np.searchsorted(x, cuts).reshape(-1, 2):
                paint[row, i:j] = (*tint, 1)
        if stroke:
            brush(ink, *((px, py, stroke) for px, py in boundary))

    def blossom(u, v, r, angle):
        for k in range(5):
            c, s = cos(angle+k*tau/5), sin(angle+k*tau/5)
            petal = (.66+.037*sin(k*3.5+angle), .014, .013)
            brush(petal, (u+.25*r*c, v+.25*r*s, r*.31), (u+.598*r*c, v+.598*r*s, r*.41))
            brush((.42, .004, .01), (u, v, r*.12), (u+.54*r*c, v+.54*r*s, r*.03))
        for k in range(10):
            t = angle+tau*k/10
            length = r*(.34 if k % 2 else .459)
            xx, yy = u+length*cos(t), v+length*sin(t)
            brush(cream, (u, v, .281), (xx, yy, .218))
            dot(cream, xx, yy, r*.072)
        dot((.948, .41, .057), u, v, r*.131)
        dot(cream, u, v, r*.065)

    brush(bark, (52, -21, 4.73), (37, -6, 4), (27, 6, 3.61), (21, 12, 3.47),
          (5, 17, 3.13), (-17, 29, 3.71), (-29, 39, 4.14), (-47, 47, 4), (-66, 51, 2.58))
    brush(bark, (-41, 44, 3.65), (-45, 59, 2.76), (-37, 77, 2.13), (-18, 95, 2.39),
          (-2, 113, 1.84), (12, 122, 1.35), (25, 145, .57))
    brush(bark, (-8, 106, 1.75), (17, 106, 1.23), (37, 111, 1.19), (50, 124, .58))
    brush(bark, (29, 4, 1.79), (10, -8, 1.41), (-5, -20, .83))
    brush((.27, .13, .039), (-58, 47, 1.36), (-32, 39, 1.03), (-21, 31, .47))
    brush((.27, .13, .039), (22, 10, 1.1), (35, -6, .47), (48, -18, .24))
    for a, b in [(20, 136), (50, 124), (-5, -20), (1, -11)]:
        dot(red, a, b, 5.7)
        dot((.85, .051, .036), a-1.6, b+1.25, 2.19)
    for a, b, r, t in [(-24, 30, 16.12, .31), (22, -4, 14.7, 1.91),
                       (-38.5, 78.4, 15.33, 2.2), (-2, 112, 16.4, .36), (38, 110, 10.48, 1.7)]:
        blossom(a, b, r, t)

    # Legs clasp the branch behind the belly and the folded tail.
    for a, b, c, d in [(21, 28, 13, 14.75), (29, 29, 22, 11.8)]:
        brush(ink, (a, b, .87), (c+5, d+4, .89), (c, d, .82), (c-2.48, d-.32, .59))
        brush(ink, (c, d, .68), (c+1, d-3.18, .29))
    shape((.083, .052, .031), (26, 43), (42, 37), (49.15, 21.4), (40, 25), (27, 34), stroke=.52)
    brush((.474, .303, .129), (33, 37, .85), (43, 29, .51), (47, 23.7, .27))
    shape((.978, .924, .798), (3, 76), (9, 80, 17, 75, 16.2, 68.4),
          (14.1, 59.3, 22.5, 56.8, 27, 52), (33, 46, 35, 39, 45.6, 30.16),
          (41, 29.2, 37, 29.28, 31, 25.8), (13, 18.6, -4.7, 34, -2.2, 52),
          (-2.5, 62, 2.4, 62.7, 1.43, 67.61), (.36, 71, 1.1, 74.3, 3, 76), stroke=.63)
    shape((.832, .713, .528), (-1.7, 45), (4, 28, 23, 26, 40, 30),
          (21, 17.5, 2.4, 27, -1.7, 45))
    shape((.054, .032, .019), (.94, 70.37), (-.05, 81.84, 18.86, 80.9, 16.47, 67.3),
          (10, 74.16, 6.8, 74.75, .94, 70.37))
    shape((.421, .209, .063), (1.24, 71.3), (-10.9, 68.43), (1.62, 67.32), stroke=.51)
    brush(ink, (-10.9, 68.43, .24), (2, 69.11, .35))
    dot(ink, 6.58, 68.34, 2.02)
    dot((1, 1, 1), 5.92, 69, .66)
    shape((.283, .155, .072), (13.15, 56.29), (19, 62, 34.55, 49, 44.42, 32.5),
          (32.92, 34.55, 7.6, 43.41, 13.15, 56.29), stroke=.57)
    for k in range(3):
        brush((.114, .059, .028), (16+2.8*k, 48+1.7*k, .44), (23+3*k, 43+1.22*k, .78),
              (35.3+1.32*k, 35.5+1.65*k, .3))
    brush((.56, .359, .151), (15, 55, .53), (20, 54, .76), (24.1, 51.42, .25))
    return paint.reshape(SIZE, 2, SIZE//2, 2, 4).mean(axis=(1, 3))


def maple_maps():
    y, u = np.mgrid[:SIZE, :SIZE].astype(np.float32)+.5
    x = np.where(u < 512, u-256, 768-u)/SCALE
    y = (y-512)/SCALE
    seed = np.random.default_rng(914)
    grain = seed.random(x.shape, dtype=np.float32)-.5
    # The longitudinal grain turns around one broad growth figure. Offset the
    # inner rings on the reverse to represent the thickness of the board.
    wave = x+.012*y+1.2*np.sin(.027*y+.031*x)+.64*np.sin(.083*x-.054*y)
    wave += .12*np.sin(.6*x+.19*y)+.13*grain
    rings = .75*np.hypot(wave-29, .205*(y-39))+.03*wave+2.81*(u > 512).astype(np.float32)
    dark = (.5+.5*np.sin(1.39*rings+.8*np.sin(.32*rings)))**8
    strands = np.sin(6.9*wave+.11*np.sin(.87*y))
    tint = .039*np.sin(3.93*rings)+.09*strands+.112*grain+.24*dark
    maple = np.array((.91, .661, .369), np.float32)
    colour = maple-tint[..., None]*np.array((.21, .359, .198), np.float32)
    red = np.array((.392, .014, .007), np.float32)
    grip = np.clip(.5-(y+56)*SCALE, 0, 1)
    colour += grip[..., None]*(red*(.99-.56*tint[..., None])-colour)
    rough = .434+.063*grain+.06*dark-.181*grip
    height = -.056*dark+.014*strands+.026*grain
    art = painting()
    edge = np.array(list(outline(False)))
    limit = np.interp(y[:, :1], edge[:, 1], edge[:, 0])
    art *= np.clip((limit-abs(x[:, :512])-1.62)*SCALE, 0, 1)[..., None]
    mask = art[..., 3]
    colour[:, :512] = art[..., :3]+(1-mask[..., None])*colour[:, :512]
    rough[:, :512] += mask*(.277-rough[:, :512])
    height[:, :512] += .084*mask
    dy, dx = np.gradient(height)
    normal = np.stack((-dx, -dy, np.ones_like(dx)), axis=-1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    return np.dstack((colour, np.zeros_like(x))), np.dstack((.5+.5*normal, rough))


def painted_maple():
    mat = bpy.data.materials.new("Painted maple")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    normal = nt.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "UVMap"
    nt.links.new(normal.outputs[0], bsdf.inputs["Normal"])
    for pixels, name, socket in zip(maple_maps(), ("Painting", "Maple grain"),
                                    (bsdf.inputs["Base Color"], normal.inputs["Color"])):
        image = bpy.data.images.new(name, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
        image.colorspace_settings.name = "Non-Color"
        image.alpha_mode = "CHANNEL_PACKED"
        image.pixels.foreach_set(pixels.ravel())
        image.update()
        tex = nt.nodes.new("ShaderNodeTexImage")
        tex.image = image
        nt.links.new(uv.outputs[0], tex.inputs["Vector"])
        nt.links.new(tex.outputs["Color"], socket)
    nt.links.new(tex.outputs["Alpha"], bsdf.inputs["Roughness"])
    return mat


def board(mat, low=False):
    points, faces, _ = paddle(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Hagoita", bm, mat, auto_smooth_deg=44)
    apply_all_modifiers(obj)
    return obj


def build():
    return {"objects": [board(painted_maple())]}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv = paddle(low)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    charts = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    for f in mesh.polygons:
        chart = charts[frozenset(f.vertices)]
        for loop, vertex in zip(f.loop_indices, f.vertices):
            for layer in mesh.uv_layers:
                layer.data[loop].uv = chart[vertex]


def layout_lod1_uv0(lod1_objs):
    target = lod1_objs[0]
    reduced = board(target.data.materials[0], low=True)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, low=True)
