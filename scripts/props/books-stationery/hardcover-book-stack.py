"""Hardcover Book Stack (3 Volumes).

Original procedural geometry and materials, dedicated to the public domain (CC0 1.0).
Units are metres. The spines face the front (-Y) and the bottom book lies on z=0.
"""
import math

import bmesh
import bpy
from mathutils import Matrix, Vector

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import _init_mat, _mix_color, mat_fabric, mat_metal

PROP_META = {
    "id": "hardcover-book-stack",
    "name_ja": "洋書ハードカバー3冊スタック",
    "name_en": "Hardcover Book Stack (3 Volumes)",
    "category": "books-stationery",
    "budget_tier": "small",
    "tex_res": 2048,
    "tags": [
        "本", "洋書", "ハードカバー", "積み本", "書斎", "しおり", "金箔",
        "book", "hardcover", "book stack", "antique", "library", "study", "ribbon bookmark",
    ],
    "description_ja": (
        "深緑・臙脂・紺のハードカバー洋書を、向きを少しずつずらして3冊積んだプロップ。"
        "丸背には背バンドと金箔の線が入り、表紙より奥まった小口と、一番上の本から垂れるしおり紐も造形している。"
    ),
    "description_en": (
        "Three hardcover volumes in forest green, burgundy and navy, stacked at loose angles. "
        "Rounded spines carry raised bands edged with gold foil, the page blocks sit back from the "
        "boards, and a ribbon marker drapes out of the top book."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("spine_bands_and_gold", (0.010, -0.078, 0.062), (0.050, -0.150, 0.045)),
        ("ribbon_from_pages", (0.098, -0.010, 0.086), (0.120, -0.060, 0.050)),
        ("fore_edge_overhang", (-0.030, 0.076, 0.060), (-0.060, 0.140, 0.050)),
        ("ground_contact_corner", (0.106, -0.070, 0.014), (0.085, -0.125, 0.045)),
    ],
    "cross_sections": [
        ("spine_shell_and_page_blocks", "X", -0.010),
        ("boards_overhang_lengthwise", "Y", 0.010),
    ],
}

ARC = 7  # spine facets, about 10 degrees per bend
BOARD = 0.0030
BEVEL = 0.0008  # chamfer on the board edges
JOINT = 0.0060  # hinge gap between the spine shoulder and the board
SHELL = 0.0022  # leather thickness at the back of the spine
SQUARE = 0.0032  # overhang of the boards past the page block
PAGE_RINGS = 9  # outlines through the page block, enough to keep the hollow fore-edge round
RIBBON = 0.0006  # ribbon thickness
THREAD = 0.0008  # bookcloth thread pitch, coarse enough for the 2048 atlas to resolve
RUBBED = (0.34, 0.26, 0.18)  # bare fibre showing through a worn cover
BOOK_CO = "book_co"  # vertex attribute: position inside the book, before it is turned and stacked

# h runs along X, w along Y (spine to fore-edge), t is the thickness.
BOOKS = (
    {"key": "green", "h": 0.232, "w": 0.163, "t": 0.0430, "sag": 0.0075, "yaw": 3.0, "at": (0.0, 0.0), "bands": 5,
     "cloth": False, "color": (0.035, 0.105, 0.055)},
    {"key": "burgundy", "h": 0.214, "w": 0.151, "t": 0.0380, "sag": 0.0068, "yaw": -8.0, "at": (-0.002, 0.001), "bands": 4,
     "cloth": False, "color": (0.190, 0.022, 0.032)},
    {"key": "navy", "h": 0.196, "w": 0.139, "t": 0.0340, "sag": 0.0062, "yaw": 7.0, "at": (-0.006, 0.0), "bands": 4,
     "cloth": True, "color": (0.022, 0.045, 0.125)},
)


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
    """Noise with its own scale per axis, so it can be stretched into threads or leaf lines."""
    scaled = add_node(nt, "ShaderNodeVectorMath", {0: vector, 1: scale}, operation="MULTIPLY").outputs[0]
    inputs = {"Vector": scaled, "Scale": 1.0, "Detail": detail, "Roughness": 0.7}
    return add_node(nt, "ShaderNodeTexNoise", inputs).outputs["Fac"]


def finish_surface(nt, bsdf, relief, color, rough, depth):
    """Drive roughness and normal from the relief that also tints the colour, so grooves read as grooves."""
    nt.links.new(color, bsdf.inputs["Base Color"])
    nt.links.new(ramp(nt, relief, 0.0, 1.0, to=rough), bsdf.inputs["Roughness"])
    bump = add_node(nt, "ShaderNodeBump", {"Strength": 1.0, "Distance": depth, "Height": relief})
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])


def mat_page_edges():
    """Paper seen edge-on: noise squeezed across the thickness gives leaf lines of uneven width and tone."""
    mat, nt, bsdf, _ = _init_mat("page_block")
    position = add_node(nt, "ShaderNodeTexCoord", {}).outputs["Object"]
    lines = ramp(nt, noise(nt, position, (1.5, 1.5, 900.0), 1.0), 0.34, 0.60)
    color = _mix_color(nt, lines, (0.54, 0.45, 0.31), (0.86, 0.79, 0.63))
    finish_surface(nt, bsdf, lines, color, rough=(0.92, 0.80), depth=0.00012)
    return mat


def mat_cover(spec):
    """Pebbled leather or plain-weave bookcloth, laid out in the book's own coordinates."""
    mat, nt, bsdf, _ = _init_mat(f"cover_{spec['key']}")
    local = add_node(nt, "ShaderNodeAttribute", {}, attribute_name=BOOK_CO).outputs["Vector"]
    x, y, z = add_node(nt, "ShaderNodeSeparateXYZ", {0: local}).outputs
    if spec["cloth"]:
        # The cloth follows the surface: its cross threads run along y on the boards and along z on the spine.
        normal = add_node(nt, "ShaderNodeNewGeometry", {}).outputs["True Normal"]
        up = add_node(nt, "ShaderNodeSeparateXYZ", {0: normal}).outputs["Z"]
        on_board = calc(nt, "GREATER_THAN", calc(nt, "ABSOLUTE", up), 0.65)
        across = calc(nt, "MULTIPLY_ADD", on_board, calc(nt, "SUBTRACT", y, z), z)
        waves = [calc(nt, "SINE", calc(nt, "MULTIPLY", axis, math.pi / THREAD)) for axis in (x, across)]
        plane = add_node(nt, "ShaderNodeCombineXYZ", {"X": x, "Y": across}).outputs[0]
        warp = noise(nt, plane, (1 / THREAD, 40.0, 1.0), 0.0)
        weft = noise(nt, plane, (40.0, 1 / THREAD, 1.0), 0.0)
        uneven = calc(nt, "MULTIPLY_ADD", calc(nt, "ADD", warp, weft), 0.8, -0.3)
        relief = calc(nt, "MULTIPLY_ADD", calc(nt, "MULTIPLY", *waves), 0.3, uneven)
        shades, rough, depth = (0.60, 1.55), (0.94, 0.80), 0.00020
    else:
        # Pebbles just under 2 mm across, parted by soft creases.
        cells = add_node(nt, "ShaderNodeTexVoronoi", {"Vector": local, "Scale": 520.0}, feature="DISTANCE_TO_EDGE")
        relief = ramp(nt, cells.outputs["Distance"], 0.0, 0.16)
        shades, rough, depth = (0.55, 1.15), (0.64, 0.42), 0.00010
    color = _mix_color(nt, relief, *(tuple(c * k for c in spec["color"]) for k in shades))

    # Handling rubs the outer corners of the boards and both ends of the spine, nowhere else.
    end, fore, shoulder = spec["h"] / 2, spec["w"] / 2, spec["sag"] - spec["w"] / 2
    at_end = ramp(nt, calc(nt, "ABSOLUTE", x), end - 0.009, end)
    at_fore = ramp(nt, y, fore - 0.009, fore)
    on_spine = ramp(nt, y, shoulder + 0.002, shoulder - 0.001)
    patches = ramp(nt, noise(nt, local, (350.0, 350.0, 350.0), 2.0), 0.36, 0.62, to=(0.0, 0.45))
    rubbed = calc(nt, "MULTIPLY", calc(nt, "MULTIPLY", at_end, calc(nt, "MAXIMUM", at_fore, on_spine)), patches)
    finish_surface(nt, bsdf, relief, _mix_color(nt, rubbed, color, RUBBED), rough, depth)
    return mat


def new_book_mesh(xf):
    """Empty bmesh, plus a function that adds a vertex and records its position inside the book."""
    bm = bmesh.new()
    layer = bm.verts.layers.float_vector.new(BOOK_CO)

    def vert(p):
        v = bm.verts.new(xf @ Vector(p))
        v[layer] = p
        return v

    return bm, vert


def loft(name, rings, mat, xf, smooth_deg=35.0, closed=False):
    """Solid skinned through equal-length vertex rings: capped ends, or a closed loop of rings."""
    bm, vert = new_book_mesh(xf)
    rows = [[vert(p) for p in ring] for ring in rings]
    for a, b in zip(rows, rows[1:] + rows[:1] if closed else rows[1:]):
        for i in range(len(a)):
            j = (i + 1) % len(a)
            bm.faces.new((a[i], a[j], b[j], b[i]))
    if not closed:
        bm.faces.new(rows[0][::-1])
        bm.faces.new(rows[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth_deg)


def make_body(spec, xf, cover, paper):
    """Both boards and the page block as one solid, so no texture is spent on faces pressed together."""
    h, w, t, sag = (spec[k] for k in ("h", "w", "t", "sag"))
    shoulder = sag - w / 2  # y where the spine rounding starts
    y0, y1 = shoulder + JOINT, w / 2
    px = h / 2 - SQUARE
    bm, vert = new_book_mesh(xf)

    def outline(hx, back, fore, z):
        """Rectangle as back, right, fore and left sides, each a vertex list running up to the next corner."""
        return [[vert((x, y, z))] for x, y in ((-hx, back), (hx, back), (hx, fore), (-hx, fore))]

    def skin(a, b, material):
        for i in range(4):
            j = (i + 1) % 4
            bm.faces.new((*a[i], a[j][0], b[j][0], *reversed(b[i]))).material_index = material
            bm.edges.get((a[i][0], b[i][0])).seam = True  # each side unwraps as a straight strip

    pages = []
    for k in range(PAGE_RINGS):
        v = 2 * k / (PAGE_RINGS - 1) - 1
        bow = 1 - v * v  # rounded back inside the shell, hollow fore-edge
        back = shoulder - 0.0003 - (sag - SHELL) * bow
        pages.append(outline(px, back, y1 - SQUARE - 0.6 * sag * bow, t / 2 + (t / 2 - BOARD) * v))

    for page, outer, inward in ((pages[0], 0.0, 1), (pages[-1], t, -1)):
        rings = [
            outline(h / 2 - e, y0 + e, y1 - e, outer + inward * dz)
            for dz, e in ((0.0, BEVEL), (BEVEL, 0.0), (BOARD - BEVEL, 0.0), (BOARD, BEVEL))
        ]
        rim = rings[-1]
        # The page block reaches past the board into the spine, so its two sides cross the board's back edge.
        left, right = (vert((x, y0 + BEVEL, outer + inward * BOARD)) for x in (-px, px))
        rim[0] += [left, right]
        page[1].append(right)
        page[3].append(left)
        bm.faces.new([side[0] for side in rings[0]])
        for a, b in zip(rings, rings[1:]):
            skin(a, b, 0)
        bm.faces.new((rim[1][0], rim[2][0], page[2][0], right))
        bm.faces.new((rim[2][0], rim[3][0], page[3][0], page[2][0]))
        bm.faces.new((rim[3][0], rim[0][0], left, page[3][0]))
        bm.faces.new((left, right, page[1][0], page[0][0])).material_index = 1
        for i in (2, 3):
            bm.edges.get((rim[i][0], page[i][0])).seam = True
    for a, b in zip(pages, pages[1:]):
        skin(a, b, 1)

    material_of = [f.material_index for f in bm.faces]
    body = new_mesh_object(f"{spec['key']}_boards_and_pages", bm, mat=cover)
    body.data.materials.append(paper)
    body.data.polygons.foreach_set("material_index", material_of)  # assigning the first slot can reset these
    return body


def make_book(spec, xf, cover, paper, gold):
    key, h, w, t, sag = (spec[k] for k in ("key", "h", "w", "t", "sag"))
    shoulder = sag - w / 2
    radius = ((t / 2) ** 2 + sag ** 2) / (2 * sag)
    sweep = math.asin(t / 2 / radius)
    objs = [make_body(spec, xf, cover, paper)]

    def spine_arc(x, offset, end_offset):
        """Spine curve raised by offset, except at the shoulders, which use end_offset."""
        ring = []
        for i in range(ARC + 1):
            a = sweep * (2 * i / ARC - 1)
            r = radius + (offset if 0 < i < ARC else end_offset)
            ring.append((x, shoulder + radius * math.cos(sweep) - r * math.cos(a), t / 2 + r * math.sin(a)))
        return ring

    # Spine: one C-shaped shell. Its flaps floor the hinge groove, end inside the boards and lap into the
    # page block, so the groove shows no gap at the head and tail.
    flap = shoulder + JOINT + 0.0010
    shell_rings = []
    for x in (-h / 2 + 0.0003, h / 2 - 0.0003):  # just inside the board ends, so no faces coincide
        top = [(x, shoulder + 0.0012, t - 0.0013), (x, flap, t - 0.0013), (x, flap, t - BOARD + 0.00005)]
        inner = []
        for j in range(6):
            v = 1 - 2 * j / 5
            inner.append((x, shoulder + 0.0002 - (sag - SHELL) * (1 - v * v), t / 2 + (t / 2 - 0.0035) * v))
        bottom = [(x, y, t - z) for x, y, z in reversed(top)]
        shell_rings.append(spine_arc(x, 0.0, 0.0) + top + inner + bottom)
    objs.append(loft(f"{key}_spine", shell_rings, cover, xf))

    # Each raised band sits on a wider foil strip, so one strip shows as a gold line on both sides.
    # The foil is nearly flush and runs out exactly at the hinge groove.
    for i in range(spec["bands"]):
        x = h * ((i + 1) / (spec["bands"] + 1) - 0.5)
        foil = [spine_arc(x + dx, 0.0001, 0.0) for dx in (-0.0042, 0.0042)]
        objs.append(loft(f"{key}_foil_{i}", foil, gold, xf))
        band = [
            spine_arc(x + dx, lift, -0.0003)
            for dx, lift in ((-0.0028, -0.0003), (-0.0017, 0.0015), (0.0017, 0.0015), (0.0028, -0.0003))
        ]
        objs.append(loft(f"{key}_band_{i}", band, cover, xf, smooth_deg=70.0))
    return objs


def make_cover_tooling(spec, xf, gold):
    """Foil border and centre lozenge pressed into the top cover."""
    shoulder = spec["sag"] - spec["w"] / 2
    cy = (shoulder + JOINT + spec["w"] / 2) / 2
    a, b = spec["h"] / 2 - 0.011, (spec["w"] / 2 - shoulder - JOINT) / 2 - 0.011
    border = [(sx * a, sy * b, sx * (a - 0.0012), sy * (b - 0.0012)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    lozenge = [(x, y, 0.88 * x, 0.88 * y) for x, y in ((-0.020, 0.0), (0.0, -0.013), (0.020, 0.0), (0.0, 0.013))]
    z0, z1 = spec["t"] - 0.0003, spec["t"] + 0.0002
    objs = []
    for name, corners in (("cover_border", border), ("cover_lozenge", lozenge)):
        rings = [
            [(ox, cy + oy, z0), (ox, cy + oy, z1), (ix, cy + iy, z1), (ix, cy + iy, z0)]
            for ox, oy, ix, iy in corners
        ]
        objs.append(loft(name, rings, gold, xf, closed=True))
    return objs


def make_ribbon(mid, mid_xf, top, top_xf, mat):
    """Marker that leaves the top book's pages, folds onto the middle cover and hangs over its edge.

    Twelve stations make 92 triangles. From 96 on, the LOD1 pass may decimate the part and flatten the fold.
    """
    e, m, t = top["h"] / 2, mid["h"] / 2, mid["t"]
    stations = [
        (top_xf @ Vector((e + dx, y, z)), yaw)
        for dx, y, z, yaw in (
            (-0.0180, -0.0220, 0.0168, 7.0),  # held 15 mm deep between the leaves
            (-0.0016, -0.0220, 0.0168, 7.0),
            (0.0003, -0.0220, 0.0160, 7.0),
            (0.0010, -0.0220, 0.0142, 7.0),
            (0.0012, -0.0224, 0.0026, 7.0),
            (0.0018, -0.0225, 0.0010, 5.0),
            (0.0034, -0.0226, 0.0004, 3.0),
        )
    ]
    y = (mid_xf.inverted() @ stations[-1][0]).y
    # Over the board edge the ribbon follows an arc around the bevel, its underside 0.45 mm clear.
    reach = BEVEL + 0.00045 + RIBBON / 2
    fold = [
        (reach * math.cos(math.radians(a)) - BEVEL, -0.0004, reach * math.sin(math.radians(a)) - BEVEL, -8.0)
        for a in (90, 45, 0)
    ]
    stations += [
        (mid_xf @ Vector((m + dx, y + dy, t + dz)), yaw)
        for dx, dy, dz, yaw in ((-0.0045, -0.0002, 0.00025, -5.0), *fold, (0.0010, -0.0018, -0.0260, -10.0))
    ]
    points = [p for p, _ in stations]
    rings = []
    for i, (p, yaw) in enumerate(stations):
        tangent = (points[min(i + 1, len(points) - 1)] - points[max(i - 1, 0)]).normalized()
        side = Vector((-math.sin(math.radians(yaw)), math.cos(math.radians(yaw)), 0.0))
        normal = tangent.cross(side).normalized()
        slant = 0.0025 if i == len(points) - 1 else 0.0  # diagonal cut at the free end
        rings.append([
            p + side * (s * 0.0035) + normal * (n * RIBBON / 2) + tangent * (s * slant)
            for s, n in ((-1, -1), (1, -1), (1, 1), (-1, 1))
        ])

    # The spans between stations cut inside the arc, so measure the underside itself against the board edge.
    to_mid = mid_xf.inverted()
    gaps = []
    for a, b in zip(rings, rings[1:]):
        for k, s in ((k, s / 8) for k in (0, 1) for s in range(9)):
            q = to_mid @ a[k].lerp(b[k], s)
            dx, dz = q.x - (m - BEVEL), q.z - (t - BEVEL)
            if dx >= 0.0:
                gaps.append(math.hypot(dx, max(dz, 0.0)) - BEVEL)
    if min(gaps) < 0.0003:
        raise ValueError(f"ribbon clears the {mid['key']} board edge by only {min(gaps) * 1000:.2f} mm")
    return loft("ribbon", rings, mat, Matrix.Identity(4), smooth_deg=60.0)


def build() -> dict:
    paper = mat_page_edges()
    gold = mat_metal("gold_foil", kind="brass", color=(0.88, 0.62, 0.22), roughness=0.28, wear=0.10, seed=5.0)
    ribbon = mat_fabric("ribbon_cloth", color=(0.66, 0.42, 0.10), weave="linen", seed=6.0)

    objs, xfs, z = [], [], 0.0
    for spec in BOOKS:
        xf = Matrix.Translation((*spec["at"], z)) @ Matrix.Rotation(math.radians(spec["yaw"]), 4, "Z")
        objs += make_book(spec, xf, mat_cover(spec), paper, gold)
        xfs.append(xf)
        z += spec["t"] - 0.0001  # books press into each other by 0.1 mm
    objs += make_cover_tooling(BOOKS[2], xfs[2], gold)
    objs.append(make_ribbon(BOOKS[1], xfs[1], BOOKS[2], xfs[2], ribbon))
    return {"objects": objs, "glass_objects": []}
