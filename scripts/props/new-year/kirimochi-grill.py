"""Two puffed blocks of kirimochi on a stainless tabletop grate. CC0 1.0."""

from math import cos, pi, sin

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief
from pipeline.turned_vessel import layout_uv0

PROP_META = {
    "id": "kirimochi-grill",
    "name_ja": "切り餅の焼き網",
    "name_en": "Kirimochi Grill",
    "category": "new-year",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["餅", "おもち", "焼き餅", "切り餅", "焼き網", "正月", "和食", "網", "ステンレス",
             "mochi", "rice cake", "grill", "mesh", "rack", "Japanese", "new year", "food"],
    "description_ja": "脚付きの小さな焼き網。ふっくら膨らんだ切り餅二つにこんがり焼き色がついている。",
    "description_en": "Two puffed, golden-brown rice cakes on a small stainless steel rack with bent loop legs.",
    "collider_mode": "compound",
    "studio_backdrop": (.188, .219, .262),
    "closeup_targets": [
        ("Ground and foot", (-.086, .049, .009), (-.065, .048, .018)),
        ("Blisters", (-.034, -.005, .074), (-.067, -.098, .099)),
        ("Cross wires", (.077, -.04, .05), (-.036, -.063, .048)),
        ("On the grate", (.032, -.018, .053), (.014, -.097, .009)),
    ],
    "cross_sections": [("Rack", "X", -.0321), ("Rice", "Y", .002)],
}

DECK = 52.95
TAU = 2*pi


# Cross-section of solid bent flat stock. The two outside corners have
# a small chamfer. The inner side wall and the nine wires share vertices.
PROFILE = ((4, 12.65), (3.65, 13), (-3.65, 13), (-4, 12.65), (-4, 6), (4, 6))
CENTRES = ((52, 39), (-52, 39), (-52, 13), (52, 13))
BAR = 49.65


def bend(side, j, quadrant, high):
    dx, r = PROFILE[j]
    y, z = CENTRES[quadrant]
    # Use the extra segments for the outside silhouette of the lower bends.
    outside, inside = ((4, 14), (3, 7)) if high else ((3, 8), (2, 4))
    steps = (outside if j < 4 else inside)[quadrant >= 2]
    for i in range(steps+1):
        a = i/steps
        t = pi/2*(quadrant+a)
        yield a, (86*side+dx, y+r*cos(t), z+r*sin(t))


def cake(side, high):
    # The crust has a low shoulder and a softer, off-centre inflated crown.
    # (half-width fraction, height, radius on the flat UV chart)
    sections = [(.77, 0, .623), (.88, .48, .714), (.972, 2.35, .811), (.997, 5.2, .9),
                (1., 9., 1.), (.984, 13.8, .899), (.955, 17.3, .824), (.898, 20., .752),
                (.805, 21.6, .672), (.699, 22.6, .587), (.569, 24.3, .481),
                (.455, 26.6, .392), (.303, 28.8, .261), (.151, 29.78, .128)]
    if not high:
        sections = [sections[i] for i in (0, 2, 4, 6, 8, 10, 12, 13)]
    points = 16
    for r, z, rho in sections:
        h = z/30
        row, chart = [], []
        for j in range(points):
            a = TAU*j/points
            c, s = cos(a), sin(a)
            k = (c**4+s**4)**(-.25)
            # Round the corners as the cake rises. Keep a planar heel.
            d = (1-h*h)*k+h*h
            skin = 1+h*(1-h)*(.076*sin(3*a+side)+.05*cos(5*a+2*side))
            x = 34*side + (23.6*r*c*d*skin + 3*side*h**3)
            y = 5*side + (31.8*r*s*d*skin - 4*h**3)
            dome = z*(1 if side < 0 else .85)
            dome += h*(1-h)*(3*sin(3*a-side)+2*cos(2*a+side))
            row.append((x, y, DECK+dome))
            chart.append((rho*c*k, rho*s*k))
        yield row, chart, z
    yield [(37*side, 5*side-4, DECK+(30 if side < 0 else 25.5))], [(0, 0)], 30


def geometry(mat, high):
    bm = bmesh.new()
    layer = bm.loops.layers.uv.new("Clay")

    def ring(points):
        return [bm.verts.new((.001*x, .001*y, .001*z)) for x, y, z in points]

    def face(verts, xy):
        f = bm.faces.new(verts)
        for loop, (x, y) in zip(f.loops, xy, strict=True):
            loop[layer].uv = (x/1024, y/1024)

    def bridge(a, b):
        # Profiles in increasing arc length, including the unequal tessellations
        # on the planar sides of a bend and the lands above/below the openings.
        i = j = 0
        while i+1 < len(a) or j+1 < len(b):
            u = a[i+1][1][0] if i+1 < len(a) else float("inf")
            v = b[j+1][1][0] if j+1 < len(b) else float("inf")
            corners = [a[i], b[j]]
            du, dv = abs(u-b[j][1][0]), abs(v-a[i][1][0])
            same = u == v and a[i][1][0] == b[j][1][0]
            if same or dv <= du:
                j += 1
                corners.append(b[j])
            if same or du < dv:
                i += 1
                corners.append(a[i])
            face(*zip(*corners))

    def strip(ends, start, width, base, capped):
        left, right = ends
        for j in range(6):
            k = (j+1) % 6
            top, bottom = base+22*(1-j/6), base+22*(1-(j+1)/6)
            face([left[j], left[k], right[k], right[j]],
                 [(start, top), (start, bottom), (start+width, bottom), (start+width, top)])
        if capped:
            for idx, end in enumerate(ends):
                p = 2*idx-1
                face(end, [(start+idx*width+p*(23+5*cos(j*TAU/6)), base+11+5*sin(j*TAU/6))
                           for j in range(6)])

    def leg(side):
        slot = 3 if side > 0 else 5
        base = 410 if side > 0 else 326
        quarter = 9*pi/2
        scale = 992/(260+4*quarter)
        left = 16+scale*quarter
        wall = 82*side

        def xy(y, z):
            q = (z-45)/6.65
            j = slot+(1-q if side > 0 else q)
            return left+scale*(52-y), base+70*(1-j/6)

        curves = []
        for j in range(6):
            line = []
            for quadrant in range(4):
                lead = 16+scale*((0, 104, 130, 234)[quadrant]+quarter*quadrant)
                for t, point in bend(side, j, quadrant, high):
                    line.append((ring([point])[0], lead+scale*quarter*t))
                if quadrant == 0 and j in (slot, (slot+1) % 6):
                    z = 39+PROFILE[j][1]
                    for y in (35.7, 11.9, -11.9, -35.7):
                        line.append((ring([(wall, y, z)])[0], left+scale*(52-y)))
            curves.append(line)

        def chart(j):
            row = curves[j % 6]
            v = base+70*(1-j/6)
            return [(p, (u, v)) for p, u in row+[(row[0][0], 1008)]]

        for j in range(6):
            a, b = chart(j), chart(j+1)
            if j != slot:
                bridge(a, b)
                continue
            # Remove the complete inner straight from the sweep. Six vertices
            # per opening continue directly into the uncapped bearer.
            start = (4 if high else 3) if side > 0 else (3 if high else 2)
            end = (3 if high else 2) if side > 0 else (4 if high else 3)
            bridge(a[:start+1], b[:end+1])
            bridge(a[start+5:], b[end+5:])
            a, b = a[start:start+6], b[end:end+6]
            upper, lower = (a, b) if side > 0 else (b, a)

        holes = []
        for i in range(9):
            centre = (4-i)*11.9
            yz = [(centre+1.25*cos(j*TAU/6)/cos(pi/6), BAR+1.25*sin(j*TAU/6)/cos(pi/6))
                  for j in range(6)]
            rim = ring([(wall, y, z) for y, z in yz])
            holes.append([(v, xy(y, z)) for v, (y, z) in zip(rim, yz)])

        bridge(upper, [row[j] for row in holes for j in (1, 2)])
        bridge([row[j] for row in holes for j in (5, 4)], lower)
        for a, b in zip(holes, holes[1:]):
            face(*zip(a[2], a[3], b[0], b[1]))
            face(*zip(a[3], a[4], b[5], b[0]))
        for edge, indices in ((0, (1, 0, 5)), (-1, (2, 3, 4))):
            a, b = upper[edge], lower[edge]
            p, q, r = (holes[edge][j] for j in indices)
            for tri in ((a, p, q), (a, q, b), (b, q, r)):
                face(*zip(*tri))
        return [[v for v, _ in row] for row in holes]

    for i, ends in enumerate(zip(leg(-1), leg(1))):
        strip(ends, 45, 511, 497+35*i, False)

    # The crossed wires are resistance welded at the lower course.
    for i in range(12):
        x = (i-5.5)*11.1
        ends = [ring([(x-1.15*cos(j*TAU/6)/cos(pi/6), y, DECK-1.15+1.15*sin(j*TAU/6)/cos(pi/6))
                      for j in range(6)]) for y in (-50.25, 50.25)]
        strip(ends, 653, 326, 497+35*i, True)

    for index, side in enumerate((-1, 1)):
        rows = [(ring(row), chart, z) for i, (row, chart, z) in enumerate(cake(side, high))
                if not high or i not in (3, 7, 9, 11)]
        x = 128+256*index

        def project(points, top):
            return [(x+118*a+(0 if top else 512), 156+(146 if top else -146)*b)
                    for a, b in points]

        base, chart, _ = rows[0]
        center = ring([(34*side, 5*side, DECK)])[0]
        for j in range(len(base)):
            k = (j+1) % len(base)
            face([base[k], base[j], center], project([chart[k], chart[j], (0, 0)], False))
        for (a, left, z), (b, right, _) in zip(rows, rows[1:]):
            for j in range(len(a)):
                k = (j+1) % len(a)
                if len(b) == 1:
                    face([a[j], a[k], b[0]], project([left[j], left[k], right[0]], True))
                else:
                    face([a[j], a[k], b[k], b[j]],
                         project([left[j], left[k], right[k], right[j]], z >= 9))
    assert all(e.is_manifold for e in bm.edges)
    assert sum(len(f.verts)-2 for f in bm.faces) == (1996 if high else 1580)
    return new_mesh_object("Kirimochi", bm, mat, auto_smooth_deg=76, weighted_normal=False)


def finish():
    rng = np.random.default_rng(1463)
    y, x = np.mgrid[:1024, :1024]+.5
    grain = rng.normal(0, 1, y.shape)
    brush = np.sin(2.9*y+.41*np.sin(.04*x)+.8*grain)
    patina = np.cos(.07*y+.005*x)+np.sin(.018*x-.024*y)
    steel = .94+.012*grain+.031*brush+.02*patina
    colour = steel[..., None]*np.array([.557, .542, .529])
    relief = .014*brush+.006*grain
    rough = .31+.054*brush+.024*grain+.021*patina

    for i in range(4):
        region = np.s_[:316, 256*i:256*(i+1)]
        u = (x[region]-128-256*i)/118
        v = (y[region]-156)/146
        pores = grain[region]

        def speckle(n):
            # Interpolate a grid of noise samples with smoothstep.
            p, q = (u+1.2)*n, (v+1.2)*n
            ix, iy = p.astype(int), q.astype(int)
            a, b = p-ix, q-iy
            a, b = a*a*(3-2*a), b*b*(3-2*b)
            grid = rng.normal(0, 1, (3*n+3, 3*n+3))
            return ((1-b)*(grid[iy, ix]*(1-a)+grid[iy, ix+1]*a)
                    + b*(grid[iy+1, ix]*(1-a)+grid[iy+1, ix+1]*a))

        small = speckle(50)
        crust = speckle(14)
        warm = speckle(4)
        mask = np.clip((1-(u**4+v**4)**.25)*4, 0, 1)
        fleck = .118*crust+.057*small+.034*pores
        if i < 2:
            brown = np.zeros_like(u)
            for _ in range(19):
                cx, cy = rng.uniform(-.65, .65, 2)
                r = rng.uniform(.07, .25)
                brown += np.exp(-((u-cx)**2+1.6*(v-cy)**2)/r**2)
            puff = np.exp(-((u-.16*(2*i-1))**2+1.1*(v+.16)**2)/.215)
            heat = (.22+.46*puff+.40*np.tanh(brown)+.080*warm+fleck)*mask
        else:
            marks = np.cos((u*29+34*(2*(i % 2)-1))*TAU/11.1+pi)
            heat = (.22+.12*warm+.18*marks+fleck)*mask
        # A papery film lifts into little bubbles mostly on the toasted crown.
        bubbles = np.clip((crust+.18*small-.65)*1.65, 0, 1)*mask
        heat += (.115*bubbles-.13*bubbles**4)*mask
        amber = np.clip(heat-.15, 0, 1)
        toast = 1-np.exp(-amber[..., None]**2*np.array([2.25, 5.9, 12.5]))
        rice = np.array([.888, .832, .735])*(1-toast)+np.array([.102, .033, .008])*toast
        colour[region] = rice*(1+mask*(.021*pores+.032*small+.019*warm))[..., None]
        relief[region] = mask*(.077*pores+.20*small+.33*crust+.47*warm+.16*amber+.66*bubbles)
        rough[region] = .49+mask*(.04*pores-.14*amber+.047*crust-.085*bubbles)
    return mat_relief("Toast and steel", colour, relief, rough, (y > 316)*.953)


def build():
    return {"objects": [geometry(finish(), True)]}


def layout_lod1_uv0(objects):
    obj, = objects
    low = geometry(obj.data.materials[0], False)
    obj.data = low.data
    bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(objects)


def crust_envelope(side):
    # Reduced shoulder rings surround both tessellations, sharing the
    # same flat seat and the actual crown height.
    for i, (row, _, z) in enumerate(cake(side, True)):
        if i in (1, 2, 4, 6, 8, 10, 12, 13):
            for x, y, h in row:
                yield (x+.052*(x-34*side), y+.052*(y-5*side),
                       DECK if i == 1 else min(h+.85, DECK+(30 if side < 0 else 25.5)))


def build_colliders(col):
    parts = []

    def hull(points):
        bm = bmesh.new()
        for v in sorted(set(points)):
            bm.verts.new(tuple(.001*c for c in v))
        bmesh.ops.convex_hull(bm, input=list(bm.verts))
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
        parts.append(new_mesh_object("Grill", bm, col=col, weighted_normal=False))

    for side in (-1, 1):
        for q in range(4):
            # Both LODs use the same ends of each bend. Convex hulls only
            # need the outer curve and the end sections of the inner curve.
            ends = []
            arc = []
            for j in range(6):
                points = [p for _, p in bend(side, j, q, True)]
                ends.extend([points[-1], next(bend(side, j, (q+1) % 4, True))[1]])
                if j < 4:
                    arc.extend(points)
                    arc.extend(p for s, p in bend(side, j, q, False) if 0 < s < 1)
                else:
                    arc.extend([points[0], points[-1]])
            hull(arc)
            hull(ends)
        hull(list(crust_envelope(side)))
    hull([(x, y, z) for x in (-82, 82) for y in (-50.25, 50.25) for z in (BAR-1.25, DECK)])
    return parts
