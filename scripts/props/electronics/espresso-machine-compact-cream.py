"""Cream edition of the compact espresso machine - original procedural finish, CC0 1.0.

espresso-machine-compact.py builds the geometry, so both editions share their verified parts and part names. This
file decides which surface gets which finish, turns its own portafilter grip and lays out its own atlas.
"""
import importlib.util
import math
from pathlib import Path

import bmesh
import bpy
from mathutils import Vector

from pipeline.craft_lib import clean_mesh, unwrap_prop_uvs
from pipeline.pbr_materials import (
    mat_ceramic,
    mat_emissive,
    mat_glass,
    mat_metal,
    mat_plastic,
    mat_rubber,
)

_spec = importlib.util.spec_from_file_location(
    "espresso_machine_compact", Path(__file__).with_name("espresso-machine-compact.py"))
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)

PROP_META = {
    "id": "espresso-machine-compact-cream",
    "name_ja": "コンパクトエスプレッソマシン（クリーム）",
    "name_en": "Compact Espresso Machine (Cream)",
    "category": "electronics",
    "budget_tier": "medium",
    "tex_res": 2048,
    "tags": [
        "エスプレッソマシン", "コーヒー", "キッチン家電", "カフェ", "クリーム", "レトロ", "ウォールナット",
        "espresso machine", "coffee", "kitchen appliance", "cafe", "cream", "retro", "enamel", "walnut",
    ],
    "description_ja": (
        "つやのあるクリーム色の粉体塗装で仕上げた、イタリアのカフェを思わせるレトロな卓上エスプレッソマシンです。"
        "グループヘッド、スチームワンド、ドリップトレイの格子は、鏡面に磨いたステンレス製です。"
        "つや消しの黒いトグルスイッチが全体を引き締め、2口のポルタフィルターの持ち手とワンドの握りには、"
        "オイルで仕上げた深い色のウォールナットを使いました。天面には、カップを温めるためのレールを巡らせています。"
    ),
    "description_en": (
        "A countertop espresso machine in the spirit of a vintage Italian café, powder-coated in glossy "
        "warm cream. The group head, steam wand and drip-tray grille are mirror-polished stainless steel, "
        "with three matte black toggles beside an ivory pressure gauge. The dual-spout portafilter handle "
        "and the wand grip are oiled walnut, and a polished cup-warming rail runs around the top."
    ),
    "collider_mode": "convex",
    "closeup_targets": [
        ("drip_tray_and_feet", (-0.012, -0.095, 0.035), (0.16, -0.28, 0.16)),
        ("group_head_portafilter", (-0.012, -0.045, 0.165), (0.20, -0.26, 0.03)),
        ("gauge_and_toggles", (-0.012, -0.073, 0.251), (0.07, -0.29, 0.06)),
        ("steam_wand_ball_joint", (0.104, -0.045, 0.205), (0.20, -0.20, 0.06)),
    ],
    "cross_sections": [
        ("brew_axis_section", "X", -0.0115),
        ("spout_and_tray_section", "Y", -0.0175),
    ],
}

HANDLE_SIDES = 16
GRIP_SIDES = 8  # as swept by base._steam_wand
WOOD_SHARE = 3.0  # texel density relative to the housing
HIDDEN_SHARE = 0.25


def _principled(mat):
    return next(node for node in mat.node_tree.nodes if node.type == "BSDF_PRINCIPLED")


def _restop(mat, dark, light, rough_dark, rough_light):
    """Reset the colour and roughness stops that a library material blends with its own pattern."""
    shader = _principled(mat)
    colour, sheen = (shader.inputs[name].links[0].from_node for name in ("Base Color", "Roughness"))
    colour.inputs["A"].default_value = (*dark, 1.0)
    colour.inputs["B"].default_value = (*light, 1.0)
    sheen.inputs["To Min"].default_value = rough_dark
    sheen.inputs["To Max"].default_value = rough_light
    return mat


def _cream_enamel():
    """Clean gloss coat; painted mat_metal would add metallic flecks and a 22 % brightness mottle to the cream."""
    mat = mat_ceramic("espresso_cream_enamel", color=(0.80, 0.70, 0.52), glaze="glossy", seed=3.0)
    tree, shader = mat.node_tree, _principled(mat)
    pattern = shader.inputs["Base Color"].links[0].from_node.inputs["Factor"].links[0].from_socket
    sheen = tree.nodes.new("ShaderNodeMapRange")
    for socket, value in (("From Min", 0.30), ("From Max", 0.70), ("To Min", 0.16), ("To Max", 0.24)):
        sheen.inputs[socket].default_value = value
    tree.links.new(pattern, sheen.inputs["Value"])
    tree.links.new(sheen.outputs["Result"], shader.inputs["Roughness"])
    return mat


def _mirror_stainless():
    mat = _restop(mat_metal("espresso_mirror_stainless", kind="chrome", wear=0.0, seed=5.0),
                  (0.74, 0.73, 0.71), (0.78, 0.77, 0.75), 0.06, 0.12)
    # Any bump grain reads as dents once the surface is a mirror.
    _principled(mat).inputs["Normal"].links[0].from_node.inputs["Strength"].default_value = 0.0
    return mat


def _oiled_walnut(name, drop):
    """Base walnut, deeper in colour and with oil-filled pores; the grain runs `drop` radians below -Y."""
    mat = base._turned_walnut()
    mat.name = name
    for node in mat.node_tree.nodes:
        if node.bl_idname == "ShaderNodeVectorRotate":
            node.inputs["Angle"].default_value = -drop
    return _restop(mat, (0.050, 0.023, 0.011), (0.235, 0.115, 0.052), 0.46, 0.24)


def _turn_handle(handle):
    """Turn the butt of the grip in even 9.5 degree steps; the base edition's 18 degree steps show as corners."""
    swell = [(0.0097 + 0.00225 * (1.0 - math.cos(math.pi * k / 6)), 0.0225 + 0.0090 * k) for k in range(7)]
    butt = [(0.0142 * math.cos(a), 0.0765 + 0.0161 * math.sin(a))
            for a in (math.radians(90.0 * k / 9.5) for k in range(1, 10))]
    radii, along = zip(*swell, *butt)
    root = Vector((base.CX, base.GROUP_Y - 0.030, 0.1690))  # the ferrule seat in base._brew_group
    axis = Vector((0.0, -math.cos(base.HANDLE_DROP), -math.sin(base.HANDLE_DROP)))
    bm = bmesh.new()
    # The rings start at the underside, which keeps the lengthwise UV seam out of sight.
    base._skin(bm, base._tube([root + axis * z for z in along], radii, HANDLE_SIDES, (0, 0, -1)))
    turned = base._finish("turned_handle", bm, handle.data.materials[0])
    handle.data = turned.data  # the part keeps its name and its weighted-normal modifier
    bpy.data.objects.remove(turned)


def _drop_cap_centres(obj):
    """Fill flat, hard-edged lathe caps without a centre vertex: two triangles fewer each, the same surface."""
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    centres = [
        v for v in bm.verts
        if len(v.link_faces) > 4
        and all(face.normal.dot(v.link_faces[0].normal) > 0.9999 for face in v.link_faces)
        and not any(edge.smooth for face in v.link_faces for edge in face.edges if v not in edge.verts)
    ]
    bmesh.ops.dissolve_verts(bm, verts=centres)
    bm.to_mesh(obj.data)
    bm.free()


def _densities(mesh):
    """Texels per millimetre on each face."""
    uv = mesh.uv_layers["UVMap"].uv
    for face in mesh.polygons:
        ring = [uv[i].vector for i in face.loop_indices]
        area = abs(sum(a.cross(b) for a, b in zip(ring, ring[1:] + ring[:1]))) / 2
        yield math.sqrt(area / face.area) * PROP_META["tex_res"] / 1000.0


def _grain_uvs(mesh, sides, disc_from, scale):
    """Unwrap a turning, stored ring by ring, as one strip whose texel columns follow the grain.

    Rings from `disc_from` on and the flat ends become discs, because a strip would pinch them to a point.
    """
    points = [vert.co for vert in mesh.vertices]
    rings = [points[i:i + sides] for i in range(0, len(points), sides)]
    radius = [(ring[0] - ring[sides // 2]).length / 2 for ring in rings]
    height = [0.0]
    for low, high in zip(rings, rings[1:]):
        height.append(height[-1] + (high[0] - low[0]).length)
    side = max((ring[0] - ring[1]).length for ring in rings)  # sized for the thickest ring, so no row falls short
    uv = mesh.uv_layers["UVMap"].uv
    for face in mesh.polygons:
        rows, columns = zip(*(divmod(index, sides) for index in face.vertices))
        for i, row, column in zip(face.loop_indices, rows, columns):
            if min(rows) >= disc_from or len(set(rows)) == 1:
                reach = radius[0] if row == 0 else radius[-1] + height[-1] - height[row]
                angle = math.tau * column / sides * (-1 if row == 0 else 1)  # unmirrored from either end
                spot = Vector((math.cos(angle), math.sin(angle))) * reach
            else:
                closes = column == 0 and max(columns) == sides - 1  # last face of the row, back at the seam
                spot = Vector((side * (sides if closes else column), height[row]))
            uv[i].vector = spot * scale


def _lay_out_atlas(objects):
    """Size the UV islands by how closely each surface is seen, then lock them.

    The shared unwrap uses one scale for the whole machine. That leaves the walnut with texels wider than its 0.4 mm
    latewood lines, which bake as broken steps. Faces nobody sees pay for the extra density.
    """
    for obj in objects:
        clean_mesh(obj)  # split n-gons now: faces created later would miss this layout
    unwrap_prop_uvs(objects)
    meshes = {obj.name: obj.data for obj in objects}
    housing = max(_densities(meshes["control_fascia"]))
    for mesh in meshes.values():
        uv = mesh.uv_layers["UVMap"].uv
        for face in mesh.polygons:
            if face.normal.z < -0.9 and face.center.z < 0.06:  # undersides of the base, feet, column and grate
                for i in face.loop_indices:
                    uv[i].vector *= HIDDEN_SHARE
    scale = WOOD_SHARE * housing * 1000.0 / PROP_META["tex_res"]  # UV units per metre
    _grain_uvs(meshes["walnut_handle"], HANDLE_SIDES, 11, scale)  # ring 11 sits 47 degrees round the butt
    _grain_uvs(meshes["wand_grip"], GRIP_SIDES, 5, scale)

    tools = bpy.context.scene.tool_settings
    sync, tools.use_uv_select_sync = tools.use_uv_select_sync, True  # pack whatever the mesh has selected
    bpy.ops.object.select_all(action="DESELECT")
    for obj in objects:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = objects[0]
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    # One pass with gaps of 8 px or more at 2048; quarter turns only, so the grain stays on the texel grid.
    packed = bpy.ops.uv.pack_islands(rotate=True, rotate_method="CARDINAL", margin_method="ADD", margin=0.004)
    bpy.ops.object.mode_set(mode="OBJECT")
    tools.use_uv_select_sync = sync
    for obj in objects:  # Edit Mode skips hidden faces, so the pipeline's own unwrap leaves this layout alone
        obj.data.polygons.foreach_set("hide", [True] * len(obj.data.polygons))

    walnut = min(min(_densities(meshes[name])) for name in ("walnut_handle", "wand_grip"))
    kept = max(_densities(meshes["control_fascia"]))
    assert packed == {"FINISHED"} and walnut >= 5.0 and kept >= housing, (
        f"walnut needs 5 px/mm without thinning the housing: {packed}, {walnut:.2f}, {housing:.2f} -> {kept:.2f}")


def build() -> dict:
    cream = _cream_enamel()
    polished = _mirror_stainless()
    walnut = _oiled_walnut("espresso_oiled_walnut", base.HANDLE_DROP)
    chord = base._wand_point(0.74) - base._wand_point(0.42)  # end to end along the wand grip
    walnut_grip = _oiled_walnut("espresso_oiled_walnut_grip", math.atan2(-chord.z, -chord.y))
    black = mat_plastic("espresso_matte_black", color=(0.020, 0.020, 0.021), roughness=0.58, seed=11.0)
    rubber = mat_rubber("espresso_rubber", seed=9.0)
    ivory = mat_plastic("espresso_dial_ivory", color=(0.86, 0.83, 0.74), roughness=0.45, seed=13.0)
    red = mat_plastic("espresso_needle_red", color=(0.55, 0.04, 0.03), roughness=0.40, seed=15.0)
    glass = mat_glass("espresso_gauge_glass", alpha=0.18)
    lamps = [
        mat_emissive("espresso_lamp_green", color=(0.20, 1.00, 0.35), strength=2.5),
        mat_emissive("espresso_lamp_amber", color=(1.00, 0.55, 0.12), strength=2.5),
        mat_emissive("espresso_lamp_red", color=(1.00, 0.14, 0.08), strength=2.5),
    ]
    controls, glass_objects = base._controls(polished, black, ivory, red, lamps, glass)
    opaque = (
        base._body(cream, rubber, black) + controls + base._brew_group(polished, walnut)
        + base._steam_wand(polished, walnut_grip) + base._cup_rail(polished, polished)
        + base._rear_panel(cream, black, polished)
    )
    _turn_handle(next(obj for obj in opaque if obj.name == "walnut_handle"))
    for obj in opaque:
        # These two would fall below the 320 triangles from which generate_lod1 thins a part.
        if obj.name not in ("toggle_switches", "indicator_lamps"):
            _drop_cap_centres(obj)
    parts = {obj.name: obj.data for obj in opaque}
    parts["drip_tray_grate"].materials[0] = polished
    parts["control_fascia"].materials[0] = cream  # black switches need a light panel behind them
    # The hex nuts end 3.6 mm above the fascia; everything further out is collar or lever and turns black.
    switches = parts["toggle_switches"]
    black_slot = len(switches.materials)
    switches.materials.append(black)
    for face in switches.polygons:
        if min(switches.vertices[v].co.y for v in face.vertices) < base.FRONT - 0.0040:
            face.material_index = black_slot
    _lay_out_atlas(opaque)
    base._check_lod1_split(opaque + glass_objects)
    return {"objects": opaque, "glass_objects": glass_objects}
