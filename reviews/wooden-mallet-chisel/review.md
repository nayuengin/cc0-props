# Independent Adversarial 3D Review — `wooden-mallet-chisel`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=4`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=1`, `S2=0`, `S3=3`
- **Blind Identification**: A square-headed wooden carpenter's mallet lying on its side, with the handle passing through the head and locked by two dark wedges, next to a bevel-edge wood chisel with a turned pale-wood handle, brass ferrule and steel blade. Use: driving the chisel when cutting wood joints. Recognised immediately.
- **Summary**: LOD0, FBX and GLB are structurally sound, with a real through-mortise, correctly oriented wedges and clean normals. The prop is rejected on one S1: LOD1 loses the chisel's brass ferrule, so the LOD chain does not match the authored asset.

### Structural Review

- **fastening**: PASS - the double-wedged through-tenon and the ferruled tang are correct in LOD0; LOD1 loses the ferrule (F01).
- **load_path**: PASS - striking load runs from head to tenon to handle, and chisel load runs from handle to tang to bolster to blade, with no visible break.
- **stability**: PASS - both tools rest at z=0 and the set has a 56 mm stability margin.
- **material_grain_direction**: PASS - handle grain runs along the handle and head grain runs along the striking axis; the end-grain faces are not drawn as end grain (F03).

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | mallet_head | PASS |
| P02 | mallet_handle with through-tenon | PASS |
| P03 | mallet_wedge_0 and mallet_wedge_1 | PASS |
| P04 | chisel_blade | PASS |
| P05 | chisel_forging (bolster and neck) | PASS |
| P06 | chisel_tang | PASS |
| P07 | chisel_ferrule in LOD0, FBX and GLB | PASS |
| P08 | chisel_handle | PASS |
| P09 | LOD1 mesh | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | mallet_handle tenon <-> mallet_head | mortise | PASS | The closed head mesh (90 vertices, 180 triangles, no boundary edges) has exactly one through-hole, so the mortise is real. The left panel of 05 shows the tenon running unbroken through the head and out of the far face. |
| J02 | mallet_wedge_0/1 <-> mallet_handle tenon | fastener | PASS | Both wedges run about 36 mm in from the tenon end. They are thin across Y, so they spread the tenon along the head's grain and would not split the head. Macro 1 shows them seated in the tenon. |
| J03 | mallet_handle shoulder <-> mallet_head entry face | seat | PASS | Macro 4 shows tight contact along the visible edge with no gap. |
| J04 | chisel_forging <-> chisel_blade | one-piece forging | PASS | No gap or break in the Hero, Top or Underside views. The chisel is yawed about 8 degrees, so the bounding-box overlap in metrics does not prove the overlap depth. |
| J05 | chisel_tang <-> chisel_forging and chisel_handle | tang seat | PASS | Metrics place a tang about 49 mm long inside the handle and touching the bolster. The right panel of 05 does not show it clearly (F02). |
| J06 | chisel_ferrule <-> chisel_handle neck and bolster (LOD0) | ferrule | PASS | The ferrule is a real ring with a bore (90 vertices, 180 triangles) and sits between the handle shoulder and the bolster in Macro 2. |
| J07 | chisel_ferrule <-> chisel_handle neck and bolster (LOD1) | ferrule | FAIL | The brass ferrule is not visible after the LOD1 re-import (F01). |
| J08 | mallet_head <-> ground | grounding | PASS | The head lies flat at z=0. Estimated from the part sizes in metrics, the mallet's centre of mass falls about 20 mm inside the head footprint, so the overhanging handle does not tip it. |
| J09 | chisel_handle and chisel_blade <-> ground | grounding | PASS | The handle belly and the cutting edge both reach z=0 in metrics. Macro 3 shows the contact line under the edge. |

### Findings

- **F01 [S1]** — `LOD1 mesh, chisel ferrule (06, centre panel)`
  - *Observed*: The brass band between the ash handle and the steel bolster is gone in LOD1. An uneven pale-wood and grey ring appears in its place, while the FBX and GLB panels both show a clean brass ferrule. Triangles drop from 1892 to 1166.
  - *Impact*: LOD1 does not match the authored parts or materials. The ferrule is the ring that keeps the handle from splitting and the chisel's strongest colour accent, so its loss will be visible when the LOD switches.
  - *Fix*: Keep chisel_ferrule (180 triangles) out of the automatic decimation, or rebuild it for LOD1 as a closed 12-segment ring that stays at least 0.3 mm proud of the wood beneath it and keeps its brass UV island. Take the reduction from the two handles (428 and 612 triangles) instead. Re-render 06 and confirm that LOD1 shows the brass band.
- **F02 [S3]** — `05, right panel (chisel_ferrule_tang_and_grip)`
  - *Observed*: The cut crosses the chisel grip and shows one small solid orange disc. The tang, the grip around it and the ferrule wall cannot be told apart.
  - *Impact*: The tang seat can only be confirmed from the numbers in metrics, not from the section image.
  - *Fix*: Place the second section plane vertically along the chisel's long axis, through blade, bolster, tang and handle, and frame it tightly enough to fill the panel.
- **F03 [S3]** — `Mallet striking faces, tenon end and long-grain surfaces (02 Front/Back, 04 Macro 1 and Macro 4)`
  - *Observed*: The striking faces carry diagonal sand-ripple waves, and the tenon end carries the same streaks as its sides. The bands are coarse and high in contrast on both the beech and the ash parts.
  - *Impact*: End grain is not distinguishable from long grain, and the beech looks closer to a coarse softwood.
  - *Fix*: Give the striking faces, tenon end and handle butts a fine end-grain pattern of ring arcs and pores, and lower the contrast of the long-grain bands on the beech by about a third.
- **F04 [S3]** — `Chisel neck and ferrule rim (04 Macro 2), mallet head face (04 Macro 4)`
  - *Observed*: The underside of the neck and the 18-sided ferrule rim show short straight segments at macro distance. A tiny bright zigzag mark sits on the head face at the right of Macro 4.
  - *Impact*: Neither is noticeable in the hero view, but both show at very close range.
  - *Fix*: Use some of the 108 spare triangles for one or two extra loops in the neck curve, and re-bake the head after finding the source of the zigzag mark.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=4`
- **Blind Identification**: A square-headed wooden joiner's mallet lying on its side, its handle passing through the head and locked by two dark wedges, next to a bevel-edge chisel with a pale turned handle, a brass ferrule and a steel blade. Use: striking the chisel to cut mortises and other wood joints. Recognised immediately.
- **Summary**: The only blocking finding from round 1 is resolved: LOD1 shows the brass ferrule again, and no regression appears in the joints, normals, UVs, grounding or re-imports. Four optional S3 items remain, three of them carried over from round 1, so the prop passes.

### Structural Review

- **fastening**: PASS - the double-wedged through-tenon holds the mallet head and the ferruled tang holds the chisel handle; LOD1 now keeps the ferrule.
- **load_path**: PASS - the mallet load runs from head to tenon to handle, and the chisel load runs from handle to bolster to blade, with no visible break.
- **stability**: PASS - both tools rest at z=0 and the set has a 56 mm stability margin.
- **material_grain_direction**: PASS - in the Top view the grain runs along the handle and along the striking axis of the head.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | mallet_head | PASS |
| P02 | mallet_handle with through-tenon | PASS |
| P03 | mallet_wedge_0 and mallet_wedge_1 | PASS |
| P04 | chisel_blade | PASS |
| P05 | chisel_forging (bolster and neck) | PASS |
| P06 | chisel_tang (checked from metrics only) | PASS |
| P07 | chisel_ferrule | PASS |
| P08 | chisel_handle | PASS |
| P09 | LOD1 mesh | PASS |
| P10 | FBX and GLB re-imports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | mallet_handle tenon <-> mallet_head | mortise | PASS | The closed head mesh (90 vertices, 180 triangles, no boundary or non-manifold edges) has exactly one through-hole, so the mortise is real geometry. The left panel of 05 shows the tenon running unbroken through the head and out of the far face, and Macro 1 shows only a hairline around it. |
| J02 | mallet_wedge_0/1 <-> mallet_handle tenon | fastener | PASS | Each wedge is about 36 mm long, with about 25 mm of that inside the head. They are 3.8 mm thick across Y, so they spread the tenon along the head's grain and would not split the head. Macro 1 shows both seated with no open gap or z-fighting. |
| J03 | mallet_handle shoulder <-> mallet_head entry face | seat | PASS | Macro 4 shows the shoulder tight against the head face, with a thin contact shadow and no gap. |
| J04 | chisel_forging <-> chisel_blade | one-piece forging | PASS | No gap or break is visible at the junction in the Hero, Top or Underside views. The chisel is yawed about 8 degrees, so the bounding boxes in metrics do not prove how deeply the two meshes overlap. |
| J05 | chisel_tang <-> chisel_forging and chisel_handle | tang seat | PASS | Metrics place a tang about 49 mm long, almost all of it inside the handle, with its front end reaching into the bolster. No image shows it, because the right panel of 05 still does not separate the tang from the grip (F02). |
| J06 | chisel_ferrule <-> chisel_handle neck and bolster (LOD0) | ferrule | PASS | The ferrule is a closed ring with a real bore (90 vertices, 180 triangles). Macro 2 shows it seated between the handle shoulder and the bolster, with a thin shadow line at the bolster and no gap. |
| J07 | chisel_ferrule <-> chisel_handle neck and bolster (LOD1) | ferrule | PASS | The round 1 S1 is resolved. The centre panel of 06 now shows the ferrule as a continuous gold band, and LOD1 rose from 1166 to 1412 triangles. A very thin brownish line remains at the front rim (F01). The evidence shows LOD1 from the hero angle only. |
| J08 | mallet_head <-> ground | grounding | PASS | The head lies flat at z=0. Estimated from the part sizes in metrics, the mallet's own centre of mass falls about 20 mm inside the head footprint, so the overhanging handle does not tip it. |
| J09 | chisel_handle and chisel_blade <-> ground | grounding | PASS | The handle belly and the cutting edge both reach z=0 in metrics. Macro 3 shows a thin contact shadow along the full width of the edge. |

### Findings

- **F01 [S3]** — `LOD1 mesh, front rim of the chisel ferrule (06, centre panel)`
  - *Observed*: The brass band is back, but its front rim, next to the steel bolster, shows a very thin brownish line. The same rim is plain gold in the FBX and GLB panels.
  - *Impact*: This is a small colour mismatch between LOD0 and LOD1. It is barely visible at the distance where LOD1 is used.
  - *Fix*: Check the UVs of the ferrule's front-rim faces in the LOD1 mesh and move any that fall outside the brass island back into it. Add a close-up of the LOD1 ferrule to the evidence.
- **F02 [S3]** — `05, right panel (chisel_ferrule_tang_and_grip)`
  - *Observed*: Unchanged from round 1. The cut crosses the chisel grip and shows one small orange disc. The tang, the wood around it and the ferrule wall cannot be told apart.
  - *Impact*: The tang seat can only be confirmed from the numbers in metrics, not from the section image.
  - *Fix*: Place the second section plane vertically along the chisel's long axis, through blade, bolster, tang and handle, and frame it so that the chisel fills the panel.
- **F03 [S3]** — `Mallet head, tenon end and both handles (02 Front and Back, 04 Macro 1 and Macro 4)`
  - *Observed*: Unchanged from round 1. The grain bands are broad and high in contrast, with ragged edges. The striking faces show diagonal ripples of the same width and contrast as the bands on the long-grain faces.
  - *Impact*: End grain and long grain look alike, and the beech looks closer to a coarse softwood. All of these parts still read clearly as wood.
  - *Fix*: On the beech, narrow the bands, smooth their edges and lower their contrast by about a third. Give the striking faces, tenon end and handle butts a finer end-grain pattern of rings and pores.
- **F04 [S3]** — `Chisel neck and ferrule rim (04 Macro 2), mallet head entry face (04 Macro 4)`
  - *Observed*: Unchanged from round 1. The underside of the neck shows several short straight segments, and the ferrule rim shows small flats. A tiny bright zigzag mark remains on the head face at the right of Macro 4.
  - *Impact*: These are visible only from a few centimetres away. The neck looks smooth in the hero view.
  - *Fix*: Use some of the 108 spare triangles for one or two extra loops in the neck curve. Find the source of the zigzag mark and re-bake the head.
