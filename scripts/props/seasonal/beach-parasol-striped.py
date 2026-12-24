"""Striped canvas patio and beach parasol on a cast-stone base.

Original procedural geometry, released under CC0 1.0. Front faces -Y, units are metres.
"""

import math

import bmesh
import bpy
from mathutils import Vector

from pipeline.craft_lib import (
    make_bolt_or_rivet,
    make_lathe,
    make_swept_tube,
    new_mesh_object,
)
from pipeline.pbr_materials import mat_fabric, mat_metal, mat_stone, mat_wood

PROP_META = {
    "id": "beach-parasol-striped",
    "name_ja": "ストライプ・ウッドビーチパラソル（台座付き）",
    "name_en": "Striped Canvas Patio & Beach Parasol",
    "category": "seasonal",
    "budget_tier": "furniture",
    "tex_res": 2048,
    "tags": [
        "パラソル", "ビーチ", "日よけ", "夏", "海", "テラス", "カフェ", "ストライプ",
        "parasol", "umbrella", "beach", "patio", "summer", "striped", "canvas", "outdoor",
    ],
    "description_ja": (
        "クリームとテラコッタの縞模様が映える、高さ2.22 mの木製パラソルです。"
        "裾が波形になった8枚はぎの帆布を、8本の親骨と受け骨で支えています。"
        "ろくろ挽きのアッシュ材の支柱は真鍮のスリーブで継ぎ、石の台座に蝶ねじで固定しました。"
        "砂浜やテラス、カフェの席にそのまま置けます。"
    ),
    "description_en": (
        "A 2.22 m wooden parasol with an eight-panel canvas canopy in cream and terracotta stripes "
        "and a scalloped valance. Eight ribs and stretchers fan out from a sliding wooden runner, "
        "a brass sleeve joins the two-piece turned ash pole, and a thumbscrew collar clamps it into "
        "a heavy cast-stone base."
    ),
    "collider_mode": "boxes",
    "closeup_targets": [
        ("stone-base-collar-ground", (0.000, -0.040, 0.090), (0.340, -0.520, 0.260)),
        ("brass-coupler-sleeve", (0.000, 0.000, 1.160), (0.200, -0.340, 0.080)),
        ("runner-hub-stretchers", (0.000, 0.000, 1.520), (0.340, -0.460, -0.140)),
        ("finial-canopy-apex", (0.000, 0.000, 2.130), (0.300, -0.460, 0.240)),
    ],
    "cross_sections": [
        ("pole-runner-rib-axis", "Y", 0.002),  # 2 mm off the plane where two gores meet
        ("base-collar-thumbscrew", "X", 0.002),
    ],
}

RIBS = 8  # on the axes, so a cut through Y=0 shows a full rib, stretcher and hub assembly
RIB_STEP = math.tau / RIBS
APEX_R = 0.028
APEX_Z = 2.110
ROW_R = (APEX_R, 0.330, 0.630, 0.916)  # canvas rows; ribs bend at the same radii
FOLD_R = 0.9225
HEM_R = 0.925
NOTCH_Z = 1.640
SCALLOP_DROP = 0.036
CANVAS_T = 0.003
PANEL_COLS = 6  # two columns per stripe, three stripes per panel
HEM_SPLIT = 3  # hem segments per column; keeps every scallop bend under 12 degrees

RIB_W, RIB_H = 0.014, 0.020
RIB_DEPTH = 0.0024  # rib top below the canvas face, i.e. 0.6 mm into its underside

RUNNER_R, NECK_R, BORE_R = 0.0485, 0.0300, 0.0212
SLOT_W = 0.013  # 1 mm of play on either side of an 11 mm stretcher
PIVOT_Z = 1.5177  # the retaining wire crosses every stretcher here, at the runner rim


def _canvas_z(r):
    """Height of the canvas face along a rib line: a shallow dome that steepens outwards."""
    d = r - APEX_R
    return APEX_Z - 0.25 * d - 0.2264 * d * d


def _below_canvas(r, depth):
    """Point `depth` under the faceted canvas on a rib line plus the local normal, both as (radial, z)."""
    i = next(k for k in range(1, len(ROW_R)) if r <= ROW_R[k])
    r0, r1 = ROW_R[i - 1], ROW_R[i]
    z0, z1 = _canvas_z(r0), _canvas_z(r1)
    tilt = math.atan2(z0 - z1, r1 - r0)
    normal = Vector((math.sin(tilt), math.cos(tilt)))
    return Vector((r, z0 + (z1 - z0) * (r - r0) / (r1 - r0))) - depth * normal, normal


def _in_rib_plane(k, rz):
    """Lift a (radial, z) pair into the vertical plane of rib k."""
    a = k * RIB_STEP
    return Vector((rz[0] * math.cos(a), rz[0] * math.sin(a), rz[1]))


def _loft_bar(name, stations, side, mat):
    """Chamfered rectangular bar through (centre, up, width, height) stations."""
    bm = bmesh.new()
    rings = []
    for centre, up, w, h in stations:
        c = 0.2 * min(w, h)
        x, y = w / 2, h / 2
        outline = [(x, y - c), (x - c, y), (c - x, y), (-x, y - c), (-x, c - y), (c - x, -y), (x - c, -y), (x, c - y)]
        rings.append([bm.verts.new(centre + side * u + up * v) for u, v in outline])
    for a, b in zip(rings, rings[1:]):
        for i in range(8):
            j = (i + 1) % 8
            bm.faces.new((a[i], a[j], b[j], b[i]))
    bm.faces.new(rings[0])
    bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=30.0)


def _ash_along(name, direction):
    """Ash whose grain follows a slanted member; the shared shader only offers the world axes."""
    mat = mat_wood(name, species="ash", finish="satin", wear=0.10, grain_axis="X")
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    taps = [link for link in links if link.from_socket.name in {"Object", "Generated", "Position"}]
    source, sockets = taps[0].from_socket, [link.to_socket for link in taps]
    turn = nodes.new("ShaderNodeMapping")
    turn.inputs["Rotation"].default_value = direction.to_track_quat("X", "Z").inverted().to_euler()
    for socket in sockets:
        links.new(turn.outputs["Vector"], socket)
    links.new(source, turn.inputs["Vector"])
    return mat


def _canvas_ring(r, z, cols):
    """Points round the eight-sided canopy; between ribs the canvas pulls in and sags."""
    points = []
    for i in range(RIBS * cols):
        k, step = divmod(i, cols)
        t = step / cols
        p = _in_rib_plane(k, (r, z)).lerp(_in_rib_plane(k + 1, (r, z)), t)
        slack = 4 * t * (1 - t) * r / HEM_R
        points.append(Vector((p.x * (1 - 0.010 * slack), p.y * (1 - 0.010 * slack), p.z - 0.016 * slack)))
    return points


def _gore(k, skins, cream, terracotta):
    """Canvas panel between ribs k and k + 1: three stripes, closed to a real 3 mm thickness."""
    bm = bmesh.new()

    def lift(ring):
        """This panel's share of a full ring, both rib lines included."""
        span = len(ring) // RIBS
        return [bm.verts.new(ring[(k * span + i) % len(ring)]) for i in range(span + 1)]

    def add(verts, col):
        bm.faces.new(verts).material_index = (k * PANEL_COLS + col) // 2 % 2

    top, under = [[lift(ring) for ring in rings] for rings in skins]
    for apex, first, *rows, hem in (top, under):
        for i in range(0, PANEL_COLS, 2):
            (a, b), (left, mid, right) = apex[i // 2:i // 2 + 2], first[i:i + 3]
            for corners in ((a, left, mid), (a, mid, b), (b, mid, right)):
                add(corners, i)
        for i in range(PANEL_COLS):
            for upper, lower in zip([first, *rows], rows):
                add((upper[i], lower[i], lower[i + 1], upper[i + 1]), i)
            add((rows[-1][i], *hem[i * HEM_SPLIT:(i + 1) * HEM_SPLIT + 1], rows[-1][i + 1]), i)

    # Close the apex, the hem and both sewn edges.
    for i in range(PANEL_COLS // 2):
        add((top[0][i], top[0][i + 1], under[0][i + 1], under[0][i]), 2 * i)
    for i in range(PANEL_COLS * HEM_SPLIT):
        add((top[-1][i], top[-1][i + 1], under[-1][i + 1], under[-1][i]), i // HEM_SPLIT)
    for end, col in ((0, 0), (-1, PANEL_COLS - 1)):
        for j in range(len(top) - 1):
            add((top[j][end], top[j + 1][end], under[j + 1][end], under[j][end]), col)
    assert all(edge.is_manifold for edge in bm.edges), "canvas panel is not closed"

    # Every colour change is a UV seam, so a stripe edge is a mesh edge and never a staircase of texels.
    for edge in bm.edges:
        edge.seam = len({face.material_index for face in edge.link_faces}) > 1

    obj = new_mesh_object(f"canvas_gore_{k}", bm, mat=cream)
    obj.data.materials.append(terracotta)
    assert {p.material_index for p in obj.data.polygons} == {0, 1}, "canvas stripes were lost"
    return obj


def _canopy(cream, terracotta):
    """Eight gores sewn along the rib lines, with a folded edge and a scalloped valance.

    As separate panels they stay below the size at which LOD1 collapses a mesh, which would kink the stripes.
    """
    face_rows = [(r, _canvas_z(r)) for r in ROW_R] + [(FOLD_R, _canvas_z(ROW_R[-1]) - 0.0113)]
    under_rows = [_below_canvas(r, CANVAS_T)[0] for r in ROW_R[:-1]]
    for (r, z), tilt in zip(face_rows[-2:], (45.5, 74.0)):
        a = math.radians(tilt)
        under_rows.append((r - CANVAS_T * math.sin(a), z - CANVAS_T * math.cos(a)))

    stripe = 2 * HEM_SPLIT
    skins = []
    for rows, hem_r in ((face_rows, HEM_R), (under_rows, HEM_R - CANVAS_T)):
        hem = _canvas_ring(hem_r, NOTCH_Z, PANEL_COLS * HEM_SPLIT)
        for i, p in enumerate(hem):
            u = (i % stripe) / stripe
            p.z -= SCALLOP_DROP * 4 * u * (1 - u)
        # Hidden under the finial, the apex only needs a vertex on each stripe edge.
        apex = _canvas_ring(*rows[0], PANEL_COLS // 2)
        skins.append([apex, *(_canvas_ring(r, z, PANEL_COLS) for r, z in rows[1:]), hem])
    return [_gore(k, skins, cream, terracotta) for k in range(RIBS)]


def _runner(walnut, brass):
    """Runner cut from one block with eight through slots, plus the wire that pins a stretcher in each."""

    def land_turns(r):
        """Corners of the land between two slots at radius r, in rib steps from the first slot's centre."""
        cheek = math.asin(SLOT_W / 2 / r) / RIB_STEP
        return cheek, 0.39, 0.61, 1 - cheek

    bm = bmesh.new()
    cheek = land_turns(NECK_R)[0]
    sleeve = [
        [bm.verts.new(_in_rib_plane(k + t, (r, z))) for k in range(RIBS) for t in (-cheek, 0, cheek, 0.5)]
        for r, z in (
            (BORE_R, 1.4650), (NECK_R, 1.4650), (NECK_R, 1.4915), (NECK_R, 1.5400), (NECK_R, 1.5500), (BORE_R, 1.5500),
        )
    ]
    for band, (a, b) in enumerate(zip(sleeve, sleeve[1:] + sleeve[:1])):
        for i in range(len(a)):
            if band == 2 and i % 4 > 1:
                continue  # the lands grow out of the neck here
            j = (i + 1) % len(a)
            bm.faces.new((a[i], a[j], b[j], b[i]))
    for k in range(RIBS):
        foot, head = [[ring[(4 * k + i) % len(ring)] for i in (2, 3, 4)] for ring in sleeve[2:4]]
        land = [
            [bm.verts.new(_in_rib_plane(k + t, (r, z))) for t in land_turns(r)]
            for r, z in ((0.0463, 1.4980), (RUNNER_R, 1.5005), (RUNNER_R, 1.5315), (0.0463, 1.5340))
        ]
        for a, b in zip(land, land[1:]):
            for i in range(3):
                bm.faces.new((a[i], a[i + 1], b[i + 1], b[i]))
        for neck, edge in ((foot, land[0]), (head, land[-1])):
            bm.faces.new((neck[0], edge[0], edge[1], neck[1]))
            bm.faces.new((neck[1], edge[1], edge[2]))
            bm.faces.new((neck[1], edge[2], edge[3], neck[2]))
        for side in (0, -1):
            bm.faces.new((foot[side], *(row[side] for row in land), head[side]))
    assert all(edge.is_manifold for edge in bm.edges), "runner is not closed"
    hub = new_mesh_object("runner_hub", bm, mat=walnut, auto_smooth_deg=25.0)

    # Half sunk in the lands like a wire sprung into a turned groove; four smooth-shaded sides read as round.
    bm = bmesh.new()
    section = ((-0.0016, 0.0), (-0.0001, -0.0015), (0.0014, 0.0), (-0.0001, 0.0015))
    hoops = [
        [bm.verts.new(_in_rib_plane(k + t, (RUNNER_R + r, PIVOT_Z + z))) for r, z in section]
        for k in range(RIBS) for t in land_turns(RUNNER_R)
    ]
    for a, b in zip(hoops, hoops[1:] + hoops[:1]):
        for i in range(4):
            bm.faces.new((a[i - 1], a[i], b[i], b[i - 1]))
    return [hub, new_mesh_object("runner_wire", bm, mat=brass, auto_smooth_deg=100.0)]


def _rib_assembly(k, brass, canvas):
    """One rib with its canvas pocket, stretcher and hinge pin."""
    side = _in_rib_plane(k, (0.0, 0.0)) + Vector((-math.sin(k * RIB_STEP), math.cos(k * RIB_STEP), 0.0))
    mid = RIB_DEPTH + RIB_H / 2

    rib_line = [_below_canvas(r, mid) for r in ROW_R[:-1] + (0.895,)]
    rib_dir = _in_rib_plane(k, rib_line[-1][0] - rib_line[0][0])
    rib = _loft_bar(
        f"rib_{k}",
        [(_in_rib_plane(k, c), _in_rib_plane(k, up), RIB_W, RIB_H) for c, up in rib_line],
        side, _ash_along(f"ash_rib_{k}", rib_dir),
    )

    # The pocket swallows the rib end and closes against the inside of the valance.
    start, start_up = _below_canvas(0.866, CANVAS_T + 0.0135)
    edge_z = _canvas_z(ROW_R[-1])
    head, heel = Vector((0.9138, edge_z - 0.0024)), Vector((0.9196, edge_z - 0.0284))
    pocket = _loft_bar(
        f"rib_pocket_{k}",
        [
            (_in_rib_plane(k, start), _in_rib_plane(k, start_up), 0.021, 0.027),
            (_in_rib_plane(k, (head + heel) / 2), _in_rib_plane(k, (head - heel).normalized()), 0.012, (head - heel).length),
        ],
        side, canvas,
    )

    # Hung on the runner wire with its heel 0.8 mm clear of the slot floor; head 10 mm inside the rib.
    pivot, tip = Vector((RUNNER_R, PIVOT_Z)), _below_canvas(0.486, mid)[0]
    run = (tip - pivot).normalized()
    heel = pivot - 0.0169 * run
    up = _in_rib_plane(k, (-run.y, run.x))
    stretcher = _loft_bar(
        f"stretcher_{k}",
        [(_in_rib_plane(k, p), up, 0.011, 0.016) for p in (heel, tip)],
        side, _ash_along(f"ash_stretcher_{k}", _in_rib_plane(k, run)),
    )
    hinge = _in_rib_plane(k, tip - 0.005 * run)
    pin = make_swept_tube(
        f"hinge_pin_{k}", [hinge - side * 0.0105, hinge + side * 0.0105], [0.003, 0.003], ring_segs=8, mat=brass
    )
    return [rib, pocket, stretcher, pin]


def _thumbscrew(brass):
    """Wing screw threaded through a boss on the collar until its tip bites the pole."""
    z = 0.150
    boss = make_swept_tube(
        "collar_boss", [(0.0, y, z) for y in (-0.0240, -0.0372, -0.0390)], [0.0100, 0.0100, 0.0084], ring_segs=16, mat=brass
    )
    shaft = make_swept_tube(
        "thumbscrew_shaft", [(0.0, y, z) for y in (-0.0180, -0.0685, -0.0700)], [0.0050, 0.0050, 0.0038], ring_segs=12, mat=brass
    )
    turn = math.radians(24)
    across, lift = Vector((math.cos(turn), 0.0, math.sin(turn))), Vector((-math.sin(turn), 0.0, math.cos(turn)))
    half = [(0.0240, 0.0075, 0.0042), (0.0205, 0.0130, 0.0048), (0.0145, 0.0155, 0.0052), (0.0075, 0.0125, 0.0060)]
    outline = [(-x, w, h) for x, w, h in half] + [(x, w, h) for x, w, h in reversed(half)]
    centre = Vector((0.0, -0.0600, z))
    wing = _loft_bar(
        "thumbscrew_wing", [(centre + across * x, lift, w, h) for x, w, h in outline], Vector((0.0, 1.0, 0.0)), brass
    )
    return [boss, shaft, wing]


def build() -> dict:
    stone = mat_stone("cast_stone", kind="concrete", color=(0.60, 0.57, 0.52), seed=3.0)
    ash = mat_wood("ash_turned", species="ash", finish="satin", wear=0.10, grain_axis="Z", seed=2.0)
    walnut = mat_wood("walnut_turned", species="walnut", finish="satin", wear=0.10, grain_axis="Z", seed=4.0)
    brass = mat_metal("brushed_brass", kind="brass", roughness=0.34, wear=0.12, seed=1.0)
    cream = mat_fabric("canvas_cream", color=(0.86, 0.80, 0.68), weave="canvas", seed=5.0)
    terracotta = mat_fabric("canvas_terracotta", color=(0.62, 0.22, 0.12), weave="canvas", seed=6.0)
    # The default margin samples across the seam, i.e. the other stripe's colour; repeat each stripe's own instead.
    bpy.context.scene.render.bake.margin_type = "EXTEND"

    def turned(name, profile, mat, segments=30, ring=False):
        """Lathe part: `ring` closes the section into a bored sleeve, otherwise both ends are capped."""
        return make_lathe(
            name, profile + profile[:1] if ring else profile, segments=segments,
            close_bottom=not ring, close_top=not ring, mat=mat,
        )

    objects = [
        turned("stone_base", [
            (0.2420, 0.0000), (0.2500, 0.0080), (0.2500, 0.0440), (0.2480, 0.0530), (0.2420, 0.0600),
            (0.2330, 0.0640), (0.1000, 0.0815), (0.0750, 0.0840),
        ], stone, segments=40),
        turned("base_collar", [
            (0.0206, 0.0780), (0.0600, 0.0780), (0.0600, 0.0870), (0.0580, 0.0893), (0.0310, 0.0905), (0.0270, 0.0950),
            (0.0270, 0.2040), (0.0296, 0.2075), (0.0296, 0.2190), (0.0278, 0.2225), (0.0206, 0.2225),
        ], brass, ring=True),
        turned("pole_lower", [
            (0.0200, 0.0300), (0.0200, 0.2560), (0.0232, 0.2600), (0.0250, 0.2670), (0.0232, 0.2740), (0.0205, 0.2780),
            (0.0205, 1.0500), (0.0180, 1.0560), (0.0200, 1.0620), (0.0200, 1.1800),
        ], ash),
        # A turned spigot drops 40 mm into the lower pole behind the sleeve.
        turned("pole_upper", [
            (0.0120, 1.1400), (0.0120, 1.1795), (0.0200, 1.1795), (0.0200, 1.4500), (0.0178, 2.0300), (0.0178, 2.1210),
        ], ash),
        turned("coupler_sleeve", [
            (0.0196, 1.1080), (0.0255, 1.1080), (0.0265, 1.1120), (0.0240, 1.1180),
            (0.0240, 1.2420), (0.0265, 1.2480), (0.0255, 1.2520), (0.0196, 1.2520),
        ], brass, ring=True),
        # Cross pin through sleeve, lower pole and spigot.
        make_swept_tube("coupler_pin", [(0.0, y, 1.1600) for y in (-0.0252, 0.0252)], 0.0032, ring_segs=8, mat=brass),
        *_runner(walnut, brass),
        make_swept_tube(
            "runner_stop_pin", [(x, 0.0, 1.4617) for x in (-0.0370, -0.0360, 0.0360, 0.0370)],
            [0.0026, 0.0035, 0.0035, 0.0026], ring_segs=12, mat=brass,
        ),
        turned("crown_hub", [
            (0.0270, 2.0350), (0.0330, 2.0480), (0.0490, 2.0635), (0.0495, 2.0985), (0.0400, 2.1040),
        ], walnut),
        turned("finial", [
            (0.0520, 2.0993), (0.0540, 2.1038), (0.0520, 2.1088),
            # cove, then acorn: every bend stays within 16 degrees
            (0.03038, 2.11888), (0.02428, 2.12400), (0.01972, 2.13052), (0.01700, 2.13799), (0.01630, 2.14592),
            (0.02214, 2.15599), (0.02558, 2.16928), (0.02537, 2.18121), (0.02123, 2.19519), (0.01064, 2.21213),
            (0.00200, 2.22000),
        ], walnut, segments=24),
        *_thumbscrew(brass),
        *_canopy(cream, terracotta),
    ]
    for i in range(4):
        a = math.radians(45 + 90 * i)
        objects.append(make_bolt_or_rivet(
            f"flange_bolt_{i}", 0.0065, 0.0042, 0.0030, 0.0200,
            (0.045 * math.cos(a), 0.045 * math.sin(a), 0.0897), normal=(0.0, 0.0, 1.0), style="hex", mat=brass,
        ))
    for k in range(RIBS):
        objects += _rib_assembly(k, brass, cream)
    # Explicit boxes: eight gores exceed the automatic box limit, whose fallback hull would fill the shade below.
    collider_boxes = [
        ((0.0, 0.0, 0.042), (0.500, 0.500, 0.084)),  # base
        ((0.0, 0.0, 0.836), (0.054, 0.054, 1.504)),  # pole
        ((0.0, 0.0, 1.849), (1.850, 1.850, 0.522)),  # canopy
    ]
    return {"objects": objects, "glass_objects": [], "collider_boxes": collider_boxes}
