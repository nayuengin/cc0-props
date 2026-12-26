"""Five pendants on a twisted rice-straw cord. Front -Y. Dimensions in mm."""
from math import atan, cos, pi, sin

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object

PROP_META = {
    "id": "setsubun-garland", "category": "setsubun", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "節分の吊るし飾り", "name_en": "Setsubun Garland",
    "tags": ["節分", "吊るし飾り", "赤鬼", "青鬼", "大豆", "紙垂", "藁縄", "壁飾り", "魔除け",
             "setsubun", "garland", "oni", "soybean pod", "shide", "rice straw", "wall hanging"],
    "description_ja": "赤鬼と青鬼の間に大豆のさやを吊るし、両脇に白い紙垂を添えた節分飾りです。幅42cm。藁縄の両端に壁掛け用の輪が付いています。",
    "description_en": "A 42 cm Setsubun garland with a soybean pod between a red oni and a blue oni. Folded paper streamers flank the pair. The straw rope has a hanging loop at each end.",
    "collider_mode": "compound", "wall_mounted": True, "ao_samples": 512,
    "studio_backdrop": (.102, .145, .164),
    "closeup_targets": [
        ("Red oni", (-.077, 0, .062), (.032, -.098, .019)),
        ("Blue oni", (.077, 0, .061), (-.038, -.103, -.018)),
        ("Hanging loop", (.194, 0, .189), (-.036, -.065, .016)),
        ("Collar and cord", (0, 0, .125), (.041, -.064, -.009)),
        ("Paper folds", (-.164, 0, .085), (-.074, -.095, .026)),
    ],
    "cross_sections": [("Binding", "X", -.077), ("Loop", "Z", .194), ("Pod", "Z", .061)],
}
SIZE = PROP_META["tex_res"]
# The same perimeter gives both plaques their ears, horns and cheeks.
HALF = [(6, 93), (12, 90), (21, 102), (23.6, 100), (24, 86), (29, 84), (31, 80), (30.8, 75),
        (33, 69), (31.9, 65), (36, 60), (36.5, 52), (35, 46), (31.8, 44), (32.8, 35),
        (29, 29), (23, 25), (15, 24)]
# Left and right ends of each paper fold in elevation, then its offset in depth.
FOLDS = [(138, 128, 159, 136, 0), (153, 107, 182, 107, -2.2), (138, 91, 167, 91, 1.8),
         (163, 70, 192, 70, -1.93), (145, 54, 174, 54, 1.9), (172, 20, 194, 34, 0)]
# Height, lateral bend and width at the three bean chambers and their narrow waists.
POD = [(0, -12, 1.5), (4, -10, 4.5), (9, -8, 9.6), (19, -5, 12.8),
       (26, -2, 13.3), (33, 1, 11.4), (44, 4, 15.5), (51, 5, 16.5),
       (60, 6, 15.1), (66, 6, 12.9), (75, 6, 14.8), (82, 5, 14.2),
       (91, 4, 11), (99, 2, 6.1), (104, 1, 3.9), (115, 0, 2.85)]


def bow(x):
    return 129+48*(x/196)**2


def geometry(low=False):
    xyz, faces, charts, planar = [], [], [], []

    def vert(p):
        xyz.append(p)
        return len(xyz)-1

    def face(f, uv, flat=False):
        faces.append(f)
        charts.append(uv)
        planar.append(flat)

    def bridge(a, b, u, v, flat=False):
        for i in range(len(a)):
            j = (i+1) % len(a)
            face([a[i], a[j], b[j], b[i]], [u[i], u[i+1], v[i+1], v[i]], flat)

    def cap(row, uv, flat=True):
        for j in range(1, len(row)-1):
            face([row[0], row[j], row[j+1]], [uv[0], uv[j], uv[j+1]], flat)

    def disk(row, cx, cy, r):
        cap(row, [(cx+r*cos(i*2*pi/len(row)), cy+r*sin(i*2*pi/len(row))) for i in range(len(row))])

    # Three plies twist in the same direction as the relief in the rope chart.
    n = 6 if low else 8
    steps = 22 if low else 30
    for j in range(steps+1):
        f = j/steps
        x = (2*f-1)*196
        slope = atan(96*x/196**2)
        row = []
        for i in range(n):
            a = 2*pi*i/n-pi
            r = 9.35+.61*cos(3*a+32*pi*f)
            row.append(vert((x-r*sin(a)*sin(slope), -r*cos(a), bow(x)+r*sin(a)*cos(slope))))
        u = [(16+936*f, 16+138*i/n) for i in range(n+1)]
        if j:
            bridge(prev, row, pu, u)
        else:
            disk(row, 985, 36, 17)
        prev, pu = row, u
    disk(row, 985, 113, 17)

    # Two closed teardrop loops. Their lower bends pass through the end bindings.
    for col, s in enumerate((-1, 1)):
        n = 6
        for j in range(13):
            t = 2*pi*j/12-pi/2
            q = min(0, sin(t))
            rx = 10.2*(1-.37*q*q)
            dx = -rx*sin(t)-7.548*q*cos(t)**2
            dz = 17.1*cos(t)
            d = (dx*dx+dz*dz)**.5
            row = []
            if j == 12:
                row = first
            else:
                for i in range(n):
                    a = 2*pi*i/n
                    r = 3.8*cos(a)
                    row.append(vert((s*(196+rx*cos(t)+r*dz/d), 3.8*sin(a), 194.1+17.1*sin(t)-r*dx/d)))
            u = [(16+269*col+j*254/12, 171+61*i/n) for i in range(n+1)]
            if j:
                bridge(prev, row, pu, u)
            else:
                first = row
            prev, pu = row, u

    # The edges of each binding tuck under the rope. The centre is wide enough
    # for the cord to be captured even on the sloping parts.
    n = 6 if low else 8
    for col, x in enumerate((-193, -150, -77, 0, 77, 150, 193)):
        a = atan(96*x/196**2)
        w = 6.8 if abs(x) == 193 else 3.68
        x0 = 565+65*col
        for j, (h, r) in enumerate(((-1, 7.38), (-.7, 11.67), (.7, 11.67), (1, 7.38))):
            row = [vert((x+h*w*cos(a)-r*sin(t)*sin(a), -r*cos(t), bow(x)+h*w*sin(a)+r*sin(t)*cos(a)))
                   for t in (2*pi*i/n-pi for i in range(n))]
            u = [(x0+(h+1)*18, 172+119*i/n) for i in range(n+1)]
            if j:
                bridge(prev, row, pu, u)
            else:
                disk(row, x0+2, 317, 10)
            prev, pu = row, u
        disk(row, x0+34, 317, 10)

    n = 4 if low else 5
    for col, x in enumerate((-150, -77, 0, 77, 150)):
        z = {0: 113.2, 77: 90.5, 150: 130.8}[abs(x)]
        left = 16+103*col
        # Turn the reduced square cord flat against both paper faces.
        phase = pi/4 if low and abs(x) == 150 else 0
        for j, (h, r) in enumerate(((z, 1.05 if abs(x) == 150 else 2.19), (bow(x)-8, 2.45))):
            row = [vert((x+r*cos(t), r*sin(t), h)) for t in (phase+2*pi*i/n for i in range(n))]
            u = [(left+84*j, 247+34*i/n) for i in range(n+1)]
            if not j:
                disk(row, left+20, 302, 8)
            else:
                bridge(prev, row, pu, u)
                disk(row, left+63, 302, 8)
            prev, pu = row, u

    for col, s in enumerate((-1, 1)):
        outline = HALF+[(-x, z) for x, z in reversed(HALF)]
        for j in range(2):
            row = [vert((77*s+x, 5.8*(j-.5), z)) for x, z in outline]
            center = vert((77*s, 5.8*(j-.5), 57))
            x0 = 118+500*col+250*j
            u = [(x0+2.65*x, 350+2.65*(z-24)) for x, z in outline]
            for i in range(len(row)):
                face([center, row[i-1], row[i]], [(x0, 437.45), u[i-1], u[i]], True)
            side = [(22+500*col+456*i/len(row), 580+j*16) for i in range(len(row)+1)]
            if j:
                bridge(prev, row, pu, side, True)
            prev, pu = row, side

        # The folds are physical ridges. Keep both planes and every narrow
        # edge on distinct charts so paper cannot inherit the ink on the oni.
        rim = []
        for j in range(2):
            left, right = [], []
            x0 = 102+404*col+202*j
            for i, (xl, zl, xr, zr, y) in enumerate(FOLDS):
                row = [vert((x*s, y+2.5*(j-.5), z)) for x, z in ((xl, zl), (xr, zr))]
                left.append(row[0])
                right.append(row[1])
                u = [(x0+2.46*(x-166), 635+2.46*(z-20)) for x, z in ((xl, zl), (xr, zr))]
                if i:
                    face(prev+row[::-1], pu+u[::-1], True)
                prev, pu = row, u
            rim.append(left+right[::-1])
        sides = [[(24+406*col+354*k/12, 998+j*10) for k in range(13)] for j in range(2)]
        bridge(*rim, *sides, True)

    n = 8 if low else 10
    for z, x, r in POD:
        if low and z in (9, 44, 82):
            continue
        row = [vert((x+r*sin(t), -r*.862*cos(t), z)) for t in (2*pi*i/n-pi for i in range(n))]
        u = [(810+198*i/n, 629+352*z/115) for i in range(n+1)]
        if z:
            bridge(prev, row, pu, u)
        else:
            disk(row, 834, 1000, 7)
        prev, pu = row, u
    disk(row, 903, 1000, 7)
    return xyz, faces, charts, planar


def hulls():
    for s in (-1, 1):
        for a, b in ((0, 100), (100, 197)):
            pts = [(x*s, y, bow(x)+z) for x in (a, b) for y in (-9, 9) for z in (-10, 9)]
            if b == 197:
                pts.extend([(x*s, y, 215) for x in (190, 204) for y in (-3, 3)])
            yield pts
        yield [(77*s+x, y, z) for x in (-32, 32) for y in (-2.9, 2.9) for z in (25, 96)]
        yield [(x*s, y, z) for x, z in ((138, 128), (159, 136), (194, 34), (172, 20), (143, 70))
               for y in (-2.6, 2.6)]
    yield [(x+r*sin(t), .85*r*cos(t), z) for z, x, r in POD if z in (0, 19, 51, 82, 115)
           for t in (i*pi/2 for i in range(4))]


def painting():
    v, u = np.mgrid[:SIZE, :SIZE].astype(np.float32)+.5
    grain = np.random.default_rng(1303).random(u.shape, dtype=np.float32)-.5
    wash = np.sin(.245*v+.86*np.cos(.37*u))*np.cos(.15*u+.82*np.sin(.31*v))
    rough = .648+.064*grain

    # The large rope, the two loops, narrow cords and bindings have their own lay.
    lay = 16*(u-16)/936+3*(v-16)/138-1.5
    small = (v >= 163) & (u < 552)
    loop = small & (v < 239)
    tie = (v >= 163) & ~small
    lay[loop] = (5*((u-9) % 269-7)/254+2*(v-171)/61)[loop]
    lay[small & ~loop] = (3*((u-7) % 103-9)/84+2*(v-247)/34)[small & ~loop]
    lay[tie] = (2.75*((u-551) % 65-14)/36+(v-172)/119)[tie]
    twist = 2*pi*lay
    ridge = np.cos(twist+.066*wash)
    line = np.clip((-.53-ridge)*2.15, 0, 1)
    fiber = np.sin(7*twist+.13*wash+.067*u)+.73*np.sin(13*twist+.028*v+.47*wash)
    value = .797+.137*ridge+.133*grain-.312*line+.111*fiber+.045*wash
    rgb = value[..., None]*np.array((.838, .465, .124), np.float32)
    relief = .46*ridge-.175*line+.049*grain+.037*fiber

    # The front plaques carry the brushwork. Both backs and all edges are plain.
    oni = (v >= 338) & (v < 612)
    front = oni & ((u % 500) < 238) & (v < 569)
    x = abs((u % 500)-118)/2.65
    z = (v-350)/2.65+24
    t = .891+.15*grain+.048*wash
    red = np.array((.694, .075, .016), np.float32)
    blue = np.array((.038, .053, .124), np.float32)
    pigment = np.where((u < 500)[..., None], red, blue)*t[..., None]
    white = np.zeros_like(u)

    def stroke(d):
        np.maximum(white, np.clip(.5-2.62*d, 0, 1), out=white)

    def line_segment(a, b, radius):
        dx, dz = b[0]-a[0], b[1]-a[1]
        f = np.clip(((x-a[0])*dx+(z-a[1])*dz)/(dx*dx+dz*dz), 0, 1)
        stroke(np.hypot(x-a[0]-f*dx, z-a[1]-f*dz)-radius)

    # Banded horns, brows and eyes.
    for k in range(3):
        line_segment((15.2+k*2, 90+3.42*k), (22.1-.28*k, 87.8+3.76*k), .92)
    line_segment((5.2, 71.6), (21.2, 77.4), 1.92)
    eye = np.hypot((x-14.2)/8.17, (z-63.9-(x-14.2)*.251)/5.3)-1
    stroke(np.maximum(eye*5, 3.72-np.hypot(x-12.5, z-65)))
    stroke(np.hypot(x-11.12, z-66.26)-1.16)
    # The two upturned nostrils meet at the bridge.
    arc = np.hypot(x-6.9, z-52.4)-5.48
    stroke(np.maximum(abs(arc)-.94, z-52.7-.8*(x-6.9)))
    line_segment((0, 51), (2.8, 49.04), 1.06)
    # A crooked grin with curved fangs.
    mouth = abs(z-(40.7-.016*x*x))-2.7+.042*x
    stroke(np.maximum(mouth, x-17.8))
    fang = np.hypot(x-14.2, z-39.87)-4.32
    stroke(np.maximum(abs(fang)-1.74, 15.7-x-.4*(z-40)))
    line_segment((13, 39.1), (11.5, 35.4), .95)

    mask = white*front
    tint = np.array((.995, .924, .779), np.float32)
    rgb[oni] = pigment[oni]+(tint-pigment[oni])*mask[oni, None]
    relief[oni] = (.064*grain+.047*wash+.199*mask)[oni]
    rough[oni] = (.712+.048*grain-.086*mask)[oni]

    paper = (v >= 612) & (u < 796)
    crease = np.zeros_like(u)
    for _, h, _, _, _ in FOLDS[1:-1]:
        d = v-635-2.46*(h-20)
        crease += .13*np.exp(-abs(d)/2.8)
    crease[v > 980] = 0
    rgb[paper] = (.944-.077*grain+.026*wash-crease)[paper, None]*np.array((.994, .936, .841))
    rough[paper] = (.776+.062*grain)[paper]
    relief[paper] = (.039*grain-.69*crease)[paper]

    pod = (v >= 612) & ~paper
    angle = 2*pi*(u-810)/198-pi
    suture = np.exp(-(np.cos(angle+.053*np.sin(.057*v))/.079)**2)
    spot = np.clip(1.12*grain+.27*wash+.52*np.sin(v*.32)*np.cos(.44*u)-.76, 0, 1)
    yellow = .783+.213*grain+.072*wash+.079*np.sin(.09*v+.092*wash)-1.15*spot-.25*suture
    rgb[pod] = yellow[pod, None]*np.array((.947, .574, .157))
    relief[pod] = (.079*grain+.021*wash+.193*suture-.134*spot)[pod]
    dy, dx = np.gradient(relief)
    norm = np.sqrt(1+4*(dx*dx+dy*dy))
    normal = np.dstack((.5-dx/norm, .5-dy/norm, .5+.5/norm, rough))
    return np.dstack((rgb.clip(0, 1), np.zeros_like(u))), normal


def material():
    mat = bpy.data.materials.new("Rice straw, paper and soy")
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
        image = bpy.data.images.new("Setsubun garland " + channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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
    xyz, faces, charts, planar = geometry(low)
    bm = bmesh.new()
    uv = bm.loops.layers.float_vector.new("garland_layout")
    verts = [bm.verts.new(tuple(.001*x for x in p)) for p in xyz]
    for face, coords, flat in zip(faces, charts, planar, strict=True):
        row = {verts[i]: xy for i, xy in zip(face, coords, strict=True)}
        for loop in bm.faces.new(list(row)).loops:
            loop[uv] = (*row[loop.vert], int(flat))
    return new_mesh_object("Setsubun garland", bm, mat, auto_smooth_deg=71, weighted_normal=False)


def build():
    bpy.context.scene.render.bake.margin_type = "EXTEND"
    return {"objects": [form(material())]}


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    chart = mesh.attributes["garland_layout"]
    for layer in mesh.uv_layers:
        for entry, point in zip(layer.data, chart.data, strict=True):
            u, v, _ = point.vector
            entry.uv = u/SIZE, v/SIZE
    # Split flat and curved faces before asking Blender for the corner normals.
    for poly in mesh.polygons:
        poly.use_smooth = chart.data[poly.loop_start].vector.z < .5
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
