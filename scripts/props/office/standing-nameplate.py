"""A solid walnut desk sign with a blank enamel face and two domed brass pins."""
from math import atan, cos, dist, pi, sin, sqrt, tau

import bmesh
import bpy

from pipeline.craft_lib import apply_all_modifiers, clean_mesh, new_mesh_object
from pipeline.pbr_materials import mat_metal, mat_wood

PROP_META = {
    "id": "standing-nameplate", "category": "office", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "ウォールナットの卓上ネームプレート",
    "name_en": "Walnut Desk Nameplate",
    "tags": ["オフィス", "受付", "会議室", "卓上", "名札", "席札", "ネームプレート", "案内板",
             "木製", "真鍮", "office", "reception", "desk sign", "nameplate", "name tag", "walnut", "brass"],
    "description_ja": "幅21cmのウォールナットの台に、無地のアイボリーの札を真鍮の鋲で留めました。受付の案内や会議の席札に使えます。",
    "description_en": "Two domed brass pins hold a blank ivory plaque on a 21 cm walnut stand. Use it as a desk nameplate or reception sign.",
    "collider_mode": "grounded_convex",
    "studio_backdrop": (.32, .36, .40),
    "closeup_targets": [
        ("Brass head and enamel", (.078, -.024, .032), (.019, -.045, .020)),
        ("Plaque edge", (-.087, -.030, .014), (-.036, -.034, .010)),
        ("Walnut end and crown", (.096, -.005, .055), (.067, -.040, .034)),
        ("Bearing face", (.089, -.032, .002), (.042, -.048, -.021)),
    ],
    "cross_sections": [("Pin shank and seat", "X", .078), ("Slope and base", "X", 0)],
}

# All profiles are in millimetres. Allow for the roundover at the foot so that
# the two outermost tangencies remain exactly 73 mm apart.
SLOPE = 36.5 + .95 * (sqrt(1.25) - .5)


def sections(segments):
    angle = atan(.5)
    right = [(35.55, .95, .95, a) for a in (-pi/2, -3*pi/8, -pi/4, -pi/8, 0, angle)]
    crown = SLOPE - 31 - 2.5 * (sqrt(1.25) - .5)
    right += [(crown, 59.5, 2.5, angle + (pi/2-angle)*i/3) for i in range(4)]
    stand = []
    for x, inset in [(-105, .56), (-104.84, .16), (-104.44, 0),
                     (104.44, 0), (104.84, .16), (105, .56)]:
        half = [(y+(r-inset)*cos(a), z+(r-inset)*sin(a), x) for y, z, r, a in right]
        stand.append(half + [(-y, z, x) for y, z, x in reversed(half)])
    yield stand

    # The flange laps 0.45 mm into the sloping seat. Its exposed chamfer
    # shows the brass under the enamel.
    plaque = []
    for depth, r in [(-.45, 1.61), (-.18, 1.84), (.86, 1.84),
                     (1.22, 1.71), (1.43, 1.48), (1.50, 1.17)]:
        ring = []
        for k, (cx, cy) in enumerate([(86.16, 19.66), (-86.16, 19.66),
                                      (-86.16, -19.66), (86.16, -19.66)]):
            for j in range(4):
                a = pi/2 * (k+j/3)
                ring.append((cx+r*cos(a), cy+r*sin(a), depth))
        plaque.append(ring)
    yield plaque

    # The shafts pass through the metal into the wood. The head's shoulder
    # begins below the face to seat the full circumference of the brass rim.
    for x in (-78, 78):
        profile = [(1.08, -7.5), (1.36, -6.8), (1.36, 1.19), (3.65, 1.36),
                   (4, 1.78), (3.91, 2.42), (3.39, 3.15), (2.35, 3.79), (1.08, 4.10)]
        yield [[(x+r*cos(tau*j/segments), r*sin(tau*j/segments), d)
                for j in range(segments)] for r, d in profile]


def world(part, x, h, d):
    if part == 0:
        return d, x, h
    # Local up and out are orthogonal unit vectors in the YZ plane.
    return x, 15.5-SLOPE+(h-2*d)/sqrt(5), 31+(2*h+d)/sqrt(5)


def solid(part, rows, material):
    bm = bmesh.new()
    rings = [[bm.verts.new(tuple(.001*v for v in world(part, *p))) for p in row] for row in rows]
    for low, high in zip(rings, rings[1:]):
        for j in range(len(low)):
            bm.faces.new((low[j-1], low[j], high[j], high[j-1]))
    bm.faces.new(list(reversed(rings[0])))
    bm.faces.new(rings[-1])
    name = ("Walnut stand", "Recessed plaque", "Left pin", "Right pin")[part]
    return new_mesh_object(name, bm, material, auto_smooth_deg=56, weighted_normal=part < 2)


def build():
    wood = mat_wood("Satin walnut", "walnut", grain_axis="X", wear=.05, seed=1.71,
                    color_override=((.238, .106, .050), (.087, .028, .011)))
    brass = mat_metal("Polished brass", "brass", roughness=.235, wear=.04)
    enamel = mat_metal("Ivory enamel", "brass", color=(.965, .832, .601),
                       roughness=.36, painted=True, wear=.025)
    parts = [solid(i, rows, wood if not i else brass) for i, rows in enumerate(sections(24))]
    plaque = parts[1].data
    plaque.materials.append(enamel)
    for face in plaque.polygons:
        if min(face.vertices) >= len(plaque.vertices)-16:
            face.material_index = 1
    return {"objects": parts}


def charts(part, rows, indices):
    # The two ends use planar charts. The continuous side strip follows the
    # developed length of the profile, including both rolled ends of the stand.
    n = len(rows[0])
    stop = len(rows)-1 if part < 2 else 4
    cells = [divmod(i, n) for i in indices]
    back = max(r for r, j in cells) == 0
    if back or min(r for r, j in cells) >= stop:
        for r, j in cells:
            x, y, _ = rows[r][j]
            if part == 0:
                yield .866 + x*.0031, (.222-y*.0031 if back else .253+y*.0031)
            elif part == 1:
                yield (.865+x*.00128, .860-y*.00128) if back else (.369+x*.00390, .818+y*.00390)
            else:
                left = part == 2
                scale = .007 if back else .010
                yield ((.793 if left else .928) + (x+(78 if left else -78))*scale,
                       .805-y*scale if back else .735+y*scale)
        return

    ref = rows[2]
    arc = [0]
    for p, q in zip(ref, ref[1:]+ref[:1]):
        arc.append(arc[-1]+dist(p, q))
    length = [0]
    for p, q in zip(rows, rows[1:stop+1]):
        length.append(length[-1]+dist(p[0], q[0]))
    u, v, w, h = [(.017, .017, .701, .682), (.017, .931, .966, .047),
                  (.752, .480, .229, .082), (.752, .593, .229, .082)][part]
    seam = any(j == n-1 for r, j in cells)
    for r, j in cells:
        yield u+w*arc[n if seam and j == 0 else j]/arc[-1], v+h*length[r]/length[-1]


def layout_uv0(opaque_objs):
    segments = len(opaque_objs[2].data.vertices)//9
    for part, (obj, rows) in enumerate(zip(opaque_objs, sections(segments))):
        mesh = obj.data
        assert len(mesh.vertices) == len(rows)*len(rows[0])
        for face in mesh.polygons:
            for loop, uv in zip(face.loop_indices, charts(part, rows, face.vertices)):
                for layer in mesh.uv_layers:
                    layer.data[loop].uv = uv


def layout_lod1_uv0(lod1_objs):
    # Halve the angular sampling without disturbing the seating depth, the
    # baked dome charts or the precision of the long, straight edges.
    for part, (target, rows) in enumerate(zip(lod1_objs, sections(12))):
        reduced = solid(part, rows, target.data.materials[0])
        apply_all_modifiers(reduced)
        clean_mesh(reduced)
        for layer in target.data.uv_layers:
            reduced.data.uv_layers.new(name=layer.name)
        reduced.data.uv_layers["UVMap"].active_render = True
        target.modifiers.clear()
        target.data = reduced.data
        bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs)
