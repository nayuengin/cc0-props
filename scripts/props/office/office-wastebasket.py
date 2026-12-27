"""Office wastebasket in deep teal with a rolled rim. CC0 1.0."""

import numpy as np

from pipeline import turned_vessel as wheel
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "office-wastebasket",
    "name_ja": "青緑のごみ箱",
    "name_en": "Fluted Steel Wastebasket",
    "category": "office",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["ごみ箱", "ゴミ箱", "くずかご", "事務所", "オフィス", "スチール",
             "wastebasket", "bin", "office", "waste", "trash", "steel"],
    "description_ja": "机の下に置ける鋼板製のごみ箱。細い縦筋を入れた胴に金の線を一周引き、底には黒いゴムを巻いた。",
    "description_en": "A tapered steel wastebasket in deep teal, with fluted sides, a fine brass stripe and a rubber foot.",
    "collider_mode": "grounded_convex",
    "studio_backdrop": (.454, .416, .361),
    "closeup_targets": [
        ("Roll", (.012, -.119, .294), (.09, -.147, .095)),
        ("Flutes", (.008, -.106, .197), (-.101, -.152, .042)),
        ("Rubber trim", (-.012, -.081, .016), (.112, -.179, .024)),
        ("Inside", (0, 0, .043), (.021, -.042, .503)),
    ],
    "cross_sections": [("Wall", "Y", 0), ("Roll", "X", .068)],
}

PROFILE = [
    (74, 3.9), (77, 0), (88, 0), (89.9, 1.7),
    (90, 10.4), (88.7, 12.2), (88.7, 16), (121.8, 285.6), (122.8, 289.1),
    (125.8, 291.6), (127, 294.7), (126.2, 297.6), (124, 299.6), (121.1, 300),
    (118.7, 298.6), (117.7, 296.2), (118.4, 287.8), (85.1, 19), (83.4, 15.8),
    (80.1, 14),
]

layout_uv0 = wheel.layout_uv0


def build():
    z, outside, angle, noise = wheel.fields(PROFILE, 820)
    grains = noise(628, 370)
    matte = noise(41, 61)
    channels = (.5+.5*np.cos(48*angle))**1.62
    flute = outside*np.clip((z-12)/4, 0, 1)*np.clip((275-z)/6, 0, 1)
    rib = flute*channels
    enamel = (1+.164*rib-.049*flute+.019*matte+.026*grains)[..., None]*(.028, .112, .145)
    # The rolled edge catches more light where the blue enamel wears thin.
    edge = np.clip((z-294)/5.6, 0, 1)
    enamel += edge[..., None]*(.032, .051, .064)
    foot = np.clip((12-z)*1.45, 0, 1)
    gasket = (1+.074*grains)[..., None]*(.018, .015, .012)
    lacquer = enamel+(gasket-enamel)*foot[..., None]
    band = np.clip(3.42-abs(z-280.4), 0, 1)*outside
    bronze = (1+.092*noise(426, 13))[..., None]*(.765, .433, .126)
    colour = lacquer+(bronze-lacquer)*band[..., None]
    relief = 1.21*rib+.16*band+.016*grains+.063*grains*foot
    rough = .342+.029*grains+.022*matte+.352*foot-.086*band-.04*edge
    mat = mat_relief("Powder coating and brass", colour, relief, rough, .87*band)
    return {"objects": [wheel.throw("Wastebasket", PROFILE, [28, 28, 56, 56, 56, 56, 56, 56, 56, 56, 56, 56, 56, 56, 56, 56, 56, 28, 28, 28], mat)]}


def layout_lod1_uv0(objects):
    wheel.reduce_pot(objects, PROFILE, [20, 20, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 20, 20, 20])


def build_colliders(col):
    return wheel.envelope(col, [(0, 0), (91.4, 0), (128.9, 293), (128.9, 300), (0, 300)])
