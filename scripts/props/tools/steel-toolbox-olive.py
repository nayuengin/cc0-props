"""Olive-drab painted steel toolbox: hip-roof lid closing over a folded sheet-steel tub.

Geometry is identical to steel-toolbox-red; only the finish differs.
Axes: X = length, -Y = front (latch side), Z = up.  All dimensions in metres.
"""

import math

import bmesh
from mathutils import Matrix, Vector

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_metal, mat_rubber

PROP_META = {
    "id": "steel-toolbox-olive",
    "name_ja": "スチールツールボックス（オリーブ）",
    "name_en": "Olive Drab Steel Toolbox",
    "category": "tools",
    "budget_tier": "medium",
    "tex_res": 2048,
    "tags": [
        "工具箱", "ツールボックス", "スチール", "オリーブドラブ", "ミリタリー", "真鍮", "ガレージ",
        "整備", "作業場", "DIY",
        "toolbox", "tool chest", "steel", "olive drab", "military surplus", "brass", "mechanic",
        "garage", "workshop",
    ],
    "description_ja": (
        "野外の整備場で使い込まれたような、つや消しオリーブドラブ塗装のスチール工具箱です。"
        "広い面の塗装はきれいに残り、細かな擦り傷は底の縁と四隅、錠の下、持ち手の付け根に集まっています。"
        "丸く巻き込んだ蓋の縁や両端の折り目、持ち手の角、底のリブは塗装が欠けて、鋼の地肌がのぞいています。"
        "正面には、くすんだ真鍮のパッチン錠が二つと、南京錠を掛けられる掛け金。"
        "背面は、黒みを帯びたスチールの長いピアノヒンジで留まっています。"
        "持ち手は、ブラケットにピンで留めた同色のスチールパイプに黒いグリップを通したものです。"
    ),
    "description_en": (
        "A hip-roof field-workshop toolbox in matte olive-drab enamelled sheet steel. The broad "
        "panels are still clean: fine scuffs gather along the lower edges and corners, below the "
        "latches and around the handle, and the paint has chipped to bare steel on the rolled lid "
        "edge, the folded lid ends, the edges of the handle and the ribs the box stands on. Two "
        "aged satin-brass draw latches and a matching padlock hasp are riveted to the front, a "
        "matte dark-steel piano hinge runs along the back, and the olive tubular handle pinned to "
        "the crest carries a black grip."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("Aged brass draw latch over the worn rolled lid edge", (0.125, -0.092, 0.080), (0.13, -0.29, 0.08)),
        ("Brass padlock hasp strap, slot and staple", (0.0, -0.092, 0.090), (-0.12, -0.22, 0.05)),
        ("Worn handle edges and leg pinned in its saddle", (0.083, 0.0, 0.178), (0.12, -0.19, 0.11)),
        ("Dark-steel piano hinge and corner rib on the ground", (-0.150, 0.090, 0.058), (-0.15, 0.35, 0.07)),
    ],
    "cross_sections": [
        ("Hasp strap, staple, lid overlap and hinge", "X", 0.0),
        ("Handle saddles, end walls and corner ribs", "Y", 0.0),
    ],
}

# Sheet metal
T = 0.0018        # gauge of the tub and lid sheet
LAP = 0.0010      # step where an end pan laps over the wrapper
R_END = 0.0030    # fold radius between end flange and end wall
X_LAP = 0.2015    # inner edge of the lapped end flange (shared by tub and lid)
PRESS = 0.0016    # depth of the pressed field in the end walls
CORNER_SEGS = 2   # segments of the field's rim corners

# Tub: half depth, floor, rim, floor fold radius, half length
YB, ZB0, ZB1, RB, XB = 0.0885, 0.0065, 0.1120, 0.0100, 0.2146

# Lid: half depth, rim, shoulder, half crest, crest height, half length, fold radii
YL, ZL0, ZS, YC, ZC, XL = 0.0919, 0.1030, 0.1300, 0.0340, 0.1650, 0.2172
R1, R2 = 0.0120, 0.0140
SLOPE = math.atan2(ZC - ZS, YL - YC)

# Handle: leg foot, corner and grip height; the legs lean inwards by LEAN
FOOT_X, CORNER_X, FOOT_Z, GRIP_Z = 0.0840, 0.0780, 0.1700, 0.2028
LEAN = (FOOT_X - CORNER_X) / (GRIP_Z - FOOT_Z)


# --------------------------------------------------------------------------
# Mesh helpers
# --------------------------------------------------------------------------
def arc(cu, cv, r, a0, a1, segs):
    """Points of a circular arc (degrees), both ends included."""
    angles = [math.radians(a0 + (a1 - a0) * i / segs) for i in range(segs + 1)]
    return [(cu + r * math.cos(a), cv + r * math.sin(a)) for a in angles]


def loft(bm, rings):
    """Bridge equally sized closed rings into one capped solid."""
    loops = [[bm.verts.new(p) for p in ring] for ring in rings]
    n = len(loops[0])
    for a, b in zip(loops, loops[1:]):
        for i in range(n):
            j = (i + 1) % n
            bm.faces.new((a[i], a[j], b[j], b[i]))
    bm.faces.new(loops[0])
    bm.faces.new(loops[-1])


def extrude_x(bm, section, x0, x1):
    """Extrude a closed (y, z) section along X."""
    loft(bm, [[(x, y, z) for y, z in section] for x in (x0, x1)])


def turned_x(bm, y, z, stations, segs):
    """Solid turned about an axis parallel to X; stations are (x, radius)."""
    loft(bm, [[(x, u, v) for u, v in arc(y, z, r, 0, 360 - 360 / segs, segs - 1)]
              for x, r in stations])


def filleted(points, radius, segs):
    """Round every interior corner of a polyline; coincident points are dropped."""
    pts = [Vector(p) for p in points]
    out = [pts[0]]
    for prev, cur, nxt in zip(pts, pts[1:], pts[2:]):
        d1, d2 = (prev - cur).normalized(), (nxt - cur).normalized()
        half = d1.angle(d2) / 2
        centre = cur + (d1 + d2).normalized() * (radius / math.sin(half))
        v0 = cur + d1 * (radius / math.tan(half)) - centre
        v1 = cur + d2 * (radius / math.tan(half)) - centre
        sweep = v0.angle(v1)
        for i in range(segs + 1):
            t = i / segs
            blend = v0 * math.sin((1 - t) * sweep) + v1 * math.sin(t * sweep)
            out.append(centre + blend / math.sin(sweep))
    out.append(pts[-1])
    return [p for i, p in enumerate(out) if i == 0 or (p - out[i - 1]).length > 1e-6]


def round_bar(bm, path, r, segs, plane_normal):
    """Round bar swept along a planar path."""
    b = Vector(plane_normal).normalized()
    rings = []
    for i, p in enumerate(path):
        before = (p - path[i - 1]).normalized() if i else (path[1] - p).normalized()
        after = (path[i + 1] - p).normalized() if i + 1 < len(path) else before
        tangent = (before + after).normalized()
        side = b.cross(tangent) / tangent.dot(after)
        rings.append([p + side * u + b * v
                      for u, v in arc(0, 0, r, 0, 360 - 360 / segs, segs - 1)])
    loft(bm, rings)


def on_front(x, y, z):
    """Frame for parts fixed to a front face: u = +X, v = +Z, w = -Y (outwards)."""
    return Matrix(((1, 0, 0, x), (0, 0, -1, y), (0, 1, 0, z), (0, 0, 0, 1)))


def stamped_plate(bm, frame, hu, hv, clip, t, sink=0.0004, edge=0.0005):
    """Plate with clipped corners and a broken front edge, sunk into its seat."""
    def ring(e, w):
        u, v, c = hu - e, hv - e, clip - 0.586 * e
        outline = ((u - c, -v), (u, -v + c), (u, v - c), (u - c, v),
                   (-u + c, v), (-u, v - c), (-u, -v + c), (-u + c, -v))
        return [frame @ Vector((a, b, w)) for a, b in outline]
    loft(bm, [ring(0, -sink), ring(0, t - edge), ring(edge, t)])


def on_back(x, y, z):
    """Frame for parts fixed to a rear face: u = -X, v = +Z, w = +Y (outwards)."""
    return Matrix(((-1, 0, 0, x), (0, 0, 1, y), (0, 1, 0, z), (0, 0, 0, 1)))


def rivet(bm, frame, r, h, segs=8):
    """Domed rivet head let slightly into the plate it holds."""
    base, shoulder = ([bm.verts.new(frame @ Vector((u, v, w)))
                       for u, v in arc(0, 0, rad, 0, 360 - 360 / segs, segs - 1)]
                      for rad, w in ((r, -0.0002), (r * 0.70, h * 0.62)))
    apex = bm.verts.new(frame @ Vector((0, 0, h)))
    for i in range(segs):
        j = (i + 1) % segs
        bm.faces.new((base[i], base[j], shoulder[j], shoulder[i]))
        bm.faces.new((shoulder[i], shoulder[j], apex))
    bm.faces.new(base)


def zip_strip(bm, a, b):
    """Triangulate between two open vertex rows of different lengths."""
    i = j = 0
    while i < len(a) - 1 or j < len(b) - 1:
        step_a = j == len(b) - 1 or (
            i < len(a) - 1
            and (a[i + 1].co - b[j].co).length <= (a[i].co - b[j + 1].co).length)
        if step_a:
            bm.faces.new((a[i], a[i + 1], b[j]))
            i += 1
        else:
            bm.faces.new((a[i], b[j + 1], b[j]))
            j += 1


def finish(name, bm, mat, smooth):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=smooth)


# --------------------------------------------------------------------------
# Folded sheet shells
# --------------------------------------------------------------------------
def tub_line(yh, zb, r, rim, segs):
    """Open tub section: front rim -> floor -> back rim."""
    return ([(-yh, rim)]
            + arc(-yh + r, zb + r, r, 180, 270, segs)
            + arc(yh - r, zb + r, r, 270, 360, segs)
            + [(yh, rim)])


def hip_line(off, r1, r2, rim, s1, s2):
    """Open lid section: front rim -> shoulder -> crest -> back rim.

    The sheet lines are offset outwards by `off`, then folded with radii r1 / r2.
    """
    tan_a = math.tan(SLOPE)
    ny, nz = -math.sin(SLOPE), math.cos(SLOPE)
    cy1 = -(YL + off) + r1
    cz1 = ZS + (off - r1) * nz + (cy1 + YL - (off - r1) * ny) * tan_a
    cz2 = ZC + off - r2
    cy2 = -YL + (off - r2) * ny + (cz2 - ZS - (off - r2) * nz) / tan_a
    normal = 90 + math.degrees(SLOPE)
    front = ([(-(YL + off), rim)]
             + arc(cy1, cz1, r1, 180, normal, s1)
             + arc(cy2, cz2, r2, normal, 90, s2))
    return front + [(-y, z) for y, z in reversed(front)]


def rounded_rim(line, r):
    """Close an open section into a loop whose two rim corners are rounded."""
    (y0, rim), (_, z1) = line[0], line[1]
    s = 1 if z1 > rim else -1
    corner = []
    for i in range(CORNER_SEGS + 1):
        a = math.pi / 2 * i / CORNER_SEGS
        corner.append((y0 + r * (1 - math.sin(a)), rim + s * r * (1 - math.cos(a))))
    return corner + line[1:-1] + [(-y, z) for y, z in reversed(corner)]


def sheet_wrapper(name, outer, inner, x_end, mat):
    """Closed trough of constant gauge: outer skin, cavity and the rim between them."""
    bm = bmesh.new()
    skin, cavity = ([[bm.verts.new((sx * x, y, z)) for y, z in line] for sx in (-1, 1)]
                    for line, x in ((outer, x_end - PRESS - 0.0004), (inner, x_end - PRESS - T)))
    for left, right in (skin, cavity):
        for j in range(len(left) - 1):
            bm.faces.new((left[j], right[j], right[j + 1], left[j + 1]))
        bm.faces.new(left)
        bm.faces.new(right)
    for j in (0, -1):
        bm.faces.new((skin[0][j], skin[1][j], cavity[1][j], cavity[0][j]))
    for out, inn in zip(skin, cavity):
        bm.faces.new((out[0], out[-1], inn[-1], inn[0]))
    return finish(name, bm, mat, 40)


def end_pan(name, line, back, x_end, sign, field, mat):
    """Pressed end pan: flange lapped over the wrapper, folded corner, recessed field.

    `line(off)` is the open flange section at a given offset from the wrapper;
    `back` is the coarse hidden section buried in the wrapper's own end wall.
    """
    stations = [(X_LAP, -0.0004), (X_LAP + 0.0003, LAP)]
    for deg in (0, 45, 90):
        a = math.radians(deg)
        stations.append((x_end - R_END + R_END * math.sin(a), LAP - R_END * (1 - math.cos(a))))

    bm = bmesh.new()
    rows = [[bm.verts.new((sign * x, y, z)) for y, z in line(off)] for x, off in stations]
    for a, b in zip(rows, rows[1:]):
        for j in range(len(a) - 1):
            bm.faces.new((a[j], b[j], b[j + 1], a[j + 1]))
    hidden = [bm.verts.new((sign * (x_end - PRESS - 0.0012), y, z)) for y, z in back]
    zip_strip(bm, rows[0], hidden)
    bm.faces.new(hidden)
    bm.faces.new([row[0] for row in rows] + [row[-1] for row in reversed(rows)]
                 + [hidden[-1], hidden[0]])

    # End wall: flat border, sloped press line, recessed field
    ring = rows[-1]
    brow, bed = ([bm.verts.new((sign * x, y, z)) for y, z in loop]
                 for x, loop in zip((x_end, x_end - PRESS), field))
    k = CORNER_SEGS
    for i in range(k):
        bm.faces.new((ring[0], brow[i], brow[i + 1]))
        bm.faces.new((ring[-1], brow[-1 - i], brow[-2 - i]))
    zip_strip(bm, ring, brow[k:len(brow) - k])
    bm.faces.new((ring[-1], ring[0], brow[0], brow[-1]))
    for i in range(len(brow)):
        j = (i + 1) % len(brow)
        bm.faces.new((brow[i], brow[j], bed[j], bed[i]))
    bm.faces.new(bed)
    return finish(name, bm, mat, 50)


def make_tub(mat):
    rim = ZB1 + 0.0002
    field = (rounded_rim(tub_line(0.0745, 0.0190, 0.0070, 0.0905, 3), 0.0070),
             rounded_rim(tub_line(0.0723, 0.0212, 0.0050, 0.0883, 3), 0.0050))
    parts = [sheet_wrapper("tub", tub_line(YB, ZB0, RB, ZB1, 6),
                           tub_line(YB - T, ZB0 + T, RB - T, ZB1, 3), XB, mat)]
    for sign, side in ((-1, "left"), (1, "right")):
        parts.append(end_pan(
            f"tub_end_{side}",
            lambda off: tub_line(YB + off, ZB0 - off, RB + off, rim, 6),
            tub_line(YB - 0.0004, ZB0 + 0.0004, RB - 0.0004, rim, 2),
            XB, sign, field, mat))
    return parts


def make_lid(mat, end_mat):
    rim = ZL0 - 0.0002
    field = (rounded_rim(hip_line(-0.0130, 0.0060, 0.0080, 0.1125, 3, 2), 0.0045),
             rounded_rim(hip_line(-0.0152, 0.0045, 0.0065, 0.1147, 3, 2), 0.0032))
    parts = [sheet_wrapper("lid", hip_line(0, R1, R2, ZL0, 5, 3),
                           hip_line(-T, R1 - T, R2 - T, ZL0, 3, 2), XL, mat)]
    for sign, side in ((-1, "left"), (1, "right")):
        parts.append(end_pan(
            f"lid_end_{side}",
            lambda off: hip_line(off, R1 + off, R2 + off, rim, 5, 3),
            hip_line(-0.0004, R1 - 0.0004, R2 - 0.0004, rim, 1, 1),
            XL, sign, field, end_mat))
    return parts


def make_lid_bead(mat):
    """Wired edge rolled round the lid rim; it stops where the hinge begins."""
    cx, cy = XL - R_END, YL - (R_END - LAP)
    ax, ay = R_END + 0.0004, R_END - LAP + 0.0004
    path = [((-0.1932, cy + ay), (0, 1))]
    for sx, sy, a0 in ((-1, 1, 90), (-1, -1, 180), (1, -1, 270), (1, 1, 360)):
        for i in range(4):
            a = math.radians(a0 + 30 * i)
            nx, ny = math.cos(a), math.sin(a)
            path.append(((sx * cx + ax * nx, sy * cy + ay * ny), (nx, ny)))
    path.append(((0.1932, cy + ay), (0, 1)))

    section = [(0.0024 * math.cos(math.radians(d)), 0.0024 * math.sin(math.radians(d)))
               for d in (-125, -75, -25, 25, 75, 125)]
    bm = bmesh.new()
    loft(bm, [[(x + nx * u, y + ny * u, ZL0 + 0.0002 + v) for u, v in section]
              for (x, y), (nx, ny) in path])
    return finish("lid_rolled_edge", bm, mat, 60)


def make_corner_ribs(mat):
    """Pressed ribs that carry the box: under the floor and up the front and back."""
    segs, w, sink = 5, 0.0095, 0.0006
    front = [(-YB, 0.0352, 180, 0.0001, 0.34), (-YB, 0.0334, 180, 0.0014, 0.72),
             (-YB, 0.0300, 180, 0.0023, 0.94)]
    for i in range(segs + 1):
        deg = 180 + 90 * i / segs
        a = math.radians(deg)
        height = 0.0032 + (ZB0 - 0.0032) * i / segs
        front.append((-YB + RB + RB * math.cos(a), ZB0 + RB + RB * math.sin(a), deg, height, 1.0))
    path = front + [(-y, z, 540 - deg, h, k) for y, z, deg, h, k in reversed(front)]

    bm = bmesh.new()
    for x0 in (-0.178, 0.178):
        rings = []
        for y, z, deg, h, k in path:
            ny, nz = math.cos(math.radians(deg)), math.sin(math.radians(deg))
            section = ((-1, -sink), (-0.56, h), (0.56, h), (1, -sink))
            rings.append([(x0 + u * w * k, y + ny * v, z + nz * v) for u, v in section])
        loft(bm, rings)
    return finish("corner_ribs", bm, mat, 68)


# --------------------------------------------------------------------------
# Hardware
# --------------------------------------------------------------------------
def make_piano_hinge(mat, rivets):
    """Two riveted leaves whose tabs wrap a common pin in alternating knuckles."""
    ay, az, r, half, count, gap = 0.0945, 0.1003, 0.0030, 0.1900, 13, 0.0007

    def barrel(*degrees):
        return [(ay + r * math.cos(math.radians(d)), az + r * math.sin(math.radians(d)))
                for d in degrees]

    # Rounded only where it shows: the hidden side facing the tub is closed with one flat
    lid_knuckle = barrel(240, 288, 335, 23, 70, 118) + [(0.0931, 0.1056), (ay - r, 0.1056)]
    tub_knuckle = [(0.0884, 0.0950), (0.0897, 0.0928)] + barrel(245, 288, 332, 16, 60, 104)

    bm = bmesh.new()
    pitch = 2 * half / count
    for i in range(count):
        x0 = -half + i * pitch + gap / 2
        extrude_x(bm, lid_knuckle if i % 2 else tub_knuckle, x0, x0 + pitch - gap)
    extrude_x(bm, [(0.0915, 0.1048), (0.0930, 0.1048), (0.0930, 0.1158), (0.0915, 0.1158)],
              -half, half)
    extrude_x(bm, [(0.0880, 0.0836), (0.0896, 0.0836), (0.0896, 0.0945), (0.0880, 0.0945)],
              -half, half)
    turned_x(bm, ay, az, ((-half - 0.0025, 0.0014), (half + 0.0025, 0.0014)), 6)

    for i in range(6):
        x = (i - 2.5) * 0.0672
        rivet(rivets, on_back(x, 0.0930, 0.1112), 0.0021, 0.0010, 6)
        rivet(rivets, on_back(x, 0.0896, 0.0880), 0.0021, 0.0010, 6)
    return finish("piano_hinge", bm, mat, 50)


def draw_latch(body, round_parts, rivets, x0):
    """Over-centre latch: riveted base, channel lever, wire bail and lid hook."""
    pivot_y, pivot_z = -0.0950, 0.0800
    hook_y, bar_z, wire = -0.0963, 0.1107, 0.00115

    stamped_plate(body, on_front(x0, -YB, 0.0680), 0.0185, 0.0175, 0.0045, 0.0016)
    stamped_plate(body, on_front(x0, -YL, 0.1178), 0.0150, 0.0050, 0.0022, 0.0015)
    ear = [(-0.0893, 0.0730), (-0.0893, 0.0842), (-0.0960, 0.0840),
           (-0.0982, 0.0818), (-0.0982, 0.0784), (-0.0955, 0.0755)]
    for s in (-1, 1):
        extrude_x(body, ear, x0 + s * 0.0116, x0 + s * 0.0130)

    # Lever: (front y, z, half width, side-wall depth), flared at the finger tip
    lever = ((-0.0968, 0.0808, 0.0100, 0.0040), (-0.0979, 0.0766, 0.0102, 0.0068),
             (-0.0981, 0.0660, 0.0100, 0.0070), (-0.0980, 0.0540, 0.0094, 0.0060),
             (-0.0991, 0.0475, 0.0088, 0.0038), (-0.1008, 0.0430, 0.0076, 0.0021),
             (-0.1021, 0.0402, 0.0052, 0.0014))
    rings = []
    for y, z, hw, d in lever:
        c = min(0.0013, 0.6 * d)
        rings.append([(x0 - hw, y + d, z), (x0 - hw, y + c, z), (x0 - hw + c, y, z),
                      (x0 + hw - c, y, z), (x0 + hw, y + c, z), (x0 + hw, y + d, z)])
    loft(body, rings)

    turned_x(round_parts, pivot_y, pivot_z, ((x0 - 0.0107, 0.0029), (x0 + 0.0107, 0.0029)), 8)
    turned_x(round_parts, pivot_y, pivot_z, ((x0 - 0.0143, 0.0016), (x0 + 0.0143, 0.0016)), 8)

    # Hook on the lid: sheet strip curling out and up around the bail
    z_c = bar_z - wire - 0.0007 + 0.0037
    line = [(-0.0926, 0.1165)] + arc(hook_y, z_c, 0.0037, 0, -180, 5) + [(-0.1003, 0.1168)]
    rings = []
    for i, (y, z) in enumerate(line):
        a, b = line[max(i - 1, 0)], line[min(i + 1, len(line) - 1)]
        length = math.hypot(b[0] - a[0], b[1] - a[1])
        ny, nz = (b[1] - a[1]) / length * 0.0007, -(b[0] - a[0]) / length * 0.0007
        rings.append([(x0 - 0.0075, y - ny, z - nz), (x0 + 0.0075, y - ny, z - nz),
                      (x0 + 0.0075, y + ny, z + nz), (x0 - 0.0075, y + ny, z + nz)])
    loft(round_parts, rings)

    bail = filleted([(x0 - 0.0100, pivot_y, pivot_z), (x0 - 0.0100, hook_y, bar_z),
                     (x0 + 0.0100, hook_y, bar_z), (x0 + 0.0100, pivot_y, pivot_z)], 0.0028, 2)
    round_bar(round_parts, bail, wire, 6, (0, pivot_z - bar_z, hook_y - pivot_y))

    for s in (-1, 1):
        rivet(rivets, on_front(x0 + s * 0.0148, -YB - 0.0016, 0.0605), 0.0022, 0.0012)
        rivet(rivets, on_front(x0 + s * 0.0113, -YL - 0.0015, 0.1180), 0.0021, 0.0012)


def make_hasp(brass, rivets):
    """Padlock hasp: hinged slotted strap dropping over a riveted staple."""
    plates = bmesh.new()
    stamped_plate(plates, on_front(0, -YL, 0.11565), 0.0170, 0.00715, 0.0030, 0.0015)
    stamped_plate(plates, on_front(0, -YB, 0.0760), 0.0215, 0.0105, 0.0040, 0.0016)

    # Strap: flat slotted tongue, joggled forward over the lid edge into its knuckle
    y_f, y_b, hw, z_top, z_end, rc = -0.0924, -0.0906, 0.0115, 0.0930, 0.0575, 0.0070
    outer = ([(-hw, z_top), (-hw, 0.0810)]
             + arc(-hw + rc, z_end + rc, rc, 180, 270, 5)
             + arc(hw - rc, z_end + rc, rc, 270, 360, 5)
             + [(hw, 0.0810), (hw, z_top)])
    slot = ([(-0.00184, 0.08404), (-0.0026, 0.0822)] + arc(0, 0.0698, 0.0026, 180, 360, 11)
            + [(0.0026, 0.0822), (0.00184, 0.08404)])
    n = len(outer)
    of, ob, sf, sb = ([plates.verts.new((x, y, z)) for x, z in loop]
                      for loop, y in ((outer, y_f), (outer, y_b), (slot, y_f), (slot, y_b)))
    for i in range(n):
        j = (i + 1) % n
        plates.faces.new((of[i], of[j], sf[j], sf[i]))
        plates.faces.new((ob[i], ob[j], sb[j], sb[i]))
        plates.faces.new((sf[i], sf[j], sb[j], sb[i]))
        if j:
            plates.faces.new((of[i], of[j], ob[j], ob[i]))
    below = [of[0], of[-1], ob[-1], ob[0]]
    for y, z in ((-0.0967, 0.0990), (-0.0967, 0.1050), (-0.0957, 0.1075)):
        above = [plates.verts.new(p) for p in ((-hw, y - 0.0009, z), (hw, y - 0.0009, z),
                                               (hw, y + 0.0009, z), (-hw, y + 0.0009, z))]
        for i in range(4):
            j = (i + 1) % 4
            plates.faces.new((below[i], below[j], above[j], above[i]))
        below = above
    plates.faces.new(below)

    bars = bmesh.new()
    turned_x(bars, -0.0952, 0.1083, ((-0.0150, 0.0024), (0.0150, 0.0024)), 10)
    staple = filleted([(0, -0.0880, 0.0820), (0, -0.1008, 0.0820),
                       (0, -0.1008, 0.0700), (0, -0.0880, 0.0700)], 0.0060, 4)
    round_bar(bars, staple, 0.0016, 6, (1, 0, 0))

    for s in (-1, 1):
        rivet(rivets, on_front(s * 0.0118, -YL - 0.0015, 0.1178), 0.0022, 0.0012)
        rivet(rivets, on_front(s * 0.0167, -YB - 0.0016, 0.0760), 0.0024, 0.0013)

    return [finish("hasp_plates", plates, brass, 35),
            finish("hasp_knuckle_staple", bars, brass, 70)]


def make_handle(paint, steel, grip):
    """Bent tube pinned between the ears of two saddles riveted to the crest."""
    tube = bmesh.new()
    path = filleted([(-FOOT_X, 0, FOOT_Z), (-CORNER_X, 0, GRIP_Z),
                     (CORNER_X, 0, GRIP_Z), (FOOT_X, 0, FOOT_Z)], 0.0170, 7)
    round_bar(tube, path, 0.0045, 10, (0, 1, 0))

    sleeve = bmesh.new()
    turned_x(sleeve, 0, GRIP_Z, ((-0.0600, 0.0063), (-0.0587, 0.0072),
                                 (0.0587, 0.0072), (0.0600, 0.0063)), 12)

    saddles, pins, rivets = bmesh.new(), bmesh.new(), bmesh.new()
    pin_z = 0.1752
    for s in (-1, 1):
        def leg_x(z, side=s):
            return side * (FOOT_X - (z - FOOT_Z) * LEAN)

        seat_x = leg_x(0.1665)
        stamped_plate(saddles, Matrix.Translation((seat_x, 0, ZC)), 0.0115, 0.0225, 0.0050, 0.0016)
        # U-shaped saddle: ears follow the lean of the leg and taper towards the top
        ear = ((0.1812, 0.1812, 0.0030), (0.1795, 0.1795, 0.0052),
               (0.1755, 0.1755, 0.0066), (0.1664, 0.1680, 0.0098))
        rings = []
        for side, stations in ((-1, ear), (1, ear[::-1])):
            for z_out, z_in, hw in stations:
                xo, xi = leg_x(z_out) + side * 0.0068, leg_x(z_in) + side * 0.0052
                rings.append([(xo, -hw, z_out), (xo, hw, z_out), (xi, hw, z_in), (xi, -hw, z_in)])
        loft(saddles, rings)
        cx = leg_x(pin_z)
        turned_x(pins, 0, pin_z, ((cx - 0.0086, 0.0019), (cx - 0.0080, 0.0027),
                                  (cx + 0.0080, 0.0027), (cx + 0.0086, 0.0019)), 8)
        for sy in (-1, 1):
            rivet(rivets, Matrix.Translation((seat_x, sy * 0.0165, ZC + 0.0016)), 0.0026, 0.0014)

    return [finish("handle_tube", tube, paint, 50),
            finish("handle_grip", sleeve, grip, 50),
            finish("handle_saddles", saddles, paint, 35),
            finish("handle_pins", pins, steel, 50),
            finish("handle_rivets", rivets, steel, 65)]


# --------------------------------------------------------------------------
# Finish: masked layers over the stock materials
# --------------------------------------------------------------------------
def node(nt, kind, inputs, **props):
    """Add a shader node; `inputs` maps sockets to numbers, tuples or other outputs."""
    added = nt.nodes.new(kind)
    for key, setting in props.items():
        setattr(added, key, setting)
    for key, source in inputs.items():
        if isinstance(source, (int, float, tuple)):
            added.inputs[key].default_value = source
        else:
            nt.links.new(source, added.inputs[key])
    return added


def maths(nt, operation, a, b=0.0):
    return node(nt, "ShaderNodeMath", {0: a, 1: b}, operation=operation).outputs[0]


def mottle(nt, vector, scale, detail):
    """Fractal noise centred on 0.5."""
    return node(nt, "ShaderNodeTexNoise", {"Vector": vector, "Scale": scale, "Detail": detail,
                                           "Roughness": 0.6}).outputs["Fac"]


def ramp(nt, source, start, end, top=1.0):
    """Eased mask, 0 at `start` and `top` at `end`; `start` may be the larger one."""
    return node(nt, "ShaderNodeMapRange", {"Value": source, "From Min": start, "From Max": end,
                                           "To Max": top},
                interpolation_type="SMOOTHSTEP").outputs["Result"]


def near(nt, value, centre, reach):
    """Mask where `value` lies about `centre`: 1 within half of `reach`, 0 beyond it."""
    off = maths(nt, "ABSOLUTE", maths(nt, "SUBTRACT", value, centre))
    return ramp(nt, off, reach, reach / 2)


def layer(mat, mask, color, roughness, metallic):
    """Blend another finish over a stock material by `mask`."""
    nt = mat.node_tree
    inputs = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED").inputs
    under = inputs["Base Color"].links[0].from_socket
    mix = node(nt, "ShaderNodeMix", {"Factor": mask, "A": under, "B": (*color, 1.0)},
               data_type="RGBA")
    nt.links.new(mix.outputs["Result"], inputs["Base Color"])
    for key, target in (("Roughness", roughness), ("Metallic", metallic)):
        sock = inputs[key]
        under = sock.links[0].from_socket if sock.is_linked else sock.default_value
        blend = node(nt, "ShaderNodeMapRange", {"Value": mask, "To Min": under, "To Max": target})
        nt.links.new(blend.outputs["Result"], sock)


def contact(nt, place, pos, nrm):
    """0-1 mask of what a carried box knocks and rubs; the middle of every panel stays at 0."""
    y = node(nt, "ShaderNodeSeparateXYZ", {"Vector": place}).outputs["Y"]
    hardware = maths(nt, "MAXIMUM", near(nt, pos["X"], 0.0, 0.034),
                     near(nt, pos["X"], 0.125, 0.034))
    zones = (
        # Lower edges and skids; the floor itself is held clear of the ground
        (ramp(nt, pos["Z"], 0.080, 0.010), ramp(nt, nrm["Z"], 0.95, 0.75)),
        # Both sides of the upright corners, which takes in the rims of the end panels
        (ramp(nt, pos["X"], 0.165, 0.207), ramp(nt, pos["Y"], 0.045, 0.082)),
        # Tub front under the two latch levers and the hasp strap
        (maths(nt, "MULTIPLY", hardware, ramp(nt, y, -0.080, -0.086)),
         near(nt, pos["Z"], 0.044, 0.024)),
        # Crest around the handle saddles
        (near(nt, pos["X"], FOOT_X, 0.036), ramp(nt, pos["Z"], ZC - 0.003, ZC - 0.001)),
    )
    mask = 0.0
    for a, b in zones:
        mask = maths(nt, "MAXIMUM", mask, maths(nt, "MULTIPLY", a, b))
    return mask


def scrapes(nt, place, facing):
    """Noise drawn out into straight scrapes along the panel, every 25 mm patch its own way."""
    def vec(operation, a, b):
        added = node(nt, "ShaderNodeVectorMath", {0: a, 1: b}, operation=operation)
        return added.outputs["Vector"]

    half = (0.5, 0.5, 0.5)
    # Rounding the normal holds one direction across a fold, where it would otherwise swirl
    panel = vec("SNAP", vec("ADD", facing, half), (1.0, 1.0, 1.0))
    patch = node(nt, "ShaderNodeTexVoronoi", {"Vector": place, "Scale": 40.0}).outputs["Color"]
    run = vec("PROJECT", place, vec("CROSS_PRODUCT", panel, vec("SUBTRACT", patch, half)))
    drawn = vec("SUBTRACT", place, vec("MULTIPLY", run, (0.93, 0.93, 0.93)))
    return mottle(nt, drawn, 400.0, 2.0)


def enamel(name, rubbed):
    """Matte olive enamel: clean panels, scuffed at `contact`, chipped to steel where `rubbed`.

    `rubbed(nt, pos, nrm)` builds a 0-1 mask from the absolute object position and normal.
    mat_metal's own `wear` follows per-vertex pointiness, which would smear across these long
    panels, and it leaves the exposed metal dielectric.
    """
    mat = mat_metal(name, kind="chrome", color=(0.098, 0.104, 0.035), roughness=0.43,
                    wear=0.0, painted=True, seed=3.0)
    nt = mat.node_tree
    here = nt.nodes.new("ShaderNodeTexCoord").outputs
    pos, nrm = (
        node(nt, "ShaderNodeSeparateXYZ", {"Vector": node(
            nt, "ShaderNodeVectorMath", {0: here[key]}, operation="ABSOLUTE",
        ).outputs["Vector"]}).outputs
        for key in ("Object", "Normal"))

    # One broad drift fades the paint very slightly and makes the wear cluster, not space out
    drift = mottle(nt, here["Object"], 12.0, 1.0)
    layer(mat, ramp(nt, drift, 0.35, 0.70, 0.25),
          color=(0.13, 0.135, 0.06), roughness=0.50, metallic=0.12)
    cluster = maths(nt, "MULTIPLY", drift, 0.5)

    scuffs = maths(nt, "MULTIPLY", contact(nt, here["Object"], pos, nrm),
                   maths(nt, "ADD", scrapes(nt, here["Object"], here["Normal"]), cluster))
    layer(mat, ramp(nt, scuffs, 0.81, 0.89, 0.55),
          color=(0.20, 0.205, 0.11), roughness=0.32, metallic=0.12)
    chips = maths(nt, "MULTIPLY", rubbed(nt, pos, nrm),
                  maths(nt, "ADD", mottle(nt, here["Object"], 60.0, 5.0), cluster))
    layer(mat, ramp(nt, chips, 0.80, 0.82),
          color=(0.40, 0.40, 0.39), roughness=0.40, metallic=1.0)
    return mat


def build() -> dict:
    # An absolute normal X about 0.6 is the crown of an end fold but not the recessed press line
    paint = enamel("toolbox_olive_enamel", lambda nt, pos, nrm: maths(
        nt, "MULTIPLY", near(nt, nrm["X"], 0.60, 0.28), ramp(nt, pos["Z"], 0.110, 0.015)))
    skids = enamel("toolbox_olive_skids",
                   lambda nt, pos, nrm: ramp(nt, pos["Z"], 0.014, 0.003, 1.15))
    # Lid ends wear on the fold crown and, less, on the lip that laps over the wrapper
    lid_ends = enamel("toolbox_olive_lid_ends", lambda nt, pos, nrm: maths(
        nt, "MAXIMUM", near(nt, nrm["X"], 0.60, 0.28),
        ramp(nt, pos["X"], X_LAP + 0.0026, X_LAP + 0.0013, 0.95)))
    bead = enamel("toolbox_olive_lid_bead", lambda nt, pos, nrm: near(nt, nrm["Z"], 0.0, 0.80))
    handle = enamel("toolbox_olive_handle", lambda nt, pos, nrm: near(nt, nrm["Z"], 0.707, 0.30))

    brass = mat_metal("toolbox_aged_brass", kind="aged_brass", wear=0.15, seed=5.0)
    nt = brass.node_tree
    tarnish = mottle(nt, nt.nodes.new("ShaderNodeTexCoord").outputs["Object"], 70.0, 5.0)
    layer(brass, ramp(nt, tarnish, 0.48, 0.66, 0.6),
          color=(0.24, 0.155, 0.06), roughness=0.50, metallic=0.90)
    steel = mat_metal("toolbox_dark_steel", kind="forged_iron", wear=0.12, seed=8.0)
    grip = mat_rubber("toolbox_black_grip", color=(0.020, 0.020, 0.022), seed=2.0)

    objects = (make_tub(paint) + make_lid(paint, lid_ends)
               + [make_lid_bead(bead), make_corner_ribs(skids)])

    # generate_lod1 thins parts of 320+ triangles first and collapses the sheet panels too if
    # that saves under 12 %, so the small hardware is pooled to make the saving on its own.
    latch_plates, latch_wire, rivets = bmesh.new(), bmesh.new(), bmesh.new()
    for x0 in (-0.125, 0.125):
        draw_latch(latch_plates, latch_wire, rivets, x0)
    objects += [make_piano_hinge(steel, rivets)] + make_hasp(brass, rivets)
    objects += [finish("latch_plates", latch_plates, brass, 35),
                finish("latch_pivots_and_bails", latch_wire, brass, 70),
                finish("latch_hasp_hinge_rivets", rivets, steel, 65)]
    objects += make_handle(handle, steel, grip)
    return {"objects": objects, "glass_objects": []}
