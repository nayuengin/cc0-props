"""Hollow hariko oni mask. The painted face looks along -Y. Dimensions in mm."""
from math import cos, exp, pi, sin

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object

PROP_META = {
    "id": "oni-festival-mask", "category": "setsubun", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "節分の赤鬼面", "name_en": "Red Oni Festival Mask",
    "tags": ["節分", "赤鬼", "鬼面", "お面", "豆まき", "張り子", "角", "牙", "壁飾り",
             "setsubun", "oni", "mask", "festival", "bean throwing", "papier-mache", "horns", "fangs"],
    "description_ja": "黒い巻き毛と吊り上がった眉、黄土色の角が特徴の張り子の赤鬼面です。幅18.2cm。目と左右の紐穴が開いていて、裏側は顔に沿ってくぼんでいます。節分の豆まきや壁飾りに。",
    "description_en": "A red papier-mache oni mask with black curls, swept brows and a pair of ochre horns. The 18.2 cm wide mask has open eyes, two cord holes and a concave back for a Setsubun festival display.",
    "collider_mode": "compound", "wall_mounted": True, "ao_samples": 1024,
    "closeup_targets": [
        ("Horn root", (.049, .006, .183), (.065, -.106, .038)),
        ("Carved mouth", (.036, -.009, .045), (.047, -.106, .015)),
        ("Eye and cord hole", (-.063, .007, .104), (-.092, -.119, .025)),
        ("Inner rim", (.064, .021, .099), (.034, .113, -.029)),
    ],
    "cross_sections": [("Horn", "X", .049), ("Tusk", "X", .041), ("Tie hole", "Z", .099)],
}
SIZE = PROP_META["tex_res"]


def depth(x, z):
    # Rounded forehead, inset eye socket, strong cheekbone, flared nose,
    # two lips and a jutting chin. The back follows the same pressed form.
    def bulge(cx, cz, w, h):
        return exp(-((x-cx)/w)**2-((z-cz)/h)**2)

    edge = (x/91)**2.48+(abs(z-103)/103)**2.48
    dome = 55*(1.115-edge)**.68-12.6
    cheek = 12*bulge(54, 84, 24, 15)-5*bulge(45, 69, 18, 7)
    nose = (12*bulge(0, 101, 13, 24)+28*bulge(0, 78, 15, 13)
            +14*bulge(22, 79, 10, 10)-5*bulge(14, 70, 7, 5))
    brow = 11*bulge(38, 130+.42*(x-35), 30, 11)-5*bulge(36, 109, 26, 11)
    mouth = (7*bulge(0, 56-.0039*x*x, 62, 6)-4*bulge(0, 45-.0039*x*x, 56, 5)
             +9*bulge(0, 34-.0039*x*x, 56, 6)+8*bulge(0, 15, 35, 10))
    locks = 8*bulge(21, 185, 23, 13)+7*bulge(74, 145, 11, 22)
    return dome+(cheek+nose+brow+mouth+locks)*min(1, (1-edge)*4)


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

    count = 14 if low else 20
    edge = []
    for i in range(count+1):
        a = pi*i/count
        r = .981*(sin(a)**2.48+abs(cos(a))**2.48)**(-1/2.48)
        edge.append((91*r*sin(a) if 0 < i < count else 0, 103-103*r*cos(a)))
    rim = stamp(edge)
    eye = stamp([(16, 105), (18, 108), (26, 113), (37, 118), (47, 119), (54, 116),
                 (56, 111), (54, 105), (48, 100), (38, 98), (28, 98.5), (19, 101)])

    def oval(x, z, w, h, n):
        return stamp([(x+w*cos(2*pi*i/n), z+h*sin(2*pi*i/n)) for i in range(n)])

    tie = oval(81.5, 99, 3.6, 3.9, 8)
    horn = oval(49, 177, 15.8, 11.8, 10)
    fang = oval(41, 37, 8.7, 7.6, 8)

    # Nonuniform spacing keeps most of the vertices around the expression.
    rows = [
        (7, (0, 20)), (15, (0, 16, 33, 46)), (22, (0, 23, 40, 54)),
        (28, (0, 16, 28, 52)), (34, (0, 15, 29, 61)), (39, (0, 22, 54)),
        (45, (0, 14, 28, 53)), (50, (0, 21, 39, 48, 60, 73)),
        (56, (0, 13, 29, 50)), (61, (0, 23, 42, 61, 77)),
        (66, (0, 11, 31, 53)), (70, (0, 15, 22, 40, 66)),
        (74, (0, 8, 26, 51, 79)), (79, (0, 12, 21, 34, 63)),
        (85, (0, 8, 20, 29, 44, 56, 73, 84)), (91, (0, 14, 26, 37, 60)),
        (96, (0, 10, 49, 68)), (104, (0, 9, 63)), (110, (0, 68, 83)),
        (115, (0, 11, 22, 62, 75)), (122, (0, 10, 28, 59, 81)),
        (128, (0, 17, 38, 49, 66)), (133, (0, 8, 26, 57, 76)),
        (140, (0, 18, 32, 44, 63, 80)), (148, (0, 28, 47, 69)),
        (155, (0, 16, 39, 62, 74)), (162, (0, 29, 50)),
        (170, (0, 18, 31, 67)), (178, (0, 23)), (185, (0, 15, 30)),
        (193, (0, 22, 37)), (199, (0, 14)),
    ]
    for z, xs in rows:
        if low and z in (7, 22, 28, 39, 50, 61, 66, 74, 91, 110, 115, 128, 148, 162, 178, 199):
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
        u, scale = (841, 1.827) if back else (323, 3.32)
        patch(face, [(u+scale*xyz[p][0], 14+scale*xyz[p][2]) for p in face])

    def spire(base, path, u, bottom, w, cap_u):
        # Reuse the outer skin's vertices, then turn the cross-section from
        # parallel to the face to almost horizontal. The tip gets its own UV disk.
        n = len(base)
        prev, v = base, bottom
        for x, d, z, r, angle, offset in path:
            ring = []
            for j in range(n):
                a = 2*pi*j/n
                ring.append(point(side*(x+r*cos(a)), -d+r*sin(a)*sin(angle), z+r*sin(a)*cos(angle)))
            band(prev, ring, u, v, w, bottom+offset)
            prev, v = ring, bottom+offset
        tip = point(side*(x+.35), -d-1.4*cos(angle), z+1.4*sin(angle))
        for j in range(n):
            tri = (prev[j], prev[(j+1) % n], tip)
            uv = [(cap_u+12*cos(2*pi*k/n), bottom+12+12*sin(2*pi*k/n)) for k in (j, j+1)]
            patch(tri, uv+[(cap_u, bottom+12)])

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
            if not any(all(i in cut for i in tri) for cut in (horn, fang)):
                projected(tuple(front[i] for i in tri), False)

        perimeter.extend((front[i], back[i]) for i in (rim[:-1] if side < 0 else rim[:0:-1]))
        u = 18 if side < 0 else 512
        for cut, offset, span in ((eye, 0, 338), (tie, 362, 122)):
            first, last = [front[i] for i in cut], [back[i] for i in cut]
            prev, v = first, 779
            if not low:
                for t, stop in ((.2, 785), (.8, 806)):
                    loop = []
                    for p, q in zip(first, last):
                        x, y, z = (1-t)*np.array(xyz[p])+t*np.array(xyz[q])
                        x0, z0 = (81.5-2.8*t, 99) if cut is tie else (36, 108)
                        scale = .16 if cut is tie else .05
                        loop.append(point(x+scale*(side*x0-x), y, z+scale*(z0-z)))
                    band(prev, loop, u+offset, v, span, stop)
                    prev, v = loop, stop
            band(prev, last, u+offset, v, span, 812)

        root = depth(49, 177)
        crest = [(50, root+10, 181, 15.2, .87, 29), (54, root+17, 193, 12.8, 1.28, 74),
                 (59, root+21, 207, 9.3, 1.335, 119), (64, root+23, 219, 5.2, 1.392, 155),
                 (65, root+23.4, 223.55, 2.68, 1.42, 171)]
        tooth = [(41, 44, 38.4, 8.35, .74, 31), (42, 51.6, 45.5, 7.6, 1.28, 58),
                 (42.4, 53, 55, 5, 1.63, 88), (42, 51, 61.7, 2.15, 1.81, 115)]
        if low:
            crest = [crest[j] for j in (0, 2, 4)]
            tooth = [tooth[j] for j in (0, 1, 3)]
        spire([front[i] for i in horn], crest, u, 836, 403, u+449)
        spire([front[i] for i in fang], tooth, 682, 428 if side < 0 else 568, 265, 986)

    seam = [point(x/.981, 1.8, 103+(z-103)/.981) for x, _, z in (xyz[a] for a, _ in perimeter)]
    band([a for a, _ in perimeter], seam, 14, 720, 996, 741)
    band(seam, [b for _, b in perimeter], 14, 741, 996, 758)
    offset = -.5*(min(y for _, y, _ in xyz)+max(y for _, y, _ in xyz))
    return [(x, y+offset, z) for x, y, z in xyz], faces, charts


def hulls():
    # Three shallow hulls follow the central dome and the swept-back temples.
    yield [(s*x, y, z) for s in (-1, 1) for x, y, z in
           [(8, 39, 0), (43, 28, 15), (23, -5, 29), (45, -9, 69),
            (15, -38, 79), (29, -19, 103), (42, -10, 145),
            (35, 12, 185), (12, 40, 206)]]
    for s in (-1, 1):
        yield [(s*x, y, z) for x, y, z in
               [(38, 20, 13), (65, 33, 28), (91, 39, 103), (81, 39, 157),
                (42, 20, 196), (41, -6, 48), (52, -11, 88), (46, -5, 143)]]
        yield [(s*x, y, z) for x, y, z in
               [(34, 16, 177), (64, 24, 177), (53, -8, 183), (65, -4, 224)]]


def flat(poly, chart):
    # Keep the flat cuts through the paper distinct from the curved cheeks.
    v = chart[poly.loop_start].vector.y
    return 779 <= v <= 812 and abs(poly.normal.y) < 1e-6


def painting():
    v, u = np.mgrid[:SIZE, :SIZE].astype(np.float32)+.5
    fleck = np.random.default_rng(1201).random(u.shape, dtype=np.float32)-.5
    fibre = (np.sin(.089*u+.95*np.sin(.156*v))*np.cos(.072*v+.71*np.cos(.053*u))
             +.35*np.sin(.36*u+.12*v+.77*np.sin(.23*v)))
    dye = .966+.038*fibre+.108*fleck
    rgb = dye[..., None]*np.array((.547, .035, .015), np.float32)
    rough = .43+.068*fleck+.018*fibre
    height = .046*fleck+.024*fibre
    x, z = abs(u-323)/3.32, (v-14)/3.32
    front = (u < 648) & (v < 709)

    def stroke(f, color, raised=0, finish=.466):
        a = np.clip(f, 0, 1)*front
        rgb[:] += a[..., None]*(dye[..., None]*np.array(color, np.float32)-rgb)
        height[:] += raised*a
        rough[:] += (finish+.06*fleck-rough)*a

    def oval(cx, cz, w, h, tilt=0):
        return np.hypot((x-cx)/w, (z-cz-tilt*(x-cx))/h)

    # A vermilion wash over the cheek, two nostrils and a scowl.
    stroke(1.1-oval(53, 84, 20, 13), (.85, .11, .042))
    stroke(.8-oval(1, 82, 14, 14), (.79, .082, .033))
    stroke(.88-oval(16, 70, 13, 6), (.23, .017, .007))
    stroke(3.7*(1-oval(17, 73, 6.8, 2.15, .19)), (.073, .009, .006), -.13)
    stroke(1.2-oval(37, 108, 30, 20, .2), (.19, .008, .004))
    stroke(1.2-oval(22, 128, 17, 14), (.298, .02, .012))
    crease = abs(oval(34, 109, 26, 15, .17)-1)
    stroke(np.clip(1.19-crease*6, 0, 1)*.61, (.226, .008, .003), -.17)
    stroke(.85-abs(z-69-.016*(x-43)**2)/2-((x-52)/20)**2, (.19, .008, .004), -.12)
    for cz in (151, 159):
        stroke(.85-abs(z-cz-.018*x*x)/1.32-x*x/670, (.205, .009, .005), -.11)

    # Fan-shaped curls and individual brush marks along the hairline.
    black = (.018, .012, .011)
    for cx, cz, w, h, tilt in ((21, 194, 25, 15, -.24), (48, 185, 20, 15, -.41),
                                (68, 164, 17, 14, -.3), (80, 139, 11.6, 18, -.18)):
        r = oval(cx, cz, w, h, tilt)
        a = np.arctan2(z-cz-tilt*(x-cx), (x-cx)*h/w)
        swirl = np.sin(33*r+3*a+.71*np.cos(a))*(1-np.exp(-31*r*r))
        stroke(9*(1.09-r), (.006, .003, .002), .23)
        stroke(13*(1-r), black, .14, .393)
        stroke(np.clip(11*(.96-r), 0, 1)*(.5+.5*swirl)**3, (.061, .041, .028), .135)

    # Offset brush paths give the raised brows their swept, tapered ends.
    bx = np.array((9, 10, 11, 13, 16, 20, 24, 28, 33, 42, 50, 56, 61, 65, 67, 68))
    mid = np.interp(x, bx, (134, 133, 131.5, 129, 127, 126, 126, 127, 130, 138, 144, 146, 146, 144, 143, 142))
    r = np.interp(x, bx, (0, 3.2, 5.1, 7, 8.3, 9.5, 10, 10.7, 11, 12, 12.2, 11, 9, 6.4, 4, 0),
                  left=0, right=0)
    width = r-abs(z-mid)
    stroke(2.8*width, (.005, .003, .002), .27)
    stroke(2.4*(width-1.3), black, .18, .363)
    line = np.sin(17*(z-mid)/(r+1)+.18*x)
    stroke(np.clip(width-1.9, 0, 1)*(.5+.5*line)**4, (.068, .041, .029), .13)

    # Hand-painted gritted teeth. The two projecting fangs cover the corners.
    lip = z-45+.0047*x*x
    mouth = np.hypot(np.maximum(x-39, 0)/11, lip/9.5)
    stroke(1.16-mouth*.73, (.207, .009, .004))
    stroke(8*(1-mouth), (.054, .004, .002), -.135)
    seam = np.hypot(np.maximum(abs((x+8) % 16-8)-6, 0)/1.73, lip/6.2)
    stroke(6*(1-seam)*np.clip(38-x, 0, 1), (.878, .624, .343), .124, .39)

    # The warm pulp lining continues inside the holes. Edge colors are padded
    # well beyond the chart perimeters, including the two separate tip disks.
    lining = ((u >= 648) & (v < 408)) | ((v > 741) & (v < 768)) | ((v > 793) & (v < 824))
    rgb[lining] = dye[lining, None]*np.array((.646, .359, .125))
    rough[lining] += .272
    ivory = (u >= 648) & (v >= 408) & (v < 709)
    rgb[ivory] = (dye+.029*fibre)[ivory, None]*np.array((.952, .773, .49))
    rough[ivory] -= .092
    gold = v >= 824
    phase = (u-18) % 494
    ring = (v-836)+3*np.sin(2*pi*phase/403)
    grooves = np.maximum(0, np.cos((ring-29)*2*pi/45))**8
    grooves *= (phase < 422) & (v < 982)
    rgb[gold] = (dye-.27*grooves)[gold, None]*np.array((.934, .435, .038))
    height[gold] -= .28*grooves[gold]
    dy, dx = np.gradient(height)
    return np.dstack((rgb.clip(0, 1), np.zeros_like(u))), np.dstack((.5-dx, .5-dy, np.ones_like(u), rough))


def material():
    mat = bpy.data.materials.new("Vermilion, sumi and ochre on paper")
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
        image = bpy.data.images.new("Oni mask " + channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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
    uv = bm.loops.layers.float_vector.new("oni_layout")
    verts = [bm.verts.new(tuple(.001*x for x in p)) for p in xyz]
    for face, coords in zip(faces, charts, strict=True):
        row = {verts[i]: xy for i, xy in zip(face, coords, strict=True)}
        for loop in bm.faces.new(list(row)).loops:
            loop[uv] = (*row[loop.vert], 0)
    return new_mesh_object("Oni mask", bm, mat, auto_smooth_deg=108, weighted_normal=False)


def build():
    # Keep the ivory and ochre borders on their own UV islands.
    bpy.context.scene.render.bake.margin_type = "EXTEND"
    return {"objects": [form(material())]}


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    chart = mesh.attributes["oni_layout"]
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
