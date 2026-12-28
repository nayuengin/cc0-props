"""Spiral coprolite with a weathered heel and ochre inclusions. CC0 1.0."""

from math import atan2, cos, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline import turned_vessel as wheel
from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "fossil-coprolite",
    "name_ja": "らせん状の糞石",
    "name_en": "Spiral Coprolite",
    "category": "unko",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["糞石", "化石", "らせん", "石", "標本", "古生物",
             "地学", "ふん石", "うんこ", "coprolite", "fossil", "stone", "specimen", "mineral", "spiral"],
    "description_ja": "らせん状のひだが残る糞の化石。こげ茶の地に黄土色の小さな粒が混じる。",
    "description_en": "A small dark coprolite with winding folds, patches of ochre and a narrow tip curling off the ground.",
    "collider_mode": "grounded_convex",
    "studio_backdrop": (.382, .397, .377),
    "closeup_targets": [
        ("Folds", (-.008, -.011, .022), (.018, -.087, .032)),
        ("Tip", (.042, 0, .016), (.045, -.032, .017)),
        ("Heel", (-.043, -.011, .022), (-.087, -.045, .034)),
        ("Grains", (.013, -.006, .028), (.009, -.011, .047)),
    ],
    "cross_sections": [("Axis", "Y", 0), ("Coil", "X", -.025)],
}

# The ends tuck into rounded caps. Between them, one depression runs around
# the stone in a continuous spiral, from the wide fracture to the upturned tip.
PROFILE = [
    (7.5, -50), (13, -49), (16.7, -47.1), (18.5, -44.6), (19.7, -41.5),
    (20.1, -38), (20.3, -34), (20.3, -30), (20, -26), (19.5, -22),
    (19, -18), (18.7, -14), (18.2, -10), (17.9, -6), (17.4, -2),
    (17.3, 2), (16.5, 6), (15.9, 10), (15, 14), (14.3, 17.5),
    (13.4, 21), (12.5, 24), (11.7, 27), (10.7, 30), (9.6, 32.6),
    (8.5, 35), (7.5, 37.5), (6.6, 39.7), (5.9, 41.7), (5.2, 43.6),
    (4.6, 45.3), (4.1, 46.8), (3.5, 48), (2.7, 49.1), (1.7, 49.8),
]
CUT = 22
STEPS = wheel.distances(PROFILE)
layout_uv0 = wheel.layout_uv0


def unfold(mesh):
    # Spend most of the atlas on the broad turns. The tapered tip and
    # two small end discs fit side by side along the lower edge.
    layer = mesh.uv_layers["Clay"]
    for loop in layer.data:
        u, v = loop.uv
        if v < .225:
            x, scale = (.50, .74) if u < .5 else (.71, .40)
            loop.uv = x+(u-(.25 if u < .5 else .75))*scale, .125+(v-.115)*scale
        elif u < .5:
            loop.uv = .015625+(u-.015625)*(.96875/.46875), .25+(v-.245)*(.735/.74)
        else:
            loop.uv = .015625+(u-.515625)*(.32/.46875), .015625+(v-.245)*(.214/.74)


def mineral():
    v = (np.arange(1024)[:, None]+.5)/1024
    u = v.T
    body = v >= .24
    turn = np.where(body, (u-.015625)/.96875, (u-.015625)/.32)
    s = np.where(body, (v-.25)*STEPS[CUT]/.735,
                 STEPS[CUT]+(v-.015625)*(STEPS[-1]-STEPS[CUT])/.214)
    r, x = (np.interp(s, STEPS, column) for column in zip(*PROFILE))
    a = (turn+.25)*tau
    h, k = r*np.cos(a), r*np.sin(a)
    for lo, mid, scale, idx, sign in [(.38, .50, .74, 0, -1), (.61, .71, .40, -1, 1)]:
        patch = ~body & (u > lo)
        rad, end = PROFILE[idx]
        h = np.where(patch, (u-mid)*10*rad/scale, h)
        k = np.where(patch, sign*(v-.125)*10*rad/scale, k)
        x = np.where(patch, end, x)
    # One continuous rock field in the undeformed stone across all four charts.
    rng = np.random.default_rng(54491)
    def field(mm):
        lattice = rng.standard_normal((96, 96, 96))
        axes = []
        for z in (x, h, k):
            d = z/mm
            i = np.floor(d).astype(int)
            f = d-i
            a = f*f*(3-2*f)
            axes.append(((i%96, 1-a), ((i+1)%96, a)))
        out = np.zeros_like(x)
        for i, u0 in axes[0]:
            for j, u1 in axes[1]:
                for m, u2 in axes[2]:
                    out += lattice[i, j, m]*u0*u1*u2
        return out
    return x, np.arctan2(k, h), field


def form(h, k, x):
    t = (x+50)/100
    a = atan2(k, h)
    phase = a-20.7*(.66*t+.34*t*t)+1.3
    valley = (.5+.5*cos(phase))**1.65
    fade = max(0, min(1, (x+50)*.22, (49.8-x)*.3))
    rib = 1+fade*(.124-.296*valley+.018*sin(3*a+9*t)+.013*sin(4*a-5*t))
    bed = 19.5-4*t-11*t**2+14*t**7
    return .97*h*rib+1.45*sin(7*t), max(0, k*rib+bed)


def cast(n, material):
    obj = wheel.throw("Spiral", PROFILE, n, material, cuts=(CUT,))
    unfold(obj.data)
    for v in obj.data.vertices:
        h, k, x = (value*1000 for value in v.co)
        y, z = form(h, k, x)
        v.co = ((x+.1)*.001, y*.001, z*.001)
    lo = min(v.co.y for v in obj.data.vertices)
    hi = max(v.co.y for v in obj.data.vertices)
    for v in obj.data.vertices:
        v.co.y -= (lo+hi)/2
    obj.data.update()
    return obj


def build():
    x, a, field = mineral()
    t = (x+50)/100
    # Veins follow the folds. Iron-stained nodules and pale broken inclusions
    # interrupt the much finer grains, including on the broken ends.
    vein = np.cos(a-20.7*(.66*t+.34*t*t)+1.3)
    bed = field(6.1)
    sand = field(.71)
    chips = field(1.95)
    grain = field(.179)
    flint = np.clip(1.65*(chips+.5*bed+.33*sand+.16*grain-1.48), 0, 1)
    oxide = np.clip(bed*.48+.31+.27*chips+.16*grain, 0, 1)
    pits = np.clip(-grain-.33*sand-1.39, 0, 1)
    shale = np.array((.076, .044, .028))+(oxide[..., None]*np.array((.118, .061, .018)))
    tone = np.clip(1+.22*sand+.20*grain-.118*vein-.43*pits, .21, 1.7)
    tint = shale+((.606, .417, .228)-shale)*flint[..., None]
    relief = .68*bed+.38*chips+.47*sand+.226*grain+.74*flint-.64*pits
    rough = .68+.068*sand-.20*flint+.075*grain
    mat = mat_relief("Mineral inclusions", tint*tone[..., None], relief, rough)
    return {"objects": [cast(28, mat)]}


def layout_lod1_uv0(objects):
    obj, = objects
    low = cast(20, obj.data.materials[0])
    obj.data = low.data
    bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    # Support both silhouettes at each cross section. Add the exact excess
    # between the sparse stations before taking their convex hull.
    angles = np.arange(12)*tau/12
    dirs = np.stack([np.cos(angles), np.sin(angles)], axis=1)
    depth = []
    foot = set()
    for count in (28, 20):
        points = np.array([[form(-r*sin(tau*j/count), r*cos(tau*j/count), x)
                            for j in range(count)] for r, x in PROFILE])
        y = points[:, :, 0]
        y -= .5*(y.max()+y.min())
        # Lifting the envelope clear of the floor can trim the low folds.
        for (_, x), section in zip(PROFILE, points, strict=True):
            foot.update((x+.1, h, k) for h, k in section if k <= 1)
        depth.append((points @ dirs.T).max(axis=1))
    target = np.maximum(*depth)
    cuts = [0, 2, 4, 8, 13, 16, 20, 23, 24, 27, 31, 34]
    xs = np.array([x+.1 for _, x in PROFILE])
    bounds = target[cuts].copy()
    for j, (i, k) in enumerate(zip(cuts, cuts[1:])):
        t = (xs[i:k+1, None]-xs[i])/(xs[k]-xs[i])
        pad = (target[i:k+1]-(1-t)*target[i]-t*target[k]).max(axis=0)
        bounds[j:j+2] = np.maximum(bounds[j:j+2], target[[i, k]]+pad)
    bm = bmesh.new()
    for p in sorted(foot):
        bm.verts.new([.001*v for v in p])
    for i, limit in zip(cuts, bounds, strict=True):
        for j in range(12):
            y, z = np.linalg.solve(dirs[[j-1, j]], limit[[j-1, j]])
            bm.verts.new((xs[i]*.001, y*.001, max(0, z)*.001))
    bmesh.ops.convex_hull(bm, input=list(bm.verts))
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
    return [new_mesh_object("Envelope", bm, col=col, weighted_normal=False)]
