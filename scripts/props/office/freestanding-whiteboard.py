"""Double-sided ceramic whiteboard with spun pivot caps and cantilever castors."""
from math import atan2, cos, dist, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object

PROP_META = {
    "id": "freestanding-whiteboard", "category": "office", "budget_tier": "furniture", "tex_res": 2048,
    "name_ja": "キャスター付き両面ホワイトボード", "name_en": "Double-Sided Mobile Whiteboard",
    "tags": ["オフィス", "会議室", "教室", "ホワイトボード", "白板", "両面", "キャスター", "マーカー",
             "office", "meeting room", "whiteboard", "classroom", "castors", "furniture"],
    "description_ja": "幅153cm、奥行62cm、高さ141cmの両面ホワイトボードです。左右の支柱と4個のキャスターで幅140cmの板を支え、手前にマーカー用の受け皿を付けました。板と車輪は固定しています。",
    "description_en": "A double-sided whiteboard with a 140 × 83 cm panel, a curved marker ledge and four rubber castors. Panel and wheels are fixed. Overall size 153 × 62 × 141 cm.",
    "collider_mode": "boxes", "studio_backdrop": (.197, .202, .223),
    "closeup_targets": [
        ("Pivot collar", (.731, 0, .995), (.165, -.116, .04)),
        ("Marker ledge", (.556, -.035, .602), (.145, -.186, .082)),
        ("Tyre and fork", (.728, -.264, .059), (-.158, -.115, -.02)),
        ("Hub", (-.734, -.264, .034), (-.118, -.056, .009)),
        ("Rear frame", (.662, .018, 1.374), (.121, .199, .082)),
    ],
    "cross_sections": [("Castor stems", "Y", -.264), ("Board pivot", "Z", .995)],
}
SIZE = PROP_META["tex_res"]
CORNERS = ((-1, -1), (1, -1), (1, 1), (-1, 1))


def board(low=False):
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
        for k, (sx, sy) in enumerate(CORNERS):
            for j in range(n+1):
                t = pi+.5*pi*(k+j/n)
                x, y = cx+sx*(w-r)+r*cos(t), cy+sy*(h-r)+r*sin(t)
                p = ((depth, x, y), (x, -depth, y), (x, y, depth))[axis]
                row.append(add(p))
        return row

    def plane(x, y, scale, axis=2, cx=0, cy=0, reverse=False):
        def project(i):
            a, b, z = points[i]
            a, b = ((b, z), (a, z), (a, b))[axis]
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

    def bridge(a, b, cx, cy, draw, axis=0):
        def angle(i):
            x, y, z = points[i]
            x, y = ((y, z), (x, z), (x, y))[axis]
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

    def band(a, b, x, width, v0, v1, guide=None, skip=()):
        src = a if guide is None else guide
        length = [0.]
        for i in range(len(a)):
            length.append(length[-1]+dist(points[src[i]], points[src[(i+1) % len(a)]]))
        for i in range(len(a)):
            if i not in skip:
                j = (i+1) % len(a)
                q, r = [x+width*d/length[-1] for d in length[i:i+2]]
                patch((a[i], a[j], b[j], b[i]), [(q, v0), (r, v0), (r, v1), (q, v1)])

    def ring(x, y, z, radius, count, axis=0):
        row = []
        for i in range(count):
            a = tau*i/count
            c, s = radius*cos(a), radius*sin(a)
            row.append(add((x, y+c, z+s) if axis == 0 else (x+c, y+s, z)))
        return row

    # The two enamel faces sit below two bevels and a thin recessed gasket.
    axles = []
    count = 3 if low else 6
    stride = count+1
    for j, (w, r, depth, v) in enumerate([
        (696, 22, -17.5, 1538), (699, 25, -16.3, 1542), (700, 26, -13.5, 1546),
        (700, 26, 13.5, 1570), (699, 25, 16.3, 1574), (696, 22, 17.5, 1578),
    ]):
        row = rect(0, 995, w, w-285, r, depth, 1, count)
        if not j:
            rear = row
        else:
            skip = (2*stride-1, 4*stride-1) if j == 3 else ()
            band(prev, row, 17, 1220, last, v, rear, skip)
            if skip:
                for k in skip:
                    a = (k+1) % len(row)
                    axles.append((prev[k], prev[a], row[a], row[k]))
        prev, last = row, v
    for back, outer in enumerate((row, rear)):
        draw = plane(637, 383+759*back, .884, 1, 0, 995, back)
        for j, (w, r, depth) in enumerate([
            (670, 10, 17.5), (667, 7, 16.5), (665.5, 5.5, 13.4),
            (663.7, 4.4, 13.1), (662, 3.1, 14), (660, 2.2, 14),
        ]):
            row = rect(0, 995, w, w-285, r, -depth if back else depth, 1, count)
            if j == 0 and not back:
                for k in range(len(outer)):
                    f = (outer[k-1], outer[k], row[k], row[k-1])
                    if k == stride:
                        slot = f
                    else:
                        draw(f)
            else:
                plate(outer, row, draw)
            outer = row
        cap(row, (0, 14 if back else -14, 995), draw)
    # Return the front lip through a circular bend. All four exposed edges
    # have a rolled section, including the ends of the ledge.
    path = [(17.5, 596, 0, 576, 5), (19.75, 596, 0, 575, 3), (67, 596, 0, 575, 3)]
    count = 3 if low else 7
    for i in range(1, count+1):
        a = .5*pi*i/count
        path.append((67+10*sin(a), 606-10*cos(a), a, 575, 3))
    path.extend([(77, 611, .5*pi, 575, 3), (77, 612.7, .5*pi, 574.3, 2.3),
                 (77, 613.5, .5*pi, 573, 1)])
    for j, (d, z, a, w, h) in enumerate(path):
        row = []
        r = .69*h
        for k, (sx, sy) in enumerate(CORNERS):
            for m in range(steps+1):
                t = pi+.5*pi*(k+m/steps)
                b = sy*(h-r)+r*sin(t)
                row.append(add((sx*(w-r)+r*cos(t), -d+b*sin(a), z+b*cos(a))))
        if not j:
            bridge(slot, row, 0, 596, plane(637, 383, .884, 1, 0, 995), 1)
            guide = row
            v = 1610
        else:
            upper = v+2.74*dist(path[j-1][:2], (d, z))
            band(prev, row, 22, 1214, v, upper, guide)
            v = upper
        prev = row
    cap(row, (0, -77, 613.5), plane(635, 1854, 1, 2, 0, -77))

    # Both stands are handed. Build in local right-hand coordinates, then
    # reflect the left stand together with its winding and atlas strip.
    stride = steps+1
    for side, support in enumerate(axles):
        start, first = len(points), len(faces)
        if side:
            support = support[::-1]
        for i, (w, r, z, v) in enumerate([
            (21, 7.5, 134, 18), (18.5, 5, 137, 21), (18.5, 5, 935, 819),
            (18.5, 5, 1032, 916), (18, 4.5, 1034, 918), (16, 2.5, 1035, 921),
        ]):
            row = rect(735, 0, w, w, r, z)
            if not i:
                stem = row
            else:
                skip = (2*stride-1, 4*stride-1) if i == 3 else ()
                band(prev, row, 1282, 135, last, v, stem, skip)
                if skip:
                    outer, inner = [(prev[k], prev[(k+1) % len(row)], row[(k+1) % len(row)], row[k]) for k in skip]
            prev, last = row, v
        cap(row, (735, 0, 1035), plane(1574, 882, 1.71, 2, 735))
        n = 12 if low else 18
        for i, (x, r, v) in enumerate([
            (700, 11, 1888), (702.6, 12, 1893), (704, 12, 1896), (705, 8.5, 1903),
            (711.7, 8.5, 1916), (713, 11.8, 1923), (716.5, 11.8, 1930),
        ]):
            row = ring(x, 0, 995, r, n)
            if i:
                band(prev, row, 22, 201, last, v)
            else:
                bridge(support, row, 0, 995, plane(1462, 438, .914, 0, 0, 995))
            prev, last = row, v
        bridge(inner[::-1], row, 0, 995, plane(1534, 742, 1.68, 0, 0, 995, True))

        # Flared handwheel, satin machined face, and a recessed Allen key socket.
        for i, (x, r, v) in enumerate([
            (753.5, 11.8, 1887), (755.8, 11.8, 1894), (756, 20.4, 1911),
            (757.6, 22.5, 1917), (761.5, 22.5, 1926), (763.8, 21.3, 1932),
            (765, 18.9, 1938),
        ]):
            row = ring(x, 0, 995, r, n)
            if i:
                band(prev, row, 263, 289, last, v)
            else:
                bridge(outer, row, 0, 995, plane(1600, 742, 1.68, 0, 0, 995))
            prev, last = row, v
        lens = plane(1463, 1445, 4, 0, 0, 995)
        for x, r in [(765, 15.1), (764.3, 14.4), (764.25, 9), (764.64, 8), (764.64, 6)]:
            row = ring(x, 0, 995, r, n)
            plate(prev, row, lens)
            prev = row
        socket = ring(764.64, 0, 995, 4.15, 6)
        bridge(row, socket, 0, 995, lens)
        inset = ring(761.3, 0, 995, 3.68, 6)
        plate(socket, inset, lens)
        cap(inset, (761.3, 0, 995), lens)

        # Base extrusion with real openings underneath for the two swivel stems.
        for i, (w, h, r, z, v) in enumerate([
            (21, 304.5, 5.5, 86, 19), (25, 308.5, 9.5, 87.5, 22),
            (26.5, 310, 11, 91.5, 25), (26.5, 310, 11, 128.5, 52),
            (25, 308.5, 9.5, 132.5, 55), (21.7, 305.2, 6.2, 134, 59),
        ]):
            row = rect(735, 0, w, h, r, z, n=2 if low else 4)
            m = len(row)//2
            row[m:m] = [add((735+w, y, z)) for y in (-23, 0, 23)]
            row.extend(add((735-w, y, z)) for y in (23, 0, -23))
            if i:
                band(prev, row, 1438, 183, last, v, bottom)
            else:
                bottom = row
            prev, last = row, v
        draw = plane(1534, 347, .87, 2, 735)
        bridge(row[m:m+3]+row[-3:], stem, 735, 0, draw, 2)
        for section, y in ((row[:m+1]+row[-1:], -163), (row[m+2:-2], 163)):
            cap(section, (735, y, 134), draw)
        pads = [bottom[:m+2]+bottom[-2:], bottom[m+1:-1]]
        for wheel, (cell, y) in enumerate(zip(pads, (-264, 264))):
            u = 1280+183*wheel
            for j, (r, h, v) in enumerate([(10, 81, 948), (10, 83.4, 951),
                                             (12, 84.5, 953), (12, 86, 956)]):
                row = ring(730, y, h, r, 8 if low else 12, 2)
                if j:
                    band(prev, row, u, 159, last, v)
                else:
                    pin = row
                prev, last = row, v
            bridge(cell, row, 730, y, plane(1601, 347, .87, 2, 735, 0, True), 2)
            # A formed steel bracket inside the wheel turns up into the stem.
            # Leave 3 mm above the tread, and 6 mm at the rotating sidewall.
            n = 6 if low else 10
            outline = [(-15*cos(i*pi/n), 36-15*sin(i*pi/n)) for i in range(n+1)]
            outline.extend([(15, 75), (15, 81), (-15, 81), (-15, 75)])
            rear = [add((708, y+b, z)) for b, z in outline]
            cheek = [add((716, y+b, z)) for b, z in outline]
            cap(rear, (708, y, 47), plane(u+38, 1698, 1.973, 0, y, 50, True))
            band(rear, cheek, u, 159, 1799, 1810)
            # The upper rectangle becomes the end of the bracket.
            top = [cheek[-1], *cheek[-4:-1]]
            end = [add((745, y+b, z)) for b, z in [(-15, 75), (15, 75), (15, 81), (-15, 81)]]
            band(top, end, u, 159, 1828, 1875, skip=(2,))
            cap(end, (745, y, 78), plane(u+78, 2012, 3.4, 0, y, 78))
            plate_top = (end[3], end[2], top[2], top[3])
            bridge(plate_top, pin, 730, y, plane(u+79, 1935, 2.96, 2, 730, y), 2)

            # Stepped axle, moulded tyre and dished centre. The tyre has a
            # flat contact across the full width of its central land.
            n = 16 if low else 24
            hub = cheek[:-3]+cheek[-1:]
            for j, (x, r, v) in enumerate([
                (716, 8.3, 985), (721, 8.3, 993), (722, 15.5, 1007),
                (722, 29, 1034), (723.7, 33.6, 1044), (728, 36, 1054),
                (746, 36, 1090), (750.5, 33.8, 1100), (752, 29.2, 1110),
                (752, 24, 1121), (751.2, 22.7, 1125), (750.4, 21, 1129),
                (750.8, 19.6, 1133), (753, 17.8, 1139), (753, 16.1, 1143),
            ]):
                row = ring(x, y, 36, r, n)
                if j:
                    band(prev, row, u, 159, last, v)
                else:
                    bridge(hub, row, y, 36, plane(u+119, 1698, 1.973, 0, y, 50))
                prev, last = row, v
            dish = plane(u+79, 1261, 4.26, 0, y, 36)
            for x, r in [(751, 13.5), (750.9, 8.4), (752.9, 6.5), (753.6, 4.3)]:
                row = ring(x, y, 36, r, n)
                plate(prev, row, dish)
                prev = row
            cap(row, (753.8, y, 36), dish)
        if side:
            for j in range(start, len(points)):
                x, y, z = points[j]
                points[j] = (-x, y, z)
            for j in range(first, len(faces)):
                faces[j] = faces[j][::-1]
                uv[j] = [((3308 if u*SIZE > 1260 else 1264)/SIZE-u, v) for u, v in uv[j][::-1]]
    return points, faces, uv


def ceramic_maps():
    # Warm powder coat around a neutral white ceramic writing surface.
    v, u = np.indices((SIZE, SIZE), dtype=np.float32)+.5
    seed = np.random.default_rng(106)
    noise = seed.random(v.shape, dtype=np.float32)-.5
    powder = noise+.27*np.sin(.97*u)*np.cos(.76*v)
    colour = np.array((.721, .708, .674), np.float32)*(1+.035*powder[..., None])
    rough = .323+.038*powder
    height = .049*powder
    metal = np.zeros_like(u)

    board = (u < 1268) & (v < 1528)
    d = np.maximum(abs(u-637)/.884-665, abs((v-3.5) % 759-379.5)/.884-380)
    face = board & (d < -2.2)
    pearl = .006*noise+.004*np.cos(.028*v+.13*np.sin(.17*u))+.002*np.sin(.92*v+.003*u)
    colour[face] = (1+pearl[face, None])*np.array((.792, .804, .82), np.float32)
    rough[face] = .244+.031*noise[face]
    height[face] = .006*noise[face]
    bead = board & (abs(d) < 2.2)
    colour[bead] *= (.303+.619*np.clip((abs(d[bead])-1.04)/1.21, 0, 1))[:, None]
    rough[bead] = .429
    # Brushed aluminium on the frame and curled marker trough.
    rails = (board & (d >= 2.2)) | ((v >= 1528) & (v < 1874) & (u < 1268))
    brush = .947+.028*np.cos(2.345*v+.01*u)+.031*noise
    colour[rails] = np.array((.764, .764, .754), np.float32)*brush[rails, None]
    metal[rails] = .496
    rough[rails] = .303+.059*noise[rails]
    height[rails] = .013*noise[rails]+.011*np.sin(2.345*v[rails]+.01*u[rails])

    # The two handed UV strips share the same finish, with independent grain.
    x = np.minimum(u, 3308-u)
    base = (u >= 1268) & (v > 935)
    hub = np.hypot((x-1359+91.5) % 183-91.5, v-1261)/4.26
    knob = np.hypot(x-1463, v-1445)/4
    alloy = (base & ((v < 1015) | (v > 1621) | (hub < 8.5) | (knob < 8.55)))
    alloy |= (u < 1268) & (v >= 1875) & (np.minimum(u, 1264-u) < 240)
    polish = .867+.057*noise+.035*np.sin(2.02*u+.085*v)
    colour[alloy] = polish[alloy, None]*np.array((.622, .643, .666), np.float32)
    metal[alloy] = .893
    rough[alloy] = .248+.066*noise[alloy]
    height[alloy] = .019*noise[alloy]
    rubber = base & (v > 1018) & (v < 1127)
    t = np.clip((v[rubber]-1027)/21, 0, 1)*np.clip((1123-v[rubber])/25, 0, 1)
    grain = noise[rubber]
    colour[rubber] = np.array((.012, .013, .016), np.float32)*(1+.57*grain+.64*t)[:, None]
    rough[rubber] = .512+.076*grain+.113*t
    height[rubber] = .097*grain
    trim = base & ((abs(knob-14.4) < .73) | (abs(hub-12.8) < 1.08))
    colour[trim] *= .71
    socket = knob < 3.87
    colour[socket] *= .068
    rough[socket] = .52
    dy, dx = np.gradient(height)
    n = np.stack((-dx, -dy, np.ones_like(dx)), axis=-1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    return np.dstack((colour, metal)), np.dstack((.5+.5*n, rough))


def ceramic():
    mat = bpy.data.materials.new("Ceramic enamel, aluminium and rubber")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    normal = nt.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "UVMap"
    nt.links.new(normal.outputs[0], bsdf.inputs["Normal"])
    for pixels, channel, socket in zip(ceramic_maps(), ("Metallic", "Roughness"),
                                       (bsdf.inputs["Base Color"], normal.inputs["Color"])):
        image = bpy.data.images.new("Whiteboard "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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


def mobile_board(mat, low=False):
    points, faces, _ = board(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Whiteboard", bm, mat, auto_smooth_deg=43)
    apply_all_modifiers(obj)
    return obj


def build():
    boxes = [((0, 0, .995), (1.400, .035, .830)),
             ((0, -.049, .603), (1.150, .063, .021))]
    for s in (-1, 1):
        boxes.extend([((.735*s, 0, .5845), (.037, .037, .901)),
                      ((.735*s, 0, .11), (.053, .620, .048)),
                      ((.7325*s, 0, .995), (.065, .032, .032))])
        for y in (-.264, .264):
            boxes.append(((.731*s, y, .043), (.045, .066, .086)))
    return {"objects": [mobile_board(ceramic())], "collider_boxes": boxes}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv = board(low)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    charts = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    for f in mesh.polygons:
        chart = charts[frozenset(f.vertices)]
        for loop, vertex in zip(f.loop_indices, f.vertices):
            for layer in mesh.uv_layers:
                layer.data[loop].uv = chart[vertex]


def layout_lod1_uv0(lod1_objs):
    target = lod1_objs[0]
    reduced = mobile_board(target.data.materials[0], low=True)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, low=True)
