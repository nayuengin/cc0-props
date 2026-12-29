"""Satin teal flying disc with a shooting star. CC0 1.0."""

from math import atan2, cos, dist, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import make_lathe, new_mesh_object
from pipeline.pbr_materials import mat_relief
from pipeline.turned import turn


PROP_META = {
    "description_ja": "深い青緑色のフライングディスク。表には尾を引くオレンジ色の星を描き、縁には指を掛ける浅い溝を刻んだ。",
    "name_ja": "フライングディスク",
    "id": "flying-disc",
    "name_en": "Shooting Star Flying Disc",
    "category": "leisure",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["flying disc", "throw", "catch", "park", "outdoor", "toy", "teal", "star",
             "フライングディスク", "円盤", "キャッチ", "公園", "外遊び", "おもちゃ", "青緑", "流れ星"],
    "description_en": "A teal flying disc with a rolled grip, a cream stripe and an orange shooting star.",
    "collider_mode": "compound",
    "studio_backdrop": (.337, .356, .381),
    "closeup_targets": [
        ("Ground", (0, -.130, .004), (.042, -.116, .009)),
        ("Shooting star", (.043, .011, .030), (.018, -.097, .223)),
        ("Finger grooves", (-.026, -.111, .024), (-.055, -.091, .108)),
        ("Inner lip", (0, .121, .012), (.028, -.085, -.095)),
    ],
    "cross_sections": [("Crown", "Y", 0), ("Return", "X", .108)],
}

# Millimetres, from the inside of the flight plate around the rolled edge.
PROFILE = [
    (0, 29.25), (53, 28.49), (93, 26.4), (115.5, 22.15),
    (121, 17.7), (123.4, 13.3), (124.6, 3.7), (125.45, 1.28),
    (127.4, 0), (130.4, 0), (132.55, .64), (134.3, 2.66),
    (135, 5.8), (134.52, 10.45), (132.4, 15), (128.4, 19.6),
    (122.3, 23.8), (112.5, 27.4), (94, 29.35), (53, 31.22), (0, 32),
]
# The lower roll at z=.64 defines the close underside silhouette, ahead of the widest ring.
COUNTS = (1, 16, 24, 32, 32, 32, 40, 40, 64, 64, 192, 96, 96, 64, 48, 40, 40, 40, 24, 16, 1)
SEAM = 9
ARC = np.cumsum([0] + [dist(a, b) for a, b in zip(PROFILE, PROFILE[1:])])
SCALE = 355 / (ARC[-1] - ARC[SEAM])
SIZE = PROP_META["tex_res"]


def layout_uv0(objects, counts=COUNTS):
    # Unroll two polar charts by meridian length, hiding the only seam under the foot.
    obj, = objects
    mesh = obj.data
    row_ids = np.repeat(np.arange(len(PROFILE)), counts)
    assert len(mesh.vertices) == len(row_ids) and len(mesh.uv_layers) == 2
    for face in mesh.polygons:
        rows = [row_ids[i] for i in face.vertices]
        top = max(rows) > SEAM
        for loop, i, row in zip(face.loop_indices, face.vertices, rows):
            x, y, _ = mesh.vertices[i].co * 1000
            radius = PROFILE[row][0] or 1
            if top:
                s = (ARC[-1] - ARC[row]) * SCALE / radius
                u, v = 371 + x*s, 653 + y*s
            else:
                s = ARC[row] * 216 / ARC[SEAM] / radius
                u, v = 792 + x*s, 232 - y*s
            for layer in mesh.uv_layers:
                layer.data[loop].uv = (u/SIZE, v/SIZE)


def resin():
    y, x = np.indices((SIZE, SIZE), dtype=np.float32) + .5
    x, y = (x-371)/SCALE, (y-653)/SCALE
    r = np.hypot(x, y)

    def ink(edge):
        return np.clip(.5 + edge*SCALE, 0, 1)

    # Fold the five tips onto one edge from the outer point to the inner corner.
    dx, dy = x-53.5, y-14.5
    a = abs((np.arctan2(dy, dx) - np.deg2rad(79) + pi/5) % (tau/5) - pi/5)
    d = np.hypot(dx, dy)
    star = ink((28.8 - d*np.cos(a))*.384 - d*np.sin(a)*.923)
    for start, end, low, high, bow, width, tip, rake in [
        (-84, 34.0, -17.5, 18.4, 12.9, 6.6, 5.3, -.72),
        (-73, 36.0, -34.5, 9.0, 11.7, 6.1, 2.4, .55),
        (-56, 31.2, -45.0, 1.6, 8.1, 5.0, 2.4, .55),
    ]:
        t = np.clip((x-start)/(end-start), 0, 1)
        offset = y - (low + (high-low)*t + 4*bow*t*(1-t))
        span = (width-.5*tip)*4*t*(1-t) + tip*t
        tail = np.minimum(.5*span-abs(offset), np.minimum(x-start, end+rake*offset-x))
        star = np.maximum(star, ink(tail))
    stripe = ink(2.6 - abs(r-99.6))
    print_mask = star + stripe

    # Five radiused channels in the mould, with polished crests and a fine stipple.
    channel = np.zeros_like(r)
    for centre in (108.1, 113.6, 119.1, 124.6, 130.1):
        channel += np.exp(-((r-centre)/1.31)**2)
    grain = np.random.default_rng(27032).standard_normal(r.shape, dtype=np.float32)
    base = np.array([.003, .149, .166], dtype=np.float32)
    colour = (1 - .21*channel - print_mask)[..., None] * base
    colour += stripe[..., None] * np.array([.985, .836, .574])
    colour += star[..., None] * np.array([.996, .237, .009])
    colour *= (1 + .016*grain)[..., None]
    relief = -.98*channel + .105*print_mask + .027*grain
    roughness = .358 + .029*grain + .075*channel - .063*print_mask
    return mat_relief("Teal satin resin and ink", colour, relief, roughness)


def build():
    bm = bmesh.new()
    rings, normals = [], []
    # Bisect the two meridian slopes so the changing fan widths cannot scallop the highlight.
    slopes = [atan2(h-z, s-r) for (r, z), (s, h) in zip(PROFILE, PROFILE[1:])]
    angles = [0] + [(a+b)/2 for a, b in zip(slopes, slopes[1:])] + [pi]
    for (r, z), n, slope in zip(PROFILE, COUNTS, angles, strict=True):
        ring = []
        for i in range(n):
            x, y = cos(tau*i/n), sin(tau*i/n)
            ring.append(bm.verts.new((x*r*.001, y*r*.001, z*.001)))
            normals.append((x*sin(slope), y*sin(slope), -cos(slope)))
        rings.append(ring)

    for a, b in zip(rings, rings[1:]):
        m, n = len(a), len(b)
        if m == n:
            for i in range(m):
                bm.faces.new((a[i-1], a[i], b[i], b[i-1]))
            continue
        # Advance the edge with the earlier angular midpoint, including the two pole fans.
        i = j = 0
        while (m > 1 and i < m) or (n > 1 and j < n):
            p, q = a[i % m], b[j % n]
            if n == 1 or (m > 1 and (2*i+1)*n < (2*j+1)*m):
                i += 1
                bm.faces.new((p, a[i % m], q))
            else:
                j += 1
                bm.faces.new((p, b[j % n], q))
    obj = new_mesh_object("Disc", bm, resin(), auto_smooth_deg=75, weighted_normal=False)
    obj.data.normals_split_custom_set_from_vertices(normals)
    return {"objects": [obj]}


def layout_lod1_uv0(objects):
    obj, = objects
    low = turn("Disc low", PROFILE, 28, obj.data.materials[0], smooth=75)
    for layer in obj.data.uv_layers:
        low.data.uv_layers.new(name=layer.name)
    obj.modifiers.clear()
    obj.data = low.data
    bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(objects, (1,) + (28,)*(len(PROFILE)-2) + (1,))


def build_colliders(col):
    # The convex crown seats on twelve rim sectors, leaving the grip open underneath.
    crown = [(0, 19.6), (128.4, 19.6), (122.3, 23.8), (112.5, 27.4),
             (94, 29.35), (53, 32), (0, 32)]
    pieces = [make_lathe("Crown", [(r*.001/cos(pi/24), z*.001) for r, z in crown],
                         segments=24, col=col)]
    edge = [(132.1, 0), (135.1, 3.35), (135.1, 11), (132, 17.1), (128.6, 19.6)]
    for j in range(12):
        bm = bmesh.new()
        for i in range(4):
            a = (3*j+i)*tau/36
            points = [(r/cos(pi/36), z) for r, z in edge]
            if i in (0, 3):
                points.extend([(124.7, 0), (117.4, 19.6)])
            for r, z in points:
                bm.verts.new((r*cos(a)*.001, r*sin(a)*.001, z*.001))
        bmesh.ops.convex_hull(bm, input=list(bm.verts))
        pieces.append(new_mesh_object(f"Rim {j+1}", bm, col=col, weighted_normal=False))
    return pieces
