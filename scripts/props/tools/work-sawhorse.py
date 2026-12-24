"""Carpenter's timber sawhorse - original procedural prop, CC0 1.0.

Construction, top to bottom:
  * 76 x 96 mm chamfered pine beam whose top edge carries real saw kerfs.
  * Two hinged galvanised saddle brackets. Each is a pair of bent L plates (ledge + cheek)
    joined by a barrel hinge under the beam; two hex bolts per bracket pass through
    cheek, beam and cheek.
  * Four 85 x 42 mm legs with a compound splay. Each leg head is notched so the ledge bears
    on a level shoulder, and is held in a folded steel socket by two coach screws.
  * Tie gussets let into the legs at mid height, held by coach bolts and wing nuts.
  * Lift-off slatted tool shelf resting on two cleats, located by battens underneath.

The leg frames lean by shearing, not rotating, so feet, shoulders and shelf bearers stay level.
"""
from __future__ import annotations

import math
from collections import defaultdict

import bmesh
import bpy
from mathutils import Matrix, Vector

from pipeline.craft_lib import boolean_cut, get_world_bbox, new_mesh_object
from pipeline.pbr_materials import mat_metal, mat_wood

PROP_META = {
    "id": "work-sawhorse",
    "name_ja": "木工用折りたたみソーホース（作業馬）",
    "name_en": "Carpenter Timber Sawhorse",
    "category": "tools",
    "budget_tier": "furniture",
    "tex_res": 2048,
    "tags": [
        "ソーホース", "作業馬", "木工", "大工道具", "作業台", "折りたたみ", "工房", "ガレージ",
        "建築現場", "DIY", "sawhorse", "trestle", "carpentry", "woodworking", "workshop",
        "garage", "construction", "timber", "pine", "workbench",
    ],
    "description_ja": (
        "面取りした太い松材のビームを、亜鉛めっき鋼の鞍型金具で受ける木工用の作業馬です。"
        "外へ開いた四本の脚は、頭を欠き込んで金具の受けに納め、六角ボルトがビームを貫いて両側から締めています。"
        "中ほどの貫板は蝶ナットで留め、下段のすのこ棚は受け桟に載せてあります。"
        "棚と貫板を外してビームのボルトを抜けば、金具の蝶番で脚を畳めます。"
        "ビームの上端には、のこぎりの切り跡が残っています。"
    ),
    "description_en": (
        "A heavy-duty pine sawhorse with a thick chamfered beam seated in hinged, galvanised steel "
        "saddle brackets. Each splayed leg is notched at the head so the bracket bears on a level "
        "shoulder, and hex bolts run right through the beam. Wing-nut tie gussets brace the legs at "
        "mid height and a slatted tool shelf rests on cleats below. Lift off the shelf, release the "
        "ties and pull the beam bolts, and the legs fold on the bracket hinges. Saw kerfs mark the "
        "well-used top edge."
    ),
    "collider_mode": "boxes",
    "closeup_targets": [
        ("saddle_bracket", (0.288, -0.060, 0.660), (0.18, -0.45, 0.20)),
        ("hinge_and_notched_shoulder", (0.300, 0.000, 0.645), (0.32, -0.17, -0.17)),
        ("wing_nut_tie_and_shelf_cleat", (-0.300, -0.160, 0.295), (0.80, -0.76, 0.32)),
        ("foot_ground_contact", (-0.358, -0.225, 0.040), (0.13, -0.36, 0.11)),
    ],
    "cross_sections": [
        ("notched_leg_in_saddle", "X", 0.292),
        ("socket_walls_and_through_bolts", "Z", 0.700),
    ],
}

# Beam (metres)
BEAM_L, BEAM_W, BEAM_H = 0.920, 0.076, 0.096
BEAM_TOP = 0.760
BEAM_BOT = BEAM_TOP - BEAM_H
KERF_W = 0.0026
# Every kerf stays shallower than the 7 mm chamfer, so it runs out on the chamfer face and never
# leaves slivers on the beam sides.
KERFS = (  # x, yaw (deg), depth, roll (deg)
    (-0.136, 3.0, 0.0050, 1.4),
    (0.030, -2.0, 0.0056, -0.5),
    (0.131, 42.0, 0.0050, -0.6),
    (0.418, -3.0, 0.0052, 1.0),
)

# Leg frames
SPLAY = math.radians(16.0)   # lean in Y
RAKE = math.radians(6.0)     # lean in X
LEG_W, LEG_T = 0.085, 0.042
LEG_TOP = 0.722
FRAME_X = 0.290              # leg centreline at shoulder height
FOOT_TOE = 0.2607            # outer toe before its arris is eased; finished spread is 0.52

# Steelwork
STEEL = 0.0032
FIT = 0.0002                 # assembly clearance between steel and timber
CHEEK_IN = BEAM_W / 2 + FIT
CHEEK_OUT = CHEEK_IN + STEEL
CHEEK_TOP, CHEEK_HALF = 0.734, 0.084
LEDGE_BOT = BEAM_BOT - FIT - STEEL
SOCKET_TOP, SOCKET_BOT = 0.716, 0.545
SOCKET_IN = LEG_W / 2 + FIT
SOCKET_OUT = SOCKET_IN + STEEL
HINGE_R = 0.0065
HINGE_Z = LEDGE_BOT - HINGE_R + 0.0010

# Cross members and shelf
LET_IN = 0.005               # depth the ties and cleats are housed into the legs
END_INSET = 0.002
TIE_T, TIE_Z = 0.020, (0.372, 0.442)
CLEAT_T, CLEAT_Z = 0.022, (0.148, 0.203)
SLAT_L, SLAT_W, SLAT_T, SLAT_PITCH = 0.690, 0.092, 0.018, 0.103
BATTEN_X = 0.260

# Fasteners
SEAT = 0.0003                # overlap that seats one fastener part on the next
WASHER_T = 0.0020
HEX_AF = 0.0170

# generate_lod1 collapse-decimates any part from this size up, which tears kerfs and bends thin steel.
# Parts stay below it; LOD1 gets lighter by leaving out the washers and small screws instead.
LOD1_DECIMATE_TRIS = 320


# --- Frame geometry ---------------------------------------------------------------------------

def leg_outer(z):
    return FOOT_TOE - z * math.tan(SPLAY)


def leg_inner(z):
    return leg_outer(z) - LEG_T / math.cos(SPLAY)


def leg_mid(z):
    return (leg_outer(z) + leg_inner(z)) / 2


def frame_x(end, offset, z):
    """World X of a point `offset` outboard of the leg centreline, following the rake."""
    return end * (FRAME_X + offset + (LEDGE_BOT - z) * math.tan(RAKE))


def rake_normal(end):
    """Outboard normal of the raked leg faces."""
    return Vector((end * math.cos(RAKE), 0.0, math.sin(RAKE)))


def end_tag(end):
    return "right" if end > 0 else "left"


def side_tag(side):
    return "front" if side < 0 else "back"


def leg_name(end, side):
    return f"leg_{end_tag(end)}_{side_tag(side)}"


# --- Mesh building blocks ---------------------------------------------------------------------

def loft(bm, rings):
    """Skin a sequence of vertex rings into a closed solid."""
    loops = [[bm.verts.new(p) for p in ring] for ring in rings]
    bm.faces.new(loops[0][::-1])
    bm.faces.new(loops[-1])
    for lower, upper in zip(loops, loops[1:]):
        for i in range(len(lower)):
            j = (i + 1) % len(lower)
            bm.faces.new((lower[i], lower[j], upper[j], upper[i]))


def turned(bm, profile, segs, origin, axis, phase=0.0):
    """Closed solid of revolution from a (radius, height) profile about `axis`."""
    origin = Vector(origin)
    spin = Vector((0.0, 0.0, 1.0)).rotation_difference(Vector(axis).normalized()).to_matrix()
    rings = []
    for radius, height in profile:
        angles = (phase + math.tau * i / segs for i in range(segs))
        rings.append([
            origin + spin @ Vector((radius * math.cos(a), radius * math.sin(a), height))
            for a in angles
        ])
    loft(bm, rings)


def ease_edges(bm, width):
    bmesh.ops.bevel(
        bm, geom=bm.edges[:], offset=width, offset_type="OFFSET", segments=1,
        profile=0.5, affect="EDGES", clamp_overlap=True,
    )


def raked_prism(end, side, profile, x0, x1):
    """Extrude a (y, z) profile across the leg width, sheared along the frame rake."""
    bm = bmesh.new()
    loft(bm, [
        [(frame_x(end, offset, z), side * y, z) for y, z in profile]
        for offset in (x0, x1)
    ])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return bm


def eased_box(name, size, center, ease, mat):
    bm = bmesh.new()
    bmesh.ops.create_cube(
        bm, size=1.0, matrix=Matrix.Translation(center) @ Matrix.Diagonal((*size, 1.0))
    )
    ease_edges(bm, ease)
    return new_mesh_object(name, bm, mat, auto_smooth_deg=60.0)


def finish_shells(name, bm, mat):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return new_mesh_object(name, bm, mat, auto_smooth_deg=35.0)


# --- Timber -----------------------------------------------------------------------------------

def build_beam(mat):
    bm = bmesh.new()
    bmesh.ops.create_cube(
        bm, size=1.0,
        matrix=Matrix.Translation((0.0, 0.0, BEAM_BOT + BEAM_H / 2))
        @ Matrix.Diagonal((BEAM_L, BEAM_W, BEAM_H, 1.0)),
    )
    ease_edges(bm, 0.0070)
    ease_edges(bm, 0.0011)
    blank = new_mesh_object("beam_blank", bm, mat, weighted_normal=False)

    cuts = bmesh.new()
    for x, yaw, depth, roll in KERFS:
        blade = (
            Matrix.Translation((x, 0.0, BEAM_TOP - depth))
            @ Matrix.Rotation(math.radians(yaw), 4, "Z")
            @ Matrix.Rotation(math.radians(roll), 4, "X")
        )
        half = KERF_W  # twice the kerf half-width, reached at twice the kerf depth
        loft(cuts, [
            [blade @ Vector(p) for p in ((0.0, y, 0.0), (half, y, 2 * depth), (-half, y, 2 * depth))]
            for y in (-0.080, 0.080)
        ])
    bmesh.ops.recalc_face_normals(cuts, faces=cuts.faces[:])
    cutter = new_mesh_object("kerf_cutter", cuts, mat, weighted_normal=False)
    boolean_cut(blank, cutter)

    # Rebuild from the cut mesh so sharp edges and weighted normals include the kerf walls.
    sawn = bmesh.new()
    sawn.from_object(blank, bpy.context.evaluated_depsgraph_get())
    for name in ("beam_blank", "kerf_cutter"):
        leftover = bpy.data.objects.get(name)
        if leftover is not None:
            bpy.data.objects.remove(leftover, do_unlink=True)
    bmesh.ops.remove_doubles(sawn, verts=sawn.verts[:], dist=1e-5)
    for face in sawn.faces:
        face.material_index = 0
    return new_mesh_object("top_beam", sawn, mat, auto_smooth_deg=35.0)


def build_leg(end, side, mat):
    shoulder = LEDGE_BOT - FIT
    cheek = CHEEK_OUT + FIT
    profile = [
        (leg_outer(0.0), 0.0),
        (leg_outer(LEG_TOP), LEG_TOP),
        (cheek, LEG_TOP),
        (cheek, shoulder),
        (leg_inner(shoulder), shoulder),
        (leg_inner(0.0), 0.0),
    ]
    bm = raked_prism(end, side, profile, -LEG_W / 2, LEG_W / 2)
    ease_edges(bm, 0.0025)
    return new_mesh_object(leg_name(end, side), bm, mat, auto_smooth_deg=60.0)


def build_crosspiece(name, end, z_range, x0, x1, mat):
    """Horizontal board across a leg pair, its ends trimmed to the leg splay."""
    z0, z1 = z_range
    low, high = leg_outer(z0) - END_INSET, leg_outer(z1) - END_INSET
    bm = raked_prism(end, 1, [(-low, z0), (low, z0), (high, z1), (-high, z1)], x0, x1)
    ease_edges(bm, 0.0022)
    return new_mesh_object(name, bm, mat, auto_smooth_deg=60.0)


def build_shelf(slat_mat, batten_mat, screw_mat):
    top = CLEAT_Z[1]
    parts = []
    for i, y in enumerate((-SLAT_PITCH, 0.0, SLAT_PITCH)):
        center = (0.0, y, top - SEAT + SLAT_T / 2)
        parts.append(eased_box(f"shelf_slat_{i}", (SLAT_L, SLAT_W, SLAT_T), center, 0.0022, slat_mat))
        for x in (-BATTEN_X, BATTEN_X):
            for dy in (-0.027, 0.027):
                screw = bmesh.new()
                turned(
                    screw, [(0.0048, -SEAT), (0.0036, 0.0008)], 10,
                    (x, y + dy, top - SEAT + SLAT_T), (0.0, 0.0, 1.0),
                )
                parts.append(finish_shells(f"shelf_screw_{i}_{side_tag(dy)}_{end_tag(x)}", screw, screw_mat))
    for x in (-BATTEN_X, BATTEN_X):
        center = (x, 0.0, top - 0.011)
        parts.append(eased_box(f"shelf_batten_{end_tag(x)}", (0.030, 0.280, 0.022), center, 0.0018, batten_mat))
    return parts


# --- Steelwork --------------------------------------------------------------------------------

def arc(cx, cy, radius, start, stop, steps):
    for i in range(steps + 1):
        a = math.radians(start + (stop - start) * i / steps)
        yield cx + radius * math.cos(a), cy + radius * math.sin(a)


def saddle_plate_rings(end, side):
    """Bent L plate: ledge under the beam, cheek up its side, top corners radiused."""
    bend, corner = 0.0030, 0.0140
    seat = BEAM_BOT - FIT
    stations = [((0.0006, seat), (0.0006, LEDGE_BOT), CHEEK_HALF)]
    cy, cz = CHEEK_IN - bend, seat + bend
    stations += [
        (inner, outer, CHEEK_HALF)
        for inner, outer in zip(arc(cy, cz, bend, -90, 0, 6), arc(cy, cz, bend + STEEL, -90, 0, 6))
    ]
    stations += [
        ((CHEEK_IN, z), (CHEEK_OUT, z), half)
        for half, z in arc(CHEEK_HALF - corner, CHEEK_TOP - corner, corner, 0, 90, 8)
    ]
    x = end * FRAME_X
    return [
        [
            (x - half, side * inner[0], inner[1]), (x + half, side * inner[0], inner[1]),
            (x + half, side * outer[0], outer[1]), (x - half, side * outer[0], outer[1]),
        ]
        for inner, outer, half in stations
    ]


def socket_ring(end, side, z, lip):
    """Horizontal slice through the folded leg socket; `lip` is the Y of the flange edge."""
    web_in = leg_outer(z) + FIT
    web_out = web_in + STEEL / math.cos(SPLAY)
    r_in, r_out = 0.0028, 0.0060
    points = [
        (SOCKET_OUT, lip),
        *arc(SOCKET_OUT - r_out, web_out - r_out, r_out, 0, 90, 4),
        *arc(-SOCKET_OUT + r_out, web_out - r_out, r_out, 90, 180, 4),
        (-SOCKET_OUT, lip),
        (-SOCKET_IN, lip),
        *arc(-SOCKET_IN + r_in, web_in - r_in, r_in, 180, 90, 4),
        *arc(SOCKET_IN - r_in, web_in - r_in, r_in, 90, 0, 4),
        (SOCKET_IN, lip),
    ]
    return [(frame_x(end, x, z), side * y, z) for x, y in points]


def build_saddle(end, mat):
    parts = defaultdict(bmesh.new)
    lip = CHEEK_OUT - 0.0010
    for side in (-1, 1):
        loft(parts["saddle_plates"], saddle_plate_rings(end, side))
        loft(parts["leg_sockets"], [
            socket_ring(end, side, SOCKET_TOP, lip),
            socket_ring(end, side, LEDGE_BOT, lip),
            socket_ring(end, side, SOCKET_BOT, leg_outer(SOCKET_BOT) - 0.020),
        ])
    knuckle = 2 * CHEEK_HALF / 3
    for i in range(3):
        start = (end * FRAME_X - CHEEK_HALF + i * knuckle, 0.0, HINGE_Z)
        turned(parts["hinge_barrel"], [(HINGE_R, 0.0004), (HINGE_R, knuckle - 0.0004)], 16, start, (1.0, 0.0, 0.0))
    return [finish_shells(f"{name}_{end_tag(end)}", bm, mat) for name, bm in parts.items()]


# --- Fasteners --------------------------------------------------------------------------------
# `parts` maps an object name to its mesh. Washers and small screws are objects of their own: each
# unwraps as two UV islands (rims lean inward by more than 30 degrees) and LOD1 can drop it whole.
# Heads and wing nuts run down through their washer, so they stay seated when it is gone.

def add_washer(parts, seat, at, axis):
    turned(parts[f"washer_{seat}"], [(0.0116, -SEAT), (0.0102, WASHER_T)], 20, at, axis)


def add_hex(bm, at, axis, height, phase):
    """Hex head of `height` above the washer that sits at `at`."""
    r, chamfer, top = HEX_AF / math.sqrt(3.0), 0.0012, WASHER_T + height
    turned(bm, [(r, -SEAT), (r, top - chamfer), (r - 1.5 * chamfer, top)], 6, at, axis, phase)


def add_through_bolt(parts, seat, head_at, nut_at, phase):
    bm = parts["through_bolts"]
    axis = (head_at - nut_at).normalized()
    nut_h = 0.0080
    add_washer(parts, f"{seat}_head", head_at, axis)
    add_hex(bm, head_at, axis, 0.0066, phase)
    add_washer(parts, f"{seat}_nut", nut_at, -axis)
    add_hex(bm, nut_at, -axis, nut_h, phase + 0.35)
    end = (head_at - nut_at).length + WASHER_T + nut_h + 0.0045
    turned(bm, [(0.0050, -0.0010), (0.0050, end - 0.0012), (0.0038, end)], 12, head_at, -axis)


def add_coach_screw(parts, seat, at, axis, phase):
    bm = parts["coach_screws"]
    add_washer(parts, seat, at, axis)
    add_hex(bm, at, axis, 0.0062, phase)
    turned(bm, [(0.0040, -0.0320), (0.0040, 0.0010)], 6, at, axis)


def add_wing_nut(parts, seat, at, axis, angle):
    """Wing nut on a washer, with the bolt end showing through the hub."""
    bm = parts["tie_bolts"]
    add_washer(parts, seat, at, axis)
    base = at + axis * WASHER_T
    turned(bm, [(0.0101, -WASHER_T - SEAT), (0.0048, 0.0085)], 12, base, axis)
    turned(bm, [(0.0042, 0.0078), (0.0026, 0.0112)], 10, base, axis)
    spoke = Matrix.Rotation(angle, 3, axis) @ axis.orthogonal().normalized()
    edge = axis.cross(spoke)
    ear = (  # radius, low, high, thickness of the lens-shaped section
        (0.0045, 0.0008, 0.0064, 0.0050), (0.0120, 0.0032, 0.0116, 0.0040),
        (0.0172, 0.0066, 0.0148, 0.0034), (0.0200, 0.0094, 0.0136, 0.0018),
    )
    for flip in (-1, 1):
        loft(bm, [
            [
                base + spoke * (flip * r) + axis * h + edge * w
                for h, w in ((lo, 0.0), ((lo + hi) / 2, -t / 2), (hi, 0.0), ((lo + hi) / 2, t / 2))
            ]
            for r, lo, hi, t in ear
        ])


def build_fasteners(end, mat):
    parts = defaultdict(bmesh.new)
    outboard = rake_normal(end)
    for i, dx in enumerate((-0.0665, 0.0665)):
        x = end * FRAME_X + dx
        add_through_bolt(
            parts, f"beam_{i}", Vector((x, -CHEEK_OUT, 0.700)), Vector((x, CHEEK_OUT, 0.700)), 0.2 + 0.5 * i)
    for tip in (-1, 1):  # peened ends of the hinge pin
        at = Vector((end * FRAME_X + tip * CHEEK_HALF, 0.0, HINGE_Z))
        turned(parts["hinge_pins"], [(0.0047, -0.0010), (0.0030, 0.0018)], 12, at, (tip, 0.0, 0.0))

    tie_face = LEG_W / 2 + TIE_T - LET_IN
    cleat_face = -LEG_W / 2 - CLEAT_T + LET_IN
    for side in (-1, 1):
        web_normal = Vector((0.0, side * math.cos(SPLAY), math.sin(SPLAY)))
        for i, z in enumerate((0.640, 0.580)):
            y = side * (leg_outer(z) + FIT + STEEL / math.cos(SPLAY))
            add_coach_screw(
                parts, f"socket_{side_tag(side)}_{i}", Vector((frame_x(end, 0.0, z), y, z)), web_normal,
                0.15 + 0.4 * i + 0.3 * side)

        z = sum(TIE_Z) / 2
        head_at = Vector((frame_x(end, tie_face, z), side * leg_mid(z), z))
        grip = (tie_face + LEG_W / 2) * math.cos(RAKE)
        turned(
            parts["tie_bolt_heads"], [(0.0120, -SEAT), (0.0100, 0.0026), (0.0062, 0.0045), (0.0022, 0.0052)],
            18, head_at, outboard,
        )
        turned(parts["tie_bolts"], [(0.0040, -grip), (0.0040, 0.0010)], 6, head_at, outboard)
        add_wing_nut(parts, f"tie_{side_tag(side)}", head_at - outboard * grip, -outboard, 0.5 + 0.9 * side)

        for i, (z, dy) in enumerate(((0.190, 0.008), (0.162, -0.006))):
            at = Vector((frame_x(end, cleat_face, z), side * (leg_mid(z) + dy), z))
            turned(parts[f"cleat_screw_{side_tag(side)}_{i}"], [(0.0056, -SEAT), (0.0038, 0.0019)], 10, at, -outboard)
    return [finish_shells(f"{name}_{end_tag(end)}", bm, mat) for name, bm in parts.items()]


# --- Materials --------------------------------------------------------------------------------

def pine(name, along, origin, pith, value=1.0, wear=0.20, runout=0.026):
    """Library pine aimed at one stick: growth rings centred on `pith`, grain along it, knots.

    `pith` is the ring centre as an across-the-grain offset from `origin`. Working in stick
    coordinates keeps the grain true on the splayed legs. `runout` is the slope of the rings
    against the stick: a little opens cathedral figure, zero keeps every line parallel to it.
    """
    mat = mat_wood(name, species="pine", finish="matte", wear=wear, grain_axis="Z", seed=0.0)
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    along = Vector(along).normalized()
    across = Vector((0.0, 1.0, 0.0)) if abs(along.x) > 0.9 else Vector((1.0, 0.0, 0.0))
    across = (across - along * across.dot(along)).normalized()
    along = (along + along.cross(across) * runout).normalized()
    to_stick = Matrix((across, along.cross(across), along))

    def vector(operation, a, b):
        node = nodes.new("ShaderNodeVectorMath")
        node.operation = operation
        for socket, value_in in zip(node.inputs, (a, b)):
            if isinstance(value_in, bpy.types.NodeSocket):
                links.new(value_in, socket)
            else:
                socket.default_value = value_in
        return node.outputs["Vector"]

    def remap(source, from_min, from_max, to_min, to_max):
        node = nodes.new("ShaderNodeMapRange")
        node.interpolation_type = "SMOOTHSTEP"
        for key, number in zip(("From Min", "From Max", "To Min", "To Max"), (from_min, from_max, to_min, to_max)):
            node.inputs[key].default_value = number
        links.new(source, node.inputs["Value"])
        return node.outputs["Result"]

    # A baked texel is about 1.6 mm: noise finer than that cannot resolve and only frays the ring edges.
    wave, pores = (next(n for n in nodes if n.type == kind) for kind in ("TEX_WAVE", "TEX_NOISE"))
    for node, settings in (
        (wave, {"Scale": 3.8, "Distortion": 5.0, "Detail": 1.0, "Detail Scale": 1.2}),
        (pores, {"Scale": 5.0, "Detail": 2.0, "Roughness": 0.5}),
    ):
        for key, number in settings.items():
            node.inputs[key].default_value = number

    # The library ring ends in a step; give it a short slope so its edge bakes clean.
    ring = nodes.new("ShaderNodeValToRGB")
    ring.color_ramp.elements[1].position = 0.84
    ring.color_ramp.elements.new(1.0).color = (0.0, 0.0, 0.0, 1.0)
    links.new(ring.outputs["Color"], wave.outputs["Fac"].links[0].to_socket)
    links.new(wave.outputs["Fac"], ring.inputs["Fac"])

    users = [link.to_socket for n in nodes if n.type == "TEX_COORD" for link in n.outputs["Object"].links]
    frame = nodes.new("ShaderNodeMapping")
    frame.inputs["Rotation"].default_value = to_stick.to_euler("XYZ")
    frame.inputs["Location"].default_value = -(to_stick @ Vector(origin)) - Vector((*pith, 0.0))
    links.new(nodes.new("ShaderNodeTexCoord").outputs["Object"], frame.inputs["Vector"])
    stick = frame.outputs["Vector"]

    # Knots: sparse cell centres that the surrounding grain bends around. Randomness 0.35 keeps
    # neighbours 0.65 apart, so a 0.32 reach never crosses a cell border and the grain stays unbroken.
    pitch = Vector((9.0, 9.0, 5.2))
    cells = nodes.new("ShaderNodeTexVoronoi")
    cells.inputs["Scale"].default_value = 1.0
    cells.inputs["Randomness"].default_value = 0.35
    scaled = vector("MULTIPLY", stick, pitch)
    links.new(scaled, cells.inputs["Vector"])
    pull = vector("MULTIPLY", vector("SUBTRACT", scaled, cells.outputs["Position"]),
                  remap(cells.outputs["Distance"], 0.32, 0.08, 0.0, 0.85))
    bent = vector("SUBTRACT", stick, vector("MULTIPLY", pull, Vector((1 / c for c in pitch))))
    grain = vector("MULTIPLY", bent, (0.70, 0.70, 0.30))
    for socket in users:
        links.new(grain, socket)

    shader = next(n for n in nodes if n.type == "BSDF_PRINCIPLED")
    knot = nodes.new("ShaderNodeMix")
    knot.data_type = "RGBA"
    links.new(remap(cells.outputs["Distance"], 0.125, 0.070, 0.0, 0.85), knot.inputs[0])
    links.new(shader.inputs["Base Color"].links[0].from_socket, knot.inputs[6])
    knot.inputs[7].default_value = (0.200, 0.088, 0.034, 1.0)
    tone = nodes.new("ShaderNodeHueSaturation")
    tone.inputs["Saturation"].default_value = 1.12
    tone.inputs["Value"].default_value = value
    links.new(knot.outputs[2], tone.inputs["Color"])
    links.new(tone.outputs["Color"], shader.inputs["Base Color"])
    return mat


def with_zinc_spangle(mat, cell=0.010):
    """Hot-dip galvanising: crystal facets that differ slightly in value and roughness."""
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    shader = next(n for n in nodes if n.type == "BSDF_PRINCIPLED")
    coord = nodes.new("ShaderNodeTexCoord")
    facets = nodes.new("ShaderNodeTexVoronoi")
    facets.inputs["Scale"].default_value = 1.0 / cell
    links.new(coord.outputs["Object"], facets.inputs["Vector"])
    channels = nodes.new("ShaderNodeSeparateColor")
    links.new(facets.outputs["Color"], channels.inputs["Color"])

    def remap(channel, low, high):
        node = nodes.new("ShaderNodeMapRange")
        node.inputs["To Min"].default_value = low
        node.inputs["To Max"].default_value = high
        links.new(channels.outputs[channel], node.inputs["Value"])
        return node.outputs["Result"]

    def splice(target, node_in, node_out):
        """Insert a node between a shader input and whatever already drives it."""
        if target.is_linked:
            links.new(target.links[0].from_socket, node_in)
        else:
            node_in.default_value = target.default_value
        links.new(node_out, target)

    tint = nodes.new("ShaderNodeHueSaturation")
    links.new(remap("Red", 0.80, 1.16), tint.inputs["Value"])
    splice(shader.inputs["Base Color"], tint.inputs["Color"], tint.outputs["Color"])
    rough = nodes.new("ShaderNodeMath")
    rough.operation, rough.use_clamp = "ADD", True
    links.new(remap("Green", -0.07, 0.07), rough.inputs[1])
    splice(shader.inputs["Roughness"], rough.inputs[0], rough.outputs[0])
    return mat


def build():
    beam_mat = pine("pine_beam", (1, 0, 0), (0.0, 0.0, BEAM_BOT + BEAM_H / 2), (0.014, -0.082), 1.02, 0.26)
    cross_mat = pine("pine_crosspiece", (0, 1, 0), (0.0, 0.0, 0.290), (0.020, 0.330), 0.93, 0.18)
    slat_mat = pine("pine_slat", (1, 0, 0), (0.0, 0.0, CLEAT_Z[1]), (0.030, -0.105), 0.98)
    # Legs are sawn with the pith beside the wide face, so it shows straight lines like the beam sides.
    piths = {(-1, -1): (0.094, 0.012), (-1, 1): (0.100, -0.022), (1, -1): (-0.112, 0.018), (1, 1): (-0.114, 0.022)}
    zinc_mat = with_zinc_spangle(mat_metal(
        "galvanised_steel", kind="brushed_steel", color=(0.56, 0.59, 0.61),
        roughness=0.46, wear=0.10, seed=5.0,
    ))
    bolt_mat = mat_metal(
        "plated_fasteners", kind="brushed_steel", color=(0.40, 0.41, 0.42),
        roughness=0.33, wear=0.12, seed=9.0,
    )

    beam, legs, hardware = build_beam(beam_mat), [], []
    for end in (-1, 1):
        tag = end_tag(end)
        for side in (-1, 1):
            along = (-end * math.tan(RAKE), -side * math.tan(SPLAY), 1.0)
            middle = (frame_x(end, 0.0, 0.36), side * leg_mid(0.36), 0.36)
            value = 1.0 + 0.03 * end * side
            grain = pine(leg_name(end, side), along, middle, piths[end, side], value, 0.22, runout=0.0)
            legs.append(build_leg(end, side, grain))
        hardware += build_saddle(end, zinc_mat)
        hardware.append(build_crosspiece(
            f"tie_gusset_{tag}", end, TIE_Z, LEG_W / 2 - LET_IN, LEG_W / 2 - LET_IN + TIE_T, cross_mat))
        hardware.append(build_crosspiece(
            f"shelf_cleat_{tag}", end, CLEAT_Z, -LEG_W / 2 + LET_IN - CLEAT_T, -LEG_W / 2 + LET_IN, cross_mat))
        hardware += build_fasteners(end, bolt_mat)
    shelf = build_shelf(slat_mat, cross_mat, bolt_mat)

    objects = [beam, *legs, *hardware, *shelf]
    for obj in objects:
        tris = sum(len(face.vertices) - 2 for face in obj.data.polygons)
        if tris >= LOD1_DECIMATE_TRIS:
            raise RuntimeError(f"{obj.name}: {tris} tris, LOD1 decimates from {LOD1_DECIMATE_TRIS}")

    slats = [obj for obj in shelf if obj.name.startswith("shelf_slat")]
    boxes = [get_world_bbox(group) for group in ([beam], slats, *([leg] for leg in legs))]
    return {
        "objects": objects,
        "glass_objects": [],
        "collider_boxes": [((low + high) / 2, high - low) for low, high in boxes],
    }
