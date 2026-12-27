"""Bench-resting plumb bob with a knot seat and steel point. CC0 1.0."""

from math import atan, cos, pi, sin, tau

import bmesh
import numpy as np
from mathutils import Matrix

from pipeline import turned_vessel as wheel
from pipeline.craft_lib import make_lathe
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "brass-plumb-bob",
    "name_ja": "真鍮の下げ振り",
    "name_en": "Brass Plumb Bob",
    "category": "tools",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["下げ振り", "下げ振り錘", "垂直", "墨出し", "測量", "真鍮",
             "工具", "plumb", "bob", "brass", "carpentry", "survey", "weight"],
    "description_ja": "垂直を確かめるためにひもの先につるすおもり。真鍮の本体に、鋼の先端と、滑り止めを刻んだキャップが付いている。ひもは付属しない。",
    "description_en": "A brass plumb bob with a steel point and a knurled cap drilled for a line. Shown resting on its side without a cord.",
    "collider_mode": "compound",
    "studio_backdrop": (.229, .267, .305),
    "closeup_targets": [
        ("Tip", (-.037, -.001, .005), (-.016, -.029, .012)),
        ("Knurl", (.033, -.007, .02), (.017, -.025, .014)),
        ("Cord hole", (.04, 0, .019), (.024, -.009, .008)),
        ("Shoulder", (.015, -.005, .001), (.012, -.025, -.007)),
    ],
    "cross_sections": [("Knot seat", "Y", 0), ("Support", "X", .014)],
}


# On a bench the trimmed tip is lifted clear. The barrel and shoulder
# have short lands on the same tangent of slope 0.16.
BODY = [
    (0.28, 0), (0.52, 0.57), (1.46, 3.41), (3.21, 9.33), (3.39, 9.63),
    (7.5, 22.4), (11.8, 34.84), (12.9976, 39.3), (13.3176, 41.3), (13.88, 46),
    (14.04, 50.89), (13.92, 52.2), (14.71, 52.68), (15.17, 53.42), (15.4136, 54.4),
    (15.5, 54.94), (15.21, 55.85), (14.56, 56.66), (13.82, 56.88), (13.06, 60.6),
    (11.01, 63.94), (8.32, 65.95), (5.47, 66.55), (4.26, 66.55), (4.26, 59.45),
    (3.98, 58.94),
]
CAP = [
    # A seated flange and a 4.45 mm spigot hold the hollow cap.
    (4.08, 61.56), (4.26, 62.1), (4.26, 66.55), (5.66, 66.55), (5.96, 66.83),
    (6, 69.95), (6.74, 70.14), (7.12, 70.59), (7.12, 81.36), (6.54, 82),
    (3.45, 82), (1.75, 82), (1.44, 81.63), (1.44, 73.33), (2.56, 72.38),
    (2.56, 61.56), (4.08, 61.56),
]
TILT = atan(.16)
SHIFT = .0005*(82*cos(TILT)+(6.54-.28)*sin(TILT))
RISE = .001*cos(TILT)*(15.5-.16*54.94)
layout_uv0 = wheel.layout_uv0


def rest(obj, n):
    a = pi/n
    obj.data.transform(Matrix.Translation((-SHIFT, 0., RISE)) @
                       Matrix.Rotation(pi/2-TILT, 4, 'Y') @
                       Matrix.Diagonal((1/cos(a), 1/cos(a), 1., 1.)) @
                       Matrix.Rotation(a, 4, 'Z'))
    for v in obj.data.vertices:
        if abs(v.co.z) < .0000001:
            v.co.z = 0.
    obj.data.update()
    return obj


def form(i, material, low=False):
    if i:
        sides = [12]*3+[24]*13+[12] if low else 24
        obj = wheel.throw("Cord seat", CAP, sides, material)
        # The cord passes through the crown and bears on a knot ledge.
        bm = bmesh.new()
        bm.from_mesh(obj.data)
        poles = [v for v in bm.verts if v.co.xy.length < 1e-7]
        assert len(poles) == 2
        bmesh.ops.delete(bm, geom=poles, context="VERTS")
        bmesh.ops.remove_doubles(bm, verts=list(bm.verts), dist=1e-7)
        assert all(edge.is_manifold for edge in bm.edges)
        bm.to_mesh(obj.data)
        bm.free()
    else:
        sides = [12]*6+[24]*17+[12]*3 if low else [12]*3+[24]*23
        obj = wheel.throw("Plummet", BODY, sides, material)
    for pt in obj.data.uv_layers["Clay"].data:
        u, v = pt.uv
        if v < .225:
            v = .5*v+.056
        pt.uv = (.5+.5*u if i else .035+.43*u), v
    return rest(obj, 24)


def finish(i, profile):
    v, u = np.mgrid[.5:1024, .5:512]
    v, u = v/1024, u/512
    if not i:
        u = (u-.07)/.86
    angle = tau*(u-.015625)/.96875
    steps = wheel.distances(profile)
    arc = (v-.245)*steps[-1]/.74
    arc = np.where(v < .19, np.where(u < .5, 0., steps[-1]), arc)
    z = np.interp(arc, steps, np.array(profile)[:, 1])
    grain = np.random.default_rng(502+i).standard_normal(z.shape)
    steel = np.zeros_like(arc) if i else np.clip((9.52-z)*4+.5, 0, 1)
    turn = arc/steps[-1]*tau
    lathe = .75*np.sin(219*turn)+.25*np.cos(277*turn+2*angle)
    ridges = np.zeros_like(z)
    if i:
        grip = np.clip(2.29*np.minimum(z-71.09, 81.06-z), 0, 1)*(arc < steps[9])
        left = (.5+.5*np.sin(26*angle+z*3.91))**2
        right = (.5+.5*np.sin(26*angle-z*3.91))**2
        ridges = grip*(1-left)*(1-right)
    shade = .953+.031*lathe+.037*grain+.078*ridges
    base = np.array((.798, .487, .166))
    pigment = base+((.391, .417, .428)-base)*steel[..., None]
    colour = pigment*shade[..., None]
    return (colour, .048*lathe+.032*grain+1.57*ridges,
            .31+.027*grain+.035*lathe-.066*ridges+.031*steel, .963+0*z)


def build():
    maps = [np.concatenate(pair, axis=1) for pair in zip(finish(0, BODY), finish(1, CAP))]
    mat = mat_relief("Machined brass and steel", *maps)
    return {"objects": [form(i, mat) for i in range(2)]}


def layout_lod1_uv0(objects):
    parts = sorted(objects, key=lambda o: min(v.co.x for v in o.data.vertices))
    for i, part in enumerate(parts):
        low = form(i, part.data.materials[0], low=True)
        part.modifiers.clear()
        part.data = low.data
        wheel.bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    # The two lands sit on one tangent at every roll angle. Using the
    # same clocking as the shell keeps them seated throughout a turn.
    sections = [
        [BODY[0], (.532, .57), BODY[6], BODY[7], BODY[15]],
        [BODY[15], BODY[16], BODY[19]],
        [BODY[19], BODY[20], BODY[21], (5.66, 66.55)],
        [CAP[3], CAP[4], CAP[7], CAP[8], CAP[9]],
    ]
    return [rest(make_lathe(f"Envelope {i}", [(r*.001, z*.001) for r, z in profile],
                            segments=24, close_bottom=True, close_top=True, col=col), 24)
            for i, profile in enumerate(sections)]
