"""Brass bankers lamp: original procedural geometry, CC0 1.0."""

import math
from bisect import bisect_left

import bmesh
from mathutils import Matrix, Vector

from pipeline import craft_lib as cl
from pipeline import pbr_materials as pm

# Shared datums in metres. Base, hub, yoke and shade pivot sit on one depth line.
AXIS_Y = -0.030
PIVOT_Z = 0.322
YOKE_Z = 0.284
RIM_Z = 0.298
SHADE_TOP = 0.380
SHADE_HALF = 0.119
GLASS_T = 0.003
ARM_Y = -0.014
BASE_X, BASE_Y, BASE_POWER = 0.088, 0.0575, 2.25
CORD_R = 0.0026
INLET_Z = 0.0108
COIL_X, COIL_Y, COIL_R = 0.074, 0.0565, 0.0355
PLUG_X, PLUG_Y, PLUG_Z = COIL_X + COIL_R, 0.0265, 0.0065
CHAIN_X = 0.076
CHAIN_TILT = math.radians(20.0)
CHAIN_BEND = 0.007
BEAD_PITCH = 0.0056
BEADS = 14
KNURL = (0.0070, 0.0061)
KNURL_FACE = 0.0054

PROP_META = {
    "id": "brass-bankers-lamp",
    "name_ja": "真鍮バンカーズランプ",
    "name_en": "Brass Bankers Lamp",
    "category": "lighting",
    "budget_tier": "medium",
    "tex_res": 1024,
    "tags": [
        "バンカーズランプ", "デスクランプ", "卓上照明", "真鍮", "ガラスシェード", "書斎", "図書館", "レトロ",
        "bankers lamp", "desk lamp", "brass", "emerald glass", "library", "study", "vintage", "lighting",
    ],
    "description_ja": (
        "段付きの真鍮台座からグースネックのアームが伸び、エメラルドグリーンのガラスシェードを支える、"
        "書斎や図書館の定番デスクランプです。ローレット付きのつまみねじ、どんぐり形の引き手が付いた"
        "ボールチェーン、束ねた布巻きコードとプラグまで、すべて立体で作り込んでいます。"
    ),
    "description_en": (
        "Classic library desk lamp: a stepped aged-brass base and gooseneck arm carry an emerald glass shade. "
        "The knurled thumbscrews, beaded pull chain with acorn finial, and coiled fabric cord with plug "
        "are all modelled as real geometry."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("ground_contact_felt_and_stepped_base", (0.055, -0.070, 0.014), (0.09, -0.19, 0.06)),
        ("pivot_thumbscrew_through_glass", (0.118, -0.030, 0.318), (0.15, -0.15, 0.03)),
        ("socket_bulb_yoke_and_pull_chain", (0.055, -0.045, 0.282), (0.05, -0.25, -0.10)),
        ("rear_grommet_coiled_cord_and_plug", (0.075, 0.035, 0.010), (0.13, 0.19, 0.15)),
    ],
    "cross_sections": [
        ("base_collar_arm_and_hub", "X", 0.0),
        ("yoke_pivots_socket_and_bulb", "Y", AXIS_Y),
    ],
}


def bridge(bm, a, b):
    """Skin two runs of vertices; where their counts differ, faces fan out from the coarser run."""
    spans = max(len(a), len(b)) - 1
    for i in range(spans):
        a0, a1 = (a[k * (len(a) - 1) // spans] for k in (i, i + 1))
        b0, b1 = (b[k * (len(b) - 1) // spans] for k in (i, i + 1))
        bm.faces.new(tuple(dict.fromkeys((a0, a1, b1, b0))))


def loft(name, rings, mat, smooth=35.0):
    """Skin rings into a closed solid; a ring may be coarser than its neighbour, down to a one-point pole."""
    bm = bmesh.new()
    loops = [[bm.verts.new(p) for p in ring] for ring in rings]
    for a, b in zip(loops, loops[1:]):
        bridge(bm, a + a[:1], b + b[:1])
    for cap in (loops[0], loops[-1]):
        if len(cap) > 1:
            bm.faces.new(cap)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return cl.new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth)


def turned(name, origin, axis, profile, segs, mat, smooth=35.0):
    """Turn (distance, radius) pairs about an axis; a (crest, valley) pair in either slot cuts flutes."""
    axis = Vector(axis).normalized()
    u = axis.orthogonal().normalized()
    v = axis.cross(u)
    rings = []
    for distance, radius in profile:
        if radius == 0.0:
            rings.append([Vector(origin) + axis * distance])
            continue
        distances = distance if isinstance(distance, tuple) else (distance, distance)
        radii = radius if isinstance(radius, tuple) else (radius, radius)
        ring = []
        for i in range(segs):
            a = math.tau * i / segs
            spoke = (u * math.cos(a) + v * math.sin(a)) * radii[i % 2]
            ring.append(Vector(origin) + axis * distances[i % 2] + spoke)
        rings.append(ring)
    return loft(name, rings, mat, smooth)


def tube(name, points, radii, segs, mat):
    """Sweep a round section along a polyline, carrying the frame forward so it never twists."""
    side = None
    rings = []
    for i, p in enumerate(points):
        tangent = Vector()
        if i > 0:
            tangent += (p - points[i - 1]).normalized()
        if i < len(points) - 1:
            tangent += (points[i + 1] - p).normalized()
        tangent.normalize()
        side = tangent.orthogonal() if side is None else side - tangent * side.dot(tangent)
        side.normalize()
        up = tangent.cross(side)
        ring = []
        for k in range(segs):
            a = math.tau * k / segs
            ring.append(p + (side * math.cos(a) + up * math.sin(a)) * radii[i])
        rings.append(ring)
    return loft(name, rings, mat, smooth=80.0)


def bezier(p0, p1, p2, p3, steps):
    """Cubic samples after p0, up to and including p3."""
    points = []
    for i in range(1, steps + 1):
        t = i / steps
        s = 1.0 - t
        points.append(p0 * s ** 3 + p1 * (3 * s * s * t) + p2 * (3 * s * t * t) + p3 * t ** 3)
    return points


def ease(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3.0 - 2.0 * t)


def oval(inset, z, segs):
    """Ring parallel to the base outline, with its normals crowded toward the tight +X and -X ends."""
    m = BASE_POWER / (BASE_POWER - 1.0)
    ring = []
    for i in range(segs):
        a = math.tau * (i + 0.5) / segs
        a -= 0.2 * math.sin(2.0 * a)
        c, s = math.cos(a), math.sin(a)
        k = ((BASE_X * abs(c)) ** m + (BASE_Y * abs(s)) ** m) ** (-1.0 / m)
        x = math.copysign((abs(c) * BASE_X ** BASE_POWER * k) ** (m - 1.0), c)
        y = math.copysign((abs(s) * BASE_Y ** BASE_POWER * k) ** (m - 1.0), s)
        ring.append((x - inset * c, AXIS_Y + y - inset * s, z))
    return ring


def even_bends(path, spans):
    """Thin a dense path to points that share its total turning equally, so the curves get the rings."""
    turning = [0.0]
    for a, b, c in zip(path, path[1:], path[2:]):
        turning.append(turning[-1] + (b - a).angle(c - b))
    picks = [bisect_left(turning, turning[-1] * i / spans) for i in range(1, spans)]
    return [path[0]] + [path[k] for k in picks] + [path[-1]]


def gooseneck(mat):
    """S-curve sweeping back from the base, then a quarter turn forward into the hub."""
    foot = Vector((0.0, ARM_Y, 0.030))
    neck = Vector((0.0, ARM_Y, 0.054))
    back = Vector((0.0, 0.047, 0.236))
    path = [neck]
    path += bezier(neck, neck + Vector((0.0, 0.0, 0.076)), back - Vector((0.0, 0.0, 0.086)), back, 180)
    for i in range(1, 181):
        a = math.radians(0.5 * i)
        path.append(Vector((0.0, -0.001 + 0.048 * math.cos(a), 0.236 + 0.048 * math.sin(a))))
    points = [foot] + even_bends(path, 20) + [Vector((0.0, -0.026, YOKE_Z))]
    run = [0.0]
    for a, b in zip(points, points[1:]):
        run.append(run[-1] + (b - a).length)
    radii = [0.0062 - 0.0012 * s / run[-1] for s in run]
    return tube("gooseneck_arm", points, radii, 10, mat)


def yoke(mat):
    """Flat brass strap bent into a U; its uprights bear on the inside of the glass end walls."""
    reach, bend, steps = 0.1150, 0.014, 5
    half = [(reach, PIVOT_Z + 0.0075, 1.0, 0.0)]
    for i in range(steps + 1):
        a = -math.radians(90.0) * i / steps
        c, s = math.cos(a), math.sin(a)
        half.append((reach - bend + bend * c, YOKE_Z + bend + bend * s, c, s))
    path = half + [(-x, z, -nx, nz) for x, z, nx, nz in reversed(half)]
    w, t, cut = 0.0045, 0.0012, 0.0007
    section = [
        (w, cut - t), (w, t - cut), (w - cut, t), (cut - w, t),
        (-w, t - cut), (-w, cut - t), (cut - w, -t), (w - cut, -t),
    ]
    rings = [[(x + nx * d, AXIS_Y + b, z + nz * d) for b, d in section] for x, z, nx, nz in path]
    return loft("shade_yoke", rings, mat)


def shade(mat):
    """Half-round glass cowl: insetting one section along its normals rolls the corners at an even wall."""
    corner, bends, arcs = 0.026, 6, 20
    height = SHADE_TOP - RIM_Z
    section = []
    for i in range(arcs + 1):
        a = math.pi * i / arcs
        ny, nz = -math.cos(a), math.sin(a)
        depth = 0.065 if ny < 0.0 else 0.060
        k = 1.0 / math.hypot(depth * ny, height * nz)
        section.append((AXIS_Y + depth * depth * ny * k, RIM_Z + height * height * nz * k, ny, nz))

    def outlines(thickness, step):
        """Section outlines from end wall to end wall; only the outer dome keeps every arc point."""
        rows = []
        for side in (-1, 1):
            for i in range(0, bends + 1, step):
                a = math.radians(90.0) * (i / bends - (side < 0))
                x = side * (SHADE_HALF - corner) + (corner - thickness) * math.sin(a)
                inset = corner - (corner - thickness) * math.cos(a)
                skip = 1 if step == 1 and abs(a) < math.radians(50.0) else 2
                rows.append([(x, y - inset * ny, z - inset * nz) for y, z, ny, nz in section[::skip]])
        return rows

    def rim(rows):
        return [row[0] for row in rows] + [row[-1] for row in reversed(rows)]

    bm = bmesh.new()
    rims = []
    # The inner wall shows only from below, so it takes every second station of the outer one.
    for thickness, step in ((0.0, 1), (GLASS_T, 2)):
        rows = [[bm.verts.new(p) for p in row] for row in outlines(thickness, step)]
        for a, b in zip(rows, rows[1:]):
            bridge(bm, a, b)
        bm.faces.new(rows[0])
        bm.faces.new(rows[-1])
        rims.append(rim(rows))
    lip = [bm.verts.new((x, y, z - 0.001)) for x, y, z in rim(outlines(GLASS_T / 2.0, 1))]
    for loop in rims:
        bridge(bm, loop + loop[:1], lip + lip[:1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return cl.new_mesh_object("emerald_glass_shade", bm, mat=mat, auto_smooth_deg=75.0)


def thumbscrew(name, origin, axis, seat, length, mat):
    """Straight-knurled head whose stud runs 8 mm back into the part it clamps."""
    end = seat + length
    # Crests and valleys both stop on one 45-degree chamfer cone, so every face is flat and shades cleanly.
    rim = tuple(end - (r - KNURL_FACE) for r in KNURL)
    return [
        turned(name + "_stud", origin, axis, [(seat - 0.008, 0.0026), (seat + 0.002, 0.0026)], 6, mat),
        turned(
            name + "_head", origin, axis,
            [(seat - 0.0003, KNURL), (rim, KNURL), (end, KNURL_FACE)], 24, mat, 25.0,
        ),
    ]


def chain_point(s):
    """Position at arc length s: a short bend out of the socket spout, then plumb."""
    spout = 0.0240
    a = min(CHAIN_TILT + s / CHAIN_BEND, math.pi / 2)
    drop = max(0.0, s - CHAIN_BEND * (math.pi / 2 - CHAIN_TILT))
    y = AXIS_Y - spout * math.cos(CHAIN_TILT) - CHAIN_BEND * (math.sin(a) - math.sin(CHAIN_TILT))
    z = PIVOT_Z - spout * math.sin(CHAIN_TILT) + CHAIN_BEND * (math.cos(a) - math.cos(CHAIN_TILT)) - drop
    return Vector((CHAIN_X, y, z))


def pull_chain(mat):
    """Spout on the socket, ball chain on a continuous wire, acorn finial closed over the last ball."""
    end = BEAD_PITCH * (BEADS - 1)
    bm = bmesh.new()
    for i in range(BEADS):
        bmesh.ops.create_icosphere(
            bm, subdivisions=1, radius=0.0022, matrix=Matrix.Translation(chain_point(BEAD_PITCH * i))
        )
    wire = [chain_point(s) for s in (0.0, 0.0043, 0.0086, end)]
    acorn = [
        (0.0003, 0.0025), (0.0030, 0.0029), (0.0043, 0.0060), (0.0082, 0.0065),
        (0.0092, 0.0054), (0.0150, 0.0051), (0.0205, 0.0034), (0.0238, 0.0012), (0.0250, 0.0),
    ]
    return [
        turned(
            "chain_spout", (CHAIN_X, AXIS_Y, PIVOT_Z), (0.0, -math.cos(CHAIN_TILT), -math.sin(CHAIN_TILT)),
            [(0.0110, 0.0034), (0.0205, 0.0032), (0.0237, 0.0045)], 8, mat, 50.0,
        ),
        cl.new_mesh_object("chain_balls", bm, mat=mat, auto_smooth_deg=80.0),
        tube("chain_wire", wire, [0.0008] * 4, 4, mat),
        turned("acorn_finial", chain_point(end), (0.0, 0.0, -1.0), acorn, 10, mat, 45.0),
    ]


def cord(mat):
    """Grommet to floor, two and a third stacked turns, then down into the plug."""
    layer = 1.8 * CORD_R  # five-sided section is 1.81 r tall, so stacked turns touch
    entry = math.radians(110.0)
    join = Vector((COIL_X + COIL_R * math.cos(entry), COIL_Y + COIL_R * math.sin(entry), 0.0))
    heading = Vector((math.sin(entry), -math.cos(entry), 0.0))
    mouth = Vector((0.0, 0.0375, 0.0))
    points = [Vector((0.0, 0.018, INLET_Z)), Vector((0.0, mouth.y, INLET_Z))]
    lead_steps = 6
    lead = bezier(mouth, mouth + Vector((0.0, 0.030, 0.0)), join - heading * 0.030, join, lead_steps)
    for i, p in enumerate(lead, 1):
        points.append(Vector((p.x, p.y, INLET_Z + (CORD_R - INLET_Z) * ease(i / lead_steps / 0.7))))

    sweep, steps = 830.0, 66
    for i in range(1, steps + 1):
        turn = sweep * i / steps
        a = entry - math.radians(turn)
        # Each turn climbs onto the one below just before it would meet the incoming lead.
        z = CORD_R + layer * (ease((turn - 285.0) / 50.0) + ease((turn - 645.0) / 50.0))
        points.append(Vector((COIL_X + COIL_R * math.cos(a), COIL_Y + COIL_R * math.sin(a), z)))

    top = points[-1]
    for run in (0.012, 0.026, 0.035):
        z = top.z + (PLUG_Z - top.z) * ease((run - 0.008) / 0.026)
        points.append(Vector((PLUG_X, top.y - run, z)))
    return tube("braided_cord", points, [CORD_R] * len(points), 5, mat)


def plug(body_mat, blade_mat):
    """Moulded two-blade plug lying flat, inlet toward the coil."""
    rings = []
    for run, w, h in (
        (0.0000, 0.0034, 0.0034), (0.0100, 0.0042, 0.0042), (0.0130, 0.0096, 0.0056),
        (0.0170, 0.0115, 0.0065), (0.0340, 0.0115, 0.0065), (0.0368, 0.0100, 0.0052),
    ):
        c = 0.45 * h
        outline = (
            (w - c, -h), (w, c - h), (w, h - c), (w - c, h),
            (c - w, h), (-w, h - c), (-w, c - h), (c - w, -h),
        )
        rings.append([(PLUG_X + x, PLUG_Y - run, PLUG_Z + z) for x, z in outline])
    parts = [loft("plug_body", rings, body_mat, 50.0)]
    for side in (-1, 1):
        blade = []
        for run, h in ((0.0318, 0.0032), (0.0510, 0.0032), (0.0525, 0.0020)):
            corners = ((-0.00075, -h), (0.00075, -h), (0.00075, h), (-0.00075, h))
            blade.append([(PLUG_X + side * 0.00635 + x, PLUG_Y - run, PLUG_Z + z) for x, z in corners])
        parts.append(loft("plug_blade_" + ("r" if side > 0 else "l"), blade, blade_mat))
    return parts


def build() -> dict:
    aged = pm.mat_metal("bankers_aged_brass", kind="aged_brass", wear=0.22, seed=3.0)
    bright = pm.mat_metal("bankers_polished_brass", kind="brass", wear=0.10, seed=7.0)
    felt = pm.mat_fabric("bankers_felt", color=(0.030, 0.045, 0.036), weave="velvet", seed=1.0)
    braid = pm.mat_fabric("bankers_braided_cord", color=(0.115, 0.066, 0.034), weave="canvas", seed=5.0)
    moulded = pm.mat_plastic("bankers_plug", color=(0.045, 0.032, 0.026), roughness=0.34, seed=2.0)
    glow = pm.mat_emissive("bankers_bulb", color=(1.0, 0.78, 0.46), strength=3.5)
    emerald = pm.mat_glass("bankers_emerald_glass", color=(0.001, 0.29, 0.065), roughness=0.05, ior=1.5)
    # FBX drops transmission and mat_glass caps alpha, so the green rides on base colour plus alpha instead.
    glass = next(n for n in emerald.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs
    glass["Transmission Weight"].default_value = 0.0
    glass["Alpha"].default_value = 0.72
    glass["Specular IOR Level"].default_value = 0.5
    glass["Coat Weight"].default_value = 0.85

    pivot = (0.0, AXIS_Y, PIVOT_Z)
    base_profile = (
        (0.0030, 0.0025), (0.0000, 0.0050), (0.0000, 0.0165), (0.0018, 0.0188),
        (0.0092, 0.0202), (0.0112, 0.0275), (0.0132, 0.0296), (0.0300, 0.0352),
    )
    parts = [
        # The felt's upper edge is buried in the base, so every second point is enough there.
        loft("felt_pad", [oval(0.0045, 0.0, 40), oval(0.0045, 0.0050, 40)[::2]], felt),
        loft("stepped_base", [oval(inset, z, 40) for inset, z in base_profile], aged),
        turned(
            "arm_collar", (0.0, ARM_Y, 0.0), (0.0, 0.0, 1.0),
            [(0.0300, 0.0165), (0.0405, 0.0165), (0.0425, 0.0150), (0.0475, 0.0094), (0.0545, 0.0080)], 16, aged,
        ),
        gooseneck(aged),
        turned(
            "yoke_hub", (0.0, AXIS_Y, 0.0), (0.0, 0.0, 1.0),
            [(0.2735, 0.0062), (0.2755, 0.0085), (0.2925, 0.0085), (0.2945, 0.0062)], 14, aged,
        ),
        yoke(aged),
        turned("socket_nipple", pivot, (1.0, 0.0, 0.0), [(0.0980, 0.0045), (0.1150, 0.0045)], 10, bright, 45.0),
        turned(
            "lamp_socket", pivot, (1.0, 0.0, 0.0),
            [(0.0555, 0.0150), (0.0600, 0.0158), (0.0625, 0.0140), (0.0890, 0.0140),
             (0.0915, 0.0154), (0.0965, 0.0138), (0.1005, 0.0070)], 20, bright,
        ),
        turned(
            "edison_bulb", pivot, (1.0, 0.0, 0.0),
            [(0.0600, 0.0105), (0.0500, 0.0112), (0.0340, 0.0148), (0.0160, 0.0186), (-0.0020, 0.0202),
             (-0.0144, 0.0192), (-0.0255, 0.0163), (-0.0344, 0.0119), (-0.0400, 0.0062), (-0.0420, 0.0)],
            12, glow, 60.0,
        ),
        turned(
            "cord_grommet", (0.0, 0.0, INLET_Z), (0.0, 1.0, 0.0),
            [(0.0230, 0.0052), (0.0285, 0.0052), (0.0296, 0.0042), (0.0375, 0.0033)], 12, bright,
        ),
        cord(braid),
    ]
    parts += pull_chain(bright)
    parts += plug(moulded, bright)
    parts += thumbscrew("hub_screw", (0.0, AXIS_Y, YOKE_Z), (0.0, -1.0, 0.0), 0.0084, 0.0116, bright)
    for name, side in (("left", -1.0), ("right", 1.0)):
        axis = (side, 0.0, 0.0)
        parts.append(turned(name + "_washer", pivot, axis, [(0.1187, 0.0080), (0.1205, 0.0080)], 14, aged))
        parts += thumbscrew(name + "_screw", pivot, axis, 0.1204, 0.0146, bright)

    return {"objects": parts, "glass_objects": [shade(emerald)]}
