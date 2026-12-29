"""A single turned maple ornament with a painted plum branch. CC0 1.0."""

from math import cos, pi, radians, sin, tau

import numpy as np

from pipeline import turned_vessel as wheel
from pipeline.craft_lib import make_lathe
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "turned-kokeshi",
    "name_ja": "梅の花のこけし",
    "name_en": "Plum Blossom Kokeshi",
    "category": "japanese",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["こけし", "木地", "民芸品", "置物", "木製", "人形", "梅", "花", "和室",
             "kokeshi", "doll", "wood", "ornament", "plum", "blossom", "japan", "maple"],
    "description_ja": "木目を生かしたこけし。胴に赤い梅の枝を描き、襟と裾に朱色の線を引いた。",
    "description_en": "A smiling wooden doll with a flowering plum branch, a vermilion collar and two rings around the base.",
    "collider_mode": "compound",
    "studio_backdrop": (.241, .296, .316),
    "closeup_targets": [
        ("Face", (0, -.026, .131), (.019, -.156, .007)),
        ("Neck", (-.014, -.011, .102), (-.069, -.064, -.012)),
        ("Plum", (0, -.016, .052), (.035, -.149, .009)),
        ("Ground", (.002, .016, .011), (.037, .119, -.021)),
    ],
    "cross_sections": [("Centre", "Y", 0), ("Collar", "X", .012)],
}

# Millimetres. The narrowed waist and undercut chin share a continuous
# centre, as they would on a lathe. The back is the paint atlas seam.
BODY = [
    (24.6, 0), (25.56, .4), (26, 1.47), (25.64, 4.3), (22.39, 16.4),
    (19.31, 30.5), (17.47, 44), (17, 55), (17.88, 70.5), (19.57, 83.8),
    (19.42, 90), (18.44, 95.1), (16.67, 98.8), (14.5, 102.35),
]
HEAD_ANGLES = (-54, -45, -36, -29, -23, -18, -13.5, -9, -4.5, 0, 4.5,
               9, 13.5, 18, 23, 29, 36, 43, 50, 57, 64, 72)
HEAD = [(33*cos(radians(a)), 132+33*sin(radians(a))) for a in HEAD_ANGLES]
PROFILE = BODY+HEAD+[(4.5, 165)]
CUTS = (len(BODY)-1,)
layout_uv0 = wheel.layout_uv0


def layout_lod1_uv0(objects):
    wheel.reduce_pot(objects, PROFILE, [16]*34+[8]*3, cuts=CUTS)


def build():
    arc, turn = wheel.band_coordinates(PROFILE, CUTS)
    lengths = wheel.distances(PROFILE)
    r, z = (np.interp(arc, lengths, col) for col in np.array(PROFILE).T)
    u = np.broadcast_to(turn*tau-pi, z.shape)
    x = r*np.sin(u)
    y = -r*np.cos(u)
    v, s = np.mgrid[.5:1024, .5:1024]/1024
    cap = v < .225
    end = np.where(s < .5, PROFILE[0][0], PROFILE[-1][0])
    x = np.where(cap, (s % .5-.25)*end/.1, x)
    y = np.where(cap, np.sign(s-.5)*(v-.115)*end/.1, y)
    # Use the same offset log on the end grain, face and body.
    pore = np.random.default_rng(7446).standard_normal(x.shape)
    grain = x+.034*z+.47*np.sin(.09*z+.2*y)+.24*np.sin(.24*x-.17*z)
    ring = np.hypot(grain+7, y+44+.04*z)
    late = (.5+.5*np.cos(2.46*ring+1.23*np.sin(.43*ring)+.11*grain))**4
    ray = np.sin(3.98*grain+.23*y)+np.cos(2.31*y+.3*grain+.145*z)
    figure = .055*np.sin(.44*ring)+.034*ray-.157*late+.032*pore
    base = np.where((z>102.35)[..., None], (.93, .64, .395), (.816, .433, .164))
    colour = base*(1+figure[..., None]*(.45, .78, 1.18))
    relief = .032*ray-.062*late+.019*pore
    rough = .376+.014*pore+.019*late

    def paint(d, pigment, sheen=.31):
        # Signed distance, positive inside the brush stroke.
        dv, du = np.gradient(d)
        width = np.clip(np.hypot(dv, du)*1.27, .32, 1.85)
        mask = np.clip(.5+d/width, 0, 1)
        coat = (1+.27*figure[..., None])*pigment
        colour[:] += (coat-colour)*mask[..., None]
        relief[:] += .042*mask
        rough[:] += (sheen+.012*pore-rough)*mask

    ink = (.019, .006, .004)
    branch = (.152, .033, .011)
    red = (.70, .028, .024)
    cinnabar = (.648, .021, .013)
    gold = (.996, .636, .152)
    front = np.abs(u)
    # A shallow wave across five tapering locks, with a curved opening
    # around each cheek. The hair continues to the nape and over the crown.
    curl = np.abs((x+4.6) % 9.2-4.6)/4.6
    fringe = 134.8+6.31*curl**1.42-.014*x*x+.84*np.cos(.21*x+.3)
    temple = .824+.00069*(z-129)**2+.013*np.sin(.41*z)
    hair = np.minimum(z-102.37, np.maximum(z-fringe, 23*(front-temple)))
    comb = .16*np.sin(92*u+.22*z)+.11*np.cos(163*u+.046*z)
    brown = (1+comb+.102*pore)[..., None]*(.033, .013, .009)
    paint(np.where(cap & (s>.5), 2., hair), brown, .286)
    # Red turned bands. The collar meets the hair below the chin.
    paint(np.maximum.reduce((1.03-abs(z-6.8), 1.19-abs(z-10.86), 3.03-abs(z-99.4))), cinnabar)

    def face(d):
        return np.minimum(d, 24*(1.02-front))

    blink = (abs(x)-12.45)/6.08
    lid = 125.9-3.06*blink**2+.37*blink
    paint(face(1.24*(1-blink**2)-abs(z-lid)), ink)
    blush = 1-((abs(x)-16.3)/3.65)**2-((z-116.1)/4.03)**2
    paint(face(.43*blush), (.968, .337, .176), .365)
    lip = 114.28+.138*x*x
    paint(face(1.46-.114*x*x-abs(z-lip)), (.582, .014, .009))

    def stem(q, knots, pigment):
        d = np.full_like(x, -100.)
        for (a, b, w), (c, e, h) in zip(knots, knots[1:]):
            along = np.clip(((q-a)*(c-a)+(z-b)*(e-b))/((c-a)**2+(e-b)**2), 0, 1)
            gap = np.hypot(q-a-along*(c-a), z-b-along*(e-b))
            d = np.maximum(d, w+along*(h-w)-gap)
        paint(d, pigment)

    def blossom(q, a, b, scale, angle, pigment):
        local = (abs(q-a)<scale+1) & (abs(z-b)<scale+1)
        dx, dy = q[local]-a, z[local]-b
        t = np.arctan2(dy, dx)-angle
        rho = np.hypot(dx, dy)
        da = (t+pi/5) % (tau/5)-pi/5
        petal = .451*scale-np.hypot(rho*np.cos(da)-.548*scale, rho*np.sin(da))
        st = (t+pi/10) % (pi/5)-pi/10
        dot = np.hypot(rho*np.cos(st)-.386*scale, rho*np.sin(st))
        spoke = np.maximum(.19-abs(rho*np.sin(st)), .107*scale-rho)
        pollen = np.maximum(.064*scale-dot, np.minimum(.36*scale-rho, spoke))
        for field, tone in ((petal, pigment), (pollen, gold)):
            opacity = np.clip(.5+3.3*field, 0, 1)
            colour[local] += (tone-colour[local])*opacity[:, None]
            rough[local] += (.29-rough[local])*opacity
            relief[local] += .081*opacity

    # Paint in arc length along the stock so the branch wraps around the
    # flared skirt. On the back use the other half of the circle as origin.
    q = u*19
    stem(q, [(-19, 15, .49), (-12, 23, 1.8), (-6, 41, 1.15),
             (-4, 54, .81), (6, 71, .68), (10, 77, .36)], branch)
    stem(q, [(-12, 23, 1.36), (1, 30, 1.01), (8, 38, .58)], branch)
    stem(q, [(-11, 26, .69), (-13, 36, .37)], branch)
    stem(q, [(-4, 55, .94), (13, 68, .72), (17, 78, .46), (21, 88, .24)], branch)
    stem(q, [(16, 76, .53), (15, 86, .28)], branch)
    for a, b, h in [(-13, 37, 1.48), (21, 88, 1.72), (14.8, 86, 1.26)]:
        paint(h-np.hypot(q-a, .71*(z-b)), red)
    blossom(q, 7.9, 37.7, 9.35, .18, cinnabar)
    blossom(q, -4.1, 57.1, 9.68, .49, (.578, .012, .019))
    blossom(q, 8.2, 78.6, 8.94, -.21, red)
    back = 19*((u % tau)-pi)
    stem(back, [(-3, 17, .49), (.6, 24, .56), (3, 27, .28)], branch)
    stem(back, [(-.74, 21, .41), (-3, 25, .38)], branch)
    paint(1.48-np.hypot(back-3.4, .74*(z-27.7)), red)
    paint(1.22-np.hypot(back+3.3, .81*(z-25.2)), cinnabar)
    # A smaller spray in the hair.
    q = 25*u
    stem(q, [(-32, 141, .25), (-18, 148, .63), (0, 155, .58),
             (16, 152, .42), (33, 144, .27)], (.537, .185, .048))
    for a, b in [(-31, 141.5), (-23, 144), (14, 152.8), (23, 147.9), (33, 144.6)]:
        paint(1.71-np.hypot(.814*(q-a), z-b), red)
    blossom(q, -15.3, 148.3, 5.86, .14, red)
    blossom(q, .6, 154.7, 7.18, .41, (.816, .045, .031))
    mat = mat_relief("Maple and plum", colour, relief, rough)
    counts = [28]*34+[14]*3
    assert len(counts) == len(PROFILE) and 2*sum(counts) <= 2000
    return {"objects": [wheel.throw("Plum doll", PROFILE, counts, mat, cuts=CUTS)]}


def build_colliders(col):
    # Separate convex sleeves meet at the waist, throat and equator.
    waist = (17.1, 55)
    neck = (14.6, 102.35)

    def ball(deg):
        return 33.57*cos(radians(deg)), 132+33.57*sin(radians(deg))

    bands = [
        [(24.7, 0), (25.75, .39), (26.12, 1.44), (25.78, 4.3), waist],
        [waist, (19.74, 83.8), (19.58, 90), (18.67, 95.1), (16.86, 98.8), neck],
        [neck, ball(-54), ball(-36), ball(-18), ball(0)],
        [ball(0), ball(18), ball(36), ball(54), ball(72), (4.65, 165)],
    ]
    return [make_lathe(f"Turn {i}", [(.001*r/cos(pi/20), .001*z) for r, z in band],
                       segments=20, close_bottom=True, close_top=True, col=col)
            for i, band in enumerate(bands)]
