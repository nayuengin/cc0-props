"""Turned walnut hall tree with four brass returns and a cast iron foot."""
from math import asin, atan2, cos, dist, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import make_beveled_box, make_lathe, new_mesh_object

PROP_META = {
    "id": "floor-coat-rack", "category": "office", "budget_tier": "furniture", "tex_res": 2048,
    "name_ja": "木製のポールハンガー", "name_en": "Walnut Coat Stand",
    "tags": ["オフィス", "事務所", "玄関", "クローク", "コート掛け", "ハンガー", "木製", "真鍮", "鉄",
             "office", "entrance", "coat rack", "hall tree", "coat stand", "walnut", "brass", "iron"],
    "description_ja": "高さ174cmのポールハンガーです。直径59cmの黒い鉄製台座にくるみ材の丸柱を立て、真鍮のフック4本を3段に分けて取り付けました。",
    "description_en": "A turned walnut coat stand with four curved brass hooks at three heights. It stands 174 cm tall on a black cast iron base 59 cm across.",
    "collider_mode": "compound", "ao_samples": 256, "studio_backdrop": (.335, .344, .351),
    "closeup_targets": [
        ("Paired hooks", (0, 0, 1.556), (.227, -.593, .198)),
        ("Brass shoe", (-.048, -.048, 1.190), (.078, -.218, .094)),
        ("Hook return", (.225, .061, .969), (-.012, -.174, .088)),
        ("Base socket", (0, -.04, .093), (-.197, -.286, .124)),
        ("Ground", (-.206, -.192, .029), (-.158, -.119, -.086)),
    ],
    "cross_sections": [("Pair of hooks", "Z", 1.542), ("Post seat", "X", .003)],
}
SIZE = PROP_META["tex_res"]
# Hook height, direction around the stem, radial distance to the upturned end.
HOOKS = [(930, pi/12, 231), (1190, 5*pi/4, 232), (1540, 13*pi/12, 229), (1540, -pi/12, 229)]
# A 64 mm cylindrical section at each bracket accepts the curved brass shoe.
PROFILE = [
    (51, 76), (51, 104), (52, 309), (50, 406), (44.5, 473),
    (43.5, 479), (48, 482), (52.5, 489), (54.2, 502), (52, 518), (47, 525),
    (43.5, 527), (43.5, 532), (49, 553), (51, 593), (49.6, 787), (50, 898), (50, 962),
    (49, 1118), (47, 1146), (47, 1151), (51.4, 1154), (53, 1158), (53, 1222),
    (51.4, 1226), (47, 1229), (47, 1234), (51, 1245), (52, 1292), (46.3, 1470),
    (45.7, 1497), (51.5, 1503), (53, 1508), (53, 1572), (51.5, 1577), (45, 1580),
    (45, 1585), (49, 1604), (53, 1719), (52.4, 1730), (49.5, 1736), (42, 1740),
]


def tree(low=False):
    points, faces, uv = [], [], []

    def add(p):
        points.append(p)
        return len(points)-1

    def patch(f, coords):
        faces.append(f)
        uv.append([(u/SIZE, v/SIZE) for u, v in coords])

    def band(a, b, u, width, v0, v1, skip=()):
        for i in range(len(a)):
            if i in skip:
                continue
            j = (i+1) % len(a)
            l, r = u+width*i/len(a), u+width*(i+1)/len(a)
            patch((a[i], a[j], b[j], b[i]), [(l, v0), (r, v0), (r, v1), (l, v1)])

    def bridge(a, b, outer, inner):
        # Match edge midpoints on each outline to the next available vertex.
        events = []
        for k, ring in enumerate((outer, inner)):
            for i in range(len(ring)):
                t = ring[i-1]
                events.append(((t+.5*((ring[i]-t) % tau)) % tau, k, i))
        events.sort()
        i, j = [next(v for _, s, v in reversed(events) if k == s) for k in (0, 1)]
        for _, side, k in events:
            if side:
                yield a[i], b[k], b[j]
                j = k
            else:
                yield a[i], a[k], b[j]
                i = k

    def disk(a, u, v, scale, z, b=None, flip=False):
        def angle(i):
            return atan2(points[i][1], points[i][0]) % tau

        if b is None:
            c = add((0, 0, z))
            triangles = [(a[j-1], a[j], c) for j in range(len(a))]
        else:
            triangles = bridge(a, b, list(map(angle, a)), list(map(angle, b)))
        for tri in triangles:
            if flip:
                tri = tri[::-1]
            patch(tri, [(u+scale*points[i][0], v+scale*points[i][1]*(-1 if flip else 1)) for i in tri])

    def ring(r, z, n):
        return [add((r*cos(pi/2+tau*k/n), r*sin(pi/2+tau*k/n), z)) for k in range(n)]

    # Flat non-slip pad, rolled rim, cast top and recessed collar.
    for j, (r, z, v) in enumerate([
        (278, 0, 858), (280, 1.6, 861), (280, 4, 864), (289, 4, 872), (293.3, 5.8, 876),
        (295, 10, 881), (295, 69, 940), (294.1, 72.5, 944), (291.6, 75, 947), (287, 76, 952)
    ]):
        row = ring(r, z, 36 if low else 64)
        if j:
            band(last, row, 606, 1414, old, v)
        else:
            disk(row, 1729, 344, .978, z, flip=True)
        last, old = row, v

    n = 24 if low else 48
    pole = ring(*PROFILE[0], n)
    for r, z in [(79, 76), (76, 74.5), (71, 74.5), (68.5, 76), (64, 77.5), (54, 77.5)]:
        row = ring(r, z, n)
        disk(last, 1009, 427, 1.377, z, row)
        last = row
    disk(last, 1009, 427, 1.377, 76, pole)
    last, v = pole, 21
    holes = []
    for j, (r, z) in enumerate(PROFILE[1:]):
        lower = PROFILE[j]
        row = ring(r, z, n)
        end = v+dist(lower, (r, z))*1.016
        skip = set()
        for h, a, length in HOOKS:
            if z != h+32:
                continue
            mid = int(round(n*(a-pi/2)/tau)) % n
            steps = n//8
            # Cut a window only in the cylindrical portion of the turned stem.
            run = range(mid-steps, mid+steps+1)
            skip.update(range(mid-steps, mid+steps))
            coords = {line[k]: (20+536*k/n, y) for line, y in ((last, v), (row, end)) for k in run}
            rim = [last[k] for k in run]+[row[k] for k in reversed(run)]
            holes.append((h, a, length, r, mid, .5*(end+v), rim, coords))
        band(last, row, 20, 536, v, end, skip)
        last, v = row, end
    disk(last, 291, 1928, 1.91, 1740)

    # One radial sweep per hook. The first ring follows the curved post;
    # the ridge, turned flange, straight arm and elbow share their vertices.
    count = 10 if low else 16
    angles = [tau*k/count for k in range(count)]
    for index, (z, a, length, r, mid, v, rim, coords) in enumerate(holes):
        u = 20+536*mid/n

        def local(x, y, h):
            return add((x*cos(a)-y*sin(a), x*sin(a)+y*cos(a), z+h))

        shoe = []
        for t in angles:
            s = asin(23.8*cos(t)/r)
            h = 23.8*sin(t)
            i = local(r*cos(s), r*sin(s), h)
            shoe.append(i)
            coords[i] = (u+536*s/tau, v+1.016*h)

        def polar(i):
            x, y = coords[i]
            return atan2(y-v, x-u) % tau

        for tri in bridge(rim, shoe, list(map(polar, rim)), list(map(polar, shoe))):
            patch(tri, [coords[i] for i in tri])

        # Cross sections rotate with the bend so that the end remains circular.
        profile = [(r+3, 0, 0, 23.8, 1004), (r+5, 0, 0, 22.4, 1013), (r+5, 0, 0, 18.9, 1025),
                   (r+8, 0, 0, 16.1, 1038), (length-25, 0, 0, 16.1, 1500)]
        cuts = 4 if low else 7
        for k in range(1, cuts+1):
            angle = pi*.5*k/cuts
            profile.append((length-25+25*sin(angle), 25-25*cos(angle), angle, 16.1, 1500+139*k/cuts))
        profile.extend([(length, 70, pi/2, 16.1, 1800), (length, 74, pi/2, 14.9, 1816),
                        (length, 76, pi/2, 11.5, 1830)])
        offset = 607+357*index
        last, old = shoe, 981
        for x, h, angle, radius, v in profile:
            row = [local(x-radius*sin(t)*sin(angle), radius*cos(t), h+radius*sin(t)*cos(angle))
                   for t in angles]
            band(last, row, offset, 327, old, v)
            last, old = row, v
        centre = local(length, 0, 76)
        tex = [(offset+163-56*sin(t), 1930+56*cos(t)) for t in angles]
        for k in range(count):
            patch((row[k-1], row[k], centre), [tex[k-1], tex[k], (offset+163, 1930)])
    return points, faces, uv


def timber_maps():
    v, u = np.indices((SIZE, SIZE), dtype=np.float32)+.5
    rng = np.random.default_rng(873)
    noise = rng.random(v.shape, dtype=np.float32)-.5
    # Black cast iron. The turned top of the disc meets the foot of the post
    # in a shallow, machined circular rebate.
    rough = .344+.085*noise
    metal = np.full_like(v, .315)
    height = .079*noise
    colour = (1+.084*noise[..., None])*np.array((.043, .041, .038), np.float32)
    dist_mm = np.hypot(u-1009, v-427)/1.377
    socket = dist_mm < 80
    colour[socket] *= (.69+.25*np.cos((dist_mm[socket]-62)*.35))[:, None]
    pad = ((u > 1424) & (v < 839)) | ((v > 842) & (v < 864))
    colour[pad] *= .44
    rough[pad] = .691+.131*noise[pad]
    metal[pad] = 0.
    height[pad] = .12*noise[pad]

    # Sample the same off-centre log at every turned radius, including the
    # end grain of the crown. Angles close precisely at the back of the post.
    wood = np.s_[:, :580]
    x, y = u[wood], v[wood]
    arc = [21.]
    for i in range(1, len(PROFILE)):
        arc.append(arc[-1]+dist(PROFILE[i-1], PROFILE[i])*1.016)
    radius = np.interp(y[:, 0], arc, [p[0] for p in PROFILE]).astype(np.float32)[:, None]
    h = np.interp(y[:, 0], arc, [p[1] for p in PROFILE]).astype(np.float32)[:, None]
    a = pi/2+tau*(x-20)/536
    dx = np.where(y > 1821, (x-291)/1.91, radius*np.cos(a))
    dy = np.where(y > 1821, (y-1928)/1.91, radius*np.sin(a))
    s = dx+47+3.37*np.sin(.009*h)+np.sin(.032*h+.018*dy)
    t = dy+39+4.46*np.cos(.013*h+.016*dx)+2.06*np.sin(.005*h)
    rings = np.hypot(s, t)+.9*np.sin(.05*h+.13*s+.25*t)+1.4*np.cos(.28*s-.06*t)
    wave = 1.38*rings+1.43*np.sin(.593*rings)
    pores = (.5+.5*np.sin(3.2*rings+.68*np.cos(.121*h+.55*t)))**7
    fine = noise[wood]
    growth = (.5+.5*np.cos(wave))**4
    grain = .997+.121*np.cos(.287*rings)-.236*growth+.11*fine-.102*pores
    colour[wood] = grain[..., None]*np.array((.314, .133, .060), np.float32)
    rough[wood] = .338+.052*fine+.048*growth
    metal[wood] = 0.
    height[wood] = .036*fine-.082*pores-.037*growth

    # Brushed sleeves and polished caps. Subtle turning marks follow each
    # section of the rising hook.
    brass = np.s_[966:, 580:]
    x, y = u[brass], v[brass]
    turn = np.where(y > 1871, np.hypot((x-770+178.5) % 357-178.5, y-1930), y)
    groove = np.exp(-((y-1019)/1.84)**2)
    turn = np.sin(2.71*turn)
    fine = noise[brass]
    gloss = .887+.059*fine+.017*turn-.294*groove
    colour[brass] = gloss[..., None]*np.array((.964, .605, .213), np.float32)
    metal[brass] = .916
    rough[brass] = .278+.047*fine+.018*turn+.084*groove
    height[brass] = .029*fine+.009*turn-.172*groove

    dy, dx = np.gradient(height)
    n = np.stack((-dx, -dy, np.ones_like(dx)), axis=-1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    return np.dstack((colour, metal)), np.dstack((.5+.5*n, rough))


def timber():
    mat = bpy.data.materials.new("Walnut, turned brass and black cast iron")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    normal = nt.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "UVMap"
    nt.links.new(normal.outputs[0], bsdf.inputs["Normal"])
    for pixels, channel, socket in zip(timber_maps(), ("Metallic", "Roughness"),
                                       (bsdf.inputs["Base Color"], normal.inputs["Color"])):
        image = bpy.data.images.new("Coat rack "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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


def rack(mat, low=False):
    points, faces, _ = tree(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    return new_mesh_object("Coat rack", bm, mat, auto_smooth_deg=46, weighted_normal=False)


def build():
    return {"objects": [rack(timber())]}


def collision_parts():
    yield "disc", [(291, 0), (291, 76)], 16
    yield "disc", [(51, 76), (51, 1740)], 8
    for z, a, length in HOOKS:
        radius = .5*(length+33)
        yield "arm", (length-65, 31, 31), (radius*cos(a), radius*sin(a), z), a
        yield "arm", (32, 31, 88), (length*cos(a), length*sin(a), z+32), a


def build_colliders(col):
    bodies = []
    for i, (kind, profile, param, *angle) in enumerate(collision_parts(), 1):
        name = f"UCX_floor-coat-rack_{i:02d}"
        if kind == "disc":
            body = make_lathe(name, [(r*.001, h*.001) for r, h in profile], param,
                              close_bottom=True, close_top=True, col=col)
        else:
            body = make_beveled_box(name, tuple(v*.001 for v in profile), tuple(v*.001 for v in param),
                                    rotation=(0, 0, angle[0]), bevel=0, col=col)
        body.modifiers.clear()
        bodies.append(body)
    return bodies


def post_normal(x, y, z):
    # Keep the cylindrical shading uninterrupted at the four cut-outs.
    # Blend into the turned shoulders at the top and bottom of each socket.
    if all(abs(z-h) > 32.001 for h, _, _ in HOOKS):
        return (0., 0., 0.)
    slope = 0.
    for i, (_, height) in enumerate(PROFILE):
        if abs(z-height) < .001:
            r, h = PROFILE[i]
            r0, h0 = PROFILE[i-1]
            r1, h1 = PROFILE[i+1]
            slope = .5*(atan2(r-r0, h-h0)+atan2(r1-r, h1-h))
            break
    scale = cos(slope)/(x*x+y*y)**.5
    return x*scale, y*scale, -sin(slope)


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv = tree(low)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    charts = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    normals = [(0., 0., 0.)]*len(mesh.loops)
    for f in mesh.polygons:
        chart = charts[frozenset(f.vertices)]
        level = len({points[i][2] for i in f.vertices}) == 1
        z = points[f.vertices[0]][2]
        for loop, vertex in zip(f.loop_indices, f.vertices):
            for layer in mesh.uv_layers:
                layer.data[loop].uv = chart[vertex]
            if level and z in (0, 4, 74.5, 76, 77.5, 1740):
                normals[loop] = (0, 0, -1 if z <= 4 else 1)
            elif chart[vertex][0]*SIZE < 580:
                normals[loop] = post_normal(*points[vertex])
    mesh.normals_split_custom_set(normals)
    mesh.update()


def layout_lod1_uv0(lod1_objs):
    target = lod1_objs[0]
    reduced = rack(target.data.materials[0], low=True)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, low=True)
