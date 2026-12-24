"""Reflective safety traffic cone: original procedural geometry, CC0 1.0."""

import math

import bmesh
import bpy

from pipeline import craft_lib as cl
from pipeline import pbr_materials as pm

SEGS = 36  # cone, collars and base share one count and phase, so every round joint is a true circle
FOOT_R, FOOT_Z = 0.1250, 0.0658  # where the straight wall meets the foot fillet
RIM_R, RIM_Z = 0.0290, 0.6985
WALL = 0.0045
TAPER = (FOOT_R - RIM_R) / (RIM_Z - FOOT_Z)
FILLET = 0.032
BANDS = ((0.305, 0.405), (0.455, 0.605))
PROUD = 0.0015  # collar face above the shell: headroom for LOD1 decimation of the wall
KEY = 0.0025  # collar back below the shell surface, still inside the wall
CELL = 0.0088  # honeycomb pitch
SEAL = 0.07  # half width of the seal line between cells, in cells
HEM = 0.0055  # plain sealed margin along both collar edges
BASE_HALF = 0.180

PROP_META = {
    "id": "traffic-cone-reflective",
    "name_ja": "反射帯付き三角コーン（パイロン）",
    "name_en": "Reflective Safety Traffic Cone",
    "category": "vehicle-props",
    "budget_tier": "small",
    "tex_res": 2048,
    "tags": [
        "三角コーン", "パイロン", "工事現場", "道路", "駐車場", "安全用品", "反射材", "オレンジ",
        "traffic cone", "pylon", "road work", "parking", "construction", "safety", "reflective", "orange",
    ],
    "description_ja": (
        "黒いゴム製の重り台座に、オレンジ色の中空コーンをはめ込んだ高さ70cmの三角コーンです。"
        "広がった裾は台座の縁の下に収まり、上部の開口には本物の肉厚があります。"
        "2本の白い反射帯は本体より1.5mm盛り上がったスリーブで、六角形のプリズム模様が光を受けて輝きます。"
    ),
    "description_en": (
        "A 70 cm safety cone: a hollow orange body whose flared foot is locked under the lip of a weighted "
        "black rubber base, with real wall thickness at the open top. Two white reflective collars stand "
        "1.5 mm proud of the shell and catch the light on a honeycomb of prism cells."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("ground_contact_corner_and_grip_pad", (0.150, -0.150, 0.014), (0.13, -0.22, 0.07)),
        ("cone_foot_locked_into_rubber_lip", (0.070, -0.120, 0.045), (0.10, -0.23, 0.15)),
        ("open_rim_wall_thickness", (0.0, 0.0, 0.690), (0.06, -0.14, 0.13)),
        ("raised_honeycomb_reflective_collar", (0.0, -0.070, 0.455), (0.12, -0.27, 0.05)),
    ],
    "cross_sections": [
        ("hollow_wall_bands_and_taper_seat", "X", 0.0),
        ("corner_pads_embedded_in_base", "Y", -0.150),
    ],
}


def skin(name, rings, mat, hollow, smooth):
    """Join equal-count rings: hollow parts close on themselves, solid parts get end caps."""
    bm = bmesh.new()
    loops = [[bm.verts.new(p) for p in ring] for ring in rings]
    spans = list(zip(loops, loops[1:]))
    if hollow:
        spans.append((loops[-1], loops[0]))
    else:
        bm.faces.new(loops[0])
        bm.faces.new(loops[-1])
    for a, b in spans:
        for i in range(len(a)):
            j = (i + 1) % len(a)
            bm.faces.new((a[i], a[j], b[j], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return cl.new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth)


def circle(radius, z):
    """Shared ring; the half-step phase keeps it symmetric about the base corners."""
    ring = []
    for i in range(SEGS):
        a = math.tau * (i + 0.5) / SEGS
        ring.append((radius * math.cos(a), radius * math.sin(a), z))
    return ring


def wall_radius(z):
    """Outer radius of the straight cone wall at height z."""
    return RIM_R + (RIM_Z - z) * TAPER


def cone_body(mat):
    """Hollow cone from its tapered plug, over the flared foot, up the plain wall, over the rim and down the bore."""
    profile = [(wall_radius(0.0070) - WALL, 0.0070)]
    tilt = math.atan(TAPER)
    centre_r, centre_z = FOOT_R + FILLET * math.cos(tilt), FOOT_Z + FILLET * math.sin(tilt)
    for i in range(4, -1, -1):
        a = tilt + (math.radians(80.0) - tilt) * i / 4
        profile.append((centre_r - FILLET * math.cos(a), centre_z - FILLET * math.sin(a)))
    chamfer = 0.0014
    profile += [
        (RIM_R, RIM_Z), (RIM_R - chamfer, RIM_Z + 0.0015),
        (RIM_R - WALL + chamfer, RIM_Z + 0.0015), (RIM_R - WALL, RIM_Z),
    ]
    return skin("orange_cone", [circle(r, z) for r, z in profile], mat, True, 40.0)


def reflective_collar(name, low, high, mat):
    """Sleeve standing proud of the shell; its 45-degree edges run on into the wall as a dovetail key."""
    section = ((low + PROUD, PROUD), (high - PROUD, PROUD), (high + KEY, -KEY), (low - KEY, -KEY))
    return skin(name, [circle(wall_radius(z) + offset, z) for z, offset in section], mat, True, 30.0)


def base_outline(inset, z):
    """Square with softened 45-degree corner bevels: nine points per corner, SEGS in total."""
    radius, near = 0.020, 0.135
    far = BASE_HALF - radius
    middle = (near + far) / 2.0
    corner = [(far, near, a) for a in (0, 15, 30, 45)]
    corner += [(middle, middle, 45)]
    corner += [(near, far, a) for a in (45, 60, 75, 90)]
    ring = []
    for c, s in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        for cx, cy, degrees in corner:
            a = math.radians(degrees)
            x = cx + (radius - inset) * math.cos(a)
            y = cy + (radius - inset) * math.sin(a)
            ring.append((x * c - y * s, x * s + y * c, z))
    return ring


def rubber_base(mat):
    """Weighted slab whose raised, bevelled lip closes over the cone foot above a tapered socket."""
    rings = [
        base_outline(0.0020, 0.0040),
        base_outline(0.0, 0.0265),
        base_outline(0.0055, 0.0322),
        circle(0.1625, 0.0334),
        circle(0.1580, 0.0425),
        circle(0.1478, 0.0434),
        circle(0.1448, 0.0423),
        circle(0.1265, 0.0040),
    ]
    return skin("rubber_base", rings, mat, True, 55.0)


def grip_pad(name, sx, sy, mat):
    """Foot pad cut parallel to the bevelled corner, set 3 mm into the slab."""
    outline = ((0.112, 0.112), (0.166, 0.112), (0.166, 0.146), (0.146, 0.166), (0.112, 0.166))
    rings = [[(x * sx, y * sy, z) for x, y in outline] for z in (0.0, 0.0070)]
    return skin(name, rings, mat, False, 35.0)


def prismatic_sheeting(name, low, high):
    """White reflective film: honeycomb of six-facet prism cells, matte seal lines and a plain sealed hem."""
    mat, nt, bsdf, _ = pm._init_mat(name)

    def node(kind, *values, op=None):
        made = nt.nodes.new("ShaderNode" + kind)
        if op is not None:
            made.operation = op
        for socket, value in zip(made.inputs, values):
            if isinstance(value, bpy.types.NodeSocket):
                nt.links.new(value, socket)
            else:
                socket.default_value = value
        return made.outputs

    middle, half = (low + high) / 2.0, (high - low) / 2.0
    girth = math.tau * (wall_radius(middle) + PROUD)
    cells = round(girth / CELL)
    pitch = girth / cells

    # Conformal cone-to-plane map: whole cells close the loop without a seam and every cell stays regular.
    x, y, z = node("SeparateXYZ", node("TexCoord")["Object"])
    u = node("Math", node("Math", y, x, op="ARCTAN2")[0], cells / math.tau, op="MULTIPLY")[0]
    radius = node("Math", z, -TAPER, wall_radius(0.0) + PROUD, op="MULTIPLY_ADD")[0]
    v = node("Math", radius, math.exp(math.tau * math.sin(math.atan(TAPER)) / cells), op="LOGARITHM")[0]
    point = node("CombineXYZ", u, v, 0.0)[0]

    # Hex centres form two rectangular lattices; `step` is their offset, half their period and a facet direction.
    step = (0.5, math.sqrt(3.0) / 2.0, 0.0)
    from_centre = []
    for shift in ((0.0, 0.0, 0.0), step):
        local = node("VectorMath", point, shift, op="ADD")[0]
        local = node("VectorMath", local, step, tuple(-c for c in step), op="WRAP")[0]
        local = node("VectorMath", local, op="ABSOLUTE")[0]
        slanted = node("VectorMath", local, step, op="DOT_PRODUCT")[1]
        from_centre.append(node("Math", slanted, node("SeparateXYZ", local)[0], op="MAXIMUM")[0])
    hexagon = node("Math", 0.5, node("Math", *from_centre, op="MINIMUM")[0], op="SUBTRACT")[0]

    from_middle = node("Math", node("Math", z, middle, op="SUBTRACT")[0], op="ABSOLUTE")[0]
    hem = node("Math", from_middle, -1.0 / pitch, (half - HEM) / pitch, op="MULTIPLY_ADD")[0]
    facet = node("Math", node("Math", hexagon, hem, op="MINIMUM")[0], SEAL, op="MAXIMUM")[0]
    prism = node("MapRange", facet, SEAL, SEAL + 0.03, 0.0, 1.0)[0]

    nt.links.new(pm._mix_color(nt, prism, (0.58, 0.61, 0.65), (0.90, 0.92, 0.94)), bsdf.inputs["Base Color"])
    nt.links.new(node("MapRange", prism, 0.0, 1.0, 0.46, 0.18)[0], bsdf.inputs["Roughness"])
    nt.links.new(node("Math", prism, 0.35, op="MULTIPLY")[0], bsdf.inputs["Metallic"])
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 1.0
    # A 0.30 slope leans the facets 17 degrees: the near-vertical wall alone cannot mirror a lamp above it.
    bump.inputs["Distance"].default_value = 0.30 * pitch
    nt.links.new(facet, bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def build() -> dict:
    orange = pm.mat_plastic("cone_safety_orange", color=(0.93, 0.15, 0.012), roughness=0.42, seed=2.0)
    rubber = pm.mat_rubber("cone_base_rubber", color=(0.038, 0.039, 0.041), seed=4.0)

    parts = [rubber_base(rubber), cone_body(orange)]
    for name, (low, high) in zip(("lower_band", "upper_band"), BANDS):
        parts.append(reflective_collar(name, low, high, prismatic_sheeting(f"cone_sheeting_{name}", low, high)))
    for name, sx, sy in (("pad_fr", 1, -1), ("pad_fl", -1, -1), ("pad_br", 1, 1), ("pad_bl", -1, 1)):
        parts.append(grip_pad(name, sx, sy, rubber))
    return {"objects": parts, "glass_objects": []}
