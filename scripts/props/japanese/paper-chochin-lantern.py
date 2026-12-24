"""Ribbed chochin paper lantern on a cedar stand. Original procedural geometry, CC0 1.0."""
import math

import bmesh
from mathutils import Vector

from pipeline.craft_lib import make_beveled_box, make_mortise_member, make_swept_tube, new_mesh_object
from pipeline.pbr_materials import (_add_obj_coord, _init_mat, _mix_color, mat_ceramic, mat_emissive, mat_metal,
                                    mat_wood)

PROP_META = {
    "id": "paper-chochin-lantern",
    "name_ja": "提灯スタンド付き和風赤白提灯",
    "name_en": "Ribbed Japanese Chochin Paper Lantern",
    "category": "japanese",
    "budget_tier": "medium",
    "tex_res": 2048,
    "tags": [
        "提灯", "ちょうちん", "赤白", "和紙", "祭り", "和風", "灯り", "杉",
        "chochin", "paper lantern", "japanese", "festival", "washi", "cedar stand", "candle light",
    ],
    "description_ja": (
        "杉のスタンドに吊るした、赤白の和紙提灯です。竹ひごの骨に沿って胴が細かく波打ち、"
        "上下の口輪は艶のある黒漆塗り。金具の弦を木の掛け釘に掛けて吊るし、"
        "内側ではろうそくの火が暖かく灯ります。床置きにも卓上にも使えます。"
    ),
    "description_en": (
        "A red and warm-cream washi chochin hanging from a mortised cedar stand. The oval paper body ripples over "
        "its bamboo ribs between glossy black lacquered collars, and a brass bail hooks over the stand's turned peg. "
        "A lit candle stands inside the bottom collar and glows through the paper."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("ground_contact_post_foot", (0.060, 0.040, 0.030), (0.20, -0.30, 0.14)),
        ("bail_on_peg", (0.0, -0.004, 0.522), (0.13, -0.20, 0.07)),
        ("top_collar_ribs", (0.020, -0.050, 0.435), (0.10, -0.22, 0.13)),
        ("arm_post_joint", (0.0, 0.095, 0.515), (0.24, -0.06, 0.05)),
    ],
    "cross_sections": [
        ("paper_shell_candle", "X", 0.0),
        ("bail_collars", "Y", -0.004),
    ],
}

HANG_Y = -0.004          # lantern axis, bail and peg share this plane
BOARD_TOP = 0.038
POST_Y = 0.112
ARM_Z = 0.528
COLLAR_LO, COLLAR_HI = 0.114, 0.452  # underside of the bottom collar, top of the top collar
FLAME_Z = COLLAR_LO + 0.103
PAPER_LO, PAPER_H = 0.134, 0.300
PAPER_SEGS = 28          # facets round the outside of the paper; the inside carries half as many
RIBS = 14
RED_RIBS = 3
RIB_PITCH = PAPER_H / RIBS
RIB_SAG = 0.0040         # how far the paper hollows between two ribs


def revolve(name, rows, mat, segs, base=(0.0, 0.0, 0.0), axis=(0.0, 0.0, 1.0), closed=False, smooth=40.0):
    """Revolve (radius, height) rows; radius 0 is a pole, `closed` joins last row to first."""
    a = Vector(axis).normalized()
    u = Vector((1.0, 0.0, 0.0))
    v = a.cross(u)
    base = Vector(base)
    bm = bmesh.new()
    rings = []
    for r, h in rows:
        if r == 0.0:
            rings.append([bm.verts.new(base + a * h)])
            continue
        angles = [2.0 * math.pi * i / segs for i in range(segs)]
        rings.append([bm.verts.new(base + a * h + (u * math.cos(p) + v * math.sin(p)) * r) for p in angles])
    pairs = list(zip(rings, rings[1:]))
    if closed:
        pairs.append((rings[-1], rings[0]))
    for lo, hi in pairs:
        for i in range(segs):
            j = (i + 1) % segs
            if len(hi) == 1:
                bm.faces.new((lo[i], lo[j], hi[0]))
            elif len(lo) == 1:
                bm.faces.new((lo[0], hi[j], hi[i]))
            else:
                bm.faces.new((lo[i], lo[j], hi[j], hi[i]))
    if not closed:
        for ring in (rings[0], rings[-1]):
            if len(ring) > 1:
                bm.faces.new(ring)
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth)


def paper_point(height, depth):
    """(radius, z) on the oval body `height` above the paper's lower edge, sunk `depth` along the surface normal."""
    def radius(h):
        return 0.046 + 0.047 * (1.0 - abs(2.0 * h / PAPER_H - 1.0) ** 2.6) ** 0.62

    slope = (radius(height + 1e-4) - radius(height - 1e-4)) / 2e-4
    norm = math.hypot(1.0, slope)
    return radius(height) - depth / norm, PAPER_LO + height + depth * slope / norm


def paper_shell(cream, red):
    """One closed washi skin: creased over every rib outside, plain and half as dense inside, edges set in the collars."""
    bm = bmesh.new()

    def ring(radius, z, segs):
        turns = [2.0 * math.pi * i / segs for i in range(segs)]
        return [bm.verts.new((radius * math.cos(a), HANG_Y + radius * math.sin(a), z)) for a in turns]

    top = PAPER_LO + PAPER_H
    # A rib is a crest between two hollows; past the first and last crest the paper runs straight into the collar.
    ribs = [(rib + 0.5 + side * 0.25, RIB_SAG * abs(side)) for rib in range(RIBS) for side in (-1, 0, 1)][1:-1]
    outer = [(0.046, PAPER_LO), *(paper_point(t * RIB_PITCH, depth) for t, depth in ribs), (0.046, top)]
    inner = [(0.041, PAPER_LO), *(paper_point(h, RIB_SAG + 0.0014) for h in (0.020, 0.062, 0.150, 0.238, 0.280)),
             (0.041, top)]
    outer = [ring(r, z, PAPER_SEGS) for r, z in outer]
    inner = [ring(r, z, PAPER_SEGS // 2) for r, z in inner]
    painted = 3 * RED_RIBS - 1  # bands from each end to the hollow just past the last red rib
    for rings in (outer, inner):
        for band, (lo, hi) in enumerate(zip(rings, rings[1:])):
            for i in range(len(lo)):
                j = (i + 1) % len(lo)
                f = bm.faces.new((lo[i], lo[j], hi[j], hi[i]))
                f.material_index = int(rings is outer and not painted <= band < len(rings) - 1 - painted)
    for wide, slim in ((outer[0], inner[0]), (outer[-1], inner[-1])):
        for i in range(len(slim)):
            a, b, c = wide[2 * i], wide[2 * i + 1], wide[(2 * i + 2) % PAPER_SEGS]
            p, q = slim[i], slim[(i + 1) % len(slim)]
            for tri in ((a, b, p), (b, q, p), (b, c, q)):
                bm.faces.new(tri)
    # Crests fold by 49 deg or more and must stay creased; hollows turn by 37 deg or less and must stay smooth.
    # Averaging a crest's normals cancels the relief. LOD1 re-marks edges at 38 deg, which keeps the same split.
    obj = new_mesh_object("washi_body", bm, mat=cream, auto_smooth_deg=43.0)
    obj.data.materials.append(red)
    return obj


def washi(name, paint, fibre, glow, strength):
    """Matte kozo paper: pulp and fibres in colour, roughness and bump; candle fall-off and rib shadows in the glow."""
    mat, nt, bsdf, _ = _init_mat(name)
    coord = _add_obj_coord(nt)

    def calc(op, *args):
        node = nt.nodes.new("ShaderNodeMath")
        node.operation = op
        for sock, arg in zip(node.inputs, args):
            if isinstance(arg, (int, float)):
                sock.default_value = arg
            else:
                nt.links.new(arg, sock)
        return node.outputs["Value"]

    def noise(scale, detail):
        node = nt.nodes.new("ShaderNodeTexNoise")
        node.inputs["Scale"].default_value = scale
        node.inputs["Detail"].default_value = detail
        nt.links.new(coord, node.inputs["Vector"])
        return node.outputs["Fac"]

    def fade(value, zero_at, one_at):
        node = nt.nodes.new("ShaderNodeMapRange")
        node.interpolation_type = "SMOOTHSTEP"
        node.inputs["From Min"].default_value = zero_at
        node.inputs["From Max"].default_value = one_at
        nt.links.new(value, node.inputs["Value"])
        return node.outputs["Result"]

    def strand(scale):
        # The mid-level contour of a smooth noise wanders like a long fibre; this is roughly the distance to it in metres.
        return calc("MULTIPLY", calc("ABSOLUTE", calc("SUBTRACT", noise(scale, 1.0), 0.5)), 2.0 / scale)

    split = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(coord, split.inputs["Vector"])
    z = split.outputs["Z"]
    pulp = noise(380.0, 2.0)
    cloud = fade(noise(38.0, 2.0), 0.36, 0.64)
    fibres = calc("MULTIPLY", fade(calc("MINIMUM", strand(75.0), strand(130.0)), 0.0007, 0.0001),
                  fade(noise(52.0, 0.0), 0.40, 0.58))
    half = RIB_PITCH / 2
    rib = fade(calc("PINGPONG", calc("SUBTRACT", z, PAPER_LO), half), half - 0.0024, half)

    tone = _mix_color(nt, calc("MULTIPLY_ADD", cloud, 0.5, calc("MULTIPLY", pulp, 0.5)),
                      tuple(0.80 * c for c in paint), paint)
    tone = _mix_color(nt, calc("MULTIPLY", fibres, 0.5), tone, fibre)
    tone = _mix_color(nt, calc("MULTIPLY", rib, 0.22), tone, tuple(0.5 * c for c in paint))
    nt.links.new(tone, bsdf.inputs["Base Color"])
    nt.links.new(calc("MULTIPLY_ADD", fibres, -0.04, calc("MULTIPLY_ADD", pulp, 0.12, 0.855)), bsdf.inputs["Roughness"])

    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 1.0
    bump.inputs["Distance"].default_value = 0.0003
    nt.links.new(calc("MULTIPLY_ADD", fibres, 0.35, calc("MULTIPLY", pulp, 0.9)), bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    # The baked material doubles emission, so the glow stays below the reflected light and leaves the rib shading readable.
    rise = calc("SUBTRACT", z, FLAME_Z)
    light = calc("DIVIDE", strength, calc("MULTIPLY_ADD", calc("MULTIPLY", rise, rise), 1.0 / 0.11 ** 2, 1.0))
    for mask, gain, level in ((cloud, 0.25, 0.75), (fibres, -0.25, 1.0), (rib, -0.45, 1.0)):
        light = calc("MULTIPLY", light, calc("MULTIPLY_ADD", mask, gain, level))
    bsdf.inputs["Emission Color"].default_value = (*glow, 1.0)
    nt.links.new(light, bsdf.inputs["Emission Strength"])
    return mat


def lean_grain(mat, angle):
    """Turn the object-space grain of `mat` about X, so that it can follow a diagonal member."""
    nt = mat.node_tree
    for link in [k for k in nt.links if k.from_node.type == "TEX_COORD"]:
        source, target = link.from_socket, link.to_socket
        turn = nt.nodes.new("ShaderNodeMapping")
        turn.inputs["Rotation"].default_value = (angle, 0.0, 0.0)
        nt.links.new(source, turn.inputs["Vector"])
        nt.links.new(turn.outputs["Vector"], target)
    return mat


def build() -> dict:
    def cedar(tag, axis, seed):
        return mat_wood(f"cl_cedar_{tag}", species="cedar", finish="satin", wear=0.12, grain_axis=axis, seed=seed)

    cedar_x, cedar_y, cedar_z = cedar("x", "X", 1.0), cedar("y", "Y", 2.0), cedar("z", "Z", 3.0)
    brace_lo, brace_hi = (0.0, 0.106, 0.455), (0.0, 0.046, 0.521)
    cedar_brace = lean_grain(cedar("brace", "Z", 4.0),
                             -math.atan2(brace_lo[1] - brace_hi[1], brace_hi[2] - brace_lo[2]))
    lacquer, _, coat, _ = _init_mat("cl_black_lacquer")
    coat.inputs["Base Color"].default_value = (0.012, 0.009, 0.008, 1.0)
    coat.inputs["Roughness"].default_value = 0.20
    brass = mat_metal("cl_aged_brass", kind="aged_brass", wear=0.16, seed=5.0)
    cream = washi("cl_washi_cream", (0.82, 0.71, 0.51), (0.60, 0.46, 0.28), (1.0, 0.62, 0.28), 0.36)
    red = washi("cl_washi_red", (0.60, 0.045, 0.030), (0.78, 0.20, 0.13), (1.0, 0.13, 0.05), 0.19)
    wax = mat_ceramic("cl_candle_wax", color=(0.88, 0.80, 0.64), glaze="matte", seed=6.0)
    flame = mat_emissive("cl_flame", color=(1.0, 0.66, 0.26), strength=6.0, base_color=(1.0, 0.80, 0.45))

    objs = []
    # Stand: runners are let 2.5 mm into the board, the post stands 18 mm into it, the arm tenon runs through the post.
    for tag, x in (("l", -0.098), ("r", 0.098)):
        objs.append(make_beveled_box(f"base_runner_{tag}", (0.034, 0.280, 0.018), (x, 0.0, 0.009), bevel=0.0025,
                                     segments=1, mat=cedar_y))
    objs += [
        make_beveled_box("base_board", (0.280, 0.276, BOARD_TOP - 0.0155), (0.0, 0.0, (BOARD_TOP + 0.0155) / 2),
                         bevel=0.0035, segments=2, mat=cedar_x),
        make_beveled_box("post_shoe", (0.048, 0.046, 0.016), (0.0, POST_Y, BOARD_TOP + 0.005), bevel=0.003,
                         segments=1, mat=cedar_x),
        make_beveled_box("post", (0.030, 0.028, 0.546), (0.0, POST_Y, 0.020 + 0.273), bevel=0.002, segments=2,
                         mat=cedar_z),
        make_beveled_box("post_cap", (0.042, 0.040, 0.020), (0.0, POST_Y, 0.570), bevel=0.004, segments=2, mat=cedar_x),
        make_beveled_box("arm", (0.022, 0.086, 0.030), (0.0, 0.063, ARM_Z), bevel=0.0022, segments=2, mat=cedar_y),
        make_beveled_box("arm_through_tenon", (0.013, 0.050, 0.019), (0.0, 0.114, ARM_Z), bevel=0.0012, segments=1,
                         mat=cedar_y),
        make_mortise_member("arm_brace", brace_lo, brace_hi, 0.014, 0.014, up_hint=(1, 0, 0), mat=cedar_brace),
        # The pin bears on the rear face of the post (y = 0.126), which draws the arm shoulder tight.
        revolve("tenon_pin", [(0.0024, 0.0), (0.0028, 0.0008), (0.0028, 0.0312), (0.0022, 0.0320)], lacquer, 10,
                (0.0, 0.1286, ARM_Z - 0.016)),
        revolve("hanging_peg", [(0.0070, 0.0), (0.0070, 0.0530), (0.0108, 0.0580), (0.0108, 0.0612), (0.0082, 0.0650),
                                (0.0, 0.0664)],
                cedar_y, 20, (0.0, 0.034, ARM_Z), axis=(0, -1, 0)),
    ]

    # Lantern: paper edges sit 4 mm inside each lacquered collar.
    axis_base = (0.0, HANG_Y, 0.0)
    lo, hi = COLLAR_LO, COLLAR_HI
    objs += [
        paper_shell(cream, red),
        revolve("collar_top", [(0.0375, hi - 0.022), (0.0512, hi - 0.022), (0.0530, hi - 0.0200), (0.0530, hi - 0.0025),
                               (0.0508, hi), (0.0392, hi), (0.0375, hi - 0.0016)],
                lacquer, 32, axis_base, closed=True),
        revolve("collar_bottom_cup", [(0.0490, lo), (0.0530, lo + 0.0035), (0.0530, lo + 0.0220), (0.0512, lo + 0.024),
                                      (0.0375, lo + 0.024), (0.0375, lo + 0.010), (0.0, lo + 0.010)],
                lacquer, 32, axis_base),
        revolve("candle", [(0.0118, lo + 0.008), (0.0118, lo + 0.076), (0.0102, lo + 0.079), (0.0, lo + 0.0765)],
                wax, 12, axis_base),
        revolve("candle_wick", [(0.0011, lo + 0.074), (0.0009, lo + 0.088)], lacquer, 6, axis_base),
        revolve("candle_flame", [(0.0, lo + 0.0835), (0.0044, lo + 0.0890), (0.0060, lo + 0.0965), (0.0044, lo + 0.1070),
                                 (0.0018, lo + 0.1170), (0.0, lo + 0.1230)],
                flame, 10, axis_base, smooth=80.0),
    ]

    # Bail: both wire ends run 10 mm down into the collar wall; the apex arc lies on the upper half of the peg.
    half = [(0.0455, hi - 0.010), (0.0455, hi + 0.006), (0.0445, hi + 0.018), (0.0415, hi + 0.0295), (0.0360, hi + 0.0405),
            (0.0285, hi + 0.0510), (0.0128, hi + 0.0685), (0.0092, ARM_Z - 0.0018)]
    reach = 0.0070 + 0.0017 - 0.0003
    half += [(reach * math.cos(math.radians(d)), ARM_Z + reach * math.sin(math.radians(d))) for d in (8, 28.5, 49, 69.5)]
    path = ([(x, HANG_Y, z) for x, z in half] + [(0.0, HANG_Y, ARM_Z + reach)]
            + [(-x, HANG_Y, z) for x, z in reversed(half)])
    objs.append(make_swept_tube("bail_wire", path, [0.0017] * len(path), ring_segs=6, mat=brass))
    for tag, x in (("l", -0.0455), ("r", 0.0455)):
        objs.append(revolve(f"bail_rosette_{tag}", [(0.0060, hi - 0.002), (0.0059, hi + 0.0012), (0.0038, hi + 0.0030),
                                                    (0.0, hi + 0.0036)], brass, 12, (x, HANG_Y, 0.0)))
    return {"objects": objs, "glass_objects": []}
