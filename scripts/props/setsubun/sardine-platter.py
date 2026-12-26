"""A pair of salt-grilled sardines with shiso and citrus. Dimensions in mm."""
from math import cos, pi, sin

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object

PROP_META = {
    "id": "sardine-platter", "category": "setsubun", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "鰯の塩焼きと長皿", "name_en": "Grilled Sardines on a Stoneware Platter",
    "tags": ["節分", "いわし", "鰯", "塩焼き", "焼き魚", "和食", "大葉", "すだち", "長皿", "焼き物",
             "setsubun", "sardines", "grilled fish", "shiso", "sudachi", "platter", "stoneware", "Japanese food"],
    "description_ja": "青みがかった長皿に鰯の塩焼きを2尾並べ、大葉の上にすだちを添えました。皿の幅は28.5cm。裏には四角い高台があります。",
    "description_en": "Two salt-grilled sardines for Setsubun, served with a wedge of sudachi on a shiso leaf. The blue-grey stoneware platter is 28.5 cm wide and stands on a rectangular foot ring.",
    "collider_mode": "compound", "ao_samples": 768,
    "closeup_targets": [
        ("Eye and gills", (-.104, -.016, .032), (-.084, -.069, .106)),
        ("Caudal fin", (.048, .021, .025), (.034, -.046, .061)),
        ("Shiso and citrus", (.095, -.006, .028), (.055, -.08, .095)),
        ("Rolled rim", (-.129, -.038, .021), (-.04, -.052, .021)),
        ("Foot ring", (.104, .026, .003), (.046, .042, -.048)),
    ],
    "cross_sections": [("Fish and well", "X", -.065), ("Shiso", "X", .096), ("Foot", "Y", 0)],
}
SIZE = PROP_META["tex_res"]
WELL = 17.4
# The continuous section starts inside the foot and rolls over into the well.
# Half-width, half-depth, corner radius, height, chart row.
DISH = [(104, 27, 5, 6.1, 211), (106.2, 29.2, 6, 4.8, 217), (106.8, 29.8, 6, 1.3, 223),
        (108, 31, 6, 0, 228), (113, 36, 8, 0, 236), (114.2, 37.2, 8, .9, 241),
        (114.8, 37.8, 8, 5.4, 249), (121, 40, 9, 6.6, 262), (126.2, 42, 11, 8.6, 272),
        (139, 51, 14, 20.4, 300), (142.26, 53, 15, 24.9, 309), (142.5, 52.9, 15, 26.3, 314),
        (141.3, 51.7, 14, 27, 320), (139.2, 49.6, 13, 26.3, 326),
        (132, 43.7, 9, 19.1, 340), (126.5, 41.5, 8, WELL, 352)]
# Centreline x, dorsoventral offset, half-width, half-height, clearance above the well.
BODY = [(-124.5, 4.1, 1.45, 1.5, 6.6), (-121, 3.8, 6, 4.1, 5.01), (-114, 3.08, 10, 5.38, 3.92),
        (-106, 2.35, 12.91, 7.2, 2.6), (-96, 1.31, 14.9, 8.81, .75), (-86, .22, 16.5, 9.51, -.12),
        (-70, 0, 17.62, 10.27, -.11), (-54, 0, 17.75, 10.42, -.11), (-33, .1, 17.36, 10.25, -.11),
        (-15, 0, 15.75, 9.8, -.11), (2, .14, 12.9, 8.2, .57), (17, .3, 9.7, 6.09, 2.7),
        (29, .9, 7.47, 4.21, 3.46), (39, 1.3, 4.15, 3.2, 4), (44, 1.8, 3.52, 2.4, 3.8)]
TAIL = [(39, -2.5), (42, -4.2), (51, -7.42), (63, -13.4), (59, -5.6), (53, .78),
        (59, 7), (62, 13.9), (51, 9), (42, 4.12), (39, 2.84)]
DORSAL = [(-58, 16), (-51, 19.5), (-39, 20.4), (-29, 18.1), (-25, 14.12), (-44, 14.8)]
LEAF = [(0, .027), (.09, .068), (.117, .34), (.179, .655), (.212, .569), (.291, .875), (.319, .736),
        (.408, 1), (.445, .85), (.529, .975), (.57, .754), (.647, .849), (.687, .601), (.75, .69),
        (.785, .446), (.838, .538), (.866, .291), (.919, .339), (.934, .155), (1, .019)]


def corner(w, d, r, i, n):
    # Use a reference perimeter to preserve the same chart between levels.
    j, k = divmod(i, n+1)
    f = k/n
    a = (j+f)*pi/2
    x = (w-r)*(1 if j in (0, 3) else -1)+r*cos(a)
    y = (d-r)*(1 if j < 2 else -1)+r*sin(a)
    s = ((0, 255, 331, 586)[j]+(j+f)*15*pi/2)/(662+30*pi)
    return x, y, s


def fish(s, x, y, h):
    return x+1.8*s, 20.5*s+y+.8*s*sin(.05*(x+130)), WELL+h


def citrus(x, y, height):
    return 96+x*cos(.32)-y*sin(.32), -4+x*sin(.32)+y*cos(.32), WELL+height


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

    n = 2 if low else 3
    for j, (w, d, r, h, v) in enumerate(DISH):
        outline = [corner(w, d, r, i, n) for i in range(4*(n+1))]
        row = [vert((x, y, h)) for x, y, _ in outline]
        uv = [(14+994*s, v) for x, y, s in outline]+[(1008, v)]
        if not j:
            cap(row, [(246+1.9*x, 106+1.9*y) for x, y, _ in outline])
        else:
            bridge(prev, row, pu, uv, j == 4)
        prev, pu = row, uv
    cap(row, [(744+1.946*x, 108+1.946*y) for x, y, _ in outline])

    n = 12 if low else 16
    for col, s in enumerate((-1, 1)):
        base = col*238
        for j, (x, y, ry, rz, h) in enumerate(BODY):
            if low and x in (-114, -70, 29):
                continue
            row = []
            for i in range(n):
                t = 2*pi*i/n-pi
                # A short flattened arc shares the load along each belly.
                lift = rz*(1+cos(t))
                if h < 0 and abs(t) >= 5*pi/6-1e-5:
                    lift = 0
                row.append(vert(fish(s, x, y+ry*sin(t), h+lift)))
            u = 18+748*(x+124.5)/168.5
            uv = [(u, base+372+218*i/n) for i in range(n+1)]
            if j:
                bridge(prev, row, pu, uv)
            else:
                tip = vert(fish(s, x-.94, y, h+rz))
                mouth = [(790+14*cos(i*2*pi/n-pi),base+409+14*sin(i*2*pi/n-pi)) for i in range(n)]
                for i in range(n):
                    face([tip, row[i-1], row[i]], [(790, base+409), mouth[i-1], mouth[i]])
            prev, pu = row, uv
        disk(row, 792, base+496, 9)

        # Forked tails and low dorsal fins narrow towards the exposed fringe.
        for shape, cx, cy, z, scale, y0, edge in (
            (TAIL, 44, .78, 6.9, 2.88, 420, 475), (DORSAL, -41, 17.1, 10.3, 2.17, 526, 565)
        ):
            for j in range(2):
                def surface(x, y):
                    if shape is TAIL:
                        return z+.02*(x-39)+(2*j-1)*(1.43-.031*(x-39))
                    return z+(2*j-1)*(.8-.045*(y-17))

                row = [vert(fish(s, x, y, surface(x, y))) for x, y in shape]
                center = vert(fish(s, cx, cy, surface(cx, cy)))
                left = 855+102*j
                uv = [(left+(x-cx)*scale, base+y0+(y-cy)*scale) for x, y in shape]
                for i in range(len(row)):
                    face([center, row[i-1], row[i]], [(left, base+y0), uv[i-1], uv[i]], True)
                side = [(817+191*k/len(row), base+edge+12*j) for k in range(len(row)+1)]
                if j:
                    bridge(prev, row, pu, side, True)
                prev, pu = row, side

    # Two serrated faces meet around a closed edge. Leave a flat seat beneath
    # the wedge and curl the upper part of the leaf away from the well.
    for t, w in LEAF:
        if low and t in (.117, .934):
            continue
        x, y = 95.5+3.4*(2*t-1), -35+71*t
        h = WELL-.104+max(0, .14-t)*11+max(0, t-.57)*8.5
        row = [vert((x+side, y, h+max(0, abs(side)-15)*max(0, t-.57)*.59+1.59*k))
               for k in (0, 1) for side in (-25.5*w, 0, 25.5*w)]
        bottom = [(20+216*t, 930+64*k*w) for k in (-1, 0, 1)]
        top = [(265+216*t, 930+64*k*w) for k in (-1, 0, 1)]
        edge = [(265+216*t, 930+(64*w+5)*k) for k in (-1, 1)]
        if t:
            for j in (0, 1):
                for off, a, b in ((0, pb, bottom), (3, pt, top)):
                    i = off+j
                    patch = [prev[i], row[i], row[i+1], prev[i+1]]
                    level = all(xyz[k][2] == xyz[patch[0]][2] for k in patch)
                    face(patch, [a[j], b[j], b[j+1], a[j+1]], level)
                i = 2*j
                face([prev[i], row[i], row[i+3], prev[i+3]], [pe[j], edge[j], top[i], pt[i]], True)
        if t in (0, 1):
            ends = [(u+(5 if t else -5), v) for u, v in top]
            for i in (0, 1):
                face([row[i], row[i+1], row[i+4], row[i+3]], [ends[i], ends[i+1], top[i+1], top[i]], True)
        prev, pb, pt, pe = row, bottom, top, edge

    # The peel curves below the cut face to a small D-shaped contact patch.
    n = 12 if low else 16
    for j, (h, r) in enumerate(((1.38, 11), (6.4, 17.4), (12.8, 21.2), (16.9, 21.45))):
        arc = [(r*cos(i*pi/n), -r*sin(i*pi/n)) for i in range(n+1)]
        row = [vert(citrus(x, y, h)) for x, y in arc]
        uv = [(786+221*i/n, 851+87*(h-1.38)/15.52) for i in range(n+1)]
        cut = [(896+4.46*x, 955+53*(h-1.38)/15.52) for x in (-r, r)]
        if not j:
            cap(row, [(745+2*x, 982+2*y) for x, y in arc])
        else:
            for i in range(n):
                face([prev[i], prev[i+1], row[i+1], row[i]], [pu[i], pu[i+1], uv[i+1], uv[i]])
            face([prev[-1], prev[0], row[0], row[-1]], pc+cut[::-1], True)
        prev, pu, pc = row, uv, cut
    cap(row, [(592+4.1*x, 980+4.1*y) for x, y in arc])
    return xyz, faces, charts, planar


def hulls():
    # Include the square foot at floor level, the flared sides and the two
    # bodies above the lip. The garnish has its own tapered hull.
    yield [(x, y, z) for w, d, r, z, _ in (DISH[4], DISH[8], DISH[11])
           for x, y, _ in (corner(w, d, r, i, 1) for i in range(8))]
    for s in (-1, 1):
        yield [fish(s, x, y+ry*sin(t), h+rz*(1+cos(t))) for x, y, ry, rz, h in BODY
               if x in (-121, -86, -54, -15, 17, 44) for t in (k*pi/2 for k in range(4))]
    yield [citrus(r*cos(i*pi/4), -r*sin(i*pi/4), z) for r, z in ((11, 1.38), (21.45, 16.9))
           for i in range(5)]


def painting():
    v, u = np.mgrid[:SIZE, :SIZE].astype(np.float32)+.5
    rng = np.random.default_rng(1304)
    grain = rng.random(u.shape, dtype=np.float32)-.5
    wash = np.sin(.236*v+.86*np.cos(.37*u))*np.cos(.16*u+.91*np.sin(.31*v))
    cloud = np.cos(.097*v+.3*wash)*np.sin(.062*u+.82*np.sin(.22*v))
    rough = .323+.089*grain
    relief = .071*grain+.021*wash

    # Iron flecks scattered through a blue-grey glaze. A band of unglazed clay
    # runs around the underside of the foot, clear of the rim's toasted edge.
    value = .951+.25*grain+.046*wash+.062*cloud
    rgb = value[..., None]*np.array((.32, .365, .403), np.float32)

    def stain(mask, color, height=0):
        m = np.clip(mask, 0, 1)
        rgb[:] += (np.asarray(color, np.float32)-rgb)*m[..., None]
        relief[:] += height*m

    foot = np.clip((12.2-abs(v-233))*.61, 0, 1)
    stain(foot, value[..., None]*np.array((.838, .59, .316), np.float32))
    rough += .419*foot
    rim = np.exp(-((v-318.5+1.21*wash)/6.8)**2)
    stain(rim*.86, (.301, .113, .036), .102)
    stain(np.exp(-((v-321+wash)/1.73)**2)*.73, (.912, .67, .398), .04)
    for size in (7, 21):
        dots = rng.random((SIZE//size+1, SIZE//size+1, 3), dtype=np.float32)
        a, b, c = np.moveaxis(dots[(v//size).astype(int), (u//size).astype(int)], 2, 0)
        d = np.hypot(u % size-(.2+.6*a)*size, v % size-(.2+.6*b)*size)
        fleck = np.clip((.109*size*c+.42-d)*1.22, 0, 1)
        stain(fleck*(.63+c*.29), (.089, .041, .014), -.122)
        stain(np.exp(-((d-.113*size*c-.46)/.68)**2)*(.246+c*.052), (.873, .683, .449), .048)

    # Both bodies have a hidden ventral UV seam. Map the eye to the upper
    # flank, where its ring has space to stay round as the head tapers.
    fish_skin = (v >= 362) & (v < 838) & (u < 810)
    x = (u-18)*168.5/748-124.5
    a = ((v-481)-np.where(v > 600, 238, 0))*pi/109
    # Map the rounded lips in cross section, continuing the dorsal pigment.
    lip_v = v-409-np.where(v>600,238,0)
    lip = (u>773)&(np.abs(lip_v)<22)&fish_skin
    x[lip] = -124.5
    a[lip] = np.arcsin(np.clip(lip_v[lip]/14,-1,1))
    y = a*13.15
    dorsal = np.clip(.447+.645*np.sin(a+.01)+.098*wash, 0, 1)
    belly = np.array((.903, .676, .389), np.float32)
    back = np.array((.073, .096, .121), np.float32)
    skin = belly+(back-belly)*dorsal[..., None]
    bars = np.cos(.766*x+.046*y+.674*wash+.279*cloud+.003*y*y)
    toast = np.clip(.425+.244*bars+.204*wash+.476*grain+.157*cloud, 0, 1)
    honey = np.array((.564, .195, .018), np.float32)
    skin += (honey-skin)*(toast*(1-.74*dorsal))[..., None]
    char = np.clip(.79*grain+.144*cloud+.176*bars+.379*wash+.592*dorsal-.274, 0, 1)
    skin += (np.array((.036, .014, .007), np.float32)-skin)*char[..., None]
    sheen = np.clip(.86*grain-.313*wash-.147*cloud+.193*bars-.181, 0, 1)
    skin += (np.array((.945, .938, .872), np.float32)-skin)*(sheen*.81)[..., None]
    rgb[fish_skin] = skin[fish_skin]
    rough[fish_skin] = (.42+.173*grain+.133*char-.081*sheen)[fish_skin]
    relief[fish_skin] = (.093*grain+.068*wash-.092*char+.038*bars+.159*sheen)[fish_skin]

    def brush(m, tone, h):
        stain(np.clip(m, 0, 1)*fish_skin, tone, h)

    brown = (.114, .044, .011)
    ebony = (.025, .013, .005)
    ivory = (.965, .789, .479)
    across = np.arcsin(np.sin(a))*13.15
    mouth = np.abs(across+2.6+.606*(x+124.5))
    brush((1.52-mouth)*np.clip((-109-x)*.55, 0, 1), ebony, -.205)
    brush((1.48-abs(mouth-2.2))*np.clip((-112-x)*.39, 0, 1)*.58, ivory, .123)
    gill = x+87+.045*(y+1.3)**2+.13*y
    brush(np.clip(2.45-abs(gill), 0, 1)*.95, brown, -.268)
    brush(np.clip(1.63-abs(gill+2.51), 0, 1)*.83, ivory, .165)
    brush(np.clip(1.5-abs(gill+7), 0, 1)*.58, brown, -.11)
    # Pectoral rays fan out immediately behind the gill cover.
    t = np.clip((x+87)/21, 0, 1)
    d = y+6.8+7.9*t
    fin = np.clip(.8+3.9*np.sin(t*pi)-abs(d), 0, 1)*((x > -87) & (x < -66))
    brush(fin*(.733+.196*np.sin(d*3.27)), brown, .126)
    r = np.hypot(x+106.8, y-4.23)
    for radius, color, h in ((7.79, brown, .067), (6.61, ivory, .114), (5.93, (.709, .341, .071), .142),
                             (4.61, ebony, .068), (3.4, (.129, .062, .023), .068)):
        brush((radius-r)*2.47, color, h)
    relief[fish_skin] += .57*np.clip(1-(r[fish_skin]/4.61)**2,0,1)**2
    rough[(r < 4.61) & fish_skin] = .214

    fins = (v >= 362) & (v < 838) & (u >= 810)
    dy = v-np.where(v > 600, 238, 0)
    fy = np.where(dy < 500, dy-420, (dy-526)*2.7)
    fx = u-np.where(u > 923, 957, 855)
    ray = np.cos(22.5*np.arctan2(fy, fx+31)+.27*wash)
    brownish = .689+.231*ray+.184*grain+.106*wash
    rgb[fins] = brownish[fins, None]*np.array((.401, .215, .077))
    relief[fins] = (.129*ray+.047*grain)[fins]
    rough[fins] = .519

    shiso = (v >= 838) & (u < 498)
    t = (u-np.where(u < 250, 20, 265))/216
    d = abs(v-930)
    intensity = .749+.236*grain+.139*wash+.121*cloud+.194*t
    rgb[shiso] = intensity[shiso, None]*np.array((.084, .212, .009))
    veins = np.clip(2.55-1.2*t-d, 0, 1)
    for pos in (.179, .291, .408, .529, .647, .75, .838, .919):
        vein = (t-pos)*216+39-.69*d
        veins += .36*np.exp(-(vein/1.56)**2)
    stain(veins*shiso, (.448, .607, .061), .13)
    rough[shiso] = (.418+.083*grain)[shiso]

    wedge = (v >= 838) & (u >= 498)
    cut = wedge & (u < 703)
    side = wedge & (u >= 778) & (v >= 947)
    rgb[wedge] = (.879+.192*grain+.086*wash)[wedge, None]*np.array((.458, .499, .022))
    rough[wedge] = (.332+.113*grain)[wedge]
    relief[wedge] = (.067*grain+.057*wash)[wedge]
    x = (u-592)/4.1
    y = (980-v)/4.1
    r = np.hypot(x, y)
    a = np.arctan2(y, x)
    juice = (.915+.138*grain+.064*wash+.068*np.sin(41*a+.61*r))[..., None]*np.array((.85, .732, .085), np.float32)
    stain(cut*(19.74-r)*3, (.994, .96, .625), .061)
    stain(cut*(17.83-r)*3, juice, -.113)
    segment = np.minimum(abs(np.sin(5*a)*r/5), abs(y))
    membrane = np.maximum((.77-segment)*2.52, (2.01-r)*2.11)
    stain(cut*(r < 18.22)*membrane, (.987, .964, .668), .068)
    # Continue the rind and pith across the second cut, including its base.
    stripe = abs((u-896)/4.46)
    h = (v-955)*15.52/53
    edge = np.interp(h,[0,5.02,11.42,15.52],[11,17.4,21.2,21.45])
    depth = np.minimum(h,edge-stripe)
    stain(side*(depth-1.71)*3, (.994, .96, .625), .061)
    soft = np.clip((stripe-1.42)*1.92,0,1)*np.clip((h-3.62)*3,0,1)
    stain(side*soft*np.clip((depth-3.62)*3,0,1), juice, -.095)

    dy, dx = np.gradient(relief)
    norm = np.sqrt(1+4*(dx*dx+dy*dy))
    normal = np.dstack((.5-dx/norm, .5-dy/norm, .5+.5/norm, rough))
    return np.dstack((rgb.clip(0, 1), np.zeros_like(u))), normal


def material():
    mat = bpy.data.materials.new("Salt-grilled fish on stoneware")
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
        image = bpy.data.images.new("Sardine platter " + channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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
    uv = bm.loops.layers.float_vector.new("platter_layout")
    verts = [bm.verts.new(tuple(.001*x for x in p)) for p in xyz]
    for face, coords, flat in zip(faces, charts, planar, strict=True):
        row = {verts[i]: xy for i, xy in zip(face, coords, strict=True)}
        for loop in bm.faces.new(list(row)).loops:
            loop[uv] = (*row[loop.vert], int(flat))
    return new_mesh_object("Sardine platter", bm, mat, auto_smooth_deg=76, weighted_normal=False)


def build():
    bpy.context.scene.render.bake.margin_type = "EXTEND"
    return {"objects": [form(material())]}


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    chart = mesh.attributes["platter_layout"]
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
