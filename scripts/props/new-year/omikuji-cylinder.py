"""Hollow octagonal omikuji shaker with a rolled opening and a gilded plum sprig."""
from math import atan2, cos, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, make_lathe, new_mesh_object

PROP_META = {
    "id": "omikuji-cylinder", "category": "new-year", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "梅の蒔絵のおみくじ筒", "name_en": "Plum Blossom Omikuji Shaker",
    "tags": ["正月", "初詣", "おみくじ", "御神籤", "くじ引き", "神社", "梅", "蒔絵", "朱漆", "八角形",
             "new year", "omikuji", "shrine", "fortune sticks", "plum blossom", "lacquer", "octagonal"],
    "description_ja": "初詣の場面に使える高さ18.6cmの八角形のおみくじ筒です。朱塗りの一面に梅の蒔絵を施し、天面の右奥にくじを振り出す丸い穴を開けました。",
    "description_en": "An 18.6 cm tall octagonal fortune-stick shaker with vermilion lacquer, two gold bands and a plum sprig. The round opening at the rear right leads into a hollow chamber.",
    "collider_mode": "grounded_convex", "studio_backdrop": (.341, .33, .314),
    "closeup_targets": [
        ("Gold and burgundy plum", (0, -.043, .101), (.013, -.109, .023)),
        ("Rolled dispensing hole", (.019, .013, .185), (.017, -.026, .067)),
        ("Upper band", (-.018, -.042, .178), (-.043, -.061, .035)),
        ("Base and return", (.028, -.031, .009), (.05, -.033, -.024)),
    ],
    "cross_sections": [("Opening and chamber", "X", .019), ("Band profile", "Y", .013)],
}
SIZE = PROP_META["tex_res"]
HOLE = (19, 13)
# Radius over the eight rounded corners, edge radius, height in mm, atlas row.
OUTER = [
    (44.98, 2.1, 0, 15), (46.14, 2.28, .36, 19), (46.86, 2.46, 1.21, 23),
    (47.72, 2.55, 1.68, 26), (48, 2.74, 2.43, 29), (48, 2.74, 12.89, 63),
    (47.71, 2.55, 13.57, 66), (46.43, 2.39, 14.06, 70), (46.29, 2.4, 15.04, 74),
    (46.29, 2.4, 170.96, 578), (46.43, 2.39, 171.94, 582), (47.71, 2.55, 172.43, 586),
    (48, 2.74, 173.11, 589), (48, 2.74, 183.57, 623), (47.72, 2.55, 184.32, 626),
    (46.86, 2.46, 184.79, 629), (46.14, 2.28, 185.64, 633), (44.98, 2.1, 186, 637),
]


def build_colliders(col):
    # Preserve each corner of the bands, including the return to both end caps.
    profile = [(.04516, 0), (.04823, .00243), (.04823, .18357), (.04516, .186)]
    hull = make_lathe("UCX_omikuji-cylinder_01", profile, 8, rotation=(0, 0, pi/8),
                      close_bottom=True, close_top=True, col=col)
    hull.modifiers.clear()
    return [hull]


def shaker(low=False):
    points, faces, uv = [], [], []

    def add(p):
        points.append(p)
        return len(points)-1

    def patch(f, coords):
        faces.append(f)
        uv.append([(u/SIZE, v/SIZE) for u, v in coords])

    def flat(f, x, y, scale, up=True):
        patch(f, [(x+scale*points[i][0], y+(scale if up else -scale)*points[i][1]) for i in f])

    def octagon(radius, edge, z, steps):
        ring, lengths = [], []
        for side in range(8):
            angle = 5*pi/8+side*pi/4
            for k in range(steps+1):
                a = angle+(k/steps-.5)*pi/4
                ring.append(add(((radius-edge)*cos(angle)+edge*cos(a),
                                 (radius-edge)*sin(angle)+edge*sin(a), z)))
                lengths.append(124*side+6.66*(k/steps-.5))
        lengths.append(lengths[0]+992)
        return ring, lengths

    def strip(a, b, spans, s, width, v0, v1):
        for k in range(len(a)):
            j = (k+1) % len(a)
            x, y = [s+width*d/992 for d in spans[k:k+2]]
            patch((a[k], a[j], b[j], b[k]), [(x, v0), (y, v0), (y, v1), (x, v1)])

    def base(edge, x, y, scale, up):
        pole = add((0, 0, points[edge[0]][2]))
        for j in range(len(edge)):
            tri = (edge[j-1], edge[j], pole)
            flat(tri if up else tri[::-1], x, y, scale, up)

    def deck(edge, hole, x, y, scale, top):
        # Match rays from the eccentric hole. Switch rings at the midpoint
        # of each angular interval so the long flats never cut into the bore.
        def angle(i):
            return atan2(points[i][1]-HOLE[1], points[i][0]-HOLE[0]) % tau
        a, b = sorted(edge, key=angle), sorted(hole, key=angle)

        def breaks(row):
            for j in range(len(row)):
                t = angle(row[j-1])
                span = (angle(row[j])-t) % tau
                yield (t+span/2) % tau, j

        events = sorted((t, layer, j) for layer, row in enumerate((a, b)) for t, j in breaks(row))
        i, k = [next(j for _, r, j in reversed(events) if r == layer) for layer in range(2)]
        for _, layer, j in events:
            if layer:
                f, k = (a[i], b[j], b[k]), j
            else:
                f, i = (a[i], a[j], b[k]), j
            flat(f if top else f[::-1], x, y, scale, top)

    for i, (r, edge, z, v) in enumerate(OUTER):
        row, lengths = octagon(r, edge, z, 2 if low else 4)
        if not i:
            base(row, 522, 839, 3.06, False)
        else:
            strip(prev, row, lengths, 20, 992, OUTER[i-1][3], v)
        prev = row

    # A rolled lip drops through the six millimetre solid roof. The underside
    # opens out to the full interior rather than ending in a shallow dimple.
    n = 16 if low else 24
    lip = [(7.41, 186, 0), (6.55, 185.67, 0), (6.18, 184.84, 660),
           (6.18, 181, 683), (7.12, 180.08, 690)]
    for i, (r, z, v) in enumerate(lip):
        hole = [add((HOLE[0]+r*cos(tau*j/n), HOLE[1]+r*sin(tau*j/n), z)) for j in range(n)]
        if not i:
            deck(row, hole, 194, 836, 3.84, True)
        elif i <= 2:
            for j in range(n):
                flat((prev[j-1], prev[j], hole[j], hole[j-1]), 194, 836, 3.84)
        else:
            strip(prev, hole, [j*992/n for j in range(n+1)], 697, 300, lip[i-1][2], v)
        prev = hole
    cavity = [(39.91, 2.64, 180.08, 706), (40.98, 3.25, 179, 710),
              (40.98, 3.25, 6.92, 836), (39.91, 2.64, 5.85, 840)]
    for i, (r, edge, z, v) in enumerate(cavity):
        inner, lengths = octagon(r, edge, z, 1 if low else 2)
        if not i:
            deck(inner, hole, 767, 938, 1.795, False)
        else:
            strip(prev, inner, lengths, 695, 312, cavity[i-1][3], v)
        prev = inner
    base(inner, 928, 938, 1.795, True)
    return points, faces, uv



def plum():
    # Three samples per axis for fine branches and stamens on the front flat.
    paint = np.zeros((1200, 432, 4), np.float32)
    x = ((np.arange(432, dtype=np.float32)+.5)/3-72)/3.42
    y = ((np.arange(1200, dtype=np.float32)+.5)/3-200)/3.232
    gold, pale = (.81, .457, .109), (.986, .707, .285)
    ruby, umber = (.134, .0038, .006), (.322, .066, .014)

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

    brush(gold, (-14.32, -38, 1.29), (-9.96, -28.41, 1.14),
          (-4.6, -22.2, .93), (-1.13, -14.18, .72), (3.3, 1, .66),
          (9.6, 20, .62), (11.4, 29.9, .36), (14.5, 39, .23))
    brush(pale, (-14, -37, .34), (-9.63, -28.32, .38), (-4, -22.6, .25), (-1.42, -14, .11))
    brush(gold, (-9.4, -27.2, .74), (-10.5, -21.6, .53), (-12.26, -17.7, .24))
    brush(gold, (-7.6, -25, .7), (-4, -23.12, .52), (.6, -22.9, .28))
    brush(gold, (5, 6.8, .58), (-5, 12.6, .33))
    brush(gold, (8.1, 16.15, .62), (11.3, 21.83, .39), (14.6, 23.9, .23))
    brush(gold, (10.37, 24.29, .56), (9.63, 27.3, .41), (7.61, 31.4, .17))
    for cx, cy, r in [(-12.55, -17.32, 2.23), (1.25, -23.06, 2.04),
                      (14.24, 24.1, 1.89), (7.72, 31, 1.91), (14.52, 38.75, 1.43)]:
        dot(gold, cx, cy, r)
        dot(pale, cx-.22*r, cy+.32*r, .51*r)
        dot(umber, cx+.1*r, cy-.7*r, .25*r)

    def flower(cx, cy, size, phase, fill, ink):
        centres = [(cx+.557*size*cos(phase+tau*j/5), cy+.557*size*sin(phase+tau*j/5))
                   for j in range(5)]
        for a, b in centres:
            dot(pale, a, b, .496*size)
        for a, b in centres:
            dot(fill, a, b, .449*size)
        dot(fill, cx, cy, .43*size)
        for k in range(10):
            t = phase+tau*k/10
            c, s = cos(t), sin(t)
            reach = (.437 if k % 2 == 0 else .339)*size
            end = (cx+reach*c, cy+reach*s)
            brush(ink, (cx+.091*size*c, cy+.091*size*s, .135), (*end, .16))
            dot(ink, *end, .47)
        dot(ink, cx, cy, 1.13)
        dot(pale, cx-.16, cy+.19, .53)

    flower(-5.56, 14.58, 10.17, 1.36, ruby, pale)
    flower(6.51, -4.65, 9.03, 1.89, gold, umber)
    return paint.reshape(400, 3, 144, 3, 4).mean(axis=(1, 3))


def vermilion_maps():
    v, u = np.indices((SIZE, SIZE), np.float32)+.5
    rng = np.random.default_rng(218)
    grain = rng.standard_normal(v.shape, dtype=np.float32)
    cloud = .0048*np.sin(.062*v+.4*np.cos(.15*u))+.0031*np.cos(.04*u-.027*v)
    colour = np.array([.451, .0217, .0091], np.float32)*(1+cloud+.003*grain)[..., None]
    metal = np.zeros_like(u)
    rough = .248+.007*grain+cloud
    height = .0025*grain
    inside = (v > 648) & (u > 683)
    colour[inside] *= [.35, .58, .69]
    rough[inside] += .18
    band = ((v >= 23) & (v < 70)) | ((v >= 582) & (v < 629))
    edge = np.minimum(abs(v-46.5), abs(v-605.5))
    fine = np.exp(-((edge-15.25)/1.1)**2)
    burnish = 1-.072*fine+.024*grain+.017*np.cos(2.35*v)
    colour[band] = np.array([.807, .443, .112], np.float32)*burnish[band, None]
    metal[band] = .716
    rough[band] = (.284+.017*grain)[band]
    height[band] = (.016*grain-.073*fine)[band]

    art = plum()
    rect = np.s_[126:526, 382:526]
    a = art[..., 3]
    powder = np.minimum(a, art[..., 1]*2.14)
    colour[rect] *= (1-a)[..., None]
    colour[rect] += art[..., :3]*(1+.033*grain[rect]*powder)[..., None]
    metal[rect] = .675*powder
    rough[rect] += .082*powder
    height[rect] += .217*a+(.084+.045*grain[rect])*powder
    dy, dx = np.gradient(height)
    normal = np.stack((-dx, -dy, np.ones_like(dx)), axis=-1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    return np.dstack((np.clip(colour, 0, 1), metal)), np.dstack((.5+.5*normal, rough))


def vermilion():
    mat = bpy.data.materials.new("Lacquer and powdered gold")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    normal = nt.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "UVMap"
    nt.links.new(normal.outputs[0], bsdf.inputs["Normal"])
    for pixels, channel, socket in zip(vermilion_maps(), ("Metallic", "Roughness"),
                                       (bsdf.inputs["Base Color"], normal.inputs["Color"])):
        image = bpy.data.images.new("Omikuji "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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


def container(mat, low=False):
    points, faces, _ = shaker(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Omikuji", bm, mat, auto_smooth_deg=42)
    apply_all_modifiers(obj)
    return obj


def build():
    return {"objects": [container(vermilion())]}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv = shaker(low)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    charts = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    for f in mesh.polygons:
        chart = charts[frozenset(f.vertices)]
        for loop, vertex in zip(f.loop_indices, f.vertices):
            for layer in mesh.uv_layers:
                layer.data[loop].uv = chart[vertex]


def layout_lod1_uv0(lod1_objs):
    target = lod1_objs[0]
    reduced = container(target.data.materials[0], low=True)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, low=True)
