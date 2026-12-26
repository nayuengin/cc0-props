from math import cos, sin

from pipeline.unko import layout_uv0, mould

PROP_META = {
    "id":"unko-drop", "category":"unko", "budget_tier":"small", "tex_res":1024,
    "name_ja":"びっくりしずくうんこ", "name_en":"Surprised Drop Poop",
    "tags":["うんこ", "うんち", "ウンコ", "ウンチ", "poop", "poo", "unko", "おもちゃ", "toy",
            "丸い", "しずく", "水滴", "びっくり", "驚き", "round", "drop", "surprise", "ball"],
    "description_ja":"まんまるな体から先っぽが斜めに伸びた、しずく形のうんこです。小さな口をぽかんと開けています。",
    "description_en":"A round little drop with a sideways peak and a surprised O-shaped mouth.",
    "collider_mode":"grounded_convex",
    "closeup_targets":[
        ("Ground contact", (0,-.035,.004), (.043,-.148,.021)),
        ("Face", (0,-.049,.048), (0,-.27,.017)),
        ("Sloping peak", (.023,0,.096), (.06,-.146,.035)),
        ("Sole", (0,0,0), (.035,-.046,-.47)),
    ],
    "cross_sections":[("Centre", "X", 0), ("Profile", "Y", 0)],
}

PROFILE = [
    (27,0,0), (32,.6,0), (37,3,0), (43,8,0), (48,14,0), (52,22,0),
    (54,30,0), (55,39,0), (54.7,47,0), (53,55,0), (50,63,0),
    (46,70,0), (41,76,.3), (35,81,1), (29,85,2.5), (23,88.4,5.6),
    (17,91.5,10), (12,94,15), (8,97.5,20), (6,101,23), (4.6,104.5,25),
    (3,106.7,26.3), (1.6,107.7,26.8),
]


def point(a, r, z, x):
    return x+r*sin(a), -.90*r*cos(a), z


build, layout_lod1_uv0 = mould("Drop", PROFILE, point, (27,0,108), (40,24), "gasp", (47, .94))
