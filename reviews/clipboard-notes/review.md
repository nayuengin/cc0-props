# Independent Adversarial 3D Review — `clipboard-notes`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=3`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=3`
- **Blind Identification**: Recorded before opening meta.json: a light-wood clipboard lying flat, with a sprung metal lever clip at the top end holding a small stack of printed or ruled paper. Used for carrying and writing on documents. Identified immediately, no ambiguity.
- **Summary**: REJECT: the clip mechanism, seating, grounding and exports are sound, but solid black strips on the paper edges and a board that does not read as plywood at close range are two S2 defects. Fix both, then re-shoot the hero view and Macro 4.

### Structural Review

- **fastening**: PASS - Two rivets hold the base plate, with shanks 3.6 mm deep in the board. The missing tails on the back are optional polish (F03).
- **load_path**: PASS - Lever tab to cheeks, hinge pin, lugs, base plate, rivets and board is continuous. The spring pushes the lever up behind the pivot, which closes the jaw on the paper.
- **stability**: PASS - Flat on the floor, centre of mass 5.1 mm high and near the origin, stability margin 0.114 m.
- **material_grain_direction**: FAIL - Grain on the top and underside follows the board length, but the long side edge shows blocks running across the thickness, with no plies (F02).

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | clipboard_board | FAIL |
| P02 | clipboard_base_plate | PASS |
| P03 | clipboard_clip_plate (lever, jaw lip, spring window) | PASS |
| P04 | clipboard_lug_l / clipboard_lug_r | PASS |
| P05 | clipboard_cheek_l / clipboard_cheek_r | PASS |
| P06 | clipboard_hinge_pin with clipboard_pin_head_l / clipboard_pin_head_r | PASS |
| P07 | clipboard_spring | PASS |
| P08 | clipboard_rivet_head_l / _r with clipboard_rivet_shank_l / _r | PASS |
| P09 | clipboard_sheet_0 (lower sheets) | FAIL |
| P10 | clipboard_sheet_top (printed, curled corner) | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | clipboard_board <-> floor | grounding | PASS | Board underside is at z 0.000 m and lies flat. |
| J02 | clipboard_base_plate <-> clipboard_board | seating | PASS | Plate spans z 0.0047 to 0.0062 m, so it is set 0.3 mm into the board top at 0.005 m. |
| J03 | clipboard_rivet_head/shank <-> base plate and board | fastener | PASS | Shanks reach z 0.0014 m, 3.6 mm into the 5 mm board, and heads overlap the plate by 0.2 mm. No tail on the back, see F03. |
| J04 | clipboard_lug_l/r <-> clipboard_base_plate | seating | PASS | Lug feet start at z 0.0052 m, 1.0 mm below the plate top. No gap visible in Macro 2. |
| J05 | clipboard_hinge_pin <-> lugs and cheeks | hinge | PASS | Pin spans x +/-0.0525 m through the cheeks (0.0484 to 0.0496) and lugs (0.0508 to 0.0522), and is capped by the pin heads. |
| J06 | clipboard_spring <-> hinge pin, lever and base plate | spring bearing, both ends traced | PASS | Macro 1 shows one arm running under the lever behind the pivot. The lower arm is not visible in any image; metrics place the spring's lowest point at 0.0059 m, 0.3 mm below the plate top. |
| J07 | clipboard_clip_plate jaw <-> clipboard_sheet_top | clamping contact | PASS | Jaw lowest point is 0.0066 m and the flat part of the top sheet starts at 0.0064 m. Macro 3 shows the lip resting on the paper. |
| J08 | clipboard_sheet_0 <-> clipboard_board | resting contact | PASS | Stack underside is 0.0049 m on a board top of 0.005 m. Bounding boxes also overlap the base plate front edge by 0.4 mm in Y; nothing is visible there in Macro 2. |

### Findings

- **F01 [S2]** — `clipboard_sheet_0, exposed edges of the lower sheets (04 Macro 4; also visible in 01 hero and 02 Top)`
  - *Observed*: Sheet edges alternate between cream and solid black. In Macro 4 the right edge of the second sheet, the front edge of the fourth and the right edge of the bottom sheet are black strips about one sheet thick, next to edges that are cream. The mesh is consistent with one fused shell (62 vertices, 120 triangles), so these are not shadowed air gaps between sheets.
  - *Impact*: Paper is the main subject of the prop. The strips read as ink outlines or burnt edges instead of clean stacked paper, and they are noticeable from the hero distance.
  - *Fix*: Give every edge face of the lower sheets the same cream paper colour. Make sure each thin edge island has enough texels and padding, or map all edges to one shared cream swatch. Let the real stepped geometry and its shading separate the sheets.
- **F02 [S2]** — `clipboard_board, long side edge and front corner (04 Macro 4; 01 hero right edge; 02 Left and Right)`
  - *Observed*: The long side edge carries short brown blocks running across the 5 mm thickness. No ply lines are visible, although meta.json describes birch plywood. In Macro 4 the top face is a set of soft, blurred cream bands without crisp grain, closer to wax than to wood.
  - *Impact*: The board stops reading as wood at hand-held distance, which is how a clipboard is normally seen, and the edge pattern fits neither plywood nor solid wood.
  - *Fix*: Show three to five thin ply lines running continuously around the perimeter, parallel to the faces. Raise texel density or tighten the grain on the visible margins and edges until it stays sharp in Macro 4.
- **F03 [S3]** — `clipboard_board underside (02 Underside 3/4)`
  - *Observed*: The rivet shanks stop inside the board at z 0.0014 m, and the back is completely plain.
  - *Impact*: A rivet needs a formed tail to hold, so the back looks unfinished when the clipboard is picked up.
  - *Fix*: Add two small brass rivet tails on the underside, flush or slightly recessed so that the board still sits at z=0.
- **F04 [S3]** — `Pin heads, lug arcs and curled edge of clipboard_sheet_top (04 Macro 2 and Macro 4)`
  - *Observed*: The pin head and lug arc have a visible polygon outline, and the paper curl is made of a few straight runs with mild turns.
  - *Impact*: Noticeable only at macro range.
  - *Fix*: The prop is at 1988 of 2000 triangles, so move some from the 516-triangle spring to the paper curl first, then to the pin heads.
- **F05 [S3]** — `meta.json name_ja`
  - *Observed*: name_ja says 金属クリップボード (metal clipboard), while name_en, both descriptions and the model show a wooden board with a metal clip.
  - *Impact*: Japanese listings and search results describe the wrong material.
  - *Fix*: Rename it to match the model, for example 木製クリップボードと書類束.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=3`
- **Blind Identification**: A light wooden clipboard lying flat, with a sprung metal lever clip holding a small stack of printed paper whose front corner curls up. Used for carrying and writing on documents. Identified immediately.
- **Summary**: PASS: both round 1 S2 defects are fixed, with cream sheet edges free of black strips and clean ply lines around the board edge. The clip mechanism, seating, grounding, normals and exports are sound, and the three remaining points are optional polish.

### Structural Review

- **fastening**: PASS - Two rivets hold the base plate, with shanks 3.6 mm deep in the board. The missing tails on the back are optional polish (F02).
- **load_path**: PASS - Lever tab to cheeks, hinge pin, lugs, base plate, rivets and board is continuous. The spring pushes the lever up behind the pivot, which closes the jaw on the paper.
- **stability**: PASS - Flat on the floor, centre of mass 5.1 mm high and near the origin, stability margin 0.114 m.
- **material_grain_direction**: PASS - Grain follows the board length on both faces, and ply lines run parallel to the faces around the edge in Macro 4.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | clipboard_board | PASS |
| P02 | clipboard_base_plate | PASS |
| P03 | clipboard_clip_plate (lever, jaw lip, spring window) | PASS |
| P04 | clipboard_lug_l / clipboard_lug_r | PASS |
| P05 | clipboard_cheek_l / clipboard_cheek_r | PASS |
| P06 | clipboard_hinge_pin with clipboard_pin_head_l / clipboard_pin_head_r | PASS |
| P07 | clipboard_spring | PASS |
| P08 | clipboard_rivet_head_l / _r with clipboard_rivet_shank_l / _r | PASS |
| P09 | clipboard_sheet_0 (lower sheets) | PASS |
| P10 | clipboard_sheet_top (printed, curled corner) | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | clipboard_board <-> floor | grounding | PASS | Board underside is at z 0.000 m and lies flat. |
| J02 | clipboard_base_plate <-> clipboard_board | seating | PASS | Plate spans z 0.0047 to 0.0062 m, so it is set 0.3 mm into the board top at 0.005 m. |
| J03 | clipboard_rivet_head/shank <-> base plate and board | fastener | PASS | Shanks reach z 0.0014 m, 3.6 mm into the 5 mm board. The dark square at the left rivet in 05-right lies where shank and board overlap, so I read it as a section-fill artefact. |
| J04 | clipboard_lug_l/r <-> clipboard_base_plate | seating | PASS | Lug feet start at z 0.0052 m, 1.0 mm below the plate top. No gap visible in Macro 2 or Macro 3. |
| J05 | clipboard_hinge_pin <-> lugs and cheeks | hinge | PASS | Pin spans x +/-0.0525 m through the cheeks (0.0484 to 0.0496) and lugs (0.0508 to 0.0522), and is capped by the pin heads. |
| J06 | clipboard_spring <-> hinge pin, lever and base plate | spring bearing, both ends traced | PASS | Macro 1 shows the coil around the pin and the upper arm running under the lever. The lower arm is not visible in any image; metrics place the spring's lowest point at 0.0059 m, 0.3 mm below the plate top. |
| J07 | clipboard_clip_plate jaw <-> clipboard_sheet_top | clamping contact | PASS | Jaw lowest point is 0.0066 m and the flat part of the top sheet starts at 0.0064 m. Macro 3 shows the lip resting on the paper along its full width. |
| J08 | clipboard_sheet_0 <-> clipboard_board | resting contact | PASS | Stack underside is 0.0049 m on a board top of 0.005 m. The sheets now stop 3.2 mm short of the base plate, so the small overlap noted in round 1 is gone. |
| J09 | clipboard_sheet_top <-> clipboard_sheet_0 | resting contact | PASS | Both meet at z 0.0064 m. Only the curled corner lifts off, with a natural shadow beneath it in Macro 4. |

### Findings

- **F01 [S3]** — `clipboard_board, top-face margins; 04 Macro 2 and Macro 4`
  - *Observed*: The ply edge is now crisp, but the grain on the top face is still drawn as soft, evenly spaced raised bands, roughly 3 mm apart.
  - *Impact*: The board reads as plywood at hand-held distance. At macro range the top looks ribbed and slightly blurred next to the sharp edge.
  - *Fix*: Optional: lower the normal strength on the top face and add finer grain lines between the bands.
- **F02 [S3]** — `clipboard_board underside; 02 Underside 3/4`
  - *Observed*: The back is completely plain. The rivet shanks stop inside the board at z 0.0014 m, unchanged from round 1.
  - *Impact*: A rivet needs a formed tail to hold, so the back looks unfinished when the clipboard is picked up.
  - *Fix*: Optional: add two small brass rivet tails, flush or slightly recessed so that the board still sits at z=0.
- **F03 [S3]** — `Pin heads and lug arcs; 04 Macro 2 and Macro 3`
  - *Observed*: The lug arc has a visible polygon outline, and the pin head shows flat facets in its reflection.
  - *Impact*: Noticeable only at macro range.
  - *Fix*: Optional: the prop is at 1988 of 2000 triangles, so take any extra segments from the 516-triangle spring.
