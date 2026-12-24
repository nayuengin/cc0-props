"""Retro metal-cage desk fan - original procedural CC0 1.0 prop.

Units are metres, the front faces -Y and the rubber foot rests on z=0. Motor,
blades and cage are authored level, then swung together around the tilt pivot.
"""
import math

import bmesh
from mathutils import Matrix, Vector

from pipeline.craft_lib import make_lathe, make_swept_tube, new_mesh_object
from pipeline.pbr_materials import mat_metal, mat_plastic, mat_rubber

PROP_META = {
    "id": "desk-fan-retro",
    "name_ja": "レトロ金属ガード卓上扇風機",
    "name_en": "Retro Metal Cage Desk Fan",
    "category": "electronics",
    "budget_tier": "medium",
    "tex_res": 2048,  # the guard wires are only 2.6 mm wide
    "tags": [
        "扇風機", "レトロ", "昭和", "家電", "真鍮",
        "desk fan", "retro", "vintage", "appliance", "wire cage",
    ],
    "description_ja": (
        "セージグリーンの塗装と真鍮色の4枚羽根が目を引く、レトロな金属製の卓上扇風機です。"
        "同心円のリングと放射状のワイヤーで組んだガード、段違いの押しボタン、"
        "つまみねじで角度を変える首、首振り用の引きつまみまで立体で作り込んでいます。"
    ),
    "description_en": (
        "A vintage desk fan in sage-green enamel with four pitched brass-tinted blades, a wire guard of "
        "concentric rings and radial spokes, stepped speed buttons, a thumb-screw tilt pivot, and an "
        "oscillation pull-knob on the bullet-shaped motor housing."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("cage_medallion_and_blades", (0.0, -0.095, 0.252), (0.12, -0.28, 0.07)),
        ("tilt_pivot_thumbscrew", (0.012, 0.036, 0.178), (0.22, 0.17, 0.05)),
        ("left_vents_and_rear_guard_mount", (-0.044, 0.006, 0.238), (-0.207, 0.080, 0.037)),
        ("base_ground_contact", (0.055, -0.060, 0.008), (0.17, -0.22, 0.06)),
    ],
    "cross_sections": [
        ("motor_and_neck_section", "X", 0.0005),
        ("pivot_joint_section", "Y", 0.0355),
    ],
}

AXIS_Z = 0.232  # motor axis height before tilting
PIVOT = Vector((0.0, 0.036, 0.172))
TILT = Matrix.Translation(PIVOT) @ Matrix.Rotation(math.radians(-8.0), 4, "X") @ Matrix.Translation(-PIVOT)
RIM_R, RIM_Y = 0.1455, -0.052
WIRE_R = 0.0015


def _rect(u0, u1, v0, v1, radius, segs):
    """Points of a CCW rounded rectangle."""
    points = []
    for i, (u, v) in enumerate(((u1 - radius, v0 + radius), (u1 - radius, v1 - radius),
                                (u0 + radius, v1 - radius), (u0 + radius, v0 + radius))):
        for k in range(segs + 1):
            a = math.pi / 2 * (i - 1 + k / segs)
            points.append((u + radius * math.cos(a), v + radius * math.sin(a)))
    return points


def _bridge(bm, a, b):
    """Stitch two vertex rows: quads for equal counts, triangles where a row halves or closes on a pole."""
    if len(a) < len(b):
        a, b = b, a
    n, m = len(a), len(b)
    for i in range(n):
        j = (i + 1) % n
        if n == m:
            bm.faces.new((a[i], a[j], b[j], b[i]))
            continue
        near, far = (i + 1) // 2 % m, (i + 2) // 2 % m
        bm.faces.new((a[i], a[j], b[near]))
        if near != far:
            bm.faces.new((a[j], b[far], b[near]))


def _skin(bm, loops, closed=False):
    """Bridge point loops into one watertight shell; returns the vertex rows."""
    rows = [[bm.verts.new(p) for p in loop] for loop in loops]
    pairs = list(zip(rows, rows[1:]))
    if closed:
        pairs.append((rows[-1], rows[0]))
    else:
        for end in (rows[0], rows[-1]):
            if len(end) > 1:
                bm.faces.new(end)
    for a, b in pairs:
        _bridge(bm, a, b)
    return rows


def _finish(name, bm, mat, matrix=None, smooth=35.0):
    if matrix is not None:
        bm.transform(matrix)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth)


def _solid(name, loops, mat, matrix=None, smooth=35.0, closed=False):
    bm = bmesh.new()
    _skin(bm, loops, closed)
    return _finish(name, bm, mat, matrix, smooth)


def _tilt(obj):
    """Swing a finished head part around the pivot, wherever its helper stored the placement."""
    basis = obj.matrix_basis.copy()
    obj.data.transform(basis.inverted() @ TILT @ basis)
    return obj


def _polar(radius, y, a):
    return Vector((radius * math.sin(a), y, AXIS_Z + radius * math.cos(a)))


def _circle(radius, y, segs):
    return [_polar(radius, y, math.tau * k / segs) for k in range(segs)]


def _wire(name, points, up, steel, closed=False):
    """One round guard wire; `up` must stay perpendicular to the (planar) path.

    Every wire is its own part: its three sides then unwrap as undistorted strips several texels
    wide, and it stays below the size from which generate_lod1 edge-collapses a part.
    """
    last, up, loops = len(points) - 1, Vector(up), []
    for i, p in enumerate(points):
        ahead = points[(i + 1) % len(points)] if closed or i < last else p
        behind = points[i - 1] if closed or i > 0 else p
        side = (ahead - behind).normalized().cross(up)
        loops.append([
            p + (up * math.cos(a) + side * math.sin(a)) * WIRE_R
            for a in (math.tau * k / 3 for k in range(3))
        ])
    return _solid(name, loops, steel, TILT, smooth=180.0, closed=closed)


def _front_y(r):
    return RIM_Y - 0.058 * (1.0 - (r / RIM_R) ** 2.4)


def _rear_y(r):
    return -0.0198 - 0.0322 * ((r - 0.038) / (RIM_R - 0.038)) ** 2


def _cage(steel, enamel, brass):
    parts = []
    # Stations keep every turn of the bulge below 9 degrees; inner ends run over 5 mm into the medallion and mount plate.
    for label, count, radii, height in (
        ("front", 16, (0.0205, 0.052, 0.075, 0.098, 0.121, RIM_R), _front_y),
        ("rear", 12, (0.0375, 0.085, 0.118, RIM_R), _rear_y),
    ):
        for k in range(count):
            a = math.tau * (k + 0.5) / count
            parts.append(_wire(f"{label}_spoke_{k:02d}", [_polar(r, height(r), a) for r in radii],
                               (math.cos(a), 0.0, -math.sin(a)), steel))
    # Rings sit just inside the spokes and overlap them like spot-welded wire.
    for name, radius, y, segs in (
        ("front_ring_inner", 0.060, _front_y(0.060) + 0.0012, 48),
        ("front_ring_outer", 0.098, _front_y(0.098) + 0.0012, 32),
        ("rear_ring", 0.085, _rear_y(0.085) - 0.0012, 36),
    ):
        parts.append(_wire(name, _circle(radius, y, segs), (0.0, 1.0, 0.0), steel, closed=True))
    hoop = ((0.0034, -0.0045), (0.0034, 0.0045), (-0.0030, 0.0))
    parts.append(_solid("guard_rim", [_circle(RIM_R + dr, RIM_Y + dy, 48) for dr, dy in hoop], steel, TILT,
                        smooth=180.0, closed=True))

    # The rear spokes are seated in the edge of this plate, which is bolted to the front of the motor housing.
    parts.append(_solid("guard_mount_plate", [_circle(0.0445, -0.0150, 42), _circle(0.0425, -0.0232, 42)], steel, TILT))
    bm = bmesh.new()
    for k in range(4):
        _skin(bm, [
            [_polar(0.0335, y, math.tau * (k + 0.5) / 4) + Vector((r * math.cos(t), 0.0, r * math.sin(t)))
             for t in (math.tau * i / 6 for i in range(6))]
            for r, y in ((0.0036, -0.0222), (0.0033, -0.0262))
        ])
    parts.append(_finish("guard_mount_bolts", bm, brass, TILT))

    parts.append(_solid("medallion_plate", [_circle(0.0278, -0.1050, 36), _circle(0.0255, -0.1132, 36)], enamel, TILT))
    parts.append(_solid("medallion_badge", [_circle(0.0185, -0.1110, 16), _circle(0.0172, -0.1148, 32),
                                            [_polar(0.0, -0.1168, 0.0)]], brass, TILT))
    assert all(sum(len(f.vertices) - 2 for f in p.data.polygons) < 320 for p in parts), "LOD1 would collapse the guard"
    return parts


def _rotor(brass, steel):
    stations = [(0.014, 0.0125), (0.034, 0.0185), (0.063, 0.0330)]
    stations += [
        (0.086 + 0.034 * math.sin(a), 0.0385 * math.cos(a)) for a in (math.radians(15 * k) for k in range(6))
    ]
    stations.append((0.120, 0.0045))
    bm = bmesh.new()
    for blade in range(4):
        loops = []
        for r, half_chord in stations:
            u = (r - 0.014) / 0.106
            pitch = math.radians(36.0 - 16.0 * u)
            a = math.tau * blade / 4 + math.radians(16.0) * u * u
            centre = _polar(r, -0.054, a)
            around = Vector((math.cos(a), 0.0, -math.sin(a)))
            chord = around * math.cos(pitch) + Vector((0.0, math.sin(pitch), 0.0))
            normal = Vector((0.0, math.cos(pitch), 0.0)) - around * math.sin(pitch)
            # Every outline is trimmed from one evenly curved sheet: camber that follows the chord dents the tip and root.
            mid = [centre + chord * x - normal * (0.0065 - 4.4 * x * x) for x in (-half_chord, 0.0, half_chord)]
            loops.append([p + normal * 0.0011 for p in mid] + [p - normal * 0.0011 for p in reversed(mid)])
        _skin(bm, loops)
    # The spinner hub belongs to the same brass part as the blades it carries.
    dome = ((0.0225, -0.0400), (0.0225, -0.0540), (0.0187, -0.0687), (0.0100, -0.0776))
    hub = _skin(bm, [_circle(r, y, 20) for r, y in dome])
    # Smart-project takes its first view from the largest face and the next from the face most opposed to it. A square
    # in the rear cap and the flat nose make those straight back and straight ahead, so no UV seam crosses a blade.
    square = hub[0][::5]
    bmesh.ops.connect_verts(bm, verts=square)
    largest = max((f for f in bm.faces if len(f.verts) == 4), key=lambda f: f.calc_area())
    assert set(largest.verts) == set(square), "UV seams would cross the blades"
    return [
        _finish("fan_rotor", bm, brass, TILT, smooth=40.0),
        _solid("motor_shaft", [_circle(0.0050, -0.0150, 6), _circle(0.0050, -0.0450, 6)], steel, TILT),
    ]


def _motor(enamel, dark, brass):
    band = 1
    # The front row hides behind the mount plate, so it needs half the points. Tail rows follow the bullet's
    # ellipse with an even chord error and thin out towards the tip.
    rows = [(0.0415, -0.0165, 20), (0.0470, -0.0115, 40), (0.0470, 0.0300, 40)]
    rows += [
        (0.047 * math.cos(math.radians(d)), 0.030 + 0.0745 * math.sin(math.radians(d)), n)
        for d, n in ((14.1, 40), (28.6, 40), (43.0, 40), (56.4, 20), (68.5, 20), (79.8, 10))
    ]
    bm = bmesh.new()
    rows = _skin(bm, [_circle(*row) for row in rows] + [[_polar(0.0, 0.1045, 0.0)]])
    for k in (5, 7, 9, 11, 13, 26, 28, 30, 32, 34):
        quad = (rows[band][k], rows[band][k + 1], rows[band + 1][k + 1], rows[band + 1][k])
        face = bm.faces.get(quad)
        c = face.calc_center_median()
        inward = Vector((-c.x, 0.0, AXIS_Z - c.z)).normalized() * 0.005
        bm.faces.remove(face)
        # The pocket widens by 35 degrees behind its lip. Walls undercut by more than 30 degrees can never share a
        # 60 degree smart-project view with the enamel, where they would unfold across the lip and bake it dark.
        lip_v, floor_v = [], []
        for v in quad:
            across, along = Vector((v.co.x - c.x, 0.0, v.co.z - c.z)), Vector((0.0, v.co.y - c.y, 0.0))
            lip = c + across * 0.47 + along * 0.80
            lip_v.append(bm.verts.new(lip))
            floor_v.append(bm.verts.new(lip + inward + (across.normalized() + along.normalized()) * 0.0035))
        bm.faces.new(floor_v).material_index = 1
        for i in range(4):
            j = (i + 1) % 4
            bm.faces.new((quad[i], quad[j], lip_v[j], lip_v[i]))
            bm.faces.new((lip_v[i], lip_v[j], floor_v[j], floor_v[i])).material_index = 1
    housing = _finish("motor_housing", bm, enamel, TILT)
    housing.data.materials.append(dark)
    parts = [housing]

    parts.append(_tilt(make_lathe(
        "oscillation_knob", [(0, 0.0380), (0.0034, 0.0380), (0.0034, 0.0520), (0.0078, 0.0540),
                             (0.0092, 0.0585), (0.0074, 0.0632), (0, 0.0645)],
        segments=10, center=(0.0, 0.050, AXIS_Z), mat=brass)))

    # Two ears hang from the motor and clamp the neck knuckle.
    ear = [(0.0125 * math.cos(a), 0.0125 * math.sin(a)) for a in (-math.pi * k / 10 for k in range(11))]
    ear = [(0.0125, 0.028), *ear, (-0.0125, 0.028)]
    bm = bmesh.new()
    for x0, x1 in ((-0.0180, -0.0130), (0.0130, 0.0180)):
        _skin(bm, [[(x, PIVOT.y + dy, PIVOT.z + dz) for dy, dz in ear] for x in (x0, x1)])
    parts.append(_finish("pivot_ears", bm, enamel, TILT))
    return parts


def _stand(enamel, rubber, steel, brass, ivory, red):
    # One closed casting: rubber foot (first two rows), rolled rim, skirt, and a collar that needs fewer points.
    bm = bmesh.new()
    _skin(bm, [
        [(r * math.cos(t), r * math.sin(t), z) for t in (math.tau * k / n for k in range(n))]
        for r, z, n in ((0.0838, 0.0, 48), (0.0828, 0.0050, 48), (0.0869, 0.0083, 48), (0.0880, 0.0132, 48),
                        (0.0840, 0.0201, 48), (0.0560, 0.0300, 48), (0.0360, 0.0380, 24), (0.0250, 0.0500, 24),
                        (0.0215, 0.0600, 24))
    ])
    for face in bm.faces:
        if max(v.co.z for v in face.verts) < 0.006:
            face.material_index = 1
    base = _finish("cast_base_rubber_foot", bm, enamel, smooth=48.0)
    base.data.materials.append(rubber)
    parts = [base]

    curve = [Vector(p) for p in ((0, 0.002, 0.038), (0, 0.002, 0.085), (0, 0.024, 0.125), tuple(PIVOT))]
    neck = []
    for t in (k / 4 for k in range(5)):
        s = 1.0 - t
        neck.append(tuple(curve[0] * s**3 + curve[1] * 3 * s * s * t + curve[2] * 3 * s * t * t + curve[3] * t**3))
    parts.append(make_swept_tube("neck_column", neck, [0.0190 - 0.0078 * k / 4 for k in range(5)], ring_segs=12, mat=enamel))

    along_x = {"center": tuple(PIVOT), "close_bottom": True, "close_top": True}
    parts += [
        make_lathe("pivot_knuckle", [(0.0125, -0.0135), (0.0125, 0.0135)],
                   segments=16, rotation=(0.0, math.pi / 2, 0.0), mat=enamel, **along_x),
        make_lathe("pivot_nut", [(0.0074, 0.0165), (0.0074, 0.0225), (0.0048, 0.0258)],
                   segments=6, rotation=(0.0, -math.pi / 2, 0.0), mat=steel, **along_x),
    ]
    # A plain shank carries a head whose twelve scooped flutes form the grip.
    bm = bmesh.new()
    for radii, ends in (((0.0060,) * 8, ((0.0165, 1.0), (0.0215, 1.0))),
                        ((0.0120, 0.0108) * 12, ((0.0210, 1.0), (0.0305, 0.94)))):
        _skin(bm, [
            [PIVOT + Vector((x, r * s * math.cos(math.tau * i / len(radii)), r * s * math.sin(math.tau * i / len(radii))))
             for i, r in enumerate(radii)]
            for x, s in ends
        ])
    parts.append(_finish("thumb_screw", bm, brass))

    # Sloped control deck let into the base, keys rise 1.5 mm per speed step.
    deck = Matrix.Translation((0.0, -0.057, 0.030)) @ Matrix.Rotation(math.radians(19.0), 4, "X")
    bm = bmesh.new()
    _skin(bm, [
        [(x, y, z) for x, y in _rect(-0.043 + i, 0.043 - i, -0.0145 + i, 0.0145 - i, 0.006 - i, 3)]
        for i, z in ((0.0, -0.0090), (0.0, 0.0072), (0.0018, 0.0090))
    ])
    parts.append(_finish("button_deck", bm, enamel, deck))
    for step in range(4):
        x, top = -0.0297 + 0.0198 * step, 0.0130 + 0.0015 * step
        bm = bmesh.new()
        _skin(bm, [
            [(x + dx * w, dy * d, z) for dx, dy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            for w, d, z in ((0.0082, 0.0100, 0.0050), (0.0082, 0.0100, top - 0.0012), (0.0070, 0.0088, top))
        ])
        parts.append(_finish(f"speed_button_{step}", bm, ivory if step else red, deck))

    # Recessed mains inlet at the back of the base.
    bm = bmesh.new()
    _skin(bm, [
        [(x * w, y, 0.0140 + z * h) for x, z in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        for w, h, y in ((0.0110, 0.0060, 0.0760), (0.0110, 0.0060, 0.0908), (0.0088, 0.0040, 0.0908), (0.0088, 0.0040, 0.0884))
    ])
    parts.append(_finish("mains_inlet", bm, rubber))
    return parts


def _polished(mat, variation=1.5):
    """Swap mat_metal's sub-texel grain, which bakes to speckle, for a broad soft variation; 0 gives an even finish."""
    nodes = {node.type: node for node in mat.node_tree.nodes}
    nodes["TEX_NOISE"].inputs["Scale"].default_value = variation
    nodes["TEX_NOISE"].inputs["Detail"].default_value = 1.0
    nodes["BUMP"].inputs["Strength"].default_value = 0.0
    return mat


def build() -> dict:
    enamel = mat_metal("fan_sage_enamel", kind="cast_iron", color=(0.27, 0.37, 0.26), painted=True, wear=0.12, seed=2.0)
    steel = _polished(mat_metal("fan_guard_steel", kind="chrome", wear=0.10, seed=4.0))
    # Blades, hub, badge and knobs share one even satin finish: patchy gloss and edge wear showed as speckle on the blades.
    brass = _polished(mat_metal("fan_brass", kind="brass", color=(0.83, 0.54, 0.13), roughness=0.32, wear=0.0), variation=0.0)
    rubber = mat_rubber("fan_rubber", seed=10.0)
    ivory = mat_plastic("fan_ivory_keys", color=(0.82, 0.76, 0.60), roughness=0.34, seed=12.0)
    red = mat_plastic("fan_stop_key", color=(0.46, 0.05, 0.035), roughness=0.34, seed=14.0)
    dark = mat_metal("fan_motor_interior", kind="cast_iron", color=(0.02, 0.02, 0.022), roughness=0.85, seed=16.0)
    return {
        "objects": (
            _stand(enamel, rubber, steel, brass, ivory, red) + _motor(enamel, dark, brass)
            + _rotor(brass, steel) + _cage(steel, enamel, brass)
        ),
        "glass_objects": [],
    }
