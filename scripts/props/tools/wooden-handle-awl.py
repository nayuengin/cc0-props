"""Pear-shaped walnut scratch awl with a socketed steel needle. CC0 1.0."""

from math import tau

import numpy as np

from pipeline import turned_vessel as wheel
from pipeline.craft_lib import make_lathe
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "wooden-handle-awl",
    "name_ja": "クルミ材の柄の目打ち",
    "name_en": "Walnut Handled Awl",
    "category": "tools",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["目打ち", "千枚通し", "革細工", "レザークラフト", "裁縫", "工具",
             "木製", "真鍮", "awl", "leather", "punch", "sewing", "walnut", "steel"],
    "description_ja": "革に穴を開ける目打ち。手のひらに収まる洋梨形の木の柄に、真鍮の口金と、先の細い鋼の針を合わせた。",
    "description_en": "A leatherworking awl with a pear-shaped walnut handle, a brass ferrule and a finely tapered steel point.",
    "collider_mode": "compound",
    "studio_backdrop": (.338, .356, .375),
    "closeup_targets": [
        ("Ferrule", (.001, -.005, .071), (.014, -.032, .006)),
        ("Grain", (0, -.017, .021), (.016, -.038, .006)),
        ("Point", (0, 0, .134), (.006, -.026, .014)),
        ("Socket", (.002, -.004, .081), (.014, -.015, .016)),
    ],
    "cross_sections": [("Tang", "Y", 0), ("Socket", "Z", .075)],
}


# A 4.19 mm land and the rim of the bore register the tang. The ferrule
# seats on the annular shoulder, with clearance for the tenon inside.
GRIP = [
    (11.8, 0), (12.59, 0.29), (13.63, 1.56), (15.42, 5.05), (16.98, 9.65),
    (17.95, 14.01), (18.5, 21.65), (18.26, 27.05), (17.46, 32.32), (16.09, 37.58),
    (13.87, 43.18), (10.66, 50.32), (8.57, 56.72), (7.35, 62.25), (6.96, 67.21),
    (6.83, 70.72), (6.55, 71), (5.57, 71), (5.39, 71.19), (5.19, 76.36),
    (4.98, 76.65), (2.83, 76.65), (2.43, 76.24), (2.43, 55.25), (2.2, 54.68),
]
NEEDLE = [
    (2.21, 55.22), (2.43, 56.07), (2.43, 60.26), (2.36, 67.46), (2.43, 76.24),
    (2.65, 76.94), (5.39, 76.94), (5.49, 76.46), (5.64, 71.18), (5.86, 71),
    (6.55, 71), (7.11, 71.29), (6.73, 78.71), (6.42, 79.73), (5.82, 80.57),
    (5.08, 81), (2.72, 81), (2.4, 81.32), (1.66, 112.23), (1.13, 124.42),
    (0.48, 133.37), (0.165, 136.18), (0.055, 137),
]
layout_uv0 = wheel.layout_uv0


def turn(i, material, low=False):
    n = 14
    if i:
        rings = [n]*23 if low else [n]*10+[n*2]*6+[n]*7
        obj = wheel.throw("Ferrule and point", NEEDLE, rings, material, cuts=(17,))
        # End the ferrule bevel at the start of the long steel taper.
        mesh = obj.data
        for edge in mesh.edges:
            if all(abs(mesh.vertices[v].co.z-.08132) < 1e-7 for v in edge.vertices):
                edge.use_edge_sharp = True
        mesh.update()
    else:
        # The shoulder that carries the tool on its side keeps all its
        # contact vertices in both meshes.
        rings = [2*n]*11+[n]*14 if low else [2*n]*17+[n]*8
        obj = wheel.throw("Hollow grip", GRIP, rings, material)
    for pt in obj.data.uv_layers["Clay"].data:
        u, v = pt.uv
        if v < .225:
            v = v*.5+.046875
        elif i:
            u = u*1.58 if u < .5 else .79+.42*(u-.5)
        pt.uv = ((i+u)*.5, v)
    return obj


def material_maps(i):
    v, u = np.mgrid[.5:1024, .5:512]
    v, u = v/1024, u/512
    profile = (GRIP, NEEDLE)[i]
    steps = wheel.distances(profile)
    caps = v < .19
    if i:
        point = u > .79
        turn = (np.where(point, (u-.79)/.42, u/1.58)-.015625)/.46875
        low = np.where(point, steps[17], 0)
        high = np.where(point, steps[-1], steps[17])
        arc = low+(high-low)*(v-.245)/.74
    else:
        turn = (u-.015625)/.96875
        arc = steps[-1]*(v-.245)/.74
    arc = np.where(caps, np.where(u < .5, 0, steps[-1]), arc)
    radii, levels = np.array(profile).T
    z = np.interp(arc, steps, levels)
    fine = np.random.default_rng(234+i).standard_normal(v.shape)
    if i:
        brass = (arc > steps[5]) & (arc < steps[16]+.032)
        polish = .45*np.sin(z*26)+.39*np.cos(z*41)+.36*np.sin(20*turn*tau)
        grain = .039*fine+.034*polish
        metal = np.where(brass[..., None], (.781, .445, .159), (.531, .555, .607))
        return (metal*(1+grain[..., None]), grain*1.42,
                .251+.071*brass+grain*.64, .957+0*z)
    radius = np.interp(arc, steps, radii)
    x = np.where(caps, (u % .5-.25)*radius/.1, -radius*np.sin(tau*turn))
    y = np.where(caps, 2*np.sign(u-.5)*(v-.104375)*radius/.1, radius*np.cos(tau*turn))
    growth = np.hypot(x+8+.046*z, y+23+1.08*np.sin(.119*z+.31*x))
    phase = growth*3.22+.72*np.sin(growth*1.24)+.42*np.sin(.21*z+x)
    stem = .48*np.sin(4.33*x+.225*z)+.25*np.sin(6.6*y-.147*z)+.27*np.cos(6*x+4*y)
    tint = .141*stem+.122*np.cos(phase)-.236*(.5+.5*np.sin(phase))**5+.077*fine
    walnut = (1+tint[..., None])*(.219, .062, .021)
    return walnut, .128*stem+.064*fine, .348+.042*fine+.047*stem, np.zeros_like(z)


def build():
    maps = [np.concatenate(pieces, axis=1) for pieces in zip(material_maps(0), material_maps(1))]
    mat = mat_relief("Walnut and polished steel", *maps)
    return {"objects": [turn(i, mat) for i in range(2)]}


def layout_lod1_uv0(objects):
    for i, obj in enumerate(sorted(objects, key=lambda o: min(v.co.z for v in o.data.vertices))):
        low = turn(i, obj.data.materials[0], low=True)
        obj.modifiers.clear()
        obj.data = low.data
        wheel.bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    # Match the side-bearing shoulder and the end of the needle at any
    # roll angle. The needle profile starts on +Y just like the visible mesh.
    sections = [
        (16, [(12.1, 0), (12.89, .29), (13.96, 1.56), (16.03, 5.05),
              (17.56, 9.65), (18.54, 14.01)]),
        (28, [(18.54, 14.01), *GRIP[6:9]]),
        (28, [*GRIP[8:11], (10.95, 50.32)]),
        (16, [(10.95, 50.32), (7.54, 62.25)]),
        (16, [(7.54, 62.25), (7.28, 71.29), (6.92, 78.71), (6.59, 79.73),
              (5.98, 80.57), (5.22, 81)]),
        (14, [(2.81, 81), (1.77, 112.23), (1.25, 124.42), (.56, 133.37), NEEDLE[-1]]),
    ]
    return [make_lathe(f"Hull {i}", [(r*.001, z*.001) for r, z in profile],
                       segments=n, rotation=(0, 0, tau/4 if n == 14 else 0),
                       close_bottom=True, close_top=True, col=col)
            for i, (n, profile) in enumerate(sections)]
