"""Andon floor lantern: mortised hinoki frame, kumiko over washi, pegged bent-wood handle. Front is -Y."""
import math

import bmesh

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_emissive, mat_metal, mat_wood

PROP_META = {
    "id": "andon-floor-lantern",
    "name_ja": "檜組子の和紙行灯（あんどん）",
    "name_en": "Hinoki & Washi Andon Floor Lantern",
    "category": "japanese",
    "budget_tier": "medium",
    "tex_res": 1024,
    "tags": ["行灯", "あんどん", "和紙", "檜", "組子", "照明", "和室",
             "andon", "lantern", "washi", "hinoki", "kumiko", "lighting", "japanese"],
    "description_ja": "留め継ぎの台座に檜の柱四本をほぞ差しし、桟と組子で和紙を支えた角行灯です。"
                      "上段には襷（たすき）の組子を入れ、裏張りの和紙越しに芯のあかりが暖かくにじみます。"
                      "籐を巻いた曲げ木の提げ手は、上桟に差し込んで角栓で留めています。",
    "description_en": "A square floor lantern in pale hinoki: four stiles tenoned into a mitred, spline-keyed "
                      "plinth, kumiko bars with a crossed tasuki band, and washi pasted behind them so the lamp "
                      "core glows through. The steam-bent handle is wrapped in rattan, socketed into the top "
                      "rails and pinned with square pegs.",
    "collider_mode": "convex",
    "closeup_targets": [
        ("plinth_mitre_ground_contact", (-0.135, -0.145, 0.035), (-0.17, -0.30, 0.12)),
        ("tasuki_kumiko_on_washi", (0.040, -0.118, 0.485), (0.10, -0.30, 0.07)),
        ("pegged_handle_socket", (0.118, 0.0, 0.565), (0.26, -0.16, 0.12)),
        ("lamp_core_through_top", (0.0, 0.02, 0.36), (0.05, -0.20, 0.42)),
    ],
    "cross_sections": [
        ("lamp_core_and_washi_layers", "X", 0.002),
        ("handle_tenon_in_top_rails", "Y", 0.0015),
    ],
}

TAU = math.tau
HINOKI = ((0.79, 0.60, 0.38), (0.63, 0.43, 0.24))   # early wood, late wood

STILE = 0.115                     # stile centre line on both axes
OPEN_LO, OPEN_HI = 0.070, 0.535   # clear opening between the bottom and top rails
BAR = 0.0055                      # kumiko face width
COLS = (-0.10775, -0.03592, 0.03592, 0.10775)   # three equal 66.3 mm bays between the stiles
BAND = 0.46592                    # bar under the tasuki band, placed so its bays are square
ROWS = (0.16692, 0.26659, 0.36626, BAND)
SPLINE = ((0.124, 0.1504), (0.1479, 0.1504), (0.1504, 0.1479), (0.1504, 0.124))
BOW, SPRING = 0.115, 0.590        # handle radius and the height where its bend starts
LAMP = (0.0, 0.0, 0.205)


def skin(bm, rings):
    """Skin equal rings into one closed shell; a one-point ring becomes a tip, end rings are capped."""
    rows = [[bm.verts.new(p) for p in ring] for ring in rings]
    faces = [bm.faces.new(row) for row in (rows[0], rows[-1]) if len(row) > 1]
    for a, b in zip(rows, rows[1:]):
        if len(a) < len(b):
            a, b = b, a
        for i, v in enumerate(a):
            j = (i + 1) % len(a)
            faces.append(bm.faces.new((v, a[j], b[0]) if len(b) == 1 else (v, a[j], b[j], b[i])))
    bmesh.ops.recalc_face_normals(bm, faces=faces)
    return rows


def spin(bm, profile, segs):
    """Turned shell from (radius, z) stations on the lantern axis."""
    skin(bm, [[(r * math.cos(TAU * i / segs), r * math.sin(TAU * i / segs), z) for i in range(segs)]
              if r else [(0.0, 0.0, z)] for r, z in profile])


def side(k):
    """Map face coordinates (u across, d outward, z up) onto side k; side 0 looks down -Y."""
    c, s = ((1, 0), (0, 1), (-1, 0), (0, -1))[k]
    return lambda u, d, z: (c * u + s * d, s * u - c * d, z)


def chamfered(w, h, c):
    """Rectangle with the small men-tori chamfer that every member carries."""
    a, b = w / 2, h / 2
    return [(c - a, -b), (a - c, -b), (a, c - b), (a, b - c), (a - c, b), (c - a, b), (-a, b - c), (-a, c - b)]


def bar(at, bm, a, b, width, near, far, c):
    """Chamfered bar between face points a and b (u, z), filling the depth near..far."""
    du, dz = b[0] - a[0], b[1] - a[1]
    run = math.hypot(du, dz)
    nu, nz = -dz / run, du / run
    mid, section = (near + far) / 2, chamfered(width, far - near, c)
    skin(bm, [[at(p[0] + nu * s, mid + t, p[1] + nz * s) for s, t in section] for p in (a, b)])


def peg(at, bm, u, z, root, face):
    """Square draw-peg driven from depth `root` until it stands just proud of `face`."""
    skin(bm, [[at(u + x * h, d, z + y * h) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
              for d, h in ((root, 0.0028), (face + 0.0004, 0.0028), (face + 0.0012, 0.0020))])


def plinth_outline(end, ease):
    """Elevation of a plinth rail relieved between two feet, its arrises softened by `ease`."""
    right = [(0.070 + (0.018 + ease) * math.cos(t), max(ease, (0.014 + ease) * math.sin(t)))
             for t in (math.radians(11.25 * i) for i in range(9))]
    return ([(-end, ease)] + [(-u, z) for u, z in right] + right[::-1]
            + [(end, ease), (end, 0.045 - ease), (-end, 0.045 - ease)])


def bow_section(a, grow=0.0):
    """Handle section at bend angle a: broad where it is socketed, slimmer and rounder at the grip."""
    return chamfered(0.025 - 0.005 * math.sin(a) + 2 * grow, 0.009 + 0.0015 * math.sin(a) + 2 * grow,
                     0.002 + 0.6 * grow)


def bow_ring(a, base, grow=0.0):
    """Handle ring at bend angle a, sprung from height `base`."""
    return [(math.cos(a) * (BOW + q), p, base + math.sin(a) * (BOW + q)) for p, q in bow_section(a, grow)]


def calc(nt, op, *args):
    """Math node whose operands are sockets or constants."""
    node = nt.nodes.new("ShaderNodeMath")
    node.operation = op
    for sock, value in zip(node.inputs, args):
        if isinstance(value, (int, float)):
            sock.default_value = value
        else:
            nt.links.new(value, sock)
    return node.outputs[0]


def noise(nt, vector, scale, detail, distortion=0.0):
    node = nt.nodes.new("ShaderNodeTexNoise")
    node.inputs["Scale"].default_value = scale
    node.inputs["Detail"].default_value = detail
    node.inputs["Distortion"].default_value = distortion
    nt.links.new(vector, node.inputs["Vector"])
    return node.outputs["Fac"]


def washi_light(mat):
    """Backlit paper is never uniform: fade it away from the lamp and shade in the kozo fibres."""
    nt = mat.node_tree
    vector = nt.nodes.new("ShaderNodeNewGeometry").outputs["Position"]
    reach = vector
    # the lamp is a tall tube, so height counts for less than sideways distance
    for op, operand in (("SUBTRACT", LAMP), ("MULTIPLY", (1.0, 1.0, 0.55)), ("LENGTH", None)):
        node = nt.nodes.new("ShaderNodeVectorMath")
        node.operation = op
        nt.links.new(reach, node.inputs[0])
        if operand:
            node.inputs[1].default_value = operand
        reach = node.outputs["Value" if op == "LENGTH" else "Vector"]
    fade = nt.nodes.new("ShaderNodeMapRange")
    fade.interpolation_type = "SMOOTHSTEP"
    for name, value in (("From Min", 0.110), ("From Max", 0.250), ("To Min", 1.0), ("To Max", 0.24)):
        fade.inputs[name].default_value = value
    nt.links.new(reach, fade.inputs["Value"])
    # iso-lines of a slow noise read as long, wandering fibres
    ridge = calc(nt, "ABSOLUTE", calc(nt, "SUBTRACT", noise(nt, vector, 36.0, 2.0, 1.2), 0.5))
    strand = calc(nt, "MINIMUM", 1.0, calc(nt, "ADD", 0.80, calc(nt, "MULTIPLY", 9.0, ridge)))
    cloud = calc(nt, "ADD", 0.80, calc(nt, "MULTIPLY", 0.36, noise(nt, vector, 14.0, 4.0)))
    glow = calc(nt, "MULTIPLY", fade.outputs["Result"], calc(nt, "MULTIPLY", strand, cloud))
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (0.34, 0.12, 0.028, 1.0)
    ramp.color_ramp.elements[1].color = (1.0, 0.76, 0.42, 1.0)
    ramp.color_ramp.elements.new(0.55).color = (0.88, 0.45, 0.15, 1.0)
    nt.links.new(glow, ramp.inputs["Fac"])
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Emission Color"])
    return mat


def bend_grain(mat):
    """Read wood figure from the unbent `grain_co` coordinates so it follows the handle's curve."""
    nt = mat.node_tree
    sockets = [link.to_socket for link in nt.links if link.from_node.type == "TEX_COORD"]
    assert sockets, "mat_wood no longer reads a Texture Coordinate node"
    unbent = nt.nodes.new("ShaderNodeAttribute")
    unbent.attribute_name = "grain_co"
    for sock in sockets:
        nt.links.new(unbent.outputs["Vector"], sock)
    return mat


def build() -> dict:
    parts = {key: bmesh.new() for key in ("X", "Y", "Z", "walnut", "washi", "rattan", "brass", "lamp")}

    for k in range(4):
        at, along = side(k), parts["XYXY"[k]]
        # mitred plinth rail; the 0.12 mm setback leaves a hairline joint instead of shared faces
        skin(along, [[at(u, d, z) for u, z in plinth_outline(end - 0.00012, ease)]
                     for d, end, ease in ((0.100, 0.100, 0.0), (0.14875, 0.14875, 0.0), (0.150, 0.1475, 0.0025))])
        for z in (0.0140, 0.0265):
            skin(parts["walnut"], [[at(u, d, h) for u, d in SPLINE] for h in (z, z + 0.0035)])

        # rails: the lower one is housed 3 mm into the plinth, both run 7 mm into the stiles
        bar(at, along, (-0.112, 0.0560), (0.112, 0.0560), 0.028, 0.107, 0.123, 0.0015)
        bar(at, along, (-0.112, 0.5475), (0.112, 0.5475), 0.025, 0.107, 0.123, 0.0015)

        # kumiko: each direction stops at its own depth so the half-laps read as laps
        for u in COLS[1:3]:
            bar(at, parts["Z"], (u, OPEN_LO - 0.008), (u, OPEN_HI + 0.008), BAR, 0.1114, 0.1196, 0.0008)
        for z in ROWS:
            bar(at, along, (-0.111, z), (0.111, z), BAR, 0.1114, 0.1190, 0.0008)
        for left, right in zip(COLS, COLS[1:]):
            top = OPEN_HI + BAR / 2
            bar(at, parts["Z"], (left, BAND), (right, top), 0.0042, 0.1114, 0.1179, 0.0007)
            bar(at, parts["Z"], (left, top), (right, BAND), 0.0042, 0.1114, 0.1173, 0.0007)

        # washi is pasted to the back of the kumiko and trapped in the frame on all four edges
        skin(parts["washi"], [[at(u, d, z) for u, z in ((-0.1085, 0.064), (0.1085, 0.064),
                                                        (0.1085, 0.541), (-0.1085, 0.541))]
                              for d in (0.1100, 0.1118)])

        # pegs on neighbouring faces are staggered, as they must be to miss each other in the stile
        lift = 0.0035 if k % 2 else -0.0035
        for u in (-STILE, STILE):
            for z in (0.0580, 0.5475):
                peg(at, parts["walnut"], u, z + lift, 0.1185, 0.125)
        if k % 2:
            peg(at, parts["walnut"], 0.0, 0.5475, 0.1125, 0.123)

    # stiles: 30 mm tenons in the plinth, tops weathered above the rails
    for sx in (-STILE, STILE):
        for sy in (-STILE, STILE):
            skin(parts["Z"], [[(sx + p, sy + q, z) for p, q in chamfered(w, w, c)]
                              for z, w, c in ((0.015, 0.020, 0.002), (0.5705, 0.020, 0.002), (0.5740, 0.0135, 0.0013))])

    # floor board housed 5.5 mm into the plinth rails, then the socket and opal lamp core
    skin(parts["X"], [[(x * 0.1055, y * 0.1055, z) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
                      for z in (0.030, 0.040)])
    spin(parts["brass"], [(0.030, 0.038), (0.030, 0.0445), (0.0168, 0.0510), (0.0168, 0.0900)], 32)
    # the dome is sampled at even 11.25 degree bends: it is what you see looking down into the lantern
    dome = [(0.0245 * math.cos(t), 0.265 + 0.0305 * math.sin(t))
            for t in (math.atan(0.0305 / 0.0245 * math.tan(math.radians(11.25 * i))) for i in range(1, 8))]
    spin(parts["lamp"], [(0.0145, 0.084), (0.0150, 0.092), (0.0235, 0.104), (0.0245, 0.116), (0.0245, 0.265),
                         *dome, (0.0, 0.2955)], 32)

    # bent handle: straight legs drop 20 mm into the side rails
    bow = bmesh.new()
    unbent = bow.verts.layers.float_vector.new("grain_co")
    leg = SPRING - 0.540
    stations = ([(math.pi, 0.540, 0.0)]
                + [(a, SPRING, leg + BOW * (math.pi - a)) for a in (math.pi * (1 - i / 24) for i in range(25))]
                + [(0.0, 0.540, 2 * leg + math.pi * BOW)])
    for (a, _, run), row in zip(stations, skin(bow, [bow_ring(a, base) for a, base, _ in stations])):
        for vert, (p, q) in zip(row, bow_section(a)):
            vert[unbent] = (p, q, run)

    # rattan grip: thirteen turns, each a crest between two valleys that bed on the handle
    skin(parts["rattan"], [bow_ring(math.radians(70 + 40 * j / 26), SPRING, 0.0017 if j % 2 else 0.0006)
                           for j in range(27)])

    def hinoki(axis, seed):
        return mat_wood(f"hinoki_{axis.lower()}_{seed:.0f}", species="cedar", finish="satin", wear=0.07,
                        grain_axis=axis, color_override=HINOKI, seed=seed)

    finishes = {
        "X": (hinoki("X", 1.0), 35.0),
        "Y": (hinoki("Y", 2.0), 35.0),
        "Z": (hinoki("Z", 3.0), 35.0),
        "walnut": (mat_wood("walnut_pegs", species="walnut", finish="satin", wear=0.06, grain_axis="X", seed=5.0), 35.0),
        "washi": (washi_light(mat_emissive("backlit_washi", color=(1.0, 0.76, 0.42), strength=1.25,
                                           base_color=(0.62, 0.53, 0.40))), 35.0),
        "rattan": (mat_wood("rattan_wrap", species="bamboo", finish="satin", wear=0.10, grain_axis="Y",
                            color_override=((0.50, 0.29, 0.12), (0.33, 0.17, 0.065)), seed=6.0), 62.0),
        "brass": (mat_metal("lamp_socket", kind="aged_brass", seed=7.0), 40.0),
        "lamp": (mat_emissive("opal_lamp", color=(1.0, 0.82, 0.55), strength=3.0, base_color=(0.90, 0.86, 0.78)), 50.0),
    }
    objects = [new_mesh_object(f"andon_{key}", parts[key], mat, auto_smooth_deg=deg)
               for key, (mat, deg) in finishes.items()]
    objects.append(new_mesh_object("andon_handle", bow, bend_grain(hinoki("Z", 4.0))))
    return {"objects": objects, "glass_objects": []}
