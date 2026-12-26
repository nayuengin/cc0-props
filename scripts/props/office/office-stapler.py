"""Forest-green stapler with a steel magazine and twin clinching grooves."""
from math import cos, dist, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object

PROP_META = {
    "id": "office-stapler", "category": "office", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "緑の卓上ホチキス", "name_en": "Green Desk Stapler",
    "tags": ["オフィス", "事務所", "文具", "ホチキス", "ホッチキス", "ステープラー", "卓上", "緑",
             "office", "stationery", "desk", "stapler", "staples", "green"],
    "description_ja": "深緑のハンドルと黒いゴム足が付いた、長さ14cmのホチキスです。鋼製の針入れには残量を確認できる小窓があり、受け板には針を曲げる溝が2本あります。",
    "description_en": "A 14 cm desk stapler with a forest-green handle, black rubber feet, a steel magazine with two inspection windows and a grooved anvil.",
    "collider_mode": "boxes", "ao_samples": 512, "studio_backdrop": (.364, .34, .309),
    "closeup_targets": [
        ("Clincher", (-.055, 0, .014), (-.052, -.041, .024)),
        ("Magazine", (-.046, -.011, .029), (-.018, -.061, -.008)),
        ("Pivot", (.049, -.017, .036), (.028, -.061, .021)),
        ("Foot", (.054, .007, .002), (.027, .051, -.017)),
    ],
    "cross_sections": [("Fastener path", "Y", .001), ("Hinge", "X", .0492)],
}
SIZE = PROP_META["tex_res"]


def stapler(low=False):
    points, faces, uv = [], [], []
    steps = 1 if low else 2

    def add(p):
        points.append(p)
        return len(points)-1

    def patch(f, coords):
        faces.append(f)
        uv.append([(u/SIZE, v/SIZE) for u, v in coords])

    def rect(cx, cy, w, h, r, depth, axis=2, n=steps):
        # Horizontal rings face up. The other rings face the front or the rear.
        row = []
        for k, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
            for j in range(n+1):
                t = pi+.5*pi*(k+j/n)
                x, y = cx+sx*(w-r)+r*cos(t), cy+sy*(h-r)+r*sin(t)
                p = (x, y, depth) if axis == 2 else (axis*x, -axis*depth, y)
                row.append(add(p))
        return row

    def plane(x, y, scale, axis=2, cx=0, cy=0, reverse=False):
        def project(i):
            a, b, z = points[i]
            if axis != 2:
                a, b = axis*a, z
            return x+scale*(a-cx), y+scale*(cy-b if reverse else b-cy)

        def draw(f):
            if reverse:
                f = f[::-1]
            patch(f, [project(i) for i in f])
        return draw

    def plate(a, b, draw):
        for i in range(len(a)):
            draw((a[i-1], a[i], b[i], b[i-1]))

    def cap(row, p, draw):
        centre = add(p)
        for j in range(len(row)):
            draw((row[j-1], row[j], centre))

    def bridge(a, b, draw, axis=1):
        # Stitch the two perimeters from their closest pair. Select the
        # shortest diagonals among paths whose triangles all face outward.
        def xy(i):
            x, y, z = points[i]
            return (x, y) if axis == 2 else (x, z)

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

    def band(a, b, x, width, v0, v1, guide=None, skip=(), path=None):
        walk = path if path is not None else list(range(len(a)))+[0]
        edges = list(zip(walk, walk[1:]))
        src = a if guide is None else guide
        length = [0.]
        for i, j in edges:
            length.append(length[-1]+dist(points[src[i]], points[src[j]]))
        for k, (i, j) in enumerate(edges):
            if i in skip:
                continue
            q, r = [x+width*d/length[-1] for d in length[k:k+2]]
            if b[j] == b[i]:
                patch((a[i], a[j], b[i]), [(q, v0), (r, v0), ((q+r)/2, v1)])
            else:
                patch((a[i], a[j], b[j], b[i]), [(q, v0), (r, v0), (r, v1), (q, v1)])

    def split(row, axis, value):
        result, cuts = [[], []], {}
        for i, j in zip(row, row[1:]+row[:1]):
            a, b = points[i], points[j]
            result[a[axis] > value].append(i)
            if (a[axis]-value)*(b[axis]-value) < 0:
                t = (value-a[axis])/(b[axis]-a[axis])
                point = add(tuple(x+t*(y-x) for x, y in zip(a, b)))
                cuts[i] = point
                result[0].append(point)
                result[1].append(point)
        row[:] = [p for i in row for p in ([i, cuts[i]] if i in cuts else [i])]
        return result

    def inset(profile, radius):
        def normal(a, b):
            length = dist(a, b)
            return (a[1]-b[1])/length, (b[0]-a[0])/length

        for a, b, c in zip(profile[-1:]+profile[:-1], profile, profile[1:]+profile[:1]):
            u, v = normal(a, b), normal(b, c)
            scale = radius/(1+u[0]*v[0]+u[1]*v[1])
            yield b[0]+scale*(u[0]+v[0]), b[1]+scale*(u[1]+v[1])

    # Inset strips of rubber turn up into the underside of the tray.
    base = [(68, 18, 4.3, 1.6, 521), (70, 20, 6.3, 3, 529),
            (70, 20, 6.3, 9.5, 551), (68.5, 18.5, 4.8, 11, 558)]
    for j, (w, h, r, d, v) in enumerate(base):
        row = rect(0, 0, w, h, r, d, n=2 if low else 4)
        cells = split(row, 0, -8)
        if j:
            band(prev, row, 12, 1000, level, v, guide)
        else:
            guide = row
            for k, cx in enumerate((-55, 55)):
                foot = rect(cx, 0, 6.6, 14, 3.6, d)
                bridge(cells[k], foot, plane(470, 635, 3.2, reverse=True), 2)
                down = plane(60+k*113, 624, 3.4, 2, cx, 0, True)
                flat = rect(cx, 0, 5.8, 13.2, 2.8, 0)
                plate(foot, flat, down)
                cap(flat, (cx, 0, 0), down)
        prev, level = row, v
    plinth = rect(0, 0, 65.2, 16.5, 4.1, 11, n=2 if low else 4)
    split(plinth, 0, -8)
    draw = plane(793, 440, 2.79)
    for j, (w, h, r, d) in enumerate(((64.2, 15.5, 3.1, 12.4), (63.4, 14.7, 2.3, 12.9))):
        upper = rect(0, 0, w, h, r, d, n=2 if low else 4)
        patches = split(upper, 0, -8)
        plate(plinth, upper, draw)
        if not j:
            band(row, plinth, 12, 1000, level, 566, guide)
        plinth = upper

    # The steel strike plate has a pair of transverse cups directly
    # below the outlet at the nose of the magazine.
    plate_cx = -47
    anvil = rect(plate_cx, 0, 15.2, 11.8, 3.6, 12.9)
    split(anvil, 1, 0)
    bridge(patches[0], anvil, draw, 2)
    steel = plane(824, 921, 7.6, 2, plate_cx, 0)
    top = rect(plate_cx, 0, 14.25, 10.85, 2.65, 14)
    sections = split(top, 1, 0)
    plate(anvil, top, steel)
    for i, y in enumerate((-4, 4)):
        seat = rect(-55, y, 1.26, 3.2, 1.05, 14)
        cup = rect(-55, y, .72, 2.64, .59, 13.22)
        bridge(sections[i], seat, steel, 2)
        plate(seat, cup, steel)
        cap(cup, (-55, y, 13.12), steel)

    # The arch is lofted between two bevelled side faces. Leave the
    # underside open where the stand and the magazine meet it.
    outline = [(-67, 37), (-61.55, 36), (-59, 35.85), (-23, 34.1), (12, 31.3),
               (21, 30), (57, 22.28), (61.2, 22.4), (64.2, 23.6), (66.44, 26.2),
               (67.5, 30.7), (67, 36.2), (65.6, 41.2), (63.1, 45.5), (58, 49.3),
               (49, 52.9), (32, 57.5), (12, 61.45), (-9, 64.3), (-28, 65.62),
               (-40, 66), (-49, 65.77), (-55, 65.05), (-60.55, 63.35),
               (-64.4, 60.4), (-66.3, 56.4), (-67.15, 51.7)]
    if low:
        outline = [p for i, p in enumerate(outline) if i not in (8, 11, 13, 16, 18, 21, 22, 25)]
    shoulder = [(11.5, 0, 46), (15.6, .97, 59), (17.16, 2.69, 67), (17.65, 4.68, 74)]
    if low:
        shoulder = [shoulder[j] for j in (0, 1, 3)]
    profile = [(y, r, 290-v) for y, r, v in reversed(shoulder)]
    profile += [(-y, r, 290+v) for y, r, v in shoulder]
    for j, (y, radius, v) in enumerate(profile):
        ring = [add((x, y, z)) for x, z in inset(outline, radius)]
        if j:
            gaps = (2, 3, 5) if j == len(shoulder) else ()
            band(prev, ring, 12, 1000, level, v, guide, gaps)
            if gaps:
                back, front = prev, ring
        else:
            guide = ring
        prev, level = ring, v
    for k, face in enumerate((ring, guide)):
        # Coaxial machined ends, set into circular recesses in the shell.
        view = plane(251+k*514, 104, 3.49, 1, 0, 44, k)
        steel = plane(800+135*k, 751, 9.8, 1, 49, 35, k)
        n = 10 if low else 20
        for j, (r, depth) in enumerate([(5.6, 17.65), (5, 17.07), (4.65, 18.88), (3.8, 19.6)]):
            pin = [add((49+r*cos(tau*i/n), (2*k-1)*depth, 35+r*sin(tau*i/n))) for i in range(n)]
            if j:
                plate(prev, pin, steel)
            else:
                cut = outline.index((12, 61.45))
                cap(face[:6]+face[cut:], (-24, (2*k-1)*17.65, 49), view)
                bridge(face[5:cut+1], pin, view)
            prev = pin
        cap(pin, (49, (2*k-1)*19.72, 35), steel)

    # A flared rear saddle joins the base to the underside of the hinge.
    stand = rect(35.6, 0, 26.9, 14, 3, 12.9)
    bridge(patches[1], stand, draw, 2)
    mount = [front[5], front[6], back[6], back[5]]
    sole = rect(36, 0, 24.9, 13.4, 2.25, 13.7)
    bevel = rect(37.4, 0, 22.83, 12.78, 1.66, 16.4)
    band(stand, sole, 13, 522, 395, 401, stand)
    band(sole, bevel, 13, 522, 401, 414, stand)
    bridge(bevel, mount, plane(350, 459, 2.5, 2, 37.4, 0), 2)

    # A folded lip, two recessed staple-level windows and the outlet.
    anchor = [front[2], front[3], front[4], front[4], back[4],
              back[4], back[3], back[2], back[2], front[2]]
    contour = [(-58, -11.5), (-23, -11.5), (11, -11.5), (12, -10.5), (12, 10.5),
               (11, 11.5), (-23, 11.5), (-58, 11.5), (-59, 10.5), (-59, -10.5)]
    rim = [add((x, y, points[i][2]-.82)) for (x, y), i in zip(contour, anchor)]
    band(rim, anchor, 12, 620, 712, 719)
    ledge = [add((x, y, 22.32-.032*(x+59))) for x, y in contour]
    band(ledge, rim, 12, 620, 727, 764, rim, (0, 1, 5, 6))
    for k, ids in enumerate(((0, 1, 2), (7, 6, 5))):
        outer = [ledge[i] for i in ids]+[rim[i] for i in reversed(ids)]
        side = plane(167+331*k, 808, 4.13, 1, -23.5, 28, k)
        for j, (d, w, h, r) in enumerate(((11.5, 4.63, 1.7, 1.42), (10.37, 4.13, 1.19, 1.04))):
            slot = rect(-48, 28.5, w, h, r, (1-2*k)*d, 1)
            if j:
                plate(prev, slot, side)
            else:
                bridge(outer, slot, side)
            prev = slot
        cap(slot, (-48, (2*k-1)*d, 28.5), side)
    outlet = [add((x, y, 21.32-.032*(x+59))) for x, y in
              [(-57.4, -10.6), (-23, -10.6), (10.4, -10.6), (10.9, -10.1), (10.9, 10.1),
               (10.4, 10.6), (-23, 10.6), (-57.4, 10.6), (-57.9, 10.1), (-57.9, -10.1)]]
    band(outlet, ledge, 12, 620, 859, 867, rim)
    bottom = plane(337, 945, 6, 2, -23.5, 0, True)
    lip = rect(-55, 0, 1.25, 7.74, .64, 21.192)
    for i in lip:
        x, y, z = points[i]
        points[i] = (x, y, z-.032*(x+55))
    gap = rect(-55, 0, .76, 7.13, .44, 24.2)
    bridge(outlet, lip, bottom, 2)
    plate(lip, gap, bottom)
    cap(gap, (-55, 0, 24.2), bottom)
    return points, faces, uv


def enamel_maps():
    rng = np.random.default_rng(82634)
    v, u = np.indices((SIZE, SIZE), dtype=np.float32)+.5
    noise = rng.random(u.shape, dtype=np.float32)-.5
    grain = noise+np.roll(noise, 1, 0)+np.roll(noise, 1, 1)
    colour = np.array((.024, .124, .076), np.float32)*(1+.032*grain[..., None])
    metal = np.full_like(v, .049)
    height = .028*noise+.011*grain
    # Smoother on the crown of the lever, where the fingers rest.
    crown = np.exp(-((v-290)/36)**2-((u-790)/169)**2)
    rough = .278+.029*noise-.068*crown
    rubber = (v > 500) & (v < 705)
    colour[rubber] = np.array((.027, .026, .029), np.float32)*(1+.132*noise[rubber, None])
    metal[rubber] = 0
    rough[rubber] = .646+.11*noise[rubber]
    height[rubber] = .178*noise[rubber]

    # Fine longitudinal strokes on the folded steel and turned pivot caps.
    steel = (v >= 705) | ((v >= 682) & (u > 715))
    rings = ((v < 818) & (u > 715))
    rad = np.hypot((u-732.5) % 135-67.5, v-751)
    brush = np.where(rings, np.sin(1.77*rad),
                     np.sin(1.573*v+.009*u)+.75*np.cos(2.83*v-.015*u))
    streak = .037*brush+.043*noise
    colour[steel] = np.array((.66, .638, .612), np.float32)*(1+streak[steel, None])
    metal[steel] = .866
    rough[steel] = .29+.737*streak[steel]
    height[steel] = .016*brush[steel]+.022*noise[steel]
    window = np.hypot(np.maximum(abs((u+99.685) % 331-165.5)-12, 0), v-808-2.065*np.sign(331-u))
    cut = np.clip((6-window)/2, 0, 1)*(u < 640)
    cut += np.clip(6-abs(u-148), 0, 1)*np.clip(44-abs(v-945), 0, 1)
    cut += .42*np.clip((9-abs(u-763))/4, 0, 1)*np.clip((24-abs(abs(v-921)-30))/5, 0, 1)
    cut += .54*rings*np.clip(1-abs(rad-49)/4, 0, 1)
    colour *= 1-.95*cut[..., None]
    rough += .204*cut
    dy, dx = np.gradient(height)
    normal = np.stack((-dx, -dy, np.ones_like(u)), axis=-1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    return np.dstack((colour, metal)), np.dstack((.5+.5*normal, rough))


def enamel():
    mat = bpy.data.materials.new("Forest enamel and tool steel")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    normal = nt.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "UVMap"
    nt.links.new(normal.outputs[0], bsdf.inputs["Normal"])
    for pixels, channel, socket in zip(enamel_maps(), ("Metallic", "Roughness"),
                                       (bsdf.inputs["Base Color"], normal.inputs["Color"])):
        image = bpy.data.images.new("Stapler "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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


def press(mat, low=False):
    points, faces, _ = stapler(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Stapler", bm, mat, auto_smooth_deg=52)
    apply_all_modifiers(obj)
    return obj


def build():
    boxes = [((0, 0, .00725), (.14, .04, .0113)),
             ((.039, 0, .019), (.043, .025, .013)),
             ((-.023, 0, .028), (.071, .023, .014)),
             ((-.015, 0, .046), (.102, .034, .025)),
             ((-.028, 0, .06225), (.057, .028, .0075)),
             ((.049, 0, .036), (.034, .034, .024))]
    for x in (-.055, .055):
        boxes.append(((x, 0, .0008), (.012, .026, .0016)))
    return {"objects": [press(enamel())], "collider_boxes": boxes}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv = stapler(low)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    charts = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    normals = [tuple(c.vector) for c in mesh.corner_normals]
    for f in mesh.polygons:
        chart = charts[frozenset(f.vertices)]
        _, y, z = points[f.vertices[0]]
        flat = ((abs(f.normal.y) > .999999 and round(abs(y), 3) in (11.5, 17.65, 20.))
                or (abs(f.normal.z) > .999999 and round(z, 3) in (1.6, 11, 12.9, 14)))
        for loop, vertex in zip(f.loop_indices, f.vertices):
            if flat:
                normals[loop] = tuple(f.normal)
            for layer in mesh.uv_layers:
                layer.data[loop].uv = chart[vertex]
    mesh.normals_split_custom_set(normals)
    mesh.update()


def layout_lod1_uv0(lod1_objs):
    target = lod1_objs[0]
    reduced = press(target.data.materials[0], low=True)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, low=True)
