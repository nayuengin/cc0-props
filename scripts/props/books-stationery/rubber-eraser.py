"""Two bonded compounds, with mineral grit on the ink end. CC0 1.0."""

import numpy as np

from pipeline import rounded_stock
from pipeline.pbr_materials import mat_relief
from pipeline.rounded_stock import layout_uv0

PROP_META = {
    "id": "rubber-eraser",
    "name_ja": "ツートンの砂消しゴム",
    "name_en": "Two-tone Ink and Pencil Eraser",
    "category": "books-stationery",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["消しゴム", "砂消し", "文具", "製図", "鉛筆", "学校",
             "インク", "stationery", "pencil", "ink", "abrasive", "rubber", "eraser"],
    "description_ja": "片側に研磨材を混ぜた青とピンクの消しゴム。細かい部分を消しやすいよう、両端を斜めに切ってある。",
    "description_en": "A pink pencil eraser with a blue abrasive end for ink. Both ends are cut on a slant to reach small marks.",
    "collider_mode": "grounded_convex",
    "studio_backdrop": (.348, .336, .309),
    "closeup_targets": [
        ("Rubber", (-.017, -.0045, .011), (-.021, -.034, .006)),
        ("Compound", (.001, -.0045, .012), (.003, -.025, .003)),
        ("Grit", (.016, -.0045, .011), (.022, -.024, .003)),
        ("Chisel", (.024, -.002, .019), (.026, -.022, .014)),
    ],
    "cross_sections": [("Tips", "Y", 0), ("Bond", "X", .001)],
}


# Flat length before shearing, thickness, height. The divider is parallel
# to the chisel ends even on the bevel around the top and bottom.
STOCK = ("Compound", (45, 9, 21), 1.26, 8)


def build():
    x, y, z = rounded_stock.coordinates(STOCK[1])
    rng = np.random.default_rng(482)
    noise = rng.standard_normal(x.shape).astype(np.float32)
    fine = .45*noise+.20*np.roll(noise, 1, 0)+.2*np.roll(noise, 1, 1)
    # Light irregular quartz inclusions, less than a third of a mm across.
    grit = rng.random(x.shape) > .9958
    grit = grit+.71*np.roll(grit, -1, 0)+.61*np.roll(grit, 1, 1)
    grit += .4*np.roll(grit, -1, 1)+.28*np.roll(grit, 1, 0)
    blue = np.clip(.5+(x-.7)*8+.043*fine, 0, 1)
    end = np.clip((np.abs(x)-20)*.43, 0, 1)
    rubbed = end*(.47+.5*np.clip((np.abs(z)-7.8)/2.7, 0, 1))
    pink = (.94+.124*fine+.067*rubbed)[..., None]*(.71, .181, .193)
    ink = (1+.31*fine)[..., None]*(.044, .132, .193)
    ink += grit[..., None]*(.61, .456, .24)
    colour = pink+(ink-pink)*blue[..., None]
    relief = .082*fine+blue*(.049*fine+.285*grit)-.015*rubbed
    rough = .73+.043*fine+.056*blue-.093*grit*blue-.055*rubbed
    mat = mat_relief("Rubber and mineral grit", colour, relief, rough, 0)
    return {"objects": [rounded_stock.stock(*STOCK, 10, mat)]}


def layout_lod1_uv0(objects):
    rounded_stock.coarse(objects, *STOCK, 6)


def build_colliders(col):
    return rounded_stock.contact_shape(col, *STOCK)
