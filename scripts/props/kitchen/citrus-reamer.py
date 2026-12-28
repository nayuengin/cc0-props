"""Radially fluted beech citrus reamer. Dimensions in mm. CC0 1.0."""

from math import atan2, cos, tau

import bpy
import numpy as np

from pipeline import turned_vessel as wheel
from pipeline.craft_lib import make_lathe
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "citrus-reamer",
    "name_ja": "木製のレモン絞り",
    "name_en": "Beech Citrus Reamer",
    "category": "kitchen",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["絞り器", "レモン", "果汁", "柑橘", "ブナ", "木製", "調理器具", "台所",
             "citrus", "juicer", "lemon", "reamer", "beech", "wood", "kitchen"],
    "description_ja": "ブナの木から削り出した手持ちの果汁絞り。先端に十二本の溝があり、持ち手を下にして立てられる。",
    "description_en": "A hand reamer carved from one piece of beech, with twelve flutes and a flat heel for standing it upright.",
    "collider_mode": "compound",
    "studio_backdrop": (.19, .25, .29),
    "closeup_targets": [
        ("Flute", (.002, -.009, .118), (.055, -.153, .058)),
        ("Twin beads", (0, -.014, .072), (.012, -.062, -.019)),
        ("Tip", (0, 0, .144), (.028, -.038, .025)),
        ("Ground and heel", (.004, -.01, .002), (.021, -.113, .015)),
    ],
    "cross_sections": [("Through a rib", "X", 0), ("Juice channels", "Z", .104)],
}

GRIP = [
    (18, 0), (19.46, .42), (20.49, 1.65), (21, 4.64), (20.58, 9.21),
    (15.34, 27.8), (12.49, 39.6), (11.51, 48.1),
    (11.86, 55.6), (13.3, 62.6),
    (14.99, 67.43), (14.74, 68.93), (13.53, 70.09), (13.48, 70.65),
    (15.03, 71.77), (15.47, 73.87), (15.02, 75.64), (14.04, 77.7),
]
# (crest, elevation, cutting depth). Ease the flutes into the turned neck
# and let them run out just below the blunt nose.
HEAD = [
    (19.2, 82.6, .48), (22.24, 86.3, 1.55), (24.36, 90.2, 2.97),
    (25.59, 94.15, 4.17), (26, 98.3, 4.84),
    (25.49, 105, 5.1), (23.42, 115.3, 4.89), (20.12, 125.2, 4.28),
    (15.85, 134.4, 3.52), (10.96, 141.9, 2.35), (6.73, 146.65, 1.03),
    (1.43, 151, 0),
]
PROFILE = GRIP+[(r, z) for r, z, _ in HEAD]
CUTS = (len(GRIP)-1,)
layout_uv0 = wheel.layout_uv0


def carve(material, low=False):
    count = [24]*len(GRIP)+[48]*(len(HEAD)-1)+[24]
    keep = [i for i in range(len(PROFILE))
            if not low or i not in (1, 4, 5, 8, 13, 16, 24, 26, 28)]
    obj = wheel.throw("Reamer", [PROFILE[i] for i in keep], [count[i] for i in keep],
                      material, cuts=(keep.index(CUTS[0]),))
    mesh = obj.data
    for v in mesh.vertices:
        x, y, z = v.co
        depth = np.interp(z*1000, [GRIP[-1][1]]+[h for _, h, _ in HEAD],
                          [0]+[d for _, _, d in HEAD])
        if depth > 0 and x*x+y*y > 0:
            groove = .5-.5*cos(12*atan2(y, x))
            scale = 1-depth*(.74*groove+.26*groove**2)*.001/(x*x+y*y)**.5
            v.co.x *= scale
            v.co.y *= scale
    # Each cut finishes in a distinct arris. Do not carry the normals of
    # one wall into the opposite wall or through the foot of the tool.
    for e in mesh.edges:
        a, b = (mesh.vertices[k].co for k in e.vertices)
        if (min(a.z, b.z) > .082 and abs(a.z-b.z) > .0001
                and max(cos(12*atan2(p.y, p.x)) for p in (a, b)) < -.99):
            e.use_edge_sharp = True
    if low:
        # Reuse the full version's UV row at every surviving height.
        steps = wheel.distances(PROFILE)
        side = mesh.uv_layers["Clay"].data
        for loop in mesh.loops:
            uv = side[loop.index].uv
            if uv.y > .23:
                z = 1000*mesh.vertices[loop.vertex_index].co.z
                s = np.interp(z, [p[1] for p in PROFILE], steps)
                start, end = (steps[0], steps[CUTS[0]]) if uv.x < .5 else (steps[CUTS[0]], steps[-1])
                uv.y = .245+.74*(s-start)/(end-start)
    for loop in mesh.uv_layers["Clay"].data:
        if loop.uv.y < .225 and loop.uv.x > .5:
            loop.uv.x = .75+.25*(loop.uv.x-.75)
            loop.uv.y = .115+.25*(loop.uv.y-.115)
    mesh.update()
    return obj


def build():
    # Evaluate the growth rings in a single, slightly tilted billet. Fluting
    # cuts through the same grain as the heel and both rolled beads.
    arc, turn = wheel.band_coordinates(PROFILE, CUTS)
    steps = wheel.distances(PROFILE)
    radius, axis = np.array(PROFILE).T
    r, z = np.interp(arc, steps, radius), np.interp(arc, steps, axis)
    g = .5-.5*np.cos(12*tau*turn)
    d = np.interp(z, [GRIP[-1][1]]+[h for _, h, _ in HEAD], [0]+[v for _, _, v in HEAD])
    r -= d*(.74*g+.26*g*g)
    x, y = -r*np.sin(tau*turn), r*np.cos(tau*turn)
    v, u = (np.mgrid[:1024, :1024]+.5)/1024
    cap = v < .225
    end = np.where(u < .5, radius[0], 4*radius[-1])
    x = np.where(cap, (u % .5-.25)*10*end, x)
    y = np.where(cap, np.sign(u-.5)*(v-.115)*10*end, y)
    a = x+.042*z+.45*np.cos(.057*z+.095*y)
    b = y-.065*z+.29*np.sin(.106*z+.31*x)
    ring = np.hypot(a-37, b+16)
    phase = 3.21*ring+.81*np.sin(.47*ring)+.34*np.cos(.73*a+.23*b)
    summer = (.5+.5*np.cos(phase))**5
    medulla = 9.7*(np.arctan2(b+16, a-37)*44+.045*np.sin(.63*z))
    ray = (.5+.5*np.sin(medulla))**6*(.5+.5*np.cos(.53*z+1.43*b))**3
    noise = np.random.default_rng(739).standard_normal(x.shape)
    pores = .052*noise+.049*np.sin(4.21*a+1.1*b+.17*z)
    # Frequent contact polishes the crests. The sheltered end grain in
    # the cuts darkens with use, particularly near the wide shoulder.
    stain = .236*(d/5)*g**1.35
    shade = .037*np.sin(.67*ring)-.137*summer-.195*ray+.71*pores-stain
    colour = (1+shade[..., None]*(.64, .94, 1.35))*(.818, .458, .196)
    polished = .084*np.exp(-((z-41)/24)**2)+.117*(d/5)*(1-g)
    material = mat_relief("Beech", colour, pores-.081*summer-.14*ray,
                          .416+.024*noise+.057*ray-polished)
    return {"objects": [carve(material)]}


def layout_lod1_uv0(objects):
    obj, = objects
    reduced = carve(obj.data.materials[0], True)
    obj.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    # Retain the seating polygon, then follow only the twelve high ribs.
    zones = [
        [(18, 0), (20.4, .54), (21, 2), (21, 9), (13.34, 39.6)],
        [(13.34, 39.6), (15.98, 67.43), (16.08, 77.7)],
        [(16.08, 77.7), (20.17, 82.6), (22.78, 86.3), (24.51, 90.2), (25.59, 94.15),
         (26, 98.3), (25.49, 105)],
        [(25.49, 105), (23.42, 115.3), (20.12, 125.2), (15.85, 134.4), (10.96, 141.9),
         (6.73, 146.65), (3.52, 149.48), (1.49, 151)],
    ]
    return [make_lathe(f"Body {i}", [(r*.001, z*.001) for r, z in rz], segments=12 if i else 24,
                       close_bottom=True, close_top=True, col=col)
            for i, rz in enumerate(zones)]
