"""Bamboo dipper with a hollow cup and a tapered handle. CC0 1.0."""

from itertools import pairwise
from math import atan2, cos, dist, hypot, pi, radians, sin, sqrt, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief
from pipeline.turned_vessel import layout_uv0

PROP_META = {
    "id": "bamboo-water-ladle",
    "name_ja": "竹のひしゃく",
    "name_en": "Bamboo Water Ladle",
    "category": "japanese",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["ひしゃく", "柄杓", "竹", "筒", "竹細工", "手水",
             "和風", "茶道", "神社", "水", "庭", "bamboo", "ladle", "dipper", "water", "japan", "hishaku", "tea", "garden"],
    "description_ja": "太い竹を筒状に切り出し、長い柄を差し込んだひしゃく。底には節が残る。",
    "description_en": "A bamboo dipper with a hollow cup, a raised node at the base and a long tapered handle fitted into the side.",
    "collider_mode": "compound",
    "studio_backdrop": (.344, .368, .384),
    "closeup_targets": [
        ("Socket", (-.071, 0, .063), (.066, -.063, .026)),
        ("Cup", (-.117, .012, .065), (.043, -.104, .208)),
        ("Tip", (.164, 0, .08), (.034, -.031, .018)),
        ("Node", (-.129, -.045, .008), (.025, -.072, .022)),
        ("Rim", (-.144, .04, .091), (.036, -.055, .042)),
    ],
    "cross_sections": [("Socket", "Y", 0), ("Wall", "X", -.118)],
}


# Millimetres. Keep the inner wall intact under the handle socket.
PROFILE = [(33, .7), (40, 0), (45.1, 0), (46, .65), (46.42, 6.5),
           (47.61, 7.62), (48, 8.55), (47.56, 9.51), (46.65, 10.36),
           (46.76, 47), (46.88, 55), (47, 63), (47.12, 71), (47.24, 79),
           (47.45, 91.12), (47.28, 91.76), (46.78, 92), (41.88, 92), (41.12, 91.21),
           (40.4, 16.2), (38.24, 14)]
STEPS = np.r_[0, np.cumsum([dist(a, b) for a, b in pairwise(PROFILE)])]
TILT = radians(4)
AXIS = (cos(TILT), 0, sin(TILT))
# Five mm of the 245 mm stem lie inside the socket. Stations on the
# shoulder follow the skin of the bamboo before the shank straightens.
STEM = [(10.32, 0), (9.22, .24), (8.45, .28), (8., 1.24),
        (8., 6.), (5.14, 231.), (5., 238.58), (4.62, 239.55), (3.71, 240.)]
OFFSET = (.001*(47+240*cos(TILT)+3.71*sin(TILT)-48))/2
ARM_U = [15, 19, 22, 26, 46, 969, 1000, 1004, 1008]


def sides(k):
    return 16 if k < 6 else 32


def handle(k, j):
    r, d = STEM[k]
    a = tau*j/sides(k) - 3*pi/4
    y, w = r*cos(a), r*sin(a)
    if k < 4:
        w /= cos(TILT)
        x = sqrt((47+.015*w)**2-y*y)+d
        return x, y, 63+w
    return 47+d*AXIS[0]-w*AXIS[2], y, 63+d*AXIS[2]+w*AXIS[0]


def dipper(mat, n):
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("Clay")

    def vert(x, y, z):
        return bm.verts.new((.001*x-OFFSET, .001*y, .001*z))

    def face(row):
        f = bm.faces.new([v for v, _, _ in row])
        for loop, (_, u, t) in zip(f.loops, row):
            loop[uv].uv = (u/1024, t/1024)

    def wall(u, s):
        return 512+990*u/tau, 440+566*s/STEPS[-1]

    # The interrupted grid around the shoulder has sixteen boundary
    # vertices, one for each spoke on the shank.
    half = n//2
    body = {}
    for k, (r, z) in enumerate(PROFILE):
        for j in range(-half, half):
            if (9 < k < 13 and abs(j) < 2) or (k == 11 and abs(j) > 2):
                continue
            a = tau*j/n
            body[j, k] = vert(r*cos(a), r*sin(a), z)

    def point(j, k):
        return body[-half if j == half else j, k], *wall(tau*j/n, STEPS[k])

    for k in range(len(PROFILE)-1):
        for j in range(-half, half):
            if 9 <= k < 13 and -2 <= j < 2:
                continue
            # Station 11 lies on the straight taper. Only the two edges
            # of the socket need vertices at this height.
            if k == 11:
                continue
            upper = 12 if k == 10 else k+1
            a, b = point(j, k), point(j+1, k)
            c, d = point(j+1, upper), point(j, upper)
            if k == 10 and j == -3:
                e = point(-2, 11)
                face([a, b, e])
                face([a, e, d])
                face([d, e, c])
            elif k == 10 and j == 2:
                e = point(2, 11)
                face([a, b, e])
                face([b, c, e])
                face([e, c, d])
            else:
                face([a, b, c, d])

    for k, sign, mid in [(0, -1, 136), (len(PROFILE)-1, 1, 399)]:
        r, z = PROFILE[k]
        hub = vert(0, 0, z)
        ring = [(body[j, k], mid+109*cos(tau*j/n), 126+109*sign*sin(tau*j/n))
                for j in range(-half, half)]
        for j in range(n):
            face([ring[j], ring[(j+sign) % n], (hub, mid, 126)])

    rim = ([point(j, 9) for j in range(-2, 2)] + [point(2, k) for k in range(9, 13)]
           + [point(j, 13) for j in range(2, -2, -1)] + [point(-2, k) for k in range(13, 9, -1)])
    rows = []
    for k in range(len(STEM)):
        ring = []
        for j in range(sides(k)):
            x, y, z = handle(k, j)
            ring.append((vert(x, y, z), *wall(atan2(y, x), STEPS[11]+(z-63)*hypot(1, .015))))
        rows.append(ring)
    for j in range(16):
        l = (j+1) % 16
        face([rim[j], rim[l], rows[0][l], rows[0][j]])

    def arm(k, j):
        count = sides(k)
        return rows[k][j % count][0], ARM_U[k], 414-j*158/count

    for k in range(len(rows)-1):
        for j in range(sides(k)):
            a, b = arm(k, j), arm(k, j+1)
            if sides(k) == sides(k+1):
                face([a, b, arm(k+1, j+1), arm(k+1, j)])
            else:
                e = arm(k+1, j*2+1)
                face([a, b, e])
                face([b, arm(k+1, j*2+2), e])
                face([a, e, arm(k+1, j*2)])
    centre = vert(47+240*AXIS[0], 0, 63+240*AXIS[2])
    end = [(p[0], 640+47*cos(tau*j/32), 126+47*sin(tau*j/32)) for j, p in enumerate(rows[-1])]
    for j in range(32):
        face([end[j], end[(j+1) % 32], (centre, 640, 126)])
    return new_mesh_object("Dipper", bm, mat, auto_smooth_deg=51, weighted_normal=False)


def straw():
    rng = np.random.default_rng(3218)
    v, u = np.mgrid[:1024, :1024]+.5
    d = (v-440)*STEPS[-1]/566
    a = (u-512)*tau/990
    z = np.interp(d, STEPS, np.array(PROFILE)[:, 1])
    inside = d > STEPS[17]
    stem = (v < 427) & (v > 245)
    angle = np.where(stem, (414-v)*tau/158, a)
    run = np.where(stem, (u-15)*.242, z)
    lane = angle+.003*np.sin(.17*run+4*angle)+.002*np.sin(.48*run-12*angle)
    phase = np.where(stem, 27, 126)*lane+1.55*np.cos(np.where(stem, 6, 27)*angle)
    bright = np.sin(phase)
    bundles = np.sin(np.where(stem, 11, 52)*lane+np.cos(8*angle))
    pores = ((1+np.cos(phase*2+.8*np.sin(phase)))*.5)**5
    speck = rng.normal(0, 1, u.shape)
    grain = 1+.05*bright+.060*bundles-.125*pores+.023*speck
    cream = np.clip((d-STEPS[16]+.8)/1.2, 0, 1)*.42 + inside*.20
    skin = np.array([.638, .361, .12])+cream[..., None]*np.array([.172, .193, .172])
    colour = skin*grain[..., None]
    height = .056*bright-.176*pores+.027*speck
    rough = .395+.062*pores+.080*inside+.014*speck
    # The raised node retains a dark ring and a scatter of brown flecks.
    band = z-8.54+.32*np.sin(9*a)+.14*np.cos(36*a)+.10*speck
    stain = np.exp(-abs(band)*.84)*.55 + .21*(band < 0)
    stain += .28*np.maximum(0, bundles)*np.exp(-.2*(band+1)**2)
    stain = np.where((d < STEPS[10]) & ~stem, stain, 0)
    colour *= (1-stain[..., None]*np.array([.92, 1.05, 1.17]))
    height -= .33*stain
    rough += .064*stain
    # Arc length along the shoulder and stem, followed by the end grain.
    depth = np.interp(u, ARM_U, [0, 1.13, 1.91, 3., 7.8, 232.8, 240.4, 241.5, 242.54])
    lip = np.exp(-((depth-1.7)/.75)**2)
    cane = (.98-.68*lip+.055*np.sin(4*angle))*grain
    colour[stem] = cane[stem, None]*np.array([.683, .405, .155])
    height[stem] -= .18*lip[stem]
    # Solid transverse cuts show short fibres rather than long stripes.
    for mid, scale, shade in [(136, 109, .81), (399, 109, 1.0), (640, 47, 1.02)]:
        mask = (v < 246) & (abs(u-mid) < scale+11)
        r = np.hypot((u[mask]-mid)/scale, (v[mask]-126)/scale)
        fleck = np.maximum(0, speck[mask]-1.15)
        flat = (1-.091*fleck+.019*speck[mask]+.028*np.sin(25*r))*shade
        colour[mask] = flat[:, None]*np.array([.692, .443, .196])
        height[mask] = -.114*fleck
        rough[mask] = .529
    return mat_relief("Bamboo", colour, height, rough)


def build():
    return {"objects": [dipper(straw(), 40)]}


def layout_lod1_uv0(objects):
    obj, = objects
    low = dipper(obj.data.materials[0], 28)
    obj.data = low.data
    bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    # Short wall prisms preserve the open bowl. The handle hull follows
    # the tilt and all the stations from the shoulder to the rounded end.
    parts = []

    def add(name, points):
        bm = bmesh.new()
        for x, y, z in points:
            bm.verts.new((x*.001-OFFSET, y*.001, z*.001))
        bmesh.ops.convex_hull(bm, input=list(bm.verts))
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
        parts.append(new_mesh_object(name, bm, col=col, weighted_normal=False))

    def corner(i, radius, z):
        a = (i-.5)*tau/16
        return (radius*cos(a), radius*sin(a), z)

    add("Base", [corner(j, r/cos(pi/16), z) for r, z in [(45.8, 0), (48, 6), (48, 14)] for j in range(16)])
    for i in range(16):
        add("Wall", [corner(j, r, z) for j in (i, i+1)
                     for z in (14, 92) for r in (39.8, 47.45/cos(pi/16))])
    add("Stem", [handle(k, j) for k in range(len(STEM)) for j in range(sides(k))])
    return parts
