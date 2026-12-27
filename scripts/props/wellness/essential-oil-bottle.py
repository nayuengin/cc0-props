"""Amber oil vial, paper label and captive ribbed closure. CC0 1.0."""

import numpy as np

from pipeline import turned_vessel as wheel
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "essential-oil-bottle",
    "name_ja": "精油の遮光瓶",
    "name_en": "Amber Essential Oil Bottle",
    "category": "wellness",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["アロマ", "精油", "オイル", "遮光瓶", "小瓶", "葉", "雑貨",
             "aromatherapy", "essential oil", "amber", "bottle", "vial", "spa"],
    "description_ja": "三枚の葉を描いた生成りのラベルを巻いた、琥珀色の精油瓶。黒いキャップには指がかかる縦溝があり、根元に開封リングが付いている。",
    "description_en": (
        "Three leaves on an unbleached paper label wrap around a dark amber oil bottle. "
        "The black cap has a ribbed grip and a narrow tamper band."
    ),
    "collider_mode": "grounded_convex",
    "studio_backdrop": (.335, .314, .275),
    "closeup_targets": [
        ("Grip", (.004, -.0114, .068), (.02, -.039, .018)),
        ("Tamper band", (0, -.011, .055), (-.012, -.039, -.009)),
        ("Leaves", (0, -.015, .023), (.006, -.036, .003)),
    ],
    "cross_sections": [("Stop and seal", "Y", 0), ("Neck", "X", .006)],
}

# Sealed bottle. The lip at z=59.4 bears on the inner roof. The neck bead
# (r=9.1) catches the inward step in the cap (r=8.55) above the break band.
BODY = [
    (10.7, 1.1), (12.6, 0), (13.7, 0), (14.65, .65), (15, 2.4), (15, 42.7),
    (14.78, 44.3), (14.1, 45.75), (12.8, 47.1), (9.8, 48.65), (8.25, 50.3),
    (8.19, 56.2), (9.1, 56.65), (9.1, 58.4), (7.85, 59.4), (6.75, 58.9),
]
CAP = [
    (9.37, 59.4), (9.37, 56.4), (8.55, 55.75), (8.55, 52.25),
    (10.96, 52.25), (11.4, 52.68), (11.4, 55.8), (10.83, 56.15),
    (10.83, 56.65), (11.55, 56.88), (12, 57.48), (12, 73.65),
    (11.68, 74.48), (10.82, 75), (9.3, 75),
]
SPLIT = 620
layout_uv0 = wheel.layout_uv0


def paper():
    z, outside, angle, noise = wheel.fields(BODY, 84, (0, SPLIT))
    x = angle*15
    fibres = noise(288, 335)
    grain = noise(256, 41)
    paper_edge = np.minimum(np.minimum(z-8.3, 38.1-z), 46.3-abs(x))
    label = np.clip(paper_edge*6+.5, 0, 1)*outside
    ink = np.clip((.22-abs(x-.09*(z-20)))*6+.5, 0, 1)*((z > 15) & (z < 27))
    for cx, cz, width, length, slope in [(-2.9, 21, 1.73, 4.25, -.92),
                                         (3.25, 23.8, 1.82, 4.35, .95),
                                         (-.38, 28.36, 1.91, 4.55, -.29)]:
        dx, dy = x-cx, z-cz
        along = (dy*np.cos(slope)+dx*np.sin(slope))/length
        across = (dx*np.cos(slope)-dy*np.sin(slope))/width
        leaf = np.clip(12*(1-along**2-abs(across-.13*(1-along**2)))+.5, 0, 1)
        vein = np.clip(8.5*(.075-abs(across-.13*(1-along**2)))+.5, 0, 1)
        vein *= np.clip(14*np.minimum(.55-along, along+.59)+.5, 0, 1)
        ink = np.maximum(ink, leaf*(1-.64*vein))
    shade = .8+.21*np.sin(z*.316)+.2*np.exp(-((z-44)/4)**2)+.022*grain
    amber = shade[..., None]*(.148, .035, .006)
    stock = (1+.044*fibres+.012*grain)[..., None]*(
        (.836, .745, .545)-ink[..., None]*(.799, .585, .471))
    colour = amber+label[..., None]*(stock-amber)
    height = label*(.54+.027*fibres-.054*ink)+.008*grain
    return colour, height, .135+.018*grain+label*(.584+.033*fibres-.21*ink)


def closure():
    z, outside, angle, noise = wheel.fields(CAP, 91, (SPLIT, 1024))
    grain = noise(186, 470)
    mask = outside*np.clip(np.minimum(z-57.6, 73.95-z)*1.5, 0, 1)
    grooves = mask*(.5+.5*np.cos(76*angle))**1.8
    sheen = .72+.06*grain+.4*grooves+.35*(abs(z-55.8) < .13)
    return (sheen[..., None]*(.018, .019, .021), 1.07*grooves+.02*grain,
            .386-.089*grooves+.022*grain)


def part(bottle, mat, count):
    if bottle:
        return wheel.throw("Amber", BODY, count, mat, (0, SPLIT))
    return wheel.throw("Seal", CAP, count, mat, (SPLIT, 1024))


def build():
    atlas = [np.concatenate(layers) for layers in zip(paper(), closure())]
    mat = mat_relief("Amber and laid paper", *atlas)
    return {"objects": [part(k, mat, 32) for k in (True, False)]}


def layout_lod1_uv0(objects):
    for obj in objects:
        bottle = min(v.co.z for v in obj.data.vertices) < .03
        wheel.reduce_pot([obj], BODY if bottle else CAP, 20, (0, SPLIT) if bottle else (SPLIT, 1024))


def build_colliders(col):
    return wheel.envelope(col, [(0, 0), (15.25, 0), (15.25, 44.76),
                                (12.18, 74.3), (11.45, 75), (0, 75)])
