"""Open Leather Journal & Fountain Pen.

Original procedural geometry and materials, dedicated to the public domain (CC0 1.0).
Units are metres. The reader sits at the front (-Y) and the cover lies on z=0.
"""
import math

import bmesh
import bpy
from mathutils import Matrix, Vector

from pipeline.craft_lib import clean_mesh, make_swept_tube, new_mesh_object, unwrap_prop_uvs
from pipeline.pbr_materials import _init_mat, _mix_color, mat_metal, mat_paper, mat_plastic

PROP_META = {
    "id": "open-leather-journal",
    "name_ja": "開いた革装ノートと万年筆",
    "name_en": "Open Leather Journal & Fountain Pen",
    "category": "books-stationery",
    "budget_tier": "small",
    "tex_res": 2048,
    "tags": [
        "ノート", "手帳", "革", "万年筆", "日記", "書斎", "文房具", "しおり",
        "journal", "notebook", "leather", "fountain pen", "diary", "stationery", "desk",
    ],
    "description_ja": (
        "縁をステッチで仕上げたサドルレザーの革装ノートを開き、右ページに黒い樹脂と真鍮の万年筆を置いたセット。"
        "綴じ目へ沈み込むページの曲面、層になった小口、編みひものしおりまで造形している。"
    ),
    "description_en": (
        "An open journal in stitched saddle leather with a dark resin and brass fountain pen lying on "
        "the right page. Curved page stacks dip into the sewn gutter, the edges show layered leaves, "
        "and a braided cord marks the place."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("nib_and_grip_on_page", (0.064, -0.043, 0.031), (-0.050, -0.105, 0.075)),
        ("cap_band_and_clip", (0.098, 0.046, 0.033), (0.090, -0.075, 0.075)),
        ("gutter_stitching", (0.000, -0.026, 0.008), (0.012, -0.100, 0.085)),
        ("cover_corner_ground_contact", (0.146, -0.0945, 0.004), (0.060, -0.090, 0.060)),
    ],
    "cross_sections": [
        ("gutter_pages_and_pen", "Y", 0.030),
        ("cover_under_page_stack", "X", 0.093),
    ],
}

COVER_HX, COVER_HY, COVER_T, COVER_R = 0.155, 0.107, 0.0032, 0.010
CORNER_STEPS = 4
# Cover section from the underside up, as (inset, height): rounded edge, rim, then the stitching channel.
COVER_LOOPS = (
    (0.0009, 0.0), (0.0, 0.0015), (0.0019, COVER_T),
    (0.0026, COVER_T - 0.0006), (0.0041, COVER_T - 0.0006), (0.0048, COVER_T),
)
RIM = 2  # index of the rim loop, kept as a hard edge
# Underside across the spine, as (x, height): a hinge groove on either side of a low rounded ridge.
FOLDS = ((0.0150, 0.0), (0.0120, 0.0011), (0.0, 0.0), (-0.0120, 0.0011), (-0.0150, 0.0))
STITCH_INSET = 0.00335  # middle of the channel
STITCH_PITCH = 0.0063

# Open-page curve as (distance from the gutter, height). Bends stay under 14 degrees and the last
# span is flat so the pen has a true plane to lie on. The first point is the edge of a 2 mm wide valley.
VALLEY = 0.0052
PAGE_TOP = (
    (0.0010, VALLEY), (0.0038, 0.0105), (0.0085, 0.0159), (0.0157, 0.0211),
    (0.0262, 0.0256), (0.0420, 0.0284), (0.1455, 0.0230),
)
PAGE_BASE = 0.0030  # 0.2 mm into the leather
PAGE_HY, PAGE_FORE, PAGE_LEAN = 0.1015, 0.1495, 0.0040
LEAF_GROUPS = ((0.0, 0.0), (0.42, 0.0), (0.47, 0.0006), (1.0, 0.0004))  # (share of the height, inset)
LEFT_FILL = 0.86  # the left stack holds fewer leaves

CORD_R, CORD_SEGS = 0.00135, 5

# Pen profile as (distance from the cap finial, radius).
BAND_Z, BAND_R = 0.0531, 0.0073
RING_Z, RING_R = 0.1098, 0.0059
PEN_BODY = (
    (0.0045, 0.0050), (0.0075, 0.0061), (0.0582, 0.0070), (0.0588, 0.0067), (0.0588, 0.0058),
    (0.1098, 0.0056), (0.1250, 0.0040), (0.1300, 0.0046), (0.1320, 0.0037),
)
# Facets around the pen, measured from its top: finest where they are seen.
PEN_ANGLES = [math.radians(a) for a in (*range(-120, 121, 15), 150, 180, 210)]
FINIAL_ANGLES = [math.radians(a) for a in (*range(-120, 121, 24), 180)]
IDENTITY = Matrix.Identity(4)

CRAFT = "craft_co"  # face-corner attribute that lays stitches, leaf lines and braid along the parts
HIDDEN = 0.08  # UV scale of faces that no view can reach


# --- Geometry ---------------------------------------------------------------


def loft(name, rings, mat, xf=IDENTITY, smooth_deg=35.0, strip_caps=False):
    """Closed solid skinned through vertex rings.

    strip_caps closes the ends with quads between mirrored ring indices, for ends that are not flat.
    """
    bm = bmesh.new()
    rows = [[bm.verts.new(xf @ Vector(p)) for p in ring] for ring in rings]
    for a, b in zip(rows, rows[1:]):
        for i in range(len(a)):
            j = (i + 1) % len(a)
            bm.faces.new((a[i], a[j], b[j], b[i]))
    for row in (rows[0], rows[-1]):
        if strip_caps:
            n = len(row)
            for i in range(n // 2 - 1):
                bm.faces.new((row[i], row[i + 1], row[n - 2 - i], row[n - 1 - i]))
        else:
            bm.faces.new(row)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth_deg)


def tag(obj, columns, coord):
    """Store coord(ring, column, on_cap) on every face corner of a ring-built mesh.

    Corners rather than vertices, so the faces that close a ring count on to `columns` instead of back to 0.
    """
    data = obj.data.attributes.new(CRAFT, "FLOAT_VECTOR", "CORNER").data
    for face in obj.data.polygons:
        slots = [divmod(v, columns) for v in face.vertices]
        cap = len({ring for ring, _ in slots}) == 1
        closing = not cap and {0, columns - 1} <= {column for _, column in slots}
        for loop, (ring, column) in zip(face.loop_indices, slots):
            data[loop].vector = coord(ring, columns if closing and column == 0 else column, cap)
    return obj


def sweep(name, path, radii, mat):
    """Round cord tagged with (mm along, turns around) for the braid shader."""
    cord = make_swept_tube(name, path, radii, ring_segs=CORD_SEGS, mat=mat)
    for edge in cord.data.edges:
        edge.use_edge_sharp = False  # five sides are meant to shade as a round
    run = [0.0]
    for p, q in zip(path, path[1:]):
        run.append(run[-1] + 1000.0 * math.dist(p, q))
    return tag(cord, CORD_SEGS, lambda ring, column, _cap: (run[ring], column / CORD_SEGS, 0.0))


def cover_loop(inset):
    """Rounded outline with extra points at the folds; points i and -1 - i mirror across y = 0."""
    r = COVER_R - inset
    hx, hy = COVER_HX - COVER_R, COVER_HY - COVER_R
    turns = [math.radians(90 * i / CORNER_STEPS) for i in range(CORNER_STEPS + 1)]
    corner = [(hx + r * math.cos(a), -hy - r * math.sin(a)) for a in turns]
    front = corner + [(x, -hy - r) for x, _ in FOLDS] + [(-x, y) for x, y in reversed(corner)]
    return front + [(x, -y) for x, y in reversed(front)]


def make_cover(leather):
    flat = [0.0] * (CORNER_STEPS + 1)
    bow = [math.sin(math.pi * i / CORNER_STEPS) for i in range(CORNER_STEPS + 1)]
    lift = flat + [z for _, z in FOLDS] + flat
    rub = bow + [0.0] * len(FOLDS) + bow  # wear peaks in the middle of each corner
    lift, rub = lift + lift[::-1], rub + rub[::-1]
    rings = [
        [(x, y, z + (dz if k == 0 else 0.0)) for (x, y), dz in zip(cover_loop(inset), lift)]
        for k, (inset, z) in enumerate(COVER_LOOPS)
    ]
    cover = loft("cover", rings, leather, smooth_deg=90.0, strip_caps=True)
    n = len(lift)
    for edge in cover.data.edges:
        a, b = edge.vertices
        hinge = a + b == n - 1 and 0.01 < abs(cover.data.vertices[a].co.x) < 0.02
        if hinge or a // n == b // n == RIM:
            edge.use_edge_sharp = True

    path = [Vector(p) for p in cover_loop(STITCH_INSET)]
    run = [0.0]
    for p, q in zip(path, path[1:] + path[:1]):
        run.append(run[-1] + (q - p).length)
    stitches = round(run[-1] / STITCH_PITCH)

    def coord(ring, column, cap):
        """(stitches counted along the seam, mm in from the edge, corner wear)."""
        return run[column] / run[-1] * stitches, 20.0 if cap else COVER_LOOPS[ring][0] * 1000.0, rub[column % n]

    return tag(cover, n, coord)


def page_z(x, fill=1.0):
    """Height of the open page at distance x from the gutter, level across the valley."""
    x = max(abs(x), PAGE_TOP[0][0])
    for (x0, z0), (x1, z1) in zip(PAGE_TOP, PAGE_TOP[1:]):
        if x <= x1:
            break
    return VALLEY + (z0 + (z1 - z0) * (x - x0) / (x1 - x0) - VALLEY) * fill


def make_page_stack(name, sign, fill, paper, edges):
    """Leaves fanned from the gutter in two groups, the upper one set back by a few leaves."""
    inner = [(x, page_z(x, fill)) for x, _ in PAGE_TOP[:-1]]
    if sign < 0:
        # This stack carries the folded sheet on the valley floor, which runs 0.2 mm into the other stack.
        inner = [(-0.0012, VALLEY), (0.0, VALLEY - 0.0004)] + inner
    fore_z = page_z(PAGE_TOP[-1][0], fill)
    rings = []
    for share, inset in LEAF_GROUPS:
        profile = [(x, z) for x, z in inner] + [(PAGE_FORE - PAGE_LEAN * share - inset, fore_z)]
        section = [(sign * x, PAGE_BASE + (z - PAGE_BASE) * share) for x, z in profile]
        y = PAGE_HY - inset
        rings.append([(x, -y, z) for x, z in section] + [(x, y, z) for x, z in reversed(section)])
    n = len(rings[0])
    stack = loft(name, rings, paper, smooth_deg=16.0, strip_caps=True)
    stack.data.materials.append(edges)
    for face in stack.data.polygons[:n * (len(rings) - 1)]:
        face.material_index = 1

    def coord(ring, column, _cap):
        """(mm along the edge, mm up a nominal 20 mm stack): lines of equal height follow the leaves."""
        x, y, _ = rings[ring][column % n]
        return (x + y) * 1000.0, LEAF_GROUPS[ring][0] * 20.0, 0.37

    return tag(stack, n, coord)


def make_loose_leaf(mat):
    """Top left leaf: it rises out of the page about 45 mm short of the fore-edge and curls away."""
    top = []
    for x in (0.0880, 0.1020, 0.1160, 0.1300, 0.1435):
        curl = 0.0062 * ((x - 0.0880) / 0.0555) ** 2
        top.append((-x, page_z(x, LEFT_FILL) - 0.0003 + curl))
    section = top + [(x, z - 0.00035) for x, z in reversed(top)]
    return loft("loose_leaf", [[(x, y, z) for x, z in section] for y in (-0.1004, 0.1008)], mat, strip_caps=True)


def make_gutter_threads(mat):
    """Sewing stitches: each span clears the paper by 0.3 mm and both ends sink into the fold."""
    taut, sunk = VALLEY + 0.0005, VALLEY - 0.0014
    ends = ((-0.0150, sunk), (-0.0132, taut), (0.0132, taut), (0.0150, sunk))
    return [
        sweep(f"gutter_thread_{i}", [(0.0, y + dy, z) for dy, z in ends], [0.0005] * len(ends), mat)
        for i, y in enumerate((-0.069, -0.023, 0.023, 0.069), 1)
    ]


def make_cord(mat):
    """Bookmark cord: sewn into the fold at the head, across the left page, knotted and frayed at the tail."""
    def swing(y):
        return -0.0375 * math.sin(math.pi / 2 * (0.0985 - y) / 0.150)

    path, radii = [(0.0, 0.0995, 0.0038)], [0.0006]
    for k in range(17):
        y = 0.0955 - 0.1940 * (k / 16) ** 1.2
        x = abs(swing(y))
        slope = (page_z(x + 0.0015, LEFT_FILL) - page_z(x - 0.0015, LEFT_FILL)) / 0.003
        path.append((-x, y, page_z(x, LEFT_FILL) + 0.00123 * math.hypot(1.0, slope)))
        radii.append(CORD_R)

    bend = [math.radians(a) for a in (0, 30, 60, 90)]
    over = page_z(swing(-PAGE_HY), LEFT_FILL) + 0.00123 - 0.0020
    for y, z, r in (
        *((-0.1008 - 0.0020 * math.sin(a), over + 0.0020 * math.cos(a), CORD_R) for a in bend),
        (-0.1029, 0.0140, CORD_R),
        *((-0.1054 + 0.0025 * math.cos(a), 0.0070 - 0.0025 * math.sin(a), CORD_R) for a in bend),
        (-0.1085, 0.0036, 0.0015), (-0.1098, 0.0030, 0.0026),  # knot, just off the cover edge
        (-0.1113, 0.0029, 0.0026), (-0.1126, 0.0024, 0.0013),
        (-0.1146, 0.0021, 0.0018), (-0.1170, 0.0022, 0.0020),  # frayed end on the ground
    ):
        path.append((swing(y), y, z))
        radii.append(r)
    cord = sweep("bookmark_cord", path, radii, mat)
    for vert, fray in zip(cord.data.vertices[-CORD_SEGS:], (-0.0014, 0.0007, -0.0005, 0.0009, -0.0010)):
        vert.co.y += fray
    return cord


def pen_frame():
    """Pen space (X up, Z toward the nib) laid on the flat of the right page.

    The cap band and the barrel ring are the two widest turnings, so they carry the pen.
    """
    (x0, z0), (x1, z1) = PAGE_TOP[-2:]
    normal = Vector((-(z1 - z0) / (x1 - x0), 0.0, 1.0)).normalized()
    heading = Vector((-0.355, -0.934, 0.0))
    along = (heading - normal * heading.dot(normal)).normalized()
    pitch = math.asin((BAND_R - RING_R) / (RING_Z - BAND_Z))
    axis = along * math.cos(pitch) - normal * math.sin(pitch)
    up = normal * math.cos(pitch) + along * math.sin(pitch)
    contact = Vector((0.0925, 0.0300, page_z(0.0925)))
    xf = Matrix((up, axis.cross(up), axis)).transposed().to_4x4()
    xf.translation = contact + normal * (BAND_R - 0.0002) - axis * BAND_Z
    return xf


def make_pen(resin, brass, gold):
    xf = pen_frame()

    def turned(name, profile, mat, angles=PEN_ANGLES):
        return loft(name, [[(r * math.cos(a), r * math.sin(a), z) for a in angles] for z, r in profile], mat, xf)

    def bevelled(z, half, r):
        return (z - half, r - 0.0004), (z - half + 0.0004, r), (z + half - 0.0004, r), (z + half, r - 0.0004)

    objs = [
        turned("pen_body", PEN_BODY, resin),
        turned("pen_finial", ((0.0, 0.0024), (0.0014, 0.0046), (0.0060, 0.0055)), brass, FINIAL_ANGLES),
        turned("pen_cap_band", bevelled(BAND_Z, 0.0031, BAND_R), brass),
        turned("pen_barrel_ring", bevelled(RING_Z, 0.0013, RING_R), brass),
    ]

    # Spring clip: rooted under the finial, touching the cap again just before its upturned tip.
    c, s = math.cos(math.radians(-25)), math.sin(math.radians(-25))
    rings = []
    for z, r, hw in (
        (0.0058, 0.0048, 0.0015), (0.0080, 0.0078, 0.0017), (0.0115, 0.0087, 0.0017),
        (0.0395, 0.0078, 0.0013), (0.0440, 0.0072, 0.0013), (0.0470, 0.0084, 0.0010),
    ):
        rings.append([
            ((r + dr) * c - dy * s, (r + dr) * s + dy * c, z)
            for dr, dy in ((-0.0005, -hw), (-0.0005, hw), (0.0005, hw), (0.0005, -hw))
        ])
    objs.append(loft("pen_clip", rings, brass, xf))

    # Nib: arched triangular plate as (z, half width, crown height, arch), seated 4.5 mm into the grip.
    nib = (
        (0.1275, 0.0027, 0.0030, 0.0012), (0.1345, 0.0031, 0.0030, 0.0013), (0.1385, 0.0030, 0.0028, 0.0011),
        (0.1505, 0.0006, 0.0012, 0.0002), (0.1525, 0.0004, 0.0007, 0.0001),
    )
    rings = [
        [(top - arch * u * u, hw * u, z) for u in (-1.0, -0.5, 0.0, 0.5, 1.0)] + [(top - 0.0006, 0.0, z)]
        for z, hw, top, arch in nib
    ]
    objs.append(loft("pen_nib", rings, gold, xf))

    def bar(name, stations):
        """Four-sided bar as (z, half width, top, bottom)."""
        rings = [[(hi, -hw, z), (hi, hw, z), (lo, hw, z), (lo, -hw, z)] for z, hw, hi, lo in stations]
        return loft(name, rings, resin, xf)

    objs.append(bar("pen_feed", ((0.1275, 0.0019, 0.0026, -0.0016), (0.1400, 0.0017, 0.0022, -0.0006), (0.1475, 0.0006, 0.0012, 0.0004))))
    # The slit opens into a breather hole at its upper end.
    objs.append(bar("pen_nib_slit", (
        (0.1368, 0.00020, 0.002925, 0.0025), (0.1375, 0.00048, 0.002890, 0.0025),
        (0.1386, 0.00012, 0.002830, 0.0025), (0.1504, 0.00012, 0.001240, 0.0009),
    )))
    return objs


# --- Materials --------------------------------------------------------------


def add_node(nt, kind, inputs, **props):
    """New shader node; each input is a constant or the output socket that feeds it."""
    node = nt.nodes.new(kind)
    for name, value in props.items():
        setattr(node, name, value)
    for key, value in inputs.items():
        if isinstance(value, bpy.types.NodeSocket):
            nt.links.new(value, node.inputs[key])
        else:
            node.inputs[key].default_value = value
    return node


def calc(nt, operation, a, b=0.0, c=0.0):
    return add_node(nt, "ShaderNodeMath", {0: a, 1: b, 2: c}, operation=operation).outputs[0]


def ramp(nt, value, lo, hi, to=(0.0, 1.0)):
    """Eased step from to[0] at lo to to[1] at hi; lo may be the larger bound."""
    inputs = {"Value": value, "From Min": lo, "From Max": hi, "To Min": to[0], "To Max": to[1]}
    return add_node(nt, "ShaderNodeMapRange", inputs, interpolation_type="SMOOTHSTEP").outputs["Result"]


def noise(nt, vector, scale, detail):
    """Noise with its own scale per axis, so it can be stretched into leaf lines or fibres."""
    scaled = add_node(nt, "ShaderNodeVectorMath", {0: vector, 1: scale}, operation="MULTIPLY").outputs[0]
    inputs = {"Vector": scaled, "Scale": 1.0, "Detail": detail, "Roughness": 0.7}
    return add_node(nt, "ShaderNodeTexNoise", inputs).outputs["Fac"]


def craft(nt):
    return add_node(nt, "ShaderNodeAttribute", {}, attribute_name=CRAFT).outputs["Vector"]


def split(nt, vector):
    return add_node(nt, "ShaderNodeSeparateXYZ", {0: vector}).outputs


def shade(color, k):
    return tuple(c * k for c in color)


def finish_surface(nt, bsdf, color, rough, relief, depth):
    nt.links.new(color, bsdf.inputs["Base Color"])
    nt.links.new(rough, bsdf.inputs["Roughness"])
    bump = add_node(nt, "ShaderNodeBump", {"Strength": 1.0, "Distance": depth, "Height": relief})
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])


def mat_cover_leather():
    """Saddle leather with a pebbled grain, burnished edges and waxed thread lying in the border channel."""
    mat, nt, bsdf, _ = _init_mat("saddle_leather")
    tan = (0.300, 0.130, 0.050)
    place = add_node(nt, "ShaderNodeTexCoord", {}).outputs["Object"]
    spine = calc(nt, "ABSOLUTE", split(nt, place)["X"])
    count, inset, corner = split(nt, craft(nt))

    def cells(scale, width, floor):
        node = add_node(nt, "ShaderNodeTexVoronoi", {"Vector": place, "Scale": scale}, feature="DISTANCE_TO_EDGE")
        return ramp(nt, node.outputs["Distance"], 0.0, width, to=(floor, 1.0))

    # Pebbles of about 1.2 mm, crossed by creases some 7 mm apart that still read on the underside.
    grain = calc(nt, "MULTIPLY", cells(800.0, 0.16, 0.0), cells(150.0, 0.05, 0.45))
    tone = ramp(nt, noise(nt, place, (40.0, 40.0, 40.0), 3.0), 0.34, 0.66, to=(0.78, 1.14))
    color = _mix_color(nt, 1.0, _mix_color(nt, grain, shade(tan, 0.50), shade(tan, 1.15)), tone, "MULTIPLY")

    hinge = ramp(nt, calc(nt, "ABSOLUTE", calc(nt, "SUBTRACT", spine, 0.0122)), 0.0026, 0.0005, to=(0.0, 0.60))
    burnish = ramp(nt, inset, 1.8, 0.4, to=(0.0, 0.85))
    color = _mix_color(nt, calc(nt, "MAXIMUM", hinge, burnish), color, (0.050, 0.020, 0.009))

    # Handling rubs the corners and the crown of the spine, nowhere else.
    at_corner = calc(nt, "MULTIPLY", corner, ramp(nt, inset, 2.4, 0.8))
    at_spine = ramp(nt, spine, 0.0050, 0.0005, to=(0.0, 0.6))
    scuffs = ramp(nt, noise(nt, place, (350.0, 350.0, 350.0), 2.0), 0.36, 0.62, to=(0.0, 0.5))
    color = _mix_color(nt, calc(nt, "MULTIPLY", calc(nt, "MAXIMUM", at_corner, at_spine), scuffs), color, (0.42, 0.23, 0.10))

    # Stitches 5.2 x 1.2 mm with round ends; each pair of neighbours shares a needle hole. Lengths are in mm.
    along = calc(nt, "MULTIPLY", count, STITCH_PITCH * 1000.0)
    from_middle = calc(nt, "PINGPONG", along, STITCH_PITCH * 500.0)
    across = calc(nt, "SUBTRACT", inset, STITCH_INSET * 1000.0)

    def squared_reach(offset):
        return calc(nt, "MULTIPLY_ADD", offset, offset, calc(nt, "MULTIPLY", across, across))

    reach = squared_reach(calc(nt, "MAXIMUM", calc(nt, "SUBTRACT", from_middle, 2.0), 0.0))
    thread = ramp(nt, reach, 0.36, 0.25)
    dome = calc(nt, "SQRT", calc(nt, "MAXIMUM", calc(nt, "MULTIPLY_ADD", reach, -1.0 / 0.36, 1.0), 0.0))
    hole = ramp(nt, squared_reach(calc(nt, "SUBTRACT", from_middle, STITCH_PITCH * 500.0)), 0.64, 0.06)
    ply = calc(nt, "SINE", calc(nt, "MULTIPLY_ADD", along, 5.2, calc(nt, "MULTIPLY", across, 3.6)))
    color = _mix_color(nt, calc(nt, "MULTIPLY", hole, 0.9), color, (0.030, 0.012, 0.006))
    strand = _mix_color(nt, ramp(nt, ply, -1.0, 1.0), (0.50, 0.38, 0.21), (0.84, 0.72, 0.50))
    color = _mix_color(nt, thread, color, strand)

    skin = calc(nt, "MULTIPLY", grain, calc(nt, "SUBTRACT", 1.0, thread))
    pitted = calc(nt, "MULTIPLY_ADD", skin, 0.09, calc(nt, "MULTIPLY", hole, -0.30))
    height = calc(nt, "MULTIPLY_ADD", dome, calc(nt, "MULTIPLY_ADD", ply, 0.04, 0.42), pitted)
    rough = calc(nt, "MULTIPLY_ADD", burnish, -0.15, ramp(nt, grain, 0.0, 1.0, to=(0.66, 0.46)))
    finish_surface(nt, bsdf, color, calc(nt, "MULTIPLY_ADD", thread, 0.30, rough), height, 0.001)
    return mat


def mat_braid(name, color, lay, strands, depth):
    """Plain braid: two opposed sets of strands take turns on top, one diamond at a time. lay is in mm."""
    mat, nt, bsdf, _ = _init_mat(name)
    along, around, _ = split(nt, craft(nt))
    run, turn = calc(nt, "DIVIDE", along, lay), calc(nt, "MULTIPLY", around, strands)
    helices = [calc(nt, step, run, turn) for step in ("ADD", "SUBTRACT")]
    rounds = []
    for helix in helices:
        off = calc(nt, "MULTIPLY_ADD", calc(nt, "FRACT", helix), 2.0, -1.0)
        rounds.append(calc(nt, "SUBTRACT", 1.0, calc(nt, "MULTIPLY", off, off)))
    swap = calc(nt, "PINGPONG", calc(nt, "ADD", *(calc(nt, "FLOOR", helix) for helix in helices)), 1.0)
    over = calc(nt, "MULTIPLY_ADD", swap, calc(nt, "SUBTRACT", rounds[1], rounds[0]), rounds[0])
    under = calc(nt, "SUBTRACT", calc(nt, "ADD", *rounds), over)
    relief = calc(nt, "MULTIPLY", over, calc(nt, "MULTIPLY_ADD", under, 0.7, 0.3))
    fibre = ramp(nt, noise(nt, craft(nt), (2.5, 30.0, 1.0), 0.0), 0.3, 0.7, to=(0.80, 1.12))
    tint = _mix_color(nt, 1.0, _mix_color(nt, relief, shade(color, 0.35), shade(color, 1.35)), fibre, "MULTIPLY")
    finish_surface(nt, bsdf, tint, ramp(nt, relief, 0.0, 1.0, to=(0.92, 0.78)), relief, depth)
    return mat


def mat_page_edges():
    """Paper seen edge-on: noise squeezed to a pitch of about 0.4 mm, so lines vary in length and tone."""
    mat, nt, bsdf, _ = _init_mat("journal_page_edges")
    lines = ramp(nt, noise(nt, craft(nt), (0.03, 5.0, 1.0), 0.0), 0.36, 0.60)
    tone = ramp(nt, noise(nt, craft(nt), (0.02, 0.6, 1.0), 1.0), 0.30, 0.70, to=(0.86, 1.06))
    color = _mix_color(nt, 1.0, _mix_color(nt, lines, (0.50, 0.41, 0.28), (0.86, 0.79, 0.64)), tone, "MULTIPLY")
    finish_surface(nt, bsdf, color, ramp(nt, lines, 0.0, 1.0, to=(0.92, 0.80)), lines, 0.00012)
    return mat


def mat_ruled_paper():
    """Cream paper with faint ruled lines 7.2 mm apart inside the margins."""
    mat = mat_paper("journal_paper", color=(0.85, 0.785, 0.64), seed=3.0)
    nt = mat.node_tree
    base = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"]
    x, y, _ = split(nt, add_node(nt, "ShaderNodeTexCoord", {}).outputs["Object"])
    reach = calc(nt, "ABSOLUTE", x)
    ink = ramp(nt, calc(nt, "PINGPONG", y, 0.0036), 0.00032, 0.00008, to=(0.0, 0.38))
    for value, outside, inside in ((reach, 0.0130, 0.0140), (reach, 0.1390, 0.1380), (y, -0.0840, -0.0830), (y, 0.0880, 0.0870)):
        ink = calc(nt, "MULTIPLY", ink, ramp(nt, value, outside, inside))
    nt.links.new(_mix_color(nt, ink, base.links[0].from_socket, (0.34, 0.41, 0.50)), base)
    return mat


# --- Texture atlas ----------------------------------------------------------


def atlas_share(part, face):
    """(UV scale, group) of a face; faces in different groups become separate islands."""
    if part.name == "cover":
        if face.normal.z < -0.8:
            return 0.70, 0
        if face.normal.z > 0.999 and face.center.z > COVER_T - 1e-5:
            return HIDDEN, 0
        # Border strips, cut at the spine and at the short sides so that each one fits the atlas.
        x, y = face.center.x, face.center.y
        return 2.4, 1 + (x > 0) + 2 * (y > 0) if abs(y) > COVER_HY - COVER_R else 5 + (x > 0)
    if part.name.startswith("pages"):
        if face.material_index == 1:
            return 2.1, 0
        return (HIDDEN if face.normal.z < -0.9 else 1.0), 0
    return {"loose_leaf": 1.0, "pen_body": 1.5, "bookmark_cord": 2.3}.get(part.name, 2.5), 0


def lay_out_atlas(parts):
    """Size the UV islands by how closely each surface is seen, then lock them.

    The shared unwrap gives every face one scale, which spends a third of the texture on the hidden
    side of the pages and leaves the leaf lines and stitches too few texels to read.
    """
    for part in parts:
        clean_mesh(part)  # split n-gons first: faces created later would miss this layout
    unwrap_prop_uvs(parts)
    for part in parts:
        uv = part.data.uv_layers["UVMap"].uv
        for face in part.data.polygons:
            scale, group = atlas_share(part, face)
            for loop in face.loop_indices:
                uv[loop].vector = uv[loop].vector * scale + Vector((10.0 * group, 0.0))

    tools = bpy.context.scene.tool_settings
    sync, tools.use_uv_select_sync = tools.use_uv_select_sync, True
    bpy.ops.object.select_all(action="DESELECT")
    for part in parts:
        part.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    # 6 px of padding at 2048; quarter turns only, so leaf lines and stitches stay parallel to the texel rows.
    bpy.ops.uv.pack_islands(rotate=True, rotate_method="CARDINAL", margin_method="FRACTION", margin=0.003)
    bpy.ops.object.mode_set(mode="OBJECT")
    tools.use_uv_select_sync = sync
    for part in parts:  # Edit Mode skips hidden faces, so the pipeline's own unwrap leaves this layout alone
        part.data.polygons.foreach_set("hide", [True] * len(part.data.polygons))

    # All islands share one pack scale, so one fore-edge face tells whether the leaf lines resolve.
    pages = parts[0].data
    face = max((f for f in pages.polygons if f.material_index == 1), key=lambda f: f.area)
    ring = [pages.uv_layers["UVMap"].uv[i].vector for i in face.loop_indices]
    uv_area = abs(sum(a.cross(b) for a, b in zip(ring, ring[1:] + ring[:1]))) / 2
    texel = 1000.0 * math.sqrt(face.area / uv_area) / PROP_META["tex_res"]
    assert texel < 0.20, f"0.4 mm leaf lines need finer texels on the page edges, got {texel:.3f} mm"


def build() -> dict:
    paper, edges = mat_ruled_paper(), mat_page_edges()
    cord = mat_braid("bookmark_cord", (0.300, 0.040, 0.035), lay=3.4, strands=3, depth=0.00035)
    thread = mat_braid("waxed_thread", (0.50, 0.29, 0.11), lay=1.5, strands=1, depth=0.00012)
    resin = mat_plastic("pen_resin", color=(0.018, 0.020, 0.032), roughness=0.16, seed=6.0)
    brass = mat_metal("pen_brass", kind="brass", wear=0.08, seed=7.0)
    gold = mat_metal("nib_gold", kind="brass", color=(0.92, 0.68, 0.30), roughness=0.20, wear=0.03, seed=8.0)

    parts = [
        make_page_stack("pages_right", 1, 1.0, paper, edges),
        make_page_stack("pages_left", -1, LEFT_FILL, paper, edges),
        make_loose_leaf(paper),
        make_cover(mat_cover_leather()),
        make_cord(cord),
        *make_gutter_threads(thread),
        *make_pen(resin, brass, gold),
    ]
    lay_out_atlas(parts)

    # LOD1 thins parts of 320 triangles or more to two thirds, but thins every part when that saves under 12 %.
    # Only the cover, pen body and cord may be thinned: pages, rings, nib and threads break when they are.
    tris = {p.name: sum(len(f.vertices) - 2 for f in p.data.polygons) for p in parts}
    thinned = {name: n for name, n in tris.items() if n >= 320}
    assert set(thinned) == {"cover", "pen_body", "bookmark_cord"}, f"LOD1 would thin {thinned}"
    assert sum(thinned.values()) * 0.33 > sum(tris.values()) * 0.14, "LOD1 would thin every part"
    return {"objects": parts, "glass_objects": []}
