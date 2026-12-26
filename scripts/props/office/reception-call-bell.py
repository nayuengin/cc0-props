"""Static brass bell. Its cross section continues up the stand and around the free lip."""
from pipeline.turned import turn, unwrap, radial_lod
from pipeline.pbr_materials import mat_metal, mat_plastic, mat_rubber

PROP_META = {
    "id": "reception-call-bell", "name_ja": "真鍮の卓上呼び鈴", "name_en": "Brass Counter Bell",
    "category": "office", "budget_tier": "small", "tex_res": 1024,
    "tags": ["受付", "呼び鈴", "卓上ベル", "カウンター", "ホテル", "オフィス", "事務所",
             "front desk", "service bell", "counter", "brass", "office", "reception", "hotel"],
    "description_ja": "受付カウンターに置く直径8.8cmの呼び鈴です。黒い台座の中心柱で真鍮のドームを支え、押しボタンは銀色に仕上げました。可動部と音は付属しません。",
    "description_en": "An 88 mm desk bell with a brass dome, a polished steel button and a black stepped base. A static model without sound.",
    "collider_mode": "grounded_convex",
    "closeup_targets": [
        ("Foot edge", (.008, -.041, .006), (.027, -.034, .01)),
        ("Free bell lip", (0, -.034, .017), (.022, -.047, -.004)),
        ("Button guide", (.003, -.003, .052), (.013, -.017, .031)),
        ("Rubber foot", (0, -.031, .001), (.022, -.048, -.036)),
    ],
    "cross_sections": [("Stand, shell and guide", "X", 0), ("Clearance under rim", "Y", -.021)],
}

# The collar traps a plunger above an elastomer return. Dimensions in mm.
PROFILE = [
    (0, 1.3), (35, 1.3), (35.4, 0), (42.5, 0), (43, .38), (43, 1.5),
    (44, 2.2), (44, 5), (43.5, 6.1), (40.4, 7.3), (39.4, 8.3),
    (38.1, 13.1), (37, 14), (8.1, 14), (6.1, 15.7), (6.1, 44.9),
    (12, 44.2), (20, 42.1), (26, 38.8), (30.2, 34.4), (33, 28.8),
    (34.6, 20.1), (34.6, 17.2), (35.2, 16.55), (36.2, 16.55),
    (36.8, 17.05), (36.65, 18.9), (36, 20.5), (34.4, 29.6),
    (31.6, 35.4), (26.9, 40.3), (20.5, 43.85), (12.4, 46.05),
    (5.2, 46.9), (5.1, 48.55), (4.35, 49.35), (3.45, 49.35),
    (3.45, 42.5), (4.58, 42.5), (4.58, 28.4), (0, 28.4),
]
PLUNGER = [
    (0, 28.31), (3.52, 28.31), (3.8, 29.45), (1.95, 33),
    (3.82, 36.8), (2.66, 39.7), (4.15, 40), (4.15, 42.44),
    (2.95, 42.44), (2.95, 56.2), (8.4, 57.2), (9.05, 58.2),
    (8.65, 60.2), (7.5, 61), (0, 61),
]


def build():
    base = mat_plastic("Black lacquer", (.014, .012, .017), roughness=.27)
    bell = turn("Service bell", PROFILE, 20, base, 34)
    bell.data.materials.append(mat_rubber("Non-slip ring"))
    bell.data.materials.append(mat_metal("Satin brass", "brass", roughness=.237, wear=.075))
    steel = mat_metal("Polished steel", roughness=.215, wear=.04)
    bell.data.materials.append(steel)
    for f in bell.data.polygons:
        row = min(1+(i-1)//20 for i in f.vertices)
        f.material_index = 1 if 1 <= row < 5 else 3 if row >= 33 else 2 if row >= 15 else 0
    key = turn("Plunger", PLUNGER, 16, steel, 34)
    key.data.materials.append(mat_rubber("Return cushion"))
    for f in key.data.polygons:
        f.material_index = int(min(1+(i-1)//16 for i in f.vertices) < 5)
    return {"objects": [bell, key]}


def pack(objects, reduced):
    for obj, curve, n, scale, offset in zip(objects, (PROFILE, PLUNGER),
                                            (16, 12) if reduced else (20, 16),
                                            (.804, .196), (0, .804)):
        if reduced:
            radial_lod(obj, curve, n, 34)
        else:
            unwrap(obj, curve, n)
        for layer in obj.data.uv_layers:
            for loop in layer.data:
                loop.uv.x = offset + scale * loop.uv.x


def layout_uv0(opaque_objs):
    pack(opaque_objs, False)


def layout_lod1_uv0(lod1_objs):
    pack(lod1_objs, True)
