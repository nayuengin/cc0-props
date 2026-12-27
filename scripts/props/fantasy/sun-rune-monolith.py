"""Basalt wayside marker, cut in one piece with a gilt sun glyph. CC0 1.0."""

from itertools import pairwise
from math import copysign, cos, pi, sin

import bmesh
import bpy
import numpy as np

from pipeline import turned_vessel as wheel
from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "sun-rune-monolith",
    "name_ja": "太陽の紋章の石碑",
    "name_en": "Sun Rune Monolith",
    "category": "fantasy",
    "budget_tier": "furniture",
    "tex_res": 2048,
    "ao_samples": 512,
    "tags": ["石碑", "太陽", "紋章", "ルーン", "玄武岩", "遺跡",
             "ファンタジー", "sun", "rune", "fantasy", "ruins", "monolith", "stone", "gold"],
    "description_ja": "黒っぽい玄武岩の石碑。台座から先端まで一つの石から彫り出してあり、正面には金色の太陽とひし形の紋章が入っている。",
    "description_en": "A carved basalt marker with a stepped plinth, a low pyramidal crown and a gilded sun over a diamond motif.",
    "collider_mode": "compound",
    "studio_backdrop": (.267, .292, .298),
    "closeup_targets": [
        ("Sun", (0, -.174, .815), (.042, -.422, .04)),
        ("Diamond", (.018, -.22, .47), (.12, -.351, .012)),
        ("Ledge", (-.22, -.295, .196), (-.118, -.326, .145)),
        ("Finial", (.06, -.128, 1.037), (.27, -.362, .148)),
    ],
    "cross_sections": [("Plinth", "X", 0), ("Sun", "Y", -.164)],
}


# Horizontal reach from the axis and height in mm. The two fillets on the
# outside of each step take the specular edge off the weathered stone.
PLINTH = [(351, 0), (357, 2), (360, 7), (358, 25), (354, 65), (350, 98),
          (347, 106), (342, 111), (334, 114), (304, 114), (300, 116),
          (298, 120), (293, 155), (287, 195), (284, 202), (278, 209),
          (270, 212), (260, 212), (256, 214), (254, 219)]
CROWN = [(146, 1017), (145, 1022), (142, 1027), (137, 1031),
         (118, 1044), (54, 1088), (11, 1117), (5, 1120)]
MERIDIAN = PLINTH + CROWN
ARC = wheel.distances(MERIDIAN)
V = 464 + 1558 * ARC / ARC[len(PLINTH)+2]
layout_uv0 = wheel.layout_uv0


def cut_stone(material, columns):
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("Clay")
    # Seam in the middle of each chamfer, so a full face has an unbroken chart.
    # Starting at the left corner, walk the front edge from left to right.
    line = [(-.96, -.96), (-.937, -.99)]
    line += [(-.91 + 1.82*i/12, -1.) for i in columns]
    line.append((.937, -.99))
    m = len(line)
    heights = range(254, 1010, 39)
    levels = PLINTH + [(254-108*(h-219)/798, h) for h in heights] + CROWN
    rows = []
    slopes = [p[1] for p in MERIDIAN]
    v_levels = [V[MERIDIAN.index(p)] if p in MERIDIAN else np.interp(p[1], slopes, V)
                for p in levels]

    for s, h in levels:
        ring = []
        for side in range(4):
            for i, (x, y) in enumerate(line):
                # A few shallow knocks cut into exposed arrises. Keep the
                # inscription bed, both treads and the bearing surface planar.
                if 220 < h < 1017:
                    left = (side + (i >= m-2)) % 4
                    along = min(i, m-i)
                    scar = max(0., sin(.047*h + 9.27*left) - .35)
                    d = scar * (8, 6, 2)[along] if along < 3 else 0
                    x *= s-d
                    y *= s-d
                else:
                    x *= s
                    y *= s
                for _ in range(side):
                    x, y = -y, x
                ring.append(bm.verts.new((x*.001, y*.001, h*.001)))
        rows.append(ring)

    def project(v, upper):
        x, y, _ = v.co
        if upper:
            return ((826 + 1350*x)/2048, (228 + 1350*y)/2048)
        return ((231 + 580*x)/2048, (228 - 580*y)/2048)

    for k, (a, b) in enumerate(pairwise(rows)):
        h0 = levels[k][1]
        for i in range(len(a)):
            j = (i+1) % len(a)
            face = bm.faces.new((a[i], a[j], b[j], b[i]))
            for l, loop in enumerate(face.loops):
                if h0 >= 1027:
                    loop[uv].uv = project(loop.vert, True)
                else:
                    side, t = divmod(i, m)
                    t += int(l in (1, 2))
                    x = line[t][0] if t < m else .96
                    # Unfold the corners at their developed width.
                    if abs(x) > .91:
                        x = copysign(.91 + (.065 if abs(x) > .95 else .029), x)
                    level = v_levels[k + (l >= 2)]
                    loop[uv].uv = ((256 + side*512 + 244*x)/2048, level/2048)

    for ring, upper in [(rows[0][::-1], False), (rows[-1], True)]:
        pole = bm.verts.new((0, 0, ring[0].co.z))
        for i, a in enumerate(ring):
            f = bm.faces.new((ring[i-1], a, pole))
            for loop in f.loops:
                loop[uv].uv = project(loop.vert, upper)
    return new_mesh_object("Basalt", bm, material, auto_smooth_deg=30, weighted_normal=False)


def emblem(x, h):
    """Signed distance to the sun, seven tapered rays and a diamond vine."""
    y = h-808
    r = np.hypot(x, y)
    ink = 8-abs(r-65)
    for k in range(-3, 4):
        a = k*pi/4
        t, w = y*cos(a)+x*sin(a), abs(x*cos(a)-y*sin(a))
        end = 163 if k in (-3, 0, 3) else 145
        ray = np.minimum(np.minimum(t-80, end-t), 11.3-.116*(t-80)-w)
        ink = np.maximum(ink, ray)
    x = abs(x)
    diamond = 10 - abs(x+abs(h-474)-47)*.707
    trunk = np.minimum(np.minimum(734-h, h-548), 9-x)
    root = np.minimum(np.minimum(398-h, h-289), 7-x)
    high = np.minimum(np.minimum(x-30, 110-x), 9-abs(h+x-647)*.707)
    low = np.minimum(np.minimum(x-32, 80-x), 8-abs(h-1.26*x-290)*.622)
    return np.maximum.reduce((ink, diamond, trunk, root, high, low))


def build():
    rng = np.random.default_rng(2163)
    v = np.arange(2048, dtype=np.float32)[:, None] + .5
    u = np.arange(2048, dtype=np.float32)[None, :] + .5
    z = np.interp(v, V, [h for _, h in MERIDIAN]).astype(np.float32)
    s = np.interp(v, V, [r for r, _ in MERIDIAN]).astype(np.float32)

    def grain(size):
        grid = rng.standard_normal((size+1, size+1), dtype=np.float32)
        p = (u.ravel()*size/2048)
        i = p.astype(int)
        f = p-i
        f = (f*f*(3-2*f)).astype(np.float32)
        a = grid[:, i]*(1-f)+grid[:, i+1]*f
        return a[i, :]*(1-f[:, None])+a[i+1, :]*f[:, None]

    dust = rng.standard_normal((2048, 2048), dtype=np.float32)
    clouds = grain(28)
    basalt = grain(160)
    grit = grain(694)
    grains = np.clip(2*(grit+.38*basalt-1.37), 0, 1)
    ochre = np.clip(1.7*(basalt+.37*clouds+.28*grit-1.71), 0, 1)
    pit = np.clip(2.2*(grain(255)-1.84), 0, 1)
    edge = np.clip((abs((u % 512)-256)-216)/19, 0, 1)*(v > 449)
    patina = 1+.19*clouds+.12*basalt+.165*grit+.061*dust+.26*edge-.49*pit
    colour = patina[..., None]*np.array((.079, .084, .078), np.float32)
    colour += grains[..., None]*(.11, .098, .076)
    colour += ochre[..., None]*(.178, .106, .037)
    # A dark cut runs continuously around the pressed gold leaf.
    d = emblem((u-256)*s/244, z)+.25*grit
    trench = np.clip(d+3.3, 0, 1)
    gold = np.clip(d+.51, 0, 1)
    rough = .755+.044*grit+.032*dust-.021*edge-.453*gold
    colour *= (1-.785*trench)[..., None]
    foil = (1+.056*clouds+.042*grit-.15*pit)[..., None]*(.88, .427, .063)
    colour += (foil-colour)*gold[..., None]
    relief = (.143*grit+.091*basalt+.079*dust-.828*pit+.27*grains)*(1-.85*gold)
    relief += -1.95*np.clip((d+4.5)/2.61, 0, 1)+.923*gold
    mat = mat_relief("Cut basalt and gilding", colour, relief, rough, .905*gold)
    return {"objects": [cut_stone(mat, range(13))]}


def layout_lod1_uv0(objects):
    obj, = objects
    # Keep both shoulders of the chipped corners and simplify only the flat.
    low = cut_stone(obj.data.materials[0], (0, 1, 6, 11, 12))
    obj.modifiers.clear()
    obj.data = low.data
    bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    # Preserve both bearing ledges. The tiny hollow along each arris
    # is bridged by the two flanking facets of the convex envelope.
    edge = [(-.937, -.99), (-.91, -1.), (.91, -1.), (.937, -.99)]
    outline = []
    for _ in range(4):
        outline.extend(edge)
        edge = [(-y, x) for x, y in edge]

    def course(name, levels):
        bm = bmesh.new()
        rings = [[bm.verts.new((x*s*.001, y*s*.001, z*.001))
                  for x, y in outline] for s, z in levels]
        bm.faces.new(rings[0][::-1])
        bm.faces.new(rings[-1])
        for a, b in pairwise(rings):
            for i in range(len(outline)):
                bm.faces.new((a[i-1], a[i], b[i], b[i-1]))
        return new_mesh_object(name, bm, col=col, auto_smooth_deg=0, weighted_normal=False)

    return [course("Foot", [(351, 0), (357, 2), (360, 7), (350.8, 98),
                            (347, 106), (342, 111), (334, 114)]),
            course("Step", [(304, 114), (288, 195), (284, 202), (278, 209), (270, 212)]),
            course("Plinth rim", [(260, 212), (254, 219)]),
            course("Shaft", [(254, 219), (146, 1017), (145, 1022), (142, 1027),
                             (137.8, 1031), (11.55, 1117), (5, 1120)])]
