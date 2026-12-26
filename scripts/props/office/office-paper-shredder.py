"""Tapered desktop paper shredder with a continuous feed path into the bin."""
from math import cos, dist, hypot, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object

PROP_META = {
    "id": "office-paper-shredder", "category": "office", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "卓上シュレッダー", "name_en": "Desktop Paper Shredder",
    "tags": ["オフィス", "事務所", "卓上", "シュレッダー", "細断機", "書類", "事務機器", "黒",
             "office", "desktop", "paper", "shredder", "document", "equipment"],
    "description_ja": "角を丸めた黒い卓上シュレッダーです。上部の傾斜に沿って銀縁の投入口があり、くず入れの正面には細長い確認窓が付いています。",
    "description_en": "A black desktop paper shredder with a silver-rimmed feed slot on the sloping front and a narrow fill-level window in the bin.",
    "collider_mode": "boxes", "ao_samples": 640, "studio_backdrop": (.423, .398, .364),
    "closeup_targets": [
        ("Inlet", (-.078, -.063, .228), (-.06, -.095, .102)),
        ("Window", (.005, -.079, .091), (.047, -.124, .033)),
        ("Joint", (.135, -.075, .162), (.096, -.093, .022)),
        ("Foot", (-.124, -.048, .005), (-.038, -.078, -.04)),
    ],
    "cross_sections": [("Paper path", "X", .002), ("Container", "Y", -.053)],
}
SIZE = PROP_META["tex_res"]


def shredder(low=False):
    points, faces, uv = [], [], []
    flat = set()
    steps = 2 if low else 4

    def add(p):
        points.append(p)
        return len(points)-1

    def patch(f, coords, planar=False):
        if planar:
            flat.add(frozenset(f))
        faces.append(f)
        uv.append([(u/SIZE, v/SIZE) for u, v in coords])

    def rect(cx, cy, w, h, r, depth, n=steps):
        row = []
        for k, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
            for j in range(n+1):
                t = pi+.5*pi*(k+j/n)
                x, y = cx+sx*(w-r)+r*cos(t), cy+sy*(h-r)+r*sin(t)
                row.append(add((x, y, depth)))
        return row

    def plane(x, y, scale, axis=2, cx=0, cy=0, reverse=False, planar=True):
        def project(i):
            a, b, z = points[i]
            if axis == 1:
                b = z
            return x+scale*(a-cx), y+scale*(cy-b if reverse else b-cy)

        def draw(f):
            if reverse:
                f = f[::-1]
            patch(f, [project(i) for i in f], planar)
        return draw

    def plate(a, b, draw):
        for i in range(len(a)):
            draw((a[i-1], a[i], b[i], b[i-1]))

    def cap(row, p, draw):
        centre = add(p)
        for j in range(len(row)):
            draw((row[j-1], row[j], centre))

    def bridge(a, b, draw, axis=2):
        # Stitch the two perimeters from their closest pair. Select the
        # shortest diagonals among paths whose triangles all face outward.
        def xy(i):
            x, y, z = points[i]
            return (x, z) if axis == 1 else (x, y)

        _, p, q = min((dist(xy(x), xy(y)), i, j) for i, x in enumerate(a) for j, y in enumerate(b))
        a, b = a[p:]+a[:p+1], b[q:]+b[:q+1]
        cost = {(0, 0): 0.}
        prev = {}
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                if (i, j) not in cost:
                    continue
                for u, v in ((i+1, j), (i, j+1)):
                    if u == len(a) or v == len(b):
                        continue
                    z = a[u] if u > i else b[v]
                    ax, ay = xy(x)
                    bx, by = xy(z)
                    cx, cy = xy(y)
                    score = cost[i, j]+dist(xy(a[u]), xy(b[v]))
                    if (bx-ax)*(cy-ay)-(by-ay)*(cx-ax) > 1e-6 and score < cost.get((u, v), float("inf")):
                        cost[u, v] = score
                        prev[u, v] = (i, j), (x, z, y)
        step = (len(a)-1, len(b)-1)
        while step != (0, 0):
            step, face = prev[step]
            draw(face)

    def band(a, b, x, width, v0, v1, guide=None, skip=(), flats=()):
        walk = list(range(len(a)))+[0]
        edges = list(zip(walk, walk[1:]))
        src = a if guide is None else guide
        length = [0.]
        for i, j in edges:
            length.append(length[-1]+dist(points[src[i]], points[src[j]]))
        for k, (i, j) in enumerate(edges):
            if i in skip:
                continue
            q, r = [x+width*d/length[-1] for d in length[k:k+2]]
            patch((a[i], a[j], b[j], b[i]), [(q, v0), (r, v0), (r, v1), (q, v1)], i in flats)


    # Taper the bin towards the rubber feet. A recessed rebate under
    # the overhanging head defines the break between the two mouldings.
    profile = [
        (151, 68, 14, 5, 12), (156.7, 73.1, 17, 6.8, 19), (159.3, 76, 19, 11, 25),
        (160, 77, 20, 17, 32), (167, 82, 23, 153, 184),
        (166.3, 81.6, 22.4, 156, 188), (164, 79, 20, 157.5, 192),
        (164, 79, 20, 160, 196), (168.1, 83, 24, 161, 201),
        (170, 85, 26, 166, 207), (169, 84, 25, 192, 233),
        (166, 82, 24, 206, 248), (163, 79, 23, 213, 256),
        (151, 48, 19, 242, 300), (144, 38, 17, 248, 312),
        (134, 30, 14, 250, 324),
    ]
    if low:
        profile = [profile[i] for i in (0, 2, 3, 4, 6, 7, 9, 10, 12, 13, 15)]
    front = steps+1
    straight = range(front, 4*(front+1), front+1)
    for j, (w, h, r, z, v) in enumerate(profile):
        row = rect(0, 0, w, h, r, z, front)
        if j == 0:
            base = row
        else:
            cut = z in (153, 242)
            band(prev, row, 12, 1000, level, v, base, (front,) if cut else (),
                 straight if z in (153, 160, 192, 242) else ())
            if cut:
                panel = [prev[front], prev[front+1], row[front+1], row[front]]
                if z == 153:
                    window = panel
                else:
                    slot = panel
        prev, level = row, v
    cap(row, (0, 0, 250), plane(780, 545, 1.46))

    # A countersunk perimeter and a raised metal surround follow the
    # slight taper of the bin, including the bottom of the window.
    centre = 85
    glass = plane(266, 654, 1.66, 1, 0, centre)
    edge = [(0, 0), (.91, -.64), (1.73, .76), (2.51, 1.19), (4.03, 1.19), (4.96, -.53)]
    for j, (inset, offset) in enumerate(edge[::2]+[edge[-1]] if low else edge):
        row = rect(0, centre, 12.5-inset, 56.5-inset, 11.73-inset, 0, front)
        for i in row:
            x, z, _ = points[i]
            points[i] = (x, -79.5-5*(z-centre)/136-offset, z)
        if j:
            plate(prev, row, glass)
        else:
            bridge(window, row, glass, 1)
        prev = row
    cap(row, (0, -79.5-offset, centre), glass)

    # Unfold the inclined paper guide in its own plane, not in XY.
    # Every bevel is concentric even where its height changes abruptly.
    c, s = 31/hypot(31, 29), 29/hypot(31, 29)

    def ramp(f):
        coords = [(512+3.44*points[i][0],
                   414+3.44*(c*(points[i][1]+63.5)+s*(points[i][2]-227.5))) for i in f]
        patch(f, coords, True)

    lip = [(120, 13, 12, 0), (119, 12, 11, -.81), (117.8, 10.8, 9.8, 1.42),
           (116.9, 9.9, 8.9, 1.95), (108.9, 4.9, 4.48, 1.95), (107.65, 3.65, 3.24, .21)]
    if low:
        lip.pop(2)
    for j, (w, h, r, rise) in enumerate(lip):
        row = rect(0, 0, w, h, r, 0, front)
        for i in row:
            x, y, _ = points[i]
            points[i] = (x, -63.5+c*y-s*rise, 227.5+s*y+c*rise)
        if j:
            plate(prev, row, ramp)
        else:
            bridge(slot, row, ramp, 1)
        prev = row
    # The opening leads into the hollow bin. The outlet is set inside
    # the inner front wall, clear of the window and its bezel.
    guide = row
    height = 947
    for y, h, z, v in ((-60.5, 3.52, 219, 956), (-53.7, 5.81, 155, 1012)):
        row = rect(0, y, 107.65, h, 3.12, z, front)
        band(prev, row, 638, 374, height, v, guide, flats=straight)
        prev, height = row, v
    inside = [(159, 74, 16, 155, 819), (152, 69, 14, 23, 921),
              (149, 66, 12, 17, 928), (144, 61, 10, 14, 935)]
    if low:
        inside.pop(2)
    for j, (w, h, r, z, v) in enumerate(inside):
        row = rect(0, 0, w, h, r, z)
        if not j:
            bridge(row, prev, plane(470, 914, .94, reverse=True))
            guide = row
        else:
            band(prev, row, 638, 374, level, v, guide, flats=range(steps, len(row), steps+1))
        prev, level = row, v
    cap(row, (0, 0, 14), plane(159, 914, .93))

    # Four moulded feet join individual recesses under the base.
    bottom = plane(780, 697, 1.38, reverse=True)
    pads = [add((x, y, 5)) for x, y in ((-139, -64), (0, -64), (139, -64), (139, 0),
                                         (139, 64), (0, 64), (-139, 64), (-139, 0))]
    bridge(base, pads, bottom)
    origin = add((0, 0, 5))
    n = 8 if low else 12
    for k, (x, y) in enumerate(((-123, -48), (123, -48), (123, 48), (-123, 48))):
        rubber = plane(60+64*k, 810, 1.56, 2, x, y, True)
        panel = [pads[k*2-1], pads[k*2], pads[k*2+1], origin]
        for j, (r, z) in enumerate(((14, 5), (12.7, 1.3), (11.02, 0))):
            circle = [add((x+r*cos(tau*i/n), y+r*sin(tau*i/n), z)) for i in range(n)]
            if j:
                plate(prev, circle, rubber)
            else:
                bridge(panel, circle, bottom)
            prev = circle
        cap(circle, (x, y, 0), rubber)
    return points, faces, uv, flat

def housing_maps():
    rng = np.random.default_rng(90182)
    v, u = np.indices((SIZE, SIZE), dtype=np.float32)+.5
    grain = rng.random(u.shape, dtype=np.float32)-.5
    fleck = grain+.62*np.roll(grain, 1, 0)+.53*np.roll(grain, 1, 1)
    colour = np.array((.057, .056, .059), np.float32)*(1+.08*fleck[..., None])
    metal = np.full_like(u, .021)
    rough = .449+.096*grain
    height = .116*grain+.03*fleck

    def finish(where, rgb, metallic, sheen, texture):
        colour[where] = np.array(rgb, np.float32)*(1+.071*fleck[where, None])
        metal[where] = metallic
        rough[where] = sheen+.082*grain[where]
        height[where] = texture*fleck[where]

    hood = ((v > 193) & (v < 495)) | ((u > 546) & (v > 494) & (v < 596))
    finish(hood, (.023, .023, .026), .034, .291, .057)
    seam = np.exp(-((v-194)/4.9)**2)
    colour *= 1-.73*seam[..., None]
    rough += .19*seam
    finish(v > 808, (.034, .033, .035), .024, .55, .083)
    finish((u > 630) & (v > 941), (.012, .012, .014), .284, .436, .06)
    finish((u > 25) & (u < 287) & (v > 781) & (v < 839), (.012, .013, .014), 0, .689, .146)

    def rim(x, y, w, h, r):
        a, b = abs(x)-w+r, abs(y)-h+r
        return np.hypot(np.maximum(a, 0), np.maximum(b, 0))+np.minimum(np.maximum(a, b), 0)-r

    # The two metal trims are brushed along their respective long axes.
    x, y = (u-512)/3.44, (v-414)/3.44
    bezel = rim(x, y, 119, 12, 11)
    slot = rim(x, y, 107.65, 3.65, 3.24)
    a, b = (u-266)/1.66, (v-654)/1.66
    edge = rim(a, b, 11.59, 55.59, 10.82)
    glass = rim(a, b, 7.54, 51.54, 6.77)
    steel = ((bezel < -.17) & (slot > .54)) | ((edge < .05) & (glass > -.24))
    scratch = np.where(v < 500, np.sin(2.33*v+.006*u)+.48*np.sin(1.21*v-.012*u),
                       np.cos(1.78*u+.016*v)+.47*np.cos(2.61*u-.007*v))
    brush = .048*grain+.039*scratch
    finish(steel, (.68, .658, .613), .836, .291, .025)
    colour[steel] *= 1+brush[steel, None]
    rough[steel] += .518*brush[steel]
    height[steel] += .021*scratch[steel]
    groove = np.exp(-((bezel-.22)/.59)**2)+np.exp(-((edge-.58)/.85)**2)
    colour *= 1-.81*groove[..., None]
    height -= .104*groove
    finish(slot < .61, (.012, .012, .014), .284, .436, .06)

    # A frosted, silver-grey fill gauge with three short graduations.
    pane = glass < .02
    finish(pane, (.348, .353, .358), .164, .261, .011)
    slope = .046*np.sin(.149*a+.036*b)-.28*np.exp(-(glass/1.18)**2)
    colour[pane] *= 1+slope[pane, None]
    ticks = (np.abs((b+12) % 24-12) < .52) & (abs(b) < 33) & (a < -2.6) & pane
    colour[ticks] *= .364

    dy, dx = np.gradient(height)
    normal = np.stack((-dx, -dy, np.ones_like(u)), axis=-1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    return np.dstack((colour, metal)), np.dstack((.5+.5*normal, rough))


def housing():
    mat = bpy.data.materials.new("Graphite ABS and brushed silver trim")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    normal = nt.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "UVMap"
    nt.links.new(normal.outputs[0], bsdf.inputs["Normal"])
    for pixels, channel, socket in zip(housing_maps(), ("Metallic", "Roughness"),
                                       (bsdf.inputs["Base Color"], normal.inputs["Color"])):
        image = bpy.data.images.new("Desktop shredder "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
        image.colorspace_settings.name = "Non-Color"
        image.alpha_mode = "CHANNEL_PACKED"
        image.pixels.foreach_set(pixels.ravel())
        image.update()
        tex = nt.nodes.new("ShaderNodeTexImage")
        tex.image = image
        nt.links.new(uv.outputs[0], tex.inputs["Vector"])
        nt.links.new(tex.outputs["Color"], socket)
        nt.links.new(tex.outputs["Alpha"], bsdf.inputs[channel])
    return mat


def model(mat, low=False):
    points, faces, _, _ = shredder(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Desktop shredder", bm, mat, auto_smooth_deg=48)
    apply_all_modifiers(obj)
    return obj


def build():
    boxes = [((0, 0, .08), (.324, .156, .15)),
             ((0, 0, .18), (.336, .168, .05)),
             ((0, 0, .2115), (.324, .156, .013)),
             ((0, 0, .2235), (.31, .138, .011)),
             ((0, 0, .2345), (.302, .108, .011)),
             ((0, 0, .245), (.28, .074, .01))]
    for x in (-.123, .123):
        for y in (-.048, .048):
            boxes.append(((x, y, .0025), (.022, .022, .005)))
    return {"objects": [model(housing())], "collider_boxes": boxes}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv, flat = shredder(low)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    charts = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    normals = [tuple(c.vector) for c in mesh.corner_normals]
    for f in mesh.polygons:
        chart = charts[frozenset(f.vertices)]
        planar = frozenset(f.vertices) in flat
        for loop, vertex in zip(f.loop_indices, f.vertices):
            if planar:
                normals[loop] = tuple(f.normal)
            for layer in mesh.uv_layers:
                layer.data[loop].uv = chart[vertex]
    mesh.normals_split_custom_set(normals)
    mesh.update()


def layout_lod1_uv0(lod1_objs):
    target = lod1_objs[0]
    reduced = model(target.data.materials[0], low=True)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, low=True)
