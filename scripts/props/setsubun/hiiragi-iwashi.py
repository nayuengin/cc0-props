"""A sprig of thorny holly with a grilled sardine head. Front -Y. Dimensions in mm."""
from math import cos, pi, radians, sin

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object

PROP_META = {
    "id": "hiiragi-iwashi", "category": "setsubun", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "柊鰯", "name_en": "Hiiragi Iwashi Door Charm",
    "tags": ["節分", "柊鰯", "ひいらぎいわし", "柊", "鰯", "焼き鰯", "魔除け", "厄除け", "玄関飾り",
             "setsubun", "hiiragi iwashi", "holly", "grilled sardine", "charm", "door decoration"],
    "description_ja": "焼いた鰯の頭を柊の枝に挿し、根元を藁でくくった節分の魔除けです。高さ24.6cmで、戸口などに固定して飾ります。とげのある葉が左右に3枚ずつ広がり、鰯の口先が斜め上を向いています。",
    "description_en": "A Setsubun doorway charm with a grilled sardine head on a sprig of holly. Three pairs of prickly leaves fan out above a straw binding. Mount it to a doorpost. Height 24.6 cm.",
    "collider_mode": "compound", "wall_mounted": True, "ao_samples": 768,
    "closeup_targets": [
        ("Right cheek", (.022, -.007, .199), (.122, -.047, .019)),
        ("Left cheek", (-.02, -.007, .199), (-.116, -.052, .022)),
        ("Jaw", (.001, -.023, .228), (.086, -.059, .047)),
        ("Sprig", (.015, .019, .137), (.087, .125, -.015)),
        ("Straw binding", (0, .013, .045), (-.04, -.101, -.035)),
    ],
    "cross_sections": [("Skewer", "X", 0), ("Leaves", "X", .04), ("Tie", "Z", .047)],
}
SIZE = PROP_META["tex_res"]
# Axial height, depth offset, lateral and sagittal radii. A second set of
# rings forms the lower jaw, with a visible opening above its root.
CROWN = [(0, -3, 20, 15), (4, -1, 25, 18), (15, 0, 29.5, 21.5),
         (29, 0, 29.5, 21.5), (45, 1.5, 25.2, 18.8), (58, 3.5, 20.5, 14.5),
         (68, 5.4, 16.5, 9.85), (80, 6.5, 10.5, 6.2), (88, 7.3, 6.6, 3.5), (90.05, 7.35, 3.2, 1.8)]
JAW = [(56, -8.5, 11.1, 2.9), (62, -9.15, 12.6, 3.25), (74, -11, 7.2, 2.9), (79, -12.6, 3, 1.6)]
LEAVES = [(13, 1, 66, 88, 17, 20), (13, 6, 105, 113, 21, 24), (16, 13, 141, 115, 54, 23)]
PITCH = radians(26)
Z0 = 246-91.45*cos(PITCH)-7.35*sin(PITCH)


def fish(x, q, h):
    return x, q*cos(PITCH)-h*sin(PITCH), Z0+h*cos(PITCH)+q*sin(PITCH)


def blade(level, s, t, side, back):
    x, y, z, length, a, _ = LEAVES[level]
    b = radians(a+1.5*s)
    mid = (8-1.3*level)*sin(t*pi)
    barb = t in (.19, .36, .536, .714, .869)
    along = t*length+(.036*length if barb else .0)*abs(side)/23
    side *= 1+.062*sin(18*t+level+s)*(1 if side > 0 else -1)*sin(t*pi)
    x += along*cos(b)-(mid+side)*sin(b)
    z += along*sin(b)+(mid+side)*cos(b)
    y += (-7, -.4, .38)[level]*t+abs(side)*.183+s*.082*side+back*1.25
    return s*x, y, z


def geometry(low=False):
    xyz, faces, charts, planar = [], [], [], []

    def vert(p):
        xyz.append(p)
        return len(xyz)-1

    def face(f, uv, flat=False):
        faces.append(f)
        charts.append(uv)
        planar.append(flat)

    def bridge(a, b, u, v, flat=False):
        for i in range(len(a)):
            j = (i+1) % len(a)
            face([a[i], a[j], b[j], b[i]], [u[i], u[i+1], v[i+1], v[i]], flat)

    def cap(row, uv, flat=True):
        for j in range(1, len(row)-1):
            face([row[0], row[j], row[j+1]], [uv[0], uv[j], uv[j+1]], flat)

    def disk(row, cx, cy, r):
        cap(row, [(cx+r*cos(i*2*pi/len(row)), cy+r*sin(i*2*pi/len(row))) for i in range(len(row))])

    # Both broad faces retain a folded central vein. The side walls share
    # the front chart, with two small extensions across the cut ends.
    margin = [(0, .09), (.106, .37), (.19, .69), (.26, .432), (.36, .984), (.44, .644),
              (.536, 1), (.625, .623), (.714, .915), (.785, .405), (.869, .67), (.93, .177), (1, .024)]
    for level in range(3):
        for s in (-1, 1):
            last = None
            for t, w in margin:
                if low and t == .106:
                    continue
                r = w*LEAVES[level][-1]
                row = [vert(blade(level, s, t, k*r, back)) for back in (0, 1) for k in (-1, 0, 1)]
                x = (21 if s < 0 else 333)+274*t
                front = 58+level*202
                u = [(x, front+k*35*w) for k in (-1, 0, 1)]
                v = [(x, front+92+k*35*w) for k in (-1, 0, 1)]
                wings = [(x, front+k*(35*w+4)) for k in (-1, 1)]
                if last:
                    for j in (0, 1):
                        for k, a, b in ((0, prev_u, u), (3, prev_v, v)):
                            i = j+k
                            face([last[i], row[i], row[i+1], last[i+1]], [a[j], b[j], b[j+1], a[j+1]])
                        i = j*2
                        face([last[i], row[i], row[i+3], last[i+3]], [prev_u[i], u[i], wings[j], prev_w[j]], True)
                if t in (0, 1):
                    end = [(x+(4 if t else -4), y) for _, y in u]
                    for i in (0, 1):
                        face([row[i], row[i+1], row[i+4], row[i+3]], [u[i], u[i+1], end[i+1], end[i]], True)
                last, prev_u, prev_v, prev_w = row, u, v, wings

    for profile, n, left, y0, span, y1, caps in (
        (CROWN, 12 if low else 16, 16, 638, 606, 947, ((96, 983, 21), (208, 983, 11))),
        (JAW, 8 if low else 12, 659, 696, 346, 848, ((696, 894, 18), (810, 894, 11))),
    ):
        prev = None
        for h, q, rx, ry in profile:
            if low and h == 29:
                continue
            row = [vert(fish(rx*sin(p)-(.043*(h-56) if profile is JAW else 0), q-ry*cos(p), h)) for p in (2*pi*i/n-pi for i in range(n))]
            y = y0+(y1-y0)*(h-profile[0][0])/(profile[-1][0]-profile[0][0])
            uv = [(left+span*i/n, y) for i in range(n+1)]
            if prev:
                bridge(prev, row, prev_uv, uv)
            else:
                disk(row, *caps[0])
            prev, prev_uv = row, uv
        # Roll each lip over a shallow dome with its own continuous end chart.
        cx, cy, radius = caps[1]
        tip = vert(fish(0, 7.35, 91.45) if profile is CROWN else fish(-1.04, -12.6, 80.25))
        ring = [(cx+radius*cos(2*pi*i/n), cy+radius*sin(2*pi*i/n)) for i in range(n)]
        for i in range(n):
            face([row[i-1], row[i], tip], [ring[i-1], ring[i], (cx, cy)])

    def sprig(path, n, x0, x1, y0, y1):
        if low and n == 6:
            n = 4
        # Build each cut end perpendicular to the branch. Its circular UVs
        # live outside the bark strip, avoiding colour bleed down the shaft.
        prev = None
        for i, (x, y, z, r) in enumerate(path):
            a = path[max(0, i-1)]
            b = path[min(i+1, len(path)-1)]
            dx, dz = b[0]-a[0], b[2]-a[2]
            d = (dx*dx+dz*dz)**.5
            row = [vert((x+r*cos(t)*dz/d, y+r*sin(t), z-r*cos(t)*dx/d)) for t in (2*pi*j/n for j in range(n))]
            u = x0+(x1-x0)*i/(len(path)-1)
            uv = [(u, y0+(y1-y0)*j/n) for j in range(n+1)]
            if prev:
                bridge(prev, row, prev_uv, uv)
            else:
                disk(row, x0-17, (y0+y1)/2, 7)
            prev, prev_uv = row, uv
        disk(row, x1+17, (y0+y1)/2, 7)

    sprig([(0, 4.6, 0, 5), (0, 4.6, 46, 4.52), (.44, 5.1, 104, 4.25),
           (0, 5.7, 137, 4.1), (0, .6, 175, 3.66)], 8, 665, 978, 14, 60)
    def petiole(level, s):
        # Taper into the midrib, halfway between the two leaf surfaces.
        return (*blade(level, s, .024, 0, .5), .37)

    for s, col in ((-1, 0), (1, 1)):
        sprig([(12*s, 4, 3, 3.73), (7.45*s, 4, 50, 3.35), (9*s, 2.5, 62, 2.96),
               petiole(0, s)], 6, 665, 974, 81+47*col, 110+47*col)
        left = 665+181*col
        sprig([(2.35*s, 5, 92, 2.35), (6.3*s, 5.3, 101, 2.52), petiole(1, s)],
              6, left, left+120, 178, 204)
        sprig([(2.26*s, 6, 122, 2.19), (7*s, 9, 131, 2.52), petiole(2, s)],
              6, left, left+120, 224, 250)
        for k in range(2):
            sprig([(4*s, -2+k*2, 47+s, 1.9), (15*s, -2.4+k*2, 47+s*(2+2*k), 1.86),
                   ((36-3*k)*s, -2+k*2, 47+s*(3+9*k), 1.36)], 4, left, left+120, 275+46*k, 296+46*k)
        sprig([(3*s, -3.57, 47, 1.46), (33*s, -3.96, 47+7.8*s, .98)], 4, left, left+120, 356, 373)
    # A closed, hollow oval of straw compresses all three stems.
    n = 12 if low else 16
    profile = [(10, 4.32, 42), (11.2, 5.35, 40.8), (13.35, 7.35, 42),
               (13.7, 7.6, 47), (13.35, 7.35, 52), (11.2, 5.35, 53.2), (10, 4.32, 52)]
    for k, (rx, ry, z) in enumerate(profile+[profile[0]]):
        if k == len(profile):
            row = first
        else:
            row = [vert((rx*sin(t), 4-ry*cos(t), z)) for t in (2*pi*i/n-pi for i in range(n))]
        u = [(656+346*i/n, 389+20*k) for i in range(n+1)]
        if k:
            bridge(prev, row, prev_uv, u)
        else:
            first = row
        prev, prev_uv = row, u
    sprig([(-5.9, -3.45, 46.3, 3.1), (-2.7, -3.65, 46.7, 5.56),
           (2.7, -3.65, 47.3, 5.56), (5.9, -3.45, 47.7, 3.1)], 7, 688, 857, 560, 648)
    return centered(xyz), faces, charts, planar


def centered(points):
    # Use the same pair of middle leaf tips and lower lip at both detail levels.
    x0 = sum(blade(1, s, 1, -.024*24, 0)[0] for s in (-1, 1))/2
    y0 = (blade(2, -1, .536, -23, 1)[1]+fish(0, -14.2, 79)[1])/2
    return [(x-x0, y-y0, z) for x, y, z in points]


def hulls():
    yield centered([(s*x, y, z) for s in (-1, 1) for x, z in [(13, 0), (16, 51), (5, 171)] for y in (0, 9)])
    yield centered([fish(s*x, q, h) for s in (-1, 1) for x, q, h in
                    [(19, -12, 0), (18, 12, 0), (29, 14, 25), (27, -19, 28), (7, -13, 78), (4, 8, 91)]])
    for level in range(3):
        for s in (-1, 1):
            yield centered([blade(level, s, t, k*w*LEAVES[level][-1], back)
                            for t, w in ((0, .12), (.41, .96), (.75, .88), (1, .04))
                            for k, back in ((1, 1), (-1, 1), (0, 0))])


def painting():
    v, u = np.mgrid[:SIZE, :SIZE].astype(np.float32)+.5
    grain = np.random.default_rng(1301).random(u.shape, dtype=np.float32)-.5
    grain2 = np.sin(.26*v+.86*np.cos(.37*u))*np.cos(.14*u+.91*np.sin(.31*v))
    bark = .84+.12*grain2+.083*np.sin(.73*v+.029*u)+.21*grain
    rgb = bark[..., None]*np.array((.179, .125, .027), np.float32)
    rough = .58+.089*grain
    relief = .048*grain+.028*grain2

    # Thorn tips and branching veins follow the folds in the six leaves.
    for row in range(3):
        ribs = (u-np.where(u < 314, 21, 333))/274
        y = v-202*row
        use = (u < 625) & (y > 0) & (y < 202)
        back = y >= 106
        d = abs(y-np.where(back, 150, 58))
        tint = .89+.108*grain+.091*grain2+.19*ribs+.14*back
        dark = np.array((.052+.008*row, .099+.006*row, .013), np.float32)
        rgb[use] = tint[use, None]*dark
        fine = .15*np.cos(.84*d-.58*u+grain2)
        luster = .4*np.exp(-d/21)+.15*fine
        for t in (.19, .36, .536, .714, .869):
            line = (ribs-t)*274+34-1.13*d
            luster += .33*np.exp(-(line/1.81)**2)
        edge = np.clip((2.5-1.5*ribs-d)*1.45, 0, 1)
        light = np.clip(.81*edge+.255*luster, 0, 1)
        rgb[use] += light[use, None]*np.array((.519, .416, .067))
        rough[use] = (.349+.053*grain+.096*back)[use]
        relief[use] = (.035*grain+.18*light+.071*luster)[use]

    straw = ((u >= 625) & (v > 261) & (v < 670))
    turn = np.where(v < 382, v*.034, np.where(v > 545, u/34-v*.007, (v-389)/26))
    strand = np.cos(2*pi*turn+.18*grain2)
    twine = .82+.17*strand+.17*np.sin(71*turn+.055*u)+.18*grain
    rgb[straw] = twine[straw, None]*np.array((.846, .465, .137))
    relief[straw] += .431*strand[straw]
    rough[straw] += .073

    # Skin and salt speckles. The two cheek markings mirror across the opening of the jaw.
    head = (u < 639) & (v > 616)
    jaw = (u >= 639) & (v > 670)
    burn = .148*np.sin(.073*v+.98*grain2)*np.sin(.115*u+.8*np.cos(.257*v))
    salt = np.clip(.3+.319*grain+.19*grain2+burn, 0, 1)
    toasted = (.79+.373*grain+.23*grain2+burn)[..., None]*np.array((.622, .299, .064))
    skin = toasted*(1-salt[..., None])+np.array((.96, .867, .701))*salt[..., None]
    a = (u-319)*2*pi/606
    z = (v-638)*91/309
    x = 20.5*(abs(a)-1.345)
    char = .279+.726*np.clip(.55-.32*np.sin(a)+salt+.07*grain2, .05, 1)
    skin *= char[..., None]
    black = np.array((.035, .017, .009))
    soot = np.clip(.85*np.sin(a)+.83*grain+.35*grain2+burn-.012*abs(z-50), 0, 1)
    skin += (black-skin)*soot[..., None]
    rgb[head] = skin[head]
    lip = np.exp(-((abs(u-832)-67)/19)**2)
    rgb[jaw] = (skin*.806+lip[..., None]*np.array((.305, .222, .091)))[jaw]
    rough[head | jaw] = (.481+.157*grain+.048*grain2)[head | jaw]
    relief[head | jaw] = (.084*grain+.051*grain2+.051*salt)[head | jaw]

    def ink(alpha, tone, height):
        m = np.clip(alpha, 0, 1)*head
        rgb[:] += (np.array(tone, np.float32)-rgb)*m[..., None]
        relief[:] += height*m

    # A split between the grilled lips, folded gill covers and glazed eyes.
    mouth = np.clip(1.25-abs(a)*.98, 0, 1)*np.clip((z-57)/9, 0, 1)
    ink(mouth, black, -.16)
    gill = abs(z-17.8-.019*(x+2)**2-.128*x)
    ink(np.clip(2.0-gill, 0, 1)*.79, (.152, .065, .014), -.23)
    ink(np.clip(1.35-abs(gill-2.7), 0, 1)*.46, (.986, .769, .415), .12)
    iris = np.hypot(x, (z-46.5)*.963)
    ink((10.2-iris)*1.93, (.093, .037, .013), .105)
    ink((8.42-iris)*1.69, (.701, .349, .067), .17)
    ink((6.76-iris)*2, (.989, .771, .418), .226)
    ink((5.81-iris)*1.83, (.109, .057, .021), .132)
    ink((4.66-iris)*1.55, (.247, .156, .077), .165)
    relief[head] += .742*np.clip(1-(iris[head]/6)**2,0,1)**2
    rough[(iris < 6) & head] = .214
    # Toast the very edge uniformly across the two UV seams of each lip.
    for mask, upper, cx in ((head, 947, 208), (jaw, 848, 810)):
        tip = np.clip((v-upper+7)/6, 0, 1)*mask
        tip *= (v <= upper+9) | (np.abs(u-cx) < 30)
        rgb += (np.array((.085, .034, .016))-rgb)*tip[..., None]
        relief *= 1-tip
        rough += (.48-rough)*tip
    dy, dx = np.gradient(relief)
    return np.dstack((rgb.clip(0, 1), np.zeros_like(u))), np.dstack((.5-dx, .5-dy, np.ones_like(u), rough))


def material():
    mat = bpy.data.materials.new("Sardine, holly and straw")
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
        image = bpy.data.images.new("Hiiragi iwashi " + channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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
    xyz, faces, charts, planar = geometry(low)
    bm = bmesh.new()
    uv = bm.loops.layers.float_vector.new("hiiragi_layout")
    verts = [bm.verts.new(tuple(.001*x for x in p)) for p in xyz]
    for face, coords, flat in zip(faces, charts, planar, strict=True):
        row = {verts[i]: xy for i, xy in zip(face, coords, strict=True)}
        for loop in bm.faces.new(list(row)).loops:
            loop[uv] = (*row[loop.vert], int(flat))
    return new_mesh_object("Hiiragi iwashi", bm, mat, auto_smooth_deg=76, weighted_normal=False)


def build():
    bpy.context.scene.render.bake.margin_type = "EXTEND"
    return {"objects": [form(material())]}


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    chart = mesh.attributes["hiiragi_layout"]
    for layer in mesh.uv_layers:
        for entry, point in zip(layer.data, chart.data, strict=True):
            u, v, _ = point.vector
            entry.uv = u/SIZE, v/SIZE
    # Split flat and curved faces before asking Blender for the corner normals.
    for poly in mesh.polygons:
        poly.use_smooth = chart.data[poly.loop_start].vector.z < .5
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
