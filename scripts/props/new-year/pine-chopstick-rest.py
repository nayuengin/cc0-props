"""Glazed chopstick bridge, in millimetres. The painted face looks down -Y."""
from math import cos, sin

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object

PROP_META = {
    "id": "pine-chopstick-rest", "category": "new-year", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "松の絵の白磁箸置き", "name_en": "Pine Motif Porcelain Chopstick Rest",
    "tags": ["正月", "お正月", "箸置き", "松", "白磁", "藍", "和食器", "祝い箸", "食卓", "新年",
             "new year", "chopstick rest", "hashioki", "pine", "porcelain", "tableware", "japanese"],
    "description_ja": "お正月の食卓に添える、幅5.4cmの白磁の箸置きです。藍色の縁取りの内側に松を描き、箸を受ける中央をゆるくくぼませました。",
    "description_en": "A white porcelain chopstick rest for the New Year table. An indigo border frames a painted pine on the front. The 5.4 cm bridge dips gently in the middle to cradle the chopsticks.",
    "collider_mode": "compound", "studio_backdrop": (.275, .305, .314),
    "closeup_targets": [
        ("Rounded foot at ground", (-.012, -.0107, .001), (-.006, -.046, .006)),
        ("Underglaze pine", (.0002, -.0101, .007), (.001, -.091, .009)),
        ("Saddle and shoulder", (.011, 0, .016), (.041, -.039, .053)),
        ("Returning blue edge", (-.022, .0098, .006), (-.020, .042, .012)),
    ],
    "cross_sections": [("Concave seat", "Y", .0001), ("Glazed shoulder", "X", .017)],
}
SIZE = PROP_META["tex_res"]

# Distance from the centre, height of the saddle, and lift at the edge of the foot.
STATIONS = [(0, 15.6, 0), (3.9, 15.69, 0), (7.7, 15.97, 0), (11, 16.50, 0),
            (14, 17.16, 0), (16.8, 17.78, 0), (18.7, 18, 0), (20, 17.94, 0),
            (21.2, 17.59, 0), (22.3, 16.86, 0), (23.35, 15.49, 0), (24.38, 13.38, 0),
            (25.3, 10.68, 0), (26.05, 7.76, .04), (26.58, 5.08, .22),
            (26.89, 3.35, .55), (27, 1.98, .99)]


def column(x):
    # Allot more texels to the rapidly turning ends.
    return 512 + 13*x + np.sign(x)*2.55*max(abs(x)-22, 0)**2


def section(h, lift, low):
    # Depth, height and V (pixels) from the underside to the centre of the seat.
    # The glaze flows over the rolled edge and returns to the centre on the back.
    w = 11 - lift*.72
    lip = min(1.20, .24*(h-lift))
    front = [(0, lift, 15), (-.855*w, lift, 119), (-.936*w, lift+.083*lip, 132),
             (-.985*w, lift+.38*lip, 147)]
    for radius, t, roll in [(1, 0, 0), (.991, .23, 0), (.960, .52, 0), (.91, .74, 0),
                            (.86, .865, 1), (.802, .936, 4), (.744, .976, 8), (.675, .996, 15)]:
        z = lift+lip + t*(h-lip-lift)
        front.append((-w*radius, z, 168+11.85*z+roll))
    front.extend([(-.50*w, h, 426), (-.24*w, h, 468), (0, h, 512)])
    if low:
        front = [front[i] for i in (0, 1, 3, 4, 6, 7, 9, 10, 11, 12, 14)]
    return front + [(-y, z, SIZE-v) for y, z, v in front[-2:0:-1]]


def geometry(low=False):
    rows = [s for i, s in enumerate(STATIONS) if not low or i not in (1, 3, 5, 7, 9)]
    rows = [(-x, h, lift) for x, h, lift in rows[:0:-1]] + rows
    xyz, faces, charts = [], [], []
    for index, (x, h, lift) in enumerate(rows):
        curve = section(h, lift, low)
        n = len(curve)
        vs = [v for y, z, v in curve] + [SIZE-curve[0][2]]
        start = len(xyz)
        xyz.extend((x, y, z) for y, z, v in curve)
        if index:
            for i in range(n):
                a, b = start+i, start+(i+1) % n
                faces.append((a-n, b-n, b, a))
                charts.append(((prev_u, prev_v[i]), (prev_u, prev_v[i+1]),
                               (column(x), vs[i+1]), (column(x), vs[i])))
        prev_u, prev_v = column(x), vs
    for end in (0, 1):
        start = end*(len(rows)-1)*n
        centre = len(xyz)
        xyz.append((xyz[start][0], 0, 1.5))
        for i in range(n):
            f = (start+i, start+(i+1) % n, centre)
            faces.append(f)
            charts.append([(43 + end*938 + (xyz[j][2]-1.5)*29, 512+29*xyz[j][1]) for j in f])
    return xyz, faces, charts


def hulls():
    # A single convex hull would bridge the hollow where the chopsticks sit.
    for sign in (-1, 0, 1):
        if sign:
            outline = [(10*sign, 0), (25.7*sign, 0), (27*sign, 1.85),
                       (25.3*sign, 10.68), (22.3*sign, 16.86), (18.7*sign, 18), (10*sign, 16.2)]
        else:
            outline = [(-10, 0), (10, 0), (10, 15.6), (-10, 15.6)]
        yield [(x, side*(10.5-.17*z), z) for x, z in outline for side in (-1, 1)]


def pine(rgb, x, z):
    """Ochre branches and three fans of green needles under the glaze."""
    def stroke(a, b, width, end, colour):
        dx, dz = b[0]-a[0], b[1]-a[1]
        t = np.clip(((x-a[0])*dx + (z-a[1])*dz)/(dx*dx+dz*dz), 0, 1)
        d = np.hypot(x-a[0]-t*dx, z-a[1]-t*dz)
        alpha = np.clip(.5 + 11*(width+t*(end-width)-d), 0, 1)
        rgb[:] += alpha[..., None]*(colour-rgb)

    bark = (.135, .052, .013)
    for path in [
        [(-6, -.6, .98), (-4.7, 1.88, .87), (-2.8, 3.39, .60), (-.7, 4.05, .53),
         (.6, 5.99, .36), (3.30, 7.15, .26), (3.0, 8.98, .15)],
        [(-3.0, 3.31, .35), (-5.49, 4.65, .29), (-7.50, 4.6, .20), (-9.69, 5.37, .14)],
        [(-2.46, 3.45, .34), (1.07, 3.12, .32), (4.08, 3.58, .245),
         (6.73, 3.08, .21), (10.93, 4.42, .12)],
        [(1.91, 6.52, .18), (1.29, 7.56, .13), (1.02, 8.67, .08)],
    ]:
        for a, b in zip(path, path[1:]):
            stroke(a, b, a[2], b[2], bark)
            stroke((a[0]-.09, a[1]+.12), (b[0]-.08, b[1]+.10), a[2]*.53, b[2]*.40,
                   (.295, .126, .028))
    for cx, base, scale in ((-9.48, 5.62, 1.04), (10.5, 4.74, .97), (3.16, 9.14, .94)):
        stroke((cx, base-.43), (cx, base+.68*scale), .155, .10, bark)
        for side in (-1, 1):
            joint = cx+side*2.28*scale
            stroke((cx, base-.43), (joint, base-.47), .14, .112, bark)
            stroke((joint, base-.47), (cx+side*5.46*scale, base+.58*scale), .11, .08, bark)
            stroke((joint, base-.47), (cx+side*1.33*scale, base+.70), .1, .06, bark)
        for j in (-2, 2, -1, 1, 0):
            tilt = -.37*j
            r = scale*(1.82-.24*abs(j))
            ox, oz = cx+2.97*j*scale, base+scale*(1.97-.61*abs(j))
            dx, dz = x-ox, z-oz
            tx, tz = dx*cos(tilt)+dz*sin(tilt), -dx*sin(tilt)+dz*cos(tilt)
            d = np.hypot(tx*.81, tz)/r
            cover = np.clip(.50 + 14*(1-d), 0, 1)
            light = np.clip(.6+.34*tz/r-.39*d**4, 0, 1)
            fill = np.array((.039, .118, .029)) + light[..., None]*np.array((.104, .196, .028))
            rgb[:] += cover[..., None]*(fill-rgb)
            for t in (-.95, -.55, -.14, .3, .74):
                ax = ox+r*.78*sin(tilt)
                az = oz-r*.78*cos(tilt)
                bx = ox+r*(1.01*sin(t)*cos(tilt) - .69*cos(t)*sin(tilt))
                bz = oz+r*(1.01*sin(t)*sin(tilt) + .69*cos(t)*cos(tilt))
                stroke((ax, az), (bx, bz), .09, .045, (.026, .096, .014))


def painting():
    v, u = np.mgrid[:SIZE, :SIZE].astype(np.float32)+.5
    xs = [-x for x, h, lift in STATIONS[:0:-1]] + [x for x, h, lift in STATIONS]
    x = np.interp(u, [column(p) for p in xs], xs).astype(np.float32)
    z = (np.minimum(v, SIZE-v)-168)/11.85
    rng = np.random.default_rng(107)
    grain = rng.random(u.shape, dtype=np.float32)-.5
    rgb = (1+.017*grain[..., None])*np.array((.86, .845, .796), np.float32)
    # A broad cobalt line starts and finishes with rounded brush tips at the foot.
    across, up = abs(x)/25.37, np.maximum(z-1.65, 0)/11.97
    slope = np.hypot(2.65*across**1.65/25.37, 2.25*up**1.25/11.97)
    d = abs(across**2.65+up**2.25-1)/np.maximum(.03, slope)
    d = np.hypot(d, np.minimum(z-1.65, 0))
    d += .026*np.sin(z*5.6+x*.91)+.02*grain
    line = np.clip(.5+8*(.436-d), 0, 1)*(abs(u-512)<417)
    cobalt = (.80+.49*np.clip(d/.46, 0, 1))[..., None]*np.array((.031, .087, .258))
    rgb += line[..., None]*(cobalt-rgb)
    area = np.s_[138:344, 266:758]
    pine(rgb[area], x[area], z[area])
    rough = .205+.022*grain+.02*line
    dy, dx = np.gradient(.008*grain + .012*line)
    return np.dstack((rgb, np.zeros_like(u))), np.dstack((.5-dx, .5-dy, np.ones_like(u), rough))


def material():
    mat = bpy.data.materials.new("Porcelain with underglaze pine")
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
        image = bpy.data.images.new("Pine bridge " + channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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
    return new_mesh_object("Pine bridge", bm, mat, auto_smooth_deg=57, weighted_normal=False)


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
