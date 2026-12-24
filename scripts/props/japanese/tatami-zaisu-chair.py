"""Bentwood tatami zaisu floor chair: original procedural geometry, CC0 1.0."""

import math

import bmesh
from mathutils import Vector

from pipeline.craft_lib import make_beveled_box, new_mesh_object
from pipeline.pbr_materials import _init_mat, _mix_color, mat_fabric, mat_wood

PROP_META = {
    "id": "tatami-zaisu-chair",
    "name_ja": "曲げ木と畳クッションの座椅子",
    "name_en": "Bentwood Tatami Zaisu Floor Chair",
    "category": "japanese",
    "budget_tier": "medium",
    "tex_res": 2048,
    "tags": [
        "座椅子", "曲げ木", "座布団", "畳", "藍染め", "和室", "旅館",
        "zaisu", "floor chair", "bentwood", "zabuton", "tatami", "japanese",
    ],
    "description_ja": (
        "旅館の和室に似合う、曲げ木の座椅子です。ダークアッシュの積層合板を座面から背もたれまで"
        "一続きのL字に曲げ、背の裏を二本のリブで支えています。座面には縁付きの畳を敷き、"
        "藍色の座布団と背当てを木綿のひもで結び留めました。床に触れる面には薄いフェルトを貼っています。"
    ),
    "description_en": (
        "A ryokan-style floor chair. One continuous dark-ash bentwood shell, braced by two rear ribs, "
        "carries a bordered tatami mat, an indigo zabuton and a backrest pad, both tied on with cotton tape. "
        "Slim felt strips protect the floor."
    ),
    "collider_mode": "boxes",
    "closeup_targets": [
        ("tie_bow_and_laminated_edge", (0.205, -0.052, 0.028), (0.20, -0.20, 0.15)),
        ("front_corner_tatami_and_floor", (0.165, -0.235, 0.018), (0.13, -0.27, 0.13)),
        ("rear_rib_toe_floor_contact", (0.120, 0.185, 0.035), (0.20, 0.27, 0.07)),
        ("hand_slot_and_crest", (0.0, 0.247, 0.394), (0.14, -0.30, 0.10)),
    ],
    "cross_sections": [
        ("rib_housing_and_felt", "X", 0.120),
        ("tie_band_and_pad_layers", "Y", -0.052),
    ],
}

TAU = math.tau

# Shell space: x across, s along the bent mid-surface from the front edge, h off it toward the sitter.
THICK, EDGE_R = 0.013, 0.003
FRONT_Y, SEAT_Z = -0.262, 0.0125
ARCS = ((0.100, 7.0), (0.228, 0.0), (0.106, 78.0), (0.386, -14.0))  # (length, turn in degrees)
BEND_START, BEND_END, SHELL_LEN = 0.328, 0.434, 0.804
BEND_ROWS = tuple(BEND_START + (BEND_END - BEND_START) * k / 8 for k in range(9))
SHEET = "ply_sheet"  # vertex attribute holding (x, s, h), the point's place on the sheet before bending
CORNER_FRONT, CORNER_TOP = 0.042, 0.060
FRONT_BOW, CREST, WRAP = 0.008, 0.018, 0.012
SLOT_S, SLOT_HALF, SLOT_R = 0.757, 0.042, 0.0125
RIB_X = 0.120
TAPE_W, TAPE_T, TAPE_SINK = 0.014, 0.0016, 0.0003
SEAT_TIE_S, BACK_TIE_S = 0.210, 0.600
SEAT_PAD_Y, BACK_PAD_S = -0.052, 0.5325
MAT_TOP, BED = THICK / 2 + 0.0064, 0.0014  # face of the tatami, and how far the zabuton sinks into it
PINCH = 0.02
# (profile angle from the seam, points) of each ring over a pad's crown
CROWN_RINGS = ((83, 20), (76, 20), (68, 20), (60, 20), (51, 20), (41, 20), (31, 40), (20, 40), (0, 40))

BOW_LOOP = (
    (0.0020, 0.0030), (0.0100, 0.0064), (0.0185, 0.0074), (0.0245, 0.0066), (0.0272, 0.0052),
    (0.0282, 0.0034), (0.0272, 0.0016), (0.0245, 0.0004), (0.0030, 0.0012),
)


def _ease(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3.0 - 2.0 * t)


def _arc(start, stop, steps):
    """Angles in radians from `start` to `stop` degrees, both ends included."""
    return [math.radians(start + (stop - start) * k / steps) for k in range(steps + 1)]


def _unit(a, b):
    size = math.hypot(a, b)
    return a / size, b / size


def _bezier(p, t):
    k = ((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3)
    return tuple(sum(w * q[axis] for w, q in zip(k, p)) for axis in (0, 1))


def _half_width(s):
    return 0.2275 - 0.0225 * _ease((s - BEND_START) / 0.416)


def _path(s):
    """Mid-surface centreline (y, z, heading) at arc length s; the end arcs extrapolate."""
    heading = -math.radians(ARCS[0][1])
    y, z = FRONT_Y, SEAT_Z + ARCS[0][0] / -heading * (1 - math.cos(heading))
    for i, (length, turn) in enumerate(ARCS):
        d = s if i == len(ARCS) - 1 else min(s, length)
        k = math.radians(turn) / length
        if k:
            after = heading + k * d
            y += (math.sin(after) - math.sin(heading)) / k
            z += (math.cos(heading) - math.cos(after)) / k
            heading = after
        else:
            y += d * math.cos(heading)
            z += d * math.sin(heading)
        s -= d
        if s <= 0:
            break
    return y, z, heading


def _shell_pt(x, s, h):
    """Shell space to world, including the bowed front edge, arched crest and lateral wrap of the back."""
    hw = _half_width(s)
    q = x / hw
    arch = 1.0 - q * q
    wrap = WRAP * _ease((s - BEND_START) / 0.270)
    y, z, a = _path(s + arch * (CREST * _ease((s - 0.634) / 0.170) - FRONT_BOW * _ease(1.0 - s / 0.120)))
    slope = 2.0 * wrap * q / hw
    lean = 1.0 / math.hypot(1.0, slope)
    off = wrap * q * q + h * lean
    return Vector((x - h * slope * lean, y - math.sin(a) * off, z + math.cos(a) * off))


def _finish(name, bm, mat, smooth):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth)


def _strips(bm, loops, tint=None):
    """Quad strips between consecutive closed loops of equal length."""
    for i, (a, b) in enumerate(zip(loops, loops[1:])):
        for k in range(len(a)):
            n = (k + 1) % len(a)
            bm.faces.new((a[k], b[k], b[n], a[n])).material_index = tint[i] if tint else 0


def _loft(name, rings, mat, smooth=50.0):
    bm = bmesh.new()
    loops = [[bm.verts.new(p) for p in ring] for ring in rings]
    _strips(bm, loops)
    bm.faces.new(loops[0])
    bm.faces.new(loops[-1])
    return _finish(name, bm, mat, smooth)


def _inset(points, d):
    """Mitred inward offset of a simple polygon of either winding."""
    pairs = list(zip(points, points[1:] + points[:1]))
    turn = math.copysign(d, sum(a[0] * b[1] - b[0] * a[1] for a, b in pairs))
    edges = [_unit(b[0] - a[0], b[1] - a[1]) for a, b in pairs]
    moved = []
    for (px, py), e0, e1 in zip(points, edges[-1:] + edges[:-1], edges):
        nx, ny = -(e0[1] + e1[1]), e0[0] + e1[0]
        k = 2.0 * turn / (nx * nx + ny * ny)
        moved.append((px + nx * k, py + ny * k))
    return moved


def _plate(name, outline, half, bevel, place, mat):
    """Extrude a 2D outline to +-half with bevelled rims; `place(a, b, w)` lifts it to world."""
    inner = _inset(outline, bevel)
    layers = ((inner, -half), (outline, bevel - half), (outline, half - bevel), (inner, half))
    return _loft(name, [[place(a, b, w) for a, b in pts] for pts, w in layers], mat)


def _ribbon(name, path, width, thick, place, mat):
    """Flat tape along a 2D path; `place(p, q, w)` lifts it to world with w across the tape."""
    rings = []
    for i, (p, q) in enumerate(path):
        ahead = _unit(path[i + 1][0] - p, path[i + 1][1] - q) if i + 1 < len(path) else None
        behind = _unit(p - path[i - 1][0], q - path[i - 1][1]) if i else ahead
        ahead = ahead or behind
        np, nq = -(behind[1] + ahead[1]), behind[0] + ahead[0]
        k = thick / (np * np + nq * nq)
        rings.append([
            place(p + side * np * k, q + side * nq * k, w * width / 2)
            for side, w in ((1, -1), (1, 1), (-1, 1), (-1, -1))
        ])
    return _loft(name, rings, mat, 62.0)


def _outline_rows():
    """Shell outline inset by the edge radius: (s, half-width, outward normal x, outward normal s) per row."""
    top = SHELL_LEN - CORNER_TOP
    rf, rt = CORNER_FRONT - EDGE_R, CORNER_TOP - EDGE_R
    wf, wt = _half_width(0.0) - CORNER_FRONT, _half_width(SHELL_LEN) - CORNER_TOP
    stations = [0.100, *BEND_ROWS]
    stations += [BEND_END + (top - BEND_END) * k / 5 for k in range(1, 5)]
    rows = [
        (CORNER_FRONT - rf * math.cos(a), wf + rf * math.sin(a), math.sin(a), -math.cos(a))
        for a in _arc(0, 90, 8)
    ]
    rows += [(s, _half_width(s) - EDGE_R, 1.0, 0.0) for s in stations]
    rows += [
        (top + rt * math.sin(a), wt + rt * math.cos(a), math.cos(a), math.sin(a))
        for a in _arc(0, 90, 8)
    ]
    return rows


def _slot_loop(r):
    """Counter-clockwise hand-slot outline in (x, s)."""
    right = [(SLOT_HALF + r * math.cos(a), r * math.sin(a)) for a in _arc(-90, 90, 12)]
    points = [(0.0, -r)] + right + [(0.0, r)] + [(-x, -v) for x, v in right]
    return [(x, SLOT_S + v) for x, v in points]


def _stitch(bm, outer, inner):
    """Triangulate between two counter-clockwise (angle, vert) loops that both encircle the slot centre."""
    outer, inner = (sorted(loop, key=lambda item: item[0]) for loop in (outer, inner))

    def at(loop, k):
        turns, i = divmod(k, len(loop))
        return loop[i][0] + TAU * turns, loop[i][1]

    i = j = 0
    while i < len(outer) or j < len(inner):
        (next_out, vert_out), (next_in, vert_in) = at(outer, i + 1), at(inner, j + 1)
        grow_inner = j < len(inner) and (i >= len(outer) or next_in <= next_out)
        bm.faces.new((at(outer, i)[1], vert_in if grow_inner else vert_out, at(inner, j)[1]))
        i, j = (i, j + 1) if grow_inner else (i + 1, j)


def _flat_sheet(nt):
    """Socket giving each shell point its (x, s, h) place on the sheet before bending."""
    node = nt.nodes.new("ShaderNodeAttribute")
    node.attribute_name = SHEET
    return node.outputs["Vector"]


def _veneer(mat):
    """Map wood onto the flat sheet so its grain turns the bend, in finer, longer and shallower lines."""
    nt = mat.node_tree
    sheet = _flat_sheet(nt)
    for node in nt.nodes:
        if node.type == "MAPPING":
            nt.links.new(sheet, node.inputs["Vector"])
            scale = node.inputs["Scale"]
            scale.default_value = [k * f for k, f in zip(scale.default_value, (1.5, 0.5, 1.5))]
        elif node.type == "TEX_WAVE":
            node.inputs["Distortion"].default_value = 3.0
            # Narrow dark lines on an even ground: a ramp across the whole ring reads as ripples.
            node.outputs["Fac"].links[0].to_node.inputs["From Max"].default_value = 0.5
        elif node.type == "BUMP":
            node.inputs["Strength"].default_value *= 0.5
    return mat


def _ply_edge(name, dark, pale):
    """Five even plies drawn from depth alone, so the lines stay parallel and meet across every UV seam."""
    mat, nt, bsdf, _ = _init_mat(name)
    depth = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(_flat_sheet(nt), depth.inputs[0])
    value = depth.outputs["Z"]
    # The cosine is +1 mid dark ply and -1 mid pale ply; the gain leaves a 0.4 mm soft edge against aliasing.
    for operation, *numbers in (("MULTIPLY", 5 * math.pi / THICK), ("COSINE",), ("MULTIPLY_ADD", -2.0, 0.5)):
        step = nt.nodes.new("ShaderNodeMath")
        step.operation = operation
        nt.links.new(value, step.inputs[0])
        for slot, number in enumerate(numbers, 1):
            step.inputs[slot].default_value = number
        value = step.outputs[0]
    nt.links.new(_mix_color(nt, value, dark, pale), bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.6
    return mat


def _shell(face_mat, ply_mat):
    """One-piece laminated L-shell with rounded edges, exposed plies and a through-cut hand slot."""
    rows, cols, half = _outline_rows(), 4, THICK / 2
    core, r45 = half - EDGE_R, EDGE_R * math.sqrt(0.5)
    # (distance beyond the inset outline, height): front round-over, flat edge, back round-over.
    rim = ((r45, core + r45), (EDGE_R, core), (EDGE_R, -core), (r45, -core - r45))
    plies = (0, 1, 1, 1, 0)
    low = next(i for i, row in enumerate(rows) if row[0] > SLOT_S - 0.080)
    high = next(i for i, row in enumerate(rows) if row[0] > SLOT_S + 0.025)
    last = len(rows) - 1
    bm = bmesh.new()
    sheet = bm.verts.layers.float_vector.new(SHEET)

    def vert(x, s, h):
        v = bm.verts.new(_shell_pt(x, s, h))
        v[sheet] = (x, s, h)
        return v

    skins = [
        [[vert(half_w * (2 * j / cols - 1), s, h) for j in range(cols + 1)] for s, half_w, _, _ in rows]
        for h in (half, -half)
    ]
    for skin in skins:
        for i in range(last):
            for j in range(cols):
                if not (low <= i < high and 1 <= j < cols - 1):
                    bm.faces.new((skin[i][j], skin[i][j + 1], skin[i + 1][j + 1], skin[i + 1][j]))

    edge = [(0, j, 0.0, -1.0) for j in range(cols + 1)]
    edge += [(i, cols, rows[i][2], rows[i][3]) for i in range(1, last)]
    edge += [(last, j, 0.0, 1.0) for j in range(cols, -1, -1)]
    edge += [(i, 0, -rows[i][2], rows[i][3]) for i in range(last - 1, 0, -1)]
    outer = [
        [vert(rows[i][1] * (2 * j / cols - 1) + nx * d, rows[i][0] + ns * d, h) for i, j, nx, ns in edge]
        for d, h in rim
    ]
    front, back = ([skin[i][j] for i, j, _, _ in edge] for skin in skins)
    _strips(bm, [front] + outer + [back], plies)

    widest = SLOT_R + EDGE_R
    profile = [(widest, half)] + [(widest - d, h) for d, h in rim] + [(widest, -half)]
    slot = [[vert(x, s, h) for x, s in _slot_loop(r)] for r, h in profile]
    _strips(bm, slot, plies)

    block = [(low, j) for j in range(1, cols - 1)] + [(i, cols - 1) for i in range(low, high)]
    block += [(high, j) for j in range(cols - 1, 1, -1)] + [(i, 1) for i in range(high, low, -1)]
    spots = _slot_loop(widest)
    for skin, ring in zip(skins, (slot[0], slot[-1])):
        around = [
            (math.atan2(rows[i][0] - SLOT_S, rows[i][1] * (2 * j / cols - 1)) % TAU, skin[i][j])
            for i, j in block
        ]
        _stitch(bm, around, [(math.atan2(s - SLOT_S, x) % TAU, v) for (x, s), v in zip(spots, ring)])

    shell = _finish("bentwood_shell", bm, face_mat, 50.0)
    shell.data.materials.append(ply_mat)
    assert any(p.material_index == 1 for p in shell.data.polygons), "ply bands lost their material"
    return shell


def _tatami(rush, border):
    """Thin tatami mat following the seat and the foot of the bend, with cloth borders down both sides."""
    xs, ss = (-0.205, -0.187, 0.0, 0.187, 0.205), (0.016, 0.058, 0.100, *BEND_ROWS[:5])
    low, chamfer, last = THICK / 2 - 0.0006, 0.0014, len(ss) - 1
    bm = bmesh.new()

    def pulled(values, d):
        return (values[0] + d, *values[1:-1], values[-1] - d)

    top, base = (
        [[bm.verts.new(_shell_pt(x, s, h)) for x in pulled(xs, d)] for s in pulled(ss, d)]
        for h, d in ((MAT_TOP, chamfer), (low, 0.0))
    )
    for skin in (top, base):
        for i in range(last):
            for j in range(4):
                face = bm.faces.new((skin[i][j], skin[i][j + 1], skin[i + 1][j + 1], skin[i + 1][j]))
                face.material_index = int(j in (0, 3))
    rim = [(0, j) for j in range(5)] + [(i, 4) for i in range(1, last)]
    rim += [(last, j) for j in range(4, -1, -1)] + [(i, 0) for i in range(last - 1, 0, -1)]
    shoulder = [bm.verts.new(_shell_pt(xs[j], ss[i], MAT_TOP - chamfer)) for i, j in rim]
    loops = ([top[i][j] for i, j in rim], shoulder, [base[i][j] for i, j in rim])
    for a, b in zip(loops, loops[1:]):
        for k, (_, j) in enumerate(rim):
            n = (k + 1) % len(rim)
            face = bm.faces.new((a[k], b[k], b[n], a[n]))
            face.material_index = int(max(j, rim[n][1]) <= 1 or min(j, rim[n][1]) >= 3)
    mat = _finish("tatami_seat_mat", bm, rush, 50.0)
    mat.data.materials.append(border)
    return mat


def _superellipse(square, angle):
    c, s = math.cos(angle), math.sin(angle)
    return tuple(math.copysign(abs(v) ** (2.0 / square), v) for v in (c, s))


def _bridge(bm, a, b):
    """Join two closed loops of equal length, or with a 2:1 vertex ratio."""
    if len(a) == len(b):
        _strips(bm, (a, b))
        return
    coarse, fine = sorted((a, b), key=len)
    for k in range(len(coarse)):
        c0, c1 = coarse[k], coarse[(k + 1) % len(coarse)]
        f0, f1, f2 = fine[2 * k], fine[2 * k + 1], fine[(2 * k + 2) % len(fine)]
        for tri in ((c0, f0, f1), (c0, f1, c1), (c1, f1, f2)):
            bm.faces.new(tri)


def _crown(half_u, half_v, seam, top):
    """`_pad` sections over a stuffed crown: a superelliptic profile that turns only a little at each ring."""
    sections = []
    for degrees, count in CROWN_RINGS:
        reach = math.sqrt(math.cos(math.radians(degrees)))
        rise = math.sin(math.radians(degrees)) ** 1.44
        inset = half_v * (1.0 - reach)
        sections.append((half_u - inset, half_v - inset, 2.0 + 10.0 * reach ** 5, seam + (top - seam) * rise, count))
    return sections


def _pad(name, place, dimple, sections, mat):
    """Tufted pillow: (half u, half v, squareness, height, points) from the dimple over the seam to the base."""
    bm = bmesh.new()
    loops = []
    for a, b, square, h, count in sections:
        ring = [_superellipse(square, TAU * k / count) for k in range(count)]
        loops.append([
            bm.verts.new(place(a * u * (1 - PINCH * (1 - v * v)), b * v * (1 - PINCH * (1 - u * u)), h))
            for u, v in ring
        ])
    for h, ring in ((dimple, loops[0]), (0.0, loops[-1])):
        hub = bm.verts.new(place(0.0, 0.0, h))
        for k, v in enumerate(ring):
            bm.faces.new((hub, v, ring[(k + 1) % len(ring)]))
    for a, b in zip(loops, loops[1:]):
        _bridge(bm, a, b)
    return _finish(name, bm, mat, 40.0)


def _tuft(name, place, dimple, slope, mat):
    """Cross stitch pulled through the centre dimple; both ends of each thread dive back into the pad."""
    threads = []
    for tag, turn, lift in (("a", 45.0, 0.0), ("b", -45.0, 0.0007)):
        c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
        path = [
            (r, dimple + slope * abs(r) + d)
            for r, d in ((-0.0120, -0.0024), (-0.0085, 0.0008), (0.0, 0.0010 + lift), (0.0085, 0.0008), (0.0120, -0.0024))
        ]
        threads.append(_ribbon(
            f"{name}_{tag}", path, 0.0034, 0.0022,
            lambda p, q, w, c=c, s=s: place(p * c - w * s, p * s + w * c, q), mat,
        ))
    return threads


def _tie_band(name, s0, lead, across, mat):
    """Cotton tape from one pad seam, round the shell edge, over the outside and into the opposite seam."""
    hw, core = _half_width(s0), THICK / 2 - EDGE_R
    wrap = EDGE_R + TAPE_T / 2 - TAPE_SINK
    side = list(lead)
    for lift, angles in ((core, _arc(90, 0, 2)), (-core, _arc(0, -90, 2))):
        side += [(hw - EDGE_R + wrap * math.cos(a), lift + wrap * math.sin(a)) for a in angles]
    path = side + [(k * (hw - EDGE_R), -core - wrap) for k in across] + [(-x, h) for x, h in reversed(side)]
    return _ribbon(
        name, path, TAPE_W, TAPE_T,
        lambda x, h, w: _shell_pt(x * _half_width(s0 + w) / hw, s0 + w, h), mat,
    )


def _bow(name, side, s0, foot, head, loop_yaw, tails, mat):
    """Bow tied on the sloping part of a tie band, midway between two of its lead points."""
    a, b = (_shell_pt(side * x, s0, h) for x, h in (foot, head))
    origin, out = (a + b) / 2, (b - a).normalized()
    along = (_shell_pt(side * foot[0], s0 + 0.004, foot[1]) - _shell_pt(side * foot[0], s0 - 0.004, foot[1])).normalized()
    up = out.cross(along) * side

    def frame(yaw):
        c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
        ahead, across = along * c + out * s, out * c - along * s
        return lambda l, u, w: origin + ahead * l + up * u + across * w

    knot = frame(0.0)
    parts = [_loft(f"{name}_knot", [
        [knot(l, 0.0030 + 0.0036 * k * math.sin(TAU * i / 8), 0.0056 * k * math.cos(TAU * i / 8)) for i in range(8)]
        for l, k in ((-0.0058, 0.55), (-0.0034, 1.0), (0.0034, 1.0), (0.0058, 0.55))
    ], mat, 62.0)]
    for tag, yaw in (("a", loop_yaw), ("b", 180.0 - loop_yaw)):
        parts.append(_ribbon(f"{name}_loop_{tag}", BOW_LOOP, 0.0075, 0.0012, frame(yaw), mat))
    for tag, (yaw, path) in zip("ab", tails):
        parts.append(_ribbon(f"{name}_tail_{tag}", path, 0.0052, 0.0012, frame(yaw), mat))
    return parts


def _rib(name, x0, mat):
    """Floor-standing brace housed 5.5 mm into the back of the shell, scooped down to a rounded toe."""
    def behind(s, depth):
        p = _shell_pt(x0, s, -THICK / 2 - depth)
        return p.y, p.z

    housed = [behind(s, -0.0055) for s in (0.574, 0.500, 0.434, 0.4075, 0.381, 0.3545, 0.322)]
    tip = [behind(0.530 + 0.044 * math.sin(a), 0.014 * math.cos(a)) for a in _arc(0, 90, 5)]
    toe = [(0.2187 + 0.0065 * math.cos(a), 0.0105 + 0.0065 * math.sin(a)) for a in _arc(-90, 59, 5)]
    waist, above = behind(0.470, 0.0155), behind(0.480, 0.0155)
    rise = _unit(above[0] - waist[0], above[1] - waist[1])
    lean = math.radians(59)
    curve = (
        toe[-1],
        (toe[-1][0] - 0.040 * math.sin(lean), toe[-1][1] + 0.040 * math.cos(lean)),
        (waist[0] - 0.040 * rise[0], waist[1] - 0.040 * rise[1]),
        waist,
    )
    scoop = [_bezier(curve, k / 7) for k in range(1, 8)]
    outline = [(housed[-1][0], 0.004)] + toe + scoop + tip + housed
    return _plate(name, outline, 0.010, 0.002, lambda y, z, w: Vector((x0 + w, y, z)), mat)


def build() -> dict:
    dark_ash = ((0.150, 0.092, 0.056), (0.058, 0.034, 0.021))  # light and dark grain
    shell_wood = _veneer(mat_wood("zaisu_ash_shell", species="ash", finish="satin", wear=0.10, grain_axis="Y", color_override=dark_ash, seed=3.0))
    rib_wood = mat_wood("zaisu_ash_rib", species="ash", finish="satin", wear=0.10, grain_axis="Z", color_override=dark_ash, seed=5.0)
    ply_wood = _ply_edge("zaisu_ash_ply", dark=(0.112, 0.068, 0.041), pale=(0.50, 0.42, 0.30))
    indigo = mat_fabric("zaisu_indigo_cloth", color=(0.028, 0.055, 0.160), weave="canvas", seed=11.0)
    border = mat_fabric("zaisu_tatami_border", color=(0.012, 0.018, 0.045), weave="linen", seed=13.0)
    rush = mat_fabric("zaisu_igusa_rush", color=(0.50, 0.47, 0.24), weave="tatami", seed=17.0)
    tape = mat_fabric("zaisu_cotton_tape", color=(0.66, 0.58, 0.44), weave="canvas", seed=19.0)
    felt = mat_fabric("zaisu_felt", color=(0.085, 0.075, 0.070), weave="knit", seed=23.0)

    def on_seat(u, v, h):
        """The zabuton keeps its own shape until it would sink deeper than BED; from there it follows the mat."""
        y, s = SEAT_PAD_Y + v, SEAT_TIE_S + v
        for _ in range(8):  # slide along the sheet to the spot directly below
            s += y - _shell_pt(u, s, MAT_TOP - BED).y
        return Vector((u, y, max(SEAT_Z + MAT_TOP - BED + h, _shell_pt(u, s, MAT_TOP - BED).z)))

    def on_back(u, v, h):
        return _shell_pt(u, BACK_PAD_S + v, THICK / 2 - 0.002 + h)

    parts = [_shell(shell_wood, ply_wood), _tatami(rush, border)]
    zabuton = _pad("zabuton_seat_pad", on_seat, 0.0455, (
        (0.030, 0.030, 2.0, 0.0505, 20), *_crown(0.183, 0.160, 0.0150, 0.0530),
        (0.178, 0.155, 10.0, 0.0060, 20), (0.168, 0.145, 8.0, 0.0, 20), (0.145, 0.122, 6.0, 0.0, 20),
    ), indigo)
    mat_end = _shell_pt(0.0, BEND_ROWS[4], MAT_TOP).y
    assert max(v.co.y for v in zabuton.data.vertices) <= mat_end, "zabuton overhangs the mat: daylight underneath"
    parts.append(zabuton)
    parts.append(_pad("backrest_pad", on_back, 0.0330, (
        (0.024, 0.024, 2.0, 0.0380, 20), *_crown(0.165, 0.1075, 0.0135, 0.0410), (0.151, 0.0935, 8.0, 0.0, 20),
    ), indigo))
    parts += _tuft("seat_tuft", on_seat, 0.0455, 0.167, tape)
    parts += _tuft("back_tuft", on_back, 0.0330, 0.208, tape)

    seat_lead = ((0.160, 0.0272), (0.182, 0.0262), (0.2044, 0.0130), (0.2165, 0.0070))
    back_lead = ((0.142, 0.0182), (0.164, 0.0176), (0.186, 0.0070))
    parts.append(_tie_band("seat_tie_band", SEAT_TIE_S, seat_lead, (), tape))
    parts.append(_tie_band("back_tie_band", BACK_TIE_S, back_lead, (0.5, 0.0, -0.5), tape))
    # The tails pass about 1 mm clear of the mat edge and the shell, so their cut ends stay whole.
    draped = ((0.0020, 0.0012), (0.0120, 0.0016), (0.0220, 0.0014), (0.0310, 0.0002))
    resting = ((0.0020, 0.0012), (0.0120, 0.0010), (0.0220, 0.0028), (0.0310, 0.0056))
    hanging = ((0.0020, 0.0012), (0.0120, 0.0), (0.0220, -0.0022), (0.0310, -0.0048))
    for tag, side in (("left", -1), ("right", 1)):
        parts += _bow(f"seat_bow_{tag}", side, SEAT_TIE_S, seat_lead[1], seat_lead[2], -8.0, ((32.0, draped), (148.0, draped)), tape)
        parts += _bow(f"back_bow_{tag}", side, BACK_TIE_S, back_lead[1], back_lead[2], 15.0, ((140.0, resting), (192.0, hanging)), tape)
        parts.append(_rib(f"rear_rib_{tag}", side * RIB_X, rib_wood))
        parts.append(make_beveled_box(
            f"rib_felt_{tag}", (0.014, 0.105, 0.0055), center=(side * RIB_X, 0.150, 0.00275),
            bevel=0.001, segments=1, mat=felt,
        ))
    for tag, y in (("front", -0.140), ("rear", 0.035)):
        parts.append(make_beveled_box(
            f"seat_felt_{tag}", (0.390, 0.022, 0.0078), center=(0.0, y, 0.0039), bevel=0.001, segments=1, mat=felt,
        ))
    return {"objects": parts, "glass_objects": []}
