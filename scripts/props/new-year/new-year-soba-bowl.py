"""Toshikoshi soba with prawn tempura, kamaboko and cut negi. Millimetres, front -Y."""
from math import cos, pi, sin

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object

PROP_META = {
    "id": "new-year-soba-bowl", "category": "new-year", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "海老天の年越しそば", "name_en": "New Year's Eve Soba with Prawn Tempura",
    "tags": ["大晦日", "年越し", "年越しそば", "正月", "蕎麦", "海老天", "かまぼこ", "ねぎ", "丼", "和食",
             "new year's eve", "toshikoshi soba", "noodles", "prawn tempura", "fish cake", "negi", "bowl"],
    "description_ja": "白い十草模様をあしらった藍色の丼に、海老天を一本のせた年越しそばです。手前に紅白のかまぼこ、左に輪切りのねぎを添えました。丼の口径は19cmです。",
    "description_en": "New Year's Eve soba topped with a single prawn tempura, pink-edged fish cake and sliced green onion. Fine white stripes run up the sides of the 19 cm indigo bowl.",
    "collider_mode": "compound", "ao_samples": 1024,
    "closeup_targets": [
        ("Noodles at rim", (.003, -.062, .094), (-.027, -.074, .083)),
        ("Tempura and tail", (.054, .039, .127), (.031, -.096, .058)),
        ("Fish cake", (.016, -.054, .104), (.018, -.093, .061)),
        ("Sliced onion", (-.055, .022, .101), (-.067, -.036, .094)),
        ("Foot and glaze", (-.036, -.026, .018), (-.104, -.064, -.015)),
    ],
    "cross_sections": [("Broth and foot", "X", .021), ("Rim and toppings", "Y", .016)],
}
SIZE = PROP_META["tex_res"]


def prawn(t, w, z):
    return 8+t*cos(.54)-w*sin(.54), 11+t*sin(.54)+w*cos(.54), z


def geometry(low=False):
    xyz, faces, charts = [], [], []

    def point(coord):
        xyz.append(coord)
        return len(xyz)-1

    def patch(face, uv):
        faces.append(face)
        charts.append(uv)

    def band(a, b, u, v, width, stop):
        for i in range(len(a)):
            j = (i+1) % len(a)
            u0, u1 = u+width*i/len(a), u+width*(i+1)/len(a)
            patch((a[i], a[j], b[j], b[i]), [(u0, v), (u1, v), (u1, stop), (u0, stop)])

    # A recessed base, foot ring, flared wall and rolled lip.
    # The broth shares the inner wall's last ring.
    profile = [(35, 6, 639), (35.8, 0, 647), (41, 0, 658), (42, 1.4, 661),
               (42, 14.5, 682), (46, 16.4, 691), (59, 22, 711), (72, 33, 733),
               (82, 50, 761), (90, 77, 804), (95, 104.8, 849), (94, 108, 855),
               (90, 108, 862), (88.6, 106, 867), (86, 92, 893)]
    if low:
        profile = [p for k, p in enumerate(profile) if k not in (3, 5, 7, 13)]
    n = 24 if low else 32
    for k, (r, z, v) in enumerate(profile):
        ring = [point((r*sin(2*pi*i/n), r*cos(2*pi*i/n), z)) for i in range(n)]
        if k:
            band(prev, ring, 14, pv, 996, v)
        if k in (0, len(profile)-1):
            c = point((0, 0, z))
            u, y, scale = (314, 314, 3.44) if k else (936, 956, 1.46)
            for i in range(n):
                tri = (ring[i], ring[(i+1) % n], c)
                patch(tri, [(u+scale*xyz[p][0], y+scale*xyz[p][1]) for p in tri])
        prev, pv = ring, v

    # Irregular lobes along the batter. The thin end emerges above the broth.
    sizes = [(-60, 6), (-56, 13.2), (-49, 17.7), (-41, 18.6), (-33, 17),
             (-24, 19.1), (-15, 17.6), (-5, 18.4), (5, 16.5), (15, 17.5),
             (25, 15.9), (35, 14.6), (45, 12.7), (52, 9.4), (56, 6.5)]
    # The lobes and tail roots must land on their exact baked contact shadows at both distances.
    n = 12
    for k, (t, r) in enumerate(sizes):
        z = 105+.22*t+.0021*max(t, 0)**2
        ring = []
        for i in range(n):
            a = 2*pi*i/n+.093*sin(k*4.88)
            bump = 1+.143*sin(3*a+1.83*k)+.122*cos(5*a-2.66*k)+.082*sin(7*a+1.62*k)
            dt = 1.28*cos(4*a-1.9*k)
            ring.append(point(prawn(t+dt, r*bump*cos(a), z+.88*r*bump*sin(a))))
        u = 673+(t+60)*2.7
        for j in range(n):
            h = (j+1) % n
            v0, v1 = 15+286*j/n, 15+286*(j+1)/n
            if k:
                patch((prev[j], prev[h], ring[h], ring[j]), [(pu, v0), (pu, v1), (u, v1), (u, v0)])
        if k in (0, len(sizes)-1):
            c = point(prawn(t+(2.6 if k else -2.6), 0, z))
            for j in range(n):
                v = 15+286*j/n
                patch((ring[j], ring[(j+1) % n], c),
                      [(u, v), (u, v+286/n), (u+(16 if k else -16), v+143/n)])
        prev, pu = ring, u

    # Three splayed tail fins have separate roots inside the end of the batter.
    for k, side in enumerate((-1, 0, 1)):
        n = 6
        u = 655+121*k
        end = (75, 141) if side < 0 else (72, 150) if not side else (68, 152)
        for j, (t, z, w, r) in enumerate([(49, 120.5, 4.1, 1.86), (58, 129, 6.9, 3.21),
                                         (end[0]-5.6, end[1]-6.4, 11.5, 5.01),
                                         (end[0]-1.4, end[1]-1.5, 13.5, 3.53)]):
            ring = []
            for i in range(n):
                a = 2*pi*i/n
                ring.append(point(prawn(t-2.79*sin(a), side*w+r*cos(a), z+1.89*sin(a))))
            v = (333, 365, 402, 422)[j]
            if j:
                band(prev, ring, u, pv, 92, v)
            if j in (0, 3):
                c = point(prawn(end[0]+1.1, side*13.9, end[1]+.6) if j else prawn(47.6, side*4, 119))
                for i in range(n):
                    a = u+92*i/n
                    patch((ring[i], ring[(i+1) % n], c),
                          [(a, v), (a+92/n, v), (a+46/n, 432 if j else 324)])
            prev, pv = ring, v

    # The cut surfaces of the fish cake tilt back. Four concentric outlines
    # form the two small bevels without smoothing across the flat faces.
    n = 8 if low else 12
    for k, (d, inset, v) in enumerate([(-6.5, 1.45, 548), (-5.1, 0, 558),
                                       (5.1, 0, 597), (6.5, 1.45, 607)]):
        ring, local = [], []
        for i in range(n+1):
            x = -(30-inset)*cos(pi*i/n)
            h = inset+(27-2*inset)*sin(pi*i/n)
            y = d*cos(.46)+h*sin(.46)
            ring.append(point((19+x*cos(.29)-y*sin(.29), -56+x*sin(.29)+y*cos(.29),
                               87.8+h*cos(.46)-d*sin(.46))))
            local.append((x, h))
        if k:
            for i in range(n+1):
                j = (i+1) % (n+1)
                a, b = (654+206*i/n, 654+206*(i+1)/n) if i < n else (860, 1000)
                patch((prev[i], prev[j], ring[j], ring[i]), [(a, pv), (b, pv), (b, v), (a, v)])
        if k in (0, 3):
            u = 731 if k == 0 else 922
            for i in range(1, n):
                tri = (0, i, i+1)
                patch(tuple(ring[j] for j in tri), [(u+2.65*local[j][0], 449+2.65*local[j][1]) for j in tri])
        prev, pv = ring, v

    # Slices have a real bore. The last one rests across two lower slices.
    def support_height(x, y):
        return 100-.02*(x+55)+.069*(y-22.6)/.96

    onions = [(-63, -4, 12.8, 90.1, 99.6, .09), (-43.3, 20, 12.4, 89.4, support_height(-43.3, 20), -.02),
              (-68, 25.4, 12.1, 89.8, support_height(-68, 25.4), -.02), (-34.3, 44, 11.5, 89.9, 98.7, -.08),
              (-55, 22.6, 12.7, 100, 109.6, -.02)]
    n = 7 if low else 10
    for k, (x, y, radius, base, top, tilt) in enumerate(onions):
        rings = []
        for r, z in [(radius, base), (radius, top), (.32*radius, top), (.32*radius, base)]:
            ring = []
            for j in range(n):
                a = 2*pi*j/n+.77*k
                xx, yy = r*cos(a), r*sin(a)
                ring.append(point((x+xx, y+.96*yy, z+tilt*xx+.069*yy)))
            rings.append(ring)
        for i, ring in enumerate(rings):
            band(ring, rings[(i+1) % 4], 14+k*172, 916+22*i, 155, 938+22*i)
    return xyz, faces, charts


def hulls():
    # The contact ring sits at the same datum as the ceramic foot.
    yield [(41*cos(2*pi*i/8), 41*sin(2*pi*i/8), z) for i in range(8) for z in (0, 15)]
    yield [(r*cos(2*pi*i/8), r*sin(2*pi*i/8), z) for i in range(8)
           for r, z in ((43, 15), (78, 42), (95, 108))]
    yield [prawn(t, side*w, z) for side in (-1, 1)
           for t, w, z in ((-43, 13, 100), (52, 11, 100), (71, 13, 152), (16, 13, 126))]


def flat(poly, chart):
    u, v, _ = chart[poly.loop_start].vector
    if v > 906 and u < 866:
        start = min(chart[i].vector.y for i in poly.loop_indices)
        return start in (938, 982)
    if 650 < u < 1006 and 440 < v < 620:
        return v < 530 or max(chart[i].vector.x for i in poly.loop_indices) == 1000
    return abs(poly.normal.z) > .99999


def noodles(x, y, fleck):
    """Layer small bundles of buckwheat noodles over the dashi, in mm."""
    wave = np.sin(.213*x+.169*y)+np.cos(.236*y-.28*x)
    rgb = (.784+.038*wave+.13*fleck)[..., None]*np.array((.198, .069, .019), np.float32)
    height = .009*wave+.004*fleck
    rough = .184+.022*fleck
    # Centres, semiaxes, rotation, strand count. Groups overlap at different
    # depths, with a narrow clear meniscus at the inside of the lip.
    loops = [(0, 0, 81, 80, .19, 3), (0, -3, 74, 59, -.38, 5),
             (-1, 8, 71, 45, .63, 5), (6, -9, 69, 43, -.88, 4),
             (-13, -14, 58, 35, .28, 3), (-4, 13, 68, 42, -.22, 4),
             (3, -4, 74, 65, .86, 2), (-1, -5, 67, 27, .46, 3), (4, 1, 43, 43, -.41, 3)]
    for k, (cx, cy, a, b, angle, count) in enumerate(loops):
        p = cos(angle)*(x-cx)+sin(angle)*(y-cy)
        q = cos(angle)*(y-cy)-sin(angle)*(x-cx)
        phase = np.arctan2(q/b, p/a)
        sway = (.78 if k == 0 else 2.31)*(np.sin(3*phase+1.72*k)+.64*np.cos(5*phase+.36*k))
        for j in range(count):
            rx, ry = a-j*3.64, b-j*3.64
            norm = np.hypot(p/rx, q/ry)
            scale = norm/np.maximum(1.e-9, np.hypot(p/(rx**2), q/(ry**2)))
            dist = (norm-1)*np.maximum(scale, ry)+sway+.51*np.sin(6*phase+.8*j)
            radius = 1.475+.141*np.sin(7*phase-3*j)
            core = np.sqrt(np.clip(1-(dist/radius)**2, 0, 1))
            edge = np.clip(.5+3*(radius-abs(dist)), 0, 1)
            lit = .318+.55*core+.114*np.cos(phase+2.9*k)+.092*fleck+.038*wave
            colour = lit[..., None]*np.array((.607, .387, .222), np.float32)
            gloss = np.exp(-((dist+.53)*3.14)**2)*(.033+.032*np.cos(3*phase))
            shadow = 1-.275*np.exp(-.98*(dist-1.1)**2)
            rgb *= ((1-edge)*shadow)[..., None]
            rgb += edge[..., None]*(colour+gloss[..., None])
            height += edge*(.11+.668*core-height)
            rough += edge*(.319-.083*core+.03*fleck-rough)
    meniscus = np.clip((np.hypot(x, y)-81.6)*.34, 0, 1)
    rgb += meniscus[..., None]*(np.array((.132, .044, .009))-rgb)
    height *= 1-meniscus
    rough += meniscus*(.182-rough)
    return rgb, height, rough


def painting():
    v, u = np.mgrid[:SIZE, :SIZE].astype(np.float32)+.5
    rng = np.random.default_rng(1106)
    fleck = rng.random(u.shape, dtype=np.float32)-.5
    theta = (u-14)*(2*pi/996)
    mottle = np.sin(39*theta+.52*np.cos(.214*v))*np.cos(.183*v+np.sin(21*theta))
    pigment = .91+.11*mottle+.224*fleck+.042*np.sin(.76*v+np.cos(5*theta))
    # White tokusa strokes are carried up to the dark blue lip.
    phase = 28*theta+.19*np.sin(7*theta)+.029*np.cos(.064*v+4*theta)
    thickness = .274+.034*np.cos(8*theta+.023*v)
    stroke = np.clip((thickness-abs((phase+pi) % (2*pi)-pi))*6+.5, 0, 1)
    stroke *= np.clip((v-688-.93*np.cos(5*theta))*.64, 0, 1)*np.clip(849-v, 0, 1)
    rim = np.exp(-((v-857)/5.1)**2)
    rgb = (pigment+.54*rim)[..., None]*np.array((.021, .037, .073), np.float32)
    rgb += stroke[..., None]*(np.array((.773, .684, .524))-rgb)
    height = .047*stroke+.014*fleck+.013*mottle
    rough = .258+.048*fleck+.023*mottle
    foot = (v > 647) & (v < 658)
    rgb[foot] = (1+.194*fleck)[foot, None]*np.array((.396, .287, .181))
    rough[foot] = .614

    region = np.s_[:625, :634]
    rgb[region], height[region], rough[region] = noodles((u[region]-314)/3.44, (v[region]-314)/3.44, fleck[region])

    # Fried batter has clustered blisters with pale tips and browned edges.
    region = np.s_[:313, 640:]
    x, y = u[region], v[region]
    noise = fleck[region]
    blisters = np.zeros_like(noise)
    for _ in range(495):
        r = rng.uniform(3.8, 14.2)
        a, b = rng.uniform(640, 1024), rng.uniform(15, 301)
        tip = .52+.48*rng.random()
        for by in (b, b-286, b+286):
            if by+r < 0 or by-r > 313:
                continue
            box = np.s_[max(0, int(by-r)):int(by+r+1), max(0, int(a-640-r)):int(a-640+r+1)]
            lobe = np.clip(1-((x[box]-a)**2+(y[box]-by)**2)/(r*r), 0, 1)
            blisters[box] = np.maximum(blisters[box], lobe*tip)
    crust = np.sin(.41*x+1.31*np.cos(.62*y))*np.sin(.31*y+.78*np.cos(.81*x))
    amber = .138+.78*blisters+.137*crust+.177*noise
    rgb[region] = np.array((.81, .311, .024))+amber[..., None]*np.array((.269, .461, .179))
    height[region] = .822*blisters+.142*crust+.084*noise
    rough[region] = .593-.113*blisters+.115*noise
    fins = (u > 639) & (v > 313) & (v < 440)
    vein = np.sin(.338*u+.035*v)+.21*np.cos(.109*v)
    rgb[fins] = (.81+.124*vein+.103*fleck)[fins, None]*np.array((.965, .138, .019))
    height[fins] = (.21*vein+.047*fleck)[fins]
    rough[fins] = .454

    cake = (u > 639) & (v > 440) & (v < 622)
    dx = np.minimum(abs(u-731), abs(u-922))/2.65
    r = np.hypot(dx/28.55, ((v-449)/2.65-1.45)/24.1)
    pink = np.where(v < 532, np.clip((r-.89)*56+.5, 0, 1), (u < 860).astype(float))
    tint = 1+.039*fleck+.008*mottle
    rgb[cake] = tint[cake, None]*(np.array((.958, .836, .692))-pink[cake, None]*np.array((.126, .662, .567)))
    height[cake] = (.017*fleck+.041*pink)[cake]
    rough[cake] = .368

    # Concentric white and pale green layers on both cut edges of the onion.
    negi = (u < 870) & (v > 904)
    phase = (u-14) % 172*2*pi/155
    rings = np.cos((v-938)*6*pi/22+.43*np.sin(phase*3))
    cuts = ((v > 938) & (v < 960)) | (v > 982)
    tint = .922+.119*rings+.067*fleck
    rgb[negi] = tint[negi, None]*np.array((.541, .656, .174))
    rgb[negi & cuts] = tint[negi & cuts, None]*np.array((.886, .888, .501))
    height[negi] = (.123*rings+.032*fleck)[negi]
    rough[negi] = .418
    dy, dx = np.gradient(height)
    return np.dstack((rgb.clip(0, 1), np.zeros_like(u))), np.dstack(((.5-dx).clip(0, 1), (.5-dy).clip(0, 1),
                                                                    np.ones_like(u), rough))


def material():
    mat = bpy.data.materials.new("Indigo glaze, soba and prawn tempura")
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
        image = bpy.data.images.new("Toshikoshi soba " + channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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
    uv = bm.loops.layers.float_vector.new("soba_layout")
    verts = [bm.verts.new(tuple(.001*x for x in p)) for p in xyz]
    for face, coords in zip(faces, charts, strict=True):
        row = {verts[i]: xy for i, xy in zip(face, coords, strict=True)}
        for loop in bm.faces.new(list(row)).loops:
            loop[uv] = (*row[loop.vert], 0)
    obj = new_mesh_object("Toshikoshi soba", bm, mat, auto_smooth_deg=112, weighted_normal=False)
    return obj


def build():
    return {"objects": [form(material())]}


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    chart = mesh.attributes["soba_layout"]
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
