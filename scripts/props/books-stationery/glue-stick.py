"""Twist-up glue stick in a fluted safety cap. CC0 1.0."""

import numpy as np

from pipeline import turned_vessel as wheel
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "glue-stick",
    "name_ja": "キャップ付きスティックのり",
    "name_en": "Capped Glue Stick",
    "category": "books-stationery",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["文房具", "スティックのり", "糊", "接着剤", "文具", "工作",
             "glue", "stick", "stationery", "adhesive", "school", "cap"],
    "description_ja": "赤橙色のキャップと紺色の繰り出しつまみが付いたスティックのり。青緑のラベルに斜めの白いラインをあしらった。",
    "description_en": "A capped glue stick with a vermilion fluted cap, a paper band and a navy twist wheel.",
    "collider_mode": "grounded_convex",
    "studio_backdrop": (.381, .354, .337),
    "closeup_targets": [
        ("Wheel", (.002, -.011, .0065), (.014, -.029, .007)),
        ("Flutes", (-.004, -.012, .075), (-.014, -.038, .008)),
        ("Wrapper", (0, -.012, .042), (.014, -.045, .009)),
    ],
    "cross_sections": [("Wheel", "Y", 0), ("Seat", "X", .009)],
}

PROFILE = [
    (9, 0.65), (10.9, 0.65), (11.5, 0), (12.11, 0), (12.5, 0.44),
    (12.5, 9.72), (12.09, 10.16), (11.48, 10.16), (11.48, 10.62), (12.02, 10.83),
    (12.02, 16), (12.11, 16.1), (12.11, 61.4), (12.02, 61.5), (12.02, 67.87),
    (12.84, 67.87), (13.5, 68.58), (13.5, 71.42), (13.22, 71.65), (13, 71.65),
    (13, 91.7), (12.75, 92.47), (12.18, 92.9), (11.54, 93),
]

layout_uv0 = wheel.layout_uv0


def build():
    z, outer, a, noise = wheel.fields(PROFILE, 378)
    wheel_end = z < 10.45
    cap = z >= 67.96
    paper = (z >= 16.04) & (z <= 61.45)
    diagonal = np.abs(abs(z-38.75-8.89*np.sin(a)) - 6.4)
    ivory = np.array((.856, .768, .552))
    stripe = np.clip(.5 + (3.57-diagonal)/.355, 0, 1)
    label = (.013, .356, .355)+stripe[..., None]*(.925, .544, .387)
    ink = np.where(paper[..., None], label, ivory)
    plastic = np.where(cap[..., None], (.881, .089, .022), (.014, .034, .084))
    fibers = noise(249, 502)
    fleck = noise(398, 718)
    def rib(count, lo, hi):
        fade = np.clip(1.96*np.minimum(z-lo, hi-z), 0, 1)
        return fade*(.5+.5*np.cos(count*a))**1.58
    ribs = rib(48, .68, 9.6) + rib(60, 71.81, 92.03)
    seams = np.exp(-((z-10.44)/.26)**2) + np.exp(-((z-67.89)/.21)**2)
    scuff = (.016+.043*(cap|wheel_end))*fleck + paper*.04*fibers
    base = np.where((cap|wheel_end)[..., None], plastic, ink)
    colour = base*(1+scuff-.182*ribs-.31*seams)[..., None]
    relief = .64*ribs+.017*fleck+paper*.058*fibers-.46*seams
    rough = .29+.047*ribs+.25*paper+.031*fibers+.02*fleck
    mat = mat_relief("Paper and injection moulding", colour, relief, rough)
    return {"objects": [wheel.throw("Adhesive", PROFILE, 40, mat)]}


def layout_lod1_uv0(objects):
    wheel.reduce_pot(objects, PROFILE, 26)


def build_colliders(col):
    return wheel.envelope(col, [(0, 0), (12.7, 0), (13.79, 67.8), (13.79, 72), (13.25, 92.5), (12.92, 93), (0, 93)])
