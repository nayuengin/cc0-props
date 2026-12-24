# Independent Adversarial 3D Review — `oak-cutting-board-knife`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=4`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=3`, `S3=2`
- **Blind Identification**: Thick end-grain butcher-block chopping board with a perimeter juice groove and a routed finger grip in the short side, with a wooden-handled, three-rivet kitchen knife (santoku or chef type) lying on top. Purpose: food preparation. Recognised immediately.
- **Summary**: The structure is sound: feet, tang, bolster, rivets, groove and finger recesses are real, seated geometry, and the FBX, LOD1 and GLB re-imports match. It is rejected on three S2 finish defects: oak that looks corrugated, a blade with no visible grind, and low-resolution staircase grain on the walnut handle.

### Structural Review

- **fastening**: PASS - full tang, three through-rivets, an overlapping bolster and feet seated 3 mm into the board.
- **load_path**: PASS - the knife rests on its tip and handle, and the solid slab carries the load to four feet.
- **stability**: PASS - centre of mass at z = 23 mm near the centre, with a 103 mm stability margin.
- **material_grain_direction**: PASS - ring figure on top and vertical fibre lines on the sides are consistent with end-grain blocks; the exaggerated relief is covered in F01.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Board (end-grain slab, juice groove, finger recesses) | FAIL |
| P02 | Foot_1 to Foot_4 (rubber feet) | PASS |
| P03 | BladeAndTang | FAIL |
| P04 | Bolster | PASS |
| P05 | Handle (walnut scales) | FAIL |
| P06 | Rivet_1 to Rivet_3 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Feet <-> Floor | grounding | PASS | All four feet start at z = 0.0 mm. |
| J02 | Feet <-> Board underside | recessed seat | PASS | Feet reach z = 6 mm and the board starts at z = 3 mm, so each foot is seated 3 mm deep. |
| J03 | Handle <-> Board top | resting contact | PASS | Handle minimum z is 37.8 mm against a board top of 38.0 mm: 0.2 mm contact overlap, no floating. |
| J04 | Blade tip <-> Board top | resting contact | PASS | Blade minimum z is 37.8 mm, and macro 4 shows a contact shadow directly under the tip. |
| J05 | Tang <-> Handle scales | full-tang sandwich | PASS | The tang runs the full handle length (x max 140.1 mm against 139.9 mm) and is visible at the butt. |
| J06 | Rivets <-> Handle and tang | fastener | PASS | The rivets are 15-17 mm long and pass through the whole handle thickness. |
| J07 | Bolster <-> Blade and handle | socketed transition | PASS | The bolster overlaps the handle by about 10 mm with no gap in macro 1. |

### Findings

- **F01 [S2]** — `Board top, rim and sides (01 hero, 04 macros 2, 3 and 4)`
  - *Observed*: The growth rings are embossed as evenly spaced rounded ridges, roughly 4-5 mm apart (estimated from the scaled +X view and macro 3). In macro 3 the side wall is a row of vertical flutes that scallop over the top edge. In macros 2 and 4 the ridges zig-zag through the juice groove.
  - *Impact*: A sanded chopping board has to read as flat. This one reads as corrugated or reeded softwood, so the oak is not believable at close range and the cutting surface looks unusable.
  - *Fix*: Cut the ring contribution to the normal map by 80-90 % so that the rings live in albedo and roughness. Narrow the ring pitch to an irregular 1.5-3 mm, and add sub-millimetre open pores and pale medullary rays. Keep visible relief only at the hairline block joints and the edge rounds.
- **F02 [S2]** — `BladeAndTang, upward face and cutting edge (01 hero, 02 top, 03 clay, 04 macros 1 and 4)`
  - *Observed*: The blade face is a single uniform grey plane with blotchy noise. No primary bevel, edge bevel or bright edge line is visible in any view. In untextured clay the blade almost disappears into the board except for its spine shadow.
  - *Impact*: Half of this prop's subject reads as a sheet-metal cut-out, which is not enough detail for a knife that will be inspected at hand distance.
  - *Fix*: Model a real wedge section, about 2 mm at the spine and about 0.3 mm at the edge, with a grind line 8-12 mm above the edge and a 0.8-1 mm secondary bevel, both held by split normals. Replace the blotchy noise with a fine directional satin finish at roughness 0.2-0.3. Only 32 triangles are free under the 2000 cap, so recover the extra from the four feet (240 triangles in total).
- **F03 [S2]** — `Walnut handle scales (04 macro 1) and the board side next to the groove corner (04 macro 2)`
  - *Observed*: The borders between dark and light grain step like a staircase, and the handle figure is made of broad blocky patches instead of fine streaks.
  - *Impact*: Texel density is too low on the part the user holds. At close range the wood looks like an enlarged low-resolution decal.
  - *Fix*: Give the knife UV islands at least 2-3 times their current texel density and take the space from the board underside. Soften the colour-ramp transitions, use fine walnut streaks that run along the handle axis, then re-bake and re-shoot macro 1.
- **F04 [S3]** — `Rivet_1 to Rivet_3 (04 macro 1)`
  - *Observed*: The rivets are real through-pins, but their flush faces show as flat pale-cream discs with no rim, crown or metallic highlight.
  - *Impact*: They read as stickers at close range although the geometry is correct.
  - *Fix*: Add a 0.2-0.3 mm crown or chamfer ring, and use a darker, more saturated brass at roughness of about 0.25.
- **F05 [S3]** — `Juice groove, +X run (02 top) and outer groove lip (04 macros 2 and 4)`
  - *Observed*: A dark line about 100 mm long follows the +X groove from the rear corner and stops abruptly near mid-length. A thin pale line follows the outer groove lip in macros 2 and 4.
  - *Impact*: Both look like bake or UV-seam artefacts and interrupt the solid-wood figure.
  - *Fix*: Move the UV seam to the groove floor, raise the bake margin to at least 8 px, and confirm that both lines are gone in the top view and macros.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=4`
- **Blind Identification**: Thick end-grain chopping board with a groove around the edge and a finger slot in the short side, with a wooden-handled, three-rivet kitchen knife lying on top. Purpose: food preparation. Recognised immediately.
- **Summary**: All three round 1 S2 findings are resolved: the oak top is flat with fine end-grain figure, the blade has a clear grind line and edge bevel, and the walnut handle shows fine streaks without stair-steps. Structure, grounding, normals, UVs and all three exports are sound, and only four optional S3 points remain.

### Structural Review

- **fastening**: PASS - Full tang, three through-rivets, an overlapping bolster and feet seated 3 mm into the board.
- **load_path**: PASS - The knife rests on its tip and handle, and the solid slab carries the load to four feet.
- **stability**: PASS - Centre of mass at z = 23 mm near the centre, with a 103 mm stability margin.
- **material_grain_direction**: PASS - Rings on the top face and vertical fibre lines on the sides match end-grain blocks, and the walnut grain runs along the handle.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Board (end-grain slab, juice groove, finger recesses) | PASS |
| P02 | Foot_1 to Foot_4 (rubber feet) | PASS |
| P03 | BladeAndTang | PASS |
| P04 | Bolster | PASS |
| P05 | Handle (walnut scales) | PASS |
| P06 | Rivet_1 to Rivet_3 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Feet <-> Floor | grounding | PASS | All four feet start at z = 0.0 mm. |
| J02 | Feet <-> Board underside | recessed seat | PASS | Feet reach z = 6 mm and the board starts at z = 3 mm, so each foot is seated 3 mm deep. |
| J03 | Handle <-> Board top | resting contact | PASS | Handle minimum z is 37.9 mm against a board top of 38.0 mm: 0.1 mm contact overlap. The butt rises slightly because the underside of the handle is curved. |
| J04 | Blade tip <-> Board top | resting contact | PASS | Blade minimum z is 37.8 mm, and Macro 4 shows the tip meeting the board. |
| J05 | Tang <-> Handle scales | full-tang sandwich | PASS | The tang runs the full handle length (x max 143.2 mm against 143.0 mm) and is visible along the side of the handle in Macro 1. |
| J06 | Rivets <-> Handle and tang | fastener | PASS | The rivets are 15.7 to 17.6 mm long, which spans the thickness of the handle. |
| J07 | Bolster <-> Blade and handle | socketed transition | PASS | The bolster overlaps the handle by about 10 mm, with no gap in Macro 1. |

### Findings

- **F01 [S3]** — `Rivet_1 to Rivet_3; 04 Macro 1, 06_export_reimport_compare`
  - *Observed*: The rivets now have a low crown and a dark rim, but their faces are a flat, saturated yellow with little metallic highlight. In all three re-import panels they look pale cream instead of yellow; at 3 to 4 px each, the panels are too small to tell a highlight from a colour shift.
  - *Impact*: They look slightly painted at close range. They still read as brass fasteners.
  - *Fix*: Use a less saturated brass with metallic 1.0 and roughness of about 0.25, and check the rivet colour once in a close-up of the re-imported file.
- **F02 [S3]** — `Juice groove; 01 hero, 02 Top view`
  - *Observed*: The groove is real geometry, but it is shallow with soft lips, so it shows only as a faint double line in the hero and top view.
  - *Impact*: The feature is easy to miss at normal distance.
  - *Fix*: Deepen the groove by about 1 mm or tighten its lip radius without adding triangles (1986 of 2000 used).
- **F03 [S3]** — `Bolster; 04 Macro 1`
  - *Observed*: The transition to the blade is made of a few flat planes that meet in a hard point at the front.
  - *Impact*: It looks folded rather than forged at very close range.
  - *Fix*: Soften the normals across the front planes or round the front point.
- **F04 [S3]** — `meta.json, name_en`
  - *Observed*: The English name says Chef Knife, while the Japanese name and both descriptions say santoku. The straight edge and dropped spine in the top view match a santoku.
  - *Impact*: The English name does not match the model or the rest of the metadata.
  - *Fix*: Rename it to Oak Cutting Board & Santoku Knife.
