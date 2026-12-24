"""Granite Kasuga stone garden lantern: original procedural geometry, CC0 1.0."""
import math

import bmesh
import bpy
from mathutils import Vector
from mathutils.geometry import tessellate_polygon

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import _add_obj_coord, _init_mat, _mix_color, mat_emissive, mat_stone

PROP_META = {
    "id": "stone-toro-lantern",
    "name_ja": "御影石の春日灯籠（石灯籠）",
    "name_en": "Granite Kasuga Stone Garden Lantern",
    "category": "japanese",
    "budget_tier": "furniture",
    "tex_res": 2048,
    "tags": [
        "石灯籠", "春日灯籠", "灯籠", "日本庭園", "神社", "寺", "御影石", "和風", "照明",
        "stone lantern", "toro", "kasuga lantern", "japanese garden", "shrine", "temple", "granite", "light",
    ],
    "description_ja": (
        "御影石を彫り出した六角の春日灯籠です。格狭間を刻んだ段付きの基礎に反花を重ね、節のある円柱の竿が"
        "蓮弁の中台を支えます。中が空洞の火袋には、前後のアーチ窓と側面の日月の窓を実際に貫通させ、"
        "奥には灯明がほのかに灯ります。反りのある笠には蕨手、頂には宝珠を備えています。"
    ),
    "description_en": (
        "A hexagonal Kasuga lantern carved from granite. A stepped base with recessed panels and downturned lotus "
        "petals carries a banded round shaft and a lotus-petal platform. The hollow firebox is pierced with arched "
        "openings front and back plus sun and crescent-moon windows, with a softly glowing candle inside, under a "
        "flared roof with curled warabite corners and a lotus-bud jewel."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("kiso_ground_contact_petals", (0.06, -0.200, 0.080), (0.32, -0.62, 0.28)),
        ("shaft_chudai_lotus_joint", (0.0, -0.110, 0.700), (0.28, -0.62, -0.08)),
        ("pierced_firebox_candle", (0.0, -0.100, 0.900), (0.26, -0.56, 0.08)),
        ("kasa_warabite_hoju", (0.168, -0.102, 1.132), (0.30, -0.62, 0.26)),
    ],
    "cross_sections": [
        ("firebox_and_tenon_stack_side", "X", 0.004),
        ("firebox_and_tenon_stack_front", "Y", 0.004),
    ],
}

UP = Vector((0.0, 0.0, 1.0))
TAN30 = math.tan(math.radians(30.0))
EAVE_APOTHEM = 0.2269
HIP_WIDTH = 0.011  # half-width of the raised hip ridge

# Granite crystals: (start on the per-grain random scale, linear albedo).
MINERALS = (
    (0.0, (0.030, 0.029, 0.028)),  # biotite mica
    (0.1775, (0.230, 0.230, 0.228)),  # smoky quartz
    (0.3125, (0.350, 0.348, 0.338)),  # grey quartz
    (0.4775, (0.530, 0.520, 0.490)),  # plagioclase
    (0.665, (0.690, 0.680, 0.650)),  # white feldspar
    (0.8225, (0.560, 0.475, 0.400)),  # pink feldspar
)


def _side(i):
    """Outward normal and tangent of hexagon side i; side 0 faces the -Y front."""
    a = -math.pi / 2 + i * math.pi / 3
    return Vector((math.cos(a), math.sin(a), 0.0)), Vector((-math.sin(a), math.cos(a), 0.0))


def _hex_loop(apothem, z, ease=0.007):
    """Hexagon section with eased corners: points 2i and 2i+1 bound side i."""
    loop = []
    for i in range(6):
        n, t = _side(i)
        reach = apothem * TAN30 - ease
        loop += [n * apothem - t * reach + UP * z, n * apothem + t * reach + UP * z]
    return loop


def _bridge(bm, a, b):
    """Skin two equal-length loops, or a loop and a one-point apex.

    A None slot is a column that loop leaves out; one polygon spans it.
    """
    n = len(a)
    if len(b) == 1:
        for k in range(n):
            bm.faces.new((a[k], a[(k + 1) % n], b[0]))
        return
    shared = [k for k in range(n) if a[k] is not None and b[k] is not None]
    for k, end in zip(shared, shared[1:] + [shared[0] + n]):
        span = [s % n for s in range(k, end + 1)]
        face = [a[s] for s in span] + [b[s] for s in reversed(span)]
        bm.faces.new([v for v in face if v is not None])


def _finish(name, bm, mat, smooth=35.0):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth)


def _skin(bm, loops):
    """Skin closed loops into a capped tube inside bm and return its vertex rows; a one-point loop is an apex."""
    rows = [[None if p is None else bm.verts.new(p) for p in loop] for loop in loops]
    for a, b in zip(rows, rows[1:]):
        _bridge(bm, a, b)
    for cap in (rows[0], rows[-1]):
        if len(cap) > 2:
            bm.faces.new([v for v in cap if v is not None])
    return rows


def _shell(name, loops, mat, smooth=35.0):
    """Watertight object skinned through closed loops."""
    bm = bmesh.new()
    _skin(bm, loops)
    return _finish(name, bm, mat, smooth)


def _spin(name, profile, segs, mat, smooth=40.0):
    """Revolve an (r, z) profile; r == 0 closes to an apex."""
    loops = [
        [
            Vector((r * math.cos(k * math.tau / segs), r * math.sin(k * math.tau / segs), z))
            for k in range(segs if r > 0 else 1)
        ]
        for r, z in profile
    ]
    return _shell(name, loops, mat, smooth)


def _arc(cx, cz, r, a0, a1, steps):
    """steps + 1 points along a circular arc, angles in degrees."""
    angles = [math.radians(a0 + (a1 - a0) * k / steps) for k in range(steps + 1)]
    return [(cx + r * math.cos(a), cz + r * math.sin(a)) for a in angles]


def _inset(outline, d):
    """Mitre-offset a counter-clockwise outline inward by d (negative d grows it)."""
    pts = [Vector(p) for p in outline]
    out = []
    for i, p in enumerate(pts):
        a = (p - pts[i - 1]).normalized()
        b = (pts[(i + 1) % len(pts)] - p).normalized()
        na, nb = Vector((-a.y, a.x)), Vector((-b.y, b.x))
        out.append(p + (na + nb) * (d / max(0.4, 1.0 + na.dot(nb))))
    return out


def _fill(bm, *loops):
    """Triangulate a flat region from (verts, 2D points) loops; every loop after the first is a hole."""
    verts = [v for loop, _ in loops for v in loop]
    for tri in tessellate_polygon([[Vector((x, z, 0.0)) for x, z in pts] for _, pts in loops]):
        bm.faces.new([verts[k] for k in tri])


def _hex_body(name, levels, panel, outlines, mat, recess=0.0, wall=0.0):
    """Hexagonal block whose `panel` course carries one carved (x, z) outline per side.

    recess sinks blind panels to that depth; wall hollows the block so every outline is a real opening.
    """
    bm = bmesh.new()
    rows = [[bm.verts.new(p) for p in _hex_loop(a, z, ease)] for a, z, ease in levels]
    for k, (lo, hi) in enumerate(zip(rows, rows[1:])):
        for j in range(12):
            if k == panel and j % 2 == 0:
                continue  # carved faces are filled around their outline below
            m = (j + 1) % 12
            bm.faces.new((lo[j], lo[m], hi[m], hi[j]))

    face, z_lo, ease = levels[panel]
    z_hi = levels[panel + 1][1]
    reach = face * TAN30 - ease
    bottom, top = levels[0][1], levels[-1][1]
    core = face - wall
    core_reach = core * TAN30
    if wall:
        inner = []
        for z in (bottom, top):
            inner.append([bm.verts.new(n * core - t * core_reach + UP * z) for n, t in map(_side, range(6))])
        for i in range(6):
            j = (i + 1) % 6
            for outer, bore in ((rows[0], inner[0]), (rows[-1], inner[1])):
                bm.faces.new((outer[2 * i], outer[2 * i + 1], bore[j], bore[i]))
                bm.faces.new((outer[2 * i + 1], outer[2 * j], bore[j]))
    else:
        bm.faces.new(rows[0])
        bm.faces.new(rows[-1])

    for i, outline in enumerate(outlines):
        n, t = _side(i)

        def carve(pts, depth):
            return [bm.verts.new(n * (face - depth) + t * x + UP * z) for x, z in pts]

        grown = _inset(outline, -0.004)
        lo, hi = rows[panel], rows[panel + 1]
        frame = [lo[2 * i], lo[2 * i + 1], hi[2 * i + 1], hi[2 * i]]
        rim = carve(grown, 0.0)
        _fill(bm, (frame, [(-reach, z_lo), (reach, z_lo), (reach, z_hi), (-reach, z_hi)]), (rim, grown))
        if wall:
            throat, back = carve(outline, 0.004), carve(outline, wall)
            _bridge(bm, rim, throat)
            _bridge(bm, throat, back)
            j = (i + 1) % 6
            frame = [inner[0][i], inner[0][j], inner[1][j], inner[1][i]]
            _fill(
                bm,
                (frame, [(-core_reach, bottom), (core_reach, bottom), (core_reach, top), (-core_reach, top)]),
                (back, outline),
            )
        else:
            floor = carve(outline, recess)
            _bridge(bm, rim, floor)
            _fill(bm, (floor, outline))
    return _finish(name, bm, mat)


def _petal_loop(r, z, depth, power, step=1):
    """Twelve lotus petals around the shaft: crisp valleys, `power` sets how pointed each crown is.

    step 2 halves the points of a loop that is buried or nearly round.
    """
    loop = []
    for k in range(72):
        valley = abs((k % 6) / 3.0 - 1.0)
        a = math.radians(15.0 + 5.0 * k)
        radius = r - depth * valley ** power
        loop.append(None if k % step else Vector((radius * math.cos(a), radius * math.sin(a), z)))
    return loop


def _mirrored(right, crown):
    """Closed outline from its right half (bottom to top) plus the centre crown point."""
    return right + [crown] + [(-x, z) for x, z in reversed(right)]


def _base(granite):
    kozama = _mirrored(
        [(0.072, 0.020), (0.081, 0.032), (0.075, 0.046), (0.058, 0.051), (0.040, 0.0465), (0.021, 0.0525)], (0.0, 0.060),
    )
    levels = [
        (0.2220, 0.000, 0.008), (0.2269, 0.005, 0.008), (0.2269, 0.073, 0.008), (0.2205, 0.081, 0.008),
        (0.1990, 0.084, 0.007), (0.1990, 0.108, 0.007), (0.1925, 0.116, 0.007),
    ]
    petals = (
        (0.1655, 0.107, 0.0150, 1.6, 2), (0.1775, 0.120, 0.0185, 1.6), (0.1740, 0.1395, 0.0175, 1.7),
        (0.1480, 0.1665, 0.0120, 1.9), (0.0990, 0.203, 0.0010, 2.0, 2),
    )
    return [
        _hex_body("toro_kiso_base", levels, 1, [kozama] * 6, granite, recess=0.007),
        _shell("toro_kiso_lotus", [_petal_loop(*p) for p in petals], granite),
    ]


def _shaft(granite):
    """Sao: each half swells very slightly (entasis) between carved bands; ends tenon into its neighbours."""
    profile = [
        (0.0985, 0.190), (0.1015, 0.212), (0.0985, 0.224), (0.0890, 0.231), (0.0862, 0.242),
        (0.0882, 0.325), (0.0855, 0.402), (0.0935, 0.409), (0.0965, 0.421), (0.0935, 0.433), (0.0848, 0.440),
        (0.0855, 0.535), (0.0812, 0.622), (0.0900, 0.629), (0.0965, 0.638), (0.0965, 0.650), (0.0890, 0.660),
    ]
    return _spin("toro_sao_shaft", profile, 28, granite)


def _platform(granite):
    petals = (
        (0.0930, 0.649, 0.0015, 2.0, 2), (0.1200, 0.670, 0.0095, 1.9), (0.1490, 0.692, 0.0155, 1.75),
        (0.1705, 0.718, 0.0185, 1.6), (0.1670, 0.737, 0.0170, 1.6),
    )
    slab = (
        (0.1660, 0.725), (0.1780, 0.733), (0.1780, 0.774), (0.1720, 0.782),
        (0.1520, 0.785), (0.1520, 0.804), (0.1470, 0.810),
    )
    return [
        _shell("toro_chudai_lotus", [_petal_loop(*p) for p in petals], granite),
        _shell("toro_chudai_slab", [_hex_loop(*level) for level in slab], granite),
    ]


def _firebox(granite, slate, wax, flame):
    """Hibukuro: arched fire doors front and back, sun and crescent-moon windows on the four flanks."""
    arch = _mirrored(
        [
            (0.036, 0.838), (0.036, 0.904), (0.0350, 0.917), (0.0320, 0.929), (0.0268, 0.939),
            (0.0200, 0.9465), (0.0125, 0.952), (0.0055, 0.957),
        ],
        (0.0, 0.963),
    )
    sun = _arc(0.0, 0.902, 0.030, 0, 345, 23)
    # Crescent = disc minus a shifted disc; stopping short of the intersections keeps blunt, carvable horns.
    crescent = _arc(0.0, 0.0, 0.032, 66, 294, 17) + _arc(0.014, 0.0, 0.0275, 268, 92, 11)
    c, s = math.cos(math.radians(28)), math.sin(math.radians(28))
    moon = [(x * c - z * s, 0.902 + x * s + z * c) for x, z in crescent]
    levels = [
        (0.1290, 0.802, 0.006), (0.1290, 0.816, 0.006), (0.1220, 0.821, 0.006),
        (0.1220, 0.983, 0.006), (0.1290, 0.988, 0.006), (0.1290, 1.002, 0.006),
    ]
    dish = [(0.034, 0.803), (0.043, 0.824), (0.037, 0.827)]
    candle = [(0.0185, 0.820), (0.0175, 0.868), (0.0140, 0.873)]
    glow = [(0.0040, 0.869), (0.0105, 0.881), (0.0105, 0.892), (0.0055, 0.908), (0.0, 0.925)]
    return [
        _hex_body("toro_hibukuro_firebox", levels, 2, [arch, moon, sun, arch, moon, sun], granite, wall=0.026),
        _spin("toro_candle_dish", dish, 20, slate),
        _spin("toro_candle", candle, 16, wax),
        _spin("toro_candle_flame", glow, 10, flame, smooth=60.0),
    ]


def _roof_loop(apothem, z, lift, ridge=0.0, columns=range(7)):
    """Hexagonal roof section: corners sweep up by lift and carry a raised hip ridge; `columns` thins flat runs."""
    half = apothem * TAN30
    loop = []
    for i in range(6):
        n, t = _side(i)
        foot = half - HIP_WIDTH
        # Columns crowd toward the corners so no segment of the upswept eave line bends more than 12 degrees.
        for s, x in enumerate((-half, -foot, -0.70 * foot, -0.35 * foot, 0.35 * foot, 0.70 * foot, foot)):
            rise = lift * (abs(x) / half) ** 2.4 + (ridge if x == -half else 0.0)
            loop.append(n * apothem + t * x + UP * (z + rise) if s in columns else None)
    return loop


def _roof(granite):
    """Kasa: concave pagoda slope, thick upturned eave, seating boss, and six scrolls grown from its hip corners."""
    loops = []
    for t in (0.0, 0.13, 0.29, 0.47, 0.65, 0.82, 0.94, 1.0):
        z = 1.172 - 0.120 * (1.0 - (1.0 - t) ** 1.75)
        # The upper slope is flat between hips, so only the ridge columns carry shape there.
        columns = (0, 1, 6) if t < 0.4 else range(7)
        loops.append(_roof_loop(0.050 + (EAVE_APOTHEM - 0.050) * t, z, 0.030 * t ** 3, 0.006, columns))
    loops += [
        _roof_loop(EAVE_APOTHEM + 0.0015, 1.0465, 0.030, 0.003), _roof_loop(EAVE_APOTHEM - 0.004, 1.0240, 0.029),
        _roof_loop(0.1400, 1.0100, 0.0, columns=(0,)), _roof_loop(0.1320, 0.9940, 0.0, columns=(0,)),
    ]
    bm = bmesh.new()
    rows = _skin(bm, loops)
    for c in range(0, 42, 7):
        # Removing two corner vertices opens the hip end from the ridge crest down to the eave underside.
        rim = [rows[6][c], *(rows[k][c + 1] for k in (6, 7, 8, 9))]
        rim += [rows[9][c], *(rows[k][c - 1] for k in (9, 8, 7, 6))]
        bmesh.ops.delete(bm, geom=[rows[7][c], rows[8][c]], context="VERTS")
        _warabite(bm, rim, c // 7)
    return _finish("toro_kasa_roof", bm, granite, smooth=47.0)


def _warabite(bm, rim, i):
    """Skin a fern scroll onto the opened hip corner `rim`; it thins along one full curl and closes in a round tip.

    rim starts at the ridge crest and runs down the +across side, so its ten points pair with each section.
    """
    a = math.radians(60.0 * i - 120.0)
    out, across = Vector((math.cos(a), math.sin(a), 0.0)), Vector((-math.sin(a), math.cos(a), 0.0))
    hub = out * 0.2480 + UP * 1.1040
    ring = rim
    for deg in (-60, -42, -24, -6, 12, 30, 48, 67, 87, 108, 130, 153, 178, 205, 234, 265, 298, 326, 345):
        u = (deg + 60.0) / 370.0
        taper = max(0.0, 1.0 - u) ** 1.5
        close = math.sqrt(1.0 - (max(0.0, deg - 298.0) / 47.0) ** 2)  # rounds the last 47 degrees to a point
        grip = 0.0335 - 0.0270 * u
        thick, wide = (0.0043 + 0.0105 * taper) * close, (0.0045 + 0.0075 * taper) * close
        # Sections lie in planes through the hub axis, so they cannot cross while thick stays below grip.
        spoke = out * math.cos(math.radians(deg)) + UP * math.sin(math.radians(deg))
        section = []
        for j in range(10 if close else 1):
            lean, side = math.cos(j * math.tau / 10), math.sin(j * math.tau / 10)
            if j == 5:
                lean *= 1.0 + 0.12 * taper  # keel: the eave arris runs on up and over the curl
            section.append(bm.verts.new(hub + spoke * (grip - thick * lean) + across * (wide * side)))
        _bridge(bm, ring, section)
        ring = section


def _granite(name, tint, seed, weather):
    """Salt-and-pepper granite: 5 mm crystals, finer mica flecks, bush-hammer pecks, and stain where rain settles."""
    mat, nt, bsdf, _ = _init_mat(name)

    def add(kind, sockets, **settings):
        node = nt.nodes.new(f"ShaderNode{kind}")
        for key, value in settings.items():
            setattr(node, key, value)
        for key, value in sockets.items():
            if isinstance(value, bpy.types.NodeSocket):
                nt.links.new(value, node.inputs[key])
            else:
                node.inputs[key].default_value = value
        return node

    def times(a, b, plus=0.0):
        return add("Math", {0: a, 1: b, 2: plus}, operation="MULTIPLY_ADD").outputs["Value"]

    def band(value, low, high):
        limits = {"Value": value, "From Min": low, "From Max": high}
        return add("MapRange", limits, interpolation_type="SMOOTHSTEP").outputs["Result"]

    def per_cell(voronoi):
        return add("SeparateColor", {"Color": voronoi.outputs["Color"]}).outputs["Red"]

    at = _add_obj_coord(nt, seed=seed)
    clouds = add("TexNoise", {"Vector": at, "Scale": 16.0, "Detail": 5.0}).outputs["Fac"]
    # Ragged grain borders: nudge the lookup by up to a millimetre so crystals do not read as clean polygons.
    ragged = add("TexNoise", {"Vector": at, "Scale": 170.0, "Detail": 2.0}).outputs["Color"]
    grain_at = add("VectorMath", {0: ragged, 1: (0.0025,) * 3, 2: at}, operation="MULTIPLY_ADD").outputs["Vector"]
    crystals = add("TexVoronoi", {"Vector": grain_at, "Scale": 210.0})
    flecks = add("TexVoronoi", {"Vector": grain_at, "Scale": 380.0})
    pecks = add("TexVoronoi", {"Vector": at, "Scale": 105.0}).outputs["Distance"]

    # Blending in the clouds makes mica gather and thin out in patches instead of spreading evenly.
    pick = add("Mix", {"Factor": 0.25, "A": per_cell(crystals), "B": clouds}).outputs["Result"]
    minerals = add("ValToRGB", {"Fac": pick})
    ramp = minerals.color_ramp
    ramp.interpolation = "CONSTANT"
    for k, (start, color) in enumerate(MINERALS):
        stop = ramp.elements[k] if k < 2 else ramp.elements.new(start)
        stop.position, stop.color = start, (*color, 1.0)
    is_fleck = add("Math", {0: per_cell(flecks), 1: 0.06}, operation="LESS_THAN").outputs["Value"]
    stone = _mix_color(nt, is_fleck, minerals.outputs["Color"], MINERALS[0][1])

    facing = add("SeparateXYZ", {"Vector": add("NewGeometry", {}).outputs["Normal"]}).outputs["Z"]
    damp = times(band(facing, 0.50, 0.85), band(clouds, 0.44, 0.62))
    lichen = band(add("TexNoise", {"Vector": at, "Scale": 70.0, "Detail": 3.0}).outputs["Fac"], 0.60, 0.64)
    col = _mix_color(nt, 1.0, stone, tint, "MULTIPLY")
    col = _mix_color(nt, times(damp, 0.5 * weather), col, (0.075, 0.080, 0.055))
    col = _mix_color(nt, times(times(damp, lichen), 0.7 * weather), col, (0.47, 0.49, 0.37))
    nt.links.new(col, bsdf.inputs["Base Color"])

    # Mica and quartz stay glassier than feldspar; stained stone goes matte.
    grain_rough = add("MapRange", {"Value": stone, "From Min": 0.03, "From Max": 0.68, "To Min": 0.44, "To Max": 0.80})
    rough = add("Mix", {"Factor": times(damp, 0.6), "A": grain_rough.outputs["Result"], "B": 0.92}).outputs["Result"]
    nt.links.new(rough, bsdf.inputs["Roughness"])

    # Heights in metres: squared distance turns each peck into a shallow bowl with a ridge around it.
    height = times(times(pecks, pecks), 0.0014, times(crystals.outputs["Distance"], 0.0003))
    bump = add("Bump", {"Height": height, "Strength": 1.0, "Distance": 1.0})
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def build() -> dict:
    granite = _granite("toro_granite_light", tint=(1.0, 0.985, 0.94), seed=0.3, weather=0.4)
    weathered = _granite("toro_granite_weathered", tint=(0.76, 0.76, 0.70), seed=0.7, weather=1.0)
    slate = mat_stone("toro_candle_slate", kind="slate", color=(0.10, 0.10, 0.11), seed=5.0)
    wax = mat_emissive("toro_candle_glow", color=(1.0, 0.70, 0.38), strength=1.1)
    flame = mat_emissive("toro_candle_flame", color=(1.0, 0.66, 0.24), strength=4.0)

    # Moulded seat, round bud belly, then an ogee drawn up to the point.
    hoju = [
        (0.0500, 1.1580), (0.0640, 1.1655), (0.0692, 1.1735), (0.0695, 1.1815), (0.0640, 1.1890),
        (0.0520, 1.1945), (0.0405, 1.1985), (0.0380, 1.2050),
    ] + _arc(0.0, 1.256, 0.063, -50, 42, 8) + [(0.0275, 1.3200), (0.0180, 1.3345), (0.0090, 1.3540), (0.0, 1.3800)]
    parts = _base(weathered)
    parts.append(_shaft(granite))
    parts += _platform(granite)
    parts += _firebox(granite, slate, wax, flame)
    parts.append(_roof(weathered))
    parts.append(_spin("toro_hoju_jewel", hoju, 24, granite, smooth=45.0))
    return {"objects": parts, "glass_objects": []}
