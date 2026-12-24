"""Carved wood spellbook lectern: original procedural geometry, CC0 1.0."""
import math
import random

import bmesh
import bpy
import numpy as np
from mathutils import Vector

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import (
    _add_obj_coord, _mix_color, mat_fabric, mat_leather, mat_metal, mat_paper, mat_wood,
)

PROP_META = {
    "id": "spellbook-lectern",
    "name_ja": "魔導書付き木製書見台（レクターン）",
    "name_en": "Carved Wood Spellbook Lectern",
    "category": "fantasy",
    "budget_tier": "furniture",
    "tex_res": 2048,
    "tags": [
        "書見台", "レクターン", "魔導書", "グリモワール", "ファンタジー", "魔法使い", "図書館", "木製",
        "lectern", "spellbook", "grimoire", "book stand", "fantasy", "wizard", "library", "oak",
    ],
    "description_ja": (
        "段付きの十字脚で立つ、濃色オーク材の背の高い書見台です。縦溝を彫った八角柱に真鍮のカラーを巻き、"
        "傾斜した天板の手前には真鍮の縁受けを付けました。天板には、真鍮の角金具で補強した分厚い革装の魔導書が"
        "開いた状態で載っています。波打つページやめくれた紙の角、しおり紐は立体で作り、紙面には手書き風の文字、"
        "金箔の飾り文字、ルーン文字を巡らせた魔法陣を描いています。"
    ),
    "description_en": (
        "A tall dark-oak reading lectern on a stepped cross base with scrolled bracket feet. A fluted octagonal "
        "column with brass collars carries a sloped desk with a rolled brass lip, holding a thick leather-bound "
        "grimoire lying open with curved pages, hand-lettered script, a gilded initial, a rune-ringed magic circle, "
        "brass corner bosses and ribbon markers."
    ),
    "collider_mode": "boxes",
    "closeup_targets": [
        ("scroll_foot_ground_contact", (0.0, -0.205, 0.040), (0.26, -0.42, 0.16)),
        ("hub_vase_brass_collar", (0.0, 0.0, 0.250), (0.30, -0.56, 0.16)),
        ("desk_bracket_head_joint", (0.06, 0.0, 1.000), (0.34, -0.52, -0.20)),
        ("open_grimoire_lip_ribbon", (0.02, -0.080, 1.060), (0.16, -0.46, 0.40)),
    ],
    "cross_sections": [
        ("column_head_book_side", "X", 0.004),
        ("feet_hub_brackets_front", "Y", 0.008),
    ],
}

UP = Vector((0.0, 0.0, 1.0))
DARK_OAK = ((0.165, 0.088, 0.043), (0.070, 0.034, 0.016))  # light / dark grain

# Desk frame: u runs across, v up the slope, n off the reading surface.
TILT = math.radians(30.0)
DESK_O = Vector((0.0, 0.0, 1.078))
DESK_U = Vector((1.0, 0.0, 0.0))
DESK_V = Vector((0.0, math.cos(TILT), math.sin(TILT)))
DESK_N = Vector((0.0, -math.sin(TILT), math.cos(TILT)))
DESK_T = 0.022
LIP_V, LIP_N, LIP_R = -0.2015, 0.0245, 0.005  # centre and radius of the rolled brass bead

# Open-page section: fraction of the reach from the gutter -> fraction of the block thickness.
PAGE_T = (0.0, 0.03, 0.07, 0.12, 0.18, 0.26, 0.37, 0.50, 0.65, 0.80, 0.92, 1.0)
PAGE_H = (0.20, 0.44, 0.68, 0.86, 0.96, 1.00, 0.985, 0.945, 0.89, 0.84, 0.805, 0.78)
PAGE_BASE = 0.0062
PAGE_THICK = {-1: 0.036, 1: 0.031}
PAGE_REACH = 0.196
PAGE_V = (-0.1865, 0.0890)
LEAF_TOP = 0.0012  # the loose right-hand leaf rides this far above its gathering
LEAF_THICK = 0.0015
COVER_U = 0.2145
COVER_V = (-0.1988, 0.1012)

# Painted spread in the desk frame: lower-left corner, size and pixel pitch in metres.
ART_ORIGIN = (-0.205, -0.190)
ART_SIZE = (0.410, 0.282)
ART_PX = 0.0005
INK, RED, GOLD = range(3)  # coverage channels of the painting
PIGMENTS = ((0.040, 0.027, 0.020), (0.360, 0.040, 0.028), (0.800, 0.570, 0.220))

# Invented book hand and seal runes: pen strokes per glyph in x-height units.
LETTERS = (
    [[(0.0, 1.0), (0.0, 0.12), (0.16, 0.0)]],
    [[(0.0, 0.0), (0.0, 1.0)], [(0.0, 0.78), (0.42, 1.0), (0.55, 0.85), (0.55, 0.0)]],
    [[(0.0, 0.25), (0.0, 0.78), (0.32, 1.0), (0.58, 0.75), (0.58, 0.22), (0.28, 0.0), (0.0, 0.25)]],
    [[(0.0, 1.5), (0.0, 0.0)], [(-0.15, 1.2), (0.28, 1.32)], [(0.0, 0.72), (0.4, 1.0), (0.55, 0.82), (0.5, -0.1)]],
    [[(0.2, 1.3), (0.2, 0.15), (0.42, 0.0)], [(0.0, 0.92), (0.45, 1.0)]],
    [[(0.5, 0.82), (0.28, 1.0), (0.0, 0.75), (0.0, 0.22), (0.25, 0.0), (0.5, 0.15)], [(0.0, 0.5), (0.42, 0.62)]],
    [[(0.0, 1.45), (0.55, 0.85), (0.55, 0.2), (0.28, 0.0), (0.0, 0.25), (0.0, 0.7), (0.3, 0.92)]],
    [[(0.0, 1.0), (0.0, 0.35), (0.28, 0.1), (0.55, 0.35)], [(0.55, 1.0), (0.55, -0.2), (0.2, -0.5)]],
    [[(0.0, -0.35), (0.15, 0.0), (0.15, 1.2), (0.32, 1.45), (0.5, 1.3)]],
    [[(0.0, 0.0), (0.0, 1.0)], [(0.0, 0.75), (0.3, 1.0), (0.42, 0.85)]],
    [[(0.0, 0.0), (0.0, 1.0)], [(0.0, 0.78), (0.38, 1.0), (0.48, 0.85), (0.48, 0.0)],
     [(0.48, 0.78), (0.86, 1.0), (0.96, 0.85), (0.96, 0.0)]],
    [[(0.0, 1.0), (0.0, -0.5)], [(0.0, 0.8), (0.3, 1.0), (0.55, 0.75), (0.55, 0.25), (0.3, 0.0), (0.0, 0.18)]],
)
RUNES = (
    [[(0.0, 0.0), (0.0, 1.0)], [(0.0, 0.95), (0.4, 0.65)], [(0.0, 0.6), (0.4, 0.3)]],
    [[(0.0, 0.0), (0.0, 1.0), (0.4, 0.72), (0.0, 0.45)]],
    [[(0.0, 0.0), (0.45, 1.0)], [(0.45, 0.0), (0.0, 1.0)]],
    [[(0.0, 0.0), (0.0, 1.0)], [(0.42, 0.0), (0.42, 1.0)], [(0.0, 0.7), (0.42, 0.4)]],
    [[(0.22, 0.0), (0.0, 0.5), (0.22, 1.0), (0.45, 0.5), (0.22, 0.0)]],
    [[(0.2, 0.0), (0.2, 1.0)], [(0.0, 0.65), (0.4, 0.35)]],
    [[(0.0, 0.0), (0.0, 1.0), (0.4, 0.7)]],
)


def _desk(u, v, n):
    return DESK_O + DESK_U * u + DESK_V * v + DESK_N * n


def _under(y):
    """World height of the desk underside at depth y."""
    return DESK_O.z + y * math.tan(TILT) - DESK_T / math.cos(TILT)


def _page(side, u, v, h=0.0):
    """Point h above the open page, u metres out from the gutter."""
    n = PAGE_BASE + PAGE_THICK[side] * float(np.interp(u / PAGE_REACH, PAGE_T, PAGE_H))
    return _desk(side * u, v, n + h + (LEAF_TOP if side > 0 else 0.0))


def _skin(bm, loops, ring=False):
    """Skin equal-length closed loops into a watertight shell; a one-point loop is an apex."""
    rows = [[bm.verts.new(p) for p in loop] for loop in loops]
    count = len(rows[0])
    for a, b in zip(rows, rows[1:] + rows[:1] if ring else rows[1:]):
        for i in range(count):
            j = (i + 1) % count
            bm.faces.new((a[i], a[j], b[0]) if len(b) == 1 else (a[i], a[j], b[j], b[i]))
    if not ring:
        for cap in (rows[0], rows[-1]):
            if len(cap) > 2:
                bm.faces.new(cap)


def _finish(name, bm, mat, smooth=35.0):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth)


def _shell(name, loops, mat, smooth=35.0, ring=False):
    bm = bmesh.new()
    _skin(bm, loops, ring)
    return _finish(name, bm, mat, smooth)


def _spin(name, profile, mat, segs=24, origin=(0.0, 0.0, 0.0), axis=UP, smooth=50.0):
    """Revolve an (r, h) profile about an axis; r == 0 closes to an apex."""
    rot = Vector(axis).to_track_quat("Z", "Y")
    loops = [
        [
            Vector(origin) + rot @ Vector((r * math.cos(k * math.tau / segs), r * math.sin(k * math.tau / segs), h))
            for k in range(segs if r > 0 else 1)
        ]
        for r, h in profile
    ]
    return _shell(name, loops, mat, smooth)


def _collar(name, profile, mat, segs=24):
    """Closed (r, z) section swept into a ring with a real bore."""
    loops = [
        [Vector((r * math.cos(k * math.tau / segs), r * math.sin(k * math.tau / segs), z)) for r, z in profile]
        for k in range(segs)
    ]
    return _shell(name, loops, mat, smooth=64.0, ring=True)  # rounds the bead crest, keeps the grooves crisp


def _arc(cx, cy, r, a0, a1, steps):
    """steps + 1 points along a circular arc, angles in degrees."""
    angles = [math.radians(a0 + (a1 - a0) * k / steps) for k in range(steps + 1)]
    return [(cx + r * math.cos(a), cy + r * math.sin(a)) for a in angles]


def _inset(outline, d):
    """Mitre-offset a counter-clockwise outline inward by d."""
    pts = [Vector(p) for p in outline]
    out = []
    for i, p in enumerate(pts):
        a = (p - pts[i - 1]).normalized()
        b = (pts[(i + 1) % len(pts)] - p).normalized()
        na, nb = Vector((-a.y, a.x)), Vector((-b.y, b.x))
        out.append(p + (na + nb) * (d / max(0.4, 1.0 + na.dot(nb))))
    return out


def _slab(name, outline, place, t0, t1, bevel, mat, smooth=35.0):
    """Extrude a counter-clockwise outline from t0 to t1 through place(a, b, t), easing both arrises."""
    core = _inset(outline, bevel)
    loops = [
        [place(a, b, t0) for a, b in core],
        [place(a, b, t0 + bevel) for a, b in outline],
        [place(a, b, t1 - bevel) for a, b in outline],
        [place(a, b, t1) for a, b in core],
    ]
    return _shell(name, loops, mat, smooth)


def _octagon(apothem, z, ease=0.005):
    """Octagon with flats square to X/Y and eased corners."""
    radius = apothem / math.cos(math.pi / 8)
    corners = [
        Vector((radius * math.cos(a), radius * math.sin(a), z))
        for a in (math.pi / 8 + k * math.pi / 4 for k in range(8))
    ]
    loop = []
    for i, c in enumerate(corners):
        for other in (corners[i - 1], corners[(i + 1) % 8]):
            loop.append(c + (other - c).normalized() * ease)
    return loop


def _fluted(z, width, depth):
    """Tapering octagon section with one concave flute per face; width/depth fade the flute ends.

    Flute walls stay under 38 degrees so each flute unwraps with its face instead of shedding sliver UV islands.
    """
    apothem = 0.0440 - 0.0055 * (z - 0.345) / 0.450
    half = apothem * math.tan(math.pi / 8)
    loop = []
    for k in range(8):
        n = Vector((math.cos(k * math.pi / 4), math.sin(k * math.pi / 4), 0.0))
        t = Vector((-n.y, n.x, 0.0))
        for s, d in ((-1.0, 0.0), (-0.70 * width, 0.0), (-0.30 * width, 0.8), (0.0, 1.0), (0.30 * width, 0.8), (0.70 * width, 0.0)):
            loop.append(n * (apothem - 0.0062 * depth * d) + t * (s * half) + UP * z)
    return loop


def _nailhead(name, origin, axis, radius, mat):
    """Pyramidal nailhead carving; the flared root runs 3 mm into its host."""
    profile = [(radius * 1.4, -0.003), (0.0, radius * 0.62)]
    return _spin(name, profile, mat, segs=8, origin=origin, axis=axis, smooth=10.0)


def _base(oak_x, oak_y, oak_z):
    """Four scroll feet tenoned 40 mm into a stepped octagonal hub."""
    under = [(0.058, 0.054), (0.104, 0.054), (0.134, 0.0505), (0.158, 0.0425), (0.1745, 0.0315)]
    scroll = _arc(0.208, 0.036, 0.027, -150, -30, 3) + _arc(0.208, 0.036, 0.027, -30, 145, 14)[1:]
    crown = [
        (0.180, 0.059), (0.168, 0.069), (0.153, 0.081), (0.136, 0.092), (0.118, 0.100), (0.098, 0.104), (0.058, 0.104),
    ]
    pad = [(0.180, -0.025), (0.240, -0.025), (0.240, 0.025), (0.180, 0.025)]
    parts = []
    for i, d in enumerate((Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((-1, 0, 0)), Vector((0, -1, 0)))):
        oak = oak_y if i % 2 else oak_x
        side = UP.cross(d)
        parts.append(_slab(
            f"lectern_scroll_foot_{i}", under + scroll + crown,
            lambda r, z, t: d * r + side * t + UP * z, -0.018, 0.018, 0.003, oak,
        ))
        parts.append(_slab(
            f"lectern_foot_pad_{i}", pad, lambda r, t, z: d * r + side * t + UP * z, 0.0, 0.014, 0.003, oak,
        ))
        for s in (-1, 1):
            parts.append(_nailhead(
                f"lectern_scroll_eye_{i}_{s}", d * 0.208 + side * (0.018 * s) + UP * 0.036, side * s, 0.0115, oak,
            ))
    hub = (
        (0.090, 0.040), (0.098, 0.047), (0.098, 0.110), (0.092, 0.116), (0.080, 0.118),
        (0.080, 0.140), (0.074, 0.146), (0.063, 0.148), (0.060, 0.174),
    )
    parts.append(_shell("lectern_stepped_hub", [_octagon(a, z) for a, z in hub], oak_z))
    return parts


def _column(oak_z, oak_turned, brass):
    """Turned vase, fluted octagonal shaft and turned capital, each lapped inside a brass collar."""
    vase = [(0.0480, 0.166)] + _arc(0.0450, 0.1885, 0.0120, -55, 75, 5) + [
        (0.0415, 0.2075), (0.0378, 0.2175), (0.0400, 0.2310), (0.0465, 0.2475), (0.0515, 0.2635), (0.0532, 0.2800),
        (0.0517, 0.2965), (0.0478, 0.3125), (0.0430, 0.3290), (0.0385, 0.3580),
    ]
    shaft = (
        (0.345, 0.15, 0.0), (0.371, 0.15, 0.0), (0.380, 0.75, 0.70), (0.394, 1.0, 1.0),
        (0.752, 1.0, 1.0), (0.766, 0.75, 0.70), (0.775, 0.15, 0.0), (0.795, 0.15, 0.0),
    )
    capital = [(0.0340, 0.780)] + _arc(0.0375, 0.8095, 0.0095, -60, 70, 5) + [
        (0.0382, 0.8260), (0.0378, 0.8420), (0.0396, 0.8600), (0.0440, 0.8780), (0.0512, 0.8950), (0.0605, 0.9090),
        (0.0690, 0.9180), (0.0718, 0.9265), (0.0695, 0.9375),
    ]
    moulding = (  # fillet, groove, bead, groove, fillet
        (0.0442, 0.0), (0.0454, 0.0026), (0.0438, 0.0048), (0.0458, 0.0070), (0.0472, 0.0090),
        (0.0458, 0.0110), (0.0438, 0.0132), (0.0454, 0.0154), (0.0442, 0.0180),
    )
    lower, upper = (
        [(bore, z)] + [(r + step, z + dz) for r, dz in moulding] + [(bore, z + 0.018)]
        for bore, step, z in ((0.036, 0.006, 0.343), (0.031, 0.0, 0.781))
    )
    abacus = ((0.070, 0.930), (0.080, 0.937), (0.080, 0.951), (0.075, 0.956))
    return [
        _spin("lectern_turned_vase", vase, oak_turned, segs=22),
        _shell("lectern_fluted_shaft", [_fluted(*ring) for ring in shaft], oak_z),
        _spin("lectern_turned_capital", capital, oak_turned, segs=22),
        _collar("lectern_collar_lower", lower, brass),
        _collar("lectern_collar_upper", upper, brass),
        _shell("lectern_abacus", [_octagon(a, z) for a, z in abacus], oak_z),
    ]


def _reading_desk(oak_x, oak_y, brass):
    """Serpentine-crested desk board housed over a head block, two brackets and two battens."""
    crest = []
    for k in range(8, -9, -1):
        s = 1.0 - abs(k) / 8
        crest.append((0.225 * k / 8, 0.132 + 0.073 * s * s * (3.0 - 2.0 * s)))
    board = (
        _arc(-0.280, -0.190, 0.010, 180, 270, 3) + _arc(0.280, -0.190, 0.010, 270, 360, 3)
        + _arc(0.280, 0.122, 0.010, 0, 90, 3) + crest + _arc(-0.280, 0.122, 0.010, 90, 180, 3)
    )
    head = [
        (-0.052, 0.950), (0.052, 0.950), (0.052, 0.964), (0.045, 0.972), (0.0425, 0.995), (0.045, 1.022),
        (0.053, 1.048), (0.060, 1.060), (0.060, _under(0.060) + 0.008), (-0.060, _under(-0.060) + 0.008),
        (-0.060, 1.010), (-0.053, 0.999), (-0.046, 0.990), (-0.0435, 0.980), (-0.045, 0.972), (-0.052, 0.964),
    ]
    bracket = [
        (0.036, 0.966), (0.058, 0.966), (0.0690, 0.9685), (0.0785, 0.9740), (0.0855, 0.9820), (0.0895, 0.9915),
        (0.0990, 0.9965), (0.1120, 1.0030), (0.1265, 1.0085), (0.1420, 1.0120), (0.1575, 1.0130),
    ] + _arc(0.186, 1.024, 0.0165, 215, 375, 10) + [
        (0.2030, 1.0440), (0.2140, 1.0440), (0.2140, 1.0656), (0.036, 1.0656),
    ]
    lip = (
        [(-0.1985, -0.018)] + _arc(LIP_V, LIP_N, LIP_R, -53.13, 233.13, 10)
        + [(-0.2045, 0.0185), (-0.2030, 0.0168), (-0.2045, 0.0151)]  # engraved lines frame the screwed field
        + [(-0.2045, -0.0118), (-0.2030, -0.0135), (-0.2045, -0.0152), (-0.2045, -0.0172), (-0.2037, -0.018)]
    )
    parts = [
        _slab("lectern_desk_board", board, _desk, -DESK_T, 0.0, 0.004, oak_x),
        _slab("lectern_head_block", head, lambda y, z, x: Vector((x, y, z)), -0.050, 0.050, 0.004, oak_x),
        _shell("lectern_brass_lip", [[_desk(u, v, n) for v, n in lip] for u in (-0.262, -0.254, 0.254, 0.262)], brass),
    ]
    for s in (-1, 1):
        u0, u1 = sorted((s * 0.199, s * 0.231))
        batten = [(u0, -0.130), (u1, -0.130), (u1, 0.110), (u0, 0.110)]
        parts.append(_slab(f"lectern_batten_{s}", batten, _desk, -0.040, -0.019, 0.003, oak_y))
        parts.append(_slab(
            f"lectern_scroll_bracket_{s}", bracket, lambda x, z, y: Vector((s * x, y, z)), -0.013, 0.013, 0.003, oak_x,
        ))
        for u, v, r in ((0.062, 0.146, 0.010), (0.112, 0.130, 0.008)):
            parts.append(_nailhead(f"lectern_crest_stud_{s}_{r}", _desk(s * u, v, 0.0), DESK_N, r, oak_x))
        for u in (0.085, 0.215):
            parts.append(_spin(
                f"lectern_lip_screw_{s}_{u}", [(0.0050, -0.004), (0.0037, 0.0020), (0.0, 0.0032)], brass,
                segs=16, origin=_desk(s * u, -0.2045, -0.006), axis=-DESK_V,
            ))

    def star(n):
        spokes = ((0.027 if k % 2 == 0 else 0.0105, k * math.pi / 8) for k in range(16))
        return [_desk(r * math.sin(a), 0.158 + r * math.cos(a), n) for r, a in spokes]

    parts.append(_shell(
        "lectern_crest_star", [star(-0.002), star(0.0012), [_desk(0.0, 0.158, 0.0070)]], brass, smooth=10.0,
    ))
    return parts


def _page_block(side, paper):
    """One watertight text block whose three gatherings step in at the fore-edge, head and tail."""
    bm = bmesh.new()
    count = len(PAGE_T)
    rings = []
    for k, (reach, dv) in enumerate(((0.1985, 0.0), (0.1970, 0.0012), (0.1955, 0.0003))):
        for level in (k / 3 + (0.035 if k else 0.0), (k + 1) / 3 - (0.035 if k < 2 else 0.0)):
            edge = [
                (side * (t * reach if t else -0.0004), PAGE_BASE + PAGE_THICK[side] * h * level)
                for t, h in zip(PAGE_T, PAGE_H)
            ]
            rings.append(
                [bm.verts.new(_desk(u, PAGE_V[0] + dv, n)) for u, n in edge]
                + [bm.verts.new(_desk(u, PAGE_V[1] - dv, n)) for u, n in reversed(edge)]
            )
    for low, high in zip(rings, rings[1:]):
        for i in range(2 * count):
            j = (i + 1) % (2 * count)
            bm.faces.new((low[i], low[j], high[j], high[i]))
    for ring in (rings[0], rings[-1]):
        for i in range(count - 1):
            bm.faces.new((ring[i], ring[i + 1], ring[-2 - i], ring[-1 - i]))
    return _finish(f"grimoire_page_block_{side}", bm, paper)


def _curled_leaf(paper):
    """Loose top leaf on the right page whose lower outer corner has lifted with age.

    Both skins share one triangulation: a twisted quad split along opposite diagonals would push the lower
    skin up through the upper one.
    """
    bm = bmesh.new()
    rows = []
    for w in (0.0, 0.08, 0.16, 0.25, 0.35, 0.45, 1.0):
        v = PAGE_V[0] + 0.001 + (PAGE_V[1] - PAGE_V[0] - 0.002) * w
        row = []
        for t in PAGE_T[1:]:
            lift = 0.016 * max(0.0, (t - 0.62) / 0.38) ** 1.6 * max(0.0, 1.0 - w / 0.45) ** 1.4
            row.append([bm.verts.new(_page(1, t * PAGE_REACH, v, lift - drop)) for drop in (0.0, LEAF_THICK)])
        rows.append(row)
    for row, above in zip(rows, rows[1:]):
        for a, b, d, e in zip(row, row[1:], above, above[1:]):
            for skin in (0, 1):
                bm.faces.new((a[skin], b[skin], e[skin]))
                bm.faces.new((a[skin], e[skin], d[skin]))
    rim = rows[0] + [row[-1] for row in rows[1:-1]] + rows[-1][::-1] + [row[0] for row in rows[-2:0:-1]]
    for a, b in zip(rim, rim[1:] + rim[:1]):
        bm.faces.new((a[0], b[0], b[1], a[1]))
    return _finish("grimoire_curled_leaf", bm, paper)


def _pen(art, channel, pts, wide, thin):
    """Ink a polyline with a slanted elliptical nib, so strokes swell and thin with direction like real lettering."""
    c, s = math.cos(math.radians(38.0)), math.sin(math.radians(38.0))
    nib = np.array(((c / wide, s / wide), (-s / thin, c / thin)))  # maps the nib ellipse onto a unit circle
    path = np.asarray(pts, dtype=float)
    for a, b in zip(path, path[1:]):
        i0, j0 = np.maximum(np.floor((np.minimum(a, b) - wide - ART_ORIGIN) / ART_PX).astype(int) - 1, 0)
        i1, j1 = np.ceil((np.maximum(a, b) + wide - ART_ORIGIN) / ART_PX).astype(int) + 1
        window = art[j0:j1, i0:i1, channel]
        j, i = np.indices(window.shape)
        spot = (np.stack((i + i0 + 0.5, j + j0 + 0.5), axis=-1) * ART_PX + ART_ORIGIN - a) @ nib.T
        run = nib @ (b - a)
        along = np.clip(spot @ run / max(run @ run, 1e-12), 0.0, 1.0)
        gap = np.linalg.norm(spot - along[..., None] * run, axis=-1)
        np.maximum(window, np.clip((1.0 - gap) * thin / ART_PX + 0.5, 0.0, 1.0), out=window)


def _write_line(art, channel, x0, x1, v, size, rng):
    """Letter one line in words of two to seven glyphs, stopping before x1."""
    wide = max(0.135 * size, 0.0009)
    x = x0
    while True:
        for _ in range(rng.randint(2, 7)):
            letter = rng.choice(LETTERS)
            reach = max(point[0] for stroke in letter for point in stroke) * size
            if x + reach > x1:
                return
            for stroke in letter:
                _pen(art, channel, [(x + a * size, v + b * size) for a, b in stroke], wide, 0.42 * wide)
            x += reach + 0.48 * size
        x += 0.55 * size


def _paint_spread():
    """Paint both open pages as coverage of iron-gall ink, red rubric and gold leaf."""
    rng = random.Random(11)
    art = np.zeros((round(ART_SIZE[1] / ART_PX), round(ART_SIZE[0] / ART_PX), 3))
    rows = [0.060 - 0.0192 * k for k in range(12)]  # shared baselines keep the two pages in register

    # Left page: gilded initial, twelve lines of script, penwork vine and a red gloss in the outer margin.
    for k, v in enumerate(rows):
        _write_line(art, INK, -0.118 if k < 3 else -0.168, -0.034, v, 0.0085, rng)
    box = (-0.168, 0.0196, -0.126, 0.0728)
    i0, j0, i1, j1 = (round((p - o) / ART_PX) for p, o in zip(box, ART_ORIGIN * 2))
    art[j0:j1, i0:i1, GOLD] = 1.0
    for inset, channel in ((0.0, INK), (0.0032, RED)):
        a, b, c, d = box[0] + inset, box[1] + inset, box[2] - inset, box[3] - inset
        _pen(art, channel, [(a, b), (c, b), (c, d), (a, d), (a, b)], 0.0010, 0.0006)
    for stroke in LETTERS[5]:
        _pen(art, RED, [(-0.158 + 0.044 * a, 0.0292 + 0.034 * b) for a, b in stroke], 0.0040, 0.0016)
    _pen(art, RED, [(-0.181 + 0.0035 * math.sin(0.55 * k), 0.070 - 0.0035 * k) for k in range(50)], 0.0009, 0.0006)
    for k in range(9):
        lean = 1 - 2 * (k % 2)
        x, v = -0.181 + 0.0035 * lean, 0.060 - 0.0200 * k
        _pen(art, RED, [(x, v), (x + 0.0045 * lean, v + 0.0040)], 0.0015, 0.0008)
        _pen(art, GOLD, [(x - 0.0070 * lean, v)] * 2, 0.0014, 0.0014)
    for k in range(4):
        _write_line(art, RED, -0.191, -0.1735, -0.122 - 0.0085 * k, 0.0048, rng)

    # Right page: rubric heading, the rune-ringed seal and three lines of script.
    _write_line(art, RED, 0.038, 0.168, rows[0], 0.0085, rng)
    for v in rows[9:]:
        _write_line(art, INK, 0.038, 0.168, v, 0.0085, rng)
    cx, cv = 0.103, -0.022
    for channel, radius, wide in ((INK, 0.0625, 0.0013), (INK, 0.0475, 0.0010), (RED, 0.0130, 0.0010)):
        _pen(art, channel, _arc(cx, cv, radius, 0, 360, 120), wide, 0.55 * wide)
    tips = _arc(cx, cv, 0.0460, 90, 390, 5)
    for k, tip in enumerate(tips):
        _pen(art, RED, [tip, tips[(k + 2) % 6]], 0.0011, 0.0006)
    _pen(art, GOLD, [(cx, cv)] * 2, 0.0060, 0.0060)
    for spot in _arc(cx, cv, 0.0310, 90, 390, 5):
        _pen(art, GOLD, [spot] * 2, 0.0019, 0.0019)

    def band(slot, along, out):
        """Point in the rune band: `along` runs clockwise from the slot, `out` from the seal centre."""
        c, s = math.cos(slot * math.tau / 32), math.sin(slot * math.tau / 32)
        return cx + out * c + along * s, cv + out * s - along * c

    for slot in range(32):
        if slot % 8 == 0:
            _pen(art, GOLD, [band(slot, 0.0, 0.055)] * 2, 0.0024, 0.0024)
            continue
        for stroke in rng.choice(RUNES):
            _pen(art, INK, [band(slot, (a - 0.22) * 0.0095, 0.0503 + 0.0095 * b) for a, b in stroke], 0.0010, 0.0005)

    art[..., GOLD] *= 1.0 - art[..., :GOLD].max(axis=2)  # gilding shows only where no ink crosses it
    # Handling has browned the page edges.
    x, v = (o + (np.arange(n) + 0.5) * ART_PX for o, n in zip(ART_ORIGIN, (art.shape[1], art.shape[0])))
    edge = np.minimum(PAGE_REACH - np.abs(x), np.minimum(v - PAGE_V[0], PAGE_V[1] - v)[:, None])
    art[..., INK] = np.maximum(art[..., INK], 0.26 * np.exp(-np.maximum(edge, 0.0) / 0.010))
    # Soften to about one baked texel so thin strokes neither alias nor stair-step.
    for _ in range(3):
        for axis in (0, 1):
            art = (np.roll(art, 1, axis) + 2.0 * art + np.roll(art, -1, axis)) / 4.0
    return art


def _parchment():
    """Parchment carrying the painted spread, projected square onto the desk plane."""
    mat = mat_paper("grimoire_parchment", color=(0.78, 0.68, 0.50), seed=6.0)
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    art = _paint_spread()
    height, width = art.shape[:2]
    image = bpy.data.images.new("grimoire_page_art", width, height, alpha=False, float_buffer=True)
    image.colorspace_settings.name = "Non-Color"
    image.pixels.foreach_set(np.dstack((art, np.ones((height, width)))).astype(np.float32).ravel())
    image.update()
    place = nt.nodes.new("ShaderNodeMapping")
    place.vector_type = "TEXTURE"
    place.inputs["Location"].default_value = _desk(*ART_ORIGIN, 0.0)
    place.inputs["Rotation"].default_value = (TILT, 0.0, 0.0)
    place.inputs["Scale"].default_value = (*ART_SIZE, 1.0)
    nt.links.new(nt.nodes.new("ShaderNodeTexCoord").outputs["Object"], place.inputs["Vector"])
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = image
    tex.extension = "EXTEND"
    nt.links.new(place.outputs["Vector"], tex.inputs["Vector"])
    cover = nt.nodes.new("ShaderNodeSeparateColor")
    nt.links.new(tex.outputs["Color"], cover.inputs["Color"])
    colour = bsdf.inputs["Base Color"].links[0].from_socket
    for channel, pigment in zip(("Red", "Green", "Blue"), PIGMENTS):
        colour = _mix_color(nt, cover.outputs[channel], colour, pigment)
    nt.links.new(colour, bsdf.inputs["Base Color"])
    nt.links.new(cover.outputs["Blue"], bsdf.inputs["Metallic"])  # only the leafed areas are metal
    polish = nt.nodes.new("ShaderNodeMapRange")
    polish.inputs["To Min"].default_value = 0.86
    polish.inputs["To Max"].default_value = 0.30
    nt.links.new(cover.outputs["Blue"], polish.inputs["Value"])
    nt.links.new(polish.outputs["Result"], bsdf.inputs["Roughness"])
    return mat


def _ribbon(name, side, u, hang, mat):
    """Marker ribbon sewn beside its twin under the headband, fanned onto the page, then draped over the brass lip."""
    half = 0.0042
    x = side * u
    bead = _desk(x, LIP_V, LIP_N)

    def lay(v, lift, out=u, wide=half):
        return [_page(side, out + s * wide, v, lift) for s in (-side, side)]

    def free(dy, dz, drift=0.0, skew=0.0):
        return [bead + Vector((drift + s * half, dy, dz + s * skew)) for s in (-1, 1)]

    rails = [
        lay(0.0950, -0.0170, 0.0046, 0.0030), lay(0.0935, -0.0090, 0.0046, 0.0030),
        lay(0.0915, -0.0015, 0.0046, 0.0030), lay(0.0880, 0.0010, 0.0046, 0.0030),
        lay(0.0780, 0.0005, 0.0064, 0.0034), lay(0.0640, 0.0005, 0.0092, 0.0038), lay(0.0460, 0.0004, 0.0120, 0.0040),
        lay(0.0260, 0.0003), lay(-0.1750, 0.0003), lay(-0.1875, 0.0008),
    ]
    rails += [free(-0.0054 * math.sin(a), 0.0054 * math.cos(a)) for a in map(math.radians, (10, 37, 64, 90))]
    rails += [
        free(-0.0064, -0.30 * hang, 0.001 * side), free(-0.0040, -0.66 * hang, 0.003 * side),
        free(-0.0062, -hang, 0.002 * side, 0.004 * side),
    ]
    mids = [(a + b) / 2 for a, b in rails]
    loops = []
    for i, (a, b) in enumerate(rails):
        run = mids[min(i + 1, len(mids) - 1)] - mids[max(i - 1, 0)]
        out = run.cross(b - a).normalized() * 0.0009
        loops.append([a, b, b + out, a + out])
    return _shell(name, loops, mat, smooth=60.0)


def _grimoire(leather, paper, brass, silks):
    cover = [
        (-0.2130, -0.0006), (0.2130, -0.0006), (COVER_U, 0.0012), (COVER_U, 0.0052), (0.2130, 0.0068),
        (0.0340, 0.0068), (0.0290, 0.0045), (0.0220, 0.0045), (0.0150, 0.0072), (0.0, 0.0085),
        (-0.0150, 0.0072), (-0.0220, 0.0045), (-0.0290, 0.0045), (-0.0340, 0.0068),
        (-0.2130, 0.0068), (-COVER_U, 0.0052), (-COVER_U, 0.0012),
    ]
    guard = [
        (-0.0012, 0.004), (0.004, -0.0012), (0.034, -0.0012), (0.024, 0.007),
        (0.013, 0.013), (0.007, 0.024), (-0.0012, 0.034),
    ]
    parts = [_slab("grimoire_leather_cover", cover, lambda u, n, v: _desk(u, v, n), *COVER_V, 0.0012, leather)]
    for side in (-1, 1):
        parts.append(_page_block(side, paper))
        for corner, inward in zip(COVER_V, (1, -1)):
            tag = f"{side}_{inward}"
            parts.append(_slab(
                f"grimoire_corner_guard_{tag}", guard,
                lambda p, q, n: _desk(side * (COVER_U - p), corner + inward * q, n), -0.0012, 0.0080, 0.0009, brass,
            ))
            parts.append(_spin(
                f"grimoire_corner_boss_{tag}", [(0.0052, -0.002), (0.0038, 0.0024), (0.0, 0.0038)],
                brass, segs=16, origin=_desk(side * (COVER_U - 0.0068), corner + inward * 0.0066, 0.0080), axis=DESK_N,
            ))
    parts.append(_curled_leaf(paper))
    parts.append(_ribbon("grimoire_ribbon_crimson", 1, 0.0135, 0.088, silks[0]))
    parts.append(_ribbon("grimoire_ribbon_gold", -1, 0.0150, 0.062, silks[1]))
    return parts


def _wrap_turning(nt, position):
    """Project object coordinates onto a 46 mm cylinder about Z, so grain runs true over any turned profile."""
    def step(operation, *values):
        node = nt.nodes.new("ShaderNodeVectorMath")
        node.operation = operation
        for socket, value in zip(node.inputs, values):
            if isinstance(value, tuple):
                socket.default_value = value
            else:
                nt.links.new(value, socket)
        return node.outputs["Vector"]

    spoke = step("NORMALIZE", step("MULTIPLY", position, (1.0, 1.0, 0.0)))
    return step("MULTIPLY_ADD", spoke, (0.046, 0.046, 0.0), step("MULTIPLY", position, (0.0, 0.0, 1.0)))


def _oak(name, axis, seed, turned=False):
    """Satin oak in soft streaks wider than a baked texel; unlike growth rings they never pinch on curved faces."""
    mat = mat_wood(name, species="oak", finish="satin", wear=0.16, grain_axis=axis, color_override=DARK_OAK, seed=seed)
    nt = mat.node_tree
    rings = next(n for n in nt.nodes if n.type == "TEX_WAVE")
    pores = next(n for n in nt.nodes if n.type == "TEX_NOISE")
    growth = nt.nodes.new("ShaderNodeTexNoise")
    nt.links.new(rings.inputs["Vector"].links[0].from_socket, growth.inputs["Vector"])
    nt.links.new(growth.outputs["Fac"], rings.outputs["Fac"].links[0].to_socket)
    nt.nodes.remove(rings)
    for noise, scale, detail, low, high in ((growth, 5.5, 2.0, 0.34, 0.66), (pores, 6.0, 0.5, 0.32, 0.60)):
        noise.inputs["Scale"].default_value = scale
        noise.inputs["Detail"].default_value = detail
        ramp = noise.outputs["Fac"].links[0].to_node
        ramp.interpolation_type = "SMOOTHSTEP"
        ramp.inputs["From Min"].default_value = low
        ramp.inputs["From Max"].default_value = high
    for mapping in [n for n in nt.nodes if n.type == "MAPPING"]:
        mapping.inputs["Scale"].default_value["XYZ".index(axis)] *= 0.5  # longer, straighter grain
        if turned:
            source = mapping.inputs["Vector"].links[0].from_socket
            nt.links.new(_wrap_turning(nt, source), mapping.inputs["Vector"])
    return mat


def _aged_brass():
    """Hand-polished brass: bright worn arrises, brown tarnish settled in the grooves and in unwiped patches."""
    mat = mat_metal("lectern_aged_brass", kind="brass", color=(0.74, 0.51, 0.19), roughness=0.20, wear=0.45, seed=2.0)
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    wiped = nt.nodes.new("ShaderNodeTexNoise")
    wiped.inputs["Scale"].default_value = 1.0
    nt.links.new(_add_obj_coord(nt, scale=(30.0, 30.0, 110.0), seed=4.0), wiped.inputs["Vector"])
    hollow = nt.nodes.new("ShaderNodeMath")
    hollow.operation = "MULTIPLY_ADD"  # pointiness - 0.16 * noise: grooves and unwiped metal score lowest
    nt.links.new(wiped.outputs["Fac"], hollow.inputs[0])
    hollow.inputs[1].default_value = -0.16
    nt.links.new(nt.nodes.new("ShaderNodeNewGeometry").outputs["Pointiness"], hollow.inputs[2])
    tarnish = nt.nodes.new("ShaderNodeMapRange")
    tarnish.interpolation_type = "SMOOTHSTEP"
    for socket, value in (("From Min", 0.39), ("From Max", 0.46), ("To Min", 0.90), ("To Max", 0.0)):
        tarnish.inputs[socket].default_value = value
    nt.links.new(hollow.outputs["Value"], tarnish.inputs["Value"])
    for channel, aged in (("Base Color", (0.165, 0.100, 0.042)), ("Roughness", (0.50, 0.50, 0.50))):
        polished = bsdf.inputs[channel].links[0].from_socket
        nt.links.new(_mix_color(nt, tarnish.outputs["Result"], polished, aged), bsdf.inputs[channel])
    return mat


def build() -> dict:
    oak_x = _oak("lectern_oak_x", "X", 3.0)
    oak_y = _oak("lectern_oak_y", "Y", 5.0)
    oak_z = _oak("lectern_oak_z", "Z", 8.0)
    oak_turned = _oak("lectern_oak_turned", "Z", 12.0, turned=True)
    brass = _aged_brass()
    leather = mat_leather("grimoire_leather", color=(0.150, 0.036, 0.026), wear=0.22, seed=4.0)
    paper = _parchment()
    silks = (
        mat_fabric("ribbon_crimson", color=(0.400, 0.028, 0.040), weave="velvet", seed=1.0),
        mat_fabric("ribbon_gold", color=(0.500, 0.300, 0.070), weave="velvet", seed=2.0),
    )
    parts = (
        _base(oak_x, oak_y, oak_z)
        + _column(oak_z, oak_turned, brass)
        + _reading_desk(oak_x, oak_y, brass)
        + _grimoire(leather, paper, brass, silks)
    )
    return {"objects": parts, "glass_objects": []}
