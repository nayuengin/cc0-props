"""Ventilated steel umbrella stand with a recessed drip pan and turned oak trim."""
from math import pi, cos, sin
import bpy
import bmesh
from mathutils import Matrix
from pipeline.craft_lib import new_mesh_object, make_lathe
from pipeline.pbr_materials import mat_metal, mat_wood, mat_rubber
from pipeline.turned import turn, unwrap, radial_lod

PROP_META = {
    "id": "office-umbrella-stand", "name_ja": "木縁の傘立て", "name_en": "Oak-Rimmed Umbrella Stand",
    "category": "office", "budget_tier": "medium", "tex_res": 1024, "ao_samples": 2048,
    "tags": ["傘", "傘立て", "玄関", "受付", "入り口", "雨", "円筒", "事務所", "オフィス", "ステンレス", "umbrella", "stand", "hallway", "rain", "entryway", "office", "lobby"],
    "description_ja": "受付や玄関に置く、高さ46cmの傘立てです。ステンレスの筒に16本の通気口を設け、木の縁と水受け、滑り止め付きの脚を組み合わせました。簡易コライダーは筒の内側も覆います。",
    "description_en": "A 46 cm lobby stand with sixteen open vents, oak rims, a recessed drip pan and four padded feet. The simple collider spans the opening.",
    "collider_mode": "compound", "studio_backdrop": (.27, .31, .35),
    "closeup_targets": [
        ("Oak binding", (0, -.111, .456), (.11, -.145, .093)),
        ("Vent walls", (.006, -.125, .332), (.094, -.082, .044)),
        ("Drip tray", (0, .055, .057), (.021, -.103, .59)),
        ("Pad and joint", (.072, -.072, .023), (.086, -.135, -.069)),
    ],
    "cross_sections": [("Foot and pan", "X", .072), ("Open vents", "Z", .27)],
}

# The two walls share through-holes from ring 8 to 9 and 19 to 20.
SHELL = [(0, 30), (127, 30), (130, 31.5), (131, 34), (131, 57), (129, 59),
         (126, 59), (126, 70), (126, 170), (126, 332), (126, 432), (129, 432),
         (131, 434), (131, 458), (129, 460), (115, 460), (113, 458), (113, 435),
         (122, 428), (122, 332), (122, 170), (122, 66), (119, 60), (113, 57),
         (0, 57)]
FOOT = [(0, 0), (15, 0), (16, 1), (16, 4), (17, 4), (18, 5), (19, 28), (19, 31), (0, 31)]
CORNERS = [(i*.072, j*.072, 0) for i in (-1, 1) for j in (-1, 1)]
SLOTS = 16


def wall(step, oak):
    bm = bmesh.new()
    n = step * SLOTS
    angles = []
    for k in range(SLOTS):
        a = k * 2*pi / SLOTS
        angles.extend([a-.041] + [a+.041+j*(2*pi/SLOTS-.082)/(step-1) for j in range(step-1)])
    rings = []
    for radius, z in SHELL:
        rings.append([bm.verts.new((.001*radius*cos(a), .001*radius*sin(a), z*.001))
                      for a in (angles if radius else [0])])
    for i, (lower, upper) in enumerate(zip(rings, rings[1:])):
        for j in range(n):
            if i in (8, 19) and j % step == 0:
                continue
            k = (j+1) % n
            face = (lower[j % len(lower)], lower[k % len(lower)], upper[k % len(upper)], upper[j % len(upper)])
            bm.faces.new(tuple(dict.fromkeys(face))).material_index = int(6 <= i < 10 or i >= 18)
    for j in range(0, n, step):
        outer = [rings[r][i] for r, i in ((8, j), (8, j+1), (9, j+1), (9, j))]
        inner = [rings[r][i] for r, i in ((20, j), (20, j+1), (19, j+1), (19, j))]
        for k in range(4):
            bm.faces.new((outer[k-1], outer[k], inner[k], inner[k-1])).material_index = 1
    obj = new_mesh_object("Perforated body", bm, oak, weighted_normal=False)
    obj.data.materials.append(mat_metal("Satin stainless steel", "brushed_steel", roughness=.34, wear=.04))
    return obj


def build():
    oak = mat_wood("Oiled oak", grain_axis="X", wear=.03,
                   color_override=((.59, .338, .154), (.337, .153, .043)))
    parts = [wall(5, oak)]
    pad = mat_rubber("Foot pads")
    for offset in CORNERS:
        foot = turn("Foot", FOOT, 14, oak)
        foot.location = offset
        foot.data.materials.append(pad)
        for face in foot.data.polygons:
            face.material_index = int(min(face.vertices) <= 28)
        parts.append(foot)
    return {"objects": parts}


def build_colliders(col):
    body = make_lathe("UCX_office-umbrella-stand_01", [(.129, .03), (.129, .46)],
                      12, close_bottom=True, close_top=True, col=col)
    bodies = [body]
    for i, offset in enumerate(CORNERS, 2):
        bodies.append(make_lathe(f"UCX_office-umbrella-stand_{i:02d}", [(.018, 0), (.018, .03)],
                                 4, center=offset, close_bottom=True, close_top=True, col=col))
    for obj in bodies:
        obj.modifiers.clear()
    return bodies


def layout_uv0(opaque_objs, low=False):
    tube, *feet = opaque_objs
    step = 3 if low else 5
    n = SLOTS * step
    unwrap(tube, SHELL, n)
    mesh = tube.data
    for layer in mesh.uv_layers:
        for loop in layer.data:
            loop.uv.x *= .8
        for f in mesh.polygons:
            rows = {(i-1)//n+1 for i in f.vertices}
            if max(rows)-min(rows) <= 1:
                continue
            slot = min((i-1) % n for i in f.vertices)//step
            for li, i in zip(f.loop_indices, f.vertices):
                row = (i-1)//n+1
                side = (i-1) % step
                inner = row >= 19
                upper = row in (9, 19)
                if len(rows) == 4:
                    index = slot*2 + side
                    x = .809 + (index % 12)*.015 + .006*inner
                    y = .014 + (index // 12)*.185 + .171*upper
                else:
                    x = .809 + (slot % 8)*.023 + .014*side
                    y = .578 + (slot//8 + 2*upper)*.021 + .009*inner
                layer.data[li].uv = (x, y)
    for k, foot in enumerate(feet):
        if low:
            radial_lod(foot, FOOT, 10)
            foot.data.transform(Matrix.Translation(CORNERS[k]))
        else:
            offset = Matrix.Translation(CORNERS[k])
            foot.data.transform(offset.inverted())
            unwrap(foot, FOOT, 14)
            foot.data.transform(offset)
        for layer in foot.data.uv_layers:
            for loop in layer.data:
                loop.uv.x = .81 + .095*(k%2) + .087*loop.uv.x
                loop.uv.y = .676 + .16*(k//2) + .149*loop.uv.y


def layout_lod1_uv0(lod1_objs):
    dest = lod1_objs[0]
    body = wall(3, dest.data.materials[0])
    body.data.materials.pop(index=1)
    for f in body.data.polygons:
        f.material_index = 0
    for layer in dest.data.uv_layers:
        body.data.uv_layers.new(name=layer.name)
    dest.modifiers.clear()
    dest.data = body.data
    bpy.data.objects.remove(body, do_unlink=True)
    layout_uv0(lod1_objs, True)
