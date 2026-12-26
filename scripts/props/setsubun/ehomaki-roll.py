"""An upright, uncut seven-filling sushi roll. Distances below are in mm."""
from functools import lru_cache
from math import cos, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object

PROP_META = {
    "id": "ehomaki-roll", "name_ja": "七種の具の恵方巻き", "name_en": "Seven-Filling Ehomaki",
    "category": "setsubun", "budget_tier": "small", "tex_res": 1024,
    "tags": ["節分", "恵方巻き", "恵方巻", "太巻き", "巻き寿司", "寿司", "海苔", "米", "和食", "食べ物",
             "setsubun", "ehomaki", "futomaki", "sushi roll", "nori", "rice", "japanese food"],
    "description_ja": "卵焼き、ほうれん草、えび、しいたけ、きゅうり、たくあん、かんぴょうを巻いた、長さ10cmの恵方巻きです。両端に七種の具が見えます。",
    "description_en": "A 10 cm Setsubun sushi roll wrapped in nori. Both ends show omelette, spinach, shrimp, shiitake, cucumber, pickled radish and simmered gourd.",
    "collider_mode": "grounded_convex", "studio_backdrop": (.37, .327, .294),
    "closeup_targets": [
        ("Rice and folded edge", (-.011, -.019, .099), (-.018, -.032, .036)),
        ("Seven fillings", (0, 0, .099), (.007, -.017, .068)),
        ("Overlap in the nori", (0, .027, .054), (.019, .055, .016)),
        ("Lower cut and bearing", (0, -.004, .001), (.018, -.021, -.064)),
    ],
    "cross_sections": [("Cut faces and rear lap", "X", 0), ("Nori edge", "Z", .056)],
}

SIZE = PROP_META["tex_res"]
CAP_SCALE = .0072
WRAP = pi*55


def mix(a, b, t):
    a = np.asarray(a, dtype=np.float32)
    return a + (np.asarray(b, dtype=np.float32)-a)*t[..., None]


def sat(x):
    return np.clip(x, 0, 1)


def noise(x, y, key, period=256):
    """Smooth value noise, periodic around the unrolled sheet."""
    table = np.random.default_rng(key).random((256, period), dtype=np.float32)
    i, j = np.floor(x).astype(int), np.floor(y).astype(int)
    tx, ty = x-i, y-j
    tx, ty = tx*tx*(3-2*tx), ty*ty*(3-2*ty)
    a = table[j % 256, i % period]*(1-tx) + table[j % 256, (i+1) % period]*tx
    b = table[(j+1) % 256, i % period]*(1-tx) + table[(j+1) % 256, (i+1) % period]*tx
    return (a+ty*(b-a)).astype(np.float32)


def seaweed(s, z):
    def field(length, width, shear, seed, warp=0):
        repeat = round(WRAP/length)
        return noise((s+shear*z+warp)*(repeat/WRAP), (z-.47*warp)/width, seed, repeat)

    broad = field(8.1, 6.2, .18, 54)
    curl = field(3.15, 2.5, -.38, 93, 3*broad)
    fine = field(.91, .85, .26, 190, 1.4*curl)
    fibre = field(.36, 1.28, -.34, 38, .73*curl+.28*fine)
    grain = field(.29, .33, 0, 11)
    # Shallow ridges catch the light while small olive flecks break up the sheet.
    ridge = np.exp(-10*abs(broad-.5+.39*(curl-.5)+.18*(fine-.5)))
    vein = np.exp(-9*abs(fine-.5+.41*(grain-.5)))
    flecks = sat(7*(fibre+.34*grain-1.05))
    lip = np.exp(-((s % WRAP-.40)/.31)**2)
    col = mix((.004, .005, .004), (.031, .039, .021),
              sat(.34*broad+.27*curl+.16*grain+.17*fibre+.12*ridge-.16))
    col = mix(col, (.165, .141, .042), flecks*.43)
    col *= (1-.46*lip)[..., None]
    rough = .29+.11*fibre+.1*grain+.11*curl-.15*ridge
    height = .28*broad+.24*curl+.082*fine+.029*fibre+.037*grain+.155*ridge+.027*vein-.06*lip
    return col, rough, height


def rice(x, y, seed):
    """Rounded, slightly elongated grains packed against their nearest neighbours."""
    cells = np.random.default_rng(seed).random((32, 32, 4), dtype=np.float32)
    i, j = np.floor(x/3.25).astype(int), np.floor(y/2.9).astype(int)
    nearest = np.full(x.shape, 1e3, dtype=np.float32)
    second = nearest.copy()
    shade = np.zeros_like(x)
    for di in (-1, 0, 1):
        for dj in (-1, 0, 1):
            a, b = i+di, j+dj
            dx, dy, spin, tone = cells[a % 32, b % 32].transpose(2, 0, 1)
            u, v = x-3.25*(a+.14+.72*dx), y-2.9*(b+.14+.72*dy)
            c, s = np.cos(spin*pi), np.sin(spin*pi)
            d = np.hypot(.77*(u*c+v*s), 1.17*(v*c-u*s)).astype(np.float32)
            shade = np.where(d < nearest, tone, shade)
            second = np.minimum(second, np.maximum(d, nearest))
            nearest = np.minimum(d, nearest)
    seam = np.exp(-2.25*(second-nearest))
    # Round the individual kernels before they meet, leaving a softer bed of
    # compressed rice visible in the small triangular gaps.
    radius = 1.54+.33*shade
    top = sat(1.14-(nearest/radius)**2)**.66
    edge = np.exp(-((nearest-radius)/.23)**2)
    colour = mix((.602, .473, .332), (.986, .954, .842),
                 sat(.46+.47*top+.18*shade-.19*seam-.15*edge))
    return colour, .33+.12*shade+.07*seam, .378*top+.08*shade-.060*seam-.047*edge


def filling(x, y, seed):
    # Coordinates of the seven ingredients stay fixed through the length.
    # Warping the cut slightly gives the two ends different torn fibres.
    a = noise(x/2, y/2, seed)
    b = noise(x/.57, y/.57, seed+1)
    g = noise(x/.27, y/.27, seed+2)
    px = x+1.05*(a-.5)+.44*(b-.5)
    py = y+1.27*(noise(x/2.4, y/1.6, seed+3)-.5)+.35*(g-.5)
    best = np.full(x.shape, 100, np.float32)
    next_best = best.copy()
    colour = np.zeros(x.shape+(3,), np.float32)
    gloss = relief = np.zeros_like(x)

    def local(cx, cy, angle):
        c, s = cos(angle), sin(angle)
        return (px-cx)*c+(py-cy)*s, (py-cy)*c-(px-cx)*s

    def food(u, v, width, depth, radius, tint, roughness, texture):
        nonlocal best, next_best, colour, gloss, relief
        du, dv = abs(u)-width+radius, abs(v)-depth+radius
        sdf = np.hypot(np.maximum(0, du), np.maximum(0, dv))+np.minimum(0, np.maximum(du, dv))-radius
        use = sdf < best
        colour = np.where(use[..., None], tint, colour)
        gloss = np.where(use, roughness, gloss)
        relief = np.where(use, texture, relief)
        next_best = np.minimum(next_best, np.maximum(sdf, best))
        best = np.minimum(sdf, best)

    u, v = local(-7.5, 10.4, .145)
    layer = np.sin(3.1*v+.7*np.sin(u*.59)+a)
    food(u, v, 7.9, 6.85, 1.9, mix((.77, .29, .012), (1, .81, .098),
         sat(.39+.33*b+.23*a+.13*layer-.57*(g > .86))), .45, .085*b+.032*layer)

    u, v = local(7.3, 11.1, -.25)
    leaf = np.sin(2.9*u+1.8*np.sin(v*.91)+5*a)
    food(u, v, 7.45, 6.7, 3.0, mix((.006, .032, .004), (.136, .325, .023),
         sat(.15+.32*leaf+.32*b+.23*a)), .34, .157*b+.149*leaf)

    u, v = local(13.3, 1.2, .32)
    stripe = np.cos(1.43*u+.095*v*v+1.42*b+1.1*a)
    food(u, v, 7.5, 5.8, 4.0, mix((1, .822, .684), (.91, .082, .033),
         sat(.33+.42*stripe+.49*(b-.5)+.38*(v > 2.9))), .32, .085*g+.049*stripe)

    u, v = local(-12.4, -.74, -.04)
    gills = np.sin(3.8*u+.065*u*v+1.8*a)
    food(u, v, 8.15, 4.83, 3.1, mix((.075, .015, .004), (.509, .226, .073),
         sat(.14+.24*b+.15*gills+.48*(v < .9-.033*u*u))), .39, .065*gills+.13*b)

    u, v = local(-9.18, -10.3, .33)
    rind = sat((np.hypot(u/7.8, v/7.1)-.68)*5)*sat(.64+.12*u+.05*v)
    seeds = np.zeros_like(u)
    for angle in (0, tau/3, 2*tau/3):
        along = u*cos(angle)+v*sin(angle)
        across = v*cos(angle)-u*sin(angle)
        seeds += np.exp(-((along-2.9)/1.47)**2-(across/.46)**2)
    flesh = mix((.39, .57, .079), (.847, .95, .488), sat(.37+.46*a-.18*(b > .76)+.66*seeds))
    food(u, v, 7.5, 7.0, 6.5, mix(flesh, (.022, .211, .018), rind),
         .30, .056*b+.047*rind)

    u, v = local(1.7, -13.6, .41)
    food(u, v, 6.25, 6.0, 2.45, mix((.768, .302, .001), (.995, .675, .016),
         sat(.42+.18*b+.33*a)), .32, .035*b+.055*a)

    u, v = local(4.2, -3.7, -.50)
    v = v-.87*np.sin(.42*u)
    ribbon = np.sin(2.65*v+2.4*a)
    food(u, v, 11.45, 4.36, 2.97, mix((.154, .045, .011), (.651, .321, .117),
         sat(.32+.22*ribbon+.18*g+.25*a)), .35, .083*ribbon+.063*a)

    distance = np.maximum(best, np.hypot(px, py)-19.7)
    border = np.exp(-2.9*np.minimum(abs(distance), next_best-best))
    colour *= (1-.4*border+.11*(g-.5))[..., None]
    return colour, gloss+.082*b, .33+relief-.19*border, sat(.5-3.5*distance)


def cut(x, y, seed):
    colour, rough, height = rice(x, y, seed)
    tint, sheen, bump, mask = filling(x, y, seed+1)
    colour = mix(colour, tint, mask)
    rough += (sheen-rough)*mask
    height += (bump-height)*mask
    lip = sat(.5+4.5*(np.hypot(x, y)-26.15+.34*(noise(x, y, seed+9)-.5)))
    colour = mix(colour, (.014, .019, .008), lip)
    height += (.13+.07*noise(x/.55, y/.55, seed+4)-height)*lip
    return colour, rough, height


@lru_cache(maxsize=1)
def maps():
    """Author linear colour, roughness and tangent relief at the final texel density."""
    base = np.ones((SIZE, SIZE, 4), np.float32)
    normal = np.empty_like(base)
    height = np.empty((SIZE, SIZE), np.float32)
    grid = (np.arange(SIZE, dtype=np.float32)+.5)/SIZE

    def place(region, field, du, dv):
        tint, rough, h = field
        dy, dx = np.gradient(h, dv, du)
        vec = np.stack((-dx, -dy, np.ones_like(dx)), axis=-1)
        vec /= np.linalg.norm(vec, axis=-1, keepdims=True)
        base[region][..., :3] = sat(tint)
        normal[region][..., :3] = .5+.5*vec
        normal[region][..., 3] = rough
        height[region] = h

    split = round(.572*SIZE)
    s, z = np.meshgrid((grid-.017)*WRAP/.966, (grid[:split]-.016)*98/.54+1)
    place(np.s_[:split, :], seaweed(s, z), WRAP/(SIZE*.966), 98/(SIZE*.54))
    for top in (True, False):
        cells = np.s_[:SIZE//2] if top else np.s_[SIZE//2:]
        x, y = np.meshgrid((grid[cells]-(.25 if top else .75))/CAP_SCALE,
                           (grid[split:]-.782)/CAP_SCALE)
        pitch = 1/(SIZE*CAP_SCALE)
        place(np.s_[split:, cells], cut(x, y if top else -y, 72 if top else 96), pitch, pitch)
    return base, normal, height


def sushi_material():
    mat = bpy.data.materials.new("Rice, nori and seven fillings")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    base, relief, _ = maps()

    def image_node(name, pixels):
        image = bpy.data.images.new(name, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
        image.colorspace_settings.name = "Non-Color"
        image.alpha_mode = "CHANNEL_PACKED"
        image.pixels.foreach_set(pixels.ravel())
        image.update()
        node = nt.nodes.new("ShaderNodeTexImage")
        node.image = image
        nt.links.new(uv.outputs[0], node.inputs["Vector"])
        return node

    colour = image_node("Cut ingredients and roasted nori", base)
    detail = image_node("Grain relief and roughness", relief)
    bump = nt.nodes.new("ShaderNodeNormalMap")
    bump.space = "TANGENT"
    bump.uv_map = "UVMap"
    nt.links.new(colour.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(detail.outputs["Alpha"], bsdf.inputs["Roughness"])
    nt.links.new(detail.outputs["Color"], bump.inputs["Color"])
    nt.links.new(bump.outputs[0], bsdf.inputs["Normal"])
    return mat


def disk(x, y, top):
    return (.25 if top else .75)+x*CAP_SCALE, .782+y*CAP_SCALE*(1 if top else -1)


def surface(low=False):
    # Both cuts, the curved rim and the overlap of the nori share one skin.
    # The three closely spaced columns at the back form the lip of the sheet.
    n = 24 if low else 44
    angles = [0, .012, .031] + [tau*i/n for i in range(1, n)] + [tau-.021]
    width = len(angles)
    caps = [6.6, 12.3, 17.9, 20.4, 23.6, 25.74, 26.47, 27.12]
    wall = [1.62, 24, 50, 76, 98.38]
    if low:
        caps = caps[1:]
        wall = wall[::2]
    _, _, relief = maps()
    points, faces, uv = [], [], []

    def rim(a, z):
        if a == 0:
            return -.06*abs(sin(pi*z/50))
        if a == .012:
            return -.66
        if a == .031:
            return -.41
        if abs(z-50) < .01 and abs(sin(2*a)) < .001:
            return 0
        return -.22+.096*sin(7*a+z*.047)+.076*cos(13*a-z*.13)+.039*sin(5*a+z*.105)

    def end(radius, a, top):
        r = radius+max(0, (radius-25)/2.42)*rim(a, 0)
        x, y = -r*sin(a), r*cos(a)
        u, v = disk(x, y, top)
        h = relief[int(v*SIZE), int(u*SIZE)]
        depth = max(0, .65-1.32*h)
        if radius == 27.12:
            depth = 1+.067*cos(11*a)
        elif radius == 26.47:
            depth = .61+.11*sin(7*a)
        elif radius == 25.74:
            depth = .72-.72*h
        elif not top and radius in (20.4, 23.6):
            depth = 0
        elif not top:
            depth = .11+.75*depth
        return x, y, 100-depth if top else depth

    points.append(end(0, 0, False))
    for r in caps:
        points.extend(end(r, a, False) for a in angles)
    for z in wall:
        for a in angles:
            radius = 27.5+rim(a, z)
            angle = a+.016*sin(tau*z/100)*max(0, 1-min(a, tau-a)/.68)**2
            points.append((-radius*sin(angle), radius*cos(angle), z))
    for r in reversed(caps):
        points.extend(end(r, a, True) for a in angles)
    points.append(end(0, 0, True))

    def add(indices, top):
        faces.append(indices)
        uv.append([disk(*points[k][:2], top) for k in indices])

    strip = [1]+wall+[99]
    rows = len(caps)*2+len(wall)
    for i in range(width):
        j = (i+1) % width
        add((0, 1+j, 1+i), False)
        for row in range(rows-1):
            a = 1+row*width
            face = (a+i, a+j, a+width+j, a+width+i)
            step = row-(len(caps)-1)
            if 0 <= step < len(strip)-1:
                u = .017+.966*angles[i]/tau
                v = .017+.966*(angles[j] if j else tau)/tau
                p, q = [.016+.54*(z-1)/98 for z in strip[step:step+2]]
                faces.append(face)
                uv.append([(u, p), (v, p), (v, q), (u, q)])
            else:
                add(face, step > 0)
        last = 1+(rows-1)*width
        add((last+i, last+j, len(points)-1), True)
    return points, faces, uv


def roll(mat, low=False):
    points, faces, _ = surface(low)
    bm = bmesh.new()
    vertices = [bm.verts.new(tuple(.001*x for x in p)) for p in points]
    for face in faces:
        bm.faces.new([vertices[i] for i in face])
    return new_mesh_object("Ehomaki", bm, mat, auto_smooth_deg=46, weighted_normal=False)


def build():
    return {"objects": [roll(sushi_material())]}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv = surface(low)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    by_face = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    for f in mesh.polygons:
        chart = by_face[frozenset(f.vertices)]
        for loop, vertex in zip(f.loop_indices, f.vertices):
            for layer in mesh.uv_layers:
                layer.data[loop].uv = chart[vertex]


def layout_lod1_uv0(lod1_objs):
    # Resample the section instead of collapsing the narrow overlap or
    # interpolating baked rice into the nori strip.
    target = lod1_objs[0]
    reduced = roll(target.data.materials[0], low=True)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, low=True)
