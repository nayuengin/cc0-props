"""Red steel fuel jerrycan - original procedural CC0 1.0 prop.

Units are metres, a wide face looks towards -Y and the pressed base strips rest
on z=0. The body is one watertight pressing: four sunken triangles per side
leave the X-shaped stiffening ribs standing at skin level. The enamel chips are
placed from the same rib constants, so the wear stays on the pressed edges.
"""
import math

import bmesh
from mathutils import Matrix, Vector
from mathutils.geometry import tessellate_polygon

from pipeline.craft_lib import make_lathe, make_swept_tube, new_mesh_object
from pipeline.pbr_materials import _add_obj_coord, _init_mat, _mix_color, mat_metal, mat_rubber

PROP_META = {
    "id": "jerrycan-steel-red",
    "name_ja": "スチール製ジェリカン（レッド）",
    "name_en": "Red Steel Fuel Jerrycan",
    "category": "vehicle-props",
    "budget_tier": "medium",
    "tex_res": 2048,
    "tags": [
        "ジェリカン", "携行缶", "燃料缶", "ガレージ", "レッド",
        "jerrycan", "fuel can", "steel", "red enamel", "garage",
    ],
    "description_ja": (
        "深みのあるクリムゾンレッドのエナメルで塗装した、スチール製の燃料用ジェリカンです。"
        "塗面には細かなゆず肌があり、両面のX字リブの稜線と巻き締めフランジでは、"
        "小さな塗膜の欠けから暗い下塗りと鋼の地肌がのぞきます。"
        "カムレバーとロックピンは亜鉛めっきのブラシ仕上げで、キャップと口金の間にゴムパッキンを挟んでいます。"
    ),
    "description_en": (
        "A steel fuel jerrycan in deep crimson enamel with a fine orange-peel surface. Small chips along the "
        "pressed X ribs and the rolled centre seam reveal dark primer and bare steel. The cam lever and locking "
        "pin are brushed zinc, and a rubber gasket seats the cap on the spout."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("cam_lock_spout_cap", (0.142, 0.0, 0.385), (0.17, -0.22, 0.13)),
        ("handle_shoulder_gussets", (-0.105, -0.020, 0.428), (-0.13, -0.24, 0.15)),
        ("x_rib_crossing", (0.0, -0.085, 0.190), (0.12, -0.32, 0.08)),
        ("base_ground_contact", (0.140, -0.045, 0.012), (0.20, -0.22, 0.06)),
    ],
    "cross_sections": [
        ("handle_foot_section", "X", -0.1195),
        ("seam_and_spout_section", "Y", 0.0005),
    ],
}

# Body outline in XZ as (x, z, corner radius, segments), counter-clockwise.
OUTLINE = [
    (-0.1695, 0.0, 0.036, 8), (0.1695, 0.0, 0.036, 8), (0.1695, 0.323, 0.040, 4),
    (0.0785, 0.414, 0.040, 4), (-0.1695, 0.414, 0.036, 8),
]
SKIN_Y = 0.085  # half thickness at the wide faces
BASE_LIFT = 0.010  # seam channel height above the floor
SPOUT = Matrix.Translation((0.124, 0.0, 0.3685)) @ Matrix.Rotation(math.radians(45.0), 4, "Y")
# X pressing: half extents of the pocket field, its centre height and half the rib width.
RIB_X, RIB_Z, RIB_MID, RIB_HALF = 0.124, 0.142, 0.190, 0.0105
RIB_DIAG = math.hypot(RIB_X, RIB_Z)


def _math(nt, operation, *args):
    node = nt.nodes.new("ShaderNodeMath")
    node.operation = operation
    for socket, value in zip(node.inputs, args):
        if isinstance(value, (int, float)):
            socket.default_value = value
        else:
            nt.links.new(value, socket)
    return node.outputs["Value"]


def _ramp(nt, value, zero_at, one_at):
    """Smoothstep between two positions, rising or falling."""
    node = nt.nodes.new("ShaderNodeMapRange")
    node.interpolation_type = "SMOOTHSTEP"
    node.inputs["From Min"].default_value = zero_at
    node.inputs["From Max"].default_value = one_at
    nt.links.new(value, node.inputs["Value"])
    return node.outputs["Result"]


def _noise(nt, position, per_metre, detail):
    node = nt.nodes.new("ShaderNodeTexNoise")
    node.inputs["Scale"].default_value = per_metre
    node.inputs["Detail"].default_value = detail
    nt.links.new(position, node.inputs["Vector"])
    return node.outputs["Fac"]


def _rib_ridges(nt, x, _y, z):
    """Rub mask along the straight pressed edges of the X."""
    x = _math(nt, "ABSOLUTE", x)
    z = _math(nt, "ABSOLUTE", _math(nt, "SUBTRACT", z, RIB_MID))
    across = _math(nt, "MULTIPLY_ADD", z, -RIB_X / RIB_DIAG, _math(nt, "MULTIPLY", x, RIB_Z / RIB_DIAG))
    along = _math(nt, "MULTIPLY_ADD", z, RIB_Z / RIB_DIAG, _math(nt, "MULTIPLY", x, RIB_X / RIB_DIAG))
    off_ridge = _math(nt, "ABSOLUTE", _math(nt, "SUBTRACT", _math(nt, "ABSOLUTE", across), RIB_HALF))
    # The edges run straight from 18 to 150 mm out; beyond that the rounded pocket corners curve away.
    span = _math(nt, "MULTIPLY", _ramp(nt, along, 0.014, 0.026), _ramp(nt, along, 0.156, 0.140))
    return _math(nt, "MULTIPLY", _ramp(nt, off_ridge, 0.0045, 0.0), span)


def _seam_crest(nt, _x, y, _z):
    """Rub mask on the outer crest of the rolled seam bead."""
    return _ramp(nt, _math(nt, "ABSOLUTE", y), 0.0028, 0.0010)


def _enamel(name, rub_mask):
    """Crimson enamel over dark primer over steel; chips open only where `rub_mask` nears 1."""
    mat, nt, bsdf, _ = _init_mat(name)
    position = _add_obj_coord(nt)
    xyz = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(position, xyz.inputs["Vector"])

    fade = _noise(nt, position, 14.0, 2.0)
    tone = _ramp(nt, fade, 0.32, 0.68)
    colour = _mix_color(nt, tone, (0.235, 0.009, 0.013), (0.320, 0.014, 0.018))
    gloss = _math(nt, "MULTIPLY_ADD", tone, 0.08, 0.27)

    # Both noises centre on 0.5 with a spread near 0.08: the sum averages 1.05 on a rubbed edge and 0.75 elsewhere.
    field = _math(nt, "MULTIPLY_ADD", fade, 0.5, _noise(nt, position, 130.0, 5.0))
    field = _math(nt, "MULTIPLY_ADD", rub_mask(nt, *xyz.outputs), 0.30, field)
    chipped = _ramp(nt, field, 1.09, 1.13)
    bare = _ramp(nt, field, 1.16, 1.20)
    for channel, enamel, primer, steel in (
        ("Base Color", colour, (0.045, 0.028, 0.024), (0.130, 0.127, 0.122)),
        ("Roughness", gloss, (0.62,) * 3, (0.46,) * 3),
        ("Metallic", (0.0,) * 3, (0.0,) * 3, (1.0,) * 3),
    ):
        nt.links.new(_mix_color(nt, bare, _mix_color(nt, chipped, enamel, primer), steel), bsdf.inputs[channel])

    # Orange peel on a 2.6 mm grid; each chip steps down by the 0.08 mm paint film.
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Distance"].default_value = 0.0002
    height = _math(nt, "MULTIPLY_ADD", chipped, -0.4, _noise(nt, position, 380.0, 1.0))
    nt.links.new(height, bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def _rounded_loop(corners, inset=0.0):
    """Round a convex CCW polygon of (u, v, radius, segments) corners, offset inward by `inset`."""
    points = []
    for i, (u, v, radius, segs) in enumerate(corners):
        corner = Vector((u, v))
        d_in = (corner - Vector(corners[i - 1][:2])).normalized()
        d_out = (Vector(corners[(i + 1) % len(corners)][:2]) - corner).normalized()
        turn = d_in.angle(d_out)
        left = Vector((-d_in.y, d_in.x))
        centre = corner - d_in * radius * math.tan(turn / 2) + left * radius
        start = math.atan2(-left.y, -left.x)
        for k in range(segs + 1):
            a = start + turn * k / segs
            points.append(centre + Vector((math.cos(a), math.sin(a))) * (radius - inset))
    return points


def _outline(inset, lift=0.0):
    """Body outline; `lift` raises the floor and fades out over the bottom corner radius."""
    corner = OUTLINE[0][2]
    return [(x, lift + z * (1.0 - lift / corner) if z < corner else z) for x, z in _rounded_loop(OUTLINE, inset)]


def _skin(bm, loops, closed=False, caps=True):
    """Bridge equal-length point loops; returns the vertex rows."""
    rows = [[bm.verts.new(p) for p in loop] for loop in loops]
    count = len(rows[0])
    pairs = list(zip(rows, rows[1:]))
    if closed:
        pairs.append((rows[-1], rows[0]))
    elif caps:
        bm.faces.new(rows[0])
        bm.faces.new(rows[-1])
    for a, b in pairs:
        for i in range(count):
            j = (i + 1) % count
            bm.faces.new((a[i], a[j], b[j], b[i]))
    return rows


def _finish(name, bm, mat, matrix=None, smooth=35.0):
    if matrix is not None:
        bm.transform(matrix)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth)


def _rod(bm, x, z, y0, y1, radius, segs):
    """Pin lying along Y."""
    ring = [(x + radius * math.cos(a), z + radius * math.sin(a)) for a in (math.tau * k / segs for k in range(segs))]
    _skin(bm, [[(u, y, w) for u, w in ring] for y in (y0, y1)])


def _march(start, steps):
    """XZ polyline built from (heading in degrees, length) steps, so every joint is an explicit small turn."""
    path = [start]
    for heading, length in steps:
        a = math.radians(heading)
        path.append((path[-1][0] + length * math.cos(a), path[-1][1] + length * math.sin(a)))
    return path


def _strap(bm, path, half_t, half_w):
    """Flat strap of constant section swept along an XZ path."""
    loops = []
    for i, p in enumerate(path):
        behind, ahead = path[max(i - 1, 0)], path[min(i + 1, len(path) - 1)]
        t = Vector((ahead[0] - behind[0], ahead[1] - behind[1])).normalized()
        nx, nz = -t.y * half_t, t.x * half_t
        loops.append([(p[0] + s * nx, w, p[1] + s * nz) for s, w in ((1, -half_w), (1, half_w), (-1, half_w), (-1, -half_w))])
    _skin(bm, loops)


def _pockets():
    """Four rounded triangles between the diagonals of the X, as (x, z, radius, segments) corners."""
    du, dv = RIB_HALF * RIB_DIAG / RIB_Z, RIB_HALF * RIB_DIAG / RIB_X
    top = [(0.0, dv), (RIB_X - du, RIB_Z), (du - RIB_X, RIB_Z)]
    right = [(du, 0.0), (RIB_X, dv - RIB_Z), (RIB_X, RIB_Z - dv)]
    triangles = (top, right, [(-x, -z) for x, z in top], [(-x, -z) for x, z in right])
    return [[(x, RIB_MID + z, 0.010, 5) for x, z in tri] for tri in triangles]


def _body(paint, seam_paint):
    # (|y|, inset, floor lift): seam channel, flat side wall, then a 29 x 27 mm rolled shoulder.
    half = [(0.018, 0.0, BASE_LIFT), (0.028, 0.0, 0.0), (0.056, 0.0, 0.0)]
    half += [(0.056 + 0.029 * math.sin(a), 0.027 * (1.0 - math.cos(a)), 0.0) for a in (math.pi * k / 14 for k in range(1, 8))]
    sections = [(-y, inset, lift) for y, inset, lift in reversed(half)] + half
    bm = bmesh.new()
    rows = _skin(bm, [[(x, y, z) for x, z in _outline(inset, lift)] for y, inset, lift in sections], caps=False)
    for rim, side in ((rows[0], -1), (rows[-1], 1)):
        polygons = [rim]
        for tri in _pockets():
            walls = _skin(bm, [
                [(x, side * (SKIN_Y - depth), z) for x, z in _rounded_loop(tri, inset)]
                for inset, depth in ((0.0, 0.0), (0.0050, 0.0046), (0.0072, 0.0055))
            ], caps=False)
            bm.faces.new(walls[-1])
            polygons.append(walls[0])
        flat = [v for loop in polygons for v in loop]
        for tri in tessellate_polygon([[v.co for v in loop] for loop in polygons]):
            bm.faces.new([flat[i] for i in tri])
    parts = [_finish("pressed_body", bm, paint)]

    # Rolled seam: rooted 3 mm inside the shell, bead 5.5 mm proud all the way round.
    bead = ((-0.0030, 0.0), (0.0036, -0.0028), (0.0055, -0.0012), (0.0055, 0.0012), (0.0036, 0.0028))
    bm = bmesh.new()
    _skin(bm, [[(x, y, z) for x, z in _outline(-out, BASE_LIFT)] for out, y in bead], closed=True)
    parts.append(_finish("seam_flange", bm, seam_paint, smooth=50.0))
    return parts


def _handles(paint):
    left, right, top, foot = -0.0948, 0.0188, 0.4615, 0.404
    run = (top - foot) / math.tan(math.radians(60.0))
    bend = 0.022
    reach = bend * math.tan(math.radians(30.0))
    arc = [(bend * math.sin(a), bend * (1.0 - math.cos(a))) for a in (math.radians(12 * k) for k in range(6))]
    # Each bend is a 60-degree arc, mirrored left/right and measured from its flat end.
    path = [(left - run, foot)] + [(left + reach - dx, top - dz) for dx, dz in reversed(arc)]
    path += [(right - reach + dx, top - dz) for dx, dz in arc] + [(right + run, foot)]
    parts = [
        make_swept_tube(f"carry_handle_{i}", [(x, y, z) for x, z in path], [0.0085] * len(path), ring_segs=10, mat=paint)
        for i, y in enumerate((-0.044, 0.0, 0.044))
    ]

    bm = bmesh.new()
    for x, inward in ((-0.122, 1), (0.042, -1)):
        pad = [(x + dx, dy, 0.006, 3) for dx, dy in ((-0.020, -0.060), (0.020, -0.060), (0.020, 0.060), (-0.020, 0.060))]
        _skin(bm, [[(u, v, z) for u, v in _rounded_loop(pad, inset)] for inset, z in ((0.0, 0.406), (0.0, 0.4195), (0.0020, 0.4215))])
        # Triangular webs run from the pad and body top up into each handle leg.
        root = left - run if inward > 0 else right + run
        web = [(root + inward * 0.005, 0.412), (root + inward * 0.042, 0.412), (root + inward * 0.0254, 0.448)]
        for y in (-0.044, 0.0, 0.044):
            _skin(bm, [[(u, y + w, z) for u, z in web] for w in (-0.0020, 0.0020)])
    parts.append(_finish("shoulder_gussets", bm, paint))
    return parts


def _spout(paint, zinc, rubber):
    """Neck, cap and latch in a local frame: +Z leaves the sloped shoulder, +X points downhill."""
    parts = []
    for name, profile, segs, mat in (
        ("spout_neck", [(0, -0.0080), (0.0295, -0.0080), (0.0295, 0.0022), (0.0262, 0.0048), (0.0262, 0.0170), (0, 0.0170)], 30, paint),
        ("cap_gasket", [(0, 0.0140), (0.0284, 0.0140), (0.0284, 0.0175), (0, 0.0175)], 24, rubber),
        ("spout_cap", [(0, 0.0165), (0.0300, 0.0165), (0.0315, 0.0180), (0.0315, 0.0240), (0.0295, 0.0265), (0, 0.0272)], 30, paint),
    ):
        obj = make_lathe(name, profile, segments=segs, mat=mat)
        basis = obj.matrix_basis.copy()
        obj.data.transform(basis.inverted() @ SPOUT @ basis)
        parts.append(obj)

    hinge = [(-0.0460, -0.004, 0.001, 1), (-0.0240, -0.004, 0.001, 1), (-0.0335, 0.025, 0.0055, 3), (-0.0455, 0.025, 0.0055, 3)]
    # Latch ears root inside the neck wall; the sloped top edge clears the gasket and cap.
    catch = [(0.0180, -0.002, 0.001, 1), (0.0550, -0.002, 0.0050, 3), (0.0550, 0.0200, 0.0050, 3),
             (0.0440, 0.0200, 0.001, 1), (0.0180, 0.0090, 0.001, 1)]
    bm = bmesh.new()
    for corners, y0, y1 in ((hinge, 0.0088, 0.0122), (catch, 0.0130, 0.0160)):
        for s in (-1, 1):
            _skin(bm, [[(x, s * y, z) for x, z in _rounded_loop(corners)] for y in (y0, y1)])
    # Yoke over the cap, hinge pin to lever pivot.
    _strap(bm, _march((-0.0396, 0.0150), [
        (85.0, 0.00835), (64.0, 0.0024), (43.0, 0.0024), (21.5, 0.0024), (0.0, 0.0663),
        (-22.0, 0.0024), (-44.0, 0.0024), (-66.0, 0.0045),
    ]), 0.0019, 0.0080)
    parts.append(_finish("cap_yoke_and_lugs", bm, paint, SPOUT))

    bm = bmesh.new()
    # The thumb tab stays above z=0.0055, the crest of the seam bead running underneath.
    _strap(bm, _march((0.0350, 0.0318), [
        (-20.0, 0.0026), *((h, 0.0030) for h in (-32.4, -44.8, -57.2, -69.6)), (-82.0, 0.0074),
        *((h, 0.001625) for h in (-68.9, -55.7, -42.6, -29.4, -16.3, -3.1)), (10.0, 0.0060),
    ]), 0.0016, 0.0115)
    parts.append(_finish("cam_lever", bm, zinc, SPOUT, smooth=45.0))

    bm = bmesh.new()
    _rod(bm, -0.0395, 0.0190, -0.0145, 0.0145, 0.0032, 10)  # hinge pin through both lugs
    _rod(bm, 0.0395, 0.0215, -0.0115, 0.0115, 0.0045, 12)  # lever pivot barrel
    _rod(bm, 0.0430, 0.0112, -0.0175, 0.0175, 0.0030, 8)  # catch bar the cam bears on
    _rod(bm, 0.0495, 0.0145, -0.0262, 0.0195, 0.0022, 8)  # locking pin outside the lever
    down = Vector((math.sqrt(0.5), 0.0, -math.sqrt(0.5)))  # world -Z seen from the spout frame
    centre = Vector((0.0495, -0.0240, 0.0145)) + down * 0.0055
    rings = []
    for k in range(14):
        a = math.tau * k / 14
        out = Vector((0.0, math.cos(a), 0.0)) - down * math.sin(a)
        binormal = down.cross(Vector((0.0, 1.0, 0.0)))
        rings.append([
            centre + out * 0.0060 + (out * math.cos(b) + binormal * math.sin(b)) * 0.0013
            for b in (math.tau * i / 5 for i in range(5))
        ])
    _skin(bm, rings, closed=True)
    parts.append(_finish("latch_hardware", bm, zinc, SPOUT, smooth=80.0))
    return parts


def build() -> dict:
    enamel = _enamel("jerrycan_red_enamel", _rib_ridges)
    seam_enamel = _enamel("jerrycan_red_enamel_seam", _seam_crest)
    zinc = mat_metal("jerrycan_brushed_zinc", kind="brushed_steel", color=(0.60, 0.63, 0.66), roughness=0.38, wear=0.15, seed=3.0)
    rubber = mat_rubber("jerrycan_gasket_rubber", seed=5.0)
    return {"objects": _body(enamel, seam_enamel) + _handles(enamel) + _spout(enamel, zinc, rubber), "glass_objects": []}
