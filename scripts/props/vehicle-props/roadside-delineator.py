"""Freestanding delineator with five pliable bellows and twin reflectors. CC0 1.0."""

import numpy as np

from pipeline import turned_vessel as wheel
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "roadside-delineator",
    "name_ja": "車線分離標",
    "name_en": "Flexible Lane Post",
    "category": "vehicle-props",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["車線分離標", "車線", "道路", "ポール", "反射材", "駐車場",
             "駐車場用品", "交通", "road", "traffic", "parking", "bollard", "flexible", "delineator", "marker"],
    "description_ja": "丸みのあるオレンジ色のポールに白い反射帯を二本巻いた車線分離標。根元は蛇腹になっている。",
    "description_en": "An orange lane post with two reflective bands and a flexible ribbed lower section set in a black rubber foot.",
    "collider_mode": "grounded_convex",
    "studio_backdrop": (.378, .397, .439),
    "closeup_targets": [
        ("Bellows", (.006, -.049, .124), (.135, -.352, .079)),
        ("Reflector", (.004, -.049, .534), (.151, -.261, .035)),
        ("Mount", (.012, -.058, .045), (.119, -.32, .113)),
        ("Crown", (.006, -.041, .73), (.116, -.292, .104)),
    ],
    "cross_sections": [("Bellows", "Y", 0), ("Shoe", "X", .038)],
}

PROFILE = [
    (127, 0), (130, 3), (130, 9), (128, 13), (125, 15),
    (62, 44), (59, 49), (52, 54), (50, 60), (50.29, 63.25),
    (51.13, 66.5), (51.97, 69.75), (52.26, 73), (51.97, 76.25), (51.13, 79.5),
    (50.29, 82.75), (50, 86), (50.29, 89.25), (51.13, 92.5), (51.97, 95.75),
    (52.26, 99), (51.97, 102.25), (51.13, 105.5), (50.29, 108.75), (50, 112),
    (50.29, 115.25), (51.13, 118.5), (51.97, 121.75), (52.26, 125), (51.97, 128.25),
    (51.13, 131.5), (50.29, 134.75), (50, 138), (50.29, 141.25), (51.13, 144.5),
    (51.97, 147.75), (52.26, 151), (51.97, 154.25), (51.13, 157.5), (50.29, 160.75),
    (50, 164), (50.29, 167.25), (51.13, 170.5), (51.97, 173.75), (52.26, 177),
    (51.97, 180.25), (51.13, 183.5), (50.29, 186.75), (50, 190), (50, 396),
    (50, 704), (48.3, 716.6), (43.3, 728.3), (35.36, 737.7), (25, 744.5),
    (16, 748), (8.5, 750),
]
CUTS = (49,)

layout_uv0 = wheel.layout_uv0


def build():
    z, _, angle, noise = wheel.fields(PROFILE, 97, cuts=CUTS)
    dry = noise(293, 163)
    mould = noise(89, 114)
    base = np.clip((49-z)*1.07+.5, 0, 1)
    stripe = np.clip((33-np.minimum(abs(z-503), abs(z-630)))*1.35+.5, 0, 1)
    # Two staggered rows of prismatic cells per repeat in the reflective film.
    film = np.cos(48*angle+z*.79)*np.cos(48*angle-z*.79)
    groove = np.clip(1-abs((z-47) % 26-13)*.128, 0, 1)*(z < 193)*(z > 54)
    flecks = np.clip(dry+.66*mould-1.73, 0, 1)
    dust = (1+.35*mould)*np.clip(1-z/174, 0, 1)
    colour = (1+.029*dry+.022*mould-.092*groove)[..., None]*(.908, .06, .008)
    rubber = (1+.135*dry+.148*mould)[..., None]*(.023, .021, .021)
    colour += (rubber-colour)*base[..., None]
    flash = (1+.116*film+.032*dry)[..., None]*(.81, .802, .754)
    colour += (flash-colour)*stripe[..., None]
    colour += (.018*dust+.04*flecks*base)[..., None]
    rough = .334+.033*dry+.25*base+.065*dust-.111*stripe
    relief = .019*mould+.036*dry+.044*stripe*film+.145*flecks*base-.08*groove
    mat = mat_relief("Reflective film and elastomer", colour, relief, rough, .136*stripe)
    return {"objects": [wheel.throw("Marker", PROFILE, [32, 32, 32, 32, 32, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16], mat, cuts=CUTS)]}


def layout_lod1_uv0(objects):
    wheel.reduce_pot(objects, PROFILE, [24, 24, 24, 24, 24, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12], cuts=CUTS)


def build_colliders(col):
    foot = wheel.envelope(col, [(0, 0), (133, 0), (133, 12), (62.1, 49), (0, 49)])
    post = wheel.envelope(col, [(0, 49), (60.5, 49), (60.5, 190), (51.6, 706),
                                (45.5, 730), (28.5, 746), (14, 750), (0, 750)])
    return foot + post
