"""Broadleaf cattails with arched blades and three velvet spikes. CC0 1.0."""

from itertools import pairwise, product
from math import cos, hypot, radians, sin, tau

import bmesh
import bpy
import numpy as np
from mathutils.geometry import delaunay_2d_cdt

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief
from pipeline.turned_vessel import layout_uv0

PROP_META = {
    "id": "cattail-clump",
    "name_ja": "ガマの群生",
    "name_en": "Cattail Clump",
    "category": "plants",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["ガマ", "蒲", "水草", "水辺", "湿地", "沼",
             "穂", "湖", "植物", "cattail", "bulrush", "marsh", "pond", "wetland", "plant", "reeds"],
    "description_ja": "水辺に生えるガマの株。細長い葉の間から、高さの違う茶色い穂が三本伸びる。",
    "description_en": "Three brown seed heads rise through a fan of narrow green leaves. The root ball can be set into a pond bank.",
    "collider_mode": "compound",
    "studio_backdrop": (.368, .385, .396),
    "closeup_targets": [
        ("Base and ground", (0, -.047, .083), (.317, -.622, .099)),
        ("Seed head", (.018, .021, .943), (.248, -.598, .082)),
        ("Sprouts", (-.054, .021, .14), (-.154, .139, .216)),
        ("Arch", (-.283, .015, .555), (-.107, -.443, .151)),
    ],
    "cross_sections": [("Roots", "Y", 0), ("Spikes", "Y", .019)],
}

# Millimetres. Each blade describes a rising stem followed by a circular
# bend. The longer blades turn past horizontal and hang back towards the bank.
# The two outermost tips balance each opposing tip about the root ball.
# azimuth, straight section, bend radius, angle, free end, width, twist
BLADES = [
    (-156, 182, 321, 82, 58, 27, 27),
    (177, 216, 205, 167, 163, 26, -31),
    (146, 212, 249, 124, 38, 29, -41),
    (-119, 265, 301, 60, 48, 25, 29),
    (102, 283, 375, 51, 21, 25, -21),
    (57, 177, 256, 96, 48, 23, 31),
    (13, 260, 192, 159, 231.947282, 28, 43),
    (-43.833383, 174, 202, 143, 89, 27, -38),
]
# The exposed left arches receive denser stations through the crown.
# Tuples specify the last angle in degrees and the interval counts for
# the regular and reduced meshes. Each profile starts at vertical.
BENDS = [
    [(54, 7, 6), (82, 13, 7)],
    [(50, 6, 5), (130, 25, 14), (167, 4, 3)],
    [(50, 6, 5), (124, 22, 14)],
    [(60, 7, 6)],
    [(51, 6, 5)],
    [(96, 11, 9)],
    [(159, 19, 12)],
    [(143, 18, 11)],
]
SPIKES = [(-52, 2, 978, -86, 21), (0, 0, 1110, 25, 25), (54, -9, 897, 118, -7)]
BALL = [(105, 0), (116, 6), (120, 42), (114, 118), (101, 135)]


def blade(i, n):
    spec = BLADES[i]
    azimuth, rise, r, extent, free, w, twist = spec
    angle, sweep = radians(azimuth), radians(extent)
    radial = np.array((cos(angle), sin(angle), 0))
    side = np.array((-sin(angle), cos(angle), 0))
    up = np.array((0., 0., 1.))
    length = rise+r*sweep+free

    def section(t, overhang):
        along = rise+r*t+overhang
        s = along/length
        reach = 79+r*(1-cos(t))+overhang*sin(t)
        z = 135+rise+r*sin(t)+overhang*cos(t)
        center = reach*radial+z*up
        if s >= 1-1e-8:
            return [center], 0, 982.
        # Keep the straight stalk untwisted. Twisting a long narrow quad
        # from the root folds the two triangulated sides through one another.
        roll = radians(twist)*sin(1.93*max(rise, along)/length)
        normal = radial*cos(t)-up*sin(t)
        wide = side*cos(roll)+normal*sin(roll)
        keel = normal*cos(roll)-side*sin(roll)
        width = .5*w*(.94+.108*sin(5*s))*(1-s**4)**.65
        depth = width*.156
        # A broad upper face and a keel on the outside of the bend.
        # Preserve the blade's thickness across the two shoulders.
        return ([center+depth*keel, center+width*wide-depth*keel, center-width*wide-depth*keel],
                .82*hypot(depth, width), 22+960*s)

    yield section(0, -rise)
    yield section(0, 0)
    start = 0
    for stop, fine, coarse in BENDS[i]:
        steps = fine if n == 10 else coarse
        for j in range(1, steps+1):
            yield section(radians(start+(stop-start)*j/steps), 0)
        start = stop
    assert start == extent
    yield section(sweep, free)


def inflorescence(spec, n):
    x, y, tip, lean, back = spec
    start = tip-258
    # The ochre point grows out of the central axis of the seed head.
    profile = [(135, 7.6), (135+.32*(start-135), 6.55), (135+.71*(start-135), 6),
               (start, 5.65), (tip-255, 12), (tip-250, 17), (tip-244, 19.89),
               (tip-114, 19.8), (tip-101, 19.1), (tip-94, 16.8),
               (tip-89, 12.1), (tip-86, 6.1), (tip-85, 2.5), (tip-2.5, 1.12)]
    for j, (z, r) in enumerate(profile):
        if n == 8 and j == 1:
            continue
        t = (z-135)/(tip-135)
        center = (x+lean*t*t, y+back*t, z)
        ring = [(center[0]+r*cos(a*tau/n), center[1]+r*sin(a*tau/n), z) for a in range(n)]
        yield j, ring, center, r
    yield 14, [(center[0], center[1], tip)], None, 0


def clump(mat, n):
    bm = bmesh.new()
    clay = bm.loops.layers.uv.new("Clay")

    def add(points):
        return [bm.verts.new(tuple(k*.001 for k in p)) for p in points]

    def patch(vs, coords):
        face = bm.faces.new(vs)
        for loop, (u, v) in zip(face.loops, coords, strict=True):
            loop[clay].uv = (u/1024, v/1024)

    def join(low, high, here, there):
        size = len(low)
        for i in range(size):
            k = (i+1) % size
            if len(high) == 1:
                patch((low[i], low[k], high[0]), (here[i], here[i+1], there[i]))
            else:
                patch((low[i], low[k], high[k], high[i]),
                      (here[i], here[i+1], there[i+1], there[i]))

    def strip(x, y, w, count):
        return [(x+w*(j/count-.5), y) for j in range(count+1)]

    def planar(verts, x, y, scale=.78):
        return [(x+scale*1000*v.co.x, y+abs(scale)*1000*v.co.y) for v in verts]

    holes = []
    for i in range(len(BLADES)):
        x = 41.5+62*i
        previous = None
        for pts, w, h in blade(i, n):
            row = add(pts)
            coords = [(x+k*w, h) for k in (-2, -1, 1, 2)]
            if previous is not None:
                prev, last = previous
                if len(row) == 1:
                    # Share one texel column up to the apex. Isolated tapered
                    # UV triangles can miss every bake sample for several rows.
                    coords = [(x, h)]*3
                join(prev, row, last, coords)
            else:
                holes.append(row)
            previous = row, coords

    for i, spec in enumerate(SPIKES):
        tip = spec[2]

        def map_stalk(row, c, r, span):
            if span == "point":
                return strip(715+63*i, 542+85+c[2]-tip, tau*r*.94, n)
            if span == "stem":
                return strip(531+57*i, 18+666*(c[2]-135)/(tip-393), tau*r*.89, n)
            if span == "head":
                return strip(590+161*i, 769+c[2]+244-tip, tau*r, n)
            top = span == "cap"
            # Planar projection along the bent stalk's own axis.
            chart = [(590+161*i+(1 if top else -1)*1000*(v.co.x-c[0]*.001),
                      (984 if top else 731)+1000*(v.co.y-c[1]*.001)) for v in row]
            return chart+chart[:1]

        previous = None
        for j, pts, center, radius in inflorescence(spec, n):
            row = add(pts)
            if previous is None:
                assert j == 0
                holes.append(row)
            else:
                span = ("stem" if j <= 3 else "base" if j <= 6 else "head" if j <= 9
                        else "cap" if j <= 12 else "point")
                a = map_stalk(*previous, span)
                b = (map_stalk(row, center, radius, span) if j < 14 else
                     [((p[0]+q[0])/2, 627.) for p, q in pairwise(a)])
                join(previous[0], row, a, b)
            previous = row, center, radius

    count = 18 if n == 10 else 16
    for j, (r, z) in enumerate(BALL):
        row = add([(r*cos(k*tau/count), r*sin(k*tau/count), z) for k in range(count)])
        coords = [(1006-.72*z, 21+640*k/count) for k in range(count+1)]
        if j:
            join(prev, row, last, coords)
        else:
            patch(row[::-1], planar(row[::-1], 782, 145, -.78))
        prev, last = row, coords

    # Constrain the triangulation to the soil line around all eleven roots.
    # Reuse the very same vertices on the stalks and on the top of the soil.
    verts, edges, group = [], [], []
    for index, border in enumerate([row, *holes]):
        first = len(verts)
        verts.extend(border)
        group.extend([index]*len(border))
        edges.extend((first+j, first+(j+1) % len(border)) for j in range(len(border)))
    points = [v.co.xy for v in verts]
    xy, _, tris, orig, _, _ = delaunay_2d_cdt(points, edges, [], 0, 1e-7)
    assert len(xy) == len(points) and all(len(ids) == 1 for ids in orig)
    for tri in tris:
        ids = [orig[k][0] for k in tri]
        if group[ids[0]] != 0 and len({group[k] for k in ids}) == 1:
            continue
        land = [verts[k] for k in ids]
        patch(land, planar(land, 782, 384))
    assert all(edge.is_manifold and edge.is_contiguous for edge in bm.edges)
    return new_mesh_object("Bulrushes", bm, mat, auto_smooth_deg=54, weighted_normal=False)


def marsh():
    rng = np.random.default_rng(711)
    dust = rng.standard_normal((1024, 1024))
    v, u = np.mgrid[:1024, :1024]+.5
    # Soil is visible under the stems and along the edge of the root ball.
    grit = .5*dust+.12*np.sin(u+v)*np.sin(.22*u-.37*v)
    colour = np.array((.086, .048, .028))*np.clip(1+grit, .41, 2.8)[..., None]
    relief = .77*grit
    rough = .82+.04*dust
    t = np.clip((v-22)/960, 0, 1)
    leaf = np.clip(np.floor((u-10)/62), 0, 7).astype(int)
    center = 41.5+62*leaf
    strand = u-center
    vein = .5+.5*np.cos(1.216*strand+.25*np.sin(.023*v+.43*strand))
    rib = np.exp(-.33*strand**2)
    mask = u < 504
    shade = (.438+.679*np.sqrt(t))*(.96+.146*vein+.28*rib+.029*dust+.113*np.sin(4.34*leaf))
    ochre = np.clip(t**14+.28*np.cos(11.2*leaf)+.073*dust, 0, 1)
    green = np.array((.122, .266, .033))+ochre[..., None]*np.array((.186, .012, .006))
    colour[mask] = (green*shade[..., None])[mask]
    relief[mask] = (.438*rib+.148*vein+.022*dust)[mask]
    rough[mask] = (.473+.041*vein+.016*dust)[mask]
    stem = (u >= 504) & (u < 677) & (v < 698)
    shade = .485+.62*np.sqrt(t)+.058*np.sin(2.16*u)+.035*dust
    colour[stem] = shade[stem, None]*(.152, .279, .063)
    relief[stem] = (.08*np.sin(2.16*u)+.029*dust)[stem]
    rough[stem] = .496
    velvet = (u >= 504) & (v >= 698)
    flecks = np.clip(.241*dust+.114*np.cos(u*.84+np.sin(v))+.061*np.sin(.031*v), -.66, .92)
    colour[velvet] = (1+flecks[velvet, None])*(.168, .05, .018)
    rough[velvet] = .821+.061*flecks[velvet]
    relief[velvet] = 1.1*flecks[velvet]
    point = (u > 690) & (u < 880) & (v > 510) & (v < 670)
    colour[point] = (1+.22*dust[point, None])*(.47, .236, .069)
    return mat_relief("Cattail and soil", colour, relief, rough)


def build():
    return {"objects": [clump(marsh(), 10)]}


def layout_lod1_uv0(objects):
    obj, = objects
    low = clump(obj.data.materials[0], 8)
    obj.data = low.data
    bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    out = []

    def hull(name, pts):
        bm = bmesh.new()
        for p in pts:
            bm.verts.new(tuple(k*.001 for k in p))
        bmesh.ops.convex_hull(bm, input=list(bm.verts))
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
        out.append(new_mesh_object(name, bm, col=col, weighted_normal=False))

    hull("Soil", [(r*cos(tau*j/12), r*sin(tau*j/12), z)
                  for z, r in [(0, 124.5), (105, 124.5), (135, 114.3)] for j in range(12)])
    for i, (x, y, tip, bend, back) in enumerate(SPIKES):
        points = []
        for z, width in [(134, 11), (135+.32*(tip-393), 10), (tip-346, 18),
                         (tip-252, 24), (tip-90, 22), (tip, 5)]:
            t = (z-135)/(tip-135)
            for a, b in product((-width, width), repeat=2):
                points.append((x+bend*t*t+a, y+back*t+b, z))
        hull(f"Spike {i+1}", points)
    # Two prisms per arch. Clip the outer corners to keep the tips narrow.
    for i, spec in enumerate(BLADES):
        a = radians(spec[0])
        side = np.array((-sin(a), cos(a), 0.))
        rows = [list(blade(i, size)) for size in (8, 10)]
        for part in (0, 1):
            pts = []
            for row in rows:
                mid = len(row)//2
                pts.extend(p for station, _, _ in (row[:mid+1] if part == 0 else row[mid:]) for p in station)
            axis = pts[-1]-pts[0]
            axis -= side*(axis@side)
            axis /= np.linalg.norm(axis)
            frame = np.array((axis, side, np.cross(axis, side)))
            bound = np.asarray(pts)@frame.T
            x0, y0, z0 = bound.min(axis=0)-.5
            x1, y1, z1 = bound.max(axis=0)+.5
            outline = [(x0, z0), (x1, z0)]
            for end, slope in [(x1, -1.6), (x0, 1.6)]:
                height = (bound[:, 2]-slope*(bound[:, 0]-end)).max()+.5
                if z1-height > 1:
                    outline.extend([(end, height), (end+(z1-height)/slope, z1)])
                else:
                    outline.append((end, z1))
            corners = np.array([(x, y, z) for x, z in outline for y in (y0, y1)])@frame
            hull(f"Blade {i+1} {part+1}", corners)
    return out
