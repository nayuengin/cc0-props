# Independent Adversarial 3D Review — `iron-bound-treasure-chest`

- **Final Verdict**: **PASS** (Round 3)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=6`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=3`
- **Blind Identification**: Closed wooden treasure chest with a barrel-vault lid, bound in dark iron straps and rivets. A hinged hasp and small padlock sit over a keyhole plate on the front, a drop-ring handle hangs on the visible end, and wooden skids show underneath. Its purpose (locked storage for valuables) was clear at first glance.
- **Summary**: Structure, joinery, recognition and export parity are sound, with no S0 or S1 defects. Rejected on two S2 surface failures: the oak grain smears and stair-steps at close range, and the ironwork is a flat grey with no forged character.

### Structural Review

- **fastening**: PASS - Straps, plates and corner irons are riveted; skids are let into the floor by 8 mm.
- **load_path**: PASS - The lid bears on the body rim through a lipped joint; walls and floor bear on two skids that run under both long walls.
- **stability**: PASS - Centre of mass is at (0.000, 0.006, 0.225) m with a stability margin of 179 mm.
- **material_grain_direction**: PASS - Grain follows the length of each board on the front, ends and lid staves.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Oak long walls and lid staves (geometry sound, surface fails F01) | FAIL |
| P02 | Oak end walls, lid ends and floor (geometry sound, surface fails F01) | FAIL |
| P03 | Iron strapping, corner irons, lid hoops, hasp and escutcheon (geometry sound, surface fails F02) | FAIL |
| P04 | Padlock body with recessed keyhole (outline and surface fail F02) | FAIL |
| P05 | Round bars: ring handles, loops, staple and shackle | PASS |
| P06 | Rivets | PASS |
| P07 | Rear hinge barrels | PASS |
| P08 | Skids, left and right | PASS |
| P09 | Hollow interior of body and lid | PASS |
| P10 | FBX, LOD1 and GLB re-imports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Skids <-> ground | grounding | PASS | min_z = 0.0 and grounded_ok = true; Macro 4 shows the skid standing on the floor. |
| J02 | Skids <-> floor boards | housed joint | PASS | Skid tops reach z = 30 mm and the boards start at z = 22 mm, so the skids are let in by 8 mm. |
| J03 | Lid <-> body rim | seated closure | PASS | Both sections show a continuous wall with an inner lip across the parting line. The dark line outside is a reveal of about 2 mm. |
| J04 | Hinge barrels <-> lid and body straps | hinge | PASS | Barrels sit on the parting line and overlap both strap halves. Barrel length does not match the strap width (F03). |
| J05 | Straps <-> bands and boards | fastener | PASS | Straps step over the horizontal bands and carry rivets on both lid and body. |
| J06 | Staple <-> hasp slot | pass-through | PASS | Macro 1 shows a real slot, with the staple leaving and returning through it. |
| J07 | Padlock shackle <-> staple and lock body | hanging lock | PASS | The shackle runs through the staple and both legs enter the lock body. |
| J08 | Ring handles <-> loops <-> backplates | hanging ring on riveted plate | PASS | Macro 2 shows the loop leaving and re-entering a four-rivet plate around a closed ring. |
| J09 | Keyholes <-> escutcheon and padlock | real recess | PASS | Both keyholes show side walls in Macro 1; neither is painted on. |
| J10 | Corner irons <-> bottom band | lapped | PASS | The band laps over the corner iron with no gap or z-fighting in Macro 4. |

### Findings

- **F01 [S2]** — `Oak boards on all faces: Macro 1, 2 and 4, also visible in the hero and front views`
  - *Observed*: Up close the grain is a soft horizontal smear with stair-stepped edges. Streaks are roughly 3-6 mm tall, with no pores, fibre lines, knots or growth figure, so the boards look more like rippled sand than oak. Boards hardly differ from one another in tone or figure.
  - *Impact*: Wood covers most of the chest, and VRChat users will stand within arm's reach of it. The texture falls apart at that distance, so the asset fails the close-up detail requirement.
  - *Fix*: Raise texel density on the exterior boards by shrinking the interior and underside UV islands or mirroring left/right boards. Then rebuild the grain: fibre lines 0.3-1 mm wide along each board, open oak pores, a straight or cathedral figure offset per board, and small board-to-board colour shifts. Macro 2 and Macro 4 must show no stair-stepping.
- **F02 [S2]** — `Straps, bands, corner irons, escutcheon and padlock body: Macro 1, 3 and 4, and the hero view`
  - *Observed*: The flat ironwork is one even mid-grey with no hammer marks, scale, scratches or roughness variation; only a thin bevel line catches light. Hasp, escutcheon and padlock body are so close in tone that they merge. The padlock outline is an uneven polygon, and its body has no seam or cover plate. Only the round bars read as metal.
  - *Impact*: The ironwork reads as grey painted plastic, which contradicts the forged iron described in meta.json. With no burnished or darkened areas, nothing shows how the chest has been handled.
  - *Fix*: Use metallic 1 for bare iron. Add broad hammer facets to the normal map (cells 10-25 mm, depth 0.2-0.4 mm), roughness variation from about 0.35 to 0.7, dark scale around rivets and overlaps, and burnished bevels on the ring, hasp and lid front edge. Even out the padlock outline and add a seam line. Only 54 triangles are spare, so take any extra from the tube segments in chest_bars (1,840 tris).
- **F03 [S3]** — `Rear hinge barrels: Macro 3 and back view`
  - *Observed*: The three-knuckle barrel is about 55 mm long on a strap about 32 mm wide, so more than half of each outer knuckle has no strap behind it. No pin ends are visible.
  - *Impact*: The hinge looks laid on top of the strap instead of rolled from it. Support and recognition are not affected.
  - *Fix*: Flare the strap to the barrel width at the hinge, or shorten the barrel to the strap width, and add small pin heads.
- **F04 [S3]** — `Rivets: Macro 3 and Macro 4`
  - *Observed*: Rivet heads are visibly angular. The part totals (1,215 verts, 2,106 tris) work out to 81 rivets of 15 verts each, which fits a seven-sided dome.
  - *Impact*: Noticeable only at very close range on small parts.
  - *Fix*: Smooth the heads in the normal map, or use 8-10 sides on the rivets around the lock and handles and fewer on the rear and underside.
- **F05 [S3]** — `Lid hoops: left and right views`
  - *Observed*: The hoops follow the flat staves in short straight chords, so the arch looks slightly polygonal from the ends.
  - *Impact*: This is consistent with a coopered lid made of flat staves, so it is not counted as a faceting failure.
  - *Fix*: If triangles can be freed, add one edge loop per stave joint on the two end hoops to round the bends.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=4`
- **Blind Identification**: Closed wooden treasure chest with a barrel-vault lid, bound in riveted iron straps, with a hasp and padlock on the front and a drop-ring handle on the visible end. Its use as lockable storage for valuables was clear at once. The ironwork carried a blotchy pattern that looked like camouflage.
- **Summary**: The oak, padlock outline and hinge width are fixed, and no S0 or S1 defect was found in structure, joinery, normals or exports. The prop is rejected because the new iron surface is an even, high-contrast patch pattern that looks like camouflage instead of forged metal (1 x S2).

### Structural Review

- **fastening**: PASS - Straps, plates and corner irons are riveted, and the skids are let into the floor by 8 mm.
- **load_path**: PASS - The lid bears on the body rim through a lipped joint, and walls and floor bear on two skids that run under both long walls.
- **stability**: PASS - Centre of mass is at (0.000, 0.006, 0.225) m with a stability margin of 179 mm.
- **material_grain_direction**: PASS - Grain follows the length of each board on the front, ends and lid staves.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Oak long walls and lid staves (slightly soft up close, F02) | PASS |
| P02 | Oak end walls, lid ends and floor | PASS |
| P03 | Iron bands, lid hoops and corner irons (geometry sound, surface fails F01) | FAIL |
| P04 | Escutcheon, hasp and handle plates (geometry sound, surface fails F01) | FAIL |
| P05 | Padlock body (outline now even, side seam and recessed keyhole present) | PASS |
| P06 | Round bars: ring handles, loops, staple and shackle | PASS |
| P07 | Rivets (optional polish, F03) | PASS |
| P08 | Rear hinge barrels (optional polish, F04) | PASS |
| P09 | Skids, left and right | PASS |
| P10 | Hollow interior of body and lid | PASS |
| P11 | Normals view, all visible exterior faces (no red) | PASS |
| P12 | FBX, LOD1 and GLB re-imports (shape, bounds and material match) | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Skids <-> ground | grounding | PASS | min_z = 0.0 and grounded_ok = true. Macro 4 shows the skid standing on the floor. |
| J02 | Skids <-> floor boards | housed joint | PASS | Skid tops reach z = 30 mm and the boards start at z = 22 mm, so the skids are let in by 8 mm. |
| J03 | Lid <-> body rim | seated closure | PASS | Both sections show a continuous wall with an inner lip across the parting line. |
| J04 | Hinge barrels <-> lid and body straps | hinge | PASS | The barrel sits on the parting line and now matches the strap width, which settles F03 from round 1. |
| J05 | Straps <-> bands and boards | fastener | PASS | Straps step over the horizontal bands and carry rivets on both lid and body. |
| J06 | Staple <-> hasp slot | pass-through | PASS | Macro 1 shows a real slot, with the staple leaving and returning through it. |
| J07 | Padlock shackle <-> staple and lock body | hanging lock | PASS | The shackle runs through the staple and both legs enter the lock body. |
| J08 | Ring handles <-> loops <-> backplates | hanging ring on riveted plate | PASS | Macro 2 shows the loop leaving and re-entering a riveted plate around a closed ring. |
| J09 | Keyholes <-> escutcheon and padlock | real recess | PASS | The padlock keyhole shows side walls in Macro 1. The escutcheon keyhole is cropped there but reads as an open recess. |
| J10 | Corner irons <-> bottom band | lapped | PASS | The band laps over the corner iron with no gap or z-fighting in Macro 4. |

### Findings

- **F01 [S2]** — `All flat ironwork: bands, hoops, corner irons, escutcheon, hasp and handle plates (01 hero; 02 all views; 04 all macros; 06 all panels)`
  - *Observed*: Dark, hard-edged patches cover every strap at a similar size, contrast and spacing, so at hero distance the iron looks like camouflage or cowhide. Up close they are flat polygonal cells with blurred dark spots. Highlights do not follow them, so they do not read as hammer marks. A pale, ragged line of nearly constant width runs along almost every strap edge, sheltered or exposed. The ring handles, staple and shackle do read as worn iron.
  - *Impact*: The pattern is the most noticeable feature in every view and pulls attention away from the lock. It is uniform weathering with no visible cause, since nothing builds up around rivets, overlaps or handled areas. The straps still do not read as forged iron, so F02 from round 1 is not resolved.
  - *Fix*: Remove the patches from the albedo, or cut their contrast to about a quarter and blur their borders. Put the hammer marks in the normal map as shallow overlapping dishes, 10-25 mm wide and 0.2-0.4 mm deep, with a small matching roughness change, so that they show only as the light moves. Keep dark scale within about 5-10 mm of rivets and strap overlaps. Limit bright wear to places that are touched or knocked, such as the hasp, the lid front edge and the bottom corners, and vary its width. The hero and Macros 1, 3 and 4 must show iron without a visible patch pattern.
- **F02 [S3]** — `Oak boards (04 Macro 2, 3 and 4)`
  - *Observed*: The boards now show pores, fibre streaks and arched grain, and the stair-stepping from round 1 is gone. At macro distance the fibres are still slightly blurred, the pores are short dashes of similar size, and neighbouring boards have nearly the same tone.
  - *Impact*: The material reads clearly as oak at normal distance and is only a little soft at arm's length.
  - *Fix*: If atlas space can be freed from the interior, sharpen the fibre lines, vary the pore length and add small tone shifts from board to board.
- **F03 [S3]** — `Rivets (04 Macro 1, 3 and 4)`
  - *Observed*: Rivet heads are still visibly angular at macro distance.
  - *Impact*: Noticeable only at very close range on small parts.
  - *Fix*: Smooth the heads in the normal map, or move triangles from the rear and underside rivets to those around the lock and handles.
- **F04 [S3]** — `Rear hinge barrels (02 Back, 04 Macro 3)`
  - *Observed*: No pin ends are visible on the barrel. The Back view also shows small reddish-brown specks at both hinges that Macro 3 does not explain.
  - *Impact*: The hinge is recognisable and supported. The specks are too small to judge from the supplied images.
  - *Fix*: Add small pin heads, and check the baked colour on the barrel faces that point backward and upward.
- **F05 [S3]** — `LOD1 (06 centre panel, metrics.json)`
  - *Observed*: LOD1 keeps 5510 of 7978 triangles, a reduction of about 31 percent. Shape, bounds and material match LOD0.
  - *Impact*: Nothing is broken, but LOD1 saves little at distance.
  - *Fix*: Aim for about half of LOD0 by simplifying the rivets and round bars first, while keeping the lock, handles and strap steps.

## Round 3 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=6`
- **Blind Identification**: Closed wooden treasure chest with a barrel-vault lid, bound in riveted dark iron straps, with a hasp and padlock over a keyhole plate on the front and a drop-ring handle on the visible end. Its use as lockable storage for valuables was clear at once, and the ironwork showed no camouflage-like pattern. The review brief had already named the prop, so this confirms that it reads clearly but is not a true blind test.
- **Summary**: The camouflage-like iron surface that caused the round 2 rejection is gone, and the straps now read as dark iron with wear mostly on handled and knocked areas. No S0, S1 or S2 defect was found in structure, joinery, materials, normals or exports, so the prop passes with six optional polish items.

### Structural Review

- **fastening**: PASS - Straps, plates, corner irons and the hasp leaf are riveted, and the skids are let into the floor by 8 mm.
- **load_path**: PASS - The lid bears on the body rim through a lipped joint, and walls and floor bear on two skids that run from front to back under both long walls.
- **stability**: PASS - Centre of mass is at (0.000, 0.006, 0.225) m with a stability margin of 179 mm.
- **material_grain_direction**: PASS - Grain follows the length of each board on the front, ends and lid staves.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Oak long walls and lid staves (slightly soft up close, F02) | PASS |
| P02 | Oak end walls, lid ends and floor | PASS |
| P03 | Iron bands, lid hoops and corner irons (round 2 F01 resolved, no patch pattern) | PASS |
| P04 | Escutcheon, hasp and handle plates (round 2 F01 resolved, no patch pattern) | PASS |
| P05 | Padlock body with recessed keyhole | PASS |
| P06 | Round bars: ring handles, loops, staple and shackle | PASS |
| P07 | Rivets (optional polish, F03) | PASS |
| P08 | Rear hinge barrels (optional polish, F04) | PASS |
| P09 | Skids, left and right (optional polish, F06) | PASS |
| P10 | Hollow interior of body and lid | PASS |
| P11 | Normals view, all visible exterior faces (no red) | PASS |
| P12 | UV checker (no severe stretch) | PASS |
| P13 | FBX, LOD1 and GLB re-imports (shape, bounds and material match) | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Skids <-> ground | grounding | PASS | min_z = 0.0 and grounded_ok = true. Macro 4 shows the skid standing on the floor. |
| J02 | Skids <-> floor boards | housed joint | PASS | Skid tops reach z = 30 mm and the boards start at z = 22 mm, so the skids are let in by 8 mm. |
| J03 | Lid <-> body rim | seated closure | PASS | Both sections show a continuous wall with an inner lip across the parting line. |
| J04 | Hinge barrels <-> lid and body straps | hinge | PASS | In Macro 3 the three-knuckle barrel sits on the parting line and spans the strap width, with a rivet through the strap just below it. |
| J05 | Straps <-> bands and boards | fastener | PASS | Straps step over the horizontal bands and carry rivets on both lid and body. No z-fighting is visible at the overlaps. |
| J06 | Staple <-> hasp slot | pass-through | PASS | Macro 1 shows a real slot, with the staple leaving and returning through it. |
| J07 | Padlock shackle <-> staple and lock body | hanging lock | PASS | The shackle runs through the staple and both legs enter the lock body. |
| J08 | Ring handles <-> loops <-> backplates | hanging ring on riveted plate | PASS | Macro 2 shows the loop leaving the riveted plate above the closed ring and returning to it below. |
| J09 | Keyholes <-> escutcheon and padlock | real recess | PASS | The padlock keyhole shows side walls in Macro 1. The escutcheon keyhole is cropped there, but a lit inner surface is visible inside the opening. |
| J10 | Corner irons <-> bottom band | lapped | PASS | The band laps over the corner iron with no gap or z-fighting in Macro 4. |
| J11 | Hasp leaf <-> lid | riveted plate | PASS | The leaf follows the curve of the lid with no visible gap, and two small rivets sit just above its hinge in the hero. |

### Findings

- **F01 [S3]** — `Iron surfaces: bands, straps, escutcheon and ring handles (04 all macros)`
  - *Observed*: The camouflage-like patches from round 2 are gone, and bright wear is now mostly on the hasp, padlock, lid front edge, ring handles and bottom corners. Soft hammer dishes show on the lid strap in Macro 3, but the escutcheon in Macro 1 and the bottom band in Macro 4 look almost smooth. On the ring in Macro 2 the polished area starts along a fairly abrupt edge.
  - *Impact*: The metal reads clearly as dark iron, but at arm's length it looks closer to rolled sheet than to hand-forged strap.
  - *Fix*: If this surface is reworked, deepen the hammer dishes slightly in the normal map on the escutcheon and bands, and soften the edge of the polished area on the rings. Do not bring patches back into the albedo.
- **F02 [S3]** — `Oak boards (04 all macros)`
  - *Observed*: At macro distance the grain fibres are still slightly blurred, and the pores are short dark dashes of similar length on every board.
  - *Impact*: The boards read clearly as oak at normal viewing distance and are only a little soft at arm's length.
  - *Fix*: If atlas space can be freed from the interior, sharpen the fibre lines and vary the pore length from board to board.
- **F03 [S3]** — `Rivet heads and hasp slot ends (04 Macros 1, 3 and 4)`
  - *Observed*: Rivet heads have a visibly angular outline, clearest on the rivet below the hinge in Macro 3. The rounded end of the hasp slot in Macro 1 is also made of a few straight segments.
  - *Impact*: Noticeable only at very close range on small parts. At hero distance the rivets read as round.
  - *Fix*: Smooth the heads in the normal map, or move triangles from rarely seen rivets to those around the lock and handles. Only 22 triangles remain in the budget.
- **F04 [S3]** — `Rear hinge barrels (04 Macro 3)`
  - *Observed*: The barrel shows three knuckles, but its visible end is a plain closed face with no pin. The reddish specks reported in round 2 are not visible in this round's Back view.
  - *Impact*: The part still reads as a hinge and is supported on both sides of the parting line.
  - *Fix*: Add small pin heads at the barrel ends if triangles can be saved elsewhere.
- **F05 [S3]** — `LOD1 (06 centre panel, metrics.json)`
  - *Observed*: LOD1 keeps 5510 of 7978 triangles, a reduction of about 31 percent. Shape, bounds and material match LOD0.
  - *Impact*: Nothing is broken, but LOD1 saves little at distance.
  - *Fix*: Aim for about half of LOD0 by simplifying the rivets and round bars first, while keeping the lock, handles and strap steps.
- **F06 [S3]** — `Skid, lower corner and end grain (04 Macro 4)`
  - *Observed*: The small chamfer face at the lower corner of the skid is solid black. metrics.json reports 0 boundary edges, so the face is present and the fault is most likely in the baked texture. The end grain beside it is an even mottle that looks more like cork than oak.
  - *Impact*: Visible only from floor level at close range, on a part that is mostly hidden under the chest.
  - *Fix*: Give the skid corner faces a valid UV area inside the skid island and bake again. Use growth rings or ray lines for the end grain.
