"""Splayed ash writing desk with a mortised frame and a riveted leather loop."""
from math import atan2, cos, dist, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object

PROP_META = {
    "id": "office-writing-desk", "category": "office", "budget_tier": "furniture", "tex_res": 2048,
    "name_ja": "革の引き手の木製デスク", "name_en": "Ash Writing Desk with Leather Pull",
    "tags": ["オフィス", "事務所", "机", "デスク", "書斎", "引き出し", "木製", "タモ", "革",
             "office", "writing desk", "study", "wood", "ash", "drawer", "leather", "furniture"],
    "description_ja": "幅126cm、奥行66.5cm、高さ72cmのタモ材のデスクです。左の引き出しには黒い革の輪を真鍮の鋲で留め、外に開いた脚を三方の貫でつなぎました。引き出しは閉じた状態で固定しています。",
    "description_en": "An ash desk with tapered legs, three stretchers and a black leather loop held by a brass stud. The left drawer is fixed shut. Measures 126 × 66.5 × 72 cm.",
    "collider_mode": "boxes", "studio_backdrop": (.196, .205, .22),
    "closeup_targets": [
        ("Folded leather", (-.28, -.301, .611), (.153, -.202, .037)),
        ("Drawer reveal", (-.481, -.274, .621), (-.13, -.273, -.072)),
        ("Rail joint", (.567, .256, .543), (.21, .193, .016)),
        ("Ash edge", (.565, -.291, .685), (.193, -.211, .12)),
        ("Foot pad", (.604, -.309, .025), (.074, -.133, -.021)),
    ],
    "cross_sections": [("Drawer and pull", "X", -.28), ("Rear apron", "Y", .26)],
}
SIZE = PROP_META["tex_res"]
LEGS = ((-1, -1), (1, -1), (1, 1), (-1, 1))


def leg(sx, sy, z):
    t = z/674
    return sx*(604-43*t), sy*(309-51*t), 18+14*t


def desk(low=False):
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
            if axis in (0, 3):
                x, y = (-y if axis else y), z
            elif axis != 2:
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

    def band(a, b, x, width, v0, v1, guide=None, skip=(), path=None, turn=False):
        walk = path if path is not None else list(range(len(a)))+[0]
        edges = list(zip(walk, walk[1:]))
        src = a if guide is None else guide
        length = [0.]
        for i, j in edges:
            length.append(length[-1]+dist(points[src[i]], points[src[j]]))
        for k, (i, j) in enumerate(edges):
            q, r = [x+width*d/length[-1] for d in length[k:k+2]]
            if i in skip:
                continue
            tex = [(q, v0), (r, v0), (r, v1), (q, v1)]
            if turn:
                tex = [(v, 2*x+width-u) for u, v in tex]
            patch((a[i], a[j], b[j], b[i]), tex)

    # Crown the edges of the 46 mm slab. Its underside has five openings for
    # the four shoulders and the hanging drawer case, all sharing the same shell.
    n = 4 if low else 8
    for i, (inset, z, v) in enumerate([
        (8, 674, 806), (4, 675, 809), (1.1, 678, 812), (0, 682, 815),
        (0, 714, 837), (.8, 717, 839), (3, 719.2, 841), (6, 720, 843),
    ]):
        row = rect(0, 0, 630-inset, 332.5-inset, 19-inset, z, n=n)
        if i:
            band(prev, row, 16, 2016, last, v, underside)
        else:
            underside = row
        prev, last = row, v
    cap(row, (0, 0, 720), plane(747, 398, 1.16))
    draw = plane(1762, 155, .424, reverse=True)
    grid = {(x, y): add((x, y, 674))
            for x in (-615, -513, 513, 615) for y in (-317, 0, 317)}
    belt = [grid[x, -317] for x in (-615, -513, 513, 615)]+[grid[615, 0]]
    belt += [grid[x, 317] for x in (615, 513, -513, -615)]+[grid[-615, 0]]
    bridge(underside, belt, 0, 0, draw, 2)
    middle = [grid[-513, -317], grid[513, -317], grid[513, 0],
              grid[513, 317], grid[-513, 317], grid[-513, 0]]
    collar = rect(-280, -78, 226, 226, 11, 674)
    bridge(middle, collar, -280, -78, draw, 2)

    # Flatten each leg along its length. Trim the two inner sides to receive
    # the rails, then recess the matching brass fixing in the opposite face.
    ends = {}
    hardware = 0
    stride = steps+1
    for index, (sx, sy) in enumerate(LEGS):
        bottom = 868+253*index
        profile = [(0, -5, 17), (1, -3, 19), (3, -3, 22),
                   (3, -1.7, 25), (4.7, 0, 28), (471, 0, 623),
                   (557, 0, 733), (666, 0, 874), (671, 0, 880),
                   (673, 1.5, 883), (674, 4, 887)]
        # Store the two short sides, the back stretcher and the apron by their axis.
        joints = [(5, 2 if sy < 0 else 0, index % 2 if sy < 0 else 1-index % 2,
                   sx*571, 515, 19, 17)]
        if sy > 0:
            side = 1 if sx < 0 else 3
            joints.extend([(5, side, 2, 270, 515, 18, 17), (6, side, 3, 262, 625, 17, 32)])
        for i, (z, shoulder, u) in enumerate(profile):
            x, y, w = leg(sx, sy, z)
            row = rect(x, y, w+shoulder, w+shoulder, (w+shoulder)*.197, z)
            if not i:
                cap(row, (x, y, 0), plane(68+111*index, 1961, 3, cx=x, cy=y, reverse=True))
                guide = row
            else:
                holes = [(k, bar, c, level, half, h) for j, k, bar, c, level, half, h in joints if j == i-1]
                missing = [((k+s) % 4)*stride+steps for k, *_ in holes for s in (0, 2)]
                # Leave the uncut charts in place on both sides of each opening.
                for k in range(4):
                    walk = [j % len(row) for j in range(k*stride, (k+1)*stride+1)]
                    v0 = bottom+58*k
                    band(prev, row, v0, 58, last, u, guide, skip=missing, path=walk, turn=True)
                    if k*stride+steps not in missing:
                        continue
                    start = SIZE*uv[-1][2][1]
                    p, q = k*stride+steps, ((k+1)*stride) % len(row)
                    cell = (prev[p], prev[q], row[q], row[p])
                    axis = (1, 0, -1, 3)[k]
                    sign = 1 if k < 2 else -1

                    def project(a, b, depth=0):
                        lx, ly, hw = leg(sx, sy, b)
                        d = (ly if k % 2 == 0 else lx) + (-1 if k in (0, 3) else 1)*(hw+depth)
                        return add((a, d, b) if k % 2 == 0 else (d, a, b))

                    def skin(f):
                        t = []
                        for vertex in f:
                            xx, yy, zz = points[vertex]
                            lx, ly, hw = leg(sx, sy, zz)
                            offset = xx-lx if k % 2 == 0 else yy-ly
                            s = .5+.5*sign*offset/(hw*.803)
                            a = (zz-profile[i-1][0])/(z-profile[i-1][0])
                            t.append((last+(u-last)*a, start*(1-s)+v0*s))
                        patch(f, t)

                    for inner, bar, c, level, half, h in holes:
                        if k == inner:
                            edge = []
                            for m, (du, dz) in enumerate(LEGS):
                                for r in range(steps+1):
                                    a = pi+.5*pi*(m+r/steps)
                                    edge.append(project(c+du*(half-4)+4*cos(a), level+dz*(h-4)+4*sin(a)))
                            if sign < 0:
                                loop = edge[::-1]
                            else:
                                loop = edge
                            bridge(cell, loop, sign*c, level, skin, axis)
                            ends.setdefault(bar, {})[sign] = edge
                        if k == (inner+2) % 4:
                            centre = 490+56*hardware
                            hardware += 1

                            def detail(f):
                                patch(f, [(centre+3.08*sign*(points[v][k % 2]-c),
                                           1961+3.08*(points[v][2]-level)) for v in f])

                            count = 10 if low else 20
                            for j, (radius, d) in enumerate([(6.8, 0), (5.78, -1.7), (5.25, -.56),
                                                              (4.25, .43), (2.58, .92)]):
                                pins = [project(c+sign*radius*cos(tau*l/count), level+radius*sin(tau*l/count), d)
                                        for l in range(count)]
                                if not j:
                                    bridge(cell, pins, sign*c, level, skin, axis)
                                else:
                                    plate(prior, pins, detail)
                                prior = pins
                            ctr = project(c, level, 1.05)
                            for j in range(count):
                                detail((pins[j-1], pins[j], ctr))
            prev, last = row, u
        box = [grid[a, b] for a, b in ((sx*513, 0), (sx*615, 0), (sx*615, sy*317), (sx*513, sy*317))]
        bridge(box if sx*sy > 0 else box[::-1], row, x, y, draw, 2)

    for bar, nodes in ends.items():
        v = 871+139*bar
        band(nodes[1], nodes[-1], v, 116, 943, 1601 if bar < 2 else 2029, turn=True)

    # Hollow cabinet. The tray is free of both jambs and bears on the sill.
    for j, (w, r, z, v) in enumerate([
        (219, 3, 568, 321), (222.5, 6.5, 569.5, 324), (224, 8, 573, 327),
        (224, 8, 664, 377), (222.5, 6.5, 667.5, 380), (219, 3, 669, 383),
        (219, 3, 671, 386), (222, 8, 673, 389), (226, 11, 674, 392),
    ]):
        row = rect(-280, -78, w, w, r, z) if z < 674 else collar
        if j == 0:
            cap(row, (-280, -78, z), plane(1623, 519, .538, 2, -280, -78, True))
            base = row
        else:
            band(prev, row, 1508, 518, last, v, base, skip=(steps,) if j == 3 else ())
            if j == 3:
                slot = (prev[steps], prev[stride], row[stride], row[steps])
        prev, last = row, v
    front = plane(1764, 730, 1.199, 1, -280, 618.5)
    for j, (w, h, r, depth) in enumerate([(213, 43.2, 5, 302), (211.35, 41.55, 3.35, 301.28),
                                           (211, 41.2, 3, 299.5)]):
        row = rect(-280, 618.5, w, h, r, depth, 1)
        if j == 0:
            bridge(slot, row, -280, 618.5, front)
        else:
            plate(prev, row, front)
        prev = row
    back = rect(-280, 618.5, 211, 41.2, 3, -132, 1)
    band(prev, back, 1763, 257, 416, 520)
    cap(back, (-280, 132, 618.5), plane(1890, 577, .545, 1, -280, 618.5))

    # Join the drawer front directly to an open-topped tray.
    for j, (w, h, r, depth, v) in enumerate([
        (207, 37.4, 3.8, 284, 1458), (208, 38.4, 4.8, 285, 1461),
        (208, 38.4, 4.8, 301, 1474), (207, 37.4, 3.8, 303.8, 1478),
        (204, 34.4, 1.8, 305, 1483),
    ]):
        row = rect(-280, 618.5, w, h, r, depth, 1)
        row.insert(2*stride, add((-280+w, -depth, 636)))
        row.append(add((-280-w, -depth, 636)))
        if j:
            band(prev, row, 955, 707, last, v, rear)
        else:
            rear = row
        prev, last = row, v
    split = 2*stride
    tab = [row[:split+1]+row[-1:], row[split:]]
    front = plane(1308, 1564, 1.702, 1, -280, 618.5)
    tail = rect(-280, 615.3, 204, 38, 4, -125, 1)
    cap(tail, (-280, 125, 615.3), plane(1084, 1677, .59, 1, -280, 615.3, True))
    nose = rect(-280, 617.9, 204, 35.4, 4, 284, 1)
    # Ease the tray up towards the fascia to clear the front lip.
    bridge(rear, nose, -280, 618.5, plane(1457, 1677, .78, 1, -280, 618.5, True))
    mid = rect(-280, 615.3, 204, 38, 4, 260, 1)
    band(tail, mid, 959, 321, 1731, 1864, skip=(3*stride-1,))
    band(mid, nose, 959, 321, 1864, 1873, tail, skip=(3*stride-1,))
    mouth = (nose[3*stride], nose[3*stride-1], mid[3*stride-1], tail[3*stride-1], tail[3*stride], mid[3*stride])
    top = plane(1491, 1812, .429, 2, -280, -79.5)
    for j, (w, r, z, v) in enumerate([
        (194, 9, 653.3, 1933), (192.5, 7.5, 652.6, 1936), (192, 7, 651, 1939),
        (192, 7, 591, 1960), (189, 4, 588, 1964),
    ]):
        row = rect(-280, -79.5, w, w, r, z)
        if not j:
            bridge(mouth, row, -280, -79.5, top, 2)
            guide = row
        else:
            band(prev, row, 959, 346, last, v, guide)
        prev, last = row, v
    cap(row, (-280, -79.5, 588), plane(1199, 2009, .139, 2, -280, -79.5))

    # A single bent strip. Sweep the leather around the bottom turn and
    # back into the drawer, with an opening for a domed brass stud.
    count = 3 if low else 6
    path = [(305+3.5*sin(t), 620.5+3.5*cos(t), t*180/pi)
            for t in (.5*pi*j/count for j in range(count+1))]
    path.append((308.5, 580, 90))
    count = 6 if low else 12
    for j in range(1, count+1):
        t = pi*j/count
        path.append((318-9.5*cos(t), 580-9.5*sin(t), 90-t*180/pi))
    path.extend([(327.5, 631, 270), (327.5, 646, 270)])
    count = 3 if low else 6
    for j in range(1, count+1):
        t = .5*pi*j/count
        path.append((324+3.5*cos(t), 646+3.5*sin(t), 270-t*180/pi))
    path.append((305, 649.5, 180))
    v = 1465
    for j, (depth, z, theta) in enumerate(path):
        row = []
        for k, (sx, sy) in enumerate(LEGS):
            for n in range(steps+1):
                a = pi+.5*pi*(k+n/steps)
                x, b = -280+16*sx+1.35*cos(a), .9*sy+1.35*sin(a)
                row.append(add((x, -depth-b*sin(theta*pi/180), z+b*cos(theta*pi/180))))
        if j == 0:
            bridge(tab[0], row, -280, 624, front)
            guide = row
        else:
            v1 = v+2.59*dist(path[j-1][:2], (depth, z))
            band(prev, row, 1700, 256, v, v1, guide, skip=(steps,) if z == 646 else ())
            if z == 646:
                cell = (prev[steps], prev[stride], row[stride], row[steps])
                u0, u1 = SIZE*uv[-3*stride][0][0], SIZE*uv[-3*stride-1][1][0]
                # The two stitched edges continue past the brass pin.
                def leather(f):
                    patch(f, [(u1+(points[i][0]+296)*(u0-u1)/32, v+2.59*(points[i][2]-631)) for i in f])

                segments = 16 if low else 32
                for k, (radius, y) in enumerate([(6.2, 329.75), (5.76, 330.92), (4.71, 331.74),
                                                  (2.88, 332.18), (1.04, 332.38)]):
                    studs = [add((-280+radius*cos(tau*r/segments), -y, 638.5+radius*sin(tau*r/segments)))
                             for r in range(segments)]
                    coin = plane(1488, 1974, 8, 1, -280, 638.5)
                    if not k:
                        bridge(cell, studs, -280, 638.5, leather)
                    else:
                        plate(previous, studs, coin)
                    previous = studs
                cap(studs, (-280, -332.4, 638.5), coin)
            v = v1
        prev = row
    bridge(tab[1], row[::-1], -280, 649.5, front)
    return points, faces, uv


def ash_maps():
    # Slip-matched ash. Model the exposed growth rings as a cut through an
    # undulating trunk, with bands of wider earlywood pores and short rays.
    v, u = np.indices((SIZE, SIZE), dtype=np.float32)+.5
    rng = np.random.default_rng(227)
    fine = rng.random(u.shape, dtype=np.float32)-.5
    plank = np.floor(v/161)
    p = plank*8.514
    s = v % 161-80+13*np.sin(p)
    x = u+72*np.sin(p)
    drift = .011*x*np.sin(p+.45)+2.3*np.sin(.011*x+.031*v)+.72*np.cos(.035*x+.009*v)
    b = s+drift+.45*np.sin(.13*s-.018*x)
    cut = (183+18*np.cos(p)+9*np.sin(.008*x+p)+12*np.cos(.0031*x+.41*p))
    radius = np.hypot(b, cut)+.48*np.sin(.049*v+.012*x)+.063*fine
    age = 1.94*radius+.41*np.sin(.47*radius)+.62*np.sin(.17*radius+p)
    spring = np.maximum(0, np.sin(age))**5
    fibers = np.sin(1.92*b+.034*x+1.12*np.sin(.053*x+.48*b))
    ray = np.maximum(0, np.cos(2.33*b-.102*x+np.cos(.148*x+.23*b)))**12
    pores = np.clip(.38+1.9*fine+.42*fibers, 0, 1)*spring
    coat = 1+.039*np.sin(p+.72)-.038*np.cos(age-.37)+.029*fibers+.042*fine+.041*ray-.127*pores
    coat -= .051*np.exp(-np.minimum(v % 161, 161-v % 161)**2)
    # Darker edge grain and recessed drawer lining.
    coat[(v > 797) & (v < 855)] *= .902
    coat[(u > 1755) & (v > 400) & (v < 630)] *= .64
    coat[(u < 924) & (v > 850)] *= .918
    course = np.array((.745, .432, .185), dtype=np.float32)
    colour = coat[..., None]*course
    metal = np.zeros_like(u)
    height = .021*fibers+.019*fine+.029*np.sin(age)-.093*pores+.024*ray
    rough = .339+.073*pores+.044*fine+.025*np.sin(age+1.7)
    pad = ((u < 456) & (v > 1873)) | ((v > 854) & (v < 1864) & (u < 23.5))
    colour[pad] = (.063, .044, .028)
    rough[pad] = .69
    pin = (u >= 456) & (u < 937) & (v > 1873)
    brass = pin | ((u > 1368) & (u < 1628) & (v > 1910))
    shine = .953+.063*fine+.011*np.sin(v*2.73+u*.41)
    shine[pin] *= 1-.767*np.clip((np.hypot((u[pin]-490+28) % 56-28, v[pin]-1961)-16)*.74, 0, 1)
    colour[brass] = shine[brass, None]*np.array((.912, .541, .183), np.float32)
    metal[brass] = .943
    rough[brass] = .228+.047*fine[brass]
    height[brass] = .024*fine[brass]

    leather = (v > 1430) & (u > 1680)
    a, b, noise = u[leather], v[leather], fine[leather]
    pebble = .64*noise+.32*np.cos(.76*a-.54*b)*np.sin(.83*b+.67*a)
    colour[leather] = (1+.535*pebble[:, None])*np.array((.023, .017, .014), np.float32)
    rough[leather] = .421+.105*pebble
    height[leather] = .186*pebble
    edge = abs((a-1700) % 128-61)
    stitch = np.clip(1.8-abs(edge-43.5), 0, 1)*np.clip(3.9-abs((b+.38*a) % 10-5), 0, 1)
    colour[leather] += stitch[:, None]*np.array((.246, .161, .084), np.float32)
    height[leather] += .29*stitch-.16*np.exp(-((edge-43.5)/2.6)**2)
    dy, dx = np.gradient(height)
    n = np.stack((-dx, -dy, np.ones_like(dx)), axis=-1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    return np.dstack((colour, metal)), np.dstack((.5+.5*n, rough))


def ash():
    mat = bpy.data.materials.new("Oiled ash, saddle leather and brass")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    normal = nt.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "UVMap"
    nt.links.new(normal.outputs[0], bsdf.inputs["Normal"])
    for pixels, channel, socket in zip(ash_maps(), ("Metallic", "Roughness"),
                                       (bsdf.inputs["Base Color"], normal.inputs["Color"])):
        image = bpy.data.images.new("Writing desk "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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


def writing_desk(mat, low=False):
    points, faces, _ = desk(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Writing desk", bm, mat, auto_smooth_deg=43)
    apply_all_modifiers(obj)
    return obj


def build():
    return {"objects": [writing_desk(ash())]}


def build_colliders(col):
    # Keep knee room open. Each leg is a tapered, sloping prism with a flat sole.
    pieces = [((0, 0, 674), 630, 332.5, 720), ((-280, -91, 568), 224, 239, 674),
              ((0, 266, 498), 542, 18, 657)]
    for sign in (-1, 1):
        pieces.append(((sign*571, 0, 498), 19, 243, 532))
    sections = []
    for (x, y, z), w, h, top in pieces:
        sections.append([(x+w*i, y+h*j, level) for level in (z, top) for i, j in LEGS])
    for sx, sy in LEGS:
        section = []
        for z in (0, 674):
            x, y, w = leg(sx, sy, z)
            section.extend((x+w*i, y+w*j, z) for i, j in LEGS)
        sections.append(section)
    bodies = []
    for num, corners in enumerate(sections, 1):
        bm = bmesh.new()
        p = [bm.verts.new(tuple(.001*v for v in point)) for point in corners]
        bm.faces.new(p[3::-1])
        bm.faces.new(p[4:])
        for k in range(4):
            j = (k+1) % 4
            bm.faces.new((p[k], p[j], p[j+4], p[k+4]))
        bodies.append(new_mesh_object(f"UCX_office-writing-desk_{num:02d}", bm, col=col,
                                       auto_smooth_deg=10, weighted_normal=False))
    return bodies


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv = desk(low)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    charts = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    for f in mesh.polygons:
        chart = charts[frozenset(f.vertices)]
        for loop, vertex in zip(f.loop_indices, f.vertices):
            for layer in mesh.uv_layers:
                layer.data[loop].uv = chart[vertex]


def layout_lod1_uv0(lod1_objs):
    target = lod1_objs[0]
    reduced = writing_desk(target.data.materials[0], low=True)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, low=True)
