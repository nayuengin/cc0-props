"""Pure Procedural CC0 PBR Material Library & Cycles OptiX Texture Baker.

Zero external images — every texture is procedurally synthesized in Blender Cycles and baked to
standard PBR PNG maps (Albedo, Normal OpenGL +Y, Roughness, Metallic, AO, optional Emission) plus
Unity Standard Shader MetallicSmoothness RGBA.
"""
from __future__ import annotations

import os
import site
import sys
from pathlib import Path
from typing import Sequence

_user_site = site.getusersitepackages()
if _user_site and _user_site not in sys.path:
    sys.path.append(_user_site)

import bpy
import numpy as np
from PIL import Image


def _init_mat(name: str) -> tuple[bpy.types.Material, bpy.types.NodeTree, bpy.types.Node, bpy.types.Node]:
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
    return mat, nt, bsdf, out


def mat_relief(name, colour, height, roughness, metallic=0):
    """Feed a procedural linear RGB atlas and texel-height field into the common baker."""
    h, w = height.shape
    assert colour.shape == (h, w, 3)
    dy, dx = np.gradient(height)
    normal = np.stack((-dx, -dy, np.ones_like(dx)), axis=2)
    normal *= .5 / np.linalg.norm(normal, axis=2, keepdims=True)
    normal += .5
    mat, nt, bsdf, _ = _init_mat(name)
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    surface = nt.nodes.new("ShaderNodeNormalMap")
    surface.uv_map = uv.uv_map
    nt.links.new(surface.outputs[0], bsdf.inputs["Normal"])
    for rgb, channel, values, socket in [
        (colour, "Metallic", metallic, bsdf.inputs["Base Color"]),
        (normal, "Roughness", roughness, surface.inputs["Color"]),
    ]:
        pixels = np.empty((h, w, 4), np.float32)
        pixels[..., :3], pixels[..., 3] = rgb, values
        assert np.isfinite(pixels).all()
        image = bpy.data.images.new(name+" "+channel, width=w, height=h, alpha=True, float_buffer=True)
        image.colorspace_settings.name = "Non-Color"
        image.alpha_mode = "CHANNEL_PACKED"
        image.pixels.foreach_set(pixels.clip(0, 1).ravel())
        image.update()
        tex = nt.nodes.new("ShaderNodeTexImage")
        tex.image = image
        nt.links.new(uv.outputs[0], tex.inputs["Vector"])
        nt.links.new(tex.outputs["Color"], socket)
        nt.links.new(tex.outputs["Alpha"], bsdf.inputs[channel])
    return mat


def _add_obj_coord(nt: bpy.types.NodeTree, scale: tuple[float, float, float] = (1.0, 1.0, 1.0),
                   seed: float = 0.0) -> bpy.types.NodeSocket:
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Location"].default_value = (seed * 3.17, seed * 7.31, seed * 1.93)
    mp.inputs["Scale"].default_value = scale
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    return mp.outputs["Vector"]


def _mix_color(nt: bpy.types.NodeTree, fac, col_a, col_b, blend_type: str = "MIX") -> bpy.types.NodeSocket:
    m = nt.nodes.new("ShaderNodeMix")
    m.data_type = "RGBA"
    m.blend_type = blend_type
    if isinstance(fac, (int, float)):
        m.inputs["Factor"].default_value = float(fac)
    else:
        nt.links.new(fac, m.inputs["Factor"])
    if isinstance(col_a, tuple):
        m.inputs["A"].default_value = (*col_a[:3], 1.0)
    else:
        nt.links.new(col_a, m.inputs["A"])
    if isinstance(col_b, tuple):
        m.inputs["B"].default_value = (*col_b[:3], 1.0)
    else:
        nt.links.new(col_b, m.inputs["B"])
    return m.outputs["Result"]


def _add_pointiness_ao(nt: bpy.types.NodeTree, base_col_sock, base_rough_sock,
                       wear: float = 0.15, edge_tint: tuple[float, float, float] | None = None,
                       ao_dist: float = 0.08, ao_strength: float = 0.25):
    """Apply subtle, cause-based edge wear via Pointiness (crevice AO is baked separately into ao.png to avoid double-AO darkening)."""
    col_out = base_col_sock
    rough_out = base_rough_sock

    if wear > 0.01:
        geom = nt.nodes.new("ShaderNodeNewGeometry")
        pr = nt.nodes.new("ShaderNodeMapRange")
        pr.inputs["From Min"].default_value = 0.515
        pr.inputs["From Max"].default_value = 0.62
        pr.inputs["To Min"].default_value = 0.0
        pr.inputs["To Max"].default_value = min(0.7, wear)
        nt.links.new(geom.outputs["Pointiness"], pr.inputs["Value"])
        if edge_tint is not None:
            col_out = _mix_color(nt, pr.outputs["Result"], col_out, edge_tint, blend_type="MIX")
        # Slight roughness change on worn edges
        m_r = nt.nodes.new("ShaderNodeMath")
        m_r.operation = "ADD"
        m_r.use_clamp = True
        scale_w = nt.nodes.new("ShaderNodeMath")
        scale_w.operation = "MULTIPLY"
        scale_w.inputs[1].default_value = 0.12
        nt.links.new(pr.outputs["Result"], scale_w.inputs[0])
        if isinstance(rough_out, (int, float)):
            m_r.inputs[0].default_value = float(rough_out)
        else:
            nt.links.new(rough_out, m_r.inputs[0])
        nt.links.new(scale_w.outputs["Value"], m_r.inputs[1])
        rough_out = m_r.outputs["Value"]

    return col_out, rough_out


# ---------------------------------------------------------------------------
# Procedural PBR Material Factories
# ---------------------------------------------------------------------------

WOOD_PALETTES = {
    "oak": ((0.46, 0.31, 0.16), (0.28, 0.17, 0.08), (0.56, 0.41, 0.24)),
    "walnut": ((0.19, 0.11, 0.06), (0.09, 0.05, 0.025), (0.29, 0.18, 0.10)),
    "cedar": ((0.49, 0.27, 0.15), (0.31, 0.15, 0.07), (0.58, 0.36, 0.22)),
    "pine": ((0.64, 0.48, 0.28), (0.44, 0.30, 0.15), (0.72, 0.58, 0.38)),
    "birch": ((0.70, 0.58, 0.42), (0.52, 0.41, 0.27), (0.78, 0.67, 0.52)),
    "ebony": ((0.06, 0.05, 0.045), (0.025, 0.02, 0.018), (0.12, 0.10, 0.08)),
    "bamboo": ((0.62, 0.49, 0.25), (0.43, 0.33, 0.14), (0.72, 0.60, 0.34)),
    "cherry": ((0.38, 0.16, 0.08), (0.21, 0.08, 0.035), (0.48, 0.24, 0.13)),
    "ash": ((0.58, 0.50, 0.38), (0.40, 0.33, 0.23), (0.66, 0.58, 0.46)),
}


def mat_wood(
    name: str,
    species: str = "oak",
    finish: str = "satin",
    wear: float = 0.14,
    grain_axis: str = "Z",
    color_override: tuple[tuple[float, float, float], tuple[float, float, float]] | None = None,
    seed: float = 0.0,
) -> bpy.types.Material:
    mat, nt, bsdf, _ = _init_mat(name)
    c_light, c_dark, c_edge = WOOD_PALETTES.get(species, WOOD_PALETTES["oak"])
    if color_override is not None:
        c_light, c_dark = color_override
        c_edge = tuple(min(1.0, c * 1.18) for c in c_light)

    # Stretch coordinates along grain axis
    scale_map = {"X": (1.6, 12.0, 12.0), "Y": (12.0, 1.6, 12.0), "Z": (12.0, 12.0, 1.6)}
    vec = _add_obj_coord(nt, scale=scale_map.get(grain_axis, (12.0, 12.0, 1.6)), seed=seed)

    # Distorted wave rings + sharp latewood bands + crisp elongated wood pores
    wave = nt.nodes.new("ShaderNodeTexWave")
    wave.wave_type = "RINGS"
    wave.rings_direction = grain_axis if grain_axis in {"X", "Y", "Z"} else "Z"
    wave.wave_profile = "SAW"
    wave.inputs["Scale"].default_value = 4.2
    wave.inputs["Distortion"].default_value = 5.5
    wave.inputs["Detail"].default_value = 6.0
    wave.inputs["Detail Scale"].default_value = 2.2
    nt.links.new(vec, wave.inputs["Vector"])

    # Sharpen latewood growth lines
    latewood = nt.nodes.new("ShaderNodeMapRange")
    latewood.inputs["From Min"].default_value = 0.15
    latewood.inputs["From Max"].default_value = 0.85
    latewood.inputs["To Min"].default_value = 0.0
    latewood.inputs["To Max"].default_value = 1.0
    nt.links.new(wave.outputs["Fac"], latewood.inputs["Value"])

    # Fine elongated open-grain wood pores stretched strongly along grain axis
    pore_scale = {"X": (2.5, 42.0, 42.0), "Y": (42.0, 2.5, 42.0), "Z": (42.0, 42.0, 2.5)}
    vec_pore = _add_obj_coord(nt, scale=pore_scale.get(grain_axis, (42.0, 42.0, 2.5)), seed=seed + 11.3)
    pores = nt.nodes.new("ShaderNodeTexNoise")
    pores.inputs["Scale"].default_value = 12.0
    pores.inputs["Detail"].default_value = 10.0
    pores.inputs["Roughness"].default_value = 0.72
    nt.links.new(vec_pore, pores.inputs["Vector"])

    pore_mask = nt.nodes.new("ShaderNodeMapRange")
    pore_mask.inputs["From Min"].default_value = 0.28
    pore_mask.inputs["From Max"].default_value = 0.50
    pore_mask.inputs["To Min"].default_value = 0.0
    pore_mask.inputs["To Max"].default_value = 1.0
    nt.links.new(pores.outputs["Fac"], pore_mask.inputs["Value"])

    # Combine crisp latewood lines and dark fine pores
    mix_g = nt.nodes.new("ShaderNodeMath")
    mix_g.operation = "MULTIPLY"
    nt.links.new(latewood.outputs["Result"], mix_g.inputs[0])
    m2 = nt.nodes.new("ShaderNodeMapRange")
    m2.inputs["From Min"].default_value = 0.0
    m2.inputs["From Max"].default_value = 1.0
    m2.inputs["To Min"].default_value = 0.52
    m2.inputs["To Max"].default_value = 1.0
    nt.links.new(pore_mask.outputs["Result"], m2.inputs["Value"])
    nt.links.new(m2.outputs["Result"], mix_g.inputs[1])

    col = _mix_color(nt, mix_g.outputs["Value"], c_dark, c_light)

    r_base = {"matte": 0.68, "satin": 0.40, "lacquer": 0.16}.get(finish, 0.40)
    r_map = nt.nodes.new("ShaderNodeMapRange")
    r_map.inputs["From Min"].default_value = 0.0
    r_map.inputs["From Max"].default_value = 1.0
    # Darker open pores are noticeably rougher than smooth earlywood sheen
    r_map.inputs["To Min"].default_value = min(0.92, r_base + 0.22)
    r_map.inputs["To Max"].default_value = max(0.06, r_base - 0.12)
    nt.links.new(mix_g.outputs["Value"], r_map.inputs["Value"])

    col, rough = _add_pointiness_ao(nt, col, r_map.outputs["Result"], wear=wear, edge_tint=c_edge, ao_strength=0.22)
    nt.links.new(col, bsdf.inputs["Base Color"])
    nt.links.new(rough, bsdf.inputs["Roughness"])
    bsdf.inputs["Metallic"].default_value = 0.0

    # Fine micro-pore bump ONLY (never broad low-frequency wave ripples on planed wood panels!)
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.06 if finish != "lacquer" else 0.02
    bump.inputs["Distance"].default_value = 0.0008
    nt.links.new(pore_mask.outputs["Result"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


METAL_PRESETS = {
    "brass": ((0.76, 0.57, 0.22), 0.26, 1.0, 0.05),
    "aged_brass": ((0.54, 0.39, 0.16), 0.38, 1.0, 0.10),
    "brushed_steel": ((0.68, 0.70, 0.72), 0.30, 1.0, 0.06),
    "chrome": ((0.84, 0.86, 0.88), 0.10, 1.0, 0.02),
    "cast_iron": ((0.14, 0.145, 0.15), 0.60, 0.88, 0.18),
    "forged_iron": ((0.18, 0.185, 0.195), 0.52, 0.92, 0.16),
    "copper": ((0.78, 0.41, 0.27), 0.28, 1.0, 0.06),
    "aluminum": ((0.76, 0.78, 0.80), 0.26, 1.0, 0.04),
}


def mat_metal(
    name: str,
    kind: str = "brushed_steel",
    color: tuple[float, float, float] | None = None,
    roughness: float | None = None,
    wear: float = 0.18,
    painted: bool = False,
    seed: float = 0.0,
) -> bpy.types.Material:
    mat, nt, bsdf, _ = _init_mat(name)
    base_c, base_r, base_m, bump_s = METAL_PRESETS.get(kind, METAL_PRESETS["brushed_steel"])
    if color is not None:
        base_c = color
    if roughness is not None:
        base_r = roughness
    if painted:
        base_m = 0.12
        bump_s = 0.04

    vec = _add_obj_coord(nt, scale=(14.0, 3.0, 14.0) if "brushed" in kind else (10.0, 10.0, 10.0), seed=seed)
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 18.0 if "iron" in kind else 40.0
    noise.inputs["Detail"].default_value = 8.0
    noise.inputs["Roughness"].default_value = 0.65
    nt.links.new(vec, noise.inputs["Vector"])

    c_dark = tuple(c * 0.78 for c in base_c)
    c_edge = (0.72, 0.73, 0.74) if painted else tuple(min(1.0, c * 1.15) for c in base_c)
    col = _mix_color(nt, noise.outputs["Fac"], c_dark, base_c)

    r_map = nt.nodes.new("ShaderNodeMapRange")
    r_map.inputs["From Min"].default_value = 0.2
    r_map.inputs["From Max"].default_value = 0.8
    r_map.inputs["To Min"].default_value = max(0.05, base_r - 0.10)
    r_map.inputs["To Max"].default_value = min(0.90, base_r + 0.12)
    nt.links.new(noise.outputs["Fac"], r_map.inputs["Value"])

    col, rough = _add_pointiness_ao(nt, col, r_map.outputs["Result"], wear=wear, edge_tint=c_edge, ao_strength=0.25)
    nt.links.new(col, bsdf.inputs["Base Color"])
    nt.links.new(rough, bsdf.inputs["Roughness"])
    bsdf.inputs["Metallic"].default_value = base_m

    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = bump_s
    bump.inputs["Distance"].default_value = 0.0015
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def mat_ceramic(
    name: str,
    color: tuple[float, float, float] = (0.86, 0.84, 0.80),
    glaze: str = "glossy",
    seed: float = 0.0,
) -> bpy.types.Material:
    """Clean ceramic, stoneware, porcelain, or terracotta (never dirty on foodware)."""
    mat, nt, bsdf, _ = _init_mat(name)
    vec = _add_obj_coord(nt, scale=(12.0, 12.0, 12.0), seed=seed)

    if glaze == "speckled":
        vor = nt.nodes.new("ShaderNodeTexVoronoi")
        vor.inputs["Scale"].default_value = 90.0
        nt.links.new(vec, vor.inputs["Vector"])
        ramp = nt.nodes.new("ShaderNodeMapRange")
        ramp.inputs["From Min"].default_value = 0.0
        ramp.inputs["From Max"].default_value = 0.16
        ramp.inputs["To Min"].default_value = 1.0
        ramp.inputs["To Max"].default_value = 0.0
        nt.links.new(vor.outputs["Distance"], ramp.inputs["Value"])
        speck_col = (color[0] * 0.35, color[1] * 0.30, color[2] * 0.26)
        col = _mix_color(nt, ramp.outputs["Result"], color, speck_col)
        rough_val = 0.24
        bump_str = 0.04
    elif glaze == "terracotta":
        noise = nt.nodes.new("ShaderNodeTexNoise")
        noise.inputs["Scale"].default_value = 28.0
        noise.inputs["Detail"].default_value = 8.0
        nt.links.new(vec, noise.inputs["Vector"])
        col = _mix_color(nt, noise.outputs["Fac"], (0.48, 0.22, 0.13), (0.64, 0.33, 0.20))
        rough_val = 0.78
        bump_str = 0.16
    elif glaze == "matte":
        noise = nt.nodes.new("ShaderNodeTexNoise")
        noise.inputs["Scale"].default_value = 22.0
        noise.inputs["Detail"].default_value = 5.0
        nt.links.new(vec, noise.inputs["Vector"])
        c2 = tuple(min(1.0, c * 0.93) for c in color)
        col = _mix_color(nt, noise.outputs["Fac"], c2, color)
        rough_val = 0.56
        bump_str = 0.05
    else:  # glossy / porcelain
        noise = nt.nodes.new("ShaderNodeTexNoise")
        noise.inputs["Scale"].default_value = 10.0
        noise.inputs["Detail"].default_value = 3.0
        nt.links.new(vec, noise.inputs["Vector"])
        c2 = tuple(min(1.0, c * 0.96) for c in color)
        col = _mix_color(nt, noise.outputs["Fac"], c2, color)
        rough_val = 0.11 if glaze == "porcelain" else 0.16
        bump_str = 0.015

    # Keep tableware clean: minimal AO only
    col, rough = _add_pointiness_ao(nt, col, rough_val, wear=0.0, ao_strength=0.10 if glaze != "terracotta" else 0.25)
    nt.links.new(col, bsdf.inputs["Base Color"])
    if isinstance(rough, (int, float)):
        bsdf.inputs["Roughness"].default_value = rough
    else:
        nt.links.new(rough, bsdf.inputs["Roughness"])
    bsdf.inputs["Metallic"].default_value = 0.0

    # Subtle pottery wheel rings / clay texture
    noise_b = nt.nodes.new("ShaderNodeTexNoise")
    noise_b.inputs["Scale"].default_value = 45.0
    noise_b.inputs["Detail"].default_value = 6.0
    nt.links.new(vec, noise_b.inputs["Vector"])
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = bump_str
    bump.inputs["Distance"].default_value = 0.001
    nt.links.new(noise_b.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def mat_fabric(
    name: str,
    color: tuple[float, float, float] = (0.62, 0.58, 0.52),
    weave: str = "linen",
    seed: float = 0.0,
) -> bpy.types.Material:
    mat, nt, bsdf, _ = _init_mat(name)
    vec = _add_obj_coord(nt, scale=(1.0, 1.0, 1.0), seed=seed)

    freq = {"linen": 120.0, "canvas": 85.0, "tatami": 60.0, "washi": 24.0, "velvet": 160.0, "knit": 50.0}.get(weave, 100.0)
    wx = nt.nodes.new("ShaderNodeTexWave")
    wx.wave_type = "BANDS"
    wx.bands_direction = "X"
    wx.inputs["Scale"].default_value = freq
    wx.inputs["Distortion"].default_value = 1.2 if weave != "washi" else 8.0
    nt.links.new(vec, wx.inputs["Vector"])

    wy = nt.nodes.new("ShaderNodeTexWave")
    wy.wave_type = "BANDS"
    wy.bands_direction = "Y"
    wy.inputs["Scale"].default_value = freq * (0.35 if weave == "tatami" else 1.0)
    wy.inputs["Distortion"].default_value = 1.2 if weave != "washi" else 8.0
    nt.links.new(vec, wy.inputs["Vector"])

    comb = nt.nodes.new("ShaderNodeMath")
    comb.operation = "AVERAGE" if hasattr(comb, "AVERAGE") else "ADD"
    comb.operation = "ADD"
    nt.links.new(wx.outputs["Fac"], comb.inputs[0])
    nt.links.new(wy.outputs["Fac"], comb.inputs[1])
    half = nt.nodes.new("ShaderNodeMath")
    half.operation = "MULTIPLY"
    half.inputs[1].default_value = 0.5
    nt.links.new(comb.outputs["Value"], half.inputs[0])

    c_dark = tuple(c * 0.84 for c in color)
    col = _mix_color(nt, half.outputs["Value"], c_dark, color)
    col, _ = _add_pointiness_ao(nt, col, 0.86, wear=0.0, ao_strength=0.16)
    nt.links.new(col, bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.88 if weave != "velvet" else 0.78
    bsdf.inputs["Metallic"].default_value = 0.0
    if "Sheen Weight" in bsdf.inputs:
        bsdf.inputs["Sheen Weight"].default_value = 0.45 if weave in {"velvet", "linen"} else 0.20

    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.14 if weave != "washi" else 0.06
    bump.inputs["Distance"].default_value = 0.0012
    nt.links.new(half.outputs["Value"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def mat_leather(
    name: str,
    color: tuple[float, float, float] = (0.22, 0.11, 0.06),
    wear: float = 0.16,
    seed: float = 0.0,
) -> bpy.types.Material:
    mat, nt, bsdf, _ = _init_mat(name)
    vec = _add_obj_coord(nt, scale=(1.0, 1.0, 1.0), seed=seed)
    vor = nt.nodes.new("ShaderNodeTexVoronoi")
    vor.inputs["Scale"].default_value = 140.0
    nt.links.new(vec, vor.inputs["Vector"])

    c_dark = tuple(c * 0.78 for c in color)
    c_edge = tuple(min(1.0, c * 1.35) for c in color)
    col = _mix_color(nt, vor.outputs["Distance"], c_dark, color)
    col, rough = _add_pointiness_ao(nt, col, 0.46, wear=wear, edge_tint=c_edge, ao_strength=0.22)
    nt.links.new(col, bsdf.inputs["Base Color"])
    nt.links.new(rough, bsdf.inputs["Roughness"])
    bsdf.inputs["Metallic"].default_value = 0.0

    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.12
    bump.inputs["Distance"].default_value = 0.001
    nt.links.new(vor.outputs["Distance"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def mat_stone(
    name: str,
    kind: str = "granite",
    color: tuple[float, float, float] | None = None,
    seed: float = 0.0,
) -> bpy.types.Material:
    mat, nt, bsdf, _ = _init_mat(name)
    presets = {
        "granite": ((0.44, 0.44, 0.43), (0.24, 0.24, 0.24), 0.78, 0.24),
        "concrete": ((0.55, 0.54, 0.52), (0.40, 0.39, 0.37), 0.84, 0.16),
        "marble": ((0.88, 0.87, 0.84), (0.58, 0.59, 0.60), 0.18, 0.03),
        "slate": ((0.20, 0.21, 0.23), (0.11, 0.12, 0.14), 0.68, 0.20),
    }
    c1, c2, r_val, b_str = presets.get(kind, presets["granite"])
    if color is not None:
        c1 = color
        c2 = tuple(c * 0.68 for c in color)
    vec = _add_obj_coord(nt, scale=(8.0, 8.0, 8.0), seed=seed)
    n1 = nt.nodes.new("ShaderNodeTexNoise")
    n1.inputs["Scale"].default_value = 18.0 if kind != "marble" else 4.0
    n1.inputs["Detail"].default_value = 10.0
    n1.inputs["Roughness"].default_value = 0.72
    nt.links.new(vec, n1.inputs["Vector"])

    col = _mix_color(nt, n1.outputs["Fac"], c2, c1)
    col, rough = _add_pointiness_ao(nt, col, r_val, wear=0.14, edge_tint=tuple(min(1.0, c * 1.15) for c in c1), ao_strength=0.28)
    nt.links.new(col, bsdf.inputs["Base Color"])
    nt.links.new(rough, bsdf.inputs["Roughness"])
    bsdf.inputs["Metallic"].default_value = 0.0

    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = b_str
    bump.inputs["Distance"].default_value = 0.0025
    nt.links.new(n1.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def mat_plastic(
    name: str,
    color: tuple[float, float, float] = (0.78, 0.76, 0.70),
    roughness: float = 0.36,
    seed: float = 0.0,
) -> bpy.types.Material:
    mat, nt, bsdf, _ = _init_mat(name)
    vec = _add_obj_coord(nt, scale=(16.0, 16.0, 16.0), seed=seed)
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 35.0
    noise.inputs["Detail"].default_value = 4.0
    nt.links.new(vec, noise.inputs["Vector"])
    col = _mix_color(nt, noise.outputs["Fac"], tuple(c * 0.95 for c in color), color)
    col, rough = _add_pointiness_ao(nt, col, roughness, wear=0.05, ao_strength=0.14)
    nt.links.new(col, bsdf.inputs["Base Color"])
    nt.links.new(rough, bsdf.inputs["Roughness"])
    bsdf.inputs["Metallic"].default_value = 0.0
    return mat


def mat_rubber(name: str, color: tuple[float, float, float] = (0.07, 0.075, 0.08), seed: float = 0.0) -> bpy.types.Material:
    mat, nt, bsdf, _ = _init_mat(name)
    vec = _add_obj_coord(nt, scale=(24.0, 24.0, 24.0), seed=seed)
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 48.0
    noise.inputs["Detail"].default_value = 6.0
    nt.links.new(vec, noise.inputs["Vector"])
    col = _mix_color(nt, noise.outputs["Fac"], tuple(c * 0.8 for c in color), tuple(min(1.0, c * 1.25) for c in color))
    col, rough = _add_pointiness_ao(nt, col, 0.82, wear=0.08, ao_strength=0.18)
    nt.links.new(col, bsdf.inputs["Base Color"])
    nt.links.new(rough, bsdf.inputs["Roughness"])
    bsdf.inputs["Metallic"].default_value = 0.0
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.08
    bump.inputs["Distance"].default_value = 0.001
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def mat_paper(
    name: str,
    color: tuple[float, float, float] = (0.86, 0.82, 0.74),
    seed: float = 0.0,
) -> bpy.types.Material:
    mat, nt, bsdf, _ = _init_mat(name)
    vec = _add_obj_coord(nt, scale=(20.0, 20.0, 20.0), seed=seed)
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 55.0
    noise.inputs["Detail"].default_value = 7.0
    nt.links.new(vec, noise.inputs["Vector"])
    col = _mix_color(nt, noise.outputs["Fac"], tuple(c * 0.92 for c in color), color)
    col, _ = _add_pointiness_ao(nt, col, 0.86, wear=0.0, ao_strength=0.12)
    nt.links.new(col, bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.86
    bsdf.inputs["Metallic"].default_value = 0.0
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.04
    bump.inputs["Distance"].default_value = 0.0008
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def mat_foliage(
    name: str,
    color: tuple[float, float, float] = (0.14, 0.34, 0.11),
    vein_color: tuple[float, float, float] | None = None,
    roughness: float = 0.42,
    seed: float = 0.0,
) -> bpy.types.Material:
    mat, nt, bsdf, _ = _init_mat(name)
    vc = vein_color or (min(1.0, color[0] * 1.35), min(1.0, color[1] * 1.25), min(1.0, color[2] * 1.15))
    vec = _add_obj_coord(nt, scale=(10.0, 4.0, 10.0), seed=seed)
    wave = nt.nodes.new("ShaderNodeTexWave")
    wave.wave_type = "BANDS"
    wave.inputs["Scale"].default_value = 12.0
    wave.inputs["Distortion"].default_value = 3.5
    nt.links.new(vec, wave.inputs["Vector"])
    col = _mix_color(nt, wave.outputs["Fac"], color, vc)
    col, _ = _add_pointiness_ao(nt, col, roughness, wear=0.0, ao_strength=0.14)
    nt.links.new(col, bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = 0.0
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.07
    bump.inputs["Distance"].default_value = 0.001
    nt.links.new(wave.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def mat_soil(name: str, seed: float = 0.0) -> bpy.types.Material:
    mat, nt, bsdf, _ = _init_mat(name)
    vec = _add_obj_coord(nt, scale=(18.0, 18.0, 18.0), seed=seed)
    n1 = nt.nodes.new("ShaderNodeTexNoise")
    n1.inputs["Scale"].default_value = 26.0
    n1.inputs["Detail"].default_value = 10.0
    n1.inputs["Roughness"].default_value = 0.8
    nt.links.new(vec, n1.inputs["Vector"])
    col = _mix_color(nt, n1.outputs["Fac"], (0.07, 0.045, 0.03), (0.18, 0.12, 0.075))
    nt.links.new(col, bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.94
    bsdf.inputs["Metallic"].default_value = 0.0
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.35
    bump.inputs["Distance"].default_value = 0.003
    nt.links.new(n1.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def mat_food(
    name: str,
    kind: str = "crust",
    color: tuple[float, float, float] | None = None,
    seed: float = 0.0,
) -> bpy.types.Material:
    """Clean appetizing food materials (zero mechanical weathering/grime)."""
    mat, nt, bsdf, _ = _init_mat(name)
    presets = {
        "crust": ((0.56, 0.30, 0.09), (0.76, 0.50, 0.20), 0.52, 0.14),
        "crumb": ((0.88, 0.77, 0.54), (0.76, 0.62, 0.38), 0.82, 0.18),
        "cream": ((0.96, 0.94, 0.89), (0.91, 0.88, 0.81), 0.36, 0.03),
        "strawberry": ((0.64, 0.05, 0.06), (0.44, 0.02, 0.03), 0.18, 0.12),
        "broth": ((0.44, 0.24, 0.08), (0.30, 0.15, 0.04), 0.08, 0.02),
        "dango": ((0.92, 0.89, 0.84), (0.85, 0.81, 0.75), 0.32, 0.03),
        "pumpkin": ((0.74, 0.27, 0.04), (0.52, 0.16, 0.02), 0.44, 0.10),
    }
    c1, c2, r_val, b_str = presets.get(kind, presets["crust"])
    if color is not None:
        c1 = color
        c2 = tuple(min(1.0, c * 0.82) for c in color)
    vec = _add_obj_coord(nt, scale=(14.0, 14.0, 14.0), seed=seed)
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = 22.0
    n.inputs["Detail"].default_value = 7.0
    nt.links.new(vec, n.inputs["Vector"])
    col = _mix_color(nt, n.outputs["Fac"], c2, c1)
    nt.links.new(col, bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = r_val
    bsdf.inputs["Metallic"].default_value = 0.0
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = b_str
    bump.inputs["Distance"].default_value = 0.0018
    nt.links.new(n.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def mat_emissive(
    name: str,
    color: tuple[float, float, float] = (1.0, 0.82, 0.52),
    strength: float = 3.5,
    base_color: tuple[float, float, float] | None = None,
) -> bpy.types.Material:
    mat, nt, bsdf, _ = _init_mat(name)
    bc = base_color or color
    bsdf.inputs["Base Color"].default_value = (*bc[:3], 1.0)
    bsdf.inputs["Roughness"].default_value = 0.25
    bsdf.inputs["Metallic"].default_value = 0.0
    bsdf.inputs["Emission Color"].default_value = (*color[:3], 1.0)
    bsdf.inputs["Emission Strength"].default_value = strength
    return mat


def mat_glass(
    name: str,
    color: tuple[float, float, float] = (0.94, 0.98, 0.97),
    roughness: float = 0.035,
    alpha: float = 0.22,
    ior: float = 1.50,
) -> bpy.types.Material:
    """Unity/GLB-compatible crystal-clear physical glass (zero milky diffuse veil, crisp specular highlights)."""
    mat, nt, bsdf, _ = _init_mat(name)
    bsdf.inputs["Base Color"].default_value = (*color[:3], 1.0)
    bsdf.inputs["Roughness"].default_value = min(roughness, 0.05)
    bsdf.inputs["Metallic"].default_value = 0.0
    bsdf.inputs["IOR"].default_value = ior
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.90
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = 0.65
    if "Coat Roughness" in bsdf.inputs:
        bsdf.inputs["Coat Roughness"].default_value = 0.02
    if "Transmission Weight" in bsdf.inputs:
        bsdf.inputs["Transmission Weight"].default_value = 0.95
    bsdf.inputs["Alpha"].default_value = min(alpha, 0.26)
    mat.blend_method = "BLEND" if hasattr(mat, "blend_method") else "OPAQUE"
    return mat


# ---------------------------------------------------------------------------
# Cycles OptiX Multi-Channel PBR Baker
# ---------------------------------------------------------------------------

def configure_cycles_gpu() -> str:
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    prefs = bpy.context.preferences.addons["cycles"].preferences
    for dev_type in ("OPTIX", "CUDA"):
        try:
            prefs.compute_device_type = dev_type
            prefs.get_devices()
            gpu_found = False
            for d in prefs.devices:
                if d.type == dev_type:
                    d.use = True
                    gpu_found = True
                else:
                    d.use = False
            if gpu_found:
                scene.cycles.device = "GPU"
                return dev_type
        except Exception:
            continue
    scene.cycles.device = "CPU"
    return "CPU"


def _has_emission(mats: Sequence[bpy.types.Material]) -> bool:
    for m in mats:
        if not m or not m.use_nodes:
            continue
        bsdf = next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
        if not bsdf:
            continue
        es = bsdf.inputs.get("Emission Strength")
        if es and (es.is_linked or es.default_value > 0.01):
            return True
    return False


def _rewire_for_emit_channel(mat: bpy.types.Material, channel: str) -> tuple[bpy.types.Node, bpy.types.NodeSocket | None]:
    """Temporarily route a Principled BSDF input ('Base Color', 'Roughness', 'Metallic', 'Emission') to Emission output."""
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
    orig_surf = out.inputs["Surface"].links[0].from_socket if out.inputs["Surface"].is_linked else bsdf.outputs["BSDF"]

    emit = nt.nodes.new("ShaderNodeEmission")
    emit.name = "__BAKE_EMIT_TMP__"

    if channel == "Emission":
        ec = bsdf.inputs["Emission Color"]
        es = bsdf.inputs["Emission Strength"]
        if ec.is_linked:
            nt.links.new(ec.links[0].from_socket, emit.inputs["Color"])
        else:
            emit.inputs["Color"].default_value = tuple(ec.default_value)
        if es.is_linked:
            nt.links.new(es.links[0].from_socket, emit.inputs["Strength"])
        else:
            # Clamp emission bake brightness into [0, 1] normalized display color
            emit.inputs["Strength"].default_value = min(1.0, float(es.default_value))
    else:
        sock = bsdf.inputs[channel]
        if sock.is_linked:
            nt.links.new(sock.links[0].from_socket, emit.inputs["Color"])
        else:
            val = sock.default_value
            if isinstance(val, (int, float)):
                emit.inputs["Color"].default_value = (float(val), float(val), float(val), 1.0)
            else:
                emit.inputs["Color"].default_value = tuple(val)
        emit.inputs["Strength"].default_value = 1.0

    nt.links.new(emit.outputs["Emission"], out.inputs["Surface"])
    return emit, orig_surf


def _restore_surface(mat: bpy.types.Material, emit_node: bpy.types.Node, orig_surf: bpy.types.NodeSocket) -> None:
    nt = mat.node_tree
    out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
    nt.links.new(orig_surf, out.inputs["Surface"])
    nt.nodes.remove(emit_node)


def _attach_bake_target(mats: Sequence[bpy.types.Material], img: bpy.types.Image) -> list[tuple[bpy.types.Material, bpy.types.Node]]:
    created = []
    for mat in mats:
        nt = mat.node_tree
        node = nt.nodes.new("ShaderNodeTexImage")
        node.name = "__BAKE_TARGET_TMP__"
        node.image = img
        for n in nt.nodes:
            n.select = False
        node.select = True
        nt.nodes.active = node
        created.append((mat, node))
    return created


def _detach_bake_target(created: list[tuple[bpy.types.Material, bpy.types.Node]]) -> None:
    for mat, node in created:
        if node.name in mat.node_tree.nodes:
            mat.node_tree.nodes.remove(node)


def bake_prop_pbr(
    opaque_objs: Sequence[bpy.types.Object],
    prop_id: str,
    out_tex_dir: Path,
    resolution: int = 1024,
    ao_samples: int = 16,
) -> dict[str, Path]:
    """Bake all procedural PBR maps for opaque_objs onto one unified atlas and re-wire to baked Image PBR."""
    out_tex_dir.mkdir(parents=True, exist_ok=True)
    mesh_objs = [o for o in opaque_objs if o.type == "MESH" and len(o.data.polygons) > 0]
    if not mesh_objs:
        return {}

    configure_cycles_gpu()
    scene = bpy.context.scene
    scene.cycles.samples = 16
    scene.cycles.use_denoising = False
    scene.render.bake.margin = max(4, resolution // 64)
    scene.render.bake.use_clear = True
    scene.render.bake.use_selected_to_active = False

    # Collect unique materials on opaque objects
    mats: list[bpy.types.Material] = []
    seen = set()
    for o in mesh_objs:
        for slot in o.material_slots:
            if slot.material and slot.material.name not in seen:
                seen.add(slot.material.name)
                mats.append(slot.material)

    if not mats:
        fallback = mat_plastic(f"M_{prop_id}_Default")
        for o in mesh_objs:
            o.data.materials.append(fallback)
        mats = [fallback]

    # Check if any material depends on per-object Generated coords or ObjectInfo (if not, bake via 1 joined proxy for 10-30x speedup!)
    can_merge_bake = len(mesh_objs) > 1
    if can_merge_bake:
        for m in mats:
            if not (m and m.use_nodes and m.node_tree):
                continue
            for lk in m.node_tree.links:
                fn = lk.from_node
                if fn.type == "OBJECT_INFO":
                    can_merge_bake = False
                    break
                if fn.type == "TEX_COORD" and lk.from_socket.name == "Generated":
                    can_merge_bake = False
                    break
            if not can_merge_bake:
                break

    bake_proxy = None
    saved_hide: list[tuple[bpy.types.Object, bool, bool]] = []
    if can_merge_bake:
        bpy.ops.object.select_all(action="DESELECT")
        dups: list[bpy.types.Object] = []
        for o in mesh_objs:
            d = o.copy()
            d.data = o.data.copy()
            if "UVMap" in d.data.uv_layers:
                d.data.uv_layers.active = d.data.uv_layers["UVMap"]
            bpy.context.scene.collection.objects.link(d)
            d.select_set(True)
            dups.append(d)
        bpy.context.view_layer.objects.active = dups[0]
        bpy.ops.object.join()
        bake_proxy = bpy.context.view_layer.objects.active
        bake_proxy.name = f"__bake_proxy_{prop_id}"
        if "UVMap" in bake_proxy.data.uv_layers:
            bake_proxy.data.uv_layers.active = bake_proxy.data.uv_layers["UVMap"]
        # Hide originals during bake so AO rays never double-occlude against duplicate geometry
        for o in mesh_objs:
            saved_hide.append((o, o.hide_render, o.hide_viewport))
            o.hide_render = True
            o.hide_viewport = True
        bpy.ops.object.select_all(action="DESELECT")
        bake_proxy.select_set(True)
        bpy.context.view_layer.objects.active = bake_proxy
    else:
        # Select all opaque objects for unified atlas bake
        bpy.ops.object.select_all(action="DESELECT")
        for o in mesh_objs:
            o.select_set(True)
            if "UVMap" in o.data.uv_layers:
                o.data.uv_layers.active = o.data.uv_layers["UVMap"]
        bpy.context.view_layer.objects.active = mesh_objs[0]

    baked_paths: dict[str, Path] = {}

    def bake_image(key: str, bake_type: str, colorspace: str, samples: int = 8, emit_channel: str | None = None) -> Path:
        scene.cycles.samples = samples
        img = bpy.data.images.new(f"{prop_id}_{key}", width=resolution, height=resolution, alpha=False, float_buffer=False)
        img.colorspace_settings.name = colorspace
        targets = _attach_bake_target(mats, img)
        rewired = []
        if emit_channel is not None:
            for m in mats:
                rewired.append((m, *_rewire_for_emit_channel(m, emit_channel)))
        try:
            if bake_type == "NORMAL":
                scene.render.bake.normal_space = "TANGENT"
                bpy.ops.object.bake(type="NORMAL")
            elif bake_type == "AO":
                bpy.ops.object.bake(type="AO")
            else:
                bpy.ops.object.bake(type="EMIT")
        finally:
            for m, enode, orig_s in rewired:
                _restore_surface(m, enode, orig_s)
            _detach_bake_target(targets)

        out_path = out_tex_dir / f"{key}.png"
        img.filepath_raw = str(out_path)
        img.file_format = "PNG"
        img.save()
        bpy.data.images.remove(img)
        baked_paths[key] = out_path
        return out_path

    try:
        # 1. Albedo (sRGB via exact EMIT channel)
        bake_image("albedo", "EMIT", "sRGB", samples=4, emit_channel="Base Color")
        # 2. Roughness (Non-Color via exact EMIT channel)
        bake_image("roughness", "EMIT", "Non-Color", samples=4, emit_channel="Roughness")
        # 3. Metallic (Non-Color via exact EMIT channel)
        bake_image("metallic", "EMIT", "Non-Color", samples=4, emit_channel="Metallic")
        # 4. Normal (Tangent Space OpenGL +Y)
        bake_image("normal", "NORMAL", "Non-Color", samples=4)
        # 5. Ambient Occlusion (Cycles raytraced)
        adaptive = scene.cycles.use_adaptive_sampling
        try:
            if ao_samples > 16:
                scene.cycles.use_adaptive_sampling = False
            bake_image("ao", "AO", "Non-Color", samples=ao_samples)
        finally:
            scene.cycles.use_adaptive_sampling = adaptive
        # 6. Optional Emission
        has_emit = _has_emission(mats)
        if has_emit:
            bake_image("emission", "EMIT", "sRGB", samples=4, emit_channel="Emission")
    finally:
        for o, hr, hv in saved_hide:
            o.hide_render = hr
            o.hide_viewport = hv
        if bake_proxy is not None:
            proxy_mesh = bake_proxy.data
            bpy.data.objects.remove(bake_proxy, do_unlink=True)
            if proxy_mesh and proxy_mesh.users == 0:
                bpy.data.meshes.remove(proxy_mesh)

    # Synthesize Unity Standard Shader MetallicSmoothness RGBA (RGB = Metallic, A = 1 - Roughness)
    met_arr = np.array(Image.open(baked_paths["metallic"]).convert("L"), dtype=np.uint8)
    rgh_arr = np.array(Image.open(baked_paths["roughness"]).convert("L"), dtype=np.uint8)
    smooth_arr = (255 - rgh_arr).astype(np.uint8)
    ms_rgba = np.stack([met_arr, met_arr, met_arr, smooth_arr], axis=-1)
    ms_path = out_tex_dir / "metallic_smoothness.png"
    Image.fromarray(ms_rgba, mode="RGBA").save(ms_path, optimize=True)
    baked_paths["metallic_smoothness"] = ms_path

    # Optimize PNG file sizes cleanly (lossless)
    for k in ("albedo", "normal", "roughness", "metallic", "ao", "emission"):
        if k in baked_paths:
            p = baked_paths[k]
            im = Image.open(p)
            if k in ("roughness", "metallic", "ao"):
                im = im.convert("L")
            else:
                im = im.convert("RGB")
            im.save(p, format="PNG", optimize=True)

    # Create single clean unified baked PBR material for Unity/GLB/FBX (1 draw call!)
    baked_mat, nt, bsdf, _ = _init_mat(f"M_{prop_id}")
    uv_node = nt.nodes.new("ShaderNodeUVMap")
    uv_node.uv_map = "UVMap"

    def load_tex(path: Path, colorspace: str) -> bpy.types.Node:
        tex = nt.nodes.new("ShaderNodeTexImage")
        img = bpy.data.images.load(str(path), check_existing=True)
        img.colorspace_settings.name = colorspace
        tex.image = img
        nt.links.new(uv_node.outputs["UV"], tex.inputs["Vector"])
        return tex

    t_alb = load_tex(baked_paths["albedo"], "sRGB")
    t_rgh = load_tex(baked_paths["roughness"], "Non-Color")
    t_met = load_tex(baked_paths["metallic"], "Non-Color")
    t_nrm = load_tex(baked_paths["normal"], "Non-Color")
    t_ao = load_tex(baked_paths["ao"], "Non-Color")

    nt.links.new(t_alb.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(t_rgh.outputs["Color"], bsdf.inputs["Roughness"])
    nt.links.new(t_met.outputs["Color"], bsdf.inputs["Metallic"])

    nrm_map = nt.nodes.new("ShaderNodeNormalMap")
    nrm_map.space = "TANGENT"
    nrm_map.inputs["Strength"].default_value = 1.0
    nt.links.new(t_nrm.outputs["Color"], nrm_map.inputs["Color"])
    nt.links.new(nrm_map.outputs["Normal"], bsdf.inputs["Normal"])

    # Wire glTF Occlusion group node so glTF exporter automatically embeds baked AO in ORM!
    gltf_grp = bpy.data.node_groups.get("glTF Material Output")
    if gltf_grp is None:
        gltf_grp = bpy.data.node_groups.new("glTF Material Output", "ShaderNodeTree")
        gltf_grp.interface.new_socket(name="Occlusion", in_out="INPUT", socket_type="NodeSocketFloat")
    ao_out = nt.nodes.new("ShaderNodeGroup")
    ao_out.node_tree = gltf_grp
    nt.links.new(t_ao.outputs["Color"], ao_out.inputs["Occlusion"])

    if has_emit and "emission" in baked_paths:
        t_emi = load_tex(baked_paths["emission"], "sRGB")
        nt.links.new(t_emi.outputs["Color"], bsdf.inputs["Emission Color"])
        bsdf.inputs["Emission Strength"].default_value = 2.0

    # Assign unified baked PBR material to all opaque objects
    for o in mesh_objs:
        o.data.materials.clear()
        o.data.materials.append(baked_mat)

    return baked_paths
