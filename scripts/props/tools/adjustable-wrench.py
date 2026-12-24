"""Adjustable crescent wrench, 250 mm, forged chrome-vanadium steel. CC0 1.0.

Authored in millimetres in a plan frame: handle along X, thickness along Z, mid-plane at z = 0.
Jaws, slide channel and worm live in a head frame turned 22.5 degrees toward the movable jaw:
  p = jaw opening direction, q = jaw slide direction (also the worm axis), z = thickness.
"""
import math

import bmesh
import bpy
from mathutils import Matrix, Vector
from mathutils.geometry import delaunay_2d_cdt

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_metal

PROP_META = {
    "id": "adjustable-wrench",
    "name_ja": "モンキーレンチ",
    "name_en": "Adjustable Crescent Wrench",
    "category": "tools",
    "budget_tier": "small",
    "tex_res": 2048,
    "tags": [
        "モンキーレンチ", "モンキースパナ", "レンチ", "工具", "ハンドツール", "整備", "ガレージ",
        "adjustable wrench", "crescent wrench", "spanner", "hand tool", "workshop", "garage",
    ],
    "description_ja": (
        "全長250mmの鍛造モンキーレンチ。両面を彫り込んだI型断面の柄、涙滴形の吊り穴、"
        "キー溝を滑るラック付きの可動あご、ピンで留めたローレット付きウォームまで立体で作り込んでいます。"
        "あごは20mm開いた状態で、平らな面に寝かせて置けます。"
    ),
    "description_en": (
        "A 250 mm forged adjustable wrench. The I-beam handle is recessed on both faces and ends in a "
        "teardrop hanging hole; the movable jaw rides a toothed rack in a real keyhole channel, driven by "
        "a knurled worm on a slotted pin. Posed 20 mm open and lying flat."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("worm_rack_mesh", (0.0780, 0.0007, 0.0136), (-0.002, -0.037, 0.082)),
        ("jaw_slot_throat", (0.0930, -0.0020, 0.0095), (0.088, -0.057, 0.043)),
        ("rack_channel_pin", (0.0800, -0.0200, 0.0075), (-0.018, -0.102, 0.030)),
        ("hanging_hole_ground", (-0.1050, -0.0030, 0.0045), (-0.063, -0.086, 0.044)),
    ],
    "cross_sections": [
        ("i_beam_handle", "X", -0.050),
        ("rack_worm_midplane", "Z", 0.0088),
    ],
}

MM = 0.001
HEAD_DEG = 22.5
CA, SA = math.cos(math.radians(HEAD_DEG)), math.sin(math.radians(HEAD_DEG))
HEAD_O = Vector((94.0, 1.5))

HEAD_H, HANDLE_H = 8.5, 6.2                     # half thickness: ground cheeks / forged handle
CHEEK_C, NECK_R = Vector((95.0, 3.0)), 47.7     # cheeks ramp down to the handle at NECK_R
NECK_TOP = Vector((64.0, 18.5))                 # upper shoulder point where the flat cheek ends

Q_FIXED, Q_MOVE, Q_LOW = 10.0, -10.0, -25.0     # fixed jaw face / movable jaw face / lower head edge
JAW_LEN = 27.0
SEAT, JAW_BEVEL = -0.12, 1.0                    # jaw base sinks past the slide face so none coincide
BORE_P, BORE_R, SLIT_H = -6.4, 5.25, 2.9        # keyhole channel: round bore plus slit
RACK_R, RACK_FLAT, WEB_H = 4.9, 4.2, 2.6
WORM_P, WORM_Q, WORM_L = -17.3, -6.6, 18.6
WORM_R, WORM_ROOT = 8.0, 5.0
PITCH, CREST = 6.2, 2.2                         # worm thread, shared with the rack teeth
PHASE = -2.45                                   # the faced ends slice the ridge open in mid-window

HOLE_C, HOLE_R, NOSE_R, NOSE_X = Vector((-110.0, 0.0)), 6.4, 1.5, -99.2
SNAP = 1.6                                      # reuse outline vertices this close to a neck crease
FACE_STRENGTH = "__mod_weightednormals_faceweight"   # attribute read by the Weighted Normal modifier
STRONG, WEAK = 16384, -16384
MARK_X, MARK_SIZE = -28.0, 8.4                  # raised size mark on the handle web


# --- plan-view curves -----------------------------------------------------------------------------

def _head(p, q):
    return Vector((HEAD_O.x + p * CA + q * SA, HEAD_O.y - p * SA + q * CA))


def _dir(deg):
    a = math.radians(deg)
    return Vector((math.cos(a), math.sin(a)))


def _turn(start, heading, sweep, radius, segs):
    """Arc leaving `start` along `heading`; positive sweep turns left. Excludes the start point."""
    side = 1 if sweep > 0 else -1
    centre = start + _dir(heading + 90 * side) * radius
    return [centre + _dir(heading - 90 * side + sweep * i / segs) * radius for i in range(1, segs + 1)]


def _curve(p0, head0, p1, head1, k0, k1, max_turn=11.0):
    """Cubic from p0 to p1, sampled by equal bend angle so flat stretches cost no vertices."""
    c0, c1 = p0 + _dir(head0) * k0, p1 - _dir(head1) * k1
    steps = 240
    dense = []
    for i in range(steps + 1):
        t = i / steps
        s = 1 - t
        dense.append(p0 * s ** 3 + c0 * (3 * s * s * t) + c1 * (3 * s * t * t) + p1 * t ** 3)
    bend = [0.0]
    for a, b, c in zip(dense, dense[1:], dense[2:]):
        bend.append(bend[-1] + abs((b - a).angle_signed(c - b)))
    segs = max(1, math.ceil(math.degrees(bend[-1]) / max_turn))
    out = [next(dense[i] for i, acc in enumerate(bend) if acc >= bend[-1] * k / segs) for k in range(1, segs)]
    return out + [p1]


def _offset(loop, dist):
    """Offset a CCW loop; positive grows it. `dist` is a single value or one per vertex."""
    out = []
    for i, cur in enumerate(loop):
        d = dist[i] if isinstance(dist, list) else dist
        e0 = (cur - loop[i - 1]).normalized()
        e1 = (loop[(i + 1) % len(loop)] - cur).normalized()
        n0, n1 = Vector((e0.y, -e0.x)), Vector((e1.y, -e1.x))
        mitre = (n0 + n1).normalized()
        out.append(cur + mitre * (d / max(mitre.dot(n0), 0.4)))
    return out


def _inside(pt, loop):
    hit = False
    for a, b in zip(loop, loop[1:] + loop[:1]):
        if (a.y > pt.y) != (b.y > pt.y) and pt.x < (b.x - a.x) * (pt.y - a.y) / (b.y - a.y) + a.x:
            hit = not hit
    return hit


class _Outline:
    """Closed CCW outline whose vertices each carry their own chamfer width."""

    def __init__(self):
        self.points, self.bevels = [], []

    def add(self, points, bevel, bevel_end=None):
        end = bevel if bevel_end is None else bevel_end
        for i, pt in enumerate(points):
            self.points.append(pt)
            self.bevels.append(bevel + (end - bevel) * (i / max(1, len(points) - 1)))
        return points[-1]


def _body_outline():
    o = _Outline()
    o.add([Vector((-110.0, -15.0))], 1.6)
    at = o.add([Vector((41.0, -10.8))], 1.6)
    o.add(_curve(at, 1.6, Vector((65.4, -13.7)), -22.5, 10.5, 6.0, 8.5), 1.6)
    at = o.add([_head(-2.2, Q_LOW)], 1.4)
    o.add(_turn(at, -22.5, 90, 2.2, 3), 1.0, 0.45)
    at = o.add([_head(0.0, Q_FIXED - 2.4)], 0.45)
    o.add(_turn(at, 67.5, -90, 2.4, 3), 0.45)
    at = o.add([_head(JAW_LEN - 1.6, Q_FIXED)], 0.45)
    o.add(_turn(at, -22.5, 90, 1.6, 3), 0.6, 1.0)
    at = o.add([_head(JAW_LEN, 14.5)], 1.1)
    at = o.add(_turn(at, 67.5, 40, 5.0, 4), 1.2, 1.5)
    at = o.add(_curve(at, 107.5, Vector((97.0, 34.0)), 180, 13, 14, 9.2), 1.5)
    at = o.add(_curve(at, 180, NECK_TOP, 214, 14, 11, 8.6), 1.5)
    o.add(_curve(at, 214, Vector((36.0, 11.0)), 181.6, 10, 14), 1.6)
    at = o.add([Vector((-110.0, 15.0))], 1.6)
    o.add(_turn(at, 180, 180, 15.0, 15)[:-1], 1.6)
    return o


def _jaw_outline():
    """Movable jaw plate: flats joined by tangent arcs, so one chamfer width runs clean all the way round."""
    loop, heading = [_head(SEAT, -35.0)], -90 - HEAD_DEG
    for run, sweep, radius, segs in (           # heel, belly, hollow back, nose, biting edge
            (0.0, 90, 2.0, 3), (0.0, 52, 10.05, 4), (0.0, -14, 87.0, 2), (0.0, 52, 4.5, 4), (2.8, 90, 1.8, 3)):
        if run:
            loop.append(loop[-1] + _dir(heading) * run)
        loop += _turn(loop[-1], heading, sweep, radius, segs)
        heading += sweep
    o = _Outline()
    o.add([*loop, _head(SEAT, Q_MOVE)], JAW_BEVEL)
    return o


# --- solids ---------------------------------------------------------------------------------------

def _half_thickness(pt):
    """Flat ground cheeks, then a straight conical ramp down to the handle."""
    inner = (NECK_TOP - CHEEK_C).length
    t = ((pt - CHEEK_C).length - inner) / (NECK_R - inner)
    return HEAD_H + (HANDLE_H - HEAD_H) * min(max(t, 0.0), 1.0)


def _crossings(outline, radius):
    """Vertices where the outline meets a circle about the cheek centre, inserting them if needed."""
    found = []
    i = 0
    while i < len(outline.points):
        a, b = outline.points[i], outline.points[(i + 1) % len(outline.points)]
        da, db = (a - CHEEK_C).length - radius, (b - CHEEK_C).length - radius
        if abs(da) < SNAP:
            found.append(a)
        elif abs(db) >= SNAP and da * db < 0:
            mid = a.lerp(b, da / (da - db))
            outline.points.insert(i + 1, mid)
            outline.bevels.insert(i + 1, outline.bevels[i])
            found.append(mid)
            i += 1
        i += 1
    if len(found) != 2:
        raise RuntimeError(f"neck circle r={radius:.1f} crosses the outline {len(found)} times")
    return found


def _plate(outline, half_h, through=(), pockets=(), creases=()):
    """Closed plate with chamfered rims, chamfered through-holes and drafted pockets on both faces.

    Flats are tagged strong and chamfers weak, so ground faces shade dead flat and only the
    chamfers roll between them.
    """
    loop, bevels = outline.points, outline.bevels
    rim = _offset(loop, [-b for b in bevels])
    pts, cons, holes = list(rim), [], []

    def ring(start, count):
        return [(start + i, start + (i + 1) % count) for i in range(count)]

    cons += ring(0, len(rim))
    for hole in [_offset(wall, chamfer) for wall, chamfer in through] + [top for top, _, _ in pockets]:
        holes.append((len(pts), hole))
        cons += ring(len(pts), len(hole))
        pts += hole
    pinned = {}
    for ends, inner, height in creases:
        a, b = (loop.index(e) for e in ends)
        chain = [a, *range(len(pts), len(pts) + len(inner)), b]
        pinned.update({k: height for k in chain})
        cons += list(zip(chain, chain[1:]))
        pts += inner
    heights = [pinned.get(i, half_h(p)) for i, p in enumerate(pts)]

    coords, _, tris, *_ = delaunay_2d_cdt(pts, cons, [], 0, 1e-6)
    if len(coords) != len(pts):
        raise RuntimeError("plate outline intersects itself")
    solid = []
    for tri in tris:
        mid = (pts[tri[0]] + pts[tri[1]] + pts[tri[2]]) / 3
        if _inside(mid, rim) and not any(_inside(mid, h) for _, h in holes):
            solid.append(tri)

    bm = bmesh.new()
    strength = bm.faces.layers.int.new(FACE_STRENGTH)

    def bridge(lower, upper, mat=0, weight=0):
        for i in range(len(lower)):
            j = (i + 1) % len(lower)
            face = bm.faces.new((lower[i], lower[j], upper[j], upper[i]))
            face.material_index, face[strength] = mat, weight

    walls = {1: [], -1: []}
    for side in (1, -1):
        cap = [bm.verts.new((p.x, p.y, side * h)) for p, h in zip(pts, heights)]
        for tri in solid:
            bm.faces.new([cap[i] for i in tri])[strength] = STRONG
        edge = [bm.verts.new((p.x, p.y, side * (pinned.get(i, half_h(p)) - bevels[i]))) for i, p in enumerate(loop)]
        bridge(edge, cap[:len(rim)], weight=WEAK)
        walls[side].append(edge)
        for (wall, chamfer), (start, mouth) in zip(through, holes):
            edge = [bm.verts.new((p.x, p.y, side * (half_h(p) - chamfer))) for p in wall]
            bridge(edge, cap[start:start + len(mouth)], weight=WEAK)
            walls[side].append(edge)
        for (top, draft, depth), (start, _) in zip(pockets, holes[len(through):]):
            floor = [bm.verts.new((p.x, p.y, side * (HANDLE_H - depth))) for p in _offset(top, -draft)]
            bridge(floor, cap[start:start + len(top)], 1)
            bm.faces.new(floor).material_index = 1
    for upper, lower in zip(walls[1], walls[-1]):
        bridge(lower, upper)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return bm


def _prism(rings):
    """Closed solid lofted through matching vertex rings."""
    bm = bmesh.new()
    loops = [[bm.verts.new(co) for co in ring] for ring in rings]
    for a, b in zip(loops, loops[1:]):
        for i in range(len(a)):
            j = (i + 1) % len(a)
            bm.faces.new((a[i], a[j], b[j], b[i]))
    bm.faces.new(loops[0])
    bm.faces.new(loops[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return bm


def _bar(profile, q0, q1):
    """Solid along the slide axis from a (p, z) profile."""
    return _prism([[(*_head(p, q), z) for p, z in profile] for q in (q0, q1)])


def _rack_bar(q0, q1):
    """Round rack bar with a milled flat for the teeth and a chamfered free end at q0."""
    lean = math.degrees(math.acos(RACK_FLAT / RACK_R))
    round_side = [62 + (360 - 2 * 62) * i / 9 for i in range(10)]       # degrees from the tooth side
    profile = [_dir(180 + a) * RACK_R for a in (lean, *round_side, 360 - lean)]
    rings = ((q0, 1 - 0.9 / RACK_R), (q0 + 0.9, 1.0), (q1, 1.0))
    return _prism([[(*_head(BORE_P + v.x * k, q), v.y * k) for v in profile] for q, k in rings])


def _slab(polygon, half, lean):
    """Solid through the thickness from a (p, q) polygon, leaning `lean` mm along the slide per mm of z."""
    return _prism([[(*_head(p, q + z * lean), z) for p, q in polygon] for z in (-half, half)])


def _circle(p, radius, segs, start=0.0):
    return [(p + v.x, v.y) for v in (_dir(start + 360 * i / segs) * radius for i in range(segs))]


def _boolean(target, cutter, operation, materials):
    """Exact boolean on two bmeshes in millimetre space; consumes both and returns a clean bmesh."""
    objs = []
    for bm in (target, cutter):
        me = bpy.data.meshes.new("wrench_tmp")
        bm.to_mesh(me)
        bm.free()
        for mat in materials:
            me.materials.append(mat)
        ob = bpy.data.objects.new("wrench_tmp", me)
        bpy.context.scene.collection.objects.link(ob)
        objs.append(ob)
    mod = objs[0].modifiers.new("cut", "BOOLEAN")
    mod.operation, mod.solver, mod.object = operation, "EXACT", objs[1]
    bpy.context.view_layer.update()
    result = bpy.data.meshes.new_from_object(objs[0].evaluated_get(bpy.context.evaluated_depsgraph_get()))
    out = bmesh.new()
    out.from_mesh(result)
    bpy.data.meshes.remove(result)
    for ob in objs:
        me = ob.data
        bpy.data.objects.remove(ob)
        bpy.data.meshes.remove(me)
    bmesh.ops.remove_doubles(out, verts=out.verts[:], dist=1e-3)
    bmesh.ops.dissolve_degenerate(out, dist=1e-4, edges=out.edges[:])
    bmesh.ops.recalc_face_normals(out, faces=out.faces[:])
    return out


# --- wrench parts ---------------------------------------------------------------------------------

def _teardrop():
    """Hanging hole: round eye concentric with the handle end, tangent to a small nose circle."""
    nose = Vector((NOSE_X, 0.0))
    tangent = math.degrees(math.acos((HOLE_R - NOSE_R) / (nose - HOLE_C).length))
    return ([HOLE_C + _dir(tangent + (360 - 2 * tangent) * i / 16) * HOLE_R for i in range(17)]
            + [nose + _dir(-tangent + 2 * tangent * i / 4) * NOSE_R for i in range(5)])


def _handle_recess():
    near, far = Vector((27.3, 0.0)), Vector((-81.2, 0.0))
    return ([near + _dir(-90 + 180 * i / 11) * 6.7 for i in range(12)]
            + [far + _dir(90 + 180 * i / 12) * 9.8 for i in range(13)])


def _worm_window():
    """Rounded window, opened past the rack's tooth line so the mesh with the worm shows from above."""
    p0, p1, q0, q1, r = -26.1, -7.2, -16.4, 3.2, 3.2
    loop = []
    for p, q, a in ((p1 - r, q0 + r, -90), (p1 - r, q1 - r, 0), (p0 + r, q1 - r, 90), (p0 + r, q0 + r, 180)):
        loop += [_head(p + r * _dir(a + 22.5 * i).x, q + r * _dir(a + 22.5 * i).y) for i in range(5)]
    return loop


def _body(materials):
    outline = _body_outline()
    creases = []
    for radius, height in (((NECK_TOP - CHEEK_C).length, HEAD_H), (NECK_R, HANDLE_H)):
        ends = _crossings(outline, radius)
        a0, a1 = (math.degrees(math.atan2(e.y - CHEEK_C.y, e.x - CHEEK_C.x)) % 360 for e in ends)
        inner = [CHEEK_C + _dir(a0 + (a1 - a0) * i / 3) * radius for i in (1, 2)]
        creases.append((ends, inner, height))
    bm = _plate(outline, _half_thickness,
                through=[(_teardrop(), 1.0), (_worm_window(), 1.9)],
                pockets=[(_handle_recess(), 1.5, 3.6)], creases=creases)
    # Keyhole channel for the jaw: a blind bore that breaks into the worm window, plus its slit.
    bm = _boolean(bm, _bar(_circle(BORE_P, BORE_R, 14), -60.0, 15.5), "DIFFERENCE", materials)
    slit = [(BORE_P, -SLIT_H), (6.0, -SLIT_H), (6.0, SLIT_H), (BORE_P, SLIT_H)]
    return _boolean(bm, _bar(slit, -60.0, Q_FIXED - 2.45), "DIFFERENCE", materials)


def _movable_jaw(materials):
    """Jaw plate, web and toothed rack as one forging; `materials` are its ground and its sliding surfaces."""
    def half_gap(p):
        """Worm crest plus running clearance, opening at the worm's own flank slope."""
        return CREST / 2 + 0.25 + (WORM_P + WORM_R - p) * (PITCH - CREST) / 2 / (WORM_R - WORM_ROOT)

    rack = _rack_bar(-36.6, -4.7)
    mouth, root = BORE_P - RACK_FLAT - 1.0, BORE_P - RACK_FLAT + 2.0
    first = WORM_Q - WORM_L / 2 + PHASE + CREST / 2
    for k in range(-2, 3):
        q = first + k * PITCH
        gap = [(p, q + side * half_gap(p)) for p, side in ((mouth, -1), (root, -1), (root, 1), (mouth, 1))]
        rack = _boolean(rack, _slab(gap, 7.0, PITCH / (math.tau * WORM_R)), "DIFFERENCE", materials)
    web = [(BORE_P + 1.5, -WEB_H), (1.6, -WEB_H), (1.6, WEB_H), (BORE_P + 1.5, WEB_H)]
    stem = _boolean(rack, _bar(web, -35.4, Q_MOVE - 0.9), "UNION", materials)
    jaw = _plate(_jaw_outline(), lambda _pt: HEAD_H - 0.2)
    jaw.normal_update()
    seat = [f for f in jaw.faces if f.normal.dot(Vector((-CA, SA, 0.0))) > 0.99]
    for face in (*stem.faces, *seat):
        face.material_index = 1
    return _boolean(jaw, stem, "UNION", materials)


def _worm():
    """Single-start worm: flat knurled crests with V grooves, trimmed square to length."""
    # Finer steps where the wheel shows through the window, coarser against the rack and rear wall.
    angles = [a + half for half in (0, 180) for a in (-30, 0, *(30 + 120 * i / 7 for i in range(7)))]
    rows = []
    for k in range(-2, math.ceil(WORM_L / PITCH) + 2):
        t = PHASE + k * PITCH
        rows += [(t, WORM_R), (t + CREST, WORM_R), (t + (CREST + PITCH) / 2, WORM_ROOT)]
    base = WORM_Q - WORM_L / 2
    bm = bmesh.new()
    grid = []
    for a in angles:
        ring = []
        for t, r in rows:
            xy = _head(WORM_P + r * _dir(a).x, base + t + PITCH * a / 360)
            ring.append(bm.verts.new((xy.x, xy.y, r * _dir(a).y)))
        grid.append(ring)
    for i, ring in enumerate(grid):
        wraps = i == len(grid) - 1
        nxt = grid[0][3:] if wraps else grid[i + 1]     # one turn later = one pitch = three rows on
        for j in range(min(len(ring), len(nxt)) - 1):
            bm.faces.new((ring[j], ring[j + 1], nxt[j + 1], nxt[j]))
    axis = Vector((SA, CA, 0.0))
    for q, normal in ((base, -axis), (base + WORM_L, axis)):
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], dist=1e-4,
                               plane_co=(*_head(WORM_P, q), 0.0), plane_no=normal, clear_outer=True)
    bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if e.is_boundary], sides=0)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return bm


def _worm_pin(materials):
    """Slotted pin: carries the worm, seated in the head at both ends, its chamfered head proud of the wall."""
    rings = ((Q_LOW - 0.9, 2.2), (Q_LOW - 0.5, 2.6), (6.0, 2.6))
    pin = _prism([[(*_head(p, q), z) for p, z in _circle(WORM_P, r, 12)] for q, r in rings])
    c, s = _dir(28)
    slot = [(WORM_P + a * c - b * s, a * s + b * c) for a, b in ((-0.45, -4), (0.45, -4), (0.45, 4), (-0.45, 4))]
    # Bottoms out short of the wall: any deeper and the chrome behind it shows through the slot.
    return _boolean(pin, _bar(slot, Q_LOW - 2.0, Q_LOW - 0.2), "DIFFERENCE", materials)


def _resting_matrix(parts):
    """Tip the tool until handle end and cheek heel both touch the ground, centre it, scale to metres."""
    pts = [v.co.copy() for bm in parts for v in bm.verts]
    tail, head = [p for p in pts if p.x < -80], [p for p in pts if p.x > 40]

    def lowest(group, a):
        return min(p.z * math.cos(a) + p.x * math.sin(a) for p in group)

    lo, hi = 0.0, math.radians(3.0)
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if lowest(tail, mid) > lowest(head, mid) else (lo, mid)
    tilt = Matrix.Rotation(-(lo + hi) / 2, 4, "Y")
    pts = [tilt @ p for p in pts]
    low, high = (Vector([f(p[i] for p in pts) for i in range(3)]) for f in (min, max))
    centre = Vector(((low.x + high.x) / 2, (low.y + high.y) / 2, low.z))
    return Matrix.Scale(MM, 4) @ Matrix.Translation(-centre) @ tilt


def _assemble(parts, frame):
    """Gather the solids into one mesh.

    Bake margins are painted per object, so separate parts sharing the atlas would smear dark worm
    texels over the edges of neighbouring chrome islands.
    """
    whole = bmesh.new()
    for bm, slot in parts:
        for face in bm.faces:
            face.material_index += slot
        bm.transform(frame)
        me = bpy.data.meshes.new("wrench_tmp")
        bm.to_mesh(me)
        bm.free()
        whole.from_mesh(me)
        bpy.data.meshes.remove(me)
    return whole


# --- relief details baked from shader maths ---------------------------------------------------------

def _smooth_finish(mat):
    """Plated or ground steel: no bump and only broad mottling, since grain finer than a texel sparkles."""
    nodes = mat.node_tree.nodes
    nodes.remove(next(n for n in nodes if n.type == "BUMP"))
    noise = next(n for n in nodes if n.type == "TEX_NOISE")
    noise.inputs["Scale"].default_value, noise.inputs["Detail"].default_value = 6.0, 1.0


class _Relief:
    """Adds a masked overlay (colour, roughness, bump) to a library material, positioned in mm."""

    def __init__(self, mat, frame):
        self.tree, self.frame = mat.node_tree, frame
        self.bsdf = next(n for n in self.tree.nodes if n.type == "BSDF_PRINCIPLED")
        self.geo = self.tree.nodes.new("ShaderNodeNewGeometry")

    def _node(self, kind, operation, *args):
        node = self.tree.nodes.new(kind)
        node.operation = operation
        for socket, value in zip(node.inputs, args):
            if isinstance(value, bpy.types.NodeSocket):
                self.tree.links.new(value, socket)
            else:
                socket.default_value = value
        return node

    def math(self, operation, *args):
        return self._node("ShaderNodeMath", operation, *args).outputs[0]

    def vec(self, operation, *args):
        node = self._node("ShaderNodeVectorMath", operation, *args)
        return node.outputs["Value" if operation in {"DOT_PRODUCT", "LENGTH"} else "Vector"]

    def coord(self, origin, axis):
        """Signed distance in mm from an authoring-space origin along an authoring-space axis."""
        rel = self.vec("SUBTRACT", self.geo.outputs["Position"], self.frame @ Vector(origin))
        unit = (self.frame.to_3x3() @ Vector(axis)).normalized()
        return self.math("MULTIPLY", self.vec("DOT_PRODUCT", rel, unit), 1 / MM)

    def facing(self):
        """+1 on faces square to the upper cheek, -1 on the lower one."""
        up = (self.frame.to_3x3() @ Vector((0, 0, 1))).normalized()
        return self.vec("DOT_PRODUCT", self.geo.outputs["Normal"], up)

    def fade(self, value, full, zero):
        """1 at `full`, 0 at `zero`, smooth in between."""
        node = self.tree.nodes.new("ShaderNodeMapRange")
        node.interpolation_type = "SMOOTHSTEP"
        self.tree.links.new(value, node.inputs["Value"])
        node.inputs["From Min"].default_value, node.inputs["From Max"].default_value = zero, full
        return node.outputs["Result"]

    def _mix(self, mask, data_type, slots, source, value):
        node = self.tree.nodes.new("ShaderNodeMix")
        node.data_type = data_type
        a, b, out = slots
        if source.is_linked:
            self.tree.links.new(source.links[0].from_socket, node.inputs[a])
        else:
            node.inputs[a].default_value = source.default_value
        node.inputs[b].default_value = value
        if isinstance(mask, bpy.types.NodeSocket):
            self.tree.links.new(mask, node.inputs[0])
        else:
            node.inputs[0].default_value = mask
        self.tree.links.new(node.outputs[out], source)

    def apply(self, mask, color, roughness, height=None, lift_mm=0.0):
        self._mix(mask, "RGBA", (6, 7, 2), self.bsdf.inputs["Base Color"], (*color, 1.0))
        self._mix(mask, "FLOAT", (2, 3, 0), self.bsdf.inputs["Roughness"], roughness)
        if height is None:
            return
        bump = self.tree.nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = 1.0
        bump.inputs["Distance"].default_value = lift_mm * MM
        self.tree.links.new(height, bump.inputs["Height"])
        normal = self.bsdf.inputs["Normal"]
        if normal.is_linked:
            self.tree.links.new(normal.links[0].from_socket, bump.inputs["Normal"])
        self.tree.links.new(bump.outputs["Normal"], normal)


def _knurl(mat, frame):
    """Axial notches across the worm crests, darker in the cuts."""
    r = _Relief(mat, frame)
    centre = (*_head(WORM_P, WORM_Q), 0.0)
    a, b = r.coord(centre, (CA, -SA, 0)), r.coord(centre, (0, 0, 1))
    radius = r.math("SQRT", r.math("ADD", r.math("MULTIPLY", a, a), r.math("MULTIPLY", b, b)))
    wave = r.math("SINE", r.math("MULTIPLY", r.math("ARCTAN2", b, a), 34.0))
    crest = r.fade(radius, WORM_R - 0.25, WORM_R - 0.7)
    cut = r.math("MULTIPLY", r.fade(wave, -0.75, 0.35), crest)
    r.apply(cut, (0.018, 0.018, 0.020), 0.62, r.math("SUBTRACT", 1.0, cut), 0.45)


def _etched_scale(mat, frame):
    """Opening scale on both cheeks beside the slide face: 5 mm ticks, longer every 10 mm."""
    r = _Relief(mat, frame)
    origin = (*_head(0.0, Q_FIXED), 0.0)
    p, opening = r.coord(origin, (CA, -SA, 0)), r.coord(origin, (-SA, -CA, 0))
    ticks = None
    for step, length in ((5.0, 2.0), (10.0, 3.4)):
        phase = r.math("PINGPONG", opening, step / 2)
        line = r.fade(phase, 0.14, 0.52)          # about 2.5 texels wide, soft edged
        band = r.math("COMPARE", p, -1.2 - length / 2, length / 2)
        tick = r.math("MULTIPLY", line, band)
        ticks = tick if ticks is None else r.math("MAXIMUM", ticks, tick)
    span = r.math("COMPARE", opening, 17.4, 14.0)
    cheek = r.math("GREATER_THAN", r.math("ABSOLUTE", r.coord((0, 0, 0), (0, 0, 1))), HEAD_H - 0.3)
    r.apply(r.math("MULTIPLY", r.math("MULTIPLY", ticks, span), cheek), (0.02, 0.02, 0.022), 0.55)


SIZE_MARK = (   # "250" as octagonal strokes on a 0.6 x 1.0 cell
    ((0, .80), (.15, 1), (.45, 1), (.60, .82), (.60, .64), (0, 0), (.60, 0)),
    ((.60, 1), (0, 1), (0, .57), (.43, .57), (.60, .40), (.60, .17), (.43, 0), (0, 0)),
    ((.15, 0), (.45, 0), (.60, .18), (.60, .82), (.45, 1), (.15, 1), (0, .82), (0, .18), (.15, 0)),
)


def _size_mark(mat, frame):
    """Raised, rubbed-bright size mark on the web, readable from either face."""
    r = _Relief(mat, frame)
    facing = r.facing()
    x = r.coord((MARK_X, 0, 0), (1, 0, 0))
    y = r.math("MULTIPLY", r.coord((0, 0, 0), (0, 1, 0)), r.math("SIGN", facing))
    xy = r.tree.nodes.new("ShaderNodeCombineXYZ")
    r.tree.links.new(x, xy.inputs["X"])
    r.tree.links.new(y, xy.inputs["Y"])
    nearest = None
    for slot, stroke in enumerate(SIZE_MARK):
        cell = [Vector(((u - 0.3 + (slot - 1) * 0.95) * MARK_SIZE, (v - 0.5) * MARK_SIZE, 0)) for u, v in stroke]
        for a, b in zip(cell, cell[1:]):
            rel, run = r.vec("SUBTRACT", xy.outputs[0], a), b - a
            along = r.tree.nodes.new("ShaderNodeMath")
            along.operation, along.use_clamp = "MULTIPLY", True
            r.tree.links.new(r.vec("DOT_PRODUCT", rel, run), along.inputs[0])
            along.inputs[1].default_value = 1 / run.length_squared
            foot = r.tree.nodes.new("ShaderNodeVectorMath")
            foot.operation = "SCALE"
            foot.inputs[0].default_value = run
            r.tree.links.new(along.outputs[0], foot.inputs["Scale"])
            dist = r.vec("LENGTH", r.vec("SUBTRACT", rel, foot.outputs[0]))
            nearest = dist if nearest is None else r.math("MINIMUM", nearest, dist)
    flat = r.math("GREATER_THAN", r.math("ABSOLUTE", facing), 0.985)
    mark = r.math("MULTIPLY", r.fade(nearest, 0.55, 1.0), flat)
    r.apply(mark, (0.50, 0.51, 0.53), 0.30, mark, 0.55)


def build() -> dict:
    chrome = mat_metal("Wrench_SatinChrome", kind="chrome", roughness=0.24, wear=0.03, seed=3.0)
    blasted = mat_metal("Wrench_BlastedRecess", kind="forged_iron", color=(0.115, 0.120, 0.128),
                        roughness=0.58, wear=0.06, seed=5.0)
    ground = mat_metal("Wrench_GroundJaw", kind="chrome", color=(0.50, 0.515, 0.54), roughness=0.20, wear=0.03, seed=8.0)
    slide = mat_metal("Wrench_PhosphatedSlide", kind="forged_iron", color=(0.30, 0.305, 0.315),
                      roughness=0.50, wear=0.03, seed=9.0)
    oxide = mat_metal("Wrench_BlackOxide", kind="forged_iron", color=(0.100, 0.101, 0.107),
                      roughness=0.36, wear=0.12, seed=11.0)
    for mat in (chrome, ground, slide, oxide):
        _smooth_finish(mat)

    slots = [chrome, blasted, ground, slide, oxide]
    parts = [                                   # (solid, first material slot)
        (_body([chrome, blasted]), 0),
        (_movable_jaw([ground, slide]), 2),
        (_worm(), 4),
        (_worm_pin([oxide]), 4),
    ]
    frame = _resting_matrix([bm for bm, _ in parts])
    # Pull the library's blotchy metal variation down to an even plated finish.
    _Relief(chrome, frame).apply(0.70, (0.62, 0.63, 0.65), 0.30)
    _Relief(ground, frame).apply(0.70, (0.47, 0.485, 0.51), 0.32)
    # A phosphate coat is only part metallic; plated, this pocket was chrome facing chrome and sparkled.
    _Relief(slide, frame).bsdf.inputs["Metallic"].default_value = 0.6
    _knurl(oxide, frame)
    _etched_scale(chrome, frame)
    _size_mark(blasted, frame)

    wrench = new_mesh_object("adjustable_wrench", _assemble(parts, frame), mat=slots[0], auto_smooth_deg=50.0)
    for mat in slots[1:]:
        wrench.data.materials.append(mat)
    for mod in wrench.modifiers:
        if mod.type == "WEIGHTED_NORMAL":
            mod.use_face_influence = True
    return {"objects": [wrench], "glass_objects": []}
