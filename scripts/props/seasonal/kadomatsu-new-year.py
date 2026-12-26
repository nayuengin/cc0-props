"""New Year kadomatsu: three hollow diagonally cut culms rooted in a rope-bound straw drum with pine sprigs."""

import math

import bmesh
from mathutils import Vector

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import _add_obj_coord, _init_mat, _mix_color, mat_foliage, mat_wood

PROP_META = {
    "id": "kadomatsu-new-year",
    "name_ja": "お正月飾り・門松（竹と藁巻き）",
    "name_en": "Japanese New Year Kadomatsu",
    "category": "seasonal",
    "budget_tier": "medium",
    "tex_res": 1024,
    "tags": [
        "門松", "お正月", "正月", "正月飾り", "青竹", "竹", "若松", "松", "藁", "紅白", "縁起物", "玄関", "冬",
        "kadomatsu", "new year", "bamboo", "pine", "straw", "rope", "japanese", "entrance", "winter", "seasonal",
    ],
    "description_ja": (
        "お正月の玄関を飾る門松です。斜めに切った青竹を三本、段違いに立て、足元に若松を添えました。"
        "藁巻きの胴には紅白の縄を結んでいます。左右一対で飾るときは、二つ並べてお使いください。"
    ),
    "description_en": (
        "A Japanese New Year decoration for an entrance. Pine sprigs frame three bamboo stalks with slanted "
        "cuts at different heights. A red and white cord ties the straw wrapping in place. "
        "Place one on each side of a doorway for a traditional pair."
    ),
    "collider_mode": "grounded_convex",
    "closeup_targets": [
        ("hollow_slanted_cut", (0.0, 0.020, 0.565), (0.070, -0.240, 0.110)),
        ("rope_hitch", (0.0, -0.126, 0.098), (0.080, -0.220, 0.060)),
        ("splices_from_below", (0.010, -0.114, 0.107), (0.144, -0.115, -0.052)),
        ("straw_drum_ground_contact", (0.070, -0.095, 0.010), (0.120, -0.220, 0.050)),
    ],
    "cross_sections": [
        ("red_splice_and_culms", "X", 0.0102),
        ("white_splice_and_culms", "X", -0.0043),
    ],
}

TAU = math.tau
FRONT = -math.pi / 2.0
Z_AXIS = Vector((0.0, 0.0, 1.0))

# Culms as (tag, x, y, radius, lowest lip of the cut, node heights, yaw); heights above the rim run 7:5:3.
SLOPE = 1.5
CULMS = (
    ("tall", 0.0, 0.034, 0.031, 0.520, (0.275, 0.478), 0.0),
    ("middle", -0.0325, -0.022, 0.030, 0.405, (0.222, 0.368), math.radians(-8.0)),
    ("short", 0.0325, -0.022, 0.029, 0.290, (0.254,), math.radians(8.0)),
)
CULM_N, MOUTH_N = 24, 32

STRAW_N, WALL_N = 96, 24
STRAW = ((0.0, 0.1190), (0.100, 0.1130), (0.185, 0.1215))
SOIL_Z = 0.169

ROPE_Z, ROPE_TURNS, ROPE_STEPS = 0.100, 5, 11
ROPE_N = ROPE_TURNS * ROPE_STEPS
# Two short intervals on top of the winding carry the spliced red and white ends.
STATIONS = (0, 0.14, 0.5, 0.86, *range(1, ROPE_N), ROPE_N - 0.86, ROPE_N - 0.5, ROPE_N - 0.14)
SPLICES = ((1, 4), (len(STATIONS) - 3, 6))
# Pairs of centreline positions in mm (X, front reach, height), starting at the splice.
CORDS = (
    ((7.1, 128.8, 113.3), (-7.1, 120.2, 113.3)),
    ((7.5, 130.9, 118.3), (-7.6, 123, 119.7)),
    ((7.5, 136.0, 120.5), (-8.3, 133, 123.7)),
    ((6.7, 141.1, 118.3), (-8, 143, 123.4)),
    ((5.4, 143.2, 113.3), (-7, 150, 119.7)),
    ((3.4, 143.2, 106.5), (-4.8, 153.5, 109.5)),
    ((0, 143.2, 100), (0, 153.5, 100)),
    ((-4, 142.5, 92), (4, 152, 92)),
    ((-8, 138.5, 83), (8, 144.5, 83)),
    ((-12, 133.5, 74), (12, 136.5, 74)),
    ((-16, 128, 60), (16, 128, 60)),
    ((-20, 125, 39), (20, 125, 39)),
    ((-22, 125, 20), (22, 125, 20)),
    ((-22, 125, 17), (22, 125, 17)),
)

# Sprigs as (azimuth, tilt from vertical, length above soil), degrees and metres.
SPRIGS = ((-90, 32, 0.062), (-20, 28, 0.094), (50, 23, 0.115), (130, 24, 0.109), (200, 29, 0.095))
NEEDLE_PAIRS = 24


def finish(name, bm, mat, smooth):
    # Preserve ring order through the normalizer's triangulation of end caps.
    order = bm.verts.layers.int.new("sweep_index")
    for i, v in enumerate(bm.verts[:]):
        if v.link_edges:
            v[order] = i
        else:
            # The centre vertex of each 2x2 splice opening has no incident edges.
            bm.verts.remove(v)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return new_mesh_object(name, bm, mat, auto_smooth_deg=smooth, weighted_normal=False)


def add_ring(bm, points):
    return [bm.verts.new(p) for p in points]


def quads(bm, loop_a, loop_b, phase=None, omit=()):
    n = len(loop_a)
    for i in range(n):
        if i in omit:
            continue
        j = (i + 1) % n
        face = bm.faces.new((loop_a[i], loop_a[j], loop_b[j], loop_b[i]))
        if phase:
            layer, start, end, turns = phase
            for loop, u, v in zip(face.loops, (i, i + 1, i + 1, i), (start, start, end, end)):
                loop[layer] = TAU * (v + turns * u / n)


def bridge(bm, loop_a, turn_a, loop_b, turn_b):
    """Stitch two loops of different vertex counts with one triangle band, matching them by angle."""
    na, nb = len(loop_a), len(loop_b)
    ta, tb = [*turn_a, turn_a[0] + TAU], [*turn_b, turn_b[0] + TAU]
    i = j = 0
    while i < na or j < nb:
        if j == nb or (i < na and ta[i + 1] <= tb[j + 1]):
            bm.faces.new((loop_a[i], loop_a[(i + 1) % na], loop_b[j % nb]))
            i += 1
        else:
            bm.faces.new((loop_a[i % na], loop_b[(j + 1) % nb], loop_b[j]))
            j += 1


def even_turn(count):
    return [FRONT + TAU * k / count for k in range(count)]


def make_culm(tag, x, y, r, lip, nodes, yaw, green, pale):
    """The green skin, sloped cut and pale inner wall share the same rim."""
    trunk, mouth = even_turn(CULM_N), even_turn(MOUTH_N)
    septum = nodes[-1] + 0.002

    def level(rad, z):
        return [(x + rad * math.cos(t + yaw), y + rad * math.sin(t + yaw), z) for t in trunk]

    def cut(rad):
        return [
            (x + rad * math.cos(t + yaw), y + rad * math.sin(t + yaw), lip + SLOPE * (r + rad * math.sin(t)))
            for t in mouth
        ]

    bm = bmesh.new()
    stack = [(r, 0.022)]
    for z in nodes:
        stack += [(r, z - 0.0045), (r + 0.0024, z), (r, z + 0.0060)]
    loops = [add_ring(bm, level(rad, z)) for rad, z in stack]
    for a, b in zip(loops, loops[1:]):
        quads(bm, a, b)
    outer, inner = add_ring(bm, cut(r)), add_ring(bm, cut(r - 0.0064))
    floor = add_ring(bm, level(r - 0.0068, septum))
    bridge(bm, loops[-1], trunk, outer, mouth)
    bm.faces.new(loops[0])
    quads(bm, outer, inner)
    bridge(bm, floor, trunk, inner, mouth)
    bm.faces.new(floor)
    obj = finish(f"kadomatsu_culm_{tag}", bm, green, 31.0)
    obj.data.materials.append(pale)
    return obj


def make_drum(mat):
    """Thick-walled straw drum: rippled bundles outside, cinched under the rope, with uneven cut ends."""
    turn, wall = even_turn(STRAW_N), even_turn(WALL_N)
    bm = bmesh.new()
    grain = bm.loops.layers.float.new("fibre_phase")
    loops = []
    for z, rad in STRAW:
        ring = []
        for k, t in enumerate(turn):
            bundle = (-0.0040, 0.0010, 0.0028, 0.0010)[k % 4] + 0.0007 * math.sin(1.7 * k)
            reach = rad + bundle * (0.38 if z == ROPE_Z else 1.0)
            ragged = (0.0045 * math.sin(k * 1.1) + 0.0025 * math.sin(k * 2.7)) if z == STRAW[-1][0] else 0.0
            ring.append((reach * math.cos(t), reach * math.sin(t), z + ragged))
        loops.append(add_ring(bm, ring))
    for k, (a, b) in enumerate(zip(loops, loops[1:])):
        quads(bm, a, b, (grain, k * 0.34, (k + 1) * 0.34, 176))
    cut = even_turn(WALL_N * 2)
    rim = add_ring(bm, [
        (0.1005 * math.cos(t), 0.1005 * math.sin(t), 0.183 + 0.004 * math.sin(i * 1.93))
        for i, t in enumerate(cut)
    ])
    floor = add_ring(bm, [(0.1005 * math.cos(t), 0.1005 * math.sin(t), 0.010) for t in wall])
    bridge(bm, rim, cut, loops[-1], turn)
    bridge(bm, floor, wall, rim, cut)
    bm.faces.new(floor)
    bm.faces.new(loops[0])
    return finish("kadomatsu_straw_drum", bm, mat, 47.0)


def make_soil(mat):
    """Soil plug keyed into the drum wall and mounded around the culms."""
    turn = even_turn(WALL_N)
    bm = bmesh.new()
    loops = [
        add_ring(bm, [(rad * math.cos(t), rad * math.sin(t), z) for t in turn])
        for rad, z in ((0.1020, 0.0095), (0.1020, SOIL_Z - 0.004))
    ]
    for a, b in zip(loops, loops[1:]):
        quads(bm, a, b)
    peak = bm.verts.new((0.0, 0.0, SOIL_Z + 0.005))
    for i in range(WALL_N):
        bm.faces.new((loops[-1][i], loops[-1][(i + 1) % WALL_N], peak))
    bm.faces.new(loops[0])
    return finish("kadomatsu_soil", bm, mat, 50.0)


def splice_loop(station, edge):
    """Perimeter of a 2x2 opening, starting on the right and walking counter-clockwise."""
    a = 12 * station + edge
    return (a + 25, a + 26, a + 14, a + 2, a + 1, a, a + 12, a + 24)


def make_rope(red, white):
    """Twist two plies around the straw, then continue each into a hanging end with a shared eight-edge root."""
    half = ((0, -3.5), (5.7, -6.6), (10.6, -4.9), (12.5, 0), (10.6, 4.9), (5.7, 6.6))
    profile = half + tuple((-x, -y) for x, y in half)
    bm = bmesh.new()
    grain = bm.loops.layers.float.new("fibre_phase")
    loops = []
    for k in STATIONS:
        psi = FRONT + TAU * k / ROPE_N
        radial = Vector((math.cos(psi), math.sin(psi), 0.0))
        c, s = math.cos(TAU * k / ROPE_STEPS), math.sin(TAU * k / ROPE_STEPS)
        section = [(u * c - v * s, v * c + u * s) for u, v in profile]
        radius = 0.113 - min(x for x, z in section) * 0.001
        loops.append(add_ring(bm, [
            radial * (radius + x * 0.001) + Z_AXIS * (ROPE_Z + z * 0.001) for x, z in section
        ]))
    openings = {row: range(i, i + 2) for k, i in SPLICES for row in (k, k + 1)}
    pitch = 116 / ROPE_N
    for k, a in enumerate(loops):
        end = STATIONS[k + 1] if k + 1 < len(loops) else ROPE_N
        quads(bm, a, loops[(k + 1) % len(loops)], (grain, pitch * STATIONS[k], pitch * end, 6), openings.get(k, ()))

    winding = [v for ring in loops for v in ring]
    for strand, opening in enumerate(SPLICES):
        root = [winding[i] for i in splice_loop(*opening)]
        points = [Vector((x, -reach, z)) * 0.001 for x, reach, z in (p[strand] for p in CORDS)]
        radii = [0.0047] * 4 + [0.005] * (len(points) - 6) + [0.0063, 0.0061]
        sweep_cord(bm, grain, points, radii, Vector((1.0, 0.0, 0.0)), 8, root)
    obj = finish("kadomatsu_cinched_rope", bm, red, 78.0)
    obj.data.materials.append(white)
    return obj


def sweep_cord(bm, grain, points, radii, ref, sides, root=None):
    """Start a swept tube on an existing boundary or cap its base when free-standing."""
    last = len(points) - 1
    loops = []
    for i, (p, r) in enumerate(zip(points, radii)):
        tangent = (points[min(i + 1, last)] - points[max(i - 1, 0)]).normalized()
        if i == 0 and root:
            tangent = Z_AXIS
        normal = (ref - tangent * ref.dot(tangent)).normalized()
        side = tangent.cross(normal)
        loops.append(add_ring(bm, [
            p + (normal * math.cos(TAU * k / sides) + side * math.sin(TAU * k / sides)) * r for k in range(sides)
        ]))
    start = 0.0
    for i, (a, b) in enumerate(zip(loops, loops[1:])):
        end = start + (points[i + 1] - points[i]).length / 0.0055
        quads(bm, a, b, (grain, start, end, 4))
        start = end
    if root:
        quads(bm, root, loops[0], (grain, -1.1, 0.0, 4))
    else:
        bm.faces.new(loops[0])
    bm.faces.new(loops[-1])


def make_cord(name, points, radii, ref, mat, sides=5):
    bm = bmesh.new()
    sweep_cord(bm, bm.loops.layers.float.new("fibre_phase"), points, radii, ref, sides)
    return finish(name, bm, mat, 80.0)


def blocked(p):
    """Keep the full needle clear of the rim and all three culms."""
    return (math.hypot(p.x, p.y) < 0.127 and p.z < 0.194) or any(
        math.hypot(p.x - x, p.y - y) < r + 0.005 for _, x, y, r, *_ in CULMS
    )


def make_sprig(index, azimuth, tilt, length, bark, needle):
    """Each pair grows from a common sheath and separates into two pointed blades."""
    psi, lean = math.radians(azimuth), math.radians(tilt)
    out = Vector((math.cos(psi), math.sin(psi), 0.0))
    across = Vector((-math.sin(psi), math.cos(psi), 0.0))
    foot = out * 0.080 + Z_AXIS * SOIL_Z
    grow = out * math.sin(lean) + Z_AXIS * math.cos(lean)
    lift = (grow * 0.8 + Z_AXIS * 0.35).normalized()
    knee = foot + grow * (length * 0.5)
    tip = knee + lift * (length * 0.5)
    stem = make_cord(
        f"kadomatsu_pine_stem_{index}", [foot - Z_AXIS * 0.031 - out * 0.004, foot, knee, tip],
        [0.0040, 0.0037, 0.0030, 0.0017], across, bark,
    )
    bm = bmesh.new()
    for k in range(NEEDLE_PAIRS):
        f = k / (NEEDLE_PAIRS - 1)
        s = 1 - (1 - 0.032 / length) * (1 - f) ** 1.35
        axis = grow if s < 0.5 else lift
        root = foot.lerp(knee, s * 2.0) if s < 0.5 else knee.lerp(tip, s * 2.0 - 1.0)
        binormal = axis.cross(across)
        reach = 0.080 + 0.007 * math.sin(k * 2.1 + index)
        for attempt in range(12):
            roll = math.radians(137.5 * k + 40.0 * index + 60.0 * attempt)
            splay = math.radians(max(34.0 - 21.0 * f - 2.0 * attempt, 8.0))
            spoke = across * math.cos(roll) + binormal * math.sin(roll)
            d = axis * math.cos(splay) + spoke * math.sin(splay)
            spread = axis.cross(spoke)
            ends = [d * (reach + sign * 0.0025) + spread * (sign * 0.0075) for sign in (-1, 1)]
            if not any(blocked(root + end * q) for end in ends for q in (0.0, 0.25, 0.5, 0.75, 1.0)):
                break
        else:
            raise ValueError(f"needle pair {k} of sprig {index} has no clear direction")
        a = spread.cross(d)
        base = add_ring(bm, [root - d * 0.001 + a * 0.0024, root - d * 0.001 - a * 0.0024, root + d * 0.016])
        for end in ends:
            apex = bm.verts.new(root + end)
            for q in range(3):
                bm.faces.new((base[q], base[(q + 1) % 3], apex))
    leaves = finish(f"kadomatsu_pine_needles_{index}", bm, needle, 0.0)
    for face in leaves.data.polygons:
        face.use_smooth = False
    return stem, leaves


def _unwrap(turns):
    """Keep each face on one side of the strip seam."""
    if max(turns) - min(turns) > 0.5:
        return [t + 1.0 if t < 0.5 else t for t in turns]
    return turns


def _disk(turns, x, y, r):
    return [(x + r * math.cos(TAU * t), y + r * math.sin(TAU * t)) for t in turns]


def _culm_uv(index, face, ids, heights):
    """Give each stalk separate skin, pith, bevelled cut and end-cap charts."""
    _, _, _, r, lip, nodes, _ = CULMS[index]
    outer = CULM_N * (1 + 3 * len(nodes))
    inner = outer + MOUTH_N
    floor = inner + MOUTH_N
    turns = [
        (i % CULM_N) / CULM_N if i < outer else
        ((i - outer) % MOUTH_N) / MOUTH_N if i < floor else (i - floor) / CULM_N
        for i in ids
    ]
    face.material_index = int(min(ids) >= outer)
    if max(ids) < CULM_N or min(ids) >= floor:
        x, y = ((979, 189), (915, 327), (977, 327))[index]
        return _disk(turns, x, y + 57 * face.material_index, 18)
    if min(ids) >= outer and max(ids) < floor:
        # Project onto the actual cut plane. Its long axis follows the slant.
        return [
            (689 + 128 * index - 55 * math.cos(TAU * t) * scale,
             589 + 30 * math.sin(TAU * t) * scale)
            for i, t in zip(ids, turns) for scale in [1.0 if i < inner else (r - 0.0064) / r]
        ]
    turns = _unwrap([(t + 0.5) % 1.0 for t in turns])
    top = lip + 2.0 * SLOPE * r
    if min(ids) >= inner:
        base = nodes[-1] + 0.002
        return [(634 + index * 128 + 110 * t, 444 + 96 * (z - base) / (top - base)) for t, z in zip(turns, heights)]
    y = (12, 158, 302)[index]
    return [(634 + 372 * (z - 0.022) / 0.591, y + 126 * t) for t, z in zip(turns, heights)]


def _winding_uv(face, ids):
    count = 12 * len(STATIONS)
    if max(ids) >= count:
        length = 8 * len(CORDS)
        strand = (max(ids) - count) // length
        root = splice_loop(*SPLICES[strand])
        local = [root.index(i) if i < count else 8 + i - count - strand * length for i in ids]
        face.material_index = strand
        return _cord_uv(local, 8, len(CORDS), 678, 745 + 58 * strand, 233, 35, 950)
    # Six edges per ply. The two grooves at section indices 0 and 6 are shared in 3D only.
    steps = len(STATIONS)
    turns = _unwrap([((i // 12 + steps // 2) % steps) / steps for i in ids])
    edges = [i % 12 for i in ids]
    white = max(edges) > 6
    face.material_index = int(white)
    strip = [(e - 6) % 12 if white else e for e in edges]
    return [(16 + 992 * t, 869 + 87 * white + 53 * k / 6) for t, k in zip(turns, strip)]


def _cord_uv(ids, sides, last, x, y, length, width, cap_x):
    stations = [i // sides for i in ids]
    turns = [(i % sides) / sides for i in ids]
    if min(stations) == max(stations):
        return _disk(turns, cap_x + (width if stations[0] else 0), y + width / 2, width / 3)
    return [(x + length * k / last, y + width * t) for k, t in zip(stations, _unwrap(turns))]


def _drum_uv(ids, heights):
    rim = 3 * STRAW_N
    floor = rim + 2 * WALL_N
    turns = [
        (i % STRAW_N) / STRAW_N if i < rim else
        (i - rim) / (2 * WALL_N) if i < floor else (i - floor) / WALL_N
        for i in ids
    ]
    if max(ids) < STRAW_N or min(ids) >= floor:
        return _disk(turns, 940 if min(ids) >= floor else 989, 680, 20)
    turns = _unwrap([(t + 0.5) % 1.0 for t in turns])
    if max(ids) < rim:
        return [(16 + 637 * t, 644 + 870 * z) for t, z in zip(turns, heights)]
    if min(ids) < rim:
        return [(16 + 637 * t, 824 if i < rim else 845) for t, i in zip(turns, ids)]
    return [(676 + 224 * t, 646 if i >= floor else 712) for t, i in zip(turns, ids)]


def _soil_uv(ids):
    turns = [(i % WALL_N) / WALL_N for i in ids]
    if max(ids) < WALL_N:
        return _disk(turns, 318, 535, 51)
    if min(ids) >= WALL_N:
        rim = _disk(turns, 130, 480, 106)
        return [(130, 480) if i == 2 * WALL_N else p for i, p in zip(ids, rim)]
    return [(260 + 336 * t, 364 if i < WALL_N else 447) for i, t in zip(ids, _unwrap(turns))]


def _needle_uv(index, ids):
    # Unfold the three long triangles around each blade tip as a fan, opening the narrow root.
    pair = min(ids) // 5
    blade = max(ids) % 5 - 3
    x, y = 16 + 25 * pair + 12 * blade, 16 + 65 * index
    base = ((0, 0), (4, 0), (7, 10), (10, 0))
    out = []
    for i in ids:
        k = i % 5
        if k == 0 and pair * 5 + 2 in ids:
            k = 3
        u, v = (5, 60) if i % 5 >= 3 else base[k]
        out.append((x + u, y + v))
    return out


def layout_uv0(opaque_objs):
    """Lay out both channels from the same non-overlapping charts in 1024-pixel space."""
    culms = {f"kadomatsu_culm_{c[0]}": i for i, c in enumerate(CULMS)}
    for obj in opaque_objs:
        mesh = obj.data
        order = mesh.attributes["sweep_index"]
        uv = mesh.uv_layers["UVMap"].data
        name = obj.name
        for face in mesh.polygons:
            ids = [order.data[i].value for i in face.vertices]
            if name in culms or name == "kadomatsu_straw_drum":
                z = [mesh.vertices[i].co.z for i in face.vertices]
                coords = _culm_uv(culms[name], face, ids, z) if name in culms else _drum_uv(ids, z)
            elif name == "kadomatsu_cinched_rope":
                coords = _winding_uv(face, ids)
            elif name == "kadomatsu_soil":
                coords = _soil_uv(ids)
            elif name.startswith("kadomatsu_pine_stem_"):
                index = int(name.rsplit("_", 1)[1])
                coords = _cord_uv(ids, 5, 3, 392, 475 + 30 * index, 157, 17, 569)
            else:
                coords = _needle_uv(int(name.rsplit("_", 1)[1]), ids)
            for k, (u, v) in zip(face.loop_indices, coords):
                uv[k].uv = u / 1024.0, v / 1024.0
        mesh.attributes.remove(order)
        _lightmap(mesh)
        mesh.update()


def _lightmap(mesh):
    channels = mesh.uv_layers
    for target, source in zip(channels["UVMap_Lightmap"].data, channels["UVMap"].data):
        target.uv = source.uv


def layout_lod1_uv0(lod1_objs):
    """Retain the splices and their helical colour boundaries while simplifying the culms and drum."""
    import bpy

    for obj in lod1_objs:
        if obj.name == "kadomatsu_cinched_rope_LOD1":
            obj.modifiers.clear()
            obj.data = bpy.data.objects["kadomatsu_cinched_rope"].data.copy()
        _lightmap(obj.data)
        obj.data.update()


def fibre_material(name, dark, light, scale, roughness, relief, ply=False):
    """Bake metre-scaled grain and optional continuous wrap coordinates into the shared PBR atlas."""
    mat, nt, bsdf, _ = _init_mat(name)
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 1.0
    noise.inputs["Detail"].default_value = 2.0
    nt.links.new(_add_obj_coord(nt, scale=scale), noise.inputs["Vector"])
    contrast = nt.nodes.new("ShaderNodeMapRange")
    contrast.inputs["From Min"].default_value = 0.32
    contrast.inputs["From Max"].default_value = 0.68
    nt.links.new(noise.outputs["Fac"], contrast.inputs["Value"])
    height = contrast.outputs["Result"]
    if ply:
        phase = nt.nodes.new("ShaderNodeAttribute")
        phase.attribute_name = "fibre_phase"
        wave = nt.nodes.new("ShaderNodeMath")
        wave.operation = "SINE"
        nt.links.new(phase.outputs["Fac"], wave.inputs[0])
        ridges = nt.nodes.new("ShaderNodeMath")
        ridges.operation = "MULTIPLY_ADD"
        ridges.use_clamp = True
        nt.links.new(wave.outputs[0], ridges.inputs[0])
        ridges.inputs[1].default_value = 0.34
        nt.links.new(height, ridges.inputs[2])
        height = ridges.outputs[0]
    nt.links.new(_mix_color(nt, height, dark, light), bsdf.inputs["Base Color"])
    rough = nt.nodes.new("ShaderNodeMapRange")
    rough.inputs["To Min"].default_value = roughness + 0.11
    rough.inputs["To Max"].default_value = roughness - 0.11
    nt.links.new(height, rough.inputs["Value"])
    nt.links.new(rough.outputs["Result"], bsdf.inputs["Roughness"])
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Distance"].default_value = relief
    bump.inputs["Strength"].default_value = 0.55
    nt.links.new(height, bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def build() -> dict:
    green = fibre_material("kadomatsu_bamboo_green", (0.067, 0.17, 0.028), (0.185, 0.355, 0.058),
                           (121, 121, 4), 0.38, 0.00028)
    pale = fibre_material("kadomatsu_bamboo_cut", (0.51, 0.365, 0.155), (0.87, 0.75, 0.45),
                          (128, 128, 6), 0.67, 0.00035)
    straw = fibre_material("kadomatsu_straw_mat", (0.28, 0.135, 0.036), (0.84, 0.62, 0.23),
                           (152, 152, 6), 0.71, 0.0016, ply=True)
    red = fibre_material("kadomatsu_rope_red", (0.34, 0.01, 0.012), (0.76, 0.038, 0.025),
                         (135, 135, 135), 0.64, 0.00085, ply=True)
    white = fibre_material("kadomatsu_rope_white", (0.55, 0.50, 0.41), (0.94, 0.91, 0.85),
                           (135, 135, 135), 0.64, 0.00085, ply=True)
    soil = fibre_material("kadomatsu_soil", (0.044, 0.021, 0.012), (0.235, 0.135, 0.057),
                          (115, 115, 115), 0.88, 0.0028)
    bark = mat_wood("kadomatsu_pine_bark", species="pine", finish="matte", wear=0.10, grain_axis="Z",
                    color_override=((0.190, 0.105, 0.056), (0.090, 0.046, 0.025)), seed=6.0)
    needle = mat_foliage("kadomatsu_pine_needle", color=(0.037, 0.188, 0.067), seed=7.0)

    objects = [make_drum(straw), make_soil(soil)]
    for culm in CULMS:
        objects.append(make_culm(*culm, green, pale))
    objects.append(make_rope(red, white))
    for index, (azimuth, tilt, length) in enumerate(SPRIGS):
        objects.extend(make_sprig(index, azimuth, tilt, length, bark, needle))
    return {"objects": objects, "glass_objects": []}
