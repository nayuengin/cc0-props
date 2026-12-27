"""Curved wheel chock with six moulded grip bars. CC0 1.0."""

from itertools import pairwise
from math import cos, hypot, pi, radians, sin

import bmesh
import bpy
import numpy as np
from mathutils.geometry import delaunay_2d_cdt

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief
from pipeline.turned_vessel import layout_uv0

PROP_META = {
    "id": "wheel-chock",
    "name_ja": "反射板付きの輪止め",
    "name_en": "Reflective Wheel Chock",
    "category": "vehicle-props",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["輪止め", "タイヤ", "車止め", "駐車場", "整備", "傾斜",
             "ゴム", "反射板", "wheel", "chock", "parking", "garage", "rubber", "tyre", "reflector"],
    "description_ja": "斜面に滑り止めの突起が六つ並ぶゴム製の輪止め。左右の側面に黄色い反射板が付いている。",
    "description_en": "A rubber wheel chock with a curved face, six integral grip bars and a yellow honeycomb reflector on each side.",
    "collider_mode": "compound",
    "studio_backdrop": (.345, .375, .406),
    "closeup_targets": [
        ("Tread root", (.009, -.042, .056), (.012, -.063, .071)),
        ("Toe", (-.088, -.039, .011), (-.067, -.047, .038)),
        ("Honeycomb", (.062, -.05, .053), (-.024, -.075, .013)),
        ("Heel", (.086, .044, .108), (.038, .07, .032)),
    ],
    "cross_sections": [("Tyre seat", "Y", 0), ("Rib", "X", .009)],
}


def ramp(x):
    u = x+95
    return 11+.21*u+.001909*u*u


def contour(n):
    # Counter-clockwise around XZ; each tread occupies one panel.
    slope = []
    tread = []
    for x in (65, 37, 9, -19, -47, -75):
        span = 10.6/hypot(1, .21+.003818*(x+95))
        tread.append(len(slope))
        slope.extend((u, ramp(u)) for u in (x+span, x-span))

    def arc(x, z, r, start, end):
        a = np.linspace(radians(start), radians(end), n+1)
        return list(zip(x+r*np.cos(a), z+r*np.sin(a)))

    points = arc(90.5, 7, 7, -90, 0)+arc(89.5, 104, 8, 0, 132)
    seats = {len(points)+i for i in tread}
    points += slope+arc(-93.4, 7.25, 4.1, 102, 180)+arc(-93.3, 4.2, 4.2, 180, 270)
    return np.array(points), seats


def build_shell(mat, count, bevel, corners):
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("Clay")

    def vertex(xz, y):
        return bm.verts.new((.001*xz[0], .001*y, .001*xz[1]))

    def face(nodes, coords):
        f = bm.faces.new(nodes)
        for loop, point in zip(f.loops, coords, strict=True):
            loop[uv].uv = point

    pts, seats = contour(count)
    sides = np.roll(pts, -1, 0)-pts
    edge = np.linalg.norm(sides, axis=1)
    step = sides/edge[:, None]
    normals = np.stack((-step[:, 1], step[:, 0]), axis=1)
    inset = normals+np.roll(normals, 1, 0)
    inset /= (inset*normals).sum(axis=1)[:, None]
    dist = np.cumsum([0, *edge])
    r = 1.95
    rows = []
    for sign in (-1, 1):
        for i in range(bevel+1):
            a = pi*.5*(i if sign < 0 else bevel-i)/bevel
            profile = pts+r*(1-sin(a))*inset
            y = sign*(50-r*(1-cos(a)))
            nodes = [vertex(p, y) for p in profile]
            if a == 0:
                # Negative Y shows the original silhouette, positive Y its reverse.
                chart = [(.25 if sign < 0 else .75)+(-sign*x)*.00239 for x in profile[:, 0]]
                coords = list(zip(chart, .015+.00262*profile[:, 1]))
                # Triangulate the concave cheek before the exporter sees it.
                outline = [p.co.xz for p in nodes]
                _, _, tris, orig, _, _ = delaunay_2d_cdt(
                    outline, [], [list(range(len(nodes)))], 1, 1e-7)
                assert len(tris) == len(nodes)-2 and all(len(ids) == 1 for ids in orig)
                for tri in tris:
                    ids = [orig[k][0] for k in (tri if sign < 0 else tri[::-1])]
                    face([nodes[k] for k in ids], [coords[k] for k in ids])
            rows.append((nodes, sign*(50-r+r*(pi/2-a))))

    def tread(base, index, chart):
        # Form the shoulder and rounded crown from the same vertices as
        # the tread roots. Higher loops are inset on all four sides.
        levels = [(9.8, 0.), (9.15, .4), (8.70, 1.27),
                  (7.48, 3.47), (6.93, 4.13), (6.25, 4.35)]
        loops = []
        for k, (half, h) in enumerate(levels):
            if corners == 1 and k in (1, 4):
                continue
            ring = []
            for dx, dy, start in [(-1, -1, 270), (-1, 1, 180), (1, 1, 90), (1, -1, 0)]:
                radius = 1.8+.4*(half-6.25)
                for a in np.linspace(radians(start), radians(start-90), corners+1):
                    t = edge[index]/2+(half-radius)*dx+radius*cos(a)
                    y = (34+half-radius)*dy+radius*sin(a)
                    node = vertex(pts[index]+step[index]*t-normals[index]*h, y)
                    ring.append((node, chart(y, dist[index]+t)))
            loops.append(ring)
        inner = loops[0]
        for j in range(4):
            k = j*(corners+1)
            for i in range(k, k+corners):
                face(*zip(base[j], inner[i+1], inner[i]))
            face(*zip(base[j], base[(j+1)%4], inner[(k+corners+1) % len(inner)], inner[k+corners]))
        for a, b in pairwise(loops):
            for i in range(len(a)):
                face(*zip(a[i-1], a[i], b[i], b[i-1]))
        face(*zip(*loops[-1]))

    for lane, (start, end) in enumerate(pairwise([0, min(seats)+2, len(pts)-1, len(pts)])):
        def chart(y, length):
            return ((lane+.5)/3+y*.00307, .331+.651*(length-dist[start])/(dist[end]-dist[start]))

        for k, ((a, ya), (b, yb)) in enumerate(pairwise(rows)):
            for i in range(start, end):
                j = (i+1) % len(pts)
                s, t = dist[i:i+2]
                poly = [(a[i], chart(ya, s)), (b[i], chart(yb, s)),
                        (b[j], chart(yb, t)), (a[j], chart(ya, t))]
                if k == bevel and i in seats:
                    tread(poly, i, chart)
                else:
                    face(*zip(*poly))
    assert all(e.is_manifold and e.is_contiguous for e in bm.edges)
    return new_mesh_object("Moulded chock", bm, mat, auto_smooth_deg=54)


def reflectors(u, v):
    # Signed distance to an inset, rounded, triangular reflective patch.
    x = np.where(u < .5, u-.25, .75-u)/.00239
    z = (v-.015)/.00262
    radius = 3.8
    a = 70/107
    b = 16+a*26-radius*hypot(1, a)
    left, right, bottom = (16+radius-b)/a, 81-radius, 16+radius
    top = a*right+b
    d = np.minimum.reduce([z-bottom, right-x, (a*x+b-z)/hypot(1, a)])
    for cx, cz in [(left, bottom), (right, bottom), (right, top)]:
        dx, dz = x-cx, z-cz
        outside = ((dx <= 0) & (dx+a*dz <= 0) if cx == left
                   else (dz >= 0) & (dx+a*dz >= 0) if cz == top
                   else (dx >= 0) & (dz <= 0))
        d = np.where(outside, -np.hypot(dx, dz), d)
    return x, z, d+radius


def build():
    rng = np.random.default_rng(571)
    v, u = (np.mgrid[:1024, :1024]+.5)/1024
    x, z, d = reflectors(u, v)
    grit = rng.standard_normal(x.shape)
    grain = .096*grit+.062*rng.standard_normal((512, 512)).repeat(2, 0).repeat(2, 1)
    scuffs = .34*np.clip(np.sin(153*z/112+.033*x)+.74*grit-2.18, 0, 1)
    rim = np.exp(-((d+1.35)/.6)**2)
    rubber = (1+grain+scuffs-.36*rim)[..., None]*(.031, .035, .039)

    # Nearest centre in a triangular lattice defines the honeycomb cell.
    y = z/2.65
    col = x/(2.65*3**.5)
    cell = np.minimum(np.hypot((col-col.round())*3**.5, y-y.round()),
                      np.hypot(((col % 1)-.5)*3**.5, (y % 1)-.5))
    grid = np.clip(10*(cell-.38), 0, 1)
    field = np.clip(d*1.9+.5, 0, 1)
    interior = np.clip(d-1.15, 0, 1)
    pigment = (1-.224*grid*interior+.033*grit)[..., None]*(.97, .557, .018)
    colour = rubber+(pigment-rubber)*field[..., None]
    height = .12*grit*(1-.76*field)-.33*rim+.29*field-.144*grid*interior
    roughness = .745+.046*grit-.483*field+.062*grid*interior
    mat = mat_relief("Tyre rubber and honeycomb foil", colour, height, roughness)
    return {"objects": [build_shell(mat, 7, 3, 3)]}


def layout_lod1_uv0(objects):
    obj, = objects
    reduced = build_shell(obj.data.materials[0], 4, 2, 1)
    obj.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    # Four convex spans approximate the concave envelope of the six treads.
    def crown(x):
        return ramp(x)+4.64*hypot(1, .21+.003818*(x+95))

    def span(i, points):
        bm = bmesh.new()
        xz = [(points[0][0], 0), (points[-1][0], 0)]+points[::-1]
        a, b = [[bm.verts.new((.001*x, y, .001*z)) for x, z in xz] for y in (-.05, .05)]
        bm.faces.new(a)
        bm.faces.new(b[::-1])
        for j in range(len(a)):
            bm.faces.new((a[j-1], b[j-1], b[j], a[j]))
        return new_mesh_object(f"Span {i}", bm, col=col)

    xx = [-88, -47, -5, 36, 78]
    groups = [[(x, crown(x)), (y, crown(y))] for x, y in pairwise(xx)]
    groups[0][:0] = [(-97.5, 9.6), (-94.8, 12.1)]
    groups[-1] += [(85.5, 112), (93, 112), (97.5, 108)]
    return [span(i, points) for i, points in enumerate(groups)]
