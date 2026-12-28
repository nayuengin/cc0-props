"""Toasted milk bread with a sunny-side-up egg. Dimensions in mm. CC0 1.0."""

from math import cos, hypot, sin, tau

import bmesh
import bpy
import numpy as np
from mathutils.geometry import delaunay_2d_cdt

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief
from pipeline.turned_vessel import layout_uv0

PROP_META = {
    "id": "fried-egg-toast",
    "name_ja": "目玉焼きトースト",
    "name_en": "Fried Egg Toast",
    "category": "food",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["目玉焼き", "食パン", "朝食", "トースト", "パン", "卵", "軽食", "カフェ",
             "egg", "toast", "breakfast", "bread", "brunch", "cafe", "fried", "yolk"],
    "description_ja": "こんがり焼いた厚切りの山型食パンに、縁がカリッとした目玉焼きが一つのっている。",
    "description_en": "A thick slice of toasted milk bread with two rounded shoulders and a crisp-edged fried egg.",
    "collider_mode": "compound",
    "studio_backdrop": (.216, .28, .32),
    "closeup_targets": [
        ("Fried edge", (-.012, -.039, .029), (-.028, -.09, .051)),
        ("Yolk", (.016, .007, .036), (.052, -.095, .076)),
        ("Crumb", (-.025, .048, .024), (-.009, .056, .071)),
        ("Ground and crust", (.045, -.053, .011), (.073, -.059, .024)),
    ],
    "cross_sections": [("Yolk", "X", .016), ("Crust", "Y", .023)],
}

# From the bottom centre of the tin to the cleft between the two domes.
HALF = [
    (0, -58.5), (25, -58.2), (43, -58.4), (50, -57.8), (53.4, -56.1),
    (55.1, -52.8), (55.5, -47.6), (55.2, -31.5), (54, -16), (53.5, 1),
    (52.8, 12.5), (51.3, 17), (53.8, 22.8), (55, 29), (54.3, 35.5),
    (52, 42), (48.3, 47.5), (43.4, 52.2), (37.4, 55.6), (30, 57.9),
    (23.6, 58.5), (16, 57.8), (9.3, 55.5), (3.8, 52.1), (0, 48.9),
]
OUTLINE = HALF+[(-x, y+.53*sin(.18*y)) for x, y in HALF[-2:0:-1]]
CRUST = [(.951, 0), (.986, .55), (1, 2.04), (.996, 24.87), (.984, 26.44), (.948, 27)]
# Radial advance, height above the bread, and distance on the unfolded rim.
LACE = [(0, 0, 6.2), (1.31, .68, 4.6), (1.88, 1.82, 3.1),
        (1.38, 2.85, 1.65), (.18, 3.08, 0), (-1.48, 2.55, -1.48)]
DOME = [(17.5, 32, 23.3), (17.16, 34.74, 20.52), (16.08, 37.35, 17.76),
        (14.38, 39.91, 14.79), (12.08, 42.11, 11.94), (9.2, 43.99, 8.96),
        (6.28, 45.1, 6.06), (3.2, 45.78, 3.1)]


def edge(t, offset):
    r = 1+.047*cos(3*t+.72)+.029*sin(5*t)+.031*sin(7*t-.8)+.018*cos(12*t)+.009*sin(19*t)
    a, b = (44*r+offset)*cos(t), (40*r+offset)*sin(t)
    return (a*cos(.365)-b*sin(.365), -2+a*sin(.365)+b*cos(.365))


def rim(t, k):
    offset, h, _ = LACE[k]
    crisp = .45*cos(7*t)+.68*sin(11*t-.56)+.4*sin(18*t+.67)+.22*cos(26*t)
    return (*edge(t, offset), 27+h+crisp*(0, .13, .47, .71, .66, .41)[k])


def inside(x, y, boundary):
    crossings = 0
    for (a, b), (c, d) in zip(boundary, boundary[1:]+boundary[:1]):
        if (b > y) != (d > y) and x < a+(c-a)*(y-b)/(d-b):
            crossings += 1
    return crossings % 2


def breakfast(mat, low=False):
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("Clay")

    def vert(x, y, z):
        return bm.verts.new((x*.001, y*.001, z*.001))

    def face(nodes, pixels):
        f = bm.faces.new(nodes)
        for loop, (u, v) in zip(f.loops, pixels, strict=True):
            loop[uv].uv = (u/1024, v/1024)

    def join(a, b, p, q):
        for i in range(len(a)):
            j = (i+1) % len(a)
            face([a[i], a[j], b[j], b[i]], [p[i], p[i+1], q[i+1], q[i]])

    def fill(rings, inset, project, down=False):
        points, edges = [], []
        for row in rings:
            start = len(points)
            points += row
            edges.extend((j, j+1 if j+1 < len(points) else start) for j in range(start, len(points)))
        points += inset
        xy = [v.co.xy*1000 for v in points]
        borders = [[v.co.xy*1000 for v in row] for row in rings]
        _, _, tris, mapping, _, _ = delaunay_2d_cdt(xy, edges, [], 1, .0001)
        assert len(mapping) == len(xy)
        for tri in tris:
            a, b, c = [mapping[j][0] for j in tri]
            x, y = (xy[a]+xy[b]+xy[c])/3
            if sum(inside(x, y, ring) for ring in borders) != 1:
                continue
            ids = [a, c, b] if down else [a, b, c]
            face([points[i] for i in ids], [project(*xy[i]) for i in ids])

    crust, strip = [], []
    length = np.cumsum([0]+[hypot(a-c, b-d) for (a, b), (c, d) in zip(OUTLINE, OUTLINE[1:]+OUTLINE[:1])])
    for i in ((0, 2, 3, 5) if low else range(6)):
        s, z = CRUST[i]
        crust.append([vert(x*s, y*s, z) for x, y in OUTLINE])
        strip.append([(16+992*d/length[-1], 515+2.53*(z+np.sign(z-12)*(1-s)*38)) for d in length])
    for i in range(len(crust)-1):
        join(crust[i], crust[i+1], strip[i], strip[i+1])
    fill([crust[0]], [], lambda x, y: (751+4.16*x, 250-4.16*y), True)

    def egg_uv(x, y):
        return (251+3.92*x, 811+3.92*y)

    lace, planar = [], []
    for k in ((0, 2, 4, 5) if low else range(6)):
        angles = [tau*j/64 for j in range(64)]
        lace.append([vert(*rim(t, k)) for t in angles])
        # Share the exact projected coordinates with the triangulated centre.
        ring = ([egg_uv(*(v.co.xy*1000)) for v in lace[-1]] if k == 5
                else [egg_uv(*edge(t, LACE[k][2])) for t in angles])
        planar.append(ring+[ring[0]])
    fill([crust[-1], lace[0]], [], lambda x, y: (250+4.16*x, 250+4.16*y))
    for i in range(len(lace)-1):
        join(lace[i], lace[i+1], planar[i], planar[i+1])

    dome, mapping = [], []
    m = 24 if low else 36
    for k in ((0, 1, 3, 5, 7) if low else range(8)):
        r, z, w = DOME[k]
        dirs = [(cos(tau*j/m), sin(tau*j/m)) for j in range(m+1)]
        dome.append([vert(16+r*a, 7+r*b, z) for a, b in dirs[:-1]])
        mapping.append([(746+8.23*w*a, 814+8.23*w*b) for a, b in dirs])
    inset = []
    boundary = [edge(t, -6.5) for t in angles]
    rng = np.random.default_rng(1402)
    for a in range(-4, 5):
        for b in range(-4, 5):
            x, y = 8.5*a+2.3*(b % 2)+rng.uniform(-1, 1), 8.42*b+rng.uniform(-1, 1)
            if inside(x, y, boundary) and hypot(x-16, y-7)>21:
                h = 31.17+rng.uniform(-.97, 1.65)
                if not low or (a+b) % 2 == 0:
                    inset.append(vert(x, y, h))
    fill([lace[-1], dome[0]], inset, egg_uv)
    for i in range(len(dome)-1):
        join(dome[i], dome[i+1], mapping[i], mapping[i+1])
    top = vert(16, 7, 46)
    for i in range(m):
        face([dome[-1][i], dome[-1][(i+1) % m], top], [mapping[-1][i], mapping[-1][i+1], (746, 814)])
    assert all(e.is_manifold for e in bm.edges)
    return new_mesh_object("Sunny side up", bm, mat, auto_smooth_deg=54, weighted_normal=False)


def breakfast_surface():
    v, u = np.mgrid[:1024, :1024]+.5
    rnd = np.random.default_rng(623)
    dust = rnd.standard_normal(u.shape)

    def noise(size):
        grid = rnd.standard_normal((size+1, size+1))
        a, b = np.modf(u*size/1024)
        c, d = np.modf(v*size/1024)
        i, j = d.astype(int), b.astype(int)
        return ((1-a)*((1-c)*grid[i, j]+c*grid[i+1, j])
                + a*((1-c)*grid[i, j+1]+c*grid[i+1, j+1]))

    # A small field of toasted pores at different sizes. Keep the crust
    # narrow on the two cut faces and darker on the tall side walls.
    def saturate(x):
        return np.clip(x, 0, 1)

    fine, mid, coarse = noise(375), noise(113), noise(29)
    hole = saturate(2*(fine+.45*mid-.94))
    crater = saturate(2.1*(mid+.22*coarse-1.13))
    x, y = (u-np.where(u<500, 250, 751))/4.16, np.where(u<500, v-250, 250-v)/4.16
    near = np.full((500, 1024), 999.)
    for (a, b), (c, d) in zip(OUTLINE, OUTLINE[1:]+OUTLINE[:1]):
        sx, sy = x[:500]-a, y[:500]-b
        dx, dy = c-a, d-b
        t = saturate((sx*dx+sy*dy)/(dx*dx+dy*dy))
        near = np.minimum(near, (sx-t*dx)**2+(sy-t*dy)**2)
    distance = np.zeros_like(x)
    distance[:500] = np.sqrt(near)
    crust = saturate(1.7-.242*distance+.093*coarse+.079*mid)
    freckle = .084*dust+.091*mid+.13*fine
    toast = saturate(.45+.19*coarse+.114*mid+.133*fine+.42*crust)
    crumb = (1-toast[..., None])*(1.0, .753, .357)+toast[..., None]*(.76, .29, .051)
    bread = crumb+crust[..., None]*((.408, .112, .021)-crumb)
    bread *= (1+freckle+.087*coarse-.33*hole-.29*crater)[..., None]
    height = .169*dust-.42*hole-.51*crater+.121*fine
    gloss = .701-.085*crust+.047*dust

    # Scrunched and browned albumen around the ragged perimeter gives
    # way to smooth white at the centre. Leave the yolk glossy.
    x, y = (u-251)/3.92, (v-811)/3.92+2
    a, b = x*cos(.365)+y*sin(.365), y*cos(.365)-x*sin(.365)
    t = np.arctan2(b/40, a/44)
    r = 1+.047*np.cos(3*t+.72)+.029*np.sin(5*t)+.031*np.sin(7*t-.8)+.018*np.cos(12*t)+.009*np.sin(19*t)
    margin = 42*(r-np.hypot(a/44, b/40))
    egg = (v > 597)&(u < 512)
    yolk = (v > 597)&~egg
    rim = saturate(.27-.21*margin+.224*mid+.074*dust+.116*coarse)
    bubbles = saturate((mid+.48*coarse-.9)*1.2)
    blister = saturate((noise(69)-1.28)*1.5)*saturate((12-margin)*.1)
    caramel = saturate(rim+.41*blister+.29*bubbles*saturate(1-.13*margin))
    white = (1+.029*mid+.022*coarse+.046*bubbles)[..., None]*(.963, .878, .686)
    # A little warmth where the white thickens against the yolk.
    inner = saturate((20.3-np.hypot(x-16, y-9))/3.2)
    white *= 1-inner[..., None]*(.041, .178, .362)
    amber = (1+.09*dust+.117*fine)[..., None]*(.686, .242, .042)
    bread[egg] = (white+(amber-white)*caramel[..., None])[egg]
    height[egg] = (.82*bubbles+1.23*blister+.16*mid+.11*coarse+.17*rim*dust)[egg]
    gloss[egg] = (.297+.131*rim+.03*fine)[egg]
    depth = saturate(np.hypot(u-746, v-814)/185)
    bread[yolk] = ((1-.18*depth**3+.008*coarse)[..., None]*(1., .301, .009))[yolk]
    height[yolk] = (.028*mid+.012*fine)[yolk]
    gloss[yolk] = (.193+.012*mid)[yolk]
    return mat_relief("Toasted crumb and egg", np.clip(bread, .002, 1), height, gloss)


def build():
    return {"objects": [breakfast(breakfast_surface())]}


def layout_lod1_uv0(objects):
    obj, = objects
    reduced = breakfast(obj.data.materials[0], True)
    obj.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    def solid(name, points):
        bm = bmesh.new()
        nodes = [bm.verts.new((x*.001, y*.001, z*.001)) for x, y, z in points]
        bmesh.ops.convex_hull(bm, input=nodes)
        bmesh.ops.delete(bm, geom=[p for p in nodes if not p.link_faces], context="VERTS")
        return new_mesh_object(name, bm, col=col)

    bread = [(x*s, y*s, z) for s, z in ((.951, 0), (1, .68), (1, 27)) for x, y in OUTLINE]
    white = [(*edge(tau*j/64, 2.32), z) for j in range(64) for z in (27, 32.86)]
    for r, z in ((16.88, 38.1), (12.82, 42.65), (7.84, 45.3), (4.1, 46)):
        white.extend((16+r*cos(tau*j/16), 7+r*sin(tau*j/16), z) for j in range(16))
    return [solid("Slice", bread), solid("Egg", white)]
