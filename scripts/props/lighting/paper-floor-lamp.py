"""Wood-Lattice Washi Floor Lamp - original procedural CC0 1.0 prop (metres, front = -Y).

How the lamp goes together, bottom to top:
  pads -> stepped dark-ash plinth, bored for the flex -> cedar stiles tenoned into it
  -> two frame rings of cogged-lap rails threaded on the stiles -> paired crossbars and
  thin uprights let into the frame -> washi cylinder standing on a carrier cross
  -> hollow brass post, lampholder and bulb on the lamp axis.
The braided flex runs holder -> post -> plinth bore -> grommet -> foot switch -> plug.
"""

import math
import sys
from pathlib import Path

import bmesh
import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from pipeline.craft_lib import (  # noqa: E402
    boolean_cut,
    clean_mesh,
    make_beveled_box,
    make_lathe,
    make_mortise_member,
    make_swept_tube,
    new_mesh_object,
    unwrap_prop_uvs,
)
from pipeline.pbr_materials import (  # noqa: E402
    mat_emissive,
    mat_fabric,
    mat_metal,
    mat_plastic,
    mat_rubber,
    mat_wood,
)

# The flex lies behind the plinth, so the lamp axis sits forward of the footprint centre.
AXIS_Y = -0.0415

STILE = 0.112  # stile centre-line, measured from the lamp axis
FIELD_Z = 0.048  # top of the plinth's raised field
RINGS_Z = (0.103, 1.149)  # centre height of the side (Y) rails in each ring
COG = 0.008  # front/back (X) rails ride this far up the side rails
PAIRS_Z = (0.326, 0.530, 0.734, 0.938)  # crossbars come in close-set pairs (fukiyose)
SHADE_Z = (0.1085, 1.152)
HEM = 0.009  # bamboo hoop height at both ends of the shade
BULB_Z = 0.775
FLEX_Z = 0.0222  # height of the bore and grommet
FLEX_R = 0.0032
FLOOR = FLEX_R + 0.0001  # flex centre-line when it lies on the ground
SWITCH_X, LANE_Y = -0.050, 0.204  # foot switch and plug share this lane
PLUG_Z = 0.0100

RING_PITCH = 0.003  # growth rings; each one spans three to four texels in the packed atlas
# Ring centres. The frame's is mirrored about FRAME_MID, which puts it 30 mm inside all eight corners.
FRAME_MID = (0, AXIS_Y, (sum(RINGS_Z) + COG) / 2)
FRAME_PITH = (STILE - 0.030, STILE - 0.030, (RINGS_Z[1] - RINGS_Z[0]) / 2 - 0.030)
PLINTH_PITH = (0, AXIS_Y - 0.300, -0.250)

CORNERS = ((-1, -1), (1, -1), (1, 1), (-1, 1))
SIDES = ((0, -1, 0), (1, 0, 0), (0, 1, 0), (-1, 0, 0))

PROP_META = {
    "id": "paper-floor-lamp",
    "name_ja": "格子木枠・和紙フロアランプ",
    "name_en": "Wood-Lattice Washi Floor Lamp",
    "category": "lighting",
    "budget_tier": "medium",
    "tex_res": 2048,
    "tags": [
        "照明", "フロアランプ", "和紙", "行灯", "格子", "和室", "和モダン", "木製", "杉", "真鍮", "間接照明",
        "floor lamp", "standing lamp", "washi", "paper lamp", "andon", "lattice", "japanese", "cedar", "brass",
        "lighting",
    ],
    "description_ja": (
        "杉の格子枠に和紙の筒形シェードを収めた、高さ118cmの行灯風フロアランプ。"
        "四隅の柱は濃色アッシュの台座にほぞ差しし、上下の枠は井桁に組んでいます。"
        "内部の真鍮ソケットから、布巻きコード、フットスイッチ、プラグまで作り込みました。"
    ),
    "description_en": (
        "A 118 cm andon-style floor lamp with a warm washi paper cylinder inside a cedar lattice frame. "
        "The corner stiles are tenoned into a dark ash plinth and the frame rings cross in cogged lap joints. "
        "A braided cord runs from the brass socket through a rear grommet to a foot switch and plug."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("ring_crossing_and_crossbars", (-0.095, AXIS_Y - 0.112, 1.130), (-0.22, -0.34, 0.17)),
        ("plinth_tenon_pad_contact", (0.085, AXIS_Y - 0.110, 0.060), (0.20, -0.36, 0.09)),
        ("grommet_switch_plug", (0.0, AXIS_Y + 0.180, 0.014), (0.14, 0.30, 0.21)),
        ("bulb_and_socket_from_above", (0.0, AXIS_Y, 0.80), (0.05, -0.13, 0.85)),
    ],
    "cross_sections": [
        ("axis_socket_post_bore", "X", 0.0),
        ("top_ring_joinery", "Z", 1.1495),
    ],
}


# --- geometry helpers -------------------------------------------------------


def _rounded_rect(half_u, half_v, radius, facets):
    """Counter-clockwise outline with `facets` per corner; keep radius below both halves."""
    outline = []
    for quarter, (su, sv) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        for step in range(facets + 1):
            angle = math.radians(90 * (quarter + step / facets))
            outline.append((
                su * (half_u - radius) + radius * math.cos(angle),
                sv * (half_v - radius) + radius * math.sin(angle),
            ))
    return outline


def _arc(center, radius, start_deg, end_deg, steps):
    angles = [math.radians(start_deg + (end_deg - start_deg) * i / steps) for i in range(steps + 1)]
    return [(center[0] + radius * math.cos(a), center[1] + radius * math.sin(a)) for a in angles]


def _loft(name, loops, mat):
    """Skin matching vertex loops into one closed solid."""
    bm = bmesh.new()
    rings = [[bm.verts.new(point) for point in loop] for loop in loops]
    for near, far in zip(rings, rings[1:]):
        for i in range(len(near)):
            bm.faces.new((near[i - 1], near[i], far[i], far[i - 1]))
    bm.faces.new(rings[0])
    bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return new_mesh_object(name, bm, mat=mat)


def _bar(name, start, end, out, width, inner, outer, mat, chamfer=0.0012):
    """Straight stick with its two outward arrises planed off; inner/outer are offsets along `out`."""
    start, end, out = Vector(start), Vector(end), Vector(out)
    across = (end - start).normalized().cross(out)
    half = width / 2
    section = (
        (inner, -half), (outer - chamfer, -half), (outer, chamfer - half),
        (outer, half - chamfer), (outer - chamfer, half), (inner, half),
    )
    return _loft(name, [[base + out * d + across * w for d, w in section] for base in (start, end)], mat)


def _collar(name, profile, segments, mat, **placement):
    """Lathe a closed (r, z) outline: a ring or sleeve with real wall thickness."""
    return make_lathe(name, [*profile, profile[0]], segments=segments, mat=mat, **placement)


# --- materials --------------------------------------------------------------


def _rift_sawn(wood, grain_axis, pith, mirror=None):
    """Redraw mat_wood's figure as fine growth rings around a pith that runs along the grain axis.

    With the pith set diagonally off the stock, every long face shows straight lines and the ends
    show arcs. `mirror` folds the coordinates about that point, so one pith serves every corner.
    """
    nodes, links = wood.node_tree.nodes, wood.node_tree.links
    rings = next(node for node in nodes if node.type == "TEX_WAVE")
    fibres = next(node for node in nodes if node.type == "TEX_NOISE")
    ring_map, fibre_map = (texture.inputs["Vector"].links[0].from_node for texture in (rings, fibres))

    for mapping, lengthwise in ((ring_map, 0.04), (fibre_map, 0.02)):
        mapping.inputs["Scale"].default_value = [lengthwise if axis == grain_axis else 1.0 for axis in "XYZ"]
    ring_map.inputs["Location"].default_value = [-offset for offset in pith]
    if mirror is not None:
        from_mid, folded = nodes.new("ShaderNodeVectorMath"), nodes.new("ShaderNodeVectorMath")
        from_mid.operation, folded.operation = "SUBTRACT", "ABSOLUTE"
        from_mid.inputs[1].default_value = mirror
        links.new(ring_map.inputs["Vector"].links[0].from_socket, from_mid.inputs[0])
        links.new(from_mid.outputs[0], folded.inputs[0])
        links.new(folded.outputs[0], ring_map.inputs["Vector"])

    rings.wave_profile = "SIN"  # the default saw-tooth has a hard edge that bakes into stair-steps
    rings.inputs["Scale"].default_value = math.pi / 10 / RING_PITCH  # the node draws a ring every pi/10 units
    rings.inputs["Distortion"].default_value = 7.0
    rings.inputs["Detail"].default_value = 2.0
    rings.inputs["Detail Scale"].default_value = 0.7
    latewood = rings.outputs["Fac"].links[0].to_node
    latewood.inputs["From Min"].default_value, latewood.inputs["From Max"].default_value = 0.0, 0.55
    fibres.inputs["Scale"].default_value = 700.0  # fibres about 1.4 mm across and 70 mm long
    fibres.inputs["Detail"].default_value = 0.0
    return wood


def _backlight(washi):
    """Add bamboo-rib shadows and a bulb-centred glow, keyed to world height."""
    nodes, links = washi.node_tree.nodes, washi.node_tree.links
    bsdf = next(node for node in nodes if node.type == "BSDF_PRINCIPLED")
    paper = bsdf.inputs["Base Color"].links[0].from_socket
    height = nodes.new("ShaderNodeSeparateXYZ")
    links.new(nodes.new("ShaderNodeNewGeometry").outputs["Position"], height.inputs[0])

    def by_distance(origin, half_pitch, distance, value):
        """Ramp `value` over the distance to `origin`, mirrored every half_pitch."""
        offset = nodes.new("ShaderNodeMath")
        offset.operation = "SUBTRACT"
        offset.inputs[1].default_value = origin
        links.new(height.outputs["Z"], offset.inputs[0])
        folded = nodes.new("ShaderNodeMath")
        folded.operation = "PINGPONG"
        folded.inputs[1].default_value = half_pitch
        links.new(offset.outputs[0], folded.inputs[0])
        ramp = nodes.new("ShaderNodeMapRange")
        ramp.interpolation_type = "SMOOTHSTEP"
        ramp.inputs["From Min"].default_value, ramp.inputs["From Max"].default_value = distance
        ramp.inputs["To Min"].default_value, ramp.inputs["To Max"].default_value = value
        links.new(folded.outputs[0], ramp.inputs["Value"])
        return ramp.outputs["Result"]

    def times(source, factor):
        product = nodes.new("ShaderNodeVectorMath")
        product.operation = "MULTIPLY"
        links.new(source, product.inputs[0])
        if isinstance(factor, tuple):
            product.inputs[1].default_value = factor
        else:
            links.new(factor, product.inputs[1])
        return product.outputs[0]

    # Ribs sit at thirds of the crossbar pitch, so every third one hides behind a pair.
    ribbed = times(paper, by_distance(PAIRS_Z[0], 0.034, (0.0008, 0.0028), (0.62, 1.0)))
    links.new(ribbed, bsdf.inputs["Base Color"])
    links.new(times(ribbed, (1.0, 0.72, 0.40)), bsdf.inputs["Emission Color"])
    links.new(by_distance(BULB_Z, 2.0, (0.04, 0.68), (0.95, 0.38)), bsdf.inputs["Emission Strength"])
    return washi


# --- assemblies (all coordinates relative to the lamp axis) -----------------


def _base(ash, rubber):
    steps = (
        (0.1365, 0.0070), (0.1400, 0.0105), (0.1400, 0.0340), (0.1388, 0.0372),
        (0.1355, 0.0390), (0.1290, 0.0390), (0.1290, 0.0462), (0.1272, FIELD_Z),
    )
    plinth = _loft(
        "Plinth",
        [[(x, y, z) for x, y in _rounded_rect(half, half, half - 0.126, 3)] for half, z in steps],
        ash,
    )
    # Real bores: in from the back for the flex, down from the top for the post.
    for name, radius, length, center, rotation in (
        ("FlexBore", 0.0062, 0.165, (0, -0.005, FLEX_Z), (-math.pi / 2, 0, 0)),
        ("PostBore", 0.0080, 0.050, (0, 0, 0.0170), (0, 0, 0)),
    ):
        cutter = make_lathe(
            name, [(radius, 0), (radius, length)], segments=12, center=center, rotation=rotation,
            close_bottom=True, close_top=True,
        )
        boolean_cut(plinth, cutter)
    pads = [
        make_lathe(
            f"Pad_{i}", [(0.0115, 0), (0.0135, 0.002), (0.0135, 0.010)], segments=10,
            center=(sx * STILE, sy * STILE, 0), close_bottom=True, close_top=True, mat=rubber,
        )
        for i, (sx, sy) in enumerate(CORNERS)
    ]
    return [plinth, *pads]


def _frame(cedar):
    parts = [
        make_mortise_member(
            f"Stile_{i}", (sx * STILE, sy * STILE, FIELD_Z - 0.0005), (sx * STILE, sy * STILE, 1.180),
            0.016, 0.016, tenon_start=0.012, bevel=0.0018, up_hint=(0, 1, 0), mat=cedar["Z"],
        )
        for i, (sx, sy) in enumerate(CORNERS)
    ]
    for ring, z in enumerate(RINGS_Z):
        for side in (-1, 1):
            parts.append(make_beveled_box(
                f"SideRail_{ring}_{side}", (0.020, 0.268, 0.022), center=(side * STILE, 0, z),
                bevel=0.0018, segments=1, mat=cedar["Y"],
            ))
            parts.append(make_beveled_box(
                f"FaceRail_{ring}_{side}", (0.268, 0.020, 0.022), center=(0, side * STILE, z + COG),
                bevel=0.0018, segments=1, mat=cedar["X"],
            ))
    return parts


def _lattice(cedar):
    parts = []
    for side, normal in enumerate(SIDES):
        out = Vector(normal)
        run = Vector((-out.y, out.x, 0))
        up = Vector((0, 0, 1))
        on_face_rail = out.x == 0
        for pair, pair_z in enumerate(PAIRS_Z):
            for z in (pair_z - 0.011, pair_z + 0.011):
                parts.append(_bar(
                    f"Crossbar_{side}_{pair}_{z:.3f}", run * -0.108 + up * z, run * 0.108 + up * z, out,
                    0.008, 0.1085, 0.1175, cedar["X" if on_face_rail else "Y"],
                ))
        lift = COG if on_face_rail else 0
        for u in (-0.036, 0.036):
            parts.append(_bar(
                f"Upright_{side}_{u:.3f}",
                run * u + up * (RINGS_Z[0] + lift + 0.005), run * u + up * (RINGS_Z[1] + lift - 0.005), out,
                0.005, 0.1105, 0.1160, cedar["Z"], chamfer=0.0008,
            ))
    return parts


def _shade(washi, bamboo, cedar, brass):
    low, high = SHADE_Z
    shade = _collar("WashiShade", [
        (0.0926, low), (0.0950, low), (0.0950, low + HEM), (0.0940, low + HEM + 0.001),
        (0.0940, high - HEM - 0.001), (0.0950, high - HEM), (0.0950, high), (0.0926, high),
    ], 32, washi)
    shade.data.materials.append(bamboo)
    for face in shade.data.polygons:
        if not low + HEM < face.center.z < high - HEM:
            face.material_index = 1
    # The hoop stands in shallow notches on a half-lapped cross let into the bottom ring.
    carrier = [
        _bar("Carrier_X", (-0.106, 0, 0), (0.106, 0, 0), (0, 0, 1), 0.020, 0.0990, 0.1090, cedar["X"]),
        _bar("Carrier_Y", (0, -0.106, 0), (0, 0.106, 0), (0, 0, 1), 0.020, 0.1010, 0.1110, cedar["Y"]),
    ]
    # Brass pins from the top rails keep the upper hoop centred.
    pins = [
        make_swept_tube(
            f"ShadePin_{i}", [Vector(out) * r + Vector((0, 0, RINGS_Z[1])) for r in (0.0915, 0.1070)],
            [0.002, 0.002], ring_segs=6, mat=brass,
        )
        for i, out in enumerate(SIDES)
    ]
    return [shade, *carrier, *pins]


def _socket_assembly(brass, bulb_glow):
    return [
        _collar("Post", [(0.0060, 0.030), (0.0075, 0.030), (0.0075, 0.664), (0.0060, 0.664)], 10, brass),
        _collar("PostFlange", [
            (0.0070, 0.0472), (0.0240, 0.0472), (0.0240, 0.0502), (0.0125, 0.0540), (0.0070, 0.0600),
        ], 16, brass),
        _collar("Socket", [
            (0.0068, 0.654), (0.0118, 0.654), (0.0125, 0.666), (0.0190, 0.676), (0.0190, 0.711),
            (0.0208, 0.713), (0.0208, 0.718), (0.0162, 0.718), (0.0162, 0.692), (0.0068, 0.692),
        ], 14, brass),
        make_lathe("Bulb", [
            (0.0150, 0.6915), (0.0150, 0.7220), (0.0190, 0.7360), (0.0278, 0.7560),
            (0.0300, 0.7750), (0.0262, 0.7950), (0.0130, 0.8080),
        ], segments=14, close_bottom=True, close_top=True, mat=bulb_glow),
    ]


def _flex(braid, rubber, plastic, brass):
    # Down the post, round the bore elbow and out through the grommet ...
    lamp_run = [
        (0, 0, 0.692), (0, 0, 0.042), (0, 0.0003, 0.0305), (0, 0.0030, 0.0243),
        (0, 0.0095, FLEX_Z), (0, 0.140, FLEX_Z),
    ]
    # ... sagging to the floor while it turns, doubling back, then climbing into the switch.
    sag = [*_arc((-0.018, 0.152), 0.018, 0, 90, 5), (-0.030, 0.170), (-0.043, 0.170), (-0.056, 0.170)]
    for i, (x, y) in enumerate(sag):
        t = i / (len(sag) - 1)
        lamp_run.append((x, y, FLEX_Z + (FLOOR - FLEX_Z) * t * t * (3 - 2 * t)))
    lamp_run += [(x, y, FLOOR) for x, y in _arc((-0.1195, 0.187), 0.017, -90, -270, 8)]
    lamp_run += [(-0.108, LANE_Y, 0.0043), (-0.098, LANE_Y, 0.0065), (-0.089, LANE_Y, 0.0075), (-0.070, LANE_Y, 0.0075)]
    plug_run = [
        (-0.030, LANE_Y, 0.0075), (-0.009, LANE_Y, 0.0074), (0.001, 0.2044, 0.0058), (0.012, 0.2060, 0.0040),
        (0.024, 0.2082, FLOOR), (0.037, 0.2092, FLOOR), (0.050, 0.2080, 0.0037), (0.062, 0.2056, 0.0058),
        (0.072, 0.2043, 0.0084), (0.080, LANE_Y, 0.0098), (0.096, LANE_Y, PLUG_Z),
    ]

    def sleeve(name, points, radii):
        return make_swept_tube(name, points, radii, ring_segs=8, mat=rubber)

    parts = [
        make_swept_tube("Flex_Lamp", lamp_run, [FLEX_R] * len(lamp_run), ring_segs=8, mat=braid),
        make_swept_tube("Flex_Plug", plug_run, [FLEX_R] * len(plug_run), ring_segs=8, mat=braid),
        _collar("Grommet", [
            (0.0044, -0.003), (0.0096, -0.003), (0.0096, 0.0010), (0.0084, 0.0024), (0.0056, 0.0024), (0.0044, 0.0010),
        ], 12, brass, center=(0, 0.140, FLEX_Z), rotation=(-math.pi / 2, 0, 0)),
        sleeve("GrommetBoot", [(0, y, FLEX_Z) for y in (0.131, 0.143, 0.154)], [0.0047, 0.0047, 0.0039]),
        _loft("SwitchBody", [
            [(SWITCH_X + x, LANE_Y + y, z) for x, y in _rounded_rect(hx, hy, hy * 0.92, 3)]
            for hx, hy, z in (
                (0.0290, 0.0170, 0.0000), (0.0310, 0.0190, 0.0022), (0.0310, 0.0190, 0.0095),
                (0.0288, 0.0168, 0.0140), (0.0235, 0.0120, 0.0165),
            )
        ], plastic),
        make_lathe(
            "SwitchButton", [(0.0112, 0.0150), (0.0112, 0.0182), (0.0096, 0.0202), (0.0050, 0.0210)], segments=16,
            center=(SWITCH_X, LANE_Y, 0), close_bottom=True, close_top=True, mat=brass,
        ),
        _loft("PlugBody", [
            [(x, LANE_Y + y, PLUG_Z + z) for y, z in _rounded_rect(hy, hz, radius, 2)]
            for x, hy, hz, radius in (
                (0.0900, 0.0075, 0.0068, 0.0045), (0.0945, 0.0108, 0.0090, 0.0050), (0.1110, 0.0125, 0.0100, 0.0050),
                (0.1180, 0.0125, 0.0100, 0.0050), (0.1195, 0.0113, 0.0088, 0.0040),
            )
        ], plastic),
        sleeve("PlugBoot", [(x, LANE_Y, PLUG_Z) for x in (0.079, 0.086, 0.094)], [0.0040, 0.0050, 0.0056]),
    ]
    for end in (-1, 1):
        parts.append(sleeve(
            f"SwitchBoot_{end}", [(SWITCH_X + end * reach, LANE_Y, 0.0075) for reach in (0.027, 0.034, 0.0415)],
            [0.0058, 0.0056, 0.0041],
        ))
        blade_y = LANE_Y + end * 0.00635
        parts.append(_loft(f"PlugBlade_{end}", [
            [(x, blade_y + su * half_t, PLUG_Z + sv * half_h) for su, sv in CORNERS]
            for x, half_t, half_h in ((0.116, 0.00075, 0.00315), (0.135, 0.00075, 0.00315), (0.137, 0.0004, 0.0024))
        ], brass))
    return parts


def _lay_out_uvs(parts, timber):
    """Pack the texture UVs here, giving the timber most of the atlas.

    The pipeline's unwrap widens its gutters with the island count, and with this many thin sticks
    the gutters cover more of the texture than the wood does.
    """
    for part in parts:
        clean_mesh(part)  # split n-gons first: faces created later would miss this layout
    unwrap_prop_uvs(parts)
    for part in parts:
        uvs = part.data.uv_layers["UVMap"].uv
        for face in part.data.polygons:
            unseen = face.center.z < 0.0071  # underside of the plinth
            if unseen or part.data.materials[face.material_index] not in timber:
                for loop in face.loop_indices:
                    uvs[loop].vector *= 0.5

    bpy.context.scene.tool_settings.use_uv_select_sync = True  # pack whatever the mesh has selected
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    if bpy.ops.uv.pack_islands(margin=0.002, rotate=True) != {"FINISHED"}:
        raise RuntimeError("paper-floor-lamp: UV packing failed")
    # The pipeline unwraps visible faces only, so hidden ones keep this layout.
    bpy.ops.mesh.hide()
    bpy.ops.object.mode_set(mode="OBJECT")


def build() -> dict:
    cedar = {
        axis: _rift_sawn(
            mat_wood(f"Cedar_{axis}", species="cedar", finish="satin", wear=0.10, grain_axis=axis, seed=seed),
            axis, FRAME_PITH, mirror=FRAME_MID,
        )
        for axis, seed in (("X", 1.0), ("Y", 2.0), ("Z", 3.0))
    }
    ash = _rift_sawn(
        mat_wood(
            "DarkAsh", species="ash", finish="satin", wear=0.12, grain_axis="X",
            color_override=((0.080, 0.051, 0.035), (0.034, 0.021, 0.014)), seed=4.0,
        ),
        "X", PLINTH_PITH,
    )
    bamboo = mat_wood("BambooHoop", species="bamboo", finish="satin", wear=0.06, grain_axis="X", seed=5.0)
    washi = _backlight(mat_fabric("Washi", color=(0.90, 0.82, 0.66), weave="washi", seed=6.0))
    brass = mat_metal("Brass", kind="aged_brass", wear=0.12, seed=7.0)
    braid = mat_fabric("BraidedFlex", color=(0.17, 0.105, 0.065), weave="knit", seed=8.0)
    plastic = mat_plastic("SwitchPlastic", color=(0.050, 0.038, 0.032), roughness=0.42, seed=9.0)
    rubber = mat_rubber("Rubber", seed=10.0)
    bulb_glow = mat_emissive("BulbGlow", color=(1.0, 0.80, 0.50), strength=3.5)

    parts = [
        *_base(ash, rubber),
        *_frame(cedar),
        *_lattice(cedar),
        *_shade(washi, bamboo, cedar, brass),
        *_socket_assembly(brass, bulb_glow),
        *_flex(braid, rubber, plastic, brass),
    ]
    for part in parts:
        part.location.y += AXIS_Y
    _lay_out_uvs(parts, timber=(ash, *cedar.values()))
    return {"objects": parts, "glass_objects": []}
