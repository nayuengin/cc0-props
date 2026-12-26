"""Two sealed washi packets with a lapped seam and a triangular gusset at each end."""
from math import cos, pi, sin

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object

PROP_META = {
    "id": "fortune-bean-packets", "category": "setsubun", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "梅柄の福豆の三角袋", "name_en": "Plum Blossom Setsubun Bean Packets",
    "tags": ["節分", "福豆", "豆まき", "炒り豆", "三角袋", "和紙", "梅", "和柄", "二月", "お菓子",
             "setsubun", "fukumame", "bean throwing", "paper packets", "washi", "plum blossom", "japanese"],
    "description_ja": "節分の福豆を包む、黄色と桃色の三角袋です。梅の花を散らした和紙を折り、側面の中央で重ねて綴じました。高さは一袋5.5cmです。",
    "description_en": "Two 5.5 cm packets for roasted soybeans at Setsubun. Plum blossoms dot the yellow and pink washi paper. Folded flaps meet in a raised seam at each end.",
    "collider_mode": "compound", "ao_samples": 512, "studio_backdrop": (.288, .270, .246),
    "closeup_targets": [
        ("Lower folds at ground", (.042, -.017, .0022), (.032, -.060, .015)),
        ("Plum print on washi", (-.026, -.013, .018), (.004, -.082, .028)),
        ("Overlapping gusset", (.044, 0, .0184), (.066, -.004, .029)),
        ("Sealed point", (-.027, -.002, .051), (-.033, -.037, .016)),
    ],
    "cross_sections": [("Fold and seal", "Y", .0004), ("Paper profile", "X", -.027)],
}
SIZE = PROP_META["tex_res"]
CENTRES = (-27, 27)
PANEL_U = (146, 395, 648, 897)
PANEL_V = (18, 356)


def meridian(t, low):
    # Across the tapered face a straight diagonal fold changes height nonlinearly.
    slope = .318*abs(t)
    fold = (19.15-55*slope)/(1-slope)
    # (height, relief at the turn-under, fraction of the raised vertical overlap)
    levels = [(0, 0, 0), (.29, 0, 0), (1, 0, 0), (.5*(1+fold), 0, 0),
              (fold-.49, -.035, 0), (fold-.18, -.13, 0), (fold+.08, .23, .74),
              (fold+.33, .27, 1), (fold+.76, .14, 1)]
    z0 = levels[-1][0]
    levels.extend((z0+t*(53.75-z0), 0, 1) for t in (.17, .38, .6, .80, .94, 1))
    if low:
        levels = [levels[i] for i in (0, 1, 2, 4, 5, 6, 8, 10, 12, 14)]
    return levels


def fold_point(panel, t, z, turn, seam):
    scale = (55-max(z, 1))/54
    bevel = .89 if z == 0 else .28 if z < 1 else 0
    w, d = 26*scale-bevel, 19*scale-bevel
    corner = 1.30*scale
    volume = max(0, sin(pi*(z-1)/54))
    if t == -1:
        # A narrow bevel belongs half to each of the two adjacent faces.
        x, y = -w+.293*corner, -d+.293*corner
        if panel % 2:
            x = -x
    elif panel % 2:
        s = t/.932
        y = (d-corner)*s
        lip = -.22 if t == 0 else .15 if t == .055 else 0
        relief = turn*(1-s**6) + lip*seam*min(1, 3*scale)
        x = w + .24*volume*(1-s*s) + relief
    else:
        s = t/.945
        x, y = (w-corner)*s, -d-.38*volume*(1-s*s)
    # The pressed tip rounds off over the last 1.25 mm of the packet.
    z += .78*max(0, z-52)/1.75
    return (-x, -y, z) if panel >= 2 else (x, y, z)


def geometry(low=False):
    front = [-1, -.945, 0, .945] if low else [-1, -.945, -.60, 0, .60, .945]
    side = [-1, -.932, -.61, -.055, 0, .055, .61, .932]
    if not low:
        side = sorted(side+[-.825, .825])
    walk = [(k, t) for k, ts in enumerate((front, side, front, side)) for t in ts]
    xyz, faces, charts = [], [], []
    for packet, cx in enumerate(CENTRES):
        rows = []
        for k, t in walk:
            row = []
            for z, turn, seam in meridian(t, low):
                x, y, z = fold_point(k, t, z, turn, seam)
                row.append(len(xyz))
                xyz.append((cx+x, y, z))
            rows.append(row)
        foot = len(xyz)
        xyz.extend(((cx, 0, 0), (cx, 0, 55)))
        for index, (panel, t) in enumerate(walk):
            j = (index+1) % len(walk)
            a, b = rows[index], rows[j]
            t1 = walk[j][1] if walk[j][0] == panel else 1

            def uv(vertex, s):
                z = xyz[vertex][2]
                width = 99 if panel % 2 else 129
                return PANEL_U[panel] + s*width*(1-z/56), PANEL_V[packet]+5.66*z

            for n in range(len(a)-1):
                faces.append((a[n], b[n], b[n+1], a[n+1]))
                charts.append((uv(a[n], t), uv(b[n], t1), uv(b[n+1], t1), uv(a[n+1], t)))
            faces.append((a[-1], b[-1], foot+1))
            charts.append((uv(a[-1], t), uv(b[-1], t1), uv(foot+1, 0)))
            bottom = (foot, b[0], a[0])
            faces.append(bottom)
            charts.append([(256+512*packet+8*(xyz[i][0]-cx), 846-8*xyz[i][1]) for i in bottom])
    return xyz, faces, charts


def hulls():
    for cx in CENTRES:
        yield [(cx+sx*w, sy*d, z) for w, d, z in [(25.11, 18.11, 0), (26, 19, 1), (9, 6.6, 37)]
               for sx in (-1, 1) for sy in (-1, 1)] + [(cx, 0, 55)]


def blossom(rgb, layer, x, y, radius, rotation, dark, pigment):
    area = np.s_[y-radius-2:y+radius+2, x-radius-2:x+radius+2]
    v, u = np.mgrid[area].astype(np.float32)+.5
    u -= x
    v -= y
    ivory = (.994, .927, .743)
    dye = pigment if dark else ivory
    centre = ivory if dark else pigment
    ink = rgb[area]

    def daub(distance, colour):
        alpha = np.clip(.5-distance, 0, 1)
        ink[:] += alpha[..., None]*(colour-ink)
        layer[area] = np.maximum(layer[area], alpha)

    radial = np.hypot(u, v)
    petals = radial-.45*radius
    for k in range(5):
        a = rotation+k*2*pi/5
        length = radius*(.535+.016*cos(a*3))
        petals = np.minimum(petals, np.hypot(u-length*cos(a), v-length*sin(a))-.449*radius)
    daub(petals, dye)
    for k in range(9):
        a = rotation + k*2*pi/9
        length = radius*(.401+.047*cos(3*a))
        dx, dy = cos(a), sin(a)
        p = np.clip(u*dx+v*dy, 0, length)
        daub(np.hypot(u-p*dx, v-p*dy)-.023*radius, centre)
        daub(np.hypot(u-length*dx, v-length*dy)-.065*radius, centre)
    daub(radial-.208*radius, centre)
    daub(radial-.112*radius, dye)


def painting():
    y, x = np.mgrid[:SIZE, :SIZE].astype(np.float32)+.5
    rng = np.random.default_rng(703)
    pink = ((y > 342) & (y < 682)) | ((y >= 682) & (x >= 512))
    rgb = np.where(pink[..., None], (.931, .318, .228), (.945, .639, .124)).astype(np.float32)

    # A pale repeating plum watermark lies behind the opaque two-colour print.
    u = (x+.181*y + 32*np.floor(y/62)) % 64 - 32
    v = y % 62 - 31
    a = np.arctan2(v, u)
    r = np.hypot(u, v)
    d = r-21-4*np.cos(5*a)
    underprint = .072*np.clip(1-d, 0, 1) + .119*np.clip(1.29-abs(d+4), 0, 1)
    underprint += .095*np.clip(1.43-abs(r-8.7), 0, 1)
    rgb += underprint[..., None]*(1-rgb)
    stamps = (
        ((16, 170, 30, 0), (-51, 96, 27, 0), (12, 66, 35, 1), (65, 109, 20, 1)),
        ((-32, 139, 18, 0), (42, 110, 16, 1)),
        ((-20, 180, 22, 0), (38, 116, 29, 0), (-24, 62, 34, 1)),
        ((39, 124, 21, 0), (-29, 157, 15, 1)),
        ((-10, 177, 31, 1), (35, 103, 33, 0), (-37, 63, 28, 1)),
        ((-31, 128, 20, 0), (27, 168, 15, 1)),
        ((27, 153, 26, 0), (-41, 104, 28, 1), (8, 54, 25, 1)),
        ((-26, 158, 16, 1), (38, 120, 22, 0)),
    )
    layer = np.zeros_like(x)
    for i, panel in enumerate(stamps):
        dye = (.534, .174, .005) if i < 4 else (.609, .046, .019)
        for dx, dy, radius, dark in panel:
            blossom(rgb, layer, PANEL_U[i % 4]+dx, PANEL_V[i//4]+dy, radius, rng.uniform(0, 2*pi), dark, dye)

    # Short, directionally varied fibres break up both the paper and the ink.
    grain = rng.random(x.shape, dtype=np.float32)-.5
    fibres = sum(np.roll(grain, (i, j), (0, 1)) for i, j in
                 [(1, -4), (1, -3), (0, -2), (0, -1), (0, 0), (-1, 2), (-1, 3), (-1, 4)])
    fibres += sum(np.roll(grain, (i, i//2), (0, 1)) for i in range(-3, 4))
    rgb *= 1 + (.036*fibres+.064*grain)[..., None]
    rough = .751+.061*grain+.018*fibres-.101*layer
    dv, du = np.gradient(.019*fibres+.042*grain+.016*layer)
    return np.dstack((rgb.clip(0, 1), np.zeros_like(x))), np.dstack((.5-du, .5-dv, np.ones_like(x), rough))


def material():
    mat = bpy.data.materials.new("Plum print on washi")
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
        image = bpy.data.images.new("Folded packets " + channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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
    return new_mesh_object("Folded packets", bm, mat, auto_smooth_deg=28, weighted_normal=False)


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
        if all(abs(mesh.vertices[i].co.z) < 1e-7 for i in face.vertices):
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
