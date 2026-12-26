"""One carved kanabo with three offset rows of gilt bosses on each of eight panels."""
from math import pi, sin, cos
import bmesh
import bpy
from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_metal, mat_wood

PROP_META = {
    "id": "oni-club-decoration", "category": "setsubun", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "鬼の金棒飾り", "name_en": "Gilded Oni Club Ornament",
    "tags": ["節分", "豆まき", "鬼", "金棒", "飾り", "黒塗り", "八角", "置物", "和風",
             "setsubun", "oni", "kanabo", "club", "festival", "Japan", "wooden ornament"],
    "description_ja": "節分の飾りに使える高さ24cmの木彫りの金棒です。黒塗りの八角の胴に、金色の飾り鋲を24個、段違いに彫り出しました。",
    "description_en": "An upright 24 cm wooden ornament for Setsubun. Twenty-four gilt bosses rise in staggered rows from the eight black lacquered faces.",
    "collider_mode": "grounded_convex",
    "closeup_targets": [
        ("Foot and flutes", (0, -.031, .019), (.027, -.068, .02)),
        ("Gilded relief", (0, -.034, .074), (.027, -.058, .03)),
        ("Turned collar", (0, -.011, .153), (.091, -.068, .003)),
        ("Handle and endgrain", (0, 0, .225), (-.032, -.054, .056)),
    ],
    "cross_sections": [("Relief at two faces", "X", 0), ("Bosses and grip", "Y", 0)],
}

# U follows the facets. V follows the rising profile through the changing diameter.
CHART = []
STUD = {}


def carve(mat, low):
    bm = bmesh.new()
    CHART.clear()
    STUD.clear()

    def vertex(p, u):
        CHART.append((u, p[2]))
        return bm.verts.new(tuple(x * .001 for x in p))

    def bridge(a, b, paint):
        for i in range(len(a)):
            face = bm.faces.new((a[i-1], a[i], b[i], b[i-1]))
            if not low:
                face.material_index = paint

    def fan(a, center, paint, reverse=False):
        for i in range(len(a)):
            loop = (a[i-1], a[i], center)
            face = bm.faces.new(loop[::-1] if reverse else loop)
            if not low:
                face.material_index = paint

    half = pi/8

    def ring(r, z, octagon=True):
        pts = []
        for i in range(16):
            a = (i-1)*half
            d = r*cos(half) if octagon and i%2 else r
            pts.append(vertex((cos(a)*d, sin(a)*d, z), i/16))
        return pts

    row = ring(24, 0)
    fan(row, vertex((0, 0, 0), 0), 0, True)
    for r, z, paint in [(31, 3, 0), (36, 9, 2), (39, 18, 0)]:
        nxt = ring(r, z)
        bridge(row, nxt, paint)
        row = nxt

    def radius(h):
        return 39 - 5*(h-18)/111

    for j in range(3):
        z = 18 + j*37
        top = ring(radius(z+37), z+37)
        middle = [vertex((radius(z+18.5)*cos((2*i-1)*half), radius(z+18.5)*sin((2*i-1)*half),
                          z+18.5), i/8) for i in range(8)]
        for side in range(8):
            c, s = cos(2*side*half), sin(2*side*half)
            k = 2*side
            h = z + (15 if side%2 == 0 else 22)
            depth = 41 - radius(33)*cos(half)

            def relief(t, height, rise):
                normal = radius(height)*cos(half) + rise
                u = (side + .5 + t/(2*radius(height)*sin(half))) / 8
                v = vertex((c*normal-s*t, s*normal+c*t, height), u)
                STUD[len(CHART)-1] = (side, j, t, height-h)
                return v

            edge = [row[k], row[k+1], row[(k+2)%16], middle[(side+1)%8],
                    top[(k+2)%16], top[k+1], top[k], middle[side]]
            steps = [(7.8, 0), (5.5, .74)] if low else [(7.8, 0), (6.95, .43), (4.42, .85)]
            for level, (rad, rise) in enumerate(steps):
                rim = [relief(rad*cos((i-3)*pi/4), h+rad*sin((i-3)*pi/4), rise*depth) for i in range(8)]
                bridge(edge, rim, 2 if level else 0)
                edge = rim
            fan(edge, relief(0, h, depth), 2)
        row = top

    for r, z, paint in [(33, 132, 0), (19.7, 148, 0), (17.8, 151, 0), (18.2, 153, 2),
                        (18.2, 156, 2), (16.5, 158, 2), (12.7, 159, 0), (12, 161, 1),
                        (10.1, 210, 1), (11.15, 214, 1), (12.35, 216, 2), (12.35, 219, 2),
                        (13.9, 224, 0), (14, 230, 0), (12.6, 235, 0), (9, 238.5, 0)]:
        nxt = ring(r, z, z < 149)
        bridge(row, nxt, paint)
        row = nxt
    fan(row, vertex((0, 0, 240), 0), 0)
    return new_mesh_object("Carved kanabo", bm, mat, auto_smooth_deg=39, weighted_normal=False)


def build():
    core = carve(mat_wood("Raven", finish="lacquer", color_override=((.042,.041,.051),(.009,.008,.014)),
                          wear=.02), False)
    core.data.materials.append(mat_wood("Clear oak", finish="satin", wear=.04))
    core.data.materials.append(mat_metal("Gold leaf", "brass", color=(.92,.491,.086), wear=.04, roughness=.33))
    return {"objects": [core]}


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    assert len(CHART) == len(mesh.vertices)
    for face in mesh.polygons:
        columns, heights = zip(*(CHART[i] for i in face.vertices))
        cap = max(heights) == 0 or max(heights) == 240
        gold = all(idx in STUD for idx in face.vertices)
        for loop, idx, u, h in zip(face.loop_indices, face.vertices, columns, heights):
            if gold:
                side, row, t, dz = STUD[idx]
                xy = (.386 + .08*side + t*.0036, .046 + .08*row + dz*.0036)
            elif cap:
                p = mesh.vertices[idx].co
                xy = (.127 + p.x*4.2 + (.164 if h else 0), .127 + p.y*(4.2 if h else -4.2))
            else:
                if u == 0 and max(columns) > .8:
                    u = 1
                xy = (.016+.968*u, .26+.72*h/239)
            for layer in mesh.uv_layers:
                layer.data[loop].uv = xy


def layout_lod1_uv0(lod1_objs):
    dup = lod1_objs[0]
    low = carve(dup.data.materials[0], True)
    for layer in dup.data.uv_layers:
        low.data.uv_layers.new(name=layer.name)
    layout_uv0([low])
    dup.modifiers.clear()
    dup.data = low.data
    bpy.data.objects.remove(low, do_unlink=True)
