"""Kagami-mochi on a sanbo: hollow cypress stand, folded paper, two rice cakes, leafy daidai. Front is -Y."""
import math

import bmesh

from pipeline.craft_lib import apply_smooth_by_angle, clean_mesh, new_mesh_object
from pipeline.pbr_materials import _add_obj_coord, _init_mat, _mix_color, mat_paper

PROP_META = {
    "id": "kagami-mochi-sanbo",
    "name_ja": "三方に飾る鏡餅と葉付きの橙",
    "name_en": "New Year Kagami-Mochi on Sanbo Stand",
    "category": "seasonal",
    "budget_tier": "small",
    "tex_res": 1024,
    "tags": ["鏡餅", "三方", "橙", "正月", "お正月", "正月飾り", "お供え", "餅", "白木", "四方紅", "冬",
             "kagami-mochi", "sanbo", "daidai", "new-year", "new year", "mochi", "offering", "seasonal", "winter", "japanese"],
    "description_ja": "白木の三方に四方紅の紙を敷き、大小二段の餅と葉付きの橙を重ねた正月飾りです。"
                      "三方の胴は薄板を曲げて作り、正面と左右に宝珠形の透かしを入れています。"
                      "紙は四隅を折り返し、折敷の縁から垂らしました。",
    "description_en": "Two round rice cakes and a leafy daidai orange rest on red-edged paper for the Japanese New Year. "
                      "The paper folds over the rim of a pale cypress sanbo stand. Its hollow base has "
                      "jewel-shaped openings on the front and both sides.",
    "collider_mode": "grounded_convex",
    "closeup_targets": [
        ("sanbo_cutout_ground_contact", (0.0, -0.070, 0.045), (-0.15, -0.27, 0.08)),
        ("paper_folded_over_rim", (0.030, -0.104, 0.132), (0.11, -0.22, 0.10)),
        ("daidai_calyx_and_leaf", (0.012, 0.0, 0.228), (0.07, -0.19, 0.10)),
        ("mochi_stack_contact", (0.040, -0.020, 0.160), (0.15, -0.22, 0.06)),
    ],
    "cross_sections": [
        ("mochi_paper_and_hollow_sanbo", "X", 0.002),
        ("side_cutouts_and_tray_joint", "Y", 0.002),
    ],
}

TAU = math.tau
HALF, WALL, DRUM_TOP = 0.070, 0.006, 0.1215
EASE = 0.004
TRAY_FLOOR = 0.125
SHEET_TOP = 0.1259
LOWER_Z = SHEET_TOP - 0.0004
UPPER_Z = LOWER_Z + 0.03735
FRUIT_R, FRUIT_H = 0.0240, 0.0215
FRUIT_Z = UPPER_Z + 0.03337 - 0.0022 + FRUIT_H
ATLAS = "sanbo_atlas"


class Surface:
    """Keep each corner's chart coordinates in pixels through cleanup and cap triangulation."""

    def __init__(self):
        self.bm = bmesh.new()
        self.atlas = self.bm.loops.layers.float_vector.new(ATLAS)

    def row(self, points):
        return [self.bm.verts.new(p) for p in points]

    def face(self, verts, uv, material=0):
        face = self.bm.faces.new(verts)
        by_vert = dict(zip(verts, uv, strict=True))
        for loop in face.loops:
            x, y = by_vert[loop.vert]
            loop[self.atlas] = (x, y, material)

    def object(self, name, mats, smooth):
        obj = new_mesh_object(name, self.bm, mats[0], auto_smooth_deg=smooth, weighted_normal=False)
        for mat in mats[1:]:
            obj.data.materials.append(mat)
        return obj


def layout_uv0(opaque_objs):
    """Use the same disjoint charts for the texture atlas and the lightmap."""
    for obj in opaque_objs:
        mesh = obj.data
        channels = mesh.uv_layers
        names = ("UVMap", "UVMap_Lightmap")
        for name in names:
            if name not in channels:
                channels.new(name=name)
        attr = mesh.attributes[ATLAS]
        for name in names:
            layer = channels[name]
            for loop, point in zip(layer.data, attr.data, strict=True):
                x, y, _ = point.vector
                loop.uv = x / 1024.0, y / 1024.0
        channels.active = channels["UVMap"]
        channels.active.active_render = True
        if len(mesh.materials) > 1:
            for face in mesh.polygons:
                face.material_index = round(attr.data[face.loop_start].vector.z)
        mesh.attributes.remove(attr)
        mesh.update()


def distances(points):
    """Cumulative distance around a closed outline, including its closing edge."""
    run = [0.0]
    for p, q in zip(points, points[1:] + points[:1]):
        run.append(run[-1] + math.dist(p, q))
    return run


def band(surf, a, b, x, width, y0, y1, run=None, material=0):
    """Unroll a pair of rings as one strip with the seam at column zero."""
    n = len(a)
    if run is None:
        run = range(n + 1)
    for i in range(n):
        j = (i + 1) % n
        u, v = (x + width * r / run[-1] for r in (run[i], run[i + 1]))
        surf.face((a[i], a[j], b[j], b[i]), ((u, y0), (v, y0), (v, y1), (u, y1)), material)


def side(k):
    """Map face coordinates (u across, d outward, z up) onto side k; side 0 looks down -Y."""
    c, s = ((1, 0), (0, 1), (-1, 0), (0, -1))[k]
    return lambda u, d, z: (c * u + s * d, s * u - c * d, z)


def sumikiri(half, cut, inset, z):
    """Corner-cut square outline offset inward; the diagonal shrinks by 2 - sqrt(2) per unit of inset."""
    h, c = half - inset, cut - 0.5858 * inset
    return [(c - h, -h, z), (h - c, -h, z), (h, c - h, z), (h, h - c, z),
            (h - c, h, z), (c - h, h, z), (-h, h - c, z), (-h, c - h, z)]


def kurikata():
    """A round base and two ogee shoulders rising to the jewel point."""
    right = [(0.025 * math.cos(a), 0.045 + 0.025 * math.sin(a))
             for a in (math.radians(-90 + 18 * i) for i in range(9))]
    right += [(0.006, 0.0745), (0.0, 0.0904)]
    return right + [(-u, z) for u, z in right[-2:0:-1]]


def drum():
    """Pierce three boards and carry their exterior grain around each rounded bend."""
    surf = Surface()
    hole = kurikata()
    cuts = (0, 5, 10, 15, 20)
    levels = (0.0, DRUM_TOP)
    h = HALF - EASE
    inner = HALF - WALL
    mid = h + EASE * math.sqrt(0.5)
    outer = [surf.row([side(k)(u, d, z) for k in range(4) for u, d in ((-h, HALF), (h, HALF), (mid, mid))])
             for z in levels]
    inside = [surf.row([side(k)(-inner, inner, z) for k in range(4)]) for z in levels]
    for k in range(4):
        n = (k + 1) % 4
        a = 3 * k
        holes = []
        for is_inside, depth, radius, x, y, width, height in (
            (False, HALF, h, 14 + 249 * k, 12, 237, 220),
            (True, inner, inner, 14 + 158 * k, 246, 158, 145),
        ):
            left, right, rows = (k, n, inside) if is_inside else (a, a + 1, outer)
            board = [rows[0][left], rows[0][right], rows[1][right], rows[1][left]]
            uv = [(x, y), (x + width, y), (x + width, y + height), (x, y + height)]
            if k == 2:
                surf.face(board, uv)
                continue
            rim = surf.row([side(k)(u, depth, z) for u, z in hole])
            edge = [(x + width * (0.5 + u / (2 * radius)), y + height * z / DRUM_TOP) for u, z in hole]
            for q in range(4):
                t = (q + 1) % 4
                surf.face((board[q], board[t], rim[cuts[q]]), (uv[q], uv[t], edge[cuts[q]]))
                for i in range(cuts[q], cuts[q + 1]):
                    j = (i + 1) % len(rim)
                    surf.face((board[t], rim[j], rim[i]), (uv[t], edge[j], edge[i]))
            holes.append(rim)
        if holes:
            y = 246 + 24 * (0, 1, 3).index(k)
            band(surf, *holes, 668, 342, y, y + 12, distances(hole))
        for j in (1, 2):
            p, q = a + j, (a + j + 1) % 12
            x = 14 + 249 * k + 237 + 6 * (j - 1)
            surf.face((outer[0][p], outer[0][q], outer[1][q], outer[1][p]),
                      ((x, 12), (x + 6, 12), (x + 6, 232), (x, 232)))
        for row, inner_row, y in zip(outer, inside, (318, 338)):
            x = 668 + 85 * k
            surf.face((row[a], row[a + 1], inner_row[n], inner_row[k]),
                      ((x, y), (x + 81, y), (x + 83, y + 8), (x - 2, y + 8)))
            for j in (1, 2):
                u = x + 81 + 2 * (j - 1)
                surf.face((row[a + j], row[(a + j + 1) % 12], inner_row[n]),
                          ((u, y), (u + 2, y), (x + 83, y + 8)))
    return surf


def tray():
    surf = Surface()
    profile = ((0.0015, 0.1200), (0.0, 0.1215), (0.0, 0.1395), (0.0012, 0.1410),
               (0.0040, 0.1410), (0.0050, TRAY_FLOOR))
    outlines = [sumikiri(0.105, 0.022, inset, z) for inset, z in profile]
    rings = [surf.row(row) for row in outlines]
    run = distances(outlines[1])
    v = (406, 409, 437, 440, 445, 462)
    for i in range(len(rings) - 1):
        band(surf, rings[i], rings[i + 1], 14, 996, v[i], v[i + 1], run)
    for i, x in ((0, 115), (-1, 329)):
        surf.face(rings[i], [(x + 970 * u, 577 + 970 * v) for u, v, _ in outlines[i]])
    return surf


def cleats():
    surf = Surface()
    for k, x in enumerate((-0.040, 0.040)):
        rings = []
        for i, y in enumerate((-0.0655, 0.0655)):
            ring = surf.row([(x - 0.006, y, 0.108), (x + 0.006, y, 0.108),
                             (x + 0.006, y, 0.1212), (x - 0.006, y, 0.1212)])
            u, v = 970 + 24 * i, 358 + 22 * k
            surf.face(ring, [(u, v), (u + 12, v), (u + 12, v + 12), (u, v + 12)])
            rings.append(ring)
        for i in range(4):
            j = (i + 1) % 4
            u, v = 668 + 150 * k, 358 + 9 * i
            surf.face((rings[0][i], rings[1][i], rings[1][j], rings[0][j]),
                      ((u, v), (u + 140, v), (u + 140, v + 9), (u, v + 9)))
    return surf


def sheet():
    """Fold a solid 0.9 mm sheet. The red ink stops at a real loop on both faces."""
    surf = Surface()
    under = ((0.078, 0.12494), (0.0997, 0.14106), (0.10515, 0.14096), (0.1071, 0.1050))
    over = ((0.0777, SHEET_TOP), (0.0994, 0.14196), (0.10595, 0.14186), (0.108, 0.1051))
    runs = [under[0][0]]
    for p, q in zip(under, under[1:]):
        runs.append(runs[-1] + math.dist(p, q))
    diagonal = runs[-1]
    inset = 0.0065 * math.sqrt(2.0)
    outer = []
    for layer, path in enumerate((under, over)):
        boundaries = []
        for offset in (0.0, inset):
            radius = diagonal - offset
            outline, uv = [], []
            for k in range(4):
                transform = side(k)
                tip = [a + (b - a) * offset / (runs[-1] - runs[-2]) for a, b in zip(path[-1], path[-2])]
                for i, sign in ((0, -1), (1, -1), (2, -1), (3, 0), (2, 1), (1, 1), (0, 1)):
                    u = sign * (radius - runs[i])
                    outline.append(transform(u, *(tip if i == 3 else path[i])))
                    x, y, _ = transform(u, radius if i == 3 else runs[i], 0)
                    uv.append((143 + 272 * layer + 128 * x / radius, 875 + 128 * y / radius))
            boundaries.append(surf.row(outline))
        edge, inside = boundaries
        outer.append(edge)
        y = 702 + 22 * layer
        band(surf, edge, inside, 14, 996, y, y + 10, distances(outline), material=1)

        def white(ids):
            surf.face([inside[i] for i in ids], [uv[i] for i in ids])

        white([i for k in range(4) for i in (7 * k, 7 * k + 6)])
        for k in range(4):
            a = 7 * k
            white((a, a + 6, a + 5, a + 1))
            white((a + 1, a + 5, a + 4, a + 2))
            white((a + 2, a + 4, a + 3))
    band(surf, *outer, 444, 566, 677, 688, material=1)
    return surf


def nod(points):
    """Tilt fruit, calyx and leaf together by eight degrees."""
    s, c = math.sin(math.radians(8)), math.cos(math.radians(8))
    return [(x, y * c - z * s, FRUIT_Z + y * s + z * c) for x, y, z in points]


# Station samples around each silhouette. Use fewer columns where the neighbouring shell covers the profile.
LOWER = (12, 20, 25, 32, 32, 28, 25, 22, 16, 10)
UPPER = (10, 18, 22, 28, 28, 25, 22, 18, 14, 8)
CITRUS = (7, 14, 18, 23, 25, 27, 25, 22, 15, 9, 1)
CHARTS = {
    "mochi_lower": (444, 476, 566, 94, (909, 789, 42), (981, 779, 22)),
    "mochi_upper": (444, 584, 566, 80, (899, 875, 31), (968, 842, 16)),
    "daidai": (558, 746, 294, 128, (996, 887, 11), None),
}


def cake_profile(radius, seat, belly, crown, last):
    for degrees in (-90, -57, -33, -10):
        t = math.radians(degrees)
        yield seat + (radius - seat) * math.cos(t), belly * (1 + math.sin(t))
    for degrees in (9, 29, 47, 61, 73, last):
        t = math.atan(crown / radius * math.tan(math.radians(degrees)))
        yield radius * math.cos(t), belly + crown * math.sin(t)


def rounded(name, lod=False):
    """Stagger successive parallels. Match the nearest meridians with triangles instead of skinny quads."""
    surf = Surface()
    if name == "mochi_lower":
        profile = list(cake_profile(0.0700, 0.0520, 0.0175, 0.0235, 81))
        counts, z0, phase = LOWER, LOWER_Z, 0.7
    elif name == "mochi_upper":
        profile = list(cake_profile(0.0485, 0.0340, 0.0145, 0.0195, 84))
        counts, z0, phase = UPPER, UPPER_Z, 2.4
    else:
        profile = [(FRUIT_R * math.cos(t), FRUIT_H * math.sin(t))
                   for t in map(math.radians, (-76, -54, -36, -19, -3, 13, 29, 45, 60, 75))]
        profile.append((0.0, FRUIT_H * 0.955))
        counts = CITRUS
    x, y, width, height, base, top = CHARTS[name]
    v = [y + height * k / (len(counts) - 1) for k in range(len(counts))]
    rings, shifts = [], []
    for k, ((r, z), n) in enumerate(zip(profile, counts, strict=True)):
        if lod and n > 1:
            n = max(6, round(n * 0.68))
        shift = (0.24 if k % 2 else -0.24) if n > 1 else 0.0
        shifts.append(shift)
        points = []
        for i in range(n):
            t = math.pi / 2 + TAU * (i + shift) / n
            if name == "daidai":
                points.append((r * math.cos(t), r * math.sin(t), z))
            else:
                rr = r * (1 + 0.010 * math.sin(2 * t + phase) + 0.005 * math.sin(3 * t + 2.2 * phase))
                wobble = 0.00055 * math.sin(3 * t + phase) * math.sin(math.pi * k / (len(counts) - 1))
                points.append((rr * math.cos(t), rr * math.sin(t), z0 + z + wobble))
        ring = surf.row(nod(points) if name == "daidai" else points)
        rings.append(ring)
        if k in (0, len(counts) - 1) and n > 1:
            cx, cy, rad = base if k == 0 else top
            surf.face(ring, [(cx + rad * math.cos(TAU * i / n), cy + rad * math.sin(TAU * i / n)) for i in range(n)])
    for k, (a, b) in enumerate(zip(rings, rings[1:])):
        n, m = len(a), len(b)
        if m == 1:
            for i in range(n):
                u = x + width * i / n
                surf.face((a[i], a[(i + 1) % n], b[0]),
                          ((u, v[k]), (u + width / n, v[k]), (u + 0.5 * width / n, v[k + 1])))
            continue
        i = j = 0
        while i < n or j < m:
            u, w = x + width * i / n, x + width * j / m
            if j == m or (i < n and (i + 0.5 + shifts[k]) / n <= (j + 0.5 + shifts[k + 1]) / m):
                surf.face((a[i], a[(i + 1) % n], b[j % m]), ((u, v[k]), (u + width / n, v[k]), (w, v[k + 1])))
                i += 1
            else:
                surf.face((a[i % n], b[(j + 1) % m], b[j]), ((u, v[k]), (w + width / m, v[k + 1]), (w, v[k + 1])))
                j += 1
    return surf


def foliage():
    """Use a continuous petiole and curled lamina with separate upper and lower charts."""
    surf = Surface()
    crown = FRUIT_H * 0.955
    # The calyx points sink just into the rind. The stem continues through the calyx into the fruit.
    star = []
    for i in range(10):
        t = TAU * i / 10
        r = 0.0036 if i % 2 else 0.0064
        star.append((r * math.cos(t), r * math.sin(t), crown + (0.00025 if i % 2 else -0.00008)))
    petals = surf.row(nod(star))
    for offset, x in ((0.0018, 783), (-0.0035, 838)):
        centre = surf.row(nod([(0.0, 0.0, crown + offset)]))[0]
        for i in range(10):
            j = (i + 1) % 10
            surf.face((petals[i], petals[j], centre),
                      [(x + 3200 * star[k][0], 918 + 3200 * star[k][1]) for k in (i, j)] + [(x, 918)])
    stalk = []
    for x, r, z, u in ((0.0, 0.0020, crown - 0.002, 952), (0.0008, 0.00175, FRUIT_H + 0.0127, 989)):
        circle = [(math.cos(TAU * i / 6), math.sin(TAU * i / 6)) for i in range(6)]
        stalk.append(surf.row(nod([(x + r * a, r * b, z) for a, b in circle])))
        surf.face(stalk[-1], [(u + 11 * a, 951 + 11 * b) for a, b in circle])
    band(surf, *stalk, 762, 163, 955, 1006)

    # (distance from stem, half width) in mm.
    outline = ((0, 1.3), (2, 1.55), (5, 1), (9, 1.1), (12, 1.8), (15, 4.0), (19, 6.9), (23, 9.1),
               (28, 10.8), (33, 11.2), (38, 10.45), (43, 8.65), (47, 6.35), (51, 3.65), (54, 1.5), (58, 0))
    aim = math.radians(12)
    c, s = math.cos(aim), math.sin(aim)
    rings = []
    for distance, width in outline:
        t = distance / 58.0
        bend = math.radians(40.0 - 86 * t + 8 * t ** 6)
        roll = -0.20 + 0.40 * t
        height = 31.0 + 10.0 * math.sin(math.pi * t) - 1.6 * t ** 3
        reach = 0.6 + distance * 0.914
        thickness = max(0.44, 1.8 - 0.084 * distance)

        def point(sideways, rise):
            rise += roll * sideways
            h = reach - math.sin(bend) * rise
            return (0.001 * (c * h - s * sideways), 0.001 * (s * h + c * sideways),
                    0.001 * (height + math.cos(bend) * rise))

        row = [point(-width, 0.14 * width), point(0, 0), point(width, 0.14 * width), point(0, -thickness)]
        rings.append(surf.row(nod(row if width else row[1:2])))
    surf.face(rings[0], ((950, 991), (959, 998), (968, 991), (959, 984)))
    for k, (a, b) in enumerate(zip(rings, rings[1:])):
        for i in range(4):
            j = (i + 1) % 4
            centre = 914 if i < 2 else 982

            def uv(row, index):
                d, w = outline[row]
                return 558 + 186 * d / 58, centre + 2.1 * w * (-1, 0, 1, 0)[index]

            verts, coords = [a[i], a[j]], [uv(k, i), uv(k, j)]
            for index in ((j, i) if len(b) > 1 else (0,)):
                verts.append(b[index])
                coords.append(uv(k + 1, index))
            # The thin, twisted blade needs matching diagonals on its two surfaces.
            # Link the narrower section's margin to the wider section's midrib.
            mat = 1 if i < 2 else 2
            if len(verts) == 3:
                surf.face(verts, coords, mat)
            else:
                growing = outline[k][1] <= outline[k + 1][1]
                start = 0 if (i % 2 == 0) == growing else 1
                for index in (1, 2):
                    ids = (start, start + index, (start + index + 1) % 4)
                    surf.face([verts[n] for n in ids], [coords[n] for n in ids], mat)
    return surf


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


def atlas_xy(nt):
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    axes = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(uv.outputs["UV"], axes.inputs[0])
    return tuple(calc(nt, "MULTIPLY", axes.outputs[k], 1024.0) for k in ("X", "Y"))


def ramp(nt, value, start, end, low=0.0, high=1.0):
    node = nt.nodes.new("ShaderNodeMapRange")
    node.clamp = True
    nt.links.new(value, node.inputs["Value"])
    for name, x in zip(("From Min", "From Max", "To Min", "To Max"), (start, end, low, high)):
        node.inputs[name].default_value = x
    return node.outputs["Result"]


def bump(nt, bsdf, height, distance):
    node = nt.nodes.new("ShaderNodeBump")
    node.inputs["Distance"].default_value = distance
    node.inputs["Strength"].default_value = 0.45
    nt.links.new(height, node.inputs["Height"])
    nt.links.new(node.outputs["Normal"], bsdf.inputs["Normal"])


def hinoki():
    """Bent cypress grain and two pairs of bark stitches across the shallow rear laps."""
    mat, nt, bsdf, _ = _init_mat("sanbo_hinoki")
    u, v = atlas_xy(nt)
    # Give the grain a periodic domain, including at the join of the first and last side.
    angle = calc(nt, "MULTIPLY", u, TAU / 996)
    coordinates = nt.nodes.new("ShaderNodeCombineXYZ")
    for axis, op in (("X", "COSINE"), ("Y", "SINE")):
        nt.links.new(calc(nt, "MULTIPLY", calc(nt, op, angle), 1.75), coordinates.inputs[axis])
    nt.links.new(calc(nt, "MULTIPLY", v, 0.22), coordinates.inputs["Z"])
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 1.0
    noise.inputs["Detail"].default_value = 2.0
    nt.links.new(coordinates.outputs["Vector"], noise.inputs["Vector"])
    grain = ramp(nt, noise.outputs["Fac"], 0.30, 0.70)
    colour = _mix_color(nt, grain, (0.690, 0.500, 0.311), (0.847, 0.684, 0.467))
    relief = calc(nt, "MULTIPLY", grain, 0.23)

    def stripe(coord, centre, half):
        distance = calc(nt, "ABSOLUTE", calc(nt, "SUBTRACT", coord, centre))
        return ramp(nt, distance, half - 0.45, half + 0.5, 1.0, 0.0)

    for x, y, half, gap, length in ((630, 122, 110, 53, 12), (555, 423, 14, 5, 8)):
        lap = calc(nt, "MULTIPLY", stripe(u, x, 0.9), stripe(v, y, half))
        stitch = calc(nt, "MAXIMUM", stripe(v, y - gap, 1.5), stripe(v, y + gap, 1.5))
        stitch = calc(nt, "MULTIPLY", stitch, stripe(u, x, length))
        colour = _mix_color(nt, lap, colour, (0.32, 0.184, 0.087))
        colour = _mix_color(nt, stitch, colour, (0.193, 0.068, 0.027))
        relief = calc(nt, "ADD", calc(nt, "SUBTRACT", relief, lap), stitch)
    nt.links.new(colour, bsdf.inputs["Base Color"])
    nt.links.new(ramp(nt, grain, 0, 1, 0.72, 0.62), bsdf.inputs["Roughness"])
    bump(nt, bsdf, relief, 0.00034)
    return mat


def leaf_material(underside):
    """A tapering midrib with eight mirrored pairs of curved lateral veins."""
    mat, nt, bsdf, _ = _init_mat("daidai_blade_back" if underside else "daidai_blade_front")
    u, v = atlas_xy(nt)
    along = calc(nt, "SUBTRACT", u, 558)
    away = calc(nt, "ABSOLUTE", calc(nt, "SUBTRACT", v, 982 if underside else 914))
    width = ramp(nt, along, 0, 186, 1.6, 0.45)
    rib = ramp(nt, calc(nt, "SUBTRACT", away, width), -0.55, 0.55, 1.0, 0.0)
    curve = calc(nt, "MULTIPLY", away, calc(nt, "MULTIPLY_ADD", away, 0.026, 0.64))
    phase = calc(nt, "SUBTRACT", calc(nt, "SUBTRACT", along, curve), 35)
    phase = calc(nt, "DIVIDE", phase, 16)
    mask = calc(nt, "MULTIPLY", calc(nt, "GREATER_THAN", phase, 0), calc(nt, "LESS_THAN", phase, 8))
    spacing = calc(nt, "ABSOLUTE", calc(nt, "SUBTRACT", calc(nt, "FRACT", phase), 0.5))
    laterals = calc(nt, "MULTIPLY", mask, ramp(nt, spacing, 0.01, 0.072, 0.52, 0))
    veins = calc(nt, "MAXIMUM", rib, laterals)
    if underside:
        base, pale, rough = (0.111, 0.271, 0.056), (0.232, 0.390, 0.108), 0.61
    else:
        base, pale, rough = (0.043, 0.173, 0.029), (0.134, 0.303, 0.055), 0.35
    nt.links.new(_mix_color(nt, veins, base, pale), bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = rough
    bump(nt, bsdf, veins, 0.00013)
    return mat


def food_material(peel):
    mat, nt, bsdf, _ = _init_mat("daidai_peel" if peel else "mochi_starch")
    local = _add_obj_coord(nt)
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 135.0 if peel else 84.0
    noise.inputs["Detail"].default_value = 3.5
    nt.links.new(local, noise.inputs["Vector"])
    variation = ramp(nt, noise.outputs["Fac"], 0.29, 0.71)
    if peel:
        low, high = (0.839, 0.176, 0.011), (0.980, 0.312, 0.016)
        rough = ramp(nt, variation, 0, 1, 0.39, 0.47)
        pores = nt.nodes.new("ShaderNodeTexVoronoi")
        pores.inputs["Scale"].default_value = 730.0
        nt.links.new(local, pores.inputs["Vector"])
        bump(nt, bsdf, ramp(nt, pores.outputs["Distance"], 0.03, 0.41), 0.00011)
    else:
        low, high = (0.881, 0.833, 0.741), (0.987, 0.951, 0.873)
        rough = ramp(nt, variation, 0, 1, 0.71, 0.84)
        bump(nt, bsdf, variation, 0.00021)
    nt.links.new(_mix_color(nt, variation, low, high), bsdf.inputs["Base Color"])
    nt.links.new(rough, bsdf.inputs["Roughness"])
    return mat


def layout_lod1_uv0(lod1_objs):
    """Thin out only the parallels, keeping the same shoulders, contact heights and UV seams."""
    import bpy

    for obj in lod1_objs:
        name = obj.name.removesuffix("_LOD1")
        if name not in CHARTS:
            continue
        material = obj.data.materials[0]
        obj.modifiers.clear()
        obj.data = bpy.data.meshes.new(f"{name}_LOD1_Mesh")
        surf = rounded(name, lod=True)
        surf.bm.to_mesh(obj.data)
        surf.bm.free()
        obj.data.materials.append(material)
        clean_mesh(obj)
        apply_smooth_by_angle(obj, angle_deg=62.0, weighted_normal=False)
        layout_uv0([obj])


def build() -> dict:
    wood = hinoki()
    white = mat_paper("hosho_paper", color=(0.834, 0.859, 0.882), seed=3.0)
    red = mat_paper("shiho_beni", color=(0.676, 0.024, 0.018), seed=3.0)
    rice = food_material(peel=False)
    stem, _, bsdf, _ = _init_mat("daidai_stem")
    bsdf.inputs["Base Color"].default_value = (0.103, 0.182, 0.024, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.58
    greens = [stem, leaf_material(False), leaf_material(True)]
    objects = [
        drum().object("sanbo_drum", [wood], 20.0),
        tray().object("sanbo_tray", [wood], 30.0),
        cleats().object("sanbo_cleats", [wood], 20.0),
        sheet().object("folded_paper", [white, red], 20.0),
        rounded("mochi_lower").object("mochi_lower", [rice], 62.0),
        rounded("mochi_upper").object("mochi_upper", [rice], 62.0),
        rounded("daidai").object("daidai", [food_material(peel=True)], 62.0),
        foliage().object("daidai_leaf_and_stem", greens, 67.0),
    ]
    return {"objects": objects, "glass_objects": []}
