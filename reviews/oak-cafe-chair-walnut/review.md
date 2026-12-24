# Independent Adversarial 3D Review — `oak-cafe-chair-walnut`

- **Final Verdict**: **PASS** (Round 3)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=2`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=2`
- **Blind Identification**: Dark-stained wooden cafe/dining chair: three-rail ladder back fixed to the rear posts with brass screws, padded tan leather seat with contrast stitching, tapered legs and an H-stretcher. Purpose: indoor seating at a table.
- **Summary**: Rejected: joinery, load path, grounding and exports are sound, but the seat stitching bakes mostly near-black with random cream stitches, and the crest and slat ends are visibly faceted up close. Both fixes fit inside the 8000-tri budget if the buried screw shanks are removed.

### Structural Review

- **fastening**: PASS - mortise-and-tenon aprons and stretchers, slotted brass screws on crest and slats
- **load_path**: PASS - cushion to cleats to aprons to tenoned legs to glides on the floor
- **stability**: PASS - 0.215 m stability margin, COM centred
- **material_grain_direction**: PASS - grain follows the length of legs, aprons and slats; figure is coarse up close (F03)

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Front legs (x2) | PASS |
| P02 | Rear saber posts (x2) | PASS |
| P03 | Front, side and rear aprons | PASS |
| P04 | Side stretchers | PASS |
| P05 | Cross stretcher | PASS |
| P06 | Crest rail | FAIL |
| P07 | Middle and lower back slats | FAIL |
| P08 | Slotted brass screws (x8) | PASS |
| P09 | Leather seat cushion and welt piping | PASS |
| P10 | Saddle stitching | FAIL |
| P11 | Seat cleats, corner blocks and dust cover | PASS |
| P12 | Floor glides (x4) | PASS |
| P13 | LOD1 mesh | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | front_apron <-> front_leg | mortise | PASS | Section shows tenon pockets inside both legs; the apron reaches x=+/-0.210 m inside legs that start at 0.190 m. |
| J02 | side_apron <-> front_leg / rear_post | mortise | PASS | Apron ends are seated inside both members; no gap in the close-ups. |
| J03 | side_stretcher <-> front_leg | mortise | PASS | Through-tenon end is visible on the front leg faces in the wireframe view. |
| J04 | side_stretcher <-> rear_post | mortise | PASS | Stretcher end at y=0.209 m is seated inside the saber post. |
| J05 | cross_stretcher <-> side_stretcher | mortise | PASS | Macro 3 shows the through-tenon end slightly proud of the outer face. |
| J06 | crest/slats <-> rear_post | fastener | PASS | Slotted brass screws (about 24 mm long) pass from the slat face into the posts. |
| J07 | seat_cushion <-> seat_cleats | seating | PASS | Cushion base at z=0.4105 m sits on cleat tops at 0.411 m inside the apron rim. |
| J08 | floor_glides <-> legs / ground | grounding | PASS | Glides are recessed 3 mm into the leg ends and touch z=0. |

### Findings

- **F01 [S2]** — `Seat perimeter saddle stitching (saddle_stitches) - 04 Macro 1, also 01 hero front edge`
  - *Observed*: Along one continuous seam most stitches render as near-black pointed slits and only about a quarter are cream. The hero front edge shows the same random dark/pale alternation.
  - *Impact*: One thread cannot change colour from stitch to stitch. It reads as a failed texture bake or punched holes on the surface players look straight down at, so the leatherwork fails close-up inspection.
  - *Fix*: Give every stitch enough texels: stack all stitch UVs on one shared island of at least 16x8 px, or pack them so each stitch is 4+ px wide. Use one uniform cream waxed-thread albedo with matte roughness, re-bake with 8+ px margin, and round the stitch ends so they read as thread rather than spikes. Confirm in Macro 1 that every stitch is the same colour.
- **F02 [S2]** — `End corners of crest rail and back slats (crest, slat_mid, slat_low) - 04 Macro 2`
  - *Observed*: The quarter-round end corners are built from about 3-4 straight segments. The polygon kinks are plainly visible on the lower-right crest corner and on the slat end below it.
  - *Impact*: These rounded ends form the chair's most prominent upper silhouette at close viewing height, and visible facets there are disqualifying.
  - *Fix*: Raise the end-corner segmentation to 8+ segments per quarter turn on crest, slat_mid and slat_low and keep the edge round-over. Only about 300 tris are free (7698/8000), so recover budget by deleting the shank geometry of the 8 brass screws (182 tris each) that is buried in wood.
- **F03 [S3]** — `Legs, aprons and stretchers - 04 Macros 1, 3 and 4`
  - *Observed*: Wood figure is made of broad, blurry ridges with stair-stepped edges. The front apron looks slightly ribbed instead of showing fine walnut pores.
  - *Impact*: The parts still read as wood at normal distance, but close-ups look coarse and low-resolution.
  - *Fix*: Increase wood texel density (2048 atlas or UV area reclaimed from hidden faces), add fine sub-millimetre pore streaks and lower the grain normal strength.
- **F04 [S3]** — `LOD1 export - metrics.json`
  - *Observed*: Authored LOD1 count is 3990 tris but the re-imported file has 3923, so 67 triangles are dropped on import.
  - *Impact*: Probably degenerate or duplicate faces in the LOD1 mesh. No visible damage in the compare image.
  - *Fix*: Dissolve degenerate faces and merge by distance on LOD1 before export so the authored and re-imported counts match.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=2`
- **Blind Identification**: A dark wooden cafe or dining chair with three curved back slats fixed by brass screws, a padded tan leather seat with cream stitching, tapered legs and an H-shaped stretcher. Purpose: seating at a table.
- **Summary**: Both round 1 blockers are fixed: every visible stitch is now an even cream, and the crest and slat ends are smoothly rounded. It is rejected on one S2 finding: all eight brass screws are missing from LOD1, so it no longer matches the full-detail model.

### Structural Review

- **fastening**: PASS - Mortise-and-tenon aprons and stretchers, with slotted brass screws on the crest and slats in the full-detail model.
- **load_path**: PASS - Cushion to cleats to aprons to tenoned legs to glides on the floor.
- **stability**: PASS - Stability margin is 0.215 m, with the centre of mass near the centre of the seat.
- **material_grain_direction**: PASS - The grain follows the length of the legs, aprons, stretchers and slats. It is coarse up close (F02).

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Front legs (x2) | PASS |
| P02 | Rear saber posts (x2) | PASS |
| P03 | Front, side and rear aprons | PASS |
| P04 | Side stretchers | PASS |
| P05 | Cross stretcher | PASS |
| P06 | Crest rail | PASS |
| P07 | Middle and lower back slats | PASS |
| P08 | Slotted brass screws (x8) in the full-detail model | PASS |
| P09 | Leather seat cushion and welt piping | PASS |
| P10 | Saddle stitching | PASS |
| P11 | Seat cleats, corner blocks and dust cover | PASS |
| P12 | Floor glides (x4) | PASS |
| P13 | LOD1 mesh | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | front_apron <-> front_leg | mortise | PASS | The section shows the tenons inside both legs. The apron reaches x=+/-0.210 m, 20 mm past the inner limit of the legs at 0.190 m. |
| J02 | side_apron <-> front_leg / rear_post | mortise | PASS | The apron ends sit inside both members, and no gap is visible in the views. |
| J03 | side_stretcher <-> front_leg | mortise | PASS | The through-tenon end is visible on the front face of the leg. |
| J04 | side_stretcher <-> rear_post | mortise | PASS | The stretcher ends at y=0.209 m, inside the rear post. |
| J05 | cross_stretcher <-> side_stretcher | mortise | PASS | Macro 3 shows the through-tenon end slightly proud of the outer face. |
| J06 | crest/slats <-> rear_post | fastener | PASS | In the full-detail model, slotted screw heads sit in the slat faces in line with the posts. Only about 5 mm of each screw is modelled, because round 1 advised removing the hidden shanks. LOD1 is covered by F01. |
| J07 | seat_cushion <-> seat_cleats | seating | PASS | The cushion base at z=0.4105 m rests on the cleat tops at 0.411 m, inside the apron rim. |
| J08 | floor_glides <-> legs / ground | grounding | PASS | The glides are recessed 3 mm into the leg ends and touch z=0. |

### Findings

- **F01 [S2]** — `Crest rail and both back slats in the LOD1 panel, 06_export_reimport_compare.png`
  - *Observed*: The FBX and GLB panels show eight brass screw heads on the crest rail and slats. The LOD1 panel uses the same camera and shows none: the rail and slat ends are plain wood.
  - *Impact*: LOD1 must match the authored parts and materials, and here all the brass is gone. The screws will visibly vanish when the LOD switches, leaving the backrest with no visible fastening. All the wooden members are still present, so this is graded S2, not S1.
  - *Fix*: Keep all eight screw heads in LOD1 as simple closed domed discs with 8 to 10 sides, using the existing brass UVs and leaving out the slot geometry. This adds only a few hundred triangles to LOD1. Make sure the step that builds LOD1 no longer drops them, then confirm that all eight are visible in the LOD1 panel in the same positions.
- **F02 [S3]** — `Legs, aprons, stretchers and back in 04_closeup_joints.png Macro 1 to 4, and the back view in 02_multiview_sheet.png`
  - *Observed*: The grain is still made of broad, soft ridges with stair-stepped edges, and the front apron looks ribbed (round 1 F03). In the back view, the side aprons and side stretchers show pale speckled patches where they are seen at a shallow angle.
  - *Impact*: The parts read as wood at normal distance, but the surface looks coarse up close and may shimmer as the viewer moves.
  - *Fix*: Optional: lower the strength of the grain in the normal map, smooth the stair-stepped edges and add fine walnut pore streaks.
- **F03 [S3]** — `Seat welt to the right of the front corner, 04_closeup_joints.png Macro 1`
  - *Observed*: A thin dark line runs along the outer side of the welt. It looks like a UV seam.
  - *Impact*: A small mark on otherwise clean leather piping, visible only up close.
  - *Fix*: Optional: move the welt's UV seam to its hidden lower side, or increase the bake margin there.

## Round 3 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=2`
- **Blind Identification**: A dark wooden cafe or dining chair with three curved back slats held by brass screws, a padded tan leather seat with cream stitching, tapered legs and an H-shaped stretcher. Purpose: seating at a table.
- **Summary**: The only round 2 blocker is fixed: all eight brass screws now appear in LOD1, in the same positions as in the full-detail model. The evidence images and metrics show no S0, S1 or S2 problem, so the chair passes with two optional S3 notes.

### Structural Review

- **fastening**: PASS - Mortise-and-tenon aprons and stretchers, with slotted brass screws on the crest and slats. The screws are now present in LOD1 as well.
- **load_path**: PASS - Cushion to cleats to aprons to tenoned legs to glides on the floor.
- **stability**: PASS - Stability margin is 0.215 m, with the centre of mass near the centre of the seat.
- **material_grain_direction**: PASS - The grain follows the length of the legs, aprons, stretchers and slats. It is coarse up close (F01).

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Front legs (x2) | PASS |
| P02 | Rear saber posts (x2) | PASS |
| P03 | Front, side and rear aprons | PASS |
| P04 | Side stretchers | PASS |
| P05 | Cross stretcher | PASS |
| P06 | Crest rail | PASS |
| P07 | Middle and lower back slats | PASS |
| P08 | Slotted brass screws (x8) | PASS |
| P09 | Leather seat cushion and welt piping | PASS |
| P10 | Saddle stitching | PASS |
| P11 | Seat cleats, corner blocks and dust cover | PASS |
| P12 | Floor glides (x4) | PASS |
| P13 | LOD1 mesh, including all eight screw heads | PASS |
| P14 | FBX and GLB re-imports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | front_apron <-> front_leg | mortise | PASS | The section shows the tenons inside both legs. The apron ends at x=+/-0.210 m, 20 mm past the legs' inner limit of 0.190 m. |
| J02 | side_apron <-> front_leg / rear_post | mortise | PASS | By the part bounds, the apron ends sit about 13 mm inside the front leg and 17 mm inside the rear post. No gap is visible in the views. |
| J03 | rear_apron <-> rear_post | mortise | PASS | The apron ends at x=+/-0.184 m, 20 mm past the posts' inner limit of 0.164 m. |
| J04 | side_stretcher <-> front_leg | mortise | PASS | The through-tenon end is visible on the front face of the leg in the hero view. |
| J05 | side_stretcher <-> rear_post | mortise | PASS | The stretcher ends at y=0.209 m, inside the rear post. |
| J06 | cross_stretcher <-> side_stretcher | mortise | PASS | Macro 3 shows the through-tenon end standing slightly proud of the outer face. |
| J07 | crest/slats <-> rear_post | fastener | PASS | Eight slotted brass screw heads sit in the slat faces in line with the posts. All eight now also appear in the LOD1 panel, in the same positions as in the FBX and GLB panels, so round 2 F01 is fixed. Only the heads are modelled; the hidden shanks were left out on round 1 advice. |
| J08 | seat_cushion <-> seat_cleats | seating | PASS | The cushion base at z=0.4105 m rests on the cleat tops at 0.411 m, inside the apron rim. |
| J09 | floor_glides <-> legs / ground | grounding | PASS | The glides are recessed 3 mm into the leg ends and touch z=0. |

### Findings

- **F01 [S3]** — `Wooden parts in 04_closeup_joints.png Macro 1 to 4, and the Back and Top panels of 02_multiview_sheet.png`
  - *Observed*: The grain is unchanged from round 2 (F02): broad, soft ridges with stair-stepped edges. Pale speckled patches also remain where wood is seen at a shallow angle: on the side aprons and side stretchers in the Back view, and on the front legs in the Top view.
  - *Impact*: The parts still read clearly as wood, but the surface looks coarse up close and may shimmer as the viewer moves.
  - *Fix*: Optional: lower the strength of the grain in the normal map, smooth the stair-stepped edges and add fine walnut pore streaks.
- **F02 [S3]** — `Seat welt to the right of the front corner, 04_closeup_joints.png Macro 1`
  - *Observed*: The thin dark line along the outer side of the welt is still there (round 2 F03). It looks like a UV seam.
  - *Impact*: A small mark on otherwise clean leather piping, visible only up close.
  - *Fix*: Optional: move the welt's UV seam to its hidden lower side, or increase the bake margin there.
