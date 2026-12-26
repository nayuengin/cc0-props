"""Two stacks of picture cards seated in the wells of a paper-covered karuta box."""
from math import cos, pi, sin

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object

PROP_META = {
    "id": "karuta-deck", "category": "new-year", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "松と鶴のかるた", "name_en": "Pine and Crane Karuta Cards",
    "tags": ["正月", "かるた", "カルタ", "絵札", "鶴", "松", "市松模様", "昔遊び", "カード", "和紙",
             "new year", "karuta", "cards", "crane", "pine", "checkerboard", "japanese game"],
    "description_ja": "市松模様で縁取った絵札に、松と丹頂鶴を描きました。幅15cmの紺色の箱に、札を二列に収めています。",
    "description_en": "Two stacks of karuta cards in a divided navy box, 15 cm wide. The top cards show red-crowned cranes beneath pines, framed by red and white checks.",
    "collider_mode": "grounded_convex", "studio_backdrop": (.385, .347, .31),
    "closeup_targets": [
        ("Crane and pine", (-.036, 0, .042), (.016, -.016, .106)),
        ("Central divider", (0, -.032, .036), (-.027, -.073, .046)),
        ("Layered paper edges", (.05, -.044, .038), (.024, -.061, .014)),
        ("Covered corner", (-.067, .042, .011), (-.052, .041, -.008)),
    ],
    "cross_sections": [("Both wells", "Y", 0), ("Card seats", "X", -.036)],
}
SIZE = PROP_META["tex_res"]
CENTRES = (-36.45, 36.45)


def karuta(low=False):
    points, faces, charts = [], [], []

    def add(p):
        points.append(p)
        return len(points)-1

    def flat(face, u, v, scale, cx=0, top=True):
        faces.append(face)
        charts.append([((u+(points[p][0]-cx)*scale)/SIZE,
                        (v+points[p][1]*scale*(1 if top else -1))/SIZE) for p in face])

    def wall(a, b, u, w, v0, v1, perimeter):
        for i in range(len(a)):
            j = (i+1) % len(a)
            faces.append((a[i], a[j], b[j], b[i]))
            s, t = [(u+w*d/perimeter[-1])/SIZE for d in perimeter[i:i+2]]
            charts.append([(s, v0/SIZE), (t, v0/SIZE), (t, v1/SIZE), (s, v1/SIZE)])

    def cap(edge, cx, u, v, scale, top):
        pole = add((cx, 0, points[edge[0]][2]))
        for i in range(len(edge)):
            tri = (edge[i-1], edge[i], pole)
            flat(tri if top else tri[::-1], u, v, scale, cx, top)

    def loop(cx, w, d, radius, z, steps, split=False):
        # Start at the bottom of the right-hand corner. Distances along the
        # curved perimeter are independent of the angular sampling at LOD1.
        indices, chain = [], [0]
        for side, (sx, sy) in enumerate(((1, -1), (1, 1), (-1, 1), (-1, -1))):
            for k in range(steps+1):
                a = (side-1+k/steps)*pi/2
                indices.append(add((cx+sx*(w-radius)+radius*cos(a), sy*(d-radius)+radius*sin(a), z)))
                if k != steps:
                    chain.append(chain[-1]+radius*pi/(2*steps))
            half = (w if side % 2 else d)-radius
            if split and side % 2:
                indices.append(add((0, sy*d, z)))
                chain.append(chain[-1]+half)
            else:
                half *= 2
            chain.append(chain[-1]+half)
        return indices, chain

    sides = 2 if low else 4
    outside = [(2.3, 0, 14), (1.15, .31, 17), (.3, 1.15, 20), (0, 2.3, 23),
               (0, 32.5, 92), (.43, 33.57, 95), (1.5, 34, 99)]
    if low:
        outside = [outside[i] for i in (0, 2, 3, 4, 6)]
    for i, (inset, z, v) in enumerate(outside):
        rim, length = loop(0, 75-inset, 51.5-inset, 9-inset, z, sides, split=True)
        if not i:
            cap(rim, 0, 865, 921, 1.78, False)
            lengths = length
        else:
            wall(prev, rim, 16, 992, outside[i-1][2], v, lengths)
        prev = rim

    # Both halves of the lip share the central bridge. There is no buried
    # divider, duplicate wall or seam through the bottom of the box.
    p = sides+1
    for side, cx in enumerate(CENTRES):
        well = [(1.03, 34, 139), (.24, 33.69, 141), (0, 32.97, 144),
                (0, 5.19, 198), (-1.19, 4, 202)]
        for i, (delta, z, v) in enumerate(well):
            inside, chain = loop(cx, 34.55+delta, 47.5+delta, 5+delta, z, sides)
            if not i:
                lengths = chain
                # Traverse clockwise in the well, counter-clockwise outside.
                # Rotate the left half through pi so the same rim topology
                # joins its two arcs and the straight central edge.
                offset = 0 if side else 2*p+1
                outer = [rim[(offset+k) % len(rim)] for k in range(-1, 2*p+1)]
                inner = inside if side else inside[2*p:]+inside[:2*p]
                bridge = outer[1:-1]+[outer[-1]]*p+[outer[0]]*p
                for k in range(4*p):
                    j = (k+1) % (4*p)
                    f = (bridge[k], bridge[j], inner[j], inner[k])
                    flat(f if f[0] != f[1] else f[1:], 865, 728, 1.78)
            else:
                wall(prev, inside, 15+516*side, 478, well[i-1][2], v, lengths)
            prev = inside
        cap(inside, cx, 754+70*side, 584, .856, True)

        # A slight crown under the paper stack gives it a bearing ring on
        # the floor. The upper ten 0.76 mm leaves have real recessed edges.
        levels = [(1.63, 4.15), (.84, 4), (.18, 4.29), (.06, 4.95), (.157, 34.4)]
        for k in range(10):
            height = 34.4+k*.76
            levels.extend([(.026*(1+sin(4*k+side)), height+.36), (.177, height+.76)])
        if low:
            levels = [levels[i] for i in (0, 1, 3, 4, 5, 9, 13, 17, 21, 22, 23, 24)]
        for i, (inset, z) in enumerate(levels):
            edge, chain = loop(cx, 32.5-inset, 45-inset, 3.15-inset, z, 2)
            v = 230+153*side+(z-4)*3.46
            if not i:
                cap(edge, cx, 894+70*side, 584, .856, False)
                lengths = chain
                v = 226+153*side
            else:
                wall(prev, edge, 16, 992, before, v, lengths)
            prev, before = edge, v
        cap(edge, cx, 180+352*side, 776, 5, True)
    return points, faces, charts


def crane_print(side):
    """Draw the two woodcuts at double resolution in millimetres."""
    x = (np.arange(704, dtype=np.float32)*.5+.25-176)/5
    y = (np.arange(970, dtype=np.float32)*.5+.25-243)/5
    paint = np.zeros((len(y), len(x), 4), np.float32)
    ink = (.014, .015, .019)
    ivory = (.99, .963, .891)
    pine = (.025, .116, .073)
    bark = (.11, .035, .013)

    def brush(tint, *path):
        for (ax, ay, ra), (bx, by, rb) in zip(path, path[1:]):
            pad = max(ra, rb)+.3
            i, j = np.searchsorted(x, [min(ax, bx)-pad, max(ax, bx)+pad])
            a, b = np.searchsorted(y, [min(ay, by)-pad, max(ay, by)+pad])
            u, w = x[None, i:j]-ax, y[a:b, None]-ay
            dx, dy = bx-ax, by-ay
            t = np.clip((u*dx+w*dy)/max(dx*dx+dy*dy, 1e-6), 0, 1)
            distance = np.hypot(u-t*dx, w-t*dy)-ra-(rb-ra)*t
            cover = np.clip(.5-6*distance, 0, 1)[..., None]
            patch = paint[a:b, i:j]
            patch += (np.array((*tint, 1), np.float32)-patch)*cover

    def dot(tint, u, v, r):
        brush(tint, (u, v, r), (u, v, r))

    def shape(tint, start, *curves, stroke=0):
        boundary = [start]
        for c in curves:
            if len(c) == 2:
                boundary.append(c)
                continue
            a, b = boundary[-1]
            for t in np.arange(1, 25)/24:
                s = 1-t
                boundary.append((a*s**3+3*c[0]*s*s*t+3*c[2]*s*t*t+c[4]*t**3,
                                 b*s**3+3*c[1]*s*s*t+3*c[3]*s*t*t+c[5]*t**3))
        boundary.append(start)
        # Fill each row between crossings of the closed Bezier path.
        first, last = np.array(boundary[:-1]), np.array(boundary[1:])
        lo, hi = np.searchsorted(y, [first[:, 1].min(), first[:, 1].max()])
        for row in range(lo, hi):
            mask = (first[:, 1] <= y[row]) != (last[:, 1] <= y[row])
            p = first[mask]
            d = last[mask]-p
            cuts = np.sort(p[:, 0]+d[:, 0]*(y[row]-p[:, 1])/d[:, 1])
            for i, j in np.searchsorted(x, cuts).reshape(-1, 2):
                paint[row, i:j] = (*tint, 1)
        if stroke:
            brush(ink, *((px, py, stroke) for px, py in boundary))

    # Wind-shaped boughs. Individual fans of needles vary between the cards.
    brush(bark, (29, 15, 1.94), (18, 19.72, 1.6), (7, 19, 1.12), (-2, 22, .67),
          (-11, 19, .6), (-16, 22, .33))
    brush(bark, (13, 19.5, 1.15), (7, 26, 1.19), (-4, 28, .63), (-11, 26, .47))
    brush(bark, (8, 26, 1.15), (13, 28, .78), (20, 30, .46))
    brush((.35, .14, .033), (26, 17.6, .36), (19, 20.38, .19), (15, 20.6, .08))
    rng = np.random.default_rng(179+side)
    for a, b, w in [(19, 16, 7.4), (10.1, 24.8, 9.64), (1.2, 26.5, 9.01),
                    (-5.33, 20.12, 8.7), (-15.26, 18.55, 8.57), (20.58, 22.83, 5.5)]:
        a += rng.uniform(-.76, .76)
        b += rng.uniform(-1.03, 1.03)
        for k in (-1, 1, 0):
            r = w*(.44 if k else .62)
            u, v = a+k*w*.5, b+(1.23 if k == 0 else 0)
            brush(pine, (u-.49*r, v, .563*r), (u+.56*r, v, .59*r))
            dot(pine, u, v+.3*r, .73*r)
            for j in range(19):
                angle = .04+3.08*j/18
                length = r*rng.uniform(1.02, 1.32)
                tint = (.068, .214, .085) if j % 3 else (.183, .31, .144)
                brush(tint, (u+.17*r*cos(angle), v-.09*r, .068),
                      (u+.74*r*cos(angle), v+.61*r*sin(angle), .181),
                      (u+length*cos(angle), v+length*sin(angle), .031))

    # Slender legs and split toes in front of a small pool.
    for a, b, c in [(-14, -32.2, 8), (4, -34, 13), (-1, -29.7, 9), (11, -31.2, 9)]:
        brush((.156, .339, .296), (a-c, b, .06), (a, b, .29), (a+c, b, .025))
    for a, b, c in [(-6, -6.7+side*.93, -30.4), (-2.7, .3+side*1.87, -32.27)]:
        brush(ink, (a, -12, .72), (a+.2, -21, .49), (b, c, .41), (b+4.3, c, .106))
        brush(ink, (b-.95, c+.6, .11), (b, c, .36), (b+2.1, c-1.31, .086))
        dot(ink, a+.2, -21, .762)

    # A white mantle flows from the nape down to the folded flight feathers.
    shape(ivory, (4.7, 10.6), (7.5, 12.8, 11, 10.9, 10.4, 8.92),
          (10, 6.85, 7.05, 7.8, 7.2, 5.5), (7.4, 1.3, 13.1, -1, 9.27, -8),
          (7.2, -12.04, 2.52, -14.3, -4.4, -14.1),
          (-10.56, -14.05, -16.85, -16.5, -19.2, -17.21),
          (-17.8, -8.87, -13.11, -6.2, -5.4, -5.86),
          (.9, -5.2, 5, -4.11, 4.6, -.88), (4, 3.39, .8, 7, 4.7, 10.6), stroke=.282)
    shape((.749, .723, .646), (-12, -11.57), (-3.9, -13.75, 3.79, -13.32, 8.7, -8.17),
          (3.5, -15.45, -7, -12.67, -12, -14.3))
    shape(ink, (4.7, 10.62), (6.63, 10.4, 8.58, 10.12, 10.4, 9.07),
          (10, 6.93, 6.7, 7.5, 7.26, 5.4), (7.73, 1.6, 12, -.7, 9.38, -7.36),
          (9.44, .9, -.52, 5.22, 4.7, 10.62))
    shape((.735, .016, .008), (4.38, 10.13), (5.38, 13.42, 10.11, 12.5, 10.56, 9.26),
          (7.7, 10.06, 6.25, 9.19, 4.38, 10.13), stroke=.18)
    shape((.608, .334, .076), (10.53, 9.33), (19.03, 6.61-side), (10.1, 7.43), stroke=.21)
    brush(ink, (10.1, 8.24, .133), (19.03, 6.61-side, .059))
    dot(ivory, 8.03, 8.68, .636)
    dot(ink, 8.14, 8.66, .386)
    shape(ink, (-8.28, -6.26), (-14.83, -6.62, -21.75, -12.2, -21, -19.38),
          (-19.25, -17.52), (-19.01, -20.05), (-15.8, -16.81), (-15.74, -20.1),
          (-14.8, -18.93, -11.22, -13.5, -6, -12.63))
    for k in range(3):
        brush((.093, .106, .12), (-11+k*2.1, -9.49, .42),
              (-17+k*2.1, -12.45-k*.42, .3), (-20+k*2.38, -17.24, .11))
    shape(ivory, (1.84, -6.25), (-2, -3.13, -11.02, -3.92, -16, -11.32),
          (-10.25, -9.28), (-13, -12.21), (-7.12, -10.27), (-8.84, -12.48),
          (-3.52, -11.3, .94, -10.03, 1.84, -6.25), stroke=.241)
    brush((.406, .368, .273), (-8, -8.57, .095), (-3.71, -7.12, .264), (-.72, -7.17, .068))
    return paint.reshape(485, 2, 352, 2, 4).mean(axis=(1, 3))


def print_maps():
    y, x = np.mgrid[:SIZE, :SIZE].astype(np.float32)+.5
    grain = np.random.default_rng(1249).random(x.shape, dtype=np.float32)-.5
    weave = np.sin(2.2*x+.16*np.sin(.65*y))*np.cos(2.5*y+.12*np.sin(.2*x))
    colour = np.array((.014, .027, .084), np.float32)*(1+.35*grain+.18*weave)[..., None]
    rough = .588+.083*grain+.026*weave
    height = .071*grain+.052*weave

    # Ink rests above the fibres. The side grain follows the 0.76 mm leaves,
    # with fine darker lines at the recesses of the exposed upper cards.
    paper = np.array((.972, .849, .642), np.float32)
    red = np.array((.675, .024, .018), np.float32)
    edge = (y >= 214) & (y < 526)
    step = (y-230-np.float32(153)*(y > 372))/np.float32(3.46*.76)+.024*np.sin(.023*x)+.023*grain
    seam = (.5+.5*np.cos(2*pi*step))**3
    tone = .89-.253*seam+.054*np.sin(3.719*step)+.063*grain
    colour[edge] = paper*tone[edge, None]
    height[edge] -= .289*seam[edge]
    colour[(y > 530) & (y < 637) & (x > 860)] = paper*.87
    for side in range(2):
        sl = np.s_[533:1018, 4+352*side:356+352*side]
        u, v = x[sl]-180-352*side, y[sl]-776
        frame = np.maximum(abs(u)-133, abs(v)-196)
        squares = (np.floor((u+133)/12.1)+np.floor((v+196)/12.25)) % 2
        mark = np.where((frame > 0) & (frame < 24.2), squares, 1).astype(np.float32)
        mark *= np.clip(frame+3, 0, 1)
        gloss = crane_print(side)*np.clip(-frame-2, 0, 1)[..., None]
        tint = paper+(red-paper)*mark[..., None]
        colour[sl] = (gloss[..., :3]+(1-gloss[..., 3:])*tint)*(.976+.045*grain[sl][..., None])
        ink = np.maximum(mark, gloss[..., 3])
        height[sl] = .044*grain[sl]+.093*ink
        rough[sl] = .636-.236*ink+.068*grain[sl]
    dy, dx = np.gradient(height)
    normal = np.stack((-dx, -dy, np.ones_like(dx)), axis=-1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    return np.dstack((colour, np.zeros_like(x))), np.dstack((.5+.5*normal, rough))


def printed_paper():
    mat = bpy.data.materials.new("Hand-printed paper")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    normal = nt.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "UVMap"
    nt.links.new(normal.outputs[0], bsdf.inputs["Normal"])
    for pixels, name, socket in zip(print_maps(), ("Karuta cards", "Paper fibres"),
                                    (bsdf.inputs["Base Color"], normal.inputs["Color"])):
        image = bpy.data.images.new(name, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
        image.colorspace_settings.name = "Non-Color"
        image.alpha_mode = "CHANNEL_PACKED"
        image.pixels.foreach_set(pixels.ravel())
        image.update()
        tex = nt.nodes.new("ShaderNodeTexImage")
        tex.image = image
        nt.links.new(uv.outputs[0], tex.inputs["Vector"])
        nt.links.new(tex.outputs["Color"], socket)
    nt.links.new(tex.outputs["Alpha"], bsdf.inputs["Roughness"])
    return mat


def card_box(mat, low=False):
    points, faces, _ = karuta(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Karuta", bm, mat, auto_smooth_deg=44)
    apply_all_modifiers(obj)
    return obj


def build():
    return {"objects": [card_box(printed_paper())]}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv = karuta(low)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    charts = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    for f in mesh.polygons:
        chart = charts[frozenset(f.vertices)]
        for loop, vertex in zip(f.loop_indices, f.vertices):
            for layer in mesh.uv_layers:
                layer.data[loop].uv = chart[vertex]


def layout_lod1_uv0(lod1_objs):
    target = lod1_objs[0]
    reduced = card_box(target.data.materials[0], low=True)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, low=True)
