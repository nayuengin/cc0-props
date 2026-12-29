"""Hand-pressed shio musubi with one continuous fold of nori. Millimetres. CC0 1.0."""
from math import cos, dist, pi, sin

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief
from pipeline.turned_vessel import layout_uv0

PROP_META = {
    "id": "salted-onigiri",
    "name_ja": "塩むすび",
    "name_en": "Salted Onigiri",
    "category": "food",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 256,
    "tags": ["塩むすび", "おにぎり", "おむすび", "塩おにぎり", "ご飯", "米", "海苔", "和食", "弁当",
             "onigiri", "omusubi", "rice ball", "salted rice", "nori", "seaweed", "Japanese food", "bento"],
    "description_ja": "丸みのある三角形に握った塩むすび。底から表と裏にかけて海苔が一枚巻かれている。",
    "description_en": "A salted rice ball pressed into a soft triangle. A single strip of toasted nori folds under the base and up both faces.",
    "collider_mode": "convex",
    "studio_backdrop": (.194, .243, .262),
    "closeup_targets": [
        ("Ground and right fold", (.023, -.016, .006), (.066, -.079, .009)),
        ("Front cut and rice", (.012, -.021, .046), (.042, -.085, .043)),
        ("Salt on the crown", (-.006, -.009, .073), (-.047, -.062, .065)),
        ("Back and left fold", (-.021, .019, .026), (-.078, .091, .024)),
    ],
    "cross_sections": [("Both lips and sole", "X", .006), ("Fold edges", "Z", .026)],
}

# Height, half width, rice depth at centre, recession at the cut, exposed nori rise.
HEEL = [
    (0, 28, 16, 0, 0), (.4, 31.45, 18.02, .15, .17), (1.6, 34.7, 19.72, .37, .41),
    (3.6, 37.35, 21.18, .62, .63), (6.3, 39.5, 22.2, .85, .78),
    (9.8, 41, 22.84, .98, .8), (14, 41.81, 23.14, 1.05, .8),
    (18.5, 42, 23.2, 1.11, .8), (24.5, 41.12, 23.15, 1.2, .8),
    (31.5, 39.13, 22.93, 1.38, .8), (38, 36.5, 22.59, 1.65, .8),
    (45, 33, 22.1, 2.02, .8),
]
CROWN = [
    (51, 29.65, 21.58), (57, 25.86, 20.94), (62.5, 22.04, 20.12),
    (67, 18.6, 19.19), (71, 15.05, 17.99), (74.2, 11.77, 16.48),
    (76.69, 8.12, 14.47), (78.23, 4.72, 11.85), (78.84, 2.16, 8.23),
]


def surface(low):
    """Each quadrant runs from the middle of one lip out to a cheek."""
    faces = []
    m, n = (2, 4) if low else (3, 7)
    rows = [HEEL[i] for i in (0, 2, 4, 6, 7, 9, 11)] if low else HEEL
    cap = [CROWN[i] for i in (1, 3, 5, 6, 7)] if low else CROWN
    arc = [16.]
    for a, b in zip(HEEL, HEEL[1:]):
        arc.append(arc[-1]+dist((a[0], a[2]+a[4]), (b[0], b[2]+b[4])))

    def face(pts, chart, uv):
        # Fix the diagonal before tangent baking and both exports.
        if len(pts) == 4 and dist(pts[1], pts[3]) < dist(pts[0], pts[2]):
            pts, uv = pts[1:]+pts[:1], uv[1:]+uv[:1]
        for i in range(1, len(pts)-1):
            idx = (0, i, i+1) if sx*sy < 0 else (0, i+1, i)
            faces.append((chart, [pts[j] for j in idx], [uv[j] for j in idx]))

    def join(a, b, chart):
        for i in range(len(a)-1):
            pairs = [a[i], a[i+1], b[i+1], b[i]]
            face([p for p, _ in pairs], chart, [q for _, q in pairs])

    def flank(z, w, d, drop, cut):
        pts = []
        for i in range(n+1):
            a = pi*.5*i/n
            x = cut+(w-cut)*sin(a)
            y = (d-drop-2.6*drop*(w-cut)/cut*sin(a))*cos(a) if i < n else 0
            pts.append((sx*x, sy*y, z))
        return pts

    for sx in (-1, 1):
        for sy in (-1, 1):
            prev = None
            for z, w, d, drop, rise in rows:
                side = flank(z, w, d, drop, 23.)
                if not prev:
                    height = [abs(x)-23 for x, y, _ in side]
                else:
                    height = [h+dist(p, q) for h, (p, _), q in zip(height, prev, side)]
                across = np.cumsum([0]+[dist(a, b) for a, b in zip(side, side[1:])])
                cheek = [(p, (sx*sy*(across[-1]-s), h)) for p, s, h in zip(side, across, height)]
                if prev:
                    join(prev, cheek, sx)
                else:
                    for (a, u), (b, v) in zip(cheek, cheek[1:]):
                        face([a, (sx*23., 0, 0), b], sx, [u, (0, 0), v])
                prev = cheek

            # Unfold the two lips, eased cut edges, turns and sole into one chart.
            band = []
            for z, w, d, drop, rise in [(0, 0, 0, 0, 0)]+rows:
                s = arc[HEEL.index((z, w, d, drop, rise))] if w else 0
                inset = .66-.42*rise/.8
                row = []
                for i in range(m+3):
                    rim = max(i-m, 0)
                    x = 23*i/m if i < m else 23-inset*(1, .28, 0)[rim]
                    r = rise*(1, .75, 0)[rim]
                    u = x+rise*(0, .12, .78)[rim]
                    y = d-drop*(x/23)**2.6+r
                    row.append(((sx*x, sy*y, z), (sx*u, -sy*s)))
                band.append(row)
            # Miter the upper corners. The entire outside loop lands on rice.
            last = band.pop()
            lips = []
            for k, inset in enumerate((.24, .0672, 0.)):
                row = []
                for (x, _, z), (u, v) in last[:m]+[last[m+k]]:
                    y = sy*(d-drop*(abs(x)/23)**2.6+(.8, .6, 0)[k]+.08*inset)
                    row.append(((x, y, z-inset), (u, v+sy*(.24, -.0288, -.624)[k])))
                lips.append(row)
            band.append(lips[0]+[lips[1][-1], lips[2][-1]])
            for a, b in zip(band, band[1:]):
                join(a, b, 0)
            for a, b in zip(lips, lips[1:]):
                join(a, b, 0)

            # The upper half of the rice closes over the ridge.
            prev = None
            for z, w, d in [(45, 33, 22.1)]+cap:
                cut, drop = 23*w/33, 2.02*d/22.1
                mid = [(sx*cut*i/m, sy*(d-drop*(i/m)**2.6), z) for i in range(m)]
                points = mid+flank(z, w, d, drop, cut)
                crown = [(p, (-sy*x*(1+.013*(22.1-abs(y))), .92*(z-45)+.68*(22.1-abs(y))-.006*x*x))
                         for p in points for x, y, z in [p]]
                if prev:
                    join(prev, crown, 2*sy)
                prev = crown
            for (a, u), (b, v) in zip(prev, prev[1:]):
                face([a, b, (0, 0, 79)], 2*sy, [u, v, (0, .92*34+.68*22.1)])
    return faces

def atlas(low):
    chart, xyz, uv = map(np.asarray, zip(*surface(low)))
    for k, pivot, scale in [
        (0, (180, 512), (6.9, 7.35)),
        (-1, (521, 18), (4.78, 5.12)), (1, (855, 18), (4.78, 5.12)),
        (-2, (687, 362), (7.45, 6.45)), (2, (687, 696), (7.45, 6.45)),
    ]:
        uv[chart == k] = uv[chart == k]*scale+pivot
    assert np.all(np.linalg.det(uv[:, 1:]-uv[:, :1]) > 0)
    return chart, xyz, uv


def hull():
    # Tangent envelope of both tessellations. Flat sole and a short top ridge.
    levels = [
        (0, [(31.74, 7.77), (27.79, 15.53), (26.21, 16.80), (22.58, 17.91)]),
        (3.6, [(38.67, 5.69), (33.67, 15.49), (26.75, 21.10), (19.97, 23.17)]),
        (14, [(42.78, 4.93), (38.18, 13.95), (29.30, 21.14), (19.44, 24.16)]),
        (28, [(40.73, 5.12), (35.90, 14.58), (27.50, 21.39), (18.82, 24.04)]),
        (45, [(33.75, 6.75), (28.70, 16.64), (23.15, 21.14), (16.62, 23.14)]),
        (62.5, [(22.42, 8.80), (18.15, 17.18), (17.40, 17.78), (9.36, 20.24)]),
        (74.2, [(12.80, 8.55), (9.76, 14.51), (6.78, 16.93), (3.85, 17.82)]),
        (79, [(4.01, 8.97), (3.70, 10.80), (2.75, 11.50), (.83, 11.59)]),
    ]
    return [(sx*x, sy*y, z) for z, rim in levels
            for sx in (-1, 1) for sy in (-1, 1) for x, y in rim]


def mesh(name, mat, data):
    chart, xyz, uv = data
    bm = bmesh.new()
    layer = bm.loops.layers.uv.new("Clay")
    nodes, region = {}, {}
    for k, tri, tex in zip(chart, xyz, uv):
        vs = []
        for p in tri:
            key = tuple(p.round(8))
            if key not in nodes:
                nodes[key] = bm.verts.new(tuple(.001*p))
            vs.append(nodes[key])
        f = bm.faces.new(vs)
        region[f] = "rice" if k else ("lip" if tri[:, 2].min() >= 44.76
                                     else "hem" if abs(tri[:, 0]).min() > 22 else "sheet")
        for loop, coord in zip(f.loops, tex):
            loop[layer].uv = tuple(coord/1024)
    assert all(e.is_contiguous and e.is_manifold for e in bm.edges)
    # Keep the miter and both cut edges distinct from the continuous rounded surfaces.
    bm.verts.index_update()
    cuts = {tuple(sorted(v.index for v in e.verts)) for e in bm.edges
            if region[e.link_faces[0]] != region[e.link_faces[1]]}
    obj = new_mesh_object(name, bm, mat, auto_smooth_deg=47, weighted_normal=False)
    for e in obj.data.edges:
        if tuple(sorted(e.vertices)) in cuts:
            e.use_edge_sharp = True
    obj.data.update()
    return obj


def build_colliders(col):
    bm = bmesh.new()
    for p in hull():
        bm.verts.new(tuple(.001*a for a in p))
    bmesh.ops.convex_hull(bm, input=list(bm.verts))
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
    assert all(e.is_manifold for e in bm.edges)
    return [new_mesh_object("UCX_salted-onigiri_01", bm, col=col, weighted_normal=False)]


def layout_lod1_uv0(objects):
    obj, = objects
    coarse = mesh("Folded rice LOD1", obj.data.materials[0], atlas(True))
    obj.modifiers.clear()
    obj.data = coarse.data
    bpy.data.objects.remove(coarse, do_unlink=True)
    layout_uv0(objects)


def kernels(rng, tri):
    """Pack oblong grains in the local tangent planes, across the atlas seams."""
    normal = np.cross(tri[:, 1]-tri[:, 0], tri[:, 2]-tri[:, 0])
    area = np.linalg.norm(normal, axis=1)
    sample = rng.choice(len(tri), 15500, p=area/area.sum())
    points = np.einsum("ij,ijk->ik", rng.dirichlet([1, 1, 1], len(sample)), tri[sample])
    up = normal[sample]/area[sample, None]
    axis = np.cross(up, rng.normal(size=points.shape))
    axis /= np.linalg.norm(axis, axis=1)[:, None]
    accepted = np.empty(len(sample), int)
    count = 0
    for i, p in enumerate(points):
        ids = accepted[:count]
        delta = points[ids]-p
        dsq = np.einsum("ij,ij->i", delta, delta)
        near = np.flatnonzero(dsq < 14)
        offset = delta[near]
        a = offset @ axis[i]
        b = np.einsum("ij,ij->i", offset, axis[ids[near]])
        if np.any(dsq[near]-.36*(a*a+b*b) < 1.64**2):
            continue
        accepted[count] = i
        count += 1
    ids = accepted[:count]
    dims = rng.uniform((2.03, 1.14, -.26, -.08), (2.69, 1.43, .26, .08), (count, 4))
    return points[ids], axis[ids], np.cross(up[ids], axis[ids]), up[ids], dims


def rice(rng, tri, uv, colour, height, rough):
    centres, axis, side, up, dims = kernels(rng, tri)
    depth = np.full_like(height, -4.)
    z = np.zeros_like(height)
    for t, pix in zip(tri, uv):
        x0, y0 = np.floor(pix.min(0)-4).astype(int)
        x1, y1 = np.ceil(pix.max(0)+4).astype(int)
        y, x = np.mgrid[y0:y1, x0:x1]
        pixels = np.column_stack((x.ravel(), y.ravel()))+.5
        # Extend by four texels for derivatives at chart edges.
        edges = pix[1:]-pix[0]
        st = (pixels-pix[0]) @ np.linalg.inv(edges)
        w = np.column_stack((1-st.sum(1), st))
        widths = np.linalg.det(edges)/np.linalg.norm(np.roll(pix, 1, axis=0)-np.roll(pix, -1, axis=0), axis=1)
        score = np.min(w*widths, axis=1)
        keep = score > depth[y, x].ravel()
        if not keep.any():
            continue
        iy, ix = y.ravel()[keep], x.ravel()[keep]
        depth[iy, ix] = score[keep]
        q = w[keep] @ t
        z[iy, ix] = q[:, 2]
        local = np.flatnonzero(((centres > t.min(0)-4) & (centres < t.max(0)+4)).all(1))
        delta = q[:, None, :]-centres[local]
        length, width, bend, tint = dims[local].T
        a = np.einsum("ijk,jk->ij", delta, axis[local])/length
        b = np.einsum("ijk,jk->ij", delta, side[local])/width
        c = np.einsum("ijk,jk->ij", delta, up[local])
        b = (b+bend*(a*a-.25))*(1+.11*a)
        radius = a*a+b*b+.64*c*c
        nearest = radius.argmin(axis=1)
        j = (np.arange(len(nearest)), nearest)
        r = radius[j]
        body = np.clip(1-.91*r, 0, 1)**.64
        # A fine translucent crease alongside the starchy centre of some grains.
        line = np.exp(-42*(b[j]-.24)**2-4*(a[j]+.1)**2)*np.abs(bend[nearest])
        pearl = np.clip(body+.13+1.4*tint[nearest]+.23*line, 0, 1)
        rgb = (.723, .687, .584)+pearl[:, None]*np.array((.165, .176, .207))
        colour[iy, ix] = rgb*(1+tint[nearest]*.42-.11*np.clip(2*r-1.42, 0, 1))[:, None]
        height[iy, ix] = (2.45+3*tint[nearest])*body-.63*line-.32*np.minimum(r, 1.9)
        rough[iy, ix] = .38-.096*pearl
    # Small uneven flakes of salt caught on the shoulders.
    candidates = np.flatnonzero((z > 47) & (depth > 3) & (height > .5))
    for index in rng.choice(candidates, 145, replace=False):
        y, x = divmod(index, len(height))
        dy, dx = np.mgrid[-3:4, -3:4]+rng.uniform(-.4, .4, (2, 1, 1))
        angle = rng.uniform(0, pi)
        a = (dx*cos(angle)+dy*sin(angle))/rng.uniform(1.2, 2.4)
        b = (dy*cos(angle)-dx*sin(angle))/rng.uniform(.65, 1.45)
        salt = np.clip(1.65-1.3*np.maximum(abs(a), abs(b+.18*a)), 0, 1)
        patch = np.s_[y-3:y+4, x-3:x+4]
        height[patch] += salt*(.79+.21*a)
        colour[patch] += (1-colour[patch])*salt[:, :, None]
        rough[patch] += (.15-rough[patch])*salt


def toasted_nori(rng, colour, height, rough):
    # Crumpled membranes, fine orthogonal fibres and irregular toasted flecks.
    y, x = np.indices(height.shape)

    def noise(sx, sy):
        grid = rng.uniform(-1, 1, (int(y.max()/sy)+2, int(x.max()/sx)+2))
        i, j = (x/sx).astype(int), (y/sy).astype(int)
        u, v = x/sx-i, y/sy-j
        u, v = u*u*(3-2*u), v*v*(3-2*v)
        return ((1-u)*grid[j, i]+u*grid[j, i+1])*(1-v)+((1-u)*grid[j+1, i]+u*grid[j+1, i+1])*v

    tissue = noise(20, 15)+.57*noise(7, 6)
    fibre = noise(1.3, 12)+noise(10, 1.45)
    flecks = noise(2.6, 2.9)
    grain = rng.uniform(-1, 1, height.shape)
    fold = np.exp(-21*(tissue+.09*flecks)**2)
    gloss = np.clip(.37+.26*tissue+.16*fibre+.19*flecks+.22*fold+.14*grain, 0, 1)
    colour[:] = (.0123, .0194, .0103)+gloss[:, :, None]*np.array((.0119, .0201, .0074))
    height[:] = .73*tissue+.58*fold+.23*fibre+.33*flecks+.17*grain
    rough[:] = .82-.1*gloss


def build():
    data = atlas(False)
    chart, xyz, uv = data
    rng = np.random.default_rng(48173)
    colour = np.empty((1024, 1024, 3), np.float32)
    height = np.zeros((1024, 1024), np.float32)
    rough = np.full_like(height, .35)
    colour[:] = (.86, .84, .76)
    rice(rng, xyz[chart != 0], uv[chart != 0], colour, height, rough)
    toasted_nori(rng, colour[:, :356], height[:, :356], rough[:, :356])
    mat = mat_relief("Pearl rice and toasted nori", colour, height, rough)
    return {"objects": [mesh("Salted rice", mat, data)]}

