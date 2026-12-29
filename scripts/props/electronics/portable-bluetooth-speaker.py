"""A palm-sized speaker with overmolded controls and a woven acoustic sleeve."""

from math import cos, sin, pi, tau, hypot

import bmesh
import bpy
import numpy as np
from mathutils import Vector
from mathutils.geometry import delaunay_2d_cdt

from pipeline.craft_lib import make_lathe, new_mesh_object
from pipeline.pbr_materials import mat_relief
from pipeline.turned_vessel import layout_uv0


PROP_META = {
    "description_ja": "側面を紺色の布で覆った小型スピーカー。上面に音量と再生を操作する三つのボタンが並ぶ。",
    "name_ja": "円筒形のワイヤレススピーカー",
    "id": "portable-bluetooth-speaker",
    "name_en": "Portable Bluetooth Speaker",
    "category": "electronics",
    "budget_tier": "small",
    "tags": ["speaker", "portable", "bluetooth", "audio", "woven", "blue"],
    "description_en": "A cylindrical portable speaker with a blue woven grille, three ivory buttons and an amber indicator.",
    "tex_res": 2048,
    "ao_samples": 256,
    "collider_mode": "compound",
    "studio_backdrop": (.34, .37, .41),
    "closeup_targets": [
        ("Playback controls", (0, 0, .127), (0, -.088, .129)),
        ("Indicator and weave", (0, -.046, .104), (.019, -.080, .012)),
        ("Port cover", (0, .046, .0125), (.013, .091, .003)),
        ("Ground and lower welt", (.014, -.039, .011), (.044, -.088, -.002)),
    ],
    "cross_sections": [
        ("Button roots", "Y", .00016),
        ("Lens and port cover", "X", .00016),
    ],
}

# Millimetres. The first and last rings are the edges of the flat sole and deck.
CASE = (
    (36, 0), (39.8, .52), (43, 2.05), (45.05, 4.25), (46, 7.1),
    (46, 18.65), (45.31, 19.4), (45.69, 20.15),
    (45.69, 103.85), (45.31, 104.6), (46, 105.35), (46, 113.15),
    (45.22, 117.7), (43, 121.63), (39.2, 124.68), (34.7, 126.46), (30, 127),
)
KEY = ((7.94, 127), (7.76, 128.68), (7.2, 129.56), (6.1, 130))
BUTTONS = ((-19, 751, 92), (0, 839, 242), (19, 927, 92))
# A single developed band includes both inlays. Match vertical density to local radius.
LENGTH = np.cumsum([0.] + [hypot(r - s, z - w) * 92 / (r + s)
                            for (r, z), (s, w) in zip(CASE, CASE[1:])])
BAND = 350 + 658 * LENGTH / LENGTH[-1]
SCALE = 992 / (tau * 46)
KEY_SCALE = 7.12
KEY_ARC = [KEY[-1][0]]
for first, second in zip(KEY[::-1], KEY[-2::-1]):
    KEY_ARC.append(KEY_ARC[-1] + hypot(first[0] - second[0], first[1] - second[1]))
KEY_ARC.reverse()


def speaker(material, low=False):
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("Clay")
    n, k = (24, 12) if low else (40, 18)

    def vertex(x, y, z):
        return bm.verts.new((x * .001, y * .001, z * .001))

    def face(*points):
        f = bm.faces.new([v for v, _, _ in points])
        for loop, (_, u, w) in zip(f.loops, points, strict=True):
            loop[uv].uv = (u / 1024, w / 1024)

    def fill(border, *holes):
        # Triangulate the rubber up to each convex opening, sharing its rim vertices.
        coords, groups, edges = [], [], []
        for group, ring in enumerate((border, *holes)):
            start = len(coords)
            for i, (_, u, w) in enumerate(ring):
                coords.append(Vector((u, w)))
                groups.append(group)
                edges.append((start + i, start + (i + 1) % len(ring)))
        points = [*border, *(p for ring in holes for p in ring)]
        _, _, triangles, source, _, _ = delaunay_2d_cdt(coords, edges, [], 0, .00001)
        assert all(len(indices) == 1 for indices in source)
        for tri in triangles:
            a, b, c = (source[i][0] for i in tri)
            if groups[a] == groups[b] == groups[c] != 0:
                continue
            face(points[a], points[b], points[c])

    def join(outer, inner):
        for i in range(len(outer)):
            face(outer[i - 1], outer[i], inner[i])
            face(outer[i - 1], inner[i], inner[i - 1])

    def inset(bottom, top, front):
        # Arc length across the cylinder, not a flat plate piercing the end sleeve.
        center = n * 3 // 4 if front else n // 4
        span = 1 if front else (2 if low else 3)
        start, end = center - span, center + span
        border = bottom[start:end + 1] + top[start:end + 1][::-1]
        for i in range(n):
            if not start <= i < end:
                face(bottom[i], bottom[i + 1], top[i + 1], top[i])
        if front:
            levels = ((2.22, 0), (1.78, -.31), (1.36, -.03))
            half, z, steps, div = 0, 109.55, 4 if low else 6, 0
        else:
            levels = ((4.79, 0), (4.23, -.46), (3.66, -.06))
            half, z, steps, div = 9, 12.72, 4 if low else 6, 3 if low else 4
        previous = None
        for radius, depth in levels:
            rim = []
            for side in (1, -1):
                # On the circular lens the next arc already starts at this arc's end.
                samples = [(half + radius * cos(pi * j / steps - pi / 2),
                            radius * sin(pi * j / steps - pi / 2))
                           for j in range(steps if front else steps + 1)]
                samples.extend((half * (1 - 2 * j / div), radius) for j in range(1, div))
                for q, h in samples:
                    angle = tau * center / n + side * q / 46
                    height = z + side * h
                    v = vertex((46 + depth) * cos(angle), (46 + depth) * sin(angle), height)
                    w = np.interp(height, [p[1] for p in CASE], BAND)
                    rim.append((v, bottom[center][1] + side * q * SCALE, w))
            if previous is None:
                fill(border, rim)
            else:
                join(previous, rim)
            previous = rim
        fill(previous)

    rings = []
    for row, (r, z) in enumerate(CASE):
        if low and row in (1, 12, 14):
            continue
        ring = [(vertex(r * cos(tau * i / n), r * sin(tau * i / n), z),
                 16 + 992 * i / n, BAND[row]) for i in range(n)]
        ring.append((ring[0][0], 1008, BAND[row]))
        if row in (5, 11):
            inset(rings[-1], ring, row == 11)
        elif row:
            prev = rings[-1]
            for i in range(n):
                face(prev[i], prev[i + 1], ring[i + 1], ring[i])
        rings.append(ring)

    sole = [(v, 170 + v.co.x * 4100, 172 - v.co.y * 4100) for v, _, _ in rings[0][:-1]]
    pole = (vertex(0, 0, 0), 170, 172)
    for i in range(n):
        face(pole, sole[i], sole[i - 1])
    deck = [(v, 492 + v.co.x * 4750, 172 + v.co.y * 4750) for v, _, _ in rings[-1][:-1]]
    openings = []
    for x, u, w in BUTTONS:
        for j, (r, z) in enumerate(KEY):
            if low and j == 2:
                continue
            arc = KEY_ARC[j] * KEY_SCALE
            key = []
            for i in range(k):
                a, b = cos(tau * i / k), sin(tau * i / k)
                v = vertex(x + r * a, r * b, z)
                key.append((v, u + arc * a, w + arc * b))
            if j == 0:
                openings.append([(v, 492 + v.co.x * 4750, 172 + v.co.y * 4750)
                                 for v, _, _ in key])
            else:
                join(last, key)
            last = key
        pole = (vertex(x, 0, 130), u, w)
        for i in range(k):
            face(pole, key[i - 1], key[i])
    fill(deck, *openings)
    assert all(v.is_manifold for v in bm.verts) and len(bm.verts) <= 1002
    obj = new_mesh_object("Woven speaker", bm, material, auto_smooth_deg=49, weighted_normal=False)
    # Keep the straight fabric cylinder independent of the rolled rubber seam normals.
    for edge in obj.data.edges:
        a, b = (obj.data.vertices[i].co.z * 1000 for i in edge.vertices)
        if abs(a - b) < .001 and min(abs(a - z) for z in (20.15, 103.85)) < .001:
            edge.use_edge_sharp = True
    obj.data.update()
    return obj


def build():
    return {"objects": [speaker(finishes())]}


def layout_lod1_uv0(objects):
    obj, = objects
    coarse = speaker(obj.data.materials[0], low=True)
    obj.modifiers.clear()
    obj.data = coarse.data
    bpy.data.objects.remove(coarse, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    def part(name, profile, sides, x=0):
        # Circumscribe the render surface, including the valleys between polygon vertices.
        points = [(0, profile[0][1] * .001)]
        points.extend((r * .001 / cos(pi / sides), z * .001) for r, z in profile)
        points.append((0, profile[-1][1] * .001))
        hull = make_lathe(name, points, segments=sides, col=col)
        if x:
            for v in hull.data.vertices:
                v.co.x += x * .001
            hull.data.update()
        return hull

    shell = [(38.45, 0), (43.8, 1.9), (46.04, 5.4), (46.04, 115.85),
             (44.05, 120.7), (39.27, 125.5), (33.45, 127)]
    caps = [(8.02, 127), (7.87, 128.75), (6.96, 130)]
    body = part("Rubber barrel", shell, 18)
    return [body] + [part(name, caps, 12, x) for name, (x, _, _) in
                     zip(("Quieter", "Play", "Louder"), BUTTONS)]


def finishes():
    # Work in the same atlas coordinates as the developed mesh. Two samples per unit
    # retain the twisted fibres and submillimetre lip around the connector cover.
    size = PROP_META["tex_res"]
    unit = 1024 / size
    axis = (np.arange(size, dtype=np.float32) + .5) * unit
    u, v = axis[None, :], axis[:, None]
    z = np.interp(v, BAND, [p[1] for p in CASE]).astype(np.float32)
    grain = np.random.default_rng(291).normal(0, 1, (size, size)).astype(np.float32)
    grain[:, -int(32 / unit):] = grain[:, :int(32 / unit)]
    height = .034 * grain
    rough = .51 + .032 * grain
    color = (1 + .038 * grain[..., None]) * np.array([.014, .024, .045], np.float32)

    def fade(d, width=.13):
        a = np.clip(.5 - d / (2 * width), 0, 1)
        return a * a * (3 - 2 * a)

    def tint(mask, rgb):
        color[:] += mask[..., None] * (np.asarray(rgb, np.float32) - color)

    # Recessed gasket and a narrow bound selvedge along each end of the fabric.
    distance = np.minimum(z - 19.4, 104.6 - z)
    seal = fade(abs(distance) - .51, .22) * (v > 330)
    tint(seal, (.002, .004, .009))
    height -= seal * .28
    rough += seal * .13
    cloth = (distance[:, 0] > .35)
    azimuth = (u - 16) / 992
    course = (z[cloth] - 20.15) * (40 / 83.7)
    warp = 124 * azimuth + .045 * np.sin(tau * (course * .23 + azimuth * 27))
    weft = course + .052 * np.sin(tau * (azimuth * 11 + course * .09))
    cross = np.sin(pi * warp) * np.sin(pi * weft)

    def strand(across, along, over):
        section = np.maximum(1 - abs(2 * (across % 1) - 1) ** 2.6, 0) ** .67
        twist = np.sin(tau * (3 * across - .63 * along + .08 * np.sin(tau * across)))
        return section * (.56 + .44 * over) * (1 + .089 * twist)

    a = strand(warp, weft, cross)
    b = strand(weft, -warp, -cross)
    weave = np.maximum(a, b)
    # Different dyed yarns pass over and under, with occasional paler picks.
    nap = grain[cloth]
    tint_a = 1 + .15 * np.cos(tau * (azimuth * 43 + course * .127))
    tint_b = 1 + .16 * np.cos(tau * (azimuth * 3 - course * .375))
    vertical = fade(b - a, .18)
    yarn = np.array([.005, .012, .027], np.float32) + (
        (vertical * tint_a)[..., None] * np.array([.057, .120, .211], np.float32) +
        ((1 - vertical) * tint_b)[..., None] * np.array([.021, .054, .103], np.float32)
    ) * (weave ** 2 * (1 + .084 * nap))[..., None]
    bound = fade(.75 - distance[cloth], .22)
    color[cloth] += bound[..., None] * (yarn - color[cloth])
    height[cloth] += bound * (1.27 * weave + .035 * nap)
    rough[cloth] += bound * (.26 - .088 * weave)

    # Rear flap follows the radius of the base. Front window is glossy amber resin.
    port = np.hypot(np.maximum(abs(u - 264) / SCALE - 9, 0), z - 12.72)
    groove = fade(port - 4.63, .15)
    cover = fade(port - 3.91, .14)
    tint(groove, (.0015, .0025, .005))
    tint(cover, (.018, .031, .055))
    height += .32 * (cover - groove)
    rough -= .08 * cover
    led = np.hypot((u - 760) / SCALE, z - 109.55)
    rim = fade(led - 2.16, .15)
    lens = fade(led - 1.72, .11)
    tint(rim, (.002, .004, .008))
    tint(lens, (1, .283, .006))
    tint(lens * np.clip(1 - led / 1.65, 0, 1), (1, .48, .028))
    height += .38 * (lens - rim) + .16 * lens * np.maximum(0, 1 - (led / 1.8) ** 2)
    rough += lens * (.19 - rough)

    sole = np.hypot(u - 170, v - 172) / 4.1
    tracks = fade(abs(sole - 31.4) - .34) + fade(abs(sole - 29.85) - .24)
    height -= .28 * tracks
    rough += .11 * tracks
    tint(.55 * tracks, (.003, .007, .013))

    for x, cx, cy in BUTTONS:
        dx, dy = (u - cx) / KEY_SCALE, (v - cy) / KEY_SCALE
        r = np.hypot(dx, dy)
        skirt = fade(r - KEY_ARC[0] - .4)
        ivory = fade(r - KEY_ARC[0] + .45)
        tint(skirt, (.004, .006, .011))
        tint(ivory, (.87, .702, .475))
        rough -= .14 * ivory
        height += .17 * (ivory - skirt)
        if not x:
            d = np.maximum(-dx - 2.42, (.55 * dx + abs(dy) - 1.92) / 1.14)
        else:
            d = np.hypot(np.maximum(abs(dx) - 3.08, 0), dy) - .65
            if x > 0:
                d = np.minimum(d, np.hypot(dx, np.maximum(abs(dy) - 3.04, 0)) - .65)
        ink = fade(d, .09)
        tint(ink, (.008, .016, .029))
        height -= .24 * ink
        rough += .07 * ink
    return mat_relief("Midnight weave", color, height / unit, rough)
