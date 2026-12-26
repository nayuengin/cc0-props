"""A lidded New Year's soup bowl turned from two hollow sections."""
from math import cos, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object

PROP_META = {
    "id": "lacquer-zoni-bowl", "category": "new-year", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "青海波の蓋付き雑煮椀", "name_en": "Lidded Zoni Bowl with Gold Waves",
    "tags": ["正月", "雑煮", "お雑煮", "雑煮椀", "汁椀", "漆器", "朱塗り", "青海波", "蓋", "和食器",
             "new year", "zoni", "ozoni", "soup bowl", "lacquerware", "seigaiha", "wave"],
    "description_ja": "朱塗りの雑煮椀に、金の青海波と二筋の縁取りをあしらいました。直径12.2cmで、丸い蓋には輪形のつまみが付いています。",
    "description_en": "A 12.2 cm vermilion soup bowl for New Year zoni. The fitted lid has a raised ring grip, and gold waves and twin bands encircle the bowl.",
    "collider_mode": "grounded_convex", "studio_backdrop": (.37, .33, .285),
    "closeup_targets": [
        ("Wave crests", (0, -.054, .036), (.026, -.089, .012)),
        ("Seated lip", (-.032, -.045, .081), (-.054, -.068, .022)),
        ("Ring grip", (0, 0, .11), (.025, -.034, .06)),
        ("Undercut foot", (0, -.011, .005), (.039, -.046, -.054)),
    ],
    "cross_sections": [("Foot, bowl and fitted lid", "X", 0), ("Ring wall", "Y", .012)],
}

SIZE = PROP_META["tex_res"]

# Radius, height in mm and height along the unrolled print in pixels.
# The raised foot is open underneath. The lid bears on the bowl at r=58.6
# and its inner lip extends 4.4 mm into the opening without touching the wall.
BOWL = [
    (21.8, 9.5, 218), (22.9, 8.25, 222), (23.44, .81, 243), (24.2, 0, 246),
    (26.23, 0, 251), (27, .91, 254), (26.9, 11.8, 285), (35, 15.1, 309),
    (42.5, 20, 335), (49, 27, 363), (54, 36, 393), (57.5, 46.3, 425),
    (59.7, 60, 465), (61, 81.05, 526), (60.52, 82, 529), (57.7, 82, 537),
    (57.2, 81.25, 540), (56.4, 63, 558), (52, 38, 584), (42.5, 25.5, 600),
    (31, 19, 615), (21, 17.4, 625),
]
LID = [
    (18, 98, 650), (37, 91.6, 671), (49.5, 84, 686), (52.4, 77.6, 693),
    (55.3, 77.6, 697), (56, 78.6, 699), (56, 82.15, 706), (58.6, 82, 714),
    (58.82, 82.48, 717), (56.2, 84.3, 728), (51.2, 89.9, 752), (44.3, 94.6, 779),
    (35.3, 98.6, 811), (26.3, 101.3, 842), (22.42, 102.4, 858), (23.52, 104.6, 870),
    (24.35, 113.15, 918), (23.65, 114, 924), (20.91, 114, 939),
    (20.15, 113.1, 945), (19.45, 105.67, 983), (17.91, 105, 992),
]


def sections(low=False):
    for part, rows in enumerate((BOWL, LID)):
        span = range(6, 14) if part else range(7, 17)
        omit = (1, 12) if part else (1, 7, 19)
        yield [(r, z, v, (12 if low else 16)*(2 if i in span else 1))
               for i, (r, z, v) in enumerate(rows) if not low or i not in omit]


def vessel(low=False):
    points, faces, charts = [], [], []
    for part, rows in enumerate(sections(low)):
        rings = []
        for r, z, v, n in rows:
            rings.append(list(range(len(points), len(points)+n)))
            points.extend((-r*sin(tau*k/n), r*cos(tau*k/n), z) for k in range(n))

        for i, (a, b) in enumerate(zip(rings, rings[1:])):
            # Join concentric rings at matching angles. Extra samples are
            # concentrated on the large curves and the two mating rims.
            n, m = len(a), len(b)
            v0, v1 = rows[i][2], rows[i+1][2]
            p = q = 0
            while p < n or q < m:
                advance = (p+1)*m-(q+1)*n
                face = [(a[p % n], p/n, v0)]
                if advance <= 0:
                    p += 1
                    face.append((a[p % n], p/n, v0))
                if advance >= 0:
                    face.append((b[(q+1) % m], (q+1)/m, v1))
                face.append((b[q % m], q/m, v1))
                q += int(advance >= 0)
                faces.append(tuple(k for k, t, v in face))
                charts.append([((16+992*t)/SIZE, v/SIZE) for k, t, v in face])
        for top in (False, True):
            ring = rings[-1] if top else rings[0]
            r, z, v, n = rows[-1] if top else rows[0]
            pole = len(points)
            points.append((0, 0, z))
            cx = 128+256*(2*part+int(top))
            for k in range(n):
                tri = (ring[k-1], ring[k], pole)
                if not top:
                    tri = tri[::-1]
                faces.append(tri)
                charts.append([((cx+82*points[j][0]/r)/SIZE,
                                (104+82*points[j][1]/r*(1 if top else -1))/SIZE) for j in tri])
    return points, faces, charts


def seigaiha(u, v):
    """Occlude each bank of concentric arcs with the next, nearer bank."""
    x, y = (u-16)*(336/992), (v-393)/2.95
    waves = np.zeros_like(x)
    for spacing, shift, height in [(84, 0, -4.1), (28, 14, -12.7), (28, 0, -21.4)]:
        across = (x+spacing/2-shift) % spacing-spacing/2
        radius = np.hypot(across, y-height)
        ink = np.zeros_like(radius)
        for r, weight in ((19.4, .77), (14.95, .6), (10.52, .57), (6.18, .52)):
            ink = np.maximum(ink, np.clip(.5+2.92*(weight-abs(radius-r)), 0, 1))
        waves = np.where(radius < 20.4, ink, waves)
    return waves*np.clip((y+12.25)*2.95, 0, 1)


def lacquer_maps():
    y, x = np.mgrid[:SIZE, :SIZE].astype(np.float32)+.5
    grain = np.random.default_rng(221).random((SIZE, SIZE), dtype=np.float32)-.5
    gold = np.zeros_like(y)
    band = np.s_[351:450, :]
    gold[band] = seigaiha(x[band], y[band])
    for v, width in [(498.3, 3.05), (513.8, 3.95)]:
        gold = np.maximum(gold, np.clip(width+.5-abs(y-v), 0, 1))
    # Darker lacquer around the foot and deep within the grip. Let the
    # colour follow the turned sections rather than painting on highlights.
    strength = np.interp(y, [0, 202, 285, 338, 460, 530, 700, 788, 919, 940, 983],
                         [.62, .62, .66, .92, 1, .89, .82, .96, 1, .92, .62]).astype(np.float32)
    strength += .021*grain+.004*np.sin(.97*y+.5*np.sin(tau*(x-16)*5/992))
    colour = strength[..., None]*np.array((.428, .0145, .0067), np.float32)
    dust = (.94+.11*grain)[..., None]*np.array((.971, .571, .136), np.float32)
    colour += gold[..., None]*(dust-colour)
    dy, dx = np.gradient(.135*gold+.011*grain)
    normal = np.stack((-dx, -dy, np.ones_like(dx)), axis=-1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    rough = .215+.015*grain+gold*(.091+.076*grain)
    return np.dstack((colour, .685*gold)), np.dstack((.5+.5*normal, rough))


def lacquer():
    mat = bpy.data.materials.new("Vermilion lacquer and gold powder")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    normal = nt.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "UVMap"
    nt.links.new(normal.outputs[0], bsdf.inputs["Normal"])
    for pixels, channel, socket in zip(lacquer_maps(), ("Metallic", "Roughness"),
                                       (bsdf.inputs["Base Color"], normal.inputs["Color"])):
        image = bpy.data.images.new("Zoni "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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


def bowl(mat, low=False):
    points, faces, _ = vessel(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    return new_mesh_object("Zoni", bm, mat, auto_smooth_deg=48, weighted_normal=False)


def build():
    return {"objects": [bowl(lacquer())]}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv = vessel(low)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    charts = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    for f in mesh.polygons:
        chart = charts[frozenset(f.vertices)]
        for loop, vertex in zip(f.loop_indices, f.vertices):
            for layer in mesh.uv_layers:
                layer.data[loop].uv = chart[vertex]


def layout_lod1_uv0(lod1_objs):
    target = lod1_objs[0]
    reduced = bowl(target.data.materials[0], low=True)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, low=True)
