from math import cos, sin

from pipeline.unko import layout_uv0, mould

PROP_META = {
    "id":"unko-heap", "category":"unko", "budget_tier":"small", "tex_res":1024,
    "name_ja":"ウインク山盛りうんこ", "name_en":"Winking Heap Poop",
    "tags":["うんこ", "うんち", "ウンコ", "ウンチ", "poop", "poo", "unko", "おもちゃ", "toy",
            "山盛り", "大盛り", "もこもこ", "ウインク", "wink", "heap", "pile", "mound"],
    "description_ja":"ぽこぽことしたふくらみを山盛りにした、高さ約14cmのうんこです。正面を向けると片目をつむって笑いかけます。",
    "description_en":"A winking heap about 14 cm tall. Plump scallops alternate around the two lower tiers beneath a swept peak.",
    "collider_mode":"grounded_convex",
    "closeup_targets":[
        ("Ground contact", (0,-.046,.006), (.043,-.148,.021)),
        ("Face", (0,-.056,.039), (0,-.36,.017)),
        ("Peak", (.014,0,.120), (.06,-.146,.035)),
        ("Sole", (0,0,0), (.035,-.046,-.47)),
    ],
    "cross_sections":[("Centre", "X", 0), ("Profile", "Y", 0)],
}

# Stagger the lobes so the two courses nest in one another.
PROFILE = [
    (49,0,7,0), (56,1,9,0), (62,5,10,0), (68,13,10,0), (72,25,10,0),
    (73,36,9,0), (70,47,9,0), (64,57,7,0), (57,62,4,0), (52,64,1,0),
    (54,70,-3,0), (55,78,-5,0), (53,87,-5,0), (48,94,-4,0),
    (41,99,-2,0), (33,101,0,1), (32,106,0,2), (31,112,0,4),
    (27,118,0,7), (20,123,0,11), (13,126,0,16), (8,130,0,19),
    (5,134,0,19), (2.6,135.6,0,18),
]


def point(a, r, z, wave, x):
    radius = r + wave*cos(5*a)
    return x+radius*sin(a), -.76*radius*cos(a), z


build, layout_lod1_uv0 = mould("Heap", PROFILE, point, (17,0,136), (40,28), "wink", (40, 1.08))
