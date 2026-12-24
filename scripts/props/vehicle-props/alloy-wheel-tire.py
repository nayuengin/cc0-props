"""Five twin-spoke alloy wheel with a radial tire, standing upright. CC0 1.0."""

import math

import bmesh

from pipeline.craft_lib import make_swept_tube, new_mesh_object
from pipeline.pbr_materials import mat_metal, mat_plastic, mat_rubber

PROP_META = {
    "id": "alloy-wheel-tire",
    "name_ja": "5本スポークアルミホイール付きタイヤ",
    "name_en": "5-Spoke Alloy Wheel & Radial Tire",
    "category": "vehicle-props",
    "budget_tier": "medium",
    "tex_res": 1024,
    "tags": [
        "タイヤ", "アルミホイール", "ツインスポーク", "自動車部品", "ガレージ", "整備工場",
        "tire", "alloy wheel", "twin spoke", "car part", "garage", "workshop",
    ],
    "description_ja": (
        "5組のツインスポークをもつアルミホイールに、ラジアルタイヤを組み付けた自動車用ホイールです。"
        "タイヤの縦溝とショルダーブロックは立体で作り、接地面はわずかにつぶれて地面に沿います。"
        "ホイール中央には一段くぼんだキャップ、ボルト穴の奥には5個のナット、"
        "リムの内側には真鍮のエアバルブが付いています。"
        "ガレージや整備工場、カー用品店の小物に使えます。"
    ),
    "description_en": (
        "A car wheel with five pairs of cast alloy spokes and a mounted radial tire. The tread "
        "grooves and shoulder blocks are modeled in relief, and the contact patch is slightly "
        "flattened where it meets the ground. Details include a recessed center cap, five lug nuts "
        "set deep in their bolt pockets and a brass valve stem. Made for garages, workshops and "
        "auto parts stores."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("hub_cap_lug_pockets", (0.0, -0.066, 0.317), (0.10, -0.30, 0.09)),
        ("spoke_rim_joint_valve", (0.085, -0.092, 0.495), (0.05, -0.30, 0.04)),
        ("tread_grooves_shoulder_lugs", (0.16, -0.05, 0.595), (0.20, -0.22, 0.22)),
        ("ground_contact_patch", (0.0, -0.09, 0.015), (0.20, -0.32, 0.08)),
    ],
    "cross_sections": [
        ("carcass_rim_spoke_hub", "X", 0.0235),
        ("hub_pockets_and_nuts", "Y", -0.056),
    ],
}

AXLE_Z = 0.3165  # 5.5 mm below the 0.322 m tread radius, so the tread flattens onto z=0
RING_SEGS = 48  # every visible tire ring; also the shoulder blocks per side
RIM_SEGS = 56
TOE_SEGS, CAVITY_SEGS, WELL_SEGS = 16, 12, 14  # buried rings, seen only in section

# Rings spun around the axle; -Y is the outboard face.
# Ribs between the two outer groove floors: (radius, y, skew in degrees).
TREAD_RINGS = (
    (0.3140, -0.0515, 3.1), (0.3212, -0.0465, 0.0), (0.3220, -0.0050, 0.0), (0.3140, 0.0, 0.0),
    (0.3220, 0.0050, 0.0), (0.3212, 0.0465, 0.0), (0.3140, 0.0515, 3.1),
)
# (radius, y, segments)
CARCASS_RINGS = (
    # inboard sidewall and bead toe
    (0.2870, 0.1115, RING_SEGS), (0.2500, 0.1150, RING_SEGS), (0.2235, 0.0945, TOE_SEGS),
    # air cavity
    (0.2500, 0.1000, CAVITY_SEGS), (0.3030, 0.0860, CAVITY_SEGS),
    (0.3030, -0.0860, CAVITY_SEGS), (0.2500, -0.1000, CAVITY_SEGS),
    # outboard bead toe, raised rim protector and sidewall
    (0.2235, -0.0960, TOE_SEGS), (0.2515, -0.1150, RING_SEGS), (0.2560, -0.1112, RING_SEGS),
    (0.2870, -0.1115, RING_SEGS),
)
RIM_RINGS = (
    (0.2362, -0.1070, RIM_SEGS), (0.2295, -0.1100, RIM_SEGS), (0.2225, -0.1060, RIM_SEGS),
    (0.2135, -0.0880, RIM_SEGS), (0.2065, 0.0750, RIM_SEGS), (0.2240, 0.1085, RIM_SEGS),
    (0.2362, 0.1060, RIM_SEGS), (0.2235, 0.0800, WELL_SEGS), (0.2235, -0.0800, WELL_SEGS),
)

# Shoulder blocks and the lateral grooves between them: (radius, |y|, skew in degrees).
BLOCK_INNER, BLOCK_OUTER = (0.3205, 0.0565, 2.8), (0.3168, 0.0925, 0.5)
LATERAL_FLOOR = (0.3085, 0.0955, 0.3)
LATERAL_HALF_GAP = 0.9

PAIR_ANGLES = tuple(math.radians(90 + 72 * k) for k in range(5))
POCKET_ANGLES = tuple(a + math.radians(36) for a in PAIR_ANGLES)
SPOKE_BEVEL, SPOKE_DRAFT = 0.003, 0.0025
# (front radius, back radius, offset from pair axis, width, face y, back y)
SPOKE_STATIONS = (
    # cast fillet growing out of the hub, just under its face
    (0.0700, 0.0700, 0.0200, 0.0380, -0.0675, -0.0255),
    (0.0840, 0.0840, 0.0206, 0.0265, -0.0668, -0.0295),
    (0.1010, 0.1010, 0.0214, 0.0225, -0.0664, -0.0328),
    # cast fillet spreading into the rim barrel and lip
    (0.1890, 0.1860, 0.0272, 0.0212, -0.0860, -0.0585),
    (0.2085, 0.2045, 0.0289, 0.0240, -0.0930, -0.0625),
    (0.2225, 0.2150, 0.0300, 0.0395, -0.1000, -0.0595),
)

HUB_FACE_Y, HUB_BACK_Y = -0.068, -0.024
HUB_R, HUB_BEVEL, HUB_SEGS = 0.077, 0.0035, 30
BORE_SEGS = 28  # shared by the bore and the cap pressed into it
BORE = ((0.0330, HUB_FACE_Y), (0.0330, HUB_BACK_Y - 0.0045), (0.0375, HUB_BACK_Y))
# Conical lug seats narrow into 15 mm stud holes that open on the rear mounting pad.
BOLT_CIRCLE_R, POCKET_R, STUD_R, SEAT_Y = 0.0545, 0.0138, 0.0075, -0.037
NUT = ((0.0107, -0.0415), (0.0107, -0.0583), (0.0088, -0.0605))
CAP = ((0.0352, -0.0600), (0.0280, -0.0620), (0.0258, -0.0648))
CAP_APEX_Y = -0.0664

VALVE_ANGLE = math.radians(54)
# (distance along the stem, radius)
VALVE_GROMMET = ((-0.006, 0.0062), (0.003, 0.0062), (0.014, 0.0042))
VALVE_STEM = ((0.008, 0.0032), (0.0240, 0.0032), (0.0245, 0.0044), (0.034, 0.0044), (0.036, 0.0030))


def polar(r, angle, y):
    return (r * math.cos(angle), y, AXLE_Z + r * math.sin(angle))


def circle(bm, r, y, segs, centre=(0.0, 0.0), skew=0.0):
    angles = [math.tau * i / segs + math.radians(skew) for i in range(segs)]
    return [
        bm.verts.new((centre[0] + r * math.cos(a), y, AXLE_Z + centre[1] + r * math.sin(a)))
        for a in angles
    ]


def bridge(bm, a, b):
    """Skin two closed loops; loops of unequal length are zipped with triangles."""
    if len(a) == len(b):
        for i, vert in enumerate(a):
            j = (i + 1) % len(a)
            bm.faces.new((vert, a[j], b[j], b[i]))
        return
    i = j = 0
    while i < len(a) or j < len(b):
        va, vb = a[i % len(a)], b[j % len(b)]
        # Advance along whichever loop has the nearer edge midpoint.
        if (2 * i + 1) * len(b) <= (2 * j + 1) * len(a):
            i += 1
            bm.faces.new((va, a[i % len(a)], vb))
        else:
            j += 1
            bm.faces.new((va, b[j % len(b)], vb))


def skin(bm, loops):
    for a, b in zip(loops, loops[1:]):
        bridge(bm, a, b)


def loft(bm, loops):
    """Skin vertex loops, cap both ends and return the last cap."""
    skin(bm, loops)
    bm.faces.new(loops[0])
    return bm.faces.new(loops[-1])


def fill_flat(bm, loops):
    """Triangulate a planar outline (first loop) with holes (remaining loops)."""
    edges = [
        bm.edges.get((loop[i], loop[(i + 1) % len(loop)]))
        for loop in loops for i in range(len(loop))
    ]
    bmesh.ops.triangle_fill(bm, use_beauty=True, use_dissolve=False, edges=edges)


def finish(name, bm, mat, smooth=35.0):
    for vert in bm.verts:
        vert.co.z = max(vert.co.z, 0.0)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth)


def mould_shoulder(bm, side, groove, sidewall):
    """Blocks split by V-cut lateral grooves that run from the outer groove onto the sidewall."""
    pitch = 360.0 / RING_SEGS

    def vert(row, i, offset=0.0):
        r, y, skew = row
        return bm.verts.new(polar(r, math.radians(i * pitch + skew + offset), side * y))

    floors = [vert(LATERAL_FLOOR, i) for i in range(RING_SEGS)]
    for i in range(RING_SEGS):
        j = (i + 1) % RING_SEGS
        inner, outer = (
            [vert(row, i, LATERAL_HALF_GAP), vert(row, i, pitch - LATERAL_HALF_GAP)]
            for row in (BLOCK_INNER, BLOCK_OUTER)
        )
        for face in (
            (groove[i], groove[j], inner[1], inner[0]),  # outer groove wall
            (inner[0], inner[1], outer[1], outer[0]),  # block top
            (outer[0], outer[1], sidewall[j], sidewall[i]),  # shoulder
            (groove[i], inner[0], outer[0], floors[i]),  # lateral groove walls
            (groove[j], floors[j], outer[1], inner[1]),
            (floors[i], outer[0], sidewall[i]),  # run-out, flush with the sidewall
            (floors[j], sidewall[j], outer[1]),
        ):
            bm.faces.new(face)


def make_tire(mat):
    """One closed casing with every groove moulded into the tread."""
    bm = bmesh.new()
    tread = [circle(bm, r, y, RING_SEGS, skew=skew) for r, y, skew in TREAD_RINGS]
    carcass = [circle(bm, *ring) for ring in CARCASS_RINGS]
    skin(bm, tread)
    skin(bm, carcass)
    mould_shoulder(bm, 1, tread[-1], carcass[0])
    mould_shoulder(bm, -1, tread[0], carcass[-1])
    # Block and rib edges (about 60 deg) shade round like moulded rubber; groove floors and the
    # rim protector (70 deg and up) stay crisp.
    return finish("tire_casing", bm, mat, smooth=66.0)


def make_rim(mat):
    bm = bmesh.new()
    rings = [circle(bm, *ring) for ring in RIM_RINGS]
    skin(bm, [*rings, rings[0]])
    return finish("rim", bm, mat, smooth=60.0)


def make_spokes(mat):
    """Ten chamfered beams that flare into the hub and into the rim's inner wall."""
    bm = bmesh.new()
    for angle in PAIR_ANGLES:
        for twin in (-1, 1):
            loops = []
            for r_front, r_back, offset, width, face_y, back_y in SPOKE_STATIONS:
                half = width / 2
                corners = (
                    (-half + SPOKE_BEVEL, face_y, r_front),
                    (-half, face_y + SPOKE_BEVEL, r_front),
                    (-half + SPOKE_DRAFT, back_y, r_back),
                    (half - SPOKE_DRAFT, back_y, r_back),
                    (half, face_y + SPOKE_BEVEL, r_front),
                    (half - SPOKE_BEVEL, face_y, r_front),
                )
                loops.append([
                    bm.verts.new(polar(r, angle + math.asin((twin * offset + lateral) / r), y))
                    for lateral, y, r in corners
                ])
            loft(bm, loops)
    return finish("twin_spokes", bm, mat)


def make_hub(mat):
    """Hub disc with a chamfered center bore and five lug seats drilled through to the back."""
    bm = bmesh.new()
    face_edge = circle(bm, HUB_R - HUB_BEVEL, HUB_FACE_Y, HUB_SEGS)
    side_front = circle(bm, HUB_R, HUB_FACE_Y + HUB_BEVEL, HUB_SEGS)
    side_back = circle(bm, HUB_R, HUB_BACK_Y, HUB_SEGS)
    bore = [circle(bm, r, y, BORE_SEGS) for r, y in BORE]
    skin(bm, [face_edge, side_front, side_back])
    skin(bm, bore)
    front_holes, back_holes = [bore[0]], [bore[-1]]
    for angle in POCKET_ANGLES:
        centre = (BOLT_CIRCLE_R * math.cos(angle), BOLT_CIRCLE_R * math.sin(angle))
        mouth = circle(bm, POCKET_R, HUB_FACE_Y, 16, centre)
        seat = circle(bm, STUD_R, SEAT_Y, 10, centre)
        stud_hole = circle(bm, STUD_R, HUB_BACK_Y, 10, centre)
        skin(bm, [mouth, seat, stud_hole])
        front_holes.append(mouth)
        back_holes.append(stud_hole)
    fill_flat(bm, [face_edge, *front_holes])
    fill_flat(bm, [side_back, *back_holes])
    return finish("hub", bm, mat, smooth=40.0)


def make_center_cap(face_mat, back_mat):
    bm = bmesh.new()
    face = loft(bm, [circle(bm, r, y, BORE_SEGS) for r, y in CAP])
    apex = bmesh.ops.poke(bm, faces=[face])["verts"][0]
    apex.co.y = CAP_APEX_Y
    cap = finish("center_cap", bm, face_mat)
    # Only the face is chromed; the bare moulding shows through the bore from behind.
    cap.data.materials.append(back_mat)
    max(cap.data.polygons, key=lambda poly: poly.loop_total).material_index = 1
    return cap


def make_lug_nuts(mat):
    bm = bmesh.new()
    for angle in POCKET_ANGLES:
        centre = (BOLT_CIRCLE_R * math.cos(angle), BOLT_CIRCLE_R * math.sin(angle))
        loft(bm, [circle(bm, r, y, 6, centre) for r, y in NUT])
    return finish("lug_nuts", bm, mat)


def make_valve_part(name, stations, mat):
    """Turned part on the valve axis, which leans outboard from the barrel wall."""
    points = [polar(0.2122 - 0.92 * s, VALVE_ANGLE, -0.074 - 0.39 * s) for s, _ in stations]
    return make_swept_tube(name, points, [r for _, r in stations], ring_segs=10, mat=mat)


def build() -> dict:
    rubber = mat_rubber("tire_rubber", color=(0.050, 0.052, 0.055), seed=2.0)
    # Rim, spokes and hub are one casting, so they share one alloy with no tone step at the fillets.
    alloy = mat_metal(
        "wheel_alloy", kind="aluminum", color=(0.74, 0.75, 0.765), roughness=0.30, wear=0.08, seed=4.0,
    )
    cap_chrome = mat_metal("cap_chrome", kind="chrome", roughness=0.14, wear=0.05, seed=8.0)
    cap_plastic = mat_plastic("cap_plastic", color=(0.035, 0.035, 0.038), roughness=0.55, seed=8.5)
    nut_steel = mat_metal(
        "nut_steel", kind="brushed_steel", color=(0.36, 0.37, 0.39), roughness=0.34, wear=0.18, seed=9.0,
    )
    brass = mat_metal("valve_brass", kind="brass", roughness=0.30, wear=0.12, seed=12.0)
    return {
        "objects": [
            make_tire(rubber),
            make_rim(alloy),
            make_spokes(alloy),
            make_hub(alloy),
            make_center_cap(cap_chrome, cap_plastic),
            make_lug_nuts(nut_steel),
            make_valve_part("valve_grommet", VALVE_GROMMET, rubber),
            make_valve_part("valve_stem", VALVE_STEM, brass),
        ],
        "glass_objects": [],
    }
