"""Double-ended tent mallet with a mortised ash grip and a through eye. CC0 1.0."""

from itertools import pairwise
from math import asin, cos, dist, hypot, pi, sin, tan

import bmesh
import bpy
import numpy as np

from pipeline import turned_vessel as wheel
from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "tent-mallet",
    "name_ja": "ゴム製のペグハンマー",
    "name_en": "Rubber Tent Mallet",
    "category": "outdoors",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["ハンマー", "ペグ", "テント", "金槌", "キャンプ", "ゴムハンマー",
             "タモ", "camping", "mallet", "stake", "tent", "hammer", "rubber", "ash"],
    "description_ja": "テントのペグを打つハンマー。くびれのある赤いゴムの頭にタモ材の柄を取り付け、端にひもを通す穴を開けてある。",
    "description_en": "A red octagonal mallet for driving tent pegs, with a waisted ash handle and an open lanyard eye.",
    "collider_mode": "compound",
    "studio_backdrop": (.279, .317, .317),
    "closeup_targets": [
        ("Grip eye", (.002, -.005, .199), (.016, -.057, .002)),
        ("Mortise", (.002, -.0065, .0485), (.018, -.057, .024)),
        ("Face", (.05, -.006, .026), (.082, -.028, .011)),
        ("Flat", (-.036, -.008, .001), (-.033, -.061, .004)),
    ],
    "cross_sections": [("Tenon", "X", 0), ("Eye", "Z", .1995)],
}


# A flat on the octagonal waist receives the ash tenon. The shoulder seats
# at z=48.5 and the blind socket extends to z=13.5, in millimetres.
HEAD = [(12, 21.5), (17.7, 22.62), (24, 24.38), (30.84, 26.74),
        (32.1, 27), (43.3, 27), (44.62, 26.5), (50.42, 23.2), (51, 22)]
GRIP = [(14.3, 8.58, 5.57), (15.4, 9.6, 6.45), (23.6, 9.6, 6.45),
        (24.4, 9.31, 6.16), (38.5, 9.31, 6.16), (39.2, 9.6, 6.45),
        (48.5, 9.6, 6.45), (48.5, 11, 7.54), (52.8, 11, 8.12),
        (66.2, 10.54, 8.68), (91.8, 9.39, 8.33), (114, 9.17, 8.2),
        (136.5, 9.47, 8.38), (171, 11.03, 9.15), (184, 11.56, 9.47),
        (191, 11.8, 9.56), (195.25, 11.8, 9.56), (199.5, 11.8, 9.56),
        (203.75, 11.8, 9.56), (208, 11.8, 9.56), (210.74, 11.25, 9.14),
        (213, 9.76, 7.91), (214.58, 7.5, 6.07), (215, 5.25, 4.28)]
layout_uv0 = wheel.layout_uv0


def ring_point(j, n, z, rx, ry):
    a = 2*pi*j/n
    return -rx*cos(a), -ry*sin(a), z


class Surface:
    def __init__(self):
        self.bm = bmesh.new()
        self.uv = self.bm.loops.layers.uv.new("Clay")

    def vertex(self, x, y, z):
        return self.bm.verts.new((x*.001, y*.001, z*.001))

    def patch(self, vs, coords):
        face = self.bm.faces.new(vs)
        for loop, (x, y) in zip(face.loops, coords, strict=True):
            loop[self.uv].uv = (x/1024, y/1024)


def hammer_head(material, n):
    mesh = Surface()
    section = HEAD if n == 24 else [p for i, p in enumerate(HEAD) if i not in (2, 3, 6)]
    planes = [(-x, r) for x, r in section[::-1]] + section
    # Flats meet a narrow chamfer on each corner. Start at the underside.
    cross = []
    for i in range(8):
        for k in (-1, 1):
            a = (i-4)*pi/4+k*pi/9
            cross.append((sin(a)/cos(pi/9), cos(a)/cos(pi/9)))
    edges = [0.]
    for a, b in pairwise(cross+cross[:1]):
        edges.append(edges[-1]+dist(a, b))
    levels = [0.]
    for a, b in pairwise(planes):
        levels.append(levels[-1]+dist(a, b))
    rows = [[mesh.vertex(x, y*r, 27+z*r) for y, z in cross] for x, r in planes]

    def uv(i, k):
        return 19+395*levels[i]/levels[-1], 18+643*edges[k]/edges[-1]

    eye = len(section)-1
    for i, (a, b) in enumerate(pairwise(rows)):
        for j in range(16):
            if (i, j) == (eye, 8):
                continue
            k = (j+1) % 16
            mesh.patch((a[j], b[j], b[k], a[k]),
                       (uv(i, j), uv(i+1, j), uv(i+1, j+1), uv(i, j+1)))
    for row, x, u, direction in [(rows[0], -51, 111, 1), (rows[-1], 51, 321, -1)]:
        hub = mesh.vertex(x, 0, 27)
        for j in range(16):
            tri = (row[j-1], row[j], hub)[::direction]
            mesh.patch(tri, [(u-direction*3900*p.co.y, 778+3900*(p.co.z-.027)) for p in tri])

    floor = [mesh.vertex(*ring_point(j, n, 13.5, 9.6, 6.45)) for j in range(n)]
    mouth = [mesh.vertex(*ring_point(j, n, 48.5, 9.6, 6.45)) for j in range(n)]
    corners = (rows[eye][8], rows[eye+1][8], rows[eye+1][9], rows[eye][9])
    u0, v0 = uv(eye, 8)
    u1, v1 = uv(eye+1, 9)
    def deck(tri):
        mesh.patch(tri, [((u0+u1)/2+p.co.x*(u1-u0)/.024,
                          (v0+v1)/2+p.co.y*(v1-v0)/(.043*tan(pi/9))) for p in tri])

    center = mesh.vertex(0, 0, 13.5)
    for j in range(n):
        k = (j+1) % n
        quarter = j//(n//4)
        deck((corners[quarter], mouth[k], mouth[j]))
        if j % (n//4) == 0:
            deck((corners[quarter-1], corners[quarter], mouth[j]))
        u, w = (18+153*p/n for p in (j, j+1))
        mesh.patch((mouth[j], mouth[k], floor[k], floor[j]), [(u, 910), (w, 910), (w, 1004), (u, 1004)])
        tri = (floor[j], floor[k], center)
        mesh.patch(tri, [(296+4800*p.co.x, 952+4800*p.co.y) for p in tri])
    return new_mesh_object("Rubber", mesh.bm, material, auto_smooth_deg=19, weighted_normal=False)


def handle(material, n):
    mesh = Surface()
    steps = GRIP if n == 24 else [p for i, p in enumerate(GRIP) if i not in (9, 12, 14, 20, 22)]
    centre = steps.index((199.5, 11.8, 9.56))
    arc = [0.]
    for a, b in pairwise(steps):
        arc.append(arc[-1]+hypot(b[0]-a[0], b[1]-a[1]))
    half = n//8
    rows = []
    for i, step in enumerate(steps):
        ring = []
        for j in range(n):
            inside = abs(i-centre) < 2 and abs(j % (n//2)-n//4) < half
            ring.append(None if inside else mesh.vertex(*ring_point(j, n, *step)))
        rows.append(ring)

    def uv(i, j):
        return 461+311*j/n, 20+982*arc[i]/arc[-1]

    for i, (lower, upper) in enumerate(pairwise(rows)):
        for j in range(n):
            if centre-2 <= i < centre+2 and half <= j % (n//2) < 3*half:
                continue
            k = (j+1) % n
            mesh.patch((lower[j], lower[k], upper[k], upper[j]),
                       (uv(i, j), uv(i, j+1), uv(i+1, j+1), uv(i+1, j)))
    for row, z, v, sign in [(rows[0], 14.3, 687, -1), (rows[-1], 215, 874, 1)]:
        hub = mesh.vertex(0, 0, z)
        for j in range(n):
            tri = (row[j-1], row[j], hub)[::sign]
            mesh.patch(tri, [(898+8400*p.co.x, v+8400*p.co.y*sign) for p in tri])

    # Cut the same opening through each side of the oval grip. The entry
    # follows its surface. The inner loop and the through bore are cylindrical.
    bounds = [(i, -2) for i in range(-half, half)]+[(half, j) for j in range(-2, 2)]
    bounds += [(i, 2) for i in range(half, -half, -1)]+[(-half, j) for j in range(2, -2, -1)]
    m = len(bounds)
    yc = uv(centre, 0)[1]
    scale = 982/arc[-1]
    bore = []
    for side in (-1, 1):
        frame, lip, wall, mapped, chart, inset = [], [], [], [], [], []
        for x, h in bounds:
            j = n//4+x
            if side > 0:
                j = n-j
            frame.append(rows[centre+h][j])
            mapped.append(uv(centre+h, j))
            r = hypot(x/half, h/2)
            u, v = x/(half*r), h/(2*r)
            a = asin(5.84*u/11.8)
            lip.append(mesh.vertex(5.84*u, side*9.56*cos(a), 199.5+5.84*v))
            wall.append(mesh.vertex(4.65*u, side*7.70, 199.5+4.65*v))
            origin = 461+311*(.5+.25*side)
            chart.append((origin-side*311*a/(2*pi), yc+scale*5.84*v))
            b = asin(4.65*u/11.8)
            inset.append((origin-side*311*b/(2*pi), yc+scale*4.65*v))
        for out, inner, ua, ub in [(frame, lip, mapped, chart), (lip, wall, chart, inset)]:
            for i in range(m):
                pts = [out[i-1], out[i], inner[i], inner[i-1]]
                tex = [ua[i-1], ua[i], ub[i], ub[i-1]]
                mesh.patch(pts[::-side], tex[::-side])
        bore.append(wall)
    front, back = bore
    for i in range(m):
        j = (i+1) % m
        u, w = (812+186*p/m for p in (i, i+1))
        mesh.patch((front[i], front[j], back[j], back[i]), [(u, 32), (w, 32), (w, 128), (u, 128)])

    return new_mesh_object("Ash", mesh.bm, material, auto_smooth_deg=51, weighted_normal=False)


def build():
    v, u = np.mgrid[.5:1024, .5:1024]
    _, _, _, noise = wheel.fields([(1, 0), (1, 1)], 4144)
    ash = u > 437
    arc = [0.]
    for a, b in pairwise(GRIP):
        arc.append(arc[-1]+hypot(b[0]-a[0], b[1]-a[1]))
    angle = (u-461)*2*pi/311
    rx = np.interp((v-20)*arc[-1]/982, arc, [p[1] for p in GRIP])
    ry = np.interp((v-20)*arc[-1]/982, arc, [p[2] for p in GRIP])
    ends = (u > 795) & (v > 500)
    x = np.where(ends, (u-898)/8.4, -np.cos(angle)*rx)
    y = np.where(ends, np.where(v < 775, 687-v, v-874)/8.4, -np.sin(angle)*ry)
    # The drill crosses the same growth rings as the outside of the grip.
    bore = (u > 795) & ~ends
    path_x = [i/hypot(i, j*1.5) for i, j in
              ([(i, -2) for i in range(-3, 3)]+[(3, j) for j in range(-2, 2)]+
               [(i, 2) for i in range(3, -3, -1)]+[(-3, j) for j in range(2, -3, -1)])]
    x = np.where(bore, 4.65*np.interp((u-812)*20/186, np.arange(21), path_x), x)
    y = np.where(bore, (v-80)*7.7/48, y)
    fibre = noise(51, 464)
    fine = noise(783, 735)
    flecks = noise(194, 263)
    drift = noise(8, 37)
    for field in (fibre, fine, drift):
        blend = np.clip((u[:, 720:772]-720)/52, 0, 1)
        field[:, 720:772] += blend*(field[:, 409:461]-field[:, 720:772])
    path = np.hypot(x-17.53, y+2.68)+.163*drift
    rings = (.5+.5*np.sin(4.66*path+.65*np.sin(2.46*path)))**4
    wood = (1-.29*rings+.064*fibre+.035*fine-.122*bore)[..., None]*(.751, .495, .226)
    fleck = np.clip((flecks+.16*fine-1.37)*1.38, 0, 1)
    wear = np.clip((v-688)/47, 0, 1)*np.clip((885-v)/33, 0, 1)
    rubber = (1+.084*fine+.048*flecks-.173*fleck)[..., None]*(.288, .047, .032)
    rubber += (wear*(.076+.23*fleck))[..., None]*(.32, .23, .19)
    colour = np.where(ash[..., None], wood, rubber)
    relief = np.where(ash, .041*fibre-.063*rings+.024*fine, .107*fine-.12*fleck)
    rough = np.where(ash, .408+.04*fibre+.055*rings, .695+.049*fine-.065*wear)
    mat = mat_relief("Vulcanised rubber and ash", colour, relief, rough)
    return {"objects": [hammer_head(mat, 24), handle(mat, 24)]}


def layout_lod1_uv0(objects):
    for obj, create in zip(sorted(objects, key=lambda o: min(v.co.z for v in o.data.vertices)),
                           [hammer_head, handle], strict=True):
        reduced = create(obj.data.materials[0], 16)
        obj.modifiers.clear()
        obj.data = reduced.data
        bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    def hull(name, points):
        bm = bmesh.new()
        vertices = [(bm.verts.new(coord), coord) for coord in points]
        bmesh.ops.convex_hull(bm, input=list(bm.verts))
        loose = [v for v in bm.verts if not v.link_faces]
        if loose:
            bmesh.ops.delete(bm, geom=loose, context="VERTS")
        for v, coord in vertices:
            if v.is_valid:
                v.co = tuple(a*.001 for a in coord)
        return new_mesh_object(name, bm, col=col, weighted_normal=False)

    angles = [(i-4)*pi/4+k*pi/9 for i in range(8) for k in (-1, 1)]
    section = [(0, 21.5)]+HEAD[4:]
    parts = [hull("Strike", [(x*side, r*sin(a)/cos(pi/9), 27+r*cos(a)/cos(pi/9))
                              for x, r in section for a in angles]) for side in (-1, 1)]

    # Split around an inscribed octagon so a cord can pass through the grip.
    def oval(z, rx, ry):
        return [ring_point(j, 24, z, rx, ry) for j in range(24)]

    d = 4.45
    k = d*tan(pi/8)
    y0 = 9.56*cos(asin(d/11.8))
    z0 = 199.5
    parts.append(hull("Shaft", [pt for z, rx, ry in [GRIP[7], (52.8, 11.1, 8.21), GRIP[9], GRIP[15], (z0-d, 11.8, 9.56)]
                                for pt in oval(z, rx, ry)]))
    parts.append(hull("Pommel", [pt for z, rx, ry in [(z0+d, 11.8, 9.56)]+GRIP[-5:]
                                 for pt in oval(z, rx, ry)]))
    for s in (-1, 1):
        edge = []
        for z in (z0-d, z0+d):
            edge.extend(p for p in oval(z, 11.8, 9.56) if s*p[0] > d)
            edge.extend([(s*d, -y0, z), (s*d, y0, z)])
        parts.append(hull("Eye side", edge))
        for t in (-1, 1):
            parts.append(hull("Eye bevel", [(s*x, a*y, z0+t*h) for a in (-1, 1)
                                            for x, h, y in ((d, k, y0), (d, d, y0),
                                                            (k, d, 9.56*cos(asin(k/11.8))))]))
    return parts
