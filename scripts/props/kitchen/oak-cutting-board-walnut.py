"""Edge-glued black walnut cutting board with a maple-handled carbon-steel santoku on it (CC0 1.0, fully procedural)."""
import math

import bmesh
import bpy
from mathutils import Matrix, Vector

from pipeline.craft_lib import apply_smooth_by_angle, boolean_cut, new_mesh_object
from pipeline.pbr_materials import mat_metal, mat_rubber

PROP_META = {
    "id": "oak-cutting-board-walnut",
    "name_ja": "ウォールナットまな板と包丁セット",
    "name_en": "Walnut Cutting Board & Chef Knife",
    "category": "kitchen",
    "budget_tier": "small",
    "tex_res": 2048,
    "tags": [
        "まな板", "カッティングボード", "包丁", "三徳包丁", "ウォールナット", "メープル", "キッチン", "調理器具",
        "cutting board", "chopping board", "black walnut", "maple", "carbon steel", "santoku", "chef knife", "kitchen",
    ],
    "description_ja": (
        "板目のブラックウォールナット材を3枚はぎ合わせ、オイルで半つやに仕上げた厚いまな板と、三徳型の包丁のセットです。"
        "まな板は外周の溝、両側面の手掛け、4つのゴム足まで形状で作っています。"
        "包丁はヘアライン仕上げの炭素鋼で、フルタングの柄にはちみつ色のメープルを使い、真鍮リベット3本で留めています。"
    ),
    "description_en": (
        "Thick chopping board edge-glued from three flat-sawn black walnut staves with a satin oil finish, a routed "
        "juice groove, finger recesses on both short sides and four rubber feet, plus a brushed full-tang santoku-style "
        "chef's knife in high-carbon steel whose honey-maple handle is fixed with three brass rivets."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("handle_rivets_bolster", (0.053, -0.007, 0.050), (0.06, -0.17, 0.15)),
        ("juice_groove_corner", (-0.160, -0.100, 0.036), (-0.09, -0.14, 0.12)),
        ("finger_recess_foot_ground", (0.190, -0.040, 0.014), (0.18, -0.15, 0.05)),
        ("blade_tip_contact", (-0.122, 0.024, 0.039), (-0.09, -0.15, 0.09)),
    ],
    "cross_sections": [
        ("handle_tang_rivet", "X", 0.082),
        ("board_recess_groove", "Y", 0.0),
    ],
}

# Dimensions are millimetres; loft() converts to metres.
HALF_X, HALF_Y = 190.0, 130.0
BOARD_BOTTOM, BOARD_TOP = 3.0, 38.0
SMOOTH_DEG = 33.0  # keeps the round-over smooth (30 deg bends) and the groove lip crisp (36 deg)
# Glue joints between the three staves, in metres: both stay clear of the groove, so no dark line runs beside its lip.
JOINTS = (-0.052, 0.038)

# Knife frame: +x to the tip, +y to the spine, z through the two matching cheeks.
# Handle outline from butt to bolster: x, spine-side y, belly-side y, half thickness.
HANDLE = (
    (-126.6, -13.6, -23.4, 4.0), (-125.0, -9.6, -27.4, 5.9), (-122.0, -6.9, -30.1, 6.9),
    (-117.0, -6.0, -31.0, 7.2), (-111.0, -4.6, -30.3, 7.45), (-104.0, -3.2, -28.9, 7.7), (-88.0, -1.2, -26.6, 8.1),
    (-70.0, 0.0, -25.1, 8.4), (-50.0, 0.4, -24.2, 8.3), (-30.0, 0.2, -23.6, 7.2), (-13.0, 0.0, -23.2, 6.6),
)
BOLSTER = (
    (-16.0, 0.3, -23.6, 6.9), (-7.0, 0.3, -23.4, 6.6), (-2.0, 0.2, -22.8, 4.4),
    (2.5, 0.1, -22.0, 2.4), (8.0, -0.4, -20.5, 1.25),
)
RIVETS = ((-34.0, -11.7, 7.57), (-62.0, -12.3, 8.51), (-90.0, -14.2, 8.20))  # x, y, half length up to the crown
CROWN = 0.2
TIP_X, TIP_HALF_T = 168.0, 0.35
# Ground bevel: drop per mm, half thickness left where the honed edge starts, honed edge width.
BEVEL_SLOPE, SHOULDER_T, HONE_W = 0.1, 0.2, 0.9
# Finish lane of each blade ring vertex: 0 cheek, 1/3 grind line, 2/3 top of the honed edge, 1 cutting edge.
BLADE_LANES = (0.0, 0.0, 1 / 3, 2 / 3, 1.0, 2 / 3, 1 / 3)


def rounded_rect(half_u, half_v, radius, segs):
    """Counter-clockwise outline with `segs` bends per corner."""
    cu, cv = half_u - radius, half_v - radius
    return [
        (su * cu + radius * math.cos(a), sv * cv + radius * math.sin(a))
        for k, (su, sv) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)))
        for a in (math.radians(90.0 * (k + i / segs)) for i in range(segs + 1))
    ]


def circle(radius, segs):
    return [(radius * math.cos(math.tau * i / segs), radius * math.sin(math.tau * i / segs)) for i in range(segs)]


def loft(rings, xf=Matrix()):
    """Skin equal-length rings (mm) into a watertight solid with n-gon end caps."""
    bm = bmesh.new()
    loops = [[bm.verts.new((xf @ Vector(p)) * 0.001) for p in ring] for ring in rings]
    for a, b in zip(loops, loops[1:]):
        for i in range(len(a)):
            bm.faces.new((a[i - 1], a[i], b[i], b[i - 1]))
    bm.faces.new(loops[0])
    bm.faces.new(loops[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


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


def xyz(nt, *values):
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


def finish(nt, color, rough, relief, depth, metallic=0.0):
    """Drive the Principled BSDF; `relief` (0..1) is sunk by up to `depth` metres."""
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Metallic"].default_value = metallic
    bump = add_node(nt, "ShaderNodeBump", {"Height": relief, "Distance": depth}, invert=True)
    nt.links.new(color, bsdf.inputs["Base Color"])
    nt.links.new(rough, bsdf.inputs["Roughness"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])


def mat_black_walnut():
    """Oiled flat-sawn staves: pigment, sheen and fine pores draw the figure, never raised ridges."""
    mat, nt = new_shader("BlackWalnut")
    texco = add_node(nt, "ShaderNodeTexCoord", {}).outputs
    x, y, z = add_node(nt, "ShaderNodeSeparateXYZ", {0: texco["Object"]}).outputs
    past_joint = [calc(nt, "GREATER_THAN", y, at) for at in JOINTS]

    def per_stave(*values):
        """One hand-picked number per stave, front to back."""
        return weighted(nt, values[0], *((past, b - a) for past, a, b in zip(past_joint, values, values[1:])))

    # Each stave comes from another stretch of trunk, its pith 56-68 mm under the top face and 2-3 degrees off parallel:
    # that opens long flat-sawn arches on the faces and curves the same rings across both ends.
    along = calc(nt, "ADD", x, per_stave(0.0, 0.73, 1.61))
    bow = streaks(nt, xyz(nt, along, y, z), (5.0, 6.0, 6.0), 1.0)
    across = calc(nt, "ADD", weighted(nt, y, (bow, 0.024)), per_stave(0.086, 0.002, -0.076))
    height = calc(nt, "ADD", z, per_stave(0.024, 0.030, 0.018))
    radius = calc(nt, "SQRT", calc(nt, "MULTIPLY_ADD", across, across, calc(nt, "MULTIPLY", height, height)))
    radius = calc(nt, "MULTIPLY_ADD", x, per_stave(0.050, -0.042, 0.058), radius)
    wood = xyz(nt, radius, across, along)

    drift = streaks(nt, wood, (90.0, 12.0, 3.0), 1.0)  # spreads the 3.4 mm ring pitch over roughly 2.4-6 mm
    phase = weighted(nt, calc(nt, "MULTIPLY", radius, math.tau / 0.0034), (drift, 9.0))
    # Skewed sine: every ring starts pale at once and darkens slowly outwards, so it does not read as even stripes.
    early = ease(nt, calc(nt, "SINE", weighted(nt, phase, (calc(nt, "SINE", phase), 0.7))), -0.9, 0.9)

    # Sliding each fibre lengthwise by its own amount staggers the pore ends, which would otherwise line up in columns.
    fibre = xyz(nt, weighted(nt, along, (across, 7.3), (z, 5.1)), across, z)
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
    finish(nt, scaled(nt, color, shade), rough, weighted(nt, joint, (pores, 0.5)), 2.5e-5)
    return mat


def knife_coords(nt):
    return add_node(nt, "ShaderNodeAttribute", {}, attribute_name="knife_co").outputs["Vector"]


def mat_honey_maple():
    """Close-grained honey wood: soft streaks and short flecks along the handle, hardly any open pores."""
    mat, nt = new_shader("HoneyMapleHandle")
    coords = knife_coords(nt)
    flecks = ease(nt, streaks(nt, coords, (150.0, 1100.0, 1100.0), 1.0), 0.28, 0.42, 1.0, 0.0)
    tone = weighted(nt, streaks(nt, coords, (9.0, 330.0, 330.0), 3.0), (flecks, -0.10))
    color = ramp(nt, tone, (0.25, (0.400, 0.190, 0.058)), (0.50, (0.560, 0.305, 0.110)), (0.75, (0.670, 0.420, 0.185)))
    # Oil gathers around the rivets; without this soft dark ring the brass would melt into wood of nearly the same hue.
    flat = scaled(nt, coords, (1.0, 1.0, 0.0))
    a, b, c = (
        add_node(nt, "ShaderNodeVectorMath", {0: flat, 1: (x * 0.001, y * 0.001, 0.0)}, operation="DISTANCE").outputs["Value"]
        for x, y, _ in RIVETS
    )
    ring = ease(nt, calc(nt, "MINIMUM", a, calc(nt, "MINIMUM", b, c)), 0.0031, 0.0041, 1.0, 0.0)
    finish(nt, scaled(nt, color, weighted(nt, 1.0, (ring, -0.45))), weighted(nt, 0.46, (tone, -0.16)), flecks, 0.6e-5)
    return mat


def mat_carbon_steel():
    """Brushed lines follow the blade in a warm grey; the ground bevel, then the honed edge, are finer and brighter."""
    mat, nt = new_shader("CarbonSteelSatin")
    lines = streaks(nt, knife_coords(nt), (9.0, 1000.0, 1000.0))
    lane = add_node(nt, "ShaderNodeAttribute", {}, attribute_name="grind").outputs["Fac"]
    polish = ramp(
        nt, lane,
        (0.329, (0.455, 0.450, 0.440)), (0.343, (0.655, 0.650, 0.640)), (0.655, (0.655, 0.650, 0.640)), (0.672, (0.87, 0.87, 0.865)),
    )
    rough = weighted(nt, 0.46, (lines, 0.16), (polish, -0.44))  # about 0.34 cheeks, 0.25 bevel, 0.16 honed edge
    finish(nt, scaled(nt, polish, weighted(nt, 0.87, (lines, 0.26))), rough, lines, 1.2e-5, metallic=1.0)
    return mat


def build_board(walnut):
    # 12 mm wide, 2.7 mm deep cove centred 21.5 mm in; walls this shallow unwrap with the top, so no UV seam runs along it.
    arc_r, half = 8.07, math.radians(48)
    # Inset from the outer edge, corner radius, z.
    loops = [
        (2.0, 14.0, BOARD_BOTTOM), (0.0, 16.0, BOARD_BOTTOM + 2.0), (0.0, 16.0, BOARD_TOP - 3.5),
        (0.47, 15.53, BOARD_TOP - 1.75), (1.75, 14.25, BOARD_TOP - 0.47), (3.5, 12.5, BOARD_TOP),
    ] + [
        (21.5 - arc_r * math.sin(a), 12.0 + arc_r * math.sin(a), BOARD_TOP - arc_r * (math.cos(a) - math.cos(half)))
        for a in (half * k for k in (1.0, 0.5, 0.0, -0.5, -1.0))
    ]
    board = new_mesh_object(
        "Board",
        loft([[(x, y, z) for x, y in rounded_rect(HALF_X - i, HALF_Y - i, r, 6)] for i, r, z in loops]),
        walnut, weighted_normal=False,
    )
    for side in (1, -1):
        mouth = [(side * (HALF_X + 2.0), y, 18.0 + z) for y, z in rounded_rect(50.0, 7.5, 7.3, 4)]
        floor = [(side * (HALF_X - 12.0), y, 18.0 + z) for y, z in rounded_rect(48.0, 5.5, 5.3, 4)]
        boolean_cut(board, new_mesh_object("RecessCutter", loft([mouth, floor]), weighted_normal=False))
    # Shade only after the cuts: split normals stored earlier no longer match the new edges.
    apply_smooth_by_angle(board, SMOOTH_DEG)
    return board


def knife_transform():
    """Lay the knife on its cheek: it pitches until the tip and the lowest point of the handle both touch."""
    swell = [(x, half_t) for x, _, _, half_t in HANDLE + BOLSTER] + [(x, half + CROWN) for x, _, half in RIVETS]
    pitch = max(math.atan2(half_t - TIP_HALF_T, TIP_X - x) for x, half_t in swell)
    contact_z = -TIP_X * math.sin(pitch) - TIP_HALF_T * math.cos(pitch)
    return (
        Matrix.Translation((26.0, 17.0, BOARD_TOP - 0.2 - contact_z))
        @ Matrix.Rotation(math.radians(163.0), 4, "Z")
        @ Matrix.Rotation(pitch, 4, "Y")
        @ Matrix.Rotation(math.pi, 4, "X")  # cutting edge to the front, so the ground bevels face the viewer
    )


def section(x, top, bottom, half_t):
    """Rounded handle cross-section with flat cheeks."""
    half_h, mid = (top - bottom) / 2, (top + bottom) / 2
    return [(x, mid + u, v) for u, v in rounded_rect(half_h, half_t, 0.8 * min(half_h, half_t), 3)]


def blade_rings():
    """One forging: full tang 0.15 mm proud of the maple, then spine, flat cheeks, ground bevel and honed edge."""
    tang = [(x, top + 0.15, bottom - 0.15) for x, top, bottom, _ in HANDLE]
    tang[0] = (tang[0][0] - 0.15, *tang[0][1:])
    tang.append((-0.6, 0.0, -21.8))
    rings = [[(x, t, 1.1), (x, t, -1.1), *((x, b, z) for z in (-1.1, -0.4, 0.0, 0.4, 1.1))] for x, t, b in tang]

    profile = [((0.0, 0.0), (0.0, -44.5)), ((90.0, -0.2), (92.0, -43.9))]
    p0, p1, p2 = Vector((90.0, -0.2)), Vector((136.0, -0.5)), Vector((TIP_X, -37.3))
    for t in (k / 7 for k in range(1, 8)):
        spine = p0 * (1 - t) ** 2 + p1 * 2 * t * (1 - t) + p2 * t * t
        profile.append((tuple(spine), (92.0 + 76.0 * t, -43.9 + 6.2 * t * t)))
    for (sx, sy), (ex, ey) in profile:
        half_t = min(1.2 - sx / 800.0, TIP_HALF_T + (TIP_X - sx) / 68.6)  # gentle distal taper, quicker near the tip
        cheek, height = 0.95 * half_t, math.hypot(sx - ex, sy - ey)
        # Both heights are measured up from the edge: 9-10 mm to the grind line, closing in towards the tip.
        grind = min((cheek - SHOULDER_T) / BEVEL_SLOPE + HONE_W, 0.3 * height)
        hone = min(HONE_W, 0.3 * grind)
        shoulder = cheek - BEVEL_SLOPE * (grind - hone)
        (gx, gy), (hx, hy) = ((ex + (sx - ex) * d / height, ey + (sy - ey) * d / height) for d in (grind, hone))
        rings.append([
            (sx, sy, half_t), (sx, sy, -half_t), (gx, gy, -cheek), (hx, hy, -shoulder),
            (ex, ey, 0.0), (hx, hy, shoulder), (gx, gy, cheek),
        ])
    return rings


def knife_part(name, rings, xf, mat, smooth_deg=35.0):
    """Loft a knife part and store its knife-frame coordinates, so grain and satin lines follow the angled knife."""
    part = new_mesh_object(name, loft(rings, xf), mat, auto_smooth_deg=smooth_deg)
    coords = part.data.attributes.new("knife_co", "FLOAT_VECTOR", "POINT")
    coords.data.foreach_set("vector", [c * 0.001 for ring in rings for p in ring for c in p])
    return part


def build_knife(steel, maple, brass):
    xf = knife_transform()
    rings, lanes, tang = blade_rings(), len(BLADE_LANES), len(HANDLE) + 1
    blade = knife_part("BladeAndTang", rings, xf, steel)
    for edge in blade.data.edges:
        # Lengthwise edges are the spine, grind and honing lines: they stay hard however shallow their angle is.
        if abs(edge.vertices[0] - edge.vertices[1]) == lanes:
            edge.use_edge_sharp = True
    grind = blade.data.attributes.new("grind", "FLOAT", "POINT")
    grind.data.foreach_set("value", [0.0] * (tang * lanes) + list(BLADE_LANES) * (len(rings) - tang))

    bolster = knife_part("Bolster", [section(*s) for s in BOLSTER], xf, steel, 40)
    handle = knife_part("Handle", [section(*s) for s in HANDLE], xf, maple, 50)
    rivets = [
        new_mesh_object(
            f"Rivet_{i}",
            loft([
                [(x + u, y + v, z) for u, v in circle(r, 12)]
                for r, z in ((2.2, -half - CROWN), (3.1, -half), (3.1, half), (2.2, half + CROWN))
            ], xf),
            brass,
        )
        for i, (x, y, half) in enumerate(RIVETS, 1)
    ]
    return [blade, bolster, handle, *rivets]


def build():
    walnut, maple, steel = mat_black_walnut(), mat_honey_maple(), mat_carbon_steel()
    brass = mat_metal("RivetBrass", kind="brass", color=(0.58, 0.36, 0.09), roughness=0.25, wear=0.06, seed=3.0)
    rubber = mat_rubber("FootRubber", seed=5.0)

    feet = [
        new_mesh_object(
            f"Foot_{i}", loft([[(cx + x, cy + y, z) for x, y in circle(r, 10)] for r, z in ((8.6, 0.0), (9.6, 6.0))]), rubber
        )
        for i, (cx, cy) in enumerate(((155, 95), (-155, 95), (-155, -95), (155, -95)), 1)
    ]
    return {"objects": [build_board(walnut), *feet, *build_knife(steel, maple, brass)], "glass_objects": []}
