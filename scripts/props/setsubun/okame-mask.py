"""A pressed and painted Okame mask, facing -Y. All dimensions in mm."""
from math import cos, exp, pi, sin

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object

PROP_META = {
    "id": "okame-mask", "category": "setsubun", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "お多福のお面", "name_en": "Okame Mask",
    "tags": ["節分", "お多福", "おたふく", "おかめ", "お面", "張り子", "豆まき", "福の神", "縁起物", "壁飾り",
             "setsubun", "okame", "otafuku", "mask", "festival", "papier-mache", "good fortune"],
    "description_ja": "ふっくらした頬に紅をさし、中央で髪を分けたお多福のお面です。幅18.2cm。三日月形の目と左右の紐穴が開いています。豆まきの場に赤鬼のお面と並べて飾れます。",
    "description_en": "An 18.2 cm wide Japanese Okame mask with blushing cheeks, centre-parted hair, crescent eye openings and two cord holes. Pair it with a red oni for Setsubun.",
    "collider_mode": "compound", "wall_mounted": True, "ao_samples": 1024,
    "closeup_targets": [
        ("Rounded lips", (0, -.013, .054), (.031, -.084, .016)),
        ("Crescent eye", (.037, -.012, .105), (.057, -.104, .006)),
        ("Centre part", (0, .018, .183), (.038, -.122, .032)),
        ("Temple and lining", (-.079, .021, .106), (-.066, .105, -.015)),
    ],
    "cross_sections": [("Nose", "X", 0), ("Eye", "X", .037), ("Cord hole", "Z", .106)],
}
SIZE = PROP_META["tex_res"]


def depth(x, z):
    def pad(cx, cz, w, h):
        return exp(-((x-cx)/w)**2-((z-cz)/h)**2)

    radius = (x/91)**2.3+(abs(z-74)/(132 if z > 74 else 74))**2.3
    dome = 64*(1.115-radius)**.68-14.69
    cheeks = 20*pad(54, 65, 28, 29)-3.5*pad(37, 105, 23, 12)
    tip = exp(-((x/12)**2+((z-79)/10)**2)**1.5)
    nose = 9*pad(0, 94, 12, 23)+16.4*tip+9.3*pad(12, 77, 6, 6)
    mouth = (4.5*pad(0, 54, 20, 14)+4.9*pad(5, 56, 7, 4)
             +5.7*pad(0, 49, 9, 4)-2.6*pad(0, 52, 15, 2.3))
    chin = 13*pad(0, 23, 31, 16)
    hair = 4*pad(22, 184, 22, 19)+5*pad(77, 120, 12, 34)
    return dome+(cheeks+nose+mouth+chin+hair)*min(1, (1-radius)*4)


def triangulate(points):
    # Delaunay triangulation of the half-mask in front projection. Each
    # feature has a closed ring of landmarks, kept intact on both sides.
    pts = points+[(-5000, -5000), (5000, -5000), (0, 5000)]
    triangles = [(-3, -2, -1)]
    for i, (x, z) in enumerate(points):
        boundary = set()
        kept = []
        for a, b, c in triangles:
            ax, az = pts[a][0]-x, pts[a][1]-z
            bx, bz = pts[b][0]-x, pts[b][1]-z
            cx, cz = pts[c][0]-x, pts[c][1]-z
            det = ((ax*ax+az*az)*(bx*cz-cx*bz) + (bx*bx+bz*bz)*(cx*az-ax*cz)
                   + (cx*cx+cz*cz)*(ax*bz-bx*az))
            if det < 1e-7:
                kept.append((a, b, c))
                continue
            for p, q in ((a, b), (b, c), (c, a)):
                if (q, p) in boundary:
                    boundary.remove((q, p))
                else:
                    boundary.add((p, q))
        triangles = kept+[(a, b, i) for a, b in sorted(boundary)]
    return [tri for tri in triangles if min(tri) >= 0]


def geometry(low=False):
    xyz, faces, charts, landmarks = [], [], [], []

    def stamp(coords):
        start = len(landmarks)
        landmarks.extend(coords)
        return list(range(start, len(landmarks)))

    # Shift the equator down to the cheeks. Both halves share a centre seam.
    count = 16 if low else 24
    edge = []
    for i in range(count+1):
        a = pi*i/count
        r = .981*(sin(a)**2.3+abs(cos(a))**2.3)**(-1/2.3)
        edge.append((91*r*sin(a) if 0 < i < count else 0, 74-(132 if i > count//2 else 74)*r*cos(a)))
    rim = stamp(edge)
    eye = stamp([(15, 99), (17, 102.8), (21, 107.1), (26, 110.3),
                 (32, 112.1), (38, 112.4), (44, 111.6), (50, 109.3),
                 (55, 106.3), (59, 102.8), (62, 99), (61, 98), (55, 100.1),
                 (48, 101.8), (41, 102.8), (34, 102.9), (27, 102.1), (21, 100.5), (16, 98)])
    tie = stamp([(81+3.65*cos(pi*i/5), 106+3.8*sin(pi*i/5)) for i in range(10)])

    # The lower arc of each eye is supported along the rise of the cheek.
    rows = [
        (5, (0, 20)), (10, (0, 15, 32)), (16, (0, 22, 45)),
        (23, (0, 14, 30, 47, 59)), (30, (0, 16, 30, 49, 67)),
        (37, (0, 10, 20, 37, 54, 69)), (43, (0, 7, 16, 28, 45, 62, 75)),
        (47, (0, 6, 11, 18)), (50, (0, 5, 10, 25, 57, 77)),
        (52.8, (0, 5, 11, 19, 39)), (56, (0, 5, 10, 15, 28, 65)),
        (60, (0, 6, 12, 20, 46, 80)), (65, (0, 8, 16, 32, 56, 71)),
        (70, (0, 6, 12, 18, 41, 82)), (74, (0, 7, 15, 22, 60)),
        (78, (0, 5, 11, 16, 29, 47, 75)), (82, (0, 7, 13, 21, 57, 83)),
        (87, (0, 6, 12, 35, 67)), (92, (0, 10, 18, 51, 80)),
        (96, (23, 39, 59)), (98, (0, 8, 30, 49, 70)), (106, (0, 10, 66)),
        (111, (16, 60, 73)), (116, (0, 9, 23, 39, 53, 67, 80)),
        (123, (0, 15, 30, 46, 59, 73)), (131, (0, 20, 37, 54, 67, 79)),
        (141, (0, 13, 29, 44, 60, 72)), (151, (0, 19, 36, 51, 64, 72)),
        (161, (0, 13, 27, 43, 58, 65)), (170, (0, 19, 36, 49, 60)),
        (179, (0, 13, 28, 42, 50)), (187, (0, 18, 33, 43)),
        (194, (0, 12, 24, 32)), (200, (0, 15)),
    ]
    for z, xs in rows:
        if low and z in (5, 16, 30, 43, 50, 60, 70, 87, 111, 123, 141, 161, 179, 194):
            continue
        stamp([(x, z) for x in xs])
    triangles = triangulate(landmarks)

    def point(x, y, z):
        xyz.append((x, y, z))
        return len(xyz)-1

    def patch(face, uv):
        faces.append(face)
        charts.append(uv)

    def band(a, b, u, bottom, w, top):
        for i in range(len(a)):
            j = (i+1) % len(a)
            u0, u1 = u+w*i/len(a), u+w*(i+1)/len(a)
            patch((a[i], a[j], b[j], b[i]), [(u0, bottom), (u1, bottom), (u1, top), (u0, top)])

    def projected(face, back):
        u, scale = (839, 1.816) if back else (333, 3.49)
        patch(face, [(u+scale*xyz[p][0], 14+scale*xyz[p][2]) for p in face])

    perimeter = []
    for side in (-1, 1):
        front, back = [], []
        for i, (x, z) in enumerate(landmarks):
            if not x and side > 0:
                front.append(left[i])
                back.append(lining[i])
            else:
                d = depth(x, z)
                front.append(point(side*x, -d, z))
                # Drill the cord hole obliquely to meet the curved temple.
                bx = x-2.8 if i in tie else x
                back.append(point(side*bx, 7.7-depth(bx, z), z))
        if side < 0:
            left, lining = front, back
        for tri in triangles:
            if any(all(i in cut for i in tri) for cut in (eye, tie)):
                continue
            projected(tuple(back[i] for i in tri), True)
            projected(tuple(front[i] for i in tri), False)

        perimeter.extend((front[i], back[i]) for i in (rim[:-1] if side < 0 else rim[:0:-1]))
        u = 18 if side < 0 else 512
        for cut, offset in ((eye, 0), (tie, 88)):
            first, last = [front[i] for i in cut], [back[i] for i in cut]
            prev, v = first, 840+offset
            if not low:
                for t, stop in ((.2, 852), (.8, 892)):
                    loop = []
                    for p, q in zip(first, last):
                        x, y, z = (1-t)*np.array(xyz[p])+t*np.array(xyz[q])
                        x0, z0 = (81-2.8*t, 106) if cut is tie else (38, 106)
                        scale = .16 if cut is tie else .033
                        bx, bz = x+scale*(side*x0-x), z+scale*(z0-z)
                        if cut is eye:
                            y = 7.7*t-depth(abs(bx), bz)
                        loop.append(point(bx, y, bz))
                    band(prev, loop, u, v, 464, stop+offset)
                    prev, v = loop, stop+offset
            band(prev, last, u, v, 464, 904+offset)

    seam = [point(x/.981, 1.8, 74+(z-74)/.981) for x, _, z in (xyz[a] for a, _ in perimeter)]
    band([a for a, _ in perimeter], seam, 14, 757, 996, 786)
    band(seam, [b for _, b in perimeter], 14, 786, 996, 812)
    offset = -.5*(min(y for _, y, _ in xyz)+max(y for _, y, _ in xyz))
    return [(x, y+offset, z) for x, y, z in xyz], faces, charts


def hulls():
    yield [(s*x, y, z) for s in (-1, 1) for x, y, z in
           [(7, 39, 0), (35, 20, 11), (21, -9, 24), (27, -24, 50),
            (11, -39, 77), (39, -15, 100), (37, -5, 143),
            (33, 19, 185), (12, 40, 206)]]
    for s in (-1, 1):
        yield [(s*x, y, z) for x, y, z in
               [(31, 16, 9), (68, 34, 24), (91, 40, 74), (79, 39, 141),
                (43, 28, 183), (39, -18, 40), (52, -25, 65), (43, -3, 145)]]


def flat(mesh, poly, chart):
    v = chart[poly.loop_start].vector.y
    return (840 <= v <= 904 and max(abs(mesh.vertices[i].co.x) for i in poly.vertices) >= .059
            or 840 <= v <= 992 and abs(poly.normal.y) < 1e-6)


def painting():
    v, u = np.mgrid[:SIZE, :SIZE].astype(np.float32)+.5
    fleck = np.random.default_rng(1202).random(u.shape, dtype=np.float32)-.5
    fibre = (np.sin(.152*u+.87*np.sin(.144*v))*np.cos(.118*v+.61*np.cos(.105*u))
             +.37*np.sin(.356*v+.41*np.sin(.341*u)))
    tint = .987+.017*fibre+.057*fleck
    rgb = tint[..., None]*np.array((.964, .811, .594), np.float32)
    rough = .494+.057*fleck+.016*fibre
    height = .055*fleck+.016*fibre
    x, z = abs(u-333)/3.49, (v-14)/3.49
    front = (u < 661) & (v < 741)

    def stroke(f, color, raised=0, finish=.489):
        a = np.clip(f, 0, 1)*front
        rgb[:] += a[..., None]*(tint[..., None]*np.array(color, np.float32)-rgb)
        height[:] += raised*a
        rough[:] += (finish+.067*fleck-rough)*a

    # Peach blush, small high brows and soft shadows on the sides of the nose.
    blush = np.exp(-((x-55)/15.8)**2-((z-63)/17)**2)
    stroke(blush*(.791+.091*fibre+.211*fleck), (.943, .265, .143))
    stroke(.73-np.hypot((x-8)/3.8, (z-73-.16*(x-8))/1.9), (.346, .157, .048), -.052)
    brow = np.hypot((x-25)/9.3, (z-151+.234*(x-25))/6.18)
    stroke((1-brow)*6.7+.27+.353*fibre+.956*fleck, (.408, .238, .101), .049)

    # The upper lash follows the actual cut line of the crescent eye.
    lash = np.interp(x, (15, 17, 21, 26, 32, 38, 44, 50, 55, 59, 62),
                     (99, 102.8, 107.1, 110.3, 112.1, 112.4, 111.6, 109.3, 106.3, 102.8, 99))
    ink = (.017, .013, .013)
    taper = np.clip(1.42-((x-38.5)/21)**4, 0, 1)
    stroke(np.clip(3*(1.79*taper+.28-abs(lash-z)), 0, 1)*np.clip(23.5-abs(x-38.5), 0, 1), ink, .082)
    # Two rounded red lobes, a soft lower lip and a fine curved parting line.
    top = np.hypot((x-5.2)/6.52, (z-55.7+.094*(x-5))/4.5)
    lower = np.hypot(x/10.7, (z-52)/7.44)
    stroke(9*(1-lower), (.685, .045, .023), .125, .338)
    stroke(8*(1-top), (.451, .018, .013), .141, .354)
    stroke(np.clip(3.6*(.91-abs(z-52.3-.012*x*x)), 0, 1)*np.clip(11.8-x, 0, 1),
           (.182, .009, .007), -.136, .451)

    # Brush marks follow the centre part and turn down behind each cheek.
    cap = z-196.7+.842*x-.00235*x*x
    lock = x-58-.238*(145-z)-.002*(z-110)**2
    hair = np.maximum(cap, np.minimum(lock, z-41))
    stroke(3*(hair+.51), (.006, .004, .003), .176, .389)
    stroke(2*hair, ink, .062, .363)
    line = np.where(cap > lock, 1.86*cap+.072*x+.43*np.sin(.32*x),
                    2.07*lock+.171*z+.29*np.cos(.27*z))
    strands = (.5+.5*np.sin(line))**4
    stroke(np.clip(hair-1.4, 0, 1)*strands*.69, (.058, .044, .034), .111, .388)

    # Continue the hair colour along the edge above the two sideburns.
    a = 2*pi*(u-14)/996
    rolled = (v >= 741) & (v < 786) & (np.cos(a) < .303-.00093*(v-757))
    ties = (v >= 916) & (v < 955)
    rgb[rolled | ties] = tint[rolled | ties, None]*np.array(ink)
    lining = ((u >= 661) & (v < 741)) | ((v >= 786) & (v < 826)) | ((v > 863) & (v < 916)) | (v >= 955)
    rgb[lining] = (tint+.035*fibre)[lining, None]*np.array((.728, .485, .225))
    rough[lining] += .19
    dy, dx = np.gradient(height)
    return np.dstack((rgb.clip(0, 1), np.zeros_like(u))), np.dstack((.5-dx, .5-dy, np.ones_like(u), rough))


def material():
    mat = bpy.data.materials.new("Painted washi")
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
        image = bpy.data.images.new("Okame mask " + channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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
    uv = bm.loops.layers.float_vector.new("okame_layout")
    verts = [bm.verts.new(tuple(.001*x for x in p)) for p in xyz]
    for face, coords in zip(faces, charts, strict=True):
        row = {verts[i]: xy for i, xy in zip(face, coords, strict=True)}
        for loop in bm.faces.new(list(row)).loops:
            loop[uv] = (*row[loop.vert], 0)
    return new_mesh_object("Okame mask", bm, mat, auto_smooth_deg=102, weighted_normal=False)


def build():
    bpy.context.scene.render.bake.margin_type = "EXTEND"
    return {"objects": [form(material())]}


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    chart = mesh.attributes["okame_layout"]
    for layer in mesh.uv_layers:
        for entry, point in zip(layer.data, chart.data, strict=True):
            u, v, _ = point.vector
            entry.uv = u/SIZE, v/SIZE
    # Split flat and curved faces before asking Blender for the corner normals.
    for poly in mesh.polygons:
        poly.use_smooth = not flat(mesh, poly, chart.data)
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
