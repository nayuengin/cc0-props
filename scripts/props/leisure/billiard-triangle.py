"""Standing fifteen-ball rack in steam-bent ash. CC0 1.0."""

from math import cos, pi, radians, sin, sqrt

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief
from pipeline.turned_vessel import layout_uv0

PROP_META = {
    "id": "billiard-triangle",
    "name_ja": "ビリヤードの三角ラック",
    "name_en": "Wooden Billiard Triangle",
    "category": "leisure",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["ビリヤード", "ラック", "三角ラック", "トライアングル", "木製", "球",
             "台", "ゲーム", "遊戯", "pool", "billiards", "triangle", "rack", "snooker", "wood", "game"],
    "description_ja": "ビリヤードの球を三角形に並べる木製のラック。外周に濃い色の木を細くはめ込んだ。",
    "description_en": "A freestanding ash rack with walnut stringing. Lay it flat on the table to arrange fifteen 57.15 mm pool balls.",
    "collider_mode": "compound",
    "studio_backdrop": (.34, .361, .378),
    "closeup_targets": [
        ("Lower bend", (.139, -.015, .022), (.079, -.112, .014)),
        ("Base", (-.006, -.013, .006), (.027, -.099, .036)),
        ("Crown", (0, .002, .274), (-.064, -.066, .085)),
        ("Inner edge", (-.052, .001, .219), (.077, .074, -.041)),
    ],
    "cross_sections": [("Rails", "Z", .09), ("Bore", "X", 0)],
}


# The ball centres span four diameters on each side. The wood at the
# corners follows a circular offset of that triangle, including the bore.
PITCH = 57.15
BORE = PITCH/2 + .25
OUTER = BORE + 12
ROUND = 1.6
CORNERS = [(2*PITCH, OUTER, -90), (0, OUTER+2*PITCH*sqrt(3), 30), (-2*PITCH, OUTER, 150)]
ARC = pi*ROUND/2
LEG = 34 - 2*ROUND
END = 12 - 2*ROUND
PERIMETER = 4*ARC + 2*(LEG+END)
RUN = 4*PITCH + radians(120)*(BORE+6)


def section(high):
    offset = 0.
    for r, y, a, length in [(OUTER-ROUND, LEG/2, 90, LEG), (OUTER-ROUND, -LEG/2, 0, END),
                            (BORE+ROUND, -LEG/2, -90, LEG), (BORE+ROUND, LEG/2, -180, END)]:
        n = 3 if high else 2
        for i in range(n+1):
            t = radians(a-90*i/n)
            yield r+ROUND*cos(t), y+ROUND*sin(t), offset+ARC*i/n, cos(t), sin(t)
        offset += ARC + length


def band(material, high):
    bm = bmesh.new()
    layer = bm.loops.layers.uv.new("Clay")
    profile = list(section(high))
    rows, normals, cuts = [], [], []
    # Include the three axis extrema while keeping the crown symmetric.
    for part, (x, z, a) in enumerate(CORNERS):
        n = (20, 18, 20)[part] if high else 12
        for j in range(n+1):
            t = radians(a+120*j/n)
            cuts.append((part, j, n))
            rows.append([bm.verts.new(((x+r*cos(t))*.001, y*.001, (z+r*sin(t))*.001))
                         for r, y, *_ in profile])
            normals.extend((dr*cos(t), dy, dr*sin(t)) for _, _, _, dr, dy in profile)
    for i, row in enumerate(rows):
        part, step, n = cuts[i]
        nxt = rows[(i+1) % len(rows)]
        left = (RUN-4*PITCH)*step/n
        right = (RUN-4*PITCH)*(step+1)/n if step < n else RUN
        for j, (_, _, lo, *_) in enumerate(profile):
            k = (j+1) % len(profile)
            hi = profile[k][2] if k else PERIMETER
            face = bm.faces.new((row[j], nxt[j], nxt[k], row[k]))
            for loop, s, d in zip(face.loops, (left, right, right, left), (lo, lo, hi, hi)):
                loop[layer].uv = ((16+992*s/RUN)/1024, (part+.07+.86*d/PERIMETER)/3)
    obj = new_mesh_object("Bent ash", bm, material, auto_smooth_deg=55, weighted_normal=False)
    obj.data.normals_split_custom_set_from_vertices(normals)
    return obj


def inlay():
    # One unrolled chart per side. Analytic grain and veneer continue
    # around every bend. Work in arc length so both LODs use one finish.
    y, x = np.mgrid[:1024, :1024]
    v = (y+.5)*3/1024
    s = np.floor(v)+(x+.5-16)/992
    d = (v % 1-.07)*PERIMETER/.86
    q = 2*pi*d/PERIMETER
    t = 2*pi*s/3
    weave = q + .062*np.sin(2*t+3*np.sin(q)) + .021*np.cos(7*t-2*q) + .008*np.sin(15*t+5*q)
    grain = np.cos(22*weave+1.7*np.sin(6*weave))
    lines = ((1+grain)*.5)**6
    fine = np.sin(89*weave+1.8*np.sin(2*t-q))
    dust = np.random.default_rng(430).normal(0, 1, d.shape)
    pores = np.maximum(0, .56*lines + .32*fine + .12*dust - .57)
    wood = 1+.074*np.sin(7*weave)-.19*lines+.038*fine-.57*pores+.016*dust
    edge = np.full_like(d, np.inf)
    for centre, width in [(ARC+LEG/2, 1.42), (2*ARC+LEG+END/2, .85),
                          (3*ARC+1.5*LEG+END, 1.42), (4*ARC+2*LEG+1.5*END, .85)]:
        edge = np.minimum(edge, np.abs(d-centre)-width)
    dark = np.clip(.50-3.2*edge, 0, 1)
    fillet = np.exp(-((edge-.61)/.18)**2)
    polish = np.exp(-((np.abs(d-(3*ARC+1.5*LEG+END))-11.6)/2.9)**2)
    colour = np.array([.628, .37, .151]) + dark[..., None]*np.array([-.563, -.349, -.144])
    colour *= (wood-.43*fillet+.026*polish)[..., None]
    relief = .018*fine - .15*pores - .044*lines - .042*fillet - .022*dark
    rough = .381+.052*lines+.011*dust-.053*polish-.038*dark
    return mat_relief("Ash and walnut", colour, relief, rough)


def build():
    return {"objects": [band(inlay(), True)]}


def layout_lod1_uv0(objects):
    obj, = objects
    low = band(obj.data.materials[0], False)
    obj.data = low.data
    bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    # Bound the bends with pairs of tangent planes. The inner chords stay
    # between the ball and the wood even on the coarser twelve-step mesh.
    inner = 28.71
    assert inner*cos(radians(5)) > PITCH/2
    assert inner < BORE*cos(radians(5))
    pieces = []

    def prism(points):
        bm = bmesh.new()
        for x, z in points:
            for y in (-.017, .017):
                bm.verts.new((x*.001, y, z*.001))
        bmesh.ops.convex_hull(bm, input=list(bm.verts))
        pieces.append(new_mesh_object("Rail", bm, col=col, weighted_normal=False))

    for i, (x, z, start) in enumerate(CORNERS):
        for j in range(12):
            a = start+j*10
            outline = [(a, inner), (a, OUTER), (a+5, OUTER/cos(radians(5))),
                       (a+10, OUTER), (a+10, inner)]
            prism([(x+r*cos(radians(t)), z+r*sin(radians(t))) for t, r in outline])
        a = radians(start+120)
        u, w, _ = CORNERS[(i+1) % 3]
        prism([(p+r*cos(a), q+r*sin(a)) for p, q in ((x, z), (u, w)) for r in (inner, OUTER)])
    return pieces
