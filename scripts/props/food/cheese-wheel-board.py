"""Waxed cheese wheel with its cut wedge, a forked cheese knife and a bevelled walnut board."""

import math

import bmesh
import bpy
from mathutils import Matrix, Vector
from mathutils.geometry import delaunay_2d_cdt

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_food, mat_metal, mat_plastic

PROP_META = {
    "id": "cheese-wheel-board",
    "name_ja": "熟成チーズホイール＆ボード",
    "name_en": "Aged Cheese Wheel & Knife Board",
    "category": "food",
    "budget_tier": "small",
    "tex_res": 2048,
    "tags": [
        "チーズ", "チーズホイール", "チーズナイフ", "カッティングボード", "ウォールナット", "食べ物",
        "cheese", "cheese wheel", "cheese knife", "serving board", "walnut", "food",
    ],
    "description_ja": (
        "金色のワックスで覆った熟成チーズのホイールから、ひと切れを切り出して添えたセットです。"
        "切り口にはワックスの厚みと、気孔のあるクリーム色の生地が見えます。"
        "先が二股に分かれた穴あきのステンレスナイフは、中子を口金と木の柄に差し込んだ構造で、"
        "面取りしたウォールナットのボードに載っています。"
    ),
    "description_en": (
        "A golden waxed wheel of aged cheese with one wedge cut free and set beside it. "
        "The cut faces show the thickness of the wax and a creamy paste with recessed eyes. "
        "A pierced, fork-tipped stainless knife, its tang seated through a ferrule into the wooden "
        "handle, rests on a bevelled walnut board."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("wedge_paste_and_eyes", (0.080, -0.030, 0.050), (0.050, -0.200, 0.090)),
        ("wheel_notch_recess", (-0.045, 0.005, 0.052), (0.110, -0.190, 0.130)),
        ("knife_ferrule_tang", (0.020, -0.090, 0.028), (0.040, -0.130, 0.100)),
        ("board_bevel_ground_contact", (0.165, -0.110, 0.010), (0.080, -0.130, 0.050)),
    ],
    "cross_sections": [
        ("wheel_wax_paste_board", "X", -0.066),
        ("knife_tang_in_handle", "Y", -0.0915),
    ],
}

BOARD_W, BOARD_D, BOARD_H = 0.36, 0.25, 0.022
JOINTS = (-0.046, 0.040)  # glue lines between the board's three staves (y)
SINK = 0.0004  # resting parts overlap their support so no light leaks through the contact
UP = Vector((0, 0, 1))

# Cheese wheel: radius, height where the crown begins, rise of the crown, radius shared by both rounded edges.
RADIUS, HEIGHT, DOME, EDGE = 0.0830, 0.0520, 0.0008, 0.0110
WAX = 0.0022
STEP = 0.0006  # the pared paste sits just inside the wax, which keeps that edge crisp at hand-held range
WHEEL_AT = (-0.066, 0.030)
WEDGE_AT = (0.036, -0.020)
NOTCH_AT, NOTCH = math.radians(-48), math.radians(50)
WEDGE_TURN = math.radians(62)

# Eyes as (distance from the axis, height, radius, corners round the rim). A cut through an eye leaves a hollow on
# both sides, so the wedge and the wheel share one list per cut.
FRONT_CUT = [(0.029, 0.034, 0.0036, 15), (0.053, 0.020, 0.0048, 18)]
BACK_CUT = [(0.050, 0.031, 0.0042, 15)]

# Knife frame: ferrule mouth near x = 0, handle along +X, fork tip along -X, spine towards +Y, lying flat.
SPINE = [(-0.0120, 0.0058), (-0.0300, 0.0092), (-0.0880, 0.0110), (-0.1060, 0.0160), (-0.1165, 0.0250)]
CROTCH = [(-0.1150, 0.0190), (-0.1145, 0.0135), (-0.1175, 0.0108), (-0.1215, 0.0128)]
BELLY = [
    (-0.1310, 0.0200), (-0.1268, 0.0085), (-0.1160, -0.0015), (-0.0970, -0.0090), (-0.0700, -0.0126),
    (-0.0400, -0.0132), (-0.0170, -0.0118), (-0.0030, -0.0048),
]
TANG = [(0.034, -0.0030), (0.034, 0.0030)]
PLATE = 0.0016
GRIND = (0.0016, 0.0026, 0.0032, 0.0034, 0.0034, 0.0034, 0.0026)  # bevel width, from behind the fork to the heel
# Pierced slots as (x, y, half length, half height).
SLOTS = [
    (-0.0300, -0.0016, 0.0070, 0.0038),
    (-0.0520, -0.0014, 0.0080, 0.0044),
    (-0.0765, -0.0004, 0.0085, 0.0046),
]
SLOT_SEGS = 12
# Sections along the knife as (x, half width, half thickness).
FERRULE = [
    (-0.0040, 0.0059, 0.0047), (-0.0028, 0.0069, 0.0055), (0.0110, 0.0071, 0.0057),
]
HANDLE = [
    (0.0010, 0.0056, 0.0044), (0.0300, 0.0084, 0.0066), (0.0640, 0.0108, 0.0086),
    (0.0960, 0.0102, 0.0081), (0.1065, 0.0080, 0.0064), (0.1117, 0.0046, 0.0038),
]
BUTT = 0.1135
GRIP_SEGS = 14
KNIFE_TIP = (-0.112, -0.082)
KNIFE_YAW = math.radians(-4)
KNIFE_CO = "knife_co"  # vertex attribute with knife-frame coordinates, so grain and brushing follow the tilted knife


# --- Mesh helpers -----------------------------------------------------------

def stitch(bm, a, b, slot=0):
    """Join two vertex chains: quads if they match in length, otherwise triangles spread evenly along both."""
    i = j = 0
    while i + j < len(a) + len(b) - 2:
        if len(a) == len(b):
            corners = (a[i], a[i + 1], b[i + 1], b[i])
            i, j = i + 1, j + 1
        elif (i + 1) * (len(b) - 1) <= (j + 1) * (len(a) - 1):
            corners = (a[i], a[i + 1], b[j])
            i += 1
        else:
            corners = (a[i], b[j + 1], b[j])
            j += 1
        bm.faces.new(corners).material_index = slot


def skin(bm, rings, slot=0):
    """Cover successive closed rings; a ring of a single vertex closes that end to a point."""
    closed = [ring + ring[:1] if len(ring) > 1 else ring for ring in rings]
    for here, there in zip(closed, closed[1:]):
        stitch(bm, here, there, slot)


def finish(name, bm, mats, smooth=35.0):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = new_mesh_object(name, bm, mat=mats[0], auto_smooth_deg=smooth)
    for extra in mats[1:]:
        obj.data.materials.append(extra)
    return obj


def triangulate(loops):
    """Constrained triangulation of an outline minus its holes, as index triples into the joined loops."""
    points = [Vector(p) * 1000 for loop in loops for p in loop]  # millimetres keep the solver well conditioned
    edges, base = [], 0
    for loop in loops:
        edges += [(base + i, base + (i + 1) % len(loop)) for i in range(len(loop))]
        base += len(loop)

    def covered(p):
        crossings = 0
        for i, j in edges:
            a, b = points[i], points[j]
            if (a.y > p.y) != (b.y > p.y) and p.x < a.x + (p.y - a.y) * (b.x - a.x) / (b.y - a.y):
                crossings += 1
        return crossings % 2 == 1

    _, _, faces, origin, _, _ = delaunay_2d_cdt(points, edges, [], 0, 1e-5)
    tris = [[origin[v][0] for v in face] for face in faces]
    return [t for t in tris if covered((points[t[0]] + points[t[1]] + points[t[2]]) / 3)]


def spline(points, steps):
    """Catmull-Rom curve through the points, each span cut into its own number of steps."""
    padded = [points[0], *points, points[-1]]
    curve = []
    for *quad, count in zip(padded, padded[1:], padded[2:], padded[3:], steps):
        for k in range(count):
            t = k / count
            curve.append(tuple(
                0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3)
                for a, b, c, d in zip(*quad)
            ))
    return curve + [points[-1]]


def quarter(cx, cy, radius, first, bends):
    """Quarter turn from the angle `first`, drawn round the arc so that all `bends` corners turn equally.

    An inscribed arc turns twice as hard inside as at its ends; sharing the turn hides the facets with fewer corners.
    """
    step = math.radians(90 / bends)
    reach = radius / math.cos(step / 2)
    angles = [math.radians(first) + step * (k + 0.5) for k in range(bends)]
    return [(cx + reach * math.cos(a), cy + reach * math.sin(a)) for a in angles]


# --- Parts ------------------------------------------------------------------

def board(walnut):
    """Slab with a finger bevel underneath and a rolled top edge."""
    roll, corner = 0.0082, 0.030
    rows = [(0.010, 0.0), (0.0, 0.009), *reversed(quarter(roll, BOARD_H - roll, roll, 90, 3))]
    bm = bmesh.new()
    rings = []
    for i, z in rows:
        x, y, r = BOARD_W / 2 - corner, BOARD_D / 2 - corner, corner - i
        outline = [
            p for k, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)))
            for p in quarter(sx * x, sy * y, r, 90 * k, 7)
        ]
        rings.append([bm.verts.new((*p, z)) for p in outline])
    skin(bm, rings)
    bm.faces.new(rings[0])
    bm.faces.new(rings[-1])
    return finish("walnut_board", bm, [walnut])


def half_section(depth):
    """Wheel outline from base centre to crown centre as (radius, height), `depth` below the wax surface."""
    hub, r = RADIUS - EDGE, EDGE - depth
    return [Vector(p) for p in (
        (0.0, depth), *quarter(hub, EDGE, r, -90, 5), *quarter(hub, HEIGHT - EDGE, r, 0, 6), (0.0, HEIGHT + DOME - depth),
    )]


def cheese(name, start, sweep, segs, eyes, pose, mats):
    """Solid sector of the wheel: waxed skin outside, two pared paste faces meeting on the axis.

    `eyes` maps each cut face to its eyes: 1 is the first face of the sweep, -1 the last.
    """
    outer, inner = half_section(0.0), half_section(WAX)
    bm = bmesh.new()

    def lay(point, angle):
        # Hand-dipped wax is never truly round; the same swell drives wheel and wedge so they still match.
        r = point.x * (1 + 0.0035 * math.sin(3 * angle + 0.6) + 0.0025 * math.sin(5 * angle + 2.0))
        return bm.verts.new((r * math.cos(angle), r * math.sin(angle), point.y))

    # The two lowest laps face the board at under 40 degrees, so they make do with fewer segments.
    counts = [segs // 4, segs // 2] + [segs] * (len(outer) - 4)
    laps = [
        [lay(outer[0], 0.0)],
        *([lay(p, start + sweep * i / n) for i in range(n + 1)] for p, n in zip(outer[1:-1], counts)),
        [lay(outer[-1], 0.0)],
    ]
    for here, there in zip(laps, laps[1:]):
        stitch(bm, here, there)

    low, high = lay(inner[0], 0.0), lay(inner[-1], 0.0)
    middle = start + sweep / 2
    hub = Vector((math.cos(middle), math.sin(middle), 0)) * (STEP / math.sin(sweep / 2))  # where the set-back faces meet
    deep_low, deep_high = (bm.verts.new(hub + v.co) for v in (low, high))

    for end, angle, side in ((0, start, 1), (-1, start + sweep, -1)):
        axis = Vector((math.cos(angle), math.sin(angle), 0))
        inward = Vector((-axis.y, axis.x, 0)) * side
        rim = [low, *(lay(p, angle) for p in inner[1:-1]), high]
        pared = [deep_low, *(bm.verts.new(v.co + inward * STEP) for v in rim[1:-1]), deep_high]
        stitch(bm, [lap[end] for lap in laps], rim)
        stitch(bm, rim, pared)
        loops = [pared]
        for r, z, size, corners in eyes[side]:
            centre = axis * r + UP * z + inward * STEP
            mouth, throat = (
                [
                    bm.verts.new(centre + (axis * math.cos(t) + UP * 0.86 * math.sin(t)) * size * reach
                                 + inward * size * depth)
                    for t in (math.tau * (n + shift) / count for n in range(count))
                ]
                for count, shift, reach, depth in ((corners, 0.0, 1.0, 0.0), (corners // 3, 0.5, 0.72, 0.55))
            )
            skin(bm, [mouth, throat, [bm.verts.new(centre + inward * size * 0.85)]], slot=1)
            loops.append(mouth)
        flat = [v for loop in loops for v in loop]
        for tri in triangulate([[(v.co.dot(axis), v.co.z) for v in loop] for loop in loops]):
            bm.faces.new([flat[i] for i in tri]).material_index = 1

    bm.transform(pose)
    return finish(name, bm, mats, smooth=50.0)


def blade():
    """Pierced plate, ground from both sides to an edge along the belly.

    Also returns the lines where the grind meets the flats, as vertex index pairs.
    """
    spine, belly = spline(SPINE, (1, 1, 2, 2)), spline(BELLY, (2, 2, 2, 1, 1, 2, 2))
    outline = [Vector(p) for p in (*spine, *CROTCH, *belly, *TANG)]
    start = len(spine) + len(CROTCH) + 3
    bevel = dict(enumerate(GRIND, start))
    flat = []
    for i, p in enumerate(outline):
        along = (outline[(i + 1) % len(outline)] - outline[i - 1]).normalized()
        flat.append(p + Vector((-along.y, along.x)) * bevel.get(i, 0.0))
    loops = [flat]
    for x, y, a, b in SLOTS:
        # Corners spaced by slope, not by angle: that way the tight ends bend no harder than the long sides.
        slopes = [math.tau * n / SLOT_SEGS for n in range(SLOT_SEGS)]
        turns = [math.atan2(b * math.sin(s), a * math.cos(s)) for s in slopes]
        loops.append([Vector((x + a * math.cos(t), y + b * math.sin(t))) for t in turns])

    bm = bmesh.new()
    columns = []  # top, cutting edge where there is one, underside
    for i, p in enumerate(p for loop in loops for p in loop):
        edge = [bm.verts.new((*outline[i], 0.0))] if i in bevel else []
        columns.append([bm.verts.new((*p, PLATE / 2)), *edge, bm.verts.new((*p, -PLATE / 2))])
    for tri in triangulate(loops):
        for deck in (0, -1):
            bm.faces.new([columns[i][deck] for i in tri])
    base = 0
    for loop in loops:
        for i in range(len(loop)):
            stitch(bm, columns[base + i], columns[base + (i + 1) % len(loop)])
        base += len(loop)

    bm.verts.index_update()
    lines = {
        frozenset((columns[i][deck].index, columns[i + 1][deck].index))
        for i in range(start - 1, start + len(GRIND)) for deck in (0, -1)
    }
    return bm, lines


def grip(sections, butt=None):
    """Soft-cornered oval solid lofted along the knife axis; it rounds off to a point at `butt` if one is given."""
    bm = bmesh.new()
    rings = []
    for x, half_y, half_z in sections:
        ring = []
        for n in range(GRIP_SEGS):
            c, s = math.cos(math.tau * n / GRIP_SEGS), math.sin(math.tau * n / GRIP_SEGS)
            ring.append(bm.verts.new((
                x,
                half_y * math.copysign(abs(c) ** 0.86, c),
                half_z * math.copysign(abs(s) ** 0.86, s),
            )))
        rings.append(ring)
    bm.faces.new(rings[0])
    if butt is None:
        bm.faces.new(rings[-1])
    else:
        rings.append([bm.verts.new((butt, 0.0, 0.0))])
    skin(bm, rings)
    return bm


def lying_flat(points):
    """Pitch the knife so the two hull points either side of its balance (x = 0) both touch z = 0."""
    hull = []
    for p in sorted((v.x, v.z) for v in points):
        while len(hull) > 1:
            a, b = hull[-2], hull[-1]
            if (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) > 0:
                break
            hull.pop()
        hull.append(p)
    left, right = next((a, b) for a, b in zip(hull, hull[1:]) if a[0] <= 0 <= b[0])
    pitch = math.atan2(right[1] - left[1], right[0] - left[0])
    return Matrix.Rotation(pitch, 4, "Y") @ Matrix.Translation((-left[0], 0, -left[1]))


def knife(satin, steel, wood):
    plate, grind_lines = blade()
    parts = [
        ("knife_blade", plate, satin, 40.0),
        ("knife_ferrule", grip(FERRULE), steel, 40.0),
        ("knife_handle", grip(HANDLE, BUTT), wood, 50.0),
    ]
    rest = lying_flat([v.co for _, bm, _, _ in parts for v in bm.verts])
    pose = Matrix.Translation((*KNIFE_TIP, BOARD_H - SINK)) @ Matrix.Rotation(KNIFE_YAW, 4, "Z") @ rest
    for _, bm, _, _ in parts:
        frame = bm.verts.layers.float_vector.new(KNIFE_CO)
        for v in bm.verts:
            v[frame] = v.co
        bm.transform(pose)
    objects = [finish(name, bm, [mat], smooth) for name, bm, mat, smooth in parts]
    ground = [edge for edge in objects[0].data.edges if frozenset(edge.vertices) in grind_lines]
    assert len(ground) == len(grind_lines), "the blade's vertices were reordered, so its grind lines are lost"
    for edge in ground:
        edge.use_edge_sharp = True  # a 13 degree bevel is too shallow for the smoothing angle to keep crisp
    return objects


# --- Materials --------------------------------------------------------------

def add_node(nt, kind, inputs, **props):
    node = nt.nodes.new(kind)
    for key, value in props.items():
        setattr(node, key, value)
    for socket, value in inputs.items():
        if isinstance(value, bpy.types.NodeSocket):
            nt.links.new(value, node.inputs[socket])
        else:
            node.inputs[socket].default_value = value
    return node


def calc(nt, operation, *values):
    return add_node(nt, "ShaderNodeMath", dict(enumerate(values)), operation=operation).outputs[0]


def weighted(nt, base, *terms):
    """base + the sum of socket * weight."""
    for socket, weight in terms:
        base = calc(nt, "MULTIPLY_ADD", socket, weight, base)
    return base


def scaled(nt, vector, factor):
    return add_node(nt, "ShaderNodeVectorMath", {0: vector, 1: factor}, operation="MULTIPLY").outputs[0]


def combine(nt, *values):
    return add_node(nt, "ShaderNodeCombineXYZ", dict(enumerate(values))).outputs[0]


def streaks(nt, coords, cells_per_metre, detail=2.0):
    """0..1 noise with its own cell count per axis; a low count draws long fibres along that axis."""
    return add_node(
        nt, "ShaderNodeTexNoise", {"Vector": scaled(nt, coords, cells_per_metre), "Scale": 1.0, "Detail": detail}
    ).outputs["Fac"]


def ease(nt, value, low, high, at_low=0.0, at_high=1.0):
    """Smoothstep remap: soft shoulders keep grain borders from stair-stepping once they are baked to texels."""
    return add_node(
        nt, "ShaderNodeMapRange",
        {"Value": value, "From Min": low, "From Max": high, "To Min": at_low, "To Max": at_high},
        interpolation_type="SMOOTHSTEP",
    ).outputs["Result"]


def ramp(nt, value, *stops):
    node = add_node(nt, "ShaderNodeValToRGB", {"Fac": value})
    elements = node.color_ramp.elements
    for element, (position, rgb) in zip(elements, (stops[0], stops[-1])):
        element.position, element.color = position, (*rgb, 1.0)
    for position, rgb in stops[1:-1]:
        elements.new(position).color = (*rgb, 1.0)
    return node.outputs["Color"]


def new_shader(name):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    return mat, mat.node_tree


def drive(nt, color, rough, relief, depth, metallic=0.0):
    """Feed the Principled BSDF; `relief` (0..1) is sunk by up to `depth` metres."""
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Metallic"].default_value = metallic
    bump = add_node(nt, "ShaderNodeBump", {"Height": relief, "Distance": depth}, invert=True)
    for key, socket in (("Base Color", color), ("Roughness", rough), ("Normal", bump.outputs["Normal"])):
        nt.links.new(socket, bsdf.inputs[key])


def planed_walnut():
    """Oiled flat-sawn staves, planed flat: only pores and glue lines are sunk, the rings are pure pigment.

    The library's walnut ramps colour and gloss across every evenly spaced ring, which reads as corrugation.
    """
    mat, nt = new_shader("board_walnut")
    texco = add_node(nt, "ShaderNodeTexCoord", {}).outputs
    x, y, z = add_node(nt, "ShaderNodeSeparateXYZ", {0: texco["Object"]}).outputs
    past_joint = [calc(nt, "GREATER_THAN", y, at) for at in JOINTS]

    def per_stave(*values):
        """One hand-picked number per stave, front to back."""
        return weighted(nt, values[0], *((past, b - a) for past, a, b in zip(past_joint, values, values[1:])))

    # Each stave comes from another stretch of trunk, its pith 56-68 mm under the top face and 2-3 degrees off parallel:
    # that opens long arches on the faces and curves the same rings across both ends.
    along = calc(nt, "ADD", x, per_stave(0.0, 0.73, 1.61))
    bow = streaks(nt, combine(nt, along, y, z), (5.0, 6.0, 6.0), 1.0)
    across = calc(nt, "ADD", weighted(nt, y, (bow, 0.024)), per_stave(0.0805, -0.0020, -0.0745))
    height = calc(nt, "ADD", z, per_stave(0.040, 0.046, 0.034))
    radius = calc(nt, "SQRT", calc(nt, "MULTIPLY_ADD", across, across, calc(nt, "MULTIPLY", height, height)))
    radius = calc(nt, "MULTIPLY_ADD", x, per_stave(0.050, -0.042, 0.058), radius)
    wood = combine(nt, radius, across, along)

    drift = streaks(nt, wood, (90.0, 12.0, 3.0), 1.0)  # spreads the 3.4 mm ring pitch over roughly 2.4-6 mm
    phase = weighted(nt, calc(nt, "MULTIPLY", radius, math.tau / 0.0034), (drift, 9.0))
    # Skewed sine: every ring starts pale at once and darkens slowly outwards, so it does not read as even stripes.
    early = ease(nt, calc(nt, "SINE", weighted(nt, phase, (calc(nt, "SINE", phase), 0.7))), -0.9, 0.9)

    # Sliding each fibre lengthwise by its own amount staggers the pore ends, which would otherwise line up in columns.
    fibre = combine(nt, weighted(nt, along, (across, 7.3), (z, 5.1)), across, z)
    pores = calc(
        nt, "MULTIPLY", ease(nt, streaks(nt, fibre, (55.0, 1200.0, 1200.0), 1.0), 0.30, 0.44, 1.0, 0.0),
        weighted(nt, 0.35, (early, 0.65)),
    )
    # Irregular pigment bands carry the figure; the rings only tint it, and by a different amount from place to place.
    tone = weighted(
        nt, -0.335, (streaks(nt, wood, (150.0, 16.0, 2.5), 3.0), 1.3), (calc(nt, "MULTIPLY", early, drift), 0.30),
        (streaks(nt, fibre, (7.0, 380.0, 380.0)), 0.25), (pores, -0.28),
    )
    color = ramp(
        nt, tone,
        (0.0, (0.026, 0.0125, 0.0075)), (0.35, (0.082, 0.040, 0.022)), (0.62, (0.160, 0.082, 0.042)), (1.0, (0.310, 0.178, 0.095)),
    )

    gap = calc(nt, "MINIMUM", *(calc(nt, "ABSOLUTE", calc(nt, "SUBTRACT", y, at)) for at in JOINTS))
    joint = ease(nt, gap, 0.0001, 0.00045, 1.0, 0.0)
    # End grain drinks more oil, so both short sides stay darker and duller than the faces.
    ends = calc(nt, "ABSOLUTE", add_node(nt, "ShaderNodeSeparateXYZ", {0: texco["Normal"]}).outputs["X"])
    shade = calc(nt, "MULTIPLY", per_stave(0.96, 1.07, 0.90), weighted(nt, 1.0, (joint, -0.35), (ends, -0.22)))
    rough = weighted(nt, 0.40, (bow, 0.05), (tone, -0.12), (pores, 0.16), (ends, 0.10))  # about 0.37 on the faces
    drive(nt, scaled(nt, color, shade), rough, weighted(nt, joint, (pores, 0.5)), 2.5e-5)
    return mat


def knife_frame(nt):
    return add_node(nt, "ShaderNodeAttribute", {}, attribute_name=KNIFE_CO).outputs["Vector"]


def hairline_steel():
    """Even satin steel with fine brushing along the blade."""
    mat, nt = new_shader("blade_steel")
    lines = streaks(nt, knife_frame(nt), (9.0, 1000.0, 1000.0))
    color = ramp(nt, lines, (0.25, (0.565, 0.570, 0.580)), (0.75, (0.665, 0.670, 0.680)))
    drive(nt, color, weighted(nt, 0.27, (lines, 0.08)), lines, 1.0e-5, metallic=1.0)
    return mat


def handle_oak():
    """Straight-grained pale oak: soft fibres and short dark flecks along the handle."""
    mat, nt = new_shader("knife_handle_oak")
    coords = knife_frame(nt)
    flecks = ease(nt, streaks(nt, coords, (120.0, 1100.0, 1100.0), 1.0), 0.28, 0.42, 1.0, 0.0)
    tone = weighted(nt, streaks(nt, coords, (9.0, 330.0, 330.0), 3.0), (flecks, -0.12))
    color = ramp(nt, tone, (0.25, (0.300, 0.180, 0.080)), (0.50, (0.440, 0.285, 0.138)), (0.75, (0.545, 0.375, 0.195)))
    drive(nt, color, weighted(nt, 0.50, (tone, -0.16)), flecks, 0.6e-5)
    return mat


def build() -> dict:
    wax = mat_plastic("cheese_wax", color=(0.82, 0.42, 0.05), roughness=0.34, seed=1.0)
    paste = mat_food("cheese_paste", kind="cream", color=(0.88, 0.68, 0.32), seed=2.0)
    steel = mat_metal("knife_steel", kind="brushed_steel", roughness=0.26, wear=0.04, seed=4.0)

    level = BOARD_H - SINK
    wheel = cheese(
        "cheese_wheel", NOTCH_AT + NOTCH / 2, math.tau - NOTCH, 26, {1: BACK_CUT, -1: FRONT_CUT},
        Matrix.Translation((*WHEEL_AT, level)), [wax, paste],
    )
    wedge = cheese(
        "cheese_wedge", NOTCH_AT - NOTCH / 2, NOTCH, 10, {1: FRONT_CUT, -1: BACK_CUT},
        Matrix.Translation((*WEDGE_AT, level)) @ Matrix.Rotation(WEDGE_TURN, 4, "Z"), [wax, paste],
    )
    knife_parts = knife(hairline_steel(), steel, handle_oak())
    return {"objects": [board(planed_walnut()), wheel, wedge, *knife_parts], "glass_objects": []}
