from math import cos, sin

from pipeline.unko import layout_uv0, mould

PROP_META = {
    "id":"unko-splat", "category":"unko", "budget_tier":"small", "tex_res":1024,
    "name_ja":"ぺたんこうんこ", "name_en":"Dizzy Splat Poop",
    "tags":["うんこ", "うんち", "ウンコ", "ウンチ", "poop", "poo", "unko", "おもちゃ", "toy",
            "ぺたんこ", "平たい", "ぐるぐる", "目回し", "六つ葉", "flat", "splat", "dizzy", "spiral"],
    "description_ja":"ぺたんと広がって目を回したうんこです。六つのふくらみに囲まれて、てっぺんに小さな巻きが残っています。",
    "description_en":"A flattened swirl with six soft lobes, dizzy spiral eyes and a tiny curl on top.",
    "collider_mode":"grounded_convex",
    "closeup_targets":[
        ("Ground contact", (0,-.056,.005), (.043,-.148,.021)),
        ("Face", (0,-.059,.024), (0,-.30,.017)),
        ("Little curl", (0,0,.053), (.06,-.146,.035)),
        ("Sole", (0,0,0), (.035,-.046,-.47)),
    ],
    "cross_sections":[("Centre", "X", 0), ("Profile", "Y", 0)],
}

# Six soft scallops fade into the central crown.
PROFILE = [
    (49,0,7,0), (57,1,9,0), (65,4,10,0), (71,10,10,0),
    (73,17,10,0), (72,24,10,0), (69,30,9,0), (64,35,7,0),
    (57,39,5,0), (48,42,2,0), (38,43.4,.4,0), (33,44,0,0),
    (32,47,0,0), (29,51,0,0), (24,54,0,1), (17,56,0,4),
    (11,58,0,7), (7,61,0,8), (4.5,64,0,7), (2.5,65.5,0,5),
]


def point(a, r, z, wave, x):
    radius = r + wave*cos(6*a)
    return x+1.08*radius*sin(a), -.76*radius*cos(a), z


build, layout_lod1_uv0 = mould("Splat", PROFILE, point, (4,0,66), (48,24), "dizzy", (23, .88))
