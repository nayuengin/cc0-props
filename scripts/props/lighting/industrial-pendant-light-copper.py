"""Copper industrial pendant light: hand-rubbed spun dome, slotted brass gallery, caged amber filament bulb."""

import math

import bmesh
from mathutils import Matrix, Vector

from pipeline.craft_lib import make_swept_tube, new_mesh_object
from pipeline.pbr_materials import (
    _add_obj_coord, _init_mat, _mix_color, mat_ceramic, mat_emissive, mat_glass, mat_metal, mat_plastic,
)

PROP_META = {
    "id": "industrial-pendant-light-copper",
    "name_ja": "インダストリアルペンダントライト（コッパー）",
    "name_en": "Copper Industrial Pendant Light",
    "category": "lighting",
    "budget_tier": "medium",
    "tex_res": 2048,
    "tags": [
        "照明", "ペンダントライト", "天井照明", "銅", "コッパー", "インダストリアル", "真鍮", "フィラメント電球",
        "lighting", "pendant light", "ceiling lamp", "copper", "patina", "industrial", "brass", "filament bulb",
    ],
    "description_ja": (
        "へら絞りの銅シェードを手磨きで仕上げた、工業風のペンダントライトです。"
        "赤みのある琥珀色の地金に淡い古色が残り、首まわりに近づくほど色が深まります。"
        "内側は艶のある白のホーローで、縁の巻き返しは銅の地肌を見せています。"
        "通気窓を並べた首金具、ワイヤーガード、段付きの天井カップは古色仕上げの真鍮です。"
        "焦げ茶の布巻きコードの先に、琥珀色のフィラメント電球がともります。"
    ),
    "description_en": (
        "An industrial pendant light with a spun copper dome, hand-rubbed so that a soft patina stays in the rose-amber "
        "metal and deepens toward the neck. A bare copper rim frames the gloss-white vitreous enamel inside. The slotted "
        "gallery, wire guard and stepped ceiling canopy are antique brass, and an amber filament bulb hangs from a "
        "dark-brown braided cloth cord."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("bare-copper-rim-and-guard-bolt", (0.0, -0.155, 0.014), (0.10, -0.26, 0.09)),
        ("slotted-brass-gallery-on-copper-shade", (0.0, -0.015, 0.212), (0.11, -0.22, 0.09)),
        ("braided-cord-and-brass-canopy", (0.0, 0.0, 0.503), (0.12, -0.24, -0.05)),
        ("canopy-mounting-plate", (0.0, 0.0, 0.552), (0.09, -0.16, 0.16)),
    ],
    "cross_sections": [
        ("bulb-guard-and-shade-wall", "X", 0.001),
        ("gallery-slots-socket-and-canopy", "Y", 0.001),
    ],
}

WALL = 0.0025
BEAD = 0.0035
RIM_R = 0.170
WIRE = 0.0018
GUARD_Z = 0.0060
# Curve parameters spaced by equal turning angle, so no silhouette bend exceeds 11 degrees.
OUTER_T = (0, 0.057, 0.108, 0.159, 0.213, 0.277, 0.36, 0.516, 0.839, 0.933, 1)
INNER_T = (1, 0.88, 0.36, 0.213, 0.108, 0)


def _revolve(name, chain, mat, segs, *, closed=False, notches=None, second_rows=(), frame=None, smooth=38.0):
    """Revolve (r, z[, columns]) points into one watertight shell; r == 0 makes a pole.

    notches = (first_row, last_row, columns) cuts that run of rows out, closing each cut with a sill and two cheeks.
    second_rows lists the rows that take the object's second material.
    """
    bm = bmesh.new()
    rings = []
    for r, z, *columns in chain:
        count = 1 if r == 0 else (columns[0] if columns else segs)
        turn = [math.tau * j / count for j in range(count)]
        rings.append([bm.verts.new((r * math.cos(a), r * math.sin(a), z)) for a in turn])
    rows = list(zip(rings, rings[1:] + rings[:1] if closed else rings[1:]))
    for i, (low, high) in enumerate(rows):
        m = max(len(low), len(high))

        def pick(ring, k):
            return ring[(2 * k * len(ring) + m) // (2 * m) % len(ring)]

        for j in range(m):
            if notches and notches[0] <= i <= notches[1] and j in notches[2]:
                continue
            corners = dict.fromkeys((pick(low, j), pick(low, j + 1), pick(high, j + 1), pick(high, j)))
            bm.faces.new(list(corners)).material_index = int(i in second_rows)
    if notches:
        cut = rings[notches[0]:notches[1] + 2]
        for j in notches[2]:
            k = (j + 1) % segs
            bm.faces.new((cut[0][j], cut[0][k], cut[-1][k], cut[-1][j]))
            for side in (j, k):
                bm.faces.new([ring[side] for ring in cut])
    # Flat caps become n-gons: same shape, two triangles cheaper each.
    flat = [v for v in bm.verts if not (v.co.x or v.co.y) and all(e.other_vert(v).co.z == v.co.z for e in v.link_edges)]
    bmesh.ops.dissolve_verts(bm, verts=flat)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if frame is not None:
        bm.transform(frame)
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth)


def _shade_curve():
    """Return the rolled-rim centre and a sampler giving (point, outward normal) along the dome in (r, z)."""
    out = Vector((math.cos(math.radians(-43)), math.sin(math.radians(-43))))
    bead = Vector((RIM_R - BEAD, BEAD))
    end = bead - out * math.sqrt(BEAD**2 - (WALL / 2) ** 2) + Vector((-out.y, out.x)) * (WALL / 2)
    a, b, c, d = Vector((0.0275, 0.190)), Vector((0.122, 0.188)), end - out * 0.0725, end

    def sample(t):
        s = 1 - t
        point = a * s**3 + b * (3 * s * s * t) + c * (3 * s * t * t) + d * t**3
        tangent = ((b - a) * (s * s) + (c - b) * (2 * s * t) + (d - c) * (t * t)).normalized()
        return point, Vector((-tangent.y, tangent.x))

    return bead, sample


def _wire_ring(name, radius, z, segs, mat):
    turn = [math.tau * k / 5 for k in range(5)]
    chain = [(radius + WIRE * math.cos(a), z + WIRE * math.sin(a)) for a in turn]
    return _revolve(name, chain, mat, segs, closed=True, smooth=80)


def _ceiling_screw(name, x, brass, thread):
    """Slotted screw driven from below: head under the canopy shoulder, shank up through cup and plate."""
    half = [math.radians(101 + 31.6 * k) for k in range(6)]
    turn = half + [a + math.pi for a in half]
    bm = bmesh.new()

    def ring(r, z, angles):
        return [bm.verts.new((x + r * math.cos(a), r * math.sin(a), z)) for a in angles]

    face, seat = ring(0.0042, 0.5280, turn), ring(0.0048, 0.5322, turn)
    # The driver slot runs along Y through columns 5 and 11; its floor corners sit on the head's side edges.
    floor = {k: bm.verts.new(face[k].co.lerp(seat[k].co, 0.3)) for k in (0, 5, 6, 11)}
    bm.faces.new(list(floor.values()))
    for k in (0, 6):
        bm.faces.new(face[k:k + 6])
        bm.faces.new((face[k], face[k + 5], floor[k + 5], floor[k]))
    for k in range(12):
        n = (k + 1) % 12
        rim = () if k in (5, 11) else (face[k], face[n])
        bm.faces.new([v for v in (*rim, floor.get(n), seat[n], seat[k], floor.get(k)) if v is not None])
    low, high = ring(0.0021, 0.5322, turn[::2]), ring(0.0021, 0.5665, turn[::2])
    tip = bm.verts.new((x, 0, 0.5720))
    for k in range(6):
        n = (k + 1) % 6
        bm.faces.new((seat[2 * k], seat[2 * k + 1], seat[2 * n], low[n], low[k]))
        bm.faces.new((low[k], low[n], high[n], high[k])).material_index = 1
        bm.faces.new((high[k], high[n], tip)).material_index = 1
    screw = new_mesh_object(name, bm, mat=brass, auto_smooth_deg=70)
    screw.data.materials.append(thread)
    return screw


def _math(nt, operation, a, b=0.0):
    """Add one Math node; a and b are sockets or floats."""
    node = nt.nodes.new("ShaderNodeMath")
    node.operation = operation
    for socket, value in zip(node.inputs, (a, b)):
        if isinstance(value, float):
            socket.default_value = value
        else:
            nt.links.new(value, socket)
    return node.outputs["Value"]


def _braid(nt, x, y, z):
    """Two-tone diamond braid from two opposite helices: the sign picks the strand on top, the size is its crown."""
    around = _math(nt, "COSINE", _math(nt, "MULTIPLY", _math(nt, "ARCTAN2", y, x), 6.0))
    along = _math(nt, "COSINE", _math(nt, "MULTIPLY", z, math.tau / 0.0060))
    weave = _math(nt, "MULTIPLY", _math(nt, "SUBTRACT", along, around), 0.5)
    strand = _mix_color(nt, _math(nt, "GREATER_THAN", weave, 0.0), (0.052, 0.025, 0.013), (0.155, 0.078, 0.038))
    return _math(nt, "POWER", _math(nt, "ABSOLUTE", weave), 0.5), strand


def _thread(nt, _x, _y, z):
    """Screw thread as ring grooves; at a 2.2 mm pitch the helix angle does not show."""
    wave = _math(nt, "COSINE", _math(nt, "MULTIPLY", z, math.tau / 0.0022))
    return _math(nt, "ADD", _math(nt, "MULTIPLY", wave, 0.5), 0.5), (0.60, 0.41, 0.155)


def _mat_relief(name, pattern, groove, roughness, metallic, depth):
    """Material whose albedo and normal share one object-space height signal."""
    mat, nt, bsdf, _ = _init_mat(name)
    split = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(_add_obj_coord(nt), split.inputs["Vector"])
    height, crest = pattern(nt, *split.outputs)
    nt.links.new(_mix_color(nt, height, groove, crest), bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Distance"].default_value = depth
    nt.links.new(height, bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def _smooth(nt, value, start, end):
    """Smoothstep that reads 0 at start and 1 at end; start may be the larger of the two."""
    node = nt.nodes.new("ShaderNodeMapRange")
    node.interpolation_type = "SMOOTHSTEP"
    node.inputs["From Min"].default_value = start
    node.inputs["From Max"].default_value = end
    nt.links.new(value, node.inputs["Value"])
    return node.outputs["Result"]


def _mat_spun(name, bright, patina, roughness):
    """Lathe-spun metal under a hand-rubbed patina: one 0..1 tone sets both the tint and the roughness."""
    mat, nt, bsdf, _ = _init_mat(name)
    split = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(_add_obj_coord(nt), split.inputs["Vector"])
    x, y, z = split.outputs
    radius = _math(nt, "SQRT", _math(nt, "ADD", _math(nt, "MULTIPLY", x, x), _math(nt, "MULTIPLY", y, y)))
    # Radius minus height keeps growing down the dome, so noise along it forms rings around the axis, like tool marks.
    profile = _math(nt, "SUBTRACT", radius, z)

    def rings(scale, stretch, detail):
        """Noise that varies `stretch` times faster along the profile than around the axis."""
        coords = nt.nodes.new("ShaderNodeCombineXYZ")
        for socket, source in zip(coords.inputs, (x, y, _math(nt, "MULTIPLY", profile, stretch))):
            nt.links.new(source, socket)
        noise = nt.nodes.new("ShaderNodeTexNoise")
        noise.inputs["Scale"].default_value = scale
        noise.inputs["Detail"].default_value = detail
        nt.links.new(coords.outputs["Vector"], noise.inputs["Vector"])
        return noise.outputs["Fac"]

    marks = rings(10.0, 20.0, 3.0)
    clouds = _smooth(nt, rings(20.0, 3.0, 4.0), 0.42, 0.66)
    # Patina gathers by the neck fittings, where a cloth cannot reach, and is rubbed off the outer rim.
    neck, rim = _smooth(nt, radius, 0.090, 0.036), _smooth(nt, radius, 0.168, 0.148)
    film = _math(nt, "ADD", _math(nt, "MULTIPLY", clouds, 0.38), _math(nt, "MULTIPLY", neck, 0.42))
    # The three weights sum to 1, which keeps the roughness inside the requested band.
    tone = _math(nt, "ADD", _math(nt, "MULTIPLY", film, rim), _math(nt, "MULTIPLY", marks, 0.20))
    nt.links.new(_mix_color(nt, tone, bright, patina), bsdf.inputs["Base Color"])
    low, high = roughness
    nt.links.new(_math(nt, "ADD", _math(nt, "MULTIPLY", tone, high - low), low), bsdf.inputs["Roughness"])
    bsdf.inputs["Metallic"].default_value = 1.0
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Distance"].default_value = 0.00025
    nt.links.new(marks, bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def build() -> dict:
    copper = _mat_spun("pendant_aged_copper", (0.76, 0.31, 0.155), (0.27, 0.082, 0.038), (0.24, 0.36))
    brass = _mat_spun("pendant_antique_brass", (0.66, 0.45, 0.17), (0.22, 0.135, 0.048), (0.27, 0.42))
    enamel = mat_ceramic("pendant_white_enamel", color=(0.87, 0.87, 0.85), glaze="glossy", seed=2.0)
    steel = mat_metal("pendant_plate_steel", kind="brushed_steel", wear=0.14, seed=4.0)
    bakelite = mat_plastic("pendant_socket_bakelite", color=(0.040, 0.030, 0.025), roughness=0.38, seed=5.0)
    cord = _mat_relief("pendant_braided_cord", _braid, (0.012, 0.006, 0.004), 0.90, 0.0, 0.0006)
    thread = _mat_relief("pendant_screw_thread", _thread, (0.16, 0.10, 0.035), 0.36, 1.0, 0.0005)
    glow = mat_emissive("pendant_filament", color=(1.0, 0.50, 0.15), strength=5.0)
    glass = mat_glass("pendant_bulb_glass", color=(1.0, 0.72, 0.38), roughness=0.04, alpha=0.26)

    # Shade: outer curve, rolled rim resting on z=0, inner curve - one closed wall.
    bead, sample = _shade_curve()
    outer = [sample(t)[0] for t in OUTER_T]
    roll = [bead + BEAD * Vector((math.cos(a), math.sin(a))) for a in map(math.radians, (45, -20, -90, -146))]
    inner = [point - normal * WALL for point, normal in map(sample, INNER_T)]
    # The enamel starts above the rolled rim, which stays bare copper all the way round.
    shade = _revolve("shade", [tuple(p) for p in outer + roll + inner], copper, 36,
                     closed=True, second_rows=range(14, 20), smooth=70)
    shade.data.materials.append(enamel)

    objs = [
        shade,
        # Collar and canopy are built from parts of under 320 triangles: generate_lod1 collapses anything larger,
        # which would wreck the vent slots and the stepped rims.
        # The shade's top edge is trapped between the flange's lock cone (below) and its lip (above).
        _revolve("collar_flange", [
            (0.0262, 0.1800), (0.0290, 0.1800), (0.0368, 0.1886), (0.0368, 0.1925), (0.0272, 0.19575),
        ], brass, 30, closed=True),
        _revolve("vented_collar", [
            (0.0297, 0.1935), (0.0297, 0.2010), (0.0297, 0.2225), (0.0273, 0.2225), (0.0273, 0.2010),
        ], brass, 30, closed=True, notches=(1, 3, range(1, 30, 2))),
        _revolve("collar_dome", [
            (0, 0.2215), (0.0300, 0.2215), (0.0300, 0.2272), (0.0283, 0.2294), (0.0120, 0.2380, 20),
            (0.0105, 0.2520, 20), (0, 0.2530),
        ], brass, 30),
        _revolve("lamp_socket", [
            (0, 0.2275), (0.0185, 0.2275), (0.0185, 0.1480), (0.0145, 0.1480), (0.0145, 0.1640), (0, 0.1640),
        ], bakelite, 14),
        _revolve("bulb_screw_base", [(0, 0.1660), (0.0130, 0.1660), (0.0130, 0.1430), (0, 0.1430)], brass, 14),
        _revolve("filament_stem", [
            (0, 0.1500), (0.0060, 0.1500), (0.0045, 0.1235), (0.0095, 0.1205), (0.0095, 0.1165), (0, 0.1165),
        ], steel, 8),
        _revolve("braided_cord", [(0, 0.2200), (0.0042, 0.2200), (0.0042, 0.5550), (0, 0.5550)], cord, 12),
        _revolve("strain_relief", [
            (0, 0.4800), (0.0060, 0.4800), (0.0072, 0.4815), (0.0092, 0.4975), (0.0130, 0.4985),
            (0.0130, 0.5085), (0, 0.5085),
        ], brass, 20),
        _revolve("canopy_step", [
            (0, 0.5060), (0.0205, 0.5060), (0.0225, 0.5078), (0.0225, 0.5170), (0.0385, 0.5200),
            (0.0385, 0.5300), (0, 0.5300),
        ], brass, 32),
        _revolve("canopy_cup", [
            (0, 0.5208), (0.0535, 0.5322), (0.0555, 0.5345), (0.0555, 0.5600), (0.0530, 0.5600),
            (0.0530, 0.5340), (0, 0.5340),
        ], brass, 32),
        # The plate's edge is buried in the cup wall, so its low column count never shows.
        _revolve("canopy_mounting_plate", [(0, 0.5540), (0.0545, 0.5540), (0.0545, 0.5568), (0, 0.5568)], steel, 14),
    ]
    objs += [_ceiling_screw(f"plate_screw_{side}", 0.046 * side, brass, thread) for side in (-1, 1)]

    # Zigzag filament hung from the stem's support disc.
    nodes = []
    for k in range(10):
        r, z = (0.0150, 0.0600) if k % 2 else (0.0080, 0.1180)
        nodes.append(Vector((r * math.cos(math.tau * k / 10), r * math.sin(math.tau * k / 10), z)))
    for k in range(10):
        objs.append(make_swept_tube(f"filament_{k}", [nodes[k], nodes[(k + 1) % 10]], [0.0011] * 2,
                                    ring_segs=4, mat=glow))

    # Guard: each rib is seated in a hex standoff bolted through the shade wall and welded to the hub ring.
    bolt, normal = sample(0.92)
    path = [bolt - normal * 0.005, bolt - normal * 0.015, (0.1335, 0.0076), (0.1250, GUARD_Z), (0.0245, GUARD_Z)]
    for k in range(6):
        a = math.radians(30 + 60 * k)
        radial = Vector((math.cos(a), math.sin(a), 0))
        axis = radial * normal[0] + Vector((0, 0, normal[1]))
        seat = Matrix.Translation(radial * bolt[0] + Vector((0, 0, bolt[1])))
        # Not named "bolt": generate_lod1 drops small parts with fastener names, and these heads hold the guard.
        objs.append(_revolve(f"guard_standoff_{k}", [
            (0, 0.0034), (0.0044, 0.0034), (0.0054, 0.0022), (0.0054, -0.0100), (0, -0.0100),
        ], brass, 6, frame=seat @ axis.to_track_quat("Z", "Y").to_matrix().to_4x4(), smooth=30))
        objs.append(make_swept_tube(f"guard_rib_{k}", [radial * r + Vector((0, 0, z)) for r, z in path],
                                    [WIRE] * len(path), ring_segs=5, mat=brass))
    objs.append(_wire_ring("guard_hub_ring", 0.0240, GUARD_Z, 14, brass))
    objs.append(_wire_ring("guard_mid_ring", 0.0850, GUARD_Z + 0.0026, 24, brass))

    bulb = _revolve("bulb_glass", [
        (0, 0.0350), (0.0093, 0.0365), (0.0176, 0.0410), (0.0243, 0.0480), (0.0285, 0.0568), (0.0300, 0.0665),
        (0.0288, 0.0820),
        (0.0240, 0.1000), (0.0180, 0.1170), (0.0137, 0.1320), (0.0122, 0.1500), (0, 0.1500),
    ], glass, 18)
    return {"objects": objs, "glass_objects": [bulb]}
