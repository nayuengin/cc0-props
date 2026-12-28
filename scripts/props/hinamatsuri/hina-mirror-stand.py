"""Tilted miniature dressing mirror with a recessed silver face and gold plum blossom. CC0 1.0."""

from itertools import pairwise
from math import cos, dist, pi, radians, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline import turned_vessel as wheel
from pipeline.craft_lib import make_lathe, new_mesh_object
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "hina-mirror-stand",
    "name_ja": "雛飾りの鏡台",
    "name_en": "Hina Doll Dressing Mirror",
    "category": "hinamatsuri",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["雛祭り", "雛道具", "鏡台", "鏡", "梅", "漆",
             "蒔絵", "ひな祭り", "和風", "ミニチュア", "mirror", "vanity", "japan", "hinamatsuri", "plum", "lacquer", "miniature"],
    "description_ja": "黒漆の台に金縁の丸い鏡を据えた雛道具。鏡の裏には金色の梅の枝をあしらった。",
    "description_en": "A palm-sized mirror on a lacquered pedestal. A branch of plum blossoms in gold decorates the back of the tilted frame. The silver face uses a metallic surface.",
    "collider_mode": "grounded_convex",
    "studio_backdrop": (.35, .36, .37),
    "closeup_targets": [
        ("Plum", (.003, .006, .089), (-.017, .092, .007)),
        ("Cradle", (.01, -.009, .048), (.045, -.064, .018)),
        ("Rim", (.037, -.003, .099), (.021, -.06, .02)),
        ("Lacquer", (0, -.016, .016), (-.021, -.06, .02)),
    ],
    "cross_sections": [("Frame", "X", 0), ("Seat", "X", .015)],
}

TILT = radians(8)
EDGE = [
    (38.4, -4.35), (39.58, -5.5), (40.85, -5.5),
    (41.5, -4.80), (41.5, 4.64), (39.92, 5.50),
]
# Major and minor radii, height at center, sweep, and depth of center.
# The two highest rows reach up under the tilted rim.
STEM = [
    (35.8, 25.9, 0, 0, 0), (37.5, 27, 1.66, 0, 0),
    (37.5, 27, 8.55, 0, 0), (36.2, 26, 10.5, 0, 0),
    (31.8, 22.7, 10.5, 0, 0), (31.48, 22.5, 13, 0, 0),
    (30.23, 21.8, 14.12, 0, 0), (17.2, 13, 14.5, 0, 0),
    (14, 10.67, 15.94, 0, -.4), (11.39, 8.97, 19.3, 0, -.92),
    (10.23, 8, 24.5, 0, -1.35), (10.42, 7.74, 29.4, 0, -1.89),
    (12.2, 8.4, 34.1, 0, -2.56), (15.6, 9.21, 38.42, .78, -3.25),
    (19.25, 9.63, 41.36, 2.95, -3.88), (21.6, 8.1, 44.51, 4.8, -4.1),
]
layout_uv0 = wheel.layout_uv0


def mirror(r, depth, angle):
    h = -r*cos(angle)
    return r*sin(angle), 1+depth*cos(TILT)+h*sin(TILT), 90-depth*sin(TILT)+h*cos(TILT)


def stem_point(row, u):
    w, d, z, rise, cy = row
    a = tau*u
    return w*sin(a), cy-d*cos(a), z+rise*sin(a)**2


def meridian():
    arc = [0.]
    for p, q in pairwise(STEM):
        c = pi*(p[0]+p[1]+q[0]+q[1])/2
        height = sum(dist(stem_point(p, i/36), stem_point(q, i/36)) for i in range(36))/36
        arc.append(arc[-1]+height/c)
    return np.array(arc+[arc[-1]+.055])


def body(mat, count):
    bm = bmesh.new()
    layer = bm.loops.layers.uv.new("Clay")

    def vertex(p):
        return bm.verts.new([.001*k for k in p])

    def mesh_face(v, uv):
        face = bm.faces.new(v)
        for loop, pt in zip(face.loops, uv, strict=True):
            loop[layer].uv = pt

    def cap(ring, center, radii, start=0):
        v = vertex(np.mean([tuple(pt.co*1000) for pt in ring], axis=0))
        for j, pt in enumerate(ring):
            k = (j+1) % len(ring)
            a, b = tau*(j+start)/len(ring), tau*(j+start+1)/len(ring)
            def coord(t):
                return center[0]+radii[0]*sin(t), center[1]-radii[1]*cos(t)
            mesh_face([v, pt, ring[k]], [center, coord(a), coord(b)])

    edge = [[vertex(mirror(r, y, tau*j/count)) for j in range(count)] for r, y in EDGE]
    cap(edge[0], (.253, .745), (.234, .234))
    cap(edge[-1], (.747, .745), (-.234, .234))
    rim_v = np.array([0., *[dist(p, q) for p, q in pairwise(EDGE)]]).cumsum()
    rim_v = .4+.077*rim_v/rim_v[-1]
    half = count//24
    for i, (lo, hi) in enumerate(pairwise(edge)):
        for j in range(count):
            if i == 3 and (j < 2*half or j >= count-2*half):
                continue
            k = (j+1) % count
            x, y = .981-.962*j/count, .981-.962*(j+1)/count
            a, b = rim_v[i:i+2]
            mesh_face((lo[j], lo[k], hi[k], hi[j]), ((x, a), (y, a), (y, b), (x, b)))

    # Weld the shaft to the two arcs of the gold rim, including both jambs.
    socket = [edge[3][j] for j in range(-2*half, 2*half+1)]
    socket.extend(edge[4][j] for j in range(2*half, -2*half-1, -1))
    rings = []
    for i, row in enumerate(STEM):
        repeat = 2 if i < 7 else 1
        n = (4*half+2)*repeat
        rings.append([vertex(stem_point(row, (j-repeat*half)/n)) for j in range(n)])
    rings.append(socket)
    cap(rings[0], (.874, .185), (-.099, .0716), -2*half)
    v = meridian()
    v = .017+.35*v/v[-1]
    for i, (lo, hi) in enumerate(pairwise(rings)):
        if hi is socket:
            # The rim has twice the angular sampling of the shaft. Split
            # each lip interval at its live midpoint, leaving both jambs whole.
            k = 0
            n = len(lo)
            for j in range(n):
                a, b = .018+.73*j/n, .018+.73*(j+1)/n
                c, d = v[i:i+2]
                p, q = lo[j], lo[(j+1) % n]
                if (j+1) % (2*half+1):
                    mid = ((a+b)*.5, d)
                    mesh_face([p, hi[k+1], hi[k]], [(a, c), mid, (a, d)])
                    mesh_face([p, q, hi[k+1]], [(a, c), (b, c), mid])
                    mesh_face([q, hi[k+2], hi[k+1]], [(b, c), (b, d), mid])
                    k += 2
                else:
                    mesh_face([p, q, hi[(k+1) % len(hi)], hi[k]], [(a, c), (b, c), (b, d), (a, d)])
                    k += 1
            assert k == len(hi)
            continue
        for j in range(len(hi)):
            n = len(hi)
            a, b = .018+.73*j/n, .018+.73*(j+1)/n
            c, d = v[i:i+2]
            u, w = hi[j], hi[(j+1) % n]
            if len(lo) == 2*n:
                m = lo[2*j+1]
                mid = ((a+b)/2, c)
                mesh_face([lo[2*j], m, u], [(a, c), mid, (a, d)])
                mesh_face([m, w, u], [mid, (b, d), (a, d)])
                mesh_face([m, lo[(2*j+2) % len(lo)], w], [mid, (b, c), (b, d)])
            else:
                mesh_face([lo[j], lo[(j+1) % n], w, u], [(a, c), (b, c), (b, d), (a, d)])
    assert all(e.is_manifold for e in bm.edges)
    bm.verts.index_update()
    boundary = {v.index for ring in (edge[0], edge[-1], rings[0]) for v in ring}
    obj = new_mesh_object("Plum mirror", bm, mat, auto_smooth_deg=49, weighted_normal=False)
    # Split shading at the mirror face, back plate and flat foot. Keep the bevel smooth and
    # the reflective glass planar under both LOD normal-weighting settings.
    split = [e for e in obj.data.edges if all(k in boundary for k in e.vertices)]
    assert len(split) == 2*count+len(rings[0])
    for e in split:
        e.use_edge_sharp = True
    obj.data.update()
    return obj


def makie(u, v):
    # Coordinates in the circular lacquered back panel, seen from behind.
    x, y = (u-.747)/.234, (v-.745)/.234
    gold = np.zeros_like(x)

    def twig(path):
        for p, q in pairwise(path):
            dx, dy = q[0]-p[0], q[1]-p[1]
            a, b = x-p[0], y-p[1]
            t = np.clip((dx*a+dy*b)/(dx*dx+dy*dy), 0., 1.)
            r = (1-t)*p[2]+t*q[2]
            gold[:] = np.maximum(gold, .5+(r-np.hypot(a-dx*t, b-dy*t))*205)

    twig([(-.86, -.54, .045), (-.54, -.38, .036), (-.32, -.15, .031),
          (-.04, -.024, .022), (.13, .236, .018), (.46, .374, .008), (.61, .55, .004)])
    twig([(-.51, -.35, .019), (-.53, .02, .014), (-.43, .232, .012), (-.43, .58, .006)])
    twig([(-.32, -.15, .021), (.04, -.29, .012), (.3, -.275, .01), (.56, -.36, .004)])
    twig([(.12, .22, .012), (.127, .47, .009), (.04, .686, .004)])
    for cx, cy, radius, a in [(-.265, -.118, .159, .21), (-.481, .34, .112, -.28),
                              (.264, -.261, .136, -.48), (.16, .268, .125, -.16),
                              (.485, .41, .094, .42)]:
        p, q = (x-cx)/radius, (y-cy)/radius
        bloom = np.zeros_like(gold)
        for j in range(5):
            t = a+tau*j/5
            r = np.hypot(p-.559*cos(t), q-.559*sin(t))
            bloom = np.maximum(bloom, .5+radius*(.43-r)*200)
        r = np.hypot(p, q)
        heart = .5+(abs(r-.224)-.059)*radius*200
        gold = np.where(r < .38, np.clip(heart, 0., 1.), np.maximum(gold, bloom))
    for cx, cy, size in [(-.425, .59, .038), (.04, .7, .04), (.565, -.355, .043), (.619, .55, .025)]:
        gold = np.maximum(gold, .5+209*(size-np.hypot(x-cx, y-cy)))
    return np.clip(gold, 0, 1)


def build():
    v, u = np.mgrid[.5:1024, .5:1024]/1024
    grain = np.random.default_rng(104).normal(size=u.shape)
    face = (u < .5) & (v >= .494)
    rim = (v >= .383) & (v < .494)
    motif = makie(u, v)
    gold = np.maximum(rim, motif)
    lacquer = (1+.018*grain)[..., None]*(.016, .009, .011)
    gilding = (1+.035*grain)[..., None]*(.894, .537, .135)
    base = lacquer+(gilding-lacquer)*gold[..., None]
    silver = (1+.003*grain)[..., None]*(.818, .86, .922)
    tint = np.where(face[..., None], silver, base)
    relief = (.009+.04*gold)*grain+.33*motif
    metal = .932*gold+.973*face
    rough = .234+.065*gold-.145*face+.013*grain
    mat = mat_relief("Plum and mirror silver", tint, relief, rough, metal)
    return {"objects": [body(mat, 96)]}


def layout_lod1_uv0(objects):
    obj, = objects
    low = body(obj.data.materials[0], 72)
    obj.data = low.data
    bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    # The lower pedestal is elliptical. Sweep the upper hull on the mirror axis.
    stand = make_lathe("Stand", [(0, 0), (.0384, 0), (.0384, .012), (.0233, .056),
                                 (0, .056)], segments=20, col=col)
    for vert in stand.data.vertices:
        vert.co.y *= .735
    disc = make_lathe("Frame", [(0, -.0055), (.042, -.0055), (.042, .0055), (0, .0055)],
                      segments=32, center=(0, .001, .09), rotation=(-pi/2-TILT, 0, 0), col=col)
    return [stand, disc]
