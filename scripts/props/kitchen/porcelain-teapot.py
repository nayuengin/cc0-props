"""Ivory porcelain teapot with an overhead bamboo handle (CC0 1.0, fully procedural)."""
import math

import bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from pipeline.craft_lib import apply_all_modifiers, apply_smooth_by_angle, boolean_cut, new_mesh_object
from pipeline.pbr_materials import mat_ceramic, mat_metal, mat_wood

PROP_META = {
    "id": "porcelain-teapot",
    "name_ja": "白磁急須・ティーポット",
    "name_en": "Porcelain Teapot with Bamboo Handle",
    "category": "kitchen",
    "budget_tier": "medium",
    "tex_res": 2048,  # the 1.2 mm brass wire would be under 3 texels thick at 1024
    "tags": [
        "急須", "土瓶", "ティーポット", "白磁", "磁器", "竹", "茶器", "お茶", "和風",
        "teapot", "porcelain", "bamboo handle", "tea", "japanese", "tableware", "kitchen",
    ],
    "description_ja": (
        "象牙色の釉薬をかけた丸い白磁の土瓶です。胴から滑らかに立ち上がる中空の注ぎ口、"
        "蒸気穴のある落とし込みの蓋、無釉の高台を備え、"
        "肩の2つの耳に竹の弦を差し込んで真鍮線で巻き留めています。"
    ),
    "description_en": (
        "Rounded ivory-white porcelain teapot with a hollow spout that flares out of the body, a nested "
        "lid with a steam hole, an unglazed foot ring, and an arched bamboo handle socketed over two "
        "shoulder lugs and bound with brass wire."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("spout_body_blend", (0.048, 0.0, 0.050), (0.07, -0.20, 0.07)),
        ("lid_gallery_steam_hole", (-0.020, -0.010, 0.097), (0.05, -0.15, 0.13)),
        ("both_handle_lugs_spout_side_near", (-0.014, 0.0, 0.0965), (0.144, -0.121, 0.068)),
        ("foot_ring_ground", (-0.026, -0.034, 0.006), (0.04, -0.20, 0.03)),
    ],
    "cross_sections": [
        ("spout_channel_lid_handle", "Y", 0.0),
        ("body_wall_foot", "X", -0.026),
    ],
}

# Dimensions are millimetres; loft() converts to metres.
XC = -26.0  # body axis: the spout reaches +X, so this keeps the bounding box centred
SEGS = 30
RIM_SEGS = 48  # gallery ring and lid edge only: glossy circles that show every chord in close-up
BELLY_R, BELLY_H, BELLY_Z = 69.5, 46.0, 46.5
LUG_X = 48.0
CULM_R, CULM_SEGS = 5.6, 10
POST_R = CULM_R * math.cos(math.pi / CULM_SEGS) - 0.8  # lug post in the culm: clears its flats, not just its corners
UP = Vector((0.0, 0.0, 1.0))
SIDE = Vector((0.0, 1.0, 0.0))


def loft(rings, closed=False):
    """Skin rings (mm) into a watertight solid: n-gon end caps, or a torus when closed."""
    bm = bmesh.new()
    loops = [[bm.verts.new(Vector(p) * 0.001) for p in ring] for ring in rings]
    for a, b in list(zip(loops, loops[1:])) + ([(loops[-1], loops[0])] if closed else []):
        n, m = len(a), len(b)
        if n == m:
            for i in range(n):
                bm.faces.new((a[i - 1], a[i], b[i], b[i - 1]))
            continue
        # Segment count changes: zip triangles by angle; ties go to the coarser ring to keep the pattern symmetric.
        i = j = 0
        while i < n or j < m:
            if (i + 1) * m < (j + 1) * n + (n < m):
                bm.faces.new((a[i], a[(i + 1) % n], b[j % m]))
                i += 1
            else:
                bm.faces.new((a[i % n], b[(j + 1) % m], b[j]))
                j += 1
    if not closed:
        bm.faces.new(loops[0])
        bm.faces.new(loops[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def spin(profile, segs=SEGS):
    """Rings of a lathe profile [(r, z), ...] around the body axis."""
    return [
        [(XC + r * math.cos(math.tau * i / segs), r * math.sin(math.tau * i / segs), z) for i in range(segs)]
        for r, z in profile
    ]


def ring_at(centre, tangent, radius, segs):
    """Circle perpendicular to a tangent that lies in the XZ plane."""
    v = tangent.cross(SIDE)
    return [
        centre + (SIDE * math.cos(math.tau * i / segs) + v * math.sin(math.tau * i / segs)) * radius
        for i in range(segs)
    ]


def heading(deg):
    """Unit vector in the XZ plane, raised `deg` above +X."""
    return Vector((math.cos(math.radians(deg)), 0.0, math.sin(math.radians(deg))))


def belly_arc(a, b, r_low, r_high, n):
    """(r, z) points on the belly ellipse, evenly spaced in tangent angle so every bend is equally soft."""
    def tangent(phi):
        return math.atan2(b * math.cos(phi), -a * math.sin(phi))

    t0, t1 = tangent(-math.acos(r_low / a)), tangent(math.acos(r_high / a))
    phis = (math.atan2(-math.cos(t) / a, math.sin(t) / b) for t in (t0 + (t1 - t0) * i / n for i in range(n + 1)))
    return [(a * math.cos(p), BELLY_Z + b * math.sin(p)) for p in phis]


def belly_normal(p):
    """Exact outward normal of the belly ellipsoid at a point (mm)."""
    return Vector(((p.x - XC) / BELLY_R**2, p.y / BELLY_R**2, (p.z - BELLY_Z) / BELLY_H**2)).normalized()


def glaze_normals(obj, corners):
    """Give the corners picked by corners(face) the belly's exact normal, so joined parts shade as one glazed skin."""
    apply_all_modifiers(obj)
    mesh = obj.data
    normals = [corner.vector.copy() for corner in mesh.corner_normals]
    skin = []
    for face in mesh.polygons:
        picked = corners(face)
        skin += [(loop, vert) for loop, vert in zip(face.loop_indices, face.vertices) if vert in picked]
    for loop, vert in skin:
        normals[loop] = belly_normal(mesh.vertices[vert].co * 1000.0)
    mesh.normals_split_custom_set(normals)
    mesh.update()
    kept = all(mesh.corner_normals[loop].vector.angle(normals[loop]) < 0.02 for loop, _ in skin)
    assert skin and kept, f"{obj.name}: belly normals were not applied"


def root_ring(segs):
    """Corner picker for a flare: vertices 0..segs-1 lie on the pot wall, and only their visible strip counts."""
    return lambda face: range(segs) if segs <= max(face.vertices) < 2 * segs else ()


def flare(wall, origin, axis, tube_r, fillet, lift, segs, taper=0.0):
    """Concave fillet rings, tangent to the pot wall at the root and to the (tapering) tube `lift` above it."""
    def height(p):
        return (wall.ray_cast(p + axis * 100.0, -axis)[0] - p).dot(axis)

    on_axis = height(origin)
    v = axis.cross(SIDE)
    columns = []
    for i in range(segs):
        d = SIDE * math.cos(math.tau * i / segs) + v * math.sin(math.tau * i / segs)
        foot = origin + d * (tube_r + fillet)
        foot += axis * (height(foot) - 0.02)
        n = belly_normal(foot)
        climb = d.dot(n) / axis.dot(n)  # rise of the wall per mm towards the tube
        drop = on_axis + lift - (foot - origin).dot(axis)
        run = (fillet - taper * drop) / (1 - taper * climb)
        # The small extra rise lifts the first strip clear of the wall's flat facets.
        corner = foot + (axis * climb - d) * run + axis * (0.06 * fillet)
        top = origin + axis * (on_axis + lift) + d * tube_r
        columns.append([foot.lerp(corner, t).lerp(corner.lerp(top, t), t) for t in (0.0, 0.25, 0.5, 0.75, 1.0)])
    return list(zip(*columns)), origin + axis * on_axis


def bezier(ctrl, t):
    """Point and unit tangent on a cubic Bezier."""
    a, b, c, d = ctrl
    s = 1 - t
    point = a * s**3 + b * 3 * s * s * t + c * 3 * s * t * t + d * t**3
    return point, ((b - a) * s * s + (c - b) * 2 * s * t + (d - c) * t * t).normalized()


def build_spout(wall, body, porcelain):
    segs, bore = 16, 8
    # The root leaves the belly nearly square-on; a steeper axis would run the lower fillet off the pot.
    axis, out = heading(14), heading(38)
    rings, root = flare(wall, Vector((XC + 60.0, 0.0, 43.0)), axis, 12.5, 9.0, 9.0, segs, taper=0.17)
    tip = Vector((XC + 115.2, 0.0, 91.5))
    ctrl = (root + axis * 9.0, root + axis * 29.0, tip - out * 18.0, tip)

    # Rings crowd the elbow instead of being evenly spaced.
    stations = (
        (0.06, 11.9), (0.12, 11.3), (0.19, 10.65), (0.27, 9.95), (0.37, 9.25),
        (0.50, 8.5), (0.68, 7.75), (0.84, 7.4), (0.93, 7.55),
    )
    turns = [axis, *(bezier(ctrl, t)[1] for t, _ in stations), out]
    assert max(a.angle(b) for a, b in zip(turns, turns[1:])) < math.radians(10), "spout turns too sharply per ring"
    rings += [ring_at(*bezier(ctrl, t), r, segs) for t, r in stations]

    # Flared pouring lip with a rounded bead; the mouth is cut steeper than the spout runs, so its lower edge leads.
    mouth = heading(52)
    rings += [ring_at(tip + mouth * d, mouth, r, segs) for d, r in ((0.0, 8.15), (0.7, 7.55), (0.1, 6.5))]
    rings.append(ring_at(*bezier(ctrl, 0.88), 5.9, segs))
    rings += [ring_at(*bezier(ctrl, t), r, bore) for t, r in ((0.66, 5.9), (0.42, 6.7), (0.20, 7.7), (0.0, 8.6))]
    rings.append(ring_at(root - axis * 3.7, axis, 8.6, bore))  # sleeve lining the hole in the pot wall

    hole = loft([ring_at(root + axis * d, axis, 8.9, bore) for d in (-20.0, 4.0)])
    boolean_cut(body, new_mesh_object("SpoutHoleCutter", hole))
    spout = new_mesh_object("Spout", loft(rings, closed=True), porcelain, auto_smooth_deg=85)
    glaze_normals(spout, root_ring(segs))
    return spout


def build_lid(porcelain):
    dome = spin([(9.0, 98.1)], 12) + spin([(17.0, 96.4), (25.0, 93.4)], 24)
    flange = spin([(33.0, 88.9), (33.6, 87.8)], RIM_SEGS) + spin([(33.5, 86.5)], 24)
    # Hidden side: seat, locating collar inside the gallery, hollow underside.
    underside = spin([(28.6, 86.5), (28.2, 80.0), (25.6, 80.0), (25.2, 87.4), (14.0, 93.4)], 16)
    lid = new_mesh_object("Lid", loft(dome + flange + underside), porcelain)

    a = math.radians(-52.5)  # centre of one flat dome quad, so the cut leaves the neighbouring shading alone
    x, y = XC + 21.0 * math.cos(a), 21.0 * math.sin(a)
    steam = [[(x + 1.6 * math.cos(math.tau * i / 10), y + 1.6 * math.sin(math.tau * i / 10), z) for i in range(10)] for z in (84.0, 101.0)]
    boolean_cut(lid, new_mesh_object("SteamHoleCutter", loft(steam)))
    apply_smooth_by_angle(lid, 40)  # re-split after the cut, or the hole's rim averages with its wall and smears

    crown = [(9.4 * math.sin(math.radians(d)), 106.2 + 6.6 * math.cos(math.radians(d))) for d in (16, 41, 66, 91, 116, 141)]
    knob = new_mesh_object("LidKnob", loft(spin(crown + [(4.8, 99.7), (7.6, 96.8)], 16)), porcelain, auto_smooth_deg=90)
    return [lid, knob]


def build_handle(bamboo):
    """Steam-bent bamboo culm: two legs and a half circle, with a low double ridge at every node."""
    z_foot, z_spring, segs = 93.0, 135.6, CULM_SEGS
    leg = z_spring - z_foot
    total = 2 * leg + math.pi * LUG_X

    rise = dict.fromkeys((0.0, leg, total - leg, total), 0.0)
    for node in (22.0, 92.0, 162.0):
        rise |= {node + d: h for d, h in ((-1.5, 0.0), (-0.6, 0.5), (0.0, 0.3), (0.6, 0.5), (1.5, 0.0))}
    knots, stations = sorted(rise), []
    for a, b in zip(knots, knots[1:]):
        n = math.ceil((b - a) / 10.0) if leg <= a < total - leg else 1  # at most 12 degrees of bend per ring
        stations += [a + (b - a) * k / n for k in range(n)]
    stations.append(total)

    rings, grain = [], []
    for s in stations:
        angle = min(max((s - leg) / LUG_X, 0.0), math.pi)
        height = min(s, total - s, leg) + LUG_X * math.sin(angle)
        centre = Vector((XC - LUG_X * math.cos(angle), 0.0, z_foot + height))
        r = CULM_R + rise.get(s, 0.0)  # no taper: both ends must sleeve the same lug
        rings.append(ring_at(centre, Vector((math.sin(angle), 0.0, math.cos(angle))), r, segs))
        grain += [c * 0.001 for i in range(segs) for c in (r * math.cos(math.tau * i / segs), r * math.sin(math.tau * i / segs), s)]

    handle = new_mesh_object("BambooHandle", loft(rings), bamboo, auto_smooth_deg=60)
    # Straightened coordinates let the bamboo fibres follow the bend instead of cutting across the arch.
    handle.data.attributes.new("grain_co", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", grain)
    nt = bamboo.node_tree
    fibre = nt.nodes.new("ShaderNodeAttribute")
    fibre.attribute_name = "grain_co"
    targets = [link.to_socket for n in nt.nodes if n.type == "TEX_COORD" for link in n.outputs["Object"].links]
    assert targets, "wood shader no longer reads Object coordinates"
    for socket in targets:
        nt.links.new(fibre.outputs["Vector"], socket)
    return handle


def build_lug(side, wall, porcelain):
    """Porcelain lug filleted into the shoulder, its post running up inside the bamboo."""
    segs, x = 14, XC + side * LUG_X
    rings, _ = flare(wall, Vector((x, 0.0, 0.0)), UP, POST_R, 9.2 - POST_R, 8.0, segs)
    rings.append(ring_at(Vector((x, 0.0, 103.0)), UP, POST_R, segs))
    lug = new_mesh_object(f"Lug_{side:+d}", loft(rings), porcelain, auto_smooth_deg=50)
    glaze_normals(lug, root_ring(segs))
    return lug


def build_wrap(side, brass):
    """Three close turns of 1.2 mm wire around the socket: the start dives into the culm, the end bends up and tucks in."""
    per_turn, pitch, radius = 16, 1.25, 5.95
    path = [(k / per_turn, 95.0 + pitch * k / per_turn, radius) for k in range(3 * per_turn + 1)]  # turns, z, radius
    path[0] = (0.0, 95.0, 4.7)
    turn, z, _ = path[-1]
    path += [(turn + 0.025, z + 0.3, radius), (turn + 0.038, z + 1.1, radius), (turn + 0.040, z + 3.6, 4.7)]

    points, outward = [], []
    for turn, z, r in path:
        a = math.radians(-90 + 15 * side) + math.tau * turn  # both wire ends face the front
        outward.append(Vector((math.cos(a), math.sin(a), 0.0)))
        points.append(Vector((XC + side * LUG_X, 0.0, z)) + outward[-1] * r)
    rings = []
    for k, (p, e) in enumerate(zip(points, outward)):
        across = (points[min(k + 1, len(points) - 1)] - points[max(k - 1, 0)]).cross(e).normalized()
        # Only the exposed half is modelled round; the back edge stays buried in the bamboo.
        rings.append([p + e * o + across * w for o, w in ((0.52, -0.42), (0.52, 0.42), (-0.65, 0.58), (-0.65, -0.58))])
    return new_mesh_object(f"WireWrap_{side:+d}", loft(rings), brass, auto_smooth_deg=95)


def finish_body(body, creases):
    """Shade the cut body: crisp glaze line and gallery foot (z in mm), soft rim, exact normals over the belly."""
    apply_smooth_by_angle(body, 62)
    for edge in body.data.edges:
        if any(all(abs(body.data.vertices[i].co.z * 1000.0 - z) < 0.01 for i in edge.vertices) for z in creases):
            edge.use_edge_sharp = True

    def on_belly(index):
        p = body.data.vertices[index].co * 1000.0
        return abs(((p.x - XC) ** 2 + p.y**2) / BELLY_R**2 + ((p.z - BELLY_Z) / BELLY_H) ** 2 - 1) < 0.03

    # The flat base spans belly vertices too, so it is told apart by facing straight down.
    glaze_normals(body, lambda f: tuple(f.vertices) if f.normal.z > -0.98 and all(map(on_belly, f.vertices)) else ())


def build():
    porcelain = mat_ceramic("IvoryPorcelain", color=(0.88, 0.855, 0.79), glaze="porcelain", seed=1.0)
    bisque = mat_ceramic("UnglazedFoot", color=(0.70, 0.60, 0.48), glaze="matte", seed=2.0)
    # Caramel-toned aged bamboo: the stock palette has the same yellow hue as the brass wire.
    bamboo = mat_wood(
        "BambooCulm", species="bamboo", finish="satin", wear=0.10, grain_axis="Z", seed=3.0,
        color_override=((0.46, 0.27, 0.115), (0.27, 0.145, 0.055)),
    )
    brass = mat_metal("BrassWire", kind="brass", wear=0.08, seed=4.0)

    outer = belly_arc(BELLY_R, BELLY_H, 36.0, 37.0, 12)
    gallery = [outer[-1], (36.8, 88.7), (35.85, 89.3), (34.85, 88.85)]
    ledge = [(34.5, 86.8), (30.0, 86.6)]
    cavity = belly_arc(BELLY_R - 3.2, BELLY_H - 3.2, 35.0, 30.6, 7)[::-1]  # even wall; hidden, so few segments
    shell = loft(spin(outer[:-1]) + spin(gallery, RIM_SEGS) + spin(ledge, 24) + spin(cavity, 12))
    shell.verts.index_update()
    wall = BVHTree.FromPolygons([v.co * 1000.0 for v in shell.verts], [[v.index for v in f.verts] for f in shell.faces])

    body = new_mesh_object("Body", shell, porcelain)
    foot = new_mesh_object(
        "FootRing",
        loft(spin([(35.6, 8.8), (34.9, 0.9), (34.0, 0.0), (30.8, 0.0), (30.0, 8.8)]), closed=True),
        bisque, auto_smooth_deg=40,
    )
    spout = build_spout(wall, body, porcelain)
    finish_body(body, (outer[0][1], outer[-1][1]))
    objects = [body, foot, spout, *build_lid(porcelain), build_handle(bamboo)]
    for side in (1, -1):
        objects += [build_lug(side, wall, porcelain), build_wrap(side, brass)]
    return {"objects": objects, "glass_objects": []}
