# Independent Adversarial 3D Review — `steel-toolbox-olive`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=3`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=2`
- **Blind Identification**: A hip-roof steel toolbox in olive paint, with a black-gripped carrying handle, two brass draw latches and a center padlock hasp. Its purpose, carrying and locking away hand tools, was clear before reading any metadata.
- **Summary**: REJECT on one S2: the paint scuffs are evenly spread, parallel streaks that look procedural and do not follow real contact points. Construction, hardware, normals and exports all passed, so the required fix is to the texture and needs no geometry change.

### Structural Review

- **fastening**: PASS - Hinge, latches, hasp and saddles are all riveted, and the handle is pinned.
- **load_path**: PASS - Lifting load goes from the handle through pins, saddles and rivets into the lid, then through the hinge, latches and hasp into the tub.
- **stability**: PASS - The center of mass is 83 mm high and stays well inside the skids, with a 0.083 m margin in metrics.json.
- **material_grain_direction**: N/A - No wood parts.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Tub body and folded end pans | PASS |
| P02 | Hip-roof lid and lid end pans | PASS |
| P03 | Rolled lid edge | PASS |
| P04 | Skids under the tub (corner_ribs) | PASS |
| P05 | Piano hinge | PASS |
| P06 | Draw latches (2): strike plate, bail, lever, base plate | PASS |
| P07 | Padlock hasp: strap, knuckle, slot, staple | PASS |
| P08 | Rivets | PASS |
| P09 | Handle tube and pins | PASS |
| P10 | Handle grip | PASS |
| P11 | Handle saddles (2) | PASS |
| P12 | Olive paint finish and weathering | FAIL |
| P13 | Diagnostics: UV0 checker without severe stretch, no red faces in the normals view | PASS |
| P14 | Exports: FBX 4992, LOD1 4254, GLB 4992 triangles, matching size and hardware intact in LOD1 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Skids <-> Floor | grounding | PASS | Both skids touch z = 0 and lift the tub 5.5 mm off the floor. |
| J02 | Tub sheet <-> Tub end pans | folded seam | PASS | The end-pan flanges overlap the tub sheet by about 11 mm. |
| J03 | Lid sheet <-> Lid end pans | folded seam | PASS | The end-pan flanges overlap the lid sheet by about 14 mm. |
| J04 | Lid skirt <-> Tub rim | overlap | PASS | The skirt covers the rim by 9 mm. The sections show thin sheet walls and an open interior. |
| J05 | Lid <-> Tub through the piano hinge | fastener | PASS | Both leaves are riveted and the knuckles interleave around a visible pin. The hinge is set 0.5 mm into the tub wall. |
| J06 | Latch bail <-> Strike hook and lever pivot | draw latch | PASS | The wire bail hooks under the strike plate at the top and ends on the pivot barrel at the bottom, so neither end is loose. |
| J07 | Hasp strap <-> Staple | slot and staple | PASS | The staple comes out through a real slot in the strap. |
| J08 | Handle tube <-> Saddles | pinned | PASS | Each tube end hangs on a pin between two saddle ears. |
| J09 | Saddles <-> Lid crest | fastener | PASS | Each saddle plate is set 0.4 mm into the crest and held by two rivets. |
| J10 | Grip <-> Handle tube | sleeve | PASS | The grip covers 120 mm of the straight run with no gap at its ends. |

### Findings

- **F01 [S2]** — `Tub front and back, lid slopes and crest (01_hero_blind; 02 Front, Back and Top; 04 Macro 1, 2 and 4)`
  - *Observed*: The paint scuffs are short streaks that all run parallel to the long side of the box, with similar length and nearly even density on every long panel. They also cover sheltered areas around the latches and below the hinge. The end panels show fine speckle instead of streaks. Scuffs do not build up at corners, skids or latch swing areas.
  - *Impact*: It looks like one stretched noise pattern applied to the whole box, not wear from use. This is uniform mechanical weathering, and it is visible at hero distance.
  - *Fix*: Remove the all-over streak layer or fade it to a trace. Add scuffs only where contact happens: lower panel edges, box corners, skids, under the latch levers and hasp strap, around the handle saddles, and on the end panels. Vary direction, length and density, and leave most of each panel center clean.
- **F02 [S3]** — `Rolled lid edge and folded lid ends (02 Front and Top; 04 Macro 1, 2 and 4)`
  - *Observed*: Bare-metal wear appears as soft white dashes, fairly evenly spaced along the lid ends. The blurred edges look like smears, not chipped paint.
  - *Impact*: The placement makes sense for real wear, so this is polish, but it adds to the procedural look described in F01.
  - *Fix*: Sharpen the wear mask, vary the length and gaps, and darken the exposed metal so it reads as steel.
- **F03 [S3]** — `Grip ends and rivet heads (04 Macro 2 and 3)`
  - *Observed*: The 12-sided grip shows corners at its end rim, and the brass-plate and saddle rivet heads are 8-sided.
  - *Impact*: These are small parts and the corners show only at close range.
  - *Fix*: Raise the grip to 16 or 18 segments. Only 8 triangles are free, so recover the rest from the hidden inner faces of the end pans.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=3`
- **Blind Identification**: A hip-roof steel toolbox in olive paint, with a black-gripped carrying handle, two brass draw latches and a center padlock hasp. Its purpose, carrying and locking away hand tools, was clear from the hero image before opening any metadata.
- **Summary**: PASS with no S0, S1 or S2 findings: the round 1 scuff problem is fixed, with clean panel centers and wear in varied directions gathered at the lower edges, corners, latches and handle saddles. Construction, normals, UVs and all three exports show no regressions, and the three S3 notes are optional polish.

### Structural Review

- **fastening**: PASS - Hinge, latches, hasp and saddles are all riveted, and the handle is pinned.
- **load_path**: PASS - Lifting load goes from the handle through pins, saddles and rivets into the lid, then through the hinge, latches and hasp into the tub.
- **stability**: PASS - The center of mass is 83 mm high and stays well inside the skids, with a 0.083 m margin in metrics.json.
- **material_grain_direction**: N/A - No wood parts.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Tub body and folded end pans | PASS |
| P02 | Hip-roof lid and lid end pans | PASS |
| P03 | Rolled lid edge | PASS |
| P04 | Skids under the tub (corner_ribs) | PASS |
| P05 | Piano hinge | PASS |
| P06 | Draw latches (2): strike plate, bail, lever, base plate | PASS |
| P07 | Padlock hasp: strap, knuckle, slot, staple | PASS |
| P08 | Rivets | PASS |
| P09 | Handle tube and pins | PASS |
| P10 | Handle grip | PASS |
| P11 | Handle saddles (2) | PASS |
| P12 | Olive paint finish and weathering (round 1 S2, now resolved) | PASS |
| P13 | Diagnostics: UV0 checker without severe stretch, no red faces in the normals view | PASS |
| P14 | Exports: FBX 4992, LOD1 4254, GLB 4992 triangles, matching size and hardware intact in LOD1 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Skids <-> Floor | grounding | PASS | Both skids touch z = 0 and lift the tub 5.5 mm off the floor. Macro 4 shows the rear rib meeting the ground. |
| J02 | Tub sheet <-> Tub end pans | folded seam | PASS | The end-pan flanges overlap the tub sheet by about 11 mm. |
| J03 | Lid sheet <-> Lid end pans | folded seam | PASS | The end-pan flanges overlap the lid sheet by about 14 mm. |
| J04 | Lid skirt <-> Tub rim | overlap | PASS | The skirt covers the rim by 9 mm. Both sections show thin sheet walls and an open interior. |
| J05 | Lid <-> Tub through the piano hinge | fastener | PASS | Both leaves are riveted, and the knuckles interleave around a pin that is visible at the end. The hinge is set 0.5 mm into the tub wall. |
| J06 | Latch bail <-> Strike hook and lever pivot | draw latch | PASS | The wire bail hooks under the strike plate at the top and ends on the pivot barrel at the bottom, so neither end is loose. |
| J07 | Hasp strap <-> Staple | slot and staple | PASS | The staple comes out through a real slot in the strap. |
| J08 | Handle tube <-> Saddles | pinned | PASS | Each tube end hangs on a pin between two saddle ears. |
| J09 | Saddles <-> Lid crest | fastener | PASS | Each saddle plate is set 0.4 mm into the crest and held by two rivets. |
| J10 | Grip <-> Handle tube | sleeve | PASS | The grip covers 120 mm of the straight run, with no gap at the end shown in Macro 3. |

### Findings

- **F01 [S3]** — `Rolled lid edge (01_hero_blind; 02 Front; 04 Macro 1 and 2)`
  - *Observed*: Partly improved since round 1 (F02). The paint chips now have crisp edges with uneven lengths and gaps, but they are still near-white, and their outlines look stepped at macro distance.
  - *Impact*: The placement makes sense for real wear, so this is polish. Up close, the marks read slightly as white paint instead of bare steel.
  - *Fix*: Darken the exposed metal toward mid-gray steel and smooth the stepped outline of the chip mask.
- **F02 [S3]** — `Grip ends and rivet heads (04 Macro 2 and 3)`
  - *Observed*: Unchanged since round 1 (F03). The grip is still 12-sided (48 vertices in metrics.json) and shows corners at its end rim. The brass-plate and saddle rivet heads are 8-sided.
  - *Impact*: These are small parts and the corners show only at close range.
  - *Fix*: Raise the grip to 16 or 18 segments, which adds about 32 or 48 triangles. Only 8 are free under the 5000 cap, so recover the rest from low-visibility geometry such as the inner side of the end pans, keeping the mesh closed.
- **F03 [S3]** — `LOD1 export (06 Re-import LOD1; metrics.json)`
  - *Observed*: LOD1 has 4254 triangles against 4992 in the full model, a reduction of about 15%.
  - *Impact*: LOD1 keeps the shape, openings and supports, but it saves little rendering cost at a distance.
  - *Fix*: Simplify or drop the latch, hasp and hinge rivets (624 triangles in the full model) in LOD1, and keep the latches, hasp, hinge, handle and skids.
