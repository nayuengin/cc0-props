"""Turned maple yo-yo with scarlet enamel and a wound cotton string. CC0 1.0."""

from math import cos, pi, sin, tau

import bmesh
import bpy
import numpy as np
from mathutils import Vector

from pipeline import turned_vessel as wheel
from pipeline.craft_lib import apply_smooth_by_angle, new_mesh_object
from pipeline.pbr_materials import mat_relief
from pipeline.turned_vessel import layout_uv0

PROP_META = {
    "id": "wooden-yoyo",
    "name_ja": "木のヨーヨー",
    "name_en": "Wooden Yo-Yo",
    "category": "leisure",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["ヨーヨー", "玩具", "おもちゃ", "木製", "木工", "糸",
             "遊び", "昔遊び", "レトロ", "yo-yo", "yoyo", "wooden", "maple", "toy", "spool", "string", "vintage"],
    "description_ja": "ふっくらと丸みを帯びた木製のヨーヨー。赤い線を引いた二枚の円盤の間に生成りの糸を巻いた。",
    "description_en": "A turned maple yo-yo with a scarlet stripe on each cheek and a cotton string wound snugly between the rims.",
    "collider_mode": "compound",
    "studio_backdrop": (.337, .356, .381),
    "closeup_targets": [
        ("Cotton", (.002, -.019, .0185), (.004, -.043, .001)),
        ("Contact", (-.004, -.02, .001), (-.02, -.043, .011)),
        ("Dish", (.002, .005, .036), (-.012, -.041, .076)),
    ],
    "cross_sections": [("Waist", "X", 0), ("Hub", "Y", -.018)],
}


# A single closed skin follows the dished face, flat contact ring, rolled
# rim and cotton wound around the axle. The two cheeks are turned alike.
CHEEK = [(8.25, 1.52), (15.48, 0)]
CHEEK += [(21+8*sin(pi*i/10), 8-8*cos(pi*i/10)) for i in range(11)]
CHEEK.append((19.25, 16))
PROFILE = CHEEK + [(r, 37-z) for r, z in reversed(CHEEK)]


def count(light=False):
    # Keep the entire rolling edge and both string roots in phase.
    cheek = [22]*6+[44]*3+[22]*5 if light else [22]*4+[44]*6+[22]*4
    return cheek+cheek[::-1]

# The folded string end leaves one course and slips back under another.
# Both mouths share vertices with the winding, including at reduced detail.
def loop_end(n):
    foot = 19.25*cos(pi/n)
    runs = [(0, foot, 0), (.31, 19.87, 39), (1.8, 20.74, 65),
            (5.45, 21.54, 82), (9.45, 21.88, 87)]
    middle = 18.5+1.25/n
    for t, r, angle in runs:
        yield t, r, middle-1.25, angle*pi/180, 0.
    for i in range(9):
        b = pi*i/8
        yield 12.1+1.25*sin(b), 22, middle-1.25*cos(b), pi/2, b
    for t, r, angle in reversed(runs):
        yield t, r, middle+1.25, angle*pi/180, pi


def folded(obj, n):
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    clay = bm.loops.layers.uv["Clay"]

    def face(points):
        f = bm.faces.new([p for p, _ in points])
        for lp, (_, uv) in zip(f.loops, points):
            lp[clay].uv = uv

    # A moving frame takes the six-ply cord through a half turn in the gap.
    rings = []
    points = list(loop_end(n))
    along = [0.]
    for k, (t, r, z, tilt, turn) in enumerate(points):
        s = -3*pi/n+t/21.8
        rad = Vector((sin(s), -cos(s), 0))
        tan = Vector((cos(s), sin(s), 0))
        up = Vector((0, 0, 1))
        axis = cos(tilt)*tan-sin(tilt)*rad
        second = cos(turn)*up-sin(turn)*tan
        centre = r*rad+z*up
        if k:
            along.append(along[-1]+(centre-previous).length)
        previous = centre
        row = []
        for j in range(6):
            a = (j-2)*pi/3
            row.append(bm.verts.new(.001*(centre+.403*(axis*cos(a)+second*sin(a)))))
        rings.append(row)

    for lane, (lo, hi) in enumerate(((0, 5), (5, 13), (13, 18))):
        def point(i, j):
            u = 399+17*(along[i]-along[lo])
            return rings[i][j % 6], (u/1024, (60+70*lane-7*j)/1024)
        for i in range(lo, hi):
            for j in range(6):
                face([point(i, j), point(i, j+1), point(i+1, j+1), point(i+1, j)])

    # Replace one quad on the cylinder with two sockets. Split its two
    # uprights all the way through the adjacent faces to avoid T-junctions.
    a = .015625+.96875*(.5-2/n)
    b = a+.96875/n
    strip = [f for f in bm.faces if max(v.co.z for v in f.verts)-min(v.co.z for v in f.verts) > .00499]
    target, = [f for f in strip if abs(min(p[clay].uv.x for p in f.loops)-a) < 1e-6]
    uv = {lp.vert: lp[clay].uv.copy() for lp in target.loops}
    bl, br, tl, tr = sorted(uv, key=lambda p: (p.co.z, uv[p].x))
    bm.faces.remove(target)
    mids = []
    for bottom, top in [(bl, tl), (br, tr)]:
        edge = bm.edges.get((bottom, top))
        old, = edge.link_faces
        row = [(lp.vert, lp[clay].uv.copy()) for lp in old.loops]
        start = next(k for k in range(4) if {row[k][0], row[(k+1) % 4][0]} == {bottom, top})
        row = row[start:]+row[:start]
        bm.faces.remove(old)
        bm.edges.remove(edge)
        mid = bm.verts.new((bottom.co+top.co)*.5)
        mids.append(mid)
        uv[mid] = (uv[bottom]+uv[top])*.5
        c = (mid, uv[mid])
        for k in range(1, 4):
            face([c, row[k], row[(k+1) % 4]])
    ml, mr = mids
    for rect, row in [([bl, br, mr, ml], rings[0]),
                      ([ml, mr, tr, tl], [rings[-1][i] for i in (4, 3, 2, 1, 0, 5)])]:
        for p in row:
            u = (p.co-ml.co).dot(mr.co-ml.co)/(mr.co-ml.co).length_squared
            v = (p.co.z-bl.co.z)/.005
            uv[p] = Vector((a+(b-a)*u, uv[bl].y+v*(uv[tl].y-uv[bl].y)))
        p, q, r, s = rect
        for polygon in [(p, q, row[1], row[0]), (q, row[2], row[1]), (q, r, row[2]),
                        (r, row[3], row[2]), (r, s, row[4], row[3]), (s, row[5], row[4]),
                        (s, p, row[5]), (p, row[0], row[5])]:
            face([(v, uv[v]) for v in polygon])
    assert all(v.is_manifold for v in bm.verts)
    bm.to_mesh(obj.data)
    bm.free()
    obj.data.update()
    apply_smooth_by_angle(obj, 73, weighted_normal=False)
    return obj



def maple():
    # Evaluate the grain in millimetres, including the two planar centres.
    v, u = (np.arange(1024)[:, None]+.5)/1024, (np.arange(1024)[None, :]+.5)/1024
    s = wheel.distances(PROFILE)
    r, h = np.array(PROFILE).T
    d = (v-.245)*s[-1]/.74
    face = v < .225
    a = (u-.015625)*tau/.96875
    radius = np.interp(d, s, r)
    x = np.where(face, (u-np.where(u < .5, .25, .75))*10*r[0], -radius*np.sin(a))
    y = np.where(face, (v-.115)*np.where(u < .5, -10, 10)*r[0], radius*np.cos(a))
    z = np.where(face, np.where(u < .5, h[0], h[-1]), np.interp(d, s, h))
    upper = z > 18.5
    depth = np.minimum(z, 37-z)
    grain = np.where(upper, .85*x+.527*y, y)
    along = np.where(upper, .85*y-.527*x, x)
    plane = grain+.19*depth+.6*np.sin(.12*along+grain*.08)+.018*along
    flow = plane+.13*np.sin(.47*plane+.09*along)+.048*np.sin(.87*along+plane*.38)
    flame = np.cos(2.3*flow+.63*np.sin(.73*flow))
    fibres = np.sin(15*flow+.46*np.sin(3*flow+along*.58))
    speck = np.random.default_rng(802).normal(0, 1, x.shape)
    rays = np.exp(-4*(1+flame))
    wood = 1+.058*np.sin(.65*plane)-.145*rays+.031*fibres+.022*speck
    colour = np.array([.635, .31, .095])*wood[..., None]
    rough = .365+.013*speck+.031*rays
    relief = .024*fibres-.09*rays+.01*speck
    # Scarlet enamel, framed by two hairlines, on the widest part.
    stripe = abs(depth-8)
    red = np.clip((.49-stripe)*8+.5, 0, 1)
    ink = np.clip((.92-stripe)*8+.5, 0, 1)
    paint = np.array([.041, .009, .004])+red[..., None]*np.array([.43, .013, .006])
    colour += ink[..., None]*(paint-colour)
    rough += ink*(.268+.007*speck-rough)
    relief = relief*(1-ink)+.046*ink
    # Six visible turns with diagonal plies. Integer counts keep the
    # helical winding continuous across the longitudinal UV seam.
    wrap = (z-16)*tau*6/5 + a
    twist = np.sin(79*a-2*wrap)
    light = .864+.124*np.cos(wrap)+.091*twist+.035*speck
    thread = depth > 16
    colour[thread] = light[thread, None]*np.array([.902, .811, .624])
    relief[thread] = (.71*np.cos(wrap)+.153*twist+.053*speck)[thread]
    rough[thread] = .71
    for lane, length in enumerate((0, 12.56, 16.44)):
        t = (1024*u-399)/17+length
        azimuth = tau*(60+70*lane-1024*v)/42
        rope = (abs(1024*v-39-70*lane) < 34) & (abs(1024*u-512) < 134)
        lay = np.cos(tau*t/1.42-3*azimuth)
        yarn = np.sin(tau*t/.37+4*azimuth)
        light = .896+.078*lay+.043*yarn+.026*speck
        colour[rope] = light[rope, None]*np.array([.902, .811, .624])
        relief[rope] = (.46*lay+.14*yarn+.03*speck)[rope]
        rough[rope] = .715
    return mat_relief("Maple, enamel and cotton", colour, relief, rough)


def build():
    return {"objects": [folded(wheel.throw("Spool", PROFILE, count(), maple()), 22)]}


def layout_lod1_uv0(objects):
    obj, = objects
    low = folded(wheel.throw("Coarse", PROFILE, count(True), obj.data.materials[0]), 22)
    obj.data = low.data
    bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    def hull(name, points):
        bm = bmesh.new()
        for x, y, z in points:
            bm.verts.new((.001*x, .001*y, .001*z))
        bmesh.ops.convex_hull(bm, input=list(bm.verts))
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
        return new_mesh_object(name, bm, col=col, weighted_normal=False)

    # Reuse the rolling perimeter verbatim, and circumscribe the two
    # rounded shoulders inside this perimeter. 124 vertices per hull.
    cheek = []
    for n, radius, h in [(18, 24.4/cos(pi/18), 0), (44, 29, 4.6)]:
        for i in range(n):
            a = i*tau/n
            for z in (h, 16-h):
                cheek.append((-radius*sin(a), radius*cos(a), z))

    waist = []
    for i in range(-10, 10):
        a = i*tau/20
        radius = (22.42 if -2 <= i <= 1 else 19.25)/cos(pi/20)
        for z in (16, 21):
            waist.append((radius*sin(a), -radius*cos(a), z))
    return [hull("Bottom", cheek), hull("Cotton", waist),
            hull("Top", [(x, y, 37-z) for x, y, z in cheek])]
