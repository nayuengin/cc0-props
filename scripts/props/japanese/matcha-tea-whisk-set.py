"""Matcha set: black raku chawan, chasen on its kusenaoshi, chashaku, corner-cut lacquer tray. Front is -Y."""
import math

import bmesh
import bpy

from pipeline.craft_lib import clean_mesh, new_mesh_object, unwrap_prop_uvs
from pipeline.pbr_materials import mat_ceramic, mat_fabric, mat_food, mat_wood

PROP_META = {
    "id": "matcha-tea-whisk-set",
    "name_ja": "黒楽茶碗と茶筅の茶道セット",
    "name_en": "Matcha Chawan & Bamboo Whisk Set",
    "category": "japanese",
    "budget_tier": "small",
    "tex_res": 2048,
    "tags": ["抹茶", "茶碗", "茶筅", "茶杓", "茶道", "楽焼", "お盆",
             "matcha", "chawan", "chasen", "chashaku", "tea-ceremony", "raku", "japanese"],
    "description_ja": "五つのゆるやかな山をもつ黒楽茶碗に、泡立てた薄茶をたたえた茶道具のひと揃いです。"
                      "茶筅は穂を下にして青磁のくせ直しにかぶせ、煤竹の茶杓を手前に添えました。"
                      "隅切りの黒塗り盆は、縁だけを朱で仕上げています。",
    "description_en": "A thin-tea setting: a hand-built black raku bowl with a softly undulating lip, unglazed foot "
                      "ring and whisked usucha, a bamboo chasen resting tines-down on its celadon kusenaoshi, and a "
                      "smoked-bamboo chashaku, all on a corner-cut black lacquer tray with a vermilion rim.",
    "collider_mode": "convex",
    "closeup_targets": [
        ("raku_lip_and_froth", (-0.068, 0.0, 0.068), (-0.05, -0.18, 0.17)),
        ("bowl_foot_on_tray", (-0.068, -0.030, 0.014), (-0.09, -0.22, 0.09)),
        ("chasen_seated_on_stand", (0.082, 0.020, 0.067), (0.06, -0.22, 0.082)),  # tine tips up to the binding
        ("tray_ground_contact_and_scoop", (0.095, -0.090, 0.010), (0.10, -0.20, 0.09)),
    ],
    "cross_sections": [
        ("bowl_wall_foot_and_matcha", "Y", 0.0115),
        ("chasen_tines_over_stand", "X", 0.0824),
    ],
}

TAU = math.tau
FLOOR = 0.006                # lacquer surface everything stands on
BOWL = (-0.068, 0.010)
WHISK = (0.082, 0.038)
BED = -0.0004                # feet sink this far into the lacquer so no contact is a coplanar guess
TINES = 32                   # one points along each axis, so the section splits a pair lengthwise
NODE = 0.1020                # bamboo node: the diaphragm that closes the bore, and a faint ring on the skin

# Corners of a tine: 0-1 root edge, 2-4 and 5-7 skin edges and inner ridge, 8-9 shaved tip.
TINE_FACES = ((0, 1, 3, 2), (2, 3, 6, 5), (5, 6, 9, 8),  # skin
              (1, 4, 3), (3, 4, 7, 6), (6, 7, 9), (0, 2, 4), (2, 5, 7, 4), (5, 8, 7),  # split flanks
              (0, 4, 1), (7, 8, 9))  # root wedge, back of the tip

# Texture density of each part next to the others; tines take 1.3.
SHARE = {"lacquer_tray": 0.85, "chawan_with_matcha": 1.2, "kusenaoshi": 1.2, "chasen_core": 0.7, "chasen_culm": 1.5,
         "chashaku": 1.4}


# --- Geometry ---------------------------------------------------------------


def zip_rows(bm, a, b):
    """Triangles between two closed rows of any length, or a row and a tip, cut along the shorter diagonals."""
    ends = [len(row) if len(row) > 1 else 0 for row in (a, b)]
    i = j = 0
    while i < ends[0] or j < ends[1]:
        p, q = a[i % len(a)], b[j % len(b)]
        p_next, q_next = a[(i + 1) % len(a)], b[(j + 1) % len(b)]
        # the nanometre settles ties between aligned rows the same way all round
        if j == ends[1] or (i < ends[0] and (p_next.co - q.co).length < (q_next.co - p.co).length + 1e-9):
            yield bm.faces.new((p, p_next, q))
            i += 1
        else:
            yield bm.faces.new((p, q_next, q))
            j += 1


def skin(bm, rings):
    """Close point rings into one solid and return its faces."""
    rows = [[bm.verts.new(p) for p in ring] for ring in rings]
    faces = [bm.faces.new(row) for row in (rows[0], rows[-1]) if len(row) > 1]
    for a, b in zip(rows, rows[1:]):
        faces += zip_rows(bm, a, b)
    bmesh.ops.recalc_face_normals(bm, faces=faces)
    return faces


def shell(name, mats, smooth, *solids):
    """One object from closed solids, each a list of point rings; solid k is made of material k."""
    bm = bmesh.new()
    for slot, rings in enumerate(solids):
        for face in skin(bm, rings):
            face.material_index = slot
    slots = [face.material_index for face in bm.faces]
    obj = new_mesh_object(name, bm, mats[0], auto_smooth_deg=smooth)
    for mat in mats[1:]:
        obj.data.materials.append(mat)
    obj.data.polygons.foreach_set("material_index", slots)  # assigning the first slot can reset these
    return obj


def ring(centre, r, z, segs, turn=0.0):
    """Level circle at height z above the tray floor, started `turn` steps past +X; radius 0 gives a tip."""
    return [(centre[0] + r * math.cos(TAU * (i + turn) / segs), centre[1] + r * math.sin(TAU * (i + turn) / segs),
             FLOOR + z) for i in range(segs if r else 1)]


def raku(r, z, segs=40, turn=0.0):
    """Hand-built ring: true at the foot, drifting off round above it, with five soft peaks at the lip."""
    drift = min(1.0, max(0.0, (z - 0.007) / 0.030))
    peak = 0.0012 * max(0.0, (z - 0.060) / 0.019)
    points = []
    for i in range(segs if r else 1):
        t = TAU * (i + turn) / segs
        rr = r * (1 + drift * (0.011 * math.sin(2 * t + 0.6) + 0.006 * math.sin(3 * t + 2.1)))
        points.append((BOWL[0] + rr * math.cos(t), BOWL[1] + rr * math.sin(t),
                       FLOOR + z + peak * math.sin(5 * t + 0.9)))
    return points


def froth(r, z, segs):
    """Ring that follows the bowl but swells and dips like whisked foam."""
    return [(x, y, h + 0.0003 * math.sin(4.0 + 1.7 * i)) for i, (x, y, h) in enumerate(raku(r, z, segs))]


def tine(k, mat):
    """One split tine: flat skin outside, ridge inside, root wedged into the binding, last 5 mm curled in to an edge."""
    sway, points = 0.010 * math.sin(2.4 * k), []
    for r, z, half, thick, lean in (
        (0.0115, 0.0920, 0.00100, 0.0, 0.0),
        (0.0210, 0.0650, 0.00135, 0.0011, 0.3),
        (0.0257, 0.0398, 0.00145, 0.0011, 0.7),
        (0.0233 + 0.0004 * math.sin(3.1 * k), 0.0351 + 0.0005 * math.sin(1.9 * k), 0.00070, 0.0, 1.0),
    ):
        a = TAU * k / TINES + lean * sway
        c, s = math.cos(a), math.sin(a)
        corners = [(r, -half), (r, half)] + ([(r - thick, 0.0)] if thick else [])
        points += [(WHISK[0] + d * c - t * s, WHISK[1] + d * s + t * c, FLOOR + z) for d, t in corners]
    bm = bmesh.new()
    verts = [bm.verts.new(p) for p in points]
    bmesh.ops.recalc_face_normals(bm, faces=[bm.faces.new([verts[i] for i in face]) for face in TINE_FACES])
    return new_mesh_object(f"chasen_tine_{k:02d}", bm, mat, auto_smooth_deg=42.0)


def sumikiri(hx, hy, cut, inset, z):
    """Corner-cut tray outline offset inward; the diagonal shrinks by 2 - sqrt(2) per unit of inset."""
    x, y, c = hx - inset, hy - inset, cut - 0.5858 * inset
    return [(c - x, -y, z), (x - c, -y, z), (x, c - y, z), (x, y - c, z),
            (x - c, y, z), (c - x, y, z), (-x, y - c, z), (-x, c - y, z)]


def scoop_ring(x, z, half, thick, pitch):
    """Chashaku section: underside at (x, z), rising toward -X at `pitch` degrees, back edge eased in."""
    s, c = math.sin(math.radians(pitch)), math.cos(math.radians(pitch))
    y = -0.074
    return [(x, y - half, FLOOR + z), (x, y + half, FLOOR + z),
            (x + thick * s, y + half * 0.86, FLOOR + z + thick * c),
            (x + thick * s, y - half * 0.86, FLOOR + z + thick * c)]


def assign(obj, mat, test):
    """Give the faces whose centre passes `test` another material."""
    obj.data.materials.append(mat)
    for poly in obj.data.polygons:
        if test(poly.center):
            poly.material_index = len(obj.data.materials) - 1


# --- Material nodes ---------------------------------------------------------


def calc(nt, op, *args):
    """Math node whose operands are sockets or constants."""
    node = nt.nodes.new("ShaderNodeMath")
    node.operation = op
    for sock, value in zip(node.inputs, args):
        if isinstance(value, (int, float)):
            sock.default_value = value
        else:
            nt.links.new(value, sock)
    return node.outputs[0]


def ramp(nt, value, start, stop):
    """0 at `start`, 1 at `stop`, clamped on either side."""
    node = nt.nodes.new("ShaderNodeMapRange")
    node.inputs["From Min"].default_value, node.inputs["From Max"].default_value = start, stop
    nt.links.new(value, node.inputs["Value"])
    return node.outputs["Result"]


def near(nt, value, centre, reach):
    """1 at `centre`, fading to 0 at `reach` to either side."""
    return ramp(nt, calc(nt, "ABSOLUTE", calc(nt, "SUBTRACT", value, centre)), reach, 0.0)


def principled(nt):
    return next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")


def position(nt):
    return nt.nodes.new("ShaderNodeNewGeometry").outputs["Position"]


def polar(nt, centre):
    """Radius and angle round an upright axis and height above the tray floor, as sockets."""
    axes = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(position(nt), axes.inputs[0])
    dx, dy = (calc(nt, "SUBTRACT", axes.outputs[key], c) for key, c in zip("XY", centre))
    radius = calc(nt, "SQRT", calc(nt, "ADD", calc(nt, "MULTIPLY", dx, dx), calc(nt, "MULTIPLY", dy, dy)))
    return radius, calc(nt, "ARCTAN2", dy, dx), calc(nt, "SUBTRACT", axes.outputs["Z"], FLOOR)


def noise(nt, scale, detail, vector=None):
    node = nt.nodes.new("ShaderNodeTexNoise")
    node.inputs["Scale"].default_value = scale
    node.inputs["Detail"].default_value = detail
    nt.links.new(vector or position(nt), node.inputs["Vector"])
    return node.outputs["Fac"]


def cells(nt, scale):
    """Distance to the nearest of scattered points, in units of their spacing."""
    node = nt.nodes.new("ShaderNodeTexVoronoi")
    node.inputs["Scale"].default_value = scale
    nt.links.new(position(nt), node.inputs["Vector"])
    return node.outputs["Distance"]


def tint(nt, factor, rgb):
    """Blend rgb over the current base colour wherever `factor` rises."""
    base = principled(nt).inputs["Base Color"]
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    nt.links.new(factor, mix.inputs[0])
    if base.is_linked:
        nt.links.new(base.links[0].from_socket, mix.inputs[6])
    else:
        mix.inputs[6].default_value = base.default_value
    mix.inputs[7].default_value = (*rgb, 1.0)
    nt.links.new(mix.outputs[2], base)


def emboss(nt, height, distance):
    """Stack a bump on top of whatever normal the library material already carries."""
    normal = principled(nt).inputs["Normal"]
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Distance"].default_value = distance
    if normal.is_linked:
        nt.links.new(normal.links[0].from_socket, bump.inputs["Normal"])
    nt.links.new(height, bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], normal)


def calm(mat, share):
    """Keep only `share` of the relief a library material brings along."""
    for node in mat.node_tree.nodes:
        if node.type == "BUMP":
            node.inputs["Strength"].default_value *= share
    return mat


# --- Materials --------------------------------------------------------------


def lacquer(axis):
    """Black urushi: gloss over fine grain that runs along each board of the tray."""
    return calm(mat_wood(f"kuro_urushi_{axis}", species="ebony", finish="lacquer", wear=0.03, grain_axis=axis,
                         color_override=((0.014, 0.012, 0.012), (0.009, 0.008, 0.008)), seed=4.0), 0.35)


def raku_glaze():
    """Black raku: lustrous, finely pitted, flashed rust-brown where the tongs and flame caught it."""
    mat = mat_ceramic("kuro_raku", color=(0.050, 0.042, 0.039), glaze="glossy", seed=1.0)
    nt = mat.node_tree
    flash = calc(nt, "MULTIPLY", 5.0, calc(nt, "SUBTRACT", noise(nt, 20.0, 4.0), 0.52))
    tint(nt, calc(nt, "MINIMUM", 0.8, calc(nt, "MAXIMUM", 0.0, flash)), (0.170, 0.060, 0.028))
    emboss(nt, noise(nt, 420.0, 1.0), 0.0004)
    return mat


def usucha():
    """Whisked froth: fine pale bubbles over deeper green, a few large ones, and a denser foam line at the wall."""
    mat = mat_food("matcha_froth", kind="cream", color=(0.33, 0.46, 0.085), seed=2.0)
    nt = mat.node_tree
    fine, large = cells(nt, 620.0), cells(nt, 240.0)
    tint(nt, calc(nt, "MULTIPLY", 0.55, ramp(nt, noise(nt, 34.0, 3.0), 0.52, 0.66)), (0.150, 0.260, 0.030))
    foam = ramp(nt, polar(nt, BOWL)[0], 0.0470, 0.0525)
    tint(nt, calc(nt, "MULTIPLY", 0.55, foam), (0.500, 0.600, 0.220))
    tint(nt, calc(nt, "MAXIMUM", 0.0, calc(nt, "SUBTRACT", 0.5, fine)), (0.620, 0.700, 0.330))
    # large bubbles come in patches: a pale skin round a window onto the darker tea
    patch = ramp(nt, noise(nt, 62.0, 1.0), 0.54, 0.62)
    tint(nt, calc(nt, "MULTIPLY", 0.45, calc(nt, "MULTIPLY", patch, ramp(nt, large, 0.30, 0.22))), (0.190, 0.300, 0.040))
    tint(nt, calc(nt, "MULTIPLY", 0.70, calc(nt, "MULTIPLY", patch, near(nt, large, 0.31, 0.07))), (0.640, 0.720, 0.360))
    emboss(nt, calc(nt, "SUBTRACT", 1.0, fine), 0.0004)
    return mat


def celadon():
    """Pale green glaze, pooled darker where the neck meets the foot and drawn thin over the foot's edge."""
    mat = mat_ceramic("celadon", color=(0.400, 0.540, 0.440), glaze="glossy", seed=7.0)
    nt = mat.node_tree
    level = polar(nt, WHISK)[2]
    tint(nt, calc(nt, "MULTIPLY", 0.65, near(nt, level, 0.0105, 0.0048)), (0.190, 0.330, 0.250))
    tint(nt, calc(nt, "MULTIPLY", 0.45, near(nt, level, 0.0045, 0.0022)), (0.600, 0.700, 0.610))
    return mat


def whisk_bamboo(name, finish, light, dark, seed):
    """Smooth bamboo whose fibres follow the angle round the whisk, so they run true along culm and splayed tines."""
    mat = calm(mat_wood(name, species="bamboo", finish=finish, wear=0.05, grain_axis="Z",
                        color_override=(light, dark), seed=seed), 0.12)
    nt = mat.node_tree
    _, turn, level = polar(nt, WHISK)
    along = nt.nodes.new("ShaderNodeCombineXYZ")
    for sock, value in zip(along.inputs, (calc(nt, "MULTIPLY", turn, 26.0), calc(nt, "MULTIPLY", level, 22.0))):
        nt.links.new(value, sock)
    along.inputs[2].default_value = seed
    fibre = ramp(nt, noise(nt, 1.0, 2.0, along.outputs[0]), 0.46, 0.74)
    tint(nt, calc(nt, "MULTIPLY", 0.40, fibre), tuple(0.72 * channel for channel in dark))
    return mat, turn, level


def tine_bamboo():
    """Each tine has its own tone and a hairline split down the middle, as if two finer tines stood side by side."""
    mat, turn, _ = whisk_bamboo("chasen_bamboo", "matte", (0.80, 0.65, 0.39), (0.72, 0.56, 0.31), 3.0)
    nt = mat.node_tree
    tone = nt.nodes.new("ShaderNodeTexWhiteNoise")
    tone.noise_dimensions = "1D"
    count = calc(nt, "FLOOR", calc(nt, "MULTIPLY_ADD", turn, TINES / TAU, 0.5))
    nt.links.new(calc(nt, "ABSOLUTE", count), tone.inputs["W"])  # the tine at 180 degrees counts as both 16 and -16
    tint(nt, calc(nt, "MULTIPLY", 0.35, tone.outputs["Value"]), (0.520, 0.360, 0.170))
    split = ramp(nt, calc(nt, "COSINE", calc(nt, "MULTIPLY", turn, TINES)), 0.93, 0.99)
    tint(nt, calc(nt, "MULTIPLY", 0.70, split), (0.200, 0.115, 0.050))
    emboss(nt, calc(nt, "SUBTRACT", 1.0, split), 0.0004)
    return mat


def core_bamboo():
    """The bundle of inner tines, in the shade of the outer ones."""
    mat, turn, _ = whisk_bamboo("chasen_core", "matte", (0.36, 0.25, 0.125), (0.27, 0.18, 0.085), 12.0)
    nt = mat.node_tree
    comb = calc(nt, "COSINE", calc(nt, "MULTIPLY", turn, 40.0))
    tint(nt, calc(nt, "MULTIPLY", 0.85, ramp(nt, comb, 0.1, -0.7)), (0.055, 0.032, 0.015))
    emboss(nt, comb, 0.0005)
    return mat


def culm_skin():
    mat, _, level = whisk_bamboo("chasen_handle", "satin", (0.77, 0.62, 0.37), (0.71, 0.55, 0.31), 8.0)
    nt = mat.node_tree
    node_ring = near(nt, level, NODE, 0.0009)
    tint(nt, calc(nt, "MULTIPLY", 0.35, node_ring), (0.460, 0.310, 0.140))
    emboss(nt, node_ring, 0.0003)
    return mat


def cut_end():
    """Bamboo end grain: dark fibre bundles in pale tissue, crowding towards the skin."""
    mat = calm(mat_ceramic("bamboo_end_grain", color=(0.74, 0.60, 0.37), glaze="terracotta", seed=11.0), 0.2)
    nt = mat.node_tree
    crowding = ramp(nt, polar(nt, WHISK)[0], 0.0082, 0.0123)
    size = calc(nt, "MULTIPLY_ADD", crowding, 0.16, 0.24)
    bundle = ramp(nt, calc(nt, "SUBTRACT", size, cells(nt, 1400.0)), 0.0, 0.12)
    tint(nt, calc(nt, "MULTIPLY", 0.80, bundle), (0.300, 0.180, 0.075))
    return mat


def binding_thread():
    """Three turns of black cord that weave over and under alternate tines."""
    mat = mat_fabric("karami_thread", color=(0.040, 0.035, 0.041), weave="knit", seed=9.0)
    nt = mat.node_tree
    _, turn, level = polar(nt, WHISK)
    wave = calc(nt, "MULTIPLY", 0.0003, calc(nt, "COSINE", calc(nt, "MULTIPLY", turn, TINES / 2)))
    climb = calc(nt, "ADD", calc(nt, "SUBTRACT", level, 0.0838), wave)
    cord = calc(nt, "ABSOLUTE", calc(nt, "SINE", calc(nt, "MULTIPLY", climb, 3 * math.pi / 0.0070)))
    tint(nt, calc(nt, "MULTIPLY", 0.60, calc(nt, "MULTIPLY", cord, cord)), (0.125, 0.112, 0.120))
    emboss(nt, cord, 0.0008)
    return mat


# --- Texture atlas ----------------------------------------------------------


def texel_share(part, face):
    """What a viewer leans over gains texture; what nobody can see pays for it."""
    c, n, height = face.center, face.normal, face.center.z - FLOOR
    if n.z < -0.9:
        return 0.25
    if part.name == "chawan_with_matcha":
        if face.material_index == 1:
            return 1.8 if n.z > 0.5 else 0.2  # froth, and the tea below it
        if height < 0.050 and (c.x - BOWL[0]) * n.x + (c.y - BOWL[1]) * n.y < 0.002:
            return 0.2  # inside of the bowl below the tea line
    if part.name == "chasen_culm" and height > 0.134:
        return 2.6  # end grain
    return SHARE.get(part.name, 1.3)


def texels_per_mm(part, test):
    """Coarsest texture density over the faces of a part that pass `test`."""
    uv, worst = part.data.uv_layers["UVMap"].uv, math.inf
    for face in part.data.polygons:
        if test(face):
            loop = [uv[i].vector for i in face.loop_indices]
            area = abs(sum(a.cross(b) for a, b in zip(loop, loop[1:] + loop[:1]))) / 2
            worst = min(worst, math.sqrt(area / face.area))
    return worst * PROP_META["tex_res"] / 1000.0


def lay_out_atlas(parts):
    """Size the UV islands by how closely each surface is seen, then lock them.

    The shared unwrap gives every face one scale and an island gap that grows with the island count, so 32 separate
    tines would blur the froth and the glaze. Only its lightmap layer is kept. Returns the island gap in texels.
    """
    for part in parts:
        clean_mesh(part)  # split n-gons first: faces created later would miss this layout
    unwrap_prop_uvs(parts)
    for part in parts:
        uv = part.data.uv_layers["UVMap"].uv
        for face in part.data.polygons:
            share = texel_share(part, face)
            for i in face.loop_indices:
                uv[i].vector *= share

    def span():  # UV length of one edge; packing rescales every island alike, so it shows how far the margin was scaled
        uv, (i, j) = parts[0].data.uv_layers["UVMap"].uv, parts[0].data.polygons[0].loop_indices[:2]
        return (uv[i].vector - uv[j].vector).length

    margin, before = 0.003, span()
    tools = bpy.context.scene.tool_settings
    sync, tools.use_uv_select_sync = tools.use_uv_select_sync, True  # pack whatever the mesh has selected
    bpy.ops.object.select_all(action="DESELECT")
    for part in parts:
        part.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    # ADD packs in one pass, where FRACTION searches for its scale over many; slanting strips are squared up.
    bpy.ops.uv.pack_islands(rotate=True, rotate_method="AXIS_ALIGNED", margin_method="ADD", margin=margin)
    bpy.ops.object.mode_set(mode="OBJECT")
    tools.use_uv_select_sync = sync
    for part in parts:  # Edit Mode skips hidden faces, so the pipeline's own unwrap leaves this layout alone
        part.data.polygons.foreach_set("hide", [True] * len(part.data.polygons))
    return margin * span() / before * PROP_META["tex_res"]


def check(parts, gap):
    """Fail the build if close-up surfaces blur, islands bleed into each other or LOD1 would reach the tines."""
    named = {part.name: part for part in parts}
    density = {
        "froth": texels_per_mm(named["chawan_with_matcha"], lambda f: f.material_index == 1 and f.normal.z > 0.5),
        "end grain": texels_per_mm(named["chasen_culm"], lambda f: f.center.z > FLOOR + 0.134),
        "tines": min(texels_per_mm(part, lambda f: True) for name, part in named.items() if "tine_" in name),
    }
    assert density["froth"] > 5.0 and density["end grain"] > 7.0 and density["tines"] > 3.0, f"texels per mm: {density}"
    assert gap >= 4.0, f"islands only {gap:.1f} texels apart would bleed into each other"
    # LOD1 thins parts of 320 triangles or more to two thirds, and the small ones too if that saves under 12 %.
    tris = {name: sum(len(f.vertices) - 2 for f in part.data.polygons) for name, part in named.items()}
    thinned = {name: count for name, count in tris.items() if count >= 320}
    assert set(thinned) == {"chawan_with_matcha"}, f"LOD1 would thin {thinned}"
    assert 0.33 * sum(thinned.values()) > 0.125 * sum(tris.values()), "LOD1 would thin every part"


def build() -> dict:
    # tray: walls flare 6 mm, rim eased on both arrises, grain of the end boards turned to run along them
    tray = shell("lacquer_tray", [lacquer("X")], 30.0, [sumikiri(0.155, 0.105, 0.030, inset, z) for inset, z in (
        (0.0060, 0.0), (0.0, 0.0185), (0.0010, 0.0200), (0.0040, 0.0200), (0.0050, 0.0188), (0.0090, FLOOR))])
    assign(tray, lacquer("Y"), lambda c: abs(c.x) > 0.1462)
    assign(tray, mat_wood("shu_urushi", species="cherry", finish="lacquer", wear=0.05, grain_axis="X",
                          color_override=((0.400, 0.042, 0.020), (0.310, 0.029, 0.014)), seed=5.0), lambda c: c.z > 0.018)

    # chawan: hollow foot ring, hip in rings of 20 that stagger so its outline stays round, then 40 columns for the lip
    # and the inner wall down to just below the tea. From there on only a section can see the inside, so 8 will do.
    hip = ((0.0372, 0.0098), (0.0452, 0.0150), (0.0517, 0.0224), (0.0565, 0.0318), (0.0593, 0.0432))
    bowl = [raku(0.0, 0.0050), raku(0.0195, BED, 5), raku(0.0262, BED, 20), raku(0.0275, 0.0066, 20)]
    bowl += [raku(r, z, 20, 0.5 - k % 2 / 2) for k, (r, z) in enumerate(hip)]
    bowl += [raku(r, z) for r, z in ((0.0594, 0.0771), (0.0573, 0.0784), (0.0552, 0.0772), (0.0549, 0.0500))]
    bowl += [raku(0.0395, 0.0165, 8)]
    # matcha: a bead of froth stands 1.4 mm proud along the wall, column for column with the lip. The rim runs 0.9 mm
    # into the glaze all round, so no air shows at the meniscus.
    tea = [raku(0.0, 0.0542), froth(0.0487, 0.0539, 20), froth(0.0526, 0.0553, 40), raku(0.0558, 0.0544),
           raku(0.0405, 0.0160, 8)]
    chawan = shell("chawan_with_matcha", [raku_glaze(), usucha()], 75.0, bowl, tea)
    assign(chawan, mat_ceramic("raku_clay", color=(0.200, 0.105, 0.058), glaze="terracotta", seed=6.0),
           lambda c: c.z < FLOOR + 0.0066)

    # kusenaoshi: the shoulder's corners fall between tines, so it presses 0.2 mm into all 32 alike and carries the whisk
    stand = shell("kusenaoshi", [celadon()], 70.0,
                  [ring(WHISK, r, z, 24) for r, z in ((0.0238, BED), (0.0250, 0.0032), (0.0232, 0.0064))]
                  + [ring(WHISK, r, z, 16, 0.25) for r, z in ((0.0142, 0.0108), (0.0121, 0.0205), (0.0252, 0.0400))])

    # chasen: split tines round a dark core, black binding over their roots, culm open down to its node
    bamboo = tine_bamboo()
    whisk = [tine(k, bamboo) for k in range(TINES)]
    core = shell("chasen_core", [core_bamboo()], 60.0, [ring(WHISK, 0.0222, 0.0395, 10, 0.5), ring(WHISK, 0.0, 0.1005, 1)])
    culm = shell("chasen_culm", [culm_skin()], 40.0, [ring(WHISK, r, z, 20) for r, z in (
        (0.0155, 0.0838), (0.0136, 0.0908), (0.0119, 0.0925), (0.0123, 0.1350), (0.0082, 0.1350))]
        + [ring(WHISK, 0.0077, NODE, 10)])
    assign(culm, binding_thread(), lambda c: c.z < FLOOR + 0.0923)
    assign(culm, cut_end(), lambda c: c.z > FLOOR + 0.1349)

    # chashaku: touches the tray at the cut end and at the heel of the scoop, node standing just clear, tip thinned round
    scoop = shell("chashaku", [mat_wood("susudake", species="bamboo", finish="satin", wear=0.10, grain_axis="X",
                                        color_override=((0.460, 0.260, 0.105), (0.300, 0.150, 0.055)), seed=10.0)], 35.0,
                  [scoop_ring(*station) for station in (
                      (0.1180, -0.0003, 0.0041, 0.0032, 0), (0.0380, 0.0006, 0.0045, 0.0032, 0),
                      (0.0310, 0.0005, 0.0048, 0.0037, 0), (0.0240, 0.0006, 0.0045, 0.0031, 0),
                      (-0.0335, -0.0003, 0.0047, 0.0026, 5), (-0.0378, 0.0004, 0.0051, 0.0023, 15),
                      (-0.0419, 0.0018, 0.0055, 0.0021, 25), (-0.0455, 0.0039, 0.0056, 0.0019, 35),
                      (-0.0486, 0.0065, 0.0053, 0.0017, 45), (-0.0510, 0.0092, 0.0043, 0.0015, 51),
                      (-0.0526, 0.0113, 0.0024, 0.0013, 54))])

    parts = [chawan, tray, stand, core, *whisk, culm, scoop]  # LOD1 shades the merged mesh like its first, thinned part
    check(parts, lay_out_atlas(parts))
    return {"objects": parts, "glass_objects": []}
