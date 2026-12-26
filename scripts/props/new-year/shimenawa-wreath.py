"""Three-ply rice straw, folded shide and a bound bitter orange. Front is -Y."""
from math import cos, pi, sin

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object

PROP_META = {
    "id": "shimenawa-wreath", "category": "new-year", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "松と橙のしめ飾り", "name_en": "Shimenawa Wreath with Pine and Bitter Orange",
    "tags": ["正月", "お正月", "しめ飾り", "しめ縄", "注連縄", "紙垂", "松", "橙", "玄関", "壁掛け",
             "new year", "shimenawa", "rice straw", "wreath", "pine", "shide", "daidai", "door decoration"],
    "description_ja": "三つ撚りの藁の輪に松と橙を添え、左右に白い紙垂を下げたお正月のしめ飾りです。輪の外径は24.5cmで、玄関の扉や壁に飾れます。",
    "description_en": "A Japanese New Year door wreath with a sprig of pine, a bitter orange and a pair of folded paper streamers. The three-ply rice straw ring measures 24.5 cm across.",
    "collider_mode": "compound", "wall_mounted": True, "ao_samples": 768, "studio_backdrop": (.201, .193, .181),
    "closeup_targets": [
        ("Straw plies", (.095, .017, .083), (.051, -.113, .028)),
        ("Bitter orange and stem", (.007, -.021, .263), (.04, -.101, .045)),
        ("Binding behind the fruit", (.002, .043, .244), (-.043, .101, .028)),
        ("Shide folds", (-.038, .012, .142), (-.088, -.131, -.006)),
    ],
    "cross_sections": [("Crown lashing", "X", .0013), ("Folded paper", "Z", .142)],
}
SIZE = PROP_META["tex_res"]
# Millimetres from the ring plane to the centre of the full depth.
ORIGIN = 26.22


def geometry(low=False):
    xyz, faces, charts = [], [], []

    def points(coords):
        start = len(xyz)
        xyz.extend((x, y+ORIGIN, z) for x, y, z in coords)
        return list(range(start, len(xyz)))

    def patch(face, uv):
        faces.append(face)
        charts.append(uv)

    def bridge(a, b, u, v, stop, h, twist=False, swap=False):
        for i in range(len(a)):
            j = (i+1) % len(a)
            v0, v1 = v+h*i/len(a), v+h*(i+1)/len(a)
            face = (a[i], a[j], b[j], b[i])
            uv = [(u, v0), (u, v1), (stop, v1), (stop, v0)]
            if twist:
                # Short diagonal across the helix, retained on export.
                for ids in ((0, 1, 3), (1, 2, 3)):
                    patch([face[n] for n in ids], [uv[n] for n in ids])
            else:
                patch(face, [(t, s) for s, t in uv] if swap else uv)

    # Three convex lobes sharing a single closed skin. Sixteen ridges pass
    # the front of the ring, moving the closing section four vertices over.
    count = 36 if low else 48
    # Compensate the phase sampling on the inner side of the rope, keeping
    # the clear bore at 165 mm in both meshes.
    reach = max(-cos(i*2*pi/3+16*k*2*pi/(3*count)) for k in range(count) for i in range(3))
    rings = []
    for k in range(count):
        a = k*2*pi/count
        row = []
        for i in range(12):
            b = i*pi/6+16*a/3
            r = (20, 18.7, 12.8, 18.7)[i % 4]
            offset = r*cos(b)
            radius = 102.5+(offset/reach if offset < 0 else offset)
            row.append((radius*sin(a), -r*sin(b), 122.5+radius*cos(a)))
        rings.append(points(row))
    rings.append(rings[0][4:]+rings[0][:4])
    for k in range(count):
        bridge(rings[k], rings[k+1], 14+996*k/count, 14, 14+996*(k+1)/count, 300, twist=True)

    # Cut ends of the sheaf. The stalks splay more in elevation than in depth.
    n = 10 if low else 14
    rows = [(-115, 239, 19, 30), (-67, 245, 16, 22), (-10, 254, 12, 12),
            (10, 254, 12, 12), (68, 260, 16, 22), (115, 262, 19, 30)]
    for k, (x, z, depth, height) in enumerate(rows):
        row = []
        end = k in (0, len(rows)-1)
        for j in range(n):
            a = 2*pi*j/n
            r = 1-.19*(j % 2) if end else 1-.074*(j % 2)
            length = x+(4*sin(j*4.54+k) if end else 0)
            row.append((length, -3+depth*r*cos(a), z+height*r*sin(a)))
        ring = points(row)
        if k:
            bridge(prev, ring, 270+2.13*prevx, 335, 270+2.13*x, 202)
        if end:
            c = points([(x, -3, z)])[0]
            mid = 591 if x < 0 else 707
            for i in range(n):
                t = (i+1) % n
                uv = [(mid+46*cos(j*2*pi/n), 405+58*sin(j*2*pi/n)) for j in (i, t)]
                patch((ring[i], ring[t], c), uv+[(mid, 405)])
        prev, prevx = ring, x

    # Individual cut stems on the outer edge of each fan.
    for s in (-1, 1):
        for j, a in enumerate((.58, 1.49, 2.58, 3.38, 4.71, 5.27)):
            if low and j in (0, 3, 5):
                continue
            u = 895+19*j
            v = 347 if s < 0 else 484
            for k, length in enumerate((59+2*j, 125.5 if j == 1 else 121+3*sin(9.3*j+s))):
                y = -3+(12.6 if not k else 22)*cos(a)
                z = 252+(7 if s > 0 else -9)*(1+k*.49)+(15 if not k else 34)*sin(a)
                row = points([(s*length, y+1.78*cos(2*pi*i/3+a), z+2.26*sin(2*pi*i/3+a)) for i in range(3)])
                w = v+10 if not k else v+109
                if k:
                    bridge(prev, row, v+10, u, v+109, 9, swap=True)
                patch(row, [(u, w), (u+3, w), (u+1.5, w+(-5 if not k else 5))])
                prev = row

    # Binding strap sweeps round the ring and the sheaf. The return on
    # the back leaves an open channel under the strap for a door hook.
    section = [(-20.55, 226), (-19, 215), (-10, 206), (0, 204.35), (11, 207),
               (18, 219), (19, 231), (15, 250), (11, 261), (2, 266),
               (-7, 266), (-15, 261), (-18, 255), (-19, 243)]
    if low:
        section = [p for i, p in enumerate(section) if i not in (2, 7, 11)]
    loops = []
    for y, z in section:
        loops.append(points([(x, y+dy*(y+1), z+dy*(z-236))
                             for x, dy in [(-12, 0), (12, 0), (12, .078), (-12, .078)]]))
    for i in range(len(loops)):
        row = loops[i]
        nxt = loops[(i+1) % len(loops)]
        a, b = 334+287*i/len(loops), 334+287*(i+1)/len(loops)
        for j, (u0, u1) in enumerate(((777, 817), (817, 822), (822, 862), (862, 867))):
            t = (j+1) % 4
            patch((row[j], row[t], nxt[t], nxt[j]), [(u0, a), (u1, a), (u1, b), (u0, b)])

    # Both faces, both long edges and the two cut ends share one paper skin.
    # The last station lies diagonally across the folded tip.
    creases = [(7.5, 234, -19.69, 3.5), (26, 216, -21.55, 10), (34, 185, -13, 15),
               (19, 169, -18, 15), (42, 144, -10, 15), (30, 129, -15, 15),
               (55, 102, -7, 15), (43, 82, -10, 12)]
    for s in (-1, 1):
        mid = 460 if s < 0 else 756
        for i, (x, z, y, w) in enumerate(creases):
            last = i == len(creases)-1
            ring = points([(s*(x+t*w), y+out+(-1.05*t if last else 0), z+(-7*t if last else 0))
                           for t, out in [(-1, -.485), (1, -.485), (1, .485), (-1, .485)]])
            v = 646+216*i/(len(creases)-1)
            uv = [mid-3.4*w, mid+3.4*w, mid+3.4*w+4, mid+130-3.4*w, mid+130+3.4*w, mid+134+3.4*w]
            if i:
                for j, slot in enumerate((0, 1, 3, 4)):
                    t = (j+1) % 4
                    patch((prev[j], prev[t], ring[t], ring[j]),
                          [(pu[slot], pv), (pu[slot+1], pv), (uv[slot+1], v), (uv[slot], v)])
            if not i or last:
                end = v+4 if last else v-4
                patch(ring, [(uv[0], v), (uv[1], v), (uv[1], end), (uv[0], end)])
            prev, pu, pv = ring, uv, v

    # The stem beds in the dimple of a slightly flattened, thick-skinned daidai.
    profile = [(10, 216), (19, 221), (26, 229), (28, 239), (26, 249), (19, 257), (10, 262)]
    if low:
        profile = [profile[i] for i in (0, 2, 3, 4, 6)]
    n = 8 if low else 12
    for k, (r, z) in enumerate(profile):
        v = 575+2.95*(z-216)
        ring = points([(r*cos(2*pi*i/n), -46+min(26.4,r*27/28*sin(2*pi*i/n)), z) for i in range(n)])
        if k:
            bridge(prev, ring, pv, 16, v, 354, swap=True)
        if k in (0, len(profile)-1):
            pole = points([(0, -46, 261 if k else 215)])[0]
            for i in range(n):
                u = 16+354*i/n
                patch((ring[i], ring[(i+1) % n], pole),
                      [(u, v), (u+354/n, v), (u+177/n, 728 if k else 558)])
        prev, pv = ring, v
    for k, (z, r) in enumerate(((259, 4.6), (265, 3.1), (274, 2.44))):
        ring = points([(r*cos(i*pi/3), -46+r*sin(i*pi/3), z) for i in range(6)])
        if k:
            bridge(prev, ring, 308+24*(k-1), 750, 308+24*k, 81)
        if k != 1:
            pole = points([(0, -46, z)])[0]
            for i in range(6):
                u = 308 if not k else 356
                patch((ring[i], ring[(i+1) % 6], pole),
                      [(u, 750+13.5*i), (u, 763.5+13.5*i), (u+(-9 if not k else 9), 756.75+13.5*i)])
        prev = ring

    # A closed leaf with a lifted midrib.
    root, tip = points([(1, -46, 268), (57, -38, 292)])
    ridge = points([(21, -43, 291), (27, -48, 282), (33, -44, 272), (27, -42, 282)])
    for j in range(4):
        v = 755+j*27
        edge = (ridge[j], ridge[(j+1) % 4])
        patch((root, *edge), [(14, 809), (141, v), (141, v+27)])
        patch((tip, *edge), [(279, 809), (141, v), (141, v+27)])

    # A short branch under the binding carries the needles clear of the cut
    # straw. A bamboo peg is buried in the fruit at the front of the lashing.
    for peg in (False, True):
        n = 3 if peg else 5
        x = 659 if peg else 545
        for k in range(2):
            row = []
            for i in range(n):
                a = i*2*pi/n
                if peg:
                    row.append((3.7*cos(a), -31+34*k, 239-5*k+3.7*sin(a)))
                else:
                    row.append((-6-15*k, -13.7-5.55*k+(3+2.4*k)*cos(a), 251+4*k+(4+2.3*k)*sin(a)))
            ring = points(row)
            if k:
                bridge(prev, ring, x+10, 515, x+65, 86)
            pole = points([(0, -31+34*k, 239-5*k) if peg else (-6-15*k, -13.7-5.55*k, 251+4*k)])[0]
            for i in range(n):
                u, v = x+10+55*k, 515+86*i/n
                patch((ring[i], ring[(i+1) % n], pole),
                      [(u, v), (u, v+86/n), (u+(-9 if not k else 9), v+43/n)])
            prev = ring

    # Needles emerge from the branch in five depth layers.
    for i in range(27):
        if low and i % 3 == 1 and i != 25:
            continue
        a = -.13+.0584*i+.012*sin(i*4.31)
        length = 87+9*sin(i*5.91)+7*cos(i*3.22)
        x, y, z = -16-3.5*cos(a), -21.15+1.42*(i % 5), 253+3*sin(a)
        w = 1.82+.193*sin(i*2.81)
        base = points([(x+w*sin(a), y-.36, z+w*cos(a)),
                       (x-w*sin(a), y-.36, z-w*cos(a)), (x, y+.79, z)])
        tip = points([(x-length*cos(a), y-10+1.4*cos(3*a), z+length*sin(a))])[0]
        u = 14+37*i
        for j in range(3):
            patch((base[j], base[(j+1) % 3], tip), [(u+8*j, 899), (u+8*j+8, 899), (u+12, 1009)])
        patch((base[1], base[2], base[0]), [(u+8, 899), (u+16, 899), (u+12, 890)])
    return xyz, faces, charts


def hulls():
    def p(a, r, y):
        return r*sin(a), y+ORIGIN, 122.5+r*cos(a)

    # Arcs leave the centre open. A short, flat contact at the bottom fixes
    # the floor datum of the collision mesh as well as the hanging prop.
    for k in range(8):
        mid = pi*k/4
        cloud = [p(a, r, y) for a in (mid-pi/8, mid+pi/8)
                 for r, y in ((86, 0), (118, -16), (118, 16))]
        if k == 4:
            cloud.extend([(-7, ORIGIN+4, 0), (7, ORIGIN+4, 0), (0, ORIGIN-8, 0)])
        elif k in (2, 6):
            cloud.append(p(mid, 122.5, 0))
        yield cloud
    yield [(s*125.5, ORIGIN+y, z+(9 if s > 0 else -9)) for s in (-1, 1)
           for y, z in ((-16, 231), (14, 244), (-7, 277))]
    yield [(x, ORIGIN+y, z) for x, y, z in
           [(-112, -29, 241), (-17, -17.6, 255), (-8, -10.9, 251.5),
            (-36, -31.8, 342.3), (-41, -26.8, 333), (-102, -28.5, 310)]]
    yield [(x, ORIGIN+y, z) for x, y, z in
           [(-28, -46, 239), (28, -46, 239), (0, -46, 216), (0, -46, 266), (0, -73, 239), (0, -13, 239)]]


def painting():
    v, u = np.mgrid[:SIZE, :SIZE].astype(np.float32)+.5
    rng = np.random.default_rng(1101)
    fleck = rng.random(u.shape, dtype=np.float32)-.5
    # Fibre phases repeat over the seam, including its one-ply offset.
    x = (u-14)*(2*pi/996)
    a = (v-14)*(2*pi/100)
    waviness = np.sin(8*x+4*a)+.59*np.cos(15*x-3*a)
    long = .5+.5*np.cos(17*a+1.12*waviness)
    short = np.cos(32*a-9*x+.37*waviness)
    groove = (.5-.5*np.cos(a))**7
    edge = np.maximum(0, np.cos(2*a))*(1-groove)
    tone = .87+.14*long+.06*short-.46*groove+.06*edge+.056*np.sin(8*a+.42*waviness)
    rgb = (tone+.093*fleck)[..., None]*np.array((.737, .459, .148), np.float32)
    rough = .61+.045*fleck-.051*long
    height = .17*long+.051*short-.61*groove+.047*fleck

    def apply(mask, colour, value, bump, finish):
        rgb[mask] = value[mask, None]*np.array(colour)
        height[mask] = bump[mask]
        rough[mask] = finish+.075*fleck[mask]

    strand = .5+.5*np.cos(.97*v+1.35*np.sin(.031*u+.011*v))
    fibre = np.sin(2.32*v+np.cos(.047*u))
    reeds = (v > 324) & (v < 548) & (u < 529)
    apply(reeds, (.773, .502, .183), .755+.24*strand+.091*fibre+.11*fleck,
          .24*strand+.062*fibre+.038*fleck, .609)
    # Hollow stalk ends at a variety of diameters.
    end = (v > 324) & (v < 482) & (u > 529) & (u < 765)
    pores = np.cos(.73*u+np.sin(.2*v))*np.cos(.87*v+np.cos(.22*u))
    pit = np.clip((pores-.174)*1.63, 0, 1)
    apply(end, (.688, .419, .142), .94-.55*pit+.19*fleck, -.193*pit+.086*fleck, .681)
    branch = (v > 493) & (v < 620) & (u > 529) & (u < 765)
    apply(branch, (.242, .123, .032), .865+.156*strand+.159*fleck, .13*strand+.047*fleck, .644)
    loose = (v > 324) & (v < 623) & (u > 881)
    line = np.cos(1.73*u+.45*np.cos(.13*v))
    apply(loose, (.796, .532, .231), .92+.097*line+.118*fleck, .091*line+.043*fleck, .617)
    wind = (v > 324) & (v < 632) & (u > 765) & (u < 881)
    knot = .5+.5*np.cos(pi/4*(u-826)+.32*np.cos(2*pi*(v-334)/287))
    apply(wind, (.811, .554, .218), .672+.36*knot+.049*line+.08*fleck,
          .35*knot+.031*line+.048*fleck, .565)

    # Stippled, slightly dimpled peel. The blossom and stem ends are darker.
    fruit = (v >= 548) & (v < 739) & (u < 387)
    dimples = np.minimum(fleck+.1, 0)
    skin = np.sin(.19*u+.07*v)+np.cos(.11*v-.176*u)
    hue = 1-.267*np.clip((abs(v-643)-58)/27, 0, 1)
    apply(fruit, (.973, .229, .009), hue+.032*skin+.33*dimples+.068*fleck,
          .265*dimples+.049*fleck+.059*skin, .417)
    stem = (v >= 739) & (v < 879) & (u > 288) & (u < 387)
    apply(stem, (.194, .136, .020), .873+.15*fibre+.29*fleck, .076*fibre+.037*fleck, .53)
    leaf = (v >= 739) & (v < 879) & (u < 288)
    rib = np.minimum(abs(v-782), abs(v-836))
    vein = np.exp(-.25*rib**2)+.216*np.cos(.832*u-1.42*rib)
    apply(leaf, (.112, .221, .033), .716+.54*vein+.35*u/279+.12*fleck,
          .202*vein+.041*fleck, .429)
    pine = v >= 879
    green = .88+.18*np.sin(4.79*np.floor((u-8)/37))+.23*(v-899)/108
    apply(pine, (.077, .151, .024), green+.15*fleck, .04*fleck, .453)
    paper = (v > 632) & (v < 879) & (u >= 387)
    fold = np.exp(-.42*((v-646+108/7) % (216/7)-108/7)**2)
    apply(paper, (.955, .902, .811), .998-.088*fold+.068*fleck,
          -.09*fold+.033*fleck, .672)
    dy, dx = np.gradient(height)
    return np.dstack((rgb.clip(0, 1), np.zeros_like(u))), np.dstack((.5-dx, .5-dy, np.ones_like(u), rough))


def material():
    mat = bpy.data.materials.new("Rice straw, paper, pine and citrus")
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
        image = bpy.data.images.new("Bound straw wreath " + channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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
    uv = bm.loops.layers.float_vector.new("wreath_layout")
    verts = [bm.verts.new(tuple(.001*x for x in p)) for p in xyz]
    for face, coords in zip(faces, charts, strict=True):
        row = {verts[i]: xy for i, xy in zip(face, coords, strict=True)}
        for loop in bm.faces.new(list(row)).loops:
            loop[uv] = (*row[loop.vert], 0)
    obj = new_mesh_object("Bound straw wreath", bm, mat, auto_smooth_deg=112, weighted_normal=False)
    mesh = obj.data
    chart = mesh.attributes["wreath_layout"].data
    for poly in mesh.polygons:
        uv = [chart[i].vector for i in poly.loop_indices]
        u = min(p.x for p in uv)
        v = min(p.y for p in uv)
        # Break at the paper creases, cut stems, binding edges and leaf veins.
        if (v > 632 and (u >= 387 or v > 739)) or (v > 324 and u > 529):
            poly.use_smooth = False
    mesh.update()
    return obj


def build():
    return {"objects": [form(material())]}


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    chart = mesh.attributes["wreath_layout"]
    for layer in mesh.uv_layers:
        for entry, point in zip(layer.data, chart.data, strict=True):
            u, v, _ = point.vector
            entry.uv = u/SIZE, v/SIZE
    mesh.attributes.remove(chart)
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
