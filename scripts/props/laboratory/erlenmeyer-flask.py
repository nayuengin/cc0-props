"""Flat-bottomed conical flask with fired enamel graduations. CC0 1.0."""

from itertools import pairwise
from math import cos, pi, sin, sqrt, tau

import bmesh
import bpy
import numpy as np
from PIL import Image

from pipeline import turned_vessel as wheel
from pipeline.craft_lib import make_lathe
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "description_ja": "口を丸く仕上げた細口の三角フラスコ。側面に青い目盛りと書き込み用の白い楕円がある。",
    "name_ja": "三角フラスコ",
    "id": "erlenmeyer-flask",
    "name_en": "Erlenmeyer Flask",
    "description_en": "A narrow-necked glass flask with a rolled rim, nine blue graduations and a white oval for labeling.",
    "tags": ["三角フラスコ", "フラスコ", "実験器具", "ガラス", "目盛り", "理科室", "化学",
             "erlenmeyer", "flask", "conical flask", "glassware", "graduations", "laboratory", "chemistry"],
    "category": "laboratory",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "collider_mode": "compound",
    "studio_backdrop": (.79, .81, .84),
    "reflection_card": True,
    "closeup_targets": [
        ("Ground and heel", (0, -.037, .007), (-.041, -.126, .009)),
        ("Rolled mouth", (0, 0, .137), (.042, -.094, .064)),
        ("Volume scale", (.002, -.030, .042), (.008, -.246, .077)),
        ("Enamel and writing field", (.011, -.026, .049), (.048, -.108, .037)),
    ],
    "cross_sections": [("Axial bore", "Y", 0), ("Through scale", "X", -.005)],
}

# Radius, height and normal elevation in degrees, from the sole to the well.
# Straight stretches share the exact tangent at both ends.
WALL = [
    (35, 0, -90), (38.061, .609, -67.5), (40.657, 2.343, -45),
    (42.391, 4.939, -22.5), (43, 8, 0), (42.59, 10.53, 18.21),
    (30.59, 47, 18.21), (16.05, 91.2, 18.21), (15.44, 94.45, 9),
    (15, 97.8, 0), (15, 136.6, 0), (15.36, 137.65, -33),
    (16.54, 138.78, -34), (17, 140.1, 0), (17, 142, 0),
    (16.414, 143.414, 45), (15, 144, 90), (13.586, 143.414, 135),
    (13, 142, 180), (13, 97.7, 180), (14, 90.55, 198.18),
    (25.015, 57, 198.18), (40.5, 9.84, 198.18), (40.75, 8, 180),
    (40.07, 5.5, 150), (38.2, 3.67, 120), (35.7, 3, 90),
]
SIDES = 36
PROFILE = [(r, z) for r, z, _ in WALL]
CUTS = (7, 20)
# Outer cone, neck including both sides of the bead, inner cone.
CHARTS = [(16, 496, 992, 512), (16, 16, 504, 458), (542, 232, 466, 242)]


def section_factor(n):
    return n * sin(tau / n) / 2


def scale_heights():
    # Integrate the actual regular polygon, including the fillet at the floor.
    total = 0.
    heights = []
    for (r, z), (s, h) in pairwise(PROFILE[:17:-1]):
        def volume(t):
            q = r + (s-r)*t
            return total + section_factor(SIDES)*(h-z)*t*(r*r + r*q + q*q)/3

        while len(heights) < 9 and volume(1) >= 25000*(len(heights)+1):
            lo, hi = 0., 1.
            for _ in range(40):
                mid = (hi+lo)/2
                if volume(mid) < 25000*(len(heights)+1):
                    lo = mid
                else:
                    hi = mid
            heights.append(z+(h-z)*(lo+hi)/2)
        total = volume(1)
    assert len(heights) == 9 and heights[-1] < PROFILE[CUTS[0]][1]
    return heights


def enamel():
    x, y, w, h = CHARTS[0]
    rows = PROFILE[:CUTS[0]+1]
    arc = wheel.distances(rows)
    level = y+h*arc/arc[-1]
    v = np.arange(h)[:, None]+.5+y
    r = np.interp(v, level, [a for a, _ in rows])
    z = np.interp(v, level, [b for _, b in rows])
    u = (np.arange(1024)[None, :]+.5-x)/w
    along = (u-.5)*tau*r
    # Compensate the linear UV interpolation on the two tapered triangles.
    s = u*SIDES % 1
    i = np.searchsorted(level, v)-1
    t = (v-level[i])/(level[i+1]-level[i])
    dr = np.diff([a for a, _ in rows])[i]
    along += tau/SIDES*dr*(np.minimum(s, t)-s*t)
    # Capsule ends and a blank oval in millimetres on the outside only.
    dy = np.min(abs(z-np.array(scale_heights())), axis=1, keepdims=True)
    line = np.hypot(np.maximum(abs(along+5.25)-5.1, 0), dy) - .76
    oval = (np.hypot((along-16)/11.6, (z-49.5)/7.7)-1)*8.5
    marks = np.zeros((1024, 1024, 2), np.float32)
    marks[y:y+h] = np.clip(.5-np.stack([line, oval], axis=-1)*3.8, 0, 1)
    return marks[..., 0], marks[..., 1]


def optical_depth(roll_weight=1.):
    # More glass in the heavy foot and the fire-rounded roll than in the wall.
    weight = np.full((1024, 1024), .65, np.float32)
    for (x, y, w, h), (a, b) in zip(CHARTS, pairwise((0, *CUTS, len(PROFILE)-1))):
        row = PROFILE[a:b+1]
        arc = wheel.distances(row)
        z = np.interp(np.arange(-8, h+8)+.5, h*arc/arc[-1], [p[1] for p in row])
        foot = .65*np.clip((11-z)/7, 0, 1)
        roll = np.clip((z-136.6)/4, 0, 1)
        weight[y-8:y+h+8, x-8:x+w+8] = (foot+roll_weight*roll)[:, None]
    return weight


def surface():
    line, oval = enamel()
    y, x = np.mgrid[:1024, :1024].astype(np.float32)
    grain = np.random.default_rng(179).standard_normal(line.shape, dtype=np.float32)
    # Soft draw striae in the clear wall, satin frit on the writing patch.
    flow = np.sin(.137*x+.56*np.sin(.027*y)) + .45*np.sin(.33*x+.016*y)
    colour = (.995+.004*flow)[..., None] * (.674, .868, .963)
    colour -= optical_depth()[..., None]*(.31, .22, .14)
    # Longer absorption path through the solid sole and its rounded return.
    colour *= 1-.62*optical_depth(roll_weight=0)[..., None]
    colour += line[..., None] * ((.006, .056, .48)-colour)
    white = (.97+.016*grain)[..., None] * (1, .985, .95)
    colour += oval[..., None] * (white-colour)
    height = .012*flow + .115*line + (.073+.012*grain)*oval
    roughness = .057+.007*flow + .22*line + (.462+.032*grain)*oval
    return mat_relief("Drawn glass and kiln-fired enamel", colour, height, roughness)


def vessel(n, mat):
    # Keep the internal area and hence every indicated volume at the coarser LOD.
    correction = sqrt(section_factor(SIDES)/section_factor(n))
    profile = [(r*correction if i >= 18 else r, z) for i, (r, z) in enumerate(PROFILE)]
    obj = wheel.throw("Flask", profile, n, mat, cuts=CUTS)
    for point in obj.data.uv_layers["Clay"].data:
        u, v = point.uv
        if v < .23:
            center = .25 if u < .5 else .75
            point.uv = ((650 if u < .5 else 900)/1024 + (u-center)*.98,
                        114/1024 + (v-.115)*.98)
        else:
            k = int(3*u)
            x, y, w, h = CHARTS[k]
            t = (u-k/3-.015625)/(1/3-.03125)
            point.uv = ((x+w*t)/1024, (y+h*(v-.245)/.74)/1024)
    return obj


def layout_uv0(objects):
    wheel.layout_uv0(objects)
    mesh = objects[0].data
    # Lock the UV diagonal and split normals before baking and both exports.
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.triangulate(bm, faces=list(bm.faces), quad_method="FIXED")
    for edge in bm.edges:
        edge.smooth = True
    for face in bm.faces:
        face.smooth = True
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()
    normals = []
    for vert in mesh.vertices:
        x, y, z = vert.co * 1000
        radius = sqrt(x*x+y*y)
        if radius < .01:
            normals.append((0, 0, -1 if z < 1 else 1))
        else:
            _, _, angle = min(WALL, key=lambda p: (radius-p[0])**2 + (z-p[1])**2)
            a = angle*pi/180
            normals.append((x*cos(a)/radius, y*cos(a)/radius, sin(a)))
    mesh.normals_split_custom_set_from_vertices(normals)


def finish_glass(mat):
    # The common baker writes RGB. Restore coverage on its shared albedo so
    # both LODs have a single continuous surface with opaque decoration.
    mat.name = "M_erlenmeyer-flask_GlassPBR"
    nodes = mat.node_tree
    bsdf = next(n for n in nodes.nodes if n.type == "BSDF_PRINCIPLED")
    base = bsdf.inputs["Base Color"].links[0].from_node
    path = bpy.path.abspath(base.image.filepath)
    ink = sum(enamel())
    rgba = Image.open(path).convert("RGB")
    # FBX uses coverage alone. Two wall interfaces precede the contents, four the background.
    wall = 36
    glass = wall+(207-wall)*optical_depth()
    alpha = glass+(255-glass)*ink
    rgba.putalpha(Image.fromarray(np.rint(alpha[::-1]).astype(np.uint8)))
    rgba.save(path, optimize=True)
    base.image.reload()
    base.image.alpha_mode = "STRAIGHT"
    bsdf.inputs["Alpha"].default_value = wall/255  # FBX scalar opacity for readers without texture links.
    nodes.links.new(base.outputs["Alpha"], bsdf.inputs["Alpha"])
    mat.surface_render_method = "BLENDED"
    bsdf.inputs["IOR"].default_value = 1.47
    bsdf.inputs["Coat Weight"].default_value = .55
    bsdf.inputs["Coat Roughness"].default_value = .038
    # Pack the transmission mask for native refraction and glTF transmission.
    img = bpy.data.images.new("Flask transmission", width=1024, height=1024, alpha=False)
    img.colorspace_settings.name = "Non-Color"
    pixels = np.ones((1024, 1024, 4), np.float32)
    pixels[..., :3] = (.96*(1-ink))[..., None]
    img.pixels.foreach_set(pixels.ravel())
    img.update()
    img.pack()
    trans = nodes.nodes.new("ShaderNodeTexImage")
    trans.image = img
    nodes.links.new(base.inputs["Vector"].links[0].from_socket, trans.inputs["Vector"])
    nodes.links.new(trans.outputs["Color"], bsdf.inputs["Transmission Weight"])


def build():
    return {"objects": [vessel(SIDES, surface())]}


def layout_lod1_uv0(objects):
    obj, = objects
    mat = obj.data.materials[0]
    finish_glass(mat)
    reduced = vessel(24, mat)
    obj.modifiers.clear()
    obj.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    # Convex sleeves meet flush at the shoulder and under the rolled lip.
    shoulder, bead = (16.12, 91.2), (15.42, 137.65)
    pieces = [
        ("Body", [(35.1, 0), (38.6, .6), (41.15, 2.36), (43.06, 5.5), (43.06, 9.72), shoulder]),
        ("Neck", [shoulder, bead]),
        ("Mouth", [bead, (17.06, 139.15), (17.06, 142.8), (16, 144)]),
    ]
    return [make_lathe(name, [(.001*r/cos(pi/20), .001*z) for r, z in band],
                       segments=20, close_bottom=True, close_top=True, col=col)
            for name, band in pieces]
