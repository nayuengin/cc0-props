"""Desk tape dispenser with a wooden spool and a notched steel cutter."""
from math import cos, dist, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object

PROP_META = {
    "id": "desktop-tape-dispenser", "category": "office", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "木芯の卓上テープカッター", "name_en": "Desk Tape Dispenser with Wooden Spool",
    "tags": ["オフィス", "事務所", "文具", "テープカッター", "テープ台", "粘着テープ", "卓上", "緑",
             "office", "stationery", "desk", "tape", "dispenser", "wood", "green"],
    "description_ja": "丸みのある深緑のテープ台です。木の芯に巻いた直径8cmのテープを、細かなギザ刃まで引き出してあります。底には黒い滑り止めが2本付いています。",
    "description_en": "A dark teal desk dispenser with two rubber feet. A strip of tape runs from the 8 cm roll on a wood spool to a serrated steel cutter.",
    "collider_mode": "boxes", "ao_samples": 512, "studio_backdrop": (.364, .34, .309),
    "closeup_targets": [
        ("Serrations", (-.074, 0, .078), (-.047, -.027, .026)),
        ("Spindle", (.026, -.03, .066), (.018, -.07, .025)),
        ("Tape", (.012, -.022, .1), (-.048, -.045, .026)),
        ("Grip", (.06, 0, .002), (.027, .041, -.03)),
    ],
    "cross_sections": [("Axle", "X", .0265), ("Housing", "Y", -.005)],
}
SIZE = PROP_META["tex_res"]


def dispenser(low=False):
    points, faces, uv = [], [], []
    steps = 1 if low else 2

    def add(p):
        points.append(p)
        return len(points)-1

    def patch(f, coords):
        faces.append(f)
        uv.append([(u/SIZE, v/SIZE) for u, v in coords])

    def rect(cx, w, h, r, depth):
        row = []
        for k, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
            for j in range(steps+1):
                t = pi+.5*pi*(k+j/steps)
                x, y = cx+sx*(w-r)+r*cos(t), sy*(h-r)+r*sin(t)
                row.append(add((x, y, depth)))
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
            patch((a[i], a[j], b[j], b[i]), [(q, v0), (r, v0), (r, v1), (q, v1)])

    def inset(profile, radius):
        def normal(a, b):
            length = dist(a, b)
            return (a[1]-b[1])/length, (b[0]-a[0])/length

        for a, b, c in zip(profile[-1:]+profile[:-1], profile, profile[1:]+profile[:1]):
            u, v = normal(a, b), normal(b, c)
            scale = radius/(1+u[0]*v[0]+u[1]*v[1])
            yield b[0]+scale*(u[0]+v[0]), b[1]+scale*(u[1]+v[1])

    def fill(row, draw):
        # Remove short ears first, keeping all the edge subdivisions.
        def cross(i, j, k):
            x, _, z = points[i]
            u, _, v = points[j]
            a, _, b = points[k]
            return (u-x)*(b-z)-(v-z)*(a-x)

        ids = row[:]
        while len(ids) > 3:
            candidates = []
            for i, j, k in zip(ids[-1:]+ids[:-1], ids, ids[1:]+ids[:1]):
                if cross(i, j, k) <= 1e-6:
                    continue
                if all(min(cross(i, j, q), cross(j, k, q), cross(k, i, q)) < -1e-6
                       for q in ids if q not in (i, j, k)):
                    candidates.append((dist(points[i], points[k]), (i, j, k)))
            _, face = min(candidates)
            draw(face)
            ids.remove(face[1])
        draw(tuple(ids))

    def wheel(r, y):
        return [add((26+r*cos(tau*i/36), y, 64+r*sin(tau*i/36))) for i in spokes]

    # Four stations across the trough. The two pads and steel blade
    # replace panels in the centre section of the moulding.
    base = [(-63, 74), (-76, 74), (-78.1, 73.2), (-79, 71.1), (-80, 9),
            (-79.3, 6.1), (-77.4, 3.9), (-74, 2.3), (0, 2.3), (73, 2.3),
            (76.7, 3.3), (79.1, 5.5), (80, 8.4), (76.6, 70),
            (75.8, 73.2), (74.1, 75.3), (71.6, 76), (68, 76)]
    inner = [(70.1, 32), (68.4, 25), (64, 20), (57, 18), (-49, 18),
             (-55, 19.7), (-58.1, 24.6), (-60, 42)]
    if low:
        base = [p for i, p in enumerate(base) if i not in (2, 5, 10, 14)]
        inner = inner[::2]
    left = base.index((-74, 2.3))
    count = len(base)
    for j, y in enumerate((26, 22, -22, -26)):
        row = [add((x, y, z)) for x, z in base+inner]
        if j == 0:
            rear = row
        else:
            skip = (0, left, left+1) if j == 2 else ()
            band(prev, row, 12, 1000, 476-2*last, 476-2*y, rear, skip)
            if j == 2:
                seats = (row, prev)
        prev, last = row, y
    # Split the bottom chart at the same positions as the wall chart.
    depths = [0.]
    for a, b in zip(rear, rear[1:]):
        depths.append(depths[-1]+dist(points[a], points[b]))
    length = depths[-1]+dist(points[rear[-1]], points[rear[0]])
    for k, x in enumerate((-60, 60)):
        i = left+k
        floor = [seats[0][i], seats[0][i+1], seats[1][i+1], seats[1][i]]
        sole = rect(x, 7.4, 18.6, 3, 2.3)
        flat = rect(x, 6.6, 17.8, 2.2, 0)

        def draw(f):
            patch(f[::-1], [(12+1000*(depths[i]+points[p][0]-base[i][0])/length, 476-2*points[p][1])
                            for p in f[::-1]])

        for corner in range(4):
            first = (steps+1)*corner
            next_corner = (corner+1) % 4
            for p in range(first, first+steps):
                draw((floor[corner], sole[p+1], sole[p]))
            draw((floor[corner], floor[next_corner], sole[(steps+1)*next_corner], sole[first+steps]))
        bottom = plane(795+97*k, 966, 2.35, 2, x, 0, True)
        plate(sole, flat, bottom)
        cap(flat, (x, 0, 0), bottom)

    # The exposed cap of the wooden spindle ends flush with the sloping
    # edge of the housing. Below that edge it sits in a semicircular seat.
    spokes = sorted([*range(0, 36, 2), 9]) if low else list(range(36))
    start, end = spokes.index(2), spokes.index(22)
    wave = [(57, 75.14), (49, 72.79)]
    for i in (spokes[start], spokes[end]):
        wave.append((26+18.5*cos(tau*i/36), 64+18.5*sin(tau*i/36)))
    wave += [(3, 46.4), (-8, 42), (-18, 39.3), (-31, 38.3), (-39, 39.4),
             (-46, 43.7), (-50, 49.3), (-56, 61), (-60.7, 71)]
    if low:
        wave = [p for i, p in enumerate(wave) if i not in (5, 7, 10, 12)]
    casing = base+wave
    a = count+2
    for k, side in enumerate((row, rear)):
        sign = 2*k-1
        neck = wheel(18.5, sign*26)
        wall = side[:count]+[add((x, sign*26, z)) for x, z in wave[:2]]
        wall += [neck[start], neck[end]]+[add((x, sign*26, z)) for x, z in wave[4:]]
        cheek = [wall[count-1]]+wall[count:a]+[neck[start]]+neck[:start][::-1]+neck[end:][::-1]
        cheek += wall[a+2:]+[wall[0]]+side[count:][::-1]
        fill(cheek, plane(209+k*402, 278, 2.0, 1, 0, 47, not k))
        stages = [(31, 0, 5), (33, .47, 11), (34.87, 1.36, 16), (36, 2.54, 22)]
        if low:
            stages = [stages[i] for i in (0, 1, 3)]
        prev, level = wall, 381
        for j, (d, r, offset) in enumerate(stages):
            rim = [add((x, sign*d, z)) for x, z in inset(casing, r)]
            v = 381-sign*offset
            if k:
                band(rim, prev, 12, 1000, v, level, wall, () if j else (a,))
            else:
                band(prev, rim, 12, 1000, level, v, wall, () if j else (a,))
            if j == 0:
                edge = rim
            prev, level = rim, v
        fill(rim, plane(250+k*520, 106, 2.65, 1, 0, 39, k))

        # Match the clip line between wood and resin to the exact chord.
        spindle = [edge[a]]+[add((points[p][0], sign*31, points[p][2])) for p in neck[start+1:end]]+[edge[a+1]]
        tip = [neck[start:end+1], spindle]
        if k:
            tip.reverse()
        band(*tip, 462, 226, 928+k*33, 948+k*33, path=range(len(spindle)))
        draw = plane(564+183*k, 652, 4.56, 1, 26, 64, k)
        cap(spindle, (26, sign*31, 64), draw)

        hub = wheel(18.5, sign*22.6)
        if k:
            band(neck, hub, 458, 248, 989, 1000)
        else:
            band(hub, neck, 458, 248, 912, 922)
        draw = plane(119+220*k, 652, 2.54, 1, 26, 64, k)
        prev = hub
        for r, d in ((19.35, 22.45), (20.1, 22.86), (38.95, 22.86), (40, 22)):
            coil = wheel(r, sign*d)
            plate(coil, prev, draw)
            prev = coil
        if not k:
            front = coil
    root = spokes.index(12)-1
    band(coil, front, 12, 691, 773, 902, skip=(root,))

    # A 7.5 mm length adheres to the shelf at z=78. Omit the hidden mating
    # surfaces; the two exposed sides show the steel/film interface.
    lips = []
    for k, seat in enumerate(seats):
        y = (2*k-1)*22
        blade = [seat[0]]+[add((x, y, z)) for x, z in
                           [(-66, 78), (-66, 79), (-73.5, 79), (-73.5, 78), (-75, 79.55), (-76, 76.5)]]
        blade.append(seat[1])
        lips.append(blade)
        cap(blade[:2]+blade[4:], (-73.6, y, 76), plane(178, 944+46*k, 4, 1, -71, 77, k))
        disc = coil if k else front
        side = plane(940, 596+96*k, 1.70, 1, -23, 90, k)
        side((disc[root+1], disc[root], blade[2], blade[1]))
        side((blade[1], blade[2], blade[3], blade[4]))
    near, far = lips
    patch((front[root], coil[root], far[2], near[2]), [(1012, 774), (1012, 901), (766, 901), (766, 774)])
    patch((near[2], far[2], far[3], near[3]), [(766, 774), (766, 901), (743, 901), (743, 774)])
    patch((coil[root+1], front[root+1], near[1], far[1]), [(435, 918), (435, 1011), (228, 1011), (228, 918)])

    # A short scalloped bevel runs along the cutting edge.
    teeth = 8 if low else 18
    cuts = 2*teeth
    edge = [near[5]]+[add((-75, 22*(2*i/cuts-1), 79.55+1.05*(i % 2))) for i in range(1, cuts)]+[far[5]]

    levels = {(-73.5, 78): 960, (-76, 76.5): 981, (-76, 74): 989}

    def facet(face):
        patch(face, [(79+3*points[i][1], levels.get(points[i][::2], 970)) for i in face])

    for j, t, s in ((4, 3, 1), (6, 7, -1)):
        x, _, z = points[near[j]]
        ledge = [near[j]]+[add((x, 22*(2*i/teeth-1), z)) for i in range(1, teeth)]+[far[j]]
        def return_face(f):
            if s == 1:
                patch(f, [(740+3*(points[i][2]-78), 774+127*(points[i][1]+22)/44) for i in f])
            else:
                facet(f)
        for i in range(teeth):
            a, b, c = edge[2*i:2*i+3]
            p, q = ledge[i:i+2]
            facet((p, b, a)[::s])
            facet((p, q, b)[::s])
            facet((q, c, b)[::s])
            tip = near if 2*i < teeth else far
            return_face((tip[t], q, p)[::s])
        return_face((near[t], far[t], ledge[teeth//2])[::s])
    patch((far[0], far[1], near[1], near[0]), [(145, 918), (145, 933), (13, 933), (13, 918)])
    return points, faces, uv


def ribbon_maps():
    rng = np.random.default_rng(813623)
    v, u = np.indices((SIZE, SIZE), dtype=np.float32)+.5
    grain = rng.random(u.shape, dtype=np.float32)-.5
    fleck = grain+np.roll(grain, 1, 0)+np.roll(grain, 1, 1)
    colour = np.array((.024, .075, .08), np.float32)*(1+.033*fleck[..., None])
    metal = np.full_like(u, .058)
    rough = .291+.042*grain
    height = .053*grain+.009*fleck

    # Wound film, with concentric ridges on each cheek and glossier
    # lengthwise streaks on the outside and the pulled strip.
    film = v > 540
    side = film & (u < 454) & (v < 762)
    rad = np.hypot((u-9) % 220-110, v-652)
    lines = .051*np.sin(rad*2.25)+.047*np.cos(rad*.77)+.017*np.cos(rad*.35)
    core = np.exp(-((rad-48.5)/1.9)**2)
    shine = .019*np.sin(v*1.91+.002*u)+.014*np.cos(v*.46)+.011*grain
    pattern = np.where(side, lines-.53*core, shine)
    colour[film] = np.array((.81, .759, .616), np.float32)*(1+pattern[film, None])
    metal[film] = .026
    rough[film] = .24+.27*pattern[film]+.032*grain[film]
    height[film] = .385*pattern[film]+.022*grain[film]

    # Slanted growth lines, fine fibres and a turned rim on each exposed
    # end of the spindle. Faces and ends share the same warm beech tint.
    wood = ((u >= 454) & (u < 842) & film & (v < 762)) | ((v > 907) & (u > 447) & (u < 729))
    x = (u-472.5) % 183-91.5
    y = (v-652)*np.where(u < 655, 1., -1.)
    radial = np.hypot(x, y)
    strip = y-.47*x+3*np.sin(.068*y+.023*x)+1.87*np.cos(.086*y-.041*x)+.00074*x*x
    fibre = .077*np.sin(.357*strip)+.049*np.sin(1.13*strip)+.031*np.cos(2.07*strip+.63*grain)
    rim = np.exp(-((radial-77)/2.3)**2)-1.52*np.exp(-((radial-82)/1.9)**2)
    grain_tone = 1+fibre+.082*fleck+.176*rim
    colour[wood] = np.array((.456, .219, .084), np.float32)*grain_tone[wood, None]
    rough[wood] = .408-.4*fibre[wood]+.047*grain[wood]
    metal[wood] = 0
    height[wood] = .24*fibre[wood]+.135*rim[wood]+.041*grain[wood]

    steel = (v > 909) & (u < 212)
    scratch = .047*np.sin(v*1.63+.013*u)+.049*grain
    colour[steel] = np.array((.673, .66, .64), np.float32)*(1+scratch[steel, None])
    metal[steel] = .89
    rough[steel] = .272+.461*scratch[steel]
    height[steel] = .483*scratch[steel]
    rubber = (v > 912) & (u > 730)
    colour[rubber] = np.array((.017, .019, .021), np.float32)*(1+.17*grain[rubber, None])
    metal[rubber] = 0
    rough[rubber] = .684+.12*grain[rubber]
    height[rubber] = .146*grain[rubber]
    dy, dx = np.gradient(height)
    normal = np.stack((-dx, -dy, np.ones_like(u)), axis=-1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    return np.dstack((colour, metal)), np.dstack((.5+.5*normal, rough))


def ribbon():
    mat = bpy.data.materials.new("Teal resin, beech and wound film")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    normal = nt.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "UVMap"
    nt.links.new(normal.outputs[0], bsdf.inputs["Normal"])
    for pixels, channel, socket in zip(ribbon_maps(), ("Metallic", "Roughness"),
                                       (bsdf.inputs["Base Color"], normal.inputs["Color"])):
        image = bpy.data.images.new("Tape dispenser "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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


def body(mat, low=False):
    points, faces, _ = dispenser(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Tape dispenser", bm, mat, auto_smooth_deg=48)
    apply_all_modifiers(obj)
    return obj


def build():
    boxes = [((0, 0, .01015), (.16, .072, .0157)),
             ((-.07, 0, .046), (.016, .067, .056)),
             ((-.0695, 0, .0773), (.013, .044, .0066)),
             ((.072, 0, .047), (.011, .067, .058)),
             ((.026, 0, .061), (.079, .044, .05)),
             ((.026, 0, .095), (.049, .044, .018)),
             ((-.056, 0, .0815), (.021, .044, .0068)),
             ((-.036, 0, .0873), (.021, .044, .0068)),
             ((-.016, 0, .0931), (.021, .044, .0068))]
    for side in (-1, 1):
        boxes.extend([((side*.06, 0, .00115), (.014, .036, .0023)),
                      ((0, side*.031, .029), (.135, .01, .022)),
                      ((.04, side*.031, .05), (.053, .01, .02)),
                      ((.056, side*.031, .065), (.025, .01, .01))])
    return {"objects": [body(ribbon())], "collider_boxes": boxes}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv = dispenser(low)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    charts = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    normals = [tuple(c.vector) for c in mesh.corner_normals]
    for f in mesh.polygons:
        chart = charts[frozenset(f.vertices)]
        _, y, z = points[f.vertices[0]]
        flat = ((abs(f.normal.y) > .999999 and round(abs(y), 3) in (22, 22.86, 26, 31, 36))
                or (abs(f.normal.z) > .999999 and round(z, 3) in (0, 2.3, 18, 74, 79)))
        for loop, vertex in zip(f.loop_indices, f.vertices):
            if flat:
                normals[loop] = tuple(f.normal)
            for layer in mesh.uv_layers:
                layer.data[loop].uv = chart[vertex]
    mesh.normals_split_custom_set(normals)
    mesh.update()


def layout_lod1_uv0(lod1_objs):
    target = lod1_objs[0]
    reduced = body(target.data.materials[0], low=True)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, low=True)
