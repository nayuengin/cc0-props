"""Cypress offertory chest with pitched slats and wrapped ironwork. CC0 1.0."""

from itertools import pairwise
from math import copysign, cos, dist, hypot, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief
from pipeline.turned_vessel import layout_uv0

PROP_META = {
    "id": "shrine-offering-box",
    "name_ja": "神社の賽銭箱",
    "name_en": "Shrine Offering Box",
    "category": "new-year",
    "budget_tier": "furniture",
    "tex_res": 2048,
    "ao_samples": 512,
    "tags": ["神社", "初詣", "賽銭箱", "お賽銭", "正月", "参拝",
             "桧", "和風", "shrine", "offering", "chest", "saisen", "cypress", "slats", "iron"],
    "description_ja": "重ねた台座に木目の美しい箱を載せ、四隅を黒い金具で留めた。上面には硬貨を落とす斜め格子が並ぶ。",
    "description_en": "Thirteen pitched wooden slats span the opening of this shrine offering box. Iron fittings with brass studs wrap around the front corners.",
    "collider_mode": "grounded_convex",
    "studio_backdrop": (.353, .406, .411),
    "closeup_targets": [
        ("Bars", (.2, -.113, .396), (.065, .14, .175)),
        ("Iron", (-.272, -.146, .33), (-.137, -.186, .046)),
        ("Plinth", (.314, -.162, .061), (.165, -.208, .071)),
        ("Inside", (0, -.116, .37), (.12, .03, .278)),
    ],
    "cross_sections": [("Across slats", "Y", -.034), ("Slot", "X", .02)],
}

# All dimensions below are millimetres. A single closed skin runs from the
# underside up the front, over the rim and down into the coin well.
FOOT = [
    (336, 186, 0), (339, 189, 1.6), (340, 190, 4), (340, 190, 32),
    (339, 189, 36), (336, 186, 39), (327, 177, 39), (324, 174, 42),
    (324, 174, 57), (319, 169, 63), (314, 164, 66), (309, 159, 67),
    (309, 159, 72), (313, 163, 73), (315, 165, 76), (315, 165, 103),
    (313, 163, 108), (309, 159, 110), (296, 148, 110), (292, 144, 114),
]
# Leave a flat inner lip at z=420. Its two edges have different subdivisions.
RIM = [
    (292, 144, 366), (296, 148, 370), (303, 155, 370), (308, 160, 373),
    (310, 162, 377), (310, 162, 411), (309, 161, 415), (306, 158, 419),
    (303, 155, 420),
]
X = [284, 248, 245, 216, 179, 176, 116, 47]
CUTS = [*[-p for p in X], *reversed(X)]
Z = [114, 122, 125, 159, 162, 176, 210, 213]
LEVELS = Z+[480-p for p in Z[::-1]]
GRID = [40*j-260 for j in range(14)]


def moulding(w, d, z, n, inside=False, plate=False):
    r = 6 if inside else 8
    a, b = w-r, d-r
    split = GRID if inside else CUTS
    front = [(x*a/split[-1], -d) for x in split]
    right = [(w, y*b/136) for y in (-136, -110, -107, 136)]

    def round_corner(t):
        return [(a+r*sin(t), -b-r*cos(t)), (a+r*cos(t), b+r*sin(t)),
                (-a-r*sin(t), b+r*cos(t)), (-a-r*cos(t), -b-r*sin(t))]

    corners = list(zip(*(round_corner(j*pi/(2*n)) for j in range(1, n))))
    xy = [*front, *corners[0], *right, *corners[1],
          *[(-x, -y) for x, y in front], *corners[2],
          *[(-x, y) for x, y in right[::-1]], *corners[3]]
    pts = []
    for x, y in xy:
        k = min(z, 480-z)
        raised = (125 <= k <= 210 and (abs(x) >= 248 or (abs(x) >= 179 and k <= 159)))
        if plate and y <= -110 and raised:
            x += 2.25*copysign(max(abs(x)-284, 0)/8, x)
            y -= 2.25*max(-y-136, 0)/8
        pts.append((x, y, z))
    return pts


def box(mat, n):
    bm = bmesh.new()
    layer = bm.loops.layers.uv.new("Clay")
    used = {}

    def vertex(p):
        key = tuple(round(c, 6) for c in p)
        if key not in used:
            used[key] = bm.verts.new([.001*k for k in key])
        return used[key]

    def patch(points, uv):
        face = bm.faces.new([vertex(p) for p in points])
        for loop, (u, v) in zip(face.loops, uv, strict=True):
            loop[layer].uv = (u/2048, v/2048)

    def cap(row, x, y, scale):
        def coords(p):
            return x+scale*p[0], y+abs(scale)*p[1]
        center = (0, 0, row[0][2])
        for a, b in pairwise(row+row[:1]):
            patch((a, b, center), (coords(a), coords(b), (x, y)))

    def join_frame(rect, hole, links, coords):
        # Four fans from the corners fill the land around each through joint.
        links = links+[len(hole)]
        hole = hole+hole[:1]
        for k, (a, b) in enumerate(pairwise(links)):
            for j in range(a, b):
                tri = [rect[k], hole[j], hole[j+1]]
                x, _, z = rect[k]
                p, q = hole[j], hole[j+1]
                assert (q[0]-p[0])*(z-p[2]) < (q[2]-p[2])*(x-p[0])
                patch(tri, list(map(coords, tri)))
            tri = [rect[k], hole[b], rect[(k+1) % 4]]
            patch(tri, list(map(coords, tri)))

    def rivet(rect, coords):
        x, y, z = np.mean(rect, axis=0)
        # The outer shank and the dome share a loop with the ironwork.
        rings = []
        m = 4*n
        for r, h in ((7, 0), (6, 1.6), (4.45, 2.74), (2.3, 3.42)):
            row = [(x+r*cos(a), y-h, z+r*sin(a)) for a in
                   (tau*j/m-pi for j in range(m))]
            if rings:
                first = rings[-1]
                for j in range(m):
                    k = (j+1) % m
                    quad = (first[j], first[k], row[k], row[j])
                    patch(quad, list(map(coords, quad)))
            else:
                join_frame(rect, row, [0, n, 2*n, 3*n], coords)
            rings.append(row)
        for a, b in pairwise(row+row[:1]):
            tri = [a, b, (x, y-3.61, z)]
            patch(tri, list(map(coords, tri)))

    def band(rows, ref, steps, u0, v0, scale, mode="wood"):
        along = np.cumsum([0]+[dist(p, q) for p, q in pairwise(ref+ref[:1])])
        if mode == "inside":
            along = along[-1]-along
        for k, (a, b) in enumerate(pairwise(rows)):
            lo, hi = steps[k:k+2]
            for j in range(len(a)):
                t = (j+1) % len(a)
                points = (a[j], a[t], b[t], b[j])
                u, s = u0+scale*along[j:j+2]
                v, w = v0+scale*lo, v0+scale*hi
                p, q = a[j], a[t]
                if mode == "outside" and p[1] < -146 and q[1] < -146:
                    mid, h = abs((p[0]+q[0])*.5), (lo+hi)*.5
                    if (mid > 260 and min(h, 480-h) in (142, 193)) or (
                            190 < mid < 200 and min(h, 480-h) == 142):
                        rivet(points, lambda pt: (u+scale*(pt[0]-p[0]), v+scale*(pt[2]-lo)))
                        continue
                if (mode == "inside" and lo == 358 and abs(p[1]) == 120 and p[1] == q[1]):
                    center = (p[0]+q[0])/2
                    hole = [(center+x, p[1], z) for x, z in slot]
                    sign = copysign(1, q[0]-p[0])
                    rect = points if sign > 0 else (points[1], points[0], points[3], points[2])
                    join_frame(rect, hole, indices,
                               lambda pt: (u-scale*sign*(pt[0]-p[0]), v+scale*(pt[2]-lo)))
                    continue
                patch(points, [(u, v), (s, v), (s, w), (u, w)])

    def rail(profile, v, scale, inside=False):
        rows = [moulding(w, d, z, n, inside) for w, d, z in profile]
        steps = np.cumsum([0]+[hypot(max(abs(p[0]-q[0]), abs(p[1]-q[1])), p[2]-q[2])
                                for p, q in pairwise(profile)])
        band(rows, rows[-1] if inside else rows[0], steps, 20, v, scale)
        return rows

    base = rail(FOOT, 20, .949)
    cap(base[0], 386, 1767, -1.02)
    walls = [moulding(292, 144, z, n, plate=True) for z in LEVELS]
    band(walls, walls[0], LEVELS, 38, 259-1.1*114, 1.1, "outside")
    frame = rail(RIM, 574, 1.05)

    # The pitched tops shed coins into the gaps. A return at both ends
    # joins the slats directly to the front and back walls.
    slot = [(-9, 374), (9, 374), (11, 376), (11, 396), (10, 398),
            (1, 408), (-1, 408), (-10, 398), (-11, 396), (-11, 376)]
    # Start each fan at the tangent facing that corner, keeping
    # every triangle outside the aperture even along the short bevels.
    slot = slot[8:]+slot[:8]
    indices = [0, 2, 5, 8]
    lower = rail([(266, 120, 130), (264, 118, 127), (261, 115, 126)], 1080, 1.18, True)
    cap(lower[-1], 1235, 1767, .9)
    well = [lower[0], moulding(266, 120, 358, n, True), moulding(266, 120, 416, n, True)]
    band(well, well[0], [130, 358, 416], 20, 695-1.19*130, 1.19, "inside")
    lip = rail([(270, 124, 420), (267, 121, 419), (266, 120, 416)], 665, 1.18, True)
    # Stitch the 13 openings to the more finely divided outer ledge.
    outer, inner = frame[-1], lip[0]
    def top(p):
        return 1235+.966*p[0], 1767+.966*p[1]

    i = j = 0
    for count, high in ((15, 13), (n, n), (3, 3), (n, n))*2:
        a = b = 0
        while a < count or b < high:
            tri = [outer[i], inner[j]]
            if (a+1)*high <= (b+1)*count:
                i, a = (i+1) % len(outer), a+1
                tri.append(outer[i])
            else:
                j, b = (j+1) % len(inner), b+1
                tri.append(inner[j])
            patch(tri, list(map(top, tri)))
    assert (i, j) == (0, 0)
    for k, x in enumerate(range(-240, 241, 40)):
        s = 24+152*k
        for a, b in pairwise(slot+slot[:1]):
            length = dist(a, b)
            lo, hi = a[0]+x, b[0]+x
            patch([(lo, -120, a[1]), (hi, -120, b[1]), (hi, 120, b[1]), (lo, 120, a[1])],
                  [(s, 1432), (s+length*1.18, 1432), (s+length*1.18, 1148.8), (s, 1148.8)])
            s += length*1.18

    assert all(edge.is_manifold for edge in bm.edges)
    return new_mesh_object("Offering chest", bm, mat, auto_smooth_deg=48)


def finish():
    v, u = np.mgrid[.5:2048, .5:2048].astype("f")
    rng = np.random.default_rng(906)
    s = (u-38)/1.1-284
    perimeter = 4*(284+136)+16*pi
    x = np.minimum(abs(s), abs(s-perimeter))
    z = 114+(v-259)/1.1
    h = np.minimum(z, 480-z)
    stock = np.minimum.reduce([h-123.5, 211.5-h, 324-x, np.maximum(x-246.5, np.minimum(160.5-h, x-177.5))])
    iron = np.clip(.5+stock, 0, 1)
    worn = np.exp(-((stock-.8)/.85)**2)
    studs = np.minimum(np.hypot(abs(s)-266, h-193), np.hypot(abs(s)-266, h-142))
    studs = np.minimum(studs, np.hypot(abs(s)-197.5, h-142))
    rivet = np.clip(7.45-studs, 0., 1.)
    side = (x > 296) & (x < 567) & (v > 238) & (v < 550)
    across = np.where(side | ((v > 1112) & (v < 1460)), u, v)
    run = np.where(across == u, v, u)
    warp = .011*run+.027*across
    bend = 4.15*np.sin(warp)+2.6*np.sin(.004*run-.057*across)
    # Knots bend the grain into a taper instead of painting spots on the board.
    for cx, cy, radius in [(423, 336, 25), (344, 466, 37), (1210, 440, 39), (298, 92, 26)]:
        r = np.hypot(.44*(u-cx), v-cy)
        bend += .39*(v-cy)*np.exp(-r*r/(radius*radius))
    ring = across+bend
    early = .5+.5*np.cos(.455*ring+.826*np.sin(.257*ring))
    late = early**6
    grain = np.sin(2.84*across+.79*bend)*np.sin(.49*across+.044*run)
    dust = rng.standard_normal(v.shape, dtype=np.float32)
    shade = .86+.17*early-.298*late+.061*grain+.045*dust+.097*np.cos(.098*ring)
    shade *= np.where(v < 245, .728, 1.)
    wood = shade[..., None]*np.array([.576, .242, .062], "f")
    metal = (1+.104*dust+1.46*worn)[..., None]*np.array([.044, .039, .038], "f")
    metal += (np.array([.735, .401, .109], "f")-metal)*rivet[..., None]
    relief = .079*grain-.187*late+.041*dust+.04*early+.056*iron*dust
    rough = .414+.041*late+.024*dust-.067*iron-.098*rivet
    return mat_relief("Cypress and black iron", wood+(metal-wood)*iron[..., None],
                      relief, rough, .94*iron)


def build():
    return {"objects": [box(finish(), 4)]}


def layout_lod1_uv0(objects):
    obj, = objects
    low = box(obj.data.materials[0], 2)
    obj.data = low.data
    bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    bm = bmesh.new()
    for w, d, z in [(340, 190, 0), (340, 190, 39), (310, 162, 420)]:
        for x in (-w, w):
            for y in (-d, d):
                bm.verts.new((x*.001, y*.001, z*.001))
    bmesh.ops.convex_hull(bm, input=list(bm.verts))
    return [new_mesh_object("Box envelope", bm, col=col, weighted_normal=False)]
