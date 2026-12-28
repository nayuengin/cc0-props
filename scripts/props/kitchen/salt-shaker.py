"""Pale celadon salt shaker with a five-hole steel cap. CC0 1.0."""

from itertools import pairwise
from math import cos, hypot, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import make_lathe, new_mesh_object
from pipeline.pbr_materials import mat_relief
from pipeline.turned_vessel import distances, layout_uv0

PROP_META = {
    "id": "salt-shaker",
    "name_ja": "陶器の塩入れ",
    "name_en": "Porcelain Salt Shaker",
    "category": "kitchen",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["塩入れ", "卓上塩", "塩", "調味料", "塩振り", "調味料入れ",
             "台所", "食卓", "テーブル", "食器", "陶器", "水色", "ふた", "salt", "shaker", "kitchen", "porcelain", "condiment", "tableware"],
    "description_ja": "丸みを帯びた淡い水色の塩入れ。銀色のふたに小さな穴が五つ並び、底の近くに藍色の線が入っている。",
    "description_en": "A pale blue ceramic salt shaker with a cobalt stripe above the foot and five holes in its domed silver cap.",
    "collider_mode": "compound",
    "studio_backdrop": (.346, .369, .383),
    "closeup_targets": [
        ("Bores", (.001, -.001, .086), (.009, -.018, .047)),
        ("Grip", (.003, -.014, .075), (.018, -.035, .008)),
        ("Stripe", (-.005, -.021, .006), (-.014, -.043, .008)),
        ("Shoulder", (.009, -.013, .056), (.043, -.066, .017)),
    ],
    "cross_sections": [("Apertures", "Y", 0), ("Lid", "Z", .0865)],
}


# Radii and heights in mm. The lid rolls under the bottle lip and closes
# against a ledge inside the neck. Both sides of the shell share the bores.
OUTSIDE = [(12.72, 1.45), (14.15, 0), (17.28, 0), (17.94, .62), (18, 2.75),
           (21.39, 6.8), (23.43, 10.1), (24.85, 13.8), (25.76, 18.45), (26, 24), (25.35, 31),
           (23.1, 40), (19.5, 51), (15.4, 61.5), (14.05, 67), (14, 70.55),
           (15.4, 70.85), (15.85, 71.45), (15.85, 72.11), (15.55, 72.55),
           (15.55, 79.6), (14.95, 81.85), (12.9, 84.46)]
INSIDE = [(13.75, 5), (18, 7.54), (22, 16), (22.75, 25), (20.13, 39),
          (11.02, 65), (11.02, 71.88), (13.75, 73), (13.75, 80), (12.24, 83)]
BORE = 1.05
SKIN = 1.2


def crown(r, inner):
    return 88-.018*(r*r-BORE*BORE)-inner*SKIN


OUTSIDE.append((9.4, crown(9.4, False)))
INSIDE.append((9.4, crown(9.4, True)))


def shaker(material, light=False):
    bm = bmesh.new()
    clay = bm.loops.layers.uv.new("Clay")

    def vertex(x, y, z):
        return bm.verts.new((.001*x, .001*y, .001*z))

    def face(uvs, invert=False):
        if invert:
            uvs.reverse()
        f = bm.faces.new([p[0] for p in uvs])
        for loop, (_, u, v) in zip(f.loops, uvs):
            loop[clay].uv = (u/1024, v/1024)

    def shell(profile, counts, inner):
        path = distances(profile)
        # The inner wall fits alongside the flat cuts, freeing the
        # full height of the upper chart for the grooves on the lid.
        x, width, start, span = (899, 216, 18, 188) if inner else (512, 990, 265, 742)
        rows = [[vertex(r*cos(tau*i/n), r*sin(tau*i/n), z) for i in range(n)]
                for (r, z), n in zip(profile, counts, strict=True)]

        def side(k, i):
            n = len(rows[k])
            return rows[k][i % n], x+(1-2*inner)*width*(i/n-.5), start+span*path[k]/path[-1]

        # Zipper rings of unequal circumference by increasing azimuth.
        for k, (n, m) in enumerate(pairwise(counts)):
            i = j = 0
            while (i, j) != (n, m):
                a, b = (i+1)*m, (j+1)*n
                strip = [side(k, i)]
                if a <= b:
                    i += 1
                    strip.append(side(k, i))
                if b <= a:
                    strip.append(side(k+1, j+1))
                strip.append(side(k+1, j))
                j += (b <= a)
                face(strip, inner)
        pole = vertex(0, 0, profile[0][1])
        u, radius = (685, 67) if inner else (512, 78)
        base = [(p, u+radius*cos(tau*i/counts[0]), 114+(2*inner-1)*radius*sin(tau*i/counts[0]))
                for i, p in enumerate(rows[0])]
        for a, b in pairwise(base+base[:1]):
            face([a, b, (pole, u, 114)], not inner)
        return rows[-1]

    def cap(rim, inner):
        def point(r, angle, centre=(0, 0)):
            x, y = centre[0]+r*cos(angle), centre[1]+r*sin(angle)
            return vertex(x, y, crown(hypot(x, y), inner))

        def patch(a, b):
            def top(p):
                size = 8400 if inner else 10900
                return p, 127+inner*208+(1-2*inner)*size*p.co.x, 114+size*p.co.y
            assert len(a) == len(b)
            for i in range(len(a)):
                face([top(a[i-1]), top(a[i]), top(b[i]), top(b[i-1])], inner)

        middle = [point(3.4, tau*j/16) for j in range(16)]
        corners = [point(6.4, (2*j-1)*pi/4) for j in range(4)]
        holes = [[point(BORE, tau*j/16) for j in range(16)]]
        patch(middle, holes[0])
        for q in range(4):
            border = ([rim[(6*q+j) % 24] for j in range(-3, 4)] + [corners[(q+1) % 4]]
                      + [middle[(4*q+j) % 16] for j in range(2, -3, -1)] + [corners[q]])
            a = q*pi/2
            centre = 6.4*cos(a), 6.4*sin(a)
            hole = [point(BORE, a+tau*(j-3)/14, centre) for j in range(14)]
            patch(border, hole)
            holes.append(hole)
        return holes

    n, m, k = (24, 16, 12) if light else (32, 24, 16)
    outer = cap(shell(OUTSIDE, [k, m]+[n]*10+[m]*11+[24], False), False)
    inner = cap(shell(INSIDE, [12]*7+[k]*3+[24], True), True)
    for h, (hi, lo) in enumerate(zip(outer, inner, strict=True)):
        for i in range(len(hi)):
            j = (i+1) % len(hi)
            u = 70+201*h+78*i/len(hi)
            w = u+78/len(hi)
            face([(hi[i], u, 228), (hi[j], w, 228), (lo[j], w, 242), (lo[i], u, 242)])
    assert all(v.is_manifold for v in bm.verts)
    return new_mesh_object("Celadon", bm, material, auto_smooth_deg=51, weighted_normal=False)


def porcelain():
    rng = np.random.default_rng(87234)
    v, u = np.mgrid[:1024, :1024]+.5
    a = (u-512)*tau/990
    outer = v > 253
    d = distances(OUTSIDE)
    z = np.interp((v-265)*d[-1]/742, d, np.array(OUTSIDE)[:, 1])
    inside = (u > 774) & (v < 218)
    run = distances(INSIDE)
    depth = np.interp((v-18)*run[-1]/188, run, np.array(INSIDE)[:, 1])
    dome = (v < 222) & (u < 424)
    silver = ((outer & (z > 70.61)) | (inside & (depth > 71.87)) |
              dome | ((v > 222) & ~outer))
    grain = rng.standard_normal(z.shape)
    dust = np.maximum(0, grain-1.85)
    undulation = np.sin(.36*z+3*a)*np.cos(.19*z-2*a)
    pigment = .971+.015*grain-.078*dust+.029*undulation
    pigment[v < 253] = (.94+.016*grain-.08*dust)[v < 253]
    colour = pigment[:, :, None]*np.array([.401, .677, .721])
    height = .013*grain-.056*dust+.086*undulation
    rough = .227+.011*grain+.042*dust
    # A single hand-lined cobalt ring, and an unglazed contact annulus.
    edge = abs(z-6.58+.056*np.sin(3*a)+.033*np.cos(5*a))
    line = np.clip((.72-edge)*5, 0, 1)*outer
    colour += line[:, :, None]*(pigment[:, :, None]*np.array([.012, .074, .228])-colour)
    heel = outer & (z < .16)
    colour[heel] = pigment[heel, None]*np.array([.687, .702, .636])
    rough[heel] = .633
    grip = np.clip(np.minimum(z-72.95, 79.44-z)*2.55, 0, 1)*outer
    grooves = (.5-.5*np.cos(68*a))**1.5*grip
    brush = rng.standard_normal((1024, 1))
    # Short concentric strokes follow the turned dome.
    radius = np.hypot(u-np.where(u < 242, 127, 335), v-114)
    lathe = np.interp(radius, np.arange(128), rng.standard_normal(128))
    brush = np.where(dome, lathe, brush)
    polish = .928+.021*brush+.019*grain-.275*grooves
    colour[silver] = polish[silver, None]*np.array([.767, .803, .842])
    height[silver] = (.032*brush+.016*grain-1.18*grooves)[silver]
    rough[silver] = (.296+.036*brush+.032*grain+.168*grooves)[silver]
    return mat_relief("Glaze and steel", colour, height, rough, silver*.957)


def build():
    return {"objects": [shaker(porcelain())]}


def layout_lod1_uv0(objects):
    obj, = objects
    low = shaker(obj.data.materials[0], True)
    obj.data = low.data
    bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    def hull(name, sides, rz):
        return make_lathe(name, [(.001*r/cos(pi/sides), .001*z) for r, z in rz],
                          segments=sides, col=col)
    return [hull("Jar", 18, [(0, 0), (18.07, 0), (24.68, 12.25), (25.81, 17.9), (26, 24),
                         (25.39, 31), (23.2, 40), (14, 70.55), (0, 70.55)]),
            hull("Lid", 20, [(0, 70.55), (15.85, 70.55), (15.85, 80.3), (15.05, 82.65),
                         (12.8, 85), (8.65, 87), (4.3, 88), (0, 88)])]
