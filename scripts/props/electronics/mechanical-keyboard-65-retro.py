"""Retro beige edition of the 65% mechanical keyboard - original procedural finish, CC0 1.0.

mechanical-keyboard-65.py builds the geometry, so both editions share one verified mesh with the
same part names and UV layout. This file only decides which surface gets which finish.
"""
import importlib.util
import math
import os
import sys

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from pipeline.pbr_materials import mat_metal, mat_plastic, mat_rubber  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "mechanical_keyboard_65", os.path.join(HERE, "mechanical-keyboard-65.py"))
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)

PROP_META = {
    "id": "mechanical-keyboard-65-retro",
    "name_ja": "レトロ配色65%メカニカルキーボード",
    "name_en": "Retro Beige 65% Mechanical Keyboard",
    "category": "electronics",
    "budget_tier": "medium",
    "tex_res": 2048,
    "tags": [
        "キーボード", "メカニカルキーボード", "65%", "レトロ", "レトロPC", "1980年代",
        "ベージュ", "ツートンカラー", "デスク", "PC周辺機器",
        "keyboard", "mechanical keyboard", "65 percent", "retro", "80s", "vintage computer",
        "beige", "two-tone", "desk", "computer",
    ],
    "description_ja": (
        "1980年代のコンピューターを思わせる配色の65%メカニカルキーボード。"
        "細かなシボを施したパテベージュのマットなケースに、温かみのあるオフホワイトの文字キーと、"
        "青みがかったストーングレーの修飾キーを並べました。EscとEnterはテラコッタに近い朱色で際立たせています。"
        "ローレットノブとバーフット、ケーブルのコネクターはヘアライン仕上げのダークグレーで揃え、"
        "背面のUSB-C端子には、らせん状の溝が入った短いケーブルを接続しています。"
    ),
    "description_en": (
        "Compact 65% mechanical keyboard in a 1980s classic-computing color scheme. A matte "
        "putty-beige case with a fine molded grain carries warm off-white character keys, cool "
        "stone-gray modifiers, and bold terracotta-vermilion Esc and Enter accents. The knurled "
        "volume knob, bar foot, and cable connectors are brushed dark gray, and a short "
        "spiral-ribbed cable plugs into the recessed rear USB-C port."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("knurled_knob_pocket_bezel", (0.138, 0.032, 0.027), (0.050, -0.075, 0.075)),
        ("usb_c_port_coiled_cable", (-0.078, 0.051, 0.019), (-0.040, 0.080, 0.046)),
        ("esc_two_tone_rows", (-0.136, 0.024, 0.028), (-0.052, -0.085, 0.078)),
        ("bar_foot_ground_contact", (0.146, 0.034, 0.010), (0.085, 0.060, 0.016)),
    ],
    "cross_sections": [
        ("usb_port_and_switch_rows", "X", -0.088),
        ("knob_pocket_and_foot", "X", 0.145),
    ],
}

TERRACOTTA = (0.60, 0.085, 0.028)
STONE_GRAY = (0.275, 0.296, 0.314)

# Noise stretch per axis: hairlines about 1 mm apart and 40 mm long
GRAIN_AROUND_X = (25.0, 0.6, 0.6)   # turned connectors; straight lines across the knob cap
GRAIN_ALONG_X = (0.6, 25.0, 25.0)   # full-width bar foot

# braid_uv = ((a + r) / 2, (a - r) / 2): a counts 1.5 mm along the cable, r tenths of a lap around it.
# One lap shifts the phase by pi, the period of |sin|, so the ridge closes without a seam.
COIL_PITCH = 1.8
_ALONG, _AROUND = math.pi * 1.5 / COIL_PITCH, math.pi / 10.0
HELIX = (_ALONG + _AROUND, _ALONG - _AROUND, 0.0)


# ------------------------------------------------------------------ materials
def emboss(mat, height, relief):
    """Raise the surface by up to `relief` metres; mat_plastic brings no bump of its own."""
    tree = mat.node_tree
    bump = tree.nodes.new("ShaderNodeBump")
    bump.inputs["Distance"].default_value = relief
    tree.links.new(height, bump.inputs["Height"])
    tree.links.new(bump.outputs["Normal"], base._principled(mat).inputs["Normal"])


def molded_putty(name):
    """Matte putty-beige shell with the fine spark-eroded grain of an injection mold."""
    mat = mat_plastic(name, color=(0.54, 0.455, 0.31), roughness=0.62, seed=3.0)
    tree = mat.node_tree
    coords = tree.nodes.new("ShaderNodeTexCoord")
    grain = tree.nodes.new("ShaderNodeTexNoise")
    grain.inputs["Scale"].default_value = 1500.0  # 0.7 mm cells, about the finest the case texels hold
    grain.inputs["Detail"].default_value = 0.0
    tree.links.new(coords.outputs["Object"], grain.inputs["Vector"])
    emboss(mat, grain.outputs["Fac"], 0.00009)
    return mat


def gunmetal(name, grain):
    """Dark-gray metal with directional hairlines."""
    mat = mat_metal(name, color=(0.155, 0.160, 0.172), roughness=0.36, wear=0.08, seed=5.0)
    nodes = {node.type: node for node in mat.node_tree.nodes}
    nodes["MAPPING"].inputs["Scale"].default_value = grain
    nodes["TEX_NOISE"].inputs["Detail"].default_value = 3.0
    nodes["BUMP"].inputs["Strength"].default_value = 0.08
    return mat


def coiled_cord(name):
    """Tightly wound cord: one rounded ridge per turn with darker grooves."""
    mat = mat_plastic(name, color=STONE_GRAY, roughness=0.55, seed=9.0)
    tree = mat.node_tree
    coords = tree.nodes.new("ShaderNodeAttribute")
    coords.attribute_name = "braid_uv"
    phase = tree.nodes.new("ShaderNodeVectorMath")
    phase.operation = "DOT_PRODUCT"
    phase.inputs[1].default_value = HELIX
    tree.links.new(coords.outputs["Vector"], phase.inputs[0])
    height = phase.outputs["Value"]
    for operation in ("SINE", "ABSOLUTE"):
        node = tree.nodes.new("ShaderNodeMath")
        node.operation = operation
        tree.links.new(height, node.inputs[0])
        height = node.outputs["Value"]
    base._mix_base_color(mat, (0.115, 0.124, 0.132), None, height)
    emboss(mat, height, 0.00045)
    return mat


def make_finishes():
    legends = bpy.data.images["kb_legend_mask"]  # rasterized by base.build()
    terracotta = mat_plastic("kb_keycap_terracotta", color=TERRACOTTA, roughness=0.48, seed=2.0)
    stone = mat_plastic("kb_keycap_stone", color=STONE_GRAY, roughness=0.50, seed=12.0)
    base._print_legends(terracotta, legends, (0.90, 0.87, 0.79))
    base._print_legends(stone, legends, (0.022, 0.022, 0.024))
    return {
        "putty": molded_putty("kb_case_putty"),
        "terracotta": terracotta,
        "stone": stone,
        "gunmetal": gunmetal("kb_gunmetal_turned", GRAIN_AROUND_X),
        "gunmetal_bar": gunmetal("kb_gunmetal_bar", GRAIN_ALONG_X),
        "heatshrink": mat_rubber("kb_heatshrink_terracotta", color=(0.52, 0.072, 0.024), seed=7.0),
        "cord": coiled_cord("kb_coiled_cord"),
    }


# ------------------------------------------------------------ finish assignment
# Part name -> finish, wherever this edition departs from the base assignment. The character keys
# and space bar keep the base's warm off-white, the connector pins their brass.
REFINISH = {
    "kb_case": "putty",
    "kb_keycaps_accent": "terracotta",
    "kb_knob_mark": "terracotta",
    "kb_knob_grip": "gunmetal",
    "kb_knob_cap": "gunmetal",
    "kb_usb_plug": "gunmetal",
    "kb_aviator_shell": "gunmetal",
    "kb_bar_foot": "gunmetal_bar",
    "kb_usb_sleeve": "heatshrink",
    "kb_aviator_sleeve": "heatshrink",
    "kb_braided_cable": "cord",
}


def paint_modifiers(mesh, finish):
    """Second finish on the shared keycap mesh; splitting the part would change its LOD collapse."""
    modifiers = {
        key for key in base._layout()
        if len(key.label) > 1 and key.label not in base.ACCENT_KEYS | {"SPACE"}
    }
    field = mesh.attributes["legend_uv"].data
    mesh.materials.append(finish)
    painted = set()
    for face in mesh.polygons:
        u, v, _ = field[face.vertices[0]].vector
        x, depth = base.FIELD_X0 + u * base.FIELD_W, base.FIELD_V0 + v * base.FIELD_D
        for key in modifiers:
            if abs(x - key.x) < key.units * base.U / 2.0 and abs(depth - key.v) < base.U / 2.0:
                face.material_index = 1
                painted.add(key)
    assert painted == modifiers, "a modifier key kept the off-white finish"


def build() -> dict:
    result = base.build()
    finishes = make_finishes()
    meshes = {obj.name: obj.data for obj in result["objects"]}
    for part, finish in REFINISH.items():
        meshes[part].materials[0] = finishes[finish]
    paint_modifiers(meshes["kb_keycaps_ivory"], finishes["stone"])
    return result
