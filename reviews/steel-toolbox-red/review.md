# Independent Adversarial 3D Review — `steel-toolbox-red`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=3`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=2`
- **Blind Identification**: Red-painted steel hip-roof toolbox with pressed end caps, a tubular carry handle with black grip, two chrome draw latches and a centre padlock hasp. Purpose: carrying and storing hand tools.
- **Summary**: Rejected: the hollow sheet-steel body, latches, hasp and pinned handle are convincing, but LOD1 shading warps the flat painted panels and the load-carrying piano hinge shows no fastening. Protect the panels from decimation with weighted normals, and add rivets or spot-weld dimples to both hinge leaves.

### Structural Review

- **fastening**: FAIL - hinge leaves have no visible rivets or welds; latches, hasp and handle saddles are riveted or pinned
- **load_path**: PASS - handle to pins to saddles to lid, then latches and hinge to tub and rib feet; the rear of this path relies on the unfastened hinge (F02)
- **stability**: PASS - 0.082 m stability margin, COM centred over the rib feet
- **material_grain_direction**: N/A - sheet steel, chrome and rubber

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Tub (hollow sheet-steel body) | PASS |
| P02 | Hip-roof lid | PASS |
| P03 | Lid rolled edge | PASS |
| P04 | Corner rib feet | PASS |
| P05 | Piano hinge | FAIL |
| P06 | Left and right draw latches (plates, pivot, bail, rivets) | PASS |
| P07 | Padlock hasp (strap, knuckle, staple, rivets) | PASS |
| P08 | Handle tube and grip | PASS |
| P09 | Handle saddles, pins and rivets | PASS |
| P10 | LOD1 mesh | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | lid <-> tub | overlap seating | PASS | Sections show the lid skirt overlapping the tub rim, with real sheet thickness and a hollow interior. |
| J02 | piano_hinge leaves <-> lid / tub | fastener | FAIL | No rivets, screws or weld marks on either leaf (F02). |
| J03 | draw latch base <-> tub | fastener | PASS | Two rivets per base plate (Macro 1). |
| J04 | latch hook plate <-> lid | fastener | PASS | Riveted plate with a folded lip that captures the bail's top bar. |
| J05 | latch bail <-> hook lip / pivot barrel | captured wire | PASS | Both wire legs were traced from the hook lip into the pivot barrel; no free ends. |
| J06 | hasp strap <-> staple | slot | PASS | The staple projects through a real slot in the strap (Macro 2). |
| J07 | handle_tube <-> handle_saddles | pin | PASS | Both tube ends are pinned between the saddle ears (Macro 3 and section). |
| J08 | handle_saddles <-> lid crest | fastener | PASS | Base plates are riveted to the lid. |
| J09 | corner rib feet <-> ground | grounding | PASS | LOD0 min z = 0.0; the box stands on four ribs. |

### Findings

- **F01 [S2]** — `LOD1 re-import (06 middle panel) - lid front slope and tub front panel`
  - *Observed*: LOD1 shows a broad glossy streak on the lid and strong dark-to-light gradients across the flat lid and front panels. FBX and GLB render the same faces as an even red. LOD1 min z also rises to 0.34 mm.
  - *Impact*: Flat sheet steel looks warped or dented and the body colour visibly pops at the LOD switch, so LOD1 does not match the authored shape and material.
  - *Fix*: Keep the large flat tub and lid faces out of decimation (they are already only a few large triangles) and reduce only latches, hinge knuckles, rivets and ribs. After decimation re-apply face-area weighted normals with sharp edges kept, export custom normals, and check that the rib feet still reach z=0. LOD1 panel shading must match LOD0 in the compare image.
- **F02 [S2]** — `piano_hinge leaves - 02 Back view and 04 Macro 4`
  - *Observed*: Both hinge leaves are plain bare strips with no rivets, screws or spot-weld marks, although the latches, hasp and handle saddles are all visibly riveted.
  - *Impact*: The carry handle sits on the lid, so lifting the box hangs the loaded tub from the front latches and this hinge. With no fastening, the hinge reads as a strip glued onto the painted back.
  - *Fix*: Add rivets or spot-weld dimples at roughly 60-70 mm pitch along both leaves. Only 56 tris are free (4944/5000), so either bake shallow dimples into the normal and roughness maps or pay for low-poly rivet domes by trimming knuckle segments.
- **F03 [S3]** — `Hasp strap tip (04 Macro 2) and corner rib top (04 Macro 4)`
  - *Observed*: The rounded strap tip and rib top are cut into a handful of straight segments.
  - *Impact*: Small hardware curves look polygonal, but only at very close range.
  - *Fix*: Use about 10-12 segments on the strap tip and a smoother round-over on the rib top if budget allows.
- **F04 [S3]** — `Lid rolled edge at the hinge end - 04 Macro 4`
  - *Observed*: The lid's rolled bead runs straight into the end of the hinge barrel.
  - *Impact*: Minor intersection that looks slightly unresolved.
  - *Fix*: Stop the bead just short of the hinge with a small relief notch.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=3`
- **Blind Identification**: Red-painted steel hip-roof toolbox with a tubular carry handle and black grip, two chrome draw latches and a centre padlock hasp. Purpose: storing and carrying hand tools.
- **Summary**: Accepted: both prior S2 findings are resolved, with LOD1 panels now shading the same even red as the FBX and GLB, and rivets fastening both hinge leaves to the lid and tub. No S0-S2 defects were found in the rest of the model; three optional S3 notes cover LOD1 savings, close-range facets and section framing.

### Structural Review

- **fastening**: PASS - both hinge leaves are now riveted; latches, hasp and handle saddles are riveted and the handle is pinned
- **load_path**: PASS - handle to pins to saddles to lid, then through the front latches and the riveted rear hinge to the tub; rib feet carry the box on the ground
- **stability**: PASS - 0.083 m stability margin, COM centred at x=0.000, y=0.003 m
- **material_grain_direction**: N/A - sheet steel, plated hardware and rubber

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Tub (hollow sheet-steel body) | PASS |
| P02 | Hip-roof lid | PASS |
| P03 | Lid rolled edge | PASS |
| P04 | Corner rib feet | PASS |
| P05 | Piano hinge (leaves, knuckles, pin, leaf rivets) | PASS |
| P06 | Left and right draw latches (plates, pivot, bail, rivets) | PASS |
| P07 | Padlock hasp (strap, knuckle, staple, rivets) | PASS |
| P08 | Handle tube and grip | PASS |
| P09 | Handle saddles, pins and rivets | PASS |
| P10 | LOD1 mesh | PASS |
| P11 | Pressed end caps on tub and lid | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | lid <-> tub | overlap seating | PASS | The lid skirt reaches down to z=0.103 and the tub rim rises to z=0.112, a 9 mm overlap. Sections show real sheet thickness and a hollow interior. |
| J02 | piano_hinge leaves <-> lid / tub | fastener | PASS | Prior F02 resolved: rivet heads now sit on both leaves, roughly 65-70 mm apart (Macro 4). |
| J03 | draw latch base <-> tub | fastener | PASS | Two rivets on the base plate (Macro 1). |
| J04 | latch hook plate <-> lid | fastener | PASS | Two rivets, with a folded lip that captures the bail. The dark patch beside the lip reads as the lip's reflection in the chrome, not a painted hole; it disappears in the front view. |
| J05 | latch bail <-> hook lip / pivot barrel | captured wire | PASS | Both wire legs were traced from under the hook lip into the pivot barrel, clear of the rolled edge; no free ends. |
| J06 | hasp strap <-> staple | slot | PASS | The staple loop passes through a real slot in the strap (Macro 2). |
| J07 | handle_tube <-> handle_saddles | pin | PASS | The tube end sits between two saddle ears and is held by a headed pin (Macro 3); the section shows both ends seated the same way. |
| J08 | handle_saddles <-> lid crest | fastener | PASS | Base plates are riveted fore and aft and seated 0.4 mm into the crest (saddle min z=0.1646, lid top z=0.165). |
| J09 | corner rib feet <-> ground | grounding | PASS | Min z is 0.0 in both LOD0 and LOD1. The ribs carry the box and the tub end caps clear the floor by 5.5 mm. |
| J10 | handle_grip <-> handle_tube | sleeve | PASS | The tube enters the grip end cleanly, with no gap or offset (Macro 3). |
| J11 | lid_rolled_edge end <-> hinge pin end | clearance | PASS | Prior F04 addressed: the bead now stops just outside the hinge pin instead of running into the barrel (Macro 4). |

### Findings

- **F01 [S3]** — `LOD1 mesh - 06 middle panel and metrics.json`
  - *Observed*: LOD1 re-imports at 4254 tris against 4992 in LOD0, a 15% reduction. Panel shading, openings and feet all match LOD0.
  - *Impact*: The LOD switch is visually safe but saves little rendering cost.
  - *Fix*: If a lighter LOD1 is wanted, simplify the rivets, hinge knuckles and latch wires further, and keep the lid and tub panels out of decimation as they are now.
- **F02 [S3]** — `Grip end and saddle rivet (04 Macro 3), latch lever tip (04 Macro 1)`
  - *Observed*: The grip's end chamfer, the saddle rivet head and the lever tip are cut into a few straight segments.
  - *Impact*: Noticeable only at very close range.
  - *Fix*: The budget is full (4992 of 5000 tris), so add segments here only if they can be moved from less visible parts.
- **F03 [S3]** — `05_cross_section.png left panel - lid skirt and tub rim`
  - *Observed*: The toolbox fills just over a quarter of the frame width, so the overlap is only a few pixels wide and the point where the lid bears on the tub cannot be seen.
  - *Impact*: Overlap and wall thickness are confirmed, but a vertical stop for the lid is not. The area is hidden when the lid is closed, and the hinge and latches hold the lid in place.
  - *Fix*: Add a close section crop at the front rim in the next evidence run. If it shows no stop, add a small inner ledge where the lid meets the tub rim.
