"""Folded New Year gift bag. Front is -Y, dimensions in millimetres."""
from math import atan, cos, hypot, pi, sin

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object

PROP_META = {
    "id": "fukubukuro-lucky-bag", "category": "new-year", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "扇と梅の紅い福袋", "name_en": "New Year Lucky Bag with Fan and Plum Blossoms",
    "tags": ["正月", "お正月", "福袋", "初売り", "紙袋", "買い物", "扇", "梅", "金箔", "紅白", "新春",
             "new year", "lucky bag", "fukubukuro", "shopping bag", "gift", "plum blossom", "fan"],
    "description_ja": "金の扇と白梅をあしらった初売りの福袋です。紅い紙のマチは底に向かって広がります。幅27cmで、背面は無地です。",
    "description_en": "A red paper lucky bag for the first sale of the New Year, decorated with a gold fan and white plum blossoms. The 27 cm wide bag has a plain back, folded sides and two braided handles.",
    "collider_mode": "compound", "ao_samples": 768, "studio_backdrop": (.319, .310, .285),
    "closeup_targets": [
        ("Fold and base", (.123, -.049, .015), (.077, -.072, .009)),
        ("Braided handle through eyelet", (.051, -.023, .238), (.045, -.066, .011)),
        ("Inside stop", (.051, -.012, .238), (-.011, .022, .107)),
        ("Stamped fan and blossom", (.001, -.043, .116), (.011, -.330, .045)),
    ],
    "cross_sections": [("Handle return", "X", .05123), ("Folded gussets", "Z", .197)],
}
SIZE = PROP_META["tex_res"]
SLOPE = atan(43/265)
CENTRE = 238
GRIP = 51


def depth(z):
    return 60-43*(z-1.35)/265


def place(side, x, out, up):
    # Positive out is normal to the sloping face. The handle and its hole
    # share this frame, even on the inner faces and around the folded rim.
    y = depth(CENTRE)+out*cos(SLOPE)-up*sin(SLOPE)
    return x, side*y, CENTRE+out*sin(SLOPE)+up*cos(SLOPE)


def geometry(low=False):
    xyz, faces, charts = [], [], []

    def points(coords):
        start = len(xyz)
        xyz.extend(coords)
        return list(range(start, len(xyz)))

    def patch(face, uv):
        faces.append(face)
        charts.append(uv)

    def bridge(a, b, u, v, w, t, along=False):
        for i in range(len(a)):
            j = (i+1) % len(a)
            x0, x1 = u+w*i/len(a), u+w*(i+1)/len(a)
            uv = [(x0, v), (x1, v), (x1, t), (x0, t)]
            patch((a[i], a[j], b[j], b[i]), [(y, x) for x, y in uv] if along else uv)

    def sheet(z, inner, inset, v):
        # A narrow central crease in each cream gusset opens into a flat foot.
        w = 135-22*(z-1.35)/265-inset
        h = depth(z)-inset
        fold = 34*max((z-54)/211, 0)
        crease = w-fold-inset*fold/23
        w -= .064*inset*fold
        bevel = 1.8-.72*inset if inner and z > 10 else 1.8
        side_run = hypot(fold, h-bevel)
        row, uv = [], []
        for sign in (1, -1):
            xs = [-w+2, -68, -51, -34, 34, 51, 68, w-2]
            ahead = [(sign*x, -sign*h, z) for x in xs]
            base = (499 if sign > 0 else 835) if inner else (247 if sign > 0 else 777)
            scale = 1.08 if inner else 1.70
            face_uv = [(base+scale*x, v) for x in xs]
            edge = [(sign*w, -sign*(h-bevel), z), (sign*crease, 0, z), (sign*w, sign*(h-bevel), z)]
            # Each side has one continuous strip over both 45 degree returns.
            side_u = 87 if sign > 0 else 250
            side_v = 495+1.05*z if inner else 496+1.04*z
            if inner:
                side_u = 637 if sign > 0 else 879
                side_v = 798+.43*z
            side_s = 1.58 if inner else 1.12
            sidemap = [(side_u+side_s*t, side_v) for t in
                       (-side_run-2.8, -side_run, 0, side_run, side_run+2.8)]
            for i, p in enumerate(ahead+edge):
                if z == CENTRE and i in (2, 5):
                    row.append(None)
                else:
                    row.extend(points([p]))
            uv.append((face_uv, sidemap))
        return row, uv

    def floor(ring, offset):
        middle = points([(0, 0, xyz[ring[0]][2])])[0]
        for a, b in zip(ring, ring[1:]+ring[:1]):
            patch((a, b, middle), [(offset+.81*xyz[i][0], 851+.81*xyz[i][1]) for i in (a, b, middle)])

    levels = [(0, False, 1.2), (1.35, False, 0), (54, False, 0), (220, False, 0),
              (238, False, 0), (256, False, 0), (264, False, 0), (265, False, .37),
              (265, True, 1.14), (264, True, 1.6), (256, True, 1.6), (238, True, 1.6),
              (220, True, 1.6), (54, True, 1.6), (3, True, 2.74)]
    if low:
        levels = [level for level in levels if level[0] != 264]
    boundaries = {}
    for k, (z, inner, inset) in enumerate(levels):
        v = 493+1.06*z if inner else 16+1.71*z
        row, layout = sheet(z, inner, inset, v)
        boundaries[inner, z] = row
        if not k:
            floor(row, 129)
        else:
            for half in (0, 1):
                for strip, count in ((0, 7), (1, 4)):
                    start = half*11+strip*7
                    first, last = previous_uv[half][strip], layout[half][strip]
                    if z == prev_z:
                        last = [(x, y+2.5) for x, y in first]
                    for i in range(count):
                        if not strip and i in (1, 2, 4, 5) and {z, prev_z} <= {220, 238, 256}:
                            continue
                        a, b = start+i, (start+i+1) % len(row)
                        face = (previous[a], previous[b], row[b], row[a])
                        coords = (first[i], first[i+1], last[i+1], last[i])
                        if strip and i in (1, 2):
                            # Fold both sides on the same diagonal, irrespective
                            # of the triangulation chosen by the exporter.
                            split = int((i == 1) != inner)
                            for step in (1, 2):
                                ids = (split, split+step, (split+step+1) % 4)
                                patch([face[n] for n in ids], [coords[n] for n in ids])
                        else:
                            patch(face, coords)
        previous, previous_uv, prev_z = row, layout, z
    floor(row, 371)

    def eyelet(index, half, slot):
        # The gold ferrule replaces the sheet at the hole. Both flanges and
        # the bore are one continuous wall, welded to the two paper faces.
        sign = 1 if half == 0 else -1
        offset = 11*half+slot
        cx = sign*(-GRIP if slot == 2 else GRIP)
        edges = []
        for inside in (False, True):
            a, b, c = [boundaries[inside, height] for height in (220, 238, 256)]
            edges.append([b[offset+1], c[offset+1], c[offset], c[offset-1],
                          b[offset-1], a[offset-1], a[offset], a[offset+1]])
        # Radii and offsets along the normal. A narrow land accepts the cord stop.
        profile = [(9.5, 0, 0), (8.8, .84, 5), (5.92, .29, 14),
                   (5.92, -2.48, 21), (6.18, -2.5, 25), (8.5, -2.5, 30), (9.42, -1.58, 35)]
        if low:
            profile = [profile[i] for i in (0, 2, 3, 5, 6)]
        rings = []
        for r, out, v in profile:
            ring = points([place(-sign, cx+sign*r*cos(i*pi/4), out, r*sin(i*pi/4)) for i in range(8)])
            if rings:
                bridge(rings[-1], ring, 15+index*89, 965+pv, 69, 965+v)
            rings.append(ring)
            pv = v
        for inside, ring in ((False, rings[0]), (True, rings[-1])):
            side = (499 if half == 0 else 835) if inside else (247 if half == 0 else 777)
            for i in range(8):
                j = (i+1) % 8
                face = (edges[inside][i], edges[inside][j], ring[j], ring[i])
                patch(face, [(side+sign*(1.08 if inside else 1.70)*xyz[n][0],
                              (493+1.06*xyz[n][2]) if inside else (16+1.71*xyz[n][2])) for n in face])

    for half in (0, 1):
        for index, slot in enumerate((2, 5)):
            eyelet(half*2+index, half, slot)

    def handle(side):
        # Bend the cord outward through each opening before it turns up.
        # Keep the entire loop in the same tilted plane as the bag front.
        elbow = 2 if low else 3
        arch = 8 if low else 14
        base = 931 if side < 0 else 975
        n = 6 if low else 8
        rows = []
        for direction in (-1, 1):
            end = []
            for out, r, u in [(-6.5, 7.15, 493), (-2.41, 7.15, 502), (-2.25, 5.47, 509), (4, 5.47, 519)]:
                end.append((direction*GRIP, out, 0, direction, 0, -1, 0, r, u))
            for i in range(1, elbow+1):
                t = .5*pi*i/elbow
                end.append((direction*GRIP, 4+10.6*sin(t), 10.6*(1-cos(t)),
                            direction, 0, -cos(t), sin(t), 5.47, 519+21*i/elbow))
            if direction < 0:
                rows.extend(end)
                for i in range(1, arch):
                    t = i*pi/arch
                    nx, nz = -110*cos(t), GRIP*sin(t)
                    length = hypot(nx, nz)
                    rows.append((-GRIP*cos(t), 14.6, 10.6+110*sin(t), nx/length,
                                 nz/length, 0, 1, 5.47, 540+414*i/arch))
            else:
                rows.extend((*row[:-1], 1494-row[-1]) for row in reversed(end))

        for j, (x, out, up, nx, nz, lift, push, r, u) in enumerate(rows):
            ring = []
            for i in range(n):
                a, b = r*cos(i*2*pi/n), r*sin(i*2*pi/n)
                ring += points([place(side, x+nx*a, out+push*b, up+nz*a+lift*b)])
            if j:
                bridge(prev, ring, base, pu, 26, u, along=True)
            if j in (0, len(rows)-1):
                centre = points([place(side, x, out, up)])[0]
                mid = 389+(35 if x > 0 else 0)
                v = 948 if side < 0 else 990
                for i in range(n):
                    k = (i+1) % n
                    patch((ring[i], ring[k], centre),
                          [(mid+11*cos(t*2*pi/n), v+11*sin(t*2*pi/n)) for t in (i, k)]+[(mid, v)])
            prev, pu = ring, u

    handle(-1)
    handle(1)
    return xyz, faces, charts


def hulls():
    # A solid floor and six thin walls leave the inside of the bag accessible.
    yield [(x,y,z) for x in (-133.8,133.8) for y in (-58.8,58.8) for z in (0,3)]
    for side in (-1,1):
        yield [(edge*(133-22*z/265),side*(depth(z)-inset),z)
               for edge in (-1,1) for inset in (0,2) for z in (3,265)]
        for front in (-1,1):
            # Each gusset is folded in towards its own midline.
            cloud = []
            for z in (3,54,265):
                width = 135-22*(z-1.35)/265
                fold = 34*max((z-54)/211,0)
                for inset in (0,2.5):
                    cloud.extend([(side*(width-inset),front*(depth(z)-1.8),z),
                                  (side*(width-fold-inset),0,z)])
            yield cloud
    # Split the two arches into four convex spans each, keeping the grip open.
    for side in (-1, 1):
        a = []
        for t in (0, pi/4, pi/2, 3*pi/4, pi):
            b = [place(side, -(GRIP+r)*cos(t), 14.6+dy, 10.6+(110+r)*sin(t))
                 for r, dy in [(5.47, 0), (-4.7, 5), (-4.7, -5)]]
            if a:
                cloud = a+b
                if t in (pi/4, pi):
                    x = -GRIP if t == pi/4 else GRIP
                    cloud.extend(place(side, x+dx, -4, 0) for dx in (-5, 5))
                yield cloud
            a = b


def stamp(x, z, metal, blossom, shade):
    """Open fan on alternating gold folds and a single branch of white plum."""
    dx, dz = x+15, z-102
    angle = np.arctan2(dx, dz)
    radius = np.hypot(dx, dz)
    pleat = (angle+1.279)/1.975*12
    on = np.minimum(pleat, 12-pleat)*10
    fan = np.minimum.reduce((radius-39, 99-radius, on))
    metal[:] = np.clip(.50+1.73*fan, 0, 1)
    shade[:] = .73+.21*np.where(np.floor(pleat) % 2, 1, -1)+.08*(pleat % 1)
    shade[(radius < 41) | (radius > 97.5) | (pleat % 1 < .09)] = 1

    def stroke(a, b, r, tip):
        dx, dz = b[0]-a[0], b[1]-a[1]
        k = np.clip(((x-a[0])*dx+(z-a[1])*dz)/(dx*dx+dz*dz), 0, 1)
        d = np.hypot(x-a[0]-dx*k, z-a[1]-dz*k)
        mark = np.clip(.5+1.65*(r+k*(tip-r)-d), 0, 1)
        metal[:] = np.maximum(metal, mark)
        shade[mark > 0] = 1

    for k in range(0, 13, 2):
        a = k*1.975/12-1.279
        stroke((-15, 102), (-15+39.5*sin(a), 102+39.5*cos(a)), 1.45, 1.19)
    stroke((-16.3, 100.3), (-13.7, 103.7), 4, 4)
    for path in [[(-80, 24, 5.6), (-66, 26, 4.4), (-53, 39, 3.7), (-31, 51, 2.9),
                  (0, 69, 2.48), (30, 96, 1.73), (48, 119, 1.56), (91, 167, .83)],
                 [(-30, 51, 1.6), (-5, 48, 1.2), (13, 55, 1), (27, 54, .62)],
                 [(23, 91, 1.83), (52, 91, 1.56), (69, 97, 1.33), (85, 100, 1)]]:
        for a, b in zip(path, path[1:]):
            stroke(a, b, a[2], b[2])
    for px, pz, r, tilt in [(-34, 60, 23, .14), (28, 100, 25, 1.04), (65, 139, 15.4, .41),
                             (-3, 48, 6.4, .73), (85, 100, 9.5, .47), (91, 167, 6.2, 1.2)]:
        d = np.hypot(x-px, z-pz)-r*(.53 if r > 10 else 1)
        if r > 10:
            for k in range(5):
                a = tilt+2*pi*k/5
                d = np.minimum(d, np.hypot(x-px-.53*r*cos(a), z-pz-.53*r*sin(a))-.475*r)
        petal = np.clip(.5-1.65*d, 0, 1)
        metal[:] = np.maximum(metal, np.clip(2.18-1.65*d, 0, 1))*(1-petal)
        shade[d <= 1.5] = 1
        blossom[:] = np.maximum(blossom, petal)
        if r > 10:
            for k in range(10):
                a = tilt+k*pi/5
                reach = r*(.41+.069*sin(k*4.13))
                tip = (px+reach*cos(a), pz+reach*sin(a))
                stroke((px, pz), tip, .68, .48)
                stroke(tip, (tip[0]+.02, tip[1]), 1.7, 1.7)
            stroke((px, pz), (px+.04, pz), 2.54, 2.54)


def painting():
    v, u = np.mgrid[:SIZE, :SIZE].astype(np.float32)+.5
    rng = np.random.default_rng(1103)
    grain = rng.random(u.shape, dtype=np.float32)-.5
    fibre = .17*np.cos(v*.51+np.sin(.18*u))+.21*np.sin(.62*u+1.54*np.sin(v*.12))
    metal = np.zeros_like(u)
    flowers = np.zeros_like(u)
    sheen = np.ones_like(u)
    area = np.s_[24:413, 33:456]
    stamp((u[area]-247)/1.7, (v[area]-16)/1.71, metal[area], flowers[area], sheen[area])
    red = (v < 482) | ((v > 788) & (v < 922) & (u < 250))
    red |= (u > 336) & (v > 752) & (v < 786)
    rgb = np.where(red[..., None], (.515, .014, .014), (.814, .679, .476)).astype(np.float32)
    # The base folds back on itself at the rear, with two diagonal corners.
    x, z = abs((u-777)/1.7), (v-16)/1.71
    line = np.minimum(np.hypot(z-51, np.maximum(0, x-81)), np.hypot(z+x-132, np.maximum(0, 81-x)))
    crease = np.where((v < 480) & (u > 520), np.exp(-.43*line**2), 0)
    fold = np.minimum(abs(u-87), abs(u-250))
    crease += np.exp(-fold**2)*((v > 486) & (v < 785))
    rgb *= (1+.111*grain+.055*fibre-.14*crease)[..., None]
    rgb += flowers[..., None]*((.985, .812, .526)-rgb)
    fittings = (v > 920) & ((u < 513) | (u > 981))
    metal = np.maximum(metal, fittings)
    gold = np.array([.935, .497, .079], np.float32)
    rgb += metal[..., None]*(gold*(sheen+.105*grain)[..., None]-rgb)
    rough = .634+.044*grain-.29*metal
    height = .034*grain+.032*fibre-.068*crease+.11*metal+.059*flowers
    # Helical plies with a second winding of fine filaments along each strand.
    cord = (v > 920) & (u >= 513) & (u <= 981)
    lateral = np.where(v > 966, v-975, v-931)
    phase = 2*pi*(3*lateral/26-u/19)
    twist = .5+.5*np.cos(phase)
    thread = np.sin(phase*3+u*.12)
    rgb[cord] = (.47+.54*twist+.055*thread+.063*grain)[cord, None]*np.array((.951, .544, .112))
    height[cord] = (.32*twist+.051*thread+.062*grain)[cord]
    metal[cord] = .49+.089*grain[cord]
    rough[cord] = .393+.047*grain[cord]
    dy, dx = np.gradient(height)
    return np.dstack((rgb.clip(0, 1), .87*metal)), np.dstack((.5-dx, .5-dy, np.ones_like(u), rough))


def material():
    mat = bpy.data.materials.new("Gilt paper and braided silk")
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
        image = bpy.data.images.new("Plum lucky bag " + channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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
    uv = bm.loops.layers.float_vector.new("print_layout")
    verts = [bm.verts.new(tuple(.001*x for x in p)) for p in xyz]
    for face, coords in zip(faces, charts, strict=True):
        row = {verts[i]: xy for i, xy in zip(face, coords, strict=True)}
        for loop in bm.faces.new(list(row)).loops:
            loop[uv] = (*row[loop.vert], 0)
    obj = new_mesh_object("Plum lucky bag", bm, mat, auto_smooth_deg=69, weighted_normal=False)
    # Keep the printed panels, metal lands and rim flat. Complete the
    # shading of the folded paper after normalisation in layout_uv0.
    mesh = obj.data
    for f in mesh.polygons:
        coords = [mesh.attributes["print_layout"].data[i].vector for i in f.loop_indices]
        if min(p.y for p in coords) < 920 or min(p.x for p in coords) < 490:
            f.use_smooth = False
    mesh.update()
    return obj


def build():
    return {"objects": [form(material())]}


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    chart = mesh.attributes["print_layout"]
    for layer in mesh.uv_layers:
        for entry, point in zip(layer.data, chart.data, strict=True):
            u, v, _ = point.vector
            entry.uv = u/SIZE, v/SIZE
    mesh.attributes.remove(chart)
    mesh.update()

    # Share angle-weighted normals only within one half of one paper fold.
    groups = {}
    faces = []
    for f in mesh.polygons:
        pts = [mesh.vertices[i].co for i in f.vertices]
        if (len(pts)!=3 or min(v.z for v in pts)<.05399 or max(v.z for v in pts)>.26401
                or min(abs(v.x) for v in pts)<.070 or not any(abs(v.y)<1e-6 for v in pts)
                or max(abs(v.y) for v in pts)<.01):
            continue
        sign = sum(v.y for v in pts)>0
        f.use_smooth = True
        for j,(i,loop) in enumerate(zip(f.vertices,f.loop_indices)):
            angle = (pts[j-1]-pts[j]).angle(pts[(j+1)%3]-pts[j])
            key = (i,sign)
            groups[key] = groups.get(key,0.0) + np.array(f.normal)*angle
            faces.append((loop,key))
    assert len(faces) >= 144
    mesh.update()
    normals = [tuple(n.vector) for n in mesh.corner_normals]
    for loop,key in faces:
        total = groups[key]
        normals[loop] = tuple(total/np.linalg.norm(total))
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
