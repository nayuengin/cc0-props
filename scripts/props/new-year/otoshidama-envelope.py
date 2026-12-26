"""A closed paper packet with turned edges and a two-colour plum blossom print."""
from math import cos, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object
from pipeline.pbr_materials import mat_paper

PROP_META = {
    "id": "otoshidama-envelope", "category": "new-year", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "紅梅のお年玉袋", "name_en": "Plum Blossom Otoshidama Envelope",
    "tags": ["正月", "お年玉", "お年玉袋", "ぽち袋", "ポチ袋", "封筒", "梅", "和紙", "紅梅", "和風",
             "new year", "otoshidama", "pochi bukuro", "envelope", "gift", "plum blossom", "washi"],
    "description_ja": "生成りの和紙に紅梅と金・紅の帯をあしらった、縦12.5cmのぽち袋です。封を閉じた形で、裏に上下の折り返しと紙の合わせ目があります。",
    "description_en": "A 12.5 cm Japanese New Year gift envelope with a red plum blossom and two narrow bands. The closed packet rests on its folded flaps.",
    "collider_mode": "grounded_convex", "studio_backdrop": (.30, .31, .36),
    "closeup_targets": [
        ("Plum and stamens", (0, .021, .003), (.002, -.022, .067)),
        ("Printed edge", (.028, -.010, .002), (.031, -.012, .018)),
        ("Top flap and seam", (0, .044, .0002), (-.008, -.036, -.046)),
        ("Lower fold", (-.025, -.054, .0005), (-.018, .006, -.036)),
    ],
    "cross_sections": [("Folded ends", "X", .010), ("Long seam", "Y", 0)],
}

DENSITY = .00682  # atlas units per millimetre


def packet(low=False):
    # A single closed skin. The turned ends bear on the table. Across the
    # exposed back, a shallow asymmetric groove marks the lapped paper seam.
    xs = [20.75, 21.25, 21.72, 31.10, 31.55]
    seam = [(-.66, .34), (-.27, .38), (-.05, .55), (.16, .39), (.48, .34)]
    if low:
        xs = [20.75, 21.72, 31.10, 31.55]
        seam = [seam[i] for i in (0, 2, 4)]
    columns = [(-x, .34) for x in reversed(xs)] + seam + [(x, .34) for x in xs]
    back = []
    for x, z in columns:
        reach = max(abs(x)-21, 0)
        top, bottom = 43+1.68*reach, 44+1.58*reach
        end = 61.15 if abs(x) == 31.55 else 61.55
        stops = [(-end, 0), (-bottom-.26, 0), (-bottom-.09, .04),
                 (-bottom, .25), (-bottom+.12, .34), (-bottom+.55, z),
                 (top-.55, z), (top-.12, .34), (top, .25),
                 (top+.09, .04), (top+.26, 0), (end, 0)]
        if low:
            stops = [stops[i] for i in (0, 1, 4, 5, 6, 7, 10, 11)]
        back.extend((x, y, h) for y, h in stops)
    nx, ny = len(columns), len(stops)
    faces = []
    verts = list(back)
    # The midline of the rolled edge is shared in 3D and split in the atlas.
    flat = [(x, y) for x, y, z in back]
    for i in range(nx-1):
        for j in range(ny-1):
            a = i*ny+j
            faces.append((a, a+1, a+ny+1, a+ny))

    edge = [i*ny for i in range(nx)] + [len(back)-ny+j for j in range(1, ny)]
    edge += [i*ny+ny-1 for i in reversed(range(nx-1))] + list(reversed(range(1, ny-1)))
    rim = [(.26, .047, .27), (.60, .27, .68), (.84, .64, 1.13), (.93, 1.04, 1.54)]
    if low:
        rim = [rim[1], rim[3]]
    prev = edge
    # Distances along the curved surface keep the coloured bands continuous
    # to the edge, without compressing the vertical wall to a line in UV.
    for offset, lift, arc in rim + [(.95, 1.5, 2)] + list(reversed(rim)):
        front = verts[prev[0]][2] >= 1.5
        ring = []
        for a in edge:
            x, y, z = back[a]
            i, j = divmod(a, ny)
            dx = int(i == nx-1) - int(i == 0)
            dy = int(j == ny-1) - int(j == 0)
            if dx and dy:
                dx, dy = dx*.70710678, dy*.70710678
            height = 3-lift if front else z+lift*(1-z/1.5)
            ring.append(len(verts))
            verts.append((x+dx*offset, y+dy*offset, height))
            flat.append((x+dx*arc, y+dy*arc))
        faces.extend((prev[k-1], prev[k], ring[k], ring[k-1]) for k in range(len(edge)))
        prev = ring

    start = len(verts)
    verts.extend((x, y, 3) for x, y, z in back)
    flat.extend(flat[:len(back)])
    faces.extend((prev[k-1], prev[k], start+edge[k], start+edge[k-1]) for k in range(len(edge)))
    faces.extend(tuple(start+a for a in reversed(f)) for f in faces[:(nx-1)*(ny-1)])
    return verts, faces, flat


def chart(verts, flat, indices):
    front = max(verts[i][2] for i in indices) > 1.5001
    for i in indices:
        x, y = flat[i]
        yield (.25+x*DENSITY if front else .75-x*DENSITY), .5+y*DENSITY


def print_masks(size):
    # Red ink, metallic powder and fibre density. Pixel centres correspond
    # to the two planar charts. All motifs are drawn in physical units.
    grid = (np.arange(size, dtype=np.float32)+.5)/size
    x = (grid[None, :]-.25)/DENSITY
    y = (grid[:, None]-.5)/DENSITY
    dy = y-20.5

    def cover(distance):
        return np.clip(.5-distance*size*DENSITY, 0, 1)

    petal = np.hypot(x, dy)-7.4
    for k in range(5):
        a = k*tau/5
        side = x*cos(a)-dy*sin(a)
        up = x*sin(a)+dy*cos(a)
        petal = np.minimum(petal, np.hypot(side, (up-9.6)*.94)-7.45)
    red = np.maximum(cover(petal), cover(abs(y+12.1)-1.12)*(x < 34))
    gilt = np.hypot(x, dy)-1.49
    for k in range(12):
        a = k*tau/12
        length = 7.30 if k % 2 == 0 else 6.47
        side = x*cos(a)-dy*sin(a)
        up = x*sin(a)+dy*cos(a)
        line = np.hypot(side, up-np.clip(up, 0, length))-.245
        tip = np.hypot(side, up-length)-.79
        gilt = np.minimum(gilt, np.minimum(line, tip))
    gold = np.maximum(cover(gilt), cover(abs(y+7.1)-1.12)*(x < 34))

    rng = np.random.default_rng(1723)
    fibre = np.full((size, size), .968, np.float32)
    origins = rng.uniform(0, size, (2, 25000))
    vectors = rng.normal(0, 4, origins.shape)
    tint = rng.uniform(-.040, .036, origins.shape[1])
    for step in np.linspace(-1, 1, 13):
        ix, iy = np.rint(origins+vectors*step).astype(int) % size
        np.add.at(fibre, (iy, ix), tint*(1-.6*abs(step)))
    fibre = np.clip(fibre, .865, 1)
    seam = np.exp(-((x-.5/DENSITY)/.30)**2) * (y > -43.7) * (y < 42.7)
    fibre *= 1-.24*seam
    return np.stack((red, gold, fibre, np.ones_like(red)), axis=-1).astype(np.float32)


def washi():
    paper = mat_paper("Ivory washi", color=(.992, .920, .774), seed=.401)
    nt = paper.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    size = PROP_META["tex_res"]
    image = bpy.data.images.new("Plum and fibre masks", width=size, height=size, float_buffer=True)
    image.colorspace_settings.name = "Non-Color"
    image.pixels.foreach_set(print_masks(size).ravel())
    image.update()
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = image
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    nt.links.new(uv.outputs["UV"], tex.inputs["Vector"])
    split = nt.nodes.new("ShaderNodeSeparateColor")
    nt.links.new(tex.outputs["Color"], split.inputs[0])
    red, gold, fibre = split.outputs[0], split.outputs[1], split.outputs[2]

    def tint(base, colour, amount):
        mix = nt.nodes.new("ShaderNodeMixRGB")
        nt.links.new(amount, mix.inputs[0])
        nt.links.new(base, mix.inputs[1])
        mix.inputs[2].default_value = (*colour, 1)
        return mix.outputs[0]

    printed = tint(bsdf.inputs["Base Color"].links[0].from_socket, (.541, .016, .017), red)
    printed = tint(printed, (.905, .562, .115), gold)
    grain = nt.nodes.new("ShaderNodeMixRGB")
    grain.blend_type = "MULTIPLY"
    grain.inputs[0].default_value = 1
    nt.links.new(printed, grain.inputs[1])
    nt.links.new(fibre, grain.inputs[2])
    nt.links.new(grain.outputs[0], bsdf.inputs["Base Color"])
    for channel, start, end in [("Metallic", 0, .68), ("Roughness", .81, .35)]:
        remap = nt.nodes.new("ShaderNodeMapRange")
        remap.inputs["To Min"].default_value = start
        remap.inputs["To Max"].default_value = end
        nt.links.new(gold, remap.inputs["Value"])
        nt.links.new(remap.outputs[0], bsdf.inputs[channel])
    return paper


def paper_shell(mat, low=False):
    verts, faces, _ = packet(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in xyz)) for xyz in verts]
    for face in faces:
        bm.faces.new([nodes[i] for i in face])
    return new_mesh_object("Folded packet", bm, mat, auto_smooth_deg=48)


def build():
    return {"objects": [paper_shell(washi())]}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    verts, _, flat = packet(low)
    assert len(mesh.vertices) == len(verts)
    for face in mesh.polygons:
        for loop, uv in zip(face.loop_indices, chart(verts, flat, face.vertices)):
            for layer in mesh.uv_layers:
                layer.data[loop].uv = uv


def layout_lod1_uv0(lod1_objs):
    target = lod1_objs[0]
    reduced = paper_shell(target.data.materials[0], low=True)
    apply_all_modifiers(reduced)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, low=True)
