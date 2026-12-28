"""A three-panel camping windscreen in its open position. CC0 1.0."""

from math import cos, hypot, pi, sin

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief
from pipeline.turned_vessel import layout_uv0

PROP_META = {
    "id": "folding-stove-windscreen",
    "name_ja": "折り畳み式の風防",
    "name_en": "Folding Camp Stove Windscreen",
    "category": "outdoors",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["風防", "ウインドスクリーン", "風よけ", "コンロ", "焚き火", "キャンプ", "野外", "アウトドア",
             "camping", "windshield", "windscreen", "stove", "folding", "outdoors", "cooking"],
    "description_ja": "キャンプ用のコンロを三方から囲む風防。下端に半円形の通気口が並ぶ。",
    "description_en": "A three-panel camp stove windscreen with a row of arched vents. Static model in the open position.",
    "collider_mode": "compound",
    "studio_backdrop": (.274, .256, .221),
    "closeup_targets": [
        ("Ground and vent", (.024, .054, .006), (-.016, -.080, .018)),
        ("Pin and crimp", (.10469, .0522, .18), (-.034, -.060, .038)),
        ("Rolled top", (-.149, -.040, .182), (-.044, -.050, .013)),
        ("Knuckles", (-.10831, .0562, .062), (.044, -.068, .024)),
    ],
    "cross_sections": [("Bearing", "Z", .09), ("Hem", "X", .033)],
}

WINGS = (0, -1, 1)
WIDTH = (205, 120, 120)
U0 = (18, 450, 715)
SLOPE = 65*pi/180
C, S = cos(SLOPE), sin(SLOPE)
AXIS = 106.5
HALF = .8
# Alternating pivots let the left leaf fold behind the centre and
# the right in front of it. The 3.28 mm top channels clear one another.
OFFSET = 2.
TAB = 2.41
SHIFT = (124*S+HALF*C-3.5-OFFSET*C)/2
XSHIFT = -OFFSET*S
R = 12.5


def world(i, u, v, z):
    side = WINGS[i]
    if not side:
        return XSHIFT+u-102.5, SHIFT+v, z
    return side*(AXIS+(4+u)*C)+v*S, SHIFT-(4+u)*S+side*(v*C-OFFSET*(1-C)), z


def windows(i):
    return (30.5, 78.5, 126.5, 174.5) if i == 0 else (34., 86.)


def outline(i, high):
    width = WIDTH[i]
    p = [(2., 0.)]
    for x in windows(i):
        p.append((x-R-1, 0))
        n = 16 if high else 8
        for k in range(n+1):
            a = k*pi/n
            p.append((x-R*cos(a), .85+R*sin(a)))
        p.append((x+R+1, 0))

    def corner(u, v, angle):
        n = 3 if high else 2
        for k in range(n+1):
            t = (angle+k/n)*pi/2
            p.append((u+2*cos(t), v+2*sin(t)))

    def tabs(x, sign, spans):
        for a, b in spans:
            p.extend([(x, a), (x+sign*TAB, a), (x+sign*TAB, b), (x, b)])

    corner(width-2, 2, -1)
    if i == 0:
        tabs(width, 1, [(7, 59), (126, 179)])
    corner(width-2, 181.7, 0)
    corner(2, 181.7, 1)
    tabs(0, -1, [(179, 126), (59, 7)] if i == 0 else [(119.5, 65.5)])
    corner(2, 2, 2)
    return p[:-1]


def crimp():
    # Continuous steel channel gripping both faces of the aluminium sheet.
    return [(-1.64, 179.9), (-1.39, 179.55), (-.68, 179.55), (-.68, 183.53),
            (.68, 183.53), (.68, 179.55), (1.39, 179.55), (1.64, 179.9),
            (1.64, 183.55), (1.40, 184.33), (.81, 184.86), (.27, 185.),
            (-.27, 185.), (-.81, 184.86), (-1.40, 184.33), (-1.64, 183.55)]


def pivotal(x, r, z, n):
    y = SHIFT-OFFSET*x/AXIS
    return [(XSHIFT+x+r*cos(2*pi*i/n), y+r*sin(2*pi*i/n), z) for i in range(n)]


def geometry(mat, high):
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("Clay")

    def ring(pts):
        return [bm.verts.new(tuple(.001*c for c in p)) for p in pts]

    def face(pts, texels):
        poly = bm.faces.new(pts)
        for loop, (u, v) in zip(poly.loops, texels, strict=True):
            loop[uv].uv = (u/1024, v/1024)

    def contour(p, pos, cap, edge):
        front, back = [ring(pos(s, *q) for q in p) for s in (1, -1)]
        face(front, [cap(1, *q) for q in p])
        face(back[::-1], [cap(-1, *q) for q in p[::-1]])
        t = 0.
        for j, (x, y) in enumerate(p):
            k = (j+1) % len(p)
            u, v = p[k]
            end = t+hypot(x-u, y-v)
            face([front[j], back[j], back[k], front[k]],
                 [edge(t, 1), edge(t, -1), edge(end, -1), edge(end, 1)])
            t = end

    for i, width in enumerate(WIDTH):
        contour(outline(i, high), lambda s, u, z: world(i, u, -s*HALF, z),
                lambda s, u, z: (U0[i]+1.95*(u if s == 1 else width-u), 15+390*(s < 0)+1.95*z),
                lambda t, s: (16+t*(1.1 if i == 0 else 1.5), 786+i*19+s*2))

        contour(crimp(), lambda s, v, z: world(i, width-3 if s > 0 else 3, v, z),
                lambda s, v, z: (853+54*i+23*(s > 0)+s*v*2, 848+(z-179)*2),
                lambda t, s: (18+(width-6)*(1-s)*.84+(0, 358, 565)[i], 846+t*.87))

    n = 12 if high else 8
    for i, x in enumerate((-AXIS, AXIS)):
        def turned(profile, rect, closed):
            # For a bearing the cross section goes around the wall of the bore.
            rows = [ring(pivotal(x, r, z, 8 if r < 2 else n)) for r, z in profile]
            if closed:
                rows.append(rows[0])
                profile = profile+[profile[0]]
            arc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(profile, axis=0), axis=1))]
            for j, (a, b) in enumerate(zip(rows, rows[1:])):
                la, lb = len(a), len(b)
                ia = ib = 0
                while ia < la or ib < lb:
                    step_a, step_b = (ia+1)*lb, (ib+1)*la
                    path = [(a[ia % la], ia/la, j)]
                    if step_a <= step_b:
                        path.append((a[(ia+1) % la], (ia+1)/la, j))
                    if step_b <= step_a:
                        path.append((b[(ib+1) % lb], (ib+1)/lb, j+1))
                    path.append((b[ib % lb], ib/lb, j+1))
                    face([v for v, _, _ in path], [rect(f, arc[h]) for _, f, h in path])
                    ia += int(step_a <= step_b)
                    ib += int(step_b <= step_a)
            if not closed:
                for side in (-1, 1):
                    loop = rows[0] if side < 0 else rows[-1]
                    q = 805+84*i+40*(side > 0)
                    face(loop, [(q+12*cos(2*pi*k/n), 950+12*side*sin(2*pi*k/n)) for k in range(n)])

        for j, (a, b) in enumerate(((4, 62), (62.28, 122.72), (123, 181))):
            # The centre knuckle rotates around the fixed pin. Its leaf
            # stands on the table, with axial clearance to both end knuckles.
            if j == 1:
                # Even between facets, a turning bore clears the pin.
                bore = 1.606/cos(pi/8)
                profile = [(3.27, a), (3.5, a+.23), (3.5, b-.23),
                           (3.27, b), (bore, b), (bore, a)]
            else:
                profile = [(3.5, a), (3.5, b), (1.54, b), (1.54, a)]
            turned(profile, lambda f, t: (16+51*(3*i+j)+34*f, 887+t*.95), True)
        # The shaft is pressed into both fixed sleeves. Peened ends capture the leaves.
        turned([(2.25, 1.9), (2.85, 2.52), (2.85, 4.06), (1.563, 4.06),
                (1.563, 180.94), (2.85, 180.94), (2.85, 182.48), (2.25, 183.1)],
               lambda f, t: (336+t*2.28, 928+67*i-39*f), False)
    # Project each concave profile onto its own plane before tessellation.
    bm.normal_update()
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    assert all(f.calc_area() > 1.e-12 for f in bm.faces)
    assert all(e.is_manifold for e in bm.edges)
    assert sum(len(f.verts)-2 for f in bm.faces) <= 2000
    return new_mesh_object("Wind guard", bm, mat, auto_smooth_deg=53, weighted_normal=False)


def finish():
    y, x = np.mgrid[:1024, :1024]+.5
    rng = np.random.default_rng(7538)
    grain = rng.standard_normal(y.shape)
    cloud = np.sin(.012*x+.021*y)+np.cos(.033*x-.011*y)+.3*np.sin(.06*x+.01*y)
    satin = np.cos(2.75*y+.36*np.sin(x*.15)+.8*grain)
    steel = 1+.015*grain+.052*satin+.017*cloud
    colour = np.array([.539, .516, .468])*steel[..., None]
    relief = .017*satin+.009*grain
    rough = .302+.047*satin+.026*grain+.013*cloud
    metal = np.full_like(y, .945)
    hinge = (y > 876) & (x < 320)
    colour[hinge] *= [.54, .53, .51]
    rough[hinge] += .064

    # Wear follows the actual vents and the exposed edge of the baked enamel.
    base = np.array([.138, .151, .074])
    for i, u in enumerate(U0):
        for row in range(2):
            left, top = u-12, 4+390*row
            region = np.s_[top:top+382, left:left+int(1.95*WIDTH[i])+24]
            a, b = (x[region]-u)/1.95, (y[region]-top-11)/1.95
            d = np.minimum(np.minimum(a, WIDTH[i]-a), b)
            for hole in windows(i):
                d = np.minimum(d, np.hypot(a-hole, b-.85)-R)
            w, p, h = grain[region], satin[region], cloud[region]
            fade = np.exp(-np.maximum(b, 0)/17)
            rub = np.clip(.74-.87*d+.27*w+.15*h, 0, 1)
            scuff = np.clip((w-2.02)*.14, 0, .47)*np.exp(-np.maximum(d, 0)/7)
            wear = np.clip(.53*rub+scuff, 0, 1)
            pigment = 1+.023*w+.012*p+.021*h-.097*fade
            coat = base*pigment[..., None]
            colour[region] = coat+(colour[region]-coat)*wear[..., None]
            metal[region] = .36+.56*wear
            rough[region] = .418+.034*w+.013*h-.10*wear+.047*fade
            relief[region] = .026*w+.016*p-.13*wear
    return mat_relief("Olivine and nickel", colour, relief, rough, metal)


def build():
    return {"objects": [geometry(finish(), True)]}


def layout_lod1_uv0(objects):
    obj, = objects
    low = geometry(obj.data.materials[0], False)
    obj.data = low.data
    bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    parts = []

    def hull(pts):
        bm = bmesh.new()
        for p in pts:
            bm.verts.new(tuple(.001*x for x in p))
        bmesh.ops.convex_hull(bm, input=list(bm.verts))
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
        parts.append(new_mesh_object("Shield", bm, col=col, weighted_normal=False))

    for i, width in enumerate(WIDTH):
        a, b = -TAB, width+TAB*(i == 0)
        wall = [world(i, u, s*HALF, z) for s in (-1, 1) for u in (a, b)
                for z in (13.35, 183.7)]
        wall.extend(world(i, u, v, z) for u in (3., width-3.) for v, z in crimp())
        hull(wall)
        # Separate supports leave headroom inside each arched opening.
        holes = windows(i)
        for p, q in zip([None, *holes], [*holes, None]):
            points = []
            for k, edge in enumerate((p, q)):
                if edge is None:
                    points.append(((a if k == 0 else b), 13.35))
                    for j in (0, 2, 3, 4, 6):
                        u = 2-2*cos(j*pi/12)
                        points.append((width-u if k else u, 2-2*sin(j*pi/12)))
                else:
                    sign = -1 if k else 1
                    points.append((edge+sign*(R+1), 0))
                    for j in (0, 3, 6):
                        points.append((edge+sign*R*cos(j*pi/12), .85+R*sin(j*pi/12)))
            hull(world(i, u, v, z) for u, z in points for v in (-HALF, HALF))
    for x in (-AXIS, AXIS):
        y = SHIFT-OFFSET*x/AXIS
        hull((XSHIFT+x+3.5*cos(a)/cos(pi/16), y+3.5*sin(a)/cos(pi/16), z)
             for z in (1.9, 183.1) for a in ((k+.5)*pi/8 for k in range(16)))
    return parts
