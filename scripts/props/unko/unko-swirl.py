from math import cos, sin

from pipeline.unko import layout_uv0, mould

PROP_META = {
    "id":"unko-swirl", "category":"unko", "budget_tier":"small", "tex_res":1024,
    "name_ja":"にっこり巻きうんこ", "name_en":"Smiling Swirl Poop",
    "tags":["うんこ", "うんち", "ウンコ", "ウンチ", "poop", "poo", "unko", "おもちゃ", "toy",
            "渦巻き", "巻きうんこ", "ソフトクリーム", "笑顔", "三段", "swirl", "coil", "smile"],
    "description_ja":"三段にくるんと巻いた、幅14cmのうんこです。ちょこんと曲がった先っぽと、舌をのぞかせた笑顔が目印です。",
    "description_en":"A 14 cm wide swirl with three rounded tiers, a curled tip and a big open smile.",
    "collider_mode":"grounded_convex",
    "closeup_targets":[
        ("Ground contact", (0,-.046,.006), (.043,-.148,.021)),
        ("Face", (0,-.050,.029), (0,-.28,.017)),
        ("Curl", (.019,0,.107), (.06,-.146,.035)),
        ("Sole", (0,0,0), (.035,-.046,-.47)),
    ],
    "cross_sections":[("Centre", "X", 0), ("Profile", "Y", 0)],
}

# Radius, height, lateral sweep and rise of the winding ridge.
PROFILE = [
    (49,0,0,0), (55,.6,0,0), (62,4,0,0), (68,12,0,0), (70,22,0,0),
    (69.5,32,0,0), (66,42,0,.6), (60,49,0,1.6), (53,52,0,2.9), (50,52.8,0,3.4),
    (51.8,57,0,3.4), (52,63,0,3), (50,70,0,2.2), (46,76,0,1),
    (40,80,0,-.5), (33,81,.6,-1.6), (32,82.9,1,-2.7), (33,86,2,-2.6),
    (32,92,4,-2), (29,98,6,-1.6), (24,103,10,-1.4), (17,106,15,-1),
    (11,109,20,0), (7,113,22,0), (4,117,21,0), (2,118.6,19,0),
]


def point(a, r, z, x, rise):
    return x+r*sin(a), -.735*r*cos(a), z+rise*sin(a)


build, layout_lod1_uv0 = mould("Swirl", PROFILE, point, (18,0,119), (36,20), "smile", (30, 1.0))
