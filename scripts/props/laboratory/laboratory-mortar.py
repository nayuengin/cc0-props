"""A heavy hollow porcelain mortar with a pulled lip and an unglazed grinding surface."""
from math import atan2, exp

from pipeline.pbr_materials import mat_ceramic
from pipeline.turned import turn, unwrap, radial_lod

PROP_META = {
    "id": "laboratory-mortar", "name_ja": "片口の磁製乳鉢", "name_en": "Porcelain Laboratory Mortar",
    "category": "laboratory", "budget_tier": "small", "tex_res": 1024,
    "tags": ["乳鉢", "実験", "理科室", "薬局", "磁器", "片口", "すり鉢", "調剤",
             "mortar", "porcelain", "chemistry", "lab", "pharmacy", "ceramic", "laboratory"],
    "description_ja": "薬局や理科室に置く、片口の白い乳鉢です。高台を広く取り、外側にはつやを、すり面には細かなざらつきをつけました。乳棒は付属しません。",
    "description_en": "A porcelain mortar with a broad foot and a pinched pouring lip. The glossy glaze stops just inside the rim to leave a matte grinding surface. Mortar only.",
    "collider_mode": "grounded_convex", "studio_backdrop": (.22, .28, .34),
    "closeup_targets": [
        ("Spout and channel", (.052, 0, .062), (.054, -.054, .043)),
        ("Grinding surface", (0, 0, .025), (.008, -.046, .105)),
        ("Foot and shoulder", (0, -.029, .009), (-.039, -.068, .01)),
        ("Foot recess", (-.005, 0, 0), (.025, -.019, -.106)),
    ],
    "cross_sections": [("Pouring lip", "Y", 0), ("Grinding floor", "X", -.0055)],
}

PROFILE = [
    (0, 3), (22.8, 3), (24.2, 2.5), (24.8, 1), (25.6, 0),
    (30.7, 0), (31.7, .6), (32, 1.8), (31.4, 8.9), (32, 10.7), (34, 12.5),
    (39.9, 17.9), (45.3, 25.5), (49.9, 34.9), (53.2, 45.3), (55.1, 55.3),
    (56, 64.9), (55.65, 66.8), (54.45, 68.3), (52.5, 69), (50.7, 68.68),
    (49.35, 67.6), (48.8, 66.3), (48.25, 56.1), (46.6, 46), (43.8, 37),
    (39.2, 28.8), (33.5, 22.6), (26.3, 17.9), (18, 14.65), (9.6, 13.2), (0, 12.8),
]


def pull_lip(ob):
    for v in ob.data.vertices:
        p = v.co
        if p.z > .044:
            a = atan2(p.y, p.x)
            pull = exp(-(a / .245)**2) * min(1, (p.z - .044)/.0209)**1.7
            p.x += .011 * pull
            p.z -= .0029 * pull
        p.x -= .0055
    ob.data.update()


def build():
    mortar = turn("Porcelain mortar", PROFILE, 32,
                  mat_ceramic("Ivory glaze", (.927, .854, .728), "porcelain"))
    mortar.data.materials.append(mat_ceramic("Biscuit", (.865, .787, .65), "matte", .6))
    for face in mortar.data.polygons:
        row = min(1+(i-1)//32 for i in face.vertices)
        face.material_index = int(row >= 22 or row == 4)
    pull_lip(mortar)
    return {"objects": [mortar]}


def layout_uv0(opaque_objs):
    ob = opaque_objs[0]
    # Center only the two disk charts around the vessel axis.
    for v in ob.data.vertices:
        v.co.x += .0055
    unwrap(ob, PROFILE, 32)
    for v in ob.data.vertices:
        v.co.x -= .0055


def layout_lod1_uv0(lod1_objs):
    radial_lod(lod1_objs[0], PROFILE, 24)
    pull_lip(lod1_objs[0])
