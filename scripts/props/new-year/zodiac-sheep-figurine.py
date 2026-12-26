"""White porcelain sheep on a vermilion lacquer stand. Dimensions in mm, facing -Y."""
from math import cos, pi, sin

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object

PROP_META = {
    "id": "zodiac-sheep-figurine", "category": "new-year", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "干支の置物・未", "name_en": "Year of the Sheep Figurine",
    "tags": ["正月", "お正月", "干支", "未", "ひつじ", "羊", "置物", "白磁", "金彩", "漆塗り",
             "new year", "zodiac", "sheep", "ram", "porcelain", "figurine", "gilt", "lacquer"],
    "description_ja": "金彩の巻き角と小さな黒い目が特徴の、白磁の羊です。朱塗りの台は幅13.8cm。未年のお正月に玄関や床の間に飾れます。",
    "description_en": "A white porcelain sheep with gilded curls and tiny black eyes on a vermilion stand. This New Year ornament for the Year of the Sheep measures 13.8 cm across.",
    "collider_mode": "compound", "ao_samples": 768, "studio_backdrop": (.183, .181, .179),
    "closeup_targets": [
        ("Painted muzzle", (.001, -.069, .106), (.031, -.093, .022)),
        ("Gilded curl", (.047, -.033, .116), (.097, -.052, .013)),
        ("Foreleg", (.028, -.022, .032), (.035, -.11, .022)),
        ("Lacquered foot", (-.049, .059, .011), (-.057, .106, .008)),
    ],
    "cross_sections": [("Spiral seat", "X", .032), ("Belly and feet", "X", .027)],
}
SIZE = PROP_META["tex_res"]


def geometry(low=False):
    xyz, faces, charts = [], [], []

    def point(coord):
        xyz.append(coord)
        return len(xyz)-1

    def patch(face, uv):
        faces.append(face)
        charts.append(uv)

    def band(a, b, u, v, w, stop):
        for i in range(len(a)):
            j = (i+1) % len(a)
            u0, u1 = u+w*i/len(a), u+w*(i+1)/len(a)
            patch((a[i], a[j], b[j], b[i]), [(u0, v), (u1, v), (u1, stop), (u0, stop)])

    # Section stations from chin to rump. The forehead rises clear of the back.
    # Leave four openings in the belly for the legs, all in the same clay skin.
    stations = [(-71, 12, 101, 89, 115), (-65, 22, 101, 80, 129),
                (-56, 29, 101, 75, 139), (-45, 34, 100, 66, 143),
                (-37, 41, 95, 54, 145), (-23, 50, 89, 41, 143),
                (-8, 55, 86, 36, 136), (6, 58, 85, 35, 137),
                (20, 58, 85, 35, 138), (36, 54, 85, 38, 133),
                (52, 44, 85, 46, 123), (64, 31, 85, 58, 112), (71, 17, 85, 71, 100)]
    rows = {}
    n = 24
    sectors = list(range(n))
    if low:
        sectors = [i for i in sectors if i not in (5, 7, 9, 11, 13, 15, 17, 19)]
    front = point((0, -74, 101))
    back = point((0, 74, 85))

    def face_uv(idx):
        x, _, z = xyz[idx]
        return 512+4.72*x, 183+4.72*(z-100)

    for y, width, centre, bottom, top in stations:
        row = {}
        for i in sectors:
            if y in (-23, 36) and min(i, n-i) in (2, 3):
                continue
            a = pi*(i/12-1)
            rz = top-centre if cos(a) > 0 else centre-bottom
            row[i] = point((width*sin(a), y, centre+rz*cos(a)))
        rows[y] = row
        for k, i in enumerate(sectors):
            j = sectors[(k+1) % len(sectors)]
            u0 = 16+992*i/n
            u1 = 16+992*(j or n)/n
            if y == -71:
                tri = (front, row[i], row[j])
                patch(tri, [face_uv(t) for t in tri])
                continue
            if y in (-23, -8, 36, 52) and i in (1, 2, 3, 20, 21, 22):
                continue
            quad = (prev[i], prev[j], row[j], row[i])
            v0, v1 = 410+2.47*(py+45), 410+2.47*(y+45)
            if y <= -45:
                patch(quad, [face_uv(t) for t in quad])
            else:
                patch(quad, [(u0, v0), (u1, v0), (u1, v1), (u0, v1)])
            if y == 71:
                tri = (back, row[i], row[j])
                patch(tri, [(287+2.6*xyz[t][0], 77+2.6*(xyz[t][2]-85)) for t in tri])
        prev, py = row, y

    for side in (-1, 1):
        u = 15 if side < 0 else 797
        for k, (y0, y, y1) in enumerate(((-37, -23, -8), (20, 36, 52))):
            arc = [(i, y0) for i in (1, 2, 3, 4)]+[(4, y)]
            arc += [(i, y1) for i in (4, 3, 2, 1)]+[(1, y)]
            prev = [rows[yy][-side*i % n] for i, yy in arc]
            # Round the belly opening into the shoulder of the leg. A rectangular
            # cut would fold sharply back on itself along the inside of the hoof.
            for j, idx in enumerate(prev):
                a = pi*(j-4)/5
                x, yy, z = xyz[idx]
                x1, y1_arc = 27+18*cos(a), y+17*sin(a)
                xyz[idx] = (.2*x+.8*side*x1, .2*yy+.8*y1_arc, z+.35*(x1-abs(x)))
            v = 17+192*k
            foot = [(13.8, 31.5, 67), (11.3, 26.4, 88), (9.4, 24.82, 101)]
            if low:
                foot = [foot[0], foot[2]]
            pv = v
            for r, z, dv in foot:
                ring = []
                for j, start in enumerate(prev):
                    a = pi*(j-4)/5
                    x = side*(27+r*cos(a))
                    zz = z+.22*(xyz[start][2]-36) if dv == 67 else z
                    ring.append(point((x, y+r*sin(a), zz)))
                band(prev, ring, u, pv, 212, v+dv)
                prev, pv = ring, v+dv
            c = point((side*27, y, z))
            for i in range(10):
                patch((ring[i], ring[(i+1) % 10], c),
                      [(u+21.2*i, pv), (u+21.2*(i+1), pv), (u+21.2*(i+.5), pv+24)])

    # Oblique spirals reveal the gold from the front as well as in profile.
    # The thick roots emerge from inside the forehead, tapering to rolled tips.
    path = [(15, -43, 131, 9), (24, -41, 136, 10.5), (32, -37, 139, 11.2),
            (39, -30, 138, 11.3), (44, -23, 134, 11.1), (48, -18, 126, 10.7),
            (50, -16, 118, 10.6), (51, -17, 110, 10.1), (50, -21, 104, 9.6),
            (48, -27, 100, 9.1), (46, -34, 99, 8.6), (44, -41, 100, 8.1),
            (42, -47, 104, 7.6), (41, -50, 110, 7.1), (41, -50, 116, 6.6),
            (43, -47, 121, 6.0), (46, -42, 123, 5.55), (49, -38, 123, 5.1),
            (52, -34, 121, 4.7), (53, -33, 117, 4.37), (52, -34, 113, 3.8),
            (50, -37, 111.5, 3.12), (48, -40, 112.5, 2.1)]
    for side in (-1, 1):
        u = 24 if side < 0 else 530
        count = 6 if low else 8
        for j, pos in enumerate(path):
            if low and j in (4, 7, 10, 13, 16, 19, 21):
                continue
            centre = np.array(pos[:3])
            axis = np.subtract(path[min(j+1, len(path)-1)][:3], path[max(0, j-1)][:3])
            axis = axis/np.linalg.norm(axis)
            up = np.cross(axis, (.88, -.47, .05))
            up /= np.linalg.norm(up)
            out = np.cross(up, axis)
            ring = []
            for i in range(count):
                a = 2*pi*i/count
                x, y, z = centre+pos[3]*(out*cos(a)+up*sin(a))
                ring.append(point((side*x, y, z)))
            w = u+21*j
            if j:
                for i in range(count):
                    t = (i+1) % count
                    va, vb = 741+100*i/count, 741+100*(i+1)/count
                    patch((prev[i], prev[t], ring[t], ring[i]), [(pw, va), (pw, vb), (w, vb), (w, va)])
            if j in (0, len(path)-1):
                p = centre+axis*(1.12 if j else -1.7)
                c = point((side*p[0], p[1], p[2]))
                for i in range(count):
                    v = 741+100*i/count
                    patch((ring[i], ring[(i+1) % count], c),
                          [(w, v), (w, v+100/count), (w+(10 if j else -10), v+50/count)])
            prev, pw = ring, w

    # Radiused lacquer edges and a flat land for the porcelain feet.
    def lacquer(cx, cy, w, h, radius, profile, k):
        for index, (z, inset) in enumerate(profile):
            ring = []
            for corner in range(4):
                for step in range(2 if k or low else 3):
                    a = (corner+step/(1 if k or low else 2))*pi/2
                    x = (w-radius)*(1 if corner in (0, 3) else -1)+(radius-inset)*cos(a)
                    y = (h-radius)*(1 if corner in (0, 1) else -1)+(radius-inset)*sin(a)
                    ring.append(point((cx+x, cy+y, z)))
            v = (927+2.8*z if k else 864+2.8*(z-9))
            u, span = (350+163*(k-1), 141) if k else (350, 657)
            if index:
                band(prev, ring, u, pv, span, v)
            if index in (0, len(profile)-1):
                centre = point((cx, cy, z))
                if k:
                    a, b, scale = u+(106 if index else 36), 991, 1.66
                else:
                    a, b, scale = (246 if index else 86), 933, .98
                for j, idx in enumerate(ring):
                    tri = (idx, ring[(j+1) % len(ring)], centre)
                    patch(tri, [(a+scale*(xyz[t][0]-cx), b+scale*(xyz[t][1]-cy)) for t in tri])
            prev, pv = ring, v

    deck = [(9, 2.4), (9.7, .68), (11.4, 0), (22.6, 0), (24.3, .68), (25, 2.4)]
    lacquer(0, 0, 69, 78, 6, [deck[i] for i in (0, 2, 3, 5)] if low else deck, 0)
    for k, (x, y) in enumerate(((-49, -59), (49, -59), (-49, 59), (49, 59)), 1):
        lacquer(x, y, 11, 11, 3, [(0, 1.5), (1.5, 0), (10, 0)], k)
    return xyz, faces, charts


def hulls():
    yield [(x, y, z) for x in (-69, 69) for y in (-78, 78) for z in (9, 25)]
    for x in (-49, 49):
        for y in (-59, 59):
            yield [(x+i, y+j, z) for i in (-11, 11) for j in (-11, 11) for z in (0, 9)]
    yield [(side*x, y, z) for side in (-1, 1) for x, y, z in
           [(37, -35, 25), (37, 48, 25), (58, 15, 85), (42, 54, 108),
            (18, 71, 85), (18, -70, 104), (54, -28, 116), (32, -31, 148), (12, 15, 136)]]


def flat(poly, chart):
    return abs(poly.normal.z) > .99999 or (chart[poly.loop_start].vector.y > 852 and
                                            max(abs(poly.normal.x), abs(poly.normal.y)) > .99999)


def painting():
    v, u = np.mgrid[:SIZE, :SIZE].astype(np.float32)+.5
    rand = np.random.default_rng(1104).random(u.shape, dtype=np.float32)-.5
    mottle = np.sin(.073*u+.28*np.sin(.17*v))*np.sin(.092*v+.51*np.sin(.16*u))
    tint = 1+.013*mottle+.026*rand
    rgb = tint[..., None]*np.array((.921, .810, .663), np.float32)
    rough = .232+.014*mottle+.041*rand
    metallic = np.zeros_like(u)
    height = .008*mottle+.012*rand
    # The face is front-projected in millimetres, with a ceramic underglaze.
    x, z = abs(u-512)/4.72, 100+(v-183)/4.72
    eye = np.hypot((x-19+.24*(z-113))/2.82, (z-113)/3.54)
    black = np.clip(5.3*(1.09-eye), 0, 1)
    rgb += black[..., None]*(np.array((.017, .009, .006))-rgb)
    rough -= .079*black
    height += .19*black

    def stroke(a, b, radius):
        dx, dz = b[0]-a[0], b[1]-a[1]
        t = np.clip(((x-a[0])*dx+(z-a[1])*dz)/(dx*dx+dz*dz), 0, 1)
        d = np.hypot(x-a[0]-t*dx, z-a[1]-t*dz)
        return np.clip((radius-d)*4.72+.5, 0, 1)

    ochre = np.maximum(stroke((0, 100), (4.1, 102.8), 1.04), stroke((0, 101), (2.8, 102.5), 1.05))
    line = np.maximum(stroke((0, 96), (0, 100), .41), stroke((0, 96), (3.37, 94.52), .36))
    rgb += np.maximum(ochre, line)[..., None]*(np.array((.175, .056, .016))-rgb)
    height += .05*(line+ochre)
    # Fine brush bands follow the taper of the horns.
    gold = (v > 733) & (v < 852)
    ridges = np.cos(.157*u+.73*np.sin(.063*(v-741)))
    rgb[gold] = (tint+.034*ridges)[gold, None]*np.array((.799, .448, .143))
    metallic[gold] = .86
    rough[gold] = (.316+.028*ridges+.118*rand)[gold]
    height[gold] = (.04*ridges+.046*rand)[gold]
    red = v >= 852
    rgb[red] = (1+.032*mottle+.05*rand)[red, None]*np.array((.433, .039, .019))
    rough[red] = (.223+.014*mottle+.039*rand)[red]
    dy, dx = np.gradient(height)
    return np.dstack((rgb.clip(0, 1), metallic)), np.dstack((.5-dx, .5-dy, np.ones_like(u), rough))


def material():
    mat = bpy.data.materials.new("Porcelain, gilt and vermilion lacquer")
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
        image = bpy.data.images.new("Year of the Sheep " + channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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
    uv = bm.loops.layers.float_vector.new("sheep_layout")
    verts = [bm.verts.new(tuple(.001*x for x in p)) for p in xyz]
    for face, coords in zip(faces, charts, strict=True):
        row = {verts[i]: xy for i, xy in zip(face, coords, strict=True)}
        for loop in bm.faces.new(list(row)).loops:
            loop[uv] = (*row[loop.vert], 0)
    obj = new_mesh_object("Year of the Sheep", bm, mat, auto_smooth_deg=72, weighted_normal=False)
    return obj


def build():
    return {"objects": [form(material())]}


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    chart = mesh.attributes["sheep_layout"]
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
