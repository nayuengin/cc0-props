"""Matte olive camping LED lantern: rubber base ring, clear cylinder, steel guard pillars, vented cap, wire bail."""

import math

import bmesh
from mathutils import Matrix, Vector

from pipeline.craft_lib import apply_smooth_by_angle, boolean_cut, make_swept_tube, new_mesh_object
from pipeline.pbr_materials import mat_emissive, mat_glass, mat_metal, mat_plastic, mat_rubber

PROP_META = {
    "id": "camping-led-lantern",
    "name_ja": "アウトドアLEDキャンプランタン",
    "name_en": "Matte Olive Camping LED Lantern",
    "category": "lighting",
    "budget_tier": "small",
    "tex_res": 1024,  # the LED core line is about 1 mm wide; 512 smears it
    "tags": [
        "照明", "ランタン", "キャンプ", "アウトドア", "LED", "オリーブ", "充電式",
        "lighting", "lantern", "camping", "outdoor", "led lantern", "olive", "rechargeable",
    ],
    "description_ja": (
        "つや消しオリーブの本体に、衝撃を受け止めるゴムの台座リングを履かせたLEDランタンです。"
        "透明な筒の中でフィラメント型のLEDが暖かく光り、3本のスチール支柱が通気口付きの天蓋を支えます。"
        "正面には真鍮の調光つまみ、その横にゴム蓋付きのUSB-C端子があり、上部のワイヤーハンドルで持ち運べます。"
    ),
    "description_en": (
        "A matte olive LED camping lantern on a shock-absorbing rubber base ring. Warm filament-style LEDs glow inside a "
        "clear cylinder, guarded by three steel pillars that carry a vented domed cap. The body has a scalloped brass "
        "dimmer knob and a recessed USB-C port with a rubber flap, and a steel wire bail hinges on side bosses."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("rubber-base-ground-contact", (0.0, -0.060, 0.014), (0.09, -0.19, 0.07)),
        ("dimmer-knob-and-usb-flap", (0.020, -0.050, 0.041), (0.08, -0.15, 0.04)),
        ("bail-hinge-boss-and-vents", (0.055, 0.0, 0.160), (0.12, -0.13, 0.04)),
        ("led-pillar-in-clear-cylinder", (0.0, 0.0, 0.108), (0.06, -0.23, 0.03)),
    ],
    "cross_sections": [
        ("knob-led-and-vented-cap", "X", 0.0008),
        ("bail-bosses-and-cylinder-wall", "Y", 0.0008),
    ],
}

KNOB_Z = 0.0415
USB_Z = 0.0440
BOSS_Z = 0.1555
HOUSING_SIDES = 32  # base and body share one side count, so their seam is a level, regular polygon


def _revolve(name, chains, mat, segs, *, closed=False, wave=0.0, slots=None, frame=None, smooth=38.0):
    """Revolve chains of (r, z[, columns]) points into one watertight shell; r == 0 makes a pole.

    slots = (row, inner_radius, columns) opens real windows in one wall row, all leading into one shared hollow.
    wave alternates the radius of the widest rings, which scallops the rim as real relief.
    """
    bm = bmesh.new()
    rows = []
    widest = max(point[0] for chain in chains for point in chain)
    for chain in chains:
        rings = []
        for r, z, *columns in chain:
            count = 1 if r == 0 else (columns[0] if columns else segs)
            ring = []
            for j in range(count):
                a = math.tau * j / count
                rr = r + (wave * (-1) ** j if r == widest else 0.0)
                ring.append(bm.verts.new((rr * math.cos(a), rr * math.sin(a), z)))
            rings.append(ring)
        rows += zip(rings, rings[1:] + rings[:1] if closed else rings[1:])
    for i, (low, high) in enumerate(rows):
        m = max(len(low), len(high))

        def pick(ring, k):
            return ring[(2 * k * len(ring) + m) // (2 * m) % len(ring)]

        for j in range(m):
            if slots and i == slots[0] and j in slots[2]:
                continue
            corners = dict.fromkeys((pick(low, j), pick(low, j + 1), pick(high, j + 1), pick(high, j)))
            bm.faces.new(list(corners))
    if slots:
        sill, lintel = rows[slots[0]]
        inset = slots[1] / sill[0].co.xy.length
        floor, ceiling = [], []
        for j in slots[2]:
            k = (j + 1) % segs
            rim = (sill[j], sill[k], lintel[k], lintel[j])
            back = [bm.verts.new((v.co.x * inset, v.co.y * inset, v.co.z)) for v in rim]
            for a in range(4):
                b = (a + 1) % 4
                bm.faces.new((rim[a], rim[b], back[b], back[a]))
            floor += back[:2]
            ceiling += back[:1:-1]
        bm.faces.new(floor)
        bm.faces.new(ceiling)
        for a in range(1, len(floor), 2):
            b = (a + 1) % len(floor)
            bm.faces.new((floor[a], floor[b], ceiling[b], ceiling[a]))
        # Only the window corners need the sill ring; elsewhere each wall column is one flat face.
        plain = [bm.edges.get((sill[j], sill[(j + 1) % segs])) for j in range(segs) if j not in slots[2]]
        bmesh.ops.dissolve_edges(bm, edges=plain, use_verts=True)
    # Flat caps become n-gons: same shape, two triangles cheaper each.
    flat = [v for v in bm.verts if not (v.co.x or v.co.y) and all(e.other_vert(v).co.z == v.co.z for e in v.link_edges)]
    bmesh.ops.dissolve_verts(bm, verts=flat)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if frame is not None:
        bm.transform(frame)
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth)


def _facing(angle_deg, z):
    """Frame on the lantern axis: local Z points outward at angle_deg, local Y points up."""
    a = math.radians(angle_deg)
    turn = Vector((math.cos(a), math.sin(a), 0)).to_track_quat("Z", "Y").to_matrix().to_4x4()
    return Matrix.Translation((0, 0, z)) @ turn


def _slab(name, width, height, depth, mat, frame, corner=0.0, top=None):
    """Slab spanning local z = depth[0]..depth[1]; corner chamfers its corners, top overrides the upper two."""
    w, h, c = width / 2, height / 2, corner
    t = c if top is None else top
    outline = list(dict.fromkeys([
        (w, c - h), (w, h - t), (w - t, h), (t - w, h), (-w, h - t), (-w, c - h), (c - w, -h), (w - c, -h),
    ]))
    bm = bmesh.new()
    back, front = ([bm.verts.new(frame @ Vector((x, y, z))) for x, y in outline] for z in depth)
    bm.faces.new(back[::-1])
    bm.faces.new(front)
    for i in range(len(outline)):
        j = (i + 1) % len(outline)
        bm.faces.new((back[i], back[j], front[j], front[i]))
    return new_mesh_object(name, bm, mat=mat)


def _filament_glow():
    """Emissive rod material: dark end caps, amber tube, hotter line where the rods' `core` attribute peaks.

    The contrast lives in the emission color because the baker replaces emission strength with one constant.
    """
    mat = mat_emissive("lantern_led_filament", strength=4.0)
    nt = mat.node_tree
    coord, split, lit, core, ramp, glow = (nt.nodes.new(f"ShaderNode{kind}") for kind in (
        "TexCoord", "SeparateXYZ", "Math", "Attribute", "ValToRGB", "VectorMath"))
    lit.operation = "COMPARE"  # 1 along the lit span, 0 on the last 4.5 mm above and below it
    lit.inputs[1].default_value = 0.1060
    lit.inputs[2].default_value = 0.0325
    core.attribute_name = "core"
    amber, hot = ramp.color_ramp.elements
    amber.position, amber.color = 0.3, (0.82, 0.34, 0.08, 1.0)
    hot.position, hot.color = 0.7, (1.0, 0.92, 0.70, 1.0)
    glow.operation = "SCALE"
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    for source, target in (
        (coord.outputs["Object"], split.inputs[0]),
        (split.outputs["Z"], lit.inputs[0]),
        (core.outputs["Fac"], ramp.inputs["Fac"]),
        (ramp.outputs["Color"], glow.inputs[0]),
        (lit.outputs[0], glow.inputs["Scale"]),
        (glow.outputs["Vector"], bsdf.inputs["Base Color"]),
        (glow.outputs["Vector"], bsdf.inputs["Emission Color"]),
    ):
        nt.links.new(source, target)
    return mat


def build() -> dict:
    olive = mat_metal("lantern_olive_paint", kind="aluminum", color=(0.115, 0.125, 0.055),
                      roughness=0.62, wear=0.10, painted=True, seed=1.0)
    rubber = mat_rubber("lantern_rubber", color=(0.035, 0.037, 0.038), seed=2.0)
    brass = mat_metal("lantern_brass", kind="brass", wear=0.12, seed=3.0)
    steel = mat_metal("lantern_steel", kind="brushed_steel", wear=0.12, seed=4.0)
    white = mat_plastic("lantern_led_mount", color=(0.82, 0.80, 0.74), roughness=0.42, seed=5.0)
    glow = _filament_glow()
    clear = mat_glass("lantern_polycarbonate", color=(0.93, 0.97, 0.96), roughness=0.05, alpha=0.20)

    # USB-C port: a steel-lined pocket in its own flat boss. The body stays a pure revolve, so no cut bends its normals.
    usb = _facing(-42, USB_Z)
    port = _slab("usb_port_boss", 0.0150, 0.0090, (0.0500, 0.0590), olive, usb, corner=0.0016)
    boolean_cut(port, _slab("usb_cutter", 0.0094, 0.0038, (0.0553, 0.0600), steel, usb, corner=0.0012))
    apply_smooth_by_angle(port)  # the cut leaves its new edges unmarked, which would smear the front face
    port.data.materials.append(steel)
    to_port = usb.inverted()
    for face in port.data.polygons:
        x, y, z = to_port @ face.center
        if abs(x) < 0.0050 and abs(y) < 0.0022 and 0.0520 < z < 0.0589:
            face.material_index = len(port.data.materials) - 1
    # The rubber flap hangs open from the lower edge of the boss.
    hinge = _facing(-42, 0.0400) @ Matrix.Translation((0, 0, 0.0586)) @ Matrix.Rotation(math.radians(-25), 4, "X")

    knob = _facing(-90, KNOB_Z)
    led_turn = Matrix.Rotation(math.radians(-20), 4, "Z")
    objs = [
        # The base shoulder nests into the body as a cone, so neither part spends triangles on a hidden cap.
        _revolve("rubber_base_ring", [[
            (0, 0), (0.0605, 0), (0.0650, 0.0045), (0.0650, 0.0170), (0, 0.0528),
        ]], rubber, HOUSING_SIDES),
        _revolve("body_collar", [[
            (0, 0.0500), (0.0550, 0.0200), (0.0550, 0.0595), (0.0515, 0.0640), (0, 0.0640),
        ]], olive, HOUSING_SIDES),
        port,
        _slab("usb_tongue", 0.0062, 0.0009, (0.0545, 0.0580), rubber, usb),
        _slab("usb_flap", 0.0125, 0.0095, (-0.0009, 0.0009), rubber, hinge @ Matrix.Translation((0, -0.0033, 0)),
              corner=0.0018, top=0.0),
        _slab("usb_flap_plug", 0.0078, 0.0030, (0.0004, 0.0028), rubber, hinge @ Matrix.Translation((0, -0.0045, 0))),
        _revolve("dimmer_knob", [[
            (0, 0.0510), (0.0108, 0.0510), (0.0108, 0.0628), (0.0092, 0.0642), (0, 0.0642),
        ]], brass, 20, wave=0.0005, frame=knob),
        _slab("knob_mark", 0.0014, 0.0050, (0.0636, 0.0647), white, knob @ Matrix.Translation((0, 0.0050, 0))),
        # Eight open vents; the half-column turn puts each hinge midway between two of them.
        # The dome bends by less than 8 degrees at every ring, so its outline reads as one curve.
        _revolve("vented_cap", [[
            (0, 0.1490), (0.0530, 0.1490), (0.0530, 0.1605), (0.0530, 0.1695), (0.0565, 0.1712, 40),
            (0.0565, 0.1745, 40), (0.0485, 0.1792, 30), (0.0385, 0.1835, 20), (0.0260, 0.1870, 10),
            (0.0140, 0.1889, 10), (0, 0.18965),
        ]], olive, 32, slots=(2, 0.0500, range(1, 32, 4)), frame=Matrix.Rotation(math.radians(5.625), 4, "Z")),
        # One brass pin crosses the solid cap floor; its two ends are the hinge bosses.
        _revolve("hinge_pin", [[(0, -0.0602), (0.0045, -0.0602), (0.0045, 0.0602), (0, 0.0602)]], brass, 12,
                 frame=_facing(0, BOSS_Z)),
        _revolve("led_mount_lower", [[(0, 0.0610), (0.0120, 0.0610), (0.0120, 0.0690), (0, 0.0690)]], white, 6,
                 frame=led_turn),
        _revolve("led_mount_upper", [[(0, 0.1430), (0.0120, 0.1430), (0.0120, 0.1505), (0, 0.1505)]], white, 6,
                 frame=led_turn),
    ]
    # At 25 degrees no rod hides behind another in the front, hero or close-up view.
    for k in range(4):
        seat = Matrix.Rotation(math.radians(25 + 90 * k), 4, "Z") @ Matrix.Translation((0.0088, 0, 0))
        rod = _revolve(f"led_filament_{k}", [[(0, 0.0665), (0.0015, 0.0665), (0.0015, 0.1455), (0, 0.1455)]],
                       glow, 8, smooth=50.0, frame=seat)
        to_rod = seat.inverted()
        # Every second edge of the rod carries the core line, so one faces the viewer from any side.
        on_core = [float(abs(p.x * p.y) < 1e-8) for p in (to_rod @ v.co for v in rod.data.vertices)]
        rod.data.attributes.new("core", "FLOAT", "POINT").data.foreach_set("value", on_core)
        objs.append(rod)
    for k, angle in enumerate((90, 210, 330)):
        a = math.radians(angle)
        objs.append(_revolve(f"guard_pillar_{k}", [[(0, 0.0590), (0.0032, 0.0590), (0.0032, 0.1560), (0, 0.1560)]],
                             steel, 6, smooth=65.0,
                             frame=Matrix.Translation((0.0465 * math.cos(a), 0.0465 * math.sin(a), 0))))

    # Bail: both wire ends turn inward and seat in the hinge pin.
    hook = [(0.0535, BOSS_Z), (0.0598, BOSS_Z), (0.0613, 0.1559), (0.0624, 0.1570)]
    # Elliptical arch sampled by normal angle, so every bend turns by the same 9 degrees.
    half_width, rise = 0.0628, 0.0694
    arch = []
    for k in range(21):
        c, s = math.cos(math.pi * k / 20), math.sin(math.pi * k / 20)
        d = math.hypot(half_width * c, rise * s)
        arch.append((half_width**2 * c / d, 0.1585 + rise**2 * s / d))
    bail = hook + arch + [(-x, z) for x, z in reversed(hook)]
    # Eight sides: with fewer, the tube helper's 55 degree limit turns every long edge hard and the wire looks flat.
    objs.append(make_swept_tube("wire_bail", [Vector((x, 0, z)) for x, z in bail], [0.0021] * len(bail),
                                ring_segs=8, mat=steel))

    cylinder = _revolve("clear_cylinder", [[
        (0.0380, 0.0610), (0.0380, 0.1505), (0.0355, 0.1505, 10), (0.0355, 0.0610, 10),
    ]], clear, 20, closed=True)
    return {"objects": objs, "glass_objects": [cylinder]}
