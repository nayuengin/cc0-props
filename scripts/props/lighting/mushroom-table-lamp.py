"""Cordless table light with a domed shade, opal diffuser and brass socket. CC0 1.0."""

import numpy as np

from pipeline import turned_vessel as wheel
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "mushroom-table-lamp",
    "name_ja": "きのこ形のテーブルランプ",
    "name_en": "Meadow Mushroom Lamp",
    "category": "lighting",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["卓上ランプ", "ライト", "間接照明", "きのこ", "照明", "ランプ",
             "寝室", "卓上", "mushroom", "shade", "lamp", "light", "bedside"],
    "description_ja": "若草色の丸いシェードと乳白色のカバーを合わせた卓上ランプ。首と台座に金色の縁をあしらっている。",
    "description_en": "A cordless mushroom lamp with a meadow green shade, opal diffuser and gold-edged foot. Modelled with the light off.",
    "collider_mode": "grounded_convex",
    "studio_backdrop": (.37, .379, .35),
    "closeup_targets": [
        ("Lip", (.015, -.114, .165), (.112, -.165, -.06)),
        ("Socket", (.008, -.016, .127), (.033, -.129, -.038)),
        ("Foot", (.009, -.058, .013), (.11, -.148, .047)),
        ("Shade", (.035, -.079, .218), (.151, -.134, .147)),
    ],
    "cross_sections": [("Socket", "Y", 0), ("Shade", "X", .062)],
}

PROFILE = [
    (51, 2.8), (56, 0), (64, 0), (66, 2.3), (66, 13),
    (65, 16.5), (61, 20), (53, 25), (44, 31.5), (35, 42),
    (28, 55), (23, 69), (20, 86), (18, 114), (22, 115),
    (22, 134), (34, 135), (56, 140), (78, 149), (99, 164),
    (116, 161.1), (119, 161.4), (120, 164.2), (118.973, 176.809), (115.911, 189.202),
    (110.866, 201.167), (103.923, 212.5), (95.202, 223.006), (84.853, 232.507), (73.051, 240.838),
    (60, 247.858), (45.922, 253.447), (31.058, 257.508), (15.663, 260),
]
layout_uv0 = wheel.layout_uv0


def pack_uv(layer):
    # One continuous meridian. Match scale along each parallel and meridian.
    for point in layer.data:
        u, v = point.uv
        if v < .225:
            point.uv = (.818+(u-(.25 if u < .5 else .75))*1.48,
                        (.25 if u < .5 else .75)+(v-.115)*1.48)
        else:
            point.uv = (.015625+(u-.015625)*.627, .015625+(v-.245)*.96875/.74)


def pack(value):
    y, x = np.mgrid[.5:1024, .5:1024]/1024
    u = np.where(x < .64, .015625+(x-.015625)/.627,
                 np.where(y < .5, .25, .75)+(x-.818)/1.48)
    v = np.where(x < .64, .245+(y-.015625)*.74/.96875,
                 np.minimum(.222, .115+(y-np.where(y < .5, .25, .75))/1.48))
    return value[np.clip((v*1024).astype(int), 0, 1023), np.clip((u*1024).astype(int), 0, 1023)]


def build():
    z, _, _, noise = wheel.fields(PROFILE, 699)
    arc, _ = wheel.band_coordinates(PROFILE, ())
    s = wheel.distances(PROFILE)
    stipple = noise(587, 409)
    cloudy = noise(47, 119)
    turning = noise(681, 17)
    shade = np.clip((arc-s[20])*82+.45, 0, 1)
    opal = np.clip((arc-s[15])*88+.5, 0, 1)*(1-shade)
    flange = np.minimum((arc-s[13])*36+.5, (s[15]-arc)*55+.5)
    band = np.clip(2.1-abs(z-10.6), 0, 1)
    gold = np.maximum(band, np.clip(flange, 0, 1))
    rubber = np.clip((3.86-z)*2, 0, 1)
    sage = (1+.022*cloudy+.018*stipple)[..., None]*(.224, .395, .120)
    stem = (1+.015*stipple)[..., None]*(.692, .639, .47)
    shell = stem+(sage-stem)*shade[..., None]
    milk = (1+.026*stipple+.012*cloudy)[..., None]*(.853, .814, .681)
    base = shell+(milk-shell)*opal[..., None]
    brass = (1+.055*turning+.022*stipple)[..., None]*(.766, .458, .146)
    colour = base+(brass-base)*gold[..., None]
    colour += (np.array((.028, .024, .017))-colour)*rubber[..., None]
    rough = .315+.046*gold+.133*opal+.357*rubber+.024*stipple
    relief = .022*stipple+.032*turning*gold+.134*band
    mat = mat_relief("Lacquer, opal and brass", pack(colour), pack(relief), pack(rough), pack(.923*gold))
    obj = wheel.throw("Mushroom", PROFILE, [19, 19, 38, 38, 38, 38, 19, 19, 19, 19, 19, 19, 19, 19, 38, 38, 19, 19, 19, 38, 38, 38, 38, 38, 38, 38, 38, 38, 38, 38, 38, 19, 19, 19], mat)
    pack_uv(obj.data.uv_layers["Clay"])
    return {"objects": [obj]}


def layout_lod1_uv0(objects):
    wheel.reduce_pot(objects, PROFILE, [13, 13, 26, 26, 26, 26, 13, 13, 13, 13, 13, 13, 13, 13, 26, 26, 13, 13, 13, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 13, 13, 13])
    for name in ("UVMap", "UVMap_Lightmap"):
        pack_uv(objects[0].data.uv_layers[name])


def build_colliders(col):
    foot = wheel.envelope(col, [(0, 0), (67, 0), (67, 17.5), (28.7, 56), (0, 56)])
    stem = wheel.envelope(col, [(0, 56), (28.7, 56), (22.8, 134), (0, 134)])
    # Enclose both faceted domes, including the slope just below the crown.
    # Seven rings keep the top convex mesh at 252 triangles.
    profile = [(0, 134), (39, 134), (122.7, 160), (122.7, 180), (114, 204),
               (92.2, 231), (60.5, 252.4), (18, 260), (0, 260)]
    shade = wheel.make_lathe("Shade", [(.001*r, .001*z) for r, z in profile], segments=18, col=col)
    return foot + stem + [shade]
