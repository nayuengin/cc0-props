# Independent Adversarial 3D Review — `oak-cafe-chair`

- **Final Verdict**: **PASS** (Round 3)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=4`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=1`, `S2=3`, `S3=5`
- **Blind Identification**: A light oak side chair for a dining room or cafe: dished plank seat, curved crest rail on two back posts with three spindles, four tapered legs and an H-stretcher. The purpose (seating one adult) was clear at once. Before reading any metadata I also noted a dark wedge between the seat and the right-hand side apron, and a dark slot at the right end of the crest rail.
- **Summary**: The chair is recognisable at once, stands correctly and has well-seated tenons, but the seat visibly lifts off the back apron and the rear half of both side aprons (F01, S1). The faceted crest and posts, the blurred oak at close range and the LOD1 crest shading (F02 to F04, S2) must also be fixed before it can pass.

### Structural Review

- **fastening**: PASS - Aprons, rungs, spindles, posts and front legs are all seated in their mating part, and each corner has a brace with two apron screws and a hanger bolt into the leg. No fastener joins the seat to the aprons; it is held by the front leg tenons and the back post housings.
- **load_path**: FAIL - At the front the seat loads the legs directly through the tenons. At the rear the seat's rounded lower edge lifts off the back apron and the rear half of both side aprons, which leaves a visible gap and only a narrow contact strip (F01).
- **stability**: PASS - The centre of mass (0.000, 0.039, 0.455 m) lies inside the four-glide footprint with a stability margin of 0.190 m, and min_z is 0.000 m.
- **material_grain_direction**: PASS - Grain follows the length of the legs, aprons, rungs and crest, and runs front to back on the seat. It drifts diagonally on the spindles and upper back posts (F07).

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Seat | FAIL |
| P02 | Front legs (FrontLeg_L, FrontLeg_R) | PASS |
| P03 | Back posts (BackPost_L, BackPost_R) | FAIL |
| P04 | Front apron (FrontApron) | PASS |
| P05 | Side aprons (SideApron_L, SideApron_R) | PASS |
| P06 | Back apron (BackApron) | FAIL |
| P07 | Side rungs (SideRung_L, SideRung_R) | PASS |
| P08 | Cross rung (CrossRung) | PASS |
| P09 | Crest rail (Crest_FrontPly, Crest_Core, Crest_BackPly) | FAIL |
| P10 | Spindles (Spindle_L, Spindle_C, Spindle_R) | PASS |
| P11 | Brass corner braces with screws and hanger bolts (4 sets) | PASS |
| P12 | Floor glides (Glide_FL, Glide_FR, Glide_BL, Glide_BR) | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Glides <-> floor and leg ends | grounding | PASS | Glide bottoms at z 0.000 m, leg ends at 0.003 m, glide tops at 0.008 m: 3 mm exposed and 5 mm seated in the leg. Macro 1 shows floor contact. |
| J02 | Front legs <-> Seat | mortise | PASS | Leg tops reach z 0.440 m, 17 mm above the seat underside. The Y=-190 mm section shows a narrowed tenon inside the seat. |
| J03 | FrontApron <-> Front legs | mortise | PASS | The Y=-190 mm section shows a shouldered tenon in each leg, about 16 mm deep by bounding boxes. |
| J04 | Side aprons <-> Front legs and Back posts | mortise | PASS | About 18 mm into the front legs and 17 mm into the back posts by bounding boxes. Not sectioned. |
| J05 | BackApron <-> Back posts | mortise | PASS | About 14.5 mm into each post by bounding boxes. Not sectioned. |
| J06 | Seat <-> BackApron | load bearing | FAIL | Open gap across the full width. The apron sits under the seat's rounded rear edge and projects 7.5 mm behind it (F01). |
| J07 | Seat <-> Side aprons | load bearing | FAIL | Wedge gap that opens towards the rear on both sides (F01). |
| J08 | Seat <-> Back posts | housing | PASS | The seat corners run into the posts with about 24 mm of overlap in depth by bounding boxes, and Macro 2 shows no gap on top. Not sectioned. |
| J09 | Spindles <-> Seat | socket | PASS | Spindle ends reach z 0.4359 m: up to 19 mm below the seat's top edge and 13 mm above its underside. Clean entry in Macro 2 and in the X=3 mm section. |
| J10 | Spindles <-> Crest rail | socket | PASS | Spindle tops reach z 0.7885 m, about 41 mm above the lower edge of the crest. The centre spindle is confirmed in the X=3 mm section. |
| J11 | Back posts <-> Crest rail | mortise | PASS | Post tops reach z 0.788 m, about 40 mm above the lower edge of the crest. No gap in Macro 3. Not sectioned. |
| J12 | Side rungs <-> Front legs and Back posts | socket | PASS | Both ends of each rung run into the legs and posts, with no gap or overshoot visible in any view. |
| J13 | CrossRung <-> Side rungs | socket | PASS | The cross rung ends at x 0.1929 m, on the centre line of the side rungs (0.1816 to 0.2041 m). |
| J14 | Corner braces <-> Aprons and legs | fastener | PASS | Two screws cross into the aprons and a hanger bolt runs into the inner corner of each leg (Macro 4 and bounding boxes). |
| J15 | Crest_FrontPly <-> Crest_Core <-> Crest_BackPly | lamination | PASS | No see-through gap. The core is recessed by 0.5 mm (F05). |

### Findings

- **F01 [S1]** — `Seat underside against BackApron and the rear half of SideApron_L and SideApron_R (hero, Back, Left, Right, clay, Macro 2, X=3 mm section, all three re-import panels)`
  - *Observed*: In the Back view a dark open gap runs the full width between the seat and the back apron. A wedge also opens towards the rear above both side aprons. The seat's lower edge is rounded exactly where the aprons should carry it. The back apron spans y 0.1548 to 0.1788 m but the seat ends at y 0.1713 m, so the apron sits under the rounded edge and projects 7.5 mm behind the seat. Where they do meet, the seat underside (z 0.4230 m) and the apron top (z 0.4238 m) overlap by only 0.8 mm. The hero also shows a short dark line where the outer corner of the front leg meets the rounded seat edge.
  - *Impact*: The rear of a load-bearing seat looks unsupported from an ordinary standing viewpoint, and contact is reduced to a narrow strip along the front of the back apron. A visible gap at a load-bearing joint is S1 under the gate.
  - *Fix*: Reduce the underside edge radius to about 4 to 6 mm along the sides and rear. Extend the seat's rear edge between the posts to y 0.185 m or more, notched around the posts, so that the flat underside covers the full apron thickness. Keep 1 to 2 mm of embedment along the whole length of all four aprons, and confirm that LOD1 stays closed too. For round 2, add a close-up of the X=3 mm section at the back apron, a section at Y=+120 mm through both side aprons, and a section at Y=+160 mm through the back posts.
- **F02 [S2]** — `Crest rail end corners and top edge (Macro 3, hero, Front view); back post flare just above the seat (Macro 2, hero)`
  - *Observed*: In Macro 3 each rounded crest corner is drawn with about four straight segments, and the bent top edge breaks into straight runs, so the outline reads as a polygon. In Macro 2 the back post widens towards the seat in straight lines with two hard knees instead of a continuous curve.
  - *Impact*: The crest and posts are seen at eye level and in outline against the background. The faceting is obvious at close range and still noticeable in the hero view.
  - *Fix*: Use at least 8 segments per crest corner arc and about 20 along the bend, matched on all three plies. Add 3 to 4 loft rings through the post flare so that the outline curves smoothly. There are 838 triangles of headroom (7162 of 8000), and the seat's 1454 triangles can be thinned around the centre pole, where the dish is nearly flat.
- **F03 [S2]** — `All oak surfaces at close range (Macro 1, Macro 2, Macro 3)`
  - *Observed*: The grain shows only as soft, blurred bands. No pores or crisp growth lines can be made out, and no change in sheen is visible between light and dark grain. One 1024 px map set is shared by all 38 parts.
  - *Impact*: The hero view reads as oak, but at VRChat inspection distance the seat, crest and legs look like an out-of-focus print on a smooth surface.
  - *Fix*: Add short dark pores and sharp latewood lines along the grain, with matching normal and roughness variation. Raise texel density on the seat, crest and posts, either with 2048 px maps or by re-packing the UVs so that braces, glides and hidden tenon faces take less space. Re-render Macro 1 to 3 from the same distance for comparison.
- **F04 [S2]** — `LOD1 crest rail (middle panel of 06_export_reimport_compare.png)`
  - *Observed*: The front face of the crest turns darker and blotchy in LOD1. The FBX and GLB panels show an even tone with clear grain lines from the same camera and lighting.
  - *Impact*: LOD1 does not match the authored look, and the change will show as a pop on the chair's most prominent part when the LOD switches.
  - *Fix*: The likely cause is normals interpolated across long decimated triangles. Transfer normals from LOD0 to LOD1, or leave the crest plies out of the decimation and take the reduction from the brace fasteners and the seat instead. Re-render the comparison and confirm that the crest matches LOD0.
- **F05 [S3]** — `Crest_Core between the two plies (Macro 3, Top view, right end of the crest in the hero)`
  - *Observed*: The dark core sits 0.5 mm below the plies, and the edges of each ply are rounded separately, so the lamination reads as a slot between two boards.
  - *Impact*: It weakens the impression of a single bent laminated rail.
  - *Fix*: Bring the core flush and round the crest edge as one section, or show several thin ply lines.
- **F06 [S3]** — `Corner brace fasteners (Macro 4)`
  - *Observed*: The hanger bolt appears as a nearly flush hexagon in the same brass tone as the plate, and the flange screws show as dark crescents that could be mistaken for holes.
  - *Impact*: Real modelled fasteners do not read clearly as fasteners.
  - *Fix*: Raise the heads by 1.5 to 2 mm, add a washer under the bolt, and give the screws a slot or cross recess.
- **F07 [S3]** — `Spindles and upper back posts (hero, Macro 2)`
  - *Observed*: The grain drifts diagonally across these narrow members instead of following their length.
  - *Impact*: Grain running out of a thin spindle would be weak in real joinery, and here it looks like a mapping error.
  - *Fix*: Align the UV islands with the axis of each member and reduce the grain wave on narrow parts.
- **F08 [S3]** — `Evidence framing (01_hero_blind.png, all panels of 03_clay_wire_sheet.png, all panels of 06_export_reimport_compare.png)`
  - *Observed*: The hero and the four diagnostic panels cut off the top of the crest rail and the front foot. The re-import panels cut off the front foot. No section passes through the seat, apron and post joints at the rear corners.
  - *Impact*: Those areas could be checked only from other views or from bounding boxes.
  - *Fix*: Re-frame these views with the whole chair visible, and add the sections listed in F01.
- **F09 [S3]** — `FBX, GLB and LOD1 object structure (metrics.json)`
  - *Observed*: Each export contains 38 separate mesh objects that share one material. LOD1 keeps all 38 objects and 54 percent of the triangles (3886 of 7162), including the brace fasteners hidden under the seat.
  - *Impact*: A cafe scene uses many chairs, so the number of renderers adds up quickly.
  - *Fix*: Join the parts into one mesh per LOD on export, and drop the brace screws and bolts from LOD1.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=1`, `S2=1`, `S3=2`
- **Blind Identification**: A light oak side chair for a dining room or cafe: shallow dished plank seat, curved crest rail on two back posts with three spindles, four tapered legs and an H-stretcher. The purpose (seating one adult) was clear at once. The seat looks closed on its aprons, but a dark line stands out at the right end of the crest rail. The hero was opened before metrics.json and meta.json, but the task brief already named the prop and included the round 1 review, so recognition was not fully blind.
- **Summary**: All round 1 S1 and S2 findings are resolved in the main model (LOD0), where the seat now sits closed on all four aprons, the crest and posts curve smoothly and the grain is crisp, and the LOD1 crest shading now matches. The chair is still rejected because LOD1 shows an open gap between the seat, aprons and front legs (F01, S1) and the lamination stripe on the crest is jagged at close range (F02, S2).

### Structural Review

- **fastening**: PASS - In LOD0 the aprons, rungs, spindles, posts and front legs are all seated in their mating part, and each corner has a brass brace with two apron screws and a hanger bolt into the leg. No fastener joins the seat to the aprons; it is held by the front leg tenons and the notches around the back posts.
- **load_path**: FAIL - LOD0 is sound: the seat rests on all four aprons and on the front leg tenons, and the aprons carry into the legs and posts. In LOD1 the contact between the seat, aprons and front legs is visibly lost (F01).
- **stability**: PASS - The centre of mass (0.000, 0.019, 0.416 m) lies inside the four-glide footprint with a stability margin of 0.210 m, and min_z is 0.000 m.
- **material_grain_direction**: PASS - Grain follows the length of the legs, posts, spindles, aprons, rungs and crest, and runs front to back on the seat. The diagonal drift from round 1 F07 is gone.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Seat | PASS |
| P02 | Front legs (FrontLeg_L, FrontLeg_R) | PASS |
| P03 | Back posts (BackPost_L, BackPost_R) | PASS |
| P04 | Front apron (FrontApron) | PASS |
| P05 | Side aprons (SideApron_L, SideApron_R) | PASS |
| P06 | Back apron (BackApron) | PASS |
| P07 | Side rungs (SideRung_L, SideRung_R) | PASS |
| P08 | Cross rung (CrossRung) | PASS |
| P09 | Crest rail (CrestRail) | FAIL |
| P10 | Spindles (Spindle_L, Spindle_C, Spindle_R) | PASS |
| P11 | Brass corner braces with screws, washers and hanger bolts (4 sets) | PASS |
| P12 | Floor glides (Glide_FL, Glide_FR, Glide_BL, Glide_BR) | PASS |
| P13 | LOD1 mesh (whole chair) | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Glides <-> floor and leg ends | grounding | PASS | Glide bottoms at z 0.000 m, leg ends at 0.003 m, glide tops at 0.008 m: 3 mm exposed and 5 mm seated in the leg. Macro 1 shows floor contact. |
| J02 | Front legs <-> Seat | mortise | PASS | Leg tops reach z 0.440 m, 17 mm above the seat underside. No gap in the hero. Not sectioned this round. LOD0 only, see J16. |
| J03 | FrontApron <-> Front legs | mortise | PASS | About 16 mm deep by bounding boxes. Not sectioned this round. LOD0 only, see J16. |
| J04 | Side aprons <-> Front legs and Back posts | mortise | PASS | About 18 mm into the front legs and 17 mm into the back posts by bounding boxes. Macro 4 shows the aprons running cleanly into the leg. |
| J05 | BackApron <-> Back posts | mortise | PASS | About 14.5 mm into each post by bounding boxes. The Y=+160 mm section shows the apron running into both posts without a gap. |
| J06 | Seat <-> BackApron | load bearing | PASS | Closed in the Back view and in both sections. The apron top sits 1.5 mm inside the seat, and the seat overhangs the rear face of the apron by 8.4 mm. Round 1 F01 is resolved here in LOD0. |
| J07 | Seat <-> Side aprons | load bearing | PASS | No wedge gap in the hero, Left or Right views, and the same 1.5 mm overlap by bounding boxes. Not sectioned. LOD0 only, see J16. |
| J08 | Seat <-> Back posts | housing | PASS | The seat is notched around the posts. The Y=+160 mm section shows it running into both posts, and Macro 2 shows a tight joint on top. |
| J09 | Spindles <-> Seat | socket | PASS | Spindle ends reach z 0.436 m: up to 19 mm below the seat's top edge and 13 mm above its underside. Clean entry in Macro 2. |
| J10 | Spindles <-> Crest rail | socket | PASS | Spindle tops reach z 0.7884 m, about 41 mm above the lower edge of the crest. The X=3 mm section shows the centre spindle inside the rail. The dark patch there matches the area where the two solids overlap, so it is not counted as a cavity. |
| J11 | Back posts <-> Crest rail | mortise | PASS | Post tops reach z 0.788 m, about 41 mm above the lower edge of the crest. No gap in Macro 3. Not sectioned. |
| J12 | Side rungs <-> Front legs and Back posts | socket | PASS | Both ends of each rung run into the legs and posts, with no gap or overshoot visible in any view. |
| J13 | CrossRung <-> Side rungs | socket | PASS | The cross rung ends at x 0.1929 m, on the centre line of the side rungs (0.1816 to 0.2042 m). |
| J14 | Corner braces <-> Aprons and legs | fastener | PASS | Two slotted screws enter the aprons, and a hanger bolt with a washer enters the inner corner of each leg (Macro 4 and bounding boxes). The fasteners now read clearly, which resolves round 1 F06. |
| J15 | Crest rail lamination | lamination | PASS | The crest is now one closed mesh, so there is no open slot between plies. The look of the stripe is covered in F02. |
| J16 | LOD1: Seat <-> Aprons <-> Front legs | load bearing | FAIL | Open dark band under the seat along the front apron and the right side apron, with the ends of the front apron exposed beside the legs (F01). |

### Findings

- **F01 [S1]** — `LOD1: seat against the front apron, right side apron and front leg tops (middle panel of 06_export_reimport_compare.png)`
  - *Observed*: In LOD1 a dark open band separates the seat from the front apron and from the right side apron, and the square ends of the front apron show beside the front legs. From the same camera, the FBX and GLB panels show the aprons tight under the seat and running cleanly into the legs. The LOD1 bounding box differs from LOD0 by less than 0.4 mm, so metrics.json does not reveal the problem. The panel is too small to measure the width of the gap.
  - *Impact*: The seat looks unsupported once the chair switches to LOD1, and the main load-bearing joint visibly pops at the switch. Round 1 F01 asked for LOD1 to stay closed as well, so that finding is resolved only in LOD0. Lost support in LOD1 is S1 under the gate.
  - *Fix*: The likely cause is decimation moving vertices at joints that overlap by only 1.5 mm. Reduce each part separately, and leave the seat underside and lower edge, the apron top edges and the front leg tops out of the reduction. Drop the four hidden corner braces and their fasteners from LOD1 first (1120 triangles in LOD0). In LOD1, extend the apron tops so that they sit 4 to 5 mm inside the seat. For round 3, add LOD1 close-ups of the front left corner, the right side apron and the back apron, each beside the same view of LOD0.
- **F02 [S2]** — `CrestRail: dark lamination stripe along the top edge and right end (Macro 3, hero)`
  - *Observed*: The crest is now one mesh, and the stripe appears to be part of its texture. Along the top edge in Macro 3 the borders of the stripe are stepped, and it breaks up into short light and dark dashes. In the hero it still reads as a dark slot at the right end of the crest.
  - *Impact*: The crest is the part closest to a standing viewer's eyes. At close range the stripe looks like a low-resolution texture error, so this part does not hold up to close inspection.
  - *Fix*: Unwrap the edge of the crest as a straight strip so that the stripe runs parallel to the texel rows, and give that strip more texel density. Keep the stripe an even 2 to 3 mm wide, with clean borders and a tone only slightly darker than the oak. LOD0 has just 190 triangles of headroom (7810 of 8000), so solve this in the UVs and texture rather than with added geometry. Re-render Macro 3 from the same camera.
- **F03 [S3]** — `Oak texture at close range (Macro 1, Macro 2, Macro 3)`
  - *Observed*: The growth lines are now crisp and the maps are 2048 px, so round 1 F03 no longer blocks acceptance. No pores can be made out, and the zigzag edges of the figure on the seat look slightly mechanical.
  - *Impact*: The surface reads as wood at every distance, but less clearly as oak at close range.
  - *Fix*: Add short, fine pores along the grain with matching normal and roughness detail, and soften the zigzag edges.
- **F04 [S3]** — `Evidence framing (01_hero_blind.png, all four panels of 03_clay_wire_sheet.png, 05_cross_section.png)`
  - *Observed*: The hero and the four diagnostic panels still cut off the front foot. Two views requested in round 1 are missing: the section at Y=+120 mm through both side aprons and the close-up of the X=3 mm section at the back apron.
  - *Impact*: The seating of the side aprons could be checked only from outside views and bounding boxes.
  - *Fix*: Pull the camera back until the whole chair is in frame, and add the two missing views.

## Round 3 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=4`
- **Blind Identification**: A light oak side chair for a cafe or dining room: shallow dished plank seat, curved crest rail on two raked back posts with three spindles, four tapered, splayed legs and an H-stretcher. The purpose (seating one adult) was clear at once. The dark line seen at the right end of the crest rail in round 2 is gone, the seat looks closed on its aprons, and the whole chair is in frame. The hero was opened before metrics.json and meta.json, but the task brief named the prop and included the round 2 review, so recognition was not fully blind.
- **Summary**: Both blocking findings from round 2 are resolved: the LOD1 seat now sits closed on its aprons and front legs (round 2 F01), and the jagged lamination stripe on the crest is gone (round 2 F02). No S0, S1 or S2 defect was found in the rest of the model, so the chair passes with four optional S3 items.

### Structural Review

- **fastening**: PASS - The aprons, rungs, spindles, posts and front legs are all seated in their mating part, and each corner has a brass brace with two apron screws and a hanger bolt into the leg. No fastener joins the seat to the aprons; it is held by the front leg tenons and the notches around the back posts.
- **load_path**: PASS - The seat rests on all four aprons and on the front leg tenons, and the aprons carry into the legs and posts. LOD1 shows the same closed contact in the comparison panel.
- **stability**: PASS - The centre of mass (0.000, 0.019, 0.417 m) lies inside the four-glide footprint with a stability margin of 0.210 m, and min_z is 0.000 m.
- **material_grain_direction**: PASS - Grain follows the length of the legs, posts, spindles, aprons, rungs and crest, and runs front to back on the seat.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Seat | PASS |
| P02 | Front legs (FrontLeg_L, FrontLeg_R) | PASS |
| P03 | Back posts (BackPost_L, BackPost_R) | PASS |
| P04 | Front apron (FrontApron) | PASS |
| P05 | Side aprons (SideApron_L, SideApron_R) | PASS |
| P06 | Back apron (BackApron) | PASS |
| P07 | Side rungs (SideRung_L, SideRung_R) | PASS |
| P08 | Cross rung (CrossRung) | PASS |
| P09 | Crest rail (CrestRail) | PASS |
| P10 | Spindles (Spindle_L, Spindle_C, Spindle_R) | PASS |
| P11 | Brass corner braces with screws, washers and hanger bolts (4 sets) | PASS |
| P12 | Floor glides (Glides_L, Glides_R, two glides each) | PASS |
| P13 | LOD1 mesh (whole chair) | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Glides <-> floor and leg ends | grounding | PASS | Glide bottoms at z 0.000 m, leg ends at 0.003 m, glide tops at 0.008 m: 3 mm exposed and 5 mm seated in the leg. Macro 1 shows floor contact. |
| J02 | Front legs <-> Seat | mortise | PASS | Leg tops reach z 0.440 m, 17 mm above the seat underside. No gap in the hero or Front view. Not sectioned. |
| J03 | FrontApron <-> Front legs | mortise | PASS | About 16 mm deep by bounding boxes. No gap in the hero or Front view. Not sectioned. |
| J04 | Side aprons <-> Front legs and Back posts | mortise | PASS | About 18 mm into the front legs and 17 mm into the back posts by bounding boxes. Macro 4 shows two aprons running cleanly into one leg. |
| J05 | BackApron <-> Back posts | mortise | PASS | About 14.5 mm into each post by bounding boxes. No gap in the Back view. Not sectioned this round. |
| J06 | Seat <-> BackApron | load bearing | PASS | The apron top now sits 4.5 mm inside the seat (1.5 mm in round 2). The X=3 mm section and the Back view show the joint closed. |
| J07 | Seat <-> Side aprons | load bearing | PASS | Same 4.5 mm overlap by bounding boxes. The Y=+120 mm section shows both side aprons closed against the seat. |
| J08 | Seat <-> Back posts | housing | PASS | The seat is notched around the posts. Macro 2 shows a tight joint on top, with the post continuing below the seat. Not sectioned this round. |
| J09 | Spindles <-> Seat | socket | PASS | Spindle ends reach z 0.436 m: up to 19 mm below the seat's top edge and 13 mm above its underside. Clean entry in Macro 2. |
| J10 | Spindles <-> Crest rail | socket | PASS | Spindle tops reach z 0.7884 m, about 41 mm above the lowest point of the crest. The X=3 mm section shows the centre spindle inside the rail. The dark patch there matches the area where the two solids overlap, and a similar dark strip shows where the front apron overlaps the seat, so it is not counted as a cavity. |
| J11 | Back posts <-> Crest rail | mortise | PASS | Post tops reach z 0.788 m, about 41 mm above the lowest point of the crest. No gap in Macro 3. Not sectioned. |
| J12 | Side rungs <-> Front legs and Back posts | socket | PASS | Both ends of each rung run into the legs and posts, with no gap or overshoot visible in any view. |
| J13 | CrossRung <-> Side rungs | socket | PASS | The cross rung ends at x 0.1929 m, on the centre line of the side rungs (0.1816 to 0.2042 m). |
| J14 | Corner braces <-> Aprons and legs | fastener | PASS | Two slotted screws enter the aprons, and a hanger bolt with a washer enters the inner corner of the leg (Macro 4). Bounding boxes show the same layout at all four corners. |
| J15 | LOD1: Seat <-> Aprons <-> Front legs | load bearing | PASS | The dark band from round 2 is gone. In the comparison panel the seat sits closed on the front apron and the right side apron, and the front leg tops look the same as in the FBX and GLB panels. The panel is small, see F03. |

### Findings

- **F01 [S3]** — `Oak texture at close range (Macro 1, Macro 2, Macro 3)`
  - *Observed*: No pores can be made out, and the growth lines on the seat have slightly mechanical zigzag edges. This is unchanged from round 2 (F03 there).
  - *Impact*: The surface reads as wood at every distance, but less clearly as oak at close range.
  - *Fix*: Add short, fine pores along the grain with matching normal and roughness detail, and soften the zigzag edges.
- **F02 [S3]** — `CrestRail: rounded right end (Macro 3)`
  - *Observed*: The growth lines ripple and bunch together as they wrap over the rounded end, where a real crest rail would show end grain.
  - *Impact*: It is noticeable mainly at close range and reads as wood figure rather than as a texture error, so it does not block acceptance.
  - *Fix*: Map the end faces of the crest to an end-grain patch, or calm the waves in the grain over the last 20 to 30 mm.
- **F03 [S3]** — `Evidence coverage (06_export_reimport_compare.png, 03_clay_wire_sheet.png)`
  - *Observed*: The framing is fixed and the Y=+120 mm section was added, but the LOD1 close-ups requested in round 2 are not among the six evidence sheets. LOD1 appears only in one panel about 440 px wide. The normals panel shows one camera angle, so the back apron and the corner braces do not appear in it.
  - *Impact*: The round 2 gap was visible in this same panel and is now gone, so the fix is confirmed at that scale. A gap thinner than one pixel, roughly 3 mm, could still be missed.
  - *Fix*: Add LOD1 close-ups of the front left corner, the right side apron and the back apron, each beside the same view of LOD0, and add a normals view from below and behind.
- **F04 [S3]** — `meta.json, description_ja`
  - *Observed*: The Japanese text (後脚を欠き込んで) says that the back legs are notched. The English text says that the seat is notched around the back posts, which is what the model shows.
  - *Impact*: Japanese readers get the joint the wrong way round. The model itself is not affected.
  - *Fix*: Change 後脚を欠き込んで to 後脚に合わせて欠き込んで.
