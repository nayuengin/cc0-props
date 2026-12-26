"""A pulled glass lip and 26 fired graduations on a hexagonal socket foot."""
from math import atan2, cos, exp, pi, sin, tau

import bmesh
import bpy

from pipeline.craft_lib import make_lathe, new_mesh_object
from pipeline.pbr_materials import mat_glass, mat_plastic
from pipeline.turned import turn, unwrap

PROP_META = {
    "id": "graduated-cylinder", "name_ja": "青い目盛りのメスシリンダー", "name_en": "Graduated Glass Cylinder",
    "category": "laboratory", "budget_tier": "small", "tex_res": 1024,
    "tags": ["実験器具", "理科室", "メスシリンダー", "計量", "ガラス", "目盛り", "実験室",
             "lab", "glassware", "science", "measure", "chemistry", "laboratory", "cylinder"],
    "description_ja": "青い六角の台座に差し込んだガラス製のメスシリンダーです。口の左側を引き出して注ぎ口を作り、正面には長さの違う目盛りを26本入れました。",
    "description_en": "A glass measuring cylinder with a blue hexagonal foot and a pouring lip on the left. Six long and twenty short blue graduations follow the curve of the barrel.",
    "studio_backdrop": (.052, .069, .09),
    "closeup_targets": [
        ("Lip", (-.02, 0, .293), (-.075, -.115, .066)),
        ("Graduations", (.001, -.028, .128), (.034, -.056, .004)),
        ("Socket", (0, -.027, .021), (.064, -.051, .057)),
        ("Hex foot", (0, 0, .003), (-.034, -.059, -.108)),
    ],
    "cross_sections": [("Spout and socket", "Y", 0), ("Ink", "Z", .129)],
}

N = 32
FOOT = [(0, 2), (37, 2), (39, 0), (49, 0), (52, 2), (52, 12.5), (50, 14),
        (33, 14), (31.5, 16), (31.5, 24), (30.5, 25), (28.85, 25), (28.85, 10), (0, 10)]
WALL = [(0, 9.94), (26.8, 9.94), (28.5, 11.64), (28.5, 277),
        (28.5, 293), (30.4, 296), (30.4, 298.8), (29.2, 300), (27.3, 300),
        (26, 298.5), (26, 277), (26, 19), (23, 16), (0, 16)]


def base(mat, n):
    foot = turn("Hexagonal foot", FOOT, n, mat, 29)
    for v in list(foot.data.vertices)[1:1+6*n]:
        a = atan2(v.co.y, v.co.x) % (pi/3)
        s = cos(pi/6)/cos(a-pi/6)
        v.co.x *= s
        v.co.y *= s
    foot.data.update()
    return foot


def tube(mat, profile):
    barrel = turn("Borosilicate", profile, N, mat, 46)
    for vertex in barrel.data.vertices:
        p = vertex.co
        if p.z > .278:
            pull = exp(-(atan2(p.y, -p.x)/.31)**2) * min(1., (p.z-.277)/.019)
            p.x -= .011*pull
            p.z -= .0018*pull
    barrel.data.update()
    return barrel


def graduations(mat):
    bm = bmesh.new()
    for k in range(26):
        height = 39 + 9*k
        half = .76 if k % 5 == 0 else .49
        rows = []
        for i in range(-2, 3 if k % 5 == 0 else 1):
            a = tau*i/N
            r = [(28.45, -half), (28.71, -half), (28.71, half), (28.45, half)]
            row = [bm.verts.new((.001*d*sin(a), -.001*d*cos(a), .001*(height+z))) for d, z in r]
            if rows:
                for j in range(4):
                    bm.faces.new((rows[-1][j-1], rows[-1][j], row[j], row[j-1]))
            rows.append(row)
        bm.faces.new(rows[0])
        bm.faces.new(rows[-1])
    return new_mesh_object("Cobalt enamel", bm, mat, weighted_normal=False)


def build():
    foot = base(mat_plastic("Marine blue", (.018, .066, .39), roughness=.32), 24)
    ink = graduations(mat_plastic("Blue enamel", (.009, .05, .285), roughness=.24))
    glass = mat_glass("Glass", (.82, .95, .94), alpha=.26)
    return {"objects": [foot, ink], "glass_objects": [tube(glass, WALL)]}


def layout_uv0(opaque_objs, n=24):
    foot, ink = opaque_objs
    unwrap(foot, FOOT, n)
    for layer in foot.data.uv_layers:
        for loop in layer.data:
            loop.uv.x *= .65
    # Every mark has its own pair of long sides, edges and end faces.
    mesh = ink.data
    first = 0
    sectors = {}
    for mark in range(26):
        count = 4 if mark % 5 == 0 else 2
        start = first
        first += (count+1)*4
        for i in range(start, first):
            sectors[i] = (mark, *divmod(i-start, 4))
    for f in mesh.polygons:
        a = [sectors[i] for i in f.vertices]
        ends = len({i for _, i, j in a}) == 1
        sides = {j for _, i, j in a}
        for li, (mark, i, j) in zip(f.loop_indices, a):
            y = .013 + .0375*mark
            if ends:
                x = .90+.041*(i>0)+.017*(j in (1, 2))
                y += .02*(j >= 2)
            elif sides in ({1, 2}, {0, 3}):
                x = .661+.058*i
                y += .015*(0 in sides)+.009*(j >= 2)
            else:
                x = .661+.058*i
                y += .011+.015*(j >= 2)+.0025*(j in (1, 2))
            for layer in mesh.uv_layers:
                layer.data[li].uv = (x, y)


def layout_lod1_uv0(lod1_objs):
    foot, ink, glass = lod1_objs
    wall = [p for i, p in enumerate(WALL) if i not in (5, 8, 12)]
    for obj, replacement in ((foot, base(foot.data.materials[0], 24)),
                             (glass, tube(glass.data.materials[0], wall)),
                             (ink, graduations(ink.data.materials[0]))):
        for layer in obj.data.uv_layers:
            replacement.data.uv_layers.new(name=layer.name)
        obj.modifiers.clear()
        obj.data = replacement.data
        bpy.data.objects.remove(replacement, do_unlink=True)
    unwrap(glass, wall, N)
    layout_uv0([foot, ink], 24)


def build_colliders(col):
    bodies = []
    for i, (n, p) in enumerate([(6, [(52, 0), (52, 14)]),
                                (12, [(30, 14), (29, 300)])], 1):
        body = make_lathe(f"UCX_graduated-cylinder_{i:02d}", [(.001*r, .001*z) for r, z in p],
                          n, close_top=True, close_bottom=True, col=col)
        body.modifiers.clear()
        bodies.append(body)
    return bodies
