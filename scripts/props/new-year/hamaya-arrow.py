"""A wall-hung hamaya with a threaded suzu bell. Front is -Y, dimensions in mm."""
from math import cos, pi, sin

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object

PROP_META = {
    "id": "hamaya-arrow", "category": "new-year", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "鈴付きの破魔矢", "name_en": "Hamaya Arrow with a Bell",
    "tags": ["正月", "お正月", "初詣", "破魔矢", "はまや", "縁起物", "鈴", "矢羽根", "紅白", "壁掛け",
             "new year", "hamaya", "arrow", "suzu", "bell", "fletching", "shrine", "wall decoration"],
    "description_ja": "紅白の軸に白い矢羽根を一対挿し、朱の結び紐に金の鈴を通した破魔矢です。全長46.5cmで、矢先は丸く仕上げています。初詣の授与所やお正月の壁飾りに。",
    "description_en": "A 46.5 cm Japanese New Year arrow with paired ivory vanes, a rounded tip and a gold bell threaded onto a red bow. Hang it on a wall or display it at a shrine stall.",
    "collider_mode": "compound", "wall_mounted": True, "ao_samples": 768,
    "closeup_targets": [
        ("Threaded eye", (.02385, -.0025, .317), (.051, -.069, .028)),
        ("Cord and collar", (.0, .001, .334), (-.044, -.091, .034)),
        ("Shaft and vanes", (-.011, .011, .397), (-.088, -.093, .015)),
        ("Sound slot", (.02385, -.0025, .281), (.019, -.046, -.073)),
    ],
    "cross_sections": [("Bell eye", "X", .02385), ("Feather roots", "Z", .387)],
}
SIZE = PROP_META["tex_res"]
OFFSET = 11.5  # Wall-facing shaft sits behind the bell.


def geometry(low=False):
    xyz, faces, charts = [], [], []

    def point(x, y, z):
        xyz.append((x, y+OFFSET, z))
        return len(xyz)-1

    def patch(face, uv):
        faces.append(face)
        charts.append(uv)

    def band(a, b, u, v, w, stop):
        for i in range(len(a)):
            j = (i+1) % len(a)
            u0, u1 = u+w*i/len(a), u+w*(i+1)/len(a)
            patch((a[i], a[j], b[j], b[i]), [(u0, v), (u1, v), (u1, stop), (u0, stop)])

    def turned(x, y, profile, count, u, bottom, w, scale, dome=False):
        for k, (z, r) in enumerate(profile):
            v = bottom+scale*(z-(292 if dome else profile[0][0]))
            ring = [point(x-r*sin(2*pi*j/count), y+r*cos(2*pi*j/count), z) for j in range(count)]
            if k:
                band(prev,ring,u,pv,w,v)
            elif dome:
                first = ring
            if k == len(profile)-1 or (not k and not dome):
                c = point(x, y, z)
                for j in range(count):
                    tri = (ring[j], ring[(j+1) % count], c)
                    patch(tri, [(u+w*j/count, v), (u+w*(j+1)/count, v),
                                (u+w*(j+.5)/count, v+(7 if k else -7))])
            prev,pv = ring,v
        if dome:
            return first

    # Round cap and blunt ferrule share the shaft. Three ridges seat the bow.
    shaft = [(0, 2), (1.5, 4.6), (6, 7.6), (12.6, 9.7), (15, 10), (52, 10),
             (54, 9.4), (55.2, 7), (324, 7), (325, 9.3), (327, 10.5), (329.1, 9.1),
             (331.5, 10.5), (333.8, 9.1), (336.1, 10.5), (338, 9.3), (339.2, 7),
             (450, 7), (451.5, 7.7), (460, 7.7), (463, 6.3), (465, 3.4)]
    if low:
        shaft = [p for j, p in enumerate(shaft) if j not in (1, 3, 6, 9, 15, 18, 20)]
    shaft.extend([(56.7, 7), (341, 7)])
    turned(0, 0, sorted(shaft), 8 if low else 12, 15, 22, 178, 2.1)

    # Each vane has a thick root let into the shaft, two sloping faces and
    # a succession of small cuts in its narrower outer edge.
    rows = [(0, 1.3), (.029, 0), (.189, 0), (.2, 3.7), (.217, 0),
            (.42, 0), (.435, 2.1), (.45, 0), (.64, 0), (.65, 4.2), (.674, 0),
            (.81, 0), (.826, 2.46), (.84, 0), (.986, 0), (1, 0)]
    if low:
        rows = [p for j, p in enumerate(rows) if j not in (1, 5, 6, 7, 11, 12, 13, 14)]
    for side in (-1, 1):
        u = 219 if side < 0 else 621
        for k, (t, cut) in enumerate(rows):
            outer = 39+4.5*t-cut
            z0, z1 = 341.8+81*t, 366.3+86*t-.762*cut
            ring = []
            for x, z, s in ((5.3, z0, -1), (outer, z1, -1), (outer, z1, 1), (5.3, z0, 1)):
                ring.append(point(side*x, s*(2.21-.036*x), z))
            v = 30+406*t
            span = 4.46*(outer-5.3)
            us = (u, u+span, u+span+9, u+360, u+378)
            if k:
                for i in range(4):
                    j = (i+1) % 4
                    patch((prev[i], prev[j], ring[j], ring[i]),
                          [(pu[i], pv), (pu[i+1], pv), (us[i+1], v), (us[i], v)])
            if k in (0, len(rows)-1):
                end = v+(13 if k else -13)
                patch(ring, [(u, v), (u+span, v), (u+span, end), (u, end)])
            prev, pv, pu = ring, v, us

    # The flared ends of the slot and the long cut between them open into one cavity.
    bell = [(292,17.5),(293,19.2),(294.5,19.5),(296,19.5),(297,17.6),
            (301.8,16.6),(307.2,13.4),(311,9.1),(313.55,5.46)]
    rim = [(0,15.2),(-2.45,13.7),(-1.28,11.65),(-1.28,6),(-1.28,0),
           (-1.28,-6),(-1.28,-11.65),(-2.45,-13.7)]
    if low:
        bell = [p for j,p in enumerate(bell) if j not in (1,3,6)]
        rim = [p for j,p in enumerate(rim) if j not in (3,5)]
    rim += [(-x,-y) for x,y in rim]
    m = len(rim)
    outside = turned(23.85,-14,bell,m,454,488,289,9.6,True)

    def bowl(inner):
        radius,centre = (16.1,389) if inner else (17.5,273)
        scale = 2.8 if inner else 3
        cap = 294.3 if inner else 294
        levels = [0,.58,1] if low or inner else [0,.43,.79,1]
        for t in levels:
            row,uv = [],[]
            for j,(dx,dy) in enumerate(rim):
                a = 2*pi*j/m
                x = (1-t)*dx-t*radius*sin(a)
                y = (1-t)*dy+t*radius*cos(a)
                z = cap-(radius*radius+4-x*x-y*y)**.5
                row.append(outside[j] if not inner and t==1 else point(23.85+x,-14+y,z))
                uv.append((centre+x*scale,540+y*scale))
            if t:
                for j in range(m):
                    k = (j+1)%m
                    patch((prev[j],prev[k],row[k],row[j]),[old[j],old[k],uv[k],uv[j]])
            else:
                edge = row
            prev,old = row,uv
        return edge,row

    outer,_ = bowl(False)
    inner,prev = bowl(True)
    band(outer,inner,221,609,209,626)
    pv = 646
    for z,r,v in [(300,14.9,667),(306.7,10,682),(309,3.9,696)]:
        row = [point(23.85-r*sin(2*pi*j/m),-14+r*cos(2*pi*j/m),z) for j in range(m)]
        band(prev,row,221,pv,209,v)
        prev,pv = row,v
    c = point(23.85,-14,309)
    for j in range(m):
        patch((row[j],row[(j+1)%m],c),[(221+209*j/m,696),(221+209*(j+1)/m,696),
                                         (221+209*(j+.5)/m,703)])

    # Solid brass eye in the YZ plane. The cord passes through it along X.
    n = 8 if low else 12
    count = 4 if low else 6
    rings = []
    for i in range(n):
        a = 2*pi*i/n
        ring = []
        for j in range(count):
            b = 2*pi*j/count
            r = 4.54+1.51*cos(b)
            ring.append(point(23.85+1.79*sin(b), -14+r*sin(a), 316+r*cos(a)))
        rings.append(ring)
    for i, ring in enumerate(rings):
        band(ring, rings[(i+1) % n], 780, 478+110*i/n, 219, 478+110*(i+1)/n)

    # The centre knot takes both loops and a short hanging end.
    knot = [(325.2, 3.1), (327, 5.9), (332, 7.6), (336.5, 6.5), (339, 3.65)]
    turned(0, -11.3, knot, 6 if low else 10, 780, 619, 219, 6.1)

    def braid(path, v):
        count = 4 if low else 6
        for k, pos in enumerate(path):
            axis = np.subtract(path[min(k+1, len(path)-1)], path[max(0, k-1)])
            axis = axis/np.linalg.norm(axis)
            a = np.cross(axis, (0, 1, 0))
            a /= np.linalg.norm(a)
            b = np.cross(a, axis)
            r = 2.16 if k not in (0, len(path)-1) else 1.85
            ring = []
            for j in range(count):
                t = 2*pi*j/count
                ring.append(point(*(np.array(pos)+r*(a*cos(t)+b*sin(t)))))
            u = 237+747*k/(len(path)-1)
            for j in range(count):
                h = (j+1) % count
                v0, v1 = v+72*j/count, v+72*(j+1)/count
                if k:
                    patch((prev[j], prev[h], ring[h], ring[j]), [(pu, v0), (pu, v1), (u, v1), (u, v0)])
            if k in (0, len(path)-1):
                centre = point(*(np.array(pos)+axis*(.72 if k else -.72)))
                for j in range(count):
                    v0, v1 = v+72*j/count, v+72*(j+1)/count
                    patch((ring[j], ring[(j+1) % count], centre),
                          [(u, v0), (u, v1), (u+(11 if k else -11), (v0+v1)/2)])
            prev, pu = ring, u

    left = [(-3, -12.5, 335), (-12, -11, 334), (-21, -12, 331), (-27, -13, 327),
            (-30, -14, 322), (-30, -14.5, 318), (-27, -15, 315.5), (-23, -15, 315.5),
            (-18, -15, 318), (-11, -15.83, 324), (-3, -15.5, 331)]
    right = [(4, -13, 330), (11, -14, 326), (17, -14, 320.5), (21, -14, 317.35),
             (23.85, -14, 317.19), (30, -14, 317.2), (34, -14, 320), (35, -14, 324.5),
             (33, -13, 328.5), (27, -12, 332), (17, -11, 335), (4, -12.35, 335)]
    tail = [(-3, -12.3, 328), (-7, -10.6, 323), (-9.2, -10.4, 314),
            (-11, -9.8, 295), (-14, -8.3, 265), (-14.2, -8.3, 263)]
    if low:
        left = [p for i, p in enumerate(left) if i not in (1, 3, 7, 9)]
        right = [p for i, p in enumerate(right) if i not in (2, 4, 8, 10)]
        tail = [tail[i] for i in (0, 1, 2, 5)]
    for curve, v in zip((left, right, tail), (737, 836, 935)):
        braid(curve, v)
    return xyz, faces, charts


def hulls():
    ferrule = [(r*cos(i*pi/3), OFFSET+r*sin(i*pi/3), z)
               for i in range(6) for r, z in ((2, 0), (10, 12.6), (10, 54))]
    yield ferrule
    yield [(7*cos(i*pi/3), OFFSET+7*sin(i*pi/3), z) for i in range(6) for z in (54, 465)]
    for side in (-1, 1):
        yield [(side*x, OFFSET+y, z) for y in (-1.8, 1.8)
               for x, z in ((5.3, 342), (39, 366), (43.5, 452), (5.3, 423))]
    yield [(23.85+x, OFFSET-14+y, z) for x, y, z in
           [(-19, 0, 295), (19, 0, 295), (0, 19, 295), (0, -19, 295),
            (0, 0, 276.5), (0, 0, 321), (-12, -10, 302), (12, -10, 302)]]
    yield [(x, OFFSET+y, z) for x in (-31, 35) for y, z in ((-13, 315), (-6, 335), (-18, 334))]


def flat(poly, chart):
    u, v, _ = chart[poly.loop_start].vector
    return (u > 205 and v < 462) or (206 < u < 444 and 604 < v < 630) or abs(poly.normal.z) > .99999


def painting():
    v, u = np.mgrid[:SIZE, :SIZE].astype(np.float32)+.5
    fleck = np.random.default_rng(1105).random(u.shape, dtype=np.float32)-.5
    z = (v-22)/2.1
    grain = np.sin(.635*(u-15)+.39*np.sin(.042*v))+.38*np.cos(.105*(u-15)+.11*np.sin(.013*v))
    tone = .97+.042*grain+.08*fleck
    rgb = tone[..., None]*np.array((.89, .684, .392), np.float32)
    height = .029*grain+.021*fleck
    rough = .408+.039*fleck
    metallic = np.zeros_like(u)
    shaft = u < 206
    red = shaft & (((z > 55.2) & (z < 106)) | ((z > 156) & (z < 206)) |
                   ((z > 256) & (z < 339.2)) | ((z > 427) & (z < 450)))
    rgb[red] = (.972+.02*grain+.092*fleck)[red, None]*np.array((.581, .041, .017))
    rough[red] -= .104
    gold = (shaft & ((z < 55.2) | (z > 450))) | ((~shaft) & (v > 462) & (v < np.where(u > 760, 604, 718)))
    rgb[gold] = (1+.07*fleck)[gold, None]*np.array((.95, .556, .118))
    metallic[gold] = .86
    height[gold] = .035*fleck[gold]
    rough[gold] = (.277+.091*fleck)[gold]

    # Stamped brass is polished on the outside, darker and unpolished inside.
    inner = (u>206) & (u<444) & ((v>636) | ((v>462) & (v<601) & (u>334))) & (v<718)
    rgb[inner] = (.84+.16*fleck)[inner,None]*np.array((.24,.104,.025))
    rough[inner] = .68
    metallic[inner] = .58

    vane = (~shaft) & (v < 462)
    a = (u-219) % 402
    across = np.minimum(a, 360-a)
    fine = np.sin(.978*v+.069*across+.29*np.sin(.064*across))
    barb = (.5+.5*np.cos(.15*v+.022*across))**8
    tip = np.clip((across-58)/87, 0, 1)
    tint = .974+.026*fine-.146*barb+.065*fleck
    rgb[vane] = (tint[..., None]*(np.array((.96, .794, .565))+
                 tip[..., None]*np.array((.04, .13, .219))))[vane]
    rough[vane] = (.59+.063*fleck)[vane]
    height[vane] = (.072*fine-.248*barb+.03*fleck)[vane]
    braid = ((~shaft) & ((v >= 718) | ((v > 604) & (u > 760)))) | (shaft & (z > 324) & (z < 339.2))
    rib = np.sin(.224*u+1.395*(v-737))
    rgb[braid] = (.9+.091*rib+.152*fleck)[braid, None]*np.array((.528, .025, .013))
    height[braid] = (.083*rib+.056*fleck)[braid]
    rough[braid] = (.448+.096*fleck)[braid]
    dy, dx = np.gradient(height)
    return np.dstack((rgb.clip(0, 1), metallic)), np.dstack((.5-dx, .5-dy, np.ones_like(u), rough))


def material():
    mat = bpy.data.materials.new("Brass, red cord, wood and ivory vanes")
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
        image = bpy.data.images.new("Hamaya and suzu " + channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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
    uv = bm.loops.layers.float_vector.new("hamaya_layout")
    verts = [bm.verts.new(tuple(.001*x for x in p)) for p in xyz]
    for face, coords in zip(faces, charts, strict=True):
        row = {verts[i]: xy for i, xy in zip(face, coords, strict=True)}
        for loop in bm.faces.new(list(row)).loops:
            loop[uv] = (*row[loop.vert], 0)
    obj = new_mesh_object("Hamaya and suzu", bm, mat, auto_smooth_deg=112, weighted_normal=False)
    return obj


def build():
    return {"objects": [form(material())]}


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    chart = mesh.attributes["hamaya_layout"]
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
