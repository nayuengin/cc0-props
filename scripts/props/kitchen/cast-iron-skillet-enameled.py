"""Enameled Cast-Iron Skillet (Crimson): original procedural model, CC0 1.0."""
import math

import bmesh

from pipeline.craft_lib import apply_all_modifiers, clean_mesh, new_mesh_object
from pipeline.pbr_materials import mat_ceramic, mat_metal

PROP_META = {
    "id": "cast-iron-skillet-enameled",
    "name_ja": "ホーロー鋳鉄スキレット（レッド）",
    "name_en": "Enameled Cast-Iron Skillet (Crimson)",
    "category": "kitchen",
    "budget_tier": "small",
    "tex_res": 2048,
    "tags": [
        "スキレット", "フライパン", "ホーロー", "鋳鉄", "調理器具", "キッチン", "赤",
        "skillet", "frying pan", "enamel", "cast iron", "cookware", "kitchen", "red", "crimson",
    ],
    "description_ja": (
        "フランスの伝統的なホーロー鍋を思わせる、深い赤で仕上げた直径26cmの鋳鉄スキレット。"
        "外側と持ち手を覆うつややかなガラス質の表面には、下地の鋳肌がかすかに表れています。"
        "調理面はつや消しのサンドクリーム色で、縁はホーローを掛けず、油をなじませた黒い鋳鉄のまま残しました。"
        "左右に注ぎ口があり、しずく形の吊り穴が開いた持ち手の反対側には補助ハンドルが付いています。"
    ),
    "description_en": (
        "A 26 cm cast-iron skillet in the deep crimson vitreous enamel of traditional French cookware. The casting "
        "grain shows faintly through the glossy coat on the outside and both handles. The cooking surface is matte "
        "sand-cream enamel, and the rim is left as bare, seasoned black iron. It has two pour spouts, a teardrop "
        "hanging hole and a helper loop opposite the main handle."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("main_handle_root", (0.086, -0.005, 0.046), (0.06, -0.16, 0.11)),
        ("teardrop_hanging_hole", (0.168, 0.0, 0.050), (0.03, -0.11, 0.13)),
        ("helper_loop_joint", (-0.184, 0.0, 0.043), (-0.09, -0.14, 0.10)),
        ("pour_spout_and_ground_contact", (-0.046, -0.122, 0.026), (0.05, -0.18, 0.05)),
    ],
    "cross_sections": [
        ("handle_axis_section", "Y", 0.0),
        ("pour_spout_section", "X", -0.046),
    ],
}

PAN_X = -0.0457  # pan axis; centres the pan + both handles on the origin


def even(count):
    return [360 * k / count for k in range(count)]


# Ring columns in degrees from the main handle. The rim outline gets most of them: 5 deg steps,
# tightened around both spouts (at 90 and 270 deg). The base and the underside need fewer.
UNDERSIDE, BASE, COOK = even(24), even(48), even(36)
SPOUT = [1.9, 4.0, 7.6, 10.9]
RIM = sorted(
    (spout + step) % 360
    for spout in (90, 270)
    for step in [0, *SPOUT, *(-s for s in SPOUT), *range(15, 166, 5)]
)

# closed pan section, underside -> heat ring -> outer wall -> rim -> cooking surface
PROFILE = [
    (0.0890, 0.0024, UNDERSIDE), (0.0905, 0.0000, UNDERSIDE),
    (0.0960, 0.0000, BASE), (0.0972, 0.0024, BASE), (0.1030, 0.0062, BASE),
    (0.1300, 0.0495, RIM), (0.1296, 0.0512, RIM), (0.1283, 0.0520, RIM), (0.1259, 0.0515, RIM),
    (0.0985, 0.0098, COOK), (0.0930, 0.0074, COOK),
]
OUTER = PROFILE[4:7]
INNER = PROFILE[9:7:-1]
RIM_FROM, COOK_FROM = 5, 8  # first profile row of the bare iron rim and of the cooking surface

SPOUT_HALF_ANGLE, SPOUT_OUT, SPOUT_DIP = 12.5, 0.0050, 0.0014

ROOT_PLUG = 0.0012  # depth both handles are keyed into the 5 mm wall

# main handle half outline as (distance from the wall, half width)
SHAFT = [
    (-ROOT_PLUG, 0.0280), (0.0035, 0.0218), (0.0085, 0.0181), (0.0150, 0.0152),
    (0.0240, 0.0132), (0.0350, 0.0125), (0.0470, 0.01295),
]
FILLET_STATIONS = 3  # leading shaft stations that wrap the curved wall
HANDLE_ROOT_Z, HANDLE_LENGTH = 0.0420, 0.1201
HANDLE_END = (0.1029, 0.0172)  # rounded end as (centre, radius)
TOP_BEVEL, LOW_BEVEL, HOLE_BEVEL = 0.0028, 0.0034, 0.0016
# teardrop hanging hole: two round ends joined by their common tangents
HOLE_TIP, HOLE_END = (0.0725, 0.0030), (0.1005, 0.0082)
TIP_STEPS, END_STEPS = 4, 9  # arc segments per half

# helper loop: half ellipse spanning 2 x 34 mm, octagonal bar
LOOP_SPAN, LOOP_Z, LOOP_RISE = 0.0340, 0.0415, 0.0020
LOOP_TIP = 0.1540
BAR_HALF_W, BAR_HALF_T = 0.0055, 0.0046
BAR = [
    (1.0, 0.4, 0.92, 0.38), (0.5, 1.0, 0.38, 0.92), (-0.5, 1.0, -0.38, 0.92), (-1.0, 0.4, -0.92, 0.38),
    (-1.0, -0.4, -0.92, -0.38), (-0.5, -1.0, -0.38, -0.92), (0.5, -1.0, 0.38, -0.92), (1.0, -0.4, 0.92, -0.38),
]
LOOP_ROOT = [(-ROOT_PLUG, 0.0044), (0.0008, 0.0024)]  # casting fillet as (gap to the wall, growth)
LOOP_SWEEP, LOOP_STEPS = 66.0, 16  # bends run from +66 to -66 deg


def ease(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def radius_at(profile, z):
    for (r0, z0, _), (r1, z1, _) in zip(profile, profile[1:]):
        if z0 <= z <= z1:
            return r0 + (r1 - r0) * (z - z0) / (z1 - z0)
    raise ValueError(f"z={z:.4f} is outside the profile")


def wall_x(y, z):
    """Outer wall distance from the pan axis along the handle axis."""
    return math.sqrt(radius_at(OUTER, z) ** 2 - y * y)


def plug_x(y, z):
    x = wall_x(y, z) - ROOT_PLUG
    # 2 mm spare: the straight edges between root verts sag up to 0.8 mm further in
    assert math.hypot(x, y) > radius_at(INNER, z) + 0.002, "handle root breaks through the pan wall"
    return x


def stitch(bm, low, high):
    """Join two rows of (position, vert) along the shortest diagonals; the rows may differ in count."""
    low, high = [*low, (math.inf, None)], [*high, (math.inf, None)]
    faces, i, j = [], 0, 0
    while i < len(low) - 2 or j < len(high) - 2:
        start = low[i][1], high[j][1]
        to_low, to_high = low[i + 1][0] - high[j][0], high[j + 1][0] - low[i][0]
        i, j = i + (to_low <= to_high), j + (to_high <= to_low)
        # a row that did not advance repeats its vert, which leaves a triangle
        faces.append(bm.faces.new(list(dict.fromkeys((start[0], low[i][1], high[j][1], start[1])))))
    return faces


def finish(name, bm, mat, smooth_deg):
    obj = new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth_deg)
    # split n-gons here with their normals kept: clean_mesh splits the rest blindly, which tilts the shading
    split = obj.modifiers.new("SplitNgons", "TRIANGULATE")
    split.min_vertices, split.keep_custom_normals = 5, True
    return obj


# --- pan -------------------------------------------------------------------

def pan_point(deg, r, z, spouts):
    """The spouts move the whole rim bead as one, and the wall below blends back to the round base."""
    off = abs(math.remainder(deg - 90, 180))
    pinch = math.cos(math.pi / 2 * min(off / SPOUT_HALF_ANGLE, 1.0)) ** 2 if spouts else 0.0
    r += SPOUT_OUT * pinch
    angle = math.radians(deg)
    return PAN_X + r * math.cos(angle), r * math.sin(angle), z - SPOUT_DIP * pinch


def build_pan(exterior, rim, interior):
    bm = bmesh.new()
    rings = [
        [(deg, bm.verts.new(pan_point(deg, r, z, spouts=columns is RIM))) for deg in columns]
        for r, z, columns in PROFILE
    ]
    bm.faces.new([v for _, v in rings[0]])
    bm.faces.new([v for _, v in rings[-1]]).material_index = 2
    closed = [[*ring, (360, ring[0][1])] for ring in rings]
    for i, (low, high) in enumerate(zip(closed, closed[1:])):
        for face in stitch(bm, low, high):
            face.material_index = (i >= RIM_FROM) + (i >= COOK_FROM)
    pan = finish("SkilletPan", bm, exterior, 55.0)
    pan.data.materials.append(rim)
    pan.data.materials.append(interior)

    # normalize_prop repeats these two steps; running them here exposes the final floor normals
    apply_all_modifiers(pan)
    clean_mesh(pan)
    lean = max(
        math.degrees(pan.data.corner_normals[c].vector.angle((0, 0, 1)))
        for face in pan.data.polygons if face.material_index == 2 and face.normal.z > 0.999
        for c in face.loop_indices
    )
    assert lean < 1.0, f"floor normals lean {lean:.1f} deg, so the floor cannot shade as one flat disc"
    return pan


# --- main handle -----------------------------------------------------------

def arc(circle, start_deg, end_deg, count):
    centre, radius = circle
    angles = [math.radians(start_deg + (end_deg - start_deg) * k / count) for k in range(count + 1)]
    return [(centre + radius * math.cos(a), radius * math.sin(a)) for a in angles]


def offset(loop, amount, closed):
    """Move an outline along its left-hand normal (away from the hole / out of the handle).

    Corners are mitred, so every edge moves by exactly `amount` however uneven the point spacing is.
    """
    normals = []
    for (s0, y0), (s1, y1) in zip(loop, loop[1:] + loop[:1]):
        size = math.hypot(s1 - s0, y1 - y0)
        normals.append(((y0 - y1) / size, (s1 - s0) / size))
    moved = []
    for k, (s, y) in enumerate(loop):
        before = normals[k - 1] if closed or k > 0 else normals[k]
        after = normals[k] if closed or k < len(loop) - 1 else normals[k - 1]
        ns, ny = before[0] + after[0], before[1] + after[1]
        mitre = 2 * amount / (ns * ns + ny * ny)
        moved.append((s + ns * mitre, y + ny * mitre))
    return moved


def handle_faces_z(s):
    """Top and bottom height: a gentle rise to the tip, with a fillet where it meets the wall."""
    t = ease(s / HANDLE_LENGTH)
    mid, half = HANDLE_ROOT_Z + 0.0082 * t, 0.00625 - 0.00145 * t
    flare = max(1 - s / 0.0085, 0.0) ** 2
    return mid + half + 0.0020 * flare, mid - half - 0.0030 * flare


def handle_point(s, y, z):
    """Stations follow the curved, sloped wall at the root and straighten out along the shaft."""
    root = radius_at(OUTER, HANDLE_ROOT_Z)
    follow = min(max(1 - s / 0.024, 0.0), 1.0) ** 2
    # past the root the handle rises above the rim, where there is no wall left to follow
    bend = follow * (wall_x(y, z) - root) if follow > 0 else 0.0
    return PAN_X + root + s + bend, y, z


def section_columns(bm, loop, top_bevel, low_bevel, side, closed):
    """Four verts per outline point: top face, two on the side wall, bottom face."""
    top, low = offset(loop, side * top_bevel, closed), offset(loop, side * low_bevel, closed)
    columns = []
    for p, t, b in zip(loop, top, low):
        z_top, z_low = handle_faces_z(p[0])
        columns.append([bm.verts.new(handle_point(*q, z)) for q, z in (
            (t, z_top), (p, z_top - top_bevel), (p, z_low + low_bevel), (b, z_low),
        )])
    return columns


def build_main_handle(mat):
    half = SHAFT + arc(HANDLE_END, 94.4, 0, END_STEPS)
    tangent = math.degrees(math.acos((HOLE_TIP[1] - HOLE_END[1]) / (HOLE_END[0] - HOLE_TIP[0])))
    hole = arc(HOLE_TIP, 180, tangent, TIP_STEPS) + arc(HOLE_END, tangent, 0, END_STEPS)
    outline = half + [(s, -y) for s, y in reversed(half[:-1])]
    teardrop = hole + [(s, -y) for s, y in reversed(hole[1:-1])]

    bm = bmesh.new()
    rim = section_columns(bm, outline, TOP_BEVEL, LOW_BEVEL, -1, closed=False)
    eye = section_columns(bm, teardrop, HOLE_BEVEL, HOLE_BEVEL, 1, closed=True)
    # centre verts wrap the root around the wall; edges straight across it would cut into the pan
    spine = [
        {lvl: bm.verts.new(handle_point(s, 0.0, z)) for lvl, z in zip((0, 3), handle_faces_z(s))}
        for s, _ in SHAFT[:FILLET_STATIONS]
    ]
    for v in (*rim[0], *rim[-1], *spine[0].values()):
        v.co.x = PAN_X + plug_x(v.co.y, v.co.z)

    for lvl in range(3):
        for a, b in (*zip(rim, rim[1:]), *zip(eye, eye[1:] + eye[:1])):
            bm.faces.new((a[lvl], b[lvl], b[lvl + 1], a[lvl + 1]))

    neck = len(SHAFT) - 1
    flanks = ((rim, eye), (rim[::-1], eye[:1] + eye[:0:-1]))
    eye_steps = [*(k / 10 for k in range(TIP_STEPS + 1)), *range(1, END_STEPS + 2)]  # tip fans from the neck
    for lvl in (0, 3):
        rows = [
            [(-1, left[lvl]), *((0, centre[lvl]) for centre in spine[i:i + 1]), (1, right[lvl])]
            for i, (left, right) in enumerate(zip(rim[:neck + 1], rim[::-1]))
        ]
        for near, far in zip(rows, rows[1:]):
            stitch(bm, near, far)
        bm.faces.new((rim[neck][lvl], eye[0][lvl], rim[-1 - neck][lvl]))
        for outer, inner in flanks:
            stitch(
                bm,
                [(k, column[lvl]) for k, column in enumerate(outer[neck:neck + END_STEPS + 2])],
                [(k, column[lvl]) for k, column in zip(eye_steps, inner)],
            )

    for column in (rim[0], rim[-1]):
        bm.faces.new((*column, spine[0][3], spine[0][0]))
    return finish("SkilletHandle", bm, mat, 60.0)


# --- helper loop -----------------------------------------------------------

def loop_point(psi, reach):
    """Ellipse point whose outward normal is at angle psi, so equal psi steps bend equally."""
    size = math.hypot(reach * math.cos(psi), LOOP_SPAN * math.sin(psi))
    return reach ** 2 * math.cos(psi) / size, LOOP_SPAN ** 2 * math.sin(psi) / size


def loop_root_ring(side, gap, growth):
    ring = []
    for u, v, nu, nv in BAR:
        y = LOOP_SPAN + u * BAR_HALF_W + nu * growth
        z = LOOP_Z + v * BAR_HALF_T + nv * growth
        x = plug_x(y, z) if gap == -ROOT_PLUG else wall_x(y, z) + gap
        ring.append((PAN_X - x, side * y, z))
    return ring


def loop_bend_ring(psi):
    start = wall_x(LOOP_SPAN, LOOP_Z)
    reach = LOOP_TIP - BAR_HALF_W - start
    px, py = loop_point(psi, reach)
    return [
        (
            PAN_X - (start + px + u * BAR_HALF_W * math.cos(psi)),
            py + u * BAR_HALF_W * math.sin(psi),
            LOOP_Z + LOOP_RISE * px / reach + v * BAR_HALF_T,
        )
        for u, v, _, _ in BAR
    ]


def build_helper_loop(mat):
    rings = [loop_root_ring(1, gap, grow) for gap, grow in LOOP_ROOT]
    rings += [loop_bend_ring(math.radians(LOOP_SWEEP * (1 - 2 * k / LOOP_STEPS))) for k in range(LOOP_STEPS + 1)]
    rings += [loop_root_ring(-1, gap, grow) for gap, grow in reversed(LOOP_ROOT)]

    bm = bmesh.new()
    verts = [[bm.verts.new(p) for p in ring] for ring in rings]
    for a, b in zip(verts, verts[1:]):
        for k in range(len(BAR)):
            n = (k + 1) % len(BAR)
            bm.faces.new((a[k], a[n], b[n], b[k]))
    bm.faces.new(verts[0])
    bm.faces.new(verts[-1])
    return finish("SkilletHelperLoop", bm, mat, 75.0)


# --- enamel ----------------------------------------------------------------

def crimson_enamel():
    """Glossy glaze over cast iron: the casting grain drives both the ripple and the roughness."""
    mat = mat_ceramic("SkilletCrimsonEnamel", color=(0.36, 0.010, 0.016), glaze="glossy", seed=4.0)
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    bsdf = next(node for node in nodes if node.type == "BSDF_PRINCIPLED")
    bump = bsdf.inputs["Normal"].links[0].from_node
    grain = bump.inputs["Height"].links[0].from_node
    # the glass fills the fine sand pits, so only the broad 3 mm undulation of the casting is left
    grain.inputs["Scale"].default_value = 28.0
    grain.inputs["Detail"].default_value = 2.0
    bump.inputs["Strength"].default_value = 0.08

    gloss = nodes.new("ShaderNodeMapRange")
    for socket, value in (("From Min", 0.3), ("From Max", 0.7), ("To Min", 0.10), ("To Max", 0.16)):
        gloss.inputs[socket].default_value = value
    links.new(grain.outputs["Fac"], gloss.inputs["Value"])
    links.new(gloss.outputs["Result"], bsdf.inputs["Roughness"])
    return mat


def build():
    crimson = crimson_enamel()
    rim = mat_metal(
        "SkilletRimIron", kind="cast_iron", color=(0.032, 0.029, 0.027), roughness=0.62, wear=0.04, seed=4.0,
    )
    cream = mat_ceramic("SkilletCreamEnamel", color=(0.71, 0.60, 0.43), glaze="matte", seed=9.0)
    return {
        "objects": [build_pan(crimson, rim, cream), build_main_handle(crimson), build_helper_loop(crimson)],
        "glass_objects": [],
    }
