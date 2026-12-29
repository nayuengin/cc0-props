"""A stoneware butter keeper with a pinched lid pull and a slip line. CC0 1.0."""

from math import cos, pi, radians, sin

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief
from pipeline.turned_vessel import layout_uv0

PROP_META = {
    "id": "ceramic-butter-dish",
    "name_ja": "陶器のバターケース",
    "description_ja": "生成りの受け皿と、つまみの付いたふたの組み合わせ。ふたの裾に青い線が一本入っている。",
    "name_en": "Ceramic Butter Dish",
    "description_en": "A cream stoneware tray and a domed lid with a sculpted grip. A single blue line circles the base of the lid.",
    "category": "kitchen",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["バターケース", "バター皿", "バター", "陶器", "食器", "ふた", "キッチン", "朝食",
             "butter dish", "butter keeper", "ceramic", "stoneware", "tray", "lid", "kitchen", "breakfast"],
    "collider_mode": "compound",
    "studio_backdrop": (.222, .278, .296),
    "closeup_targets": [
        ("Ground", (.050, -.050, .008), (.048, -.122, .003)),
        ("Grip", (0, -.005, .089), (.052, -.168, .048)),
        ("Stripe", (-.055, -.045, .030), (-.062, -.093, .042)),
        ("Seat", (.070, .024, .020), (.050, .024, .114)),
    ],
    "cross_sections": [("Crown", "Y", 0), ("Skirt", "X", 0)],
}

# Each run starts on the underside. Half-widths, corner radius, z (mm),
# then the angle of the meridian normal above the outward horizontal.
LAND = [(66.2, 42.2, 10.2), (69.3, 45.3, 13.3)]
TRAY = [
    (66, 43, 8, 3, -90), (67.4, 44.4, 9.4, 2.3, -145),
    (67.9, 44.9, 9.9, .6, -151), (68.6, 45.6, 10.6, 0, -110),
    (73.25, 50.25, 15.25, 0, -68), (74, 51, 16, .75, -22),
    (74, 51, 16, 5.4, 0), (74, 51, 16, 6, -38),
    (77.8, 54, 16, 7.2, -57), (81.3, 57.3, 16, 10.6, -34),
    (85.65, 61.65, 16, 19.9, -21), (86, 62, 16, 21.25, 0),
    (85.195, 61.195, 15.195, 23.195, 45), (83.25, 59.25, 13.25, 24, 90),
    (81.305, 57.305, 11.305, 23.195, 135), (80.5, 56.5, 10.5, 21.25, 152.3),
    (76, 52, 15, 14.3, 133), (72, 48, 14.5, 12, 122),
    (71.4, 47.4, 15.4, 11.55, 107), (70.6, 46.6, 14.6, 11.55, 73),
    (70, 46, 14, 12, 72), (*LAND[1], 12, 90), (*LAND[0], 12, 90),
]
LID = [
    (51, 27, 3, 77.5, -90), (55.75, 31.75, 6.5, 76.227, -120),
    (59.227, 35.227, 8.7, 72.75, -150), (60.5, 36.5, 9.5, 68, -175),
    (65.5, 41.5, 9.5, 12.7, -175), (*LAND[0], 12, -112),
    (*LAND[1], 12, -68), (70, 46, 14, 12.7, 4),
    (65, 41, 14, 68, 5.16), (64.156, 40.156, 13.55, 72.788, 20),
    (61.725, 37.725, 12.2, 77, 40), (58, 34, 10.5, 80.124, 60),
    (54.623, 30.623, 8.7, 81.523, 75), (51, 27, 7.5, 82, 90),
]
# The root is the continuation of the crown, followed by a concave R4
# blend and the finger impressions. Last pair = depth and vertical slope.
GRIP = [
    (28, 12, 8, 82, 90, 0, 0),
    (26, 10, 6, 82.536, 60, 0, 0),
    (24.536, 8.536, 4.536, 84, 30, 0, 0),
    (24, 8, 4, 86, 4, 0, 0),
    (23.75, 8, 4, 87.6, 3, .85, .65),
    (23.5, 8, 4, 89.6, 4, 1.5, 0),
    (23.17, 8, 4, 92, 4, .84, -.58),
    (23, 8, 4, 93.5, 7, 0, 0),
    (22.25, 7.33, 3.8, 95.75, 32, 0, 0),
    (20.2, 5.75, 3, 97.397, 61, 0, 0),
    (17.4, 3.5, 2.4, 98, 90, 0, 0),
]


def contour(row, q):
    """Transfer two corner samples per end into the long faces of the pull."""
    w, d, r, z, angle, *pinch = row
    pts, normals = [], []
    steps = q // 2 if pinch else q
    for side in range(4):
        sx, sy = (1 if side in (0, 3) else -1), (1 if side < 2 else -1)
        for j in range(steps + 1):
            t = (side + j / steps) * pi / 2
            x, y = cos(t), sin(t)
            pts.append((sx * (w-r) + r*x, sy * (d-r) + r*y, z))
            a = radians(angle)
            normals.append((x*cos(a), y*cos(a), sin(a)))
        if pinch and side in (0, 2):
            depth, slope = pinch
            for u in ((.84, .33, -.33, -.84) if q == 4 else (.36, -.36)):
                f = .32 if abs(u) > .8 else 1.
                pts.append((sx*u*(w-r), sy*(d-depth*f), z))
                a = radians(angle)
                normals.append((-sx*u*depth*.145, sy*cos(a), sin(a)+f*slope))
    return pts, normals


def pathway(rows):
    profile = np.array([((x+y)/2, z) for x, y, _, z, *_ in rows])
    return np.r_[0., np.cumsum(np.linalg.norm(np.diff(profile, axis=0), axis=1))]


def levels(rows, first, last, low, high):
    arc = pathway(rows)
    return low + (high-low)*(arc-arc[first])/(arc[last]-arc[first])


RIM_V = levels(TRAY, 0, 16, 389, 502)
INSIDE_V = levels(LID, 1, 6, 218, 361)
OUTSIDE_V = levels(LID, 6, 10, 16, 190)
GRIP_V = levels(GRIP, 0, 8, 530, 582)


def stoneware(cover, coarse):
    q = 2 if coarse else 4
    size = 4*(q+1)
    points, normals, faces, atlas = [], [], [], []

    def triangle(a, b, c, uv):
        faces.append((a, b, c))
        atlas.extend(uv)

    def plane(i, center, scale):
        x, y, _ = points[i]
        return center[0]+x*scale[0], center[1]+y*scale[1]

    def cap(start, bottom, center, scale):
        n = len(points)
        points.append((0, 0, points[start][2]))
        normals.append((0, 0, -1 if bottom else 1))
        for i in range(size):
            a, b = start+i, start+(i+1)%size
            if bottom:
                a, b = b, a
            triangle(n, a, b, (center, plane(a, center, scale), plane(b, center, scale)))

    def ring(row, steps=q):
        p, n = contour(row, steps)
        points.extend(p)
        normals.extend(n)

    def flat(row, center, scale, reverse=False):
        ring(row)
        a = len(points)-2*size
        b = a+size
        for i in range(size):
            j = (i+1)%size
            quad = (a+i, a+j, b+j, b+i)
            tex = [plane(k, center, scale) for k in quad]
            # Reverse the diagonal on the tray to reproduce the lid's land exactly.
            for x, y, z in (((0, 1, 3), (1, 2, 3)) if reverse else ((0, 1, 2), (0, 2, 3))):
                triangle(quad[x], quad[y], quad[z], (tex[x], tex[y], tex[z]))

    def wrap(rows, indices, v, sample, left=16, right=1008):
        path = contour(rows[sample], q)[0]
        arc = np.r_[0., np.cumsum(np.linalg.norm(np.diff(path+[path[0]], axis=0), axis=1))]
        u = left+(right-left)*arc/arc[-1]

        def strip(start, coords, level):
            return [(start+i%(len(coords)-1), (x, v[level])) for i, x in enumerate(coords)]

        lower = strip(len(points)-size, u, indices[0])
        for b in indices[1:]:
            # Only the uninterrupted striped wall needs extra corner samples.
            fine = rows is LID and b in (7, 8) and not coarse
            coords = u
            if fine:
                mids = [(u[i]+u[i+1])/2 for i in range(size) if i%(q+1) < q]
                coords = sorted([*u, *mids])
            upper = strip(len(points), coords, b)
            ring(rows[b], 2*q if fine else q)
            # Join in perimeter order by edge midpoint. Equal steps use the land diagonal.
            edges = [(x[0]+y[0], side) for side, run in enumerate((upper, lower))
                     for (_, x), (_, y) in zip(run, run[1:])]
            i = j = 0
            for _, bottom in sorted(edges):
                nxt = lower[i+1] if bottom else upper[j+1]
                verts, tex = zip(lower[i], nxt, upper[j])
                triangle(*verts, tex)
                if bottom:
                    i += 1
                else:
                    j += 1
            lower = upper

    if cover:
        ring(LID[0])
        flat(LID[1], (164, 617), (2.6, -2.6))
        wrap(LID, [1, 3, 4, 5, 6] if coarse else range(1, 7), INSIDE_V, 4)
        wrap(LID, [6, 7, 8, 10] if coarse else range(6, 11), OUTSIDE_V, 8)
        for row in ([LID[11], LID[13]] if coarse else LID[11:]):
            flat(row, (495, 617), (2.29, 2.29))
        flat(GRIP[0], (495, 617), (2.29, 2.29))
        wrap(GRIP, [0, 2, 3, 5, 7, 8] if coarse else range(9), GRIP_V, 2, 681, 1008)
        for row in (GRIP[10:] if coarse else GRIP[9:]):
            flat(row, (844, 674), (3.7, 3.7))
        cap(0, True, (164, 617), (2.6, -2.6))
        cap(len(points)-size-1, False, (844, 674), (3.7, 3.7))
    else:
        ring(TRAY[0])
        rim = [0, 2, 3, 4, 5, 7, 9, 11, 13, 15, 16] if coarse else range(17)
        wrap(TRAY, rim, RIM_V, 9)
        for i in range(17, len(TRAY)):
            flat(TRAY[i], (753, 873), (2.94, 2.56), i == len(TRAY)-1)
        cap(0, True, (252, 873), (3.12, -3.12))
        cap(len(points)-size-1, False, (753, 873), (2.94, 2.56))

    return np.array(points), np.array(normals), faces, np.array(atlas)


def make_part(cover, coarse, material):
    points, normals, faces, atlas = stoneware(cover, coarse)
    name = ("Cloche" if cover else "Tray") + ("_LOD1" if coarse else "")
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata((points*.001).tolist(), [], faces)
    mesh.materials.append(material)
    mesh.update()
    mesh.shade_smooth()
    normals /= np.linalg.norm(normals, axis=1)[:, None]
    mesh.normals_split_custom_set_from_vertices(normals.tolist())
    clay = mesh.uv_layers.new(name="Clay")
    clay.data.foreach_set("uv", (atlas/1024).astype(np.float32).ravel())
    return mesh


def glaze():
    # Work in texel centres. The slip line is periodic at the back corner.
    rng = np.random.default_rng(31457)
    v, u = np.mgrid[.5:1024:1, .5:1024:1].astype(np.float32)
    t = (u-16)*(2*pi/992)
    firing = (.018*np.sin(5*t+.016*v) + .012*np.sin(12*t-.009*v) +
              .008*np.sin(19*t+.084*v) + .007*np.cos(41*t-.123*v))
    grain = rng.standard_normal(v.shape, dtype=np.float32)
    # Iron inclusions with a diffuse fired halo and an irregular dark core.
    seed = rng.random(v.shape, dtype=np.float32)
    core = np.clip((seed-.993)*240, 0, 1)
    fleck = core.copy()
    for axis in (0, 1):
        for side in (-1, 1):
            fleck += np.roll(core, side, axis=axis)*(.20+.10*np.sin(24*t+v))
    fleck = fleck.clip(0, 1)
    slip = OUTSIDE_V[7]+(OUTSIDE_V[8]-OUTSIDE_V[7])*(np.array([27, 30.5])-12.7)/55.3
    brush = .155*np.sin(12*t)+.105*np.cos(37*t)+.056*np.sin(154*t)
    inset = np.minimum(v-slip[0]-brush, slip[1]-v+brush+.11*np.sin(64*t))
    band = np.clip(inset+.5, 0, 1)
    oxide = .038*np.sin(13*t+.42*v)+.039*np.sin(1.9*v+.82*np.sin(28*t))
    oxide -= .12*np.exp(-.46*inset**2)
    toe = np.minimum(v-RIM_V[1], RIM_V[7]-v+.23*np.sin(21*t))
    clay = np.clip(toe+.5, 0, 1)

    def tint(rgb):
        return ((np.array(rgb, np.float32)/255+.055)/1.055)**2.4

    def mix(a, b, f):
        return a+(b-a)*f[..., None]

    body = mix(tint((221, 213, 197)), tint((124, 110, 91)), .91*fleck)
    blue = tint((82, 99, 125))*(1+oxide[..., None])
    foot = tint((164, 132, 94))*(1+.077*grain-.21*fleck)[..., None]
    foot *= (1-.145*np.exp(-.25*(toe-1.15)**2))[..., None]
    rgb = mix(mix(body, blue, band), foot, clay)
    rgb *= (1+firing+.009*grain)[..., None]
    height = .006*grain-.031*fleck+.021*band+.09*grain*clay+.015*np.sin(26*t+.25*v)
    rough = .28-.03*band+.54*clay+.02*fleck+.18*firing+(.009+.026*clay)*grain
    return mat_relief("Fired stoneware", rgb, height, rough)


def build():
    material = glaze()
    objects = []
    for cover in (False, True):
        mesh = make_part(cover, False, material)
        obj = bpy.data.objects.new(mesh.name, mesh)
        bpy.context.collection.objects.link(obj)
        objects.append(obj)
    return {"objects": objects}


def layout_lod1_uv0(objects):
    material = objects[0].data.materials[0]
    for obj, cover in zip(objects, (False, True), strict=True):
        obj.modifiers.clear()
        obj.data = make_part(cover, True, material)
    layout_uv0(objects)

    # Both levels now share the baked shader. Leave the biscuit foot uncoated.
    nt = material.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    rough = bsdf.inputs["Roughness"].links[0].from_node
    rgba = np.empty((1024, 1024, 4), dtype=np.float32)
    rough.image.pixels.foreach_get(rgba.ravel())
    rgba[:, :, :3] = .35*(rgba[:, :, :1] < .55)
    rgba[:, :, 3] = 1
    mask = bpy.data.images.new("Stoneware coat", width=1024, height=1024, alpha=False)
    mask.colorspace_settings.name = "Non-Color"
    mask.pixels.foreach_set(rgba.ravel())
    mask.update()
    mask.pack()
    coat = nt.nodes.new("ShaderNodeTexImage")
    coat.image = mask
    nt.links.new(rough.inputs["Vector"].links[0].from_socket, coat.inputs["Vector"])
    nt.links.new(coat.outputs["Color"], bsdf.inputs["Coat Weight"])
    bsdf.inputs["Coat Roughness"].default_value = .19


def build_colliders(col):
    # Three convex envelopes meet at the tray rim and the lid crown.
    def hull(part, rows):
        bm = bmesh.new()
        for x, y, r, z, *_ in rows:
            for sx in (-1, 1):
                for sy in (-1, 1):
                    for i in range(3):
                        a = (i+.5)*pi/6
                        radius = r/cos(pi/12)
                        bm.verts.new((sx*(x-r+radius*cos(a))*.001,
                                      sy*(y-r+radius*sin(a))*.001, z*.001))
        bmesh.ops.convex_hull(bm, input=list(bm.verts))
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
        return new_mesh_object("UCX_ceramic-butter-dish_"+part, bm, col=col,
                               auto_smooth_deg=10, weighted_normal=False)

    return [hull("01", [TRAY[i] for i in (4, 5, 9, 10, 11, 12, 13)]),
            hull("02", [(69, 45, 14, 24), *LID[8:]]),
            hull("03", GRIP)]
