"""Matte black wall sconce: powder-coated steel, one brushed-brass knurled ring and a frosted alabaster-glass globe.

An edition of wall-sconce-brass.py, which supplies every part. This file refinishes them and moves triangles from
hidden surfaces to the turned parts seen up close.
"""
import importlib.util
import math
from pathlib import Path

from pipeline.pbr_materials import _add_obj_coord, _mix_color, mat_metal

PROP_META = {
    "id": "wall-sconce-matte-black",
    "name_ja": "マットブラック・ウォールスコンス",
    "name_en": "Matte Black Architectural Wall Sconce",
    "category": "lighting",
    "budget_tier": "medium",
    "tex_res": 2048,
    "tags": [
        "照明", "ウォールライト", "ウォールスコンス", "ブラケットライト", "壁掛け", "マットブラック", "粉体塗装",
        "真鍮", "フロストガラス", "アラバスター", "モダン", "ミニマル",
        "lighting", "wall sconce", "wall light", "wall mounted", "matte black", "powder coated", "brushed brass",
        "frosted glass", "opal glass", "alabaster", "gooseneck", "modern", "minimalist",
    ],
    "description_ja": (
        "丸いプレートからグースネックのアーム、ソケットのカップまでを、きめ細かなマットブラックの粉体塗装で揃えた壁付けライトです。"
        "カップに巻いたローレットのリングだけがヘアライン仕上げの真鍮で、控えめなアクセントになっています。"
        "縦リブの入ったフロストガラスのグローブは、アラバスターのような淡い筋模様を浮かべてやわらかく光ります。"
    ),
    "description_en": (
        "A modern wall sconce in fine-textured matte black powder coat, from the round backplate and gooseneck arm to "
        "the socket cup. A single knurled ring of brushed brass is the only accent. Three blackened thumbscrews hold "
        "the ribbed frosted-glass globe, which glows softly through faint alabaster veining."
    ),
    "collider_mode": "convex",
    "wall_mounted": True,
    "closeup_targets": [
        ("brass-ring-and-thumbscrews-gripping-globe", (0.0, -0.035, 0.164), (0.10, -0.20, 0.06)),
        ("powder-coated-hub-and-slotted-screws", (0.0, 0.090, 0.190), (0.17, -0.17, 0.07)),
        ("backplate-flush-wall-contact", (0.050, 0.104, 0.190), (0.20, -0.06, 0.09)),
        ("frosted-alabaster-globe", (0.0, -0.080, 0.085), (0.10, -0.24, 0.05)),
    ],
    "cross_sections": [
        ("arm-gallery-and-globe-wall", "X", 0.0008),
        ("lampholder-and-globe-neck", "Y", -0.0342),
    ],
}

# Glow at the globe's bottom, bulb height and neck. The baked material doubles it, so these are half the radiance.
GLOW = ((0.165, 0.130, 0.087), (0.360, 0.290, 0.200), (0.050, 0.036, 0.022))
# (noise level, vein strength): a crisp edge on one side and a cloudy fade on the other, unlike an even contour line
VEIN = ((0.40, 0.0), (0.50, 1.0), (0.54, 0.25), (0.75, 0.0))


def load_base():
    spec = importlib.util.spec_from_file_location("wall_sconce_brass", Path(__file__).with_name("wall-sconce-brass.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


base = load_base()

# Radial segments replacing the base script's: rounder turned parts, and a plainer bulb since the opaque globe hides it.
# LOD1 now thins the hub and backplate, but still leaves them more triangles than the base script's.
SEGMENTS = {"backplate": 54, "backplate_boss": 36, "hub_collar": 36, "bulb": 6}
# A round head on a slim waist. The base script lobes only 16-column rings, so 18 columns leave the barrel smooth.
THUMBSCREW = [
    (0, 0.0288), (0.0019, 0.0288, 6), (0.0019, 0.0350, 6), (0.0052, 0.0354, 18), (0.0021, 0.0400, 6),
    (0.0056, 0.0438, 18), (0.0056, 0.0478, 18), (0, 0.0486),
]


def _globe():
    """The base globe at even 10-degree steps, which takes one row less, with a coarser inner wall that never shows."""
    outer = [(base.GLOBE_R * math.sin(a), base.GLOBE_Z * (1 - math.cos(a)), 3 * base.RIBS)
             for a in (math.radians(20 + 131 * k / 13) for k in range(14))]
    inner = [(0.0690 * math.sin(a), base.GLOBE_Z - 0.0690 * math.cos(a), 8) for a in map(math.radians, (118, 78, 39))]
    return [(0, 0), (0.0130, 0.0011), *outer, (0.0322, 0.1446), (0.0300, 0.1612, 12), (0.0326, 0.1622, 12),
            (0.0326, 0.1692, 12), (0.0270, 0.1692, 12), (0.0270, 0.1370, 8), *inner, (0, 0.0045)]


# Profiles replacing the base script's, as its (r, z[, columns]) points.
PROFILES = {
    "backplate": [(0, 0), (0.0625, 0), (0.0625, 0.0058), (0.0590, 0.0092), (0.0525, 0.0076, 36), (0, 0.0076)],
    # Hidden parts are cheaper: the ceiling over the globe's lip, and the dome's tip, which now closes in the ferrule.
    # That also keeps the cup below generate_lod1's 320-triangle decimation limit, so LOD1 leaves it whole.
    "gallery_cup": [(0, 0.1688), (0.0345, 0.1688, 10), (0.0335, 0.1500), (0.0362, 0.1500), (0.0362, 0.1764),
                    (0.0300, 0.1808), (0.0200, 0.1861), (0, 0.1920)],
    "milk_glass_globe": _globe(),
    "thumbscrew_0": THUMBSCREW, "thumbscrew_1": THUMBSCREW, "thumbscrew_2": THUMBSCREW,
}
_base_revolve = base._revolve


def _revolve(name, chain, mat, segs, **options):
    """Stand in for the base script's _revolve, applying this edition's segments and profiles by part name."""
    return _base_revolve(name, PROFILES.get(name, chain), mat, SEGMENTS.get(name, segs), **options)


base._revolve = _revolve  # base is this file's own copy of the script, so the brass edition keeps its shapes


def _regrain(mat, density, relief):
    """Retune mat_metal's stock noise for small parts: density scales it per axis, relief is the bump strength."""
    for node in mat.node_tree.nodes:
        if node.type == "MAPPING":
            node.inputs["Scale"].default_value = density
        elif node.type == "TEX_NOISE":
            node.inputs["Detail"].default_value = 2.0  # finer octaves would only alias in the bake
        elif node.type == "BUMP":
            node.inputs["Strength"].default_value = relief
            node.inputs["Distance"].default_value = 0.0003
    return mat


def _frost(mat):
    """Refinish the milk-glass globe as etched alabaster glass, keeping its rib shading and bulb-height falloff."""
    mat.name = "sconce_frosted_alabaster"
    nt = mat.node_tree
    bsdf, glow = (next(n for n in nt.nodes if n.type == kind) for kind in ("BSDF_PRINCIPLED", "VALTORGB"))
    for element, color in zip(glow.color_ramp.elements, GLOW, strict=True):
        element.color = (*color, 1.0)

    cloud = nt.nodes.new("ShaderNodeTexNoise")
    for name, value in (("Scale", 16.0), ("Detail", 3.0), ("Distortion", 1.2)):
        cloud.inputs[name].default_value = value
    nt.links.new(_add_obj_coord(nt, seed=1.0), cloud.inputs["Vector"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "EASE"
    for position, _ in VEIN[1:-1]:
        ramp.color_ramp.elements.new(position)
    for element, (position, strength) in zip(ramp.color_ramp.elements, VEIN, strict=True):
        element.position = position
        element.color = (strength, strength, strength, 1.0)
    nt.links.new(cloud.outputs["Fac"], ramp.inputs["Fac"])
    vein = ramp.outputs["Color"]

    emission = bsdf.inputs["Emission Color"]
    nt.links.new(_mix_color(nt, vein, emission.links[0].from_socket, (0.80, 0.68, 0.52), "MULTIPLY"), emission)
    nt.links.new(_mix_color(nt, vein, (0.62, 0.605, 0.57), (0.52, 0.47, 0.39)), bsdf.inputs["Base Color"])
    bsdf.inputs["Metallic"].default_value = 0.0
    bsdf.inputs["Roughness"].default_value = 0.48


def build() -> dict:
    built = base.build()
    slots = {obj.name: obj.data.materials for obj in built["objects"]}
    _frost(slots["milk_glass_globe"][0])

    # Even 1.1 mm grain; "aluminum" only selects mat_metal's unstretched noise, since painted overrides the metal.
    powder = _regrain(
        mat_metal("sconce_powder_black", kind="aluminum", color=(0.040, 0.041, 0.043), roughness=0.46, wear=0.0,
                  painted=True, seed=1.0),
        (22.0, 22.0, 22.0), 0.40)
    # Hairlines run around the ring: dense along its axis, drawn out along its circumference.
    brass = _regrain(mat_metal("sconce_brushed_brass", kind="brass", roughness=0.34, wear=0.12, seed=2.0),
                     (2.0, 2.0, 40.0), 0.15)
    oxide = mat_metal("sconce_black_oxide", kind="aluminum", color=(0.10, 0.10, 0.11), roughness=0.36, wear=0.10,
                      seed=3.0)
    for finish, names in (
        (powder, ("backplate", "backplate_boss", "hub_collar", "gooseneck_arm", "gallery_cup", "gallery_ferrule")),
        (brass, ("knurled_ring_front", "knurled_ring_back")),
        (oxide, ("mounting_screw_left", "mounting_screw_right", "thumbscrew_0", "thumbscrew_1", "thumbscrew_2")),
    ):
        for name in names:
            slots[name].clear()  # the slotted screws may carry a second slot from their boolean cut
            slots[name].append(finish)
    return built
