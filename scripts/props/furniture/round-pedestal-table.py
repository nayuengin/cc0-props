"""Round walnut cafe table with ring inlay, brass column and weighted cast foot. CC0 1.0."""

import numpy as np

from pipeline import turned_vessel as wheel
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "round-pedestal-table",
    "name_ja": "一本脚の丸テーブル",
    "name_en": "Walnut Pedestal Table",
    "category": "furniture",
    "budget_tier": "furniture",
    "tex_res": 2048,
    "ao_samples": 512,
    "tags": ["カフェテーブル", "丸テーブル", "一本脚", "机", "テーブル", "家具",
             "くるみ", "真鍮", "食卓", "cafe", "bistro", "round", "table", "walnut", "pedestal", "brass", "furniture"],
    "description_ja": "くるみ材の天板に濃い色の木を輪の形にはめ込んだカフェテーブル。真鍮の一本脚が支え、足元に椅子を寄せられる。",
    "description_en": "A round walnut cafe table with a dark inlay, satin brass column and wide cast foot. The open space beneath the top leaves room for chairs.",
    "collider_mode": "grounded_convex",
    "studio_backdrop": (.376, .401, .395),
    "closeup_targets": [
        ("Edge", (.022, -.418, .709), (.152, -.257, .086)),
        ("Inlay", (-.053, -.376, .719), (.036, -.127, .19)),
        ("Collar", (.004, -.052, .085), (.079, -.238, .066)),
        ("Support", (.008, -.158, .642), (.134, -.367, -.173)),
    ],
    "cross_sections": [("Socket", "X", 0), ("Edge", "Y", .16)],
}

PROFILE = [
    (234, 4.2), (245, 4.2), (246, 1), (247, 0), (268, 0),
    (269, 1), (269, 4.5), (271.4, 5.5), (272.7, 7), (273, 9),
    (273, 19), (272.5, 22), (271.2, 24.5), (268.7, 27), (262, 30.4),
    (231, 43.7), (194, 56), (157, 65.3), (123, 71.2), (88, 75),
    (72, 76.2), (69, 76.2), (69, 79), (68.2, 81), (65, 83),
    (49, 83), (46, 83.9), (43.6, 85.7), (41.7, 88.4), (40, 92.7),
    (39, 98), (39, 104), (38, 106), (35, 107), (34, 109),
    (34, 231), (34, 335), (34, 441), (34, 552), (35, 555),
    (40.5, 557), (42, 559), (42, 578), (43, 583), (45, 587),
    (49, 591), (56, 595), (68, 598), (93, 603), (127, 610),
    (166, 621), (207, 636), (237, 653), (250, 664), (256, 671),
    (257, 674), (257, 683), (330, 683), (405, 683), (416, 683),
    (419, 683.5), (422, 685), (424.1, 687.5), (425, 690.2), (425, 711),
    (424.4, 714.4), (422.5, 717.4), (419.4, 719.3), (416, 720),
]

layout_uv0 = wheel.layout_uv0


# A circular 1200 texel top, a smaller foot and four unfolded strips.
SIDES_PER_RING = [80 if r >= 160 else 40 if r > 67 or 25 <= i <= 30 or 41 <= i <= 45 else 20
                  for i, (r, _) in enumerate(PROFILE)]
CUTS = (24, 39, 56)
SIDES = ((24, 1500, 1616, 518), (1700, 1270, 320, 748),
         (1290, 766, 728, 408), (24, 1270, 1616, 166))
CAPS = ((1658, 374, 346), (630, 630, 600))


def turn(name, count, mat):
    obj = wheel.throw(name, PROFILE, count, mat, cuts=CUTS)
    for corner in obj.data.uv_layers["Clay"].data:
        u, v = corner.uv
        if v < .225:
            face = int(u > .5)
            x, y, scale = CAPS[face]
            x += (u-.25-.5*face)*scale/.1
            y += (v-.115)*scale/.1
        else:
            band = int(4*u)
            x, y, w, h = SIDES[band]
            x += w*(u-.015625-.25*band)/.21875
            y += h*(v-.245)/.74
        corner.uv = x/2048, y/2048
    return obj


def swatch(x, y, z, arc, rng):
    # Carry the same plank figure over the roundover and back under the top.
    r = np.hypot(x, y)
    rings = np.abs(y+181+29*np.cos(x/217+.004*y)+.042*x+.026*(z-713))
    phase = .616*rings+2.1*np.sin(.055*rings)+.6*np.cos(.022*x+.009*y)
    figure = .59*np.cos(phase)+.28*np.cos(.27*phase)+.42*np.sin(.042*y+.009*x)
    figure -= .21*np.cos(.033*y-.001*x)**9
    grain = rng.standard_normal(r.shape, dtype=np.float32)
    pores = np.maximum(0., np.sin(phase+.1*grain))**7
    shade = 1+.208*figure+.053*grain-.134*pores
    stripe = np.clip(3.4-abs(r-381), 0, 1)*np.clip(z-718, 0, 1)
    trim = np.maximum(stripe, np.clip((r-405)/2, 0, 1))
    plank = np.array((.265, .100, .039))*shade[..., None]*(1-.724*trim[..., None])
    brush = np.sin(z*4.42+.024*np.cos(x*.37))+.5*np.cos(r*2.09)
    patina = .94+.038*brush+.04*grain+.03*np.sin(.061*y+.019*z)
    brass = patina[..., None]*(.639, .352, .117)
    wood = arc >= wheel.distances(PROFILE)[56]-.0004
    brasswork = (~wood) & (z > 75.72) & (z < 598.3)
    foot = (z <= 4.7)
    enamel = (.95+.064*grain)[..., None]*(.037, .041, .036)
    body = np.where(brasswork[..., None], brass, enamel)
    body *= np.where(foot, .406, 1.)[..., None]
    colour = np.where(wood[..., None], plank, body)
    rough = np.where(wood, .37+.051*pores, np.where(brasswork, .32, .426+.25*foot))+.036*grain
    relief = .028*grain+np.where(wood, .047*figure-.062*pores-.098*stripe, .026*brush)
    return colour, relief, rough, .92*brasswork


def atlas():
    maps = [np.zeros((2048, 2048, 3), np.float32)]
    maps.extend(np.zeros((2048, 2048), np.float32) for _ in range(3))
    rng = np.random.default_rng(5180)
    steps = wheel.distances(PROFILE)
    bounds = steps[[0, *CUTS, -1]]
    for i, (left, low, w, h) in enumerate((*SIDES, *((x-s, y-s, 2*s, 2*s) for x, y, s in CAPS))):
        v, u = np.mgrid[-12:h+12, -12:w+12].astype(np.float32)
        u, v = (u+.5)/w, (v+.5)/h
        if i < 4:
            arc = bounds[i]+np.clip(v, 0, 1)*(bounds[i+1]-bounds[i])
            r = np.interp(arc, steps, np.array(PROFILE)[:, 0])
            z = np.interp(arc, steps, np.array(PROFILE)[:, 1])
            x, y = -r*np.sin(u*2*np.pi), r*np.cos(u*2*np.pi)
        else:
            r, z = PROFILE[4-i]
            x, y = r*(2*u-1), (1 if i == 5 else -1)*r*(2*v-1)
            arc = steps[4-i]
        for dst, values in zip(maps, swatch(x, y, z, arc, rng), strict=True):
            dst[low-12:low+h+12, left-12:left+w+12] = values
    return maps


def build():
    mat = mat_relief("Walnut, cast base and brass", *atlas())
    return {"objects": [turn("Pedestal", SIDES_PER_RING, mat)]}


def layout_lod1_uv0(objects):
    obj, = objects
    low = turn("Coarse", [n*3//5 for n in SIDES_PER_RING], obj.data.materials[0])
    obj.data = low.data
    wheel.bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    foot = wheel.envelope(col, [(0, 0), (277, 0), (277, 23), (267, 32),
                                (197, 60), (135, 73), (71, 83), (0, 83)])
    shaft = wheel.envelope(col, [(0, 83), (50.1, 83), (50.1, 591), (0, 591)])
    socket = wheel.envelope(col, [(0, 591), (52, 591), (135, 605), (211, 630), (261, 660), (261, 683), (0, 683)])
    top = wheel.envelope(col, [(0, 683), (431, 683), (431, 720), (0, 720)])
    return foot + shaft + socket + top
