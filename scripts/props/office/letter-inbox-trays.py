"""Stacked landscape letter trays with rolled thumb cuts and turned brass spacers."""
from math import atan2, cos, dist, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import apply_all_modifiers, new_mesh_object

PROP_META = {
    "id": "letter-inbox-trays", "category": "office", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "横型2段の書類トレー", "name_en": "Two-Tier Landscape Letter Trays",
    "tags": ["オフィス", "事務所", "デスク", "書類", "トレー", "レターケース", "整理", "収納", "A4", "真鍮",
             "office", "desktop", "letter tray", "inbox", "paper", "organizer", "brass"],
    "description_ja": "A4の書類を横向きに置ける幅36cm、奥行26.8cmの2段トレーです。紺色の受け皿を真鍮の支柱でつなぎ、手前の縁を低くして紙を取り出しやすくしました。",
    "description_en": "Two navy trays for landscape A4 sheets, with four turned brass spacers and low scooped front edges. Measures 36 × 26.8 × 13.9 cm.",
    "collider_mode": "boxes", "studio_backdrop": (.361, .343, .329),
    "closeup_targets": [
        ("Scoop", (-.111, -.13, .118), (.051, -.084, .036)),
        ("Brass ferrule", (.1612, -.115, .09), (-.063, -.083, -.012)),
        ("Rear fold", (.168, .12, .131), (.048, .061, .033)),
        ("Foot", (-.168, -.114, .011), (-.065, -.081, -.019)),
    ],
    "cross_sections": [("Brass stand", "X", .162), ("Rolled edge", "Y", -.067)],
}
SIZE = PROP_META["tex_res"]
CORNERS = ((-1, -1), (1, -1), (1, 1), (-1, 1))


def inbox(low=False):
    points, faces, uv = [], [], []
    n = 2 if low else 3
    sides = 8 if low else 12

    def add(p):
        points.append(p)
        return len(points)-1

    def patch(f, coords):
        faces.append(f)
        uv.append([(u/SIZE, v/SIZE) for u, v in coords])

    def plane(x, y, reverse=False):
        def draw(f):
            if reverse:
                f = f[::-1]
            patch(f, [(x+1.335*points[i][0], y+(-1.335 if reverse else 1.335)*points[i][1]) for i in f])
        return draw

    def bridge(a, b, cx, cy, draw):
        def angle(i):
            x, y, _ = points[i]
            return atan2(y-cy, x-cx) % tau

        events = []
        for side, ring in enumerate((a, b)):
            for j in range(len(ring)):
                t = angle(ring[j-1])
                span = (angle(ring[j])-t) % tau
                events.append(((t+span/2) % tau, side, j))
        events.sort()
        i, k = [next(j for _, s, j in reversed(events) if s == side) for side in range(2)]
        for _, side, j in events:
            if side:
                draw((a[i], b[j], b[k]))
                k = j
            else:
                draw((a[i], a[j], b[k]))
                i = j

    def band(a, b, x, width, v0, v1, guide):
        length = [0.]
        for i in range(len(a)):
            length.append(length[-1]+dist(points[guide[i]], points[guide[(i+1) % len(a)]]))
        for i in range(len(a)):
            j = (i+1) % len(a)
            q, r = [x+width*d/length[-1] for d in length[i:i+2]]
            patch((a[i], a[j], b[j], b[i]), [(q, v0[i]), (r, v0[j]), (r, v1[j]), (q, v1[i])])

    def contour(z, inset, follow):
        # Vary the height only along straight runs. The two sides share the
        # same shallow S bend and lead into the deeper scoop across the front.
        row, cuts = [], []
        r = 13-inset
        front = [(-123, 34), (-114, 29.8), (-104, 13.8), (-95, 9.6)]
        side = [(-89, 34), (-68, 40), (-47, 46)]
        for k, (sx, sy) in enumerate(CORNERS):
            for j in range(n+1):
                t = pi+.5*pi*(k+j/n)
                p = (sx*167+r*cos(t), sy*121+r*sin(t), z+follow*(34 if sy < 0 else 46))
                row.append(add(p))
            if k == 0:
                for x, h in front:
                    row.append(add((x, -134+inset, z+follow*h)))
                cuts.append(len(row))
                row.append(add((0, -134+inset, z+follow*9.6)))
                for x, h in front[::-1]:
                    row.append(add((-x, -134+inset, z+follow*h)))
            elif k == 2:
                cuts.append(len(row))
                row.append(add((0, 134-inset, z+follow*46)))
            else:
                line = side+[(0, 46)]
                for y, h in (line if sx > 0 else line[::-1]):
                    if y == 0:
                        cuts.append(len(row))
                    row.append(add((sx*(180-inset), y, z+follow*h)))
        return row, cuts

    def boss(x, y, r, z):
        return [add((x+r*cos(tau*i/sides), y+r*sin(tau*i/sides), z)) for i in range(sides)]

    seats = []
    profile = [
        (0, 3.5, False, 0), (1, .94, False, 3), (3.5, 0, False, 6),
        (-1.3, 0, True, 38), (0, 1.3, True, 40), (0, 2.8, True, 42),
        (-1.3, 4.1, True, 44), (7.2, 4.1, False, 74), (5.24, 4.89, False, 77),
        (4.5, 6.8, False, 80),
    ]
    for tier in range(2):
        z = 93*tier
        v = 750+87*tier
        for i, (h, inset, follow, d) in enumerate(profile):
            row, cuts = contour(z+h, inset, follow)
            # Track the changing wall height in the unfolded rim.
            if follow:
                drop = [z+h+46-points[k][2] for k in row]
            factor = 0 if i < 3 else .774 if i <= 6 else 1.548
            heights = [v+d-factor*dx for dx in drop] if factor else [v+d]*len(row)
            if not i:
                bottom = row
            else:
                band(prev, row, 13, 998, last, heights, bottom)
            prev, last = row, heights
        # Split the seating plane into four regions so both ends of each
        # spacer share their full circumference with the formed sheet.
        for inside, row in enumerate((bottom, prev)):
            draw = plane(256+512*tier, 190+368*inside, not inside)
            h = z+inside*4.5
            centre = add((0, 0, h))
            if inside == tier:
                for j in range(len(row)):
                    draw((row[j-1], row[j], centre))
                continue
            rings = []
            for j, (sx, sy) in enumerate(CORNERS):
                outer = row[cuts[j-1]:cuts[j]+1] if j else row[cuts[-1]:]+row[:cuts[0]+1]
                x, y = 161.2*sx, 115*sy
                ring = boss(x, y, 8.7, h)
                bridge(outer+[centre], ring, x, y, draw)
                rings.append(ring)
            seats.append(rings)

    for j, (sx, sy) in enumerate(CORNERS):
        prev = seats[0][j]
        last = 933
        for radius, h, v in [(8.7, 7, 937), (6.9, 8.8, 941), (6.9, 88.7, 1004),
                              (8.7, 90.5, 1008), (8.7, 93, 1012)]:
            row = boss(161.2*sx, 115*sy, radius, h) if h < 93 else seats[1][j]
            band(prev, row, 16+253*j, 234, [last]*sides, [v]*sides, seats[0][j])
            prev, last = row, v
    return points, faces, uv


def navy_maps():
    v, u = np.indices((SIZE, SIZE), dtype=np.float32)+.5
    rng = np.random.default_rng(918)
    fine = rng.random(v.shape, dtype=np.float32)-.5
    peel = .56*np.sin(.664*u+.44*v)*np.sin(.784*v-.313*u)+fine
    coat = np.array((.027, .044, .086), np.float32)
    colour = coat*(1+.061*peel[..., None])
    rough = .368+.069*peel
    metal = np.zeros_like(v)
    height = .054*peel
    # The recessed writing-paper bed has a fine felt grain and pressed piping.
    dx = abs(u % 512-256)/1.335-142
    dy = abs(v-558)/1.335-98
    border = np.hypot(np.maximum(dx, 0), np.maximum(dy, 0))+np.minimum(np.maximum(dx, dy), 0)-16
    bed = np.clip(.5-border, 0, 1)
    fiber = np.sin(u*1.8+.4*v)*np.sin(v*2.02-.41*u)
    welting = np.exp(-((border+2.1)/.87)**2)
    seam = np.exp(-((border-.18)/.82)**2)
    colour *= (1+bed*(.23+.16*fine+.047*fiber)+.19*welting-.38*seam)[..., None]
    height += bed*(.146*fine+.039*fiber)+.112*welting-.33*seam
    rough += .285*bed+.063*fine*bed
    # Fine turning marks in the brass; the flared shoulders have a brighter polish.
    gold = v > 926
    z = v[gold]
    noise = fine[gold]
    cut = np.sin(2.63*z+.005*u[gold])
    shoulder = np.clip((abs(z-972.5)-30.3)/1.44, 0, 1)
    beading = np.exp(-((abs(z-972.5)-28.47)/.91)**2)
    gloss = .862+.062*noise+.036*cut-.25*beading+.077*shoulder
    colour[gold] = gloss[:, None]*np.array((.931, .553, .168), np.float32)
    metal[gold] = .926
    height[gold] = .019*cut+.017*noise-.15*beading
    rough[gold] = .282+.05*noise+.019*cut-.076*shoulder
    dy, dx = np.gradient(height)
    n = np.stack((-dx, -dy, np.ones_like(dx)), axis=-1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    return np.dstack((colour, metal)), np.dstack((.5+.5*n, rough))


def navy():
    mat = bpy.data.materials.new("Midnight blue enamel, felt and brass")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    normal = nt.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "UVMap"
    nt.links.new(normal.outputs[0], bsdf.inputs["Normal"])
    for pixels, channel, socket in zip(navy_maps(), ("Metallic", "Roughness"),
                                       (bsdf.inputs["Base Color"], normal.inputs["Color"])):
        image = bpy.data.images.new("Letter trays "+channel, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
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
    points, faces, _ = inbox(low)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Letter trays", bm, mat, auto_smooth_deg=44)
    apply_all_modifiers(obj)
    return obj


def build():
    # Keep both wells accessible as well as the slot above the lower scoop.
    boxes = []
    for z in (0, .093):
        boxes.extend([((0, 0, z+.00225), (.36, .268, .0045)),
                      ((0, .132, z+.02525), (.36, .004, .0415)),
                      ((0, -.132, z+.00705), (.220, .004, .0051))])
        for s in (-1, 1):
            boxes.extend([((s*.178, 0, z+.023), (.004, .260, .037)),
                          ((s*.145, -.132, z+.01925), (.070, .004, .0295))])
    for sx, sy in CORNERS:
        boxes.append(((sx*.1612, sy*.115, .04875), (.014, .014, .0885)))
    return {"objects": [trays(navy())], "collider_boxes": boxes}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv = inbox(low)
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
