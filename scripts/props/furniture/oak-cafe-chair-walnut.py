"""Walnut leather cafe chair (CC0 1.0), fully procedural.

Slip-seat construction: aprons tenoned into the legs form a rim, cleats 14 mm below
it carry the upholstered seat, and bent slats are housed into the rear posts and held
by slotted brass screws. Front faces -Y, units are metres.
"""

import math

import bmesh
from mathutils import Vector

from pipeline.craft_lib import boolean_cut, make_lathe, new_mesh_object
from pipeline.pbr_materials import mat_fabric, mat_leather, mat_metal, mat_plastic, mat_rubber, mat_wood

PROP_META = {
    "id": "oak-cafe-chair-walnut",
    "name_ja": "ウォールナット革張りカフェチェア",
    "name_en": "Walnut Leather Cafe Chair",
    "category": "furniture",
    "budget_tier": "furniture",
    "tex_res": 2048,
    "tags": [
        "椅子", "チェア", "カフェ", "カフェチェア", "ウォールナット", "革張り", "木製", "家具",
        "chair", "cafe chair", "dining chair", "walnut", "leather", "brass", "furniture", "seat",
    ],
    "description_ja": (
        "ウォールナットを濃色に仕上げたカフェチェアです。ホゾ組みの脚と幕板に、"
        "パイピングとステッチを施したコニャック色の革座面を落とし込み、"
        "曲げ木の背板は真鍮のマイナスねじで留めています。"
    ),
    "description_en": (
        "Cafe chair in dark-stained walnut: saber rear posts, mortise-and-tenon aprons and an "
        "H-stretcher with through tenons, a piped and saddle-stitched cognac leather slip seat "
        "dropped into the apron rim, and three bent back slats fixed with slotted brass screws."
    ),
    "collider_mode": "boxes",
    "closeup_targets": [
        ("seat_rim_welt_stitching", (0.175, -0.205, 0.432), (0.15, -0.22, 0.16)),
        ("backrest_brass_screws", (0.165, 0.205, 0.735), (-0.10, -0.32, 0.07)),
        ("through_tenon_h_stretcher", (0.205, -0.020, 0.172), (0.24, -0.20, 0.12)),
        ("foot_glide_ground_contact", (0.2165, -0.2365, 0.025), (0.13, -0.24, 0.10)),
    ],
    "cross_sections": [
        ("slip_seat_in_apron_rim", "X", 0.0),
        ("front_apron_tenons_in_legs", "Y", -0.226),
    ],
}

UP = Vector((0.0, 0.0, 1.0))
X_AXIS = Vector((1.0, 0.0, 0.0))
Y_AXIS = Vector((0.0, 1.0, 0.0))

RIM_Z = 0.425  # top of the aprons
CLEAT_Z = 0.411  # bearing surface of the slip seat
KNEE_Z = 0.395  # widest point of the rear posts, level with the aprons
POST_TOP = 0.804
STRETCHER_Z = 0.172
CROSS_Y = -0.020
APRON_H = 0.062
APRON_T = 0.022
SIDE_SLOPE = -0.030 / 0.368  # the side aprons converge toward the back

SLAT_T = 0.013
SLAT_HOUSING = 0.005  # depth the slats are let into the posts

# name, centre z, half width, height, sag, top arch, bottom arch, end radius, screw offsets
SLATS = (
    ("crest", 0.780, 0.214, 0.080, 0.024, 0.012, 0.002, 0.022, (-0.016, 0.014)),
    ("slat_mid", 0.684, 0.208, 0.040, 0.023, 0.003, 0.003, 0.014, (0.0,)),
    ("slat_low", 0.610, 0.204, 0.040, 0.022, 0.003, 0.003, 0.014, (0.0,)),
)

SEAT_MID = Vector((0.0, -0.020))
SEAT_FRONT_Y = -0.2135
SEAT_BACK_Y = 0.1735
# (inset from the seat outline, z): boxing, joint hidden under the welt, stitched seam groove
SEAT_PROFILE = (
    (0.0005, 0.4105),
    (-0.0008, 0.4275),
    (0.0000, 0.4380),
    (0.0050, 0.4414),
    (0.0085, 0.4428),
    (0.0110, 0.4422),
    (0.0150, 0.4458),
)
SEAM_RING = 5
WELT_Z = 0.4385
WELT_R = 0.0030


def rect_ring(centre, ax, ay, hx, hy, r, segs=2):
    """Rounded rectangle spanned by unit axes ax and ay, counter-clockwise."""
    ring = []
    for sx, sy, start in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        for i in range(segs + 1):
            a = math.radians(start + 90 * i / segs)
            ring.append(
                centre
                + ax * (sx * (hx - r) + r * math.cos(a))
                + ay * (sy * (hy - r) + r * math.sin(a))
            )
    return ring


def skin(bm, rings, closed=False):
    """Bridge equally sized vertex rings with quads and return the vertex loops."""
    loops = [[bm.verts.new(p) for p in ring] for ring in rings]
    following = loops[1:] + loops[:1] if closed else loops[1:]
    for a, b in zip(loops, following):
        for j in range(len(a)):
            bm.faces.new((a[j - 1], a[j], b[j], b[j - 1]))
    return loops


def loft(name, rings, mat, closed=False, smooth=50.0, weighted=True):
    """Watertight solid through the rings, capped unless the rings close on themselves."""
    bm = bmesh.new()
    loops = skin(bm, rings, closed)
    if not closed:
        bm.faces.new(loops[0])
        bm.faces.new(loops[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth, weighted_normal=weighted)


def front_axis(z):
    """Front leg centre x, centre y and square section; the taper stops below the aprons."""
    t = min(z / 0.355, 1.0)
    return 0.2175 - 0.0095 * t, -0.2375 + 0.0135 * t, 0.025 + 0.011 * t


def post_axis(z):
    """Saber rear post centre x, centre y, width and depth."""
    if z < KNEE_Z:
        u = (KNEE_Z - z) / KNEE_Z
        return 0.180 + 0.010 * u**1.35, 0.181 + 0.0565 * u**1.35, 0.032 - 0.008 * u, 0.040 - 0.015 * u
    u = (z - KNEE_Z) / (POST_TOP - KNEE_Z)
    return 0.180 + 0.006 * u**1.25, 0.181 + 0.045 * u**1.25, 0.032 - 0.008 * u, 0.040 - 0.017 * u


def side_x(y):
    """Centre line of the right side apron."""
    return 0.210 + SIDE_SLOPE * (y + 0.206)


def front_leg(side, mat):
    rings = []
    for z, inset in ((0.003, 0.003), (0.006, 0.0), (0.355, 0.0), (0.4235, 0.0), (0.4265, 0.003)):
        x, y, size = front_axis(z)
        half = size / 2 - inset
        rings.append(rect_ring(Vector((side * x, y, z)), X_AXIS, Y_AXIS, half, half, 0.0045))
    return loft("front_leg", rings, mat)


def rear_post(side, mat):
    stations = [(0.003, 0.003), (0.006, 0.0)]
    stations += [(z, 0.0) for z in (0.08, 0.17, 0.26, 0.34, KNEE_Z, 0.45, 0.53, 0.61, 0.69, 0.75)]
    stations += [(POST_TOP - 0.003, 0.0), (POST_TOP, 0.003)]
    rings = []
    for z, inset in stations:
        x, y, w, d = post_axis(z)
        centre = Vector((side * x, y, z))
        rings.append(rect_ring(centre, X_AXIS, Y_AXIS, w / 2 - inset, d / 2 - inset, 0.0045))
    return loft("rear_post", rings, mat)


def rail(name, p0, p1, height, thick, mat, tenons=None, arch=0.0, spans=1):
    """Horizontal chamfered rail between shoulders p0 and p1; arch lifts its lower edge mid-span."""
    p0, p1 = Vector(p0), Vector(p1)
    along = (p1 - p0).normalized()
    side = along.cross(UP)

    def tenon(p):
        return rect_ring(p, side, UP, thick * 0.25, height * 0.32, 0.0008, 1)

    rings = []
    for i in range(spans + 1):
        lift = arch * math.sin(math.pi * i / spans) ** 2
        centre = p0.lerp(p1, i / spans) + UP * lift / 2
        rings.append(rect_ring(centre, side, UP, thick / 2, (height - lift) / 2, 0.003, 1))
    if tenons:
        rings = [tenon(p0 - along * tenons[0]), tenon(p0), *rings, tenon(p1), tenon(p1 + along * tenons[1])]
    return loft(name, rings, mat)


def corner_block(corner, mat):
    """Triangular glue block; its square corner is buried in the rails and the leg."""
    centroid = sum((Vector(c) for c in corner), Vector((0.0, 0.0))) / 3
    rings = []
    for z, scale in ((0.3700, 0.95), (0.3715, 1.0), (0.4040, 1.0), (0.4055, 0.95)):
        rings.append([(centroid + (Vector(c) - centroid) * scale).to_3d() + UP * z for c in corner])
    return loft("corner_block", rings, mat)


def slat_section(z, half_w, height, sag, arch_top, arch_low, x):
    """Centre, tangent-aligned up and back axes, and half height of a bent slat at x."""
    px, py, _, depth = post_axis(z)
    lean = (post_axis(z + 0.02)[1] - post_axis(z - 0.02)[1]) / 0.04
    y = py - depth / 2 + SLAT_HOUSING - SLAT_T / 2 + sag * (1 - (x / px) ** 2)
    up = Vector((0.0, lean, 1.0)).normalized()
    back = up.cross(Vector((1.0, -2 * sag * x / px**2, 0.0))).normalized()
    e = (x / half_w) ** 2
    top, low = height / 2 - arch_top * e, -height / 2 - arch_low * e
    return Vector((x, y, z)) + up * (top + low) / 2, up, back, (top - low) / 2


def slat(name, shape, end_r, mat, segs=8, nose=0.0042):
    """Bent slat with true quarter-round end corners whose tip also rounds over in plan by nose."""
    flat = shape[1] - end_r
    end = []  # (x, height trim, half thickness)
    for i in range(1, segs + 1):
        a = math.pi / 2 * i / segs
        reach = end_r * math.sin(a)
        bite = max(0.0, 1 - (end_r - reach) / nose)
        half_t = SLAT_T / 2 - nose * (1 - math.sqrt(1 - bite**2))
        end.append((flat + reach, end_r * (1 - math.cos(a)), half_t))
    stations = [(-x, trim, half_t) for x, trim, half_t in reversed(end)]
    stations += [(flat * i / 4, 0.0, SLAT_T / 2) for i in range(-4, 5)]
    stations += end
    rings = []
    for x, trim, half_t in stations:
        centre, up, back, half_h = slat_section(*shape, x)
        rings.append(rect_ring(centre, up, back, half_h - trim, half_t, min(0.0045, half_t * 0.7)))
    return loft(name, rings, mat)


def brass_screw(pos, normal, clock, mat):
    """Dome head of a wood screw with a real slot, clocked along the slat height.

    The shank would be sealed inside the slat and post, so only the head is modelled.
    """
    screw = make_lathe(
        "brass_slat_head", ((0.0055, -0.0005), (0.0051, 0.0013), (0.0033, 0.0022), (0.0, 0.0024)), segments=14,
        center=pos, rotation=tuple(UP.rotation_difference(normal).to_euler("XYZ")), close_bottom=True,
        mat=mat, auto_smooth_deg=55.0,
    )
    across = normal.cross(clock)
    corners = ((1, 1), (-1, 1), (-1, -1), (1, -1))
    slot = [
        [pos + normal * h + clock * (0.008 * a) + across * (0.0006 * b) for a, b in corners]
        for h in (0.0011, 0.0060)
    ]
    boolean_cut(screw, loft("slot_cutter", slot, None))
    return screw


def seat_outline(radius=0.030, per_side=12, arc=6):
    """Slip-seat plan as (point, outward normal) pairs, starting mid-corner, front left."""
    front_x, back_x = side_x(SEAT_FRONT_Y) - 0.0125, side_x(SEAT_BACK_Y) - 0.0125
    corners = [
        Vector(c)
        for c in (
            (-front_x, SEAT_FRONT_Y), (front_x, SEAT_FRONT_Y),
            (back_x, SEAT_BACK_Y), (-back_x, SEAT_BACK_Y),
        )
    ]
    arcs = []
    for i, corner in enumerate(corners):
        e_in = (corner - corners[i - 1]).normalized()
        e_out = (corners[(i + 1) % 4] - corner).normalized()
        n_in, n_out = Vector((e_in.y, -e_in.x)), Vector((e_out.y, -e_out.x))
        centre = corner - (n_in + n_out) * radius / (1 + n_in.dot(n_out))
        start, turn = math.atan2(n_in.y, n_in.x), math.acos(n_in.dot(n_out))
        normals = [
            Vector((math.cos(start + turn * j / arc), math.sin(start + turn * j / arc)))
            for j in range(arc + 1)
        ]
        arcs.append([(centre + n * radius, n) for n in normals])
    samples = []
    straight = per_side - arc
    for i, points in enumerate(arcs):
        (a, normal), (b, _) = points[-1], arcs[(i + 1) % 4][0]
        samples += points + [(a.lerp(b, j / straight), normal) for j in range(1, straight)]
    return samples[arc // 2:] + samples[: arc // 2]


def inset_ring(outline, inset, z):
    return [(q - n * inset).to_3d() + UP * z for q, n in outline]


def cushion(outline, mat):
    """Boxed seat pad: offset rings at the edge, scaled rings on the crown, a quad grid in the middle."""
    k = len(outline) // 4

    def dome(p):
        gauge = max(n.dot(p - SEAT_MID) / n.dot(q - SEAT_MID) for q, n in outline)
        return 0.4665 - 0.0263 * gauge**3

    rings = [inset_ring(outline, inset, z) for inset, z in SEAT_PROFILE]
    for scale in (0.85, 0.70, 0.50):
        plan = [SEAT_MID + (q - SEAT_MID) * scale for q, _ in outline]
        rings.append([Vector((p.x, p.y, dome(p))) for p in plan])

    bm = bmesh.new()
    loops = skin(bm, rings)
    bm.faces.new(loops[0])
    rim = loops[-1]
    grid = {}
    for i in range(k + 1):
        grid[i, 0] = rim[i]
        grid[k, i] = rim[k + i]
        grid[k - i, k] = rim[2 * k + i]
        grid[0, k - i] = rim[(3 * k + i) % (4 * k)]
    for i in range(1, k):
        for j in range(1, k):
            u, v = i / k, j / k
            p = (
                grid[i, 0].co * (1 - v) + grid[i, k].co * v
                + grid[0, j].co * (1 - u) + grid[k, j].co * u
                - grid[0, 0].co * (1 - u) * (1 - v) - grid[k, 0].co * u * (1 - v)
                - grid[0, k].co * (1 - u) * v - grid[k, k].co * u * v
            )
            grid[i, j] = bm.verts.new((p.x, p.y, dome(p.xy)))
    for i in range(k):
        for j in range(k):
            bm.faces.new((grid[i, j], grid[i + 1, j], grid[i + 1, j + 1], grid[i, j + 1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return new_mesh_object("seat_cushion", bm, mat=mat, auto_smooth_deg=80.0, weighted_normal=False)


def welt(outline, mat):
    """Piping cord closed on itself around the seat seam."""
    rings = []
    for q, n in outline:
        centre, out = q.to_3d() + UP * WELT_Z, n.to_3d()
        angles = [math.tau * i / 6 for i in range(6)]
        rings.append([centre + out * (WELT_R * math.cos(a)) + UP * (WELT_R * math.sin(a)) for a in angles])
    return loft("seat_welt", rings, mat, closed=True, smooth=80.0, weighted=False)


def saddle_stitches(outer, inner, pitch, mat):
    """Waxed thread stitches seated on the flange between two seat rings, ends dipping into the leather.

    Each is a blunt-ended grain with every upper face within 60 degrees of vertical: the atlas
    unwrap then keeps the visible thread on one island instead of slivers too thin to hold a texel.
    """
    half_l, shoulder, half_w = 0.0055, 0.0047, 0.0013
    plan = (
        (half_l, 0.0), (shoulder, half_w), (-shoulder, half_w),
        (-half_l, 0.0), (-shoulder, -half_w), (shoulder, -half_w),
    )
    path = [a.lerp(b, 0.6) for a, b in zip(outer + outer[:1], inner + inner[:1])]
    lengths = [(b - a).length for a, b in zip(path, path[1:])]
    total = sum(lengths)
    slope = (outer[0].z - inner[0].z) / (outer[0] - inner[0]).to_2d().length

    def at(s):
        s %= total
        for a, b, length in zip(path, path[1:], lengths):
            if s <= length:
                return a.lerp(b, s / length)
            s -= length
        return path[-1]

    bm = bmesh.new()
    count = round(total / pitch)
    for i in range(count):
        s = total * i / count
        along = (at(s + half_l) - at(s - half_l)).normalized()
        across = (along.cross(UP) + UP * slope).normalized()
        lift = across.cross(along)
        base = at(s) - lift * 0.0002
        rim = [bm.verts.new(base + along * x + across * y) for x, y in plan]
        crown = bm.verts.new(base + lift * 0.0010)
        for j in range(6):
            bm.faces.new((rim[j - 1], rim[j], crown))
        bm.faces.new((rim[5], rim[0], rim[1]))
        bm.faces.new((rim[1], rim[2], rim[4], rim[5]))
        bm.faces.new((rim[2], rim[3], rim[4]))
    bm.normal_update()
    assert min(abs(f.normal.z) for f in bm.faces) > 0.5, "stitch faces too steep for a single UV island"
    return new_mesh_object("saddle_stitches", bm, mat=mat, auto_smooth_deg=180.0, weighted_normal=False)


def glide(x, y, mat):
    """Floor glide let into the end grain of the foot."""
    rings = []
    for z, r in ((0.0, 0.0078), (0.0010, 0.0086), (0.0060, 0.0086)):
        angles = [math.tau * i / 10 for i in range(10)]
        rings.append([Vector((x + r * math.cos(a), y + r * math.sin(a), z)) for a in angles])
    return loft("floor_glide", rings, mat)


def build() -> dict:
    upright = mat_wood("walnut_upright", species="walnut", finish="satin", wear=0.12, grain_axis="Z", seed=1.0)
    crosswise = mat_wood("walnut_crosswise", species="walnut", finish="satin", wear=0.12, grain_axis="X", seed=2.0)
    lengthwise = mat_wood("walnut_lengthwise", species="walnut", finish="satin", wear=0.12, grain_axis="Y", seed=3.0)
    cognac = mat_leather("cognac_leather", color=(0.34, 0.105, 0.028), wear=0.14, seed=4.0)
    piping = mat_leather("cognac_piping", color=(0.23, 0.066, 0.018), wear=0.18, seed=5.0)
    brass = mat_metal("brass_screws", kind="brass", wear=0.10, seed=6.0)
    thread = mat_plastic("waxed_thread", color=(0.78, 0.62, 0.40), roughness=0.72, seed=7.0)
    cambric = mat_fabric("black_cambric", color=(0.035, 0.033, 0.032), weave="canvas", seed=8.0)
    rubber = mat_rubber("glide_rubber", seed=9.0)

    objects = []
    apron_z = RIM_Z - APRON_H / 2
    cleat_z = CLEAT_Z - 0.007

    fx, fy, f_size = front_axis(STRETCHER_Z)
    rx, ry, _, r_depth = post_axis(STRETCHER_Z)
    y0, y1 = fy + f_size / 2 - 0.003, ry - r_depth / 2 + 0.003

    for side in (1, -1):
        objects += [front_leg(side, upright), rear_post(side, upright)]
        objects.append(rail(
            "side_apron", (side * side_x(-0.210), -0.210, apron_z), (side * side_x(0.166), 0.166, apron_z),
            APRON_H, APRON_T, lengthwise, tenons=(0.009, 0.012), arch=0.012, spans=8,
        ))
        # the front tenon runs through the leg and stands 1.5 mm proud
        objects.append(rail(
            "side_stretcher", (side * fx, y0, STRETCHER_Z), (side * rx, y1, STRETCHER_Z),
            0.030, 0.018, lengthwise, tenons=(f_size - 0.0015, 0.014),
        ))
        objects.append(rail(
            "seat_cleat", (side * (side_x(-0.155) - 0.0165), -0.155, cleat_z),
            (side * (side_x(0.115) - 0.0165), 0.115, cleat_z), 0.014, 0.013, lengthwise,
        ))
        for y, y_in, x_in in ((-0.217, -0.155, 0.140), (0.177, 0.115, 0.115)):
            corner = ((side * x_in, y), (side * (side_x(y) - 0.009), y), (side * (side_x(y_in) - 0.009), y_in))
            objects.append(corner_block(corner, crosswise))
        for x, y in (front_axis(0.0)[:2], post_axis(0.0)[:2]):
            objects.append(glide(side * x, y, rubber))

    objects.append(rail(
        "front_apron", (-0.194, -0.226, apron_z), (0.194, -0.226, apron_z),
        APRON_H, APRON_T, crosswise, tenons=(0.016, 0.016), arch=0.012, spans=8,
    ))
    objects.append(rail(
        "rear_apron", (-0.168, 0.186, apron_z), (0.168, 0.186, apron_z),
        APRON_H, APRON_T, crosswise, tenons=(0.016, 0.016), arch=0.012, spans=8,
    ))
    for y, half in ((-0.2095, 0.140), (0.1695, 0.115)):
        objects.append(rail("seat_cleat", (-half, y, cleat_z), (half, y, cleat_z), 0.014, 0.013, crosswise))

    cross_x = fx + (rx - fx) * (CROSS_Y - y0) / (y1 - y0) - 0.006
    objects.append(rail(
        "cross_stretcher", (-cross_x, CROSS_Y, STRETCHER_Z), (cross_x, CROSS_Y, STRETCHER_Z),
        0.026, 0.018, crosswise, tenons=(0.0165, 0.0165),
    ))

    for name, *shape, end_r, screw_offsets in SLATS:
        objects.append(slat(name, shape, end_r, crosswise))
        for side in (1, -1):
            centre, up, back, _ = slat_section(*shape, side * post_axis(shape[0])[0])
            for offset in screw_offsets:
                objects.append(brass_screw(centre + up * offset - back * SLAT_T / 2, -back, up, brass))

    outline = seat_outline()
    objects.append(cushion(outline, cognac))
    objects.append(welt(outline, piping))
    objects.append(loft("dust_cover", [inset_ring(outline[::2], 0.019, z) for z in (0.4085, 0.4115)], cambric))
    # built last: a later, darker part's bake margin would overwrite the cream padding around the thread
    flange = [inset_ring(outline, *SEAT_PROFILE[i]) for i in (SEAM_RING - 1, SEAM_RING)]
    objects.append(saddle_stitches(*flange, 0.015, thread))

    return {"objects": objects, "glass_objects": []}
