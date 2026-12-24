"""Walnut Nordic Dining Table - original procedural prop, CC0 1.0.

Load path: glued-up top -> mitred apron frame -> leg shoulders -> brass cuffs flat on the floor.
Each leg is one piece: the apron bears on its shoulder while a notched post rises
inside the mitred corner, where a bent steel brace plate and two bolts clamp it.
"""

import math
from bisect import bisect
from itertools import accumulate

import bmesh
import bpy
from mathutils import Vector

from pipeline.craft_lib import (
    make_beveled_box,
    make_bolt_or_rivet,
    make_lathe,
    make_mortise_member,
    new_mesh_object,
    normalize_prop,
    unwrap_prop_uvs,
)
from pipeline.pbr_materials import mat_metal, mat_wood

PROP_META = {
    "id": "nordic-dining-table-walnut",
    "name_ja": "北欧ダイニングテーブル（ウォールナット）",
    "name_en": "Nordic Dining Table (Walnut)",
    "category": "furniture",
    "budget_tier": "furniture",
    "tex_res": 2048,
    "tags": [
        "ダイニングテーブル", "テーブル", "食卓", "机", "北欧", "ウォールナット", "無垢材", "木製", "真鍮", "家具", "インテリア",
        "dining table", "table", "nordic", "scandinavian", "walnut", "solid wood", "wooden", "oiled", "brass", "furniture",
    ],
    "description_ja": (
        "オイルで仕上げたウォールナット無垢材の、北欧スタイル4人掛けダイニングテーブルです。"
        "6枚の板をはぎ合わせた天板には、深いチョコレート色の地に山形の木目が静かに流れます。"
        "先細りの楕円脚を、留め継ぎの幕板に鋼の隅金具とボルトで固定し、"
        "脚先は高さ4cmのヘアライン仕上げの真鍮キャップで包んでいます。"
    ),
    "description_en": (
        "Four-seat Nordic dining table in oiled American black walnut. Six edge-joined boards with fine V-groove seams "
        "carry a quiet cathedral figure, and the underside is bevelled to a slim edge above a recessed mitred apron. "
        "Splayed, tapered oval legs are bolted to steel corner brace plates and end in 4 cm brushed-brass cuffs that "
        "stand flat on the floor."
    ),
    "collider_mode": "boxes",
    "closeup_targets": [
        ("corner_brace_underside", (0.600, -0.280, 0.665), (-0.24, 0.21, -0.20)),
        ("miter_and_leg_shoulder", (0.640, -0.318, 0.640), (0.24, -0.30, -0.05)),
        ("brass_cuff_ground", (0.693, -0.369, 0.024), (0.15, -0.22, 0.08)),
        ("board_seams_and_edge", (0.715, -0.350, 0.732), (0.24, -0.22, 0.17)),
    ],
    "cross_sections": [
        ("leg_post_and_boards", "X", 0.607),
        ("mitred_frame_plan", "Z", 0.688),
    ],
}

# Metres. Corner parts are authored for +X+Y and mirrored to the other three.
TOP_L, TOP_W, TOP_Z = 1.50, 0.85, 0.74
UNDER_Z = 0.712  # tabletop underside = apron top = top of the leg posts
SHOULDER_Z = 0.634  # apron bottom = leg shoulder
APRON_X, APRON_Y, APRON_T = 0.655, 0.330, 0.024
INNER_X, INNER_Y = APRON_X - APRON_T, APRON_Y - APRON_T
ARRIS, CORNER_EASE = 0.0018, 0.0032  # eased rail edges; width planed off each face where two rails meet
CORNERS = ((1, 1), (-1, 1), (-1, -1), (1, -1))

# Slab profile from top face to underside: (edge inset, drop, plan corner radius).
SLAB = (
    (0.0030, 0.0000, 0.0210),
    (0.0009, 0.0009, 0.0231),
    (0.0000, 0.0030, 0.0240),
    (0.0000, 0.0125, 0.0240),
    (0.0014, 0.0143, 0.0226),
    (0.0560, 0.0280, 0.0060),
)
BOARDS = (0.137, 0.150, 0.138, 0.145, 0.152, 0.128)
BOARD_TONE = (1.00, 0.93, 1.06, 0.97, 1.08, 0.95)
# Where each board sat in its log: pith offset across the board, pith depth under the top face, pith rise per metre.
BOARD_LOG = (
    (0.010, 0.098, 0.046),
    (-0.022, 0.120, -0.038),
    (0.016, 0.090, -0.050),
    (-0.008, 0.110, 0.042),
    (0.026, 0.126, 0.036),
    (-0.014, 0.094, -0.048),
)
SEAM_HALF, SEAM_DEPTH = 0.0015, 0.0011  # V-groove on each glue line
# Oiled heartwood (calm field, growth line). Both average out to the tone of the companion walnut cafe chair.
WALNUT = ((0.148, 0.082, 0.042), (0.055, 0.028, 0.014))

LEG_TOP, LEG_FOOT = (0.614, 0.296), (0.696, 0.371)  # leg axis at the shoulder and at the floor
LEG_LEVELS = (0.0397, 0.12, 0.22, 0.33, 0.43, 0.51, 0.565, 0.603, 0.6322)  # full section, from just below the cuff rim
TENON_LEVELS, TENON_GROW = (0.0040, 0.0397), -0.0014  # below that the foot is cut back to stand in the cuff's bore
LEG_SEGS, FERRULE_SEGS = 20, 32
# Brass cuff as a closed cup, (z, grow over the wood): eased foot, wall with one incised line, eased lip. The rim then
# runs in under the leg's shoulder and the bore drops to a 3.5 mm floor, leaving 1.8 mm of brass behind the line.
FERRULE = (
    (0.0000, 0.0004),
    (0.0012, 0.0016),
    (0.0300, 0.0016),
    (0.0312, 0.0006),
    (0.0324, 0.0016),
    (0.0393, 0.0016),
    (0.0400, 0.0009),
    (0.0400, -0.0012),
    (0.0035, -0.0012),
)
ATLAS_SHARE = {"cuff_brass": 5.0, "brace_steel": 2.0}  # UV scale by material; the wood stays at 1

BRACE_K, BRACE_T = 0.880, 0.003  # the plate lies on the plan line x + y = BRACE_K
# Post plan: notched against both rails, with a 45-degree flat that seats the brace plate.
POST = (
    (INNER_X, INNER_Y),
    (0.583, INNER_Y),
    (0.583, BRACE_K - 0.583),
    (BRACE_K - 0.270, 0.270),
    (INNER_X, 0.270),
)


def oiled_walnut(name, pith, along, seed=0.0, tone=1.0):
    """mat_wood walnut sawn from a log whose pith runs through `pith` along `along`, finished in rubbed oil.

    A pith that climbs slightly towards the show face opens the growth rings into long cathedral arches. Rings lying
    parallel to the face would repeat as evenly spaced stripes instead.
    """
    axis = max(range(3), key=lambda i: abs(along[i]))
    light, dark = (tuple(c * tone for c in shade) for shade in WALNUT)
    mat = mat_wood(
        name, species="walnut", finish="satin", wear=0.07, grain_axis="XYZ"[axis], color_override=(light, dark), seed=seed,
    )
    nt = mat.node_tree
    stretches = [n for n in nt.nodes if n.type == "MAPPING"]
    rings = next(n for n in nt.nodes if n.type == "TEX_WAVE")
    latewood = rings.outputs["Fac"].links[0].to_node
    grain = latewood.outputs["Result"].links[0].to_node
    sheen = next(link.to_node for link in grain.outputs["Value"].links if link.to_node.type == "MAP_RANGE")

    log = nt.nodes.new("ShaderNodeMapping")
    log.vector_type = "TEXTURE"  # places the texture like an object, so rings and pores both follow the log
    log.inputs["Location"].default_value = pith
    unit = Vector([float(i == axis) for i in range(3)])
    log.inputs["Rotation"].default_value = unit.rotation_difference(Vector(along)).to_euler()
    nt.links.new(stretches[0].inputs["Vector"].links[0].from_socket, log.inputs["Vector"])
    for stretch in stretches:
        nt.links.new(log.outputs["Vector"], stretch.inputs["Vector"])

    # mat_wood's seed would also move the ring centre off the pith; here it only slides the part along its log.
    ring_stretch = rings.inputs["Vector"].links[0].from_node
    ring_stretch.inputs["Location"].default_value = [seed * (i == axis) for i in range(3)]

    # Thin growth lines on a calm field: their spacing drifts, and they fade in and out along the part.
    rings.inputs["Distortion"].default_value = 7.5
    rings.inputs["Detail Scale"].default_value = 0.6
    latewood.inputs["From Min"].default_value = 0.0
    latewood.inputs["From Max"].default_value = 0.55
    figure = nt.nodes.new("ShaderNodeTexNoise")
    figure.inputs["Scale"].default_value = 1.4
    nt.links.new(ring_stretch.outputs["Vector"], figure.inputs["Vector"])
    nt.links.new(figure.outputs["Fac"], latewood.inputs["To Min"])

    # Oil sheen: a narrow range, so the growth lines never read as alternating gloss and matte bands.
    sheen.inputs["To Min"].default_value = 0.44
    sheen.inputs["To Max"].default_value = 0.34
    return mat


def brushed_brass():
    """mat_metal brass with level hairlines round the cuff, no finer than the texels lay_out_atlas gives it."""
    mat = mat_metal("cuff_brass", kind="brass", color=(0.89, 0.67, 0.26), wear=0.08, seed=9.0)
    nt = mat.node_tree
    place, hairs, bump, bsdf = (
        next(n for n in nt.nodes if n.type == kind) for kind in ("MAPPING", "TEX_NOISE", "BUMP", "BSDF_PRINCIPLED")
    )
    place.inputs["Scale"].default_value = (45.0, 45.0, 1250.0)  # noise cells per metre: 0.8 mm high, 22 mm long
    hairs.inputs["Scale"].default_value = 1.0
    hairs.inputs["Detail"].default_value = 1.0
    bsdf.inputs["Metallic"].default_value = 0.95

    # Noise crowds round its middle value. Stretched to full contrast it drives colour, gloss and relief together:
    # bright smooth ridges between darker, rougher scratches.
    driven = [link.to_socket for link in hairs.outputs["Fac"].links]
    hairline = nt.nodes.new("ShaderNodeMapRange")
    hairline.inputs["From Min"].default_value = 0.36
    hairline.inputs["From Max"].default_value = 0.64
    nt.links.new(hairs.outputs["Fac"], hairline.inputs["Value"])
    for socket in driven:
        nt.links.new(hairline.outputs["Result"], socket)

    gloss = next(socket.node for socket in driven if socket.node.type == "MAP_RANGE")
    for name, value in (("From Min", 0.0), ("From Max", 1.0), ("To Min", 0.29), ("To Max", 0.20)):
        gloss.inputs[name].default_value = value
    bump.inputs["Strength"].default_value = 0.5
    bump.inputs["Distance"].default_value = 0.0001
    return mat


def skin(rings):
    """Closed bmesh through equal-count rings, capped at both ends."""
    bm = bmesh.new()
    loops = [[bm.verts.new(p) for p in ring] for ring in rings]
    for lower, upper in zip(loops, loops[1:]):
        for i in range(len(lower)):
            j = (i + 1) % len(lower)
            bm.faces.new((lower[i], lower[j], upper[j], upper[i]))
    bm.faces.new(loops[0][::-1])
    bm.faces.new(loops[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return bm


def prism(name, plan, z0, z1, ease, mat):
    """Vertical extrusion of a plan polygon with every arris eased."""
    bm = skin([[(x, y, z) for x, y in plan] for z in (z0, z1)])
    bmesh.ops.bevel(bm, geom=bm.edges[:], offset=ease, segments=1, affect="EDGES")
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=50.0)


def slab_ring(inset, drop, radius, seg=4):
    """Rounded-rectangle outline of the tabletop at one level of its edge profile."""
    hx, hy = TOP_L / 2 - inset - radius, TOP_W / 2 - inset - radius
    ring = []
    for quarter, (sx, sy) in enumerate(CORNERS):
        for k in range(seg + 1):
            a = math.radians(90 * (quarter + k / seg))
            ring.append((sx * hx + radius * math.cos(a), sy * hy + radius * math.sin(a), TOP_Z - drop))
    return ring


def make_tabletop():
    """One glued-up panel: a V-groove marks each glue line and every board keeps its own walnut.

    A single solid has no hidden board-to-board faces, so that texture space goes to the visible wood instead.
    """
    bm = skin([slab_ring(*level) for level in SLAB])
    seams = [w - TOP_W / 2 for w in accumulate(BOARDS[:-1])]
    for seam in seams:
        for y in (seam - SEAM_HALF, seam + SEAM_HALF, seam):
            cut = bmesh.ops.bisect_plane(
                bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], dist=1e-6, plane_co=(0, y, 0), plane_no=(0, 1, 0),
            )
        bm.normal_update()
        bottom = [v for v in cut["geom_cut"] if isinstance(v, bmesh.types.BMVert)]
        # Shallower across the board ends: a steeper groove there unwraps into slivers thinner than a texel.
        for v, co in [(v, v.co - v.normal * SEAM_DEPTH * max(0.6, abs(v.normal.z))) for v in bottom]:
            v.co = co
    for f in bm.faces:
        f.material_index = bisect(seams, f.calc_center_median().y)

    walnuts = []
    for i, (width, tone, (offset, depth, rise)) in enumerate(zip(BOARDS, BOARD_TONE, BOARD_LOG)):
        middle = sum(BOARDS[:i]) + width / 2 - TOP_W / 2
        walnuts.append(oiled_walnut(
            f"walnut_board_{i}", (0.0, middle + offset, TOP_Z - depth), (1.0, 0.0, rise), seed=5.3 * i, tone=tone,
        ))
    top = new_mesh_object("tabletop", bm, mat=walnuts[0], auto_smooth_deg=50.0)
    for mat in walnuts[1:]:
        top.data.materials.append(mat)
    return top


def rail_outline(u, v, ease):
    """Plan of a mitred rail of half-length u whose outer face lies at v.

    The mitre edges stay sharp, so two rails close along the whole joint. The outer corner is planed off square to the
    mitre as one arris shared by both rails; `ease` moves only the show faces in.
    """
    k = CORNER_EASE / 2 + ease * math.sqrt(0.5)
    end = [(u - 2 * k + ease, v - ease), (u - k, v - k), (u - APRON_T + ease, v - APRON_T + ease)]
    return end + [(-a, b) for a, b in reversed(end)]


def wood_screw(name, length, pos, normal, mat):
    """Oval-head screw with a countersunk neck and a pointed shank."""
    profile = ((0.0, -length), (0.0020, -0.0030), (0.0047, 0.0), (0.0033, 0.0015), (0.0, 0.0023))
    turn = Vector((0.0, 0.0, 1.0)).rotation_difference(Vector(normal)).to_euler()
    return make_lathe(name, profile, segments=12, center=pos, rotation=turn, mat=mat, auto_smooth_deg=55.0)


def make_apron(walnut_x, walnut_y, steel):
    """Mitred frame, tenoned centre rail, and the buttons that hold the top down."""
    parts = []
    levels = ((SHOULDER_Z, ARRIS), (SHOULDER_Z + ARRIS, 0.0), (UNDER_Z, 0.0))
    mid_z = (SHOULDER_Z + UNDER_Z) / 2
    back = 0.11  # the pith sits this far behind each show face, which keeps the figure on a narrow rail calm
    for s, tag in ((-1, "a"), (1, "b")):
        long_rail = skin([[(u, s * v, z) for u, v in rail_outline(APRON_X, APRON_Y, e)] for z, e in levels])
        short_rail = skin([[(s * v, u, z) for u, v in rail_outline(APRON_Y, APRON_X, e)] for z, e in levels])
        for name, bm, pith, along in (
            (f"rail_long_{tag}", long_rail, (0.0, s * (APRON_Y - back), mid_z - 0.030), (1.0, 0.03, 0.0)),
            (f"rail_short_{tag}", short_rail, (s * (APRON_X - back), 0.0, mid_z + 0.030), (0.03, 1.0, 0.0)),
        ):
            mat = oiled_walnut(f"walnut_{name}", pith, along)
            parts.append(new_mesh_object(name, bm, mat=mat, auto_smooth_deg=50.0))

    parts.append(make_mortise_member(
        "centre_rail", (0, -INNER_Y, UNDER_Z - 0.017), (0, INNER_Y, UNDER_Z - 0.017),
        0.034, 0.034, tenon_start=0.014, tenon_end=0.014, mat=walnut_y,
    ))

    # Buttons reach 6 mm into the rails and are screwed up into the boards.
    seats = [(x, s * (INNER_Y - 0.009), 0, s) for x in (-0.30, 0.30) for s in (-1, 1)]
    seats += [(s * (INNER_X - 0.009), 0.0, s, 0) for s in (-1, 1)]
    for i, (x, y, nx, ny) in enumerate(seats):
        size = (0.030 if nx else 0.036, 0.030 if ny else 0.036, 0.016)
        parts.append(make_beveled_box(
            f"button_{i}", size, center=(x, y, UNDER_Z - 0.008), bevel=0.0015, segments=1,
            mat=walnut_y if ny else walnut_x,
        ))
        parts.append(wood_screw(
            f"button_screw_{i}", 0.024, (x - 0.003 * nx, y - 0.003 * ny, UNDER_Z - 0.016), (0, 0, -1), steel,
        ))
    return parts


def leg_ring(z, grow=0.0, segs=LEG_SEGS):
    """Level slice of the splayed leg: squared under the apron, round-oval below."""
    s = 1.0 - z / SHOULDER_Z
    taper = 1.0 - s ** 1.25
    cx, cy = (top + (foot - top) * s for top, foot in zip(LEG_TOP, LEG_FOOT))
    a, b = 0.0180 + 0.0180 * taper + grow, 0.0155 + 0.0145 * taper + grow
    square = max(0.0, 1.0 - s / 0.24)
    power = 2.0 / (2.2 + 2.3 * square * square * (3.0 - 2.0 * square))
    ring = []
    for i in range(segs):
        c, n = math.cos(math.tau * i / segs), math.sin(math.tau * i / segs)
        ring.append((cx + math.copysign(abs(c) ** power, c) * a, cy + math.copysign(abs(n) ** power, n) * b, z))
    return ring


def post_ring(shoulder, z):
    """Pull the shoulder ring in to the convex post outline, keeping its corners exact."""
    cx, cy = LEG_TOP
    edges = [(p[0] - cx, p[1] - cy, q[0] - p[0], q[1] - p[1]) for p, q in zip(POST, POST[1:] + POST[:1])]
    bearings = [math.atan2(y - cy, x - cx) for x, y, _ in shoulder]
    ring = []
    for ang in bearings:
        dx, dy = math.cos(ang), math.sin(ang)
        reach = min((px * ey - py * ex) / (dx * ey - dy * ex) for px, py, ex, ey in edges if dx * ey - dy * ex > 1e-9)
        ring.append((cx + reach * dx, cy + reach * dy, z))
    for x, y in POST:
        ang = math.atan2(y - cy, x - cx)
        nearest = min(range(LEG_SEGS), key=lambda i: abs(math.remainder(bearings[i] - ang, math.tau)))
        ring[nearest] = (x, y, z)
    return ring


def make_corner(sx, sy, steel, brass):
    """One leg standing in its brass cuff, plus the brace plate that clamps its post."""
    tag = ("r" if sx > 0 else "l") + ("b" if sy > 0 else "f")

    def mirrored(rings):
        return [[(x * sx, y * sy, z) for x, y, z in ring] for ring in rings]

    # The log runs parallel to the splayed leg, so the grain follows the leg instead of running out of its side.
    (tx, ty), (fx, fy) = LEG_TOP, LEG_FOOT
    walnut = oiled_walnut(
        f"walnut_leg_{tag}", (sx * (fx - 0.064), sy * (fy - 0.064), 0.0), (sx * (tx - fx), sy * (ty - fy), SHOULDER_Z),
    )

    shoulder = leg_ring(SHOULDER_Z, grow=-0.0018)
    leg = [leg_ring(z, TENON_GROW) for z in TENON_LEVELS] + [leg_ring(z) for z in LEG_LEVELS]
    leg += [shoulder, post_ring(shoulder, SHOULDER_Z), post_ring(shoulder, UNDER_Z)]
    parts = [
        new_mesh_object(f"leg_{tag}", skin(mirrored(leg)), mat=walnut, auto_smooth_deg=40.0),
        # 35 degrees keeps the cuff's 40-degree groove and its chamfers crisp.
        new_mesh_object(
            f"ferrule_{tag}", skin(mirrored([leg_ring(z, grow, FERRULE_SEGS) for z, grow in FERRULE])),
            mat=brass, auto_smooth_deg=35.0,
        ),
    ]

    t, e = BRACE_T, BRACE_T * (math.sqrt(2) - 1)
    bx, by = BRACE_K - INNER_Y, BRACE_K - INNER_X  # where the diagonal meets each rail
    plan = (
        (bx - 0.026, INNER_Y), (bx, INNER_Y), (INNER_X, by), (INNER_X, by - 0.026),
        (INNER_X - t, by - 0.026), (INNER_X - t, by - e), (bx - e, INNER_Y - t), (bx - 0.026, INNER_Y - t),
    )
    parts.append(prism(f"brace_{tag}", [(x * sx, y * sy) for x, y in plan], 0.645, 0.701, 0.0007, steel))

    d = math.sqrt(0.5)
    mx, my = (bx + INNER_X) / 2 - t * d, (by + INNER_Y) / 2 - t * d
    for k, z in enumerate((0.658, 0.688)):
        parts.append(make_bolt_or_rivet(
            f"leg_bolt_{tag}{k}", 0.0075, 0.0055, 0.004, 0.030,
            (mx * sx, my * sy, z), normal=(-d * sx, -d * sy, 0), style="hex", mat=steel,
        ))
    flanges = (((bx - 0.0135) * sx, (INNER_Y - t) * sy, 0, -sy), ((INNER_X - t) * sx, (by - 0.0135) * sy, -sx, 0))
    for k, (x, y, nx, ny) in enumerate(flanges):
        parts.append(wood_screw(f"brace_screw_{tag}{k}", 0.016, (x, y, 0.673), (nx, ny, 0), steel))
    return parts


def facet_width(ring):
    """Narrowest span of a UV quad: its area over its longest side."""
    sides = list(zip(ring, ring[1:] + ring[:1]))
    return abs(sum(a.cross(b) for a, b in sides)) / 2 / max((b - a).length for a, b in sides)


def lay_out_atlas(parts):
    """Give the brass and the steel a larger share of the atlas, then lock the layout.

    The shared unwrap uses one scale for the whole table, which leaves texels over a millimetre wide. That blurs brushed
    brass into flat colour, and it is wider than some facets of the cuff: a facet that holds no texel centre bakes black.
    """
    normalize_prop(parts, PROP_META["id"])  # split n-gons now: faces created later would miss this layout
    unwrap_prop_uvs(parts)
    for part in parts:
        mesh, uv = part.data, part.data.uv_layers["UVMap"].data
        share = ATLAS_SHARE.get(mesh.materials[0].name, 1.0)
        centre = sum((v.co for v in mesh.vertices), Vector()) / len(mesh.vertices)
        for face in mesh.polygons:
            bore = part.name.startswith("ferrule") and face.normal.dot(face.center - centre) < 0  # never seen
            for i in face.loop_indices:
                uv[i].uv *= 1.5 if bore else share

    bpy.context.scene.tool_settings.use_uv_select_sync = True  # pack whatever the mesh has selected
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    # One pass with gaps of about 8 px at 2048; quarter turns only, so grain and hairlines keep to the texel rows.
    packed = bpy.ops.uv.pack_islands(rotate=True, rotate_method="CARDINAL", margin_method="ADD", margin=0.004)
    if packed != {"FINISHED"}:
        raise RuntimeError("nordic-dining-table-walnut: UV packing failed")
    bpy.ops.mesh.hide()  # the pipeline unwraps visible faces only, so hidden ones keep this layout
    bpy.ops.object.mode_set(mode="OBJECT")

    facets = (
        [part.data.uv_layers["UVMap"].data[i].uv for i in face.loop_indices]
        for part in parts if part.name.startswith("ferrule") for face in part.data.polygons if len(face.vertices) == 4
    )
    narrowest = min(map(facet_width, facets)) * PROP_META["tex_res"]
    assert narrowest > 2.0, f"a cuff facet is only {narrowest:.1f} texels wide and may bake black"


def build() -> dict:
    assert abs(sum(BOARDS) - TOP_W) < 1e-9, "board widths must add up to the tabletop width"

    below_top = (0.0, 0.0, UNDER_Z - 0.10)
    walnut_x = oiled_walnut("walnut_rail_x", below_top, (1.0, 0.03, 0.0), seed=31.0)
    walnut_y = oiled_walnut("walnut_rail_y", below_top, (0.03, 1.0, 0.0), seed=37.0)
    steel = mat_metal("brace_steel", kind="brushed_steel", wear=0.12, seed=5.0)
    brass = brushed_brass()

    objects = [make_tabletop()] + make_apron(walnut_x, walnut_y, steel)
    for sx, sy in CORNERS:
        objects += make_corner(sx, sy, steel, brass)
    lay_out_atlas(objects)
    return {"objects": objects, "glass_objects": []}
