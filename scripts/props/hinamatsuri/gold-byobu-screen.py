"""A six-leaf miniature screen with brass knuckles and a continuous peach bough."""
from math import cos, hypot, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object

PROP_META = {
    "id": "gold-byobu-screen", "category": "hinamatsuri", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "桃の花の六曲金屏風", "name_en": "Six-panel Gold Byobu Screen",
    "tags": ["ひな祭り", "雛祭り", "雛飾り", "金屏風", "屏風", "桃の花", "六曲", "和室",
             "hinamatsuri", "hina dolls", "byobu", "folding screen", "gold leaf", "peach blossoms"],
    "description_ja": "雛飾りに添える高さ21cmの六曲屏風です。黒い縁と真鍮の蝶番で金地を囲み、六面にわたる桃の枝に薄紅の花を咲かせました。",
    "description_en": "A 21 cm tall folding screen for a Hina doll display. A flowering peach branch crosses six recessed gold panels set in black frames with brass hinges.",
    "collider_mode": "grounded_convex", "studio_backdrop": (.36, .337, .295),
    "closeup_targets": [
        ("Blossom", (.049, -.002, .12), (.031, -.092, .025)),
        ("Upper knuckle", (-.175, -.012, .171), (.022, -.054, .011)),
        ("Reverse fold", (.087, .012, .039), (-.025, .057, -.014)),
        ("Bottom rails", (.228, 0, .005), (.028, -.054, -.019)),
    ],
    "cross_sections": [("Through lower hinges", "Z", .039), ("Panels", "Z", .093)],
}
SIZE = PROP_META["tex_res"]
ANGLE = pi/12
STRIDE = 88*cos(ANGLE)+2.7
SCALE = 1.74


def byobu(low=False):
    points, faces, uv = [], [], []

    def add(p):
        points.append(p)
        return len(points)-1

    def patch(f, coords):
        faces.append(f)
        uv.append([(u/SIZE, v/SIZE) for u, v in coords])

    heights = (0, .61, 28, 50, 160, 182, 209.39, 210)
    openings = []
    for i in range(6):
        c, s = cos(ANGLE), sin(ANGLE)*(-1)**(i+1)
        centre = (i-2.5)*STRIDE
        local = {}

        def point(x, y, z):
            p = add((centre+c*x-s*y, s*x+c*y, z))
            local[p] = x, y, z
            return p

        def panel(f, front=True):
            def coord(p):
                x, _, z = local[p]
                return (97+166*i+SCALE*(x if front else -x),
                        (823 if front else 201)+SCALE*(z-105))
            patch(f, [coord(p) for p in f])

        rows = []
        for z in heights:
            r = .52 if z in (0, 210) else 0
            half = [(43.4-r, -2.5+r), (44-r, -1.91+.76*r), (44-r, -1.25),
                    (44-r, 1.25), (44-r, 1.91-.76*r), (43.4-r, 2.5-r)]
            rows.append([point(x, y, z) for x, y in half+[(-x, -y) for x, y in half]])
        openings.append(rows)
        for top, row in enumerate((rows[0], rows[-1])):
            pole = point(0, 0, 210*top)
            for j in range(12):
                f = (row[j-1], row[j], pole)
                if not top:
                    f = f[::-1]
                patch(f, [(911+1.74*local[k][0], 396+18*i+9*top+(1 if top else -1)*local[k][1])
                          for k in f])

        # Leave two actual passages per fold. The hinge joins the boundary
        # loops of both adjacent frames, with no internal or coplanar faces.
        for j, (a, b) in enumerate(zip(rows, rows[1:])):
            panel((a[5], a[6], b[6], b[5]), False)
            if j in (0, 6):
                panel((a[11], a[0], b[0], b[11]))
            for side in range(2):
                for k in range(5):
                    if j in (2, 4) and k == 2 and (i if side else 5-i):
                        continue
                    n = 6*side+k
                    f = (a[n], a[n+1], b[n+1], b[n])
                    u, v = 389+395*side, 399+i*17
                    h, t = [u-1.75*z for z in heights[j:j+2]]
                    p, q = [v+x for x in (0, 1.8, 3.25, 8.25, 9.7, 11.5)[k:k+2]]
                    patch(f, [(h, p), (h, q), (t, q), (t, p)])

        # Return the frame into the gold field; the back stays plain.
        edge = [(row[11], row[0]) for row in rows[1:-1]]
        for x, y in ([(39.16, -2.03)] if low else [(39.62, -2.5), (39.16, -2.03)]):
            inside = [(point(-x, y, z), point(x, y, z)) for z in (44-x, 28, 50, 160, 182, 166+x)]
            panel((*edge[0], *inside[0][::-1]))
            panel((*inside[-1], *edge[-1][::-1]))
            for j in range(5):
                panel((edge[j][0], inside[j][0], inside[j+1][0], edge[j+1][0]))
                panel((inside[j][1], edge[j][1], edge[j+1][1], inside[j+1][1]))
            edge = inside
        for a, b in zip(edge, edge[1:]):
            panel((*a, *b[::-1]))

    for i in range(5):
        # Each outer barrel turns away from the adjacent fold. The narrower
        # rear web ends inside the opening even at the narrowest corner.
        sx, sy = (i-2)*STRIDE, (-1)**(i+1)*44*sin(ANGLE)
        for joint, j in enumerate((2, 4)):
            rims = []
            u = 19+99*(i*2+joint)
            for end in range(2):
                z = heights[j+end]
                left, right = openings[i][j+end], openings[i+1][j+end]
                rim = []
                for direction in (-1, 1):
                    outer = sy*direction > 0
                    rim.append(left[2] if direction < 0 else right[8])
                    n = (4 if low else 7) if outer else (2 if low else 4)
                    for t in np.linspace(0, pi, n):
                        x = direction*(1.18 if outer else .614)*cos(t)
                        y = direction*((2.03+1.18*sin(t)) if outer else (1.46+.614*sin(t)))
                        rim.append(add((sx+x, sy+y, z)))
                    rim.append(right[9] if direction < 0 else left[3])
                pole = add((sx, sy, z))
                for k in range(len(rim)):
                    f = (rim[k-1], rim[k], pole)
                    if not end:
                        f = f[::-1]
                    patch(f, [(u+24+36*end+5*(points[p][0]-sx),
                               528+(5 if end else -5)*(points[p][1]-sy)) for p in f])
                rims.append(rim)
            a, b = rims
            length = [0]
            for k, p in enumerate(a):
                q = a[(k+1) % len(a)]
                length.append(length[-1]+hypot(points[p][0]-points[q][0], points[p][1]-points[q][1]))
            for k in range(len(a)):
                p = (k+1) % len(a)
                if a[k] in (openings[i][j][3], openings[i+1][j][9]):
                    continue
                h, t = [u+84*x/length[-1] for x in length[k:k+2]]
                patch((a[k], a[p], b[p], b[k]), [(h, 554), (t, 554), (t, 620), (h, 620)])
    return points, faces, uv


def peaches():
    """An ink-and-colour painting in one coordinate system across all six leaves."""
    x = (np.arange(2048, dtype=np.float32)*.5+.25-14)*(88/166)
    y = (np.arange(800, dtype=np.float32)*.5+.25-199)/SCALE+105
    paint = np.zeros((800, 2048, 4), np.float32)
    rng = np.random.default_rng(1755)
    umber, bark = (.058, .018, .011), (.156, .063, .027)
    wine, pink = (.331, .021, .033), (.82, .122, .144)
    pollen = (.991, .702, .246)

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

    def branch(*path):
        brush(umber, *path)
        brush(bark, *((a, b+.12*r, r*.775) for a, b, r in path))
        if path[0][2] > 2:
            brush((.299, .142, .055), *((a, b+.53*r, r*.12) for a, b, r in path))

    branch((0, 29, 7.53), (27, 43, 6.1), (49, 64, 5.71), (66, 68, 5.32),
           (88, 66.3, 4.9), (107, 58.7, 4.8), (128, 56, 4.27), (150, 51, 4.42),
           (173, 56, 4.66), (205, 78, 4.31), (229, 81, 4), (251, 91, 3.83),
           (297, 101, 3.06), (316, 106, 2.92), (349, 103, 3.14), (364, 105, 2.78),
           (386, 116, 2.33), (412, 120, 2.04), (427, 128, 2), (449, 128, 1.82),
           (465, 135, 1.64), (488, 141, 1.33), (501, 155, 1.1), (517, 171, .57))
    branch((58, 67, 3.2), (51, 82, 2.72), (33, 90, 1.75), (27, 101, .93), (15, 106, .45))
    branch((102, 61, 3.3), (107, 88, 2.75), (122, 107, 1.87), (125, 128, 1.55), (116, 146, .51))
    branch((121, 107, 1.6), (147, 120, 1.12), (160, 134, .39))
    branch((134, 56, 2.26), (143, 77, 1.58), (154, 93, 1.04), (157, 107, .39))
    branch((144, 52, 1.86), (164, 33, 1.25), (191, 26, .31))
    branch((208, 78, 2.4), (204, 98, 1.89), (192, 115, .54))
    branch((240, 86, 2.17), (242, 70, 1.58), (262, 63, 1.1), (284, 46, .49))
    branch((293, 99, 2.75), (308, 118, 2.01), (321, 147, 1.47), (313, 163, .9), (300, 172, .34))
    branch((321, 148, 1.31), (338, 157, .95), (361, 173, .51))
    branch((349, 103, 1.95), (363, 86, 1.53), (379, 77, 1.02), (404, 64, .46))
    branch((390, 117, 2.31), (393, 132, 1.65), (381, 155, 1.14), (397, 171, .36))
    branch((421, 126, 1.57), (436, 106, 1.28), (466, 97, .47))
    branch((468, 136, 1.35), (472, 154, .91), (464, 171, .31))
    branch((489, 142, 1.19), (500, 135, .97), (520, 133, .32))

    def bud(a, b, t, length):
        c, s = cos(t), sin(t)
        xx, yy = a+c*length, b+s*length
        branch((a, b, .9), (xx, yy, .48))
        brush(wine, (xx, yy, 2.3), (xx+3.92*c, yy+3.92*s, 2.7))
        brush(pink, (xx+1.2*c, yy+1.2*s, 1.79), (xx+5*c, yy+5*s, 1.67))
        dot((.967, .457, .35), xx+4.84*c-.61, yy+4.84*s+.21, .91)

    for a, b, t in [(25, 99, 1.94), (32, 91, -2.99), (111, 92, 2.61), (119, 143, 1.59),
                    (144, 118, 1.11), (152, 90, .36), (164, 33, -.99), (192, 114, 1.22),
                    (226, 81, .71), (250, 66, -1.93), (275, 53, .14), (300, 107, 1.96),
                    (316, 156, 1.49), (335, 155, 1.07), (360, 107, 1.42), (380, 78, -.48),
                    (380, 154, 1.74), (409, 119, -.87), (441, 105, -1.48), (462, 98, -.15),
                    (490, 143, 1.32), (504, 158, .84), (502, 135, -.84)]:
        bud(a, b, t, rng.uniform(5, 13))
    for a, b, size in [(51, 86, 11), (75, 76, 8), (101, 72, 9), (116, 107, 15.3),
                       (138, 115, 8.2), (145, 75, 13), (150, 40, 6), (198, 93, 15.8),
                       (220, 86, 11), (240, 69, 8), (279, 104, 10.8), (304, 129, 15.2),
                       (328, 149, 8.5), (324, 103, 7.9), (370, 88, 10.4), (389, 136, 15.8),
                       (415, 123, 10.6), (450, 125, 13.1), (477, 149, 11.8), (492, 138, 7)]:
        angle = rng.uniform(0, tau)
        light = rng.uniform(.14, .83)
        for k in range(5):
            t = angle+k*tau/5+rng.uniform(-.102, .102)
            c, s = cos(t), sin(t)
            r = size*rng.uniform(.918, 1.103)
            hue = light+rng.uniform(-.082, .09)
            tint = (.973, .188+.609*hue, .193+.452*hue)
            brush((.565, .052, .031), (a, b, r*.203), (a+.595*r*c, b+.595*r*s, r*.382))
            brush(tint, (a, b, r*.186), (a+.61*r*c, b+.61*r*s, r*.345))
            brush((.808, .096, .098), (a, b, r*.111), (a+.581*r*c, b+.581*r*s, r*.018))
            brush((1, .765, .647), (a+.53*r*c-.236*r*s, b+.53*r*s+.236*r*c, .15),
                  (a+.73*r*c-.21*r*s, b+.73*r*s+.21*r*c, .53))
        dot(wine, a, b, .184*size)
        for k in range(8):
            t = angle+k*pi/4
            r = size*rng.uniform(.27, .43)
            xx, yy = a+r*cos(t), b+r*sin(t)
            brush(pollen, (a, b, .16), (xx, yy, .26))
            dot(pollen, xx, yy, .795)
    return paint.reshape(400, 2, 1024, 2, 4).mean(axis=(1, 3))


def gilded_maps():
    v, u = np.mgrid[:SIZE, :SIZE].astype(np.float32)+.5
    grain = np.random.default_rng(717).random(v.shape, dtype=np.float32)-.5
    metal = np.zeros_like(v)
    colour = (1+.15*grain[..., None])*np.array((.013, .009, .008), np.float32)
    rough = .271+.023*grain
    height = .016*grain
    # Woven black paper inside the back rails.
    x = ((u-14) % 166)-83
    reverse = (abs(x) < 68.9) & (abs(v-201) < 175)
    weave = np.sin(2.84*v+.03*u)*np.sin(2.71*u+.1*v)
    colour[reverse] = np.array((.021, .018, .021), np.float32)*(1+.46*grain[reverse, None]+.16*weave[reverse, None])
    rough[reverse] = .663+.089*grain[reverse]
    height[reverse] = .082*weave[reverse]+.056*grain[reverse]
    # Scribed rings divide the brass knuckles.
    hinge = (v > 504) & (v < 630)
    score = np.minimum(abs(v-573), abs(v-601))
    line = np.clip(1.4-score*.95, 0, 1)
    colour[hinge] = (1-.75*line[hinge, None]+.052*grain[hinge, None])*np.array((.913, .519, .134), np.float32)
    rough[hinge] = .263+.056*grain[hinge]
    metal[hinge] = .82-.24*line[hinge]
    height[hinge] -= .455*line[hinge]
    # Slight overlaps between sheets of beaten leaf catch the light under
    # the gouache. The gold ends at the inner bevel on every panel.
    sl = np.s_[624:, :]
    art = peaches()
    a, b, g = u[sl], v[sl], grain[sl]
    fx, fy = a+.24*np.sin(.23*b)+g*.66, b+.22*np.sin(.11*a)+g*.66
    sheets = np.sin(111*np.floor(fx/73.6)+97*np.floor(fy/75.3))
    border = np.clip(1-np.minimum(fx % 73.6, fy % 75.3)*.58, 0, 1)
    fold = np.sin(.176*a+.073*b)*np.sin(.089*b+.12*g)+.66*np.sin(.47*a+.51*b)
    factor = .928+.033*sheets+.096*g+.023*fold-.07*border
    gold = np.minimum(1, factor[..., None]*np.array((.989, .587, .113), np.float32))
    field = (abs(x[sl]) < 68.71) & (abs(b-823) < 175.07)
    pigment = art[..., 3]
    colour[sl][field] = (art[..., :3]+gold*(1-pigment[..., None]))[field]
    height[sl][field] = (.081*border+.022*fold+.083*g+.135*pigment)[field]
    rough[sl][field] = (.337+.092*g+.029*sheets+.201*pigment)[field]
    metal[sl][field] = (.586*(1-pigment))[field]
    dy, dx = np.gradient(height)
    normal = np.stack((-dx, -dy, np.ones_like(dx)), axis=-1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    return np.dstack((colour, metal)), np.dstack((.5+.5*normal, rough))


def gilded():
    mat = bpy.data.materials.new("Gold leaf, lacquer and peach blossoms")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    normal = nt.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "UVMap"
    nt.links.new(normal.outputs[0], bsdf.inputs["Normal"])
    for pixels, channel, socket in zip(gilded_maps(), ("Metallic", "Roughness"),
                                       (bsdf.inputs["Base Color"], normal.inputs["Color"])):
        image = bpy.data.images.new("Byobu "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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


def leaves(mat, low=False):
    points, faces, _ = byobu(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Byobu", bm, mat, auto_smooth_deg=40)
    apply_all_modifiers(obj)
    return obj


def build():
    return {"objects": [leaves(gilded())]}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv = byobu(low)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    charts = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    for f in mesh.polygons:
        chart = charts[frozenset(f.vertices)]
        for loop, vertex in zip(f.loop_indices, f.vertices):
            for layer in mesh.uv_layers:
                layer.data[loop].uv = chart[vertex]


def layout_lod1_uv0(lod1_objs):
    target = lod1_objs[0]
    reduced = leaves(target.data.materials[0], low=True)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, low=True)
