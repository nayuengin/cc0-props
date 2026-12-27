"""Aqua glazed stoneware bath salt pot with a bamboo lid. CC0 1.0."""

import numpy as np

from pipeline import turned_vessel as wheel
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "bath-salts-jar",
    "name_ja": "貝殻模様のバスソルト容器",
    "name_en": "Seashell Bath Salt Jar",
    "category": "wellness",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["風呂", "バスソルト", "保存容器", "蓋", "陶器", "竹",
             "貝", "bath", "salts", "jar", "spa", "bamboo", "stoneware", "shell"],
    "description_ja": "淡い青緑の陶器に竹のふたを合わせたバスソルト用の広口容器。正面の貝殻と細い波模様がアクセントになっている。",
    "description_en": "A seafoam ceramic jar with a bamboo lid, a fine wave and a raised scallop emblem.",
    "collider_mode": "grounded_convex",
    "studio_backdrop": (.278, .269, .234),
    "closeup_targets": [
        ("Scallop", (0, -.044, .059), (.01, -.082, .007)),
        ("Lid rim", (.008, -.039, .087), (.049, -.062, .023)),
        ("Foot", (-.009, -.036, .004), (-.027, -.073, .007)),
    ],
    "cross_sections": [("Lid", "X", 0), ("Plinth", "Y", -.026)],
}

# Removable stepped stopper. Seat bears on the lip, while the locating plug
# extends 8.25 mm into the mouth with 1.15 mm nominal radial clearance.
PROFILE = [
    (29, 2), (35, 1.75), (36.3, 0), (37.5, 0), (38, 3.8),
    (41, 5.42), (43.1, 6.9), (44.5, 9), (45, 11.6), (45, 76),
    (44.5, 78.4), (43.1, 80.5), (40.8, 82.07), (38.3, 83.17), (38.3, 85.05),
    (34.3, 85.05), (34.3, 80.5), (39.5, 77.2), (40.3, 74), (40.3, 13),
    (38.9, 9), (35.4, 6.9), (29, 6.9),
]
LID = [
    (31.55, 76.8), (33.15, 78.3), (33.15, 85.05), (39.8, 85.05), (40.5, 85.95),
    (40.5, 104.3), (39.9, 105.43), (38.8, 106),
]
layout_uv0 = wheel.layout_uv0


def part(i, n, material):
    if i:
        obj = wheel.throw("Bamboo", LID, [n]*3+[2*n]*5, material)
    else:
        obj = wheel.throw("Stoneware", PROFILE, [n]+[2*n]*14+[n]*8, material)
    for point in obj.data.uv_layers["Clay"].data:
        u, v = point.uv
        if v < .225:
            chart = i*2+int(u > .5)
            center = (.109375, .328125, .55078, .83203)[chart]
            scale = (1, 1, 1.07, 1.39)[chart]
            point.uv = (center+(u-(.25 if u < .5 else .75))*scale,
                        .15+(v-.115)*scale)
        else:
            point.uv.y = (.85 if i else .311)+(v-.245)*(.136 if i else .513)/.74
    return obj


def build():
    v, u = np.mgrid[.5:1024, .5:1024]/1024
    _, _, a, noise = wheel.fields(PROFILE, 1574)
    steps = wheel.distances(PROFILE)
    arc = (v-.311)*steps[-1]/.513
    z = np.interp(arc, steps, np.array(PROFILE)[:, 1])
    lid = (v > .837) | ((v < .302) & (u > .4375))
    stipple = noise(403, 566)
    tide = noise(12, 35)
    iron = np.clip((noise(129, 315)-1.93)*3, 0, 1)
    glaze = (.357, .639, .587)*(1+.015*tide+.02*stipple-.66*iron)[..., None]
    # Bilateral, fluted scallop. The hinge is narrower than the fan.
    x, y = a*45, z-49
    alpha = np.arctan2(x, y)
    rays = .5+.5*np.cos(28*alpha)
    rim = 18+.91*rays-np.hypot(x, y)
    shell = np.clip(np.minimum.reduce([rim, 21*(.896-abs(alpha)), y-2])+.5, 0, 1)
    line = np.clip(2.02-abs(z-40-3.55*np.sin(2*a-.74)), 0, 1)
    shell *= arc < steps[13]
    line *= arc < steps[13]
    stamp = np.maximum(shell, line)
    ink = (.019, .157, .16)*(.99+.2*shell*rays+.052*tide)[..., None]
    glaze = glaze+(ink-glaze)*stamp[..., None]
    cap = v < .302
    # Follow each bamboo stave straight across the top and down its edge.
    endgrain = np.where(u < .67, (u-.55078)*31.55/1.07, (u-.83203)*38.8/1.39)
    radius = np.interp((v-.85)*wheel.distances(LID)[-1]/.136,
                       wheel.distances(LID), np.array(LID)[:, 0])
    phase = np.where(cap, endgrain*10.24, radius*np.sin(a))
    grain = .58*np.cos(2.9*phase+.31*tide)+.25*np.cos(5.3*phase)+.33*noise(22, 288)
    slats = np.sin(np.floor(phase/6.45)*11.03)
    bamboo = (.604, .329, .115)*(1+.115*grain+.061*slats+.029*stipple)[..., None]
    colour = np.where(lid[..., None], bamboo, glaze)
    relief = np.where(lid, .149*grain, .56*shell*(.44+.56*rays)+.042*line)+.018*stipple
    rough = np.where(lid, .429+.036*grain, .216+.012*tide+.031*iron)+.009*stipple
    mat = mat_relief("Seafoam and bamboo", colour, relief, rough)
    return {"objects": [part(i, 20, mat) for i in range(2)]}


def layout_lod1_uv0(objects):
    for i, obj in enumerate(sorted(objects, key=lambda o: min(v.co.z for v in o.data.vertices))):
        low = part(i, 14, obj.data.materials[0])
        obj.data = low.data
        wheel.bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    return wheel.envelope(col, [(0, 0), (38.6, 0), (44, 5.9), (45.7, 10), (45.7, 78), (41.5, 106), (0, 106)])
