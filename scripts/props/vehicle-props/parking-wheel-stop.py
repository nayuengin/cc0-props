"""Precast parking stop, two vertical fixing sleeves and recessed prismatic reflectors. CC0 1.0."""

from itertools import pairwise
from math import cos, hypot, pi, sin

import bmesh
import bpy
import numpy as np
from mathutils import Vector
from mathutils.geometry import delaunay_2d_cdt

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief
from pipeline.turned_vessel import layout_uv0

PROP_META = {
    "id": "parking-wheel-stop",
    "name_ja": "コンクリートの車止め",
    "name_en": "Concrete Parking Stop",
    "category": "vehicle-props",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["車止め", "輪止め", "駐車場", "反射板", "駐車", "コンクリート", "外構", "アンカー",
             "concrete", "parking", "wheel", "stop", "kerb", "reflector", "anchor", "garage"],
    "description_ja": "正面に琥珀色の反射板が二枚ついた駐車場用の車止め。上面に固定用の穴が二つある。",
    "description_en": "A precast parking stop with two recessed amber reflectors and a pair of counterbored anchor holes.",
    "collider_mode": "compound",
    "studio_backdrop": (.22, .258, .29),
    "closeup_targets": [
        ("Reflector", (.19, -.058, .061), (.073, -.222, .115)),
        ("Anchor", (-.19, 0, .108), (-.025, -.039, .16)),
        ("Ground", (.257, -.061, .011), (.115, -.174, .023)),
        ("Heel", (-.226, .028, .105), (-.136, .165, .259)),
    ],
    "cross_sections": [("Anchor", "X", .19), ("Recess", "Z", .061)],
}

SKIN = [(296, 76, 0, 6), (299, 79, 1.6, 9), (300, 80, 4, 10), (300, 80, 10, 10),
        (299.6, 79.7, 12.05, 10), (298.5, 79, 14, 10), (244.5, 41.4, 108.5, 10),
        (241, 38, 112.7, 10), (237.4, 34.4, 114.65, 8), (235, 32, 115, 7)]
BORE = [(18, 115), (16.7, 114.35), (15.9, 113), (15.7, 111.7), (15.7, 94.6),
        (15.1, 94), (10.6, 94), (9.5, 92.9), (9.5, 1.6), (11.1, 0)]
# Each tuple is half-width, half-height, corner radius and depth along the sloping face.
LENS = [(40, 20.5, 6, 0), (38.4, 18.9, 5.4, .7), (36.2, 16.7, 4.7, 4.1),
        (35.4, 15.9, 3.9, 4.6), (34, 14.5, 3.5, 4.6), (33.5, 14, 3, 3.8),
        (33.5, 14, 3, 2.7), (32.75, 13.25, 2.25, 2.2)]
SLOPE = hypot(37.6, 94.5)
DY, DZ = 37.6/SLOPE, 94.5/SLOPE


def outline(w, h, r, n):
    for i, (a, b) in enumerate(((1, -1), (1, 1), (-1, 1), (-1, -1))):
        for k in range(n+1):
            t = (i-1+k/n)*pi/2
            yield a*(w-r)+r*cos(t), b*(h-r)+r*sin(t)


def shell(mat, lod=False):
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("Clay")
    n = 2 if lod else 3
    samples = 20 if lod else 28
    stride = n+1

    def vertex(x, y, z):
        return bm.verts.new((x*.001, y*.001, z*.001))

    def face(nodes, coords):
        f = bm.faces.new(nodes)
        for loop, (x, y) in zip(f.loops, coords, strict=True):
            loop[uv].uv = (x/1024, y/1024)

    def panel(contours, project):
        nodes, groups, edges = [], [], []
        for i, row in enumerate(contours):
            start = len(nodes)
            nodes.extend(row)
            groups.extend([i]*len(row))
            edges.extend((j, j+1 if j+1 < len(nodes) else start) for j in range(start, len(nodes)))
        chart = [Vector(project(v.co*1000)) for v in nodes]
        _, _, tris, source, _, _ = delaunay_2d_cdt(chart, edges, [], 0, 1e-5)
        assert all(len(ids) == 1 for ids in source)
        for tri in tris:
            a, b, c = [source[k][0] for k in tri]
            if groups[a] and groups[a] == groups[b] == groups[c]:
                continue
            face([nodes[a], nodes[b], nodes[c]], [chart[a], chart[b], chart[c]])

    def band(a, b, p, q, spans):
        for j in spans:
            k = (j+1) % len(a)
            face([a[j], a[k], b[k], b[j]], [p[j], p[j+1], q[j+1], q[j]])

    body, sides, ends = {}, {}, {}
    run = rise = 0
    keys = (0, 2, 3, 5, 6, 7, 9) if lod else range(len(SKIN))
    for i in keys:
        x, y, z, r = SKIN[i]
        pts = list(outline(x, y, r, n))
        body[i] = [vertex(a, b, z) for a, b in pts]
        if i:
            run += hypot(y-last_y, z-last_z)
            rise += hypot(x-last_x, z-last_z)
        last_x, last_y, last_z = x, y, z
        sides[i] = [(390+1.25*a, 250+1.42*run) if b < 0 else (390-1.25*a, 461+1.42*run)
                    for a, b in pts]
        sides[i].append(sides[i][0])
        ends[i] = [(900+1.13*(s*(y-r)+(j % stride/n-(s < 0))*pi*r/2), base+1.19*rise)
                   for base in (40, 257) for s in (-1, 1) for j in range(stride)]

    front, back = 4*stride-1, 2*stride-1
    for i, k in pairwise(keys):
        a, b = body[i], body[k]
        band(a, b, ends[i], ends[k], [j for j in range(front) if j != back])
        band(a, b, sides[i], sides[k], [back] if i == 5 else [back, front])

    bores, windows = [], []
    for side, centre in zip((-1, 1), (202, 590)):
        x = side*190
        rows, coords = [], []
        dist = 0
        for idx in ((0, 2, 4, 5, 6, 7, 8, 9) if lod else range(len(BORE))):
            r, z = BORE[idx]
            if idx:
                dist += hypot(z-prev_z, r-prev_r)
            prev_z, prev_r = z, r
            angles = [2*pi*k/samples for k in range(samples+1)]
            rows.append([vertex(x+r*cos(a), r*sin(a), z) for a in angles[:-1]])
            coords.append([(840+106*(side+1)/2+(a-pi)*1.24*12, 583+1.47*dist) for a in angles])
        for i in range(len(rows)-1):
            band(rows[i], rows[i+1], coords[i], coords[i+1], range(samples))
        bores.append((rows[0], rows[-1]))

        rows, coords = [], []
        for idx in ((0, 2, 3, 4, 5, 6, 7) if lod else range(len(LENS))):
            w, h, r, d = LENS[idx]
            pts = list(outline(w, h, r, n))
            rows.append([vertex(x+a, -79+(52+b)*DY+d*DZ, 14+(52+b)*DZ-d*DY) for a, b in pts])
            # Unfold the gasket and turned lip beyond the edge of the amber face.
            extra = [5.4, 4.9, 3.1, 2.6, 2.5, 1.5, .25, 0][idx]
            ring = [(centre+4.1*a, 901+4.1*b) for a, b in outline(w+extra, h+extra, r+extra, n)]
            coords.append(ring+[ring[0]])
        windows.append(rows[0])
        for i in range(len(rows)-1):
            band(rows[i], rows[i+1], coords[i], coords[i+1], range(4*stride))
        face(rows[-1], coords[-1][:-1])

    panel([body[9], *(p[0] for p in bores)], lambda p: (390+1.25*p.x, 727+1.25*p.y))
    panel([body[0], *(p[1] for p in bores)], lambda p: (390+1.25*p.x, 125-1.25*p.y))
    start = sides[5][0][1]
    panel([[body[5][-1], body[5][0], body[6][0], body[6][-1]], *windows],
          lambda p: (390+1.25*p.x, start+1.42*(p.z-14)/DZ))
    assert all(e.is_manifold for e in bm.edges)
    return new_mesh_object("Precast stop", bm, mat, auto_smooth_deg=44, weighted_normal=False)


def build():
    rng = np.random.default_rng(496)
    v, u = np.mgrid[:1024, :1024]+.5
    sand = rng.standard_normal(u.shape)
    # Small aggregate in a fine mortar, occasional round air pockets.
    def scatter(k):
        values = rng.standard_normal((k, k))
        y, x = v*k/1024, u*k/1024
        i, j = y.astype(int), x.astype(int)
        a, b = (i+1) % k, (j+1) % k
        return ((1-y % 1)*((1-x % 1)*values[i, j]+(x % 1)*values[i, b])
                + (y % 1)*((1-x % 1)*values[a, j]+(x % 1)*values[a, b]))

    oxide = scatter(36)
    grain = scatter(395)
    pores = np.clip((grain-1.13)*1.76, 0, 1)
    chips = np.clip((-grain-1.08)*1.3, 0, 1)
    base = 1+.116*sand+.058*oxide+.041*scatter(115)-.72*pores+.35*chips
    stone = base[..., None]*(.44, .422, .387)+oxide[..., None]*(.009, 0, -.011)
    relief = .143*sand-.7*pores+.118*chips+.07*grain
    rough = .79+.047*sand-.11*chips

    x = (np.where(u < 396, u-202, u-590))/4.1
    y = (v-901)/4.1
    d = np.hypot(np.maximum(abs(x)-30.5, 0), np.maximum(abs(y)-11, 0))-3
    gasket = np.clip(2*(4.31-d), 0, 1)
    amber = np.clip(3*(1.3-d), 0, 1)
    core = np.clip(-d-.88, 0, 1)
    # Staggered corner cubes behind the clear lens. Alternate three faces.
    a, b = x/3.28, y/(3.28*3**.5)
    alt = (a.round()-a)**2+3*(b.round()-b)**2 > (a % 1-.5)**2+3*(b % 1-.5)**2
    dx = np.where(alt, a % 1-.5, a-a.round())
    dy = np.where(alt, b % 1-.5, b-b.round())*3**.5
    border = np.clip((np.maximum(abs(dx), .5*abs(dx)+.866*abs(dy))-.398)*12, 0, 1)
    facet = np.where(dy < -abs(dx)*.577, .8, np.where(dx < 0, 1.16, 1.34))
    flash = (1+core*(facet-1-.41*border)+.022*sand-.3*np.exp(-((d+.21)/.28)**2))
    rubber = (1+.066*sand)[..., None]*(.029, .026, .023)
    colour = stone+(rubber-stone)*gasket[..., None]
    colour += (flash[..., None]*(.966, .289, .009)-colour)*amber[..., None]
    height = relief*(1-gasket)+.048*sand*gasket-.185*border*core
    mat = mat_relief("Aggregate and amber", colour, height, rough-.23*gasket-.32*amber)
    return {"objects": [shell(mat)]}


def layout_lod1_uv0(objects):
    obj, = objects
    reduced = shell(obj.data.materials[0], True)
    obj.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    bm = bmesh.new()
    rows = [[bm.verts.new((.001*a, .001*b, .001*z)) for a, b in outline(x, y, 3, 1)]
            for x, y, z, _ in SKIN]
    for a, b in pairwise(rows):
        for i in range(len(a)):
            bm.faces.new((a[i-1], a[i], b[i], b[i-1]))
    bm.faces.new(rows[0][::-1])
    bm.faces.new(rows[-1])
    return [new_mesh_object("Chamfered envelope", bm, col=col)]
