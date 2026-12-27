"""Flathead driver with a pressed tang and forged blade. CC0 1.0."""

from math import pi, tau

import bmesh
import numpy as np

from pipeline import turned_vessel as wheel
from pipeline.craft_lib import make_lathe, new_mesh_object
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "flathead-screwdriver",
    "name_ja": "ゴムグリップのマイナスドライバー",
    "name_en": "Flathead Screwdriver",
    "category": "tools",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["マイナスドライバー", "ドライバー", "ねじ", "工具", "作業台", "グリップ",
             "整備", "flathead", "screwdriver", "tool", "slotted", "blade", "repair"],
    "description_ja": "赤みのあるオレンジの柄に、黒い滑り止めを付けたマイナスドライバー。金属の軸は先が平たく広がっている。",
    "description_en": "An orange workshop screwdriver with six rubber ribs on each face of the handle and an 8 mm flat blade.",
    "collider_mode": "compound",
    "studio_backdrop": (.753, .797, .824),
    "closeup_targets": [
        ("Ribs", (0, -.017, .031), (.024, -.05, .016)),
        ("Socket", (0, -.003, .091), (.017, -.035, .022)),
        ("Edge", (.001, 0, .161), (-.014, -.027, .019)),
        ("Heel", (-.011, -.011, .008), (-.023, -.035, -.004)),
    ],
    "cross_sections": [("Tang", "Y", 0), ("Blade", "X", .001)],
}


GRIP = [
    (14.1, 0), (15.34, 0.43), (16.04, 1.47), (16.29, 7.41), (16.1, 8.01),
    (16.81, 8.55), (16.34, 19.13), (16.47, 25.8), (17.77, 37.59), (18, 44),
    (17.5, 52.82), (16.37, 59.48), (14.83, 65.46), (14.21, 70.85), (14.83, 74.6),
    (15.93, 78.63), (15.71, 81.53), (14.52, 83.93), (12.65, 85.25), (11.95, 85.36),
    (11.95, 89.1), (11.35, 90.41), (10.08, 91), (3.7, 91), (3, 90.45),
    (3, 63), (2.74, 62.29),
]
SHAFT = [
    # Two lands fit the matching polygonal bore. The relief between them
    # is inside the moulding and doesn't reach the collar.
    (2.64, 62.8), (3, 63.96), (3, 70.61), (2.94, 79.3), (3, 86.45),
    (3, 140.8), (3.05, 143.7), (3.42, 147.5), (3.91, 151.33), (4, 153.4),
    (4, 163.61), (3.81, 164),
]
layout_uv0 = wheel.layout_uv0


def grip(mat, low=False):
    rings = [32]*23+[16]*4
    if low:
        for k in (*range(4, 8), 12, 13, *range(18, 23)):
            rings[k] = 16
    obj = wheel.throw("Socket grip", GRIP, rings, mat, cuts=(24,))
    for pt in obj.data.uv_layers["Clay"].data:
        u, v = pt.uv
        pt.uv = (.75*u, (.75*v+.021875) if v < .225 else v)
    return obj


def blade_profiles():
    # Swage round stock to a radiused rectangle. Unwrap each cross-section
    # by its perimeter so the two narrow flanks keep a useful texel density.
    profiles = {}
    for k, (a, z) in enumerate(SHAFT):
        b, c, flatten = {
            6: (2.78, .76, .14), 7: (2.14, .44, .55), 8: (1.52, .34, .91),
            9: (1.37, .31, 1.), 10: (.625, .155, 1.), 11: (.518, .132, 1.),
        }.get(k, (a, 0., 0.))
        arc = np.arange(16)*tau/16
        circle = a*np.stack((-np.sin(arc), np.cos(arc)), axis=1)
        quadrant = [(0, b), (-.64*a, b), (-a+c, b), (-a, b-c)]
        upper = quadrant+[(-a, 0)]+[(x, -y) for x, y in quadrant[:0:-1]]
        rect = np.array(upper+[(-x, -y) for x, y in upper])
        xy = circle+(rect-circle)*flatten
        length = np.linalg.norm(np.roll(xy, -1, axis=0)-xy, axis=1)
        profiles[round(z, 3)] = xy, np.cumsum([0., *length])/length.sum()

    return profiles


def blade(mat):
    # The exposed tip is a bearing surface in both versions.
    profiles = blade_profiles()
    n = 16
    obj = wheel.throw("Forged blade", SHAFT, n, mat)
    mesh = obj.data
    clay = mesh.uv_layers["Clay"]
    for j, loop in enumerate(mesh.loops):
        point = mesh.vertices[loop.vertex_index]
        profile, fraction = profiles[round(point.co.z*1000, 3)]
        uv = clay.data[j]
        u, v = uv.uv
        if v > .225:
            k = round((u-.015625)*n/.96875)
            point.co.xy = .001*profile[k % n]
            # Perimeter stays near 19 mm as the round rod flattens.
            # Keep the side scale independent of the blade width.
            uv.uv = (.8+.148*fraction[k], .245+.74*(point.co.z*1000-62.8)/101.2)
        else:
            # The poles are centred in the same cap charts.
            right = u > .5
            r = SHAFT[-1 if right else 0][0]
            uv.uv = (.815+.121*right+.049*point.co.x*1000/r,
                     .104+(.049 if right else -.049)*point.co.y*1000/r)
    mesh.update()
    return obj


def build():
    rng = np.random.default_rng(931)
    v, u = np.mgrid[.5:1024, .5:768]
    v, u = v/1024, u/768
    steps = wheel.distances(GRIP)
    upper = u > .5
    angle = tau*((u % .5)-.015625)/.46875
    arc = np.where(upper, steps[24], 0)+(v-.245)/.74*np.where(
        upper, steps[-1]-steps[24], steps[24])
    arc = np.where(v < .21, np.where(upper, steps[-1], 0), arc)
    radius, level = np.array(GRIP).T
    r = np.interp(arc, steps, radius)
    z = np.interp(arc, steps, level)
    # Distance to the nearest of the six round-ended ribs on each face.
    dy = (z-18+4) % 8-4
    dx = np.abs((angle+pi/4) % (pi/2)-pi/4)*r
    width = 8+.74*(r-16)
    dist = np.hypot(np.maximum(dx-width, 0), dy)
    edge = np.where((z > 14) & (z < 62), dist-2.51, 20)
    slip = np.clip(.5-4*edge, 0, 1)
    rubber = np.maximum(slip, np.clip(.5+4*np.maximum(8.06-z, z-85.34), 0, 1))
    fine = rng.standard_normal(r.shape)
    freckles = rng.standard_normal((512, 384)).repeat(2, 0).repeat(2, 1)
    line = np.exp(-((edge-.16)/.226)**2)
    base = np.array((.834, .053, .009))
    colour = (base+rubber[..., None]*((.019, .022, .027)-base))
    colour *= (1+.051*fine+.047*freckles-.413*line)[..., None]
    bump = .105*fine+.095*freckles+1.16*slip-.48*line
    rough = .369+.039*fine+.196*rubber

    v, u = np.mgrid[.5:1024, 768.5:1024]/1024
    brush = rng.standard_normal((1, 256))
    grain = rng.standard_normal(v.shape)
    z = 62.8+(v-.245)/.74*101.2
    finish = .056*brush+.026*grain
    mask = np.clip(.5+(z-92.4)*6, 0, 1)
    mask = np.where(v < .2, (u > .876).astype(float), mask)
    steel = (1+finish)[..., None]*((.061, .066, .077)+mask[..., None]*(.493, .51, .53))
    maps = [np.concatenate(pair, axis=1) for pair in [
        (colour, steel), (bump, finish), (rough, .294+.061*(1-mask)+.51*finish),
        (np.zeros_like(rough), np.ones_like(finish)*.97)]]
    mat = mat_relief("Overmould and ground steel", *maps)
    return {"objects": [grip(mat), blade(mat)]}


def layout_lod1_uv0(objects):
    parts = sorted(objects, key=lambda o: min(v.co.z for v in o.data.vertices))
    handle, shaft = parts
    for part, low in [(handle, grip(handle.data.materials[0], low=True)),
                      (shaft, blade(shaft.data.materials[0]))]:
        part.modifiers.clear()
        part.data = low.data
        wheel.bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    # The two bands either side of the waist share the side-rest outline
    # with the full mesh and LOD1. Stop each hull before the next hollow.
    sections = [
        (20, [(14.34, 0), (15.6, .43), (16.31, 1.47), (17.09, 8.55), (16.61, 19.13)]),
        (32, [(16.61, 19.13), *GRIP[8:11]]),
        (32, [GRIP[10], (16.38, 59.48), (14.43, 70.85)]),
        (32, [(14.43, 70.85), *GRIP[15:18]]),
        (20, [(14.76, 83.93), (12.89, 85.25)]),
        (20, [(12.89, 85.25), (12.17, 89.1), (11.56, 90.41), (10.28, 91)]),
        (16, [(3, 91), (3, 140.8)]),
    ]
    parts = [make_lathe(f"Grip and shank {i}", [(r*.001, z*.001) for r, z in rings],
                        segments=count, close_bottom=True, close_top=True, col=col)
             for i, (count, rings) in enumerate(sections)]
    bm = bmesh.new()
    for z, (xy, _) in blade_profiles().items():
        if z >= 140.8:
            for x, y in xy:
                bm.verts.new((x, y, z))
    bmesh.ops.convex_hull(bm, input=list(bm.verts))
    unused = [v for v in bm.verts if not v.link_faces]
    if unused:
        bmesh.ops.delete(bm, geom=unused, context="VERTS")
    bmesh.ops.scale(bm, vec=(.001, .001, .001), verts=list(bm.verts))
    parts.append(new_mesh_object("Blade", bm, col=col, weighted_normal=False))
    return parts
