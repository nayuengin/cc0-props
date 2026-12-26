"""An open A4 file with a rolled slope and a moulded pull hole."""
from math import pi, cos, sin, dist
import bmesh
import bpy
from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_plastic

PROP_META = {
    "id": "file-magazine-holder", "category": "office", "budget_tier": "small",
    "name_ja": "指穴付きファイルボックス", "name_en": "A4 Magazine File",
    "tags": ["オフィス", "書類", "本棚", "ファイルボックス", "収納", "文房具", "雑誌", "仕切り",
             "office", "stationery", "storage", "magazine file", "binder", "A4", "shelf"],
    "description_ja": "A4の冊子を立てて収納できる、生成りのファイルボックス。背の低い手前側に指を掛けて引き出せる丸穴があります。簡易コライダーは指穴を覆います。",
    "description_en": "An open ivory file for A4 magazines with rounded edges and a recessed circular pull. The simple collider spans the finger hole.",
    "tex_res": 1024, "ao_samples": 1024,
    "studio_backdrop": (.25, .31, .36),
    "closeup_targets": [
        ("Finger pull", (.014, -.127, .051), (.045, -.092, .024)),
        ("Rising edge", (.05, -.09, .104), (.063, -.090, .063)),
        ("Tall return", (-.05, .124, .313), (-.052, -.072, .051)),
        ("Foot radius", (.047, -.119, .006), (.05, -.072, -.027)),
    ],
    "cross_sections": [("Front opening", "X", .003), ("Heel", "Z", .003)],
}

# Successive offsets follow the bottom radius, outer wall, rounded lip,
# inside and floor of a single four-millimetre shell.
PROFILE = [(2, 0), (.59, .59), (0, 2), (0, 9), (0, 87),
           (0, -2), (.27, -1), (1, -.27), (2, 0), (3, -.27),
           (3.73, -1), (4, -2), (4, 87), (4, 9), (4, 6), (4.59, 4.59), (6, 4)]
PULL = [(19.4, 0), (18.41, .41), (18, 1.4), (18, 2.6), (18.41, 3.59), (19.4, 4)]
SLOPE = [(-108, 96), (-101, 97.3), (-95, 101.2), (95, 309.8), (101, 313.7), (108, 315)]


def outline(inset, steps):
    def corner(x, y, angle, height):
        for i in range(steps+1):
            a = (angle + i/steps)*pi/2
            yield x+(7-inset)*cos(a), y+(7-inset)*sin(a), height
    ring = list(corner(45.5, -120.5, -1, 96))
    ring += [(52.5-inset, y, h) for y, h in SLOPE]
    ring += list(corner(45.5, 120.5, 0, 315)) + list(corner(-45.5, 120.5, 1, 315))
    ring += [(-52.5+inset, y, h) for y, h in reversed(SLOPE)]
    ring += list(corner(-45.5, -120.5, 2, 96))
    return [ring[-1]] + ring[:-1]


def shell(material, steps, n):
    bm = bmesh.new()
    def point(x, y, z):
        return bm.verts.new((x*.001, y*.001, z*.001))
    def bridge(a, b, hole=False):
        for j in range(int(hole), len(a)):
            k = (j+1) % len(a)
            bm.faces.new((a[j], a[k], b[k], b[j]))
    outer = [[point(x, y, z+h if 5 <= i <= 11 else z) for x, y, h in outline(q, steps)]
             for i, (q, z) in enumerate(PROFILE)]
    for i, (a, b) in enumerate(zip(outer, outer[1:])):
        bridge(a, b, i in (3, 12))
    for ring, z in [(outer[0], 0), (outer[-1], 4)]:
        pole = point(0, 0, z)
        for j, v in enumerate(ring):
            bm.faces.new((pole, ring[j-1], v))
    angles = [(2*j/n-.75)*pi for j in range(n)]
    eye = [[point(r*cos(a), -127.5+q, 48+r*sin(a)) for a in angles] for r, q in PULL]
    for a, b in zip(eye, eye[1:]):
        bridge(a, b)
    for opening, lower, upper in [(eye[0], outer[3], outer[4]), (eye[-1], outer[13], outer[12])]:
        corners = [lower[0], lower[1], upper[1], upper[0]]
        for j, v in enumerate(corners):
            start = j*n//4
            mid = start + n//8
            stop = start + n//4
            w = corners[(j+1) % 4]
            bm.faces.new((v, w, opening[mid]))
            for k in range(start, stop):
                bm.faces.new((v if k < mid else w, opening[k], opening[(k+1)%n]))
    body = new_mesh_object("Ivory shell", bm, material, auto_smooth_deg=40, weighted_normal=False)
    # Keep the four planar walls and both floor faces tangent to the rolled edges.
    mesh = body.data
    count = len(outer[0])
    normals = [(0, 0, 0)] * len(mesh.vertices)
    for v in mesh.vertices:
        row, col = divmod(v.index, count)
        if v.index >= count*len(PROFILE)+2:
            bore = (v.index-count*len(PROFILE)-2)//n
            if bore in (0, len(PULL)-1):
                normals[v.index] = (0, -1 if bore == 0 else 1, 0)
        elif row in (0, len(PROFILE)-1):
            normals[v.index] = (0, 0, -1 if row == 0 else 1)
        elif 2 <= row <= 5 or 11 <= row <= 14:
            x,y,z = v.co
            side = 1 if row <= 5 else -1
            dx = x - min(.0455, max(-.0455, x))
            dy = y - min(.1205, max(-.1205, y))
            r = (dx*dx+dy*dy)**.5
            normals[v.index] = (side*dx/r, side*dy/r, 0)
    mesh.normals_split_custom_set_from_vertices(normals)
    return body


def build():
    body = shell(mat_plastic("Warm ivory", (.83, .794, .70), .42, 4), 5, 40)
    return {"objects": [body]}


def build_colliders(col):
    solids = []
    def prism(x, width, yz):
        bm = bmesh.new()
        rings = [[bm.verts.new((u*.001, y*.001, z*.001)) for y,z in yz]
                 for u in (x-width/2, x+width/2)]
        a,b = rings
        bm.faces.new(a)
        bm.faces.new(b)
        for j in range(len(yz)):
            bm.faces.new((a[j-1],a[j],b[j],b[j-1]))
        solids.append(new_mesh_object(f"UCX_file-magazine-holder_{len(solids)+1:02d}",
                                      bm, col=col, weighted_normal=False))
    prism(0, 101, [(-125.5,0), (125.5,0), (125.5,4), (-125.5,4)])
    prism(0, 98, [(-127.5,4), (-123.5,4), (-123.5,96), (-127.5,96)])
    prism(0, 98, [(123.5,4), (127.5,4), (127.5,315), (123.5,315)])
    # Split at the low end of the incline so the open top stays accessible.
    for sign in (-1, 1):
        prism(sign*50.5, 4, [(-124,4), (-100,4), (-100,96), (-124,96)])
        prism(sign*50.5, 4, [(-100,4), (124,4), (124,315), (100,315), (-100,96)])
    return solids


def layout_uv0(objects, steps=5, n=40):
    mesh = objects[0].data
    path = outline(0, steps)
    count = len(path)
    start = count*len(PROFILE)
    eye = start+2
    assert len(mesh.vertices) == eye+len(PULL)*n
    arc = [0]
    for a, b in zip(path, path[1:]+path[:1]):
        arc.append(arc[-1]+dist(a[:2], b[:2]))
    for face in mesh.polygons:
        idx = list(face.vertices)
        disk = start in idx or start+1 in idx
        bore = min(idx) >= eye
        inner = min(idx) >= 8*count
        wrap = any(i < start and i % count == count-1 for i in idx)
        for loop, i in zip(face.loop_indices, idx):
            x, y, z = mesh.vertices[i].co
            if disk:
                uv = (.19+.36*inner+y*1.29, .087+x*1.29)
            elif bore:
                r, j = divmod(i-eye, n)
                if j == 0 and any((k-eye)%n == n-1 for k in idx):
                    j = n
                uv = (.742+.244*j/n, .064+.01*r)
            else:
                if i >= eye:
                    u = x*1000+45.5
                else:
                    r, j = divmod(i, count)
                    u = arc[count if wrap and j == 0 else j]
                lip = 0
                if i < eye and 5 <= r <= 11:
                    lip = min(r-5, 11-r)*.0018
                uv = (.015+.97*u/arc[-1], (.59 if inner else .177)+1.218*z+lip)
            for layer in mesh.uv_layers:
                layer.data[loop].uv = uv


def layout_lod1_uv0(objects):
    target = objects[0]
    reduced = shell(target.data.materials[0], 3, 24)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(objects, 3, 24)
