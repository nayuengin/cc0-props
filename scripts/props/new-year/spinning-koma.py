"""Painted Japanese hand top with a flat-ended inset steel pivot."""
from pipeline.craft_lib import make_lathe
from pipeline.pbr_materials import mat_metal, mat_wood
from pipeline.turned import turn, unwrap, radial_lod

PROP_META = {
    "id": "spinning-koma", "name_ja": "朱と青緑の手回し独楽", "name_en": "Vermilion Koma Spinning Top",
    "category": "new-year", "budget_tier": "small", "tex_res": 1024,
    "tags": ["正月", "新年", "独楽", "こま", "コマ", "木のおもちゃ", "昔遊び",
             "new year", "koma", "spinning top", "wooden toy", "Japan", "oshogatsu"],
    "description_ja": "朱と青緑の輪に金色を差した手回し独楽です。木目の見える胴は直径7.2cm。鋼の軸先を平らに仕上げ、立てて飾れる形にしました。",
    "description_en": "A 72 mm wooden hand top for the Japanese New Year, painted in vermilion, gold and teal. The steel tip ends in a small flat to stand upright.",
    "collider_mode": "grounded_convex", "studio_backdrop": (.39, .42, .46),
    "closeup_targets": [
        ("Tip and shoulder", (0, 0, .008), (.017, -.051, .005)),
        ("Gold pinstripe", (0, -.032, .039), (.041, -.043, .009)),
        ("Concentric rings", (0, 0, .051), (.031, -.044, .091)),
        ("Lower grain and tip", (0, -.009, .014), (.025, -.038, -.048)),
    ],
    "cross_sections": [("Axle", "X", 0), ("Rim", "Y", -.015)],
}

# One continuous exterior around the buried press-fit stem. Radius and height in mm.
PROFILE = [
    (0, 0), (2.2, 0), (2.65, .38), (2.9, 1.1), (2.9, 8),
    (4.45, 8), (5.4, 8.45), (7.6, 11.3), (11, 14.15), (24, 22.5),
    (29.7, 26.6), (33.2, 30.2), (34.6, 32.5), (35.25, 33.8),
    (36, 36.5), (36, 38.7), (35.82, 39.55), (35, 42.35),
    (33.6, 44.45), (31.75, 46.15), (28, 48.16), (23.2, 49.75),
    (17.8, 50.86), (13.7, 51.4), (10.1, 51.72), (6.1, 51.9),
    (5.5, 52.5), (5.5, 72.85), (5.18, 73.58), (4.36, 74), (0, 74),
]


def varnished(name, light, dark, painted=True):
    mat = mat_wood(name, species="birch", finish="lacquer" if painted else "satin",
                   wear=.02, grain_axis="Z", color_override=(light, dark))
    for n in mat.node_tree.nodes:
        if n.type == 'TEX_WAVE':
            n.wave_profile = 'SIN'
            n.inputs["Distortion"].default_value = 2.8
            n.inputs["Scale"].default_value = 3.35
        if n.type == 'MAP_RANGE' and abs(n.inputs["To Min"].default_value-(.38 if painted else .62)) < .0001:
            n.inputs["To Min"].default_value = .245 if painted else .465
            n.inputs["To Max"].default_value = .21 if painted else .403
    return mat


def build():
    wood = varnished("Maple", (.82, .588, .342), (.646, .428, .233), False)
    top = turn("Koma", PROFILE, 32, wood)
    top.data.materials.append(mat_metal("Pivot", wear=.06, roughness=.25))
    top.data.materials.append(varnished("Vermilion", (.79, .036, .019), (.70, .026, .014)))
    top.data.materials.append(varnished("Pine", (.016, .175, .155), (.012, .142, .142)))
    top.data.materials.append(mat_metal("Gold leaf", "brass", color=(.85, .475, .105), roughness=.32))
    start = {0: 1, 4: 0, 12: 4, 13: 2, 15: 4, 16: 3, 18: 4, 20: 2, 21: 0, 22: 2, 23: 4, 24: 0, 25: 2}
    for face in top.data.polygons:
        row = min(1+(i-1)//32 for i in face.vertices)
        face.material_index = start[max(k for k in start if k <= row)]
    return {"objects": [top]}


def build_colliders(col):
    parts = [(6, [(2.25, 0), (3.05, 8)]),
             (7, [(5.15, 8), (36.45, 31.1), (37.6, 41.3), (17.2, 52)]),
             (7, [(5.78, 52), (5.78, 74)])]
    bodies = []
    for i, (sides, rings) in enumerate(parts, 1):
        body = make_lathe(f"UCX_spinning-koma_{i:02d}", [(.001*r, .001*z) for r, z in rings],
                          sides, close_bottom=True, close_top=True, col=col)
        body.modifiers.clear()
        bodies.append(body)
    return bodies


def layout_uv0(opaque_objs):
    unwrap(opaque_objs[0], PROFILE, 32)


def layout_lod1_uv0(lod1_objs):
    radial_lod(lod1_objs[0], PROFILE, 20)
