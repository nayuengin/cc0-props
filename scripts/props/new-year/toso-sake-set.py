"""A lacquer toso pot. Dimensions in mm, spout at -X and front at -Y."""
from math import cos, pi, sin

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object

PROP_META = {
    "id": "toso-sake-set", "category": "new-year", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "松と梅の朱塗りの屠蘇器", "name_en": "Pine and Plum Lacquer Toso Pot",
    "tags": ["正月", "お正月", "屠蘇器", "お屠蘇", "銚子", "酒器", "朱塗り", "漆器", "松", "梅", "蒔絵",
             "new year", "toso", "sake pot", "choshi", "lacquerware", "pine", "plum blossom", "japanese"],
    "description_ja": "お正月にお屠蘇を注ぐ、朱塗りの銚子です。丸い胴に松と梅をあしらい、注ぎ口と蓋の縁を金色で仕上げました。お好みの盃と組み合わせてお使いください。",
    "description_en": "A vermilion lacquer pot for pouring toso at New Year. Pine boughs and plum blossoms decorate the rounded body, with gold trim at the spout and lid. Pair it with your own sake cups.",
    "collider_mode": "compound", "ao_samples": 768, "studio_backdrop": (.31, .294, .254),
    "closeup_targets": [
        ("Foot ring at ground", (.0275, -.0318, .003), (.011, -.076, .006)),
        ("Gold lip and open bore", (-.075, 0, .0775), (-.061, -.032, .043)),
        ("Bail pivot and lid seat", (.067, -.002, .073), (.049, -.041, .016)),
        ("Pine and plum lacquer", (.022, -.050, .040), (.006, -.186, .015)),
    ],
    "cross_sections": [("Open spout and lid", "Y", .00012), ("Foot and knob", "X", .02762)],
}
SIZE = PROP_META["tex_res"]
AXIS = 27.5


def body_rows(low):
    foot, belly, inner = (12, 16, 12) if low else (16, 24, 16)
    # radius, height, samples, V. The wall continues over the rim and down inside.
    rows = [(29, 2.45, foot, 14), (29.65, 0, foot, 24), (32.58, 0, foot, 34),
            (33.4, .85, foot, 39), (33.45, 6.2, foot, 57)]
    rows.extend((r, z, belly, 56+3.25*z) for r, z in [
        (40, 9.7), (46, 14.45), (50.2, 21.65), (52.5, 35), (51.8, 48.12), (48.3, 57.5),
        (43.9, 64), (35.75, 70.15), (35.55, 76.85)])
    rows.extend((r, z, inner, v) for r, z, v in [
        (34.85, 77.50, 313), (31.65, 77.50, 322), (31.3, 68.46, 336), (40.3, 61.45, 348),
        (44.85, 55.5, 361), (48.25, 47.1, 374), (49.1, 35.8, 390), (46.55, 24, 406),
        (41.8, 15.85, 418), (34, 11.1, 430)])
    if low:
        rows = [row for i, row in enumerate(rows) if i not in (3, 5, 22)]
    return rows


def lid_rows(low):
    knob, edge = (8, 16) if low else (12, 20)
    # A return under the lid locates it in the neck. The 32.95 mm land bears on the rim.
    return [(27.55, 78.8, knob, 455), (28.55, 74.63, knob, 467),
            (29.55, 74.63, knob, 471), (30.1, 77.85, knob, 480),
            (32.95, 77.50, edge, 490), (36.19, 77.97, edge, 497),
            (36.19, 79.32, edge, 504), (26.45, 82.85, edge, 532),
            (8.31, 85.12, knob, 559), (7.48, 87.4, knob, 566),
            (10, 89.42, knob, 575), (10, 93.3, knob, 589), (8.4, 95.5, knob, 598)]


# Centre distance and height, lateral radius, X/Z components of the minor radius, V.
# The last seven sections return through the hollow from the turned gold lip.
SPOUT = [
    (55.8, 41.18, 11.5, 1.7, 15.35, 493), (61.35, 46.1, 9.76, 5.6, 10.35, 520),
    (68.3, 54.5, 8.15, 6.25, 6.96, 547), (77.55, 65.4, 6.78, 5.21, 5.85, 581),
    (86.7, 73.55, 6.1, 3.65, 5.03, 615), (95.35, 77.64, 6.15, 2.1, 4.85, 644),
    (100.3, 77.85, 6.95, 3.63, 4.47, 659), (103.65, 77.55, 7.54, 3.85, 4.46, 674),
    (103.88, 77.62, 5.68, 3.25, 2.86, 682), (98.82, 77.56, 5.05, 2.39, 3.0, 704),
    (94, 77, 4.38, 1.96, 3.28, 723), (86.7, 73.5, 4.4, 2.65, 3.55, 748),
    (77.6, 65.4, 5.14, 4.08, 4.3, 772), (68.2, 54.5, 6.15, 4.52, 5.14, 799),
    (60, 45.1, 7.4, 3, 8.8, 830),
]


def azimuth(j, count, throat):
    # Keep the same mouth width even where the hidden surface has fewer facets.
    q = j-count//2
    if not throat or q == 0 or abs(q) >= count//4:
        return 2*pi*j/count
    theta = throat+(pi/2-throat)*(abs(q)-1)/(count//4-1)
    return pi + (theta if q > 0 else -theta)


def geometry(low=False):
    xyz, faces, charts = [], [], []

    def point(x, y, z):
        xyz.append((AXIS+x, y, z))
        return len(xyz)-1

    def strip(a, b, x0, x1, va, vb, opening=False, vertical=False):
        # Connect rings of different densities without duplicating one end of a seam.
        n, m = len(a), len(b)
        i = j = 0
        while i < n or j < m:
            di, dj = (i+1)*m, (j+1)*n
            ni, nj = i+(di <= dj), j+(dj <= di)
            if not opening or i not in (n//2-1, n//2):
                face = [(a[i % n], i/n, va)]
                if ni != i:
                    face.append((a[ni % n], ni/n, va))
                if nj != j:
                    face.append((b[nj % m], nj/m, vb))
                face.append((b[j % m], j/m, vb))
                faces.append(tuple(index for index, t, v in face))
                uv = [(x0+(x1-x0)*t, v) for index, t, v in face]
                charts.append([(y, x) for x, y in uv] if vertical else uv)
            i, j = ni, nj

    def cap(ring, pole, u, v, scale, axes):
        for j, a in enumerate(ring):
            face = (a, ring[(j+1) % len(ring)], pole)
            faces.append(face)
            charts.append([(u+scale*(xyz[k][axes[0]]-xyz[pole][axes[0]]),
                            v+scale*(xyz[k][axes[1]]-xyz[pole][axes[1]])) for k in face])

    def lathe(rows, end, windows=()):
        rings = {}
        for index, (r, z, n, v) in enumerate(rows):
            throat = 0
            for angles, levels in windows:
                if z in levels:
                    throat = angles*pi/180
            ring = []
            for j in range(n):
                a = azimuth(j, n, throat)
                if j == n//2 and any(z in levels[1:-1] for _, levels in windows):
                    ring.append(None)
                else:
                    ring.append(point(r*cos(a), r*sin(a), z))
            rings[z] = ring
            if index == 0:
                first = ring
            else:
                cut = any(z in lev and prev_z in lev for _, lev in windows)
                strip(previous, ring, 14, end, prev_v, v, cut)
            previous, prev_z, prev_v = ring, z, v
        apertures = []
        for _, levels in windows:
            a, b, c, d = [rings[z] for z in levels]
            k = len(a)//2
            apertures.append([a[k+1], a[k], a[k-1], b[k-1], c[k-1], d[k-1],
                              d[k], d[k+1], c[k+1], b[k+1]])
        return first, ring, apertures

    # No hidden end caps at the spout joint. Both sides of the wall share their
    # boundary vertices with the spout, including the return through the bore.
    windows = [(15, (21.65, 35, 48.12, 57.5)), (13, (24, 35.8, 47.1, 55.5))]
    base, floor, (outer, inner) = lathe(body_rows(low), 1010, windows)
    cap(base, point(0, 0, 2.45), 103, 818, 2.83, (0, 1))
    cap(floor, point(0, 0, 11.1), 289, 818, 2.46, (0, 1))
    previous, pv = outer, 458
    for i, (p, z, ry, dx, dz, v) in enumerate(SPOUT):
        if low and i in (1, 3, 6, 9, 12):
            continue
        ring = []
        for j in range(10):
            a = (j-1)*pi/5
            ring.append(point(-p-dx*cos(a), ry*sin(a)/cos(pi/10), z-dz*cos(a)))
        strip(previous, ring, 736, 1008, pv, v)
        previous, pv = ring, v
    strip(previous, inner, 736, 1008, pv, 857)

    underside, knob, _ = lathe(lid_rows(low), 697)
    cap(underside, point(0, 0, 78.8), 467, 818, 2.82, (0, 1))
    cap(knob, point(0, 0, 96), 618, 798, 4.7, (0, 1))

    # Sweep a rolled-edge strap up from the centre of one pin and down to the other.
    section = [(1.8, 3.15), (1.36, 4.32), (-1.36, 4.32), (-1.8, 3.15),
               (-1.8, -3.15), (-1.36, -4.32), (1.36, -4.32), (1.8, -3.15)]
    count = 8 if low else 14
    arch = [(0, 72.1, 14)] + [(i*pi/count, 114.5, 144+420*i/count) for i in range(count+1)]
    arch.append((pi, 72.1, 694))
    for i, (a, z, u) in enumerate(arch):
        ring = [point(-(42+r)*cos(a), y, z+(40.7+r)*sin(a)) for r, y in section]
        if i:
            strip(previous, ring, 625, 708, pu, u, vertical=True)
        else:
            cap(ring, point(-42, 0, z), 790, 963, 10, (0, 1))
        previous, pu = ring, u
    cap(ring, point(42, 0, 72.1), 935, 963, 10, (0, 1))

    # Each pin is let into the wall and fully encloses the lower end of the strap.
    segments = 8 if low else 12
    for side, shift in ((-1, 0), (1, 400)):
        for i, (distance, radius, v) in enumerate([(34, 4.65, 924), (45.4, 4.65, 995), (46.4, 4.12, 1006)]):
            ring = [point(side*distance, radius*cos(j*2*pi/segments), 72.5+radius*sin(j*2*pi/segments))
                    for j in range(segments)]
            if i:
                strip(previous, ring, 14+shift, 141+shift, pv, v)
            else:
                cap(ring, point(side*distance, 0, 72.5), 187+shift, 964, 6, (1, 2))
            previous, pv = ring, v
        cap(ring, point(side*distance, 0, 72.5), 263+shift, 964, 6, (1, 2))
    return xyz, faces, charts


def hulls():
    body = [(AXIS+r*cos(i*2*pi/n), r*sin(i*2*pi/n), z)
            for r, z, n in [(31.8, 0, 8), (52.5, 35, 8), (35.5, 76.85, 4)] for i in range(n)]
    yield body + [(AXIS, 0, 96)]
    yield [(AXIS-p+sz*r, sy*w, z+sz*h) for p, z, w, r, h in [(46, 39, 10, 2, 15), (103.65, 77.55, 6.6, 3.85, 4.46)]
           for sy in (-1, 1) for sz in (-1, 1)]
    # Eight chords follow the handle and keep the opening free below the crown.
    for side in (-1, 1):
        yield [(AXIS+side*d, y, z) for d in (34, 46.2) for y in (-4,4) for z in (68.5,76.5)]
        yield [(AXIS+side*d, y, z) for d in (40.2,43.8) for y in (-4.2,4.2) for z in (76.5,114.5)]
    for i in range(8):
        yield [(AXIS-(42+r)*cos(a), y, 114.5+(40.7+r)*sin(a))
               for a in (i*pi/8,(i+1)*pi/8) for r in (-1.7,1.8) for y in (-4.2,4.2)]


def makie(gold, ivory, x, z, shift):
    """Fan-shaped pine needles and a flowering branch, in the lacquer's own UVs."""
    def stroke(ink, a, b, width, end):
        dx, dz = b[0]-a[0], b[1]-a[1]
        t = np.clip(((x-a[0])*dx+(z-a[1])*dz)/(dx*dx+dz*dz), 0, 1)
        d = np.hypot(x-a[0]-dx*t, z-a[1]-dz*t)
        ink[:] = np.maximum(ink, np.clip(.5+3*(width+t*(end-width)-d), 0, 1))

    def dot(ink, cx, cz, r):
        ink[:] = np.maximum(ink, np.clip(.5+3*(r-np.hypot(x-cx, z-cz)), 0, 1))

    def twig(path):
        for a, b in zip(path, path[1:]):
            stroke(gold, a, b, a[2], b[2])

    twig([(-39, 16, 1.68), (-37, 20.7, 1.35), (-31, 22.1, 1.14), (-30, 29, .92),
          (-35, 33, .61), (-34, 37, .36)])
    twig([(-32, 22.3, .92), (-20, 23.4, .79), (-15, 20.8, .57), (-6, 18.4, .24)])
    twig([(-30, 28.4, .79), (-24, 26.1, .61), (-18, 27, .54), (-13, 25, .42)])
    twig([(-17, 24.8, .91), (-10, 29.3, .68), (1, 30.5, .65), (6, 34.8, .61),
          (11, 34.5, .71), (23, 39, .53), (40, 38.2, .41), (49, 42.5, .21)])
    twig([(3, 32.6, .54), (6, 42.8, .42), (12, 49.1, .42), (16, 56, .26), (15.2, 59.6, .14)])
    twig([(24, 39.1, .47), (30, 48.5, .4), (37.9, 52.4, .25), (43.9, 57.1, .13)])
    twig([(8, 34.5, .41), (15, 28.5, .38), (23, 26.8, .16)])
    for px, pz, width, height in [(-33, 32.8, 19, 15.5), (-14, 24.8, 16.4, 14)]:
        for j in range(-9, 10):
            a = j*.151 + shift*.024
            w, h = width*sin(a), height*cos(a)
            mid = (px+w*.49, pz+h*.44-.98)
            tip = (px+w, pz+h+.45*cos(j*2.4))
            stroke(gold, (px, pz), mid, .229, .312)
            stroke(gold, mid, tip, .312, .132)
            dot(gold, *tip, .476)
        for side in (-1, 1):
            for j in range(3):
                mid = (px+side*(4+j), pz-1.25-j*.56)
                tip = (px+side*(11+j*3.3), pz-4.8+j*1.52)
                stroke(gold, (px, pz), mid, .32, .43)
                stroke(gold, mid, tip, .43, .13)

    for px, pz, a in [(16, 55, .82), (12, 49, -.19), (30, 48.5, 2.1),
                       (38, 52, 1.29), (41, 39, .88), (15, 28.5, -.47), (5.4, 38, 2.24)]:
        dx, dz = x-px, z-pz
        leaf = np.hypot((dx*cos(a)+dz*sin(a)-2.03)/2.5, (-dx*sin(a)+dz*cos(a))/1.21)
        gold[:] = np.maximum(gold, np.clip(.5+3.7*(1-leaf), 0, 1))

    for px, pz, r, tilt in [(5.9, 45+shift, 8.7, 1.2), (29, 36.9-shift, 8.42, .63)]:
        petal = np.hypot(x-px, z-pz)-.49*r
        for k in range(5):
            a = tilt + k*2*pi/5
            d = np.hypot(x-px-.51*r*cos(a), z-pz-.51*r*sin(a))-.466*r
            petal = np.minimum(petal, d)
        border = np.clip(.5+3*(.32-petal), 0, 1)
        fill = np.clip(.5+3*(-.17-petal), 0, 1)
        gold[:] = np.maximum(gold, border)*(1-fill)
        ivory[:] = np.maximum(ivory, fill)
        dot(gold, px, pz, .93)
        for k in range(11):
            a = tilt+k*2*pi/11
            reach = r*(.477+.069*cos(k*2.86))
            tip = (px+reach*cos(a), pz+reach*sin(a))
            stroke(gold, (px, pz), tip, .162, .122)
            dot(gold, *tip, .583)


def painting():
    v, u = np.mgrid[:SIZE, :SIZE].astype(np.float32)+.5
    rng = np.random.default_rng(701)
    grain = rng.random(u.shape, dtype=np.float32)-.5
    gold = np.zeros_like(u)
    ivory = np.zeros_like(u)
    for centre, shift in [(263, 1.4), (761, -.4)]:
        box = np.s_[93:265, centre-194:centre+194]
        makie(gold[box], ivory[box], (u[box]-centre)/3.12, (v[box]-56)/3.25, shift)
    # Loose gold powder in the design, polished metal on the strap, pins and trim.
    trim = ((v > 615) & (v < 721) & (u < 716)) | (v > 914)
    trim |= (u < 716) & ((abs(v-500.5) < 4.1) | (abs(v-565) < 1.65))
    trim |= (u > 716) & (abs(v-677.8) < 9)
    width = 3.4*np.clip((v-487)/52, 0, 1)
    spline = np.clip(.5+width-abs(u-899.2), 0, 1)*(v > 487)*(v < 676)
    gold = np.maximum(gold, spline)
    metal = np.maximum(gold*(.69+.16*grain), .91*trim)
    gold = np.maximum(gold, trim)
    dark = ((v > 326) & (v < 441)) | ((v > 694) & (u > 716)) | ((v > 725) & (u < 553))
    lacquer = np.where(dark[..., None], (.117, .004, .003), (.351, .012, .008)).astype(np.float32)
    lacquer += ivory[..., None]*((.945, .796, .523)-lacquer)
    lacquer += gold[..., None]*((.936, .523, .13)-lacquer)
    lacquer *= 1+(.023*grain+.109*grain*gold*(1-trim))[..., None]
    rough = .187 + metal*.092+.019*grain+.034*ivory
    dv, du = np.gradient(.005*grain+.037*gold+.012*ivory)
    return np.dstack((lacquer, metal)), np.dstack((.5-du, .5-dv, np.ones_like(u), rough))


def material():
    mat = bpy.data.materials.new("Vermilion lacquer with maki-e")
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
        image = bpy.data.images.new("Lacquer toso pot " + channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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
    return new_mesh_object("Lacquer toso pot", bm, mat, auto_smooth_deg=48, weighted_normal=False)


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
    for face in mesh.polygons:
        if abs(face.normal.z) > .999999:
            face.use_smooth = False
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
