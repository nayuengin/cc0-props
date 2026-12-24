"""Joiner's mallet and bevel-edge chisel laid side by side on a bench.

The mallet lies on one cheek, so its wedged through-tenon carries the grip clear
of the bench.  The chisel rests on two points: the belly of its turned handle and
its cutting edge.

License: CC0 1.0.  Original procedural geometry and materials only.
"""

import math

import bmesh
import bpy
from mathutils import Matrix, Vector

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_metal, mat_wood

PROP_META = {
    "id": "wooden-mallet-chisel",
    "name_ja": "木工用木槌と鑿（ノミ）セット",
    "name_en": "Joiner Mallet & Bevel Chisel Set",
    "category": "tools",
    "budget_tier": "small",
    "tex_res": 1024,
    "tags": [
        "木槌", "鑿", "ノミ", "木工", "大工道具", "手工具", "工房", "作業場",
        "mallet", "chisel", "woodworking", "joinery", "carpentry", "hand tool", "workshop",
    ],
    "description_ja": (
        "ブナの木槌と、両側面を斜めに落とした西洋鑿を並べた木工道具のセットです。"
        "木槌は打面に傾きをつけた頭に柄を貫通させ、突き出した先端を二本のクルミの楔で締めています。"
        "鑿は鍛造鋼の刃から円錐形の鍔までが一体で、真鍮の口金をはめたろくろ挽きのトネリコ柄に差し込まれています。"
        "作業台や工房の棚に置く小物としてお使いください。"
    ),
    "description_en": (
        "A beech joiner's mallet paired with a bevel-edge chisel. The mallet has splayed striking "
        "faces and a through-tenoned handle locked by two walnut wedges; the chisel's forged blade, "
        "neck and conical bolster are seated in a turned ash handle with a brass ferrule. "
        "Sized for a workbench or a workshop shelf."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("wedged_through_tenon", (0.140, 0.035, 0.036), (0.125, -0.085, 0.085)),
        ("ferrule_bolster_neck", (-0.012, -0.073, 0.012), (0.035, -0.105, 0.085)),
        ("cutting_edge_ground_contact", (0.112, -0.090, 0.004), (0.085, -0.080, 0.060)),
        ("shoulder_joint_head_contact", (0.045, 0.020, 0.026), (-0.095, -0.130, 0.080)),
    ],
    "cross_sections": [
        ("mallet_wedged_tenon_plan", "Z", 0.034),
        ("chisel_ferrule_tang_and_grip", "X", -0.020),
    ],
}

# Mallet, in metres: handle axis along X, striking axis along Y.
MALLET_Y = 0.035
HEAD_THICK = 0.068
MALLET_Z = HEAD_THICK / 2.0
HEAD_BASE_X, HEAD_APEX_X = 0.047, 0.139
HEAD_BASE_HALF, HEAD_TOP_HALF = 0.060, 0.070
HEAD_CROWN = 0.0075
CROWN_STEPS = 6

TENON_END_X = 0.1492
TENON_ROOT_HALF_Y, TENON_TOP_HALF_Y, TENON_HALF_Z = 0.0140, 0.0150, 0.0105
MORTISE_FIT = 0.00015
WEDGE_OFFSETS = (-0.0062, 0.0062)
KERF_ROOT_X = 0.1120

# Chisel, in metres along its own axis: s = 0 at the butt, S_TIP at the edge.
S_FERRULE, S_BOLSTER, S_BLADE, S_TIP = 0.1030, 0.1180, 0.1600, 0.2620
BOLSTER_RIM_S = S_BOLSTER + 0.0020
BACK_Z = -0.0040
SIDE_BEVEL = math.radians(31.0)
TURN_SEGS = 30
NECK_SEGS = 16
CHISEL_YAW = math.radians(-8.0)
CHISEL_EDGE_POS = (0.1296, -0.0926, 0.0)

# Turned handle profile (s, radius), butt to ferrule shoulder.
HANDLE_PROFILE = (
    (0.0000, 0.0060),
    (0.0012, 0.0097),
    (0.0035, 0.0123),
    (0.0075, 0.0141),
    (0.0160, 0.0150),
    (0.0340, 0.0155),
    (0.0600, 0.0145),
    (0.0920, 0.0116),
    (0.1018, 0.0124),
)


def _lerp(a, b, t):
    return a + (b - a) * t


def _bisect(func, lo, hi):
    """Root of a function that changes sign exactly once between lo and hi."""
    rising = func(hi) > func(lo)
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if (func(mid) > 0.0) == rising:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


# --------------------------------------------------------------------------
# Mesh construction
# --------------------------------------------------------------------------

def _bridge(bm, ring_a, ring_b):
    """Skin two rings whose vertex counts match or differ by a factor of two."""
    if len(ring_a) == len(ring_b):
        count = len(ring_a)
        for i in range(count):
            j = (i + 1) % count
            bm.faces.new((ring_a[i], ring_a[j], ring_b[j], ring_b[i]))
        return
    coarse, fine = sorted((ring_a, ring_b), key=len)
    if len(fine) != 2 * len(coarse):
        raise ValueError("ring vertex counts must match or differ by a factor of two")
    for i, here in enumerate(coarse):
        there = coarse[(i + 1) % len(coarse)]
        f0, f1, f2 = (fine[(2 * i + k) % len(fine)] for k in range(3))
        bm.faces.new((here, f0, f1))
        bm.faces.new((here, f1, there))
        bm.faces.new((there, f1, f2))


def _skin(loops, wrap=False):
    """Watertight skin over closed loops: capped, or wrapped into a hollow ring."""
    bm = bmesh.new()
    rings = [[bm.verts.new(point) for point in loop] for loop in loops]
    for ring_a, ring_b in zip(rings, rings[1:]):
        _bridge(bm, ring_a, ring_b)
    if wrap:
        _bridge(bm, rings[-1], rings[0])
    else:
        bm.faces.new(rings[0])
        bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def _circle(s, radius, count):
    step = math.tau / count
    return [(s, radius * math.cos(i * step), radius * math.sin(i * step)) for i in range(count)]


def _rect(x, half_y, half_z, cy=0.0, cz=0.0):
    return [
        (x, cy + half_y, cz + half_z),
        (x, cy - half_y, cz + half_z),
        (x, cy - half_y, cz - half_z),
        (x, cy + half_y, cz - half_z),
    ]


def _rounded_rect(x, half_y, half_z, corner, steps=3):
    """Rounded-rectangle loop centred on the mallet's handle axis."""
    loop = []
    for quadrant, (sy, sz) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        cy = MALLET_Y + sy * (half_y - corner)
        cz = MALLET_Z + sz * (half_z - corner)
        for k in range(steps + 1):
            angle = math.radians(90.0 * (quadrant + k / steps))
            loop.append((x, cy + corner * math.cos(angle), cz + corner * math.sin(angle)))
    return loop


def _bevel(bm, edges, offset):
    bmesh.ops.bevel(
        bm, geom=list(edges), offset=offset, offset_type="OFFSET",
        segments=1, profile=0.5, affect="EDGES",
    )


def _carve(bm, cutters):
    """Subtract closed cutter meshes before shading, so normals match the final surface."""
    def link(source):
        mesh = bpy.data.meshes.new("carve_tmp")
        source.to_mesh(mesh)
        source.free()
        obj = bpy.data.objects.new("carve_tmp", mesh)
        bpy.context.scene.collection.objects.link(obj)
        return obj

    target = link(bm)
    tools = [link(cutter) for cutter in cutters]
    for tool in tools:
        modifier = target.modifiers.new("carve", "BOOLEAN")
        modifier.operation = "DIFFERENCE"
        modifier.solver = "EXACT"
        modifier.object = tool

    evaluated = target.evaluated_get(bpy.context.evaluated_depsgraph_get())
    result = bmesh.new()
    result.from_mesh(evaluated.to_mesh())
    evaluated.to_mesh_clear()
    for obj in (target, *tools):
        mesh = obj.data
        bpy.data.objects.remove(obj, do_unlink=True)
        bpy.data.meshes.remove(mesh)
    bmesh.ops.remove_doubles(result, verts=result.verts, dist=1e-6)
    return result


# --------------------------------------------------------------------------
# Mallet
# --------------------------------------------------------------------------

def _tenon_half_y(x):
    """The wedges spread the tenon, so it widens towards the crown of the head."""
    return _lerp(TENON_ROOT_HALF_Y, TENON_TOP_HALF_Y, (x - HEAD_BASE_X) / (HEAD_APEX_X - HEAD_BASE_X))


def _kerf_half(x):
    return _lerp(0.0004, 0.0019, (x - KERF_ROOT_X) / (TENON_END_X - KERF_ROOT_X))


def _mallet_head():
    """Tapered block with splayed striking faces, crowned top and a through-mortise."""
    radius = (HEAD_TOP_HALF ** 2 + HEAD_CROWN ** 2) / (2.0 * HEAD_CROWN)
    half_angle = math.asin(HEAD_TOP_HALF / radius)
    outline = [(HEAD_BASE_X, -HEAD_BASE_HALF)]
    for i in range(CROWN_STEPS + 1):
        angle = _lerp(-half_angle, half_angle, i / CROWN_STEPS)
        outline.append((HEAD_APEX_X - radius + radius * math.cos(angle), radius * math.sin(angle)))
    outline.append((HEAD_BASE_X, HEAD_BASE_HALF))

    bm = _skin([[(x, MALLET_Y + y, z) for x, y in outline] for z in (0.0, HEAD_THICK)])
    # Broad chamfers keep the end grain of the striking faces from splitting out;
    # the remaining arrises are only eased for the hand.
    bm.normal_update()
    striking = {edge for face in bm.faces if abs(face.normal.y) > 0.9 for edge in face.edges}
    _bevel(bm, striking, 0.0052)
    bm.normal_update()
    _bevel(bm, [e for e in bm.edges if e.calc_face_angle(0.0) > math.radians(20.0)], 0.0018)

    # The mouth flares at 45 degrees: the eased rim a joiner cuts before driving wedges.
    stations = (
        (HEAD_BASE_X - 0.004, 0.0),
        (HEAD_APEX_X - 0.0009, 0.0),
        (HEAD_APEX_X + 0.0021, 0.0030),
    )
    mortise = _skin([
        _rect(
            x, _tenon_half_y(min(x, HEAD_APEX_X)) + MORTISE_FIT + flare,
            TENON_HALF_Z + MORTISE_FIT + flare, MALLET_Y, MALLET_Z,
        )
        for x, flare in stations
    ])
    return _carve(bm, [mortise])


def _mallet_handle():
    """Shouldered handle: kerfed tenon through the head, waisted and swelled grip."""
    stations = (
        (TENON_END_X, TENON_TOP_HALF_Y - 0.0014, TENON_HALF_Z - 0.0014, 0.0007),
        (TENON_END_X - 0.0014, TENON_TOP_HALF_Y, TENON_HALF_Z, 0.0009),
        (HEAD_BASE_X, TENON_ROOT_HALF_Y, TENON_HALF_Z, 0.0009),
        (HEAD_BASE_X, 0.0166, 0.0131, 0.0040),
        (0.0450, 0.0180, 0.0143, 0.0056),
        (0.0200, 0.0157, 0.0128, 0.0085),
        (-0.0200, 0.0146, 0.0120, 0.0092),
        (-0.1050, 0.0178, 0.0140, 0.0108),
        (-0.1340, 0.0172, 0.0135, 0.0104),
        (-0.1435, 0.0157, 0.0121, 0.0094),
        (-0.1482, 0.0130, 0.0095, 0.0074),
        (-0.1500, 0.0095, 0.0062, 0.0050),
    )
    blank = _skin([_rounded_rect(*station) for station in stations])
    kerfs = [
        _skin([
            _rect(x, _kerf_half(x), 0.020, MALLET_Y + offset, MALLET_Z)
            for x in (KERF_ROOT_X, TENON_END_X + 0.002)
        ])
        for offset in WEDGE_OFFSETS
    ]
    return _carve(blank, kerfs)


def _wedge(offset):
    """Walnut wedge filling one kerf, chamfered with the tenon and left slightly proud."""
    stations = ((KERF_ROOT_X + 0.0015, 0.0104), (0.1482, 0.0104), (0.1500, 0.0086))
    return _skin([
        _rect(x, _kerf_half(x) - 0.00006, half_z, MALLET_Y + offset, MALLET_Z)
        for x, half_z in stations
    ])


# --------------------------------------------------------------------------
# Chisel (local frame: X along the tool, flat back facing -Z)
# --------------------------------------------------------------------------

def _blade_station(s):
    """Half width, thickness, side-land height and half top-flat width at s."""
    t = (s - S_BLADE) / (S_TIP - S_BLADE)
    half_width = _lerp(0.0122, 0.0125, t)
    thickness = _lerp(0.0042, 0.0033, t)
    land = _lerp(0.0012, 0.0010, t)
    return half_width, thickness, land, half_width - (thickness - land) / math.tan(SIDE_BEVEL)


def _blade():
    """Ground blade: flat back, bevelled sides, 25 degree grind and honed edge."""
    s_hone = S_TIP - 0.0011
    edge_height = 0.00012
    hone_height = edge_height + (S_TIP - s_hone) * math.tan(math.radians(32.0))

    def grind(s):
        return hone_height + (s_hone - s) * math.tan(math.radians(25.0))

    s_land = _bisect(lambda s: grind(s) - _blade_station(s)[2], S_TIP - 0.02, s_hone)
    s_top = _bisect(lambda s: grind(s) - _blade_station(s)[1], S_TIP - 0.02, s_hone)
    root, top, land = _blade_station(S_BLADE), _blade_station(s_top), _blade_station(s_land)
    profile = (
        (S_BLADE, root[0], 0.0),
        (S_BLADE, root[0], root[2]),
        (S_BLADE, root[3], root[1]),
        (s_top, top[3], top[1]),
        (s_land, land[0], land[2]),
        (s_hone, _blade_station(s_hone)[0], hone_height),
        (S_TIP, _blade_station(S_TIP)[0], edge_height),
        (S_TIP, _blade_station(S_TIP)[0], 0.0),
    )

    bm = bmesh.new()
    left, right = (
        [bm.verts.new((s, sign * y, BACK_Z + height)) for s, y, height in profile]
        for sign in (1.0, -1.0)
    )
    for side in (left, right):
        bm.faces.new([side[i] for i in (0, 1, 4, 5, 6, 7)])
        bm.faces.new([side[i] for i in (1, 2, 3, 4)])
    for span in ((0, 1, 2), (2, 3), (3, 4, 5), (5, 6), (6, 7), (7, 0)):
        bm.faces.new([left[i] for i in span] + [right[i] for i in reversed(span)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def _shoulder_loop(s, half_width, z_top, z_bottom, roundness):
    """Loop morphing from the blade's bevelled section (0) to an ellipse (1)."""
    root_width, root_thick, root_land, root_top = _blade_station(S_BLADE)
    height = z_top - z_bottom
    land = z_bottom + height * root_land / root_thick
    top = half_width * root_top / root_width
    quarter = [
        (half_width, _lerp(z_bottom, land, 0.5)),
        (half_width, land),
        (_lerp(half_width, top, 0.5), _lerp(land, z_top, 0.5)),
        (top, z_top),
    ]
    section = quarter + [(0.0, z_top)] + [(-y, z) for y, z in reversed(quarter)]
    section += [(half_width * f, z_bottom) for f in (-1.0, -0.64, -0.32, 0.0, 0.32, 0.64, 1.0)]

    loop = []
    for i, (y, z) in enumerate(section):
        angle = math.tau * i / NECK_SEGS
        round_y = half_width * math.cos(angle)
        round_z = 0.5 * (z_top + z_bottom) + 0.5 * height * math.sin(angle)
        loop.append((s, _lerp(y, round_y, roundness), _lerp(z, round_z, roundness)))
    return loop


def _forging():
    """Shoulders, round neck and conical bolster drawn out of one piece of steel."""
    root_width, root_thick, _, _ = _blade_station(S_BLADE)
    stations = (
        (S_BLADE, root_width, BACK_Z + root_thick, BACK_Z, 0.0),
        (0.1556, 0.0114, 0.0007, -0.0040, 0.12),
        (0.1520, 0.0097, 0.0016, -0.0040, 0.40),
        (0.1485, 0.0070, 0.0027, -0.0040, 0.70),
        (0.1445, 0.0051, 0.0037, -0.0040, 0.92),
        (0.1400, 0.0043, 0.0041, -0.0041, 1.0),
        (0.1330, 0.0041, 0.0041, -0.0041, 1.0),
        (0.1298, 0.0047, 0.0047, -0.0047, 1.0),
        (0.1265, 0.0060, 0.0060, -0.0060, 1.0),
    )
    loops = [_shoulder_loop(*station) for station in stations]
    loops += [_circle(s, 0.0100, 2 * NECK_SEGS) for s in (BOLSTER_RIM_S, S_BOLSTER)]
    return _skin(loops)


def _crisp_bolster_rim(forging, pose):
    """Keep the rim hard: its 32 degree turn falls below the shoulder's smoothing angle."""
    to_local = pose.inverted()
    stations = [(to_local @ vert.co).x for vert in forging.data.vertices]
    for edge in forging.data.edges:
        if all(abs(stations[i] - BOLSTER_RIM_S) < 1e-5 for i in edge.vertices):
            edge.use_edge_sharp = True


def _tang_half(s):
    return _lerp(0.0012, 0.0030, (s - 0.0700) / (S_BOLSTER - 0.0700))


def _tang():
    """Square tapered tang running from inside the bolster into the handle."""
    return _skin([_rect(s, _tang_half(s), _tang_half(s)) for s in (0.0700, S_BOLSTER + 0.0010)])


def _ferrule():
    """Brass tube with real wall thickness; the concealed bore needs fewer facets."""
    return _skin([
        _circle(S_FERRULE + 0.0001, 0.0096, TURN_SEGS // 2),
        _circle(S_FERRULE - 0.0007, 0.0113, TURN_SEGS),
        _circle(S_BOLSTER - 0.0008, 0.0113, TURN_SEGS),
        _circle(S_BOLSTER, 0.0096, TURN_SEGS // 2),
    ], wrap=True)


def _chisel_handle():
    """Turned ash handle with a ferrule spigot and a socket for the tang."""
    loops = [_circle(s, radius, TURN_SEGS) for s, radius in HANDLE_PROFILE]
    loops += [_circle(s, 0.0094, TURN_SEGS // 2) for s in (S_FERRULE, S_BOLSTER - 0.0002)]
    socket = _skin([
        _rect(s, _tang_half(s) + 0.0001, _tang_half(s) + 0.0001)
        for s in (0.0690, S_BOLSTER + 0.0030)
    ])
    return _carve(_skin(loops), [socket])


def _chisel_pose():
    """Pitch the chisel until the handle belly and the cutting edge both touch z = 0."""
    facet = math.cos(math.pi / TURN_SEGS)  # a flat facet, not a vertex, faces the bench

    def clearance(pitch):
        sin, cos = math.sin(pitch), math.cos(pitch)
        belly = min(-radius * facet * cos - s * sin for s, radius in HANDLE_PROFILE)
        return belly - (BACK_Z * cos - S_TIP * sin)

    pitch = _bisect(clearance, 0.0, math.radians(8.0))
    rotation = Matrix.Rotation(CHISEL_YAW, 4, "Z") @ Matrix.Rotation(pitch, 4, "Y")
    edge = rotation @ Vector((S_TIP, 0.0, BACK_Z))
    return Matrix.Translation(Vector(CHISEL_EDGE_POS) - edge) @ rotation


# --------------------------------------------------------------------------
# Assembly
# --------------------------------------------------------------------------

def build() -> dict:
    beech_head = mat_wood(
        "beech_head", species="birch", finish="satin", wear=0.20, grain_axis="Y",
        color_override=((0.60, 0.38, 0.21), (0.43, 0.25, 0.125)), seed=3.0,
    )
    beech_handle = mat_wood(
        "beech_handle", species="birch", finish="satin", wear=0.16, grain_axis="X",
        color_override=((0.65, 0.44, 0.26), (0.49, 0.31, 0.165)), seed=11.0,
    )
    walnut = mat_wood("walnut_wedge", species="walnut", finish="satin", wear=0.08, grain_axis="X", seed=5.0)
    ash = mat_wood("ash_handle", species="ash", finish="lacquer", wear=0.12, grain_axis="X", seed=7.0)
    ground_steel = mat_metal("ground_steel", kind="brushed_steel", wear=0.14, seed=2.0)
    forged_steel = mat_metal(
        "forged_steel", kind="brushed_steel", color=(0.27, 0.27, 0.29), roughness=0.46, wear=0.22, seed=9.0,
    )
    brass = mat_metal("ferrule_brass", kind="brass", wear=0.16, seed=4.0)

    objects = [
        new_mesh_object("mallet_head", _mallet_head(), beech_head, auto_smooth_deg=50.0),
        new_mesh_object("mallet_handle", _mallet_handle(), beech_handle, auto_smooth_deg=48.0),
    ]
    objects += [
        new_mesh_object(f"mallet_wedge_{i}", _wedge(offset), walnut, auto_smooth_deg=30.0)
        for i, offset in enumerate(WEDGE_OFFSETS)
    ]

    pose = _chisel_pose()
    chisel_parts = (
        ("chisel_blade", _blade(), ground_steel, 4.0, False),
        ("chisel_forging", _forging(), forged_steel, 45.0, True),
        ("chisel_tang", _tang(), forged_steel, 30.0, False),
        ("chisel_ferrule", _ferrule(), brass, 30.0, True),
        ("chisel_handle", _chisel_handle(), ash, 48.0, True),
    )
    for name, bm, material, smooth_deg, weighted in chisel_parts:
        bmesh.ops.transform(bm, matrix=pose, verts=bm.verts)
        part = new_mesh_object(name, bm, material, auto_smooth_deg=smooth_deg, weighted_normal=weighted)
        if name == "chisel_forging":
            _crisp_bolster_rim(part, pose)
        objects.append(part)

    return {"objects": objects, "glass_objects": []}
