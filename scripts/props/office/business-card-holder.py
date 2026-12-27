"""Card stand folded from a single sheet of anodised aluminium. CC0 1.0."""

from itertools import pairwise
from math import cos, pi, radians, sin, sqrt, tan

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief
from pipeline.turned_vessel import layout_uv0

PROP_META = {
    "id": "business-card-holder",
    "name_ja": "アルミの名刺立て",
    "name_en": "Aluminium Business Card Holder",
    "category": "office",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["名刺", "名刺立て", "名刺入れ", "卓上", "受付", "カードスタンド",
             "展示", "アルミ", "business", "cards", "holder", "desk", "stand", "aluminium"],
    "description_ja": "一枚のアルミ板を折り曲げたオレンジ色の名刺立て。背板は少し後ろに傾き、手前には低い縁が付いている。",
    "description_en": "One piece of orange anodised aluminium bends into a low front lip and a gently sloping backrest for a stack of business cards.",
    "collider_mode": "compound",
    "studio_backdrop": (.254, .295, .328),
    "closeup_targets": [
        ("Front corner", (.046, -.024, .014), (.034, -.042, .019)),
        ("Back fold", (.041, .011, .004), (.032, -.041, .046)),
        ("End grain", (-.044, .024, .042), (-.025, .041, .024)),
        ("Slot", (.025, -.019, .004), (.006, .027, .049)),
    ],
    "cross_sections": [("Bends", "X", 0), ("Lip", "Z", .012)],
}


# Fold a 3 mm blank about two neutral axes. Angle is the tangent angle
# from horizontal along the slot, starting at the low front edge.
H, R, ROUND = 1.5, 3.65, .62
A = radians(77)
FY, BY = -19+R, 20.5-(R+H)*sin(A)
FZ = R+H
BACK = (47-FZ+(R-H+ROUND)*cos(A))/sin(A)
SHIFT = .5*(BACK-ROUND)*cos(A)


def spine(inset, n):
    # Locations in the neutral plane, half-width and tangent.
    # Lateral corner radii of 6 and 10 mm reduce on the bevel.
    for i in range(n+1):
        t = i*pi/(2*n)
        yield -19, 11+(6-inset)*cos(t), 44+(6-inset)*sin(t), -pi/2
    for cy, begin, end in [(FY, -pi/2, 0), (BY, 0, A)]:
        for i in range(n+1):
            a = begin+(end-begin)*i/n
            yield cy+R*sin(a), FZ-R*cos(a), 50-inset, a
    # The larger R10 back corners silhouette against the background.
    back_steps = 28 if n == 10 else 16
    for i in range(back_steps+1):
        t = i*pi/(2*back_steps)
        s = BACK-10+(10-inset)*sin(t)
        yield BY+R*sin(A)+s*cos(A), FZ-R*cos(A)+s*sin(A), 40+(10-inset)*cos(t), A


def bevel():
    for i in range(4):
        a = i*pi/6
        yield ROUND*(1-sin(a)), -H+ROUND*(1-cos(a))
    for i in range(4):
        a = i*pi/6
        yield ROUND*(1-cos(a)), H-ROUND*(1-sin(a))


def lengths(points):
    steps = [0]
    for v, w in pairwise(points):
        steps.append(steps[-1]+(v.co-w.co).length)
    return np.array(steps)/steps[-1]


def fold(n, mat):
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("Clay")

    def patch(verts, coords):
        face = bm.faces.new(verts)
        for loop, point in zip(face.loops, coords, strict=True):
            loop[uv].uv = point

    bands = []
    for inset, height in bevel():
        rails = [[bm.verts.new((.001*sign*x, .001*(y-height*sin(t)-SHIFT),
                                .001*(z+height*cos(t))))
                  for y, z, x, t in spine(inset, n)] for sign in (-1, 1)]
        bands.append(rails[0]+rails[1][::-1])
        if abs(height) < H-1e-8:
            continue
        # Map the developed length of each face separately so the inner
        # bends do not borrow surface area from the outer face.
        middle = [(a.co+b.co)*.5 for a, b in zip(*rails)]
        run = np.cumsum([0.]+[(a-b).length for a, b in pairwise(middle)])
        offset = .25 if height < 0 else .75
        left, right = rails if height > 0 else rails[::-1]
        for j in range(1, len(left)):
            u = .0047*abs(left[j-1].co.x)*1000
            w = .0047*abs(left[j].co.x)*1000
            v, t = .016+.748*run[j-1:j+1]/run[-1]
            patch([left[j-1], right[j-1], right[j], left[j]],
                  [(offset-u, v), (offset+u, v), (offset+w, t), (offset-w, t)])

    k = len(bands[0])//2
    bands = [row+row[:1] for row in bands]
    cross = lengths([row[0] for row in bands])
    for side, (i, j) in enumerate(pairwise([0, k-1, k, 2*k-1, 2*k])):
        travel = lengths(bands[3][i:j+1])
        for m, (a, b) in enumerate(pairwise(bands)):
            low, high = .794+.055*side+.028*cross[m:m+2]
            for t in range(i, j):
                u, w = .985-.97*travel[t-i:t-i+2]
                patch([a[t], b[t], b[t+1], a[t+1]],
                      [(u, low), (u, high), (w, high), (w, low)])
    assert all(e.is_manifold and e.is_contiguous for e in bm.edges)
    return new_mesh_object("Bent blank", bm, mat, auto_smooth_deg=56)


def build():
    rng = np.random.default_rng(402)
    y, x = np.mgrid[:1024, :1024]/1024
    hair = rng.standard_normal((1024, 1))
    speck = rng.standard_normal(x.shape)
    lines = .05*hair+.026*speck+.016*np.sin(131*x+843*y)
    edge = np.clip((y-.77)*72, 0, 1)
    burnish = edge*(.07+.09*np.sin((y-.794)*2*pi/.055)**4)
    colour = (1+lines+burnish)[..., None]*(.782, .189, .046)
    mat = mat_relief("Brushed tangerine", colour, .78*lines, .347-.066*edge+lines*.52, .81)
    return {"objects": [fold(10, mat)]}


def layout_lod1_uv0(objects):
    obj, = objects
    low = fold(6, obj.data.materials[0])
    obj.data = low.data
    bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    # Five abutting convex prisms leave a functional slot above the base.
    def prism(label, ends):
        bm = bmesh.new()
        aa, bb = [[bm.verts.new((.001*x, .001*(y-SHIFT), .001*z)) for x, y, z in row]
                  for row in ends]
        bm.faces.new(aa)
        bm.faces.new(bb)
        for i in range(len(aa)):
            bm.faces.new((aa[i-1], aa[i], bb[i], bb[i-1]))
        return new_mesh_object(label, bm, col=col)

    def arch(cy, t, r):
        return cy+r*sin(t), FZ-r*cos(t)

    def width(label, yz):
        return prism(label, [[(x, *p) for p in yz] for x in (-50, 50)])

    def bend(label, cy, start, stop):
        p, q = arch(cy, start, R+H), arch(cy, stop, R+H)
        d = (R+H)*tan((stop-start)/4)
        return width(label, [p, (p[0]+d*cos(start), p[1]+d*sin(start)),
                             (q[0]-d*cos(stop), q[1]-d*sin(stop)), q,
                             arch(cy, stop, R-H), arch(cy, start, R-H)])

    def lip(label, cy, a, length, r, sign):
        d = r*(2-sqrt(2))
        points = [(-50, 0), (50, 0), (50, length-d), (50-d, length),
                  (-50+d, length), (-50, length-d)]
        panels = []
        for radius in (R-H, R+H):
            y, z = arch(cy, a, radius)
            panels.append([(x, y+sign*s*cos(a), z+sign*s*sin(a)) for x, s in points])
        return prism(label, panels)

    return [width("Sole", [(FY, 0), (BY, 0), (BY, 3), (FY, 3)]),
            bend("Front turn", FY, -pi/2, 0), bend("Rear turn", BY, 0, A),
            lip("Lip", FY, -pi/2, 17-FZ, 6, -1), lip("Back", BY, A, BACK, 10, 1)]
