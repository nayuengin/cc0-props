"""Brushed Copper Pour-Over Kettle: original procedural model, CC0 1.0.

An edition of pour-over-kettle.py, which supplies the lid, spout, handle and bosses. Rings that are hidden, or closer
together than the silhouette needs, are dropped here to pay for a round grip, handle and finial.
"""
import importlib.util
import math
from pathlib import Path

import bpy
from mathutils import Matrix

from pipeline.pbr_materials import _add_obj_coord, _add_pointiness_ao, _init_mat, _mix_color, mat_metal, mat_plastic, mat_wood

PROP_META = {
    "id": "pour-over-kettle-copper",
    "name_ja": "銅製ドリップケトル",
    "name_en": "Brushed Copper Pour-Over Kettle",
    "category": "kitchen",
    "budget_tier": "medium",
    "tex_res": 2048,
    "tags": [
        "ケトル", "ドリップポット", "銅製", "真鍮", "ウォールナット", "コーヒー", "キッチン", "カフェ",
        "kettle", "gooseneck", "pour over", "copper", "brass", "walnut", "coffee", "kitchen",
    ],
    "description_ja": (
        "ヘラ絞りの銅に、胴を巡る細かなヘアラインを施したハンドドリップ用ケトル。底のまわりには、使い込んだ銅らしい飴色の焼けがほのかに浮かびます。"
        "蓋のつまみは艶を抑えた濃色ウォールナットの挽き物。黒い樹脂のハンドルにはウォールナットの握りをかぶせ、両端を真鍮の口金で留めています。"
    ),
    "description_en": (
        "A spun-copper gooseneck kettle for pour-over coffee, brushed on the lathe to a fine horizontal grain. A soft "
        "amber patina gathers around the base, the lid carries a flared finial turned from matte dark walnut, and the "
        "dark polymer handle wears a satin walnut grip held between brass ferrules."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("spout_root_and_ground_contact", (-0.072, -0.012, 0.024), (-0.05, -0.15, 0.04)),
        ("lid_vents_and_walnut_finial", (0.0, -0.012, 0.142), (0.03, -0.14, 0.10)),
        ("walnut_grip_and_brass_ferrules", (0.125, -0.004, 0.064), (0.05, -0.14, 0.03)),
        ("handle_boss_rivets", (0.066, -0.004, 0.097), (0.06, -0.13, 0.05)),
    ],
    "cross_sections": [
        ("spout_body_handle_section", "Y", 0.0),
        ("middle_vent_lid_and_wall_section", "X", 0.0),
    ],
}

COPPER, COPPER_GRAIN = (0.83, 0.43, 0.315), (0.72, 0.345, 0.24)
COPPER_PATINA, COPPER_EDGE = (0.42, 0.18, 0.095), (0.92, 0.55, 0.42)
# (earlywood, latewood)
FINIAL_WALNUT = ((0.090, 0.050, 0.028), (0.060, 0.033, 0.019))
GRIP_WALNUT = ((0.260, 0.135, 0.066), (0.120, 0.058, 0.028))

# (radius, height, columns): foot sunk into the lid crown -> waisted flare -> rolled rim -> shallow dome
FINIAL = [
    (0.0090, 0.1330, 20), (0.0090, 0.1353, 20),
    (0.0072, 0.1364, 20), (0.0060, 0.1394, 20), (0.0061, 0.1442, 20), (0.0088, 0.1514, 24),
    (0.01305, 0.1572, 24), (0.0134, 0.15865, 24), (0.0130, 0.1601, 24), (0.01195, 0.1612, 24),
    (0.0076, 0.16295, 24), (0.0032, 0.16375, 12),
]
# section of the brass ferrules; the polymer handle inside is at most 9.5 x 6.0 mm there
GRIP_HALF_W, GRIP_HALF_T, GRIP_SIDES, HANDLE_SIDES = 0.0109, 0.0074, 20, 16
FERRULE_LENGTH, FERRULE_CHAMFER = 0.0040, 0.0005
WOOD_RECESS, PALM_SWELL = 0.0004, 0.0003  # walnut sits below the brass at its ends, proud of it at mid-grip
# (degrees around the bead, columns): ground ring -> round -> crease under the wall
BEAD = [(-90, 20), (-45, 48), (-5, 48), (36, 48), (80, 36)]
# tinned inside: mouth -> side -> floor edge
LINER = [(0.0438, 0.1240), (0.0636, 0.0495), (0.0668, 0.0058)]


def load_base():
    spec = importlib.util.spec_from_file_location("pour_over_kettle", Path(__file__).with_name("pour-over-kettle.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def oval(sides):
    """Unit outline (u, v). Points crowd slightly toward the narrow ends, where even steps would show as corners."""
    turns = [a - 0.06 * math.sin(2 * a) for a in (math.tau * k / sides for k in range(sides))]
    return [(math.cos(t), math.sin(t)) for t in turns]


base = load_base()
# in place, because wall_x() holds a reference; a single band now carries the spout port and the lower boss
base.WALL[1:3] = [(base.taper(0.0500), 0.0500)]
base.GRIP, base.MAX_BEND = oval(HANDLE_SIDES), math.radians(14.1)
base.SPOUT_RINGS, base.LIP_SIDES = 19, 24
base.SPOUT_ROOT[0] = (-0.0050, 0.0, 8)  # tube end, inside the kettle
# (ring, sides): rings 9 and 8 bracket the straight run, so no chord of the bore cuts through the tube wall
base.BORE_RINGS = [(19, 24), (18, 16)] + [(k, 6) for k in (15, 12, 9, 8, 5, 2)]


# --- materials -------------------------------------------------------------

def brushed_copper(name):
    """Spun copper: lathe grain around the body axis, and a heat patina that fades out above the base."""
    mat, nt, bsdf, _ = _init_mat(name)

    def node(kind, inputs, **props):
        made = nt.nodes.new(kind)
        for key, value in props.items():
            setattr(made, key, value)
        for key, value in inputs.items():
            if isinstance(value, bpy.types.NodeSocket):
                nt.links.new(value, made.inputs[key])
            else:
                made.inputs[key].default_value = value
        return made.outputs

    def calc(op, *args):
        return node("ShaderNodeMath", dict(enumerate(args)), operation=op)["Value"]

    def ramp(value, start, end, at_start, at_end):
        return node("ShaderNodeMapRange", {
            "Value": value, "From Min": start, "From Max": end, "To Min": at_start, "To Max": at_end,
        }, interpolation_type="SMOOTHSTEP")["Result"]

    place = _add_obj_coord(nt)  # build() slides this onto the body axis
    x, y, z = node("ShaderNodeSeparateXYZ", {"Vector": place})
    level = node("ShaderNodeVectorMath", {0: place, 1: (1.0, 1.0, 0.0)}, operation="MULTIPLY")["Vector"]
    radius = node("ShaderNodeVectorMath", {0: level}, operation="LENGTH")["Value"]
    normal = node("ShaderNodeNewGeometry", {})["True Normal"]
    tilt = calc("ABSOLUTE", node("ShaderNodeSeparateXYZ", {"Vector": normal})["Z"])

    # Tool marks step along the height of a wall, but along the radius of a level face such as the lid.
    line = calc("MULTIPLY_ADD", calc("GREATER_THAN", tilt, 0.7), radius, z)
    around = node("ShaderNodeCombineXYZ", {"X": line, "Y": x, "Z": y})["Vector"]
    # 3 mm bands down to 0.4 mm hairlines; the offset keeps the axis off the noise lattice, where octaves cancel
    streaks = node(
        "ShaderNodeVectorMath", {0: around, 1: (330.0, 5.0, 5.0), 2: (0.0, 3.4, 7.7)}, operation="MULTIPLY_ADD",
    )["Vector"]
    grain = node("ShaderNodeTexNoise", {"Vector": streaks, "Scale": 1.0, "Detail": 3.0, "Roughness": 0.75})["Fac"]

    cloud = node("ShaderNodeTexNoise", {"Vector": place, "Scale": 60.0, "Detail": 4.0})["Fac"]
    patina = calc("MULTIPLY", ramp(z, 0.0, 0.040, 0.60, 0.06), ramp(cloud, 0.35, 0.65, 0.35, 1.0))

    color = _mix_color(nt, ramp(grain, 0.35, 0.65, 0.0, 1.0), COPPER_GRAIN, COPPER)
    color = _mix_color(nt, patina, color, COPPER_PATINA)
    rough = calc("MULTIPLY_ADD", patina, 0.06, ramp(grain, 0.35, 0.65, 0.30, 0.22))
    color, rough = _add_pointiness_ao(nt, color, rough, wear=0.10, edge_tint=COPPER_EDGE)
    nt.links.new(color, bsdf.inputs["Base Color"])
    nt.links.new(rough, bsdf.inputs["Roughness"])
    bsdf.inputs["Metallic"].default_value = 0.95
    bump = node("ShaderNodeBump", {"Height": grain, "Strength": 0.3, "Distance": 0.0006})
    nt.links.new(bump["Normal"], bsdf.inputs["Normal"])
    return mat


def turned_walnut(name, tones, finish, seed):
    mat = mat_wood(name, species="walnut", finish=finish, color_override=tones, wear=0.05, grain_axis="Z", seed=seed)
    for node in mat.node_tree.nodes:  # the stock figure is sized for furniture; tighten it for small turned parts
        if node.type == "MAPPING":
            node.inputs["Scale"].default_value = [2.2 * axis for axis in node.inputs["Scale"].default_value]
        elif node.type == "TEX_WAVE":
            node.wave_profile = "SIN"
    return mat


# --- body and trim ---------------------------------------------------------

def build_body(copper, tin):
    """The base script's hollow body, thinned where it cannot be seen: underside, tinned inside and spout port."""
    rows = [(0.0620, 0.0032, 12, 0.0)]
    for degrees, columns in BEAD:
        a = math.radians(degrees)
        rows.append((0.0688 + 0.0037 * math.cos(a), 0.0037 + 0.0037 * math.sin(a), columns, 0.0))
    low = len(rows)  # first row of the tapered wall
    rows += [(r, z, base.OUT_COLS, 0.0) for r, z in base.WALL + base.NECK]
    liner = len(rows)
    rows += [(r, z, base.IN_COLS, 0.0) for r, z in LINER]

    # the port fits inside the two facets beside the spout axis (180 deg) of one band on each skin
    side = liner + 1
    bm, rings = base.lathe(rows, liner_from=liner, skip={(low, 17), (low, 18), (side, 7), (side, 8)})
    port = [(y, base.SPOUT_Z + dz) for y, dz in base.circle(base.PORT_R, base.BORE_SIDES)]
    base.punch(
        bm,
        rings[low][17:20] + rings[low + 1][17:20],
        rings[side][7:10] + rings[side + 1][7:10],
        [(-base.wall_x(y, z), y, z) for y, z in port],
        [(-base.wall_x(y, z, LINER, base.IN_COLS), y, z) for y, z in port],
        lambda v: math.atan2(v.co.z - base.SPOUT_Z, v.co.y) % math.tau,
    )
    return base.finish("KettleBody", bm, [copper, tin], 50.0)


def build_knob(walnut):
    bm, _ = base.lathe([(r, z, columns, 0.0) for r, z, columns in FINIAL])
    return base.finish("KettleKnob", bm, [walnut], 50.0)


def build_grip(brass, walnut):
    """Walnut sleeve over the straight run of the handle, seated below the edge of a brass ferrule at each end."""
    ends = [(base.radius_at(base.WALL, z), z) for z in (base.UPPER_Z, base.LOWER_Z)]
    path = base.rounded_path([ends[0], *base.GRIP_CORNERS, ends[1]], base.GRIP_RADII)
    # the fillets are sampled every few millimetres, so the longest gap is the straight run between them
    (x0, z0, h), (x1, z1, _) = max(zip(path, path[1:]), key=lambda pair: math.dist(pair[0][:2], pair[1][:2]))
    run = math.dist((x0, z0), (x1, z1))

    # (distance along the run, offset from the ferrule section)
    ferrule = [(0.0, -FERRULE_CHAMFER), (0.0006, 0.0), (FERRULE_LENGTH, 0.0), (FERRULE_LENGTH, -WOOD_RECESS)]
    profile = ferrule + [(run / 2, PALM_SWELL)] + [(run - s, grow) for s, grow in reversed(ferrule)]
    outline = oval(GRIP_SIDES)
    rings = []
    for s, grow in profile:
        half_w, half_t = GRIP_HALF_W + grow, GRIP_HALF_T + grow
        x, z = x0 + math.cos(h) * s, z0 + math.sin(h) * s
        rings.append([(x - v * half_t * math.sin(h), u * half_w, z + v * half_t * math.cos(h)) for u, v in outline])
    return base.finish("KettleGrip", base.loft(rings, slots=[0, 0, 0, 1, 1, 0, 0, 0]), [brass, walnut], 60.0)


def build():
    copper = brushed_copper("KettleCopper")
    tin = mat_metal("KettleTin", kind="brushed_steel", color=(0.70, 0.69, 0.66), roughness=0.38, wear=0.04, seed=5.0)
    brass = mat_metal("KettleBrass", kind="brass", color=(0.70, 0.51, 0.23), roughness=0.30, wear=0.08, seed=4.0)
    finial = turned_walnut("KettleFinialWalnut", FINIAL_WALNUT, "matte", seed=8.0)
    sleeve = turned_walnut("KettleGripWalnut", GRIP_WALNUT, "satin", seed=3.0)
    polymer = mat_plastic("KettlePolymer", color=(0.032, 0.027, 0.023), roughness=0.46, seed=6.0)

    objects = [
        build_body(copper, tin), base.build_lid(copper, tin), build_knob(finial), base.build_knob_screw(brass),
        base.build_spout(copper, tin), base.build_handle(polymer), build_grip(brass, sleeve),
        *base.build_socket("KettleUpperBoss", base.UPPER_Z, base.GRIP_CORNERS[0], brass),
        *base.build_socket("KettleLowerBoss", base.LOWER_Z, base.GRIP_CORNERS[1], brass),
    ]

    # The pipeline centres the bounding box, which moves the body axis off x = 0. Centre it here instead, so the
    # grain can follow the axis and stay concentric on the lid.
    xs = [v.co.x for obj in objects for v in obj.data.vertices]
    shift = -(min(xs) + max(xs)) / 2
    for obj in objects:
        obj.data.transform(Matrix.Translation((shift, 0.0, 0.0)))
    axis = next(node for node in copper.node_tree.nodes if node.type == "MAPPING")
    axis.inputs["Location"].default_value[0] = -shift

    return {"objects": objects, "glass_objects": []}
