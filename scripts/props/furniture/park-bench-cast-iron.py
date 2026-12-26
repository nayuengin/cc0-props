"""Cast-iron park bench: two scrolled end castings, nine cedar slats and a central tie brace.

Side-view paths are complex numbers (y + z*1j) walked as constant-curvature moves, so every
bar, ledge, slat and bolt is placed from the same seat contour. Front faces -Y. CC0 1.0.
"""
import cmath
import math

import bmesh
import bpy
import numpy as np
from mathutils import Vector

from pipeline.craft_lib import new_mesh_object, normalize_prop
from pipeline.pbr_materials import mat_metal, mat_relief

PROP_META = {
    "id": "park-bench-cast-iron",
    "name_ja": "鋳鉄脚パークベンチ",
    "name_en": "Cast-Iron Park Bench",
    "category": "furniture",
    "budget_tier": "furniture",
    "tex_res": 2048,
    "ao_samples": 128,
    "tags": [
        "ベンチ", "公園", "鋳鉄", "屋外家具", "木製", "渦巻き装飾",
        "bench", "park", "cast iron", "outdoor furniture", "cedar", "scrollwork",
    ],
    "description_ja": (
        "渦巻き装飾をあしらった鋳鉄の側枠2枚に、シダー材の細板9枚を渡したクラシックな公園ベンチです。"
        "座面の5枚と背もたれの4枚は体に沿うゆるやかな曲面に並び、丸頭の角根ボルトで1枚ずつ留めています。"
        "幅広の脚座にはアンカーボルト用の貫通穴があります。"
        "座面の下では、つなぎ棒が左右の側枠を結び、中央の支柱が細板を下から支えます。"
    ),
    "description_en": (
        "A classic park bench with two scrolled cast-iron end frames and nine cedar slats. "
        "Five seat slats and four back slats follow a gentle ergonomic curve, each fixed with "
        "domed carriage bolts. The wide foot pads have open anchor-bolt holes, and a tie rod with "
        "a central strut braces the frames and slats from below."
    ),
    "collider_mode": "boxes",
    "closeup_targets": [
        ("foot_pad_anchor_holes", (0.70, -0.26, 0.02), (0.30, -0.34, 0.24)),
        ("arm_volute_and_scroll", (0.70, -0.10, 0.56), (0.62, -0.42, 0.12)),
        ("slats_bolted_to_casting", (0.66, 0.10, 0.46), (-0.34, -0.40, 0.32)),
        ("tie_rod_strut_and_strap", (0.0, -0.03, 0.34), (0.40, -0.50, -0.14)),
    ],
    "cross_sections": [
        ("ledge_bolt_line", "X", 0.655),
        ("tie_rod_axis", "Y", -0.030),
    ],
}

MAX_BEND = 9.0  # degrees per path segment, keeps every scroll silhouette smooth

FRAME_X = 0.70  # centre plane of each end casting
LEDGE_X = 0.662  # centre of the slat ledge cast onto its inner face
BOLT_X = 0.655
SLAT_END_X = 0.693  # slat ends are housed inside the casting web

# Offsets from the casting centre line towards the sitter.
LEDGE_TOP, LEDGE_BOTTOM = -0.0065, -0.0165
SLAT_BASE = -0.0080  # slats bed 1.5 mm into the ledge
SLAT_T = 0.023

TIE = complex(-0.030, 0.275)  # tie-rod axis, also the centre of the leg scroll

# (length in metres, turn in degrees); positive turns bend towards the sitter.
LEG = [(0.030, 3.5), (0.050, 5.7), (0.1354, 15.4), (0.1354, 15.4)]
KNEE = [(0.1093, -101)]
SEAT = [(0.016, 0), (0.036, -3), (0.050, -6), (0.050, -6), (0.100, -1), (0.064, 4), (0.064, 4)]
CORNER = [(0.0695, 83)]
BACK = [(0.108, -4), (0.108, -5), (0.108, -7)]
CONTOUR = SEAT + CORNER + BACK

# Slat centres and support runs as distances along CONTOUR.
SEAT_SLATS = [0.030 + 0.079 * i for i in range(5)]
BACK_SLATS = [0.4865 + 0.084 * i for i in range(4)]
LEDGE_RUNS = [(0.002, 0.374), (0.456, 0.7715)]

# Unit cross-sections (x, normal), scaled by the half sizes of each bar.
WEB = ((1, 0.6), (0.68, 1), (-0.68, 1), (-1, 0.6), (-1, -0.6), (-0.68, -1), (0.68, -1), (1, -0.6))
SCROLL = ((1, 1), (-1, 1), (-1, -1), (1, -1))
BAR = ((1, 0), (0.55, 1), (-0.55, 1), (-1, 0), (-0.55, -1), (0.55, -1))

# Turned parts as (radius, height).
BOLT_HEAD = [(0.0115, -0.0010), (0.0088, 0.0038), (0, 0.0058)]
SQUARE_SHANK = [(0.0085, 0.0010), (0.0085, -0.0380)]  # square neck running down to a square nut
BOSS = [(0.0185, 0), (0.0210, 0.0025), (0.0210, 0.0315), (0.0185, 0.0340)]
CAP_NUT = [(0.0150, -0.0020), (0.0125, 0.0070), (0, 0.0115)]
STRUT = [
    (0.0095, -0.0145), (0.0165, -0.0035), (0.0150, 0.0085), (0.0070, 0.0180),
    (0.0065, 0.1180), (0.0150, 0.1370), (0.0150, 0.1435),
]


# --- side-view paths -------------------------------------------------------------------------

def trace(start, moves):
    """Walk constant-curvature moves from (point, heading); returns every (point, heading)."""
    p, a = start
    path = [(p, a)]
    for length, turn in moves:
        n = max(1, math.ceil(abs(turn) / MAX_BEND - 1e-6))
        da = math.radians(turn) / n
        chord = length / n * (math.sin(da / 2) / (da / 2) if da else 1.0)
        for _ in range(n):
            p += cmath.rect(chord, a + da / 2)
            a += da
            path.append((p, a))
    return path


def clip(moves, s0, s1):
    """The part of a move list between two distances."""
    kept, s = [], 0.0
    for length, turn in moves:
        part = min(s1, s + length) - max(s0, s)
        if part > 1e-9:
            kept.append((part, turn * part / length))
        s += length
    return kept


def volute(r0, r1, turn):
    """Spiral moves whose radius shrinks geometrically from r0 to r1."""
    n = round(abs(turn) / MAX_BEND)
    bend = math.copysign(MAX_BEND, turn)
    return [(r0 * (r1 / r0) ** (i / (n - 1)) * math.radians(MAX_BEND), bend) for i in range(n)]


def s_scroll(centre, reach, bearing, hand):
    """Scale each scroll about its centre to meet the rail at the specified bearing."""
    stem = trace((0j, 0.0), [(0.05, 10 * hand)])
    half = stem[:-1] + trace(stem[-1], volute(0.10, 0.014, 252 * hand))
    index, t = divmod(bearing / MAX_BEND, 1)
    i = int(index) + len(stem) - 1
    spin = reach / ((1-t)*half[i][0] + t*half[i+1][0])
    path = [(-p, a) for p, a in reversed(half[1:])] + half
    return [(centre + spin * p, a + cmath.phase(spin)) for p, a in path]


def overlap(path_a, half_a, path_b, half_b):
    """Depth in metres by which two side-view bars fuse; negative means an air gap."""
    nearest = min(
        abs(p - a - min(1.0, max(0.0, ((p - a) / (b - a)).real)) * (b - a))
        for p, _ in path_a
        for (a, _), (b, _) in zip(path_b, path_b[1:])
    )
    return half_a + half_b - nearest


FOOT = (complex(-0.2765, 0.006), math.radians(70))
KNEE_END = trace(FOOT, LEG + KNEE)[-1]
SEAT_START = (KNEE_END[0] - cmath.rect(SEAT[0][0], KNEE_END[1]), KNEE_END[1])


def contour(s0, s1):
    """Path of the slat-support line between two distances from the front of the seat."""
    return trace(trace(SEAT_START, clip(CONTOUR, 0, s0))[-1], clip(CONTOUR, s0, s1))


def seat_frame(s):
    """Point, along-seat direction and towards-sitter normal at a distance along the contour."""
    p, a = contour(0, s)[-1]
    return p, cmath.rect(1, a), cmath.rect(1, a + math.pi / 2)


# --- meshing ---------------------------------------------------------------------------------

def paint_face(bm, face, coords):
    uv = bm.loops.layers.float_vector.get("Bench")
    if uv is None:
        uv = bm.loops.layers.float_vector.new("Bench")
    for loop, xy in zip(face.loops, coords, strict=True):
        loop[uv] = (*xy, 0)


def skin(bm, rings, panel, caps=True):
    """Unroll the side as a single strip; reserve two islands for the end faces."""
    x, y, w, h = panel
    d = min(.7*h, .15*w) if caps else 0
    gap = d+min(12, w*.12) if caps else 0
    arcs = [0]
    for a, b in zip(rings, rings[1:]):
        arcs.append(arcs[-1]+(a[0].co-b[0].co).length)
    for k, (near, far) in enumerate(zip(rings, rings[1:])):
        u, t = [x+gap+(w-2*gap)*(.78*arcs[j]/arcs[-1]+.22*j/(len(rings)-1)) for j in (k,k+1)]
        for i, a in enumerate(near):
            j = (i+1) % len(near)
            v, r = y+h*i/len(near), y+h*(i+1)/len(near)
            if len(far) == 1:
                paint_face(bm, bm.faces.new((a, near[j], far[0])), [(u,v),(u,r),(t,(v+r)/2)])
            else:
                paint_face(bm, bm.faces.new((a, near[j], far[j], far[i])), [(u,v),(u,r),(t,r),(t,v)])
    if caps:
        for ring, centre in ((rings[0], x+d/2), (rings[-1], x+w-d/2)):
            if len(ring)>2:
                angles = [math.tau*i/len(ring) for i in range(len(ring))]
                paint_face(bm, bm.faces.new(ring), [(centre+d*.5*math.cos(a), y+h*.5+d*.5*math.sin(a)) for a in angles])


def row(i):
    return (1224, 14+94*i, 810, 76)


def taper(mid, start=(), end=()):
    """Half size along a bar: `mid`, eased through (distance, size) keys at either end."""
    def size(s, total):
        for keys, d in ((start, s), (end, total - s)):
            for (d0, v0), (d1, v1) in zip(keys, keys[1:]):
                if d <= d1:
                    return v0 + (v1 - v0) * max(0.0, d - d0) / (d1 - d0)
        return mid
    return size


def bud(mid):
    """Taper keys for the swollen, rounded eye that finishes a scroll."""
    keys = ((0, 0.21), (0.45, 1.18), (1.0, 1.47), (1.6, 1.47), (2.7, 1.06), (3.7, 0.90), (12, 1.0))
    return [(d * mid, v * mid) for d, v in keys]


def tip(mid):
    """Taper keys that round a bar end in width."""
    return [(0, 0.29 * mid), (0.004, mid)]


def sweep(bm, x0, path, half_x, half_n, section, flat_start=False, *, panel, low):
    """Skin a closed bar along a side-view path; flat_start squares the first ring to the ground."""
    if flat_start:
        p, a = path[0]
        q, b = path[1]
        path = path[:1] + [(p+(q-p)*t, a+(b-a)*t) for t in (.285, .47, .72)] + path[1:]
    steps = [0.0] + [abs(q - p) for (p, _), (q, _) in zip(path, path[1:])]
    total, s, rings = sum(steps), 0.0, []
    for i, ((p, a), step) in enumerate(zip(path, steps)):
        s += step
        normal = cmath.rect(1, a + math.pi / 2)
        if flat_start and i < 4:
            normal = -1 + (normal+1)*(0, 0, .25, .72)[i]
        flare = (.006, .005, .0014, .0002)[i] if flat_start and i < 4 else 0
        ring = []
        for u, v in section:
            q = p + normal * v * (half_n(s, total)+flare)
            ring.append(bm.verts.new((x0 + u * (half_x(s, total)+flare), q.real, q.imag)))
        rings.append(ring)
    if low and len(rings) >= 7:
        rings = [ring for i, ring in enumerate(rings) if i%2 == 0 or i == len(rings)-1 or (flat_start and i<5)]
    skin(bm, rings, panel)


def revolve(bm, origin, axis, profile, segs, panel):
    """Closed turned solid from (radius, height) pairs; a final radius of 0 closes to a point."""
    origin, axis = Vector(origin), Vector(axis)
    u = Vector((0, 0, 1)) if abs(axis.x) > 0.5 else Vector((1, 0, 0))
    v = axis.cross(u)
    rings = []
    for r, h in profile:
        angles = [math.pi * (2 * i + 1) / segs for i in range(segs if r else 1)]
        rings.append([
            bm.verts.new(origin + axis * h + (u * math.cos(t) + v * math.sin(t)) * r) for t in angles
        ])
    skin(bm, rings, panel)


def foot_pad(bm, x0, y0, idx):
    """Mitred floor plate with two real anchor-bolt holes, one on each side of the leg."""
    outline = [
        (0.060, 0.0365), (0.044, 0.0525), (-0.044, 0.0525), (-0.060, 0.0365),
        (-0.060, -0.0365), (-0.044, -0.0525), (0.044, -0.0525), (0.060, -0.0365),
    ]

    def loop(points, z):
        return [bm.verts.new((x0 + x, y0 + y, z)) for x, y in points]

    base, rim = loop(outline, 0.0), loop(outline, 0.010)
    top = loop([(x * 0.93, y * 0.92) for x, y in outline], 0.014)
    x = 14 + idx*299
    skin(bm, [base, rim, top], (x, 1635, 279, 26), caps=False)
    lower, upper = [base], [top]
    for hx in (-0.038, 0.038):
        turns = [2 * math.pi * i / 9 for i in range(9)]
        circle = [(hx + 0.0065 * math.cos(t), 0.0065 * math.sin(t)) for t in turns]
        lower.append(loop(circle, 0.0))
        upper.append(loop(circle, 0.014))
        skin(bm, [lower[-1], upper[-1]], (x+222, 1680+56*(hx>0), 57, 37), caps=False)
    for level, loops in enumerate((lower, upper)):
        edges = [bm.edges.get((a, b)) for ring in loops for a, b in zip(ring, ring[1:] + ring[:1])]
        fill = bmesh.ops.triangle_fill(bm, use_beauty=True, use_dissolve=False, edges=edges)
        for f in fill['geom']:
            if isinstance(f, bmesh.types.BMFace):
                paint_face(bm, f, [(x+48+111*level+800*(v.co.x-x0), 1726+800*(v.co.y-y0)) for v in f.verts])


def finish(name, bm, mat, smooth_deg):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth_deg, weighted_normal=False)


# --- parts -----------------------------------------------------------------------------------

def casting_bars():
    """Every swept bar of one end casting, as sweep() arguments after the centre plane."""
    main = trace(FOOT, LEG + KNEE + SEAT[1:] + CORNER + BACK + volute(0.024, 0.012, -108))
    rear = trace(
        (complex(0.266, 0.006), math.radians(100)),
        [(0.030, 1.5), (0.050, 2.4), (0.105, 5.05), (0.105, 5.05), (0.200, 42)],
    )
    arm = trace(
        (contour(0, 0.626)[-1][0], math.radians(170)),
        [(0.1025, 4)] * 4 + [(0.060, 18)] + volute(0.052, 0.014, 288),
    )
    post = trace(trace(FOOT, LEG)[-1], [(0.140, -26), (0.080, -34)])
    arm_scroll = s_scroll(complex(-0.0015, 0.5472), complex(0.148, 0.0858), 192, 1)
    leg_scroll = s_scroll(TIE, complex(0.2226, -0.0755), 96, -1)

    fused = {
        "arm scroll / rail and back": overlap(arm_scroll, 0.0080, main, 0.0175),
        "arm scroll / arm": overlap(arm_scroll, 0.0080, arm, 0.0085),
        "leg scroll / rail and front leg": overlap(leg_scroll, 0.0095, main, 0.0175),
        "leg scroll / rear leg": overlap(leg_scroll, 0.0095, rear, 0.0155),
        "rear leg / rail": overlap(rear[-1:], 0.0, main, 0.0175),
        "post / arm volute": overlap(post[-1:], 0.0, arm, 0.0080),
    }
    if min(fused.values()) < 0.002:
        raise ValueError(f"casting members are not fused (overlap in metres): {fused}")

    return [
        (main,
         taper(0.0140, ((0, 0.0215), (0.03, 0.0170), (0.08, 0.0140)), ((0, 0.0085), (0.004, 0.0125), (0.02, 0.0140))),
         taper(0.0175, ((0, 0.0260), (0.03, 0.0205), (0.08, 0.0160), (0.25, 0.0175)),
               ((0, 0.0060), (0.003, 0.0095), (0.010, 0.0105), (0.033, 0.0175))),
         WEB, True),
        (rear,
         taper(0.0128, ((0, 0.0200), (0.03, 0.0155), (0.08, 0.0128))),
         taper(0.0155, ((0, 0.0240), (0.03, 0.0190), (0.08, 0.0155)), ((0, 0.0100), (0.10, 0.0155))),
         WEB, True),
        (arm,
         taper(0.0215, ((0, 0.0120), (0.1025, 0.0165), (0.205, 0.0215)),
               ((0, 0.0075), (0.003, 0.0115), (0.10, 0.0125), (0.206, 0.0190), (0.30, 0.0215))),
         taper(0.0085, ((0, 0.0125), (0.1025, 0.0095), (0.205, 0.0085)), bud(0.0085)),
         BAR),
        (post, taper(0.0115), taper(0.0115, (), ((0, 0.0085), (0.05, 0.0115))), SCROLL),
        (arm_scroll, taper(0.0095, tip(0.0095), tip(0.0095)), taper(0.0080, bud(0.0080), bud(0.0080)), SCROLL),
        (leg_scroll, taper(0.0105, tip(0.0105), tip(0.0105)), taper(0.0095, bud(0.0095), bud(0.0095)), SCROLL),
    ]


def flat_bar(bm, x0, half_x, run, top, bottom, panel):
    """Rectangular bar following the seat contour between two offsets from the centre line."""
    section = ((1, top), (-1, top), (-1, bottom), (1, bottom))
    sweep(bm, x0, contour(*run), taper(half_x), taper(1.0), section, panel=panel, low=False)


def slat(name, s, width, mat, idx):
    """Crowned cedar slat with eased edges, spanning from casting to casting."""
    p, along, normal = seat_frame(s)
    edge = [
        (width / 2 - 0.0030, 0.0), (width / 2, 0.0030), (width / 2, SLAT_T - 0.0075),
        (width / 2 - 0.0022, SLAT_T - 0.0028), (width / 2 - 0.0075, SLAT_T - 0.0010),
    ]
    outline = edge + [(0.0, SLAT_T)] + [(-u, v) for u, v in reversed(edge)]
    points = [p + along * u + normal * (v + SLAT_BASE) for u, v in outline]
    bm = bmesh.new()
    skin(bm, [[bm.verts.new((x, q.real, q.imag)) for q in points] for x in (-SLAT_END_X, SLAT_END_X)],
         (14, 14+178*idx, 1188, 158))
    return finish(name, bm, mat, 50)


def timber():
    v, u = np.mgrid[:2048,:2048].astype(np.float32)+.5
    i = np.clip(np.floor((v-3)/178),0,8)
    grain = v + 4*np.sin(.008*u+1.49*i) + 2*np.sin(.023*u+.031*v)
    # The growth rings bend around a knot on alternating boards.
    run = (u-260-(i*373 % 690))/84
    cross = (v-98-i*178)/17
    m = np.exp(-run*run-cross*cross)
    grain += 17*cross*m
    late = (.5+.5*np.sin(grain*.49+1.8*np.sin(.12*grain+u*.004)))**6
    fleck = np.random.default_rng(52).normal(0,1,v.shape).astype('f')
    fine = np.cos(1.74*grain+.43*np.sin(u*.09))
    tone = .98+.08*np.sin(i*1.82) + .075*np.sin(.17*grain)-.19*late-.29*m+.03*fleck+.036*fine
    colour = tone[:,:,None]*np.array([.396,.148,.044],dtype='f')
    return mat_relief("Red cedar",colour,.017*fleck+.035*fine-.076*late,.47+.09*late+.016*fleck)


def build(low=False) -> dict:
    iron = mat_metal("bench_cast_iron", kind="cast_iron", seed=2.0)
    forged = mat_metal("bench_forged_iron", kind="forged_iron", seed=5.0)
    steel = mat_metal("bench_bolt_steel", kind="brushed_steel", roughness=0.42, wear=0.24, seed=8.0)
    cedar = timber() if not low else iron
    objects = []

    bars = casting_bars()
    for side, label in ((-1, "left"), (1, "right")):
        bm = bmesh.new()
        base = 0 if side<0 else 9
        for i, bar in enumerate(bars):
            sweep(bm, side * FRAME_X, *bar, panel=row(base+i), low=low)
        for i, run in enumerate(LEDGE_RUNS):
            flat_bar(bm, side * LEDGE_X, 0.032, run, LEDGE_TOP, LEDGE_BOTTOM, row(base+6+i))
        for i, y in enumerate((-0.2575, 0.2575)):
            foot_pad(bm, side * FRAME_X, y, 2*(side>0)+i)
        revolve(bm, (side * FRAME_X - 0.017, TIE.real, TIE.imag), (1, 0, 0), BOSS, 8 if low else 10, row(base+8))
        objects.append(finish(f"end_casting_{label}", bm, iron, 75))

    for group, stations, width in (("seat", SEAT_SLATS, 0.068), ("back", BACK_SLATS, 0.070)):
        bolts = bmesh.new()
        for i, s in enumerate(stations):
            objects.append(slat(f"{group}_slat_{i + 1}", s, width, cedar, i+(5 if group=='back' else 0)))
            p, _, normal = seat_frame(s)
            crown = p + normal * (SLAT_BASE + SLAT_T)
            for j, x in enumerate((-BOLT_X, 0.0, BOLT_X)):
                index = i+(5 if group=='back' else 0)
                for profile, segs, u in ((BOLT_HEAD, 6 if low else 10, 14), (SQUARE_SHANK, 4, 80)):
                    revolve(bolts, (x, crown.real, crown.imag), (0, normal.real, normal.imag), profile, segs,
                            (u+132*index, 1803+j*78, 51, 61))
        objects.append(finish(f"{group}_carriage_bolts", bolts, steel, 75))

    # The two straps meet inside the turn between seat and back.
    for name, half_x, run, top, bottom in (
        ("seat_strap", 0.0190, (0.002, 0.416), LEDGE_TOP, -0.0145),
        ("back_strap", 0.0185, (0.413, 0.7715), LEDGE_TOP - 0.0002, -0.0143),
    ):
        bm = bmesh.new()
        flat_bar(bm, 0.0, half_x, run, top, bottom, row(18 if name=='seat_strap' else 19))
        objects.append(finish(name, bm, forged, 35))

    bm = bmesh.new()
    revolve(bm, (-0.719, TIE.real, TIE.imag), (1, 0, 0), [(0.010, 0), (0.010, 1.438)], 12, row(20))
    for side in (-1, 1):
        revolve(bm, (side * (FRAME_X + 0.017), TIE.real, TIE.imag), (side, 0, 0), CAP_NUT, 8, (1224+164*(side>0),1991,146,42))
    objects.append(finish("tie_rod", bm, forged, 75))

    bm = bmesh.new()
    revolve(bm, (0, TIE.real, TIE.imag), (0, 0, 1), STRUT, 8, (1554,1991,480,42))
    objects.append(finish("centre_strut", bm, forged, 75))

    return {"objects": objects, "glass_objects": []}

def layout_uv0(opaque_objs):
    for obj in opaque_objs:
        mesh = obj.data
        chart = mesh.attributes["Bench"]
        for layer in mesh.uv_layers:
            for pt, item in zip(layer.data,chart.data,strict=True):
                u, v, _ = item.vector
                assert 6 < u < 2042 and 6 < v < 2042, (obj.name,u,v)
                pt.uv = (u/2048,v/2048)
        mesh.attributes.remove(chart)
        for face in mesh.polygons:
            if abs(face.normal.x) > .999999 or abs(face.normal.z) > .999999:
                face.use_smooth = False
        mesh.update()


def layout_lod1_uv0(lod1_objs):
    reduced = build(low=True)["objects"]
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


def build_colliders(col):
    objects = []

    def hull(points):
        bm = bmesh.new()
        verts = [bm.verts.new(p) for p in points]
        bmesh.ops.convex_hull(bm, input=verts)
        name = f"UCX_park-bench-cast-iron_{len(objects):02d}"
        objects.append(new_mesh_object(name,bm,col=col,weighted_normal=False))

    def rail(start,end,half_x):
        points = []
        for s in (start,end):
            p, _, n = seat_frame(s)
            for h in (-.016,.015):
                a = p+n*h
                points.extend((x,a.real,a.imag) for x in (-half_x,half_x))
        hull(points)

    rail(0,.106,.713)
    rail(.106,.38,.713)
    rail(.38,.455,.713)
    rail(.455,.62,.713)
    rail(.62,.773,.713)
    for x in (-FRAME_X,FRAME_X):
        # Follow the knee, bent rear leg and return of the hand rest independently.
        def casting(width, sections):
            for left,right in zip(sections,sections[1:]):
                hull([(x+dx,y+dy,z) for dx in (-width,width)
                      for z,y,depth in (left,right) for dy in (-depth,depth)])

        for y in (-.2575,.2575):
            hull([(x+dx,y+dy,z) for dx in (-.06,.06) for dy in (-.0525,.0525)
                  for z in (0,.012)])
        casting(.016,[(.006,-.2765,.027),(.160,-.247,.018),(.256,-.253,.018),
                      (.350,-.277,.019),(.390,-.277,.020),(.438,-.230,.024)])
        casting(.014,[(.006,.266,.025),(.185,.22,.017),(.283,.181,.018),
                      (.350,.138,.019),(.427,.042,.024)])
        casting(.012,[(.345,-.276,.013),(.446,-.296,.013),
                      (.505,-.291,.013),(.568,-.261,.013)])
        casting(.016,[(.553,-.259,.014),(.589,-.257,.033),
                      (.632,-.245,.029),(.647,-.216,.026)])
        for u,v in zip(((-.250,.637),(-.096,.657),(.080,.653)),
                       ((-.096,.657),(.080,.653),(.212,.636))):
            hull([(x+dx,y,z+dz) for dx in (-.020,.020) for y,z in (u,v)
                  for dz in (-.011,.011)])
    hull([(x,y,z) for x in (-.717,.717) for y in (-.04,-.02) for z in (.265,.285)])
    hull([(x,y,z) for x in (-.011,.011) for y in (-.041,-.019) for z in (.275,.42)])
    return objects
