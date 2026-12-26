from math import cos, sin

from pipeline.unko import layout_uv0, mould

PROP_META = {
    "id":"unko-log", "category":"unko", "budget_tier":"small", "tex_res":1024,
    "name_ja":"すやすやうんこ", "name_en":"Sleepy Log Poop",
    "tags":["うんこ", "うんち", "ウンコ", "ウンチ", "poop", "poo", "unko", "おもちゃ", "toy",
            "寝顔", "寝そべり", "細長い", "横長", "おやすみ", "log", "sleeping", "sleepy", "long"],
    "description_ja":"横にころんと寝そべった、長さ18cmのうんこです。両目を閉じて、片方の端だけをぴょこんと持ち上げています。",
    "description_en":"This sleepy 18 cm log lies on its side with both eyes closed and one end curled up.",
    "collider_mode":"grounded_convex",
    "closeup_targets":[
        ("Ground contact", (0,-.025,.004), (.043,-.148,.021)),
        ("Face", (0,-.033,.029), (0,-.32,.017)),
        ("Raised end", (.068,0,.061), (.06,-.146,.035)),
        ("Sole", (0,0,0), (.035,-.046,-.47)),
    ],
    "cross_sections":[("Centre", "X", 0), ("Profile", "Y", 0)],
}

# Half length, half depth, height and lateral offset.
PROFILE = [
    (59,19,0,0), (65,23,.6,0), (73,27,3,0), (79,30,7,0),
    (84,32,13,0), (87.7,33.5,20,0), (89.6,34,27,0), (90,33.6,33,0),
    (88.7,32,39,0), (86,29,44,0), (82,25,48,0), (77,21,51,1),
    (70,16,53,5), (59,13,54,15), (46,11,54.7,27), (33,10,55.4,39),
    (23,9,56.6,49), (16,8.4,58.7,55.8), (11,7.2,61,60),
    (8,6,63,62), (5.5,4.4,65,63.5), (3,2.5,66.5,64),
]


def point(a, rx, ry, z, cx):
    s = sin(a)
    x = cx + rx*s
    t = x/90
    lift = min(z/44, 1) * t*t*(7 + 10*t + 4*t**4)
    return x, -ry*cos(a)*(1+.48*s*s), z+lift


build, layout_lod1_uv0 = mould("Sleeper", PROFILE, point, (64,0,75.2), (44,24), "sleep", (28, 1.06))
