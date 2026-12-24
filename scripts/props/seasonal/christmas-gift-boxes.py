"""Wrapped Christmas gift boxes trio: original procedural geometry and materials, CC0 1.0.

Units are metres, the front faces -Y and every box rests on z=0.
"""

import math
from bisect import bisect_left
from itertools import combinations

import bmesh
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import interpolate_bezier

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_paper, mat_plastic

PROP_META = {
    "id": "christmas-gift-boxes",
    "name_ja": "リボン付きクリスマスギフトボックス3点セット",
    "name_en": "Wrapped Christmas Gift Boxes Trio",
    "category": "seasonal",
    "budget_tier": "medium",
    "tex_res": 2048,
    "tags": [
        "クリスマス", "ギフトボックス", "プレゼント", "リボン", "冬", "飾り",
        "christmas", "gift box", "present", "ribbon bow", "holiday", "winter",
    ],
    "description_ja": (
        "深紅、深い松葉色、あたたかなクリームゴールドのマットな包装紙で包んだ、"
        "大きさの異なるギフトボックス3点セットです。箱より少し張り出したかぶせ蓋に、"
        "厚みのあるサテンリボンを十字に掛けました。輪を重ねたリボン飾りも、"
        "V字に切り込んだリボンの端も立体で作っています。ツリーの足元や窓辺、テーブルの飾りにどうぞ。"
    ),
    "description_en": (
        "Three gift boxes in graduated sizes, wrapped in matte crimson, forest-pine green and "
        "warm cream-gold paper. Each has an overhanging lid, flat satin ribbon crossed over all "
        "four sides, and a sculpted multi-loop bow with V-notched tails. Made for the foot of the "
        "tree, window ledges and holiday tables."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("crimson_bow_and_notched_tails", (-0.108, 0.050, 0.262), (0.021, -0.270, 0.238)),
        ("pine_bow_and_notched_tails", (0.122, 0.004, 0.160), (-0.05, -0.20, 0.19)),
        ("cream_bow_and_lid_paper", (-0.044, -0.124, 0.092), (0.045, -0.175, 0.165)),
        ("cream_ground_contact_and_lid_step", (-0.029, -0.172, 0.042), (0.13, -0.26, 0.09)),
    ],
    "cross_sections": [
        ("crimson_walls_and_lid_seat", "Y", 0.125),
        ("pine_lid_ribbon_bow", "X", 0.125),
    ],
}

FLOOR = 0.0008  # box underside: the crossed ribbons run beneath it down to z=0
EDGE = 0.0016  # radius of the folded paper edges
CORNER = 0.0018  # chamfer of the upright corners
BOARD = 0.0024  # body wall
FIT = 0.0004  # clearance between lid skirt and body
TUCK = 0.0005  # depth a band sinks into the paper so no gap can open
UNDER, OVER = 0.0009, 0.0013  # rise of the first band and of the one crossing over it
RIBBON_T = 0.0009
PINCH = 0.20  # ribbon width left at the knot; wider necks make neighbouring loops cross in view
LOOP_SPANS, TAIL_SPANS = 23, 11  # lengthwise segments of a loop, and of a tail up to its notch
MAX_SAG = 0.00025  # furthest a straight stretch of ribbon outline may stray from the curve it stands for
UV_LIMIT = math.cos(math.radians(60.0))  # unwrap_prop_uvs groups faces within 60 degrees of a projection
S45 = math.sqrt(0.5)

# Azimuth 0 is the box's own +X and -90 its front.
# loops: (azimuth, lower strand angle, upper strand angle, length, roll); tails: (azimuth, length).
# Roll turns a loop's upper face to the front: positive on the right side, negative on the left.
GIFTS = (
    {
        "tag": "crimson",
        "centre": (-0.113, 0.089),
        "yaw": 4.0,
        "size": (0.215, 0.180, 0.248),
        "lid_drop": 0.046,
        "overhang": 0.0034,
        "ribbon": 0.026,
        "loops": (
            (31, -10, 31, 0.069, 8),
            (149, -10, 31, 0.070, -8),
            (211, -10, 31, 0.071, -4),
            (329, -10, 31, 0.070, 4),
            (-10, 41, 75, 0.064, 14),
            (190, 41, 75, 0.062, -14),
        ),
        "tails": ((-64, 0.094), (-116, 0.088)),
    },
    {
        "tag": "pine",
        "centre": (0.125, 0.030),
        "yaw": -11.0,
        "size": (0.175, 0.160, 0.150),
        "lid_drop": 0.034,
        "overhang": 0.0030,
        "ribbon": 0.021,
        "loops": (
            (-14, -10, 31, 0.061, 6),
            (194, -10, 31, 0.059, -6),
            (12, 43, 75, 0.052, 12),
            (168, 43, 75, 0.051, -12),
        ),
        "tails": ((-58, 0.078), (-121, 0.074)),
    },
    {
        "tag": "cream",
        "centre": (-0.045, -0.112),
        "yaw": 15.0,
        "size": (0.130, 0.120, 0.088),
        "lid_drop": 0.025,
        "overhang": 0.0026,
        "ribbon": 0.016,
        "loops": (
            (40, 0, 44, 0.044, 5),
            (140, 0, 44, 0.043, -5),
            (220, 0, 44, 0.045, -5),
            (320, 0, 44, 0.044, 5),
        ),
        "tails": ((-62, 0.056), (-118, 0.053)),
    },
)


def _smooth(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3.0 - 2.0 * x)


def _frame(azimuth):
    az = math.radians(azimuth)
    out = Vector((math.cos(az), math.sin(az), 0.0))
    return out, Vector((-out.y, out.x, 0.0)), Vector((0.0, 0.0, 1.0))


def _width(t):
    """Share of the full ribbon width: the edges fan out at the knot and ease into parallel."""
    t = min(max(t, 0.0), 1.0)
    return PINCH + (1.0 - PINCH) * t * (2.0 - t)


def _resample(path, halves, spans):
    """Keep spans + 1 dense samples so that every corner takes an equal share of the turning.

    Turns of the outline count double: they show as corners, while shading smooths a bend.
    """
    steps = [b - a for a, b in zip(path, path[1:])]
    edges = [math.atan2(b - a, step.length) for a, b, step in zip(halves, halves[1:], steps)]
    turned = [0.0]
    for a, b, c, d in zip(steps, steps[1:], edges, edges[1:]):
        turned.append(turned[-1] + math.hypot(a.angle(b), 2.0 * (d - c)))
    picked = [bisect_left(turned, turned[-1] * k / spans) for k in range(spans)] + [len(path) - 1]
    return [path[i] for i in picked], [halves[i] for i in picked]


def _tangent(path, i):
    before = path[i] - path[i - 1] if i > 0 else Vector((0.0, 0.0))
    after = path[i + 1] - path[i] if i < len(path) - 1 else Vector((0.0, 0.0))
    return (before.normalized() + after.normalized()).normalized()


def _loft(name, rings, mat, place):
    """Skin equal-count closed rings and cap both ends."""
    bm = bmesh.new()
    rows = [[bm.verts.new(place @ p) for p in ring] for ring in rings]
    for a, b in zip(rows, rows[1:]):
        for i in range(len(a)):
            bm.faces.new((a[i - 1], a[i], b[i], b[i - 1]))
    bm.faces.new(rows[0])
    bm.faces.new(rows[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return new_mesh_object(name, bm, mat, auto_smooth_deg=50.0)


def _station(row, normal):
    """Face and back points of one ribbon station."""
    half = normal * (RIBBON_T / 2)
    return [p + half for p in row], [p - half for p in row]


def _ribbon(name, stations, mat, place, closed=False):
    """Solid ribbon through (face, back) stations that are 2 or 3 points across."""
    bm = bmesh.new()
    rows = [[[bm.verts.new(place @ p) for p in side] for side in station] for station in stations]
    for near, far in zip(rows, rows[1:] + rows[:1] if closed else rows[1:]):
        for a, b in zip(near, far):
            if len(a) == len(b):
                for i in range(len(a) - 1):
                    bm.faces.new((a[i], a[i + 1], b[i + 1], b[i]))
            else:
                (left, mid, right), (l2, r2) = (a, b) if len(a) == 3 else (b, a)
                for tri in ((left, mid, l2), (mid, r2, l2), (mid, right, r2)):
                    bm.faces.new(tri)
        for i in (0, -1):
            bm.faces.new((near[0][i], far[0][i], far[1][i], near[1][i]))
    if not closed:
        for side in (0, -1):
            edge = [face[side] for face, _ in stations]
            steps = [b - a for a, b in zip(edge, edge[1:])]
            sag = max(a.angle(b) * min(a.length, b.length) / 8 for a, b in zip(steps, steps[1:]))
            assert sag < MAX_SAG, f"{name} outline strays {sag * 1000:.2f} mm from its curve"
        for face, back in (rows[0], rows[-1]):
            for i in range(len(face) - 1):
                bm.faces.new((face[i], face[i + 1], back[i + 1], back[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return new_mesh_object(name, bm, mat, auto_smooth_deg=50.0)


def _box_ring(hx, hy, inset, z):
    x, y, c = hx - inset, hy - inset, max(CORNER - 0.6 * inset, 0.0003)
    outline = (
        (x, c - y), (x, y - c), (x - c, y), (c - x, y),
        (-x, y - c), (-x, c - y), (c - x, -y), (x - c, -y),
    )
    return [Vector((px, py, z)) for px, py in outline]


def _band(name, axis, body, lid, top, lip, width, rise, low, mat, place):
    """Ribbon loop hugging the lid, the step under its skirt, the body side and the underside."""
    step = lip - 1.7 * (lid - body)
    outer, inner = (EDGE + rise) * S45, (EDGE - TUCK) * S45
    face = [
        (lid - EDGE, top + rise),
        (lid - EDGE + outer, top - EDGE + outer),
        (lid + rise, top - EDGE),
        (lid + rise, lip),
        (body + rise, step),
        (body + rise, FLOOR + EDGE),
        (body - EDGE, low),
    ]
    back = [
        (lid - EDGE, top - TUCK),
        (lid - EDGE + inner, top - EDGE + inner),
        (lid - TUCK, top - EDGE),
        (lid - TUCK, lip + TUCK),
        (body - TUCK, step + TUCK),
        (body - TUCK, FLOOR + EDGE),
        (body - EDGE, FLOOR + TUCK),
    ]

    def rows(half):
        loop = half + [(-u, z) for u, z in reversed(half)]
        return [[Vector((u, s * width / 2, z)) for s in (-1, 1)] for u, z in loop]

    turn = Matrix.Rotation(math.radians(90.0 * axis), 4, "Z")
    return _ribbon(name, list(zip(rows(face), rows(back))), mat, place @ turn, closed=True)


def _loop(name, spec, w, hub, mat, place):
    """Teardrop loop rooted in the knot, pinched and pleated where the wrap gathers it."""
    azimuth, low, high, length, roll = spec
    mid, spread = math.radians((low + high) / 2), math.radians((high - low) / 2)
    out, across, up = _frame(azimuth)
    axis = out * math.cos(mid) + up * math.sin(mid)
    lift = up * math.cos(mid) - out * math.sin(mid)
    ray, root = Vector((math.cos(spread), math.sin(spread))), 0.16 * w
    upper = interpolate_bezier(
        Vector((length, 0.0)), Vector((length, 0.27 * length)), ray * 0.56 * length, ray * root, 256
    )
    strand = [Vector((p.x, -p.y)) for p in reversed(upper)] + upper[1:]
    path, halves = _resample(
        strand, [0.48 * w * _width((p.length - root) / (0.8 * length - root)) for p in strand], LOOP_SPANS
    )
    stations = []
    for i, (p, half) in enumerate(zip(path, halves)):
        tan, reach = _tangent(path, i), p.length / length
        turn = math.radians(roll) * _smooth(p.x / (0.9 * length))
        rise = lift * math.cos(turn) - across * math.sin(turn)
        side = across * math.cos(turn) + lift * math.sin(turn)
        normal = axis * tan.y - rise * tan.x  # away from the loop's opening
        centre = hub + axis * p.x + rise * p.y
        row = [centre - side * half, centre + side * half]
        pleat = 0.30 * w * math.sin(spread) * (1.0 - _smooth((reach - 0.10) / 0.34))
        if pleat > 0.0002:
            row.insert(1, centre - normal * pleat)
        stations.append(_station(row, normal))
    return _ribbon(name, stations, mat, place)


def _tail(name, spec, w, top, mat, place):
    """Tail from under the knot: over the bands, one wave, down onto the lid, V-notched end lifted."""
    azimuth, length = spec
    out, across, up = _frame(azimuth)
    notch = 0.42 * w
    root, rest = 0.26 * w, length - 1.2 * notch
    lay, touch, land = OVER + 0.0004 + RIBBON_T / 2, RIBBON_T / 2, 0.92 * rest

    def height(r):
        u = r / rest
        wave = math.sin(math.pi * min(max((u - 0.38) / 0.54, 0.0), 1.0)) ** 2
        lift = max(r - land, 0.0) / (length - land)
        return lay + (touch - lay) * _smooth((u - 0.45) / 0.35) + w * (0.15 * wave + 0.08 * lift * lift)

    radii = [root + (rest - root) * i / 255 for i in range(256)]
    path, halves = _resample(
        [Vector((r, height(r))) for r in radii],
        [0.48 * w * _width((r - root) / (0.6 * length)) for r in radii],
        TAIL_SPANS,
    )
    path.append(Vector((length, height(length))))
    halves.append(0.48 * w)
    stations = []
    for i, (p, half) in enumerate(zip(path, halves)):
        tan = _tangent(path, i)
        centre = out * p.x + up * (top + p.y)
        row = [centre - across * half, centre + across * half]
        if i == len(path) - 1:
            along = out * tan.x + up * tan.y
            row.insert(1, centre - along * notch)
        stations.append(_station(row, up * tan.x - out * tan.y))
    # Slant the cut outwards from face to back: an upright wall this thin unwraps to an island of its
    # own, under a pixel wide, and can bake black. Slanted, it stays in the island of the ribbon face.
    face, back = stations[-1]
    stations[-1] = face, [p + along * RIBBON_T for p in back]
    tail = _ribbon(name, stations, mat, place)
    walls = tail.data.polygons[-2:]
    assert all(wall.normal.z > UV_LIMIT for wall in walls), f"{name} notch walls leave the face's UV island"
    return tail


def _knot(name, w, top, mat, place):
    """Ribbon strip wrapped over the gathered centre: crisp side edges, dished ends, seated 1 mm into the lid."""
    rings = []
    for x, scale in ((-0.26, 0.86), (-0.30, 1.0), (0.30, 1.0), (0.26, 0.86)):
        a, h = scale * 0.43 * w, scale * (0.64 * w + 0.001)
        ring = []
        for i in range(12):
            c, s = a * math.cos(math.pi * i / 11), h * math.sin(math.pi * i / 11)
            d = math.hypot(c, s)  # ellipse stepped by normal angle, so the arch turns evenly
            ring.append(Vector((x * w, a * c / d, top - 0.001 + h * s / d)))
        rings.append(ring)
    return _loft(name, rings, mat, place)


def _probe(obj, cuts=0):
    """Collision tree of a finished mesh and its face centres; cuts sharpen where a contact lies."""
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    if cuts:
        bmesh.ops.subdivide_edges(bm, edges=bm.edges, cuts=cuts, use_grid_fill=True)
    tree, centres = BVHTree.FromBMesh(bm), [f.calc_center_median() for f in bm.faces]
    bm.free()
    return obj.name, tree, centres


def _gift(spec, paper, satin):
    """One box: hollow body, telescoping lid, two crossed bands and the bow, in that order."""
    tag, w = spec["tag"], spec["ribbon"]
    place = Matrix.Translation((*spec["centre"], 0.0)) @ Matrix.Rotation(math.radians(spec["yaw"]), 4, "Z")
    body = (spec["size"][0] / 2, spec["size"][1] / 2)
    lid = tuple(h + spec["overhang"] for h in body)
    top = spec["size"][2]
    lip, wall = top - spec["lid_drop"], spec["overhang"] - FIT
    rim = top - wall + FIT  # pressed into the lid's ceiling, so the lid is seated

    soft = EDGE * (1.0 - S45)
    parts = [
        _loft(f"{tag}_body", [
            _box_ring(*body, EDGE, FLOOR),
            _box_ring(*body, 0.0, FLOOR + EDGE),
            _box_ring(*body, 0.0, rim),
            _box_ring(*body, BOARD, rim),
            _box_ring(*body, BOARD, FLOOR + BOARD),
        ], paper, place),
        _loft(f"{tag}_lid", [
            _box_ring(*lid, EDGE, top),
            _box_ring(*lid, soft, top - soft),
            _box_ring(*lid, 0.0, top - EDGE),
            _box_ring(*lid, 0.0, lip + 0.0005),
            _box_ring(*lid, 0.0005, lip),
            _box_ring(*lid, wall, lip),
            _box_ring(*lid, wall, top - wall),
        ], paper, place),
    ]
    for axis, rise, low in ((0, UNDER, 0.0003), (1, OVER, 0.0)):
        parts.append(_band(
            f"{tag}_band_{axis}", axis, body[axis], lid[axis], top, lip, w, rise, low, satin, place
        ))

    hub = Vector((0.0, 0.0, top + OVER + 0.31 * w))
    bow = [_loop(f"{tag}_loop_{i}", s, w, hub, satin, place) for i, s in enumerate(spec["loops"])]
    bow += [_tail(f"{tag}_tail_{i}", s, w, top, satin, place) for i, s in enumerate(spec["tails"])]
    for (name_a, tree_a, spots), (name_b, tree_b, _) in combinations([_probe(o, 7) for o in bow], 2):
        reach = max(((spots[i] - place @ hub).length / w for i, _ in tree_a.overlap(tree_b)), default=0.0)
        assert reach < 0.35, f"{name_a} clips {name_b} outside the knot ({reach:.2f} ribbon widths out)"
    bands = [_probe(o)[1] for o in parts[2:]]
    for tail in bow[len(spec["loops"]):]:
        assert not any(_probe(tail)[1].overlap(band) for band in bands), f"{tail.name} cuts into a band"
    return parts + [_knot(f"{tag}_knot", w, top, satin, place)] + bow


def build() -> dict:
    finishes = (
        (
            mat_paper("crimson_paper", color=(0.42, 0.018, 0.030), seed=1.0),
            mat_plastic("gold_satin_ribbon", color=(0.70, 0.43, 0.12), roughness=0.34, seed=2.0),
        ),
        (
            mat_paper("pine_green_paper", color=(0.020, 0.110, 0.052), seed=3.0),
            mat_plastic("ivory_satin_ribbon", color=(0.86, 0.78, 0.64), roughness=0.36, seed=4.0),
        ),
        (
            mat_paper("cream_gold_paper", color=(0.74, 0.57, 0.31), seed=5.0),
            mat_plastic("crimson_satin_ribbon", color=(0.46, 0.012, 0.024), roughness=0.34, seed=6.0),
        ),
    )
    gifts = [_gift(spec, *finish) for spec, finish in zip(GIFTS, finishes)]
    # Bows stay inside their own lid outline, so boxes and bands decide the clearance.
    shells = [[_probe(part)[1] for part in gift[:4]] for gift in gifts]
    for one, two in combinations(shells, 2):
        assert not any(a.overlap(b) for a in one for b in two), "gift boxes intersect"
    return {"objects": [part for gift in gifts for part in gift], "glass_objects": []}
