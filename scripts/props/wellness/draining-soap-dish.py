"""Slip-cast soap dish with three raised runners and a recessed foot."""
from math import sqrt, dist
import bpy
import bmesh
from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_ceramic

PROP_META = {
    "id": "draining-soap-dish", "name_ja": "藍縁のせっけん皿", "name_en": "Porcelain Soap Drainer",
    "category": "wellness", "budget_tier": "small", "tex_res": 1024, "ao_samples": 256,
    "tags": ["せっけん", "石鹸", "風呂", "浴室", "洗面", "トイレ", "白磁", "水切り", "高台",
             "soap", "tray", "drain", "porcelain", "bathroom", "vanity", "washbasin"],
    "description_ja": "藍の細い線で縁取った白磁のせっけん皿です。底の三本の畝がせっけんを持ち上げ、落ちた水は下のくぼみにたまります。",
    "description_en": "A white porcelain tray with a cobalt rim. Three rounded ridges lift a bar of soap clear of the shallow catch basin.",
    "collider_mode": "grounded_convex", "studio_backdrop": (.16, .24, .28),
    "closeup_targets": [
        ("Runner ends", (.039, -.008, .017), (.06, -.045, .039)),
        ("Pool", (0, 0, .014), (.014, -.059, .059)),
        ("Blue edge", (-.048, -.03, .024), (-.027, -.041, .03)),
        ("Foot ring", (0, .019, .002), (.033, .016, -.083)),
    ],
    "cross_sections": [("Ridge sections", "X", .013), ("Foot recess", "Y", .003)],
}

# Half width, half depth and height in millimetres, travelling from the foot to the bowl.
SHELL = [(43, 17, 3), (45, 19, 2.6), (46, 20, .4), (47, 21, 0), (50, 24, 0),
         (51, 25, .8), (51.8, 25.8, 5), (58, 28, 7), (65, 33, 14),
         (68.6, 35.9, 23.5), (69, 36, 25.3), (67, 34, 27), (64, 31, 26.2),
         (59, 27, 15), (56, 24, 11)]
RIDGES = [(-1, 0), (-.83, 0), (-.71, 1), (-.64, 4), (-.55, 6), (-.46, 4), (-.39, 1),
          (-.30, 0), (-.17, 1), (-.10, 4), (0, 6)]
RIDGES += [(-y, h) for y, h in RIDGES[-2::-1]]


def shape(low):
    # Preserve every painted edge sample. Reduce the underside and unpainted skirt instead.
    xvalues = [-1, -.91, -.78, -.58, 0, .58, .78, .91, 1]
    n = len(xvalues) - 1
    m = len(RIDGES) - 1
    border = ([(x, 0) for x in range(n)] + [(n, y) for y in range(m)]
              + [(x, m) for x in range(n, 0, -1)] + [(0, y) for y in range(m, 0, -1)])
    pts, faces, charts = [], [], {}
    def point(i, j, a, b, z):
        x, (y, _) = xvalues[i], RIDGES[j]
        pts.append((.001*a*x*sqrt(1-.31*y*y), .001*b*y*sqrt(1-.42*x*x), .001*z))
        return len(pts)-1
    def face(v, uv):
        faces.append(v)
        charts[frozenset(v)] = dict(zip(v, uv))
    rings = []
    for a, b, z in SHELL:
        rings.append([point(i, j, a, b, z) for i, j in border])
    def disk(v, top):
        x, y, _ = pts[v]
        if not top:
            return .127 + x*2.46, .229 - y*2.46
        # Carry the basin across the curved inner wall in one chart, to the outside of the blue lip.
        if v < len(border)*len(SHELL):
            r = v//len(border)
            w, h = ((81, 49), (78, 46), (75, 43), (62, 30), (56, 24))[r-10]
            x *= w/SHELL[r][0]
            y *= h/SHELL[r][1]
        return .619 + x*4.46, .238 + y*4.46
    perimeter = [0]
    for first, second in zip(rings[8], rings[8][1:]+rings[8][:1]):
        perimeter.append(perimeter[-1]+dist(pts[first], pts[second]))
    us = [.016 + .968*a/perimeter[-1] for a in perimeter]
    pole = len(pts)
    pts.append((0, 0, .003))
    for i in range(len(border)):
        k = (i+1) % len(border)
        vs = (pole, rings[0][k], rings[0][i])
        face(vs, [disk(v, False) for v in vs])
        levels = [r for r in range(len(rings)) if not low or r not in (1, 2, 5, 8)]
        for r, q in zip(levels, levels[1:]):
            row, nex = rings[r], rings[q]
            u, v = us[i:i+2]
            s, t = .477+.05*r, .477+.05*q
            vs = (row[i], row[k], nex[k], nex[i])
            if r == 10:
                # A straight strip keeps the narrow glaze boundary off the pixel stair steps.
                ribbon = dict(zip(vs, ((u,.016), (v,.016), (v,.032), (u,.032))))
                for tri in (vs[:3], (vs[0], vs[2], vs[3])):
                    face(tri, [ribbon[w] for w in tri])
            else:
                face(vs, [disk(w, True) for w in vs] if r > 10 else ((u,s), (v,s), (v,t), (u,t)))
    grate = dict(zip(border, rings[-1]))
    for j, (_, h) in enumerate(RIDGES[1:-1], 1):
        for i, x in enumerate(xvalues[1:-1], 1):
            grate[i,j] = point(i, j, 56, 24, 11+h*min(1, (1-abs(x))*4.5))
    for j in range(m):
        for i in range(n):
            vs = (grate[i,j], grate[i+1,j], grate[i+1,j+1], grate[i,j+1])
            face(vs, [disk(v, True) for v in vs])
    return pts, faces, charts, len(border)


def dish(glaze, low=False):
    pts, faces, _, length = shape(low)
    bm = bmesh.new()
    verts = [bm.verts.new(p) for p in pts]
    for face in faces:
        f = bm.faces.new([verts[i] for i in face])
        f.material_index = int(min(face)//length == 10)
    if low:
        bmesh.ops.delete(bm, geom=[v for v in verts if not v.link_edges], context='VERTS')
    body = new_mesh_object("Soap drainer", bm, glaze, auto_smooth_deg=62, weighted_normal=False)
    # The bevel meets the outside wall at one continuous crease, including at the narrow ends.
    for edge in body.data.edges:
        if all(abs(body.data.vertices[i].co.z-.0253) < 1e-6 for i in edge.vertices):
            edge.use_edge_sharp = True
    return body


def build():
    body = dish(mat_ceramic("Bone white", (.94, .912, .854), "porcelain"))
    body.data.materials.append(mat_ceramic("Cobalt glaze", (.055, .19, .36), "porcelain"))
    return {"objects": [body]}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    pts, faces, charts, _ = shape(low)
    source = sorted({v for face in faces for v in face})
    assert len(source) == len(mesh.vertices) and len(faces) == len(mesh.polygons)
    for f in mesh.polygons:
        uv = charts[frozenset(source[v] for v in f.vertices)]
        for j, v in zip(f.loop_indices, f.vertices):
            for layer in mesh.uv_layers:
                layer.data[j].uv = uv[source[v]]


def layout_lod1_uv0(lod1_objs):
    body = lod1_objs[0]
    low = dish(body.data.materials[0], True)
    for channel in body.data.uv_layers:
        low.data.uv_layers.new(name=channel.name)
    for f in low.data.polygons:
        f.material_index = 0
    body.modifiers.clear()
    body.data = low.data
    bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(lod1_objs, True)
