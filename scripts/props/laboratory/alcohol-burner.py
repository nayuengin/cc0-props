"""Spun brass laboratory spirit lamp with a braided cotton wick. CC0 1.0."""

import bpy
import numpy as np

from pipeline import turned_vessel as wheel
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "alcohol-burner",
    "name_ja": "真鍮のアルコールランプ",
    "name_en": "Brass Spirit Lamp",
    "category": "laboratory",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["アルコールランプ", "実験", "真鍮", "木綿芯", "理科室", "化学",
             "実験器具", "alcohol", "burner", "brass", "wick", "laboratory", "lamp", "spirit"],
    "description_ja": "丸い真鍮タンクの口金から編み目のある木綿の芯がのぞく。芯の先には黒い焦げ跡が残る。",
    "description_en": "An unlit laboratory spirit lamp with a spun brass reservoir, a grooved collar and a charred cotton wick.",
    "collider_mode": "compound",
    "studio_backdrop": (.148, .199, .226),
    "closeup_targets": [
        ("Bead", (.009, -.039, .037), (.012, -.071, .011)),
        ("Collar", (-.003, -.015, .067), (-.033, -.052, .008)),
        ("Wick", (.001, -.002, .101), (.009, -.053, .014)),
        ("Shoulder", (.023, -.015, .057), (.057, -.03, .034)),
    ],
    "cross_sections": [("Core", "X", 0), ("Socket", "Y", .004)],
}


# The well bottom supports the wick. A straight guide through the entire
# collar and nozzle holds its lower portion concentric with the tank.
TANK = [
    (24, 2.2), (26, 0), (30.5, 0), (30.5, 6),
    (33.61, 7.51), (36.22, 10.1), (37.8, 13.52), (38.3, 17.6),
    (38.3, 34.27), (39.95, 35.14), (40.5, 36.86), (40.02, 38.42),
    (38.18, 39.58), (37.92, 44.13), (37, 47.95), (35.22, 51.5),
    (32.54, 54.6), (29.15, 57), (24.9, 58.8), (14.65, 61.05),
    (15.54, 61.93), (15.54, 72.6), (14.96, 73.25), (10.83, 73.25),
    (9.4, 91.7), (11.02, 93.11), (10.72, 94), (5.47, 94),
    (5.47, 57.6), (27.41, 54), (34.56, 46.24), (35.92, 17.2),
    (33.77, 11.38), (29.72, 8),
]
WICK = [
    (5.16, 8), (5.24, 57.65), (5.32, 94), (5.63, 96.02),
    (5.7, 103.45), (5.26, 110.72), (4.74, 112.56),
]
layout_uv0 = wheel.layout_uv0
CHARTS = [
    [(16, 456, 992, 552), (16, 16, 454, 222), (492, 16, 198, 220), (16, 260, 335, 177)],
    [(710, 16, 84, 220), (757, 266, 251, 146)],
]
CAPS = [((439, 346, 71), (596, 346, 71)), ((710, 342, 30), (905, 126, 94))]


def vessel(i, n, mat):
    path = WICK if i else TANK
    count = n if i else [n]*2 + [2*n]*25 + [n]*7
    part = wheel.throw("Cotton" if i else "Reservoir", path, count, mat)
    arc = wheel.distances(path)
    cuts = arc[[0, 2, -1] if i else [0, 22, 27, 28, -1]]
    layer = part.data.uv_layers["Clay"]
    for face in part.data.polygons:
        group = [layer.data[j] for j in face.loop_indices]
        if group[0].uv.y < .225:
            top = int(group[0].uv.x > .5)
            xc, yc, r = CAPS[i][top]
            for point in group:
                u, v = point.uv
                point.uv = (xc/1024+(u-.25-top*.5)*r/100,
                            yc/1024+(v-.115)*r/100)
            continue
        t = (sum(p.uv.y for p in group)/len(group)-.245)*arc[-1]/.74
        band = np.searchsorted(cuts, t)-1
        x, y, w, h = CHARTS[i][band]
        for point in group:
            u, v = point.uv
            row = ((v-.245)*arc[-1]/.74-cuts[band])/(cuts[band+1]-cuts[band])
            point.uv = ((x+w*(u-.015625)/.96875)/1024, (y+h*row)/1024)
    if i:
        for vert in part.data.vertices:
            p = vert.co
            t = max(0, (p.z-.094)/.01856)
            if t < .01:
                continue
            a = np.arctan2(p.y, p.x)
            fray = t*t*(.053*np.cos(5*a+t)+.031*np.sin(3*a))
            p.x = p.x*(1+fray)+.00375*t*t
            p.y *= 1+fray
            p.z += t**4*(.00049*np.sin(5*a)+.00018*np.cos(2*a))
        part.data.update()
    return part


def build():
    v, u = np.mgrid[.5:1024, .5:1024]
    rng = np.random.default_rng(65931)
    steps = wheel.distances(TANK)
    z = np.interp((v-456)*steps[22]/552, steps, [p[1] for p in TANK])
    grain = rng.standard_normal((1024, 1024))
    turning = rng.standard_normal((1024, 1))
    _, _, _, noise = wheel.fields(TANK, 34616)
    cloud = noise(54, 65)
    tarnish = np.clip(noise(98, 253)+.46*cloud-1.41, 0, 1)
    carrier = (z >= 61)*(v > 450)
    valley = np.exp(-((np.abs(z-66.91).clip(0, 2.08)-np.abs(z-66.91))/.73)**2)
    valley *= (.5+.5*np.cos(2*np.pi*(z-66.91)/2.08))**3*carrier
    shadow = (1-.145*carrier-.55*valley)
    brass = shadow*(1+.037*grain+.021*turning+.053*cloud-.17*tarnish)
    colour = brass[..., None]*(.789, .496, .195)
    height = .028*grain+.019*turning-.068*tarnish-1.2*valley
    rough = .351+.024*turning+.025*grain+.023*cloud+.115*tarnish+.14*valley
    metal = .936-.286*tarnish

    # Periodic crossing bundles with alternating yarn on top. The guide
    # interior and the small bottom chart are unburnt cotton.
    end = (u > 804) & (v < 245)
    side = (u > 748) & (v >= 248) & (v < 440)
    cotton = side | end | ((u > 700) & (v < 245)) | ((u-710)**2+(v-342)**2 < 37**2)
    angle = (u[cotton]-757)/251
    rise = (v[cotton]-266)/146
    s = 7*angle
    h = 4.1*rise
    a = np.pi*(s+h+.044*np.cos(2*np.pi*(s-h)))
    b = np.pi*(s-h+.044*np.cos(2*np.pi*(s+h)))
    ca, cb = np.cos(a), np.cos(b)
    over = .5+.5*np.tanh(7*ca*cb)
    strands = over*np.sin(10*a)+(1-over)*np.sin(10*b)
    ridge = over*ca**2+(1-over)*cb**2
    fuzz = grain[cotton]
    ash = np.clip(4*(rise-.693)+.12*cloud[cotton]-.16*ridge+.043*fuzz, 0, 1)
    ash = np.where(side[cotton], ash, end[cotton].astype(float))
    weave = .69+.245*ridge+.041*strands+.048*fuzz
    tint = (.95, .782, .568)
    colour[cotton] = weave[:, None]*((1-ash[:, None])**(2.1, 3.3, 4.5)*tint+(.029, .021, .015))
    height[cotton] = 1.8*ridge+.117*strands+.082*fuzz
    rough[cotton] = .83+.04*fuzz
    metal[cotton] = 0
    mat = mat_relief("Spun brass and cotton", colour, height, rough, metal)
    return {"objects": [vessel(i, 15, mat) for i in range(2)]}


def layout_lod1_uv0(objects):
    for i, obj in enumerate(sorted(objects, key=lambda o: min(v.co.z for v in o.data.vertices))):
        reduced = vessel(i, 12, obj.data.materials[0])
        obj.modifiers.clear()
        obj.data = reduced.data
        bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    base = wheel.envelope(col, [(0, 0), (31.2, 0), (39.9, 13), (41.13, 37),
                                (38.5, 49), (31, 57.5), (17.46, 61.05), (0, 61.05)])
    neck = wheel.envelope(col, [(0, 61.05), (16, 61.05), (16, 73.25), (0, 73.25)])
    top = wheel.envelope(col, [(0, 73.25), (11.7, 73.25), (11.32, 94), (9.7, 113.4), (0, 113.4)])
    return base + neck + top
