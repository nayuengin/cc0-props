"""Five-point copper tree ornament with an integral hollow socket. CC0 1.0."""

from itertools import pairwise
from math import cos, pi, sin

import bmesh
import bpy
import numpy as np

from pipeline import turned_vessel as wheel
from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "holiday-tree-topper",
    "name_ja": "銅のツリートッパー",
    "name_en": "Copper Star Tree Topper",
    "category": "seasonal",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["星", "ツリートッパー", "クリスマス", "銅", "星飾り", "冬",
             "オーナメント", "star", "topper", "Christmas", "copper", "ornament", "holiday"],
    "description_ja": "クリスマスツリーのてっぺんに飾る銅の星。表と裏に立体的な折り目があり、裾の広がった筒に枝を差し込める。",
    "description_en": "A folded, five-point copper star with a tapered socket for the top branch of a Christmas tree.",
    "collider_mode": "compound",
    "studio_backdrop": (.157, .212, .234),
    "closeup_targets": [
        ("Crest", (0, -.0245, .127), (.041, -.118, .037)),
        ("Saddle", (0, -.007, .084), (-.024, -.065, -.025)),
        ("Socket", (0, 0, .012), (-.012, -.017, -.086)),
        ("Rolled lip", (-.009, -.021, .002), (.013, -.056, .011)),
    ],
    "cross_sections": [("Hollow foot", "X", 0), ("Ridge", "Z", .127)],
}


# Start at the inside ceiling of the tapered socket. Turn back around the
# rolled edge at the floor and finish at the saddle between the lower points.
SOCKET = [
    (7.38, 57), (8.38, 56), (8.97, 45), (10.3, 31), (11.95, 22),
    (13.98, 14), (16.68, 7.2), (20, 1.54), (21, 0), (23, 0),
    (23.72, .24), (24, .93), (23.93, 1.79), (23.49, 2.55),
    (22.46, 3.03), (20.47, 5.49), (18.34, 9.42), (16.4, 14.46),
    (14.18, 23.14), (12.71, 31.48), (11.68, 41.19), (11.09, 50),
    (10.81, 58),
]
# The vertices at the ends of the sixteen bearing flats move out by the
# ratio of the apothems. This preserves the original clear diameter.
SEAT = [(r*cos(pi/32)/cos(pi/16), z) for r, z in SOCKET[:9]]
layout_uv0 = wheel.layout_uv0


def folded(material, half):
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("Clay")
    n = half*2
    def vertex(x, y, z):
        return bm.verts.new((x*.001, y*.001, z*.001))

    def polygon(points, chart):
        face = bm.faces.new(points)
        for loop, (u, v) in zip(face.loops, chart, strict=True):
            loop[uv].uv = (u/1024, v/1024)

    def turn(r, h, j):
        return -r*cos(pi*j/half), -r*sin(pi*j/half), h

    def saddle(j):
        # The seam continues from the narrow rolled edge of the copper
        # towards the flared mouth. There are no internal faces at the join.
        if j % half == 0:
            return (-11 if j == 0 else 11), 0, 77.4
        t = (j % half-half/2)/(half/2-1)
        d = 1-abs(t)
        side = 1 if j < half else -1
        return 11*t*side, -(1.64+5.75*d)*side, 77.4+6.6*d

    path = SEAT + [p for i, p in enumerate(SOCKET) if i >= 9 and
                   (half == 16 or i not in (16, 19, 21))]
    rings = [[vertex(-r*cos(pi*j/8), -r*sin(pi*j/8), h) for j in range(16)]
             for r, h in SEAT]
    rings.extend([vertex(*turn(r, h, j)) for j in range(n)] for r, h in path[len(SEAT):])
    arc = list(wheel.distances(path))
    for blend in ([.3, .58, .8, 1.] if half == 16 else [.53, 1.]):
        rings.append([vertex(*(a+(b-a)*blend for a, b in zip(turn(*path[-1], j), saddle(j)))) for j in range(n)])
        arc.append(arc[len(path)-1]+blend*2.12)

    pole = vertex(0, 0, 57)
    for i, p in enumerate(rings[0]):
        tri = (p, rings[0][i-1], pole)
        polygon(tri, [(848+10000*v.co.x, 260-10000*v.co.y) for v in tri])

    split = len(SEAT)-1
    for i, (lower, upper) in enumerate(pairwise(rings)):
        if i == split:
            # Join the sixteen inner flats to the round bead in a planar
            # chart. Walk both loops in increasing azimuth at either LOD.
            a = b = 0
            while a < 16 or b < n:
                p, q = lower[a % 16], upper[b % n]
                if (a+.5)*n < (b+.5)*16:
                    a += 1
                    tri = p, q, lower[a % 16]
                else:
                    b += 1
                    tri = p, q, upper[b % n]
                polygon(tri, [(864+3200*v.co.x, 98+3200*v.co.y) for v in tri])
            continue
        if i < split:
            start, stop, origin = 0., arc[split], 18
        else:
            start, stop, origin = arc[split+1], arc[-1], 391
        for j, a in enumerate(lower):
            k = (j+1) % len(lower)
            lo, hi = (20 + 424*(s-start)/(stop-start) for s in arc[i:i+2])
            x, y = origin+343*j/len(lower), origin+343*(j+1)/len(lower)
            polygon((a, lower[k], upper[k], upper[j]), [(x, lo), (y, lo), (y, hi), (x, hi)])

    # Walk clockwise from the socket on the right to the outer shoulder of
    # the socket on the left, keeping the folded facets on a single sheet.
    outline = []
    for j in (6, 7, 8, 9, 0, 1, 2, 3, 4):
        r = 92.6 if j % 2 == 0 else 43
        outline.append((-r*sin(pi*j/5), r*cos(pi*j/5)))

    join = rings[-1]
    rim = [join[half]] + [vertex(1.00432*x, 0, 127+1.00432*z) for x, z in outline] + [join[0]]
    length = [0.]
    for a, b in pairwise(rim):
        length.append(length[-1]+(b.co-a.co).length)
    for side in (-1, 1):
        border = [vertex(x, side*1.64, z+127) for x, z in outline]
        tab = join[1:half] if side == -1 else join[:half:-1]
        edge = [tab[-1]]+border+[tab[0]]
        for i, (a, b) in enumerate(pairwise(edge)):
            u, v = (17+990*t/length[-1] for t in length[i:i+2])
            y = 482-3*side
            polygon((a, rim[i], rim[i+1], b), [(u, y), (u, 482), (v, 482), (v, y)])
        fan = border+tab
        peak = vertex(0, side*24.5, 127)
        for i, v in enumerate(fan):
            tri = (peak, fan[i-1], v)
            if side == 1:
                tri = tri[::-1]
            polygon(tri, [((256 if side == -1 else 768)-side*2620*p.co.x,
                            727+2620*(p.co.z-.127)) for p in tri])
    obj = new_mesh_object("Spun copper star", bm, material,
                          auto_smooth_deg=22, weighted_normal=False)
    # Soften the rolled bead without smoothing the stamped folds.
    for edge in obj.data.edges:
        p, q = (obj.data.vertices[i].co for i in edge.vertices)
        rolled = .0002 < min(p.z, q.z) and max(p.z, q.z) < .0026
        wall = abs(p.z-q.z) > .0001 and 0 < min(p.z, q.z) and max(p.z, q.z) < .0571
        if rolled or wall:
            edge.use_edge_sharp = False
    return obj


def build():
    rng = np.random.default_rng(56)
    _, _, _, noise = wheel.fields(SOCKET, 6252)
    dust = rng.standard_normal((1024, 1024))
    clouds = noise(62, 82)
    grain = noise(453, 393)
    oxide = np.clip((noise(203, 219)+.4*clouds+.35*grain-1.24)*.60, 0, 1)
    copper = (.825, .338, .141)*(1+.051*clouds+.043*grain+.032*dust)[..., None]
    colour = copper+(np.array((.202, .084, .043))-copper)*oxide[..., None]
    height = .031*grain+.026*dust-.114*oxide
    rough = .31+.034*grain+.023*dust+.021*clouds+.16*oxide
    mat = mat_relief("Folded copper", colour, height, rough, .938-.35*oxide)
    return {"objects": [folded(mat, 16)]}


def layout_lod1_uv0(objects):
    obj, = objects
    reduced = folded(obj.data.materials[0], 12)
    obj.modifiers.clear()
    obj.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    # Leave a clear passage for the end of a branch right up to the stop.
    out = wheel.envelope(col, [(0, 57), (11.7, 57), (11.7, 84), (0, 84)])
    # The small bevel at the ceiling turns inwards. Give it its own
    # convex piece so the long walls do not bridge over that corner.
    for i in range(16):
        for name, wall, outside in [
            ("Socket", SEAT[1:], [(24.34, 0), (24.34, 2.5), (11.7, 56)]),
            ("Stop", SEAT[:2], [(11.7, 56), (11.7, 57)]),
        ]:
            bm = bmesh.new()
            for r, z in [*wall, *outside]:
                for j in (range(3) if (r, z) in outside else (0, 2)):
                    a = pi*(2*i+j)/16
                    bm.verts.new((r*cos(a), r*sin(a), z))
            bmesh.ops.convex_hull(bm, input=list(bm.verts))
            unused = [v for v in bm.verts if not v.link_faces]
            if unused:
                bmesh.ops.delete(bm, geom=unused, context="VERTS")
            bmesh.ops.scale(bm, vec=(.001,)*3, verts=list(bm.verts))
            out.append(new_mesh_object(f"{name} {i+1}", bm, col=col, weighted_normal=False))
    for i in range(5):
        bm = bmesh.new()
        for x, r, t in [(0, 0, 24.6), (-1, 43.28, 1.8), (0, 93, 1.85), (1, 43.28, 1.8)]:
            a = pi*(2*i+x)/5
            for y in (-t, t):
                bm.verts.new((-.001*r*sin(a), .001*y, .127+.001*r*cos(a)))
        bmesh.ops.convex_hull(bm, input=list(bm.verts))
        out.append(new_mesh_object(f"Ray {i+1}", bm, col=col, auto_smooth_deg=0, weighted_normal=False))
    return out
