"""Brass wall sconce: turned backplate, gooseneck arm, knurled gallery gripping a ribbed milk-glass globe."""

import math

import bmesh
from mathutils import Matrix, Vector

from pipeline.craft_lib import apply_smooth_by_angle, boolean_cut, make_swept_tube, new_mesh_object
from pipeline.pbr_materials import _add_obj_coord, _mix_color, mat_ceramic, mat_emissive, mat_metal

PROP_META = {
    "id": "wall-sconce-brass",
    "name_ja": "ミルクガラス真鍮ウォールブラケットライト",
    "name_en": "Brass Milk-Glass Wall Sconce",
    "category": "lighting",
    "budget_tier": "medium",
    "tex_res": 2048,
    "tags": [
        "照明", "ウォールライト", "ブラケットライト", "壁掛け", "真鍮", "ミルクガラス", "レトロ",
        "lighting", "wall sconce", "wall lamp", "wall mounted", "brass", "milk glass", "gooseneck",
    ],
    "description_ja": (
        "挽き物の丸い真鍮プレートから、グースネックのアームが弧を描いて伸びる壁付けライトです。"
        "ローレット入りの真鍮ホルダーが、縦リブの入った乳白ガラスのグローブを3本のつまみネジで留めています。"
        "グローブはやわらかな暖色に光ります。"
    ),
    "description_en": (
        "A wall sconce with a turned round brass backplate, two slotted mounting screws and a gooseneck arm rising from "
        "a cast hub collar. A knurled brass gallery grips the ribbed milk-glass globe with three thumbscrews, and the "
        "globe gives off a soft warm glow."
    ),
    "collider_mode": "convex",
    "wall_mounted": True,
    "closeup_targets": [
        ("gallery-thumbscrews-gripping-globe", (0.0, -0.035, 0.164), (0.10, -0.20, 0.06)),
        ("hub-collar-and-slotted-screws", (0.0, 0.090, 0.190), (0.17, -0.17, 0.07)),
        ("backplate-flush-wall-contact", (0.050, 0.104, 0.190), (0.20, -0.06, 0.09)),
        ("ribbed-milk-glass-globe", (0.0, -0.080, 0.085), (0.10, -0.24, 0.05)),
    ],
    "cross_sections": [
        ("arm-gallery-and-globe-wall", "X", 0.0008),
        ("lampholder-and-globe-neck", "Y", -0.0342),
    ],
}

WALL_Y = 0.110
PLATE_Z = 0.190
LAMP_Y = -0.035
SCREW_Z = 0.1582
RIBS = 18
GLOBE_R = 0.0750
GLOBE_Z = 0.0735


def _revolve(name, chain, mat, segs, *, wave=None, frame=None, smooth=38.0):
    """Revolve (r, z[, columns]) points pole to pole into one watertight shell.

    wave(r, z, column, columns) returns the displaced (r, z), which models ribs and lobes as real relief.
    """
    bm = bmesh.new()
    rings = []
    for r, z, *columns in chain:
        count = 1 if r == 0 else (columns[0] if columns else segs)
        ring = []
        for j in range(count):
            a = math.tau * j / count
            rr, zz = wave(r, z, j, count) if wave else (r, z)
            ring.append(bm.verts.new((rr * math.cos(a), rr * math.sin(a), zz)))
        rings.append(ring)
    for low, high in zip(rings, rings[1:]):
        m = max(len(low), len(high))

        def pick(ring, k):
            return ring[(2 * k * len(ring) + m) // (2 * m) % len(ring)]

        for j in range(m):
            corners = dict.fromkeys((pick(low, j), pick(low, j + 1), pick(high, j + 1), pick(high, j)))
            bm.faces.new(list(corners))
    # Flat caps become n-gons: same shape, two triangles cheaper each.
    flat = [v for v in bm.verts if not (v.co.x or v.co.y) and all(e.other_vert(v).co.z == v.co.z for e in v.link_edges)]
    bmesh.ops.dissolve_verts(bm, verts=flat)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if frame is not None:
        bm.transform(frame)
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth)


def _slotted_screw(name, x, mat):
    """Domed screw head seated in the backplate, with a real vertical driver slot."""
    frame = Matrix.Translation((x, WALL_Y, PLATE_Z)) @ Matrix.Rotation(math.pi / 2, 4, "X")
    head = _revolve(name, [(0, 0.0050), (0.0054, 0.0050), (0.0054, 0.0090), (0.0036, 0.0106), (0, 0.0111)],
                    mat, 14, frame=frame)
    bm = bmesh.new()
    size = Matrix.Diagonal((0.0015, 0.0140, 0.0080, 1.0))
    bmesh.ops.create_cube(bm, size=1.0, matrix=frame @ Matrix.Translation((0, 0, 0.0124)) @ size)
    boolean_cut(head, new_mesh_object(f"{name}_slot", bm, mat=mat))
    # The cut keeps the uncut head's normals, which bends the slot; rebuild them with sharp slot edges.
    apply_smooth_by_angle(head, angle_deg=30.0)
    return head


def _knurled_half_ring(name, start, mat, frame):
    """Half of a 48-tooth V-cut ring with flat ends, let into the gallery cup.

    Halves stay below generate_lod1's 320-triangle decimation limit, so LOD1 keeps every tooth.
    """
    bm = bmesh.new()

    def arc(count, z, crest, groove):
        verts = []
        for j in range(count + 1):
            a, r = start + math.pi * j / count, crest if j % 2 else groove
            verts.append(bm.verts.new((r * math.cos(a), r * math.sin(a), z)))
        return verts

    inner_low, inner_top = (arc(6, z, 0.0350, 0.0350) for z in (0.1652, 0.1752))
    teeth_low, teeth_top = (arc(48, z, 0.0390, 0.0370) for z in (0.1652, 0.1752))
    for low, top in ((inner_low, inner_top), (teeth_low, teeth_top)):
        for j in range(len(low) - 1):
            bm.faces.new((low[j], low[j + 1], top[j + 1], top[j]))
    for inner, teeth in ((inner_low, teeth_low), (inner_top, teeth_top)):
        bm.faces.new(inner + teeth[::-1])
    for end in (0, -1):
        bm.faces.new((inner_low[end], teeth_low[end], teeth_top[end], inner_top[end]))
    bm.transform(frame)
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=30.0)


def _milk_glass():
    """Opal glass lit from inside: the glow peaks at bulb height and fades to the neck and into the rib grooves."""
    mat = mat_emissive("sconce_milk_glass", strength=1.0)
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")

    def calc(operation, *values):
        node = nt.nodes.new("ShaderNodeMath")
        node.operation = operation
        for socket, value in zip(node.inputs, values):
            if isinstance(value, float):
                socket.default_value = value
            else:
                nt.links.new(value, socket)
        return node.outputs["Value"]

    axes = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(_add_obj_coord(nt), axes.inputs["Vector"])
    angle = calc("ARCTAN2", calc("SUBTRACT", axes.outputs["Y"], LAMP_Y), axes.outputs["X"])
    ripple = calc("COSINE", calc("MULTIPLY", angle, float(RIBS)))
    groove = calc("POWER", calc("MULTIPLY_ADD", ripple, 0.5, 0.5), 3.0)

    # The baked material doubles the emission map, so these stops are half the final radiance.
    glow = nt.nodes.new("ShaderNodeValToRGB")
    glow.color_ramp.interpolation = "EASE"
    glow.color_ramp.elements.new(0.52)
    stops = ((0.0, (0.18, 0.125, 0.066)), (0.52, (0.42, 0.31, 0.175)), (0.87, (0.05, 0.030, 0.014)))
    for element, (position, color) in zip(glow.color_ramp.elements, stops):
        element.position = position
        element.color = (*color, 1.0)
    nt.links.new(calc("DIVIDE", axes.outputs["Z"], 0.150), glow.inputs["Fac"])

    nt.links.new(_mix_color(nt, groove, glow.outputs["Color"], (0.40, 0.32, 0.22), "MULTIPLY"),
                 bsdf.inputs["Emission Color"])
    nt.links.new(_mix_color(nt, groove, (0.80, 0.78, 0.73), (0.58, 0.53, 0.45)), bsdf.inputs["Base Color"])
    # Lustre coat: the baked shader has no coat or specular input, and a bare 4 % dielectric shows no highlight.
    bsdf.inputs["Metallic"].default_value = 0.30
    bsdf.inputs["Roughness"].default_value = 0.18
    return mat


def build() -> dict:
    brass = mat_metal("sconce_brass", kind="brass", wear=0.12, seed=1.0)
    aged = mat_metal("sconce_aged_brass", kind="aged_brass", wear=0.18, seed=2.0)
    milk = _milk_glass()
    lamp = mat_emissive("sconce_bulb", color=(1.0, 0.76, 0.46), strength=3.0)
    ceramic = mat_ceramic("sconce_lampholder", color=(0.84, 0.82, 0.77), glaze="porcelain", seed=3.0)

    wall = Matrix.Translation((0, WALL_Y, PLATE_Z)) @ Matrix.Rotation(math.pi / 2, 4, "X")
    drop = Matrix.Translation((0, LAMP_Y, 0))

    # Gooseneck centreline in (y, z): out of the hub, quarter bend up, half circle over, down into the gallery.
    step = math.radians(90 / 7)
    neck = [(0.0880, PLATE_Z), (0.0670, PLATE_Z)]
    neck += [(0.0670 - 0.0250 * math.sin(k * step), 0.2150 - 0.0250 * math.cos(k * step)) for k in range(1, 8)]
    neck += [(0.0035 + 0.0385 * math.cos(k * step), 0.2550 + 0.0385 * math.sin(k * step)) for k in range(15)]
    neck += [(LAMP_Y, 0.1910)]

    # Globe: ribbed outside, smooth inside, lip trapped above the thumbscrews.
    globe = [(0, 0), (0.0130, 0.0011)]
    for k in range(15):
        a = math.radians(20 + 131 * k / 14)
        globe.append((GLOBE_R * math.sin(a), GLOBE_Z * (1 - math.cos(a)), 3 * RIBS))
    globe += [(0.0322, 0.1446), (0.0300, 0.1612, 12), (0.0326, 0.1622, 12), (0.0326, 0.1692, 12),
              (0.0270, 0.1692, 12), (0.0270, 0.1370, 12)]
    globe += [(0.0690 * math.sin(a), GLOBE_Z - 0.0690 * math.cos(a), 12)
              for a in map(math.radians, (135, 112, 90, 67, 45, 22))]
    globe += [(0, 0.0045)]

    def ribs(r, z, j, count):
        """Press every third column in along the sphere normal, so the ribs keep their relief towards both poles."""
        if count != 3 * RIBS or j % 3:
            return r, z
        scale = 1 - 0.058 * r / GLOBE_R
        return r * scale, GLOBE_Z + (z - GLOBE_Z) * scale

    objs = [
        _revolve("backplate", [
            (0, 0), (0.0625, 0), (0.0625, 0.0058), (0.0590, 0.0092), (0.0525, 0.0076), (0, 0.0076),
        ], brass, 36, frame=wall),
        _revolve("backplate_boss", [(0, 0.0060), (0.0361, 0.0060), (0.0305, 0.0115), (0, 0.0115)],
                 brass, 28, frame=wall),
        _slotted_screw("mounting_screw_left", -0.0435, aged),
        _slotted_screw("mounting_screw_right", 0.0435, aged),
        # 23 segments keep the hub below the same LOD1 decimation limit as the knurled ring.
        _revolve("hub_collar", [
            (0, 0.0095), (0.0245, 0.0095), (0.0245, 0.0165), (0.0200, 0.0212), (0.0130, 0.0255), (0.0155, 0.0285),
            (0.0155, 0.0345), (0.0125, 0.0372), (0, 0.0372),
        ], aged, 23, frame=wall),
        make_swept_tube("gooseneck_arm", [Vector((0, y, z)) for y, z in neck], [0.0065] * len(neck),
                        ring_segs=12, mat=brass),
        _revolve("gallery_cup", [
            (0, 0.1688), (0.0335, 0.1688), (0.0335, 0.1500), (0.0362, 0.1500), (0.0362, 0.1764), (0.0300, 0.1808),
            (0.0200, 0.1861), (0.0112, 0.1887), (0, 0.1887),
        ], brass, 30, frame=drop),
        _revolve("gallery_ferrule", [(0, 0.1855), (0.0112, 0.1855), (0.0106, 0.1990), (0, 0.1990)],
                 brass, 20, frame=drop),
        _knurled_half_ring("knurled_ring_front", math.pi, aged, drop),
        _knurled_half_ring("knurled_ring_back", 0.0, aged, drop),
        _revolve("milk_glass_globe", globe, milk, RIBS, frame=drop, wave=ribs),
        _revolve("lampholder", [(0, 0.1750), (0.0150, 0.1750), (0.0150, 0.1360), (0, 0.1360)], ceramic, 8, frame=drop),
        _revolve("bulb", [
            (0, 0.1420), (0.0120, 0.1420), (0.0130, 0.1290), (0.0225, 0.1090), (0.0250, 0.0930), (0.0190, 0.0770),
            (0, 0.0690),
        ], lamp, 8, frame=drop, smooth=60),
    ]
    # Thumbscrew tips press 1 mm into the globe neck, just under its lip. A flared boss and a coned head back keep
    # flat faces from facing the cup wall, where they would only mirror each other and turn black.
    for k, angle in enumerate((-90, 30, 150)):
        axis = Vector((math.cos(math.radians(angle)), math.sin(math.radians(angle)), 0))
        turn = axis.to_track_quat("Z", "Y").to_matrix().to_4x4()
        objs.append(_revolve(f"thumbscrew_{k}", [
            (0, 0.0288), (0.0019, 0.0288), (0.0019, 0.0350), (0.0052, 0.0354), (0.0021, 0.0400), (0.0056, 0.0438, 16),
            (0.0056, 0.0478, 16), (0, 0.0486),
        ], brass, 10, frame=Matrix.Translation((0, LAMP_Y, SCREW_Z)) @ turn,
            wave=lambda r, z, j, count: (r + 0.0004 * (-1) ** j, z) if count == 16 else (r, z)))
    return {"objects": objs, "glass_objects": []}
