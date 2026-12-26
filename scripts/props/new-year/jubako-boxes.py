"""Three fitted lacquer trays and a rebated lid. All section dimensions are in mm."""
from math import cos, pi, sin

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object

PROP_META = {
    "id": "jubako-boxes", "category": "new-year", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "松葉蒔絵の三段重", "name_en": "Three-Tier Jubako with Gold Pine Needles",
    "tags": ["正月", "お正月", "おせち", "重箱", "三段重", "漆器", "蒔絵", "松葉", "和食器",
             "new year", "osechi", "jubako", "lacquerware", "bento box", "maki-e", "pine"],
    "description_ja": "黒塗りの三段重に金の松葉を散らし、段の間に細く朱を差しました。一辺18.2cmの角形で、おせちを囲む食卓に置けます。",
    "description_en": "A stack of three square lacquer trays with a fitted lid, gold pine sprays and fine vermilion rims. Each tray measures 18.2 cm across.",
    "collider_mode": "grounded_convex", "studio_backdrop": (.40, .345, .30),
    "closeup_targets": [
        ("Pine needles", (.037, -.091, .136), (.033, -.113, .021)),
        ("Lid and upper lip", (-.074, -.081, .169), (-.063, -.086, .045)),
        ("Stacking shoulders", (.089, -.047, .056), (.084, -.044, .015)),
        ("Recessed foot", (-.065, -.068, .002), (-.022, -.084, -.058)),
    ],
    "cross_sections": [("Nested trays and lid", "X", 0), ("Corner clearances", "Y", -.083)],
}

SIZE = PROP_META["tex_res"]

# Half width, height from the seating plane, ordinate on the unrolled atlas.
# The rounded-square curves all share the same four corner centres. The male
# register projects 3 mm into the well with 0.58 mm clearance on the flats.
REGISTER = [(84.9, -3, 0), (85.62, -2.32, 2), (85.62, .13, 7),
            (87.8, 0, 10), (89.6, .13, 13), (90.56, .56, 15), (91, 1.5, 17)]
FOOT = [(86.9, 0, 0), (88, .58, 2), (88.3, 1.28, 4), (88.3, 4.52, 10),
        (89.6, 4.52, 13), (90.56, 4.95, 15), (91, 5.89, 17)]
TRAY = [(91, 53.66, 116), (90.77, 54.85, 119), (90.05, 55.67, 121),
        (89.1, 56, 123), (86.84, 56, 128), (86.2, 55.35, 130),
        (86.2, 8, 157), (85.72, 6.73, 159), (84.4, 6.1, 162)]
LID = [(91, 7.9, 30), (90.58, 9.47, 33), (89.64, 10.72, 36),
       (88.26, 11.55, 39), (86.3, 11.88, 43), (83.8, 12, 48)]


def stack(low=False):
    verts, faces, charts = [], [], []
    div = 2 if low else 3
    width = 4*(div+1)
    for tier in range(4):
        lid = tier == 3
        rows = (FOOT if tier == 0 else REGISTER) + (LID if lid else TRAY)
        if low:
            rows = [row for k, row in enumerate(rows) if k not in (1, 5, 8, 10 if lid else 9, 14)]
        start = len(verts)
        coords = []
        for a, z, v in rows:
            for side, (cx, cy) in enumerate(((-82.5, 82.5), (-82.5, -82.5),
                                             (82.5, -82.5), (82.5, 82.5))):
                for k in range(div+1):
                    angle = (side+1+k/div)*pi/2
                    verts.append((cx+(a-82.5)*cos(angle), cy+(a-82.5)*sin(angle), z+56*tier))
                    coords.append((16+248*side+18*k/div, 12+184*tier+v))

        for row in range(len(rows)-1):
            for k in range(width):
                i, j = row*width+k, row*width+(k+1) % width
                quad = (i, j, j+width, i+width)
                faces.append(tuple(start+p for p in quad))
                charts.append([((1008 if k == width-1 and p in (j, j+width) else coords[p][0])/SIZE,
                                coords[p][1]/SIZE) for p in quad])

        # The eight disjoint planar charts give the exposed top and underside
        # the greatest density. Use centre fans to avoid skinny corner ears.
        for top in (False, True):
            ring = start+width*(len(rows)-1) if top else start
            centre = len(verts)
            verts.append((0, 0, verts[ring][2]))
            if top and lid:
                u, v, scale = 180, 820, 1.90
            elif not top and tier == 0:
                u, v, scale = 488, 820, 1.43
            else:
                index = 2*tier+int(top)-1
                u, v, scale = 697+124*(index % 3), 731+178*(index//3), .64
            for i in range(width):
                tri = (ring+i, ring+(i+1) % width, centre)
                if not top:
                    tri = tri[::-1]
                faces.append(tri)
                charts.append([((u+verts[p][0]*scale)/SIZE,
                                (v+verts[p][1]*scale*(1 if top else -1))/SIZE) for p in tri])
    return verts, faces, charts


def gilding(tier, side):
    """Draw tapered, gently bowed pine needles and irregular gold flakes."""
    rng = np.random.default_rng(842+13*tier+side)
    x, y = np.meshgrid(np.arange(496, dtype=np.float32)*.5+.25,
                       np.arange(368, dtype=np.float32)*.5+.25)
    ink = np.zeros_like(x)

    def stroke(cx, cy, angle, length, bow, radius):
        along = (x-cx)*cos(angle)+(y-cy)*sin(angle)
        cross = (y-cy)*cos(angle)-(x-cx)*sin(angle)
        t = np.clip(along/length, 0, 1)
        d = np.hypot(cross-bow*4*t*(1-t), along-length*t)
        np.maximum(ink, np.clip(.5+2*(radius*(1-.72*t*t)-d), 0, 1), out=ink)

    # The order around the perimeter is left, front, right, back.
    sprays = {
        (0, 1): (86, 48, .10, .95), (1, 1): (77, 48, .16, 1.06),
        (2, 1): (178, 49, .065, 1.02), (0, 2): (118, 46, .03, 1.04),
        (1, 2): (191, 47, -.09, .85), (1, 0): (55, 46, .06, .82),
        (2, 0): (58, 52, -.07, .89),
    }
    if (tier, side) in sprays:
        cx, cy, tilt, scale = sprays[tier, side]
        for i in range(19):
            angle = -.12+i*.185+tilt+rng.uniform(-.032, .032)
            length = (46+13*cos(angle)**2)*rng.uniform(.81, 1.05)*scale
            stroke(cx+rng.uniform(-2.5, 2.5), cy+rng.uniform(-1, 2), angle, length,
                   rng.uniform(-1.1, 2.7)+1.6*cos(angle), rng.uniform(.99, 1.33))
        stroke(cx+19, cy+8, pi+.38+tilt, 79*scale, -4.1, 1.35)
        stroke(cx-19, cy+6, -.39+tilt, 53*scale, -3.5, 1.12)
        stroke(cx-24, cy-9, .32+tilt, 75*scale, 1.55, 1.06)

    if side < 3:
        start = [(145, 36, 1), (145, 48, 1), (54, 51, 1)][tier] if side == 1 else (
            (184, 49, -1) if side == 0 else (35 if not tier else 73, 29, 1))
        for step in range(8):
            u = start[0]+start[2]*(step*9.8+rng.uniform(-6, 6))
            v = start[1]+step*6.1+rng.uniform(-11, 10)
            radius = (1.23, 2.55, .95, 1.46, 1, 3, .98, 1.67)[step]
            d = np.hypot(x-u, (y-v)*.93)-radius
            np.maximum(ink, np.clip(.5-2*d, 0, 1), out=ink)
    return ink.reshape(184, 2, 248, 2).mean(axis=(1, 3))


def lacquer_maps():
    rng = np.random.default_rng(196)
    grain = rng.random((SIZE, SIZE), dtype=np.float32)-.5
    y, x = np.mgrid[:SIZE, :SIZE].astype(np.float32)+.5
    metal = np.zeros_like(x)
    vermilion = np.zeros_like(x)
    for tier in range(3):
        v = 12+184*tier
        for side in range(3):
            u = 16+248*side
            metal[v:v+184, u:u+248] = gilding(tier, side)
        # Red rim continues all the way into the tray.
        vermilion[v+117:v+170] = 1
    vermilion[:23] = 1
    vermilion[600:603] = 1
    vermilion[646:986, 630:] = 1
    vermilion[680:960, 350:627] = 1
    black = np.array((.0088, .0067, .006), np.float32)
    red = np.array((.493, .017, .006), np.float32)
    gold = np.array((.976, .576, .117), np.float32)
    colour = black+(red-black)*vermilion[..., None]
    colour += (gold*(.936+.12*grain[..., None])-colour)*metal[..., None]
    colour *= (1+.014*grain+.009*np.sin(.117*y+.23*np.cos(.035*x)))[..., None]
    rough = .222+.022*grain+.019*vermilion+metal*(.068+.098*grain)
    dy, dx = np.gradient(.074*metal+.011*grain)
    normal = np.stack((-dx, -dy, np.ones_like(dx)), axis=-1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    return np.dstack((colour, .72*metal)), np.dstack((.5+.5*normal, rough))


def lacquer():
    mat = bpy.data.materials.new("Black lacquer and sprinkled gold")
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
        image = bpy.data.images.new("Jubako "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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


def trays(mat, low=False):
    points, faces, _ = stack(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Jubako", bm, mat, auto_smooth_deg=52)
    apply_all_modifiers(obj)
    return obj


def build():
    return {"objects": [trays(lacquer())]}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv = stack(low)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    charts = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    for f in mesh.polygons:
        chart = charts[frozenset(f.vertices)]
        for loop, vertex in zip(f.loop_indices, f.vertices):
            for layer in mesh.uv_layers:
                layer.data[loop].uv = chart[vertex]


def layout_lod1_uv0(lod1_objs):
    target = lod1_objs[0]
    reduced = trays(target.data.materials[0], low=True)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, low=True)
