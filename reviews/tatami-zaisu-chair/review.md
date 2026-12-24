# Independent Adversarial 3D Review — `tatami-zaisu-chair`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=6`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=1`, `S2=3`, `S3=2`
- **Blind Identification**: A Japanese legless floor chair (zaisu): an L-shaped bent plywood shell with a hand slot, a tatami seat mat with dark borders, and an indigo seat cushion and back pad tied on with cream tape. Object and purpose were clear at once.
- **Summary**: REJECT: daylight shows under the rear half of the seat cushion in both side views (S1), and the shell grain, laminated edge and cushion outlines do not hold up as bentwood and stuffed fabric (3 x S2). Grounding, stability, the hand slot, visible normals and export parity pass.

### Structural Review

- **fastening**: PASS - Ribs follow the shell without a gap, and both tie bands wrap the shell continuously from knot to knot.
- **load_path**: FAIL - Shell, ribs and felts carry load to the floor correctly, but the rear half of the seat cushion does not bear on the seat (F01).
- **stability**: PASS - Stability margin 0.174 m, centre of mass at y=0.022 m and z=0.093 m, four felts at z=0.
- **material_grain_direction**: FAIL - Shell face grain runs parallel to the bend, not along the L-curve (F02).

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | bentwood_shell | FAIL |
| P02 | shell hand slot (real through-opening, still open in LOD1) | PASS |
| P03 | tatami_seat_mat | PASS |
| P04 | zabuton_seat_pad | FAIL |
| P05 | backrest_pad | FAIL |
| P06 | seat and back tufts | PASS |
| P07 | seat_tie_band / back_tie_band | PASS |
| P08 | bows x4 (knots, loops, tails) | PASS |
| P09 | rear ribs x2 | PASS |
| P10 | felt strips x4 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | bentwood_shell <-> seat felts <-> floor | grounding | PASS | Felts span z=0-0.0078 against a shell underside at 0.006: seated 1.8 mm and resting on the floor. |
| J02 | rear ribs <-> bentwood_shell | housing | PASS | 05-left and Macro 4 show the ribs following the shell with no open gap; housing depth cannot be measured from this evidence. |
| J03 | rear ribs <-> rib felts <-> floor | grounding | PASS | Rib underside z=0.004 against felt top 0.0055: seated 1.5 mm. The rib toe clears the floor by 4 mm by design. |
| J04 | tatami_seat_mat <-> bentwood_shell | surface contact | PASS | Macro 2 and 3 show the mat edge tight on the shell. |
| J05 | zabuton_seat_pad <-> tatami_seat_mat | surface contact | FAIL | Daylight strip under the rear half in both side views; see F01. |
| J06 | backrest_pad <-> bentwood_shell | surface contact and tie | PASS | 05-left shows the upper half of the pad bearing on the shell; the lower end stands off where the shell curves forward. |
| J07 | seat_tie_band <-> shell and seat pad | tie | PASS | Continuous under the shell (02 Underside) and up both sides to a knot beside the cushion (Macro 2). |
| J08 | back_tie_band <-> shell and back pad | tie | PASS | Continuous across the back (02 Back), ending at a knot on each side of the pad (02 Front). |
| J09 | bow loops and tails <-> knots | tie | PASS | Loops and tails all start from a knot; the tails are free ribbon ends. |

### Findings

- **F01 [S1]** — `zabuton_seat_pad <-> tatami_seat_mat; 02 Right (+X) and Left (-X), rear end also in 05-left`
  - *Observed*: Both side views show a strip as bright as the backdrop directly under the cushion. It runs from just behind the bow (y about -0.02 m) to the rear end of the mat (y about +0.058 m), so it is about 80 mm long, and it is 2-4 mm high at 1.61 mm/px. It reads as daylight passing right through. The cushion also runs 46 mm past the rear end of the mat (y max 0.105 vs 0.0585 m), and 05-left shows a dark void under that overhang. At this resolution I cannot tell whether the opening is above or below the mat; Macro 2 shows the mat edge tight on the shell, which points to the cushion.
  - *Impact*: The rear half of a soft cushion hovers instead of resting on the seat. Floor level is a normal viewpoint around floor seating, so the gap will be seen.
  - *Fix*: Shape the cushion underside to follow the seat so that it beds 1-2 mm into the mat over its whole footprint. Either extend the mat to the rear edge of the cushion or let the cushion drape onto the shell behind it. Re-render both side views and confirm that no backdrop shows through. If the strip turns out to be a pale bake patch on the mat edge, re-bake that edge instead.
- **F02 [S2]** — `bentwood_shell faces; 01 hero, 02 Front, Back and Top`
  - *Observed*: The face grain runs left to right across the back and the seat, parallel to the bend, and is drawn as coarse broken ripples roughly 10 mm apart with strong relief.
  - *Impact*: On an L-shaped bent shell the face plies should run along the curve, because that direction carries the leaning load; grain parallel to the bend is where wood splits. It also reads as bark or rippled sand, not as ash veneer.
  - *Fix*: Rotate the shell wood mapping 90 degrees so the grain runs front to back on the seat and up the back, following the bend. Cut the normal strength by about half and use finer, longer grain lines.
- **F03 [S2]** — `bentwood_shell laminated edge; 04 Macro 1, 2 and 3`
  - *Observed*: The pale ply lines are broken. They step sideways along the front edge (Macro 1), turn into a saw-tooth along the side (Macro 2) and change pattern at a hard seam by the front corner (Macro 3).
  - *Impact*: Even, parallel plies are the main cue that this is laminated bentwood. Up close the edge looks chipped or corrupted.
  - *Fix*: Drive the ply pattern from depth through the shell thickness, without noise distortion, as continuous parallel lines of even width. Match the pattern across the corner seam or keep the edge in one UV strip. If the lines still alias, raise the atlas from 1024 to 2048.
- **F04 [S2]** — `zabuton_seat_pad and backrest_pad outlines; 02 Front, Right and Left, 04 Macro 1`
  - *Observed*: The crown of the seat cushion is outlined by a few straight segments with clear corners instead of a soft curve. The backrest pad shows the same in the side views.
  - *Impact*: The two cushions are the most prominent forms on the chair, and the corners make them look like shaped board, not stuffed fabric.
  - *Fix*: Add rings between crown and seam on both pads (440 tris each now) so the profile stays smooth in the side views. The asset is at 4968 of 5000 tris, so take them from the dense perimeter bevel of the shell (1912 tris).
- **F05 [S3]** — `Bow tails, seat tuft and cushion edges; 04 Macro 1 and 2`
  - *Observed*: The notched ribbon ends are uneven and look like broken polygons. From a low angle the seat tuft sinks into its dimple so that only two loose chips show. The cushions have no visible seam or piping.
  - *Impact*: Small soft-goods details look unfinished at close range.
  - *Fix*: Cut the ribbon tails as clean symmetrical V-notches or plain diagonals, lift the cross-stitch so that the whole X follows the dimple, and add a seam line to the normal map.
- **F06 [S3]** — `LOD1; 06 and metrics.json`
  - *Observed*: LOD1 has 4044 tris against 4968, a saving of only 18.6 percent. Shape, hand slot, bows and materials match.
  - *Impact*: It is a valid LOD but brings little performance benefit at distance.
  - *Fix*: Aim for about 50 percent by simplifying the shell perimeter bevel and bows first while keeping the hand slot open.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=6`
- **Blind Identification**: A Japanese legless floor chair (zaisu): an L-shaped bent plywood shell with a hand slot, a tatami mat with dark borders, and an indigo seat cushion and back pad tied on with cream tape. Object and purpose were clear at once. The task brief had already named the prop, so the test was not fully blind.
- **Summary**: PASS: the round-1 S1 and all three S2 findings are resolved, because the cushion now beds on a longer mat with no daylight, the shell grain follows the bend, the ply lines are continuous and the cushion outlines are smooth. No S0, S1 or S2 defect was found, and the six remaining points are optional S3 polish, mostly texture detail seen at macro distance.

### Structural Review

- **fastening**: PASS - The ribs follow the shell without a gap, and both tie bands wrap the shell and reach the cushions.
- **load_path**: PASS - Load passes from the cushion to the mat, shell, ribs and felts, then to the floor, with no gap in the sections or side views.
- **stability**: PASS - The centre of mass is 176 mm inside the support edge, and all four felts sit at z = 0.
- **material_grain_direction**: PASS - The shell grain now runs front to back on the seat and up the back, so it follows the bend.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | bentwood_shell | PASS |
| P02 | shell hand slot (real through-opening, still open in LOD1) | PASS |
| P03 | tatami_seat_mat | PASS |
| P04 | zabuton_seat_pad | PASS |
| P05 | backrest_pad | PASS |
| P06 | seat and back tufts | PASS |
| P07 | seat_tie_band / back_tie_band | PASS |
| P08 | bows x4 (knots, loops, tails) | PASS |
| P09 | rear ribs x2 | PASS |
| P10 | felt strips x4 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | bentwood_shell <-> seat felts <-> floor | grounding | PASS | The felts span z 0 to 0.0078 m against a shell underside at 0.006 m, so they are seated 1.8 mm and rest on the floor. |
| J02 | rear ribs <-> bentwood_shell | housing | PASS | The left section and Macro 4 show the ribs following the shell with no open gap. The depth of the housing cannot be measured from this evidence. |
| J03 | rear ribs <-> rib felts <-> floor | grounding | PASS | Rib underside z 0.004 m against felt top 0.0055 m: seated 1.5 mm. The rib toe clears the floor by 4 mm. |
| J04 | tatami_seat_mat <-> bentwood_shell | surface contact | PASS | The mat now runs back to y 0.110 m and follows the bend of the shell. Macro 2 and Macro 3 show its edge tight on the shell. |
| J05 | zabuton_seat_pad <-> tatami_seat_mat | surface contact | PASS | The round-1 S1 gap is closed. Neither side view shows daylight, the left section shows the cushion bedded on the mat, and the mat now reaches 4.8 mm past the rear of the cushion. |
| J06 | backrest_pad <-> bentwood_shell | surface contact and tie | PASS | The upper part of the pad bears on the shell, and the pad is tied at both sides. |
| J07 | seat_tie_band <-> shell and seat cushion | tie | PASS | The band runs under the shell, up both sides and through the knots to the edge of the cushion (Macro 2, Top and Underside views). |
| J08 | back_tie_band <-> shell and back pad | tie | PASS | The band is continuous across the back and reaches both sides of the pad (Front and Back views). |
| J09 | bow loops and tails <-> knots | tie | PASS | All loops and tails start from a knot. The tails are free ribbon ends and are now cut cleanly. |

### Findings

- **F01 [S3]** — `bentwood_shell laminated edge: 04_closeup_joints Macro 2 and Macro 3`
  - *Observed*: The ply lines now run continuously, but their borders have fine saw-teeth along the side edge, and the lines fray where the front edge turns the corner.
  - *Impact*: This is what remains of round-1 F03. It shows only at macro distance, and the hero and side views show clean, parallel plies.
  - *Fix*: Straighten the UV strip of the edge so that the ply lines run parallel to the texture pixels, and carry one strip around the corner.
- **F02 [S3]** — `bentwood_shell faces: 01_hero_blind, 02_multiview_sheet Front and Back views, 04_closeup_joints Macro 4`
  - *Observed*: The grain now follows the bend, but it is drawn as evenly spaced raised ridges.
  - *Impact*: The surface reads as wood, but up close it looks a little like corduroy instead of smooth ash veneer.
  - *Fix*: Lower the normal strength further, and vary the spacing, width and darkness of the lines.
- **F03 [S3]** — `rear_rib_left and rear_rib_right, rear edge: 04_closeup_joints Macro 4, 02_multiview_sheet Back view`
  - *Observed*: The grain on the curved rear edge turns into stepped zigzag bands that do not line up with the vertical grain on the sides.
  - *Impact*: The texture on the ribs looks as if it had slipped. This is seen only from behind and at close range.
  - *Fix*: Map the wood along the curve of the rib so that the lines run down the rear edge and meet the side grain at the corners.
- **F04 [S3]** — `tatami_seat_mat: 04_closeup_joints Macro 1 and Macro 3`
  - *Observed*: The rush weave is faint and blurred, so the mat is recognised by its colour and dark borders more than by its texture.
  - *Impact*: It still reads as tatami, but it looks close to plain cloth at macro distance.
  - *Fix*: Sharpen the rush ribs and raise their contrast in the albedo and normal maps.
- **F05 [S3]** — `zabuton_seat_pad, backrest_pad and seat tuft: 04_closeup_joints Macro 1 and Macro 3`
  - *Observed*: The cushions have no visible seam or piping, and from a low angle the seat tuft looks like a few loose flat chips.
  - *Impact*: The soft parts look a little unfinished at close range.
  - *Fix*: Add a seam line along the cushion edge in the normal map, and raise the cross-stitch so that the whole X shows above the dimple.
- **F06 [S3]** — `LOD1: 06_export_reimport_compare, metrics.json`
  - *Observed*: LOD1 keeps 4,092 of 4,992 triangles (82.0%). Shape, hand slot, bows and materials match.
  - *Impact*: The distance model saves little rendering cost.
  - *Fix*: Aim for about half of the LOD0 count, starting with the bows and the bevels of the shell, and keep the hand slot open.
