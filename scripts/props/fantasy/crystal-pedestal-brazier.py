"""Carved Stone Mana Crystal Pedestal (crystal-pedestal-brazier).

Original procedural geometry and shaders, dedicated to the public domain under CC0 1.0.
Units are metres, the prop rests on z=0 and its front faces -Y.
"""

import math
import random
import sys
from pathlib import Path

import bmesh
import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from pipeline.craft_lib import boolean_cut, new_mesh_object  # noqa: E402
from pipeline.pbr_materials import mat_emissive, mat_metal, mat_stone  # noqa: E402

PROP_META = {
    "id": "crystal-pedestal-brazier",
    "name_ja": "魔導クリスタル石造台座",
    "name_en": "Carved Stone Mana Crystal Pedestal",
    "category": "fantasy",
    "budget_tier": "medium",
    "tex_res": 2048,
    "tags": [
        "クリスタル", "台座", "石造", "祭壇", "神殿", "ダンジョン", "ルーン", "鍛鉄", "発光", "ファンタジー",
        "crystal", "pedestal", "brazier", "stone", "altar", "temple", "dungeon", "rune", "forged iron",
        "glowing", "fantasy",
    ],
    "description_ja": (
        "段を重ねた八角形の基壇に、縦溝とルーン風の幾何学紋様を刻んだ花崗岩の台座です。"
        "天板にボルトで留めた四本の鍛鉄の爪が、青緑色に輝く魔導クリスタルの群晶を抱えています。"
        "神殿やダンジョン、魔法工房の目印や間接照明に使えます。"
    ),
    "description_en": (
        "An octagonal, stepped granite pedestal carved with flutes and softly glowing rune-like channels. "
        "Four forged-iron talons bolted to the capital slab cradle a cluster of faceted cyan-teal mana crystals. "
        "Made for temples, dungeons and arcane workshops as a landmark or ambient light."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("plinth_ground_contact", (0.0, -0.205, 0.060), (0.30, -0.52, 0.20)),
        ("rune_channels_and_flutes", (0.030, -0.105, 0.410), (0.20, -0.46, 0.08)),
        ("claw_foot_bolts", (0.100, -0.100, 0.752), (0.16, -0.34, 0.20)),
        ("claw_grip_on_crystals", (0.0, -0.020, 0.900), (0.14, -0.46, 0.14)),
    ],
    "cross_sections": [
        ("crystal_socket_and_shaft_tenons", "X", 0.0),
        ("claw_bolt_anchors", "Y", -0.1163),
    ],
}

UP = Vector((0.0, 0.0, 1.0))
SLAB_TOP = 0.7396
APEX_Z = 1.05
GRIP_Z = 0.930
GRIP_EMBED = 0.0025
CLAW_R = 0.142
CHANNEL_W = 0.0066
PANEL_HALF_H = 0.168
FLUTE_HALF_W, FLUTE_DEPTH, FLUTE_STOP, FLUTE_SEGS = 0.0102, 0.0065, 0.0165, 11
FLUTE_CENTRES = (-0.0265, 0.0, 0.0265)
SHAFT = ((0.1222, 0.1950), (0.1112, 0.6300))  # (apothem, z); both ends sit 12 mm inside base and capital
MID, EDGE, DEEP = 0, 1, 2  # crystal material slots
AXIAL = "crystal_axial"  # per-vertex height along the crystal axis: 0 at the root, 1 at the tip
ROOT_TINT, TIP_TINT = (0.30, 0.28, 0.38), (4.0, 1.4, 1.3)  # RGB gain of the facet tones at each end

# Talon headings from vertical (positive leans outward); no bend exceeds 12 degrees.
HEADINGS = [math.radians(d) for d in (26, 14, 2, -10, -22, -34, -46, -58, -70, -82, -94)]


def quarter(steps, p, q):
    """Ellipse parameters for a quarter arc whose tangent turns by equal angles."""
    return [math.atan2(p * math.sin(t), q * math.cos(t)) for t in (i * math.pi / 2 / steps for i in range(steps + 1))]


# (apothem, z) masonry profiles.
BASE_PROFILE = [
    (0.2268, 0.0000), (0.2300, 0.0032), (0.2300, 0.0610), (0.2280, 0.0662), (0.2166, 0.0776), (0.2115, 0.0796),
    (0.1905, 0.0806), (0.1905, 0.1250), (0.1888, 0.1293), (0.1800, 0.1381), (0.1758, 0.1397),
    (0.1590, 0.1404), (0.1590, 0.1530), (0.1565, 0.1555),
    *((0.1525 - 0.0250 * math.sin(t), 0.1560 + 0.0380 * (1 - math.cos(t))) for t in quarter(8, 0.0250, 0.0380)),
    (0.1275, 0.2045), (0.1250, 0.2070),
]
CAPITAL_PROFILE = [
    (0.1240, 0.6180), (0.1275, 0.6210), (0.1275, 0.6330), (0.1248, 0.6358),
    *((0.1215 + 0.0565 * (1 - math.cos(t)), 0.6365 + 0.0520 * math.sin(t)) for t in quarter(8, 0.0520, 0.0565)),
    (0.1885, 0.6893), (0.1925, 0.6933), (0.1925, 0.7250), (0.1908, 0.7292), (0.1828, 0.7374), (0.1785, 0.7392),
    (0.1015, 0.7400), (0.0990, 0.7384), (0.0955, 0.7245),
]

# Weathering spalls on the masonry surface: (azimuth deg, radius, z, rise, size).
BASE_CHIPS = [
    (-112.5, 0.2385, 0.0720, 0.9, 0.027), (-76.0, 0.2291, 0.0720, 0.9, 0.018), (-22.5, 0.2470, 0.0060, -0.5, 0.022),
    (67.5, 0.2385, 0.0720, 0.9, 0.024), (-67.5, 0.1975, 0.1335, 0.9, 0.019),
]
CAPITAL_CHIPS = [
    (-128.0, 0.1882, 0.7333, 0.9, 0.017), (-22.5, 0.2041, 0.6915, -0.7, 0.019), (157.5, 0.2001, 0.7333, 0.9, 0.023),
]


def diamond(v, half_u, half_v):
    return [(0.0, v - half_v), (half_u, v), (0.0, v + half_v), (-half_u, v)]


def bar(half_u, v0, v1):
    return [(-half_u, v0), (half_u, v0), (half_u, v1), (-half_u, v1)]


# Original glyphs as (hollow diamonds, solid strokes): front/back faces, then side faces.
GLYPHS = (
    (
        [(0.0, 0.0205, 0.0330)],
        [
            diamond(0.0, 0.0050, 0.0080),
            bar(0.0033, 0.0450, 0.0860), bar(0.0033, -0.0860, -0.0450),
            bar(0.0185, 0.0950, 0.1016), bar(0.0185, -0.1016, -0.0950),
            diamond(0.1240, 0.0075, 0.0120), diamond(-0.1240, 0.0075, 0.0120),
        ],
    ),
    (
        [(0.0480, 0.0180, 0.0290), (-0.0480, 0.0180, 0.0290)],
        [bar(0.0185, -0.0033, 0.0033), bar(0.0033, 0.0890, 0.1330), bar(0.0033, -0.1330, -0.0890)],
    ),
)

# Side crystals: (azimuth deg, tilt deg, foot radius, length, girth, bevelled arrises).
SIDE_CRYSTALS = [
    (4.0, 21.0, 0.045, 0.205, 0.0310, True),
    (96.0, 16.0, 0.045, 0.228, 0.0320, True),
    (183.0, 27.0, 0.045, 0.172, 0.0285, True),
    (262.0, 29.0, 0.045, 0.140, 0.0270, True),
    (48.0, 41.0, 0.064, 0.085, 0.0140, False),
    (128.0, 44.0, 0.064, 0.072, 0.0125, False),
    (222.0, 39.0, 0.064, 0.094, 0.0150, False),
    (318.0, 42.0, 0.064, 0.078, 0.0130, False),
]


def polar(radius, angle, z=0.0):
    return Vector((radius * math.cos(angle), radius * math.sin(angle), z))


def frame(u, v, n, origin):
    m = Matrix((u, v, n)).transposed().to_4x4()
    m.translation = origin
    return m


def lift(m, outline, n):
    return [m @ Vector((u, v, n)) for u, v in outline]


def clipped(half_u, half_v, cut):
    """CCW rectangle outline with 45-degree clipped corners."""
    return [
        (-half_u + cut, -half_v), (half_u - cut, -half_v), (half_u, -half_v + cut), (half_u, half_v - cut),
        (half_u - cut, half_v), (-half_u + cut, half_v), (-half_u, half_v - cut), (-half_u, -half_v + cut),
    ]


def octagon(apothem, z, arris=0.0055):
    """16 CCW points: octagon with flats on the axes and chamfered vertical arrises."""
    half = apothem * math.tan(math.pi / 8) - arris
    ring = []
    for k in range(8):
        a = k * math.pi / 4
        ring += [polar(apothem, a, z) + polar(s * half, a + math.pi / 2) for s in (-1, 1)]
    return ring


def skin(rings, bm=None, closed=False):
    """Add one closed manifold shell through equal-length rings, each CCW about the loft direction."""
    bm = bmesh.new() if bm is None else bm
    loops = [[bm.verts.new(p) for p in ring] for ring in rings]
    count = len(loops[0])
    for lo, hi in zip(loops, loops[1:] + (loops[:1] if closed else [])):
        for i in range(count):
            j = (i + 1) % count
            bm.faces.new((lo[i], lo[j], hi[j], hi[i]))
    if not closed:
        bm.faces.new(loops[0][::-1])
        bm.faces.new(loops[-1])
    return bm


def carve(name, body_bm, cutter_bms, mat):
    """Cut closed cutter shells out of a body, then rebuild it so every new arris gets fresh shading."""
    body = new_mesh_object(f"{name}_blank", body_bm, mat)
    for cutter_bm in cutter_bms:
        cutter = new_mesh_object(f"{name}_cutter", cutter_bm)
        cutter_name, before = cutter.name, len(body.data.vertices)
        boolean_cut(body, cutter)
        assert len(body.data.vertices) != before, f"{name}: boolean had no effect"
        leftover = bpy.data.objects.get(cutter_name)
        if leftover is not None:
            bpy.data.objects.remove(leftover, do_unlink=True)
    bm = bmesh.new()
    verts = [bm.verts.new(v.co) for v in body.data.vertices]
    for poly in body.data.polygons:
        bm.faces.new([verts[i] for i in poly.vertices])
    bpy.data.objects.remove(body, do_unlink=True)
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5)
    bmesh.ops.dissolve_degenerate(bm, dist=1e-5, edges=bm.edges[:])
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    return new_mesh_object(name, bm, mat)


def chip_cutters(sites, seed):
    """Irregular low-poly spalls that bite a few millimetres into exposed masonry edges."""
    rng = random.Random(seed)
    bm = bmesh.new()
    for azimuth, radius, z, rise, size in sites:
        a = math.radians(azimuth)
        centre = polar(radius, a, z) + polar(1.0, a, rise).normalized() * size * 0.62
        for v in bmesh.ops.create_icosphere(bm, subdivisions=1, radius=size)["verts"]:
            v.co = v.co * rng.uniform(0.84, 1.14) + centre
    return bm


def shaft_face(k):
    """Local (u right, v up, n out) frame centred on tapered shaft face k."""
    (a0, z0), (a1, z1) = SHAFT
    a = k * math.pi / 4
    lean = math.atan2(a0 - a1, z1 - z0)
    u = polar(1.0, a + math.pi / 2)
    n = polar(math.cos(lean), a, math.sin(lean))
    return frame(u, n.cross(u), n, polar((a0 + a1) / 2, a, (z0 + z1) / 2))


def fluted_face(bm, m, bl, br, tr, tl):
    """Fill one planar shaft face with concave flutes whose pointed stops echo the rune diamonds."""
    radius = (FLUTE_HALF_W**2 + FLUTE_DEPTH**2) / (2 * FLUTE_DEPTH)
    sweep = math.asin(FLUTE_HALF_W / radius)
    angles = [sweep * (2 * i / FLUTE_SEGS - 1) for i in range(FLUTE_SEGS + 1)]
    shoulder = PANEL_HALF_H - FLUTE_STOP
    chain, low_tips, high_tips = [tl, bl], [], []
    for u0 in FLUTE_CENTRES:
        low, high = (
            [bm.verts.new(m @ Vector((u0 + radius * math.sin(a), v, radius - FLUTE_DEPTH - radius * math.cos(a)))) for a in angles]
            for v in (-shoulder, shoulder)
        )
        low_tip, high_tip = (bm.verts.new(m @ Vector((u0, v, 0.0))) for v in (-PANEL_HALF_H, PANEL_HALF_H))
        for i in range(FLUTE_SEGS):
            bm.faces.new((low[i], low[i + 1], high[i + 1], high[i]))
            bm.faces.new((low_tip, low[i + 1], low[i]))
            bm.faces.new((high_tip, high[i], high[i + 1]))
        bm.faces.new(chain + [low_tip, low[0], high[0], high_tip])
        chain = [high_tip, high[-1], low[-1], low_tip]
        low_tips.append(low_tip)
        high_tips.append(high_tip)
    bm.faces.new(chain + [br, tr])
    bm.faces.new([bl, br] + low_tips[::-1])
    bm.faces.new([tl] + high_tips + [tr])


def shaft_blank():
    bm = bmesh.new()
    foot, head = ([bm.verts.new(p) for p in octagon(a, z, 0.005)] for a, z in SHAFT)
    for i in range(16):
        j = (i + 1) % 16
        if i % 4 == 2:  # octagon() emits two points per face, so these start the diagonal faces
            fluted_face(bm, shaft_face(i // 2), foot[i], foot[j], head[j], head[i])
        else:
            bm.faces.new((foot[i], foot[j], head[j], head[i]))
    bm.faces.new(foot[::-1])
    bm.faces.new(head)
    return bm


def build_shaft(stone, glow):
    """Tapered octagonal shaft: fluted diagonal faces, sunk rune panels with inlaid channels on the others."""
    recesses, channels, inlay = bmesh.new(), bmesh.new(), bmesh.new()
    for k in (0, 2, 4, 6):
        m = shaft_face(k)
        skin([lift(m, clipped(0.027, PANEL_HALF_H - 0.002, 0.0110), -0.004),
              lift(m, clipped(0.031, PANEL_HALF_H + 0.002, 0.0126), 0.004)], recesses)
        hollow, strokes = GLYPHS[0 if k in (2, 6) else 1]
        for outline in strokes:
            skin([lift(m, outline, -0.012), lift(m, outline, -0.001)], channels)
        for v, hu, hv in hollow:
            s = 1.0 - CHANNEL_W * math.hypot(hu, hv) / (hu * hv)
            outer, inner = diamond(v, hu, hv), diamond(v, hu * s, hv * s)
            skin([lift(m, outer, -0.012), lift(m, outer, -0.001), lift(m, inner, -0.001), lift(m, inner, -0.012)],
                 channels, closed=True)
        # Luminous tablet let into the stone; only the channel floors expose it.
        tablet = bar(0.0235, -0.1400, 0.1400)
        skin([lift(m, tablet, -0.0155), lift(m, tablet, -0.0055)], inlay)
    return [
        carve("Pedestal_Shaft", shaft_blank(), [recesses, channels], stone),
        new_mesh_object("Pedestal_Rune_Inlay", inlay, glow),
    ]


def crystal(foot, azimuth, tilt, length, girth, seed, shoulder=0.72, bevelled=True):
    """Uneven hexagonal point; the flared sides stay planar because every arris converges on the axis."""
    rng = random.Random(seed)
    bm = bmesh.new()
    roll, waist = rng.uniform(0.0, math.tau), shoulder * length
    low, high = [], []
    for i in range(6):
        a = roll + math.tau * (i + rng.uniform(-0.13, 0.13)) / 6
        z = waist * rng.uniform(0.94, 1.06)
        low.append(bm.verts.new(polar(girth * 0.8, a)))
        high.append(bm.verts.new(polar(girth * (0.8 + 0.2 * z / waist), a, z)))
    apex = bm.verts.new(polar(girth * 0.24, rng.uniform(0.0, math.tau), length))
    crown = (DEEP, MID) if bevelled else (EDGE, MID)
    for i in range(6):
        j = (i + 1) % 6
        bm.faces.new((low[i], low[j], high[j], high[i])).material_index = (MID, DEEP)[i % 2]
        bm.faces.new((high[i], high[j], apex)).material_index = crown[i % 2]
    bm.faces.new(low[::-1])
    if bevelled:
        bm.normal_update()
        arrises = [e for e in bm.edges if any(v not in low for v in e.verts)]
        bmesh.ops.bevel(bm, geom=arrises, offset=max(0.0022, girth * 0.065), offset_type="OFFSET", segments=1,
                        profile=0.5, affect="EDGES", clamp_overlap=True, material=EDGE)
    axial = bm.verts.layers.float.new(AXIAL)
    for v in bm.verts:
        v[axial] = v.co.z / length
    axis = polar(1.0, math.radians(azimuth) + math.pi / 2)
    bm.transform(Matrix.Translation(foot) @ Matrix.Rotation(math.radians(tilt), 4, axis))
    return bm


def crystal_mat(name, glow, body, graded=True):
    """Glossy emissive tone; facets brighten softly from root to tip, the arris tone stays a plain swatch."""
    mat = mat_emissive(name, color=glow, strength=2.0, base_color=body)
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Roughness"].default_value = 0.14
    if graded:
        axial = nt.nodes.new("ShaderNodeAttribute")
        axial.attribute_name = AXIAL
        for socket, colour in (("Base Color", body), ("Emission Color", glow)):
            ramp = nt.nodes.new("ShaderNodeValToRGB")
            for stop, tint in zip(ramp.color_ramp.elements, (ROOT_TINT, TIP_TINT)):
                stop.color = (*(c * gain for c, gain in zip(colour, tint)), 1.0)
            nt.links.new(axial.outputs["Fac"], ramp.inputs["Fac"])
            nt.links.new(ramp.outputs["Color"], bsdf.inputs[socket])
    return mat


def crystal_object(name, bm, mats):
    # One UV island per tone: a tone boundary inside a shared island bakes as a texel staircase.
    for edge in bm.edges:
        edge.seam = len({face.material_index for face in edge.link_faces}) > 1
    obj = new_mesh_object(name, bm, mats[MID], auto_smooth_deg=15.0, weighted_normal=False)
    for mat in mats[1:]:
        obj.data.materials.append(mat)
    assert {p.material_index for p in obj.data.polygons} == {MID, EDGE, DEEP}, f"{name}: facet tones lost"
    return obj


def matrix_rock(seed):
    """Rough host rock keyed 4 mm into the socket floor; every crystal foot is buried in it."""
    rng = random.Random(seed)
    rings = []
    for r, z, rough in ((0.088, 0.7205, 0.0), (0.092, 0.7390, 0.003), (0.074, 0.7540, 0.004), (0.047, 0.7660, 0.003)):
        rings.append([
            polar(r * rng.uniform(0.92, 1.05), math.tau * (k + rng.uniform(-0.2, 0.2)) / 11, z + rng.uniform(-rough, rough))
            for k in range(11)
        ])
    bm = skin(rings)
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    return bm


def talon_path(r0, z0, r1, z1):
    """(r, z) points with fixed headings and a linear bend radius solved to land exactly on (r1, z1)."""
    steps = [(math.cos(b) - math.cos(a), math.sin(a) - math.sin(b)) for a, b in zip(HEADINGS, HEADINGS[1:])]
    system = Matrix([(sum(s[c] for s in steps), sum(i * s[c] for i, s in enumerate(steps))) for c in (0, 1)])
    base, slope = system.inverted() @ Vector((r1 - r0, z1 - z0))
    assert min(base, base + slope * (len(steps) - 1)) > 0.04, "talon bend radius collapsed"
    points = [(r0, z0)]
    for i, (dr, dz) in enumerate(steps):
        radius = base + slope * i
        points.append((points[-1][0] + radius * dr, points[-1][1] + radius * dz))
    return points


def talon(azimuth, path):
    """Forged bar with a facetted spine, swept in its radial plane, upset at the root, drawn to a point."""
    section = ((-0.24, -0.5), (0.24, -0.5), (0.5, -0.12), (0.5, 0.36), (0.38, 0.5), (-0.38, 0.5), (-0.5, 0.36), (-0.5, -0.12))
    out, side = polar(1.0, azimuth), polar(1.0, azimuth + math.pi / 2)
    rings = []
    for i, ((r, z), heading) in enumerate(zip(path, HEADINGS)):
        t = i / (len(path) - 1)
        upset = 1.3 if i == 0 else 1.0
        point = t**8  # only bites over the last rings, drawing the tip to a talon point
        width = (0.0210 - 0.0135 * t - 0.0040 * point) * upset
        depth = (0.0145 - 0.0080 * t - 0.0035 * point) * upset
        inward = (out * math.sin(heading) + UP * math.cos(heading)).cross(side)
        rings.append([out * r + UP * z + side * x * width + inward * y * depth for x, y in section])
    return skin(rings)


def add_bolt(bm, m, v0, spin):
    """Square-headed forged bolt: head bears on the plate, shank runs 18 mm into the slab."""
    profile = [(0.0035, -0.0180), (0.0035, 0.0071), (0.0068, 0.0071), (0.0068, 0.0116), (0.0032, 0.0140)]
    corners = [polar(math.sqrt(2.0), spin + k * math.pi / 2) for k in range(4)]
    skin([lift(m, [(c.x * h, v0 + c.y * h) for c in corners], n) for h, n in profile], bm)


def build() -> dict:
    courses = mat_stone("Pedestal_Granite_Courses", kind="granite", color=(0.235, 0.230, 0.212), seed=3.0)
    drum = mat_stone("Pedestal_Granite_Shaft", kind="granite", color=(0.300, 0.293, 0.268), seed=11.0)
    slate = mat_stone("Pedestal_Matrix_Rock", kind="slate", color=(0.050, 0.060, 0.066), seed=5.0)
    iron = mat_metal("Pedestal_Forged_Iron", kind="forged_iron", wear=0.24, seed=2.0)
    bolt_iron = mat_metal("Pedestal_Bolt_Iron", kind="cast_iron", wear=0.38, seed=7.0)
    rune = mat_emissive("Pedestal_Rune_Glow", color=(0.010, 0.360, 0.420), strength=1.5, base_color=(0.010, 0.110, 0.130))
    gem = [
        crystal_mat("Pedestal_Crystal_Mid", (0.012, 0.420, 0.470), (0.010, 0.160, 0.190)),
        crystal_mat("Pedestal_Crystal_Edge", (0.300, 0.850, 0.820), (0.220, 0.560, 0.560), graded=False),
        crystal_mat("Pedestal_Crystal_Deep", (0.004, 0.170, 0.220), (0.005, 0.070, 0.095)),
    ]
    # Pad islands with their own colour: the default borrows the face across the seam and would fringe the arrises.
    bpy.context.scene.render.bake.margin_type = "EXTEND"

    objects = [
        carve("Pedestal_Base", skin([octagon(a, z) for a, z in BASE_PROFILE]), [chip_cutters(BASE_CHIPS, 21)], courses),
        *build_shaft(drum, rune),
        carve("Pedestal_Capital", skin([octagon(a, z) for a, z in CAPITAL_PROFILE]), [chip_cutters(CAPITAL_CHIPS, 34)], courses),
        new_mesh_object("Pedestal_Matrix", matrix_rock(8), slate, auto_smooth_deg=18.0, weighted_normal=False),
    ]

    # The main point is keyed 8 mm into the socket floor and trimmed to the exact overall height.
    hero = crystal(Vector((0.0, 0.0, 0.716)), 200.0, 3.5, 0.336, 0.052, seed=5, shoulder=0.75)
    hero.transform(Matrix.Translation(UP * (APEX_Z - max(v.co.z for v in hero.verts))))
    hero_tree = BVHTree.FromBMesh(hero)
    objects.append(crystal_object("Pedestal_Crystal_Main", hero, gem))

    side_trees = []
    for i, (azimuth, tilt, foot_r, length, girth, bevelled) in enumerate(SIDE_CRYSTALS):
        bm = crystal(polar(foot_r, math.radians(azimuth), 0.737), azimuth, tilt, length, girth, 40 + i, bevelled=bevelled)
        side_trees.append(BVHTree.FromBMesh(bm))
        objects.append(crystal_object(f"Pedestal_Crystal_{i}", bm, gem))

    bolts = bmesh.new()
    for k in range(4):
        azimuth = math.radians(45 + 90 * k)
        out, side = polar(1.0, azimuth), polar(1.0, azimuth + math.pi / 2)
        contact = hero_tree.ray_cast(out * 0.2 + UP * GRIP_Z, -out)[0]
        assert contact is not None, "talon misses the main crystal"
        path = talon_path(CLAW_R - 0.002, SLAB_TOP + 0.0005, contact.dot(out) - GRIP_EMBED, GRIP_Z)
        claw = talon(azimuth, path)
        claw_tree = BVHTree.FromBMesh(claw)
        assert not any(claw_tree.overlap(tree) for tree in side_trees), "talon collides with a side crystal"
        objects.append(new_mesh_object(f"Pedestal_Claw_{k}", claw, iron))

        seat = frame(out, side, UP, out * CLAW_R + UP * SLAB_TOP)
        plate = skin([
            lift(seat, clipped(0.0180, 0.0340, 0.0070), -0.0015),
            lift(seat, clipped(0.0180, 0.0340, 0.0070), 0.0055),
            lift(seat, clipped(0.0160, 0.0320, 0.0062), 0.0075),
        ])
        objects.append(new_mesh_object(f"Pedestal_Claw_Plate_{k}", plate, iron))
        for sign in (-1, 1):
            add_bolt(bolts, seat, sign * 0.0225, 0.35 + 0.9 * k + 0.6 * sign)
    objects.append(new_mesh_object("Pedestal_Claw_Bolts", bolts, bolt_iron))

    return {"objects": objects, "glass_objects": []}
