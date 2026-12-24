"""Oak Cafe Chair: rear legs run through as back posts, tenoned aprons, H-stretcher, dished seat.

Original procedural work dedicated to the public domain (CC0 1.0). Front faces -Y, units are metres.
"""
from __future__ import annotations

import math

import bmesh
from mathutils import Matrix, Vector

from pipeline.craft_lib import make_bolt_or_rivet, make_lathe, new_mesh_object
from pipeline.pbr_materials import mat_metal, mat_rubber, mat_wood

PROP_META = {
    "id": "oak-cafe-chair",
    "name_ja": "オーク材カフェチェア",
    "name_en": "Oak Cafe Chair",
    "category": "furniture",
    "budget_tier": "furniture",
    "tex_res": 2048,
    "tags": [
        "椅子", "チェア", "カフェ", "ビストロ", "オーク", "木製", "家具", "ダイニング", "喫茶店",
        "chair", "cafe", "bistro", "oak", "wood", "furniture", "dining", "seat",
    ],
    "description_ja": (
        "座ぐりを施した無垢オークの座面に、曲げ木の笠木と3本の背棒を組んだカフェチェア。"
        "座面は後脚を欠き込んで幕板に載せ、幕板とH型の貫はほぞで脚に差し込み、座裏の四隅を真鍮の隅金具で補強しています。"
    ),
    "description_en": (
        "Cafe chair with a saddle-dished solid oak seat, a steam-bent oak crest rail and three back spindles. "
        "The seat is notched around the back posts and rests on all four aprons. Aprons and the H-stretcher are "
        "tenoned into the legs, with brass corner braces under the seat."
    ),
    "collider_mode": "boxes",
    "closeup_targets": [
        ("ground contact: front leg and glide", (0.196, -0.222, 0.035), (0.20, -0.42, 0.10)),
        ("seat, back post and spindle seating", (0.105, 0.135, 0.475), (0.30, -0.46, 0.30)),
        ("steam-bent crest rail on back post", (0.175, 0.200, 0.765), (0.30, -0.36, 0.24)),
        ("underside: brass corner brace and tenoned aprons", (0.135, -0.140, 0.395), (-0.27, 0.30, -0.27)),
    ],
    "cross_sections": [
        ("Seat on back apron, spindle, crest (X=3mm)", "X", 0.003),
        ("Seat on both side aprons (Y=+120mm)", "Y", 0.120),
    ],
}

SEAT_TOP, SEAT_BOTTOM = 0.455, 0.423
APRON_TOP, APRON_BOTTOM = 0.4275, 0.368  # housed 4.5 mm into the seat, so a simplified LOD cannot open the joint
RUNG_Z = 0.165
EMBED = 0.0030  # shoulders sit this far inside the mating face, so no joint opens when LOD1 flattens the leg curve
TENON = 0.0103  # stops short of the neighbouring apron's tenon inside the same leg
EASE = 0.002  # hidden leg shoulders are chamfered: LOD1 normals taken from a hard edge would darken the leg
CENTRE_Y = 0.0045  # half the front/back overhang difference; removes it so the origin is the true centre


def _spline(knots, z):
    """Smooth curve through (z, value) knots (finite-difference Hermite)."""
    if z <= knots[0][0]:
        return knots[0][1]
    if z >= knots[-1][0]:
        return knots[-1][1]
    i = next(k for k in range(len(knots) - 1) if z <= knots[k + 1][0])

    def slope(k):
        a, b = knots[max(0, k - 1)], knots[min(len(knots) - 1, k + 1)]
        return (b[1] - a[1]) / (b[0] - a[0])

    (z0, v0), (z1, v1) = knots[i], knots[i + 1]
    h = z1 - z0
    t = (z - z0) / h
    return (
        (2 * t**3 - 3 * t**2 + 1) * v0 + (t**3 - 2 * t**2 + t) * h * slope(i)
        + (3 * t**2 - 2 * t**3) * v1 + (t**3 - t**2) * h * slope(i + 1)
    )


def _smooth(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3.0 - 2.0 * t)


def _section(hw, hd, rc, per_corner):
    """Rounded rectangle; rc == hw == hd gives an evenly spaced circle, so sections can morph."""
    pts = []
    for q, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        for k in range(per_corner):
            a = math.radians(90.0 * (q + (k + 0.5) / per_corner))
            pts.append((sx * (hw - rc) + rc * math.cos(a), sy * (hd - rc) + rc * math.sin(a)))
    return pts


def _rail_section(hw, hd, rc):
    """Rail profile: square top corners (housed in the seat, so no rounded groove shows), eased lower edges."""
    pts = [(hw, hd), (-hw, hd)]
    for sx, start in ((-1, 180.0), (1, 270.0)):
        for k in range(3):
            a = math.radians(start + 45.0 * k)
            pts.append((sx * (hw - rc) + rc * math.cos(a), rc - hd + rc * math.sin(a)))
    return pts


def _loft(name, rings, mat, grain=None, smooth_deg=50.0, pole=None):
    """Closed solid through equal-count rings; optional centre pole instead of the last flat cap.

    `grain` mirrors `rings` (pole last) with each point's place in the straight board the part was cut from.
    """
    bm = bmesh.new()
    layer = bm.verts.layers.float_vector.new("grain") if grain is not None else None
    loops = [[bm.verts.new(p) for p in ring] for ring in rings]
    n = len(loops[0])
    for a, b in zip(loops, loops[1:]):
        for i in range(n):
            j = (i + 1) % n
            bm.faces.new((a[i], a[j], b[j], b[i]))
    bm.faces.new(loops[0][::-1])
    if pole is None:
        bm.faces.new(loops[-1])
    else:
        tip = bm.verts.new(pole)
        for i in range(n):
            bm.faces.new((loops[-1][i], loops[-1][(i + 1) % n], tip))
        loops.append([tip])
    if grain is not None:
        for loop, coords in zip(loops, grain, strict=True):
            for v, g in zip(loop, coords, strict=True):
                v[layer] = g
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth_deg)


def _board(name, across, along, pith=(0.14, 0.16), stretch=1.0):
    """Grain coordinates for one point: offset from the pith across the grain, distance along it."""
    k = sum(ord(c) * (i + 3) for i, c in enumerate(name))  # each part comes from a different piece of stock
    return Vector((across[0] + pith[0] + 0.0013 * (k % 23), across[1] + pith[1] + 0.0017 * (k % 19),
                   along * stretch + 0.37 * (k % 11)))


def _wood(name, **kwargs):
    """Library wood that reads the "grain" attribute, so the figure follows leaning and bent parts."""
    mat = mat_wood(name, grain_axis="Z", **kwargs)
    nt = mat.node_tree
    attr = nt.nodes.new("ShaderNodeAttribute")
    attr.attribute_name = "grain"
    for node in list(nt.nodes):
        if node.type == "MAPPING":
            nt.links.new(attr.outputs["Vector"], node.inputs["Vector"])
        elif node.type == "TEX_WAVE":
            # The atlas holds 0.9 mm per texel: finer wobble and the hard step of the saw wave would bake as stairs
            node.inputs["Detail"].default_value = 2.0
            targets = [link.to_socket for link in node.outputs["Fac"].links]
            ramp = nt.nodes.new("ShaderNodeValToRGB")
            stops = ramp.color_ramp.elements
            stops[1].color = (0.0, 0.0, 0.0, 1.0)
            for position in (0.64, 0.70):
                stops.new(position).color = (1.0, 1.0, 1.0, 1.0)
            nt.links.new(node.outputs["Fac"], ramp.inputs["Fac"])
            for target in targets:
                nt.links.new(ramp.outputs["Color"], target)
    return mat


# --- Legs: centre line, half width and roundness (1 = turned, ~0.2 = square stock) by height ----------

FRONT_HALF = [(0.0, 0.0125), (0.155, 0.0150), (0.30, 0.0176), (0.362, 0.0180), (0.43, 0.0180)]
POST_X = [(0.0, 0.198), (0.20, 0.189), (0.43, 0.180), (0.60, 0.182), (0.75, 0.190), (0.79, 0.192)]
POST_Y = [(0.0, 0.222), (0.155, 0.2005), (0.30, 0.182), (0.43, 0.169), (0.55, 0.1735),
          (0.65, 0.188), (0.75, 0.2072), (0.79, 0.2136)]
POST_HALF = [(0.0, 0.0125), (0.155, 0.0146), (0.30, 0.0164), (0.362, 0.0168), (0.47, 0.0164),
             (0.60, 0.0136), (0.75, 0.0105)]
LEG_HEIGHTS = (0.0055, 0.10, 0.20, 0.275, 0.293, 0.31, 0.327, 0.345, 0.3655)
POST_HEIGHTS = (0.42, 0.465, 0.485, 0.505, 0.525, 0.545, 0.57, 0.60, 0.65, 0.70, 0.757)


def _roundness(z):
    """1 = turned, 0.25 = square stock. Both transitions ease in and out, so the outline has no knee."""
    square = _smooth((z - 0.275) / 0.070) * (1.0 - _smooth((z - 0.465) / 0.135))
    return 1.0 - 0.75 * square


def _front_leg(z):
    t = z / SEAT_BOTTOM
    return 0.205 - 0.025 * t, -0.228 + 0.046 * t, _spline(FRONT_HALF, z)


def _back_post(z):
    return _spline(POST_X, z), _spline(POST_Y, z), _spline(POST_HALF, z)


def _mirror(leg):
    return lambda z: (-leg(z)[0], *leg(z)[1:])


def _leg(name, leg, heights, tenon_r, tenon_top, mat):
    rings, grain = [], []

    def ring(z, half=None, inset=0.0):
        x, y, h = leg(z)
        h = half or h - inset
        sec = _section(h, h, h if half else h * _roundness(z), 4)
        rings.append([Vector((x + u, y + v, z)) for u, v in sec])
        grain.append([_board(name, uv, z, stretch=0.5) for uv in sec])

    ring(0.003, leg(0.0)[2] - 0.002)
    for z in heights:
        ring(z)
    shoulder = heights[-1] + EASE
    ring(shoulder, inset=EASE)
    ring(shoulder, tenon_r)
    ring(tenon_top, tenon_r)
    return _loft(name, rings, mat, grain)


def _apron(name, leg_a, leg_b, arch, mat):
    """Rail between two leaning legs: shoulders are cut to the lean, stepped tenons run into the legs."""
    rings, grain = [], []

    def ring(t, thick=1.0, tall=1.0, depth=0.0):
        z_low = APRON_BOTTOM + arch * math.sin(math.pi * t)
        mid, half = (APRON_TOP + z_low) * 0.5, (APRON_TOP - z_low) * 0.5
        out, coords = [], []
        for v, w in _rail_section(0.010 * thick, half * tall, 0.0024 * thick):
            z = mid + w
            (ax, ay, ah), (bx, by, bh) = leg_a(z), leg_b(z)
            d = Vector((bx - ax, by - ay))
            length = d.length
            d /= length
            s0 = ah - EMBED - depth
            s1 = length - (bh - EMBED - depth)
            s = s0 + (s1 - s0) * t
            out.append(Vector((ax + d.x * s - d.y * v, ay + d.y * s + d.x * v, z)))
            coords.append(_board(name, (v, z - APRON_BOTTOM), s))
        rings.append(out)
        grain.append(coords)

    ring(0.0, 0.5, 0.64, TENON)
    ring(0.0, 0.5, 0.64)
    for k in range(7):
        ring(k / 6.0)
    ring(1.0, 0.5, 0.64)
    ring(1.0, 0.5, 0.64, TENON)
    return _loft(name, rings, mat, grain)


def _turned(name, point, radius, steps, mat):
    """Turned bar along point(t), t in 0..1, with radius(t)."""
    rings, grain = [], []
    length = (point(1.0) - point(0.0)).length
    for t in steps:
        p = point(t)
        d = (point(min(1.0, t + 0.01)) - point(max(0.0, t - 0.01))).normalized()
        side = d.cross(Vector((0, 0, 1)) if abs(d.z) < 0.7 else Vector((0, 1, 0))).normalized()
        other = side.cross(d)
        sec = _section(radius(t), radius(t), radius(t), 3)
        rings.append([p + side * u + other * v for u, v in sec])
        grain.append([_board(name, uv, t * length, stretch=0.4) for uv in sec])
    return _loft(name, rings, mat, grain)


def _rung(name, p0, p1, r_end, r_mid, mat):
    p0, p1 = Vector(p0), Vector(p1)
    return _turned(
        name, lambda t: p0.lerp(p1, t), lambda t: r_end + (r_mid - r_end) * math.sin(math.pi * t) ** 0.8,
        (0.0, 0.10, 0.28, 0.5, 0.72, 0.90, 1.0), mat,
    )


# --- Seat ---------------------------------------------------------------------------------------------

def _seat_outline():
    """Counter-clockwise plan as (point, inset direction of the edge profile).

    The rear corners are notched around the back posts. Notch faces sit about 2 mm inside the posts and take
    no edge rounding, so the rounded side and rear edges die into the posts without a gap. The tongue between
    the posts runs past the back apron, whose full thickness is covered by the flat underside.
    """
    corners = [((-0.2215, -0.222), 0.060, 8, 7), ((0.2215, -0.222), 0.060, 8, 5),
               ((0.1995, 0.1544), 0.005, 3, 0), ((0.1655, 0.1544), 0.0, 0, 0), ((0.1655, 0.1920), 0.006, 3, 5),
               ((-0.1655, 0.1920), 0.006, 3, 0), ((-0.1655, 0.1544), 0.0, 0, 0), ((-0.1995, 0.1544), 0.005, 3, 5)]
    count = len(corners)
    arcs = []
    for i, (c, r, m, _) in enumerate(corners):
        c = Vector(c)
        a = (Vector(corners[i - 1][0]) - c).normalized()
        b = (Vector(corners[(i + 1) % count][0]) - c).normalized()
        if m == 0:
            arcs.append([c])
            continue
        half = a.angle(b) * 0.5
        centre = c + (a + b).normalized() * (r / math.sin(half))
        start = c + a * (r / math.tan(half)) - centre
        arcs.append([centre + Matrix.Rotation((math.pi - 2.0 * half) * k / m, 2) @ start for k in range(m + 1)])
    pts, corner_of = [], []
    for i, arc in enumerate(arcs):
        cuts, nxt = corners[i][3], arcs[(i + 1) % count][0]
        pts += arc
        corner_of += [i] * len(arc)
        pts += [arc[-1].lerp(nxt, (k + 1) / (cuts + 1)) for k in range(cuts)]
        corner_of += [None] * cuts
    # Bow the front edge gently forward
    pts = [Vector((p.x, p.y - 0.013 * _smooth((-p.y - 0.12) / 0.10) * (1.0 - (p.x / 0.222) ** 2))) for p in pts]
    side = Vector((0.3764, 0.0220)).normalized()
    fixed = {2: side, 7: Vector((-side.x, side.y)), 3: Vector((0, 0)), 6: Vector((0, 0)),
             4: Vector((0, 1)), 5: Vector((0, 1))}
    out = []
    for k, p in enumerate(pts):
        t = pts[(k + 1) % len(pts)] - pts[k - 1]
        out.append((p, fixed.get(corner_of[k], Vector((t.y, -t.x)).normalized())))
    return out


def _dish(x, y):
    """Two thigh wells split by a front pommel, merging into one bowl towards the back."""
    wells = math.exp(-(((x - 0.078) / 0.072) ** 2)) + math.exp(-(((x + 0.078) / 0.072) ** 2))
    merge = 0.36 * math.exp(-((x / 0.055) ** 2)) * _smooth((y + 0.05) / 0.11)
    return 0.0145 * (wells + merge) * math.exp(-(((y - 0.015) / 0.125) ** 2))


def _seat(mat):
    outline = _seat_outline()
    under, over = 0.005, 0.013  # tight underside edge keeps the flat bearing over the aprons; soft top edge
    profile = [(under * (1.0 - math.sin(a)), SEAT_BOTTOM + under * (1.0 - math.cos(a)))
               for a in map(math.radians, (0, 45, 90))]
    profile += [(over * (1.0 - math.cos(a)), SEAT_TOP - over * (1.0 - math.sin(a)))
                for a in map(math.radians, (0, 30, 60, 90))]
    rings = [[Vector((p.x - q.x * inset, p.y - q.y * inset, z)) for p, q in outline] for inset, z in profile]
    top = rings[-1]
    centre = Vector((0.0, -0.02))
    for s in (0.92, 0.80, 0.64, 0.45, 0.24):
        ring = []
        for p in top:
            x, y = centre.x + (p.x - centre.x) * s, centre.y + (p.y - centre.y) * s
            ring.append(Vector((x, y, SEAT_TOP - _dish(x, y) * _smooth((1.0 - s) / 0.30))))
        rings.append(ring)
    pole = Vector((centre.x, centre.y, SEAT_TOP - _dish(centre.x, centre.y)))

    def plain_sawn(p):  # pith below the board and tilted to it, which draws cathedral arches on the top face
        return Vector((p.x + 0.014, 0.085 + p.z - SEAT_BOTTOM + 0.055 * p.y, p.y))

    grain = [[plain_sawn(p) for p in ring] for ring in rings] + [[plain_sawn(pole)]]
    return _loft("Seat", rings, mat, grain, pole=pole)


# --- Back ---------------------------------------------------------------------------------------------

def _crest_y(x, z):
    """Bent centre line of the crest rail, leaning back at the same rake as the posts."""
    return 0.232 - 0.020 * (x / 0.19) ** 2 + (z - 0.78) * 0.16


def _crest(mat):
    """One solid steam-bent rail with a single rounded edge; the grain follows the bend."""
    half_l, r, bow = 0.230, 0.024, 0.040 / 0.19**2
    cols = [((half_l - r) * k / 10.0, 0.0) for k in range(11)]
    for k in range(1, 9):
        a = math.radians(90.0 * k / 8.0)
        cols.append((half_l - r + r * math.sin(a), r * (1.0 - math.cos(a))))
    cols = [(-x, drop) for x, drop in cols[:0:-1]] + cols
    upper = [Vector((x, 0.820 - 0.012 * (x / 0.23) ** 2 - drop)) for x, drop in cols]
    lower = [Vector((x, 0.752 - 0.006 * (x / 0.23) ** 2 + drop)) for x, drop in cols]
    outline = upper + lower[::-1]
    n, m = len(outline), len(cols)
    normals = []
    for i in range(n):
        t = outline[(i + 1) % n] - outline[i - 1]
        normals.append(Vector((-t.y, t.x)).normalized())

    bm = bmesh.new()
    layer = bm.verts.layers.float_vector.new("grain")
    loops = []
    # (offset through the thickness, inset of the outline): each face eases into the outer edge
    for v, inset in ((-0.0112, 0.0050), (-0.00874, 0.00146), (-0.0028, 0.0), (0.0028, 0.0), (0.00874, 0.00146), (0.0112, 0.0050)):
        loop = []
        for p, q in zip(outline, normals):
            x, z = p.x - q.x * inset, p.y - q.y * inset
            across = Vector((bow * x, 1.0)).normalized()  # square to the bend
            vert = bm.verts.new((x + across.x * v, _crest_y(x, z) + across.y * v, z))
            vert[layer] = _board("Crest", (v, z - 0.75), x + bow * bow * x**3 / 6.0, pith=(0.09, 0.10))
            loop.append(vert)
        loops.append(loop)
    for a, b in zip(loops, loops[1:]):
        for i in range(n):
            j = (i + 1) % n
            bm.faces.new((a[i], a[j], b[j], b[i]))
    for loop in (loops[0], loops[-1]):
        for i in range(m - 1):
            bm.faces.new((loop[i], loop[i + 1], loop[n - 2 - i], loop[n - 1 - i]))
    return new_mesh_object("CrestRail", bm, mat=mat, auto_smooth_deg=50.0)


def _spindle(name, x_seat, x_crest, mat):
    base = Vector((x_seat, 0.1590, SEAT_TOP - 0.018))
    tip = Vector((x_crest, _crest_y(x_crest, 0.787), 0.787))

    def point(t):
        p = base.lerp(tip, t)
        p.y -= 0.004 * math.sin(math.pi * t)
        return p

    return _turned(
        name, point, lambda t: 0.0060 + 0.0026 * math.sin(math.pi * min(1.0, t * 1.06)) ** 0.9,
        (0.0, 0.10, 0.26, 0.46, 0.66, 0.85, 1.0), mat,
    )


# --- Hardware -----------------------------------------------------------------------------------------

def _slotted_screw(name, pos, normal, mat):
    """Raised cheese-head wood screw with a cut driver slot and its shank run into the apron."""
    r, h, slot, depth, k = 0.0043, 0.0034, 0.0008, 0.0017, 5
    a = math.asin(slot / r)
    arc = [(r * math.cos(t), r * math.sin(t)) for t in (a + (math.pi - 2.0 * a) * i / k for i in range(k + 1))]
    rim = arc + [(-x, -y) for x, y in arc]
    n, cut = len(rim), (0, k, k + 1, 2 * k + 1)
    bm = bmesh.new()

    def level(z, idx):
        taper = 1.0 - 0.16 * z / h
        return {i: bm.verts.new((rim[i][0] * taper, rim[i][1] * taper, z)) for i in idx}

    low, top, floor = level(0.0, range(n)), level(h, range(n)), level(h - depth, cut)
    for i in range(n):
        j = (i + 1) % n
        if i in (k, n - 1):  # open end of the slot
            bm.faces.new((low[i], low[j], floor[j], floor[i]))
            continue
        wall = [low[i], low[j]] + ([floor[j]] if j in floor else []) + [top[j], top[i]]
        bm.faces.new(wall + ([floor[i]] if i in floor else []))
    bm.faces.new([floor[i] for i in cut])
    for i, j in ((0, k), (k + 1, n - 1)):
        bm.faces.new((floor[i], floor[j], top[j], top[i]))
        bm.faces.new([top[q] for q in range(i, j + 1)])
    bm.faces.new([low[i] for i in range(n)])
    shank = [[bm.verts.new((0.0017 * math.cos(q), 0.0017 * math.sin(q), z)) for q in (math.tau * i / 6 for i in range(6))]
             for z in (-0.011, 0.0004)]
    for i in range(6):
        bm.faces.new((shank[0][i], shank[0][(i + 1) % 6], shank[1][(i + 1) % 6], shank[1][i]))
    bm.faces.new(shank[0])
    bm.faces.new(shank[1])
    turn = Vector((0, 0, 1)).rotation_difference(Vector(normal)).to_matrix().to_4x4()
    bmesh.ops.transform(bm, matrix=Matrix.Translation(pos) @ turn, verts=bm.verts)
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=30.0)


def _glides(name, legs, mat):
    """Both floor glides of one side in a single mesh: LOD1 drops parts under 32 mm and would lift the chair 3 mm."""
    profile = ((0.0086, 0.0), (0.0095, 0.0009), (0.0095, 0.008))
    bm = bmesh.new()
    for leg in legs:
        x, y, _ = leg(0.0)
        rings = [[bm.verts.new((x + r * math.cos(a), y + r * math.sin(a), z)) for a in (math.tau * i / 10 for i in range(10))]
                 for r, z in profile]
        for a, b in zip(rings, rings[1:]):
            for i in range(10):
                bm.faces.new((a[i], a[(i + 1) % 10], b[(i + 1) % 10], b[i]))
        bm.faces.new(rings[0][::-1])
        bm.faces.new(rings[-1])
    return new_mesh_object(name, bm, mat=mat)


def _corner_brace(name, leg, sx, sy, mat, steel):
    """Folded brass plate screwed to both aprons; a steel hanger bolt and washer draw it to the leg."""
    t, face = 0.0022, 0.0097
    outer = [(0.066, face), (0.046, face), (face, 0.046), (face, 0.066)]
    inner = [(0.066, face + t), (0.046 + 0.414 * t, face + t), (face + t, 0.046 + 0.414 * t), (face + t, 0.066)]

    def place(a, b, z):
        x, y, _ = leg(z)
        return Vector((x - sx * a, y + sy * b, z))

    z0, z1 = 0.386, 0.412
    objs = [_loft(f"{name}_Plate", [
        [place(*q, z0), place(*r, z0), place(*r, z1), place(*q, z1)] for q, r in zip(outer, inner)
    ], mat, smooth_deg=30.0)]
    zc = (z0 + z1) * 0.5
    surf = face + t - 0.0003
    for tag, a, b, nrm in (("ScrewA", 0.057, surf, (0, sy, 0)), ("ScrewB", surf, 0.057, (-sx, 0, 0))):
        objs.append(_slotted_screw(f"{name}_{tag}", place(a, b, zc), nrm, steel))
    m = (0.046 + face) * 0.5 + t * 0.7071 - 0.0002
    axis = Vector((-sx, sy, 0)).normalized()
    seat = place(m, m, zc)
    turn = Vector((0, 0, 1)).rotation_difference(axis).to_euler()
    objs.append(make_lathe(f"{name}_Washer", [(0, 0), (0.0088, 0), (0.0088, 0.0014), (0, 0.0014)], segments=12,
                           center=tuple(seat), rotation=tuple(turn), mat=steel, auto_smooth_deg=30.0))
    objs.append(make_bolt_or_rivet(f"{name}_HangerBolt", 0.0062, 0.0056, 0.0030, 0.034,
                                   tuple(seat + axis * 0.0013), tuple(axis), style="hex", mat=steel))
    return objs


def build() -> dict:
    tones = ((0.50, 0.345, 0.19), (0.335, 0.212, 0.108))
    oak = _wood("Oak", wear=0.14, color_override=tones)
    brass = mat_metal("Brass", kind="aged_brass", wear=0.12)
    steel = mat_metal("Zinc_Steel", kind="brushed_steel", wear=0.10)
    nylon = mat_rubber("Glide")

    objs = [_seat(oak)]
    legs = {}
    for side, sx in (("R", 1), ("L", -1)):
        front = _front_leg if sx > 0 else _mirror(_front_leg)
        post = _back_post if sx > 0 else _mirror(_back_post)
        legs[side] = (front, post)
        objs.append(_leg(f"FrontLeg_{side}", front, (*LEG_HEIGHTS, APRON_TOP), 0.0095, 0.440, oak))
        objs.append(_leg(f"BackPost_{side}", post, LEG_HEIGHTS + POST_HEIGHTS, 0.0060, 0.788, oak))
        objs.append(_apron(f"SideApron_{side}", front, post, 0.007, oak))
        (fx, fy, _), (px, py, _) = front(RUNG_Z), post(RUNG_Z)
        objs.append(_rung(f"SideRung_{side}", (fx, fy, RUNG_Z), (px, py, RUNG_Z), 0.0080, 0.0112, oak))
        objs.append(_glides(f"Glides_{side}", (front, post), nylon))
        for tag, leg, sy in (("F", front, 1), ("B", post, -1)):
            objs += _corner_brace(f"Brace_{tag}{side}", leg, sx, sy, brass, steel)

    objs.append(_apron("FrontApron", legs["L"][0], legs["R"][0], 0.011, oak))
    objs.append(_apron("BackApron", legs["L"][1], legs["R"][1], 0.011, oak))

    # Cross rung of the H joins the side rungs at their thickest point
    mid = [(Vector(legs[s][0](RUNG_Z)[:2]) + Vector(legs[s][1](RUNG_Z)[:2])) * 0.5 for s in ("L", "R")]
    objs.append(_rung("CrossRung", (*mid[0], RUNG_Z), (*mid[1], RUNG_Z), 0.0072, 0.0104, oak))

    objs.append(_crest(oak))
    for tag, x0, x1 in (("L", -0.076, -0.090), ("C", 0.0, 0.0), ("R", 0.076, 0.090)):
        objs.append(_spindle(f"Spindle_{tag}", x0, x1, oak))

    for o in objs:
        o.data.transform(Matrix.Translation((0.0, -CENTRE_Y, 0.0)))

    collider_boxes = [
        ((0.0, -0.0265, 0.412), (0.440, 0.428, 0.090)),
        ((0.0, 0.196, 0.640), (0.460, 0.090, 0.362)),
        ((0.194, -0.211, 0.184), (0.050, 0.066, 0.368)),
        ((-0.194, -0.211, 0.184), (0.050, 0.066, 0.368)),
        ((0.190, 0.192, 0.184), (0.046, 0.076, 0.368)),
        ((-0.190, 0.192, 0.184), (0.046, 0.076, 0.368)),
    ]
    return {"objects": objs, "glass_objects": [], "collider_boxes": collider_boxes}
