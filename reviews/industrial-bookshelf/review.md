# Independent Adversarial 3D Review — `industrial-bookshelf`

- **Final Verdict**: **PASS** (Round 3)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=4`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=4`
- **Blind Identification**: A four-tier open bookshelf or display rack: dark square-tube steel frame, thick wooden shelves, a rear X-brace joined by a central ring, and adjustable feet. The object and its purpose were clear from the hero image alone.
- **Summary**: REJECT: the structure, joints, grounding and exports pass, but the oak boards look blurred and ribbed up close (F01) and the brace ring is visibly faceted (F02). Fix both S2 findings and resubmit; the four S3 findings are optional.

### Structural Review

- **fastening**: PASS - Rails and gussets are welded, gussets are also riveted, and the brace rods are bolted at one end and nutted at the other. No part is only surface-glued.
- **load_path**: PASS - Load runs from the boards to the four-sided angle trays, uprights, plugs, studs, flanges, pads and floor without a break.
- **stability**: PASS - The footprint is 0.90 x 0.34 m, the centre of mass has a 0.167 m margin, and the rear X-brace resists sideways racking.
- **material_grain_direction**: PASS - The grain runs along the 0.88 m length of each board. Its quality up close is a separate problem (F01).

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Square-tube uprights x4 (30 mm, hollow, closed top) | PASS |
| P02 | Angle-iron shelf rails x16 | PASS |
| P03 | Oak shelf boards x4 (34 mm, notched and chamfered): geometry is sound, surface detail fails (F01) | FAIL |
| P04 | Corner gussets x4 | PASS |
| P05 | Brace rods x4 with flattened eyes | PASS |
| P06 | Brace ring: the opening is real, but the outline is faceted (F02) | FAIL |
| P07 | Ring nuts x4, pin bolts and nuts x4, rivets x8 | PASS |
| P08 | Gusset weld beads x8 and rail tack welds x28 | PASS |
| P09 | Levelling feet x4 (plug, nut, threaded stud, flange, rubber pad) | PASS |
| P10 | Normals and UV0 checker: no red faces or severe stretch in the one view provided | PASS |
| P11 | FBX, LOD1 and GLB re-imports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | foot_pad x4 <-> floor | grounding | PASS | All four pads reach z=0.0. |
| J02 | foot_pad <-> foot_flange | seating | PASS | The flange starts 0.4 mm below the top of the pad, so there is no gap. |
| J03 | foot_stud <-> foot_flange | seating | PASS | The stud starts 0.9 mm below the top of the flange. |
| J04 | foot_stud <-> foot_plug and upright | fastener | PASS | The stud runs 9.5 mm into the plug inside the tube, with a nut against the underside. The section view shows a hollow tube but is too small to measure wall thickness. |
| J05 | shelf rails <-> uprights | weld | PASS | Rail ends enter the uprights by 1 mm and have tack welds; the gussets cover the rear corners at the top and bottom shelves. |
| J06 | oak_board <-> angle rails | seating | PASS | Each board sits inside the tray, 11 mm below the top of the lip, with rails on all four sides. |
| J07 | oak_board notches <-> uprights | notch | PASS | Boards extend 21 mm past the inner face of the uprights and are notched around them. No clipping is visible in Macro 1. |
| J08 | gusset <-> upright | weld | PASS | Each gusset enters the upright by 1 mm and has a weld bead on both faces. |
| J09 | gusset <-> rear rail | fastener | PASS | Two rivets per gusset pass through the plate and the rail. |
| J10 | brace rod eye <-> gusset | fastener | PASS | A bolt passes through the eye and the plate, with a nut on the front side. |
| J11 | brace rod <-> brace_ring | fastener | PASS | Each rod passes through the ring wall and is held by a nut inside the opening, which suits a tension rod. |
| J12 | brace rods <-> middle rear rails | clearance | PASS | The rods clear the rear face of the rails by 2 mm. |

### Findings

- **F01 [S2]** — `oak_board_0 to oak_board_3: Macro 1 in 04_closeup_joints.png, and 01_hero_blind.png`
  - *Observed*: In Macro 1 the wood is broad, blurred banding with no distinct grain lines or pores, although the steel edges beside it are sharp. The front edge of the board shows only cloudy blotches. In the hero image the lower boards have evenly spaced parallel ridges that look ribbed or corrugated. The atlas is 1024 px; estimated from surface area, that is about 2 to 2.7 mm per texel.
  - *Impact*: The boards are the largest visible surfaces, and they do not read as planed oak at arm's length. This is insufficient detail for close-up VRChat inspection.
  - *Fix*: Bring the boards to about 1 mm per texel: bake at 2048 px, stack the UV islands of the four matching boards, and shrink the UVs of hidden faces such as tube interiors. If 1024 px is fixed, stack the boards and give their top and front faces priority. Redraw the grain as fine oak lines 1 to 3 mm apart with pores and some cathedral figure, and remove the regular ridges from the normal map.
- **F02 [S2]** — `brace_ring: Macro 3 in 04_closeup_joints.png`
  - *Observed*: The outer rim and inner opening of the 64 mm ring are visibly made of straight segments with distinct corners. The ring uses 336 triangles.
  - *Impact*: The ring is the most prominent round part of the shelf, centred in the open back, and it looks low-poly up close.
  - *Fix*: Double the number of segments around the ring. This adds 336 triangles and brings LOD0 to 7,968, still under the 8,000 limit. Simplifying the eight 140-triangle rivets would free more room.
- **F03 [S3]** — `foot_flange: Macro 4 in 04_closeup_joints.png`
  - *Observed*: The bright metal rim of the flange changes abruptly to black partway round, with no matching change in shape.
  - *Impact*: It looks like a bake seam or colour bleeding from the rubber pad. It is only noticeable very close to a 30 mm foot.
  - *Fix*: Give the foot UV islands more space and padding, rebake, and check that the rim is one continuous metal tone.
- **F04 [S3]** — `Steel frame, ring and rods: Macros 1 and 3 in 04_closeup_joints.png, and 02_multiview_sheet.png`
  - *Observed*: The steel is an even mid-grey with almost no highlights or roughness variation, while the Japanese description calls the frame black.
  - *Impact*: It is still easy to tell apart from the wood and the bright nuts, but it looks plain up close.
  - *Fix*: Darken the base colour, vary the roughness slightly, and add light wear along the edges of the gussets, ring and tubes.
- **F05 [S3]** — `Tack weld at the end of the front rail: Macro 1 in 04_closeup_joints.png`
  - *Observed*: The tack weld looks like a thin bent tab instead of a weld bead.
  - *Impact*: The joint itself is sound, but the detail is hard to recognise as welding.
  - *Fix*: Reshape the tack welds as short, rounded fillet beads.
- **F06 [S3]** — `LOD1 panel in 06_export_reimport_compare.png`
  - *Observed*: The LOD1 frame looks darker than the FBX and GLB frames in the same scene. Its shape, openings and supports match.
  - *Impact*: The shading may change slightly when the LOD switches.
  - *Fix*: Transfer or recalculate the normals after decimation, then compare LOD0 and LOD1 under the same lighting.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=2`
- **Blind Identification**: A four-tier open bookshelf or display rack: black square-tube steel frame, thick oak-look shelves, a rear X-brace joined by a central ring, triangular corner plates, and adjustable feet. The object and its purpose were clear from the hero image alone.
- **Summary**: REJECT: the structure, joints, grounding, brace ring and exports pass, but the oak boards still look soft and nearly blank at close range (F01), and the new bake left a hole-like black patch on a levelling foot (F02). Both are UV and texture fixes that one rebake can cover; the two S3 findings are optional.

### Structural Review

- **fastening**: PASS - Rails and gussets are welded, gussets are also riveted, and the brace rods are bolted at one end and nutted at the other. No part is only surface-glued.
- **load_path**: PASS - Load runs from the boards to the four-sided angle trays, uprights, plugs, studs, flanges, pads and floor without a break.
- **stability**: PASS - The footprint is 0.90 x 0.34 m, the centre of mass has a 0.167 m margin, and the rear X-brace resists sideways racking.
- **material_grain_direction**: PASS - The grain runs along the 0.88 m length of each board. Its close-up quality is a separate problem (F01).

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Square-tube uprights x4 (30 mm, hollow, closed top) | PASS |
| P02 | Angle-iron shelf rails x16 | PASS |
| P03 | Oak shelf boards x4: geometry is sound, close-up surface detail still fails (F01) | FAIL |
| P04 | Corner gussets x4 | PASS |
| P05 | Brace rods x4 with flattened eyes | PASS |
| P06 | Brace ring: outline and opening are now smooth, round 1 F02 resolved | PASS |
| P07 | Ring nuts x4, pin bolts and nuts x4, rivets x8 | PASS |
| P08 | Gusset weld beads x8 and rail tack welds x28: tacks now read as beads, round 1 F05 resolved | PASS |
| P09 | Levelling feet x4: geometry is sound, but the flange has a black patch (F02) | FAIL |
| P10 | Normals and UV0 checker: no red faces or severe stretch in the one view provided | PASS |
| P11 | FBX, LOD1 and GLB re-imports: shape, openings and tone match, round 1 F06 resolved | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | foot_pad x4 <-> floor | grounding | PASS | All four pads reach z=0.0, and Macro 4 shows a contact shadow. |
| J02 | foot_pad <-> foot_flange | seating | PASS | The flange starts 0.4 mm below the top of the pad, so there is no gap. |
| J03 | foot_stud <-> foot_flange | seating | PASS | The stud starts 1.4 mm below the top of the flange. |
| J04 | foot_stud <-> foot_plug and upright | fastener | PASS | The stud runs 9.5 mm into the plug inside the tube, with a nut against the underside. The section view shows a hollow tube but is too small to measure wall thickness. |
| J05 | shelf rails <-> uprights | weld | PASS | Rail ends enter the uprights by 1 mm and have tack welds. The gussets hold the rear corners at the top and bottom shelves. |
| J06 | oak_board <-> angle rails | seating | PASS | Each board sits 11 mm deep inside the tray, with rails on all four sides. |
| J07 | oak_board notches <-> uprights | notch | PASS | Boards extend 21 mm past the inner face of the uprights and are notched around them. No clipping is visible in Macro 1. |
| J08 | gusset <-> upright | weld | PASS | Each gusset enters the upright by 1 mm and has a weld bead on both faces. |
| J09 | gusset <-> rear rail | fastener | PASS | Two rivets per gusset pass through the plate and 2.8 mm into the rail. |
| J10 | brace rod eye <-> gusset | fastener | PASS | A bolt passes through the eye and the plate, with a nut on the front side. |
| J11 | brace rod <-> brace_ring | fastener | PASS | Each rod passes through the ring wall and is held by a nut inside the opening. Both ends of every rod are accounted for. |
| J12 | brace rods <-> middle rear rails | clearance | PASS | The rods clear the rear face of the rails by 2 mm. |

### Findings

- **F01 [S2]** — `oak_board_0 to oak_board_3, top faces and long edges (04_closeup_joints.png, Macro 1 and Macro 2)`
  - *Observed*: Round 1 F01 is only partly fixed. The hero and top views now show cathedral figure without corrugated ridges, and the atlas is 2048 px. Up close, the top face in Macro 1 is still soft parallel bands, roughly 6 to 10 mm apart by my estimate, with no fine grain lines or pores. The front edge is an almost blank tan strip with one row of blurred dashes, and the rear edge above the gusset in Macro 2 shows no grain. The UV checker looks offset differently on each board, which suggests the four boards still use separate islands.
  - *Impact*: The boards are the largest surfaces, and people stand close to a bookshelf. At that range the wood looks like a low-resolution texture next to sharp steel edges, which is still insufficient for close-up VRChat inspection.
  - *Fix*: Stack the UV islands of the four matching boards and shrink the UVs of hidden faces such as tube interiors, so that the boards get below 1 mm per texel at 2048 px. Add grain lines 2 to 3 mm apart and short dark pore dashes to the albedo and roughness maps, on the long edges as well as the top faces. Keep the wood normal map subtle so the bands do not look like ridges. Re-render Macro 1 and confirm that separate grain lines are visible on both the top face and the front edge.
- **F02 [S2]** — `foot_flange beside the base of foot_stud (04_closeup_joints.png, Macro 4)`
  - *Observed*: A hard-edged black patch, roughly 5 x 3 mm, sits on the bright metal cone right beside the stud. It is new: the black section of the rim from round 1 F03 is gone, and this patch appears in its place after the rebake. metrics.json reports no open or non-manifold edges, so it is a texture fault and not an actual hole.
  - *Impact*: In one of the four signature close-ups it looks like a hole torn in the metal. Round 1 rated the rim discoloration S3; this is rated higher because it stands alone on the brightest part of the foot.
  - *Fix*: Check UV0 for islands that overlap or crowd foot_flange, give that island at least 8 px of padding at 2048 px, and rebake. If the patch remains, bake the flange with the stud hidden so that covered texels do not turn black. Check all four feet, because the evidence shows only one.
- **F03 [S3]** — `foot_pad and foot_flange outlines (04_closeup_joints.png, Macro 4)`
  - *Observed*: The round pad and flange are visibly polygonal, with about 16 sides each.
  - *Impact*: This is noticeable only very close to a 30 mm foot at floor level.
  - *Fix*: Optional: raise foot_flange from 16 to 20 sides. This adds about 128 triangles in total, and 176 are spare under the 8,000 limit.
- **F04 [S3]** — `Steel frame (04_closeup_joints.png, Macros 1 to 4)`
  - *Observed*: The steel is now properly dark, as asked in round 1 F04, but its surface is an even matte tone with almost no edge wear.
  - *Impact*: It reads clearly as painted steel but looks plain up close.
  - *Fix*: Optional: F01 and F02 need a rebake anyway, so add light wear along the edges of the tubes, gussets and ring at the same time.

## Round 3 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=4`
- **Blind Identification**: A four-tier open bookshelf or display rack: black square-tube steel frame, thick wooden shelves, a rear X-brace joined by a central ring, triangular corner plates, and small adjustable feet. The object and its purpose were clear from the hero image alone.
- **Summary**: PASS: both round 2 S2 findings are fixed, because Macro 1 now shows separate grain lines and pore dashes on the top face and front edge of the board, and the black patch is gone from the foot in Macro 4. The structure, joints, grounding and exports still pass, and the four remaining S3 items are optional polish.

### Structural Review

- **fastening**: PASS - Rails and gussets are welded, and the gussets are also riveted to the rear rails. The brace rods are bolted at one end and nutted at the other. No part is only surface-glued.
- **load_path**: PASS - Load runs from the boards into the four-sided angle trays, then through the uprights, plugs, studs, flanges and pads to the floor without a break.
- **stability**: PASS - The footprint is 0.90 x 0.34 m, the centre of mass has a 0.167 m margin, and the rear X-brace resists sideways racking.
- **material_grain_direction**: PASS - The grain runs along the 0.88 m length of each board, on both the top face and the front edge.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Square-tube uprights x4 (30 mm, hollow, closed top) | PASS |
| P02 | Angle-iron shelf rails x16 | PASS |
| P03 | Oak shelf boards x4: grain lines and pore dashes now show on the top face and front edge, round 2 F01 resolved | PASS |
| P04 | Corner gussets x4 | PASS |
| P05 | Brace rods x4 with flattened eyes | PASS |
| P06 | Brace ring: smooth outline and a real opening | PASS |
| P07 | Ring nuts x4, pin bolts and nuts x4, rivets x8 | PASS |
| P08 | Gusset weld beads x8 and rail tack welds x28 | PASS |
| P09 | Levelling feet x4: no black patch on the one foot shown up close, round 2 F02 resolved | PASS |
| P10 | Normals and UV0 checker: no red faces or severe stretch in the one view provided | PASS |
| P11 | FBX, LOD1 and GLB re-imports: shape, openings, supports and materials match | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | foot_pad x4 <-> floor | grounding | PASS | All four pads reach z=0.0, and Macro 4 shows a contact shadow. |
| J02 | foot_pad <-> foot_flange | seating | PASS | The flange starts 0.4 mm below the top of the pad, so there is no gap. |
| J03 | foot_stud <-> foot_flange | seating | PASS | The stud starts 1.4 mm below the top of the flange. |
| J04 | foot_stud <-> foot_plug and upright | fastener | PASS | The stud runs 9.5 mm into the plug inside the tube, with a nut against the underside. The section view shows a hollow tube but is too small to measure wall thickness. |
| J05 | shelf rails <-> uprights | weld | PASS | Rail ends enter the uprights by 1 mm and have tack welds. The gussets hold the rear corners at the top and bottom shelves. |
| J06 | oak_board <-> angle rails | seating | PASS | Each board sits 11 mm deep inside the tray, with rails on all four sides. |
| J07 | oak_board notches <-> uprights | notch | PASS | Boards extend 21 mm past the inner side faces of the uprights and are notched around them. No clipping or open gap is visible in Macro 1. |
| J08 | gusset <-> upright | weld | PASS | Each gusset enters the upright by 1 mm and has a weld bead on both faces. |
| J09 | gusset <-> rear rail | fastener | PASS | Two rivets per gusset pass through the plate and 2.8 mm into the rail. |
| J10 | brace rod eye <-> gusset | fastener | PASS | A bolt passes through the eye and the plate, with a nut on the front side. A possible hidden overlap at the plate edge is noted in F04. |
| J11 | brace rod <-> brace_ring | fastener | PASS | Each rod passes through the ring wall and is held by a nut inside the opening. Both ends of all four rods are accounted for. |
| J12 | brace rods <-> middle rear rails | clearance | PASS | The rods clear the rear face of the rails by 2 mm. |

### Findings

- **F01 [S3]** — `Oak boards, front edge (04_closeup_joints.png, Macro 1)`
  - *Observed*: The pore dashes on the front edge are soft and rather large, roughly 5 to 8 mm long and 1.5 to 2 mm thick by my estimate. Those on the top face look finer, although that face is seen at a shallow angle.
  - *Impact*: The edge now clearly reads as wood, and the softness shows only at macro distance.
  - *Fix*: Optional: the next time the textures are baked, make the edge dashes thinner and shorter to match the top face.
- **F02 [S3]** — `foot_pad and foot_flange outlines (04_closeup_joints.png, Macro 4)`
  - *Observed*: Unchanged from round 2 F03: the round pad and flange still have 16 sides each, and the polygonal outline is visible in the close-up.
  - *Impact*: This is noticeable only very close to a 30 mm foot at floor level.
  - *Fix*: Optional: raise foot_pad from 16 to 20 sides, which adds 160 triangles in total and fits within the 176 spare. Raising foot_flange as well would add another 128 and exceed the 8,000 limit unless triangles are saved elsewhere.
- **F03 [S3]** — `Steel frame (04_closeup_joints.png, Macros 1 to 4)`
  - *Observed*: Largely unchanged from round 2 F04: the dark steel is an even matte tone with faint mottling and almost no edge wear.
  - *Impact*: It reads clearly as painted steel beside the oak and the bright fasteners, but looks plain up close.
  - *Fix*: Optional: add light wear along the edges of the tubes, gussets and ring.
- **F04 [S3]** — `brace_rod x4, where each rod crosses the diagonal edge of its gusset (04_closeup_joints.png, Macro 2, and metrics.json)`
  - *Observed*: Each rod's bounding box reaches forward to y=0.157 m, while the rear face of the gusset is at y=0.159 m. In Macro 2 the flattened eye is already turning round before the rod leaves the plate, so the rod probably sinks slightly into the plate there, by 2 mm at most. This is inferred from the bounding boxes; no view shows it directly.
  - *Impact*: Any overlap sits between the rod and the plate and is not visible in the evidence. The bolted joint still carries the load.
  - *Fix*: Optional: lengthen the flattened neck so that the rod becomes round only after it clears the plate edge.
