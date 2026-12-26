"""Pressed felt divider carried by two radiused steel saddle brackets."""
from math import atan2, cos, dist, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object

PROP_META = {
    "id": "acoustic-desk-divider", "category": "office", "budget_tier": "furniture", "tex_res": 2048,
    "name_ja": "吸音フェルトの卓上仕切り", "name_en": "Acoustic Felt Desk Divider",
    "tags": ["オフィス", "デスク", "パーティション", "仕切り", "吸音", "目隠し", "フェルト", "青",
             "office", "desk", "privacy", "partition", "screen", "acoustic", "blue", "felt"],
    "description_ja": "青い吸音フェルトをグレーの台座2個で支える卓上パーティションです。幅120cm、奥行22cm、高さ39cm。厚さ2.4cmのパネルは四隅を丸く仕上げています。",
    "description_en": "A blue felt privacy screen on two grey steel feet. The 24 mm panel has softly rounded corners. Measures 120 × 22 × 39 cm overall.",
    "collider_mode": "boxes", "ao_samples": 256, "studio_backdrop": (.374, .357, .333),
    "closeup_targets": [
        ("Felt edge", (-.571, -.008, .356), (-.103, -.169, .078)),
        ("Front saddle", (.429, -.021, .085), (-.071, -.137, .045)),
        ("Saddle end", (-.395, .009, .03), (.123, .083, .025)),
        ("Pad", (-.489, -.076, .007), (-.084, -.081, -.026)),
    ],
    "cross_sections": [("Panel seat", "X", .431), ("Feet", "Y", -.006)],
}
SIZE = PROP_META["tex_res"]
STANDS = (-429, 429)


def panel(low=False):
    points, faces, uv = [], [], []

    def add(p):
        points.append(p)
        return len(points)-1

    def patch(f, coords):
        faces.append(f)
        uv.append([(u/SIZE, v/SIZE) for u, v in coords])

    def rect(cx, cy, w, h, r, depth, axis=2, n=4):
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

    def cap(row, p, draw):
        centre = add(p)
        for j in range(len(row)):
            draw((row[j-1], row[j], centre))

    def bridge(a, b, cx, cy, draw, axis=1):
        def angle(i):
            x, y, z = points[i]
            if axis != 2:
                x, y = axis*x, z
            return atan2(y-cy, x-cx) % tau

        events = []
        for side, ring in enumerate((a, b)):
            for j in range(len(ring)):
                t = angle(ring[j-1])
                span = (angle(ring[j])-t) % tau
                events.append(((t+span/2) % tau, side, j))
        events.sort()
        i, k = [next(j for _, s, j in reversed(events) if s == side) for side in range(2)]
        for _, side, j in events:
            if side:
                draw((a[i], b[j], b[k]))
                k = j
            else:
                draw((a[i], a[j], b[k]))
                i = j

    def band(a, b, x, width, v0, v1, guide=None, skip=(), path=None):
        walk = path if path is not None else list(range(len(a)))+[0]
        edges = [(i, j) for i, j in zip(walk, walk[1:]) if i not in skip]
        src = a if guide is None else guide
        length = [0.]
        for i, j in edges:
            length.append(length[-1]+dist(points[src[i]], points[src[j]]))
        for k, (i, j) in enumerate(edges):
            q, r = [x+width*d/length[-1] for d in length[k:k+2]]
            patch((a[i], a[j], b[j], b[i]), [(q, v0), (r, v0), (r, v1), (q, v1)])

    # Run the rounded edge around the felt. Open only the two seats in it.
    n = 7 if low else 14
    cols = [c+s*36 for c in STANDS for s in (-1, 1)]
    g = n+1
    feet = (g, g+2)
    stack = []
    rolls = 3 if low else 6
    bevel = [(4-4*sin(.5*pi*j/rolls), 8+4*cos(.5*pi*j/rolls)) for j in range(rolls+1)]
    for side in (-1, 1):
        for inset, d in (bevel if side < 0 else bevel[::-1]):
            row = rect(0, 210, 600-inset, 180-inset, 54-inset, side*d, 1, n)
            row[g:g] = [add((x, -side*d, 30+inset)) for x in cols]
            row[3*g+4:3*g+4] = [add((x, -side*d, 390-inset)) for x in cols[::-1]]
            stack.append(row)
    v = 1252
    for i, (a, b) in enumerate(zip(stack, stack[1:])):
        end = v + (29 if i == rolls else 11/rolls)
        band(a, b, 18, 2012, v, end, stack[0], feet)
        v = end

    def saddle(c, side, y, inset=0):
        rim = []
        count = 5 if low else 10
        for sx in (1, -1):
            for j in range(count+1):
                t = .5*pi*(j/count+(sx < 0))
                rim.append(add((c+sx*12+(24-inset)*cos(t), -side*y, 82+(24-inset)*sin(t))))
        return rim

    # Reuse every corner of the two jaws in the panel face. Triangulate the
    # blue areas from the ends of the curved cuts towards the top edge.
    jaw = {}
    for side, face in [(-1, stack[0]), (1, stack[-1])]:
        draw = plane(1024, 316 if side == 1 else 929, 1.66, 1, 0, 210, side == -1)
        top = face[3*g+4:3*g+8][::-1]
        for c, k in zip(STANDS, (0, 2)):
            a = saddle(c, side, 12)
            jaw[c, side] = a
            m = len(a)//2
            for j in range(m-1):
                draw((a[j+1], a[j], top[k+1]))
                draw((a[-j-1], a[-j-2], top[k]))
            draw((a[m], a[m-1], top[k+1], top[k]))
        left, right = [jaw[c, side] for c in STANDS]
        end = face[3*g+7:]+face[:g+1]+[left[-1]]
        cap(end, (-516, -side*12, 210), draw)
        end = face[g+3:3*g+5]+[right[0]]
        cap(end, (516, -side*12, 210), draw)
        draw((face[g+1], face[g+2], right[-1], left[0]))
        draw((left[0], right[-1], top[2], top[1]))

    for index, (c, start) in enumerate(zip(STANDS, feet)):
        u = 40+1008*index
        bottom = []
        cheek = [[], []]
        for side in (1, -1):
            # Extend each jaw down to the base at its full outer depth.
            a = [stack[-1 if side == 1 else 0][start+1], *jaw[c, side],
                 stack[-1 if side == 1 else 0][start]]
            offset = 0 if side == 1 else 326
            for j, (y, inset, v) in enumerate([(18, 0, 12), (19.4142, .5858, 15), (20, 2, 18)]):
                b = saddle(c, side, y, inset)
                left, right = [add((c+s*(36-inset), -side*y, 10)) for s in (-1, 1)]
                b = [add((c+36-inset, -side*y, 34)), *b, add((c-36+inset, -side*y, 34))]
                if j:
                    b = [right, *b, left]
                else:
                    for k in (0, 1):
                        cheek[k].extend([b[-1 if k == 0 else 0], (left, right)[k]])
                src, dst = (a, b) if side == 1 else (a[::-1], b[::-1])
                if not j:
                    guide = [right, *b, left]
                    if side == -1:
                        guide = guide[::-1]
                    run = sum(dist(points[i], points[k]) for i, k in zip(guide, guide[1:]))
                    margin = 305*24/run
                    band(src, dst, u+offset+margin, 305-2*margin, 1354, 1354+v, dst, path=range(len(src)))
                    a = [right, *b, left]
                else:
                    band(src, dst, u+offset, 305, 1354+last, 1354+v, guide, path=range(len(src)))
                    a = b
                bottom.append((left, right))
                last = v
            cap(a, (c, -side*20, 58), plane(u+78+offset, 1477, 1.75, 1, c, 58, side == -1))

        for k in (0, 1):
            p, q, r, t = cheek[k]
            rim = [row[start+k] for row in stack]
            fans = [[t, r, *rim[:rolls+1]], [q, t, rim[rolls], rim[rolls+1]], [q, *rim[rolls+1:], p]]
            for path in fans:
                for j in range(2, len(path)):
                    f = (path[0], path[j-1], path[j])
                    if k == 0:
                        f = f[::-1]
                    patch(f, [(u+202+94*k+(2*k-1)*2.1*points[i][1], 1451+2.1*(points[i][2]-10)) for i in f])

        # Roll the top edge of the die casting over a thin non-slip pad.
        for j, (w, h, r, z, d) in enumerate([
            (79.8, 105.8, 12, 0, 0), (80.4, 106.4, 12.6, .6, 3),
            (80.4, 106.4, 12.6, 1.9, 7), (82.3, 108.3, 14.5, 1.9, 11),
            (83.5, 109.5, 15.7, 2.4, 14), (84, 110, 16.2, 3.6, 17),
            (84, 110, 16.2, 7.8, 25), (83.356, 109.356, 15.556, 9.356, 29), (81.8, 107.8, 14, 10, 33)
        ]):
            row = rect(c, 0, w, h, r, z, n=4 if low else 8)
            if j:
                band(prev, row, u, 939, 1971+last, 1971+d, first)
            else:
                cap(row, (c, 0, 0), plane(u+570, 1778, 1.57, cx=c, reverse=True))
                first = row
            prev, last = row, d
        foot = [bottom[i][0] for i in (0, 1, 2)]+[bottom[i][1] for i in (2, 1, 0, 3, 4, 5)]
        foot += [bottom[i][0] for i in (5, 4, 3)]
        bridge(row, foot, c, 0, plane(u+180, 1778, 1.57, cx=c), 2)
    return points, faces, uv


def felt_maps():
    v, u = np.indices((SIZE, SIZE), np.float32)+.5
    rng = np.random.default_rng(973)
    noise = rng.random(v.shape, dtype=np.float32)-.5

    def tuft(scale):
        p, q = u/scale, v/scale
        i, j = p.astype(np.int32), q.astype(np.int32)
        x, y = p-i.astype(np.float32), q-j.astype(np.float32)
        data = rng.random((2+SIZE//scale,)*2, dtype=np.float32)-.5
        return ((1-y)*((1-x)*data[j, i]+x*data[j, i+1])+
                y*((1-x)*data[j+1, i]+x*data[j+1, i+1]))

    # Soft clouds of dyed wool, crossed by short fibres at six angles.
    nap = tuft(5)*.131+tuft(21)*.107+tuft(86)*.095
    fuzz = np.zeros_like(u)
    for angle in range(6):
        q = angle*pi/6
        seed = rng.random(v.shape, dtype=np.float32)-.5
        seed[abs(seed) < .488] = 0
        for i in range(-4, 5):
            shift = round(i*sin(q)), round(i*cos(q))
            fuzz += np.roll(seed, shift, (0, 1))*(1-.181*abs(i))
    fibre = noise+.584*fuzz
    x = abs(u-1024)/1.66-546
    y = abs(v-np.where(v < 622, np.float32(316), np.float32(929)))/1.66-126
    dist = np.hypot(np.maximum(x, 0), np.maximum(y, 0))-50
    roll = np.clip((dist+7)/8, 0, 1)
    roll[v > 1241] = 1
    base = np.array((.032, .101, .168), np.float32)
    colour = base*(1+.329*fibre[..., None]+nap[..., None]-.092*roll[..., None])
    colour[..., 2] -= .007*fuzz
    metal = np.zeros_like(v)
    rough = .841+.076*noise+.172*nap-.122*roll
    height = (.527-.22*roll)*fibre+nap

    # Baked-on grey paint and a soft pad under each foot.
    steel = v > 1328
    colour[steel] = (1+.078*noise[steel, None])*np.array((.134, .141, .148), np.float32)
    rough[steel] = .366+.056*noise[steel]
    metal[steel] = .174
    height[steel] = .071*noise[steel]
    pad = ((abs((u-610+504) % 1008-504) < 153) & (abs(v-1778) < 179)) | ((v > 1961) & (v < 1978))
    colour[pad] = (1+.17*noise[pad, None])*np.array((.022, .023, .024), np.float32)
    rough[pad] = .721+.082*noise[pad]
    metal[pad] = 0
    height[pad] = .167*noise[pad]
    dy, dx = np.gradient(height)
    n = np.stack((-dx, -dy, np.ones_like(dx)), axis=-1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    return np.dstack((colour, metal)), np.dstack((.5+.5*n, rough))


def felt():
    mat = bpy.data.materials.new("Ocean blue felt and graphite steel")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    normal = nt.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "UVMap"
    nt.links.new(normal.outputs[0], bsdf.inputs["Normal"])
    for pixels, channel, socket in zip(felt_maps(), ("Metallic", "Roughness"),
                                       (bsdf.inputs["Base Color"], normal.inputs["Color"])):
        image = bpy.data.images.new("Desk screen "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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


def divider(mat, low=False):
    points, faces, _ = panel(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Desk screen", bm, mat, auto_smooth_deg=41)
    apply_all_modifiers(obj)
    return obj


def build():
    boxes = [((0, 0, .210), (1.200, .024, .268)),
             ((0, 0, .053), (1.160, .024, .046)),
             ((0, 0, .367), (1.160, .024, .046))]
    for c in STANDS:
        x = .001*c
        boxes.extend([((x, 0, .005), (.168, .220, .010)),
                      ((x, 0, .020), (.072, .040, .020))])
        for y in (-.016, .016):
            boxes.append(((x, y, .065), (.072, .008, .070)))
    return {"objects": [divider(felt())], "collider_boxes": boxes}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv = panel(low)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    charts = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    for f in mesh.polygons:
        chart = charts[frozenset(f.vertices)]
        for loop, vertex in zip(f.loop_indices, f.vertices):
            for layer in mesh.uv_layers:
                layer.data[loop].uv = chart[vertex]


def layout_lod1_uv0(lod1_objs):
    target = lod1_objs[0]
    reduced = divider(target.data.materials[0], low=True)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, low=True)
