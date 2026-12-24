"""Matte Black Gooseneck Kettle: original procedural model, CC0 1.0."""
import math

import bmesh

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_metal, mat_plastic, mat_wood

PROP_META = {
    "id": "pour-over-kettle",
    "name_ja": "ドリップ用グースネックケトル",
    "name_en": "Matte Black Gooseneck Kettle",
    "category": "kitchen",
    "budget_tier": "medium",
    "tex_res": 2048,
    "tags": [
        "ケトル", "ドリップポット", "やかん", "コーヒー", "キッチン", "カフェ",
        "kettle", "gooseneck", "pour over", "coffee", "kitchen", "cafe",
    ],
    "description_ja": (
        "マットブラックの粉体塗装で仕上げたハンドドリップ用ケトル。注ぎ口は底近くからS字を描いて細く伸び、先端を斜めに切り落としています。"
        "段付きの蓋には3つの蒸気穴とウォールナットの挽き物つまみを配し、断熱ハンドルは金属の台座にリベットで留めています。"
    ),
    "description_en": (
        "A matte-black gooseneck kettle for pour-over coffee. The slender spout sweeps up from the base in an "
        "S-curve to a bevel-cut tip, the stepped lid carries three steam vents and a turned walnut knob, and the "
        "insulated D-handle is riveted into steel bosses."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("spout_root_and_ground_contact", (-0.072, -0.012, 0.024), (-0.05, -0.15, 0.04)),
        ("spout_bevel_tip", (-0.128, 0.0, 0.128), (-0.08, -0.09, 0.06)),
        ("lid_vents_and_walnut_knob", (0.0, -0.012, 0.140), (0.03, -0.14, 0.10)),
        ("handle_boss_rivets", (0.066, -0.004, 0.097), (0.06, -0.13, 0.05)),
    ],
    "cross_sections": [
        ("spout_body_handle_section", "Y", 0.0),
        ("middle_vent_lid_and_wall_section", "X", 0.0),
    ],
}

# tapered wall / base bead and lid edges, which show as silhouettes / liner, which only shows in section
OUT_COLS, EDGE_COLS, IN_COLS = 36, 48, 16


def taper(z):
    return 0.0705 - 0.0185 * ((z - 0.010) / 0.097) ** 1.45


# body section, underside -> rolled base bead -> tapered wall -> mouth collar -> steel liner
RECESS = [(0.0620, 0.0032)]
BEAD = [(0.0688 + 0.0037 * math.cos(a), 0.0037 + 0.0037 * math.sin(a)) for a in (math.radians(34 * k - 90) for k in range(6))]
WALL = [(taper(z), z) for z in (0.0100, 0.0340, 0.0495, 0.1070)]
NECK = [(0.0466, 0.1190), (0.0466, 0.1240)]
LINER = [(0.0438, 0.1240), (0.0498, 0.1060), (0.0635, 0.0495), (0.0660, 0.0340), (0.0668, 0.0058)]

# lid section, crown -> step -> vented terrace -> flange -> skirt that drops inside the mouth
LID_TOP = [(0.0300, 0.1345), (0.0318, 0.1337), (0.0324, 0.1284), (0.0468, 0.1275), (0.0488, 0.1262), (0.0482, 0.1238)]
LID_UNDER = [(0.0424, 0.1238), (0.0424, 0.1170), (0.0406, 0.1170), (0.0406, 0.1256), (0.0304, 0.1262), (0.0300, 0.1322)]
VENT_RING, VENT_RADIUS, VENT_ANGLES = 0.0362, 0.0016, (247.5, 270.0, 292.5)

SPOUT_Z, SPOUT_LENGTH, SPOUT_RINGS = 0.0340, 0.1424, 22
SPOUT_SIDES, LIP_SIDES, BORE_SIDES = 16, 32, 8
# (ring, sides): the bore matches the skin at the visible lip, then coarsens out of sight;
# rings 10 and 9 bracket the straight run, so no chord cuts through the tube wall
BORE_RINGS = [(22, LIP_SIDES), (21, SPOUT_SIDES)] + [(k, BORE_SIDES) for k in (19, 16, 13, 10, 9, 6, 3)]
SPOUT_ROOT_R, BORE_ROOT_R = 0.0122, 0.0106
PORT_R = 0.0116  # hole in the body wall, sized to end inside the thickness of the spout tube
TIP_BEVEL = math.tan(math.radians(32))
# (gap from the wall, outline growth, sides): tube end inside the kettle, then the brazed fillet
SPOUT_ROOT = [(-0.0042, 0.0, SPOUT_SIDES), (-0.0003, 0.0036, 24), (0.0007, 0.0016, 24), (0.0026, 0.0004, SPOUT_SIDES)]

UPPER_Z, LOWER_Z = 0.0960, 0.0330
GRIP_CORNERS, GRIP_RADII = [(0.1342, 0.1123), (0.1180, 0.0255)], [0.0200, 0.0180]
MAX_BEND = math.radians(12.6)
# outline as (u, v) in half-width / half-thickness units
GRIP = [
    (1.00, 0.00), (0.86, 0.66), (0.42, 1.00), (-0.42, 1.00), (-0.86, 0.66),
    (-1.00, 0.00), (-0.86, -0.66), (-0.42, -1.00), (0.42, -1.00), (0.86, -0.66),
]
# a multiple of 4 sides puts an outline point on the wall's facet edge at y = 0
SOCKET_HALF_W, SOCKET_HALF_T, SOCKET_LENGTH, SOCKET_SIDES = 0.0095, 0.0071, 0.0140, 20
# (gap from the wall, outline growth): sunk back, 1.2 mm saddle plate with an eased rim, 1 mm fillet
SADDLE = [(-0.0005, 0.0030), (0.0008, 0.0030), (0.0012, 0.0026), (0.0012, 0.0010), (0.0022, 0.0)]
# (radius, rise above the sleeve, sides): dome, then a base sunk past the curve of the oval sleeve
RIVET_HEAD = [(0.0011, 0.0016, 6), (0.0025, 0.0008, 12), (0.0031, -0.0013, 12)]


def ease(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def radius_at(profile, z):
    for (r0, z0), (r1, z1) in zip(profile, profile[1:]):
        if min(z0, z1) <= z <= max(z0, z1):
            return r0 + (r1 - r0) * (z - z0) / (z1 - z0)
    raise ValueError(f"z={z:.4f} is outside the profile")


def wall_x(y, z, profile=WALL, cols=OUT_COLS):
    """Distance from the axis to the faceted wall, measured along the spout / handle axis."""
    r = radius_at(profile, z)
    step = math.tau / cols
    k = int(math.asin(abs(y) / r) / step)
    a0, a1 = k * step, (k + 1) * step
    t = (abs(y) / r - math.sin(a0)) / (math.sin(a1) - math.sin(a0))
    return r * (math.cos(a0) + t * (math.cos(a1) - math.cos(a0)))


def circle(radius, count):
    return [(radius * math.cos(math.tau * k / count), radius * math.sin(math.tau * k / count)) for k in range(count)]


# --- mesh helpers ----------------------------------------------------------

def finish(name, bm, mats, smooth_deg):
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = new_mesh_object(name, bm, mat=mats[0], auto_smooth_deg=smooth_deg)
    for mat in mats[1:]:
        obj.data.materials.append(mat)
    return obj


def stitch(bm, loop_a, loop_b, angle, slot=0):
    """Triangulate between two closed loops of unequal count, both ordered by angle(vert).

    Taking the diagonal with less twist keeps a near corner from reaching around a hole and folding over it.
    """
    a, b = sorted(loop_a, key=angle), sorted(loop_b, key=angle)

    def unwrapped(loop, i):
        return angle(loop[i % len(loop)]) + math.tau * (i // len(loop))

    i, j = 0, min(range(-len(b), len(b)), key=lambda k: abs(unwrapped(b, k) - unwrapped(a, 0)))
    end = j + len(b)
    while i < len(a) or j < end:
        here = (a[i % len(a)], b[j % len(b)])
        twist_a, twist_b = unwrapped(a, i + 1) - unwrapped(b, j), unwrapped(b, j + 1) - unwrapped(a, i)
        if j == end or (i < len(a) and twist_a <= twist_b):
            i += 1
            corner = a[i % len(a)]
        else:
            j += 1
            corner = b[j % len(b)]
        bm.faces.new((*here, corner)).material_index = slot


def lathe(rows, liner_from=math.inf, skip=()):
    """Lathe whose rows are (r, z, columns, phase); skipped cells stay open for punch()."""
    bm = bmesh.new()
    rings = [
        [bm.verts.new((r * math.cos(phase + math.tau * k / n), r * math.sin(phase + math.tau * k / n), z)) for k in range(n)]
        for r, z, n, phase in rows
    ]
    bm.faces.new(rings[0])
    bm.faces.new(rings[-1]).material_index = int(len(rings) > liner_from)
    for i, (a, b) in enumerate(zip(rings, rings[1:])):
        slot = int(i >= liner_from)
        if len(a) != len(b):
            stitch(bm, a, b, lambda v: math.atan2(v.co.y, v.co.x) % math.tau, slot)
            continue
        for k in range(len(a)):
            if (i, k) not in skip:
                n = (k + 1) % len(a)
                bm.faces.new((a[k], a[n], b[n], b[k])).material_index = slot
    return bm, rings


def punch(bm, outer_edge, inner_edge, outer_hole, inner_hole, angle):
    """Close skipped cells around a real through-hole between the outer and inner skins."""
    outer = [bm.verts.new(p) for p in outer_hole]
    inner = [bm.verts.new(p) for p in inner_hole]
    stitch(bm, outer_edge, outer, angle, 0)
    stitch(bm, inner_edge, inner, angle, 1)
    for k in range(len(outer)):
        n = (k + 1) % len(outer)
        bm.faces.new((outer[k], outer[n], inner[n], inner[k])).material_index = 1


def loft(rings, closed=False, slots=None):
    """Skin consecutive rings; rings of unequal count must be sampled evenly from the same start."""
    bm = bmesh.new()
    verts = [[bm.verts.new(p) for p in ring] for ring in rings]
    turn = {v: math.tau * k / len(ring) for ring in verts for k, v in enumerate(ring)}
    pairs = list(zip(verts, verts[1:] + verts[:1])) if closed else list(zip(verts, verts[1:]))
    for i, (a, b) in enumerate(pairs):
        slot = slots[i] if slots else 0
        if len(a) != len(b):
            stitch(bm, a, b, turn.get, slot)
            continue
        for k in range(len(a)):
            n = (k + 1) % len(a)
            bm.faces.new((a[k], a[n], b[n], b[k])).material_index = slot
    if not closed:
        bm.faces.new(verts[0])
        bm.faces.new(verts[-1])
    return bm


# --- body and lid ----------------------------------------------------------

def build_body(black, steel):
    sections = ((RECESS, IN_COLS), (BEAD, EDGE_COLS), (WALL + NECK, OUT_COLS), (LINER, IN_COLS))
    rows = [(r, z, cols, 0.0) for profile, cols in sections for r, z in profile]
    low, liner = len(RECESS + BEAD), len(rows) - len(LINER)  # first row of the tapered wall / of the liner
    # open only the two facets beside the spout axis (180 deg) on each skin: the port fits inside them, so no
    # triangle around it spans a facet edge and dents the wall under the spout collar
    skip = {(i, k) for i in (low, low + 1) for k in (17, 18)}
    skip |= {(i, k) for i in (liner + 2, liner + 3) for k in (7, 8)}
    bm, rings = lathe(rows, liner_from=liner, skip=skip)

    a, b, c = rings[low:low + 3]
    d, e, f = rings[liner + 2:liner + 5]
    # the port edge is buried in the spout tube, so it can stay as coarse as the bore
    port = [(y, SPOUT_Z + dz) for y, dz in circle(PORT_R, BORE_SIDES)]
    punch(
        bm,
        a[17:20] + [b[17], b[19]] + c[17:20],
        d[7:10] + [e[7], e[9]] + f[7:10],
        [(-wall_x(y, z), y, z) for y, z in port],
        [(-wall_x(y, z, LINER, IN_COLS), y, z) for y, z in port],
        lambda v: math.atan2(v.co.z - SPOUT_Z, v.co.y) % math.tau,
    )
    return finish("KettleBody", bm, [black, steel], 50.0)


def build_lid(black, steel):
    # half-cell phases centre one 7.5 deg terrace cell and one 22.5 deg underside cell on every vent
    rows = [(r, z, EDGE_COLS, math.radians(3.75)) for r, z in LID_TOP[:-1]]
    rows += [(*LID_TOP[-1], EDGE_COLS // 2, math.radians(3.75))]  # lower brim edge, tucked under the round
    rows += [(r, z, IN_COLS, math.radians(11.25)) for r, z in LID_UNDER]
    terrace, under = 2, len(LID_TOP) + 3
    top_cells = [round(angle / 7.5) - 1 for angle in VENT_ANGLES]
    low_cells = [round(angle / 22.5) - 1 for angle in VENT_ANGLES]
    skip = {(terrace, k) for k in top_cells} | {(under, k) for k in low_cells}
    bm, rings = lathe(rows, liner_from=len(LID_TOP) - 1, skip=skip)

    for angle, kt, kl in zip(VENT_ANGLES, top_cells, low_cells):
        cx, cy = VENT_RING * math.cos(math.radians(angle)), VENT_RING * math.sin(math.radians(angle))
        hole = [(cx + dx, cy + dy) for dx, dy in circle(VENT_RADIUS, 10)]

        def on_skin(p0, p1, x, y):
            return p0[1] + (p1[1] - p0[1]) * (math.hypot(x, y) - p0[0]) / (p1[0] - p0[0])

        punch(
            bm,
            rings[terrace][kt:kt + 2] + rings[terrace + 1][kt:kt + 2],
            rings[under][kl:kl + 2] + rings[under + 1][kl:kl + 2],
            [(x, y, on_skin(LID_TOP[2], LID_TOP[3], x, y)) for x, y in hole],
            [(x, y, on_skin(LID_UNDER[3], LID_UNDER[4], x, y)) for x, y in hole],
            lambda v, cx=cx, cy=cy: math.atan2(v.co.y - cy, v.co.x - cx) % math.tau,
        )
    return finish("KettleLid", bm, [black, steel], 40.0)


def build_knob(walnut):
    # base bead, concave cove, then an ellipsoid; arcs are sampled in equal turns
    profile = [(0.0090, 0.1330), (0.0090, 0.1350), (0.0078, 0.1360)]
    for k in range(4):
        eta = math.radians(-9.7 + 51.7 * k / 4)
        profile.append((0.02395 - 0.01775 * math.cos(eta), 0.1390 + 0.01775 * math.sin(eta)))
    a, b = 0.0137, 0.0120
    for k in range(9):
        psi = math.radians(-42 + 15 * k)
        size = math.hypot(a * math.cos(psi), b * math.sin(psi))
        profile.append((a * a * math.cos(psi) / size, 0.1583 + b * b * math.sin(psi) / size))
    bm, _ = lathe([(r, z, 18, 0.0) for r, z in profile])
    return finish("KettleKnob", bm, [walnut], 50.0)


def build_knob_screw(steel):
    """Hex screw driven up through the lid crown into the knob."""
    profile = [(0.0042, 0.1303), (0.0046, 0.1323), (0.0020, 0.1323), (0.0020, 0.1470)]
    bm, _ = lathe([(r, z, 6, 0.0) for r, z in profile])
    return finish("KettleKnobScrew", bm, [steel], 50.0)


# --- spout -----------------------------------------------------------------

def spout_stations():
    """Centre line (d, z, heading, u): out of the wall, up, slightly back, then over to the tip.

    Heading eases between targets, and rings are placed by accumulated turn plus length: under 10 degrees
    each on the lower bend and under 9 on the slimmer, more exposed upper one.
    """
    def heading(u):
        return math.radians(6 + 91 * ease(u / 0.36) - 101 * ease((u - 0.53) / 0.44))

    steps = 800
    step = SPOUT_LENGTH / steps
    d, z, cost = radius_at(WALL, SPOUT_Z), SPOUT_Z, 0.0
    samples = [(cost, d, z, heading(0.0), 0.0)]
    for i in range(1, steps + 1):
        u = i / steps
        mid = heading(u - 0.5 / steps)
        d, z = d + math.cos(mid) * step, z + math.sin(mid) * step
        cost += abs(heading(u) - heading(u - 1 / steps)) / math.radians(10.6 if u < 0.45 else 9.2) + step / 0.080
        samples.append((cost, d, z, heading(u), u))
    picks = [min(samples, key=lambda s: abs(s[0] - cost * k / SPOUT_RINGS)) for k in range(1, SPOUT_RINGS + 1)]
    return [pick[1:] for pick in picks]


def spout_ring(station, inset, sides):
    d, z, heading, u = station
    radius = 0.0053 + 0.0069 * (1 - u) ** 2.6 - inset
    ring = []
    for y, up in circle(radius, sides):
        along = -TIP_BEVEL * up if u == 1.0 else 0.0  # lower lip leads, so the cut opens upward
        ring.append((
            -(d + along * math.cos(heading) - up * math.sin(heading)),
            y,
            z + along * math.sin(heading) + up * math.cos(heading),
        ))
    return ring


def spout_root_ring(radius, gap, sides):
    return [(-(wall_x(y, SPOUT_Z + dz) + gap), y, SPOUT_Z + dz) for y, dz in circle(radius, sides)]


def build_spout(black, steel):
    stations = spout_stations()
    skin = [spout_root_ring(SPOUT_ROOT_R + grow, gap, sides) for gap, grow, sides in SPOUT_ROOT]
    skin += [spout_ring(s, 0.0, SPOUT_SIDES) for s in stations[:-1]] + [spout_ring(stations[-1], 0.0, LIP_SIDES)]
    bore = [spout_ring(stations[k - 1], 0.0016 - 0.0003 * stations[k - 1][3], sides) for k, sides in BORE_RINGS]
    bore.append(spout_root_ring(BORE_ROOT_R, SPOUT_ROOT[0][0], BORE_SIDES))
    slots = [0] * (len(skin) - 1) + [1] * (len(bore) + 1)
    return finish("KettleSpout", loft(skin + bore, closed=True, slots=slots), [black, steel], 50.0)


# --- handle ----------------------------------------------------------------

def rounded_path(points, radii):
    """Fillet the corners of a polyline; yields (x, z, heading) at most MAX_BEND apart."""
    path = []
    for (x0, z0), (x1, z1), (x2, z2), radius in zip(points, points[1:], points[2:], radii):
        h0, h1 = math.atan2(z1 - z0, x1 - x0), math.atan2(z2 - z1, x2 - x1)
        turn = math.remainder(h1 - h0, math.tau)
        cut = radius * math.tan(abs(turn) / 2)
        x, z = x1 - math.cos(h0) * cut, z1 - math.sin(h0) * cut
        side = math.copysign(radius, turn)
        count = math.ceil(abs(turn) / MAX_BEND)
        for k in range(count + 1):
            h = h0 + turn * k / count
            path.append((x + side * (math.sin(h) - math.sin(h0)), z - side * (math.cos(h) - math.cos(h0)), h))
    return path


def build_handle(insulator):
    ends = [(radius_at(WALL, z), z) for z in (UPPER_Z, LOWER_Z)]
    points = [ends[0], *GRIP_CORNERS, ends[1]]
    path = rounded_path(points, GRIP_RADII)
    # both ends stop 4 mm short of the wall, 10 mm deep inside their sockets
    for index, (end, corner) in ((0, (ends[0], GRIP_CORNERS[0])), (len(path) + 1, (ends[1], GRIP_CORNERS[1]))):
        t = 0.004 / math.dist(end, corner)
        heading = path[0 if index == 0 else -1][2]
        path.insert(index, (end[0] + (corner[0] - end[0]) * t, end[1] + (corner[1] - end[1]) * t, heading))

    travelled = [0.0]
    for p, q in zip(path, path[1:]):
        travelled.append(travelled[-1] + math.dist(p[:2], q[:2]))
    rings = []
    for (x, z, h), s in zip(path, travelled):
        swell = math.sin(math.pi * s / travelled[-1]) ** 2
        half_w, half_t = 0.0072 + 0.0023 * swell, 0.0048 + 0.0012 * swell
        rings.append([(x - v * half_t * math.sin(h), u * half_w, z + v * half_t * math.cos(h)) for u, v in GRIP])
    return finish("KettleHandle", loft(rings), [insulator], 60.0)


def socket_outline(grow):
    """Oval sleeve section (y, q), enlarged by grow along its normals."""
    ring = []
    for c, d in circle(1.0, SOCKET_SIDES):
        n = math.hypot(SOCKET_HALF_T * c, SOCKET_HALF_W * d)
        ring.append((c * (SOCKET_HALF_W + grow * SOCKET_HALF_T / n), d * (SOCKET_HALF_T + grow * SOCKET_HALF_W / n)))
    return ring


def build_socket(name, z0, corner, steel):
    """Steel sleeve on a saddle plate brazed to the wall; one rivet pins the handle end inside it."""
    r0 = radius_at(WALL, z0)
    h = math.atan2(corner[1] - z0, corner[0] - r0)

    def place(y, q, t):
        return r0 + t * math.cos(h) - q * math.sin(h), y, z0 + t * math.sin(h) + q * math.cos(h)

    def on_wall(gap, grow):
        """Slide each outline point along the sleeve axis until it sits gap in front of the wall."""
        ring = []
        for y, q in socket_outline(grow):
            t = 0.0
            for _ in range(6):  # the axis is nearly square to the wall, so this converges fast
                x, _y, z = place(y, q, t)
                t += (wall_x(y, z) + gap - x) / math.cos(h)
            ring.append(place(y, q, t))
        return ring

    rings = [on_wall(gap, grow) for gap, grow in SADDLE]
    rim = rings[2]
    for p, q in zip(rim, rim[1:] + rim[:1]):
        x, y, z = ((s + e) / 2 for s, e in zip(p, q))
        if not 0.0010 < x - wall_x(y, z) < 0.0014:  # a coarse edge would let the curved wall cut the plate
            raise ValueError(f"{name}: saddle plate leaves the wall at y={y:.4f}, z={z:.4f}")

    ends = ((SOCKET_LENGTH - 0.0012, 0.0), (SOCKET_LENGTH, -0.0012))
    rings += [[place(y, q, t) for y, q in socket_outline(grow)] for t, grow in ends]
    x, _, z = place(0.0, 0.0, 0.0080)
    rivet = [
        [(x + dx, side * (SOCKET_HALF_W + rise), z + dz) for dx, dz in circle(radius, sides)]
        for side, head in ((1, RIVET_HEAD), (-1, RIVET_HEAD[::-1])) for radius, rise, sides in head
    ]
    return [finish(name, loft(rings), [steel], 70.0), finish(f"{name}Rivet", loft(rivet), [steel], 60.0)]


def build():
    black = mat_metal(
        "KettlePowderCoat", kind="brushed_steel", color=(0.035, 0.035, 0.037), roughness=0.58,
        wear=0.04, painted=True, seed=2.0,
    )
    steel = mat_metal("KettleSteel", kind="brushed_steel", wear=0.06, seed=5.0)
    walnut = mat_wood("KettleWalnut", species="walnut", finish="satin", wear=0.05, grain_axis="Z", seed=8.0)
    for node in walnut.node_tree.nodes:  # the stock figure is sized for furniture; tighten it for a 27 mm knob
        if node.type == "MAPPING":
            node.inputs["Scale"].default_value = [2.2 * axis for axis in node.inputs["Scale"].default_value]
        elif node.type == "TEX_WAVE":
            node.wave_profile = "SIN"
    insulator = mat_plastic("KettleInsulator", color=(0.030, 0.027, 0.025), roughness=0.42, seed=6.0)

    return {
        "objects": [
            build_body(black, steel), build_lid(black, steel), build_knob(walnut), build_knob_screw(steel),
            build_spout(black, steel), build_handle(insulator),
            *build_socket("KettleUpperBoss", UPPER_Z, GRIP_CORNERS[0], steel),
            *build_socket("KettleLowerBoss", LOWER_Z, GRIP_CORNERS[1], steel),
        ],
        "glass_objects": [],
    }
