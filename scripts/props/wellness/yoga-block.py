"""Pressed cork yoga support with a resilient centre stripe. CC0 1.0."""

from itertools import product

import numpy as np

from pipeline import rounded_stock
from pipeline.pbr_materials import mat_relief
from pipeline.rounded_stock import layout_uv0

PROP_META = {
    "id": "yoga-block",
    "name_ja": "コルクのヨガブロック",
    "name_en": "Cork Yoga Block",
    "category": "wellness",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["ヨガ", "補助具", "ストレッチ", "運動", "コルク", "瞑想",
             "体操", "トレーニング", "yoga", "fitness", "cork", "stretching", "block"],
    "description_ja": "コルクの間に青緑のゴムを挟んだヨガブロック。手のひらに当たる角を大きく丸めてある。",
    "description_en": "A firm cork yoga block with a teal rubber layer through the middle and softly rounded edges for the palms.",
    "collider_mode": "grounded_convex",
    "studio_backdrop": (.298, .322, .346),
    "closeup_targets": [
        ("Bark", (-.048, -.045, .113), (-.027, -.105, .016)),
        ("Rubber", (.037, -.045, .075), (.011, -.108, .012)),
        ("Palm", (.107, -.036, .143), (.093, -.073, .059)),
        ("End", (-.115, .021, .075), (-.106, .018, .022)),
    ],
    "cross_sections": [("Centre", "Y", 0), ("Grip", "X", .1)],
}


STOCK = ("Laminate", (230, 90, 150), 19, 0)


def grip_charts(size):
    # Paired seams share both texel phase and projected sampling pitch.
    # Place each 45 degree tangent along a row of texel centres (2.50 px/mm).
    core = np.array(size)/2-STOCK[2]
    extent = core + STOCK[2]/np.sqrt(2)
    pixels = np.round(2.50*extent)
    for face, origin, axes in [
        ((1, -1), (0, 0), (1, 3)), ((1, 1), (0, 373), (-1, 3)),
        ((2, 1), (0, 746), (1, 2)), ((2, -1), (573, 0), (2, 1)),
        ((0, -1), (573, 573), (3, 2)), ((0, 1), (573, 796), (-3, 2)),
    ]:
        ids = np.abs(axes)-1
        centre = (origin + pixels[ids] + 12.5)/1024
        span = pixels[ids]/1024 + .011
        yield face, centre-span, centre+span, axes, 2*extent


def surface(size, radius):
    """Invert the planar face charts onto the rounded corners in millimetres."""
    point = rounded_stock.coordinates(size, grip_charts)
    half = np.array(size, np.float32)[:, None, None]/2
    face = np.abs(point) == half
    q = np.maximum(0, np.abs(point)-half+radius)
    q[face] = 0
    rest = (q*q).sum(axis=0)
    depth = np.sqrt(np.maximum(0, radius**2-rest))
    # At unused chart corners extend the nearest surface into the bleed.
    edge = q*(radius/np.maximum(radius, np.sqrt(rest))-1)
    return point + np.sign(point)*(face*(depth-radius)+edge)


def granules(rng, xyz, pitch):
    # A cork chip crossing a UV seam has the same centre and tint on both
    # sides. Process small strips of the atlas so only two distances are live.
    jitter = rng.random((4, 64, 64, 64), dtype=np.float32)
    tone, rim = np.zeros_like(xyz[:2])
    for start in range(0, tone.shape[0], 64):
        strip = slice(start, start+64)
        uvw = xyz[:, strip]/pitch
        ijk = np.floor(uvw).astype(np.int32)
        u, v, w = uvw-ijk.astype(np.float32)
        i, j, k = ijk
        first, second = np.full_like(u, 10), np.full_like(u, 10)
        for a, b, c in product((-1, 0, 1), repeat=3):
            dx, dy, dz, val = jitter[:, (i+a)%64, (j+b)%64, (k+c)%64]
            dist = (u-a-dx)**2 + (v-b-dy)**2 + (w-c-dz)**2
            tone[strip] = np.where(dist < first, val, tone[strip])
            second = np.minimum(second, np.maximum(first, dist))
            first = np.minimum(first, dist)
        rim[strip] = np.maximum(0, 1-7*(np.sqrt(second)-np.sqrt(first)))
    return tone-.5, rim


def build():
    xyz = surface(STOCK[1], STOCK[2])
    x, y, z = xyz
    rng = np.random.default_rng(2349)
    dust = rng.standard_normal((113, 111, 107), dtype=np.float32)
    i, j, k = np.rint(xyz*2.697).astype(np.int32)
    fine = dust[i % 113, j % 111, k % 107]
    wobble = .37*np.sin(1.8*x+1.3*y+.9*z) + .28*np.cos(.52*x-1.2*y+1.16*z)
    warped = xyz + wobble
    chip, bark = granules(rng, warped, 5.25)
    fleck, split = granules(rng, xyz-.4*wobble, 1.9)
    hole = np.clip((-fine-1.19)*1.4, 0, 1)*np.maximum(bark, split)
    density = .99+.51*chip+.27*fleck+.084*fine-.48*bark-.23*split-.58*hole
    cork = np.maximum(.13, density)[..., None]*(.543, .239, .074)
    latex = (1+.062*fine)[..., None]*(.013, .186, .171)
    band = np.clip(.5+(6-np.abs(z))*2.0, 0, 1)
    colour = cork+(latex-cork)*band[..., None]
    relief = .032*fine+(1-band)*(.089*chip+.08*fleck-.376*bark-.096*split-.49*hole)
    rough = .784+.031*fine+.038*chip-.152*band
    mat = mat_relief("Cork and teal rubber", colour, relief, rough)
    return {"objects": [rounded_stock.stock(*STOCK, 10, mat, grip_charts)]}


def layout_lod1_uv0(objects):
    rounded_stock.coarse(objects, *STOCK, 6, grip_charts)


def build_colliders(col):
    return rounded_stock.contact_shape(col, *STOCK)
