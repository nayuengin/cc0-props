"""Tubular steel bicycle rack: an inverted-U street stand. CC0 1.0."""

import math

import bmesh

from pipeline.craft_lib import make_swept_tube, new_mesh_object
from pipeline.pbr_materials import mat_metal

PROP_META = {
    "id": "bicycle-wheel-rack",
    "name_ja": "スチールU字駐輪ラック",
    "name_en": "Tubular Steel Bicycle Rack",
    "category": "vehicle-props",
    "budget_tier": "small",
    "tex_res": 512,
    "tags": [
        "駐輪ラック", "自転車スタンド", "U字ラック", "街路設備", "鋼管", "亜鉛めっき",
        "bicycle rack", "bike stand", "street furniture", "galvanized steel", "steel pipe", "urban",
    ],
    "description_ja": (
        "太さ50mmの鋼管を1本曲げで仕上げた、逆U字型の駐輪ラックです。"
        "両脚は角を面取りしたベースプレートに溶接し、低い位置の横棒でつないで補強しています。"
        "プレートは片側4本、計8本の座金付き六角アンカーボルトで固定した形です。"
        "駅前や店先の駐輪スペース、歩道、公園などに置けます。"
    ),
    "description_en": (
        "An inverted-U bicycle stand bent from a single run of 50 mm galvanized steel pipe. "
        "Both legs are welded to chamfered base plates and braced by a low crossbar, and each "
        "plate is held down by four washered hex anchor bolts. Suits station forecourts, "
        "shopfronts, sidewalks and parks."
    ),
    "collider_mode": "boxes",
    "closeup_targets": [
        ("base_plate_anchor_bolts", (0.32, 0.0, 0.015), (0.20, -0.32, 0.22)),
        ("crossbar_weld_joint", (0.295, 0.0, 0.25), (-0.16, -0.26, 0.12)),
        ("arch_bend", (0.26, 0.0, 0.74), (0.20, -0.42, 0.16)),
        ("ground_contact", (-0.32, -0.06, 0.008), (-0.16, -0.28, 0.08)),
    ],
    "cross_sections": [
        ("pipe_crossbar_plate_joint", "Y", 0.0),
        ("anchor_bolts_through_plate", "X", 0.272),
    ],
}

PIPE_R = 0.025
LEG_X = 0.32
TOP_Z = 0.795
BEND_R = 0.16
BEND_STEPS = 16  # 5.6 degrees per segment: the bends are the prop's silhouette

PLATE_HALF_X, PLATE_HALF_Y, PLATE_T = 0.07, 0.08, 0.012
PLATE_CORNER, PLATE_EDGE = 0.016, 0.003

CROSSBAR_Z = 0.25
CROSSBAR_SEGS = 18
# (radius at top/bottom, radius at sides, shift at top/bottom, shift at sides);
# shifts run from the upright's surface into the upright.
WELD_TOE = (0.0190, 0.0190, -0.0080, -0.0045)
WELD_CREST = (0.0232, 0.0212, -0.0040, -0.0022)
WELD_ROOT = (0.0290, 0.0235, 0.0070, 0.0040)

# (z, radius): the pipe foot flares into its weld fillet and sinks into the plate.
FOOT = ((0.0050, 0.0345), (0.0165, 0.0300), (0.0205, PIPE_R))

BOLT_OFFSETS = ((-0.048, -0.058), (0.048, -0.058), (-0.048, 0.058), (0.048, 0.058))
BOLT_TURNS = {-1: (7, 31, 48, 19), 1: (40, 12, 55, 26)}
# (segments, radius, z) from the buried end up. Only the washer's rim shows, so its
# underside has half the vertices, set slightly wider to keep the rim wall upright.
WASHER = ((7, 0.0134, 0.0100), (14, 0.0128, 0.0145))
HEX_HEAD = ((6, 0.0108, 0.0030), (6, 0.0108, 0.0205), (6, 0.0090, 0.0230))


def loft(bm, loops):
    """Skin vertex loops and cap both ends; a loop may have half the vertices of the next."""
    for lower, upper in zip(loops, loops[1:]):
        step = len(upper) // len(lower)
        for i, vert in enumerate(lower):
            j = (i + 1) % len(lower)
            after, start, end = lower[j], upper[i * step], upper[j * step]
            if step == 1:
                bm.faces.new((vert, after, end, start))
                continue
            mid = upper[i * step + 1]
            for tri in ((vert, mid, start), (vert, after, mid), (after, end, mid)):
                bm.faces.new(tri)
    bm.faces.new(loops[0])
    bm.faces.new(loops[-1])


def finish(name, bm, mat):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return new_mesh_object(name, bm, mat=mat, auto_smooth_deg=35.0)


def make_arch(mat):
    def bend(side, start_deg):
        for i in range(BEND_STEPS + 1):
            a = math.radians(start_deg - 90.0 * i / BEND_STEPS)
            yield (
                side * (LEG_X - BEND_R) + BEND_R * math.cos(a),
                0.0,
                TOP_Z - BEND_R + BEND_R * math.sin(a),
            )

    bends = [*bend(-1, 180.0), *bend(1, 90.0)]
    points = [
        *((-LEG_X, 0.0, z) for z, _ in FOOT),
        *bends,
        *((LEG_X, 0.0, z) for z, _ in reversed(FOOT)),
    ]
    foot_radii = [r for _, r in FOOT]
    radii = [*foot_radii, *([PIPE_R] * len(bends)), *reversed(foot_radii)]
    return make_swept_tube("pipe_arch", points, radii, ring_segs=14, mat=mat)


def make_crossbar(mat):
    """Brace tube whose ends flare into saddle welds coped to the round uprights."""
    bm = bmesh.new()
    loops = []
    for side, ring in (
        (-1, WELD_ROOT), (-1, WELD_CREST), (-1, WELD_TOE),
        (1, WELD_TOE), (1, WELD_CREST), (1, WELD_ROOT),
    ):
        r_top, r_side, shift_top, shift_side = ring
        loop = []
        for i in range(CROSSBAR_SEGS):
            a = math.tau * i / CROSSBAR_SEGS
            blend = abs(math.sin(a))
            radius = r_side + (r_top - r_side) * blend
            shift = shift_side + (shift_top - shift_side) * blend
            y = radius * math.cos(a)
            x = LEG_X - math.sqrt(PIPE_R**2 - y**2) + shift
            loop.append(bm.verts.new((side * x, y, CROSSBAR_Z + radius * math.sin(a))))
        loops.append(loop)
    loft(bm, loops)
    return finish("crossbar", bm, mat)


def make_base_plate(name, side, mat):
    def outline(z, inset):
        hx, hy = PLATE_HALF_X - inset, PLATE_HALF_Y - inset
        cut = PLATE_CORNER - inset * (2.0 - math.sqrt(2.0))
        corners = (
            (hx - cut, hy), (hx, hy - cut), (hx, cut - hy), (hx - cut, -hy),
            (cut - hx, -hy), (-hx, cut - hy), (-hx, hy - cut), (cut - hx, hy),
        )
        return [bm.verts.new((side * LEG_X + x, y, z)) for x, y in corners]

    bm = bmesh.new()
    loft(bm, [outline(0.0, 0.0), outline(PLATE_T - PLATE_EDGE, 0.0), outline(PLATE_T, PLATE_EDGE)])
    return finish(name, bm, mat)


def make_anchor_set(name, side, mat):
    """Four washers with hex heads whose shanks run down through the plate."""
    bm = bmesh.new()
    for (dx, dy), turn in zip(BOLT_OFFSETS, BOLT_TURNS[side]):
        for rings in (WASHER, HEX_HEAD):
            loft(bm, [
                [
                    bm.verts.new((
                        side * LEG_X + dx + r * math.cos(math.radians(turn) + math.tau * i / segs),
                        dy + r * math.sin(math.radians(turn) + math.tau * i / segs),
                        z,
                    ))
                    for i in range(segs)
                ]
                for segs, r, z in rings
            ])
    return finish(name, bm, mat)


def build() -> dict:
    galvanized = mat_metal(
        "galvanized_pipe", kind="brushed_steel", color=(0.60, 0.625, 0.64),
        roughness=0.43, wear=0.16, seed=3.1,
    )
    plate_steel = mat_metal(
        "base_plate_steel", kind="brushed_steel", color=(0.38, 0.40, 0.42),
        roughness=0.57, wear=0.30, seed=7.7,
    )
    stainless = mat_metal(
        "stainless_anchor", kind="chrome", color=(0.80, 0.80, 0.78),
        roughness=0.24, wear=0.10, seed=11.3,
    )
    return {
        "objects": [
            make_arch(galvanized),
            make_crossbar(galvanized),
            make_base_plate("base_plate_l", -1, plate_steel),
            make_base_plate("base_plate_r", 1, plate_steel),
            make_anchor_set("anchors_l", -1, stainless),
            make_anchor_set("anchors_r", 1, stainless),
        ],
        "glass_objects": [],
    }
