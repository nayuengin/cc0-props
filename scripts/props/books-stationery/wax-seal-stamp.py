"""Turned cherry seal with a blind tenon joint and an intaglio compass rose. CC0 1.0."""

from math import cos, dist, sin, tau

import bmesh
import bpy

from pipeline.craft_lib import make_lathe, new_mesh_object
from pipeline.pbr_materials import mat_metal, mat_wood

PROP_META = {
    "id": "wax-seal-stamp",
    "name_ja": "真鍮と桜の封蝋スタンプ",
    "name_en": "Cherry and Brass Wax Seal Stamp",
    "category": "books-stationery",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": [
        "封蝋", "封ろう", "シーリングスタンプ", "印章", "手紙", "真鍮", "八芒星",
        "sealing wax", "stamp", "seal", "brass", "cherry wood", "letter", "compass rose",
    ],
    "description_ja": (
        "八芒星を彫り込んだ直径26 mmの真鍮の印面に、桜の木を削り出した持ち手を"
        "組み合わせた封蝋用のスタンプ。高さは85 mm。"
    ),
    "description_en": (
        "An 85 mm tall wax seal with a turned cherry handle. The 26 mm brass die "
        "leaves an eight-point compass rose and a fine raised rim in the wax."
    ),
    "collider_mode": "grounded_convex",
    "studio_backdrop": (.20, .245, .29),
    "closeup_targets": [
        ("Cherry crown", (0, 0, .071), (.027, -.098, .032)),
        ("Shoulder and ferrule", (0, 0, .023), (.018, -.082, .018)),
        ("Ground contact", (0, 0, .008), (-.028, -.088, .010)),
        ("Engraved die", (0, 0, 0), (.006, -.023, -.090)),
    ],
    "cross_sections": [("Axial joint", "Y", 0), ("Socket wall", "X", .003)],
}

# Height and radius in mm, divisions around the axis. The tenon has a 0.04 mm
# radial glue line and 0.30 mm of bottom clearance. Its shoulder seats at 21 mm.
GRIP = [
    (11.3, 4, 8), (21, 4, 8), (21, 6.2, 16),
    (23.4, 8.6, 16), (24.2, 9.22, 16), (25.2, 9.65, 16),
    (26.2, 9.8, 16), (27.2, 9.68, 16), (28.3, 9.29, 16),
    (35, 6.8, 14), (41, 6.15, 14), (47, 6.2, 14), (53, 7.25, 14),
    (58, 8.95, 16),
    # The palm rests on a 14 mm radius. Equal meridian steps avoid flats
    # across the shoulder, with progressively shorter rings near the pole.
    *((71 + 14 * sin(i * tau / 40), 14 * cos(i * tau / 40), n)
      for i, n in enumerate([28, 28, 28, 28, 28, 28, 28, 24, 20, 16, 12, 12, 8], -3)),
]
DIE = [
    (11, 4.04, 8), (21, 4.04, 8), (21, 6.95, 16), (20.6, 7.4, 16),
    (18.4, 7.4, 16), (18, 6.7, 16), (13, 8.2, 20), (10.2, 11.2, 24),
    (8.7, 12.35, 32), (6.6, 13, 56), (.45, 13, 56), (0, 12.55, 56),
    (0, 11.85, 56), (.46, 11.5, 56), (0, 11.15, 56), (0, None, 16),
]


def turn(wood, mat, lod=False):
    profile = GRIP if wood else DIE
    bm = bmesh.new()
    chart = bm.loops.layers.uv.new("Turned")
    rings = []
    u = {}
    length = [0.]
    for i, (z, radius, n) in enumerate(profile):
        if lod:
            n = 16
        if i:
            length.append(length[-1] + dist(profile[i-1][:2], (z, radius or 11.15)))
        row = []
        for j in range(n):
            r = radius or (10.2, 3.25, 7.65, 3.25)[j % 4]
            angle = tau * j / n
            v = bm.verts.new((-.001 * r * sin(angle), .001 * r * cos(angle), z * .001))
            row.append(v)
            u[v] = j / n, length[-1]
        rings.append(row)

    def face(points, projection):
        polygon = bm.faces.new(points)
        wrap = any(u[p][0] > .75 for p in points if p in u)
        for loop in polygon.loops:
            v = loop.vert
            if len(projection) == 3:
                x, y, s = projection
                loop[chart].uv = (x + abs(s) * v.co.x, y + s * v.co.y)
            else:
                x, y, w, h, start, end = projection
                t, arc = u[v]
                if wrap and t < .25:
                    t += 1
                f = (arc - length[start]) / (length[end] - length[start])
                loop[chart].uv = (x + w * t, y + h * f)

    end = 21 if wood else 11
    cap = (.821, .82, 13) if wood else (.821, .47, -12.5)
    shoulder = (.74, .228, -10) if wood else (.90, .228, 10)
    side = (.016, .412, .635, .57, 2, end) if wood else (.016, .385, .635, -.208, 2, end)
    shank = (.016, .023, .22, .11, 0, 1) if wood else (.263, .133, .214, -.11, 0, 1)
    for k, (a, b) in enumerate(zip(rings, rings[1:])):
        proj = shank if k == 0 else shoulder if k == 1 else side if k < end else cap
        # Advance along the nearer edge of the two rings. Split the sector
        # symmetrically where the alternating long and short star points begin.
        m, n = len(a), len(b)
        i = j = 0
        while i < m or j < n:
            p, q = a[i % m], b[j % n]
            step = (2 * i + 1) * n - (2 * j + 1) * m
            corners = [p]
            if step <= 0:
                i += 1
                corners.append(a[i % m])
            if step >= 0:
                j += 1
                corners.append(b[j % n])
            face(corners + [q], proj)

    floor = (.565, .079, -13) if wood else (.705, .079, 13)
    for row, height, proj in [(rings[0], profile[0][0], floor), (rings[-1], 85 if wood else 1.2, cap)]:
        pole = bm.verts.new((0, 0, height * .001))
        for j, p in enumerate(row):
            face([p, row[(j + 1) % len(row)], pole], proj)
    obj = new_mesh_object("Cherry" if wood else "Brass", bm, mat,
                          auto_smooth_deg=49 if wood else 38, weighted_normal=False)
    if not wood:
        # Keep the facets cut into the face crisp even on the shallowest rays.
        for f in obj.data.polygons:
            if any(abs(obj.data.vertices[j].co.z - .0012) < 1e-7 for j in f.vertices):
                f.use_smooth = False
    return obj


def build():
    wood = mat_wood("Satin cherry", species="cherry", finish="satin", grain_axis="Z",
                    color_override=((.415, .133, .038), (.285, .080, .020)), wear=.05, seed=1.7)
    wave = next(n for n in wood.node_tree.nodes if n.type == 'TEX_WAVE')
    wave.wave_type = 'BANDS'
    wave.bands_direction = 'X'
    wave.wave_profile = 'SIN'
    wave.inputs["Scale"].default_value = 26
    wave.inputs["Distortion"].default_value = 10
    # Blend growth rings into the finer fibre field before varying the sheen.
    tree = wood.node_tree
    pores = next(n for n in tree.nodes if n.type == 'TEX_NOISE')
    pores.inputs["Scale"].default_value = 21
    grain = tree.nodes.new("ShaderNodeMixRGB")
    grain.inputs[0].default_value = .71
    target = wave.outputs["Fac"].links[0].to_socket
    tree.links.new(wave.outputs["Fac"], grain.inputs[1])
    tree.links.new(pores.outputs["Fac"], grain.inputs[2])
    tree.links.new(grain.outputs[0], target)
    brass = mat_metal("Turned brass", kind="brass", roughness=.29, wear=.08, seed=2.1)
    return {"objects": [turn(True, wood), turn(False, brass)]}


def layout_uv0(objects):
    for obj in objects:
        layers = obj.data.uv_layers
        src = layers["Turned"]
        for name in ("UVMap", "UVMap_Lightmap"):
            layer = layers.get(name) or layers.new(name=name)
            for dst, point in zip(layer.data, src.data):
                dst.uv = point.uv
        layers.remove(src)
        layers.active = layers["UVMap"]
        layers.active.active_render = True


def layout_lod1_uv0(objects):
    # Reduce only the circumferential sampling. The two mating surfaces and
    # the die retain their heights, engraving depth and PBR atlas coordinates.
    for obj in objects:
        wood = max(v.co.z for v in obj.data.vertices) > .05
        part = turn(wood, obj.data.materials[0], lod=True)
        obj.data = part.data
        bpy.data.objects.remove(part, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    # A convex envelope circumscribed about the base and the domed crown.
    outline = [(0, 0), (13.5, 0), (14.7, 73), (12.6, 80.2), (7.35, 83.6),
               (2.35, 85), (0, 85)]
    points = [(.001 * r, .001 * z) for r, z in outline]
    return [make_lathe("SealCollider", points, segments=12, col=col)]
