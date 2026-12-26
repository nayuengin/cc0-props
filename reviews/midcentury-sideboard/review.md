# Independent Adversarial 3D Review — `midcentury-sideboard`

- **Final Verdict**: **PASS** (Round 10)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=2`, `S2=4`, `S3=1`
- **Blind Identification**: A mid-century modern walnut sideboard (credenza) for household storage: two sliding slatted doors on the left, three drawers with brass bar pulls on the right, and splayed, tapered legs with brass ferrules. Object and purpose were clear at once, before meta.json was opened.
- **Summary**: REJECT: LOD1 leaves both tambour doors partly open, and several load-bearing joints only touch face to face with no seat or fastener. The sideboard is instantly recognisable and stands correctly, but the random dark slat pattern, blurred and rippled walnut, and faceted brass hardware also fall short of close-up quality.

### Structural Review

- **fastening**: FAIL - Cross rails, drawer runners, shelf cleats, drawer fronts and the underframe-to-case joint have zero overlap and no fasteners. The only fasteners in the parts list are the 11 back-panel screws.
- **load_path**: FAIL - The main path from case to underframe, legs, ferrules, glides and floor is continuous in compression. The shelf and drawers, however, hang on cleats and runners that are only stuck to vertical faces.
- **stability**: PASS - The centre of mass is at x=0.081, y=0.002, inside the leg footprint with a 0.183 m margin, and the prop is grounded at z=0.
- **material_grain_direction**: PASS - Grain runs lengthwise on the top, vertically on the sides so that it wraps the mitres, and horizontally on the drawer fronts and back.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Case geometry: mitred top, bottom and sides | PASS |
| P02 | Divider | PASS |
| P03 | Back panel and 11 screws | PASS |
| P04 | Shelf | PASS |
| P05 | Shelf cleats | FAIL |
| P06 | Brass track liners | PASS |
| P07 | Front, back and side aprons | PASS |
| P08 | Cross rails | FAIL |
| P09 | Legs | PASS |
| P10 | Brass ferrules and floor glides | PASS |
| P11 | Door frames: stiles, rails, tenons and tongues | PASS |
| P12 | Tambour panels, front and rear door | FAIL |
| P13 | Recessed finger pulls | FAIL |
| P14 | Drawer front geometry and 3 mm reveals | PASS |
| P15 | Drawer boxes | PASS |
| P16 | Drawer runners | FAIL |
| P17 | Bar pulls: bars and collared posts | FAIL |
| P18 | Walnut finish on all wood parts | FAIL |
| P19 | LOD1 mesh | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Glides <-> floor | grounding | PASS | Glide bottoms are at z=0.000 and Macro 4 shows contact. |
| J02 | Legs <-> ferrules | socket | PASS | Legs run about 11 mm into the ferrules (z 0.036 to 0.047). |
| J03 | Ferrules <-> glides | seat | PASS | They overlap by 0.2 mm and Macro 4 shows no gap. |
| J04 | Aprons <-> legs | tenon | PASS | Apron ends reach the leg axis, about 20 mm deep. |
| J05 | Cross rails <-> front and back aprons | tenon | FAIL | Rails stop at y=+/-0.130, exactly on the apron faces. Zero overlap, no fastener. See F02. |
| J06 | Aprons and legs <-> case bottom | bearing and fastener | FAIL | Both sides stop at z=0.255. The case bears on the frame, but no seat, screw or block holds it. See F02. |
| J07 | Case top/bottom <-> case sides | miter | PASS | Macro 1 shows a true mitre line. The parts list has no spline, so internal reinforcement is not shown. |
| J08 | Divider <-> case top and bottom | dado | PASS | Housed 6 mm at each end (z 0.271 and 0.744). |
| J09 | Back panel <-> case | rebate and screws | PASS | The panel sits about 11.7 mm into the rebate. The screws are too short, see F07. |
| J10 | Shelf <-> shelf cleats | bearing | PASS | The shelf rests on 15 mm wide cleats at z=0.500. |
| J11 | Shelf cleats <-> case side and divider | dado or fastener | FAIL | Cleats stop at x=-0.688 and x=0.242, flush with the faces they hang on. See F02. |
| J12 | Drawer boxes <-> runners | sliding seat | PASS | Each box rests on its runners with 14 mm of overlap per side. |
| J13 | Drawer runners <-> divider and case side | dado or fastener | FAIL | Runners only touch the faces at x=0.260 and x=0.688. See F02. |
| J14 | Drawer fronts <-> drawer boxes | groove or fastener | FAIL | Fronts end and boxes start at y=-0.170. Zero overlap, no screws. See F02. |
| J15 | Pull posts <-> drawer fronts | collar and socket | PASS | Posts run 14 mm into the 20 mm fronts and have collars at the surface. |
| J16 | Pull bars <-> posts | socket | PASS | Both posts of every pull reach the bar axis at y=-0.2125. |
| J17 | Door rails <-> stiles | mortise and tenon | PASS | Tenons run 14 mm into the stiles. |
| J18 | Tambour panels <-> door frames | groove | PASS | Housed 6 mm on all sides in LOD0. LOD1 fails, see F01. |
| J19 | Door tongues <-> tracks | sliding track | PASS | Bottom tongues sit in the brass liners and top tongues run 5 mm into the top groove. |
| J20 | Finger pulls <-> door stiles | recessed pocket | PASS | Set into a real pocket with a 1.2 mm lip. |

### Findings

- **F01 [S1]** — `LOD1 re-import, both tambour doors (06_export_reimport_compare.png)`
  - *Observed*: LOD1 (4,288 tris) has lost parts of both tambour panels. The left third of the front door is open, and the dark interior and shelf edge show through it. The left part of the rear door is also open, with only a few thin slats left. The LOD0 FBX and the GLB (6,668 tris) show both panels closed.
  - *Impact*: When the LOD switches, the closed doors turn into broken, see-through ones. LOD1 does not match the authored shape, so check 9 fails.
  - *Fix*: If LOD1 is made by decimation, keep the tambour panels out of it. Build a separate closed LOD1 panel for each door, either with about half the slats or as a flat slab that uses the normal map, and keep it seated 6 mm in the frame. Take the reduction from the legs, ferrules, pulls and screws, and aim for about half of LOD0. Re-import LOD1 and confirm that the interior is not visible through either door.
- **F02 [S1]** — `Cross rails, drawer runners, shelf cleats, drawer fronts and underframe-to-case joint (metrics.json bounding boxes, 05_cross_section.png, underside view)`
  - *Observed*: These load-bearing parts only touch face to face, with zero overlap and no fastener. Cross rails end at y=+/-0.130, on the inner faces of the front and back aprons. Runners stop at x=0.260 on the divider and x=0.688 on the case side. Shelf cleats stop at x=-0.688 on the case side and x=0.242 on the divider. Drawer boxes start at y=-0.170, where the drawer fronts end. Aprons and legs stop at z=0.255, the underside of the case bottom.
  - *Impact*: The shelf and drawers hang on glue-only faces, pulling a handle loads a glue-only joint, and the case is not attached to its base. This is the surface-glued load-bearing joint that the gate rejects.
  - *Fix*: Run the cleats and runners 4-5 mm into dadoes in the case side and divider, or add countersunk screws. Give the cross rails 8-10 mm stub tenons into the aprons. Run the drawer boxes 5-6 mm into a groove in the back of each front, or add screws from inside the box. Fix the case to the underframe with screws through the cross rails or with corner blocks, visible from below.
- **F03 [S2]** — `Both tambour panels (01 hero, 02 front view, 04 Macro 1 and Macro 2)`
  - *Observed*: The grooves appear evenly spaced but are not coloured consistently. Some groove floors are dark grey, while neighbouring ones are wood-brown with only a thin shadow line. The result is a random barcode pattern of clumped dark stripes, visible even in the front view.
  - *Impact*: The slatted doors are the main feature of the front, and they read as a texture error instead of a regular run of slats.
  - *Fix*: Give every groove floor the same dark backing and every slat the wood finish. The likely cause is that the groove floors are only one or two texels wide in the atlas. Stack the UVs of the identical slats and grooves, and give them wider islands with enough padding. Confirm in the front view that the dark lines are evenly spaced across both doors.
- **F04 [S2]** — `Drawer fronts, door frames and case (04 Macro 1 to Macro 3)`
  - *Observed*: At close range the walnut is a soft brown blur. The drawer front in Macro 3 shows smeared bands with no pores or crisp grain lines. One 1024 px atlas covers 85 parts, including hidden faces. Assuming even packing, that is roughly 4 mm per texel (reviewer estimate).
  - *Impact*: The wood does not hold up at arm's length, which is a normal viewing distance for furniture.
  - *Fix*: Aim for about 1.5 mm per texel or finer on visible faces. Shrink the UVs of hidden faces (case and drawer-box interiors, tenons, tongues, runners, back panel), stack repeated parts, and use a 2048 px atlas if that is not enough. Add fine pores and sharper grain lines to the albedo and roughness.
- **F05 [S2]** — `Case sides and top (01 hero, 02 left view, 04 Macro 1)`
  - *Observed*: The surface relief is far too strong. In Macro 1 the left side has deep, wavy vertical ripples like bark. The left view reads as corrugated board and does not match the right side. In the hero, the highlight on the right end of the top looks rippled.
  - *Impact*: Finished walnut furniture should be flat, with only fine pores. The relief makes the panels look like bark or corrugated board and hides the clean lines of the design.
  - *Fix*: Cut the wood normal strength by roughly 70-80 percent, remove the broad low-frequency waves, and keep only fine pores along the grain. Carry the wood figure in the albedo and roughness instead. Re-check both sides and the top under a raking light.
- **F06 [S2]** — `Bar-pull collars and finger pulls (04 Macro 3)`
  - *Observed*: The curves of the brass hardware show flat sides. The post collars are ten-sided: Macro 3 shows the corners, and their 16.4 x 15.6 mm bounding box matches a regular decagon. The rounded corners of the finger pulls are made of roughly three flats each.
  - *Impact*: The brass hardware is the main accent of the piece, and it looks low-poly at arm's length.
  - *Fix*: Use 16-20 sides for the collars and at least 6 segments per 90 degrees on the finger-pull corners. There are 1,332 triangles left before the 8,000 limit, and the 11 back screws use 484 triangles that can be reduced if more are needed.
- **F07 [S3]** — `Back_Screw_0 to Back_Screw_10 (metrics.json)`
  - *Observed*: The screws span y=0.2100 to 0.2156, while the back panel spans y=0.206 to 0.214. They end inside the panel and never reach the case.
  - *Impact*: The screws hold nothing. The panel is still seated in its rebate and the fault is not visible from outside.
  - *Fix*: Extend the shanks to about y=0.190 so that they enter the rebate shoulder and the divider.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=1`
- **Blind Identification**: A mid-century modern walnut sideboard (credenza) for household storage: two sliding slatted doors on the left, three drawers with brass bar pulls on the right, and four splayed, tapered legs with brass tips. Object and purpose were clear from the hero image alone, before metrics.json and meta.json were opened. The task text had already named the prop, so this confirms that the image matches and is not a true blind test.
- **Summary**: REJECT: The round 1 problems with LOD1, load-bearing joints, slat colouring, faceted brass and short screws (F01, F02, F03, F06, F07) are fixed, and no S0 or S1 defect was found. The walnut finish still fails at close range, because flat panels look corrugated (round 1 F05, now on more surfaces) and the grain is blurred and blocky with no pores (round 1 F04).

### Structural Review

- **fastening**: PASS - All five joints that failed in round 1 now have 5-9 mm of seating or screws. This was checked from the bounding boxes in metrics.json, because the case screws are too small to make out in the underside view.
- **load_path**: PASS - Drawers and shelf bear on housed runners and cleats, then on the case, underframe, legs, ferrules, glides and floor. The case is also screwed to the underframe.
- **stability**: PASS - The centre of mass is at x=0.064, y=-0.008, inside the leg footprint with a 0.177 m margin, and the prop is grounded at z=0.
- **material_grain_direction**: PASS - Grain runs lengthwise on the top, vertically on the sides, stiles and slats, and horizontally on the rails, drawer fronts and back. The quality of the finish fails separately under F01 and F02.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Case geometry: mitred top, bottom and sides | PASS |
| P02 | Divider | PASS |
| P03 | Back panel and 11 screws | PASS |
| P04 | Shelf | PASS |
| P05 | Shelf cleats | PASS |
| P06 | Brass track liners | PASS |
| P07 | Front, back and side aprons | PASS |
| P08 | Cross rails | PASS |
| P09 | Leg geometry | PASS |
| P10 | Brass ferrules and floor glides | PASS |
| P11 | Door frame geometry: stiles, rails, tenons and tongues | PASS |
| P12 | Tambour panels, front and rear door | PASS |
| P13 | Recessed finger pulls | PASS |
| P14 | Drawer front geometry and 3 mm reveals | PASS |
| P15 | Drawer boxes | PASS |
| P16 | Drawer runners | PASS |
| P17 | Bar pulls: bars, posts and 18-sided collars | PASS |
| P18 | Walnut finish on all wood parts | FAIL |
| P19 | LOD1 mesh | PASS |
| P20 | Dark canvas backing behind both tambours | PASS |
| P21 | Four case-to-underframe screws | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Glides <-> floor | grounding | PASS | Glide bottoms are at z=0.000 and Macro 4 shows contact. |
| J02 | Legs <-> ferrules | socket | PASS | Legs run about 11 mm into the ferrules (z 0.036 to 0.047). |
| J03 | Ferrules <-> glides | seat | PASS | They overlap by 0.2 mm and Macro 4 shows no gap. |
| J04 | Aprons <-> legs | tenon | PASS | Apron ends run about 20 mm into the legs. |
| J05 | Cross rails <-> front and back aprons | tenon | PASS | Fixed since round 1. Rails now reach y=+/-0.139, 9 mm into the aprons. |
| J06 | Underframe <-> case bottom | bearing and fastener | PASS | Fixed since round 1. The case bears on the frame at z=0.255, and four screws run through the cross rails and 12 mm into the 22 mm case bottom. |
| J07 | Case top/bottom <-> case sides | miter | PASS | Macro 1 shows a true mitre line. The parts list has no spline, so internal reinforcement is not shown. |
| J08 | Divider <-> case top and bottom | dado | PASS | Housed 6 mm at each end (z 0.271 and 0.744). |
| J09 | Back panel <-> case and divider | rebate and screws | PASS | The panel sits about 11.7 mm into the rebate. The screws now run 16 mm past the panel into the case and divider, which fixes round 1 F07. |
| J10 | Shelf <-> shelf cleats | bearing | PASS | The shelf rests on 15 mm of cleat at each end, at z=0.500. |
| J11 | Shelf cleats <-> case side and divider | dado | PASS | Fixed since round 1. Both cleats are housed 5 mm (x=-0.693 and x=0.247). |
| J12 | Drawer boxes <-> runners | sliding seat | PASS | Each box rests on its runners with 10 mm of overlap per side. |
| J13 | Drawer runners <-> divider and case side | dado | PASS | Fixed since round 1. All six runners are housed 5 mm (x=0.255 and x=0.693). |
| J14 | Drawer fronts <-> drawer boxes | groove | PASS | Fixed since round 1. The boxes run 5.5 mm into the backs of the fronts. |
| J15 | Pull posts <-> drawer fronts | collar and through-bolt | PASS | Posts pass through the full 20 mm front and have collars at the surface. |
| J16 | Pull bars <-> posts | socket | PASS | Both posts of every pull reach the bar axis at y=-0.2125. |
| J17 | Door rails <-> stiles | mortise and tenon | PASS | Tenons run 14 mm into the stiles. |
| J18 | Tambour panels <-> door frames | groove | PASS | Housed 6 mm on the outer edges. Both panels are also closed in the LOD1 re-import, which fixes round 1 F01. |
| J19 | Door tongues <-> tracks | sliding track | PASS | Bottom tongues sit in the brass liners and top tongues run 5 mm into the top groove. |
| J20 | Finger pulls <-> door stiles | recessed pocket | PASS | Set 10 mm deep into a real pocket in the 18 mm stile, with a 1.2 mm lip. |
| J21 | Tambour canvas <-> door frames | groove | PASS | New part. Housed 4 mm in the stiles and rails. |
| J22 | Track liners <-> case bottom | recessed groove | PASS | Liners sit 6.5 mm below the top face of the case bottom, and Macro 2 shows the front one in its groove. |

### Findings

- **F01 [S2]** — `Case sides, top, door frames and drawer fronts (04 Macro 1 to Macro 3, 01 hero)`
  - *Observed*: Round 1 F05 is not resolved, and the effect has spread. In Macro 1 the left side is covered in regular vertical ribs, and the top now has broad ridges as well. The highlight along the top's mitred edge breaks into separate blobs where the ridges meet it. In Macro 3 the drawer front has about 14 horizontal ribs, roughly 10 mm apart (reviewer estimate). Each rib fades from light to dark and stops at a hard edge, like overlapping boards. In the round 1 macros the top and door frames still looked flat. The ribs also show in the hero, on the right side and the two lower drawer fronts.
  - *Impact*: These should be flat walnut panels, but they read as corrugated board or siding. The ribs are close in size to the real door slats, so the contrast between slatted doors and a plain case, which the design depends on, is lost.
  - *Fix*: Take the broad growth-ring bands out of the bump or height input completely, and keep only fine pores there at about a fifth of the current strength. In the albedo, replace the light-to-dark ramps with thin, low-contrast grain lines at irregular spacing. Re-render Macro 1 and Macro 3: the top, sides and drawer fronts must look flat under raking light, and only the door slats should read as ribs.
- **F02 [S2]** — `Drawer fronts, door frames, case and legs (04 Macro 1 to Macro 4)`
  - *Observed*: Round 1 F04 is not resolved, although the atlas is now 2048 px. None of the macros shows pores or crisp grain lines, only soft brown bands. In Macro 3 the band edges on the drawer front break into small stair steps, and in Macro 4 the grain on the leg is visibly blocky. The steps are about 2-3 mm in size (reviewer estimate from part sizes in the image).
  - *Impact*: At arm's length, a normal viewing distance for furniture, the wood looks like an enlarged low-resolution texture.
  - *Fix*: Give the visible faces more of the atlas. Shrink the islands of hidden or rarely seen faces (case interior, drawer boxes, runners, tenons, tongues, back panel) and stack repeated parts such as legs, ferrules, collars, screws and tambour halves. Aim for 1.5 mm per texel or finer on the top, sides, drawer fronts, door frames and legs. Align the leg and drawer-front islands with the pixel grid so that the grain follows the texel rows, which reduces the stair steps. Then add fine pores and thin grain lines to the albedo and roughness.
- **F03 [S3]** — `LOD1 mesh (metrics.json, 06_export_reimport_compare.png)`
  - *Observed*: LOD1 looks complete from the one angle shown, but it has 5,354 triangles against 7,580 in LOD0, which is 71 percent.
  - *Impact*: The shape is correct, but switching to LOD1 saves only 29 percent of the triangles.
  - *Fix*: Leave the back screws, case screws and door tenons out of LOD1, and simplify the collars, finger pulls, ferrules and legs. Aim for about 3,800 triangles, and keep the closed tambour panels and the floor glides.

## Round 3 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=1`
- **Blind Identification**: A mid-century walnut sideboard (credenza) for household storage, with two sliding slatted doors on the left, three drawers with brass bar pulls on the right, and four splayed, tapered legs with brass tips. The object and its purpose were clear from the hero image alone, before metrics.json and meta.json were opened. The task text had already named the prop, so this confirms that the image matches the name and is not a true blind test.
- **Summary**: REJECT: the walnut finish still fails at close range, because it has only wide, blurred colour bands with no visible grain lines or pores (round 2 F02, and the colour half of round 2 F01). The raised ribs and blocky steps from round 2 are gone, and no geometry, joint, support or export defect was found, so only the walnut maps and their UV layout need another pass.

### Structural Review

- **fastening**: PASS - The runners, cleats, divider, aprons, cross rails, door rails and drawer boxes are all housed or tenoned by 5 mm or more, and the case is screwed to the underframe. This was checked from the bounding boxes in metrics.json, because the case screws are too small to make out in the underside view.
- **load_path**: PASS - Drawers and shelf bear on housed runners and cleats, then on the case, underframe, legs, ferrules, glides and floor.
- **stability**: PASS - The centre of mass is at x=0.064, y=-0.008, inside the leg footprint with a 0.177 m margin, and the prop is grounded at z=0.
- **material_grain_direction**: PASS - The bands run lengthwise on the top, vertically on the sides and door stiles, and horizontally on the door rails, drawer fronts and back. The quality of the finish fails separately under F01.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Case geometry: mitred top, bottom and sides | PASS |
| P02 | Divider | PASS |
| P03 | Back panel and 11 screws | PASS |
| P04 | Shelf | PASS |
| P05 | Shelf cleats | PASS |
| P06 | Brass track liners | PASS |
| P07 | Front, back and side aprons | PASS |
| P08 | Cross rails | PASS |
| P09 | Leg geometry | PASS |
| P10 | Brass ferrules and floor glides | PASS |
| P11 | Door frame geometry: stiles, rails, tenons and tongues | PASS |
| P12 | Tambour panels, front and rear door | PASS |
| P13 | Recessed finger pulls | PASS |
| P14 | Drawer front geometry and 3 mm reveals | PASS |
| P15 | Drawer boxes | PASS |
| P16 | Drawer runners | PASS |
| P17 | Bar pulls: bars, posts and collars | PASS |
| P18 | Walnut finish on all wood parts | FAIL |
| P19 | LOD1 mesh | PASS |
| P20 | Dark canvas backing behind both tambours | PASS |
| P21 | Four case-to-underframe screws | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Glides <-> floor | grounding | PASS | All glide bottoms are at z=0.000, and Macro 4 shows one resting on the floor. |
| J02 | Legs <-> ferrules | socket | PASS | Legs run about 11 mm into the ferrules (z 0.036 to 0.047). |
| J03 | Ferrules <-> glides | seat | PASS | They overlap by 0.2 mm, and Macro 4 shows no gap. |
| J04 | Aprons <-> legs | tenon | PASS | Apron ends run about 20 mm into the legs. |
| J05 | Cross rails <-> front and back aprons | tenon | PASS | Rails reach y=+/-0.139, which is 9 mm into the aprons. |
| J06 | Underframe <-> case bottom | bearing and fastener | PASS | The case bears on the frame at z=0.255. Four screws run up through the cross rails and 12 mm into the 22 mm case bottom. |
| J07 | Case top/bottom <-> case sides | miter | PASS | Macro 1 shows a true mitre line at the front corner. No spline is listed in metrics.json, so any internal reinforcement is not shown. |
| J08 | Divider <-> case top and bottom | dado | PASS | Housed 6 mm at each end (z 0.271 and 0.744). |
| J09 | Back panel <-> case and divider | rebate and screws | PASS | The panel sits 11.7 mm into the rebate, and the screws run 16 mm past it into the case and divider. |
| J10 | Shelf <-> shelf cleats | bearing | PASS | The shelf rests on 15 mm of cleat at each end, at z=0.500. |
| J11 | Shelf cleats <-> case side and divider | dado | PASS | Both cleats are housed 5 mm (x=-0.693 and x=0.247). |
| J12 | Drawer boxes <-> runners | sliding seat | PASS | Each box rests on its two runners, with 10 mm of overlap per side. |
| J13 | Drawer runners <-> divider and case side | dado | PASS | All six runners are housed 5 mm (x=0.255 and x=0.693). |
| J14 | Drawer fronts <-> drawer boxes | groove | PASS | The boxes run 5.5 mm into the backs of the fronts. |
| J15 | Pull posts <-> drawer fronts | collar and through-bolt | PASS | Posts pass through the full 20 mm front, and each has a collar at the surface. |
| J16 | Pull bars <-> posts | socket | PASS | Both posts of every pull reach the bar axis at y=-0.2125. |
| J17 | Door rails <-> stiles | mortise and tenon | PASS | Tenons run 14 mm into the stiles. |
| J18 | Tambour panels <-> door frames | groove | PASS | Housed 6 mm on the outer edges. Both panels are also closed in the LOD1 re-import. |
| J19 | Door tongues <-> tracks | sliding track | PASS | Bottom tongues sit inside the brass liners. Top tongues reach 5 mm above the underside of the case top, but the section view is too small to show the groove itself. |
| J20 | Finger pulls <-> door stiles | recessed pocket | PASS | Set 10 mm deep in the 18 mm stile, with a 1.2 mm lip on the surface. |
| J21 | Tambour canvas <-> door frames | groove | PASS | Housed 4 mm in the stiles and rails. |
| J22 | Track liners <-> case bottom | recessed groove | PASS | Liners sit 6.5 mm below the top face of the case bottom, and Macro 2 shows the front one in its groove. |

### Findings

- **F01 [S2]** — `All visible walnut: case sides and top, drawer fronts, door frames and legs (04 Macro 1 to Macro 4)`
  - *Observed*: Round 2 F02 is not resolved, and round 2 F01 is only partly resolved. The raised ribs are gone: the highlight along the mitred top edge in Macro 1 is now unbroken, and the drawer front in Macro 3 looks flat. The blocky steps are also no longer visible. What remains is the colour pattern, which is still made of wide, blurred light and dark bands. No macro shows separate grain lines or pores, only a faint speckle. On the left side in Macro 1 the bands look like soft folds in a curtain. In Macro 3 the drawer front looks out of focus next to the sharp brass pull. In Macro 4 the leg is an almost even brown that could be painted plastic.
  - *Impact*: At arm's length, where someone would stand to look at the drawers, the walnut looks like an enlarged low-resolution texture, and the flat side panel can be mistaken for a fluted one. Walnut is the main material of this prop, so the whole piece looks unfinished up close.
  - *Fix*: Change only the walnut maps and the UV layout, and keep the geometry and the current bump settings. (1) In the albedo and roughness, replace the wide soft bands with thin dark grain lines, 1 to 2 texels wide at irregular 3 to 12 mm spacing, running along the grain. Add short pore dashes about 1 texel wide and 4 to 8 texels long. Keep any remaining broad colour variation faint. (2) Give the visible faces more of the 2048 px atlas. Put the case interior, drawer boxes, runners, tenons, tongues and back panel at half scale or less, and stack the four legs. The top, sides, drawer fronts, door frames and legs should reach 1.5 mm per texel or finer; about 1.3 mm looks achievable (reviewer estimate from the part sizes, assuming 60 percent packing). (3) Re-render Macros 1, 3 and 4. Separate grain lines must be visible on the drawer front and the leg, and the left side must look flat.
- **F02 [S3]** — `LOD1 mesh (metrics.json, 06_export_reimport_compare.png)`
  - *Observed*: Unchanged from round 2. LOD1 looks complete from the one angle shown, but it has 5,354 triangles against 7,580 in LOD0, which is 71 percent.
  - *Impact*: The shape is correct, but switching to LOD1 saves only 29 percent of the triangles.
  - *Fix*: Optional. Leave the back screws, case screws and door tenons out of LOD1, and simplify the collars, pull bars, finger pulls, ferrules, legs and slats. About 4,000 triangles is a realistic target (reviewer estimate from the parts list). Keep the closed tambour panels and the floor glides.

## Round 4 — REJECT

- **Reviewed At**: `2026-12-26T01:01:11.458763+00:00`
- **Severity**: `S0=1`, `S1=5`, `S2=0`, `S3=0`
- **Blind Identification**: A low wooden sideboard with two vertically fluted sliding fronts, a stack of three drawers on the right, gold-toned pull handles and four splayed legs with bright ferrules.
- **Summary**: The silhouette, drawer reveals, wood and brass finishes survive reimport. Both primary exports have 7,580 triangles and the reduced mesh has 5,354. Sections through the GLB expose uncut wood, open miters and solid overlapping fittings. All 99 part bounds match the export. The contact audit covers 204 bounding-box candidates, four floor contacts and the bypass gap. Coordinates use millimeters with Z up and the front at negative Y.

### Structural Review

- **fastening**: Back screws reach 16 mm past the panel and four base screws enter the bottom by 12 mm. The upper and lower door tracks are real channels. Leg and rail connections fail in section, and loose tenons have no receiving mortises.
- **load_path**: Drawer boxes rest on paired runners and the shelf rests on two cleats. Their attachments to the case require housings. The case bears on the underframe, but the four triple intersections prevent physical assembly and restraint at the legs.
- **stability**: All four glides reach Z = 0. The support hull spans X = +/-582 and Y = +/-183.64 mm. Using solid volumes at 650 kg/m3 for wood and 8500 for metal gives a nominal projected center at (58.87, -7.33) and a 176.31 mm static margin. Adding 10 kg at (700, -218) leaves 139.87 mm. Overlapping volumes make this an estimate only.
- **material_grain_direction**: The albedo follows X along the top, shelf, long aprons and drawer faces, Y on the short rails and Z on the stiles and side panels. The four leg UV directions follow the splay. Pulls and ferrules have a reflective finish distinct from the wood.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Case_Top | FAIL F2, F3 |
| P002 | Case_Bottom | FAIL F1, F2, F3 |
| P003 | Case_Left | FAIL F2, F3 |
| P004 | Case_Right | FAIL F2, F3 |
| P005 | Divider | FAIL F3 |
| P006 | Back_Panel | PASS |
| P007 | Shelf | PASS |
| P008 | Shelf_Cleat_L | FAIL F3 |
| P009 | Shelf_Cleat_R | FAIL F3 |
| P010 | Track_Liner_0 | PASS |
| P011 | Track_Liner_1 | PASS |
| P012 | Back_Screw_0 | PASS |
| P013 | Back_Screw_1 | PASS |
| P014 | Back_Screw_2 | FAIL F3 |
| P015 | Back_Screw_3 | PASS |
| P016 | Back_Screw_4 | PASS |
| P017 | Back_Screw_5 | PASS |
| P018 | Back_Screw_6 | FAIL F3 |
| P019 | Back_Screw_7 | PASS |
| P020 | Back_Screw_8 | PASS |
| P021 | Back_Screw_9 | PASS |
| P022 | Back_Screw_10 | PASS |
| P023 | Apron_Front | FAIL F1 |
| P024 | Apron_Back | FAIL F1 |
| P025 | Apron_Left | FAIL F1 |
| P026 | Cross_Rail_Left | FAIL F1 |
| P027 | Case_Screw_Left_Front | PASS |
| P028 | Case_Screw_Left_Back | PASS |
| P029 | Apron_Right | FAIL F1 |
| P030 | Cross_Rail_Right | FAIL F1 |
| P031 | Case_Screw_Right_Front | PASS |
| P032 | Case_Screw_Right_Back | PASS |
| P033 | Leg_FL | FAIL F1, F6 |
| P034 | Ferrule_FL | FAIL F6 |
| P035 | Glide_FL | PASS |
| P036 | Leg_FR | FAIL F1, F6 |
| P037 | Ferrule_FR | FAIL F6 |
| P038 | Glide_FR | PASS |
| P039 | Leg_BL | FAIL F1, F6 |
| P040 | Ferrule_BL | FAIL F6 |
| P041 | Glide_BL | PASS |
| P042 | Leg_BR | FAIL F1, F6 |
| P043 | Ferrule_BR | FAIL F6 |
| P044 | Glide_BR | PASS |
| P045 | Door_Front_Tambour_L | FAIL F4 |
| P046 | Door_Front_Tambour_R | FAIL F4 |
| P047 | Door_Front_Tambour_Canvas | FAIL F4 |
| P048 | Door_Front_Stile_L | FAIL F4 |
| P049 | Door_Front_Stile_R | FAIL F4 |
| P050 | Door_Front_Rail_Bottom | FAIL F4 |
| P051 | Door_Front_Tenon_Bottom_L | FAIL F4 |
| P052 | Door_Front_Tenon_Bottom_R | FAIL F4 |
| P053 | Door_Front_Rail_Top | FAIL F4 |
| P054 | Door_Front_Tenon_Top_L | FAIL F4 |
| P055 | Door_Front_Tenon_Top_R | FAIL F4 |
| P056 | Door_Front_Tongue_Bottom | FAIL F4 |
| P057 | Door_Front_Tongue_Top | FAIL F4 |
| P058 | Door_Front_Finger_Pull | PASS |
| P059 | Door_Rear_Tambour_L | FAIL F4 |
| P060 | Door_Rear_Tambour_R | FAIL F4 |
| P061 | Door_Rear_Tambour_Canvas | FAIL F4 |
| P062 | Door_Rear_Stile_L | FAIL F4 |
| P063 | Door_Rear_Stile_R | FAIL F4 |
| P064 | Door_Rear_Rail_Bottom | FAIL F4 |
| P065 | Door_Rear_Tenon_Bottom_L | FAIL F4 |
| P066 | Door_Rear_Tenon_Bottom_R | FAIL F4 |
| P067 | Door_Rear_Rail_Top | FAIL F4 |
| P068 | Door_Rear_Tenon_Top_L | FAIL F4 |
| P069 | Door_Rear_Tenon_Top_R | FAIL F4 |
| P070 | Door_Rear_Tongue_Bottom | FAIL F4 |
| P071 | Door_Rear_Tongue_Top | FAIL F4 |
| P072 | Door_Rear_Finger_Pull | PASS |
| P073 | Drawer_0_Front | FAIL F5 |
| P074 | Drawer_0_Box | FAIL F5 |
| P075 | Drawer_0_Runner_L | FAIL F3 |
| P076 | Drawer_0_Runner_R | FAIL F3 |
| P077 | Drawer_0_Bar | PASS |
| P078 | Drawer_0_Post_L | FAIL F5 |
| P079 | Drawer_0_Collar_L | PASS |
| P080 | Drawer_0_Post_R | FAIL F5 |
| P081 | Drawer_0_Collar_R | PASS |
| P082 | Drawer_1_Front | FAIL F5 |
| P083 | Drawer_1_Box | FAIL F5 |
| P084 | Drawer_1_Runner_L | FAIL F3 |
| P085 | Drawer_1_Runner_R | FAIL F3 |
| P086 | Drawer_1_Bar | PASS |
| P087 | Drawer_1_Post_L | FAIL F5 |
| P088 | Drawer_1_Collar_L | PASS |
| P089 | Drawer_1_Post_R | FAIL F5 |
| P090 | Drawer_1_Collar_R | PASS |
| P091 | Drawer_2_Front | FAIL F5 |
| P092 | Drawer_2_Box | FAIL F5 |
| P093 | Drawer_2_Runner_L | FAIL F3 |
| P094 | Drawer_2_Runner_R | FAIL F3 |
| P095 | Drawer_2_Bar | PASS |
| P096 | Drawer_2_Post_L | FAIL F5 |
| P097 | Drawer_2_Collar_L | PASS |
| P098 | Drawer_2_Post_R | FAIL F5 |
| P099 | Drawer_2_Collar_R | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Case_Top / Case_Left | Miter bearing | FAIL F2 | At Y = 0 and Z = 744 mm, horizontal separation is 0.4 mm. |
| J002 | Case_Top / Case_Right | Miter bearing | FAIL F2 | At Y = 0 and Z = 744 mm, horizontal separation is 0.4 mm. |
| J003 | Case_Top / Divider | Divider housing | FAIL F3 | 6 mm of solid overlap away from the tracks. |
| J004 | Case_Top / Back_Panel | Rebated rear edge | PASS | Panel clears the rebate by 0.3 mm at the rear edge and seats against the shoulder. |
| J005 | Case_Bottom / Case_Left | Miter bearing | FAIL F2 | At Y = 0 and Z = 270 mm, horizontal separation is 0.4 mm. |
| J006 | Case_Bottom / Case_Right | Miter bearing | FAIL F2 | At Y = 0 and Z = 270 mm, horizontal separation is 0.4 mm. |
| J007 | Case_Bottom / Divider | Divider housing | FAIL F3 | 6 mm of solid overlap away from the tracks. |
| J008 | Case_Bottom / Back_Panel | Rebated rear edge | PASS | Panel clears the rebate by 0.3 mm at the rear edge and seats against the shoulder. |
| J009 | Case_Left / Back_Panel | Rebated rear edge | PASS | 8 mm back in a rebate with 0.3 mm lateral clearance. Rear screws cross the shoulder. |
| J010 | Case_Right / Back_Panel | Rebated rear edge | PASS | 8 mm back in a rebate with 0.3 mm lateral clearance. Rear screws cross the shoulder. |
| J011 | Divider / Back_Panel | Rear bracing | PASS | The divider ends at the back at Y = 206 mm with a rear fastener. |
| J012 | Case_Left / Shelf | Shelf end | PASS | Shelf ends meet the upright, with separate bearing strips underneath. |
| J013 | Case_Left / Shelf_Cleat_L | Cleat anchorage | FAIL F3 | 5 mm interference with an uncut 14 mm high strip of the upright. |
| J014 | Shelf / Shelf_Cleat_L | Shelf bearing | PASS | 15 mm nominal bearing strip at Z = 500 over 310 mm of depth. |
| J015 | Divider / Shelf | Shelf end | PASS | Shelf ends meet the upright, with separate bearing strips underneath. |
| J016 | Divider / Shelf_Cleat_R | Cleat anchorage | FAIL F3 | 5 mm interference with an uncut 14 mm high strip of the upright. |
| J017 | Shelf / Shelf_Cleat_R | Shelf bearing | PASS | 15 mm nominal bearing strip at Z = 500 over 310 mm of depth. |
| J018 | Case_Bottom / Track_Liner_0 | Track seat | PASS | U section in a 10 mm groove with a 1 mm web at Z = 270.5. |
| J019 | Track_Liner_0 / Case_Left | Track termination | PASS | Track runs between the left wall and the divider at X = -688 and 242 mm. |
| J020 | Track_Liner_0 / Divider | Track termination | PASS | Track runs between the left wall and the divider at X = -688 and 242 mm. |
| J021 | Case_Bottom / Track_Liner_1 | Track seat | PASS | U section in a 10 mm groove with a 1 mm web at Z = 270.5. |
| J022 | Track_Liner_1 / Case_Left | Track termination | PASS | Track runs between the left wall and the divider at X = -688 and 242 mm. |
| J023 | Track_Liner_1 / Divider | Track termination | PASS | Track runs between the left wall and the divider at X = -688 and 242 mm. |
| J024 | Back_Panel / Back_Screw_0 | Back screw head | PASS | Head passes through the 8 mm panel and stands 1.4 mm proud. |
| J025 | Back_Screw_0 / Case_Bottom | Back screw anchorage | PASS | Shaft reaches Y = 190 mm, 16 mm beyond the back shoulder. |
| J026 | Back_Panel / Back_Screw_1 | Back screw head | PASS | Head passes through the 8 mm panel and stands 1.4 mm proud. |
| J027 | Back_Screw_1 / Case_Bottom | Back screw anchorage | PASS | Shaft reaches Y = 190 mm, 16 mm beyond the back shoulder. |
| J028 | Back_Panel / Back_Screw_2 | Back screw head | PASS | Head passes through the 8 mm panel and stands 1.4 mm proud. |
| J029 | Back_Screw_2 / Case_Bottom | Back screw anchorage | PASS | Shaft reaches Y = 190 mm, 16 mm beyond the back shoulder. |
| J030 | Back_Screw_2 / Divider | Divider junction | FAIL F3 | Fastener passes through the divider end and board overlap. Correct the divider housing first. |
| J031 | Back_Panel / Back_Screw_3 | Back screw head | PASS | Head passes through the 8 mm panel and stands 1.4 mm proud. |
| J032 | Back_Screw_3 / Case_Bottom | Back screw anchorage | PASS | Shaft reaches Y = 190 mm, 16 mm beyond the back shoulder. |
| J033 | Back_Panel / Back_Screw_4 | Back screw head | PASS | Head passes through the 8 mm panel and stands 1.4 mm proud. |
| J034 | Back_Screw_4 / Case_Top | Back screw anchorage | PASS | Shaft reaches Y = 190 mm, 16 mm beyond the back shoulder. |
| J035 | Back_Panel / Back_Screw_5 | Back screw head | PASS | Head passes through the 8 mm panel and stands 1.4 mm proud. |
| J036 | Back_Screw_5 / Case_Top | Back screw anchorage | PASS | Shaft reaches Y = 190 mm, 16 mm beyond the back shoulder. |
| J037 | Back_Panel / Back_Screw_6 | Back screw head | PASS | Head passes through the 8 mm panel and stands 1.4 mm proud. |
| J038 | Back_Screw_6 / Case_Top | Back screw anchorage | PASS | Shaft reaches Y = 190 mm, 16 mm beyond the back shoulder. |
| J039 | Back_Screw_6 / Divider | Divider junction | FAIL F3 | Fastener passes through the divider end and board overlap. Correct the divider housing first. |
| J040 | Back_Panel / Back_Screw_7 | Back screw head | PASS | Head passes through the 8 mm panel and stands 1.4 mm proud. |
| J041 | Back_Screw_7 / Case_Top | Back screw anchorage | PASS | Shaft reaches Y = 190 mm, 16 mm beyond the back shoulder. |
| J042 | Back_Panel / Back_Screw_8 | Back screw head | PASS | Head passes through the 8 mm panel and stands 1.4 mm proud. |
| J043 | Back_Screw_8 / Case_Left | Back screw anchorage | PASS | Shaft reaches Y = 190 mm, 16 mm beyond the back shoulder. |
| J044 | Back_Panel / Back_Screw_9 | Back screw head | PASS | Head passes through the 8 mm panel and stands 1.4 mm proud. |
| J045 | Back_Screw_9 / Divider | Back screw anchorage | PASS | Shaft reaches Y = 190 mm, 16 mm beyond the back shoulder. |
| J046 | Back_Panel / Back_Screw_10 | Back screw head | PASS | Head passes through the 8 mm panel and stands 1.4 mm proud. |
| J047 | Back_Screw_10 / Case_Right | Back screw anchorage | PASS | Shaft reaches Y = 190 mm, 16 mm beyond the back shoulder. |
| J048 | Case_Bottom / Apron_Front | Base bearing | PASS | Rail closes against the underside at Z = 255 mm. |
| J049 | Case_Bottom / Apron_Back | Base bearing | PASS | Rail closes against the underside at Z = 255 mm. |
| J050 | Case_Bottom / Apron_Left | Base bearing | PASS | Rail closes against the underside at Z = 255 mm. |
| J051 | Case_Bottom / Cross_Rail_Left | Base bearing | PASS | Rail closes against the underside at Z = 255 mm. |
| J052 | Case_Bottom / Apron_Right | Base bearing | PASS | Rail closes against the underside at Z = 255 mm. |
| J053 | Case_Bottom / Cross_Rail_Right | Base bearing | PASS | Rail closes against the underside at Z = 255 mm. |
| J054 | Apron_Front / Apron_Left | Apron corner | FAIL F1 | 10 by 10 mm plan overlap through the leg head. |
| J055 | Apron_Front / Apron_Right | Apron corner | FAIL F1 | 10 by 10 mm plan overlap through the leg head. |
| J056 | Apron_Front / Cross_Rail_Left | Cross rail end | FAIL F1 | 9 mm of cross rail inside the full long apron. |
| J057 | Apron_Front / Cross_Rail_Right | Cross rail end | FAIL F1 | 9 mm of cross rail inside the full long apron. |
| J058 | Apron_Back / Apron_Left | Apron corner | FAIL F1 | 10 by 10 mm plan overlap through the leg head. |
| J059 | Apron_Back / Apron_Right | Apron corner | FAIL F1 | 10 by 10 mm plan overlap through the leg head. |
| J060 | Apron_Back / Cross_Rail_Left | Cross rail end | FAIL F1 | 9 mm of cross rail inside the full long apron. |
| J061 | Apron_Back / Cross_Rail_Right | Cross rail end | FAIL F1 | 9 mm of cross rail inside the full long apron. |
| J062 | Cross_Rail_Left / Case_Screw_Left_Front | Cross rail screw | PASS | Shaft crosses the 40 mm rail from below. |
| J063 | Case_Bottom / Case_Screw_Left_Front | Base screw anchorage | PASS | Shaft extends 12 mm into the 22 mm bottom panel. |
| J064 | Cross_Rail_Left / Case_Screw_Left_Back | Cross rail screw | PASS | Shaft crosses the 40 mm rail from below. |
| J065 | Case_Bottom / Case_Screw_Left_Back | Base screw anchorage | PASS | Shaft extends 12 mm into the 22 mm bottom panel. |
| J066 | Cross_Rail_Right / Case_Screw_Right_Front | Cross rail screw | PASS | Shaft crosses the 40 mm rail from below. |
| J067 | Case_Bottom / Case_Screw_Right_Front | Base screw anchorage | PASS | Shaft extends 12 mm into the 22 mm bottom panel. |
| J068 | Cross_Rail_Right / Case_Screw_Right_Back | Cross rail screw | PASS | Shaft crosses the 40 mm rail from below. |
| J069 | Case_Bottom / Case_Screw_Right_Back | Base screw anchorage | PASS | Shaft extends 12 mm into the 22 mm bottom panel. |
| J070 | Leg_FL / Case_Bottom | Head bearing | FAIL F1 | Flat top at Z = 255 mm reaches the base. Lateral restraint fails at the aprons. |
| J071 | Leg_FL / Apron_Front | Leg anchorage | FAIL F1 | Full occupied section from Z = 212 to 255 mm at X = -517, Y = -136 mm. |
| J072 | Leg_FL / Apron_Left | Leg anchorage | FAIL F1 | Full occupied section from Z = 212 to 255 mm at X = -517, Y = -136 mm. |
| J073 | Leg_FL / Ferrule_FL | Ferrule fit | FAIL F6 | 11.2 mm of solid overlap along the vertical axis. No socket. |
| J074 | Ferrule_FL / Glide_FL | Glide pad | PASS | Thin pad spans Z = 0 to 3.4 mm with 0.2 mm seating into the foot. |
| J075 | Glide_FL / Floor | Ground contact | PASS | Twelve lower vertices on Z = 0 mm. No rocking gap between feet. |
| J076 | Leg_FR / Case_Bottom | Head bearing | FAIL F1 | Flat top at Z = 255 mm reaches the base. Lateral restraint fails at the aprons. |
| J077 | Leg_FR / Apron_Front | Leg anchorage | FAIL F1 | Full occupied section from Z = 212 to 255 mm at X = 517, Y = -136 mm. |
| J078 | Leg_FR / Apron_Right | Leg anchorage | FAIL F1 | Full occupied section from Z = 212 to 255 mm at X = 517, Y = -136 mm. |
| J079 | Leg_FR / Ferrule_FR | Ferrule fit | FAIL F6 | 11.2 mm of solid overlap along the vertical axis. No socket. |
| J080 | Ferrule_FR / Glide_FR | Glide pad | PASS | Thin pad spans Z = 0 to 3.4 mm with 0.2 mm seating into the foot. |
| J081 | Glide_FR / Floor | Ground contact | PASS | Twelve lower vertices on Z = 0 mm. No rocking gap between feet. |
| J082 | Leg_BL / Case_Bottom | Head bearing | FAIL F1 | Flat top at Z = 255 mm reaches the base. Lateral restraint fails at the aprons. |
| J083 | Leg_BL / Apron_Back | Leg anchorage | FAIL F1 | Full occupied section from Z = 212 to 255 mm at X = -517, Y = 136 mm. |
| J084 | Leg_BL / Apron_Left | Leg anchorage | FAIL F1 | Full occupied section from Z = 212 to 255 mm at X = -517, Y = 136 mm. |
| J085 | Leg_BL / Ferrule_BL | Ferrule fit | FAIL F6 | 11.2 mm of solid overlap along the vertical axis. No socket. |
| J086 | Ferrule_BL / Glide_BL | Glide pad | PASS | Thin pad spans Z = 0 to 3.4 mm with 0.2 mm seating into the foot. |
| J087 | Glide_BL / Floor | Ground contact | PASS | Twelve lower vertices on Z = 0 mm. No rocking gap between feet. |
| J088 | Leg_BR / Case_Bottom | Head bearing | FAIL F1 | Flat top at Z = 255 mm reaches the base. Lateral restraint fails at the aprons. |
| J089 | Leg_BR / Apron_Back | Leg anchorage | FAIL F1 | Full occupied section from Z = 212 to 255 mm at X = 517, Y = 136 mm. |
| J090 | Leg_BR / Apron_Right | Leg anchorage | FAIL F1 | Full occupied section from Z = 212 to 255 mm at X = 517, Y = 136 mm. |
| J091 | Leg_BR / Ferrule_BR | Ferrule fit | FAIL F6 | 11.2 mm of solid overlap along the vertical axis. No socket. |
| J092 | Ferrule_BR / Glide_BR | Glide pad | PASS | Thin pad spans Z = 0 to 3.4 mm with 0.2 mm seating into the foot. |
| J093 | Glide_BR / Floor | Ground contact | PASS | Twelve lower vertices on Z = 0 mm. No rocking gap between feet. |
| J094 | Door_Front_Tambour_L / Door_Front_Tambour_R | Panel center seam | PASS | Matching ends at the center line without a lateral gap. |
| J095 | Door_Front_Tambour_L / Door_Front_Tambour_Canvas | Backing | FAIL F4 | The backing sits inside the solid panel body. |
| J096 | Door_Front_Tambour_L / Door_Front_Stile_L | Panel side | FAIL F4 | 6 mm of fluted wood into an uncut stile. |
| J097 | Door_Front_Tambour_L / Door_Front_Rail_Bottom | Panel end | FAIL F4 | The fluted edge crosses the full rail by 6 mm. |
| J098 | Door_Front_Tambour_L / Door_Front_Rail_Top | Panel end | FAIL F4 | The fluted edge crosses the full rail by 6 mm. |
| J099 | Door_Front_Tambour_R / Door_Front_Tambour_Canvas | Backing | FAIL F4 | The backing sits inside the solid panel body. |
| J100 | Door_Front_Tambour_R / Door_Front_Stile_R | Panel side | FAIL F4 | 6 mm of fluted wood into an uncut stile. |
| J101 | Door_Front_Tambour_R / Door_Front_Rail_Bottom | Panel end | FAIL F4 | The fluted edge crosses the full rail by 6 mm. |
| J102 | Door_Front_Tambour_R / Door_Front_Rail_Top | Panel end | FAIL F4 | The fluted edge crosses the full rail by 6 mm. |
| J103 | Door_Front_Tambour_Canvas / Door_Front_Stile_L | Backing perimeter | FAIL F4 | The backing extends 4 mm into the uncut frame. |
| J104 | Door_Front_Tambour_Canvas / Door_Front_Stile_R | Backing perimeter | FAIL F4 | The backing extends 4 mm into the uncut frame. |
| J105 | Door_Front_Tambour_Canvas / Door_Front_Rail_Bottom | Backing perimeter | FAIL F4 | The backing extends 4 mm into the uncut frame. |
| J106 | Door_Front_Tambour_Canvas / Door_Front_Rail_Top | Backing perimeter | FAIL F4 | The backing extends 4 mm into the uncut frame. |
| J107 | Door_Front_Stile_L / Door_Front_Rail_Bottom | Frame corner | FAIL F4 | Flush shoulder with an unseated loose tenon. |
| J108 | Door_Front_Stile_L / Door_Front_Tenon_Bottom_L | Stile mortise | FAIL F4 | 14 mm penetration into solid wood. |
| J109 | Door_Front_Rail_Bottom / Door_Front_Tenon_Bottom_L | Rail mortise | FAIL F4 | 4 mm penetration into solid wood. |
| J110 | Door_Front_Stile_L / Door_Front_Tongue_Bottom | Stile guide | FAIL F4 | 4 mm solid overlap with the guide strip. |
| J111 | Door_Front_Stile_R / Door_Front_Rail_Bottom | Frame corner | FAIL F4 | Flush shoulder with an unseated loose tenon. |
| J112 | Door_Front_Stile_R / Door_Front_Tenon_Bottom_R | Stile mortise | FAIL F4 | 14 mm penetration into solid wood. |
| J113 | Door_Front_Rail_Bottom / Door_Front_Tenon_Bottom_R | Rail mortise | FAIL F4 | 4 mm penetration into solid wood. |
| J114 | Door_Front_Stile_R / Door_Front_Tongue_Bottom | Stile guide | FAIL F4 | 4 mm solid overlap with the guide strip. |
| J115 | Door_Front_Rail_Bottom / Door_Front_Tongue_Bottom | Rail guide | FAIL F4 | 4 mm overlap across the full rail without a groove. |
| J116 | Door_Front_Stile_L / Door_Front_Rail_Top | Frame corner | FAIL F4 | Flush shoulder with an unseated loose tenon. |
| J117 | Door_Front_Stile_L / Door_Front_Tenon_Top_L | Stile mortise | FAIL F4 | 14 mm penetration into solid wood. |
| J118 | Door_Front_Rail_Top / Door_Front_Tenon_Top_L | Rail mortise | FAIL F4 | 4 mm penetration into solid wood. |
| J119 | Door_Front_Stile_L / Door_Front_Tongue_Top | Stile guide | FAIL F4 | 4 mm solid overlap with the guide strip. |
| J120 | Door_Front_Stile_R / Door_Front_Rail_Top | Frame corner | FAIL F4 | Flush shoulder with an unseated loose tenon. |
| J121 | Door_Front_Stile_R / Door_Front_Tenon_Top_R | Stile mortise | FAIL F4 | 14 mm penetration into solid wood. |
| J122 | Door_Front_Rail_Top / Door_Front_Tenon_Top_R | Rail mortise | FAIL F4 | 4 mm penetration into solid wood. |
| J123 | Door_Front_Stile_R / Door_Front_Tongue_Top | Stile guide | FAIL F4 | 4 mm solid overlap with the guide strip. |
| J124 | Door_Front_Rail_Top / Door_Front_Tongue_Top | Rail guide | FAIL F4 | 4 mm overlap across the full rail without a groove. |
| J125 | Door_Front_Tongue_Bottom / Track_Liner_0 | Door bearing | PASS | 6.4 mm guide rides inside an 8 mm channel at Z = 271.5 mm. |
| J126 | Door_Front_Tongue_Bottom / Case_Bottom | Lower groove | PASS | The tongue clears the groove floor by the 1 mm liner thickness. |
| J127 | Door_Front_Tongue_Top / Case_Top | Upper groove | PASS | 5 mm insertion into a 9 mm recess, with 4 mm headroom. |
| J128 | Door_Front_Stile_L / Door_Front_Finger_Pull | Recessed pull | PASS | Cup fits a machined recess. Rim seats on the face with a 0.5 mm back clearance. |
| J129 | Door_Rear_Tambour_L / Door_Rear_Tambour_R | Panel center seam | PASS | Matching ends at the center line without a lateral gap. |
| J130 | Door_Rear_Tambour_L / Door_Rear_Tambour_Canvas | Backing | FAIL F4 | The backing sits inside the solid panel body. |
| J131 | Door_Rear_Tambour_L / Door_Rear_Stile_L | Panel side | FAIL F4 | 6 mm of fluted wood into an uncut stile. |
| J132 | Door_Rear_Tambour_L / Door_Rear_Rail_Bottom | Panel end | FAIL F4 | The fluted edge crosses the full rail by 6 mm. |
| J133 | Door_Rear_Tambour_L / Door_Rear_Rail_Top | Panel end | FAIL F4 | The fluted edge crosses the full rail by 6 mm. |
| J134 | Door_Rear_Tambour_R / Door_Rear_Tambour_Canvas | Backing | FAIL F4 | The backing sits inside the solid panel body. |
| J135 | Door_Rear_Tambour_R / Door_Rear_Stile_R | Panel side | FAIL F4 | 6 mm of fluted wood into an uncut stile. |
| J136 | Door_Rear_Tambour_R / Door_Rear_Rail_Bottom | Panel end | FAIL F4 | The fluted edge crosses the full rail by 6 mm. |
| J137 | Door_Rear_Tambour_R / Door_Rear_Rail_Top | Panel end | FAIL F4 | The fluted edge crosses the full rail by 6 mm. |
| J138 | Door_Rear_Tambour_Canvas / Door_Rear_Stile_L | Backing perimeter | FAIL F4 | The backing extends 4 mm into the uncut frame. |
| J139 | Door_Rear_Tambour_Canvas / Door_Rear_Stile_R | Backing perimeter | FAIL F4 | The backing extends 4 mm into the uncut frame. |
| J140 | Door_Rear_Tambour_Canvas / Door_Rear_Rail_Bottom | Backing perimeter | FAIL F4 | The backing extends 4 mm into the uncut frame. |
| J141 | Door_Rear_Tambour_Canvas / Door_Rear_Rail_Top | Backing perimeter | FAIL F4 | The backing extends 4 mm into the uncut frame. |
| J142 | Door_Rear_Stile_L / Door_Rear_Rail_Bottom | Frame corner | FAIL F4 | Flush shoulder with an unseated loose tenon. |
| J143 | Door_Rear_Stile_L / Door_Rear_Tenon_Bottom_L | Stile mortise | FAIL F4 | 14 mm penetration into solid wood. |
| J144 | Door_Rear_Rail_Bottom / Door_Rear_Tenon_Bottom_L | Rail mortise | FAIL F4 | 4 mm penetration into solid wood. |
| J145 | Door_Rear_Stile_L / Door_Rear_Tongue_Bottom | Stile guide | FAIL F4 | 4 mm solid overlap with the guide strip. |
| J146 | Door_Rear_Stile_R / Door_Rear_Rail_Bottom | Frame corner | FAIL F4 | Flush shoulder with an unseated loose tenon. |
| J147 | Door_Rear_Stile_R / Door_Rear_Tenon_Bottom_R | Stile mortise | FAIL F4 | 14 mm penetration into solid wood. |
| J148 | Door_Rear_Rail_Bottom / Door_Rear_Tenon_Bottom_R | Rail mortise | FAIL F4 | 4 mm penetration into solid wood. |
| J149 | Door_Rear_Stile_R / Door_Rear_Tongue_Bottom | Stile guide | FAIL F4 | 4 mm solid overlap with the guide strip. |
| J150 | Door_Rear_Rail_Bottom / Door_Rear_Tongue_Bottom | Rail guide | FAIL F4 | 4 mm overlap across the full rail without a groove. |
| J151 | Door_Rear_Stile_L / Door_Rear_Rail_Top | Frame corner | FAIL F4 | Flush shoulder with an unseated loose tenon. |
| J152 | Door_Rear_Stile_L / Door_Rear_Tenon_Top_L | Stile mortise | FAIL F4 | 14 mm penetration into solid wood. |
| J153 | Door_Rear_Rail_Top / Door_Rear_Tenon_Top_L | Rail mortise | FAIL F4 | 4 mm penetration into solid wood. |
| J154 | Door_Rear_Stile_L / Door_Rear_Tongue_Top | Stile guide | FAIL F4 | 4 mm solid overlap with the guide strip. |
| J155 | Door_Rear_Stile_R / Door_Rear_Rail_Top | Frame corner | FAIL F4 | Flush shoulder with an unseated loose tenon. |
| J156 | Door_Rear_Stile_R / Door_Rear_Tenon_Top_R | Stile mortise | FAIL F4 | 14 mm penetration into solid wood. |
| J157 | Door_Rear_Rail_Top / Door_Rear_Tenon_Top_R | Rail mortise | FAIL F4 | 4 mm penetration into solid wood. |
| J158 | Door_Rear_Stile_R / Door_Rear_Tongue_Top | Stile guide | FAIL F4 | 4 mm solid overlap with the guide strip. |
| J159 | Door_Rear_Rail_Top / Door_Rear_Tongue_Top | Rail guide | FAIL F4 | 4 mm overlap across the full rail without a groove. |
| J160 | Door_Rear_Tongue_Bottom / Track_Liner_1 | Door bearing | PASS | 6.4 mm guide rides inside an 8 mm channel at Z = 271.5 mm. |
| J161 | Door_Rear_Tongue_Bottom / Case_Bottom | Lower groove | PASS | The tongue clears the groove floor by the 1 mm liner thickness. |
| J162 | Door_Rear_Tongue_Top / Case_Top | Upper groove | PASS | 5 mm insertion into a 9 mm recess, with 4 mm headroom. |
| J163 | Door_Rear_Stile_R / Door_Rear_Finger_Pull | Recessed pull | PASS | Cup fits a machined recess. Rim seats on the face with a 0.5 mm back clearance. |
| J164 | Door_Front_Stile_R / Door_Rear_Stile_L | Bypass clearance | PASS | Overlapping stiles clear each other by 5 mm in depth. The rear pull projects only 1.2 mm. |
| J165 | Drawer_0_Front / Drawer_0_Box | Drawer front attachment | FAIL F5 | 5.5 mm overlap of two complete boards. |
| J166 | Drawer_0_Runner_L / Divider | Runner mounting | FAIL F3 | 5 mm penetration along the 363 mm runner. No matching housing. |
| J167 | Drawer_0_Runner_L / Drawer_0_Box | Runner bearing | PASS | 10 mm bearing along each drawer edge with a common support plane. |
| J168 | Drawer_0_Post_L / Drawer_0_Bar | Handle | PASS | Post reaches the axis of the 10 mm diameter bar. |
| J169 | Drawer_0_Post_L / Drawer_0_Collar_L | Handle base | PASS | Post centered on the collar. |
| J170 | Drawer_0_Front / Drawer_0_Collar_L | Handle seat | PASS | Collar covers the base with 0.6 mm seating at the face. |
| J171 | Drawer_0_Front / Drawer_0_Post_L | Pull mounting | PASS | Post crosses the 20 mm face at the handle center. |
| J172 | Drawer_0_Box / Drawer_0_Post_L | Pull anchorage | FAIL F5 | Post ends in overlapping wooden panels. |
| J173 | Drawer_0_Runner_R / Case_Right | Runner mounting | FAIL F3 | 5 mm penetration along the 363 mm runner. No matching housing. |
| J174 | Drawer_0_Runner_R / Drawer_0_Box | Runner bearing | PASS | 10 mm bearing along each drawer edge with a common support plane. |
| J175 | Drawer_0_Post_R / Drawer_0_Bar | Handle | PASS | Post reaches the axis of the 10 mm diameter bar. |
| J176 | Drawer_0_Post_R / Drawer_0_Collar_R | Handle base | PASS | Post centered on the collar. |
| J177 | Drawer_0_Front / Drawer_0_Collar_R | Handle seat | PASS | Collar covers the base with 0.6 mm seating at the face. |
| J178 | Drawer_0_Front / Drawer_0_Post_R | Pull mounting | PASS | Post crosses the 20 mm face at the handle center. |
| J179 | Drawer_0_Box / Drawer_0_Post_R | Pull anchorage | FAIL F5 | Post ends in overlapping wooden panels. |
| J180 | Drawer_1_Front / Drawer_1_Box | Drawer front attachment | FAIL F5 | 5.5 mm overlap of two complete boards. |
| J181 | Drawer_1_Runner_L / Divider | Runner mounting | FAIL F3 | 5 mm penetration along the 363 mm runner. No matching housing. |
| J182 | Drawer_1_Runner_L / Drawer_1_Box | Runner bearing | PASS | 10 mm bearing along each drawer edge with a common support plane. |
| J183 | Drawer_1_Post_L / Drawer_1_Bar | Handle | PASS | Post reaches the axis of the 10 mm diameter bar. |
| J184 | Drawer_1_Post_L / Drawer_1_Collar_L | Handle base | PASS | Post centered on the collar. |
| J185 | Drawer_1_Front / Drawer_1_Collar_L | Handle seat | PASS | Collar covers the base with 0.6 mm seating at the face. |
| J186 | Drawer_1_Front / Drawer_1_Post_L | Pull mounting | PASS | Post crosses the 20 mm face at the handle center. |
| J187 | Drawer_1_Box / Drawer_1_Post_L | Pull anchorage | FAIL F5 | Post ends in overlapping wooden panels. |
| J188 | Drawer_1_Runner_R / Case_Right | Runner mounting | FAIL F3 | 5 mm penetration along the 363 mm runner. No matching housing. |
| J189 | Drawer_1_Runner_R / Drawer_1_Box | Runner bearing | PASS | 10 mm bearing along each drawer edge with a common support plane. |
| J190 | Drawer_1_Post_R / Drawer_1_Bar | Handle | PASS | Post reaches the axis of the 10 mm diameter bar. |
| J191 | Drawer_1_Post_R / Drawer_1_Collar_R | Handle base | PASS | Post centered on the collar. |
| J192 | Drawer_1_Front / Drawer_1_Collar_R | Handle seat | PASS | Collar covers the base with 0.6 mm seating at the face. |
| J193 | Drawer_1_Front / Drawer_1_Post_R | Pull mounting | PASS | Post crosses the 20 mm face at the handle center. |
| J194 | Drawer_1_Box / Drawer_1_Post_R | Pull anchorage | FAIL F5 | Post ends in overlapping wooden panels. |
| J195 | Drawer_2_Front / Drawer_2_Box | Drawer front attachment | FAIL F5 | 5.5 mm overlap of two complete boards. |
| J196 | Drawer_2_Runner_L / Divider | Runner mounting | FAIL F3 | 5 mm penetration along the 363 mm runner. No matching housing. |
| J197 | Drawer_2_Runner_L / Drawer_2_Box | Runner bearing | PASS | 10 mm bearing along each drawer edge with a common support plane. |
| J198 | Drawer_2_Post_L / Drawer_2_Bar | Handle | PASS | Post reaches the axis of the 10 mm diameter bar. |
| J199 | Drawer_2_Post_L / Drawer_2_Collar_L | Handle base | PASS | Post centered on the collar. |
| J200 | Drawer_2_Front / Drawer_2_Collar_L | Handle seat | PASS | Collar covers the base with 0.6 mm seating at the face. |
| J201 | Drawer_2_Front / Drawer_2_Post_L | Pull mounting | PASS | Post crosses the 20 mm face at the handle center. |
| J202 | Drawer_2_Box / Drawer_2_Post_L | Pull anchorage | FAIL F5 | Post ends in overlapping wooden panels. |
| J203 | Drawer_2_Runner_R / Case_Right | Runner mounting | FAIL F3 | 5 mm penetration along the 363 mm runner. No matching housing. |
| J204 | Drawer_2_Runner_R / Drawer_2_Box | Runner bearing | PASS | 10 mm bearing along each drawer edge with a common support plane. |
| J205 | Drawer_2_Post_R / Drawer_2_Bar | Handle | PASS | Post reaches the axis of the 10 mm diameter bar. |
| J206 | Drawer_2_Post_R / Drawer_2_Collar_R | Handle base | PASS | Post centered on the collar. |
| J207 | Drawer_2_Front / Drawer_2_Collar_R | Handle seat | PASS | Collar covers the base with 0.6 mm seating at the face. |
| J208 | Drawer_2_Front / Drawer_2_Post_R | Pull mounting | PASS | Post crosses the 20 mm face at the handle center. |
| J209 | Drawer_2_Box / Drawer_2_Post_R | Pull anchorage | FAIL F5 | Post ends in overlapping wooden panels. |

### Findings

- **F1 [S0]** — `All four leg heads, both end aprons and both cross rails`
  - *Observed*: At each combination of X = +/-517 and Y = +/-136 mm, the wooden leg, long apron and end apron all fill Z = 212 to 255 mm. The cross rails end at Y = +/-139 inside solid aprons beginning at +/-130. Neither apron has a socket.
  - *Impact*: Three solids occupy the same 43 mm of height at every corner. The underframe cannot be fitted together and the legs have no positive restraint against splaying.
  - *Fix*: End the aprons at shoulders on a leg head or corner block, model the mating joints and remove the 9 mm conflicts at both ends of each cross rail. Preserve the screw path to the base.
- **F2 [S1]** — `Four case miters`
  - *Observed*: At Y = 0, Z = 744 mm the left panel ends at X = -694.2 and the top begins at -693.8. The same 0.4 mm horizontal opening occurs on the right and at Z = 270 at both bottom corners. That leaves about 0.283 mm normal to each miter face.
  - *Impact*: The large case boards have open diagonal seams with no bearing across the miter faces. A thin dark line is visible in macro 1.
  - *Fix*: Bring the mating faces together through the depth and retain the small exterior edge breaks. Make the glued miter or an internal spline continuous.
- **F3 [S1]** — `Divider, shelf cleats and drawer runners`
  - *Observed*: The divider occupies Z = 271 to 744 mm at X = 250.5, Y = 20.1. The bottom extends to 277 and the top starts at 738. Both cleats and all six runners enter planar full-thickness side or divider faces by 5 mm.
  - *Impact*: Each joint consumes intact wood where a housing would be required. The two sets of supports do not have receiving cuts.
  - *Fix*: Cut the two 6 mm divider housings and matching stopped housings for both shelf cleats and all six runners, or shorten the rails and provide a visible fastening path. Check remaining wall thickness where opposing cuts cross.
- **F4 [S1]** — `Both door frames, tenons, guide tongues and tambour inserts`
  - *Observed*: All eight loose tenons enter uncut stiles by 14 mm and rails by 4 mm. At Y = -181, Z = 297 the left front tenon spans X = -660 to -642 across solid boards meeting at -646. The guide tongues extend 4 mm into solid frame members. The two fluted panels extend 6 mm into the frame on each edge. Their backing sheets intersect the solid panel backs.
  - *Impact*: The mortises and panel grooves are missing even though the external tracks and pull recesses are real. These door assemblies cannot be put together.
  - *Fix*: Use continuous rails with integral tongues and tenons, cut the mating stile mortises and panel seats, and put each backing on the panel rear surface or omit the buried duplicate. Preserve the running clearances.
- **F5 [S1]** — `All three drawer fronts and boxes`
  - *Observed*: The fronts cover Y = -190 to -170 mm and the full box front walls cover -175.5 to -164.5, giving 5.5 mm of solid overlap. The pull posts stop at -167, inside the box front wall.
  - *Impact*: The drawer fronts cannot seat against the boxes as modeled. The two full boards occupy the same space.
  - *Fix*: Seat the boxes against the fronts or rebate them into matching pockets. Provide a mounting path for the pull posts and preserve the runner bearing and the 3 mm reveals.
- **F6 [S1]** — `Four lower legs and ferrules`
  - *Observed*: Each brass-colored ferrule is closed across its entire top at Z = 47.2 mm and filled below it. Each solid leg extends to Z = 36. The 11.2 mm overlap is visible in an axial section through every foot.
  - *Impact*: A solid cap cannot receive the wooden taper. The sleeve wall and the seat for the leg are missing.
  - *Fix*: Model a socket with a thin rim and bearing shoulder or make a continuous turned foot with a distinct metal finish. Keep the glide bases on Z = 0.

## Round 5 — REJECT

- **Reviewed At**: `2026-12-26T01:12:13.545600+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A wooden sideboard with two vertically ribbed sliding doors, three stacked drawers on the right, brass-colored pulls and four splayed legs with matching metal feet.
- **Summary**: The miters, divider sockets, drawer recesses, door tenons and leg joints seat correctly. All 148 overlapping bounds pairs were checked, as were four floor contacts and the door overlap. The 7806-triangle FBX and GLB retain 1420 by 440 by 760 mm dimensions, two UV sets and a matching silhouette. LOD1 has 5508 triangles. Coverage loss at fine UV islands remains visible after export.

### Structural Review

- **fastening**: The four case miters have continuous mating faces. The 18 mm divider seats 6 mm into each horizontal panel. The drawer boxes fit recesses. Eleven rear screws and four cross-rail screws reach their receivers without protruding through the far face. The apron tenons seat in distinct leg sockets.
- **load_path**: Each of the 44 ribs contacts its backing and both rails. The doors bear on lined grooves. Drawer boxes and shelf load paired runners or cleats. The bottom bears on the apron frame and four continuous leg heads, then on four glides.
- **stability**: All 48 lower glide vertices sit on Z 0 mm. The signed-volume centroid is approximately (60.61, 0.60, 488.53) mm, giving a static projected margin of about 183 mm with the drawers closed.
- **material_grain_direction**: Grain runs along the top, drawer fronts and rails, and vertically on the stiles and ends. The dark missing material at the brass lip interrupts the finish. Face normals at all GLB corners agree in sign with their triangles.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Case_Top | PASS |
| P002 | Case_Bottom | PASS |
| P003 | Case_Left | FAIL F1 (4 unpainted triangle centroids) |
| P004 | Case_Right | FAIL F1 (2 unpainted triangle centroids) |
| P005 | Divider | FAIL F1 (4 unpainted triangle centroids) |
| P006 | Back_Panel | FAIL F1 (4 unpainted triangle centroids) |
| P007 | Shelf | FAIL F1 (4 unpainted triangle centroids) |
| P008 | Shelf_Cleat_L | PASS |
| P009 | Shelf_Cleat_R | PASS |
| P010 | Track_Liner_0 | FAIL F1 (6 unpainted triangle centroids) |
| P011 | Track_Liner_1 | FAIL F1 (16 unpainted triangle centroids) |
| P012 | Back_Screw_0 | FAIL F1 (16 unpainted triangle centroids) |
| P013 | Back_Screw_1 | FAIL F1 (16 unpainted triangle centroids) |
| P014 | Back_Screw_2 | FAIL F1 (8 unpainted triangle centroids) |
| P015 | Back_Screw_3 | FAIL F1 (8 unpainted triangle centroids) |
| P016 | Back_Screw_4 | FAIL F1 (16 unpainted triangle centroids) |
| P017 | Back_Screw_5 | FAIL F1 (12 unpainted triangle centroids) |
| P018 | Back_Screw_6 | FAIL F1 (4 unpainted triangle centroids) |
| P019 | Back_Screw_7 | FAIL F1 (12 unpainted triangle centroids) |
| P020 | Back_Screw_8 | FAIL F1 (4 unpainted triangle centroids) |
| P021 | Back_Screw_9 | FAIL F1 (4 unpainted triangle centroids) |
| P022 | Back_Screw_10 | FAIL F1 (12 unpainted triangle centroids) |
| P023 | Drawer_0_Front | FAIL F1 (16 unpainted triangle centroids) |
| P024 | Drawer_0_Box | PASS |
| P025 | Drawer_0_Runner_L | PASS |
| P026 | Drawer_0_Runner_R | PASS |
| P027 | Drawer_0_Bar | FAIL F1 (25 unpainted triangle centroids) |
| P028 | Drawer_0_Post_L | FAIL F1 (22 unpainted triangle centroids) |
| P029 | Drawer_0_Post_R | FAIL F1 (20 unpainted triangle centroids) |
| P030 | Drawer_1_Front | FAIL F1 (4 unpainted triangle centroids) |
| P031 | Drawer_1_Box | PASS |
| P032 | Drawer_1_Runner_L | PASS |
| P033 | Drawer_1_Runner_R | PASS |
| P034 | Drawer_1_Bar | FAIL F1 (6 unpainted triangle centroids) |
| P035 | Drawer_1_Post_L | FAIL F1 (38 unpainted triangle centroids) |
| P036 | Drawer_1_Post_R | FAIL F1 (36 unpainted triangle centroids) |
| P037 | Drawer_2_Front | FAIL F1 (8 unpainted triangle centroids) |
| P038 | Drawer_2_Box | PASS |
| P039 | Drawer_2_Runner_L | PASS |
| P040 | Drawer_2_Runner_R | PASS |
| P041 | Drawer_2_Bar | FAIL F1 (12 unpainted triangle centroids) |
| P042 | Drawer_2_Post_L | FAIL F1 (20 unpainted triangle centroids) |
| P043 | Drawer_2_Post_R | FAIL F1 (32 unpainted triangle centroids) |
| P044 | Leg_FL_Brass_Foot | PASS |
| P045 | Glide_FL | PASS |
| P046 | Leg_FR_Brass_Foot | FAIL F1 (32 unpainted triangle centroids) |
| P047 | Glide_FR | FAIL F1 (12 unpainted triangle centroids) |
| P048 | Leg_BL_Brass_Foot | PASS |
| P049 | Glide_BL | FAIL F1 (6 unpainted triangle centroids) |
| P050 | Leg_BR_Brass_Foot | FAIL F1 (4 unpainted triangle centroids) |
| P051 | Glide_BR | PASS |
| P052 | Apron_Front | PASS |
| P053 | Apron_Back | PASS |
| P054 | Apron_Left | PASS |
| P055 | Cross_Rail_Left | PASS |
| P056 | Case_Screw_Left_Front | FAIL F1 (24 unpainted triangle centroids) |
| P057 | Case_Screw_Left_Back | FAIL F1 (16 unpainted triangle centroids) |
| P058 | Apron_Right | PASS |
| P059 | Cross_Rail_Right | PASS |
| P060 | Case_Screw_Right_Front | FAIL F1 (8 unpainted triangle centroids) |
| P061 | Case_Screw_Right_Back | FAIL F1 (8 unpainted triangle centroids) |
| P062 | Door_Front_Tambour_L | FAIL F1 (9 unpainted triangle centroids) |
| P063 | Door_Front_Tambour_R | FAIL F1 (12 unpainted triangle centroids) |
| P064 | Door_Front_Tambour_Backing | PASS |
| P065 | Door_Front_Stile_L | PASS |
| P066 | Door_Front_Stile_R | PASS |
| P067 | Door_Front_Rail_Bottom | PASS |
| P068 | Door_Front_Rail_Top | PASS |
| P069 | Door_Front_Finger_Pull | FAIL F1 (52 unpainted triangle centroids) |
| P070 | Door_Rear_Tambour_L | FAIL F1 (6 unpainted triangle centroids) |
| P071 | Door_Rear_Tambour_R | FAIL F1 (12 unpainted triangle centroids) |
| P072 | Door_Rear_Tambour_Backing | PASS |
| P073 | Door_Rear_Stile_L | PASS |
| P074 | Door_Rear_Stile_R | PASS |
| P075 | Door_Rear_Rail_Bottom | PASS |
| P076 | Door_Rear_Rail_Top | PASS |
| P077 | Door_Rear_Finger_Pull | FAIL F1 (28 unpainted triangle centroids) |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Case_Top / Case_Left | Close the case miter | PASS | The bevel faces share a 45 degree plane. A section at Z 267 mm has an exact transition at absolute X 698 mm on the bottom corners. The upper two corners also have continuous face contact. Opposing surface contact is approximately 12181.1 square millimeters. |
| J002 | Case_Top / Case_Right | Close the case miter | PASS | The bevel faces share a 45 degree plane. A section at Z 267 mm has an exact transition at absolute X 698 mm on the bottom corners. The upper two corners also have continuous face contact. Opposing surface contact is approximately 12181.1 square millimeters. |
| J003 | Case_Top / Divider | Secure the divider | PASS | The 18 mm divider sits in a 6 mm deep recess. The board terminates against the socket floor. Opposing surface contact is approximately 10195.2 square millimeters. |
| J004 | Case_Top / Back_Panel | Seat rear panel in rabbet | PASS | The 8 mm panel sits at Y 206 to 214 mm. The rear lip extends another 6 mm. Opposing surface contact is approximately 15009.2 square millimeters. |
| J005 | Case_Bottom / Case_Left | Close the case miter | PASS | The bevel faces share a 45 degree plane. A section at Z 267 mm has an exact transition at absolute X 698 mm on the bottom corners. The upper two corners also have continuous face contact. Opposing surface contact is approximately 12181.1 square millimeters. |
| J006 | Case_Bottom / Case_Right | Close the case miter | PASS | The bevel faces share a 45 degree plane. A section at Z 267 mm has an exact transition at absolute X 698 mm on the bottom corners. The upper two corners also have continuous face contact. Opposing surface contact is approximately 12181.1 square millimeters. |
| J007 | Case_Bottom / Divider | Secure the divider | PASS | The 18 mm divider sits in a 6 mm deep recess. The board terminates against the socket floor. Opposing surface contact is approximately 10195.2 square millimeters. |
| J008 | Case_Bottom / Back_Panel | Seat rear panel in rabbet | PASS | The 8 mm panel sits at Y 206 to 214 mm. The rear lip extends another 6 mm. Opposing surface contact is approximately 15009.2 square millimeters. |
| J009 | Case_Left / Back_Panel | Support rear panel | PASS | The panel rests against the rear shoulder. The outer rebates leave 0.3 mm of edge clearance. Opposing surface contact is approximately 5143.7 square millimeters. |
| J010 | Case_Right / Back_Panel | Support rear panel | PASS | The panel rests against the rear shoulder. The outer rebates leave 0.3 mm of edge clearance. Opposing surface contact is approximately 5143.7 square millimeters. |
| J011 | Divider / Back_Panel | Support rear panel | PASS | The panel rests against the rear shoulder. The outer rebates leave 0.3 mm of edge clearance. Opposing surface contact is approximately 7341.4 square millimeters. |
| J012 | Case_Left / Shelf | Receive shelf end | PASS | The 16 mm shelf meets its side support and leaves space behind the doors. Opposing surface contact is approximately 4662.0 square millimeters. |
| J013 | Case_Left / Shelf_Cleat_L | Locate supporting cleat | PASS | Each 20 mm cleat enters a matching 5 mm slot. The exposed width supports the shelf. Opposing surface contact is approximately 7580.0 square millimeters. |
| J014 | Shelf / Shelf_Cleat_L | Carry shelf | PASS | The upper face at Z 500 mm supports the shelf underside without a gap. Opposing surface contact is approximately 4340.0 square millimeters. |
| J015 | Divider / Shelf | Receive shelf end | PASS | The 16 mm shelf meets its side support and leaves space behind the doors. Opposing surface contact is approximately 4662.0 square millimeters. |
| J016 | Divider / Shelf_Cleat_R | Locate supporting cleat | PASS | Each 20 mm cleat enters a matching 5 mm slot. The exposed width supports the shelf. Opposing surface contact is approximately 7580.0 square millimeters. |
| J017 | Shelf / Shelf_Cleat_R | Carry shelf | PASS | The upper face at Z 500 mm supports the shelf underside without a gap. Opposing surface contact is approximately 4340.0 square millimeters. |
| J018 | Back_Panel / Back_Screw_0 | Clamp rear panel | PASS | The screw crosses the 8 mm panel and has its head outboard. Shaft occupancy is confined to the fastening path. |
| J019 | Case_Bottom / Back_Screw_0 | Anchor back screw | PASS | The shaft extends to Y 190 mm, approximately 16 mm into the receiving board. No exterior breakthrough. |
| J020 | Back_Panel / Back_Screw_1 | Clamp rear panel | PASS | The screw crosses the 8 mm panel and has its head outboard. Shaft occupancy is confined to the fastening path. |
| J021 | Case_Bottom / Back_Screw_1 | Anchor back screw | PASS | The shaft extends to Y 190 mm, approximately 16 mm into the receiving board. No exterior breakthrough. |
| J022 | Back_Panel / Back_Screw_2 | Clamp rear panel | PASS | The screw crosses the 8 mm panel and has its head outboard. Shaft occupancy is confined to the fastening path. |
| J023 | Case_Bottom / Back_Screw_2 | Anchor back screw | PASS | The shaft extends to Y 190 mm, approximately 16 mm into the receiving board. No exterior breakthrough. |
| J024 | Back_Panel / Back_Screw_3 | Clamp rear panel | PASS | The screw crosses the 8 mm panel and has its head outboard. Shaft occupancy is confined to the fastening path. |
| J025 | Case_Bottom / Back_Screw_3 | Anchor back screw | PASS | The shaft extends to Y 190 mm, approximately 16 mm into the receiving board. No exterior breakthrough. |
| J026 | Back_Panel / Back_Screw_4 | Clamp rear panel | PASS | The screw crosses the 8 mm panel and has its head outboard. Shaft occupancy is confined to the fastening path. |
| J027 | Case_Top / Back_Screw_4 | Anchor back screw | PASS | The shaft extends to Y 190 mm, approximately 16 mm into the receiving board. No exterior breakthrough. |
| J028 | Back_Panel / Back_Screw_5 | Clamp rear panel | PASS | The screw crosses the 8 mm panel and has its head outboard. Shaft occupancy is confined to the fastening path. |
| J029 | Case_Top / Back_Screw_5 | Anchor back screw | PASS | The shaft extends to Y 190 mm, approximately 16 mm into the receiving board. No exterior breakthrough. |
| J030 | Back_Panel / Back_Screw_6 | Clamp rear panel | PASS | The screw crosses the 8 mm panel and has its head outboard. Shaft occupancy is confined to the fastening path. |
| J031 | Case_Top / Back_Screw_6 | Anchor back screw | PASS | The shaft extends to Y 190 mm, approximately 16 mm into the receiving board. No exterior breakthrough. |
| J032 | Back_Panel / Back_Screw_7 | Clamp rear panel | PASS | The screw crosses the 8 mm panel and has its head outboard. Shaft occupancy is confined to the fastening path. |
| J033 | Case_Top / Back_Screw_7 | Anchor back screw | PASS | The shaft extends to Y 190 mm, approximately 16 mm into the receiving board. No exterior breakthrough. |
| J034 | Back_Panel / Back_Screw_8 | Clamp rear panel | PASS | The screw crosses the 8 mm panel and has its head outboard. Shaft occupancy is confined to the fastening path. |
| J035 | Case_Left / Back_Screw_8 | Anchor back screw | PASS | The shaft extends to Y 190 mm, approximately 16 mm into the receiving board. No exterior breakthrough. |
| J036 | Back_Panel / Back_Screw_9 | Clamp rear panel | PASS | The screw crosses the 8 mm panel and has its head outboard. Shaft occupancy is confined to the fastening path. |
| J037 | Divider / Back_Screw_9 | Anchor back screw | PASS | The shaft extends to Y 190 mm, approximately 16 mm into the receiving board. No exterior breakthrough. |
| J038 | Back_Panel / Back_Screw_10 | Clamp rear panel | PASS | The screw crosses the 8 mm panel and has its head outboard. Shaft occupancy is confined to the fastening path. |
| J039 | Case_Right / Back_Screw_10 | Anchor back screw | PASS | The shaft extends to Y 190 mm, approximately 16 mm into the receiving board. No exterior breakthrough. |
| J040 | Case_Bottom / Track_Liner_0 | Seat track liner | PASS | A 10 mm wide routed channel receives the liner at Z 270.5 mm. Opposing surface contact is approximately 21386.0 square millimeters. |
| J041 | Case_Bottom / Track_Liner_1 | Seat track liner | PASS | A 10 mm wide routed channel receives the liner at Z 270.5 mm. Opposing surface contact is approximately 21386.0 square millimeters. |
| J042 | Drawer_0_Front / Drawer_0_Box | Recess drawer box into front | PASS | The rear recess is 5.5 mm deep and the front and box share the Y -175.5 mm shoulder across the mating rectangle. Opposing surface contact is approximately 60058.6 square millimeters. |
| J043 | Divider / Drawer_0_Runner_L | Hold the drawer runner | PASS | The 21 mm runner seats in a 5 mm side slot. Its shoulder is supported along 363 mm. Opposing surface contact is approximately 7360.0 square millimeters. |
| J044 | Drawer_0_Box / Drawer_0_Runner_L | Carry drawer box | PASS | The box has 10 mm bearing width on this runner and clears the cabinet side. The box floor is 6 mm thick. Opposing surface contact is approximately 3580.0 square millimeters. |
| J045 | Case_Right / Drawer_0_Runner_R | Hold the drawer runner | PASS | The 21 mm runner seats in a 5 mm side slot. Its shoulder is supported along 363 mm. Opposing surface contact is approximately 7360.0 square millimeters. |
| J046 | Drawer_0_Box / Drawer_0_Runner_R | Carry drawer box | PASS | The box has 10 mm bearing width on this runner and clears the cabinet side. The box floor is 6 mm thick. Opposing surface contact is approximately 3580.0 square millimeters. |
| J047 | Drawer_0_Front / Drawer_0_Post_L | Fasten pull to drawer face | PASS | A through-bore accepts the shaft and the flange bears on the finished face. Opposing surface contact is approximately 387.5 square millimeters. |
| J048 | Drawer_0_Box / Drawer_0_Post_L | Carry pull through box front | PASS | The shaft passes through a matching opening in the 11 mm wall. The inner end projects into the box by about 1.6 mm. Opposing surface contact is approximately 186.8 square millimeters. |
| J049 | Drawer_0_Bar / Drawer_0_Post_L | Join pull bar to support | PASS | The bar is relieved at the post. A section down the shaft meets the back of the bar at Y -212.5 mm. Opposing surface contact is approximately 114.9 square millimeters. |
| J050 | Drawer_0_Front / Drawer_0_Post_R | Fasten pull to drawer face | PASS | A through-bore accepts the shaft and the flange bears on the finished face. Opposing surface contact is approximately 387.5 square millimeters. |
| J051 | Drawer_0_Box / Drawer_0_Post_R | Carry pull through box front | PASS | The shaft passes through a matching opening in the 11 mm wall. The inner end projects into the box by about 1.6 mm. Opposing surface contact is approximately 186.8 square millimeters. |
| J052 | Drawer_0_Bar / Drawer_0_Post_R | Join pull bar to support | PASS | The bar is relieved at the post. A section down the shaft meets the back of the bar at Y -212.5 mm. Opposing surface contact is approximately 114.7 square millimeters. |
| J053 | Drawer_1_Front / Drawer_1_Box | Recess drawer box into front | PASS | The rear recess is 5.5 mm deep and the front and box share the Y -175.5 mm shoulder across the mating rectangle. Opposing surface contact is approximately 52799.6 square millimeters. |
| J054 | Divider / Drawer_1_Runner_L | Hold the drawer runner | PASS | The 21 mm runner seats in a 5 mm side slot. Its shoulder is supported along 363 mm. Opposing surface contact is approximately 7360.0 square millimeters. |
| J055 | Drawer_1_Box / Drawer_1_Runner_L | Carry drawer box | PASS | The box has 10 mm bearing width on this runner and clears the cabinet side. The box floor is 6 mm thick. Opposing surface contact is approximately 3580.0 square millimeters. |
| J056 | Case_Right / Drawer_1_Runner_R | Hold the drawer runner | PASS | The 21 mm runner seats in a 5 mm side slot. Its shoulder is supported along 363 mm. Opposing surface contact is approximately 7360.0 square millimeters. |
| J057 | Drawer_1_Box / Drawer_1_Runner_R | Carry drawer box | PASS | The box has 10 mm bearing width on this runner and clears the cabinet side. The box floor is 6 mm thick. Opposing surface contact is approximately 3580.0 square millimeters. |
| J058 | Drawer_1_Front / Drawer_1_Post_L | Fasten pull to drawer face | PASS | A through-bore accepts the shaft and the flange bears on the finished face. Opposing surface contact is approximately 387.5 square millimeters. |
| J059 | Drawer_1_Box / Drawer_1_Post_L | Carry pull through box front | PASS | The shaft passes through a matching opening in the 11 mm wall. The inner end projects into the box by about 1.6 mm. Opposing surface contact is approximately 186.8 square millimeters. |
| J060 | Drawer_1_Bar / Drawer_1_Post_L | Join pull bar to support | PASS | The bar is relieved at the post. A section down the shaft meets the back of the bar at Y -212.5 mm. Opposing surface contact is approximately 114.9 square millimeters. |
| J061 | Drawer_1_Front / Drawer_1_Post_R | Fasten pull to drawer face | PASS | A through-bore accepts the shaft and the flange bears on the finished face. Opposing surface contact is approximately 387.5 square millimeters. |
| J062 | Drawer_1_Box / Drawer_1_Post_R | Carry pull through box front | PASS | The shaft passes through a matching opening in the 11 mm wall. The inner end projects into the box by about 1.6 mm. Opposing surface contact is approximately 186.8 square millimeters. |
| J063 | Drawer_1_Bar / Drawer_1_Post_R | Join pull bar to support | PASS | The bar is relieved at the post. A section down the shaft meets the back of the bar at Y -212.5 mm. Opposing surface contact is approximately 114.7 square millimeters. |
| J064 | Drawer_2_Front / Drawer_2_Box | Recess drawer box into front | PASS | The rear recess is 5.5 mm deep and the front and box share the Y -175.5 mm shoulder across the mating rectangle. Opposing surface contact is approximately 46394.6 square millimeters. |
| J065 | Divider / Drawer_2_Runner_L | Hold the drawer runner | PASS | The 21 mm runner seats in a 5 mm side slot. Its shoulder is supported along 363 mm. Opposing surface contact is approximately 7360.0 square millimeters. |
| J066 | Drawer_2_Box / Drawer_2_Runner_L | Carry drawer box | PASS | The box has 10 mm bearing width on this runner and clears the cabinet side. The box floor is 6 mm thick. Opposing surface contact is approximately 3580.0 square millimeters. |
| J067 | Case_Right / Drawer_2_Runner_R | Hold the drawer runner | PASS | The 21 mm runner seats in a 5 mm side slot. Its shoulder is supported along 363 mm. Opposing surface contact is approximately 7360.0 square millimeters. |
| J068 | Drawer_2_Box / Drawer_2_Runner_R | Carry drawer box | PASS | The box has 10 mm bearing width on this runner and clears the cabinet side. The box floor is 6 mm thick. Opposing surface contact is approximately 3580.0 square millimeters. |
| J069 | Drawer_2_Front / Drawer_2_Post_L | Fasten pull to drawer face | PASS | A through-bore accepts the shaft and the flange bears on the finished face. Opposing surface contact is approximately 387.5 square millimeters. |
| J070 | Drawer_2_Box / Drawer_2_Post_L | Carry pull through box front | PASS | The shaft passes through a matching opening in the 11 mm wall. The inner end projects into the box by about 1.6 mm. Opposing surface contact is approximately 186.8 square millimeters. |
| J071 | Drawer_2_Bar / Drawer_2_Post_L | Join pull bar to support | PASS | The bar is relieved at the post. A section down the shaft meets the back of the bar at Y -212.5 mm. Opposing surface contact is approximately 114.9 square millimeters. |
| J072 | Drawer_2_Front / Drawer_2_Post_R | Fasten pull to drawer face | PASS | A through-bore accepts the shaft and the flange bears on the finished face. Opposing surface contact is approximately 387.5 square millimeters. |
| J073 | Drawer_2_Box / Drawer_2_Post_R | Carry pull through box front | PASS | The shaft passes through a matching opening in the 11 mm wall. The inner end projects into the box by about 1.6 mm. Opposing surface contact is approximately 186.8 square millimeters. |
| J074 | Drawer_2_Bar / Drawer_2_Post_R | Join pull bar to support | PASS | The bar is relieved at the post. A section down the shaft meets the back of the bar at Y -212.5 mm. Opposing surface contact is approximately 114.7 square millimeters. |
| J075 | Case_Bottom / Leg_FL_Brass_Foot | Carry the case bottom | PASS | The leg shoulder abuts the underside at Z 255 mm. Opposing surface contact is approximately 1906.0 square millimeters. |
| J076 | Leg_FL_Brass_Foot / Glide_FL | Transfer foot load to glide | PASS | The continuous leg and flared metal foot terminate on the pad at Z 3.4 mm. The upper brass finish is considered separately. Opposing surface contact is approximately 182.5 square millimeters. |
| J077 | Glide_FL / Ground | Stand on level surface | PASS | All 12 vertices around the pad base lie at Z 0 mm. |
| J078 | Leg_FL_Brass_Foot / Apron_Front | Secure the long apron | PASS | An 8 mm wide tenon reaches 13 mm into the matching side socket in the leg head. Opposing surface contact is approximately 2048.0 square millimeters. |
| J079 | Leg_FL_Brass_Foot / Apron_Left | Secure the end apron | PASS | The 8 by 29 mm tenon has its own 13 mm deep socket, clear of the adjacent tenon. Opposing surface contact is approximately 1818.0 square millimeters. |
| J080 | Case_Bottom / Leg_FR_Brass_Foot | Carry the case bottom | PASS | The leg shoulder abuts the underside at Z 255 mm. Opposing surface contact is approximately 1906.0 square millimeters. |
| J081 | Leg_FR_Brass_Foot / Glide_FR | Transfer foot load to glide | PASS | The continuous leg and flared metal foot terminate on the pad at Z 3.4 mm. The upper brass finish is considered separately. Opposing surface contact is approximately 182.5 square millimeters. |
| J082 | Glide_FR / Ground | Stand on level surface | PASS | All 12 vertices around the pad base lie at Z 0 mm. |
| J083 | Leg_FR_Brass_Foot / Apron_Front | Secure the long apron | PASS | An 8 mm wide tenon reaches 13 mm into the matching side socket in the leg head. Opposing surface contact is approximately 2048.0 square millimeters. |
| J084 | Leg_FR_Brass_Foot / Apron_Right | Secure the end apron | PASS | The 8 by 29 mm tenon has its own 13 mm deep socket, clear of the adjacent tenon. Opposing surface contact is approximately 1818.0 square millimeters. |
| J085 | Case_Bottom / Leg_BL_Brass_Foot | Carry the case bottom | PASS | The leg shoulder abuts the underside at Z 255 mm. Opposing surface contact is approximately 1906.0 square millimeters. |
| J086 | Leg_BL_Brass_Foot / Glide_BL | Transfer foot load to glide | PASS | The continuous leg and flared metal foot terminate on the pad at Z 3.4 mm. The upper brass finish is considered separately. Opposing surface contact is approximately 182.5 square millimeters. |
| J087 | Glide_BL / Ground | Stand on level surface | PASS | All 12 vertices around the pad base lie at Z 0 mm. |
| J088 | Leg_BL_Brass_Foot / Apron_Back | Secure the long apron | PASS | An 8 mm wide tenon reaches 13 mm into the matching side socket in the leg head. Opposing surface contact is approximately 2048.0 square millimeters. |
| J089 | Leg_BL_Brass_Foot / Apron_Left | Secure the end apron | PASS | The 8 by 29 mm tenon has its own 13 mm deep socket, clear of the adjacent tenon. Opposing surface contact is approximately 1818.0 square millimeters. |
| J090 | Case_Bottom / Leg_BR_Brass_Foot | Carry the case bottom | PASS | The leg shoulder abuts the underside at Z 255 mm. Opposing surface contact is approximately 1906.0 square millimeters. |
| J091 | Leg_BR_Brass_Foot / Glide_BR | Transfer foot load to glide | PASS | The continuous leg and flared metal foot terminate on the pad at Z 3.4 mm. The upper brass finish is considered separately. Opposing surface contact is approximately 182.5 square millimeters. |
| J092 | Glide_BR / Ground | Stand on level surface | PASS | All 12 vertices around the pad base lie at Z 0 mm. |
| J093 | Leg_BR_Brass_Foot / Apron_Back | Secure the long apron | PASS | An 8 mm wide tenon reaches 13 mm into the matching side socket in the leg head. Opposing surface contact is approximately 2048.0 square millimeters. |
| J094 | Leg_BR_Brass_Foot / Apron_Right | Secure the end apron | PASS | The 8 by 29 mm tenon has its own 13 mm deep socket, clear of the adjacent tenon. Opposing surface contact is approximately 1818.0 square millimeters. |
| J095 | Case_Bottom / Apron_Front | Distribute cabinet weight | PASS | The upper face is flush with the underside of the case at Z 255 mm. Opposing surface contact is approximately 19920.0 square millimeters. |
| J096 | Case_Bottom / Apron_Back | Distribute cabinet weight | PASS | The upper face is flush with the underside of the case at Z 255 mm. Opposing surface contact is approximately 19920.0 square millimeters. |
| J097 | Case_Bottom / Apron_Left | Distribute cabinet weight | PASS | The upper face is flush with the underside of the case at Z 255 mm. Opposing surface contact is approximately 4720.0 square millimeters. |
| J098 | Case_Bottom / Cross_Rail_Left | Distribute cabinet weight | PASS | The upper face is flush with the underside of the case at Z 255 mm. Opposing surface contact is approximately 5200.0 square millimeters. |
| J099 | Case_Bottom / Apron_Right | Distribute cabinet weight | PASS | The upper face is flush with the underside of the case at Z 255 mm. Opposing surface contact is approximately 4720.0 square millimeters. |
| J100 | Case_Bottom / Cross_Rail_Right | Distribute cabinet weight | PASS | The upper face is flush with the underside of the case at Z 255 mm. Opposing surface contact is approximately 5200.0 square millimeters. |
| J101 | Apron_Front / Apron_Left | Keep perpendicular apron ends separate | PASS | The bounding boxes overlap at the corner. The tenons and shoulders are offset and terminate in distinct pockets of the same leg. |
| J102 | Apron_Front / Apron_Right | Keep perpendicular apron ends separate | PASS | The bounding boxes overlap at the corner. The tenons and shoulders are offset and terminate in distinct pockets of the same leg. |
| J103 | Apron_Front / Cross_Rail_Left | Tie long aprons together | PASS | The cross rail enters an 8 mm wide, 9 mm deep socket with a full shoulder. Opposing surface contact is approximately 1408.0 square millimeters. |
| J104 | Apron_Front / Cross_Rail_Right | Tie long aprons together | PASS | The cross rail enters an 8 mm wide, 9 mm deep socket with a full shoulder. Opposing surface contact is approximately 1408.0 square millimeters. |
| J105 | Apron_Back / Apron_Left | Keep perpendicular apron ends separate | PASS | The bounding boxes overlap at the corner. The tenons and shoulders are offset and terminate in distinct pockets of the same leg. |
| J106 | Apron_Back / Apron_Right | Keep perpendicular apron ends separate | PASS | The bounding boxes overlap at the corner. The tenons and shoulders are offset and terminate in distinct pockets of the same leg. |
| J107 | Apron_Back / Cross_Rail_Left | Tie long aprons together | PASS | The cross rail enters an 8 mm wide, 9 mm deep socket with a full shoulder. Opposing surface contact is approximately 1408.0 square millimeters. |
| J108 | Apron_Back / Cross_Rail_Right | Tie long aprons together | PASS | The cross rail enters an 8 mm wide, 9 mm deep socket with a full shoulder. Opposing surface contact is approximately 1408.0 square millimeters. |
| J109 | Cross_Rail_Left / Case_Screw_Left_Front | Clamp cross rail | PASS | The shaft passes up through the rail and the screw head is accessible underneath. Only the fastener occupies the wood. |
| J110 | Case_Bottom / Case_Screw_Left_Front | Anchor the rail to the case | PASS | The tip ends at Z 267 mm, 12 mm inside the 22 mm bottom panel, clear of the interior. |
| J111 | Cross_Rail_Left / Case_Screw_Left_Back | Clamp cross rail | PASS | The shaft passes up through the rail and the screw head is accessible underneath. Only the fastener occupies the wood. |
| J112 | Case_Bottom / Case_Screw_Left_Back | Anchor the rail to the case | PASS | The tip ends at Z 267 mm, 12 mm inside the 22 mm bottom panel, clear of the interior. |
| J113 | Cross_Rail_Right / Case_Screw_Right_Front | Clamp cross rail | PASS | The shaft passes up through the rail and the screw head is accessible underneath. Only the fastener occupies the wood. |
| J114 | Case_Bottom / Case_Screw_Right_Front | Anchor the rail to the case | PASS | The tip ends at Z 267 mm, 12 mm inside the 22 mm bottom panel, clear of the interior. |
| J115 | Cross_Rail_Right / Case_Screw_Right_Back | Clamp cross rail | PASS | The shaft passes up through the rail and the screw head is accessible underneath. Only the fastener occupies the wood. |
| J116 | Case_Bottom / Case_Screw_Right_Back | Anchor the rail to the case | PASS | The tip ends at Z 267 mm, 12 mm inside the 22 mm bottom panel, clear of the interior. |
| J117 | Case_Bottom / Door_Front_Rail_Bottom | Pass lower door tongue through plinth | PASS | The routed slot receives the liner. The door tongue remains above the slot floor and rests on the liner. |
| J118 | Case_Top / Door_Front_Rail_Top | Guide upper tongue | PASS | The tongue reaches Z 743 mm in a slot ending at 747 mm. Four millimeters of headroom permit sliding. |
| J119 | Track_Liner_0 / Door_Front_Rail_Bottom | Bear the sliding door | PASS | The 6.4 mm tongue rests at Z 271.5 mm. The 8 mm liner opening allows 0.8 mm lateral clearance on either side. Opposing surface contact is approximately 2579.2 square millimeters. |
| J120 | Door_Front_Tambour_L / Door_Front_Tambour_Backing | Bond ribs to backing | PASS | All eleven individual ribs have contact. The smallest measured patch is 5935.78 square millimeters. Opposing surface contact is approximately 65293.7 square millimeters. |
| J121 | Door_Front_Tambour_L / Door_Front_Rail_Bottom | Seat rib ends in rail | PASS | All eleven individual ribs have contact. The smallest measured patch is 40.57 square millimeters. Opposing surface contact is approximately 446.3 square millimeters. |
| J122 | Door_Front_Tambour_L / Door_Front_Rail_Top | Seat rib ends in rail | PASS | All eleven individual ribs have contact. The smallest measured patch is 40.57 square millimeters. Opposing surface contact is approximately 446.3 square millimeters. |
| J123 | Door_Front_Tambour_R / Door_Front_Tambour_Backing | Bond ribs to backing | PASS | All eleven individual ribs have contact. The smallest measured patch is 5935.78 square millimeters. Opposing surface contact is approximately 65293.8 square millimeters. |
| J124 | Door_Front_Tambour_R / Door_Front_Rail_Bottom | Seat rib ends in rail | PASS | All eleven individual ribs have contact. The smallest measured patch is 40.57 square millimeters. Opposing surface contact is approximately 446.3 square millimeters. |
| J125 | Door_Front_Tambour_R / Door_Front_Rail_Top | Seat rib ends in rail | PASS | All eleven individual ribs have contact. The smallest measured patch is 40.57 square millimeters. Opposing surface contact is approximately 446.3 square millimeters. |
| J126 | Door_Front_Tambour_Backing / Door_Front_Stile_L | Capture door backing | PASS | The thin rear web sits in the vertical groove at the stile edge. Opposing surface contact is approximately 6618.6 square millimeters. |
| J127 | Door_Front_Stile_L / Door_Front_Rail_Bottom | Connect rail tenon to stile | PASS | The rail enters a matching 14 mm deep mortise. The exposed stile face remains continuous. Opposing surface contact is approximately 1410.0 square millimeters. |
| J128 | Door_Front_Stile_L / Door_Front_Rail_Top | Connect rail tenon to stile | PASS | The rail enters a matching 14 mm deep mortise. The exposed stile face remains continuous. Opposing surface contact is approximately 1410.0 square millimeters. |
| J129 | Door_Front_Tambour_Backing / Door_Front_Stile_R | Capture door backing | PASS | The thin rear web sits in the vertical groove at the stile edge. Opposing surface contact is approximately 6618.6 square millimeters. |
| J130 | Door_Front_Stile_R / Door_Front_Rail_Bottom | Connect rail tenon to stile | PASS | The rail enters a matching 14 mm deep mortise. The exposed stile face remains continuous. Opposing surface contact is approximately 1410.0 square millimeters. |
| J131 | Door_Front_Stile_R / Door_Front_Rail_Top | Connect rail tenon to stile | PASS | The rail enters a matching 14 mm deep mortise. The exposed stile face remains continuous. Opposing surface contact is approximately 1410.0 square millimeters. |
| J132 | Door_Front_Tambour_Backing / Door_Front_Rail_Bottom | Capture the horizontal backing edge | PASS | The backing seats behind the ribs in the rail groove. Opposing surface contact is approximately 4403.8 square millimeters. |
| J133 | Door_Front_Tambour_Backing / Door_Front_Rail_Top | Capture the horizontal backing edge | PASS | The backing seats behind the ribs in the rail groove. Opposing surface contact is approximately 4403.8 square millimeters. |
| J134 | Door_Front_Stile_L / Door_Front_Finger_Pull | Recess finger cup into outer stile | PASS | An open cup has a recessed interior and a bearing flange. The stile is pocketed with a solid back. Opposing surface contact is approximately 489.1 square millimeters. |
| J135 | Case_Bottom / Door_Rear_Rail_Bottom | Pass lower door tongue through plinth | PASS | The routed slot receives the liner. The door tongue remains above the slot floor and rests on the liner. |
| J136 | Case_Top / Door_Rear_Rail_Top | Guide upper tongue | PASS | The tongue reaches Z 743 mm in a slot ending at 747 mm. Four millimeters of headroom permit sliding. |
| J137 | Track_Liner_1 / Door_Rear_Rail_Bottom | Bear the sliding door | PASS | The 6.4 mm tongue rests at Z 271.5 mm. The 8 mm liner opening allows 0.8 mm lateral clearance on either side. Opposing surface contact is approximately 2579.2 square millimeters. |
| J138 | Door_Rear_Tambour_L / Door_Rear_Tambour_Backing | Bond ribs to backing | PASS | All eleven individual ribs have contact. The smallest measured patch is 5935.79 square millimeters. Opposing surface contact is approximately 65293.7 square millimeters. |
| J139 | Door_Rear_Tambour_L / Door_Rear_Rail_Bottom | Seat rib ends in rail | PASS | All eleven individual ribs have contact. The smallest measured patch is 40.57 square millimeters. Opposing surface contact is approximately 446.3 square millimeters. |
| J140 | Door_Rear_Tambour_L / Door_Rear_Rail_Top | Seat rib ends in rail | PASS | All eleven individual ribs have contact. The smallest measured patch is 40.57 square millimeters. Opposing surface contact is approximately 446.3 square millimeters. |
| J141 | Door_Rear_Tambour_R / Door_Rear_Tambour_Backing | Bond ribs to backing | PASS | All eleven individual ribs have contact. The smallest measured patch is 5935.79 square millimeters. Opposing surface contact is approximately 65293.7 square millimeters. |
| J142 | Door_Rear_Tambour_R / Door_Rear_Rail_Bottom | Seat rib ends in rail | PASS | All eleven individual ribs have contact. The smallest measured patch is 40.57 square millimeters. Opposing surface contact is approximately 446.3 square millimeters. |
| J143 | Door_Rear_Tambour_R / Door_Rear_Rail_Top | Seat rib ends in rail | PASS | All eleven individual ribs have contact. The smallest measured patch is 40.57 square millimeters. Opposing surface contact is approximately 446.3 square millimeters. |
| J144 | Door_Rear_Tambour_Backing / Door_Rear_Stile_L | Capture door backing | PASS | The thin rear web sits in the vertical groove at the stile edge. Opposing surface contact is approximately 6618.6 square millimeters. |
| J145 | Door_Rear_Stile_L / Door_Rear_Rail_Bottom | Connect rail tenon to stile | PASS | The rail enters a matching 14 mm deep mortise. The exposed stile face remains continuous. Opposing surface contact is approximately 1410.0 square millimeters. |
| J146 | Door_Rear_Stile_L / Door_Rear_Rail_Top | Connect rail tenon to stile | PASS | The rail enters a matching 14 mm deep mortise. The exposed stile face remains continuous. Opposing surface contact is approximately 1410.0 square millimeters. |
| J147 | Door_Rear_Tambour_Backing / Door_Rear_Stile_R | Capture door backing | PASS | The thin rear web sits in the vertical groove at the stile edge. Opposing surface contact is approximately 6618.6 square millimeters. |
| J148 | Door_Rear_Stile_R / Door_Rear_Rail_Bottom | Connect rail tenon to stile | PASS | The rail enters a matching 14 mm deep mortise. The exposed stile face remains continuous. Opposing surface contact is approximately 1410.0 square millimeters. |
| J149 | Door_Rear_Stile_R / Door_Rear_Rail_Top | Connect rail tenon to stile | PASS | The rail enters a matching 14 mm deep mortise. The exposed stile face remains continuous. Opposing surface contact is approximately 1410.0 square millimeters. |
| J150 | Door_Rear_Tambour_Backing / Door_Rear_Rail_Bottom | Capture the horizontal backing edge | PASS | The backing seats behind the ribs in the rail groove. Opposing surface contact is approximately 4403.8 square millimeters. |
| J151 | Door_Rear_Tambour_Backing / Door_Rear_Rail_Top | Capture the horizontal backing edge | PASS | The backing seats behind the ribs in the rail groove. Opposing surface contact is approximately 4403.8 square millimeters. |
| J152 | Door_Rear_Stile_R / Door_Rear_Finger_Pull | Recess finger cup into outer stile | PASS | An open cup has a recessed interior and a bearing flange. The stile is pocketed with a solid back. Opposing surface contact is approximately 489.1 square millimeters. |
| J153 | Door_Front_Stile_R / Door_Rear_Stile_L | Permit doors to bypass | PASS | The meeting stiles overlap by 40 mm horizontally with a 5 mm clear depth. The rear pull projects 1.2 mm, leaving 3.8 mm to the other door when sliding past. |

### Findings

- **F1 [S2]** — `Macro 4, right front brass ferrule at Z 42 to 47.2 mm. Also affects the rear track, pulls and other small UV islands.`
  - *Observed*: The upper lip of the ferrule has a black notch. Bilinear samples at GLB triangle centroids return RGB 0, 0, 0 in both albedo and packed occlusion, roughness and metalness for 620 triangles across 44 named parts. These include 32 on the front right foot, all 24 faces of its flat top annulus, 16 on the rear track liner and 52 on the front finger pull. The full FBX UVs reproduce the 620 samples with the same maps. Some patches are internal. The lip is visible in the close-up.
  - *Impact*: The brass edge loses its color and metal response and reads as an opening despite the continuous leg mesh. Small details have incomplete texture coverage.
  - *Fix*: Give each small UV island enough texels, ensure every covered face has a valid material sample and extend the baked colors into the gutters. Check all maps at the exported UVs, then recapture the ferrule, track and pulls under the same lighting.

## Round 6 — REJECT

- **Reviewed At**: `2026-12-26T01:23:07.966045+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A long low wooden sideboard on four splayed legs with gold-colored feet, two slatted sliding doors and three stacked drawers with bar pulls on the right.
- **Summary**: Reject for a repeatable lightmap overlap on all four feet. The direct UV1 audit supersedes the initial assessment based on UV0 and the reimport views. The case corners close cleanly, the two ribbed doors run in separate lined tracks and all three recessed boxes sit on runners. The brass lip is continuous in macro 4. The pulls, liners and four ferrules have finish coverage. Sampling the 2048 px color and packed maps at the triangle centers found zero empty pairs across the GLB and full FBX (7806 triangles each) and the 5508 triangle LOD1. Three dark corner samples in the GLB fall on miter faces completely covered by the adjoining side panels. The three reimports retain the silhouette, four points of support, rib spacing and pull layout. Recorded dimensions agree within 0.2 mm across the three files.

### Structural Review

- **fastening**: The 22 mm case boards have mating bevels. A housed divider and an 8 mm screwed back brace the case. Each drawer has two through-mounted bar supports and a box recessed into the front. Both ribbed panels have grooved frames and seated rail tenons. Each leg accepts two independent apron tenons and the cross rails are screwed to the base. I tested 148 pairs with overlapping bounds. Volume probes found shared wood and metal only along the eleven back screws and four rail screws. The 44 ribs each meet their backing and both rails.
- **load_path**: The 16 mm shelf transfers weight to paired cleats. Six runners support three 6 mm drawer floors. The two lower door tongues bear on their liners at Z 271.5 mm, with 4 mm free above the upper tongues. Loads reach the base through the sides and divider, then the cross rails, apron frame, leg shoulders, ferrules and glides.
- **stability**: The 1420 by 440 by 760 mm assembly rests on four flat pads. Forty-eight distinct GLB pad vertices lie at Z 0 mm with none below. Each full and reduced FBX pad has twelve floor vertices. The uniform-density closed assembly centroid is approximately (60.6, 0.6, 488.5) mm, with its projection 183.0 mm inside the support polygon.
- **material_grain_direction**: The top and drawer fronts have horizontal grain. Grain runs up the side panels, door stiles and individual ribs. Pale interior wood, dark backing, gold-toned hardware and matte glides remain distinct. The miter and track macros show no visible missing finish. No GLB triangle has an inward average shading normal. The secondary lightmap layout has a separate overlap affecting the four ferrules and adjoining leg shafts.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Case_Top | PASS |
| P002 | Case_Bottom | PASS |
| P003 | Case_Left | PASS |
| P004 | Case_Right | PASS |
| P005 | Divider | PASS |
| P006 | Back_Panel | PASS |
| P007 | Shelf | PASS |
| P008 | Shelf_Cleat_L | PASS |
| P009 | Shelf_Cleat_R | PASS |
| P010 | Track_Liner_0 | PASS |
| P011 | Track_Liner_1 | PASS |
| P012 | Back_Screw_0 | PASS |
| P013 | Back_Screw_1 | PASS |
| P014 | Back_Screw_2 | PASS |
| P015 | Back_Screw_3 | PASS |
| P016 | Back_Screw_4 | PASS |
| P017 | Back_Screw_5 | PASS |
| P018 | Back_Screw_6 | PASS |
| P019 | Back_Screw_7 | PASS |
| P020 | Back_Screw_8 | PASS |
| P021 | Back_Screw_9 | PASS |
| P022 | Back_Screw_10 | PASS |
| P023 | Drawer_0_Front | PASS |
| P024 | Drawer_0_Box | PASS |
| P025 | Drawer_0_Runner_L | PASS |
| P026 | Drawer_0_Runner_R | PASS |
| P027 | Drawer_0_Bar | PASS |
| P028 | Drawer_0_Post_L | PASS |
| P029 | Drawer_0_Post_R | PASS |
| P030 | Drawer_1_Front | PASS |
| P031 | Drawer_1_Box | PASS |
| P032 | Drawer_1_Runner_L | PASS |
| P033 | Drawer_1_Runner_R | PASS |
| P034 | Drawer_1_Bar | PASS |
| P035 | Drawer_1_Post_L | PASS |
| P036 | Drawer_1_Post_R | PASS |
| P037 | Drawer_2_Front | PASS |
| P038 | Drawer_2_Box | PASS |
| P039 | Drawer_2_Runner_L | PASS |
| P040 | Drawer_2_Runner_R | PASS |
| P041 | Drawer_2_Bar | PASS |
| P042 | Drawer_2_Post_L | PASS |
| P043 | Drawer_2_Post_R | PASS |
| P044 | Leg_FL_Brass_Foot | FAIL F1 |
| P045 | Glide_FL | PASS |
| P046 | Leg_FR_Brass_Foot | FAIL F1 |
| P047 | Glide_FR | PASS |
| P048 | Leg_BL_Brass_Foot | FAIL F1 |
| P049 | Glide_BL | PASS |
| P050 | Leg_BR_Brass_Foot | FAIL F1 |
| P051 | Glide_BR | PASS |
| P052 | Apron_Front | PASS |
| P053 | Apron_Back | PASS |
| P054 | Apron_Left | PASS |
| P055 | Cross_Rail_Left | PASS |
| P056 | Case_Screw_Left_Front | PASS |
| P057 | Case_Screw_Left_Back | PASS |
| P058 | Apron_Right | PASS |
| P059 | Cross_Rail_Right | PASS |
| P060 | Case_Screw_Right_Front | PASS |
| P061 | Case_Screw_Right_Back | PASS |
| P062 | Door_Front_Tambour_L | PASS |
| P063 | Door_Front_Tambour_R | PASS |
| P064 | Door_Front_Tambour_Backing | PASS |
| P065 | Door_Front_Stile_L | PASS |
| P066 | Door_Front_Stile_R | PASS |
| P067 | Door_Front_Rail_Bottom | PASS |
| P068 | Door_Front_Rail_Top | PASS |
| P069 | Door_Front_Finger_Pull | PASS |
| P070 | Door_Rear_Tambour_L | PASS |
| P071 | Door_Rear_Tambour_R | PASS |
| P072 | Door_Rear_Tambour_Backing | PASS |
| P073 | Door_Rear_Stile_L | PASS |
| P074 | Door_Rear_Stile_R | PASS |
| P075 | Door_Rear_Rail_Bottom | PASS |
| P076 | Door_Rear_Rail_Top | PASS |
| P077 | Door_Rear_Finger_Pull | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Case_Top / Case_Left | Close the case miter | PASS | The bevel faces share a 45 degree plane. A section at Z 267 mm has an exact transition at absolute X 698 mm on the bottom corners. The upper two corners also have continuous face contact. Opposing surface contact is approximately 12181.1 square millimeters. |
| J002 | Case_Top / Case_Right | Close the case miter | PASS | The bevel faces share a 45 degree plane. A section at Z 267 mm has an exact transition at absolute X 698 mm on the bottom corners. The upper two corners also have continuous face contact. Opposing surface contact is approximately 12181.1 square millimeters. |
| J003 | Case_Top / Divider | Secure the divider | PASS | The 18 mm divider sits in a 6 mm deep recess. The board terminates against the socket floor. Opposing surface contact is approximately 10195.2 square millimeters. |
| J004 | Case_Top / Back_Panel | Seat rear panel in rabbet | PASS | The 8 mm panel sits at Y 206 to 214 mm. The rear lip extends another 6 mm. Opposing surface contact is approximately 15009.2 square millimeters. |
| J005 | Case_Bottom / Case_Left | Close the case miter | PASS | The bevel faces share a 45 degree plane. A section at Z 267 mm has an exact transition at absolute X 698 mm on the bottom corners. The upper two corners also have continuous face contact. Opposing surface contact is approximately 12181.1 square millimeters. |
| J006 | Case_Bottom / Case_Right | Close the case miter | PASS | The bevel faces share a 45 degree plane. A section at Z 267 mm has an exact transition at absolute X 698 mm on the bottom corners. The upper two corners also have continuous face contact. Opposing surface contact is approximately 12181.1 square millimeters. |
| J007 | Case_Bottom / Divider | Secure the divider | PASS | The 18 mm divider sits in a 6 mm deep recess. The board terminates against the socket floor. Opposing surface contact is approximately 10195.2 square millimeters. |
| J008 | Case_Bottom / Back_Panel | Seat rear panel in rabbet | PASS | The 8 mm panel sits at Y 206 to 214 mm. The rear lip extends another 6 mm. Opposing surface contact is approximately 15009.2 square millimeters. |
| J009 | Case_Left / Back_Panel | Support rear panel | PASS | The panel rests against the rear shoulder. The outer rebates leave 0.3 mm of edge clearance. Opposing surface contact is approximately 5143.7 square millimeters. |
| J010 | Case_Right / Back_Panel | Support rear panel | PASS | The panel rests against the rear shoulder. The outer rebates leave 0.3 mm of edge clearance. Opposing surface contact is approximately 5143.7 square millimeters. |
| J011 | Divider / Back_Panel | Support rear panel | PASS | The panel rests against the rear shoulder. The outer rebates leave 0.3 mm of edge clearance. Opposing surface contact is approximately 7341.4 square millimeters. |
| J012 | Case_Left / Shelf | Receive shelf end | PASS | The 16 mm shelf meets its side support and leaves space behind the doors. Opposing surface contact is approximately 4662.0 square millimeters. |
| J013 | Case_Left / Shelf_Cleat_L | Locate supporting cleat | PASS | Each 20 mm cleat enters a matching 5 mm slot. The exposed width supports the shelf. Opposing surface contact is approximately 7580.0 square millimeters. |
| J014 | Shelf / Shelf_Cleat_L | Carry shelf | PASS | The upper face at Z 500 mm supports the shelf underside without a gap. Opposing surface contact is approximately 4340.0 square millimeters. |
| J015 | Divider / Shelf | Receive shelf end | PASS | The 16 mm shelf meets its side support and leaves space behind the doors. Opposing surface contact is approximately 4662.0 square millimeters. |
| J016 | Divider / Shelf_Cleat_R | Locate supporting cleat | PASS | Each 20 mm cleat enters a matching 5 mm slot. The exposed width supports the shelf. Opposing surface contact is approximately 7580.0 square millimeters. |
| J017 | Shelf / Shelf_Cleat_R | Carry shelf | PASS | The upper face at Z 500 mm supports the shelf underside without a gap. Opposing surface contact is approximately 4340.0 square millimeters. |
| J018 | Back_Panel / Back_Screw_0 | Clamp rear panel | PASS | The screw crosses the 8 mm panel and has its head outboard. Shaft occupancy is confined to the fastening path. |
| J019 | Case_Bottom / Back_Screw_0 | Anchor back screw | PASS | The shaft extends to Y 190 mm, approximately 16 mm into the receiving board. No exterior breakthrough. |
| J020 | Back_Panel / Back_Screw_1 | Clamp rear panel | PASS | The screw crosses the 8 mm panel and has its head outboard. Shaft occupancy is confined to the fastening path. |
| J021 | Case_Bottom / Back_Screw_1 | Anchor back screw | PASS | The shaft extends to Y 190 mm, approximately 16 mm into the receiving board. No exterior breakthrough. |
| J022 | Back_Panel / Back_Screw_2 | Clamp rear panel | PASS | The screw crosses the 8 mm panel and has its head outboard. Shaft occupancy is confined to the fastening path. |
| J023 | Case_Bottom / Back_Screw_2 | Anchor back screw | PASS | The shaft extends to Y 190 mm, approximately 16 mm into the receiving board. No exterior breakthrough. |
| J024 | Back_Panel / Back_Screw_3 | Clamp rear panel | PASS | The screw crosses the 8 mm panel and has its head outboard. Shaft occupancy is confined to the fastening path. |
| J025 | Case_Bottom / Back_Screw_3 | Anchor back screw | PASS | The shaft extends to Y 190 mm, approximately 16 mm into the receiving board. No exterior breakthrough. |
| J026 | Back_Panel / Back_Screw_4 | Clamp rear panel | PASS | The screw crosses the 8 mm panel and has its head outboard. Shaft occupancy is confined to the fastening path. |
| J027 | Case_Top / Back_Screw_4 | Anchor back screw | PASS | The shaft extends to Y 190 mm, approximately 16 mm into the receiving board. No exterior breakthrough. |
| J028 | Back_Panel / Back_Screw_5 | Clamp rear panel | PASS | The screw crosses the 8 mm panel and has its head outboard. Shaft occupancy is confined to the fastening path. |
| J029 | Case_Top / Back_Screw_5 | Anchor back screw | PASS | The shaft extends to Y 190 mm, approximately 16 mm into the receiving board. No exterior breakthrough. |
| J030 | Back_Panel / Back_Screw_6 | Clamp rear panel | PASS | The screw crosses the 8 mm panel and has its head outboard. Shaft occupancy is confined to the fastening path. |
| J031 | Case_Top / Back_Screw_6 | Anchor back screw | PASS | The shaft extends to Y 190 mm, approximately 16 mm into the receiving board. No exterior breakthrough. |
| J032 | Back_Panel / Back_Screw_7 | Clamp rear panel | PASS | The screw crosses the 8 mm panel and has its head outboard. Shaft occupancy is confined to the fastening path. |
| J033 | Case_Top / Back_Screw_7 | Anchor back screw | PASS | The shaft extends to Y 190 mm, approximately 16 mm into the receiving board. No exterior breakthrough. |
| J034 | Back_Panel / Back_Screw_8 | Clamp rear panel | PASS | The screw crosses the 8 mm panel and has its head outboard. Shaft occupancy is confined to the fastening path. |
| J035 | Case_Left / Back_Screw_8 | Anchor back screw | PASS | The shaft extends to Y 190 mm, approximately 16 mm into the receiving board. No exterior breakthrough. |
| J036 | Back_Panel / Back_Screw_9 | Clamp rear panel | PASS | The screw crosses the 8 mm panel and has its head outboard. Shaft occupancy is confined to the fastening path. |
| J037 | Divider / Back_Screw_9 | Anchor back screw | PASS | The shaft extends to Y 190 mm, approximately 16 mm into the receiving board. No exterior breakthrough. |
| J038 | Back_Panel / Back_Screw_10 | Clamp rear panel | PASS | The screw crosses the 8 mm panel and has its head outboard. Shaft occupancy is confined to the fastening path. |
| J039 | Case_Right / Back_Screw_10 | Anchor back screw | PASS | The shaft extends to Y 190 mm, approximately 16 mm into the receiving board. No exterior breakthrough. |
| J040 | Case_Bottom / Track_Liner_0 | Seat track liner | PASS | A 10 mm wide routed channel receives the liner at Z 270.5 mm. Opposing surface contact is approximately 21386.0 square millimeters. |
| J041 | Case_Bottom / Track_Liner_1 | Seat track liner | PASS | A 10 mm wide routed channel receives the liner at Z 270.5 mm. Opposing surface contact is approximately 21386.0 square millimeters. |
| J042 | Drawer_0_Front / Drawer_0_Box | Recess drawer box into front | PASS | The rear recess is 5.5 mm deep and the front and box share the Y -175.5 mm shoulder across the mating rectangle. Opposing surface contact is approximately 60058.6 square millimeters. |
| J043 | Divider / Drawer_0_Runner_L | Hold the drawer runner | PASS | The 21 mm runner seats in a 5 mm side slot. Its shoulder is supported along 363 mm. Opposing surface contact is approximately 7360.0 square millimeters. |
| J044 | Drawer_0_Box / Drawer_0_Runner_L | Carry drawer box | PASS | The box has 10 mm bearing width on this runner and clears the cabinet side. The box floor is 6 mm thick. Opposing surface contact is approximately 3580.0 square millimeters. |
| J045 | Case_Right / Drawer_0_Runner_R | Hold the drawer runner | PASS | The 21 mm runner seats in a 5 mm side slot. Its shoulder is supported along 363 mm. Opposing surface contact is approximately 7360.0 square millimeters. |
| J046 | Drawer_0_Box / Drawer_0_Runner_R | Carry drawer box | PASS | The box has 10 mm bearing width on this runner and clears the cabinet side. The box floor is 6 mm thick. Opposing surface contact is approximately 3580.0 square millimeters. |
| J047 | Drawer_0_Front / Drawer_0_Post_L | Fasten pull to drawer face | PASS | A through-bore accepts the shaft and the flange bears on the finished face. Opposing surface contact is approximately 387.5 square millimeters. |
| J048 | Drawer_0_Box / Drawer_0_Post_L | Carry pull through box front | PASS | The shaft passes through a matching opening in the 11 mm wall. The inner end projects into the box by about 1.6 mm. Opposing surface contact is approximately 186.8 square millimeters. |
| J049 | Drawer_0_Bar / Drawer_0_Post_L | Join pull bar to support | PASS | The bar is relieved at the post. A section down the shaft meets the back of the bar at Y -212.5 mm. Opposing surface contact is approximately 114.9 square millimeters. |
| J050 | Drawer_0_Front / Drawer_0_Post_R | Fasten pull to drawer face | PASS | A through-bore accepts the shaft and the flange bears on the finished face. Opposing surface contact is approximately 387.5 square millimeters. |
| J051 | Drawer_0_Box / Drawer_0_Post_R | Carry pull through box front | PASS | The shaft passes through a matching opening in the 11 mm wall. The inner end projects into the box by about 1.6 mm. Opposing surface contact is approximately 186.8 square millimeters. |
| J052 | Drawer_0_Bar / Drawer_0_Post_R | Join pull bar to support | PASS | The bar is relieved at the post. A section down the shaft meets the back of the bar at Y -212.5 mm. Opposing surface contact is approximately 114.7 square millimeters. |
| J053 | Drawer_1_Front / Drawer_1_Box | Recess drawer box into front | PASS | The rear recess is 5.5 mm deep and the front and box share the Y -175.5 mm shoulder across the mating rectangle. Opposing surface contact is approximately 52799.6 square millimeters. |
| J054 | Divider / Drawer_1_Runner_L | Hold the drawer runner | PASS | The 21 mm runner seats in a 5 mm side slot. Its shoulder is supported along 363 mm. Opposing surface contact is approximately 7360.0 square millimeters. |
| J055 | Drawer_1_Box / Drawer_1_Runner_L | Carry drawer box | PASS | The box has 10 mm bearing width on this runner and clears the cabinet side. The box floor is 6 mm thick. Opposing surface contact is approximately 3580.0 square millimeters. |
| J056 | Case_Right / Drawer_1_Runner_R | Hold the drawer runner | PASS | The 21 mm runner seats in a 5 mm side slot. Its shoulder is supported along 363 mm. Opposing surface contact is approximately 7360.0 square millimeters. |
| J057 | Drawer_1_Box / Drawer_1_Runner_R | Carry drawer box | PASS | The box has 10 mm bearing width on this runner and clears the cabinet side. The box floor is 6 mm thick. Opposing surface contact is approximately 3580.0 square millimeters. |
| J058 | Drawer_1_Front / Drawer_1_Post_L | Fasten pull to drawer face | PASS | A through-bore accepts the shaft and the flange bears on the finished face. Opposing surface contact is approximately 387.5 square millimeters. |
| J059 | Drawer_1_Box / Drawer_1_Post_L | Carry pull through box front | PASS | The shaft passes through a matching opening in the 11 mm wall. The inner end projects into the box by about 1.6 mm. Opposing surface contact is approximately 186.8 square millimeters. |
| J060 | Drawer_1_Bar / Drawer_1_Post_L | Join pull bar to support | PASS | The bar is relieved at the post. A section down the shaft meets the back of the bar at Y -212.5 mm. Opposing surface contact is approximately 114.9 square millimeters. |
| J061 | Drawer_1_Front / Drawer_1_Post_R | Fasten pull to drawer face | PASS | A through-bore accepts the shaft and the flange bears on the finished face. Opposing surface contact is approximately 387.5 square millimeters. |
| J062 | Drawer_1_Box / Drawer_1_Post_R | Carry pull through box front | PASS | The shaft passes through a matching opening in the 11 mm wall. The inner end projects into the box by about 1.6 mm. Opposing surface contact is approximately 186.8 square millimeters. |
| J063 | Drawer_1_Bar / Drawer_1_Post_R | Join pull bar to support | PASS | The bar is relieved at the post. A section down the shaft meets the back of the bar at Y -212.5 mm. Opposing surface contact is approximately 114.7 square millimeters. |
| J064 | Drawer_2_Front / Drawer_2_Box | Recess drawer box into front | PASS | The rear recess is 5.5 mm deep and the front and box share the Y -175.5 mm shoulder across the mating rectangle. Opposing surface contact is approximately 46394.6 square millimeters. |
| J065 | Divider / Drawer_2_Runner_L | Hold the drawer runner | PASS | The 21 mm runner seats in a 5 mm side slot. Its shoulder is supported along 363 mm. Opposing surface contact is approximately 7360.0 square millimeters. |
| J066 | Drawer_2_Box / Drawer_2_Runner_L | Carry drawer box | PASS | The box has 10 mm bearing width on this runner and clears the cabinet side. The box floor is 6 mm thick. Opposing surface contact is approximately 3580.0 square millimeters. |
| J067 | Case_Right / Drawer_2_Runner_R | Hold the drawer runner | PASS | The 21 mm runner seats in a 5 mm side slot. Its shoulder is supported along 363 mm. Opposing surface contact is approximately 7360.0 square millimeters. |
| J068 | Drawer_2_Box / Drawer_2_Runner_R | Carry drawer box | PASS | The box has 10 mm bearing width on this runner and clears the cabinet side. The box floor is 6 mm thick. Opposing surface contact is approximately 3580.0 square millimeters. |
| J069 | Drawer_2_Front / Drawer_2_Post_L | Fasten pull to drawer face | PASS | A through-bore accepts the shaft and the flange bears on the finished face. Opposing surface contact is approximately 387.5 square millimeters. |
| J070 | Drawer_2_Box / Drawer_2_Post_L | Carry pull through box front | PASS | The shaft passes through a matching opening in the 11 mm wall. The inner end projects into the box by about 1.6 mm. Opposing surface contact is approximately 186.8 square millimeters. |
| J071 | Drawer_2_Bar / Drawer_2_Post_L | Join pull bar to support | PASS | The bar is relieved at the post. A section down the shaft meets the back of the bar at Y -212.5 mm. Opposing surface contact is approximately 114.9 square millimeters. |
| J072 | Drawer_2_Front / Drawer_2_Post_R | Fasten pull to drawer face | PASS | A through-bore accepts the shaft and the flange bears on the finished face. Opposing surface contact is approximately 387.5 square millimeters. |
| J073 | Drawer_2_Box / Drawer_2_Post_R | Carry pull through box front | PASS | The shaft passes through a matching opening in the 11 mm wall. The inner end projects into the box by about 1.6 mm. Opposing surface contact is approximately 186.8 square millimeters. |
| J074 | Drawer_2_Bar / Drawer_2_Post_R | Join pull bar to support | PASS | The bar is relieved at the post. A section down the shaft meets the back of the bar at Y -212.5 mm. Opposing surface contact is approximately 114.7 square millimeters. |
| J075 | Case_Bottom / Leg_FL_Brass_Foot | Carry the case bottom | PASS | The leg shoulder abuts the underside at Z 255 mm. Opposing surface contact is approximately 1906.0 square millimeters. |
| J076 | Leg_FL_Brass_Foot / Glide_FL | Transfer foot load to glide | PASS | The continuous leg and flared metal foot terminate on the pad at Z 3.4 mm. The upper brass finish is considered separately. Opposing surface contact is approximately 182.5 square millimeters. |
| J077 | Glide_FL / Ground | Stand on level surface | PASS | All 12 vertices around the pad base lie at Z 0 mm. |
| J078 | Leg_FL_Brass_Foot / Apron_Front | Secure the long apron | PASS | An 8 mm wide tenon reaches 13 mm into the matching side socket in the leg head. Opposing surface contact is approximately 2048.0 square millimeters. |
| J079 | Leg_FL_Brass_Foot / Apron_Left | Secure the end apron | PASS | The 8 by 29 mm tenon has its own 13 mm deep socket, clear of the adjacent tenon. Opposing surface contact is approximately 1818.0 square millimeters. |
| J080 | Case_Bottom / Leg_FR_Brass_Foot | Carry the case bottom | PASS | The leg shoulder abuts the underside at Z 255 mm. Opposing surface contact is approximately 1906.0 square millimeters. |
| J081 | Leg_FR_Brass_Foot / Glide_FR | Transfer foot load to glide | PASS | The continuous leg and flared metal foot terminate on the pad at Z 3.4 mm. The upper brass finish is considered separately. Opposing surface contact is approximately 182.5 square millimeters. |
| J082 | Glide_FR / Ground | Stand on level surface | PASS | All 12 vertices around the pad base lie at Z 0 mm. |
| J083 | Leg_FR_Brass_Foot / Apron_Front | Secure the long apron | PASS | An 8 mm wide tenon reaches 13 mm into the matching side socket in the leg head. Opposing surface contact is approximately 2048.0 square millimeters. |
| J084 | Leg_FR_Brass_Foot / Apron_Right | Secure the end apron | PASS | The 8 by 29 mm tenon has its own 13 mm deep socket, clear of the adjacent tenon. Opposing surface contact is approximately 1818.0 square millimeters. |
| J085 | Case_Bottom / Leg_BL_Brass_Foot | Carry the case bottom | PASS | The leg shoulder abuts the underside at Z 255 mm. Opposing surface contact is approximately 1906.0 square millimeters. |
| J086 | Leg_BL_Brass_Foot / Glide_BL | Transfer foot load to glide | PASS | The continuous leg and flared metal foot terminate on the pad at Z 3.4 mm. The upper brass finish is considered separately. Opposing surface contact is approximately 182.5 square millimeters. |
| J087 | Glide_BL / Ground | Stand on level surface | PASS | All 12 vertices around the pad base lie at Z 0 mm. |
| J088 | Leg_BL_Brass_Foot / Apron_Back | Secure the long apron | PASS | An 8 mm wide tenon reaches 13 mm into the matching side socket in the leg head. Opposing surface contact is approximately 2048.0 square millimeters. |
| J089 | Leg_BL_Brass_Foot / Apron_Left | Secure the end apron | PASS | The 8 by 29 mm tenon has its own 13 mm deep socket, clear of the adjacent tenon. Opposing surface contact is approximately 1818.0 square millimeters. |
| J090 | Case_Bottom / Leg_BR_Brass_Foot | Carry the case bottom | PASS | The leg shoulder abuts the underside at Z 255 mm. Opposing surface contact is approximately 1906.0 square millimeters. |
| J091 | Leg_BR_Brass_Foot / Glide_BR | Transfer foot load to glide | PASS | The continuous leg and flared metal foot terminate on the pad at Z 3.4 mm. The upper brass finish is considered separately. Opposing surface contact is approximately 182.5 square millimeters. |
| J092 | Glide_BR / Ground | Stand on level surface | PASS | All 12 vertices around the pad base lie at Z 0 mm. |
| J093 | Leg_BR_Brass_Foot / Apron_Back | Secure the long apron | PASS | An 8 mm wide tenon reaches 13 mm into the matching side socket in the leg head. Opposing surface contact is approximately 2048.0 square millimeters. |
| J094 | Leg_BR_Brass_Foot / Apron_Right | Secure the end apron | PASS | The 8 by 29 mm tenon has its own 13 mm deep socket, clear of the adjacent tenon. Opposing surface contact is approximately 1818.0 square millimeters. |
| J095 | Case_Bottom / Apron_Front | Distribute cabinet weight | PASS | The upper face is flush with the underside of the case at Z 255 mm. Opposing surface contact is approximately 19920.0 square millimeters. |
| J096 | Case_Bottom / Apron_Back | Distribute cabinet weight | PASS | The upper face is flush with the underside of the case at Z 255 mm. Opposing surface contact is approximately 19920.0 square millimeters. |
| J097 | Case_Bottom / Apron_Left | Distribute cabinet weight | PASS | The upper face is flush with the underside of the case at Z 255 mm. Opposing surface contact is approximately 4720.0 square millimeters. |
| J098 | Case_Bottom / Cross_Rail_Left | Distribute cabinet weight | PASS | The upper face is flush with the underside of the case at Z 255 mm. Opposing surface contact is approximately 5200.0 square millimeters. |
| J099 | Case_Bottom / Apron_Right | Distribute cabinet weight | PASS | The upper face is flush with the underside of the case at Z 255 mm. Opposing surface contact is approximately 4720.0 square millimeters. |
| J100 | Case_Bottom / Cross_Rail_Right | Distribute cabinet weight | PASS | The upper face is flush with the underside of the case at Z 255 mm. Opposing surface contact is approximately 5200.0 square millimeters. |
| J101 | Apron_Front / Apron_Left | Keep perpendicular apron ends separate | PASS | The bounding boxes overlap at the corner. The tenons and shoulders are offset and terminate in distinct pockets of the same leg. |
| J102 | Apron_Front / Apron_Right | Keep perpendicular apron ends separate | PASS | The bounding boxes overlap at the corner. The tenons and shoulders are offset and terminate in distinct pockets of the same leg. |
| J103 | Apron_Front / Cross_Rail_Left | Tie long aprons together | PASS | The cross rail enters an 8 mm wide, 9 mm deep socket with a full shoulder. Opposing surface contact is approximately 1408.0 square millimeters. |
| J104 | Apron_Front / Cross_Rail_Right | Tie long aprons together | PASS | The cross rail enters an 8 mm wide, 9 mm deep socket with a full shoulder. Opposing surface contact is approximately 1408.0 square millimeters. |
| J105 | Apron_Back / Apron_Left | Keep perpendicular apron ends separate | PASS | The bounding boxes overlap at the corner. The tenons and shoulders are offset and terminate in distinct pockets of the same leg. |
| J106 | Apron_Back / Apron_Right | Keep perpendicular apron ends separate | PASS | The bounding boxes overlap at the corner. The tenons and shoulders are offset and terminate in distinct pockets of the same leg. |
| J107 | Apron_Back / Cross_Rail_Left | Tie long aprons together | PASS | The cross rail enters an 8 mm wide, 9 mm deep socket with a full shoulder. Opposing surface contact is approximately 1408.0 square millimeters. |
| J108 | Apron_Back / Cross_Rail_Right | Tie long aprons together | PASS | The cross rail enters an 8 mm wide, 9 mm deep socket with a full shoulder. Opposing surface contact is approximately 1408.0 square millimeters. |
| J109 | Cross_Rail_Left / Case_Screw_Left_Front | Clamp cross rail | PASS | The shaft passes up through the rail and the screw head is accessible underneath. Only the fastener occupies the wood. |
| J110 | Case_Bottom / Case_Screw_Left_Front | Anchor the rail to the case | PASS | The tip ends at Z 267 mm, 12 mm inside the 22 mm bottom panel, clear of the interior. |
| J111 | Cross_Rail_Left / Case_Screw_Left_Back | Clamp cross rail | PASS | The shaft passes up through the rail and the screw head is accessible underneath. Only the fastener occupies the wood. |
| J112 | Case_Bottom / Case_Screw_Left_Back | Anchor the rail to the case | PASS | The tip ends at Z 267 mm, 12 mm inside the 22 mm bottom panel, clear of the interior. |
| J113 | Cross_Rail_Right / Case_Screw_Right_Front | Clamp cross rail | PASS | The shaft passes up through the rail and the screw head is accessible underneath. Only the fastener occupies the wood. |
| J114 | Case_Bottom / Case_Screw_Right_Front | Anchor the rail to the case | PASS | The tip ends at Z 267 mm, 12 mm inside the 22 mm bottom panel, clear of the interior. |
| J115 | Cross_Rail_Right / Case_Screw_Right_Back | Clamp cross rail | PASS | The shaft passes up through the rail and the screw head is accessible underneath. Only the fastener occupies the wood. |
| J116 | Case_Bottom / Case_Screw_Right_Back | Anchor the rail to the case | PASS | The tip ends at Z 267 mm, 12 mm inside the 22 mm bottom panel, clear of the interior. |
| J117 | Case_Bottom / Door_Front_Rail_Bottom | Pass lower door tongue through plinth | PASS | The routed slot receives the liner. The door tongue remains above the slot floor and rests on the liner. |
| J118 | Case_Top / Door_Front_Rail_Top | Guide upper tongue | PASS | The tongue reaches Z 743 mm in a slot ending at 747 mm. Four millimeters of headroom permit sliding. |
| J119 | Track_Liner_0 / Door_Front_Rail_Bottom | Bear the sliding door | PASS | The 6.4 mm tongue rests at Z 271.5 mm. The 8 mm liner opening allows 0.8 mm lateral clearance on either side. Opposing surface contact is approximately 2579.2 square millimeters. |
| J120 | Door_Front_Tambour_L / Door_Front_Tambour_Backing | Bond ribs to backing | PASS | All eleven individual ribs have contact. The smallest measured patch is 5935.78 square millimeters. Opposing surface contact is approximately 65293.7 square millimeters. |
| J121 | Door_Front_Tambour_L / Door_Front_Rail_Bottom | Seat rib ends in rail | PASS | All eleven individual ribs have contact. The smallest measured patch is 40.57 square millimeters. Opposing surface contact is approximately 446.3 square millimeters. |
| J122 | Door_Front_Tambour_L / Door_Front_Rail_Top | Seat rib ends in rail | PASS | All eleven individual ribs have contact. The smallest measured patch is 40.57 square millimeters. Opposing surface contact is approximately 446.3 square millimeters. |
| J123 | Door_Front_Tambour_R / Door_Front_Tambour_Backing | Bond ribs to backing | PASS | All eleven individual ribs have contact. The smallest measured patch is 5935.78 square millimeters. Opposing surface contact is approximately 65293.8 square millimeters. |
| J124 | Door_Front_Tambour_R / Door_Front_Rail_Bottom | Seat rib ends in rail | PASS | All eleven individual ribs have contact. The smallest measured patch is 40.57 square millimeters. Opposing surface contact is approximately 446.3 square millimeters. |
| J125 | Door_Front_Tambour_R / Door_Front_Rail_Top | Seat rib ends in rail | PASS | All eleven individual ribs have contact. The smallest measured patch is 40.57 square millimeters. Opposing surface contact is approximately 446.3 square millimeters. |
| J126 | Door_Front_Tambour_Backing / Door_Front_Stile_L | Capture door backing | PASS | The thin rear web sits in the vertical groove at the stile edge. Opposing surface contact is approximately 6618.6 square millimeters. |
| J127 | Door_Front_Stile_L / Door_Front_Rail_Bottom | Connect rail tenon to stile | PASS | The rail enters a matching 14 mm deep mortise. The exposed stile face remains continuous. Opposing surface contact is approximately 1410.0 square millimeters. |
| J128 | Door_Front_Stile_L / Door_Front_Rail_Top | Connect rail tenon to stile | PASS | The rail enters a matching 14 mm deep mortise. The exposed stile face remains continuous. Opposing surface contact is approximately 1410.0 square millimeters. |
| J129 | Door_Front_Tambour_Backing / Door_Front_Stile_R | Capture door backing | PASS | The thin rear web sits in the vertical groove at the stile edge. Opposing surface contact is approximately 6618.6 square millimeters. |
| J130 | Door_Front_Stile_R / Door_Front_Rail_Bottom | Connect rail tenon to stile | PASS | The rail enters a matching 14 mm deep mortise. The exposed stile face remains continuous. Opposing surface contact is approximately 1410.0 square millimeters. |
| J131 | Door_Front_Stile_R / Door_Front_Rail_Top | Connect rail tenon to stile | PASS | The rail enters a matching 14 mm deep mortise. The exposed stile face remains continuous. Opposing surface contact is approximately 1410.0 square millimeters. |
| J132 | Door_Front_Tambour_Backing / Door_Front_Rail_Bottom | Capture the horizontal backing edge | PASS | The backing seats behind the ribs in the rail groove. Opposing surface contact is approximately 4403.8 square millimeters. |
| J133 | Door_Front_Tambour_Backing / Door_Front_Rail_Top | Capture the horizontal backing edge | PASS | The backing seats behind the ribs in the rail groove. Opposing surface contact is approximately 4403.8 square millimeters. |
| J134 | Door_Front_Stile_L / Door_Front_Finger_Pull | Recess finger cup into outer stile | PASS | An open cup has a recessed interior and a bearing flange. The stile is pocketed with a solid back. Opposing surface contact is approximately 489.1 square millimeters. |
| J135 | Case_Bottom / Door_Rear_Rail_Bottom | Pass lower door tongue through plinth | PASS | The routed slot receives the liner. The door tongue remains above the slot floor and rests on the liner. |
| J136 | Case_Top / Door_Rear_Rail_Top | Guide upper tongue | PASS | The tongue reaches Z 743 mm in a slot ending at 747 mm. Four millimeters of headroom permit sliding. |
| J137 | Track_Liner_1 / Door_Rear_Rail_Bottom | Bear the sliding door | PASS | The 6.4 mm tongue rests at Z 271.5 mm. The 8 mm liner opening allows 0.8 mm lateral clearance on either side. Opposing surface contact is approximately 2579.2 square millimeters. |
| J138 | Door_Rear_Tambour_L / Door_Rear_Tambour_Backing | Bond ribs to backing | PASS | All eleven individual ribs have contact. The smallest measured patch is 5935.79 square millimeters. Opposing surface contact is approximately 65293.7 square millimeters. |
| J139 | Door_Rear_Tambour_L / Door_Rear_Rail_Bottom | Seat rib ends in rail | PASS | All eleven individual ribs have contact. The smallest measured patch is 40.57 square millimeters. Opposing surface contact is approximately 446.3 square millimeters. |
| J140 | Door_Rear_Tambour_L / Door_Rear_Rail_Top | Seat rib ends in rail | PASS | All eleven individual ribs have contact. The smallest measured patch is 40.57 square millimeters. Opposing surface contact is approximately 446.3 square millimeters. |
| J141 | Door_Rear_Tambour_R / Door_Rear_Tambour_Backing | Bond ribs to backing | PASS | All eleven individual ribs have contact. The smallest measured patch is 5935.79 square millimeters. Opposing surface contact is approximately 65293.7 square millimeters. |
| J142 | Door_Rear_Tambour_R / Door_Rear_Rail_Bottom | Seat rib ends in rail | PASS | All eleven individual ribs have contact. The smallest measured patch is 40.57 square millimeters. Opposing surface contact is approximately 446.3 square millimeters. |
| J143 | Door_Rear_Tambour_R / Door_Rear_Rail_Top | Seat rib ends in rail | PASS | All eleven individual ribs have contact. The smallest measured patch is 40.57 square millimeters. Opposing surface contact is approximately 446.3 square millimeters. |
| J144 | Door_Rear_Tambour_Backing / Door_Rear_Stile_L | Capture door backing | PASS | The thin rear web sits in the vertical groove at the stile edge. Opposing surface contact is approximately 6618.6 square millimeters. |
| J145 | Door_Rear_Stile_L / Door_Rear_Rail_Bottom | Connect rail tenon to stile | PASS | The rail enters a matching 14 mm deep mortise. The exposed stile face remains continuous. Opposing surface contact is approximately 1410.0 square millimeters. |
| J146 | Door_Rear_Stile_L / Door_Rear_Rail_Top | Connect rail tenon to stile | PASS | The rail enters a matching 14 mm deep mortise. The exposed stile face remains continuous. Opposing surface contact is approximately 1410.0 square millimeters. |
| J147 | Door_Rear_Tambour_Backing / Door_Rear_Stile_R | Capture door backing | PASS | The thin rear web sits in the vertical groove at the stile edge. Opposing surface contact is approximately 6618.6 square millimeters. |
| J148 | Door_Rear_Stile_R / Door_Rear_Rail_Bottom | Connect rail tenon to stile | PASS | The rail enters a matching 14 mm deep mortise. The exposed stile face remains continuous. Opposing surface contact is approximately 1410.0 square millimeters. |
| J149 | Door_Rear_Stile_R / Door_Rear_Rail_Top | Connect rail tenon to stile | PASS | The rail enters a matching 14 mm deep mortise. The exposed stile face remains continuous. Opposing surface contact is approximately 1410.0 square millimeters. |
| J150 | Door_Rear_Tambour_Backing / Door_Rear_Rail_Bottom | Capture the horizontal backing edge | PASS | The backing seats behind the ribs in the rail groove. Opposing surface contact is approximately 4403.8 square millimeters. |
| J151 | Door_Rear_Tambour_Backing / Door_Rear_Rail_Top | Capture the horizontal backing edge | PASS | The backing seats behind the ribs in the rail groove. Opposing surface contact is approximately 4403.8 square millimeters. |
| J152 | Door_Rear_Stile_R / Door_Rear_Finger_Pull | Recess finger cup into outer stile | PASS | An open cup has a recessed interior and a bearing flange. The stile is pocketed with a solid back. Opposing surface contact is approximately 489.1 square millimeters. |
| J153 | Door_Front_Stile_R / Door_Rear_Stile_L | Permit doors to bypass | PASS | The meeting stiles overlap by 40 mm horizontally with a 5 mm clear depth. The rear pull projects 1.2 mm, leaving 3.8 mm to the other door when sliding past. |
| J154 | Leg_FL_Brass_Foot / upper brass rim | Keep distinct exterior lighting samples at the material transition | FAIL F1 | The geometry is continuous. A fold within the same UV1 chart puts the upper lip over shaft faces on the opposite side of the leg. |
| J155 | Leg_FR_Brass_Foot / upper brass rim | Keep distinct exterior lighting samples at the material transition | FAIL F1 | The geometry is continuous. A fold within the same UV1 chart puts the upper lip over shaft faces on the opposite side of the leg. |
| J156 | Leg_BL_Brass_Foot / upper brass rim | Keep distinct exterior lighting samples at the material transition | FAIL F1 | The geometry is continuous. A fold within the same UV1 chart puts the upper lip over shaft faces on the opposite side of the leg. |
| J157 | Leg_BR_Brass_Foot / upper brass rim | Keep distinct exterior lighting samples at the material transition | FAIL F1 | The geometry is continuous. A fold within the same UV1 chart puts the upper lip over shaft faces on the opposite side of the leg. |

### Findings

- **F1 [S2]** — `Secondary lightmap UVs on all four leg shafts and the brass ferrule tops at Z 47.2 mm. GLB TEXCOORD_1 and full FBX UVMap_Lightmap.`
  - *Observed*: There are 48 positive-area intersections between triangles with no common vertex in each full export, across four individual folded charts. Eight of the forty affected triangles are completely covered. Both FBX quad splits reproduce the result. The two splits each also give three tiny same-quad overlaps on the drawer pulls. LOD1 has zero positive-area intersections. Its minimum chart gap is zero at shared vertices, outside the area-overlap count. In the GLB, zero-based triangles 3722 and 3759 both contain the center of texel (532, 773) on a 1024 by 1024 grid with its origin at the lower left. Their surface points are 26.44 mm apart, with normals 83.91 degrees apart.
  - *Impact*: The two surfaces cannot store independent baked lighting at that sample. An upper lip can receive lighting from the opposite side of the shaft. The total area is small and the visible effect depends on atlas placement. No lighting bake was performed.
  - *Fix*: Split the upper ferrule annulus from the wood shaft in UV1 and unwrap the four folded charts again. Check the pull quads with both triangulations or export the intended split. Retain UV0 and verify zero positive-area pairs in the final GLB, FBX and LOD1.

## Round 7 — REJECT

- **Reviewed At**: `2026-12-26T10:33:32+09:00`
- **Severity**: `S0=0`, `S1=2`, `S2=1`, `S3=0`
- **Blind Identification**: Low mid-century wooden sideboard. Two ribbed sliding doors on the left, three stacked drawers on the right, brass pulls and four splayed tapered legs with brass tips.
- **Summary**: The cabinet reads clearly from the anonymous view. The reduced mesh loses bearing contact above and below the base and cuts through its own left cup pull. Both detail levels show wood colour bleeding into the brass foot rims.

### Structural Review

- **fastening**: Mitred case, captured back, housed divider, shelf cleats and drawer runners. Eleven back fasteners on the full model and four visible fasteners through the inner cross rails. Both sliding panels have captured inserts and real recessed pulls. The reduced left pull folds into itself at the upper lip.
- **load_path**: Drawer boxes bear on paired runners. The shelf loads both cleats and the door tongues sit on separate bottom tracks. The full case bears on the aprons, cross rails and leg tops. In LOD1 only the four fastener shanks bridge the air gap above the base, and two foot pads lose contact entirely.
- **stability**: All four pads reach Z 0. Equal-density closed-shell volume centroids project 183.04 mm and 182.80 mm inside the nominal pad hull for full and reduced meshes respectively. This estimate includes embedded volumes. The detached LOD1 pads invalidate four-point bearing.
- **material_grain_direction**: Grain follows the long top and drawer fronts and runs vertically on the case sides and the two banks of reeds. Brass reads clearly on the pulls and tracks. Four wood-to-brass transitions show mottling in both colour and metalness.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0, 2, 3 | Top and both mitred case sides | PASS |
| 1 | Bottom with door tracks and divider seat | FAIL F01 in LOD1 |
| 4, 5 | Divider and inset back | PASS |
| 6-8 | Shelf and two cleats | PASS |
| 9, 10 | Front and rear brass tracks | PASS |
| 11-21 | Back fasteners, full model only | PASS |
| 22-28 | Lower drawer front, hollow box, two runners, bar and two posts | PASS |
| 29-35 | Middle drawer front, hollow box, two runners, bar and two posts | PASS |
| 36-42 | Upper drawer front, hollow box, two runners, bar and two posts | PASS |
| 43, 45, 47, 49 | All four splayed legs and integral brass ferrules | FAIL F01 in LOD1, F03 in both |
| 44, 46, 48, 50 | Four contact pads | FAIL F01 in LOD1 |
| 51-54, 57, 58 | Front and rear aprons, four cross rails | FAIL F01 in LOD1 |
| 55, 56, 59, 60 | Four base fasteners | PASS |
| 61-82 | Left door, 22 vertical reeds | PASS |
| 83-87 | Left backing, two stiles, lower and upper rails | PASS |
| 88 | Left recessed brass pull | FAIL F02 in LOD1 |
| 89-110 | Right door, 22 vertical reeds | PASS |
| 111-115 | Right backing, two stiles, lower and upper rails | PASS |
| 116 | Right recessed brass pull | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0, 1 against 2, 3 | Close all four case corners | PASS | Four mitres in 22 mm stock. Shared internal planes have opposed normals. No open exterior corner in front, side, rear or underside views. |
| J02 | 4 against 0, 1, 5 | Capture the divider | PASS | 18 mm divider housed 6 mm into top and bottom. Full back meets it at Y 206. Reduced mesh has 0.41966 mm rear clearance, with 0.4681 and 0.4583 mm clearance at the bottom and top dado floors at X 246, Y 1. Both ends stay captured. |
| J03 | 5 against 0-4 and 11-21 | Restrain the back | PASS | 8 mm back at Y 206 to 214. Four lower, four upper and three mid-height fasteners extend to Y 190 in the full frame. LOD1 retains the inset seat. |
| J04 | 6 on 7, 8 in 2, 4 | Support both shelf ends | PASS | 16 mm shelf at Z 500 to 516. Both 20 x 14 x 310 cleats have 5 mm in the wall and 15 mm under the shelf. Shelf front clears the rear door frame by 14 mm. |
| J05 | 9, 10 in 1 | Seat the lower tracks | PASS | Both channels sit at Z 270.5 with running surfaces at 271.5. An 8 mm internal width accepts each 6.4 mm tongue with 0.8 mm play per side. |
| J06 | 23 on 24, 25 in 4, 3 | Carry the drawer | PASS | Box rests at Z 292 with 10 mm bearing per side. Runners engage 5 mm housings. Box spans X 266 to 682 with 11 mm sides and back, 6 mm bottom and 16 mm rear clearance. Clear forward travel while supported. |
| J07 | 22, 23 and 26-28 | Secure the drawer face and pull | PASS | 20 mm face. Both posts cross the face into the box and project 1.6 mm inside. Bar spans X 399 to 549 with 110 mm post pitch and 17.5 mm finger space. Neighbouring fronts have 3 mm reveals. |
| J08 | 30 on 31, 32 in 4, 3 | Carry the drawer | PASS | Box rests at Z 461 with 10 mm bearing per side. Runners engage 5 mm housings. Box spans X 266 to 682 with 11 mm sides and back, 6 mm bottom and 16 mm rear clearance. Clear forward travel while supported. |
| J09 | 29, 30 and 33-35 | Secure the drawer face and pull | PASS | 20 mm face. Both posts cross the face into the box and project 1.6 mm inside. Bar spans X 399 to 549 with 110 mm post pitch and 17.5 mm finger space. Neighbouring fronts have 3 mm reveals. |
| J10 | 37 on 38, 39 in 4, 3 | Carry the drawer | PASS | Box rests at Z 613 with 10 mm bearing per side. Runners engage 5 mm housings. Box spans X 266 to 682 with 11 mm sides and back, 6 mm bottom and 16 mm rear clearance. Clear forward travel while supported. |
| J11 | 36, 37 and 40-42 | Secure the drawer face and pull | PASS | 20 mm face. Both posts cross the face into the box and project 1.6 mm inside. Bar spans X 399 to 549 with 110 mm post pitch and 17.5 mm finger space. Neighbouring fronts have 3 mm reveals. |
| J12 | 51, 52, 53, 57 against 43, 45, 47, 49 | Tie the frame into all four legs | PASS | Front and rear aprons and both outer cross rails enter the leg heads. No exposed end pokes through the outer faces. |
| J13 | 54, 58 in 51, 52 and 55, 56, 59, 60 into 1 | Attach the inner rails | PASS | Both rails seat between the aprons. Four fasteners run from Z 214.7 to 267 with 12 mm purchase in the full bottom. |
| J14 | 1 on four legs and six rails | Transfer weight to the base | FAIL F01 in LOD1 | Full seats share Z 255. LOD1 loses all ten bearing surfaces. The minimum rail-to-case distances range from 0.16907 to 0.17427 mm. |
| J15 | 43/44, 45/46, 47/48, 49/50 to floor | Seat the four feet | FAIL F01 in LOD1 | Pads span Z 0 to 3.4. Full ferrules meet the pads. Two reduced ferrules miss entirely and two clip an edge. |
| J16 | 43, 45, 47, 49 at Z 47.2 | Read the brass collar against the wood | FAIL F03 in both | The upper bevel spans Z 45.8 to 47.2. All four show wood-coloured wedges halfway into the brass bevel. |
| J17 | 61-82 against 83, 86, 87 | Hold all 22 reeds | PASS | Checked 22 backs and 44 ends. Every reed contacts the backing and both rails. Reed projection 4.072 mm and backing 4.928 mm make 9 mm overall. Gaps between reeds measure 3 mm. Reduced inserts enter rail seats by up to 0.038 mm locally, hidden inside the channel. |
| J18 | 83 and 86, 87 in 84, 85 | Close the door frame | PASS | Both ends of each rail extend into the stiles. The backing is captured at the edges. |
| J19 | 86 on 9, 87 in 0 | Support and guide the sliding door | PASS | Lower tongue rests in the channel. The upper tongue extends 5 mm into a 10 mm guide with 1.8 mm side play and 4 mm head clearance. Both doors can be inserted before closing the top. |
| J20 | 88 into 84 | Provide a recessed grip | FAIL F02 in LOD1 | Full cup has 9.6 mm depth, 1.6 mm floor thickness and 0.5 mm recess clearance. Reduced upper return crosses the lip. |
| J21 | 89-110 against 111, 114, 115 | Hold all 22 reeds | PASS | Checked 22 backs and 44 ends. Every reed contacts the backing and both rails. Reed projection 4.072 mm and backing 4.928 mm make 9 mm overall. Gaps between reeds measure 3 mm. Reduced inserts enter rail seats by up to 0.038 mm locally, hidden inside the channel. |
| J22 | 111 and 114, 115 in 112, 113 | Close the door frame | PASS | Both ends of each rail extend into the stiles. The backing is captured at the edges. |
| J23 | 114 on 10, 115 in 0 | Support and guide the sliding door | PASS | Lower tongue rests in the channel. The upper tongue extends 5 mm into a 10 mm guide with 1.8 mm side play and 4 mm head clearance. Both doors can be inserted before closing the top. |
| J24 | 116 into 113 | Provide a recessed grip | PASS | Full cup has 9.6 mm depth, 1.6 mm floor thickness and 0.5 mm recess clearance. Reduced walls remain separate. |
| J25 | 61-88 passing 89-116 | Allow the leaves to slide past one another | PASS | The two 483 mm leaves overlap by 40 mm. Track pitch 23 mm and frame depth 18 mm leave 5 mm between frames, 3.8 mm at the pull. The 443 mm translation to stack the leaves clears the shelf and drawer divider. |

### Findings

- **F01 [S1]** — `LOD1 bottom 1 to legs 43, 45, 47, 49 and all six rails, plus the four ferrule-to-pad joints`
  - *Observed*: The case starts at Z 255.169 mm above the Z 255 bearing planes. All ten seats have air gaps. The feet also lift away from the pads by 0.1508 to 0.1631 mm at their centres. Pairs 45/46 and 47/48 are fully separated by at least 0.01082 mm. Legs 43 and 49 dip to Z 3.37481 only at an edge and cut into the pad there by 0.0252 mm.
  - *Impact*: A low grazing view reveals a slit across the supporting frame. Only screw shanks bridge the case gap. Two pads float free of the legs, and the other two have edge contact instead of a flat bearing surface.
  - *Fix*: Keep the mating faces planar at Z 255 and Z 3.4 during reduction. Lock their boundary and interior vertices, then verify positive-area contact on each of the ten upper seats and four pad tops with no edge penetration.
- **F02 [S1]** — `LOD1 left door cup 88, native component 77, upper lip near Z 550 mm`
  - *Observed*: Ten pairs of nonadjacent triangles cross, giving 20 strict edge-to-face hits at X -671.538 to -659.050, Y -190.001 to -189.551, Z 549.037 to 551.105 mm. For example, native triangles 4575 and 4591 intersect from (-659.2139, -189.5507, 549.2665) to (-659.8649, -189.5763, 550.0461). Full geometry has no corresponding crossing.
  - *Impact*: The return wall folds through the brass rim. A thin dark slit is visible at the upper right of the recess from multiple oblique front views.
  - *Fix*: Rebuild the reduced upper arc with matching rim and return segments. Preserve positive wall thickness and the stile recess seat. Verify zero nonadjacent self-crossings and inspect the upper lip at grazing angles.
- **F03 [S2]** — `Full GLB, full FBX and LOD1, raised brass collars on legs 43, 45, 47, 49`
  - *Observed*: Bilinear samples along Z 46.5 mm give metalness minima of 77, 103, 69, 93 out of 255 on the four full rims and 80, 106, 69, 96 on the reduced rims, with maxima of 255. At (-574.487, -170.513, 46.5) full triangle 3704 gives RGB (137,110,75) and M 77 beside brass near (219,192,125) and M 255. Reduced triangle 2442 gives (138,111,76) and M 80. Above the rim at Z 48.5 the front right wood reaches M 197 and 200 respectively.
  - *Impact*: Brown wedges interrupt the brass highlight on all four collars and metalness spills onto the adjacent wood. The mottling persists with bilinear sampling.
  - *Fix*: Split the primary UV at the Z 47.2 material boundary and pad the wood and brass islands separately in base colour, metalness and roughness. Preserve the second UV set and recheck all four rims on both meshes.

## Round 8 — REJECT

- **Reviewed At**: `2026-12-26T11:00:44+09:00`
- **Severity**: `S0=0`, `S1=1`, `S2=0`, `S3=0`
- **Blind Identification**: A mid-century wooden sideboard with two vertically reeded sliding doors, a right-hand bank of three drawers, brass handles and splayed legs with brass feet.
- **Summary**: The visible sideboard stands on four pads in both detail levels. The supplied collision geometry ends 255 mm above those pads. Grounding by this proxy sinks the entire underframe into the floor. The rounded mitres, sliding leaves, three drawers and inset grips remain coherent on the display mesh. I viewed the anonymous image before its key. I had seen an earlier version of this design, so this identification is not a first encounter. All measurements below are from this round.

### Structural Review

- **fastening**: The four mitres have broad inclined seats. The partition, shelf cleats, runners and door panels are housed. The rear panel is captured and pinned. Assemble the shelves, rails and two tracked leaves before closing the case with the top. Drawer posts pass through both layers to inner caps. The simplified posts terminate on their front seats.
- **load_path**: Shelf to cleats, left side and divider. Both door tongues bear on metal linings. Each box bears on two runners. The case bottom sits on six frame members and four legs. The four pads take the floor load. Back and frame resist racking.
- **stability**: All 48 pad perimeter vertices at Z=0 give a 427449.64 mm2 hull. Uniform-density shell centroid including fasteners is (60.614,0.602,488.529) full and (60.616,0.588,488.536) reduced. Minimum projected margins 183.035 and 183.050 mm. This estimates unloaded balance. These margins describe the display mesh. The supplied collider has no foot contacts at this height.
- **material_grain_direction**: Horizontal stock on the lid, drawer fronts and rails, vertical side and stile grain, lengthwise reeds and pale drawer lining remain distinct. Wood and brass separate even without hue. The small glints move in opposing-light projections. No recurring heavy dirt, persistent black contact line or fixed white highlight in the ten-copy test.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0-5 | Top, base, sides, partition and inset back | PASS |
| 6-10 | Shelf, two cleats and both lower tracks | PASS |
| 11-21 | Four lower, four upper and three intermediate rear pins in full detail | PASS |
| 22-28,29-35,36-42 | Three individual drawer fronts, hollow cases, six runners, three bars and six posts | PASS |
| 43-50 | Four splayed legs with integrated ferrules and separate floor pads | PASS |
| 51-60 | Front and rear rails, four transverse members and four underside fixings | PASS |
| 61-88,89-116 | Two leaves with 22 reeds, a backing, two stiles, two rails and a recessed brass grip each | PASS |
| C0-C4 | Five collision boxes for top, base and three drawers | FAIL F01 |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0,1 to 2,3 | Mitred 22 mm case stock | PASS | All four corners seat over about 12181 mm2 each. Returns and rounded outside edges close from above, below and behind. |
| J02 | 4 to 0,1,5 | Housed partition | PASS | 18 mm thick, enters top and base by 6 mm each and meets the back at Y206. |
| J03 | 5 to 0-4 via 11-21 | Inset and brace rear | PASS | 8 mm panel at Y206-214. Pins enter the case to Y190, finish at Y215.4 and do not exit a show face. The back remains housed in LOD1. |
| J04 | 6 to 2,4 via 7,8 | Carry 16 mm shelf | PASS | Both 310 mm cleats have 5 mm housings and 15 mm projections. Bearing on each exceeds 4339 mm2. Shelf front clears the rear leaf by 14 mm. |
| J05 | 9,10 to 1 and 86,114 | Lower sliding seats | PASS | Both 10 mm liners start at Z270.5 with 1 mm floors. The 6.4 mm tongues rest at 271.5 in 8 mm channels. Each has 2579.2 mm2 bearing and 0.8 mm lateral play per side. |
| J06 | 87,115 to 0 | Upper guides | PASS | 10 mm slots. Tongues reach Z743, extending 5 mm into the top and leaving 4 mm above. Captive after assembly. |
| J07 | 61-82 to 83,86,87 and 89-110 to 111,114,115 | Secure all 44 reeds | PASS | 132 contacts. Every reed has at least 5935.78 mm2 against its backing and 40.57 mm2 at each end. About 15.32 mm wide with 3 mm spacing, 9 mm combined depth. |
| J08 | 83-87 and 111-115 | Capture both panels | PASS | For each leaf all four backing edges seat, with four rail-to-stile joints of 1410 mm2 each. No intersecting frames. |
| J09 | 88 to 84 and 116 to 113 | Inset grips | PASS | Both seats about 489 mm2. Sections give 1.6 mm cup bottoms, 0.5 mm behind each cup and 7.5 mm residual timber. No painted recess. |
| J10 | 61-88 versus 89-116 | Pass one leaf behind the other | PASS | 40 mm closed overlap, 23 mm pitch, 18 mm frame depth. Minimum passing gap 3.8 mm at a cup. Translating each separately by 443 mm to nest produced no external crossing at either level. |
| J11 | 22/23,29/30,36/37 | Fasten graduated fronts to boxes | PASS | 20 mm stock relieved 5.5 mm for each 11 mm front wall. All boxes have 6 mm floors, 11 mm sides and backs. Rear clearance 16 mm. Face reveals 3 mm. |
| J12 | 23,30,37 to 24/25,31/32,38/39 and 3,4 | Support all drawers | PASS | Each runner enters its wall 5 mm. Six 10 x 358 mm bearing strips at Z292,461,613. No external clash in a 110 mm forward translation of all three with either door nested in both exports. |
| J13 | 26-28,33-35,40-42 to three fronts and boxes | Provide real hand clearance | PASS | 110 mm post spacing, 17.5 mm under the 10 mm bars. Six positive socket seats, full shanks through the aligned holes and 1.6 mm inner caps. LOD1 posts each retain 205.85 mm2 on the face. |
| J14 | 43,45,47,49 to 1,51,52,53,57 | Support all four corners | PASS | 1906 mm2 against the base per leg. Each has two side connections of roughly 2048 and 1818 mm2. |
| J15 | 51,52 to 54,58 and 1 via 55,56,59,60 | Brace underframe | PASS | Four 1408 mm2 inner rail joints. All six members bear on the underside. The fixings stop at Z267, clear of the cabinet interior. |
| J16 | 43/44,45/46,47/48,49/50 to floor | Close all four foot stacks | PASS | Each pad contacts its leg over 182.52 mm2 at Z3.4 and reaches Z0. Around every leg at both levels, metallic stays 255 through Z47.01 and 0 from Z47.30 through Z72.513 at the sampled heights. The collar changes at Z47.2 without a visible halo. |
| J17 | C0-C4 to floor versus 44,46,48,50 | Match the four visible foot contacts | FAIL F01 | The lowest collision face is the underside of C1 at Z255.000. No shape occupies the 255 mm below it down to the four pads. |

### Findings

- **F01 [S1]** — `midcentury-sideboard_collider.fbx, mesh 1 underside and all four missing leg contacts`
  - *Observed*: The visible full and reduced feet terminate at Z0. The five collision boxes have minimum heights 738, 255, 292, 461 and 613 mm. Transform and unit checks confirm a 255 mm gap under the lowest box.
  - *Impact*: A horizontal floor first contacts the collision proxy with all four feet 255 mm below the floor. At the intended display height the complete underframe lacks support in the supplied collision geometry.
  - *Fix*: Add four low-cost leg shapes down to the pad plane at Z0. Retain flat contact patches under each foot and the open space between legs. Compare proxy and display bounds and contact footprints after export.

## Round 9 — PASS

- **Reviewed At**: `2026-12-26T11:04:19+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A mid-century wooden sideboard with paired fluted sliding fronts, three drawers on the right, brass handles and splayed, brass-tipped legs. I recognize this design from my previous review.
- **Summary**: The brass-capped legs, stepped drawer sizes, sliding doors, mitres and inset grips form a coherent sideboard. Its four independently boxed legs now agree with the displayed ground plane. I viewed the anonymous image before the key and recognized the design from my prior inspection.

### Structural Review

- **fastening**: The four mitres seat on inclined faces. The divider, cleats and rails are housed. The rear panel sits in a rebate with pins. The tracked leaves can be captured before closing the top. Drawer posts pass through the two face layers and terminate with caps in the full asset.
- **load_path**: The shelf bears on cleats at the left wall and divider. The lined tracks carry the doors. Two runners support each drawer. The bottom rests on six frame members and four legs. Four separate pads reach the floor.
- **stability**: Full and reduced meshes have 48 ground vertices over a 427449.64 mm2 hull. Uniform-density centroids (60.614,0.602,488.529) and (60.616,0.588,488.536) have minimum margins 183.035 and 183.050 mm. The five-box collision support at Z0 gives the full centroid a 195.398 mm margin.
- **material_grain_direction**: Horizontal grain on lid, drawer fronts and rails. Upright grain on sides, reeds and stiles. The pale drawer lining, darker case and brass hardware retain separation in grayscale. Glints moved with the light and the ten-copy test exposed no recurring stains or baked highlights.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0-5 | Top, base, sides, partition and inset back | PASS |
| 6-10 | Shelf, two cleats and two lower tracks | PASS |
| 11-21 | Eleven rear pins at full detail | PASS |
| 22-42 | Three fronts, hollow drawer cases, six runners, three pulls and six supports | PASS |
| 43-50 | Four splayed legs with integral ferrules and separate pads | PASS |
| 51-60 | Front and rear rails, four cross members and four underside fixings | PASS |
| 61-116 | Two leaves each with 22 reeds, a back, two stiles, two rails and a recessed grip | PASS |
| C0-C4 | Case box and four independent leg boxes | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0,1 to 2,3 | Mitre 22 mm case stock | PASS | All four inclined corners meet over approximately 12181 mm2 each. Rounded exterior returns close. |
| J02 | 4 to 0,1,5 | House divider | PASS | 18 mm thick. Enters the top and bottom 6 mm each and reaches the back at Y206. |
| J03 | 5 to 0-4 via 11-21 | Brace the back | PASS | 8 mm panel at Y206-214 with pins from Y190 to 215.4. No pin exits a show face. LOD1 keeps the panel housed. |
| J04 | 6 to 2,4 via 7,8 | Support 16 mm shelf | PASS | Two 310 mm cleats project 15 mm from 5 mm housings. Each seats over 4339 mm2. Shelf clears rear door by 14 mm. |
| J05 | 9,10 to 1 and 86,114 | Seat lower guides | PASS | 10 mm liners with 1 mm floors. 6.4 mm tongues at Z271.5 in 8 mm slots leave 0.8 mm each side and bear over 2579.2 mm2 each. |
| J06 | 87,115 to 0 | Capture upper guides | PASS | 10 mm slots and tongues reaching Z743. 5 mm engaged, 4 mm available above. |
| J07 | 61-82 to 83,86,87 and 89-110 to 111,114,115 | Secure all 44 reeds | PASS | 132 contacts, at least 5935.78 mm2 against the backs and 40.57 mm2 at each end. Width 15.32 mm, gap 3 mm, combined depth 9 mm. |
| J08 | 83-87 and 111-115 | Close both panels | PASS | All four backing edges per leaf seat within frames with four 1410 mm2 stile-to-rail seats each. |
| J09 | 88 to 84 and 116 to 113 | House grip cups | PASS | Both seats about 489 mm2 with 1.6 mm cup bottoms, 0.5 mm behind the cup and 7.5 mm remaining timber. |
| J10 | 61-88 versus 89-116 | Pass the two leaves | PASS | 40 mm overlap, 23 mm pitch and 18 mm frame depth. Minimum clearance 3.8 mm at a cup. Separate 443 mm translations to nest the leaves clear both levels. |
| J11 | 22/23,29/30,36/37 | Attach three fronts | PASS | 20 mm stock with 5.5 mm recesses for 11 mm front walls. Drawer floors 6 mm, sides and backs 11 mm, rear clearance 16 mm and reveals 3 mm. |
| J12 | 23,30,37 to 24/25,31/32,38/39 and 3,4 | Carry each box | PASS | Six 10 x 358 mm bearing strips housed 5 mm at Z292,461,613. 110 mm forward test translation clears either nested door in both levels. |
| J13 | 26-28,33-35,40-42 to three fronts | Fasten bars and posts | PASS | 110 mm post pitch, 17.5 mm clearance under the 10 mm bars. All six sockets seat with 1.6 mm inner caps. Each reduced post retains 205.85 mm2 of seat. |
| J14 | 43,45,47,49 to 1,51,52,53,57 | Carry case at the corners | PASS | 1906 mm2 against base and two side joints of about 2048 and 1818 mm2 per leg. |
| J15 | 51,52 to 54,58 and 1 via 55,56,59,60 | Brace underframe | PASS | Four inner joints of 1408 mm2. All six members seat against the bottom. Screws end at Z267 below the case interior. |
| J16 | 43/44,45/46,47/48,49/50 to floor | Close foot stacks | PASS | Each pad meets its leg over 182.52 mm2 at Z3.4 and reaches Z0. Metal 255 through Z47.01, 0 from Z47.30 through Z72.513 at sampled heights on all legs in both levels. No exposed halo at the collar. |
| J17 | C1-C4 to C0 and floor | Align proxy with four pads | PASS | The four 98 x 78 mm boxes meet C0 at Z255 and reach the floor at Z0. Each has 7644.002 mm2 of flat contact. Their hull spans 465696.056 mm2. Pad centres at absolute X574.202 and Y175.838 fall inside the corresponding supports with all 48 ground vertices covered. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 10 — PASS

- **Reviewed At**: `2026-12-26T02:28:05.284040+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A mid-century wooden sideboard on four splayed legs with two fluted doors, three drawers, brass handles and brass foot caps.
- **Summary**: The two sliding leaves, drawer reveals, splayed underframe and recessed hardware remain legible in the export comparison and close views. The 1420 x 440 x 760 mm cabinet has 7806 triangles in GLB and FBX. The 6544-triangle LOD removes 15 small screw details and retains the feet, case, doors, runners and pulls. Original indexed FBX shells number 117 and 102 respectively, all closed and outward with no isolated or self-crossing shell. Welding across separate parts merely merges touching edges. Neither UV set has a collapsed or overlapping triangle in GLB or under either FBX diagonal. The minimum normal alignment stays positive. The maps, previews and independent underside and pull projections show no visible break.

### Structural Review

- **fastening**: The mitred outer case captures the divider and inset back. Eleven rear screws enter the members behind the panel and four screws fasten the two cross rails into the bottom board. The shelf and drawer boxes have paired wooden supports. Six through-posts retain the handles. The slatted panels are captured in frames and run on two lined tracks.
- **load_path**: A drawer bears on its two runners, a door on its lower tongue and a shelf on its two cleats. The side walls and divider bear on the bottom, which meets the apron frame, cross rails and four splayed legs. The brass-tipped feet finish on four separate glides.
- **stability**: All four glides present 12 floor vertices apiece at zero. The uniform-volume centroid projects about 183 mm inside the support hull. Four separate sloping collision legs also contact the floor, leaving the opening below the cabinet clear.
- **material_grain_direction**: The grain follows the long top, back, rails, drawer faces and vertical end panels, door stiles and flutes. Brass hardware differs from both the wood and the dark glides. The map channels agree with the embedded material.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Case_Top | PASS |
| P002 | Case_Bottom | PASS |
| P003 | Case_Left | PASS |
| P004 | Case_Right | PASS |
| P005 | Divider | PASS |
| P006 | Back_Panel | PASS |
| P007 | Shelf | PASS |
| P008 | Shelf_Cleat_L | PASS |
| P009 | Shelf_Cleat_R | PASS |
| P010 | Track_Liner_0 | PASS |
| P011 | Track_Liner_1 | PASS |
| P012 | Back_Screw_0 | PASS |
| P013 | Back_Screw_1 | PASS |
| P014 | Back_Screw_2 | PASS |
| P015 | Back_Screw_3 | PASS |
| P016 | Back_Screw_4 | PASS |
| P017 | Back_Screw_5 | PASS |
| P018 | Back_Screw_6 | PASS |
| P019 | Back_Screw_7 | PASS |
| P020 | Back_Screw_8 | PASS |
| P021 | Back_Screw_9 | PASS |
| P022 | Back_Screw_10 | PASS |
| P023 | Drawer_0_Front | PASS |
| P024 | Drawer_0_Box | PASS |
| P025 | Drawer_0_Runner_L | PASS |
| P026 | Drawer_0_Runner_R | PASS |
| P027 | Drawer_0_Bar | PASS |
| P028 | Drawer_0_Post_L | PASS |
| P029 | Drawer_0_Post_R | PASS |
| P030 | Drawer_1_Front | PASS |
| P031 | Drawer_1_Box | PASS |
| P032 | Drawer_1_Runner_L | PASS |
| P033 | Drawer_1_Runner_R | PASS |
| P034 | Drawer_1_Bar | PASS |
| P035 | Drawer_1_Post_L | PASS |
| P036 | Drawer_1_Post_R | PASS |
| P037 | Drawer_2_Front | PASS |
| P038 | Drawer_2_Box | PASS |
| P039 | Drawer_2_Runner_L | PASS |
| P040 | Drawer_2_Runner_R | PASS |
| P041 | Drawer_2_Bar | PASS |
| P042 | Drawer_2_Post_L | PASS |
| P043 | Drawer_2_Post_R | PASS |
| P044 | Leg_FL_Brass_Foot | PASS |
| P045 | Glide_FL | PASS |
| P046 | Leg_FR_Brass_Foot | PASS |
| P047 | Glide_FR | PASS |
| P048 | Leg_BL_Brass_Foot | PASS |
| P049 | Glide_BL | PASS |
| P050 | Leg_BR_Brass_Foot | PASS |
| P051 | Glide_BR | PASS |
| P052 | Apron_Front | PASS |
| P053 | Apron_Back | PASS |
| P054 | Apron_Left | PASS |
| P055 | Cross_Rail_Left | PASS |
| P056 | Case_Screw_Left_Front | PASS |
| P057 | Case_Screw_Left_Back | PASS |
| P058 | Apron_Right | PASS |
| P059 | Cross_Rail_Right | PASS |
| P060 | Case_Screw_Right_Front | PASS |
| P061 | Case_Screw_Right_Back | PASS |
| P062 | Door_Front_Tambour_L | PASS |
| P063 | Door_Front_Tambour_R | PASS |
| P064 | Door_Front_Tambour_Backing | PASS |
| P065 | Door_Front_Stile_L | PASS |
| P066 | Door_Front_Stile_R | PASS |
| P067 | Door_Front_Rail_Bottom | PASS |
| P068 | Door_Front_Rail_Top | PASS |
| P069 | Door_Front_Finger_Pull | PASS |
| P070 | Door_Rear_Tambour_L | PASS |
| P071 | Door_Rear_Tambour_R | PASS |
| P072 | Door_Rear_Tambour_Backing | PASS |
| P073 | Door_Rear_Stile_L | PASS |
| P074 | Door_Rear_Stile_R | PASS |
| P075 | Door_Rear_Rail_Bottom | PASS |
| P076 | Door_Rear_Rail_Top | PASS |
| P077 | Door_Rear_Finger_Pull | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Case_Left / Case_Top | mitre | PASS | The 22 mm members meet along the case corner with a continuous outer edge. |
| J002 | Case_Left / Case_Bottom | mitre | PASS | The 22 mm members meet along the case corner with a continuous outer edge. |
| J003 | Case_Right / Case_Top | mitre | PASS | The 22 mm members meet along the case corner with a continuous outer edge. |
| J004 | Case_Right / Case_Bottom | mitre | PASS | The 22 mm members meet along the case corner with a continuous outer edge. |
| J005 | Divider / Case_Top | house | PASS | The 18 mm divider enters the board by 6 mm. |
| J006 | Divider / Case_Bottom | house | PASS | The 18 mm divider enters the board by 6 mm. |
| J007 | Back_Panel / Case_Top | seat | PASS | The inset 8 mm back meets this member inside the perimeter. |
| J008 | Back_Panel / Case_Bottom | seat | PASS | The inset 8 mm back meets this member inside the perimeter. |
| J009 | Back_Panel / Case_Left | seat | PASS | The inset 8 mm back meets this member inside the perimeter. |
| J010 | Back_Panel / Case_Right | seat | PASS | The inset 8 mm back meets this member inside the perimeter. |
| J011 | Back_Panel / Divider | seat | PASS | The inset 8 mm back meets this member inside the perimeter. |
| J012 | Back_Screw_0 / Back_Panel / Case_Bottom | fasten | PASS | The head sits outside the back. Its shank passes through the panel and ends at 190 mm depth inside the support. |
| J013 | Back_Screw_1 / Back_Panel / Case_Bottom | fasten | PASS | The head sits outside the back. Its shank passes through the panel and ends at 190 mm depth inside the support. |
| J014 | Back_Screw_2 / Back_Panel / Case_Bottom | fasten | PASS | The head sits outside the back. Its shank passes through the panel and ends at 190 mm depth inside the support. |
| J015 | Back_Screw_3 / Back_Panel / Case_Bottom | fasten | PASS | The head sits outside the back. Its shank passes through the panel and ends at 190 mm depth inside the support. |
| J016 | Back_Screw_4 / Back_Panel / Case_Top | fasten | PASS | The head sits outside the back. Its shank passes through the panel and ends at 190 mm depth inside the support. |
| J017 | Back_Screw_5 / Back_Panel / Case_Top | fasten | PASS | The head sits outside the back. Its shank passes through the panel and ends at 190 mm depth inside the support. |
| J018 | Back_Screw_6 / Back_Panel / Case_Top | fasten | PASS | The head sits outside the back. Its shank passes through the panel and ends at 190 mm depth inside the support. |
| J019 | Back_Screw_7 / Back_Panel / Case_Top | fasten | PASS | The head sits outside the back. Its shank passes through the panel and ends at 190 mm depth inside the support. |
| J020 | Back_Screw_8 / Back_Panel / Case_Left | fasten | PASS | The head sits outside the back. Its shank passes through the panel and ends at 190 mm depth inside the support. |
| J021 | Back_Screw_9 / Back_Panel / Divider | fasten | PASS | The head sits outside the back. Its shank passes through the panel and ends at 190 mm depth inside the support. |
| J022 | Back_Screw_10 / Back_Panel / Case_Right | fasten | PASS | The head sits outside the back. Its shank passes through the panel and ends at 190 mm depth inside the support. |
| J023 | Shelf_Cleat_L / Case_Left | house | PASS | The cleat seats 5 mm into the vertical wall. |
| J024 | Shelf / Shelf_Cleat_L / Case_Left | bear | PASS | The 16 mm shelf meets the vertical wall and bears on the cleat at 500 mm height with 15 mm support. |
| J025 | Shelf_Cleat_R / Divider | house | PASS | The cleat seats 5 mm into the vertical wall. |
| J026 | Shelf / Shelf_Cleat_R / Divider | bear | PASS | The 16 mm shelf meets the vertical wall and bears on the cleat at 500 mm height with 15 mm support. |
| J027 | Drawer_0_Box / Drawer_0_Front | seat | PASS | The box meets a 5.5 mm recess behind the 20 mm face. Adjacent drawer fronts have 3 mm reveals. |
| J028 | Drawer_0_Runner_L / Divider | house | PASS | The 10 mm runner enters the wall by 5 mm. |
| J029 | Drawer_0_Box / Drawer_0_Runner_L | bear | PASS | The bottom of the box has a 10 mm bearing strip over the runner. |
| J030 | Drawer_0_Post_L / Drawer_0_Front / Drawer_0_Box | fasten | PASS | A section through the post shows a fitted through-hole, front collar and inner retainer with no solid overlap. |
| J031 | Drawer_0_Post_L / Drawer_0_Bar | seat | PASS | The post ends in the bar at a depth of -212.5 mm. Both post axes are aligned. |
| J032 | Drawer_0_Runner_R / Case_Right | house | PASS | The 10 mm runner enters the wall by 5 mm. |
| J033 | Drawer_0_Box / Drawer_0_Runner_R | bear | PASS | The bottom of the box has a 10 mm bearing strip over the runner. |
| J034 | Drawer_0_Post_R / Drawer_0_Front / Drawer_0_Box | fasten | PASS | A section through the post shows a fitted through-hole, front collar and inner retainer with no solid overlap. |
| J035 | Drawer_0_Post_R / Drawer_0_Bar | seat | PASS | The post ends in the bar at a depth of -212.5 mm. Both post axes are aligned. |
| J036 | Drawer_1_Box / Drawer_1_Front | seat | PASS | The box meets a 5.5 mm recess behind the 20 mm face. Adjacent drawer fronts have 3 mm reveals. |
| J037 | Drawer_1_Runner_L / Divider | house | PASS | The 10 mm runner enters the wall by 5 mm. |
| J038 | Drawer_1_Box / Drawer_1_Runner_L | bear | PASS | The bottom of the box has a 10 mm bearing strip over the runner. |
| J039 | Drawer_1_Post_L / Drawer_1_Front / Drawer_1_Box | fasten | PASS | A section through the post shows a fitted through-hole, front collar and inner retainer with no solid overlap. |
| J040 | Drawer_1_Post_L / Drawer_1_Bar | seat | PASS | The post ends in the bar at a depth of -212.5 mm. Both post axes are aligned. |
| J041 | Drawer_1_Runner_R / Case_Right | house | PASS | The 10 mm runner enters the wall by 5 mm. |
| J042 | Drawer_1_Box / Drawer_1_Runner_R | bear | PASS | The bottom of the box has a 10 mm bearing strip over the runner. |
| J043 | Drawer_1_Post_R / Drawer_1_Front / Drawer_1_Box | fasten | PASS | A section through the post shows a fitted through-hole, front collar and inner retainer with no solid overlap. |
| J044 | Drawer_1_Post_R / Drawer_1_Bar | seat | PASS | The post ends in the bar at a depth of -212.5 mm. Both post axes are aligned. |
| J045 | Drawer_2_Box / Drawer_2_Front | seat | PASS | The box meets a 5.5 mm recess behind the 20 mm face. Adjacent drawer fronts have 3 mm reveals. |
| J046 | Drawer_2_Runner_L / Divider | house | PASS | The 10 mm runner enters the wall by 5 mm. |
| J047 | Drawer_2_Box / Drawer_2_Runner_L | bear | PASS | The bottom of the box has a 10 mm bearing strip over the runner. |
| J048 | Drawer_2_Post_L / Drawer_2_Front / Drawer_2_Box | fasten | PASS | A section through the post shows a fitted through-hole, front collar and inner retainer with no solid overlap. |
| J049 | Drawer_2_Post_L / Drawer_2_Bar | seat | PASS | The post ends in the bar at a depth of -212.5 mm. Both post axes are aligned. |
| J050 | Drawer_2_Runner_R / Case_Right | house | PASS | The 10 mm runner enters the wall by 5 mm. |
| J051 | Drawer_2_Box / Drawer_2_Runner_R | bear | PASS | The bottom of the box has a 10 mm bearing strip over the runner. |
| J052 | Drawer_2_Post_R / Drawer_2_Front / Drawer_2_Box | fasten | PASS | A section through the post shows a fitted through-hole, front collar and inner retainer with no solid overlap. |
| J053 | Drawer_2_Post_R / Drawer_2_Bar | seat | PASS | The post ends in the bar at a depth of -212.5 mm. Both post axes are aligned. |
| J054 | Leg_FL_Brass_Foot / Case_Bottom | support | PASS | The upper leg block meets the board and two perpendicular apron members at this corner. |
| J055 | Leg_FL_Brass_Foot / Apron_Front | support | PASS | The upper leg block meets the board and two perpendicular apron members at this corner. |
| J056 | Leg_FL_Brass_Foot / Apron_Left | support | PASS | The upper leg block meets the board and two perpendicular apron members at this corner. |
| J057 | Leg_FL_Brass_Foot / Glide_FL | seat | PASS | The brass foot terminates on a matching dark glide. |
| J058 | Glide_FL / ground | bear | PASS | The 3.4 mm glide has a level contact patch at zero. |
| J059 | Leg_FR_Brass_Foot / Case_Bottom | support | PASS | The upper leg block meets the board and two perpendicular apron members at this corner. |
| J060 | Leg_FR_Brass_Foot / Apron_Front | support | PASS | The upper leg block meets the board and two perpendicular apron members at this corner. |
| J061 | Leg_FR_Brass_Foot / Apron_Right | support | PASS | The upper leg block meets the board and two perpendicular apron members at this corner. |
| J062 | Leg_FR_Brass_Foot / Glide_FR | seat | PASS | The brass foot terminates on a matching dark glide. |
| J063 | Glide_FR / ground | bear | PASS | The 3.4 mm glide has a level contact patch at zero. |
| J064 | Leg_BL_Brass_Foot / Case_Bottom | support | PASS | The upper leg block meets the board and two perpendicular apron members at this corner. |
| J065 | Leg_BL_Brass_Foot / Apron_Back | support | PASS | The upper leg block meets the board and two perpendicular apron members at this corner. |
| J066 | Leg_BL_Brass_Foot / Apron_Left | support | PASS | The upper leg block meets the board and two perpendicular apron members at this corner. |
| J067 | Leg_BL_Brass_Foot / Glide_BL | seat | PASS | The brass foot terminates on a matching dark glide. |
| J068 | Glide_BL / ground | bear | PASS | The 3.4 mm glide has a level contact patch at zero. |
| J069 | Leg_BR_Brass_Foot / Case_Bottom | support | PASS | The upper leg block meets the board and two perpendicular apron members at this corner. |
| J070 | Leg_BR_Brass_Foot / Apron_Back | support | PASS | The upper leg block meets the board and two perpendicular apron members at this corner. |
| J071 | Leg_BR_Brass_Foot / Apron_Right | support | PASS | The upper leg block meets the board and two perpendicular apron members at this corner. |
| J072 | Leg_BR_Brass_Foot / Glide_BR | seat | PASS | The brass foot terminates on a matching dark glide. |
| J073 | Glide_BR / ground | bear | PASS | The 3.4 mm glide has a level contact patch at zero. |
| J074 | Apron_Front / Case_Bottom | support | PASS | The top of this frame member meets the underside at 255 mm. |
| J075 | Apron_Back / Case_Bottom | support | PASS | The top of this frame member meets the underside at 255 mm. |
| J076 | Apron_Left / Case_Bottom | support | PASS | The top of this frame member meets the underside at 255 mm. |
| J077 | Apron_Right / Case_Bottom | support | PASS | The top of this frame member meets the underside at 255 mm. |
| J078 | Cross_Rail_Left / Case_Bottom | support | PASS | The top of this frame member meets the underside at 255 mm. |
| J079 | Cross_Rail_Right / Case_Bottom | support | PASS | The top of this frame member meets the underside at 255 mm. |
| J080 | Cross_Rail_Left / Apron_Front | brace | PASS | The cross rail meets the inner face of the long apron. |
| J081 | Case_Screw_Left_Front / Cross_Rail_Left / Case_Bottom | fasten | PASS | The screw passes through the rail and enters 12 mm into the bottom board without breaking the top surface. |
| J082 | Cross_Rail_Left / Apron_Back | brace | PASS | The cross rail meets the inner face of the long apron. |
| J083 | Case_Screw_Left_Back / Cross_Rail_Left / Case_Bottom | fasten | PASS | The screw passes through the rail and enters 12 mm into the bottom board without breaking the top surface. |
| J084 | Cross_Rail_Right / Apron_Front | brace | PASS | The cross rail meets the inner face of the long apron. |
| J085 | Case_Screw_Right_Front / Cross_Rail_Right / Case_Bottom | fasten | PASS | The screw passes through the rail and enters 12 mm into the bottom board without breaking the top surface. |
| J086 | Cross_Rail_Right / Apron_Back | brace | PASS | The cross rail meets the inner face of the long apron. |
| J087 | Case_Screw_Right_Back / Cross_Rail_Right / Case_Bottom | fasten | PASS | The screw passes through the rail and enters 12 mm into the bottom board without breaking the top surface. |
| J088 | Track_Liner_0 / Case_Bottom | line | PASS | A 10 mm channel accepts the brass liner with 1 mm walls. |
| J089 | Track_Liner_0 / Door_Front_Rail_Bottom | bear | PASS | The 6.4 mm tongue seats at 271.5 mm height inside the 8 mm track with 0.8 mm clearance each side. |
| J090 | Door_Front_Rail_Top / Case_Top | guide | PASS | The upper tongue fits inside its groove with 4 mm headroom and 1.8 mm side clearance. |
| J091 | Door_Front_Tambour_L / Door_Front_Tambour_Backing | bond | PASS | Eleven flutes meet the front of the backing with 3 mm gaps between strips. |
| J092 | Door_Front_Tambour_L / Door_Front_Rail_Bottom | capture | PASS | The strip ends enter the rail by 6 mm. |
| J093 | Door_Front_Tambour_L / Door_Front_Rail_Top | capture | PASS | The strip ends enter the rail by 6 mm. |
| J094 | Door_Front_Tambour_R / Door_Front_Tambour_Backing | bond | PASS | Eleven flutes meet the front of the backing with 3 mm gaps between strips. |
| J095 | Door_Front_Tambour_R / Door_Front_Rail_Bottom | capture | PASS | The strip ends enter the rail by 6 mm. |
| J096 | Door_Front_Tambour_R / Door_Front_Rail_Top | capture | PASS | The strip ends enter the rail by 6 mm. |
| J097 | Door_Front_Tambour_Backing / Door_Front_Stile_L | capture | PASS | The approximately 4.93 mm backing sits in a 6 mm rebate. |
| J098 | Door_Front_Tambour_Backing / Door_Front_Stile_R | capture | PASS | The approximately 4.93 mm backing sits in a 6 mm rebate. |
| J099 | Door_Front_Tambour_Backing / Door_Front_Rail_Bottom | capture | PASS | The approximately 4.93 mm backing sits in a 6 mm rebate. |
| J100 | Door_Front_Tambour_Backing / Door_Front_Rail_Top | capture | PASS | The approximately 4.93 mm backing sits in a 6 mm rebate. |
| J101 | Door_Front_Stile_L / Door_Front_Rail_Bottom | join | PASS | The rail end enters the upright and the external shoulders close. |
| J102 | Door_Front_Stile_L / Door_Front_Rail_Top | join | PASS | The rail end enters the upright and the external shoulders close. |
| J103 | Door_Front_Stile_R / Door_Front_Rail_Bottom | join | PASS | The rail end enters the upright and the external shoulders close. |
| J104 | Door_Front_Stile_R / Door_Front_Rail_Top | join | PASS | The rail end enters the upright and the external shoulders close. |
| J105 | Door_Front_Finger_Pull / Door_Front_Stile_L | recess | PASS | A section through the grip shows a seated flange, 0.2 mm side clearance and 0.5 mm spare depth. |
| J106 | Track_Liner_1 / Case_Bottom | line | PASS | A 10 mm channel accepts the brass liner with 1 mm walls. |
| J107 | Track_Liner_1 / Door_Rear_Rail_Bottom | bear | PASS | The 6.4 mm tongue seats at 271.5 mm height inside the 8 mm track with 0.8 mm clearance each side. |
| J108 | Door_Rear_Rail_Top / Case_Top | guide | PASS | The upper tongue fits inside its groove with 4 mm headroom and 1.8 mm side clearance. |
| J109 | Door_Rear_Tambour_L / Door_Rear_Tambour_Backing | bond | PASS | Eleven flutes meet the front of the backing with 3 mm gaps between strips. |
| J110 | Door_Rear_Tambour_L / Door_Rear_Rail_Bottom | capture | PASS | The strip ends enter the rail by 6 mm. |
| J111 | Door_Rear_Tambour_L / Door_Rear_Rail_Top | capture | PASS | The strip ends enter the rail by 6 mm. |
| J112 | Door_Rear_Tambour_R / Door_Rear_Tambour_Backing | bond | PASS | Eleven flutes meet the front of the backing with 3 mm gaps between strips. |
| J113 | Door_Rear_Tambour_R / Door_Rear_Rail_Bottom | capture | PASS | The strip ends enter the rail by 6 mm. |
| J114 | Door_Rear_Tambour_R / Door_Rear_Rail_Top | capture | PASS | The strip ends enter the rail by 6 mm. |
| J115 | Door_Rear_Tambour_Backing / Door_Rear_Stile_L | capture | PASS | The approximately 4.93 mm backing sits in a 6 mm rebate. |
| J116 | Door_Rear_Tambour_Backing / Door_Rear_Stile_R | capture | PASS | The approximately 4.93 mm backing sits in a 6 mm rebate. |
| J117 | Door_Rear_Tambour_Backing / Door_Rear_Rail_Bottom | capture | PASS | The approximately 4.93 mm backing sits in a 6 mm rebate. |
| J118 | Door_Rear_Tambour_Backing / Door_Rear_Rail_Top | capture | PASS | The approximately 4.93 mm backing sits in a 6 mm rebate. |
| J119 | Door_Rear_Stile_L / Door_Rear_Rail_Bottom | join | PASS | The rail end enters the upright and the external shoulders close. |
| J120 | Door_Rear_Stile_L / Door_Rear_Rail_Top | join | PASS | The rail end enters the upright and the external shoulders close. |
| J121 | Door_Rear_Stile_R / Door_Rear_Rail_Bottom | join | PASS | The rail end enters the upright and the external shoulders close. |
| J122 | Door_Rear_Stile_R / Door_Rear_Rail_Top | join | PASS | The rail end enters the upright and the external shoulders close. |
| J123 | Door_Rear_Finger_Pull / Door_Rear_Stile_R | recess | PASS | A section through the grip shows a seated flange, 0.2 mm side clearance and 0.5 mm spare depth. |
| J124 | Front door / rear door / shelf | clear | PASS | The stiles overlap 40 mm in elevation but sit 5 mm apart in depth. The rear pull leaves 3.8 mm clearance and the rear door clears the shelf by 14 mm. |
| J125 | Collision case / four leg hulls / ground | approximate | PASS | The five closed hulls use 60 triangles. The proxy simplifies the underside trim, retains separate ground pads and leaves the span between the legs open. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

Rebuilt the rear and leg joinery, drawer rails and door pivots to clear the feet and moving panels. Reserved texture space for the hardware and island edges on both UV sets. The reduced mesh retains complete pulls and supports. A box for each foot now reaches the floor below the case.
