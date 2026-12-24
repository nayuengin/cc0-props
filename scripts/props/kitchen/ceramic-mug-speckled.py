"""Speckled Stoneware Mug - original procedural CC0 1.0 prop.

Construction: one thrown-and-trimmed clay body (5 mm wall, recessed foot ring) plus a pulled oval
strap handle luted 3 mm into the wall on flared clay pads. Front faces -Y, handle points to +X.
"""
from __future__ import annotations

import math
from bisect import bisect_left
from itertools import accumulate

import bmesh
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import interpolate_bezier

from pipeline.craft_lib import make_lathe, new_mesh_object
from pipeline.pbr_materials import _add_obj_coord, _init_mat, _mix_color

PROP_META = {
    "id": "ceramic-mug-speckled",
    "name_ja": "貫入・斑点ストーンウェアマグカップ",
    "name_en": "Speckled Stoneware Mug",
    "category": "kitchen",
    "budget_tier": "small",
    "tex_res": 1024,
    "tags": [
        "マグカップ", "コップ", "陶器", "食器", "ストーンウェア", "カフェ", "キッチン", "貫入", "斑点",
        "mug", "cup", "ceramic", "stoneware", "pottery", "speckled", "crackle glaze", "coffee", "tableware",
    ],
    "description_ja": (
        "温かみのあるクリーム色で、鉄粉の斑点と淡い貫入が入ったストーンウェアのマグカップです。"
        "厚み5mmの器壁、丸みのある飲み口、無釉の高台、器壁になじむ楕円断面の取っ手まで、立体として造形しています。"
    ),
    "description_en": (
        "Hand-thrown stoneware mug in warm cream glaze with iron speckles and faint crazing. Modeled with a real "
        "5 mm wall, rounded drinking lip, unglazed foot ring, and a pulled oval handle blended into the body."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("base-ground-contact-raw-foot", (-0.010, -0.034, 0.010), (0.030, -0.125, 0.012)),
        ("handle-upper-pad", (0.032, 0.0, 0.074), (0.062, -0.112, 0.052)),
        ("handle-lower-pad", (0.032, 0.0, 0.026), (0.070, -0.118, 0.006)),
        ("drinking-lip-and-interior", (-0.004, -0.030, 0.092), (0.045, -0.105, 0.088)),
    ],
    "cross_sections": [
        ("Y=0 wall, floor, foot ring and handle joints", "Y", 0.0),
        ("X=-16mm through the mug axis", "X", -0.016),
    ],
}

AXIS_X = -0.016  # body axis; centers the body + handle bounding box on the origin
CREAM = (0.78, 0.68, 0.52)
CLAY = (0.45, 0.30, 0.19)
GLAZE_LINE = 13.0  # mm above the table
SEGMENTS = 36
NOTCH, LIP_END = 5, 15  # body profile rows where the UV islands are cut: above the foot ring, inside the lip
HANDLE_SIDES = 10
STRAP_RINGS = 27  # plus a plug ring and three fillet rings per end = 35 loops
PLUG_DEPTH, PAD_FLARE = 0.0031, 0.0024
PAD_STEPS = (0.20, 0.47, 0.75)  # fillet rings, as positions on the curve from the wall to the strap
ATLAS = 1024.0  # UV islands below are laid out in pixels of this atlas, 16 px apart


def _stoneware() -> bpy.types.Material:
    """Speckled, crazed glaze ending in a wavy line above raw clay. Object space, every size in millimetres."""
    mat, nt, bsdf, _ = _init_mat("M_Mug_Stoneware")

    def node(kind: str, inputs: dict, **props) -> bpy.types.Node:
        n = nt.nodes.new(kind)
        for key, val in props.items():
            setattr(n, key, val)
        for key, val in inputs.items():
            if isinstance(val, bpy.types.NodeSocket):
                nt.links.new(val, n.inputs[key])
            else:
                n.inputs[key].default_value = val
        return n

    def calc(op: str, *args) -> bpy.types.NodeSocket:
        return node("ShaderNodeMath", dict(enumerate(args)), operation=op).outputs[0]

    def vcalc(op: str, *args) -> bpy.types.NodeSocket:
        n = node("ShaderNodeVectorMath", dict(enumerate(args)), operation=op)
        return n.outputs["Value" if op == "DOT_PRODUCT" else "Vector"]

    def split(vec: bpy.types.NodeSocket) -> bpy.types.NodeOutputs:
        return node("ShaderNodeSeparateXYZ", {"Vector": vec}).outputs

    def ramp(value, start: float, end: float, at_start: float, at_end: float) -> bpy.types.NodeSocket:
        return node("ShaderNodeMapRange", {
            "Value": value, "From Min": start, "From Max": end, "To Min": at_start, "To Max": at_end,
        }, interpolation_type="SMOOTHSTEP").outputs["Result"]

    def noise(vec, size: float, detail: float = 2.0) -> bpy.types.NodeOutputs:
        return node("ShaderNodeTexNoise", {"Vector": vec, "Scale": 1.0 / size, "Detail": detail}).outputs

    def cells(vec, size: float, feature: str = "F1") -> bpy.types.NodeOutputs:
        return node("ShaderNodeTexVoronoi", {"Vector": vec, "Scale": 1.0 / size}, feature=feature).outputs

    def warp(size: float, amount: float) -> bpy.types.NodeSocket:
        return vcalc("MULTIPLY_ADD", noise(mm, size)["Color"], (amount,) * 3, mm)

    def specks(size: float, largest: float) -> tuple[bpy.types.NodeSocket, bpy.types.NodeSocket]:
        """Signed distance to the rim of uneven round grains (radius 0 to `largest`), and a random tone per grain."""
        cell = cells(ragged, size)
        rand = split(cell["Color"])
        edge = calc("MULTIPLY_ADD", cell["Distance"], size, calc("MULTIPLY", rand["X"], -largest))
        return edge, rand["Y"]

    mm = _add_obj_coord(nt, scale=(1000.0, 1000.0, 1000.0))
    x, y, z = split(mm)
    off_axis = calc("SUBTRACT", x, AXIS_X * 1000.0)
    radius = calc("SQRT", calc("MULTIPLY_ADD", off_axis, off_axis, calc("MULTIPLY", y, y)))
    geo = node("ShaderNodeNewGeometry", {}).outputs
    ragged = warp(1.6, 1.4)

    # Raw clay: only on faces that look outward or down, below a glaze line that wanders by about 1 mm
    level = calc("MULTIPLY_ADD", noise(mm, 18.0)["Fac"], 3.6, calc("SUBTRACT", z, GLAZE_LINE + 1.8))
    outside = calc("LESS_THAN", split(geo["True Normal"])["Z"], 0.05)
    raw = calc("MULTIPLY", outside, ramp(level, -0.12, 0.12, 1.0, 0.0))
    glazed = calc("SUBTRACT", 1.0, raw)

    # Crazing: distance to the plane between the two nearest sites, divided by that plane's slant to the surface,
    # so a crack stays about 0.4 mm wide even where the surface grazes a cell wall
    bent = warp(9.0, 3.5)
    near, far = cells(bent, 6.5)["Position"], cells(bent, 6.5, "F2")["Position"]
    across = vcalc("SUBTRACT", far, near)
    toward = vcalc("NORMALIZE", across)
    depth = vcalc("DOT_PRODUCT", vcalc("SUBTRACT", vcalc("MULTIPLY_ADD", across, (0.5,) * 3, near), bent), toward)
    tilt = vcalc("DOT_PRODUCT", toward, geo["Normal"])
    slant = calc("SQRT", calc("SUBTRACT", 1.0, calc("MULTIPLY", tilt, tilt)))
    crack = ramp(calc("DIVIDE", depth, slant), 0.08, 0.30, 1.0, 0.0)
    crack = calc("MULTIPLY", crack, ramp(noise(mm, 14.0)["Fac"], 0.35, 0.65, 0.30, 0.62))

    fine, _ = specks(2.7, 0.62)
    iron, _ = specks(6.6, 1.35)
    iron_core = ramp(iron, -0.14, 0.14, 0.92, 0.0)
    lip = ramp(calc("MULTIPLY_ADD", noise(mm, 13.9)["Fac"], 3.0, z), 94.0, 96.2, 0.0, 0.62)

    col = _mix_color(nt, crack, CREAM, (0.43, 0.29, 0.165))
    col = _mix_color(nt, ramp(fine, -0.20, 0.20, 0.62, 0.0), col, (0.273, 0.204, 0.135))
    col = _mix_color(nt, ramp(iron, 0.0, 0.55, 0.38, 0.0), col, (0.45, 0.27, 0.13))  # rust halo bled into the glaze
    col = _mix_color(nt, iron_core, col, (0.13, 0.07, 0.04))
    col = _mix_color(nt, lip, col, (0.40, 0.235, 0.12))  # toasted break where the glaze thins on the lip

    grit, tone = specks(1.7, 0.62)
    grit = ramp(grit, -0.14, 0.14, 1.0, 0.0)
    mottle = noise(mm, 6.0, 6.0)["Fac"]
    grit_col = _mix_color(nt, ramp(tone, 0.45, 0.55, 0.0, 1.0), (0.20, 0.12, 0.07), (0.64, 0.48, 0.33))
    clay = _mix_color(nt, ramp(mottle, 0.3, 0.7, 0.0, 1.0), tuple(c * 0.72 for c in CLAY), tuple(c * 1.06 for c in CLAY))
    clay = _mix_color(nt, calc("MULTIPLY", grit, 0.75), clay, grit_col)
    clay = _mix_color(nt, ramp(level, -1.1, -0.1, 0.0, 0.55), clay, (0.22, 0.13, 0.075))  # iron flash at the glaze edge
    nt.links.new(_mix_color(nt, raw, col, clay), bsdf.inputs["Base Color"])

    glaze_rough = calc("MULTIPLY_ADD", iron_core, 0.16, 0.24)
    clay_rough = calc("MULTIPLY_ADD", mottle, 0.30, 0.70)
    rough = calc("ADD", calc("MULTIPLY", glazed, glaze_rough), calc("MULTIPLY", raw, clay_rough))
    nt.links.new(rough, bsdf.inputs["Roughness"])

    # Throwing marks: a one-start spiral (one turn = one pitch, so it meets itself at any seam) whose spacing and
    # strength drift with height; it fades out on the pulled handle, on the trimmed clay and at the floor centre
    drift = _add_obj_coord(nt, scale=(8.0, 8.0, 45.0), seed=3.0)
    phase = calc("MULTIPLY_ADD", calc("ADD", z, radius), 2.0 * math.pi / 6.2, calc("ARCTAN2", y, off_axis))
    ridges = calc("SINE", calc("MULTIPLY_ADD", noise(drift, 1.0, 1.0)["Fac"], 14.0, phase))
    strength = ramp(noise(drift, 0.8, 1.0)["Fac"], 0.36, 0.64, 0.012, 0.088)
    strength = calc("MULTIPLY", strength, calc("MULTIPLY", ramp(radius, 44.2, 46.0, 1.0, 0.0), ramp(radius, 1.0, 7.0, 0.0, 1.0)))
    height = calc("MULTIPLY", calc("MULTIPLY", ridges, strength), glazed)
    # Glaze edge: a 0.4 mm step up from the clay with a slightly thicker roll above it
    step = calc("SUBTRACT", ramp(level, -0.25, 0.45, 0.0, 0.60), ramp(level, 0.6, 3.2, 0.0, 0.20))
    height = calc("MULTIPLY_ADD", outside, step, height)
    grain = calc("MULTIPLY_ADD", noise(mm, 0.9, 3.0)["Fac"], 0.16, calc("MULTIPLY", grit, calc("MULTIPLY_ADD", tone, 0.24, -0.12)))
    height = calc("MULTIPLY_ADD", raw, grain, height)
    height = calc("MULTIPLY_ADD", noise(mm, 1.85, 4.0)["Fac"], 0.03, height)
    bump = node("ShaderNodeBump", {"Strength": 1.0, "Distance": 0.001, "Height": height})
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def _body_profile() -> list[tuple[float, float]]:
    """(radius, height) in mm from the underside pole, up the outside, over the lip and down to the inner floor."""
    foot = [(0.0, 4.2), (25.4, 4.2), (27.4, 0.0), (31.3, 0.0), (32.4, 0.9), (32.7, 4.2)]  # 3.9 mm contact band
    belly = []  # quarter ellipse from the foot to the wall, one ring per 11.45 degrees of turning
    for i in range(1, 6):
        phi = math.atan2(22.76, 19.03 * math.tan(math.radians(28.0 + 11.45 * i)))
        belly.append((24.97 + 19.03 * math.cos(phi), 25.0 - 22.76 * math.sin(phi)))
    lip = [
        (40.35 + 2.629 * math.cos(math.radians(a)), 92.371 + 2.629 * math.sin(math.radians(a)))
        for a in range(18, 163, 36)
    ]
    inner = [
        (25.7 + 13.46 * math.cos(math.radians(a)), 23.2 - 13.46 * math.sin(math.radians(a))) for a in (15, 45, 75)
    ]
    return [*foot, *belly, *lip, *inner, (0.0, 9.2)]


def _keep_authored_uv(obj: bpy.types.Object) -> None:
    """The shared Smart UV pass skips hidden faces; its layout would give the wall under 3 texels/mm at 1024 px."""
    obj.data.polygons.foreach_set("hide", [True] * len(obj.data.polygons))


def _unwrap_body(body: bpy.types.Object, profile: list[tuple[float, float]]) -> None:
    """Outer and inner wall as full-width strips with one seam behind the handle; floor and underside as discs."""
    assert len(body.data.vertices) == SEGMENTS * (len(profile) - 2) + 2  # make_lathe order: pole, rings, pole
    arc = list(accumulate((math.dist(p, q) for p, q in zip(profile, profile[1:])), initial=0.0))
    corner = LIP_END + 1

    def share(row: int, start: int, end: int) -> float:
        return (arc[row] - arc[start]) / (arc[end] - arc[start])

    def place(row: int, turn: float, top_row: int) -> tuple[float, float]:
        if top_row <= NOTCH:
            r = 120.0 * share(row, 0, NOTCH)
            return 428.0 + r * math.cos(turn), 128.0 - r * math.sin(turn)
        if top_row <= LIP_END:
            return 8.0 + 1008.0 * turn / math.tau, 618.0 + 398.0 * share(row, NOTCH, LIP_END)
        if top_row == corner:
            return 1016.0 - 1008.0 * turn / math.tau, 602.0 - 294.0 * share(row, LIP_END, corner)
        r = 142.0 * share(row, len(profile) - 1, corner)
        return 150.0 + r * math.cos(turn), 150.0 + r * math.sin(turn)

    uv = body.data.uv_layers.new(name="UVMap").data
    for poly in body.data.polygons:
        corners = [divmod(vi - 1 + SEGMENTS, SEGMENTS) for vi in poly.vertices]
        top_row = max(row for row, _ in corners)
        wraps = any(seg == SEGMENTS - 1 for _, seg in corners)
        for li, (row, seg) in zip(poly.loop_indices, corners):
            turn = math.tau * (SEGMENTS if wraps and seg == 0 else seg) / SEGMENTS
            px, py = place(row, turn, top_row)
            uv[li].uv = (px / ATLAS, py / ATLAS)


def _make_body(mat: bpy.types.Material) -> bpy.types.Object:
    profile = _body_profile()
    body = make_lathe(
        "Mug_Body", [(r / 1000.0, z / 1000.0) for r, z in profile],
        segments=SEGMENTS, center=(AXIS_X, 0.0, 0.0), mat=mat, auto_smooth_deg=50.0,
    )
    _unwrap_body(body, profile)
    _keep_authored_uv(body)
    return body


def _make_handle(body: bpy.types.Object, mat: bpy.types.Material) -> bpy.types.Object:
    wall = BVHTree.FromPolygons([v.co for v in body.data.vertices], [p.vertices for p in body.data.polygons])
    # Counting from the inner side of the loop hides the UV seam there and puts a vertex row on the wall's y=0 edge
    angles = [math.tau * i / HANDLE_SIDES - math.pi / 2.0 for i in range(HANDLE_SIDES)]
    p0, p1, p2, p3 = (
        Vector((AXIS_X + x / 1000.0, 0.0, z / 1000.0))
        for x, z in ((47.9, 76.8), (76.0, 88.0), (84.0, 36.0), (48.7, 25.0))
    )

    # Rings sit at equal steps of turning, so the tight upper bend gets more of them: about 7 degrees each
    path = interpolate_bezier(p0, p1, p2, p3, 2001)
    heading = [math.atan2(b.z - a.z, b.x - a.x) for a, b in zip(path, path[1:])]
    turned = [heading[0] - h for h in heading]
    stations = [bisect_left(turned, turned[-1] * k / (STRAP_RINGS - 1)) for k in range(STRAP_RINGS)]
    tangents = [(path[i + 1] - path[i]).normalized() for i in stations]

    strap = []  # rings of (position, outward normal)
    for i, tan in zip(stations, tangents):
        waist = math.sin(math.pi * i / (len(path) - 1))
        half_w, half_t = 0.0084 - 0.0016 * waist, 0.0045 - 0.0004 * waist
        side = Vector((-tan.z, 0.0, tan.x))
        strap.append([
            (
                path[i] + side * (half_t * math.sin(a)) + Vector((0.0, half_w * math.cos(a), 0.0)),
                (side * (math.sin(a) / half_t) + Vector((0.0, math.cos(a) / half_w, 0.0))).normalized(),
            )
            for a in angles
        ])

    def pad(root: list[tuple[Vector, Vector]], away: Vector) -> list[list[tuple[Vector, Vector]]]:
        """Plug ring inside the wall, then fillet rings out to the first strap ring.

        Each generator is a quadratic curve that crosses the wall at more than 30 degrees, so the joint line stays
        clean at any distance; the normals melt into the wall's own, so glaze still reads as one skin across it.
        """
        generators = []
        for co, out in root:
            foot, facet, _, _ = wall.ray_cast(co + away * 0.02, -away)
            skin = Vector((foot.x - AXIS_X, foot.y, 0.0)).normalized() * math.sqrt(1.0 - facet.z ** 2)
            skin.z = facet.z
            start = foot + (out - skin * out.dot(skin)).normalized() * PAD_FLARE
            knee = foot.lerp(co, 0.72)
            lead = (start - knee).normalized()
            generators.append([(start - lead * (PLUG_DEPTH / lead.dot(skin)), skin)] + [
                (start.lerp(knee, t).lerp(knee.lerp(co, t), t), out.lerp(skin, 0.85 * (1.0 - t) ** 1.5).normalized())
                for t in PAD_STEPS
            ])
        return [list(ring) for ring in zip(*generators)]

    loops = pad(strap[0], tangents[0]) + strap + pad(strap[-1], -tangents[-1])[::-1]
    girth = [(a[0] - b[0]).length for a, b in zip(strap[0], strap[0][1:] + strap[0][:1])]
    stride = [sum((a[0] - b[0]).length for a, b in zip(r0, r1)) for r0, r1 in zip(loops, loops[1:])]
    us = [564.0 + 452.0 * d / sum(stride) for d in accumulate(stride, initial=0.0)]
    vs = [208.0 - 200.0 * d / sum(girth) for d in accumulate(girth, initial=0.0)]

    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("UVMap")
    rings = [[bm.verts.new(co) for co, _ in ring] for ring in loops]

    def face(verts: list[bmesh.types.BMVert], pixels: list[tuple[float, float]]) -> None:
        for loop, (px, py) in zip(bm.faces.new(verts).loops, pixels):
            loop[uv].uv = (px / ATLAS, py / ATLAS)

    for j, (r0, r1) in enumerate(zip(rings, rings[1:])):
        for s in range(HANDLE_SIDES):
            n = (s + 1) % HANDLE_SIDES
            face(
                [r0[s], r0[n], r1[n], r1[s]],
                [(us[j], vs[s]), (us[j], vs[s + 1]), (us[j + 1], vs[s + 1]), (us[j + 1], vs[s])],
            )
    disc = [(28.0 * math.cos(a), 28.0 * math.sin(a)) for a in angles]  # plug ends, hidden inside the wall
    face(rings[0][::-1], [(594.0 + dx, 252.0 + dy) for dx, dy in disc])
    face(rings[-1], [(668.0 + dx, 252.0 + dy) for dx, dy in disc])

    handle = new_mesh_object("Mug_Handle", bm, mat=mat, auto_smooth_deg=50.0, weighted_normal=False)
    handle.data.normals_split_custom_set_from_vertices([normal for ring in loops for _, normal in ring])
    _keep_authored_uv(handle)
    return handle


def build() -> dict:
    stoneware = _stoneware()
    body = _make_body(stoneware)
    return {"objects": [body, _make_handle(body, stoneware)], "glass_objects": []}
