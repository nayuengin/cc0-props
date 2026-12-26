"""A standing bonbori with an eight-ribbed paper shade and flowering plum."""
from math import cos, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import make_lathe, new_mesh_object

PROP_META = {
    "id": "bonbori-lantern", "category": "hinamatsuri", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "紅梅のぼんぼり", "name_en": "Plum Blossom Bonbori Lantern",
    "tags": ["ひな祭り", "雛祭り", "桃の節句", "雛飾り", "ぼんぼり", "雪洞", "和紙", "梅", "紅梅", "灯り",
             "hinamatsuri", "doll festival", "bonbori", "paper lantern", "plum blossom", "washi"],
    "description_ja": "桃色の張り子に紅梅の枝が伸びる、ひな飾り用のぼんぼりです。高さ24.5cm。黒塗りの台と八本の骨に、金の玉を合わせました。",
    "description_en": "A 24.5 cm Japanese Doll Festival lantern with plum blossoms on pink paper. Eight black ribs run between the lacquer collars below a gold ball finial.",
    "collider_mode": "compound", "studio_backdrop": (.36, .337, .354),
    "closeup_targets": [
        ("Blossoms and raised ribs", (0, -.052, .177), (.016, -.091, .01)),
        ("Upper collar and gold ball", (0, -.005, .229), (.038, -.056, .033)),
        ("Post and shade socket", (0, -.009, .14), (-.028, -.057, -.037)),
        ("Stepped plinth", (0, -.009, .017), (.043, -.072, .024)),
    ],
    "cross_sections": [("Post and collars", "X", 0), ("Paper and eight ribs", "Z", .18)],
}

SIZE = PROP_META["tex_res"]

# Radius in mm, height in mm, atlas ordinate in pixels, angular samples.
# A chart begins on the last ring of the preceding one. The broad seating
# shoulders, post, collars, paper and finial share a continuous closed skin.
BASE = [
    (32.6, 0, 15, 24), (34, 1.1, 21, 24), (33.55, 11.84, 52, 24), (32.5, 13, 57, 24),
    (27, 13, 73, 24), (26.47, 18.9, 91, 24), (24.25, 22.73, 104, 24),
    (21.06, 24.1, 114, 24), (15.82, 24.45, 129, 24), (15.63, 26.07, 134, 24),
    (14.65, 28.1, 142, 12), (6.31, 28.1, 168, 12),
]
POST = [
    (5, 30.75, 26, 12), (5, 62.2, 136, 12), (5.28, 62.58, 138, 12),
    (5.28, 67.42, 155, 12), (5, 67.78, 157, 12), (5, 132.8, 384, 12), (6.25, 134, 390, 12),
]
SOCKET = [(15.35, 134, 242, 16), (16.5, 135.12, 247, 16),
          (16.5, 141.58, 267, 16), (15.82, 142.33, 271, 16)]
SHADE = [
    (27.5, 145.47, 570, 40), (39.9, 151.09, 620, 40), (49.6, 159.44, 669, 40),
    (54.42, 169.22, 711, 40), (56, 180.3, 754, 40), (55.27, 190.34, 793, 40),
    (51.75, 200.48, 834, 40), (45.35, 209.69, 877, 40), (35.49, 216.68, 924, 40),
    (21.46, 221.93, 981, 40), (18.2, 222.9, 995, 16),
]
CROWN = [(20.8, 223.16, 333, 16), (21.56, 223.93, 337, 16),
         (21.56, 231.25, 362, 16), (20.91, 232, 366, 16), (4, 232, 420, 12)]
BALL = [(3.3, 232.75, 254, 12), (3.35, 234.75, 261, 12), (5.02, 236.6, 270, 12),
        (5.5, 239.5, 281, 12), (4.81, 242.1, 290, 12), (2.89, 244.1, 301, 12),
        (1.2, 244.86, 308, 12)]


def ring(radius, samples, low):
    if samples == 40:
        # A narrow raised strip with rolled edges at each panel boundary.
        # The crown of each rib reaches the same circumscribed circle as
        # the centres of the bowed paper panels.
        cross = [(0, 0), (.454, -.86), (.475, 0), (.525, 0), (.546, -.86)]
        if low:
            cross = [(0, 0), (.454, -.86), (.5, 0), (.546, -.86)]
        return [((i+t)/8, radius+delta*radius/56) for i in range(8) for t, delta in cross]
    n = {24: 16, 16: 12, 12: 8}[samples] if low else samples
    return [(i/n, radius) for i in range(n)]


def lantern(low=False):
    points, faces, charts = [], [], []

    def add_ring(row):
        r, z, v, samples = row
        section = []
        for t, reach in ring(r, samples, low):
            section.append((t, len(points)))
            points.append((-reach*sin(t*tau), reach*cos(t*tau), z))
        return section+[(1, section[0][1])]

    def band(a, b, left, right, bottom, top):
        def face(*corners):
            faces.append(tuple(k for (t, k), v in corners))
            charts.append([((left+(right-left)*t)/SIZE, v/SIZE) for (t, k), v in corners])

        if len(a) == len(b):
            for j in range(len(a)-1):
                face((a[j], bottom), (a[j+1], bottom), (b[j+1], top), (b[j], top))
            return
        # Stitch different samplings at the nearest angular midpoint.
        i = j = 0
        while i < len(a)-1 or j < len(b)-1:
            if j == len(b)-1 or (i < len(a)-1 and a[i][0]+a[i+1][0] <= b[j][0]+b[j+1][0]):
                face((a[i], bottom), (a[i+1], bottom), (b[j], top))
                i += 1
            else:
                face((a[i], bottom), (b[j+1], top), (b[j], top))
                j += 1

    start = previous = add_ring(BASE[0])
    for rows, left, right, v in [(BASE[1:], 16, 622, 15), (POST, 656, 764, 15),
                                 (SOCKET, 16, 354, 212), (SHADE, 16, 1008, 525),
                                 (CROWN, 16, 451, 324), (BALL, 490, 611, 250)]:
        for row in rows:
            if low and row[1] in (22.73, 62.2, 67.78, 169.22, 200.48, 244.86):
                continue
            current = add_ring(row)
            band(previous, current, left, right, v, row[2])
            previous, v = current, row[2]
    for edge, z, cy, size in [(start, 0, 125, 95), (previous, 245, 327, 29)]:
        pole = len(points)
        points.append((0, 0, z))
        for (a, i), (b, j) in zip(edge, edge[1:]):
            tri = (i, j, pole)
            coords = [(891-size*sin(t*tau), cy+size*cos(t*tau)*(1 if z else -1)) for t in (a, b)]
            coords.append((891, cy))
            faces.append(tri if z else tri[::-1])
            charts.append([(x/SIZE, y/SIZE) for x, y in (coords if z else coords[::-1])])
    return points, faces, charts


def plum_branches():
    """Paint two distinct sprays on the developed paper, sampled at twice the print resolution."""
    x = (np.arange(2*SIZE, dtype=np.float32)*.5+.25-512)*(352/992)
    v = np.arange(2*(SIZE-508), dtype=np.float32)*.5+508.25
    y = np.interp(v, [525]+[row[2] for row in SHADE],
                  [142.33]+[row[1] for row in SHADE]).astype(np.float32)
    paint = np.zeros((len(y), len(x), 4), np.float32)
    twig = (.111, .026, .014)
    red = (.86, .021, .027)
    cherry = (.605, .005, .019)
    pollen = (1, .78, .26)

    def dab(ax, ay, bx, by, ra, rb, tint):
        # Distance to a tapered stroke. Work only on the small affected patch.
        pad = max(ra, rb)+.4
        i, j = np.searchsorted(x, [min(ax, bx)-pad, max(ax, bx)+pad])
        a, b = np.searchsorted(y, [min(ay, by)-pad, max(ay, by)+pad])
        if i >= j or a >= b:
            return
        u, w = x[None, i:j]-ax, y[a:b, None]-ay
        dx, dy = bx-ax, by-ay
        t = np.clip((u*dx+w*dy)/max(dx*dx+dy*dy, 1e-6), 0, 1)
        distance = np.hypot(u-t*dx, w-t*dy)-ra-(rb-ra)*t
        cover = np.clip(.5-5.7*distance, 0, 1)[..., None]
        patch = paint[a:b, i:j]
        patch += (np.array((*tint, 1), np.float32)-patch)*cover

    def branch(*path):
        for (u, z, r), (w, h, s) in zip(path, path[1:]):
            dab(u, z, w, h, r, s, twig)

    def bud(u, z, angle, r):
        c, s = cos(angle), sin(angle)
        dab(u, z, u+.71*r*c, z+.71*r*s, r*.72, r, cherry)
        dab(u+r*c, z+r*s, u+1.24*r*c, z+1.24*r*s, r*.72, r*.76, red)

    def blossom(u, z, r, angle, light=True):
        for k in range(5):
            c, s = cos(angle+k*tau/5), sin(angle+k*tau/5)
            petal = red if light else cherry
            dab(u+r*.22*c, z+r*.22*s, u+r*.61*c, z+r*.61*s, .27*r, .388*r, petal)
            dab(u, z, u+.395*r*c, z+.395*r*s, .16*r, .115*r, (.51, .007, .011))
        for k in range(7):
            c, s = cos(angle+k*tau/7), sin(angle+k*tau/7)
            px, py = u+.43*r*c, z+.43*r*s
            dab(u, z, px, py, .092, .112, (1, .46, .235))
            dab(px, py, px, py, .071*r, .071*r, pollen)
        dab(u, z, u, z, .119*r, .119*r, pollen)

    branch((-39, 153, 1.19), (-27, 157, 1.04), (-15, 162, .91), (-7, 164.2, .93),
           (7, 169, .77), (18, 173, .69), (29, 180.2, .52), (36, 190, .43), (38, 203.7, .23))
    branch((-7, 164.2, .72), (-17, 170, .57), (-24.5, 172.5, .52), (-30, 182, .4), (-39, 188, .22))
    branch((-17, 170, .45), (-12, 174.6, .31), (-12.5, 179, .2))
    branch((7, 169, .56), (11.5, 177, .38), (16, 178, .2))
    branch((36, 190, .48), (43, 195.6, .38), (50, 196.3, .16))
    branch((37.2, 198.2, .4), (31.2, 201.3, .21))
    for u, z, a, r in [(-39, 188, 2.4, 1.6), (-12.5, 179, 2, 1.38), (16, 178, .43, 1.44),
                       (31.2, 201.3, 2.58, 1.93), (38, 203.7, 1.66, 1.45), (50, 196.3, .49, 1.35)]:
        bud(u, z, a, r)
    blossom(-27, 176, 5.36, 1.46, False)
    blossom(-32, 181.8, 4.7, 1.13)
    blossom(6.8, 169.7, 7.36, .24)
    blossom(34, 187, 6.31, .53)

    # Repeating the same rear spray across the two ends of the chart
    # keeps all branches continuous where the paper closes at the back.
    for c in (-176, 176):
        branch((c+34, 155, .95), (c+19, 162, .91), (c+15, 167, .68), (c+4, 170, .61),
               (c-8, 172, .63), (c-26, 178, .42), (c-38, 188, .19))
        branch((c+15, 167, .53), (c+12, 179, .42), (c+6, 186, .19))
        branch((c-8, 172, .42), (c-13, 181, .29), (c-11, 187, .21))
        bud(c-38, 188, 2.31, 1.84)
        bud(c+6, 186, 2.24, 1.68)
        bud(c-11, 187, 1, 1.27)
        blossom(c-31, 181.2, 5.86, 1.25)
        blossom(c+13, 166.7, 6.52, 1.93, False)
        blossom(c+5, 170.2, 4.86, .55)
    return paint.reshape(len(y)//2, 2, SIZE, 2, 4).mean(axis=(1, 3))


def lantern_maps():
    y, x = np.mgrid[:SIZE, :SIZE].astype(np.float32)+.5
    rng = np.random.default_rng(1751)
    grain = rng.random(y.shape, dtype=np.float32)-.5
    base = np.array((.009, .0077, .008), np.float32)
    brass = np.array((.996, .531, .083), np.float32)
    gold = (((x > 641) & (x < 776) & (y > 137) & (y < 156)) |
            ((x < 633) & (y > 65) & (y < 72)) |
            ((x > 475) & (x < 630) & (y > 248) & (y < 320)) |
            ((x > 785) & (y > 272) & (y < 398))).astype(np.float32)
    colour = base+(brass-base)*gold[..., None]
    colour *= (.984+.031*grain)[..., None]
    rough = .22+.06*gold+.026*grain
    metallic = .82*gold
    height = .012*grain+.04*gold

    sheet = np.s_[508:, :]
    u, v = x[sheet], y[sheet]
    theta = tau*(u-16)/992
    fibre = np.zeros_like(u)
    seeds = rng.uniform((0, 0), (992, len(fibre)), (23000, 2))
    direction = rng.normal(0, (4.6, 1.2), seeds.shape)
    tint = rng.uniform(-.07, .08, len(seeds))
    for t in np.linspace(-1, 1, 12):
        dx, dy = np.rint(seeds+t*direction).astype(int).T
        np.add.at(fibre, (dy % len(fibre), 16+dx % 992), tint*(1-.73*abs(t)))
    fibre[:, :16] = fibre[:, 992:1008]
    fibre[:, 1008:] = fibre[:, 16:32]
    phase = (v+.43*np.sin(3*theta+.112*v)+.22*np.cos(6*theta-.041*v))*tau/13.8
    fold = (.5+.5*np.cos(phase))**4
    pink = np.clip(.46*(np.cos((v-757)/82.6)+1)+.065*np.cos(8*theta)+fibre-.24*fold, 0, 1)
    paper = np.array((.88, .348, .413), np.float32)+pink[..., None]*np.array((.114, .337, .259), np.float32)
    art = plum_branches()
    paper = art[..., :3]+paper*(1-art[..., 3:])
    # Crests on the eight real raised strips coincide with the black lacquer.
    distance = abs((u-16) % 124-62)
    ribs = np.clip(4.45-distance, 0, 1)
    paper *= (1-.18*np.exp(-.69*abs(distance-4.1))+.064*grain[sheet])[..., None]
    colour[sheet] = np.clip(paper+(base-paper)*ribs[..., None], 0, 1)
    rough[sheet] = .72+.07*grain[sheet]-.07*art[..., 3]-.48*ribs
    height[sheet] += (.235*fold+.296*fibre+.046*grain[sheet])*(1-ribs)
    dy, dx = np.gradient(height)
    normal = np.stack((-dx, -dy, np.ones_like(dx)), axis=-1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    return np.dstack((colour, metallic)), np.dstack((.5+.5*normal, rough))


def washi():
    mat = bpy.data.materials.new("Plum paper, black lacquer and brass")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    normal = nt.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "UVMap"
    nt.links.new(normal.outputs[0], bsdf.inputs["Normal"])
    for pixels, channel, socket in zip(lantern_maps(), ("Metallic", "Roughness"),
                                       (bsdf.inputs["Base Color"], normal.inputs["Color"])):
        image = bpy.data.images.new("Bonbori "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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


def bonbori(mat, low=False):
    points, faces, _ = lantern(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    return new_mesh_object("Bonbori", bm, mat, auto_smooth_deg=49, weighted_normal=False)


def build():
    return {"objects": [bonbori(washi())]}


def build_colliders(col):
    # Leave the space around the slender post accessible below the shade.
    parts = [(7, [(34.4, 0), (24.7, 28.1)]),
             (6, [(5.35, 28.1), (5.35, 134)]),
             (7, [(17.1, 134), (55.8, 165), (56.1, 198), (6.1, 245)])]
    bodies = []
    for i, (sides, profile) in enumerate(parts, 1):
        body = make_lathe(f"UCX_bonbori-lantern_{i:02d}", [(r*.001, h*.001) for r, h in profile],
                          sides, close_bottom=True, close_top=True, col=col)
        body.modifiers.clear()
        bodies.append(body)
    return bodies


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv = lantern(low)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    charts = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    for f in mesh.polygons:
        chart = charts[frozenset(f.vertices)]
        for loop, vertex in zip(f.loop_indices, f.vertices):
            for layer in mesh.uv_layers:
                layer.data[loop].uv = chart[vertex]


def layout_lod1_uv0(lod1_objs):
    target = lod1_objs[0]
    reduced = bonbori(target.data.materials[0], low=True)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, low=True)
