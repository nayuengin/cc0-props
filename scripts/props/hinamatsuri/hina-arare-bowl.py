"""A heaped bowl of four-colour hina arare with gilded plum crests."""
from math import atan2, cos, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object

PROP_META = {
    "id": "hina-arare-bowl", "category": "hinamatsuri", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "梅紋の鉢とひなあられ", "name_en": "Hina Arare in a Plum Blossom Bowl",
    "tags": ["ひな祭り", "雛祭り", "桃の節句", "ひなあられ", "米菓", "和菓子", "漆器", "小鉢", "梅",
             "hinamatsuri", "doll festival", "hina arare", "puffed rice", "sweets", "lacquer", "bowl"],
    "description_ja": "桃色、白、薄緑、黄色のひなあられを盛った直径14cmの黒塗りの鉢です。金色の縁と大小の梅の紋が、ひな祭りの食卓を彩ります。",
    "description_en": "Pink, white, green and yellow rice puffs heaped in a 14 cm black lacquer bowl. A gold rim and plum blossoms decorate the bowl for the Doll Festival.",
    "collider_mode": "grounded_convex", "studio_backdrop": (.355, .324, .301),
    "closeup_targets": [
        ("Plum crest and gilded lip", (0, -.067, .033), (.012, -.077, .021)),
        ("Four colours", (.015, -.01, .071), (.051, -.049, .076)),
        ("Sugared grains", (.038, -.042, .052), (.043, -.079, .047)),
        ("Turned foot", (0, -.029, .005), (.019, -.054, -.038)),
    ],
    "cross_sections": [("Bowl and foot", "X", .002), ("Rice mound", "Y", -.031)],
}
SIZE = PROP_META["tex_res"]
# Radius, height in millimetres and atlas ordinate. The hollow foot is
# turned with the bowl. The inside returns to a flat floor at 17 mm.
PROFILE = [
    (27, 7.6, 13), (28, .54, 28), (28.65, 0, 31), (32.4, 0, 39), (33, .85, 42),
    (33, 9, 63), (48.5, 12.4, 98), (58, 17.2, 124), (65.3, 26.2, 153),
    (68.91, 37.4, 183), (70, 52, 221), (69.21, 53, 224), (66.25, 53, 232),
    (65.54, 51.9, 235), (62.62, 35.2, 258), (49, 21.2, 281), (32, 17, 300),
]
STARCH = ((.911, .285, .319), (.941, .842, .685), (.56, .737, .223), (.947, .691, .192))
# From the highest puff down to the rim. One colour per whole grain.
COLOURS = (0, 1, 3, 2, 0, 1, 2, 2, 1, 0, 3, 1, 2, 3, 0, 1, 3, 2, 0,
           3, 0, 2, 1, 0, 1, 2, 3, 1, 0, 2, 0, 3, 1, 2, 1, 0, 3)


def puff_positions():
    rng = np.random.default_rng(3718)
    yield 0, 0, 8.92, 9.18, 17, .15
    for count, radius, phase in [(6, 18.35, 15), (12, 36.05, 15), (18, 54.02, 5)]:
        for j in range(count):
            t = tau*j/count+phase*pi/180+rng.uniform(-.281, .281)/radius
            r = radius+rng.uniform(-.32, .32)
            yield (r*cos(t), r*sin(t), rng.uniform(8.95, 9.43), rng.uniform(8.85, 9.46),
                   rng.uniform(15.97, 18.12), rng.uniform(0, tau))


def bed(x, y):
    # Each puff stands on a single facet of the lower packed layer.
    a = (int((atan2(y, x) % tau)*12/tau)+.5)*tau/12
    u, v = cos(a), sin(a)
    slope = 27/((61.35-7)*cos(pi/12))
    r = x*u+y*v-7*cos(pi/12)
    if r <= 0:
        return 67, 0, 0
    return 67-slope*r, -u*slope, -v*slope


def bowl(low=False, rounded=None):
    points, faces, charts = [], [], []

    def add(x, y, z):
        points.append((x, y, z))
        return len(points)-1

    def face(f, coords):
        faces.append(f)
        charts.append([(u/SIZE, v/SIZE) for u, v in coords])

    def flat(f, x, y, scale, up=True):
        if not up:
            f = f[::-1]
        face(f, [(x+scale*points[i][0], y+(scale if up else -scale)*points[i][1]) for i in f])

    def cap(row, z, x, y, scale, up):
        k = add(0, 0, z)
        for j in range(len(row)):
            flat((row[j-1], row[j], k), x, y, scale, up)

    def band(a, b, x, width, v0, v1):
        n, m = len(a), len(b)
        i = j = 0
        while i < n or j < m:
            delta = (i+1)*m-(j+1)*n
            corners = [(a[i % n], i/n, v0)]
            if delta <= 0:
                i += 1
                corners.append((a[i % n], i/n, v0))
            if delta >= 0:
                corners.append((b[(j+1) % m], (j+1)/m, v1))
            corners.append((b[j % m], j/m, v1))
            j += int(delta >= 0)
            face(tuple(k for k, u, v in corners), [(x+width*u, v) for k, u, v in corners])

    for i, (r, z, v) in enumerate(PROFILE):
        count = (12 if low else 16)*(2 if 6 <= i <= 13 else 1)
        row = [add(-r*sin(tau*j/count), r*cos(tau*j/count), z) for j in range(count)]
        if not i:
            cap(row, z, 819, 936, 1.82, False)
        else:
            band(prev, row, 16, 992, PROFILE[i-1][-1], v)
        prev = row
    cap(row, z, 945, 936, 1.76, True)

    # The packed layer bears on a narrow ring, with a shallow dish underneath.
    for i, (r, z) in enumerate([(29.9, 17), (61.35, 40), (7, 67)]):
        row = [add(r*cos(tau*j/12), r*sin(tau*j/12), z) for j in range(12)]
        if not i:
            cap(row, 17.42, 888, 835, .97, False)
        elif i == 1:
            band(prev, row, 777, 226, 571, 595)
        else:
            for j in range(12):
                flat((prev[j-1], prev[j], row[j], row[j-1]), 888, 700, 1.51)
        prev = row
    cap(row, 67, 888, 700, 1.51, True)

    for n, (x, y, rx, ry, dz, angle) in enumerate(puff_positions()):
        j, i = divmod(n, 7)
        tx, ty = 64+107*i, 384+111*j
        bx, by = 786+35*i, 340+39*j
        z, sx, sy = bed(x, y)
        xy = {}

        def point(t, radius, height):
            u, v = radius*cos(t), radius*sin(t)
            dx, dy = rx*u*cos(angle)-ry*v*sin(angle), rx*u*sin(angle)+ry*v*cos(angle)
            h = z+height*dz+(1-height)*(sx*dx+sy*dy)
            index = add(x+dx, y+dy, h)
            xy[index] = (u, v)
            return index

        def skin(f, top):
            k, a, b = (47, tx, ty) if top else (13.6, bx, by)
            if not top:
                f = f[::-1]
            face(f, [(a+k*xy[p][0], b+(k if top else -k)*xy[p][1]) for p in f])

        def join(outer, inner, top):
            a = b = 0
            while a < len(outer) or b < len(inner):
                p, q = outer[a % len(outer)], inner[b % len(inner)]
                if (2*a+1)*len(inner) <= (2*b+1)*len(outer):
                    a += 1
                    skin((p, outer[a % len(outer)], q), top)
                else:
                    b += 1
                    skin((p, inner[b % len(inner)], q), top)

        base = [point(tau*k/3, .328, 0) for k in range(3)]
        ns, nt = (6, 4) if low else (8, 5)
        waist = [point(tau*k/ns, 1, .45+.06*cos(tau*k/ns+angle)) for k in range(ns)]
        crown = [point(tau*k/nt, .70, .812+.047*sin(tau*k/nt-angle)) for k in range(nt)]
        pole = point(0, 0, 1)
        skin(base, False)
        join(waist, base, False)
        join(waist, crown, True)
        for k in range(nt):
            skin((crown[k-1], crown[k], pole), True)
        if rounded is not None:
            rounded.update(base+waist+crown+[pole])
    return points, faces, charts


def gold_print(u, v):
    # Alternate full and small five-petal crests around the lacquer.
    x = (u-16+124) % 248-124
    y = v-168
    out = np.zeros_like(y)
    for shift, r, twist in ((0, 33, .39), (124, 18, .63)):
        a = (x-shift+124) % 248-124
        b = y*.928
        ink, cuts = np.zeros_like(a), np.zeros_like(a)
        for k in range(5):
            t = twist+tau*k/5
            p = a*cos(t)+b*sin(t)
            q = a*sin(t)-b*cos(t)
            petal = 1-np.hypot((p-.559*r)/(.445*r), q/(.365*r))
            ink = np.maximum(ink, np.clip(.5+.37*r*petal, 0, 1))
            slit = np.hypot((p-.328*r)/(.197*r), q/(.049*r))
            spot = np.hypot(p-.548*r, q)-.073*r
            cuts = np.maximum(cuts, np.maximum(np.clip(.5+.073*r*(1-slit), 0, 1), np.clip(.5-spot, 0, 1)))
        ink = np.maximum(ink, np.clip(.5+.312*r-np.hypot(a, b), 0, 1))
        out = np.maximum(out, ink*(1-cuts))
    return out


def rice_maps():
    v, u = np.indices((SIZE, SIZE), np.float32)+.5
    rng = np.random.default_rng(3072)
    grain = rng.random(v.shape, dtype=np.float32)-.5
    print_area = np.s_[118:211]
    gold = np.clip(14.5-abs(v-225), 0, 1)
    gold[print_area] = gold_print(u[print_area], v[print_area])
    gilt = np.array((.855, .456, .071), np.float32)
    black = np.array((.0145, .0098, .009), np.float32)
    colour = black*(1+.061*grain[..., None])
    colour += gold[..., None]*((1+.146*grain[..., None])*gilt-colour)
    metal = .747*gold
    rough = .217+.102*gold+.024*grain
    height = .006*grain+gold*(.155+.047*grain)

    # Pack the second layer with smaller sugared grains. The relief is visible
    # between the individual puffs and returns below the turned rim.
    sl = np.s_[565:871, 763:1018]
    x, y = u[sl]-888, v[sl]-700
    bulge = np.zeros_like(x)
    tone = np.empty((*x.shape, 3), np.float32)
    tone[:] = STARCH[1]
    for j in range(-9, 13):
        for i in range(-10, 11):
            a = x-(i+.5*(j % 2))*15+rng.uniform(-2.2, 2.2)
            b = y-j*12.85+rng.uniform(-1.83, 1.83)
            h = 1-(a/9.25)**2-(b/8.45)**2
            tone[h > bulge] = STARCH[rng.integers(4)]
            bulge = np.maximum(bulge, h)
    colour[sl] = tone*(.453+.387*bulge+.169*grain[sl])[..., None]
    rough[sl] = .527+.083*grain[sl]
    height[sl] = 3.375*bulge+.203*grain[sl]
    for n, number in enumerate(COLOURS):
        j, i = divmod(n, 7)
        tx, ty = 64+107*i, 384+111*j
        patch = np.s_[ty-54:ty+54, tx-53:tx+53]
        x, y = u[patch]-tx, v[patch]-ty
        roughness = grain[patch]
        radius = np.hypot(x, y)/47
        # Powder, toasted pores and small curved flakes of puffed rice.
        cells = np.zeros_like(x)
        for k in range(81):
            a, b = x-rng.uniform(-49, 49), y-rng.uniform(-49, 49)
            t = rng.uniform(0, tau)
            p, q = a*cos(t)+b*sin(t), b*cos(t)-a*sin(t)
            flake = np.hypot(p*.393, .586*(q+.116*p*p))
            cells = np.maximum(cells, np.clip(1.54-flake+.38*roughness, 0, 1))
        pores = np.clip((roughness-.42)*14, 0, 1)
        tone = np.asarray(STARCH[number], np.float32)
        shade = .974-.149*radius**3+.048*np.sin(.762*x+.55*y)*np.sin(.636*y-.37*x)
        shade += .098*roughness-.116*pores
        coat = shade[..., None]*tone
        colour[patch] = coat+(.421+.225*roughness[..., None])*cells[..., None]*(1-coat)
        height[patch] = .139*roughness+.384*cells-.263*pores-.633*radius*radius
        rough[patch] = .503-.117*cells+.129*roughness
        bx, by = 786+35*i, 340+39*j
        sl = np.s_[by-19:by+19, bx-17:bx+17]
        colour[sl] = tone*(.701+.134*grain[sl])[..., None]
        height[sl] = .2*grain[sl]
        rough[sl] = .51+.12*grain[sl]
    dy, dx = np.gradient(height)
    normal = np.stack((-dx, -dy, np.ones_like(dx)), axis=-1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    return np.dstack((np.clip(colour, 0, 1), metal)), np.dstack((.5+.5*normal, rough))


def rice():
    mat = bpy.data.materials.new("Lacquer and sugared rice")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    normal = nt.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "UVMap"
    nt.links.new(normal.outputs[0], bsdf.inputs["Normal"])
    for pixels, channel, socket in zip(rice_maps(), ("Metallic", "Roughness"),
                                       (bsdf.inputs["Base Color"], normal.inputs["Color"])):
        image = bpy.data.images.new("Arare "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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


def vessel(mat, low=False):
    rounded = set()
    points, faces, _ = bowl(low, rounded)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Arare", bm, mat, auto_smooth_deg=42, weighted_normal=False)
    for edge in obj.data.edges:
        if edge.vertices[0] in rounded:
            edge.use_edge_sharp = False
    obj.data.update()
    return obj


def build():
    return {"objects": [vessel(rice())]}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv = bowl(low)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    charts = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    for f in mesh.polygons:
        chart = charts[frozenset(f.vertices)]
        for loop, vertex in zip(f.loop_indices, f.vertices):
            for layer in mesh.uv_layers:
                layer.data[loop].uv = chart[vertex]


def layout_lod1_uv0(lod1_objs):
    target = lod1_objs[0]
    reduced = vessel(target.data.materials[0], low=True)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, low=True)
