"""Fiddle-leaf fig in a fluted ceramic planter on a crossed oak stand.

Original procedural geometry and shaders, released under CC0 1.0.
"""
import math
import random
from itertools import product

import numpy as np
import bmesh
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import interpolate_bezier

from pipeline.craft_lib import make_swept_tube, new_mesh_object, normalize_prop, get_world_bbox
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "fiddle-leaf-planter",
    "name_ja": "縦溝セラミック鉢のカシワバゴムノキ",
    "name_en": "Fiddle-Leaf Fig in Fluted Planter",
    "category": "plants",
    "budget_tier": "medium",
    "tex_res": 2048, "ao_samples": 256,
    "tags": [
        "観葉植物", "カシワバゴムノキ", "フィカス", "植木鉢", "鉢スタンド", "陶器", "オーク材", "インテリア",
        "fiddle-leaf fig", "ficus lyrata", "houseplant", "planter", "plant stand", "ceramic", "oak", "interior",
    ],
    "description_ja": (
        "縦溝を刻んだマットなクリーム色の陶器鉢に植えた、カシワバゴムノキです。"
        "鉢を支えるオーク材のスタンドは、相欠きで十字に組んだ貫が4本の脚を貫通ほぞで抜ける構造です。"
        "枝分かれした幹の節から短い葉柄が伸び、バイオリン形の艶やかな葉が14枚、ゆるやかに反りながら広がります。"
    ),
    "description_en": (
        "A fiddle-leaf fig potted in a tall matte-cream ceramic planter with vertical flutes. "
        "The oak stand crosses two half-lapped rails whose tenons run right through four tapered legs. "
        "Fourteen glossy, violin-shaped leaves arch from short petioles at the nodes of a branching trunk."
    ),
    "collider_mode": "boxes",
    "closeup_targets": [
        ("stand_foot_and_through_tenon", (0.0, -0.150, 0.085), (0.20, -0.36, 0.10)),
        ("rim_soil_and_trunk_base", (0.0, -0.010, 0.478), (-0.16, -0.40, 0.17)),
        ("branch_nodes_and_petioles", (0.005, -0.005, 0.705), (0.15, -0.36, 0.0)),
        ("violin_leaf_and_midrib", (0.008, -0.155, 0.790), (0.10, -0.26, 0.26)),
    ],
    "cross_sections": [
        ("pot_wall_soil_and_half_lap", "Y", 0.002),
        ("front_and_back_leg_tenons", "X", 0.002),
    ],
}

UP = Vector((0.0, 0.0, 1.0))

LEG_R, LEG_HALF, LEG_H = 0.1375, 0.0135, 0.300
RAIL_LO, RAIL_HI, RAIL_HALF_T = 0.135, 0.165, 0.009

POT_LO, POT_HI = 0.165, 0.500
POT_R_LO, POT_R_HI = 0.111, 0.135
FLUTES, FLUTE_DEPTH = 16, 0.0068

# Cubic Bezier controls and the radius at every ring (slightly swollen where a leaf or branch departs).
STEMS = {
    "trunk": (
        ((0.006, 0.000, 0.405), (-0.060, 0.020, 0.600), (0.065, -0.030, 0.760), (0.000, 0.004, 0.955)),
        (0.0190, 0.0165, 0.0132, 0.0118, 0.0124, 0.0110, 0.0106, 0.0092, 0.0086, 0.0066, 0.0064, 0.0036),
    ),
    "branch_left": (
        ((-0.009, 0.002, 0.607), (-0.064, -0.018, 0.652), (-0.110, -0.045, 0.735), (-0.108, -0.042, 0.840)),
        (0.0088, 0.0078, 0.0078, 0.0072, 0.0068, 0.0050, 0.0034),
    ),
    "branch_right": (
        ((0.007, -0.005, 0.704), (0.057, 0.020, 0.744), (0.100, 0.062, 0.800), (0.100, 0.060, 0.900)),
        (0.0086, 0.0076, 0.0076, 0.0070, 0.0066, 0.0050, 0.0034),
    ),
}

# stem, ring index of the node, azimuth, elevation, droop, blade length, roll (degrees), foliage age
LEAVES = (
    ("trunk", 4, -55, 18, 62, 0.205, 6, "mature"),
    ("trunk", 5, 115, 22, 48, 0.215, -8, "mature"),
    ("branch_left", 2, -105, 16, 60, 0.195, -8, "mature"),
    ("branch_left", 3, 168, 22, 48, 0.160, 10, "mature"),
    ("branch_right", 2, -22, 16, 52, 0.195, 10, "mature"),
    ("branch_right", 3, 92, 22, 45, 0.185, 6, "mature"),
    ("trunk", 7, -92, 26, 68, 0.225, -4, "mature"),
    ("branch_left", 4, -142, 28, 62, 0.180, 8, "mature"),
    ("trunk", 8, 148, 34, 45, 0.190, -8, "mature"),
    ("branch_right", 4, 8, 24, 48, 0.155, -8, "mature"),
    ("trunk", 10, -48, 34, 66, 0.185, 8, "mature"),
    ("branch_left", 6, 140, 62, 42, 0.155, 6, "young"),
    ("branch_right", 6, 62, 60, 42, 0.155, -6, "young"),
    ("trunk", 11, 105, 76, 36, 0.122, 0, "young"),
)
ENVELOPE = Vector((0.26, 0.25, 1.08))
CLEARANCE = 0.006
# Azimuth/elevation corrections tried in order of size until a leaf clears its neighbours.
NUDGES = sorted(product(range(-24, 25, 6), range(-12, 13, 4)), key=lambda d: (abs(d[0]) + abs(d[1]), d))


def _bezier(controls, count):
    return interpolate_bezier(*(Vector(c) for c in controls), count)


def _stitch(bm, a, b, pa=None, pb=None, closed=False):
    """Join two vertex rows of any length into one strip, pairing them by parameter; returns its faces."""
    if closed:
        a, b = [*a, a[0]], [*b, b[0]]
    pa = pa or [i / (len(a) - 1) for i in range(len(a))]
    pb = pb or [j / (len(b) - 1) for j in range(len(b))]
    faces, i, j = [], 0, 0
    while i < len(a) - 1 or j < len(b) - 1:
        next_a = pa[i + 1] if i < len(a) - 1 else math.inf
        next_b = pb[j + 1] if j < len(b) - 1 else math.inf
        i2 = i + (next_a <= next_b + 1e-6)
        j2 = j + (next_b <= next_a + 1e-6)
        corners = list(dict.fromkeys((a[i], a[i2], b[j2], b[j])))
        if len(corners) > 2:
            faces.append(bm.faces.new(corners))
        i, j = i2, j2
    return faces


def _chart(bm):
    return bm.loops.layers.float_vector.new("Tree")


def _face(bm, chart, points, coords):
    for loop, (u, v) in zip(bm.faces.new(points).loops, coords, strict=True):
        loop[chart] = (u, v, 0)


def _shell(name, rings, mat, bands, caps, smooth):
    bm = bmesh.new()
    chart = _chart(bm)
    rows = [[bm.verts.new(p) for p in ring] for ring in rings]
    for k, (a,b) in enumerate(zip(rows,rows[1:])):
        faces = _stitch(bm, a, b, closed=True)
        if k+1 >= len(bands):
            for f in faces:
                for loop in f.loops:
                    p = loop.vert.co
                    loop[chart] = (1835+p.x*1450,730+p.y*1060,0)
            continue
        coords = {p:(j/len(row),bands[t]) for t,row in ((k,a),(k+1,b)) for j,p in enumerate(row)}
        for f in faces:
            seam = max(coords[p][0] for p in f.verts)-min(coords[p][0] for p in f.verts) > .5
            for loop in f.loops:
                u,v = coords[loop.vert]
                loop[chart] = (20+755*(1 if seam and not u else u),v,0)
    for row,(u,v,rx,ry) in zip((rows[0],rows[-1]),caps):
        _face(bm,chart,row,[(u+p.co.x*rx,v+p.co.y*ry) for p in row])
    return new_mesh_object(name,bm,mat,auto_smooth_deg=smooth,weighted_normal=False)


def _planter(mat,low):
    """Thick-walled pot: arched flute stops between a plain foot band and a rolled rim."""
    pitch = 3 if low else 4
    count = FLUTES*pitch

    def circle(radius, z):
        steps = count // 2
        return [
            (radius * math.cos(math.tau * k / steps), radius * math.sin(math.tau * k / steps), z)
            for k in range(steps)
        ]

    def fluted(z_ridge, arch, depth):
        ring = []
        for k in range(count):
            hollow = math.sin(math.pi * (k % pitch) / pitch)**2
            z = z_ridge + arch * hollow
            taper = (z - POT_LO) / (POT_HI - POT_LO)
            radius = POT_R_LO + (POT_R_HI - POT_R_LO) * taper - depth * hollow
            angle = math.tau * k / count
            ring.append((radius * math.cos(angle), radius * math.sin(angle), z))
        return ring

    rings = [
        circle(0.1060, POT_LO),
        circle(0.1122, POT_LO + 0.0050),
        fluted(POT_LO + 0.034, -0.014, 0.0),
        fluted(POT_LO + 0.037, -0.005, FLUTE_DEPTH),
        fluted(POT_HI - 0.047, 0.005, FLUTE_DEPTH),
        fluted(POT_HI - 0.044, 0.014, 0.0),
        circle(0.1385, POT_HI - 0.0160),
        circle(0.1390, POT_HI - 0.0044),
        circle(0.1374, POT_HI - 0.0016),
        circle(0.1346, POT_HI),
        circle(0.1265, POT_HI),
        circle(0.1237, POT_HI - 0.0016),
        circle(0.1221, POT_HI - 0.0044),
        circle(0.0965, POT_LO + 0.0140),
    ]
    return _shell("planter",rings,mat,[910,920,947,964,1205,1222,1250,1263,1270,1277,1287,1294,1301,1558],
                  [(135,1710,990,990),(395,1710,1090,1090)],54.0)


def _soil(mat, rng):
    """Solid soil plug whose edge is buried in the pot wall, mounded around the trunk."""

    def ring(radius, z, count, jitter):
        return [
            (
                radius * math.cos(math.tau * k / count),
                radius * math.sin(math.tau * k / count),
                z + rng.uniform(-jitter, jitter),
            )
            for k in range(count)
        ]

    rings = [
        ring(0.098, 0.178, 24, 0.0),
        ring(0.1215, 0.465, 24, 0.0015),
        ring(0.0830, 0.467, 16, 0.0025),
        ring(0.0380, 0.473, 8, 0.0020),
    ]
    return _shell("soil",rings,mat,[1850,2028],
                  [(655,1710,1050,1050),(1835,730,1450,1060)],60.0)


def _leg(k, mat):
    """Chamfered legs with a through mortise cut clear of the rail shoulders."""
    bm = bmesh.new()
    chart = _chart(bm)
    axis = Vector(((1,0,0),(0,1,0),(-1,0,0),(0,-1,0))[k])
    cross = UP.cross(axis)
    u = 825+144*k

    def point(x,y,z):
        return bm.verts.new(axis*(LEG_R+x)+cross*y+UP*z)

    def ring(z,h):
        t = h-.0035
        return [point(x,y,z) for x,y in ((h,-t),(h,t),(t,h),(-t,h),
                                          (-h,t),(-h,-t),(-t,-h),(t,-h))]

    rows = [ring(0,.0078),ring(.0022,.010),ring(.128,LEG_HALF),
            ring(.297,LEG_HALF),ring(.3,.0105)]
    vs = (905,910,1082,1312,1319)
    holes = []
    for k2,(a,b) in enumerate(zip(rows,rows[1:])):
        for i in range(8):
            j = (i+1)%8
            uu = u+30*(i//2)+(24 if i%2 else 0)
            width = 6 if i%2 else 24
            side = [a[i],a[j],b[j],b[i]]
            uv = [(uu,vs[k2]),(uu+width,vs[k2]),(uu+width,vs[k2+1]),(uu,vs[k2+1])]
            if k2!=2 or i not in (0,4):
                _face(bm,chart,side,uv)
                continue
            sign = 1 if i==0 else -1
            corners = [(-.009,.142),(.009,.142),(.009,.158),(-.009,.158)]
            hole = [point(sign*LEG_HALF,sign*y,z) for y,z in corners]
            inset = [(uu+12+1200*y,1082+(z-.128)*230/.169) for y,z in corners]
            for t in range(4):
                s = (t+1)%4
                _face(bm,chart,[side[t],side[s],hole[s],hole[t]],[uv[t],uv[s],inset[s],inset[t]])
            holes.append(hole)
    right = [holes[1][j] for j in (1,0,3,2)]
    for i in range(4):
        j = (i+1)%4
        a = u+30*i
        _face(bm,chart,[holes[0][i],holes[0][j],right[j],right[i]],
              [(a,1341),(a+30,1341),(a+30,1391),(a,1391)])
    for row,v in ((rows[0],1438),(rows[-1],1510)):
        _face(bm,chart,row,[(u+60+(p.co.dot(axis)-LEG_R)*2630,v+p.co.dot(cross)*2630) for p in row])
    return new_mesh_object(f"stand_leg_{k+1}",bm,mat,auto_smooth_deg=25,weighted_normal=False)


def _rail(name, along_y, mat):
    """Interlock the two rails at mid-depth, keeping the protruding tenons clear of the shoulders."""
    shoulder = LEG_R-LEG_HALF
    end = LEG_R+LEG_HALF+.0015
    half = [
        (RAIL_HALF_T,.150), (RAIL_HALF_T,RAIL_LO), (shoulder,RAIL_LO),
        (shoulder,.142), (end-.0009,.142), (end,.1429), (end,.1571),
        (end-.0009,.158), (shoulder,.158), (shoulder,RAIL_HI),
    ]
    outline = half+[(-s,z) for s,z in reversed(half)]
    if along_y:
        outline = [(s,.3-z) for s,z in outline]
    bm = bmesh.new()
    chart = _chart(bm)
    cheeks = [[bm.verts.new((-w,s,z) if along_y else (s,w,z)) for s,z in outline]
              for w in (-RAIL_HALF_T,RAIL_HALF_T)]
    v = 1572+232*int(along_y)
    for k,row in enumerate(cheeks):
        _face(bm,chart,row,[(1105+s*1780,v+28+k*78+(z-.15)*1780) for s,z in outline])
    distances = [math.dist(a,b) for a,b in zip(outline,outline[1:]+outline[:1])]
    u = 830
    for i,d in enumerate(distances):
        j = (i+1)%len(outline)
        u1 = u+d*550/sum(distances)
        _face(bm,chart,[cheeks[0][i],cheeks[0][j],cheeks[1][j],cheeks[1][i]],
              [(u,v+159),(u1,v+159),(u1,v+209),(u,v+209)])
        u = u1
    return new_mesh_object(name,bm,mat,auto_smooth_deg=25,weighted_normal=False)


def _leaf_outline(low):
    """Right half of the violin outline as (half-width, distance along) fractions, base to tip."""
    arcs = (
        ((0.000, 0.000), (0.092, -0.021), (0.195, 0.020), (0.195, 0.135), 5 if low else 9),
        ((0.195, 0.135), (0.195, 0.215), (0.165, 0.255), (0.165, 0.330), 2 if low else 3),
        ((0.165, 0.330), (0.165, 0.460), (0.335, 0.540), (0.335, 0.720), 4 if low else 5),
        ((0.335, 0.720), (0.335, 0.900), (0.160, 0.985), (0.000, 1.000), 5 if low else 8),
    )
    outline = [(0.0, 0.0)]
    for *controls, segments in arcs:
        outline += [(p.x, p.y) for p in _bezier([(*c, 0.0) for c in controls], segments + 1)[1:]]
    return outline


def _half_width(outline, u):
    for (w0, u0), (w1, u1) in zip(outline, outline[1:]):
        if u0 <= u < u1:
            return w0 + (w1 - w0) * (u - u0) / (u1 - u0)
    raise ValueError(f"no blade width at {u}")


def _grow_leaf(node, below, outline, azimuth, elevation, droop, length, roll, phase, index, low):
    """Pose one blade on its petiole; returns the closed blade bmesh and the petiole path."""
    az, e0, bend, bank = (math.radians(a) for a in (azimuth, elevation, droop, roll))
    out = Vector((math.cos(az), math.sin(az), 0.0))
    side = Vector((-math.sin(az), math.cos(az), 0.0))

    def heading(e):
        return out * math.cos(e) + UP * math.sin(e)

    reach = 0.17 * length + 0.004
    start = node.lerp(below, 0.15)
    base = node + heading(min(e0 + 0.26, 1.08)) * reach

    def point(x, u, sink=0.0):
        """Blade surface; x (across) and u (along) are fractions of the blade length."""
        e = e0 - bend * u
        spine = (out * (math.sin(e0) - math.sin(e)) + UP * (math.cos(e) - math.cos(e0))) / bend
        normal = UP * math.cos(e) - out * math.sin(e)
        across = side * math.cos(bank) + normal * math.sin(bank)
        face = normal * math.cos(bank) - side * math.sin(bank)
        ripple = 0.095 * math.sin(9.0 * u + phase + (1.4 if x > 0.0 else 0.0))
        lift = 0.36 * abs(x) - (0.45 - ripple) * x * x
        return base + (spine + across * x + face * lift) * length - face * sink

    bm = bmesh.new()
    leaf_uv = bm.verts.layers.float_vector.new("leaf_uv")
    leaf_under = bm.faces.layers.float.new("leaf_under")

    def vert(x, u, spread, sink=0.0):
        v = bm.verts.new(point(x, u, sink))
        v[leaf_uv] = (x, u, spread)
        return v

    spans = 5 if low else 7
    stations = [m / spans for m in range(spans + 1)]
    margin = [max(u, 0.0) for _, u in outline]
    tip = vert(0.0, 1.0, 0.0)
    midrib = [*(vert(0.0, u, 0.0) for u in stations[:-1]), tip]
    keel = [*(vert(0.0, u, 0.0, 0.0026 - 0.0008 * u) for u in stations[:-1]), tip]
    for sign in (1.0, -1.0):
        edge = [vert(sign * w, u, 1.0) for w, u in outline[1:-1]]
        # Collapse the last crown into the rib. Its fan and the lower fan
        # then share every margin station through to the tip.
        crown = [vert(sign * _half_width(outline, u) / 2.0, u, 0.5) for u in stations[1:-2]]
        crown = [midrib[0], *crown, midrib[-2], tip]
        _stitch(bm, midrib, crown, stations, stations)
        _stitch(bm, crown, [midrib[0], *edge, tip], stations, margin)
        for face in _stitch(bm, keel, [keel[0], *edge, tip], stations, margin):
            face[leaf_under] = 1.0
        bm.faces.new((midrib[0],edge[0],keel[0]))[leaf_under] = 2 if sign>0 else 3
    chart = _chart(bm)
    for f in bm.faces:
        band = int(f[leaf_under])
        tile = 2*index + band%2
        u0,v0 = 104+204*(tile%10),22+293*(tile//10)
        for loop in f.loops:
            x,u,_ = loop.vert[leaf_uv]
            if band < 2:
                loop[chart] = (u0+257*x,v0+257*u,0)
            else:
                dx,dy = (0,9) if x else (14,0) if loop.vert==keel[0] else (0,0)
                loop[chart] = (u0+65+dx,v0+238+dy,0)
    bm.verts.layers.float_vector.remove(leaf_uv)
    bm.faces.layers.float.remove(leaf_under)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])

    stalk = _bezier(
        (
            start,
            start + heading(min(e0 + 0.6, 1.35)) * reach * 0.5,
            base - heading(e0) * reach * 0.35,
            base,
        ),
        3 if low else 4,
    )
    return bm, [*stalk,point(0.0,0.085,0.0013)]


def _is_clear(bm, tree, stalk, trees, keepouts):
    """True when a posed leaf stays inside the envelope and touches no other leaf or stem."""
    points = [v.co for v in bm.verts]
    return (
        all(abs(c.x) <= ENVELOPE.x and abs(c.y) <= ENVELOPE.y and c.z <= ENVELOPE.z for c in points)
        and all(tree.find_nearest(p, r + CLEARANCE)[0] is None for p, r in keepouts)
        and not any(tree.overlap(other) for other in trees)
        and all(other.find_nearest(c, CLEARANCE)[0] is None for other in trees for c in (*points, *stalk))
    )


def _tube(name, path, radii, n, mat, x,y,w,h):
    obj = make_swept_tube(name,path,radii,ring_segs=n,mat=mat)
    mesh = obj.data
    chart = mesh.attributes.new("Tree","FLOAT_VECTOR","CORNER")
    for f in mesh.polygons:
        cap = len({i//n for i in f.vertices})==1
        seam = {0,n-1} <= {i%n for i in f.vertices}
        for i in f.loop_indices:
            row,j = divmod(mesh.loops[i].vertex_index,n)
            if cap:
                a = math.tau*j/n
                c = x+w*(.75 if row else .25)
                chart.data[i].vector = (c+11*math.cos(a),y+h+31+11*math.sin(a),0)
            else:
                chart.data[i].vector = (x+w*(1 if seam and not j else j/n),y+h*row/(len(path)-1),0)
    return obj


def _surface():
    # One chart per side of each blade keeps the veins continuous across the curved surface.
    rng = np.random.default_rng(294)
    noise = rng.standard_normal((2048,2048),dtype=np.float32)
    rgb = np.empty((2048,2048,3),np.float32)
    rgb[:] = (.799,.712,.558)
    rgb *= (1+.014*noise)[:,:,None]
    height = .018*noise
    rough = .47+.014*noise

    for tile in range(28):
        col, row = tile%10, tile//10
        area = np.s_[row*293:row*293+293,col*204:col*204+204]
        v,u = np.indices((293,204),np.float32)+.5
        x,t = (u-104)/257,(v-22)/257
        a = np.abs(x)
        phase = tile//2
        # Split branches travel outwards from the midrib and curve towards the tip.
        rib = np.exp(-np.square(x/(.0045+.0055*(1-t))))
        vein = np.zeros_like(x)
        for j in range(6):
            base = .047+.144*j+.014*np.sin(phase+j+np.sign(x))
            f = t-base-(.4+.065*j)*a-.94*a*a
            line = np.exp(-np.square(f/(.009-.010*a)))
            vein = np.maximum(vein,line*(1-1.55*a))
        lobe = np.sin(t*22+phase)*np.sin(17*x-t*6+phase)
        light = .93+.042*lobe+.085*t+.018*noise[area]+.045*np.cos(phase)
        if LEAVES[phase][-1]=="young":
            light *= 1.5
        strand = np.maximum(.78*rib,.51*vein)
        base = (.113,.245,.081) if tile%2 else (.037,.151,.053)
        rgb[area] = (light*(1-strand))[:,:,None]*base+strand[:,:,None]*(.393,.493,.148)
        height[area] = (.48*rib+.23*vein)*(-1 if tile%2==0 else 1)+.14*lobe+.016*noise[area]
        rough[area] = (.54 if tile%2 else .385)+.023*lobe+.017*noise[area]+.044*vein

    for region in (np.s_[588:876,1635:],np.s_[1590:1825,525:800],np.s_[1830:,:800]):
        n = noise[region]
        y,x = np.indices(n.shape,np.float32)
        clods = np.zeros_like(n)
        for step in (6,13,22):
            ox = x//step
            oy = y//step
            dx = x%step/step-.5-.11*np.sin(ox+oy*21)
            dy = y%step/step-.5-.13*np.sin(oy-ox*16)
            pebble = np.maximum(0,1-(dx*dx+dy*dy)*9)
            clods += pebble*(.5+.34*np.sin(oy*311+ox*19))
        ground = .66+.13*n+.58*clods+.085*np.sin(y/7+x/10)
        rgb[region] = ground[:,:,None]*(.138,.072,.033)
        height[region] = .81*clods+.18*n
        rough[region] = .81+.037*n

    for area in (np.s_[888:1554,805:1410],np.s_[1554:,805:1410],np.s_[888:1546,1410:]):
        n = noise[area]
        y,x = np.indices(n.shape,np.float32)
        bark,rail = area[1].start==1410,area[0].start==1554
        if rail:
            x,y = y,x
        axis = x+.9*np.sin(y*.026+x*.041)+1.4*np.sin(y*.017-x*.033)
        if not rail and not bark:
            end = np.hypot((x-80)%144-72,((y+40)%72-36)*1.28)
            axis = np.where(y>516,end,axis)
        stripes = np.sin(.73*axis+.65*np.sin(axis*.38))
        grain = .96+.074*stripes+.043*np.sin(2.2*axis+.9*np.cos(y*.052))+.041*n
        if bark:
            scar = np.exp(-np.square(((y+8*np.sin(x*.048))%86-43)/3.7))
            grain -= .27*scar
        rgb[area] = grain[:,:,None]*((.195,.116,.063) if bark else (.498,.256,.103))
        height[area] = grain*(1.3 if bark else .62)
        rough[area] = (.65 if bark else .465)+.027*n
    n = noise[1546:,1410:]
    y,x = np.indices(n.shape,np.float32)
    light = .94+.065*np.sin(x*.7)+.033*n+.07*np.cos(y*.044)
    rgb[1546:,1410:] = light[:,:,None]*(.145,.231,.064)
    height[1546:,1410:] = .48*light
    return mat_relief("Fig, cream stoneware and oiled oak",rgb,height,rough)


POSES = []
HULLS = []


def build(low=False,mat=None):
    if mat is None:
        mat = _surface()
    rng = random.Random(14)
    objects = [_planter(mat,low), _soil(mat,rng),
               _rail("stand_rail_x",False,mat), _rail("stand_rail_y",True,mat)]
    objects.extend(_leg(k,mat) for k in range(4))
    if not low:
        POSES.clear()
    stems, keepouts = {}, []
    for i,(name,(controls,radii)) in enumerate(STEMS.items()):
        path = _bezier(controls,len(radii))
        bud = path[-1]+(path[-1]-path[-2]).normalized()*.014
        shaft, thickness = [*path,bud], [*radii,.0009]
        if i:
            shaft.insert(1,path[0].lerp(path[1],.36))
            thickness.insert(1,.0108)
        segments = (6 if i else 7) if low else (7 if i else 9)
        objects.append(_tube(f"fig_{name}",shaft,thickness,segments,mat,1435+201*i,910,177,565))
        stems[name] = path
        keepouts += [(p,radii[k*(len(radii)-1)//60]) for k,p in enumerate(_bezier(controls,61))]

    outline,trees = _leaf_outline(low), []
    for k,(stem,node,azimuth,elevation,droop,length,roll,age) in enumerate(LEAVES):
        path,phase = stems[stem],rng.uniform(0,math.tau)
        for turn,tilt in ([POSES[k]] if low else NUDGES):
            bm,stalk = _grow_leaf(path[node],path[node-1],outline,azimuth+turn,elevation+tilt,
                                  droop,length,roll,phase,k,low)
            tree = BVHTree.FromBMesh(bm)
            if _is_clear(bm,tree,stalk,trees,keepouts):
                break
            bm.free()
        else:
            raise RuntimeError(f"leaf {k+1} on {stem} cannot clear its neighbours")
        if not low:
            POSES.append((turn,tilt))
        trees.append(tree)
        keepouts += [(p,.003) for p in stalk]
        objects.append(new_mesh_object(f"fig_leaf_{k+1:02d}",bm,mat,auto_smooth_deg=74,weighted_normal=False))
        # End shoots narrow to 3.4 mm before the bud. Keep the buried foot inside
        # even the six-sided branch section at the three terminal nodes.
        foot = .0021 if node == len(path)-1 else .0041 if low else .0036
        radii = [foot,.003,.0024,.00085] if low else [foot,.0042,.003,.0024,.00085]
        objects.append(_tube(f"fig_petiole_{k+1:02d}",stalk,radii,4 if low else 5,mat,
                             1435+86*(k%7),1572+234*(k//7),62,170))
    if not low:
        _hulls(objects)
    return {"objects":objects,"glass_objects":[]}


def layout_uv0(opaque_objs):
    for obj in opaque_objs:
        mesh = obj.data
        chart = mesh.attributes["Tree"]
        for layer in mesh.uv_layers:
            for pt, item in zip(layer.data,chart.data,strict=True):
                u, v, _ = item.vector
                assert 6 < u < 2042 and 6 < v < 2042, (obj.name,u,v)
                pt.uv = (u/2048,v/2048)
        mesh.attributes.remove(chart)
        for face in mesh.polygons:
            if max(abs(t) for t in face.normal) > .999999:
                face.use_smooth = False
        mesh.update()


def layout_lod1_uv0(lod1_objs):
    reduced = build(low=True,mat=lod1_objs[0].data.materials[0])["objects"]
    normalize_prop(reduced, PROP_META["id"])
    for obj, tmp in zip(lod1_objs, reduced, strict=True):
        tmp.data.materials[0] = obj.data.materials[0]
        for layer in obj.data.uv_layers:
            tmp.data.uv_layers.new(name=layer.name)
        tmp.data.uv_layers["UVMap"].active_render = True
        obj.modifiers.clear()
        obj.data = tmp.data
        bpy.data.objects.remove(tmp,do_unlink=True)
    layout_uv0(lod1_objs)


def _hulls(objects):
    HULLS.clear()
    lo,hi = get_world_bbox(objects)
    shift = Vector((-(lo.x+hi.x)*.5,-(lo.y+hi.y)*.5,0))

    def add(points):
        HULLS.append([Vector(p)+shift for p in points])

    for ob in objects[4:8]:
        pts = [v.co for v in ob.data.vertices]
        cx,cy = (sum(pts,Vector())/len(pts))[:2]
        add((cx+x*h,cy+y*h,z) for x,y in product((-1,1),repeat=2)
            for z,h in ((0,.0078),(.128,.0135),(.300,.0135)))
    for i in (0,1):
        add((x,y,z) if i==0 else (y,x,z) for x,y,z in
            product((-.1525,.1525),(-.009,.009),(.135,.165)))
    add((r*math.cos(i*math.tau/12),r*math.sin(i*math.tau/12),z)
        for i in range(12) for r,z in ((.109,.165),(.139,.5)))
    add((x,y,z) for x,y,z in product((-.03,.03),(-.02,.02),(.50,.81)))
    for group in (objects[11:25:2],objects[25::2]):
        pts = np.array([tuple(v.co) for ob in group for v in ob.data.vertices])
        # Keep the two leaf tiers light, using the outermost point along each diagonal.
        dirs = list(product((-1,1),repeat=3))+list(np.eye(3))+list(-np.eye(3))
        add(pts[np.argmax(pts@np.asarray(dirs).T,axis=0)])


def build_colliders(col):
    out = []
    for i,points in enumerate(HULLS,1):
        bm = bmesh.new()
        for p in set(map(tuple,points)):
            bm.verts.new(p)
        bmesh.ops.convex_hull(bm,input=bm.verts[:])
        out.append(new_mesh_object(f"UCX_fiddle-leaf-planter_{i:02d}",bm,col=col,weighted_normal=False))
    return out
