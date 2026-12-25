# Independent Adversarial 3D Review — `cheese-wheel-board`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=5`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=4`
- **Blind Identification**: Before reading any metadata: a waxed semi-hard cheese wheel (Gouda or Edam style) with a wedge cut out and set beside it, on a dark wooden serving board with rounded corners. A fork-tipped cheese knife with three holes in the blade, a steel ferrule and a pale wooden handle lies in front. Purpose: cutting and serving cheese. Recognition was immediate.
- **Summary**: REJECT with two S2 findings and no S0 or S1: the wax rind and eyes are visibly faceted up close, and the walnut board reads as corrugated instead of planed. Recognition, knife joinery, seating, normals, stability and FBX/LOD1/GLB parity all pass, so the fixes are limited to curve segments and the board's surface maps.

### Structural Review

- **fastening**: PASS - The tang runs through the ferrule and about 34 mm into the handle, and the handle nose is socketed about 11 mm into the ferrule. Nothing load-bearing is only surface-attached.
- **load_path**: PASS - Wheel, wedge and knife rest on the board by gravity, and the board sits flat on the ground. Section 1 shows solid cheese on a solid board; the vertical line in the wheel is the notch apex touching the section plane, not an internal void.
- **stability**: PASS - Centre of mass is at (-9.1, 2.9, 22.3) mm with a 112 mm stability margin, grounded at z = 0.
- **material_grain_direction**: PASS - Long grain runs along X on the top face, the ends and long edges show a consistent continuation of the same block, and the handle grain follows its length. The strength of the board's relief is a separate failure (F02).

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | walnut_board | FAIL |
| P02 | cheese_wheel | FAIL |
| P03 | cheese_wedge | FAIL |
| P04 | knife_blade | PASS |
| P05 | knife_ferrule | PASS |
| P06 | knife_handle | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | walnut_board <-> ground | grounding | PASS | min_z is 0.000 and the underside is flat. Macro 4 shows a continuous contact shadow below the lower bevel. |
| J02 | cheese_wheel <-> walnut_board | gravity rest | PASS | Wheel base at 21.6 mm against a board top at 22.0 mm: 0.4 mm seating overlap, with no visible gap or z-fighting. The footprint lies fully inside the board. |
| J03 | cheese_wedge <-> walnut_board | gravity rest | PASS | Same 0.4 mm seating overlap. The lower wax edge meets the board without a gap in Macro 1. |
| J04 | knife_blade (tang) <-> knife_handle | tang in socket | PASS | The tang ends at x = 52.7 mm and the handle starts at x = 19.1 mm, so about 34 mm is seated. Section 2 fills tang and handle in the same colour, so this depth comes from the metrics bounding boxes, not from a visible boundary. |
| J05 | knife_handle <-> knife_ferrule | handle nose socketed in ferrule | PASS | About 11 mm of overlap (handle from 19.1 mm, ferrule to 30.1 mm). Macro 3 shows the ferrule rim standing proud of the handle with no gap. |
| J06 | knife_blade <-> knife_ferrule | neck passing through collar | PASS | The blade neck enters the front of the ferrule and runs through its full 16 mm length. |
| J07 | knife <-> walnut_board | two-point gravity rest | PASS | The blade and the handle both reach 21.6 mm, so the knife rests on the front of the blade and the belly of the handle. The slight upward tilt towards the ferrule is plausible. |
| J08 | wax rind <-> paste on the cut faces | layered food construction | PASS | The wax has a real, stepped thickness around the paste. At the wedge apex the top and bottom wax project slightly past the paste, which is acceptable. |
| J09 | cheese_wedge <-> wheel notch | matching cut | PASS | Estimated from the Top view, the notch is about 51 degrees and the wedge about 50 degrees. Both parts have the same height, so the wedge plausibly came from this wheel. |

### Findings

- **F01 [S2]** — `cheese_wedge and cheese_wheel: wax shoulder, lower rind edge and eye rims (Macro 1 wedge_paste_and_eyes, Macro 2 wheel_notch_recess)`
  - *Observed*: In Macro 1 the wedge's outer wax silhouette is a chain of straight segments with distinct corners from the top shoulder down to the board. The lower rind edge is a flat chamfer, while the top shoulder has several segments. The same angular shoulder is visible to the right of the notch in Macro 2. The eyes are real recesses, but their rims are visible polygons of roughly 8-10 sides, most obviously the largest eye on the wedge.
  - *Impact*: The wedge is the focal food item, and its cut face is what a user examines up close. The angular rind and polygonal eyes read as a low-poly model instead of dipped wax and naturally formed eyes. Visible facets on a prominent silhouette are S2 under this gate.
  - *Fix*: Use at least 5 segments on the top wax shoulder and 4 on the lower edge, with the same radius top and bottom. Use at least 10 segments around the wedge's rind arc and at least 14 per eye rim. The set is at 1998 of 2000 triangles, so recover triangles from walnut_board (356, concentrated in the stacked corner bevel rows) and by simplifying hidden surfaces under the cheese and inside the handle, keeping every mesh closed. If the budget still falls short, prioritise the wedge, then the wheel's lower edge, then the wheel's eyes.
- **F02 [S2]** — `walnut_board: top face, ends and edges (01 hero, 02 Top view, Macro 3, Macro 4)`
  - *Observed*: The growth rings appear as strong relief over the whole board. In the hero and Top views they read as parallel ridges, and at the right-hand end they run over the bevel so the edge looks fluted. Macro 3 shows broad lit crests and shaded troughs several millimetres apart around the knife. The clay view shows a flat surface, so the relief comes from the texture maps, most likely the normal map. No fine pores are visible, and the grain borders in Macro 4 are blurred and stair-stepped.
  - *Impact*: A planed walnut serving board should look smooth. This one reads as corrugated or weathered decking, which is wrong for a clean food surface and is noticeable even at hero distance. It also makes the cheese and knife look as if they sit on ribs.
  - *Fix*: Reduce the board's normal strength to about a quarter of its current value and let the albedo carry the ring contrast. Vary the ring spacing and add fine, short pore streaks along X, with crisper grain borders. Keep the current grain directions on the top, ends and long edges. Re-render the hero and Top views and confirm that the top face reads as flat.
- **F03 [S3]** — `knife_blade hole nearest the ferrule (Macro 3) and knife_handle butt (01 hero, Macro 4)`
  - *Observed*: The hole outline has visible straight segments, and the butt ends in a flat face with hard, angular edges.
  - *Impact*: Noticeable mainly at close range. The holes are true through-openings and read as round in the hero and Top views.
  - *Fix*: If triangles remain after F01, use 16 or more segments per hole and add one or two rings to round the butt.
- **F04 [S3]** — `knife_blade surface (Macro 3)`
  - *Observed*: The blade is covered in cloudy light and dark mottling, while the ferrule beside it is clean satin steel. The tan tint on the blade in the hero is absent from the Top view, so it is treated as a reflection of the cheese, not as grime.
  - *Impact*: The blade looks closer to galvanised sheet than to polished stainless steel.
  - *Fix*: Lower the amplitude of the blade's roughness and normal noise, and replace it with fine brushing along the blade's length.
- **F05 [S3]** — `Mating cut faces of cheese_wheel and cheese_wedge (01 hero, 02 Back view, Macro 1, Macro 2)`
  - *Observed*: The wedge's front cut face has 3 eyes, but the wheel face it was cut from has 1. The wedge's other cut face shows 1 eye, and its mating wheel face has 2.
  - *Impact*: A cut through an eye leaves a hollow on both sides, so these faces do not match as two halves of one cut. This is unlikely to be noticed at normal viewing distance.
  - *Fix*: Mirror the eye positions and diameters across each pair of mating faces.
- **F06 [S3]** — `knife_blade cutting edge (02 Top view, Macro 3)`
  - *Observed*: No ground bevel is visible along the belly of the blade, and the short length of edge shown in Macro 3 has a uniform slab thickness. No macro shows the working edge itself, so the missing bevel is not confirmed.
  - *Impact*: Up close the knife may read as a stamped plate instead of a sharpened tool.
  - *Fix*: Add a narrow ground bevel along the belly, in geometry or in the normal map, and include a macro of the cutting edge and fork tip in the next evidence set.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=5`
- **Blind Identification**: From 01_hero_blind.png alone: a yellow-waxed semi-hard cheese wheel (Gouda or Edam style) with a wedge cut out and set beside it, on a dark walnut serving board with rounded corners. A fork-tipped cheese knife with three holes in the blade, a steel ferrule and a pale wooden handle lies in front. Purpose: cutting and serving cheese. Recognition was immediate, but the task text had already given the prop name and the round 1 findings, so this round was not a fully blind test.
- **Summary**: PASS with no S0, S1 or S2 findings: both round 1 S2 failures are fixed, because the wax shoulder and eye rims now read as smooth and the walnut board reads as flat, planed wood with fine pores. The blade mottling and mismatched eyes are also fixed, the knife joinery, seating, normals, stability and FBX/LOD1/GLB parity all hold, and the five S3 items are optional polish.

### Structural Review

- **fastening**: PASS - The tang runs through the ferrule and about 34 mm into the handle, and the handle nose sits 11 mm inside the ferrule. Nothing load-bearing is only surface-attached.
- **load_path**: PASS - Wheel, wedge and knife rest on the board by gravity, and the board sits flat on the ground. Section 1 has a soft dark patch on the cut face beside the notch apex. It has no cut edge and no paste-coloured interior, and the wheel's 381 vertices and 758 triangles match one closed shell, so I read it as shading on the section cap and not as a void.
- **stability**: PASS - Centre of mass is at (-9.2, 3.0, 22.4) mm with a 112 mm stability margin, grounded at z = 0.
- **material_grain_direction**: PASS - Long grain runs along X on the top and underside, the ends show growth-ring arcs with dot-like pores, and the handle grain follows its length. The ridged relief from round 1 is gone: the top reads as flat in the hero, Top view and Macro 3, with fine pore streaks. Tone bands still cross the right-hand bevel in the hero, but they read as end-grain colour and not as fluting.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | walnut_board | PASS |
| P02 | cheese_wheel | PASS |
| P03 | cheese_wedge | PASS |
| P04 | knife_blade | PASS |
| P05 | knife_ferrule | PASS |
| P06 | knife_handle | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | walnut_board <-> ground | grounding | PASS | min_z is 0.000 and the underside is flat. Macro 4 shows a continuous contact shadow below the lower bevel. |
| J02 | cheese_wheel <-> walnut_board | gravity rest | PASS | Wheel base at 21.6 mm against a board top at 22.0 mm: 0.4 mm seating overlap, with no visible gap or z-fighting. The footprint lies fully inside the board. |
| J03 | cheese_wedge <-> walnut_board | gravity rest | PASS | Same 0.4 mm seating overlap. The lower wax edge meets the board without a gap in Macro 1. |
| J04 | knife_blade (tang) <-> knife_handle | tang in socket | PASS | The tang ends at x = 52.7 mm and the handle starts at x = 19.1 mm, so about 34 mm is seated. Section 2 fills tang and handle in the same colour, so this depth comes from the metrics bounding boxes, not from a visible boundary. |
| J05 | knife_handle <-> knife_ferrule | handle nose socketed in ferrule | PASS | 11 mm of overlap (handle from 19.1 mm, ferrule to 30.1 mm). Macro 3 shows the ferrule rim standing proud of the handle with no gap. |
| J06 | knife_blade <-> knife_ferrule | neck passing through collar | PASS | The neck enters the front of the ferrule and runs through its full 16 mm length. The ferrule's 42 vertices and 80 triangles match a capped solid, not an open tube, so the overlap inside it is hidden and no bore is modelled. Nothing of this is visible from outside. |
| J07 | knife <-> walnut_board | two-point gravity rest | PASS | The blade and the handle both reach 21.6 mm, so the knife rests on the front of the blade and the belly of the handle. The lowest point of the ferrule is level with the board top at 22.0 mm, and Macro 3 shows no z-fighting there. |
| J08 | wax rind <-> paste on the cut faces | layered food construction | PASS | The wax has real thickness around the paste. The faceted shoulder and the flat lower chamfer from round 1 are now rounded curves, and the eyes are smooth recesses. Small leftovers are listed in F01 and F05. |
| J09 | cheese_wedge <-> wheel notch | matching cut | PASS | Estimated from the Top view, the notch is about 51 degrees and the wedge about 50 degrees. The bounding boxes give a radius of about 83 mm for both, and the heights are equal. The eyes now match across the cut: 2 and 2 on one pair of faces, 1 and 1 on the other. |

### Findings

- **F01 [S3]** — `cheese_wedge and cheese_wheel: lower wax edge (Macro 1 wedge_paste_and_eyes)`
  - *Observed*: The wedge's lower-right wax silhouette still turns in a few visible straight steps where it curves under to the board. The base of the wheel in the background of the same macro also shows short straight segments. The wireframe shows fewer segments around the lower edge than around the top shoulder. The top shoulder and the eye rims, which failed in round 1, now read as smooth.
  - *Impact*: Visible only at macro range, at the base of the cheese beside the contact shadow. The outline is smooth in the hero, Front and Left views, so the prominent silhouette is no longer affected.
  - *Fix*: Optional. The set is at 1996 of 2000 triangles, so free some in the board's corner grid first, then add segments to the wedge's lower edge before the wheel's.
- **F02 [S3]** — `knife_blade hole nearest the ferrule and blade neck (Macro 3); knife_handle butt (Macro 4)`
  - *Observed*: The hole outline is still a visible polygon of roughly 12 sides, and the neck narrows into the ferrule in a few straight segments. The butt looks rounded in the hero but still shows corners in its outline in Macro 4. The holes are true through-openings: the blade's 131 vertices and 270 triangles match a closed mesh with three holes.
  - *Impact*: Noticeable at close range only. At hero and Top view distance the holes read as round and the handle end reads as rounded.
  - *Fix*: Optional. Use 16 or more segments per hole, add one or two points to each side of the neck and one more ring at the butt, within the same triangle budget.
- **F03 [S3]** — `knife_blade cutting edge and fork tip (02 Top view, Macro 3)`
  - *Observed*: No ground bevel is visible along the belly in the Top view, and the short stretch of edge in Macro 3 has a uniform slab thickness. This evidence set again has no macro of the working edge or the fork tip, so the missing bevel is still not confirmed.
  - *Impact*: Up close the knife may read as a stamped plate instead of a sharpened tool. Its silhouette and purpose are still clear.
  - *Fix*: Add a narrow ground bevel in the normal map, which costs no triangles, and include a macro of the belly and fork tip in any later evidence set.
- **F04 [S3]** — `LOD1 cheese_wedge rind (06 export comparison, middle tile)`
  - *Observed*: The wedge's curved rind shows faint vertical light and dark bands in LOD1. The FBX and GLB tiles are smooth in the same place. The blade holes, eyes, contacts and overall dimensions are preserved in LOD1.
  - *Impact*: A minor shading difference that should be hard to see at the distance where LOD1 is used.
  - *Fix*: Optional. Keep a few more rind columns on the wedge when decimating, or transfer the LOD0 normals to LOD1.
- **F05 [S3]** — `Cut faces of cheese_wedge and cheese_wheel (Macro 1, Macro 2)`
  - *Observed*: The paste sits slightly behind the wax on each cut face. This leaves a thin raised lip of wax around the cut and small overhanging tips at the top and bottom of the wedge apex.
  - *Impact*: A single knife cut would leave wax and paste flush. The step does make the wax thickness easy to read, and it does not look wrong at hero distance.
  - *Fix*: Optional. Reduce the step until it is barely visible and let the colour boundary show the wax thickness.
