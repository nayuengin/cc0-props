"""Walnut pepper mill with a brass ferrule and recessed grinding cone. CC0 1.0."""

import bmesh
import numpy as np

from pipeline import turned_vessel as wheel
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "pepper-mill",
    "name_ja": "クルミ材のペッパーミル",
    "name_en": "Walnut Pepper Mill",
    "category": "kitchen",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["胡椒", "こしょう", "ペッパーミル", "調味料", "挽き器", "木製", "真鍮",
             "pepper", "grinder", "spice", "seasoning", "walnut", "brass"],
    "description_ja": "胴の中央を握りやすく削り出したクルミ材のペッパーミル。真鍮の帯と、挽き目を調節するつまみをあしらった。",
    "description_en": (
        "A turned walnut pepper mill with a narrow waist, twin beads at the foot "
        "and a knurled brass knob for adjusting the grind."
    ),
    "collider_mode": "grounded_convex",
    "studio_backdrop": (.404, .38, .335),
    "closeup_targets": [
        ("Grinder", (0, 0, .004), (-.021, -.022, -.095)),
        ("Ferrule", (.002, -.022, .151), (.037, -.095, .019)),
        ("Adjuster", (0, -.005, .19), (.019, -.062, .019)),
    ],
    "cross_sections": [("Bearing", "Y", 0), ("Shaft", "X", .002)],
}

# One moving assembly. The long spindle links the grinding cone to the
# crown. A brass sleeve bears the load and the flared cone retains the shaft.
BARREL = [
    (15.2, 4.2), (20, 4.2), (22, 0), (32.8, 0), (34, 1.5),
    (34, 10.8), (33, 13.1), (30.65, 14.25), (33.14, 16.18), (33.78, 19.46),
    (32.54, 22.51), (30, 24), (32, 25.53), (32.6, 28.58), (32.23, 31.66),
    (30.22, 33.51), (31.1, 35.24), (29.8, 46), (21.36, 80), (18.45, 96),
    (17.54, 109), (18.9, 121), (21.57, 128.6), (24.3, 132.5), (24.25, 135.3),
    (22, 138), (23.18, 153), (18, 154), (8.45, 153.4), (8.17, 161.4),
    (5.6, 161.4), (5.6, 148), (13.8, 140), (13.8, 17), (13.1, 10.5),
    (15.2, 4.2),
]
HEAD = [
    (4, 3.7), (11.85, 4.5), (10.85, 10.2), (8.65, 15), (3.24, 19),
    (3.24, 162), (9.6, 162), (9.6, 154), (22.5, 154), (24.62, 154.48),
    (26.71, 155.49), (28.67, 157.08), (30.34, 159.28), (31.48, 162.08), (31.95, 164.85),
    (31.2, 170.19), (28.55, 175), (23.39, 179.72), (15, 183.52), (6.6, 185),
    (5.8, 185), (7, 186.54), (4.46, 188.4), (4.41, 192.31), (7.96, 194.24),
    (7.96, 199.22), (7.03, 200),
]
PARTS = [
    ("Body", BARREL, [1]*2+[2]*25+[1]*9, (30,)),
    ("Drive", HEAD, [1]*8+[2]*12+[1]*7, (4, 5)),
]
layout_uv0 = wheel.layout_uv0


def part(i, n, material):
    name, profile, divisions, cuts = PARTS[i]
    obj = wheel.throw(name, profile, [n*k for k in divisions], material, cuts=cuts)
    if not i:
        # Join the return edge around the through-bore instead of capping it.
        bm = bmesh.new()
        bm.from_mesh(obj.data)
        poles = [v for v in bm.verts if v.co.xy.length < 1e-7]
        assert len(poles) == 2
        bmesh.ops.delete(bm, geom=poles, context="VERTS")
        bmesh.ops.remove_doubles(bm, verts=list(bm.verts), dist=1e-7)
        assert all(e.is_manifold for e in bm.edges)
        bm.to_mesh(obj.data)
        bm.free()
        obj.data.update()
    for point in obj.data.uv_layers["Clay"].data:
        u, v = point.uv
        if not i:
            point.uv.x = .5*u
        elif v < .225:
            point.uv = (.5+.5*u, .5*v)
        elif u < 1/3:
            point.uv = (.5+.375*u, .125+.10*(v-.225))
        elif u < 2/3:
            point.uv = (.5+.375*(u-1/3), .231+.985*(v-.225))
        else:
            point.uv = (.625+1.125*(u-2/3), .125+1.12*(v-.225))
    return obj


def pack_drive(value):
    # Give the long steel shaft its own narrow column below the burr.
    y, x = np.mgrid[.5:1024, .5:512]/1024
    caps, narrow, burr = y < .118, x < .125, y < .21
    u = np.where(caps, 2*x, np.where(narrow, x/.375+np.where(burr, 0, 1/3),
                                    2/3+(x-.125)/1.125))
    v = np.where(caps, np.minimum(2*y, .221), np.maximum(.226, .225+np.where(
        narrow, np.where(burr, (y-.125)/.10, (y-.231)/.985), (y-.125)/1.12)))
    return value[np.clip((v*1024).astype(int), 0, 1023), (u*1024).astype(int)]


def finish(i):
    _, profile, _, cuts = PARTS[i]
    z, outer, a, noise = wheel.fields(profile, 142+i, cuts=cuts)
    arc, _ = wheel.band_coordinates(profile, cuts)
    steps = wheel.distances(profile)
    # Long pores follow the stock. On the crown the tooling cuts across
    # the grain and exposes shorter cathedrals.
    grain = noise(19 if i == 0 else 28, 123)
    curl = noise(9, 21)
    pores = noise(140, 325)
    rings = 42*a+1.1*np.sin(6*a+.08*z)+2*curl+.4*grain
    if i == 1:
        rings = 61*np.hypot(.48*np.sin(a+.24), (z-165)/45)+1.52*curl
    figure = .43*np.sin(rings)+.27*np.cos(rings*2)+.3*np.sin(rings*5)
    stain = 1+.21*grain+.24*figure+.09*curl+.074*pores
    wood = stain[..., None]*(.166, .057, .020)
    metal = np.zeros_like(stain)
    ridges = np.zeros_like(stain)
    brass = np.array((.72, .434, .147))
    if not i:
        ring = (arc > steps[33]) | (arc < .19)
        ridges = (arc > steps[33])*(.5+.5*np.cos(29*a+z*.47))**2
        metal = np.maximum(np.clip((z-138)*3+.5, 0, 1), ring)
        brass = np.where(ring[..., None], (.32, .294, .253), brass)
    else:
        cone = arc < steps[6]
        knob = arc >= steps[20]
        metal = (cone | knob).astype(float)
        brass = np.where(cone[..., None], (.32, .294, .253), brass)
        grip = np.clip(3*np.minimum(z-194.51, 199-z), 0, 1)
        burr = (arc > .71) & (arc < 2.55)
        ridges = grip*(.5+.5*np.cos(36*a))**1.5 + burr*(.5+.5*np.cos(17*a-z*.6))**2
    scratch = noise(206, 5)
    alloy = (.95+.024*pores+.032*scratch+.13*ridges)[..., None]*brass
    colour = wood+(alloy-wood)*metal[..., None]
    relief = (.078*grain+.085*figure+.024*pores)*(1-metal)+metal*(.032*scratch+.94*ridges)
    rough = .38+.038*grain+.021*pores+metal*(.024*scratch-.09)
    for layer in (colour, relief, rough, .94*metal):
        yield pack_drive(layer) if i else layer.reshape(1024, 512, 2, *layer.shape[2:]).mean(axis=2)


def build():
    layers = [np.zeros((1024, 1024, 3))]+[np.zeros((1024, 1024)) for _ in range(3)]
    for i in range(2):
        for atlas, values in zip(layers, finish(i), strict=True):
            atlas[:, i*512:(i+1)*512] = values
    mat = mat_relief("Oiled walnut and brass", *layers)
    return {"objects": [part(i, 10, mat) for i in range(2)]}


def layout_lod1_uv0(objects):
    for i, obj in enumerate(sorted(objects, key=lambda o: min(v.co.z for v in o.data.vertices))):
        low = part(i, 8, obj.data.materials[0])
        obj.data = low.data
        wheel.bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    return wheel.envelope(col, [(0, 0), (34.46, 0), (34.46, 21.2), (32.58, 171.1),
                                (29.6, 176.6), (8.6, 200), (0, 200)])
