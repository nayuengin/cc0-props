"""Three enamelled steel file drawers with rolled cup pulls and card holders."""
from math import atan2, cos, dist, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object

PROP_META = {
    "id": "steel-filing-cabinet", "category": "office", "budget_tier": "furniture", "tex_res": 2048,
    "ao_samples": 1024,
    "name_ja": "3段のスチールキャビネット", "name_en": "Three-Drawer Steel Filing Cabinet",
    "tags": ["オフィス", "事務所", "書類", "整理", "収納", "キャビネット", "引き出し", "スチール", "金属",
             "office", "filing cabinet", "document storage", "drawers", "steel", "furniture"],
    "description_ja": "幅62cm、奥行46cm、高さ72cmの書類用キャビネットです。グレーグリーンの引き出しに銀色の引き手と見出し枠を付けました。3段とも閉じた状態で固定しています。",
    "description_en": "A 62 × 46 × 72 cm grey-green steel cabinet with a black plinth, silver cup pulls and blank label holders. All three drawers are fixed closed.",
    "collider_mode": "boxes", "studio_backdrop": (.327, .323, .296),
    "closeup_targets": [
        ("Rolled pull and card", (0, -.201, .589), (.08, -.274, .03)),
        ("Drawer return", (.275, -.188, .469), (.092, -.153, .061)),
        ("Recessed screw", (-.267, .226, .639), (.034, .091, .025)),
        ("Top edge", (.29, -.18, .701), (.114, -.169, .099)),
        ("Recessed plinth", (-.294, -.172, .041), (-.132, -.158, -.024)),
    ],
    "cross_sections": [("Cup and tray", "X", .01), ("Pressed runners", "Y", -.069)],
}
SIZE = PROP_META["tex_res"]
LEVELS = (160, 372, 584)


def casework(low=False):
    points, faces, uv = [], [], []
    steps = 2 if low else 4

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

    def band(a, b, x, width, v0, v1, guide=None, path=None, taper=False):
        walk = path if path is not None else list(range(len(a)))+[0]
        edges = list(zip(walk, walk[1:]))
        src = a if guide is None else guide
        length = [0.]
        for i, j in edges:
            length.append(length[-1]+dist(points[src[i]], points[src[j]]))
        for k, (i, j) in enumerate(edges):
            q, r = [x+width*d/length[-1] for d in length[k:k+2]]
            if taper and 2 <= i < 17:
                # Preserve the shorter diagonal where a pressed runner dies out.
                f = (a[i], a[j], b[j], b[i])
                t = [(q, v0), (r, v0), (r, v1), (q, v1)]
                if dist(points[f[0]], points[f[2]]) > dist(points[f[1]], points[f[3]]):
                    f, t = f[1:]+f[:1], t[1:]+t[:1]
                patch(f[:3], t[:3])
                patch((f[2], f[3], f[0]), [t[2], t[3], t[0]])
            else:
                patch((a[i], a[j], b[j], b[i]), [(q, v0), (r, v0), (r, v1), (q, v1)])

    # The recessed foot, sill, uprights and overhanging top are one pressing.
    profile = [
        (299, 197, 3, 0, 462), (301.3, 199.3, 4.4, .8, 465), (302, 200, 5.1, 2.4, 468),
        (302, 200, 5.1, 47, 500), (301, 199, 4.5, 48, 503), (301, 199, 4.5, 50, 506),
        (305, 206.5, 3, 50, 512), (306.8, 208.3, 4.8, 50.8, 515), (307.5, 209, 5.5, 52, 518),
        (307.5, 209, 5.5, 54, 521),
    ]
    top = [
        (307.5, 209, 5.5, 690, 548), (306.9, 208.4, 4.9, 691.5, 551),
        (305.6, 207.1, 3.6, 692, 554), (305.6, 207.1, 3.6, 694, 557),
        (307.4, 208.9, 4.5, 694, 560), (309.3, 210.8, 6.4, 694.85, 563),
        (310, 211.5, 7.1, 696.6, 566), (310, 211.5, 7.1, 717, 598),
        (309.1, 210.6, 6.2, 719.1, 601), (307, 208.5, 4.1, 720, 604),
    ]
    rows = []
    for part in (profile, top):
        for i, (w, h, r, z, v) in enumerate(part):
            ring = rect(0, 18.5, w, h, r, z)
            if i:
                band(prev, ring, 16, 1024, part[i-1][-1], v, first)
            else:
                first = ring
            prev = ring
        rows.append(prev if part is profile else first)
        if part is profile:
            cap(first, (0, 18.5, 0), plane(860, 151, .63, cy=18.5, reverse=True))
        else:
            cap(prev, (0, 18.5, 720), plane(326, 227, .99, cy=18.5))

    # Partition the two flat ends at the drawer divisions.
    base, lid = rows
    stride = steps+1
    cuts = [base]
    for z in (266, 478):
        cuts.append([add((*points[i][:2], z)) for i in base])
    cuts.append(lid)
    for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
        for k in (1, 3):
            line = [j % len(a) for j in range(k*stride, (k+2)*stride)]
            band(a, b, 1082+413*(k//2), 387, 16+201*i, 217+201*i, path=line)
        c = LEVELS[i]
        well = [a[steps], a[stride], b[stride], b[steps]]
        draw = plane(883, 942, .866, 1, 0, 372)
        edge = rect(0, c, 283, 103, 6.5, 190.5, 1, 2)
        bridge(well, edge, 0, c, draw)
        shoulder = rect(0, c, 281.6, 101.6, 5.1, 189.9, 1, 2)
        plate(edge, shoulder, draw)
        shelf = rect(0, c, 281, 101, 4.5, 188.5, 1, 2)
        plate(shoulder, shelf, draw)
        back = rect(0, c, 281, 101, 4.5, -173, 1, 2)
        v = 1283+249*i
        band(shelf, back, 665, 468, v+129, v+230)
        cap(back, (0, 173, c), plane(732, v+91, .197, 1, 0, c))

    # The back is folded inwards, then punched for four countersunk cross heads.
    draw = plane(305, 945, .91, -1, 0, 372)
    back = [base[3*stride-1]]+[r[3*stride] for r in cuts]
    back.extend(r[3*stride-1] for r in cuts[::-1][:-1])
    for w, h, depth in [(293, 309, 227.5), (291, 307, 225), (289, 305, 224.8)]:
        inner = [add((-x, depth, 372+z)) for x, z in [(-w, -h), (w, -h), (w, h), (-w, h)]]
        bridge(back, inner, 0, 372, draw, -1)
        back = inner
    frame = [add((-x, 225.8, 372+z)) for x, z in
             [(-286, -302), (0, -302), (286, -302), (286, 0), (286, 302), (0, 302), (-286, 302), (-286, 0)]]
    bridge(back, frame, 0, 372, draw, -1)
    centre = add((0, 225.8, 372))
    for i, (x, z) in enumerate([(-267, 105), (267, 105), (267, 639), (-267, 639)]):
        cell = (frame[2*i-1], frame[2*i], frame[2*i+1], centre)
        detail = plane(703+94*i, 369, 5.16, -1, x, z)
        arms = [a*pi/2+t for a in range(4) for t in (0, .205, pi/4, pi/2-.205)]
        for j, (r, depth) in enumerate([(7, 225.8), (6.12, 224.73), (5.67, 225.6),
                                         (4.86, 226.93), (4.24, 227.15), (3.35, 227.15), (2.89, 225.65)]):
            ring = []
            for a in arms:
                radius = r
                if j >= 5:
                    radius = .206*r/max(min(abs(cos(a)), abs(sin(a))), .206)
                angle = a+.163+.46*i
                ring.append(add((-x-radius*cos(angle), depth, z+radius*sin(angle))))
            if j:
                plate(prev, ring, detail)
            else:
                bridge(cell, ring, x, z, draw, -1)
            prev = ring
        cap(prev, (-x, 225.65, z), detail)

    for level, c in enumerate(LEVELS):
        atlas = 1283+249*level
        panel_v = 799+332*level
        front = plane(1602, panel_v, 1.47, 1, 0, c)
        # Each drawer has a thick folded front, a narrower tray behind it
        # and two runners pressed down from the underside of the tray.
        for j, (w, h, r, depth, v) in enumerate([
            (274, 96, 3.3, 173, 0), (276, 98, 5.3, 174.7, 3.7), (276, 98, 5.3, 192.5, 18.4),
            (275.3, 97.3, 4.6, 194.2, 21), (273.5, 95.5, 2.8, 195, 24),
        ]):
            row = rect(0, c, w, h, r, depth, 1)
            row.insert(2*stride, add((w, -depth, c+3)))
            row.append(add((-w, -depth, c+3)))
            if not j:
                rear = row
            else:
                band(prev, row, 16, 625, atlas+213+last, atlas+213+v, rear)
            last, prev = v, row
        split = 2*stride
        lower = row[:split+1]+row[-1:]
        upper = row[split:]

        # Slide-in paper stock is recessed behind a brushed metal rim.
        for j, (w, h, r, depth) in enumerate([
            (60, 25, 3.6, 195), (59.3, 24.3, 2.9, 198.4), (58.2, 23.2, 2.1, 199.25),
            (54, 19, 1.5, 199.25), (53.4, 18.4, 1.1, 198.65), (53, 18, .85, 197.3),
        ]):
            row = rect(0, c+39, w, h, r, depth, 1, 1 if low else 2)
            if j:
                plate(prev, row, front)
            else:
                bridge(upper, row, 0, c+39, front)
            prev = row
        cap(row, (0, -197.3, c+39), front)

        # Roll both lips of a deep cup. The finger pocket widens upwards
        # behind the grip before returning to the dark brushed backplate.
        v = 1645+132*level
        pull = [
            (73, 25, 8.6, -29, 195, 0), (72.1, 24.1, 7.7, -29, 197, 4),
            (71.6, 23.6, 7.2, -29, 226.4, 55), (70.56, 22.56, 6.16, -29, 228.96, 59),
            (68, 20, 3.6, -29, 230, 65), (62, 14.8, 3.25, -29.8, 230, 74),
            (60.49, 13.29, 1.74, -29.8, 229.3, 78), (59.85, 12.65, 1.1, -29.8, 227.8, 81),
            (60.02, 12.87, 1.23, -29.78, 223.15, 85), (62.3, 15.4, 3.51, -28.9, 220, 89),
            (63.5, 17.1, 4.71, -28.2, 217.55, 92), (63.5, 17.1, 4.71, -28.2, 201, 107),
            (61.9, 15.5, 3.11, -28.2, 198.9, 111), (60, 13.6, 1.21, -28.2, 198, 115),
        ]
        for j, (w, h, r, dy, depth, offset) in enumerate(pull):
            row = rect(0, c+dy, w, h, r, depth, 1)
            if not j:
                bridge(lower, row, 0, c-29, front)
                rim = row
            else:
                band(prev, row, 1177, 567, v+pull[j-1][-1], v+offset, rim)
            prev = row
        cap(prev, (0, -198, c-28.2), plane(1896, v+38, 2.12, 1, 0, c-28.2))

        reverse = plane(750, atlas+31, .283, 1, 0, c, True)
        left, right = [], []
        for j, (y, drop, v) in enumerate([(167, 0, 0), (160, 1, 5), (-155, 1, 122), (-173, 0, 130)]):
            tray = rect(0, c-8, 268, 84, 5, -y, 1, 2)
            ribs = []
            for sign in (-1, 1):
                for dx, dz in [(-12, 0), (-8, 1), (-3, 8), (0, 9), (3, 8), (8, 1), (12, 0)]:
                    ribs.append(add((sign*238+dx, y, c-92-drop*dz)))
            tray[3:3] = ribs
            top_end = 8+len(ribs)
            left.append(tray[top_end+1])
            right.append(tray[top_end])
            if not j:
                cap(tray, (0, 167, c-8), plane(569, atlas+28, .274, 1, 0, c-8, True))
                tail = tray
                path = list(range(top_end+1, len(tray)))+list(range(top_end+1))
            else:
                band(prev, tray, 16, 443, atlas+last, atlas+v, tail, path=path, taper=j != 2)
            prev, last = tray, v
        bridge(rear, tray, 0, c, reverse)
        # The open-topped tray is joined continuously to the back of its fascia.
        mouth = left+right[::-1]
        draw = plane(570, atlas+122, .295, 2, 0, -3)
        for j, (w, h, r, z, offset) in enumerate([
            (259, 161, 8.3, 76, 0), (257.6, 159.6, 6.9, 75.2, 3),
            (257, 159, 6.3, 73.8, 6), (257, 159, 6.3, -81.1, 52), (254, 156, 3.3, -84, 55),
        ]):
            row = rect(0, -3, w, h, r, c+z, n=1 if low else 2)
            if j == 0:
                bridge(mouth, row, 0, -3, draw, 2)
                guide = row
            else:
                band(prev, row, 16, 443, atlas+147+last, atlas+147+offset, guide)
            prev, last = row, offset
        cap(row, (0, -3, c-84), plane(941, atlas+56, .325, cy=-3))
    return points, faces, uv


def enamel_maps():
    # Fine powder coat, brushed nickel trim and the paper behind each lip.
    v, u = np.indices((SIZE, SIZE), np.float32)+.5
    rng = np.random.default_rng(718)
    noise = rng.random(v.shape, dtype=np.float32)-.5
    base = np.array((.314, .379, .236), np.float32)
    paint = noise+.41*np.cos(.947*u+.15*v)*np.cos(.64*v)
    colour = base*(1+.038*paint[..., None])
    metal = np.zeros_like(u)
    rough = .383+.038*paint
    height = .047*paint
    foot = ((u > 646) & (u < 1071) & (v < 298)) | ((u < 1058) & (v >= 445) & (v < 508))
    colour[foot] = (.018, .019, .017)
    rough[foot] = (.51+.072*noise)[foot]
    inside = (u < 1156) & (v > 1264) & ((v-1283+249) % 249 < 208)
    colour[inside] *= (.68, .72, .74)
    # Shadowed folds just inside the mouths of the drawers.
    relief = np.maximum(abs(u-883)/.866-281.3, abs((v-942+.866*106) % (.866*212)-.866*106)/.866-101.3)
    mouth = (u > 594) & (u < 1164) & (v > 641) & (v < 1250) & (relief < 2.7)
    colour[mouth] *= (.57+.43*np.clip(relief[mouth]/2.7, 0, 1))[:, None]

    screw = (u > 650) & (u < 1061) & (v > 307) & (v < 431)
    rv = np.hypot((u-703+47) % 94-47, v-369)/5.16
    frame = (u > 1160) & (v > 630) & (v < 1625)
    x = abs(u-1602)/1.47
    y = abs((v-799+166) % 332-166-1.47*39)/1.47
    border = np.maximum(x-60, y-25)
    card = frame & (np.hypot(np.maximum(x-56.4, 0), np.maximum(y-21.4, 0)) < 3.6)
    paper = card & (border < -6.99)
    trim = card & ~paper
    shelf = (u > 1160) & (v > 1629)
    cup = shelf & (u < 1759)
    recess = (v-1645+8) % 132-8
    brushed = trim | screw | shelf
    polish = .891+.063*noise+.023*np.sin(2.96*v+.003*u)
    colour[brushed] = polish[brushed, None]*np.array((.692, .705, .717), np.float32)
    rough[brushed] = (.26+.058*noise)[brushed]
    metal[brushed] = .925
    height[brushed] = (.022*noise+.018*np.cos(2.96*v+.003*u))[brushed]
    liner = shelf & ~cup
    colour[liner] *= .121
    rough[liner] += .18
    metal[liner] = .52
    pocket = cup & (recess > 81)
    colour[pocket] *= (1-.83*np.clip((recess[pocket]-81)/34, 0, 1))[:, None]
    rough[pocket] += .09
    colour[screw & (rv > 5.91)] *= .39
    for i in range(4):
        a = .163+.46*i
        x = (u[335:404, 669+94*i:738+94*i]-(703+94*i))/5.16
        y = (v[335:404, 669+94*i:738+94*i]-369)/5.16
        slot = np.minimum(abs(x*cos(a)+y*sin(a)), abs(y*cos(a)-x*sin(a)))
        inside = np.clip((.77-slot)*5, 0, 1)*np.clip((3.51-np.hypot(x, y))*4, 0, 1)
        colour[335:404, 669+94*i:738+94*i] *= 1-.834*inside[..., None]
    colour[paper] = (1+.074*noise[paper, None])*np.array((.889, .827, .667), np.float32)
    rough[paper] = .684
    height[paper] = .046*noise[paper]
    dy, dx = np.gradient(height)
    n = np.stack((-dx, -dy, np.ones_like(dx)), axis=-1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    return np.dstack((colour, metal)), np.dstack((.5+.5*n, rough))


def enamel():
    mat = bpy.data.materials.new("Sage powder coat and brushed steel")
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
        image = bpy.data.images.new("File cabinet "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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


def drawers(mat, low=False):
    points, faces, _ = casework(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("File cabinet", bm, mat, auto_smooth_deg=43)
    apply_all_modifiers(obj)
    return obj


def build():
    boxes = [((0, .0185, .025), (.604, .400, .050)),
             ((0, .0175, .385), (.620, .425, .670))]
    for z in LEVELS:
        boxes.append(((0, -.2125, .001*(z-29)), (.146, .035, .050)))
    return {"objects": [drawers(enamel())], "collider_boxes": boxes}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv = casework(low)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    charts = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    for f in mesh.polygons:
        chart = charts[frozenset(f.vertices)]
        for loop, vertex in zip(f.loop_indices, f.vertices):
            for layer in mesh.uv_layers:
                layer.data[loop].uv = chart[vertex]


def layout_lod1_uv0(lod1_objs):
    target = lod1_objs[0]
    reduced = drawers(target.data.materials[0], low=True)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, low=True)
