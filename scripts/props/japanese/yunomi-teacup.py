"""Dipped, iron-flecked yunomi with a trimmed foot. CC0 1.0."""
import numpy as np

from pipeline import turned_vessel as wheel
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "yunomi-teacup",
    "name_ja": "青釉の湯のみ",
    "name_en": "Blue-Glazed Yunomi",
    "category": "japanese",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["湯飲み", "湯のみ", "陶器", "釉薬", "緑茶", "和食器", "茶器",
             "yunomi", "teacup", "tea", "ceramic", "stoneware", "blue glaze"],
    "description_ja": "淡い釉薬が飲み口から流れ、深い藍色と重なった湯のみ。高台は土の色を残し、手に沿うように腰に丸みを持たせた。",
    "description_en": (
        "A handleless tea cup with a pale glaze running over deep blue stoneware, "
        "a rounded belly and a trimmed ring of bare clay at the foot."
    ),
    "collider_mode": "grounded_convex",
    "studio_backdrop": (.285, .258, .225),
    "closeup_targets": [
        ("Lip", (.002, -.038, .088), (.028, -.085, .055)),
        ("Flowing glaze", (.002, -.039, .068), (.032, -.09, .005)),
        ("Foot", (.002, -.026, .009), (-.037, -.103, -.009)),
        ("Well", (0, 0, .024), (.008, -.017, .198)),
    ],
    "cross_sections": [("Foot and wall", "Y", 0), ("Rim", "X", .018)],
}

# Outer foot, belly, rolled lip and interior. The rim section has a radius of 2.3 mm.
PROFILE = [
    (20.8, 5), (21.8, 1), (22.6, 0), (26, 0), (26.8, .8),
    (27.2, 7.2), (28.4, 9), (31.8, 11.5), (34.05, 14.6), (35.99, 18.1),
    (37.69, 22.3), (39.08, 27.3), (40.03, 33.3), (40.54, 43),
    (40.4, 65), (39.8, 79), (41, 87.4),
    (40.4, 89.15), (38.75, 90), (37.1, 89.35), (36.4, 87.85),
    (35.6, 79), (36.3, 47), (35.5, 33), (32.8, 23.5), (29, 17.5), (23.1, 14.5),
]

layout_uv0 = wheel.layout_uv0


def build():
    z, outside, angle, noise = wheel.fields(PROFILE, 175)
    clay = noise(350, 460)
    slip = noise(32, 42)
    pores = noise(555, 693)
    lip = (z-68 + 2*np.sin(7*angle) + 2.7*np.cos(4*angle+.7)
           + 1.2*np.sin(13*angle) + .95*slip + .55*clay)
    glaze = np.where(outside, np.clip((z-9.7+.23*slip)*2+.5, 0, 1), 1)
    pale = np.clip((lip+2)/4, 0, 1) * np.where(outside, 1, .33+.67*np.clip((z-83)/6, 0, 1))
    flecks = np.clip((pores+.7*clay-1.32)*2.1, 0, 1)
    throwing = np.sin(z*2.6+slip*.12+angle)
    denim = (1+.08*slip+.10*clay+.018*throwing)*(1-.57*flecks)
    colour = ((.019, .083, .115) + pale[..., None]*(.23, .31, .32)) * denim[..., None]
    clay_body = (.53, .319, .147) * (1+.088*clay+.065*pores-.47*flecks)[..., None]
    surface = clay_body + (colour-clay_body)*glaze[..., None]
    rough = .695*(1-glaze)+glaze*(.235+.032*slip+.02*clay+.04*flecks)
    relief = .022*throwing+(.062-.052*glaze)*pores-.024*flecks+.22*pale
    mat = mat_relief("Sea blue ash glaze", surface, relief, rough)
    return {"objects": [wheel.throw("Yunomi", PROFILE, 36, mat)]}


def layout_lod1_uv0(objects):
    wheel.reduce_pot(objects, PROFILE, 24)


def build_colliders(col):
    return wheel.envelope(col, [(0, 0), (27.3, 0), (35.85, 15), (41.2, 31), (41.6, 42),
                                (41.6, 90), (0, 90)])
