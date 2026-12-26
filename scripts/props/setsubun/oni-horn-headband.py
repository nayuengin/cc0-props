"""Setsubun hairband with a pair of sewn felt horns. Front is -Y, dimensions in mm."""
from math import asin, cos, degrees, pi, radians, sin

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object

PROP_META = {
    "id": "oni-horn-headband", "category": "setsubun", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "鬼の角のカチューシャ", "name_en": "Oni Horn Headband",
    "tags": ["節分", "鬼", "鬼の角", "カチューシャ", "髪飾り", "豆まき", "虎柄", "フェルト", "仮装",
             "setsubun", "oni", "horns", "headband", "tiger stripes", "felt", "costume", "hair accessory"],
    "description_ja": "黄色と黒の虎柄の角を2本あしらった、節分用のカチューシャです。幅は15.8cm、黒い帯の両端の間隔は10cm。豆まきの鬼役にどうぞ。",
    "description_en": "Two yellow felt horns with black tiger stripes curve out from a fabric headband. This Setsubun costume piece is 15.8 cm wide with a 10 cm gap between the ends.",
    "collider_mode": "compound", "ao_samples": 512,
    "closeup_targets": [
        ("Sewn base", (.049, -.012, .106), (.052, -.09, .011)),
        ("Felt tip", (-.07, .001, .145), (-.032, .074, .028)),
        ("Inner curve", (.003, .002, .118), (.03, -.104, -.068)),
        ("Rounded end", (.057, 0, .007), (.034, -.069, -.024)),
    ],
    "cross_sections": [("Band and horns", "Y", 0), ("Horn base", "X", .049), ("Ends", "Z", .008)],
}
SIZE = PROP_META["tex_res"]
# A 158 mm outer span, thinning down to a 100 mm opening at the bevel.
END = 180-degrees(asin(50/70.5))
RISE = -.95*77.5*cos(radians(END))
PROFILE = ((1, 0), (.855, .612), (.514, .927), (0, 1), (-.514, .927), (-.855, .612), (-1, 0))
# Distance along the root normal, tangential offset and two radii.
HORN = ((78.7, -.74, 23.35, 19.24), (81.4, -1.45, 22.83, 19.95),
        (91, -4.14, 19.74, 17.94), (103, -7.76, 15.74, 14.56),
        (115, -11.3, 11.56, 10.68), (125, -14.13, 7.15, 6.63),
        (130, -15.66, 5.08, 4.61), (132.5, -16.36, 3.05, 2.85))


def width(t):
    return 10.6+13.4*cos(radians(min(t, 132)*90/132))**1.38


def arc(t, r, y):
    a = radians(t)
    return r*sin(a), y, RISE+.95*r*cos(a)


def horn(s, h, u, y):
    a = radians(40)
    return s*(h*sin(a)+u*cos(a)), y, RISE+.95*(h*cos(a)-u*sin(a))


def hulls():
    # Convex sectors follow the open band instead of bridging the ear gap.
    for s in (-1, 1):
        for a, b in ((0, 45), (45, 90), (90, END)):
            cloud = []
            for t in (a, b):
                inside = 69-5*max(0, cos(radians(t)))**2
                for y in (-.81*width(t), .81*width(t)):
                    cloud.extend((arc(s*t, 70.5 if t == END else inside, y),
                                  arc(s*t, 77.5 if t == END else 79, y)))
            t = (a+b)/2
            cloud.extend(arc(s*t, 79, y*width(t)) for y in (-1, 1))
            yield cloud
        root = [horn(s, 74.7, 22*cos(i*pi/3), 19.5*sin(i*pi/3)) for i in range(6)]
        tip = [horn(s, 130, -15.66+5*cos(i*pi/2), 4.6*sin(i*pi/2)) for i in range(4)]
        yield root+tip+[horn(s, 133.75, -16.74, 0)]


def geometry(low=False):
    xyz, faces, charts = [], [], []

    def vert(p):
        xyz.append(p)
        return len(xyz)-1

    def face(f, uv, reverse=False):
        faces.append(f[::-1] if reverse else f)
        charts.append(uv[::-1] if reverse else uv)

    # A single continuous shell. Leave a 6 by 4 patch open on each shoulder.
    angles = [0, 5.5, 11, 16.5, 22, 28, 34, 40, 46, 52, 58, 63, 69, 74, 80, 85,
              90, 95.5, 101, 106.5, 112, 117.5, 123, 127.5, 132, 133.4, END]
    if low:
        angles = [t for i, t in enumerate(angles) if i % 2 == 0 or 22 < t < 58 or t > 132]
    angles = [-t for t in angles[:0:-1]]+angles
    belt = {}
    for a in angles:
        t = abs(a)
        for j in range(-6, 6):
            if 22 < t < 58 and abs(j) < 2:
                continue
            x, y = PROFILE[abs(j)]
            thick = 5+2.5*max(0, cos(radians(t)))**2
            bevel = .70 if t == END else .924 if t == 133.4 else 1
            b = t
            if 22 <= t <= 58 and abs(j) <= 4:
                # Round the corners of the sockets where the felt joins the satin.
                b = 40+(t-40)*(1, .936, .771, .796, .895)[abs(j)]
                y *= 1-(0, .382, .076, 0, 0)[abs(j)]*(abs(t-40)/18)**3
            p = arc(b if a >= 0 else -b, 79-thick+thick*x*bevel,
                    width(b)*y*bevel*(1 if j >= 0 else -1))
            belt[a, j] = vert(p)
        belt[a, 6] = belt[a, -6]

    def strip(a, j):
        return 512+498*a/END, 158+j*(14+10*width(abs(a))/24)

    for a, b in zip(angles, angles[1:]):
        for j in range(-6, 6):
            if 22 < abs((a+b)/2) < 58 and -2 <= j < 2:
                continue
            corners = [(a, j), (b, j), (b, j+1), (a, j+1)]
            face([belt[k] for k in corners], [strip(*k) for k in corners])

    # Start the UV seam at the back of each horn. Keep the top and the two
    # flat band ends on separate islands in the space beside the tapered strips.
    root = ([(k, 2) for k in range(0, -4, -1)]+[(-3, j) for j in (1, 0, -1)]+
            [(k, -2) for k in range(-3, 4)]+[(3, j) for j in (-1, 0, 1)]+[(3, 2), (2, 2), (1, 2)])
    for s, base in ((-1, 344), (1, 684)):
        end = vert(arc(s*END, 74, 0))
        for j in range(-6, 6):
            uv = [(934, base+250)]
            for k in (j, j+1):
                x, y = PROFILE[abs(k)]
                uv.append((934+24*x, base+250+54*y*(1 if k >= 0 else -1)))
            face([end, belt[s*END, j], belt[s*END, j+1]], uv, s > 0)

        def wrap(i, h):
            scale = 1-.86*(h-74)/58.5
            return 512+958*(i/20-.5)*scale, base+5.28*(h-74)

        prev = [belt[s*(40+6*k), j] for k, j in root]
        uv = [wrap(i, 74) for i in range(21)]
        phi = [radians(90+180*k+t) for k in range(2)
               for t in (0, 16, 31, 48, 69, 90, 111, 132, 149, 164)]
        for k, (h, u, rx, ry) in enumerate(HORN):
            if low and k in (1, 3, 5):
                continue
            ring = [vert(horn(s, h, u+rx*cos(p), ry*sin(p))) for p in phi]
            next_uv = [wrap(i, h) for i in range(21)]
            for i in range(20):
                j = (i+1) % 20
                face([prev[i], prev[j], ring[j], ring[i]],
                     [uv[i], uv[i+1], next_uv[i+1], next_uv[i]], s < 0)
            uv, prev = next_uv, ring

        apex = vert(horn(s, 133.75, -16.74, 0))
        tip = [(90+22*cos(p), base+250+22*sin(p)) for p in phi]
        for i in range(20):
            j = (i+1) % 20
            face([apex, prev[i], prev[j]], [(90, base+250), tip[i], tip[j]], s < 0)
    return xyz, faces, charts


def flat(poly, chart):
    u, v, _ = chart[poly.loop_start].vector
    return u > 900 and (530 < v < 660 or 870 < v < 1000)


def painting():
    v, u = np.mgrid[:SIZE, :SIZE].astype(np.float32)+.5
    grain = np.random.default_rng(1203).random(u.shape, dtype=np.float32)-.5
    # Woven black satin on the band, cut across the grain on the end panels.
    weave = np.sin(1.64*u+.81*v)*np.sin(1.35*v-.72*u)
    twill = .5+.5*np.sin(.476*u-.66*v+.58*weave)
    tint = .917+.233*twill+.197*weave+.384*grain
    rgb = tint[..., None]*np.array((.015, .014, .020), np.float32)
    rough = .511+.063*weave+.117*grain
    height = .036*weave+.061*grain+.027*twill

    # The trapezoid tapers linearly, so the stripe phase matches at the back
    # seam even on the low mesh. The tip disk has no polar colour distortion.
    for base, phase in ((344, -.38), (684, .71)):
        dy = v-base
        area = (dy >= -20) & (dy < 320) & ~((u > 859) & (dy > 161))
        cap = (u < 157) & (dy > 211)
        level = np.clip(dy/(5.28*58.5), 0, 1)
        turn = (u-512)/(958*(1-.86*level))
        seam = np.clip((abs(turn)-.48)/.016, 0, 1)
        angle = 1.5*pi+2*pi*(turn+(.5*np.sign(turn)-turn)*seam)
        nap = np.sin(.294*v+.91*np.sin(.31*u))*np.cos(.213*u+.4*np.sin(.253*v))
        lint = .95+.397*grain+.075*nap+.073*level
        fur = lint[..., None]*np.array((.979, .498, .029), np.float32)
        h = level-.056*np.cos(angle)-.009*np.sin(3*angle+phase)-.005*np.sin(5*angle+1.3)
        lower = abs(h-.322)-(.067+.009*np.sin(4*angle+phase))
        upper = abs(h-.631)-(.068+.012*np.cos(3*angle+phase))
        fuzz = (.42*nap+.73*grain)*(1-seam)+seam*.47*np.sin(1.73*dy)
        stripe = np.clip(.48-174*np.minimum(lower, upper)+fuzz, 0, 1)
        stripe[cap] = 0
        ink = lint[..., None]*np.array((.021, .013, .011), np.float32)
        rgb[area] = (fur+(ink-fur)*stripe[..., None])[area]
        rough[area] = (.786+.153*grain+.024*nap-.041*stripe)[area]
        height[area] = (.104*grain+.026*nap+.042*stripe)[area]
    dy, dx = np.gradient(height)
    return np.dstack((rgb.clip(0, 1), np.zeros_like(u))), np.dstack((.5-dx, .5-dy, np.ones_like(u), rough))


def material():
    mat = bpy.data.materials.new("Woven satin and striped felt")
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
        image = bpy.data.images.new("Tiger horn headband " + channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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
    uv = bm.loops.layers.float_vector.new("headband_layout")
    verts = [bm.verts.new(tuple(.001*x for x in p)) for p in xyz]
    for face, coords in zip(faces, charts, strict=True):
        row = {verts[i]: xy for i, xy in zip(face, coords, strict=True)}
        for loop in bm.faces.new(list(row)).loops:
            loop[uv] = (*row[loop.vert], 0)
    return new_mesh_object("Tiger horn headband", bm, mat, auto_smooth_deg=82, weighted_normal=False)


def build():
    bpy.context.scene.render.bake.margin_type = "EXTEND"
    return {"objects": [form(material())]}


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    chart = mesh.attributes["headband_layout"]
    for layer in mesh.uv_layers:
        for entry, point in zip(layer.data, chart.data, strict=True):
            u, v, _ = point.vector
            entry.uv = u/SIZE, v/SIZE
    # Split flat and curved faces before asking Blender for the corner normals.
    for poly in mesh.polygons:
        poly.use_smooth = not flat(poly, chart.data)
    mesh.attributes.remove(chart)
    mesh.update()
    normals = [c.vector.copy() for c in mesh.corner_normals]
    for poly in mesh.polygons:
        if not poly.use_smooth:
            for i in poly.loop_indices:
                normals[i] = poly.normal.copy()
    mesh.normals_split_custom_set(normals)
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
