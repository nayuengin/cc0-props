"""Walnut Frame Washi Paper Floor Lamp - original procedural CC0 1.0 prop (metres, front = -Y).

A finish edition of paper-floor-lamp.py. That module builds every part, joint and ground contact;
this one supplies the materials:
  frame and plinth -> smoked walnut in satin, its tone drifting from stick to stick
  shade            -> ivory washi with long mulberry (kozo) fibres, lit from inside
  flex             -> dark woven cloth, with a brown phenolic switch and plug
"""

import importlib.util
import math
from pathlib import Path

import bpy

_spec = importlib.util.spec_from_file_location("paper_floor_lamp", Path(__file__).with_name("paper-floor-lamp.py"))
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)  # also puts the repository root on sys.path

from pipeline.pbr_materials import (  # noqa: E402
    mat_emissive,
    mat_fabric,
    mat_metal,
    mat_plastic,
    mat_rubber,
    mat_wood,
)

# The paper is packed at full density here, which leaves the timber fewer texels than in the cedar
# edition. Wider rings and fibres keep the same number of texels each.
base.RING_PITCH = 0.004
WOOD_FIBRE_SCALE = 560.0

WALNUT = ((0.165, 0.086, 0.043), (0.086, 0.043, 0.021))  # earlywood, latewood
FUMED = (0.66, 0.62, 0.60)  # factor where the smoke took deepest

SHEET_R = 0.094  # outer face of the paper
# Fibre bundles: lie in degrees from horizontal, then length and width of one noise cell. A bundle
# fills about a third of its cell, so these read as strands 2 mm wide and 20 to 60 mm long.
KOZO = ((18, 0.160, 0.0064), (-42, 0.130, 0.0058), (76, 0.170, 0.0068), (50, 0.060, 0.0046))
KOZO_TINT = (0.76, 0.62, 0.43)  # a dense bundle passes less light, and warmer light

PROP_META = {
    "id": "paper-floor-lamp-walnut",
    "name_ja": "和紙フロアランプ（ウォールナット）",
    "name_en": "Walnut Frame Washi Paper Floor Lamp",
    "category": "lighting",
    "budget_tier": "medium",
    "tex_res": 2048,
    "tags": [
        "照明", "フロアランプ", "和紙", "楮", "格子", "ウォールナット", "木製", "ミッドセンチュリー", "和モダン", "真鍮",
        "間接照明", "floor lamp", "standing lamp", "washi", "paper lamp", "mulberry paper", "walnut", "mid-century",
        "japanese", "lattice", "brass", "lighting",
    ],
    "description_ja": (
        "燻したように深い色のウォールナットを格子に組み、生成りの和紙シェードを収めた高さ118cmのフロアランプ。"
        "明かりが透ける紙には楮の長い繊維が浮かび、サテン仕上げの木部は一本ごとに濃淡が異なります。"
        "真鍮のソケットから、濃色の布巻きコード、フットスイッチ、プラグまで作り込みました。"
    ),
    "description_en": (
        "A 118 cm floor lamp with a mid-century feel: a smoked walnut lattice frame around an ivory washi paper cylinder. "
        "Long mulberry fibres show in the backlit sheet, and the satin walnut shifts in tone from stick to stick. "
        "A dark woven cloth cord runs from the brass socket to a foot switch and plug."
    ),
    "collider_mode": "convex",
    "closeup_targets": base.PROP_META["closeup_targets"],
    "cross_sections": base.PROP_META["cross_sections"],
}


# --- shader helpers ---------------------------------------------------------


def _node(material, kind, inputs, **settings):
    """Add a shader node; each input takes either a value or the socket that feeds it."""
    node = material.node_tree.nodes.new(kind)
    for name, value in settings.items():
        setattr(node, name, value)
    for socket, value in inputs.items():
        if isinstance(value, bpy.types.NodeSocket):
            material.node_tree.links.new(value, node.inputs[socket])
        else:
            node.inputs[socket].default_value = value
    return node


def _times(material, a, b):
    return _node(material, "ShaderNodeVectorMath", {0: a, 1: b}, operation="MULTIPLY").outputs[0]


def _streaks(material, place, cell, onset, tint, lie=0.0, layer=0.0):
    """Colour factor: white, turning to `tint` where noise with `cell`-sized (metres) features climbs through `onset`."""
    # A TEXTURE mapping rotates before it scales, so the streaks lengthen along their own lie.
    along = _node(material, "ShaderNodeMapping", {
        "Vector": place, "Location": (0, 0, -layer), "Rotation": (0, 0, math.radians(lie)), "Scale": cell,
    }, vector_type="TEXTURE")
    noise = _node(material, "ShaderNodeTexNoise", {"Vector": along.outputs[0], "Scale": 1.0, "Detail": 0.0})
    ramp = _node(material, "ShaderNodeValToRGB", {"Fac": noise.outputs["Fac"]})
    ramp.color_ramp.interpolation = "EASE"
    for stop, position, color in zip(ramp.color_ramp.elements, onset, ((1, 1, 1), tint)):
        stop.position, stop.color = position, (*color, 1)
    return ramp.outputs["Color"]


def _principled(material):
    return next(node for node in material.node_tree.nodes if node.type == "BSDF_PRINCIPLED")


# --- materials --------------------------------------------------------------


def _smoked_walnut(name, grain_axis, pith, seed, mirror=None):
    """Rift-sawn walnut whose smoked tone drifts in broad bands along the grain."""
    wood = base._rift_sawn(
        mat_wood(
            name, species="walnut", finish="satin", wear=0.08, grain_axis=grain_axis, color_override=WALNUT, seed=seed,
        ),
        grain_axis, pith, mirror=mirror,
    )
    fibres = next(node for node in wood.node_tree.nodes if node.type == "TEX_NOISE")
    fibres.inputs["Scale"].default_value = WOOD_FIBRE_SCALE

    place = _node(wood, "ShaderNodeTexCoord", {}).outputs["Object"]
    cell = [0.70 if axis == grain_axis else 0.030 for axis in "XYZ"]
    figure = _principled(wood).inputs["Base Color"]
    fumed = _times(wood, figure.links[0].from_socket, _streaks(wood, place, cell, (0.35, 0.65), FUMED))
    wood.node_tree.links.new(fumed, figure)
    return wood


def _mulberry_washi():
    """Ivory sheet with kozo fibres, drawn on its unrolled (arc length, height) plane and lit by the bulb."""
    washi = mat_fabric("IvoryWashi", color=(0.93, 0.87, 0.74), weave="washi", seed=6.0)
    links, bsdf = washi.node_tree.links, _principled(washi)

    position = _node(washi, "ShaderNodeNewGeometry", {}).outputs["Position"]
    place = _node(washi, "ShaderNodeSeparateXYZ", {0: position}).outputs
    frontward = _node(washi, "ShaderNodeMath", {0: base.AXIS_Y, 1: place["Y"]}, operation="SUBTRACT")
    # Measured from the front, so the wrap-around falls at the back, where a real sheet is lapped.
    bearing = _node(washi, "ShaderNodeMath", {0: place["X"], 1: frontward.outputs[0]}, operation="ARCTAN2")
    arc = _node(washi, "ShaderNodeMath", {0: bearing.outputs[0], 1: SHEET_R}, operation="MULTIPLY")
    # Z stays constant and half-way between noise lattice planes, where the pattern shows no grid.
    sheet = _node(washi, "ShaderNodeCombineXYZ", {"X": arc.outputs[0], "Y": place["Z"], "Z": 0.05}).outputs[0]
    sway = _node(washi, "ShaderNodeTexNoise", {"Vector": sheet, "Scale": 10.0, "Detail": 0.0})
    laid = _node(
        washi, "ShaderNodeVectorMath", {0: sway.outputs["Color"], 1: (0.055, 0.055, 0.0), 2: sheet},
        operation="MULTIPLY_ADD",
    ).outputs[0]

    fibres = (1.0, 1.0, 1.0)
    for layer, (lie, length, width) in enumerate(KOZO):
        fibres = _times(washi, fibres, _streaks(
            washi, laid, (length, width, 1.0), (0.62, 0.80), KOZO_TINT, lie=lie, layer=layer + 0.45,
        ))
    links.new(_times(washi, bsdf.inputs["Base Color"].links[0].from_socket, fibres), bsdf.inputs["Base Color"])
    raised = _node(washi, "ShaderNodeBump", {
        "Height": fibres, "Distance": 0.0004, "Normal": bsdf.inputs["Normal"].links[0].from_socket,
    }, invert=True)
    links.new(raised.outputs["Normal"], bsdf.inputs["Normal"])

    base._backlight(washi)
    # Ivory rather than amber, and a little below the cedar edition's peak so the fibres hold at the hot spot.
    bsdf.inputs["Emission Color"].links[0].from_node.inputs[1].default_value = (1.0, 0.80, 0.54)
    bsdf.inputs["Emission Strength"].links[0].from_node.inputs["To Min"].default_value = 0.84
    return washi


def build() -> dict:
    walnut = {
        axis: _smoked_walnut(f"Walnut_{axis}", axis, base.FRAME_PITH, seed, mirror=base.FRAME_MID)
        for axis, seed in (("X", 1.0), ("Y", 2.0), ("Z", 3.0))
    }
    plinth_walnut = _smoked_walnut("Walnut_Plinth", "X", base.PLINTH_PITH, 4.0)
    smoked_bamboo = mat_wood(
        "SmokedBamboo", species="bamboo", finish="satin", wear=0.06, grain_axis="X",
        color_override=((0.150, 0.080, 0.040), (0.080, 0.040, 0.020)), seed=5.0,
    )
    washi = _mulberry_washi()
    brass = mat_metal("Brass", kind="aged_brass", wear=0.12, seed=7.0)
    cord = mat_fabric("WovenCord", color=(0.060, 0.048, 0.041), weave="knit", seed=8.0)
    phenolic = mat_plastic("BrownPhenolic", color=(0.052, 0.024, 0.014), roughness=0.36, seed=9.0)
    rubber = mat_rubber("Rubber", seed=10.0)
    bulb_glow = mat_emissive("BulbGlow", color=(1.0, 0.80, 0.50), strength=3.5)

    parts = [
        *base._base(plinth_walnut, rubber),
        *base._frame(walnut),
        *base._lattice(walnut),
        *base._shade(washi, smoked_bamboo, walnut, brass),
        *base._socket_assembly(brass, bulb_glow),
        *base._flex(cord, rubber, phenolic, brass),
    ]
    for part in parts:
        part.location.y += base.AXIS_Y
    base._lay_out_uvs(parts, timber=(washi, plinth_walnut, *walnut.values()))
    return {"objects": parts, "glass_objects": []}
