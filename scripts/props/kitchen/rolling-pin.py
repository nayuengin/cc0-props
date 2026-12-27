"""One-piece maple rolling pin with beaded grips. CC0 1.0."""

from math import cos, pi, tau

import bpy
import numpy as np
from mathutils import Matrix

from pipeline import turned_vessel as wheel
from pipeline.craft_lib import make_lathe
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "rolling-pin",
    "name_ja": "カエデのめん棒",
    "name_en": "Maple Rolling Pin",
    "category": "kitchen",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["めん棒", "麺棒", "パン作り", "生地", "菓子作り", "木製",
             "調理器具", "カエデ", "rolling", "pin", "dough", "kitchen", "baker", "maple", "pastry"],
    "description_ja": "一本のカエデ材から持ち手まで削り出しためん棒。両端に丸みを持たせ、小さな節を残している。",
    "description_en": "Turned from a single piece of maple, with a smooth barrel and a rounded bead at the end of each grip.",
    "collider_mode": "compound",
    "studio_backdrop": (.239, .276, .308),
    "closeup_targets": [
        ("Bead", (.171, -.01, .028), (.041, -.058, .032)),
        ("Shoulder", (.112, -.015, .041), (.055, -.059, .047)),
        ("Maple", (.013, -.02, .047), (.011, -.062, .067)),
        ("Counter", (-.092, -.003, 0.), (-.027, -.06, -.046)),
    ],
    "cross_sections": [("Axis", "Y", 0), ("Contact", "X", .038)],
}


# One billet, mirrored about the middle of the rolling surface. Coordinates
# are (radius, distance along the stock) in millimetres.
END = [
    (3.25, 0), (4.465, .311), (5.633, .73), (6.741, 1.254),
    (7.775, 1.875), (8.725, 2.587), (9.577, 3.381), (10.324, 4.248),
    (10.955, 5.178), (11.463, 6.161), (11.844, 7.183), (12.091, 8.235),
    (12.203, 9.303), (12.178, 10.374), (12.016, 11.438), (11.719, 12.48),
    (11.42, 13.18),
    (13.09, 17.27), (13.68, 22.94), (13.52, 30.69), (12.43, 40.27),
    (10.27, 52.76), (9.79, 58.41), (10.61, 63.19), (13.38, 68.85),
    (17.65, 72.29), (25.16, 75.16), (27.18, 76.62), (28, 79),
]
PROFILE = END+[(r, 368-x) for r, x in reversed(END)]
CUTS = (len(END)-1, len(END))
layout_uv0 = wheel.layout_uv0


def roll(mat, low=False):
    # Thin the meridians along the grip, preserving the stock that rolls.
    end = END[:2]+END[2:16:2]+END[16:] if low else END
    profile = end+[(r, 368-x) for r, x in reversed(end)]
    count = [8, 8]+[16]*(len(end)-5)+[32]*3
    cuts = (len(end)-1, len(end))
    obj = wheel.throw("Carved pin", profile, count+count[::-1], mat, cuts=cuts)
    return place(obj)


def place(obj):
    # Both render meshes and the collision barrel share the same 32 facets,
    # including the phase that rests a whole face flat on the counter.
    angle = pi/32
    obj.data.transform(Matrix.Translation((-.184, 0., .028)) @
                       Matrix.Rotation(pi/2, 4, 'Y') @
                       Matrix.Diagonal((1/cos(angle), 1/cos(angle), 1., 1.)) @
                       Matrix.Rotation(angle, 4, 'Z'))
    for v in obj.data.vertices:
        if abs(v.co.z) < 1e-7:
            v.co.z = 0.
    obj.data.update()
    return obj


def build():
    # Sample a single off-axis log through all three UV charts, including
    # the end grain and the rising shoulders below the barrel.
    steps = wheel.distances(PROFILE)
    arc, turn = wheel.band_coordinates(PROFILE, CUTS)
    radii, axis = np.array(PROFILE).T
    r, x = np.interp(arc, steps, radii), np.interp(arc, steps, axis)
    y, z = -r*np.sin(tau*turn), r*np.cos(tau*turn)
    v, u = np.mgrid[.5:1024, .5:1024]/1024
    caps = v < .225
    y = np.where(caps, (u % .5-.25)*END[0][0]/.1, y)
    z = np.where(caps, np.sign(u-.5)*(v-.115)*END[0][0]/.1, z)

    ray = y+.035*x+1.03*np.sin(z*.29+x*.046)+.43*np.cos(y*.7-x*.2)
    depth = z-52+.014*x+.32*np.sin(.053*x+ray*.23)
    growth = np.hypot(ray-6, depth)
    phase = growth*2.36+1.39*np.sin(.53*growth)+.18*np.sin(ray*.8+.13*x)
    latewood = (.5+.5*np.cos(phase))**4
    rays = np.sin(3.1*ray+.067*x+depth)+np.cos(4*depth-.118*x-ray*.55)
    dust = np.random.default_rng(652).standard_normal(x.shape)
    variation = .045*np.sin(growth*.39)+.023*rays-.173*latewood+.026*dust
    colour = (1+variation[..., None]*(.55, .95, 1.27))*(.82, .522, .264)
    burnish = .068*np.clip((68-np.minimum(x, 368-x))*.056, 0, 1)
    material = mat_relief("Oiled maple", colour, .043*rays-.136*latewood+.045*dust,
                          .417+.024*dust+.026*latewood-burnish)
    return {"objects": [roll(material)]}


def layout_lod1_uv0(objects):
    obj, = objects
    low = roll(obj.data.materials[0], low=True)
    obj.data = low.data
    bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    handle = [(4.8, 0), (9.26, 2.6), (12.69, 6.71), (14.07, 20),
              (13.91, 32), (10.13, 58.41)]
    neck = [handle[-1], END[-4]]
    shoulder = END[-4:-1]
    barrel = END[-2:]

    def mirror(section):
        return [(r, 368-x) for r, x in reversed(section)]

    # Keep every convex part below 255 triangles. Split at the shoulder
    # rings so the support function stays identical over a full turn.
    zones = [handle, neck, shoulder, barrel+mirror(barrel),
             mirror(shoulder), mirror(neck), mirror(handle)]
    parts = []
    for i, (zone, count) in enumerate(zip(zones, (16, 16, 32, 32, 32, 16, 16), strict=True)):
        rz = [(.001*r, .001*x) for r, x in zone]
        mesh = make_lathe(f"Section {i}", rz, segments=count, close_bottom=True,
                          close_top=True, col=col)
        parts.append(place(mesh))
    return parts
