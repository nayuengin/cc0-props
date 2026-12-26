"""A flat Japanese kite, face on -Y. All frame and paper dimensions in mm."""
from math import cos, hypot, pi, sin

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object

PROP_META = {
    "id": "new-year-kite", "category": "new-year", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "富士と日の丸の角凧", "name_en": "Mount Fuji New Year Kite",
    "tags": ["正月", "お正月", "凧", "角凧", "和凧", "凧揚げ", "富士山", "日の丸", "和紙", "竹ひご",
             "new year", "kite", "japanese kite", "mount fuji", "sun", "bamboo", "washi"],
    "description_ja": "雪をかぶった富士山と日の丸を描いた、幅41cmの和凧です。裏からは竹ひごの骨組みと綴じ紐が見えます。お正月の玄関や床の間に立て掛けて飾れます。",
    "description_en": "A 41 cm wide Japanese kite with a red sun rising behind snowcapped Mount Fuji. Turn it over to see the tied bamboo frame. Lean it against a wall for a New Year display.",
    "collider_mode": "compound", "ao_samples": 512, "studio_backdrop": (.265, .29, .307),
    "closeup_targets": [
        ("Foot of the centre spar", (0, .001, .012), (.051, .084, .009)),
        ("Cotton binding at corner", (.19, .006, .519), (.045, .075, .024)),
        ("Lapped bamboo braces", (0, .003, .2675), (.046, .108, .019)),
        ("Snow and red sun", (.021, -.007, .238), (.009, -.298, .034)),
    ],
    "cross_sections": [("Centre binding", "X", .00017), ("Bamboo foot", "Z", .01626)],
}
SIZE = PROP_META["tex_res"]
POSTS = (-190, 0, 190)
RAILS = (16, 178, 345, 519)


def geometry(low=False):
    xyz, faces, charts = [], [], []

    def point(x, y, z):
        xyz.append((x, y, z))
        return len(xyz)-1

    def face(indices, coords):
        faces.append(indices)
        charts.append(coords)

    def rim(w, h, b):
        return [(-w+b, -h), (w-b, -h), (w, -h+b), (w, h-b),
                (w-b, h), (-w+b, h), (-w, h-b), (-w, -h+b)]

    # Use projected UVs over the turned edge, giving the four narrow returns
    # their own texels. The broad, perfectly flat faces keep separate normals.
    levels = [(0, -8.45, 0), (.31, -8.16, .87), (.31, -7.46, 2.1), (0, -7.17, 2.98)]
    if low:
        levels = [levels[0], levels[-1]]
    for k, (extra, y, border) in enumerate(levels):
        a = rim(194.69+extra, 254.69+extra, 2+extra*.6)
        ring = [point(x, y, z+267.5) for x, z in a]
        uv = [(258+1.25*x, 331+1.25*z) for x, z in rim(194.69+border, 254.69+border, 2+border*.6)]
        if k:
            for i in range(8):
                j = (i+1) % 8
                face((prev[i], prev[j], ring[j], ring[i]), (before[i], before[j], uv[j], uv[i]))
        if k in (0, len(levels)-1):
            centre = point(0, y, 267.5)
            u = 258 if k == 0 else 766
            for i in range(8):
                j = (i+1) % 8
                face((ring[i], ring[j], centre), [(u+1.25*x, 331+1.25*z) for x, z in (a[i], a[j], (0, 0))])
        prev, before = ring, uv

    def timber(number, start, end, width, levels):
        # The Y coordinate of each face is set independently along the spar.
        sx, sz = start
        dx, dz = end[0]-sx, end[1]-sz
        length = hypot(dx, dz)
        if low:
            levels = [(t, f, b, 0) for t, f, b, cut in levels if t in (0, 1, .476, .524)]
        v = 675+39*number
        for k, (t, front, rear, cut) in enumerate(levels):
            x, z, y = sx+dx*t, sz+dz*t, (front+rear)/2
            w, h = width/2-cut, (rear-front)/2-cut
            if low:
                outline = [(-w, -h), (w, -h), (w, h), (-w, h)]
                along = (0, 7, 12, 19, 24)
            else:
                outline = rim(w, h, min(.85, h*.52))
                along = (0, 6, 7, 11, 12, 18, 19, 23, 24)
            ring = [point(x+dz*r/length, y+depth, z-dx*r/length) for r, depth in outline]
            n = len(ring)
            u = 13+588*t
            for i in range(n):
                j = (i+1) % n
                if k:
                    p, q = v+along[i], v+along[i+1]
                    face((prev[i], prev[j], ring[j], ring[i]), ((pu, p), (pu, q), (u, q), (u, p)))
            if k in (0, len(levels)-1):
                cap = point(x, y, z)
                centre_u = 625 if k == 0 else 658
                for i in range(n):
                    j = (i+1) % n
                    face((ring[i], ring[j], cap), [(centre_u+2*r, v+12+2*d)
                                                  for r, d in (outline[i], outline[j], (0, 0))])
            prev, pu = ring, u

    for i, x in enumerate(POSTS):
        rows = [(0, -7.37, -2.25, .53), (.002, -7.37, -2.25, 0),
                (.998, -7.37, -2.25, 0), (1, -7.37, -2.25, .53)]
        timber(i, (x, 0), (x, 535), 8, rows)
    for i, z in enumerate(RAILS):
        rows = [(0, 2.25, 7.37, .53), (.0026, 2.25, 7.37, 0),
                (.9974, 2.25, 7.37, 0), (1, 2.25, 7.37, .53)]
        timber(3+i, (-205, z), (205, z), 8, rows)
    for k, x in enumerate(POSTS[::2]):
        # Full-depth ends seat between post and rail. Reduce each brace on
        # opposite sides at the halving joint, leaving the rails uninterrupted.
        middle = (-2.33, .045) if k == 0 else (-.045, 2.33)
        rows = [(0, -2.37, 2.37, .38), (.006, -2.37, 2.37, 0),
                (.476, *middle, 0), (.524, *middle, 0),
                (.994, -2.37, 2.37, 0), (1, -2.37, 2.37, .38)]
        timber(7+k, (x, 16), (-x, 519), 6.5, rows)

    def spacer(index, x, z):
        # At the eight crossings without a diagonal, seat a short bamboo peg
        # inside both members so that the binding can bear on a solid centre.
        v = 675+index*39
        n = 4 if low else 6
        profile = [(2.53*cos(i*2*pi/n), 2.53*sin(i*2*pi/n)) for i in range(n)]
        for side in (-1, 1):
            ring = [point(x+r, 3.25*side, z+h) for r, h in profile]
            centre = point(x, 3.25*side, z)
            for i in range(n):
                j = (i+1) % n
                face((ring[i], ring[j], centre), [(756+16*side+2.5*r, v+12+2.5*h)
                                                  for r, h in (profile[i], profile[j], (0, 0))])
                if side > 0:
                    a, b = 683+34*i/n, 683+34*(i+1)/n
                    face((prev[i], prev[j], ring[j], ring[i]), ((a, v), (b, v), (b, v+22), (a, v+22)))
            prev = ring

    def binding(index, x, z, handed, hidden):
        # A woven band passes diagonally round both spars. Keep the three
        # interior bindings under the paper instead of piercing the picture.
        front = -7.25 if hidden else -8.29
        back = 2.21 if index == 12 else 7.26
        thick = .81 if hidden else 1.99
        u, v = 813+70*(index % 3), 676+65*(index//3)
        # t, depth on the inside and outside of the turn. A thicker section
        # opposite the paper forms the tied end of the band.
        path = [(-7.45, front, -8.45, front-thick), (7.45, front, 8.45, front-thick),
                (9.37, front+2, 11.33, front+1), (9.37, back-2, 11.33, back-1),
                (7.45, back, 8.45, back+1.97), (2.84, back, 3.19, back+3.02),
                (-2.84, back, -3.19, back+3.02), (-7.45, back, -8.45, back+1.97),
                (-9.37, back-2, -11.33, back-1), (-9.37, front+2, -11.33, front+1)]
        if low:
            path = [path[i] for i in (0, 1, 2, 3, 4, 7, 8, 9)]
            for i in (4, 5):
                path[i] = (*path[i][:3], back+3.02)
        rows = []
        for ti, yi, to, yo in path:
            row = []
            for t, y, w in [(ti, yi, -1.71), (to, yo, -1.71), (to, yo, 1.71), (ti, yi, 1.71)]:
                if index == 12:
                    row.append(point(x+t, y, z+w))
                else:
                    row.append(point(x+(t-w)*2**-.5, y, z+handed*(t+w)*2**-.5))
            rows.append(row)
        for j, a in enumerate(rows):
            b = rows[(j+1) % len(rows)]
            us, ue = u+51*j/len(rows), u+51*(j+1)/len(rows)
            for i in range(4):
                k = (i+1) % 4
                vs, ve = v+10*i, v+10*(i+1)
                face((a[i], a[k], b[k], b[i]), ((us, vs), (us, ve), (ue, ve), (ue, vs)))

    index = 0
    for i, z in enumerate(RAILS):
        for j, x in enumerate(POSTS):
            if i in (1, 2) or j == 1:
                spacer(index, x, z)
                index += 1
            slope = 1 if (z < 267.5) == (x > 0) else -1
            binding(i*3+j, x, z, slope, j == 1 and i in (1, 2))
    binding(12, 0, 267.5, -1, True)
    return xyz, faces, charts


def hulls():
    yield [(x, y, z) for x in (-195, 195) for y in (-8.45, 7.37) for z in (12.5, 522.5)]
    for x in POSTS:
        yield [(x+dx, y, z) for dx in (-4, 4) for y in (-7.37, -2.25) for z in (0, 535)]
    for z in RAILS:
        yield [(x, y, z+dz) for x in (-205, 205) for y in (2.25, 7.37) for dz in (-4, 4)]


def painting():
    v, u = np.mgrid[:SIZE, :SIZE].astype(np.float32)+.5
    rng = np.random.default_rng(1102)
    grain = rng.random(u.shape, dtype=np.float32)-.5
    # Long pale threads of hand-laid paper in a softly mottled pulp.
    fibre = np.zeros_like(u)
    for angle in (.023, .31, .73, 1.39, 1.62, 2.69):
        seed = rng.random(u.shape, dtype=np.float32) > .998
        for i in range(-8, 9):
            fibre += (.075-.006*abs(i))*np.roll(seed, (round(i*sin(angle)), round(i*cos(angle))), (0, 1))
    grain += .64*fibre
    mottle = .28*np.sin(u*.224+np.sin(v*.127)*1.93) + .36*np.sin(v*.27+np.cos(u*.16))
    paper = (1+.064*grain+.025*mottle)[..., None]*np.array([.91, .781, .573], np.float32)
    height = .035*grain + .012*mottle
    rough = .757+.054*grain
    front = np.s_[:663, :512]
    x, z = (u[front]-258)/1.25, (v[front]-331)/1.25+267.5
    noise = grain[front]+.38*mottle[front]
    rgb = paper[front]

    def ink(mask, colour, strength):
        cover = np.clip(.5+1.2*mask, 0, 1)
        rgb[:] += cover[..., None]*(np.asarray(colour)*(1+strength*noise[..., None])-rgb)
        height[front] += .015*cover
        rough[front] -= .048*cover

    # Uneven ink edges, a hairline of exposed paper and a flat snowy peak.
    sun = 157.5-np.hypot(x-1, z-316)+.37*noise
    ink(sun+1.25, (.69, .342, .068), .18)
    ink(sun, (.569, .031, .018), .16)
    slope = np.interp(x, [-197, -118, -44, -36, 34, 44, 116, 197],
                      [108, 177, 255, 258, 258, 255, 173, 112])
    path = [(-151, 141), (-60, 194), (-80, 141), (-26, 193), (-4, 130), (16, 192),
            (78, 150), (58, 191), (148, 142), (58, 270), (-58, 270), (-151, 141)]
    snowy = np.zeros_like(z, dtype=bool)
    dist = np.full_like(z, 1e4)
    for (ax, az), (bx, bz) in zip(path, path[1:]):
        dx, dz = bx-ax, bz-az
        t = np.clip(((x-ax)*dx+(z-az)*dz)/(dx*dx+dz*dz), 0, 1)
        dist = np.minimum(dist, np.hypot(x-ax-t*dx, z-az-t*dz))
        if dz:
            snowy ^= ((z > az) != (z > bz)) & (x < ax+(z-az)*dx/dz)
    snow = np.where(snowy, dist, -dist)
    edge = slope-z+.6*noise
    ink(edge+3.8, (.972, .848, .654), .04)
    navy = np.array((.013, .024, .058)) + np.clip((175-z)/160, 0, 1)[..., None]*np.array((.018, .021, .025))
    ink(edge+.8, navy, .235)
    ink(np.minimum(edge-3.2, snow+.41*noise), (.981, .889, .702), .069)
    # A slim double keyline follows the fold of the outer sheet.
    margin = np.maximum(abs(x)-186, abs(z-267.5)-246)
    ink(.69-abs(margin), (.667, .336, .083), .12)
    ink(.39-abs(margin-3.4), (.754, .497, .166), .12)
    height[front] += .053*np.exp(-.48*(margin-5)**2)
    # Fine grain runs along each split cane, with end grain on the cuts.
    timber = (v >= 663) & (u < 800)
    thread = v + .36*np.sin(.036*u+.086*v)
    strand = np.sin(2.3*thread)+.48*np.sin(1.73*thread+.1)
    end = (u > 607) & ((u < 677) | (u > 723))
    band = .922+.081*strand+.12*grain+.040*np.cos(.063*u)
    paper[timber] = (band*np.where(end, 1.17, 1))[timber, None]*np.array((.705, .405, .123))
    height[timber] = (.033*strand+.039*grain)[timber]
    rough[timber] = (.477+.075*grain)[timber]
    cord = (v >= 663) & (u >= 800)
    wrap = .5+.5*np.cos(2*pi*(v-676)/5+.14*np.sin(.61*u))
    paper[cord] = (.818+.162*wrap+.111*grain)[cord, None]*np.array((.974, .828, .566))
    height[cord] = (.168*wrap+.043*grain)[cord]
    np.clip(paper, 0, 1, out=paper)
    dy, dx = np.gradient(height)
    return np.dstack((paper, np.zeros_like(u))), np.dstack((.5-dx, .5-dy, np.ones_like(u), rough))


def material():
    mat = bpy.data.materials.new("Washi, split bamboo and cotton")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    normal = nt.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "UVMap"
    nt.links.new(normal.outputs[0], bsdf.inputs["Normal"])
    for pixels, channel, target in zip(painting(), ("Metallic", "Roughness"),
                                       (bsdf.inputs["Base Color"], normal.inputs["Color"])):
        image = bpy.data.images.new("Fuji kite " + channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
        image.colorspace_settings.name = "Non-Color"
        image.alpha_mode = "CHANNEL_PACKED"
        image.pixels.foreach_set(pixels.astype(np.float32).ravel())
        image.update()
        tex = nt.nodes.new("ShaderNodeTexImage")
        tex.image = image
        nt.links.new(uv.outputs["UV"], tex.inputs["Vector"])
        nt.links.new(tex.outputs["Color"], target)
        nt.links.new(tex.outputs["Alpha"], bsdf.inputs[channel])
    return mat


def form(mat, low=False):
    xyz, faces, charts = geometry(low)
    bm = bmesh.new()
    uv = bm.loops.layers.float_vector.new("print_layout")
    verts = [bm.verts.new(tuple(.001*x for x in p)) for p in xyz]
    for face, coords in zip(faces, charts, strict=True):
        row = {verts[i]: xy for i, xy in zip(face, coords, strict=True)}
        for loop in bm.faces.new(list(row)).loops:
            loop[uv] = (*row[loop.vert], 0)
    obj = new_mesh_object("Fuji kite", bm, mat, auto_smooth_deg=32, weighted_normal=False)
    # Keep both the print and the long flat bamboo faces planar.
    for f in obj.data.polygons:
        if max(map(abs, f.normal)) > .999999:
            f.use_smooth = False
    return obj


def build():
    return {"objects": [form(material())]}


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    chart = mesh.attributes["print_layout"]
    for layer in mesh.uv_layers:
        for entry, point in zip(layer.data, chart.data, strict=True):
            u, v, _ = point.vector
            entry.uv = u/SIZE, v/SIZE
    mesh.attributes.remove(chart)
    mesh.update()


def layout_lod1_uv0(lod1_objs):
    obj = lod1_objs[0]
    low = form(obj.data.materials[0], low=True)
    for layer in obj.data.uv_layers:
        low.data.uv_layers.new(name=layer.name)
    low.data.uv_layers["UVMap"].active_render = True
    obj.modifiers.clear()
    obj.data = low.data
    bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(lod1_objs)


def build_colliders(col):
    result = []
    for k, cloud in enumerate(hulls(), 1):
        bm = bmesh.new()
        for p in cloud:
            bm.verts.new(tuple(x*.001 for x in p))
        bmesh.ops.convex_hull(bm, input=bm.verts[:])
        loose = [v for v in bm.verts if not v.link_faces]
        if loose:
            bmesh.ops.delete(bm, geom=loose, context="VERTS")
        result.append(new_mesh_object(f"UCX_{PROP_META['id']}_{k:02d}", bm, col=col,
                                      auto_smooth_deg=10, weighted_normal=False))
    return result
