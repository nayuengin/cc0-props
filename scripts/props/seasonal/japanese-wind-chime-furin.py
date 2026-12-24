"""Tabletop glass wind chime on a mortised cedar L-arm stand.

Original procedural geometry, released under CC0 1.0. Front faces -Y, units are metres.
"""

import math

import bmesh
from mathutils import Vector

from pipeline.craft_lib import (
    apply_smooth_by_angle,
    make_beveled_box,
    make_lathe,
    make_mortise_member,
    make_swept_tube,
    new_mesh_object,
)
from pipeline.pbr_materials import (
    mat_fabric,
    mat_glass,
    mat_metal,
    mat_stone,
    mat_wood,
)

PROP_META = {
    "id": "japanese-wind-chime-furin",
    "name_ja": "木製スタンド付き江戸風鈴",
    "name_en": "Glass Edo Wind Chime on Wood Stand",
    "category": "seasonal",
    "budget_tier": "medium",
    "tex_res": 1024,
    "tags": [
        "風鈴", "夏", "ガラス", "和風", "縁側", "短冊", "夏祭り", "卓上",
        "wind chime", "furin", "glass bell", "summer", "japanese", "tanzaku", "tabletop",
    ],
    "description_ja": (
        "杉のL字スタンドに吊るした、卓上サイズのガラス風鈴です。"
        "淡い水色の吹きガラスには実際の厚みがあり、絹紐は真鍮のフックから鈴の頂部を通って、"
        "ガラス玉の舌、空色の和紙の短冊までつながっています。"
        "台座には石の重りをはめ込みました。縁側や窓辺、夏祭りの飾りに使えます。"
    ),
    "description_en": (
        "A tabletop glass wind chime hung from a mortised cedar L-arm stand. "
        "The pale aqua blown-glass bell has real wall thickness, and a silk cord runs from the brass hook "
        "through the crown to a glass bead clapper and a sky-blue washi tanzaku. "
        "An inlaid stone weight steadies the square plinth."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("plinth-post-mortise-ground", (-0.040, -0.030, 0.020), (-0.090, -0.200, 0.110)),
        ("brass-hook-cord-knot", (0.004, 0.000, 0.380), (0.060, -0.150, -0.020)),
        ("glass-bell-crown-clapper", (0.008, 0.000, 0.320), (0.070, -0.190, -0.030)),
        ("tanzaku-eyelet-loop", (0.008, 0.000, 0.256), (0.060, -0.120, 0.030)),
    ],
    "cross_sections": [
        ("post-arm-hook-bell-axis", "Y", 0.0),
        ("bell-wall-clapper-tanzaku", "X", 0.008),
    ],
}

HANG_X = 0.008  # cord axis; leaves the bell about 20 mm of swing room beside the post
POST_X = -0.060
PLINTH_TOP = 0.024
ARM_BOTTOM = 0.400
ARM_TOP = 0.4175

CORD_R = 0.00085  # corner radius of a six-sided section that averages 1.6 mm across
HOOK_WIRE_R = 0.0012
HOOK_BOWL_Z = 0.3785  # wire centre at the lowest point of the hook
EYELET_BORE = 0.0019

# Each knot height is set by what it bears on: hook loop, glass crown, clapper bead, paper loop.
KNOT_HOOK_Z = 0.3660
KNOT_CROWN_Z = 0.3479
BEAD_Z = 0.3010
KNOT_BEAD_Z = 0.2917
KNOT_STRIP_Z = 0.2700
STRIP_TOP = 0.2640
EYELET_Z = 0.2555


def _expect_bounds(obj, lo, hi, tol=4e-4):
    """Stop the build when a jointed part is not seated exactly where its mate expects it."""
    points = [obj.matrix_basis @ v.co for v in obj.data.vertices]
    for axis in range(3):
        found = (min(p[axis] for p in points), max(p[axis] for p in points))
        if abs(found[0] - lo[axis]) > tol or abs(found[1] - hi[axis]) > tol:
            raise ValueError(f"{obj.name} axis {axis}: {found} != {(lo[axis], hi[axis])}")
    return obj


def _arm(mat):
    """Cantilever arm: square at the joint, underside swept up to a slim tip."""
    sweep = [math.radians(35) * i / 4 for i in range(5)]
    outline = [(-0.075, ARM_BOTTOM)]
    outline += [(0.018 + 0.040 * math.sin(a), ARM_BOTTOM + 0.040 * (1 - math.cos(a))) for a in sweep]
    outline += [(outline[-1][0], ARM_TOP), (-0.075, ARM_TOP)]

    bm = bmesh.new()
    front = [bm.verts.new((x, -0.010, z)) for x, z in outline]
    back = [bm.verts.new((x, 0.010, z)) for x, z in outline]
    bm.faces.new(front)
    bm.faces.new(back[::-1])
    for i in range(len(outline)):
        j = (i + 1) % len(outline)
        bm.faces.new((front[j], front[i], back[i], back[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    hard = [e for e in bm.edges if e.calc_face_angle(0.0) > math.radians(30)]
    bmesh.ops.bevel(bm, geom=hard, offset=0.0016, segments=2, profile=0.5, affect="EDGES", clamp_overlap=True)
    return new_mesh_object("cedar_arm", bm, mat=mat)


def _hook(mat):
    """Cup hook: shank buried in the arm, swan neck, then an open bowl centred under the shank."""
    r = 0.0060
    cz = HOOK_BOWL_Z + r
    start = math.radians(40)
    neck_r = r * math.cos(start) / (1 - math.cos(start))  # meets shank and bowl tangentially
    neck_top = cz + (r + neck_r) * math.sin(start)
    path = [(0.0, 0.4090)]
    for i in range(3):
        a = start * i / 3
        path.append((neck_r * (1 - math.cos(a)), neck_top - neck_r * math.sin(a)))
    for i in range(16):
        a = start - math.radians(245) * i / 15
        path.append((r * math.cos(a), cz + r * math.sin(a)))
    radii = [HOOK_WIRE_R] * (len(path) - 2) + [0.0011, 0.0007]
    return make_swept_tube("brass_hook", [(HANG_X + x, 0.0, z) for x, z in path], radii, ring_segs=8, mat=mat)


def _cord(name, path, radii, mat):
    """Six-sided silk cord, re-smoothed because the tube helper keeps edges above 55 degrees hard."""
    obj = make_swept_tube(name, path, radii, ring_segs=6, mat=mat)
    apply_smooth_by_angle(obj, angle_deg=80.0, weighted_normal=False)  # the helper already added that modifier
    return obj


def _cord_loop(name, knot_z, arc_z, radius, mat):
    """Cord that leaves a knot, wraps the hook wire or eyelet, and returns into the same knot."""
    reach = arc_z - knot_z
    side = math.copysign(1.0, reach)
    dip = math.asin(radius / abs(reach))
    path = [(HANG_X, 0.0004, knot_z)]
    for i in range(9):
        a = -dip + (math.pi + 2 * dip) * i / 8
        path.append((HANG_X, radius * math.cos(a), arc_z + side * radius * math.sin(a)))
    path.append((HANG_X, -0.0004, knot_z))
    return _cord(name, path, [CORD_R] * len(path), mat)


def _tied_knot(name, z, up, mat):
    """Loop knot tied in the cord itself: a short tail, two wraps, then one strand crossing them into the main cord.

    `up` is +1 where the loop leaves above the knot and -1 where it leaves below.
    """
    # Millimetres as seen from the front right: x to the right, y towards the viewer, z up.
    path = [(-4.9, 1.5, -3.2), (-2.3, 1.9, -2.35)]
    for i in range(15):
        a = math.radians(640.0) * i / 14
        path.append((1.5 * math.sin(a), 1.5 * math.cos(a), -1.6 + 0.197 * i))
    path += [
        (-1.25, 1.55, 1.0), (-0.35, 2.65, 0.35), (0.95, 2.75, -0.6), (2.0, 1.85, -1.5),
        (2.25, 0.5, -2.25), (1.5, -0.35, -2.95), (0.2, -0.1, -3.8),
    ]
    view = math.radians(-65.0)
    points = [
        (
            HANG_X + (y * math.cos(view) - x * math.sin(view)) / 1000,
            (y * math.sin(view) + x * math.cos(view)) / 1000,
            z + up * h / 1000,
        )
        for x, y, h in path
    ]
    # The last ring narrows so the end of the crossing strand stays inside the main cord.
    return _cord(name, points, [0.0007] + [CORD_R] * (len(points) - 2) + [0.0006], mat)


def _knot(name, z, radius, half_h, mat):
    """Stopper knot seen only through the glass: a plain rounded lump around the cord."""
    polar = [math.radians(t) for t in (-72.0, -43.0, -14.5, 14.5, 43.0, 72.0)]
    profile = [(radius * math.cos(t), half_h * math.sin(t)) for t in polar]
    return make_lathe(
        name, profile, segments=7, center=(HANG_X, 0.0, z), close_bottom=True, close_top=True, mat=mat, auto_smooth_deg=75.0
    )


def _ring_lathe(name, rings, center, mat, auto_smooth_deg=45.0):
    """Revolve a closed (radius, z, segments) section whose neighbouring rings match or halve their segments.

    make_lathe would spend as many segments on the 1.8 mm crown bore as on the belly of the bell.
    """
    bm = bmesh.new()
    loops = []
    for r, z, count in rings:
        angles = [math.tau * i / count for i in range(count)]
        loops.append([bm.verts.new(Vector(center) + Vector((r * math.cos(a), r * math.sin(a), z))) for a in angles])
    for lower, upper in zip(loops, loops[1:] + loops[:1]):
        fine, coarse = sorted((lower, upper), key=len, reverse=True)
        for i in range(len(coarse)):
            j = (i + 1) % len(coarse)
            if len(fine) == len(coarse):
                bm.faces.new((fine[i], fine[j], coarse[j], coarse[i]))
                continue
            mid = fine[2 * i + 1]
            for corners in ((fine[2 * i], mid, coarse[i]), (mid, coarse[j], coarse[i]), (mid, fine[2 * j], coarse[j])):
                bm.faces.new(corners)
    if not all(edge.is_manifold for edge in bm.edges):
        raise ValueError(f"{name}: section does not close into a watertight skin")
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=auto_smooth_deg)


def _bell(mat):
    """Blown dome with a pierced crown lip; one closed section gives the glass a real 1.4 mm wall."""
    cz = 0.3120

    def arc(a, b, latitudes):
        return [
            (a * math.cos(math.radians(t)), cz + b * math.sin(math.radians(t)), 36 if t < 70.0 else 18) for t in latitudes
        ]

    # Rings sit closest on the shoulder and lower curve: from above or below, the outline cuts across them there.
    outer = arc(0.0385, 0.0400, (
        -33.4, -27.0, -20.5, -13.8, -7.0, 0.0, 7.5, 15.0, 22.5,
        30.0, 37.0, 43.5, 50.0, 56.0, 62.0, 68.5, 75.0, 82.0,
    ))
    crown = [(0.0032, 0.3533, 18), (0.0018, 0.3535, 18), (0.0018, 0.3505, 18)]
    inner = arc(0.0371, 0.0386, (78.0, 70.0, 59.5, 49.0, 39.0, 28.5, 18.0, 8.0, -2.5, -13.0, -23.0, -33.4))
    polished_rim = [(0.0313, 0.2899, 36)]
    return _ring_lathe("glass_bell", outer + crown + inner + polished_rim, (HANG_X, 0.0, 0.0), mat, auto_smooth_deg=60.0)


def _bead(mat):
    """Drilled glass bead that strikes the bell; the cord runs through its bore."""
    rings = [
        (0.0080 * math.cos(math.radians(t)), 0.0070 * math.sin(math.radians(t)), 20 if abs(t) < 60.0 else 10)
        for t in (-82.0, -61.5, -41.0, -20.5, 0.0, 20.5, 41.0, 61.5, 82.0)
    ]
    return _ring_lathe("glass_clapper", rings, (HANG_X, 0.0, BEAD_Z), mat)


def _tanzaku(mat):
    """Paper strip with real thickness and a punched hole, drifting forward as if in a light breeze."""
    half_w, length, half_t, hole_r = 0.017, 0.152, 0.00045, 0.0028
    hole_v = STRIP_TOP - EYELET_Z

    # Flat layout (u across, v down): an 8-sided hole ring, covered by the eyelet, stitched to a square cell, then a grid.
    dirs = [(math.cos(i * math.pi / 4), math.sin(i * math.pi / 4)) for i in range(8)]
    flat = [(hole_r * c, hole_v - hole_r * s) for c, s in dirs]
    flat += [(half_w * c / max(abs(c), abs(s)), hole_v - hole_v * s / max(abs(c), abs(s))) for c, s in dirs]
    faces = [(i, 8 + i, 8 + (i + 1) % 8, (i + 1) % 8) for i in range(8)]
    row = [13, 14, 15]
    for n in range(1, 9):
        v = 2 * hole_v + (length - 2 * hole_v) * n / 8
        below = list(range(len(flat), len(flat) + 3))
        flat += [(flat[i][0], v) for i in row]
        faces += [(row[c], below[c], below[c + 1], row[c + 1]) for c in range(2)]
        row = below

    def place(u, v, side):
        s = max(0.0, (v - hole_v) / (length - hole_v))
        swing = -0.050 * s**2 + 0.032 * s**3
        lean = (-0.100 * s + 0.096 * s**2) / (length - hole_v)
        turn = math.radians(12.0) * s
        across = Vector((math.cos(turn), math.sin(turn), 0.0))
        normal = across.cross(Vector((0.0, lean, -1.0))).normalized()
        return Vector((HANG_X, swing, STRIP_TOP - v)) + across * u + normal * (side * half_t)

    bm = bmesh.new()
    front, back = ([bm.verts.new(place(u, v, side)) for u, v in flat] for side in (-1, 1))
    for face in faces:
        bm.faces.new([front[i] for i in face])
        bm.faces.new([back[i] for i in reversed(face)])
    edges = [(face[i], face[(i + 1) % 4]) for face in faces for i in range(4)]
    paired = set(edges)
    for a, b in edges:
        if (b, a) not in paired:
            bm.faces.new((front[b], front[a], back[a], back[b]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return new_mesh_object("washi_tanzaku", bm, mat=mat)


def build() -> dict:
    cedar_x = mat_wood("cedar_grain_x", species="cedar", finish="satin", wear=0.10, grain_axis="X", seed=3.0)
    cedar_z = mat_wood("cedar_grain_z", species="cedar", finish="satin", wear=0.10, grain_axis="Z", seed=5.0)
    walnut = mat_wood("walnut_pegs", species="walnut", finish="satin", wear=0.08, grain_axis="Y", seed=2.0)
    slate = mat_stone("slate_weight", kind="slate", seed=4.0)
    brass = mat_metal("brass_fittings", kind="brass", roughness=0.28, wear=0.10, seed=1.0)
    silk = mat_fabric("silk_cord", color=(0.60, 0.10, 0.07), weave="linen", seed=6.0)
    washi = mat_fabric("washi_sky", color=(0.58, 0.77, 0.88), weave="washi", seed=7.0)
    glass = mat_glass("glass_aqua", color=(0.60, 0.88, 0.92), roughness=0.05, alpha=0.36)

    plinth = make_beveled_box(
        "cedar_plinth", (0.160, 0.160, PLINTH_TOP), center=(0.0, 0.0, PLINTH_TOP / 2), bevel=0.003, segments=2, mat=cedar_x
    )
    weight = make_lathe(
        "slate_weight",
        [(0.0380, 0.0140), (0.0380, 0.0246), (0.0368, 0.0256)],
        segments=32, center=(HANG_X, 0.0, 0.0), close_bottom=True, close_top=True, mat=slate,
    )
    # Shoulders sink 1.5 mm into plinth and arm; the upper tenon runs right through and is wedged on top.
    post = _expect_bounds(
        make_mortise_member(
            "cedar_post", (POST_X, 0.0, PLINTH_TOP - 0.0015), (POST_X, 0.0, ARM_BOTTOM + 0.0015), 0.018, 0.018,
            tenon_start=0.0130, tenon_end=0.0175, tenon_ratio=0.58, bevel=0.0016, up_hint=(0.0, 1.0, 0.0), mat=cedar_z,
        ),
        (POST_X - 0.009, -0.009, 0.0095), (POST_X + 0.009, 0.009, 0.4190),
    )
    wedge = make_beveled_box(
        "tenon_wedge", (0.0020, 0.0094, 0.0100), center=(POST_X, 0.0, 0.4150), bevel=0.0003, segments=1, mat=walnut
    )
    peg = make_swept_tube(
        "draw_peg",
        [(POST_X, y, 0.4090) for y in (-0.0108, -0.0103, 0.0103, 0.0108)],
        [0.0021, 0.0026, 0.0026, 0.0021], ring_segs=12, mat=walnut,
    )
    ferrule = make_lathe(
        "hook_ferrule",
        [(0.0020, 0.3972), (0.0040, 0.3976), (0.0048, 0.3988), (0.0048, 0.4015)],
        segments=20, center=(HANG_X, 0.0, 0.0), close_bottom=True, close_top=True, mat=brass,
    )
    bore = EYELET_BORE
    eyelet_section = [(bore, -0.0008), (0.0026, -0.0012), (0.0038, 0.0), (0.0026, 0.0012), (bore, 0.0008)]
    eyelet = _expect_bounds(
        make_lathe(
            "strip_eyelet", eyelet_section + eyelet_section[:1], segments=16,
            center=(HANG_X, 0.0, EYELET_Z), rotation=(math.pi / 2, 0.0, 0.0), mat=brass,
        ),
        (HANG_X - 0.0038, -0.0012, EYELET_Z - 0.0038), (HANG_X + 0.0038, 0.0012, EYELET_Z + 0.0038),
    )
    strip_loop_r = 0.0024
    cord = [
        _cord_loop("cord_loop_hook", KNOT_HOOK_Z, HOOK_BOWL_Z, HOOK_WIRE_R + CORD_R - 0.0001, silk),
        _cord("cord_main", [(HANG_X, 0.0, KNOT_HOOK_Z), (HANG_X, 0.0, KNOT_STRIP_Z)], [CORD_R, CORD_R], silk),
        _cord_loop(
            "cord_loop_strip", KNOT_STRIP_Z, EYELET_Z + EYELET_BORE - CORD_R + 0.0001 + strip_loop_r, strip_loop_r, silk
        ),
        _tied_knot("knot_hook", KNOT_HOOK_Z, 1, silk),
        _knot("knot_crown", KNOT_CROWN_Z, 0.0032, 0.0035, silk),
        _knot("knot_bead", KNOT_BEAD_Z, 0.0026, 0.0029, silk),
        _tied_knot("knot_strip", KNOT_STRIP_Z, -1, silk),
    ]
    return {
        "objects": [plinth, weight, post, _arm(cedar_x), wedge, peg, ferrule, _hook(brass), eyelet, _tanzaku(washi), *cord],
        "glass_objects": [_bell(glass), _bead(glass)],
    }
