"""Industrial Steel Bookshelf.

Four oak boards sit in welded angle-iron trays between square-tube uprights, and tension
rods pinned to corner gussets stop the frame racking sideways.
Original procedural geometry, CC0 1.0. Metres; the front faces -Y and the feet rest on z = 0.
"""
import math

import bmesh
import bpy
from mathutils import Vector

from pipeline.craft_lib import make_bolt_or_rivet, make_lathe, new_mesh_object, unwrap_prop_uvs
from pipeline.pbr_materials import _add_obj_coord, _mix_color, mat_metal, mat_rubber, mat_wood

PROP_META = {
    "id": "industrial-bookshelf",
    "name_ja": "アイアンフレーム4段本棚",
    "name_en": "Industrial Steel Bookshelf",
    "category": "furniture",
    "budget_tier": "furniture",
    "tex_res": 2048,
    "tags": [
        "本棚", "棚", "シェルフ", "ラック", "オープンラック", "収納", "家具", "アイアン", "オーク", "インダストリアル",
        "bookshelf", "bookcase", "shelf", "rack", "storage", "furniture", "iron", "steel", "oak", "industrial",
    ],
    "description_ja": (
        "角パイプを溶接した黒い鉄フレームに、面取りした厚いオークの棚板4枚をはめ込んだ、インダストリアルな本棚です。"
        "棚板はL字アングルの受け枠に載っており、背面のX字ブレースが横揺れを抑えます。"
        "脚先には、ねじで高さを調整できるゴム足が付いています。"
    ),
    "description_en": (
        "This four-tier industrial bookcase has thick, chamfered oak boards set into welded angle-iron trays "
        "between dark square-tube uprights. A rear X-brace of steel rods is bolted to corner gusset plates and "
        "keeps the frame from racking. Threaded rubber feet level the bookcase on uneven floors."
    ),
    "collider_mode": "boxes",
    "closeup_targets": [
        ("notched_board_in_angle_tray", (-0.425, -0.160, 0.600), (0.15, -0.24, 0.16)),
        ("riveted_gusset_and_pin_bolt", (0.375, 0.160, 1.470), (-0.10, 0.26, -0.04)),
        ("brace_tension_ring", (0.0, 0.161, 0.815), (0.07, 0.20, 0.06)),
        ("adjustable_foot_on_ground", (-0.435, -0.155, 0.028), (-0.08, -0.19, 0.04)),
    ],
    "cross_sections": [
        ("hollow_uprights_and_feet", "X", -0.435),
        ("tray_and_notched_board_plan", "Z", 0.587),
    ],
}

WIDTH, DEPTH, HEIGHT = 0.90, 0.34, 1.56
TUBE, WALL, TUBE_FOOT = 0.030, 0.002, 0.036
POST_X, POST_Y = (WIDTH - TUBE) / 2, (DEPTH - TUBE) / 2
FACE_X, FACE_Y = POST_X - TUBE / 2, POST_Y - TUBE / 2  # tube faces that look into the shelf

# Angle-iron trays: underside heights, leg thickness, lip height, ledge width.
TRAYS = (0.118, 0.578, 1.038, 1.498)
STEEL, LIP, LEDGE = 0.003, 0.014, 0.0235
# Lips sit 5 mm behind the tube faces to leave room for a weld; the rear one sits deeper to clear the brace.
LIP_X, LIP_FRONT, LIP_REAR = WIDTH / 2 - 0.005, 0.005 - DEPTH / 2, 0.155
BOARD, CLEARANCE = 0.034, 0.001

GUSSET_FRONT, GUSSET_REAR = LIP_REAR - 0.0002, 0.159
ROD_Y, ROD_R = 0.1608, 0.004
RING_CENTRE = Vector((0.0, ROD_Y, (TRAYS[0] + TRAYS[-1] + LIP) / 2))
PIN_U, PIN_V = 0.038, 0.054  # pin position from the gusset corner: towards the centre, away from the rail
PIN_SEAT, PIN_HEAD = 0.1626, 0.0048
assert PIN_SEAT + PIN_HEAD < DEPTH / 2, "brace hardware must stay inside the frame so the case stands flush to a wall"

# Rim profiles as (inset, depth) steps, scaled by the chamfer size.
FLAT = ((0, 0),)
CHAMFER = ((1, 0), (0, 1))
EASED_CHAMFER = ((1.2, 0), (0.85, 0.15), (0.15, 0.85), (0, 1.2))

# Name prefixes of the large plain steel parts. Everything else is wood or small hardware, seen up close.
FRAME = ("upright", "rail", "gusset", "brace", "foot_plug")


def loft(name, rings, mat, closed=False):
    """Skin equal-length point rings, capping the ends or joining last to first when closed."""
    bm = bmesh.new()
    loops = [[bm.verts.new(p) for p in ring] for ring in rings]
    pairs = list(zip(loops, loops[1:]))
    if closed:
        pairs.append((loops[-1], loops[0]))
    else:
        bm.faces.new(loops[0])
        bm.faces.new(loops[-1])
    for a, b in pairs:
        for i in range(len(a)):
            bm.faces.new((a[i - 1], a[i], b[i], b[i - 1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return new_mesh_object(name, bm, mat, auto_smooth_deg=50.0)


def inset(outline, d):
    """Offset a CCW outline inward by d, keeping its corners mitred."""
    out = []
    for i, p in enumerate(outline):
        a = (p - outline[i - 1]).normalized()
        b = (outline[(i + 1) % len(outline)] - p).normalized()
        na, nb = Vector((-a.y, a.x)), Vector((-b.y, b.x))
        out.append(p + (na + nb) * (d / (1.0 + na.dot(nb))))
    return out


def prism(name, outline, lo, hi, place, mat, size=0.0, rim=FLAT):
    """Extrude a CCW outline from lo to hi; place maps (a, b, along) to world space."""
    steps = [(i * size, lo + d * size) for i, d in rim]
    steps += [(i * size, hi - d * size) for i, d in reversed(rim)]
    return loft(name, [[place(p.x, p.y, w) for p in inset(outline, i)] for i, w in steps], mat)


def hexagon(radius, phase=0.0):
    angles = [phase + k * math.pi / 3 for k in range(6)]
    return [Vector((radius * math.cos(a), radius * math.sin(a))) for a in angles]


def rounded_square(side, radius):
    half = side / 2 - radius
    return [
        Vector((half * sx + radius * math.cos(math.radians(a)), half * sy + radius * math.sin(math.radians(a))))
        for sx, sy, start in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for a in (start, start + 45, start + 90)
    ]


def weld(name, a, b, n1, n2, leg, mat, swell=((0.2, 0.88), (0.5, 1.0), (0.8, 0.88))):
    """Convex fillet bead from a to b in the corner between two faces with normals n1 and n2.

    swell lists (position along the bead, relative size); both ends taper out to a point.
    """
    bm = bmesh.new()
    tips = [bm.verts.new(p - (n1 + n2) * 0.0002) for p in (a, b)]
    rows = []
    for t, k in swell:
        c, r = a.lerp(b, t), leg * k
        rows.append([bm.verts.new(c + p) for p in (
            n1 * r - n2 * 0.0002, (n1 * 0.81 + n2 * 0.47) * r, (n1 * 0.47 + n2 * 0.81) * r, n2 * r - n1 * 0.0002)])
    for i in range(4):
        j = (i + 1) % 4
        bm.faces.new((tips[0], rows[0][i], rows[0][j]))
        for lower, upper in zip(rows, rows[1:]):
            bm.faces.new((lower[i], lower[j], upper[j], upper[i]))
        bm.faces.new((tips[1], rows[-1][j], rows[-1][i]))
    return new_mesh_object(name, bm, mat, auto_smooth_deg=50.0)


def upright(tag, x, y, mat):
    """Hollow square tube, open at the foot and closed by a ground-flush top plate."""
    tube, bore = rounded_square(TUBE, 0.0025), rounded_square(TUBE - 2 * WALL, 0.0010)
    steps = (
        (bore, HEIGHT - 0.003), (bore, TUBE_FOOT), (tube, TUBE_FOOT), (tube, HEIGHT - 0.0020),
        (inset(tube, 0.0006), HEIGHT - 0.0006), (inset(tube, 0.0020), HEIGHT),
    )
    return loft(f"upright_{tag}", [[(x + p.x, y + p.y, z) for p in pts] for pts, z in steps], mat)


def foot(tag, x, y, iron, steel, rubber):
    """Levelling foot: rubber pad, steel flange, threaded stud and jam nut under a plugged tube end."""
    def place(a, b, w):
        return (x + a, y + b, w)

    thread = [(0.0050 if k % 2 else 0.0042, 0.0136 + 0.0016 * k) for k in range(11)]
    turned = (
        ("pad", [(0.0128, 0.0), (0.0147, 0.0016), (0.0150, 0.0060), (0.0138, 0.0080)], 20, rubber),
        ("flange", [(0.0134, 0.0076), (0.0134, 0.0110), (0.0080, 0.0130), (0.0066, 0.0150)], 16, steel),
        ("stud", thread + [(0.0046, 0.046)], 8, steel),
    )
    parts = [
        make_lathe(f"foot_{part}_{tag}", profile, segments=segs, center=(x, y, 0.0),
                   close_bottom=True, close_top=True, mat=mat)
        for part, profile, segs, mat in turned
    ]
    plug = [Vector((0.0135 * sx, 0.0135 * sy)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    parts.append(prism(f"foot_plug_{tag}", plug, 0.0365, 0.048, place, iron))
    parts.append(prism(f"foot_nut_{tag}", hexagon(0.0095, 0.3 * x), 0.0290, 0.0367, place, steel, 0.0009, CHAMFER))
    return parts


def tray(n, z, iron):
    """Welded angle-iron frame: the ledges carry the board and the lips stop it sliding out."""
    e, toe, mid = 0.0009, 0.002, STEEL / 2
    angle = [Vector(p) for p in (
        (e, 0), (LEDGE - toe, 0), (LEDGE, mid), (LEDGE - toe, STEEL), (STEEL, STEEL),
        (STEEL, LIP - toe), (mid, LIP), (0, LIP - toe), (0, e),
    )]
    rails = (
        ("front", FACE_X, lambda a, b, w: (w, LIP_FRONT + a, z + b)),
        ("rear", FACE_X, lambda a, b, w: (w, LIP_REAR - a, z + b)),
        ("left", FACE_Y, lambda a, b, w: (a - LIP_X, w, z + b)),
        ("right", FACE_Y, lambda a, b, w: (LIP_X - a, w, z + b)),
    )
    parts = [
        prism(f"rail_{side}_{n}", angle, -span - 0.001, span + 0.001, place, iron)
        for side, span, place in rails
    ]
    for sx in (-1, 1):
        inward = Vector((-sx, 0, 0))
        joints = [(sx * FACE_X, LIP_FRONT, Vector((0, -1, 0)), inward)]
        joints += [(sx * LIP_X, sy * FACE_Y, -inward, Vector((0, -sy, 0))) for sy in (-1, 1)]
        if 0 < n < len(TRAYS) - 1:  # gussets cover this joint on the end trays
            joints.append((sx * FACE_X, LIP_REAR, Vector((0, 1, 0)), inward))
        for k, (x, y, n1, n2) in enumerate(joints):
            a, b = Vector((x, y, z + 0.0015)), Vector((x, y, z + 0.0115))
            parts.append(weld(f"tack_{n}_{sx}_{k}", a, b, n1, n2, 0.0032, iron))
    return parts


def shelf_board(n, tray_z, mat):
    """Solid board notched around the four uprights; every other one is mirrored to vary the shared grain."""
    fx, fy, sx = FACE_X - CLEARANCE, FACE_Y - CLEARANCE, LIP_X - STEEL - CLEARANCE
    front, rear = LIP_FRONT + STEEL + CLEARANCE, LIP_REAR - STEEL - CLEARANCE
    outline = [Vector(p) for p in (
        (-fx, front), (fx, front), (fx, -fy), (sx, -fy), (sx, fy), (fx, fy),
        (fx, rear), (-fx, rear), (-fx, fy), (-sx, fy), (-sx, -fy), (-fx, -fy),
    )]
    z, flip = tray_z + STEEL - 0.0001, (-1) ** n
    return prism(f"oak_board_{n}", outline, z, z + BOARD, lambda a, b, w: (flip * a, b, w), mat, 0.004, EASED_CHAMFER)


def brace_rod(tag, pin, axis, run, side, mat):
    """Round rod whose outer end is forged flat into an eye around the pin."""
    # (distance from pin, half width, half thickness, squareness of the section)
    stations = (
        (-0.0112, 0.0034, 0.0020, 8), (-0.0086, 0.0077, 0.0020, 8), (-0.0040, 0.0109, 0.0020, 8),
        (0.0020, 0.0115, 0.0020, 8), (0.0100, 0.0096, 0.0020, 8), (0.0200, 0.0060, 0.0028, 3),
        (0.0320, ROD_R, ROD_R, 2), (run - 0.0155, ROD_R, ROD_R, 2), (run - 0.0140, 0.0031, 0.0031, 2),
    )
    rings = []
    for s, w, t, square in stations:
        ring = []
        for k in range(10):
            c, d = math.cos(k * math.pi / 5), math.sin(k * math.pi / 5)
            u = math.copysign(abs(c) ** (2 / square), c) * w
            v = math.copysign(abs(d) ** (2 / square), d) * t
            ring.append(pin + axis * s + side * u + Vector((0, v, 0)))
        rings.append(ring)
    return loft(f"brace_rod_{tag}", rings, mat)


def brace_arm(sx, up, iron, steel):
    """One quarter of the X-brace: gusset, rivets, pin bolt, rod and ring nut."""
    tag = f"{'right' if sx > 0 else 'left'}_{'bottom' if up > 0 else 'top'}"
    rail_edge = TRAYS[0] if up > 0 else TRAYS[-1] + LIP

    def at(u, v, y):
        return Vector((sx * (FACE_X - u), y, rail_edge + up * v))

    pin = at(PIN_U, PIN_V, ROD_Y)
    run = (RING_CENTRE - pin).length
    axis = (RING_CENTRE - pin) / run
    side = Vector((-axis.z, 0, axis.x))

    def free_edge(u):
        """Plate edge square to the rod, 24 mm beyond the pin."""
        return PIN_V + (0.024 - abs(axis.x) * (u - PIN_U)) / abs(axis.z)

    plate = [Vector((u, v)) for u, v in (
        (-0.001, 0.0008), (0.115, 0.0008), (0.115, free_edge(0.115)), (-0.001, free_edge(-0.001)))]
    back, inward = Vector((0, 1, 0)), Vector((-sx, 0, 0))
    bead = ((0.03, 0.9), (0.35, 1.0), (0.65, 0.92), (0.97, 0.9))
    parts = [
        prism(f"gusset_{tag}", plate, GUSSET_FRONT, GUSSET_REAR, at, iron, 0.0008, CHAMFER),
        weld(f"bead_rear_{tag}", at(0, 0.004, GUSSET_REAR), at(0, 0.100, GUSSET_REAR),
             back, inward, 0.003, iron, bead),
        weld(f"bead_front_{tag}", at(0, 0.041, GUSSET_FRONT), at(0, 0.100, GUSSET_FRONT),
             -back, inward, 0.003, iron, bead),
        make_bolt_or_rivet(f"pin_bolt_{tag}", 0.0075, PIN_HEAD, 0.0040, 0.0175,
                           at(PIN_U, PIN_V, PIN_SEAT), normal=back, style="hex", mat=steel),
        prism(f"pin_nut_{tag}", hexagon(0.0075, 0.2), 0.1492, GUSSET_FRONT + 0.0002,
              lambda a, b, w: (pin.x + a, w, pin.z + b), steel, 0.0008, CHAMFER),
        brace_rod(tag, pin, axis, run, side, iron),
        prism(f"ring_nut_{tag}", hexagon(0.0072), 0.0182, 0.0246,
              lambda a, b, w: RING_CENTRE - axis * w + side * a + back * b, steel, 0.0007, CHAMFER),
    ]
    button = [(0.0, -0.0068), (0.0022, 0.0), (0.0042, 0.0), (0.0030, 0.00105), (0.0016, 0.00165), (0.0, 0.0019)]
    parts += [
        make_lathe(f"rivet_{tag}_{k}", button, segments=14, center=at(u, LIP / 2, GUSSET_REAR),
                   rotation=(-math.pi / 2, 0.0, 0.0), mat=steel, auto_smooth_deg=55.0)
        for k, u in enumerate((0.028, 0.092))
    ]
    return parts


def brace_ring(mat):
    """Tension ring where the four rods meet, so they never cross through each other."""
    profile = ((0.024, -0.0065), (0.031, -0.0065), (0.032, -0.0055),
               (0.032, 0.0055), (0.031, 0.0065), (0.024, 0.0065))
    angles = [k * math.tau / 56 for k in range(56)]
    rings = [[RING_CENTRE + Vector((r * math.cos(a), y, r * math.sin(a))) for a in angles] for r, y in profile]
    return loft("brace_ring", rings, mat, closed=True)


def flat_sawn(mat, grain, heart, lean, ring):
    """Aim the wood shader's growth rings like a log sawn close to its heart.

    heart is a point on the log's axis; lean tilts that axis away from the grain. A tilt of a degree or two
    closes the rings into cathedral arches instead of evenly spaced parallel lines. ring is the ring width.
    """
    i = "XYZ".index(grain)
    scale, axis, unit = Vector((12.0, 12.0, 12.0)), Vector(lean), Vector((0.0, 0.0, 0.0))
    scale[i], axis[i], unit[i] = 1.6, 1.0, 1.0  # scale matches the coordinate stretch inside mat_wood
    turn = (scale * axis).rotation_difference(unit)
    wave = next(n for n in mat.node_tree.nodes if n.type == "TEX_WAVE")
    wave.inputs["Scale"].default_value = math.pi / (10 * 12.0 * ring)
    wave.inputs["Distortion"].default_value = 1.8
    place = wave.inputs["Vector"].links[0].from_node
    place.inputs["Rotation"].default_value = turn.to_euler("XYZ")
    place.inputs["Location"].default_value = -(turn @ (scale * Vector(heart)))
    return mat


def open_grain(mat):
    """Draw oak's fibres and open pores at sizes the atlas can hold, in both colour and roughness.

    mat_wood spreads its pores over ten octaves, mostly finer than a texel, so they bake to a flat average.
    The relief stays faint because a planed board has no ridges.
    """
    nt = mat.node_tree
    wave, noise, bump, bsdf = (
        next(n for n in nt.nodes if n.type == kind)
        for kind in ("TEX_WAVE", "TEX_NOISE", "BUMP", "BSDF_PRINCIPLED")
    )

    def node(kind, inputs, **settings):
        made = nt.nodes.new(kind)
        for name, value in settings.items():
            setattr(made, name, value)
        for key, value in inputs.items():
            if isinstance(value, bpy.types.NodeSocket):
                nt.links.new(value, made.inputs[key])
            else:
                made.inputs[key].default_value = value
        return made.outputs[0]

    ring_tone, fibres = (n.outputs["Fac"].links[0].to_node for n in (wave, noise))
    for target, values in (
        (ring_tone, {"To Min": 0.35}),  # rows of pores mark the rings, so shade them less
        (bump, {"Strength": 0.02}),
        # Fibres: lines about 2.5 mm apart that run for several centimetres.
        (noise.inputs["Vector"].links[0].from_node, {"Scale": (14.0, 670.0, 670.0)}),
        (noise, {"Scale": 1.0, "Detail": 1.0, "Roughness": 0.5}),
        (fibres, {"From Min": 0.40, "From Max": 0.56}),
    ):
        for key, value in values.items():
            target.inputs[key].default_value = value

    # Pores: dashes of about 1.5 x 10 mm, crowded where each growth ring starts.
    cell = node("ShaderNodeTexVoronoi", {"Vector": _add_obj_coord(nt, (70.0, 520.0, 520.0)), "Scale": 1.0})
    reach = node("ShaderNodeMath", {0: wave.outputs["Fac"], 1: 0.18, 2: cell}, operation="MULTIPLY_ADD")
    pore = node("ShaderNodeMapRange", {"Value": reach, "From Min": 0.30, "From Max": 0.42, "To Min": 0.5})
    fibre = node("ShaderNodeMapRange", {"Value": fibres.outputs["Result"], "To Min": 0.86, "To Max": 1.08})
    grain = node("ShaderNodeMath", {0: pore, 1: fibre}, operation="MULTIPLY")

    colour, rough = (bsdf.inputs[key].links[0].from_socket for key in ("Base Color", "Roughness"))
    nt.links.new(_mix_color(nt, 1.0, colour, grain, "MULTIPLY"), bsdf.inputs["Base Color"])
    rise = node("ShaderNodeMath", {0: grain, 1: -0.3, 2: 0.3}, operation="MULTIPLY_ADD")
    nt.links.new(node("ShaderNodeMath", {0: rough, 1: rise}, operation="ADD"), bsdf.inputs["Roughness"])
    return mat


def texel_mm(part):
    """Coarsest texel on any face of a part, in millimetres."""
    uv, worst = part.data.uv_layers["UVMap"].data, 0.0
    for face in part.data.polygons:
        ring = [uv[i].uv for i in face.loop_indices]
        uv_area = abs(sum(a.cross(b) for a, b in zip(ring, ring[1:] + ring[:1]))) / 2
        worst = max(worst, math.sqrt(face.area / uv_area))
    return 1000.0 * worst / PROP_META["tex_res"]


def lay_out_atlas(parts, boards):
    """Size the UV islands by how closely each part is seen, then lock them.

    The shared unwrap gives every face one scale and an island gap that grows with the island count. With this
    many parts that blurred the wood and left some foot facets too small to hold a texel of their own, so only
    its lightmap layer is kept. The four boards are the same shape and share one set of islands.
    """
    unwrap_prop_uvs(parts)
    packed = [p for p in parts if p not in boards[1:]]
    for part in packed:
        mesh, uv = part.data, part.data.uv_layers["UVMap"].data
        centre = sum((v.co for v in mesh.vertices), Vector()) / len(mesh.vertices)
        scale = 2.5 if part in boards else 1.0 if part.name.startswith(FRAME) else 3.0
        for face in mesh.polygons:
            bore = part.name.startswith("upright") and face.normal.dot(face.center - centre) < 0
            for i in face.loop_indices:
                uv[i].uv *= 0.2 if bore else scale

    tools = bpy.context.scene.tool_settings
    sync, tools.use_uv_select_sync = tools.use_uv_select_sync, True
    bpy.ops.object.select_all(action="DESELECT")
    for part in packed:
        part.select_set(True)
    bpy.context.view_layer.objects.active = packed[0]
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    # 8 px of padding at 2048; quarter turns only, so the grain stays parallel to the texel rows.
    bpy.ops.uv.pack_islands(rotate=True, rotate_method="CARDINAL", margin_method="FRACTION", margin=0.004)
    bpy.ops.object.mode_set(mode="OBJECT")
    tools.use_uv_select_sync = sync

    source = boards[0].data
    uv_from = source.uv_layers["UVMap"].data
    for board in boards[1:]:
        uv_to = board.data.uv_layers["UVMap"].data
        for a, b in zip(source.polygons, board.data.polygons):
            corners = {v: uv_from[i].uv for v, i in zip(a.vertices, a.loop_indices)}
            for v, i in zip(b.vertices, b.loop_indices):  # mirrored boards wind the other way round
                uv_to[i].uv = corners[v]
    for part in parts:  # Edit Mode skips hidden faces, so the pipeline's own unwrap leaves this layout alone
        part.data.polygons.foreach_set("hide", [True] * len(part.data.polygons))

    coarsest = max(texel_mm(p) for p in parts if not p.name.startswith(FRAME))
    assert coarsest < 0.9, f"boards and hardware need finer texels, got {coarsest:.2f} mm"


def build() -> dict:
    iron = mat_metal("dark_forged_iron", kind="forged_iron", color=(0.075, 0.077, 0.082), roughness=0.46,
                     wear=0.16, seed=3.0)
    steel = mat_metal("zinc_hardware", kind="brushed_steel", wear=0.12, seed=7.0)
    rubber = mat_rubber("foot_rubber", seed=2.0)

    parts = [brace_ring(iron)]
    for sx in (-1, 1):
        for sy in (-1, 1):
            tag = f"{'right' if sx > 0 else 'left'}_{'rear' if sy > 0 else 'front'}"
            parts.append(upright(tag, sx * POST_X, sy * POST_Y, iron))
            parts += foot(tag, sx * POST_X, sy * POST_Y, iron, steel, rubber)
        for up in (-1, 1):
            parts += brace_arm(sx, up, iron, steel)
    boards = []
    for n, z in enumerate(TRAYS):
        parts += tray(n, z, iron)
        # The boards share texels and the last one baked wins, so each is cut from the same place in the log:
        # heart 70 mm below the top face and towards the front, which also brings ring lines onto the front edge.
        oak = mat_wood(f"oak_board_{n}", species="oak", finish="satin", grain_axis="X", seed=11.0)
        flat_sawn(oak, "X", (0.0, -0.070, z + STEEL + BOARD - 0.070), (0.0, 0.004, 0.030), ring=0.005)
        boards.append(shelf_board(n, z, open_grain(oak)))
    parts += boards
    lay_out_atlas(parts, boards)
    return {"objects": parts, "glass_objects": []}
