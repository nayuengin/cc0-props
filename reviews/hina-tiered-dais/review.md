# Independent Adversarial 3D Review — `hina-tiered-dais`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T16:20:36+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=0`
- **Blind Identification**: A three-tier Japanese doll display stand, with red fabric-covered shelves and scalloped striped gold valances on a dark stepped base.
- **Summary**: A stable three-level display stand with real undercuts and ample shelf depth. The six valance tips lose their brocade on the end faces. A broken red line also runs along the dark front foot, far below the nearest fabric. Both defects remain in the unlit exports at both detail levels.

### Structural Review

- **fastening**: One closed shell. Both side panels close all 30 profile edges along each end. Each valance folds back under the shelf nose and joins the shoulder along the full width. No free panels, rear holes or detached trim.
- **load_path**: All three stepped tops continue to the side cheeks and full risers over one continuous sole. Cross sections show positive thickness and clear return channels under the hanging cloth.
- **stability**: Footprint X +/-232.5, Y -154.5 to 157.5. Surface floor area 145079.99718 square mm. Uniform solid centroid projections near X 0, Y 35.89652 / 35.86186 have over 121.60 mm to the rear edge. The separate proxies stand on the same plane.
- **material_grain_direction**: Dark lacquer sides and rear have fine horizontal grain, red tops carry fine felt and the three gold bands repeat vertical stripes. Desaturation, small repeated views and light shifts preserve the silhouette and trim. Unlit front and side magnification isolates the two color breaks.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0.sole | Dark continuous foot and first riser | FAIL F01 |
| 0.back | Full rear wall, top bevel and underside | PASS |
| 0.left | Left stepped closure | PASS |
| 0.right | Right stepped closure | PASS |
| 0.tier1 | Shelf, front roll and shoulder at Z 61 | PASS |
| 0.tier1.hem | Striped hanging valance including both exposed ends | FAIL F02 |
| 0.tier2 | Shelf, front roll and shoulder at Z 122 | PASS |
| 0.tier2.hem | Striped hanging valance including both exposed ends | FAIL F02 |
| 0.tier3 | Shelf, front roll and shoulder at Z 183 | PASS |
| 0.tier3.hem | Striped hanging valance including both exposed ends | FAIL F02 |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0.tier1 to body | Bear the display load | PASS | Top at 61 with usable depth 105. The nose rounds from Y -157.02 through -156.27 to -154.50. The riser reaches Z 50. No open boundaries. |
| J02 | 0.tier1.hem to 0.tier1 | Fold over the nose | PASS | Return at Z 50. Drop 15.5 to 17.6 with 1.19 to 1.85 material thickness. Wall clearances 1.09 at the return and 1.15 at the bottom. The 33 full cross sections at 14.53125 pitch form 16 shallow waves. LOD1 uses 17 sections at 29.0625 pitch and retains the lower envelope. |
| J03 | 0.tier1.hem to left end | Finish the exposed edge | FAIL F02 | Closed at X -232.5, Y -156.30, Z 43. The end samples as the wood panel while the adjacent underside and facing continue in gold. |
| J04 | 0.tier1.hem to right end | Finish the exposed edge | FAIL F02 | Closed at X 232.5, Y -156.30, Z 43. The end samples as the wood panel while the adjacent underside and facing continue in gold. |
| J05 | 0.tier2 to body | Bear the display load | PASS | Top at 122 with usable depth 105. The nose rounds from Y -52.02 through -51.27 to -49.50. The riser reaches Z 111. No open boundaries. |
| J06 | 0.tier2.hem to 0.tier2 | Fold over the nose | PASS | Return at Z 111. Drop 15.5 to 17.6 with 1.19 to 1.85 material thickness. Wall clearances 1.09 at the return and 1.15 at the bottom. The 33 full cross sections at 14.53125 pitch form 16 shallow waves. LOD1 uses 17 sections at 29.0625 pitch and retains the lower envelope. |
| J07 | 0.tier2.hem to left end | Finish the exposed edge | FAIL F02 | Closed at X -232.5, Y -51.30, Z 104. The end samples as the wood panel while the adjacent underside and facing continue in gold. |
| J08 | 0.tier2.hem to right end | Finish the exposed edge | FAIL F02 | Closed at X 232.5, Y -51.30, Z 104. The end samples as the wood panel while the adjacent underside and facing continue in gold. |
| J09 | 0.tier3 to body | Bear the display load | PASS | Top at 183 with usable depth 101.25. The nose rounds from Y 52.98 through 53.73 to 55.50. The riser reaches Z 172. No open boundaries. |
| J10 | 0.tier3.hem to 0.tier3 | Fold over the nose | PASS | Return at Z 172. Drop 15.5 to 17.6 with 1.19 to 1.85 material thickness. Wall clearances 1.09 at the return and 1.15 at the bottom. The 33 full cross sections at 14.53125 pitch form 16 shallow waves. LOD1 uses 17 sections at 29.0625 pitch and retains the lower envelope. |
| J11 | 0.tier3.hem to left end | Finish the exposed edge | FAIL F02 | Closed at X -232.5, Y 53.70, Z 165. The end samples as the wood panel while the adjacent underside and facing continue in gold. |
| J12 | 0.tier3.hem to right end | Finish the exposed edge | FAIL F02 | Closed at X 232.5, Y 53.70, Z 165. The end samples as the wood panel while the adjacent underside and facing continue in gold. |
| J13 | 0.left to stepped wrap | Close the profile | PASS | All 30 outline edges shared. Perimeters 1093.49 and 1108.08 across the levels. No cracks or side protrusions. |
| J14 | 0.right to stepped wrap | Close the profile | PASS | All 30 outline edges shared. Perimeters 1093.49 and 1108.08 across the levels. No cracks or side protrusions. |
| J15 | 0.back to top and sole | Close the load-bearing shell | PASS | Bevel runs from Y 156.75 Z 183 to Y 157.5 Z 182.25. The full rear face then reaches the sole. |
| J16 | 0.sole to floor and proxy | Provide full ground support | FAIL F01 | Coplanar support at Z 0 with matched display and proxy extents. The first riser is structurally flush, with a texture defect at the foot. |

### Findings

- **F01 [S2]** — `Front foot across the lowest dark riser, Y -154.5, Z 0 to 1`
  - *Observed*: In both LODs 211 probes across the width at Z 0.2 give mean RGB 61.4/29.3/27.9 and peak red 72.1. At Z 0.75 red peaks at 73.5. At Z 4 mean RGB is 38.8/29.2/26.3 with peak red 40.9. The sole 0.01 inward reads 38.1/29/26. Top-down albedo row 1007 over columns 16 through 1007 has red 61.09 +/-9.00 versus 39.10 +/-1.09 on row 1006. The padding repeats 61.21. Roughness shifts from 88.85 to 94.33.
  - *Impact*: A ragged red streak remains visible without lighting along the edge resting on the floor. It cuts off at both ends and has no corresponding material on the sole or sides. The nearest hanging trim starts 32.4 mm above ground.
  - *Fix*: Remove red fabric influence from the foot on the wrap chart. Restore uninterrupted dark grain and roughness through the edge and its padding. Check unlit low front and underside views across the full width.
- **F02 [S2]** — `All six end faces of the hanging gold bands at X +/-232.5, below each shelf shoulder`
  - *Observed*: At Y -156.30 and Z 43 plus successive Y/Z offsets of 105/61 the end faces give RGB 36.2-38.1 / 27.2-28.7 / 24.2-25.8, metallic 0 and roughness 84.9-93.9. The adjacent near-end facing gives red 201-213 and metallic 178-182. The return and underside reach metallic 186. The ends expose about 20.04 / 29.60 square mm each across the levels.
  - *Impact*: In the end macro and side projections the gold strip vanishes into the wood on every cut end, leaving a bright underside lip. The hanging thickness appears unfinished from either side.
  - *Fix*: Carry the textile or a continuous narrow binding over all six exposed end faces. Match the base color, metallic and roughness through the front, bottom and return. Verify both side views at both detail levels.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T16:39:33+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A miniature three-tier ceremonial display platform for dolls or ornaments. Three red-covered platforms each have a striped gold-edged valance hanging in front of a dark stepped cabinet.
- **Summary**: The red shelves, patterned drops and dark stepped stand read as a miniature ceremonial dais. The front foot stays brown all the way down and all six hanging ends now carry the gold material around the corner in both detail levels. The folded lips have real returns, clear the risers and share continuous roots with the body. All three usable levels and the full rectangular foot have matching support.

### Structural Review

- **fastening**: The stepped cabinet, tread coverings and projecting valances form one closed skin. The drop returns under the front rim through a 1.09 mm recess above each riser. Cross sections and isolated caps show continuous edges around each free lip. No separate ornament or unsupported sheet relies on a painted contact.
- **load_path**: Each flat deck runs across 465 mm and feeds the stepped side walls and continuous body. Shelf loads lead down to the rectangular underside. Hanging fabric is carried at its upper fold. The 1.15 mm clearance behind its lower edge is open by design.
- **stability**: Display and collider start at Z0 over X +/-232.5 and Y -154.5 to 157.5. Floor unions measure 145079.997 and 145079.995 square mm. Uniform solid centroid projections at X near zero and Y 35.897 / 35.862 leave over 121 mm to the nearest edge.
- **material_grain_direction**: Fine red felt runs over the flat decks and noses. Sixteen repeated stripe groups hang vertically inside the gold binding. The low contrast dark lacquer pattern runs across the back and along the sides. Reflections change with the light. In the unlit view the gold weave retains texture without a painted glint. Grayscale and ten small placements retain three distinct ledges. The simplified hem is straighter at distance.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0-body | Continuous dark cabinet, back, full sole and lacquered side cheeks | PASS |
| 0-step1 | Tier 1 riser, felt deck and turned front nose | PASS |
| 0-hem1 | Tier 1 woven face, inside return and lower edge | PASS |
| 0-ends1 | Tier 1 left and right gold end faces | PASS |
| 0-step2 | Tier 2 riser, felt deck and turned front nose | PASS |
| 0-hem2 | Tier 2 woven face, inside return and lower edge | PASS |
| 0-ends2 | Tier 2 left and right gold end faces | PASS |
| 0-step3 | Tier 3 riser, felt deck and turned front nose | PASS |
| 0-hem3 | Tier 3 woven face, inside return and lower edge | PASS |
| 0-ends3 | Tier 3 left and right gold end faces | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Riser 1 / deck 1 | Support a level display surface | PASS | Riser at Y-154.5 reaches Z50 under the return. The nose rolls through Z58.6 and Z60.3 into Z61. Clear flat depth 105 mm. |
| J02 | Deck 1 / hanging face 1 | Suspend the valance across the whole leading edge | PASS | Shared front line at Y-157.02, Z53.7 and shared inner root at Y-155.59, Z50. No exposed break at any of the 33 full or 17 reduced cross sections. |
| J03 | Hem 1 / return 1 | Close the folded bottom without striking the wall | PASS | Alternating full edge levels Z34.5 and Z32.4, thickness 1.19 and 1.85. Reduced edge at Z32.4 remains closed, 1.85 thick. Wall clearance 1.15. |
| J04 | Drop 1 / left cheek | Bind the end of the cloth and close its root | PASS | X-232.5. End area 22.617 / 32.397 square mm. One 3.967 edge joins cheek, three edges totaling 35.891 / 40.756 meet wrap. The end is gold through its depth at Z43. |
| J05 | Drop 1 / right cheek | Bind the end of the cloth and close its root | PASS | X232.5. End area 22.617 / 32.397 square mm. One 3.967 edge joins cheek, three edges totaling 35.891 / 40.756 meet wrap. The end is gold through its depth at Z43. |
| J06 | Riser 2 / deck 2 | Support a level display surface | PASS | Riser at Y-49.5 reaches Z111 under the return. The nose rolls through Z119.6 and Z121.3 into Z122. Clear flat depth 105 mm. |
| J07 | Deck 2 / hanging face 2 | Suspend the valance across the whole leading edge | PASS | Shared front line at Y-52.02, Z114.7 and shared inner root at Y-50.59, Z111. No exposed break at any of the 33 full or 17 reduced cross sections. |
| J08 | Hem 2 / return 2 | Close the folded bottom without striking the wall | PASS | Alternating full edge levels Z95.5 and Z93.4, thickness 1.19 and 1.85. Reduced edge at Z93.4 remains closed, 1.85 thick. Wall clearance 1.15. |
| J09 | Drop 2 / left cheek | Bind the end of the cloth and close its root | PASS | X-232.5. End area 22.617 / 32.397 square mm. One 3.967 edge joins cheek, three edges totaling 35.891 / 40.756 meet wrap. The end is gold through its depth at Z104. |
| J10 | Drop 2 / right cheek | Bind the end of the cloth and close its root | PASS | X232.5. End area 22.617 / 32.397 square mm. One 3.967 edge joins cheek, three edges totaling 35.891 / 40.756 meet wrap. The end is gold through its depth at Z104. |
| J11 | Riser 3 / deck 3 | Support a level display surface | PASS | Riser at Y55.5 reaches Z172 under the return. The nose rolls through Z180.6 and Z182.3 into Z183. Clear flat depth 101.25 mm. |
| J12 | Deck 3 / hanging face 3 | Suspend the valance across the whole leading edge | PASS | Shared front line at Y52.98, Z175.7 and shared inner root at Y54.41, Z172. No exposed break at any of the 33 full or 17 reduced cross sections. |
| J13 | Hem 3 / return 3 | Close the folded bottom without striking the wall | PASS | Alternating full edge levels Z156.5 and Z154.4, thickness 1.19 and 1.85. Reduced edge at Z154.4 remains closed, 1.85 thick. Wall clearance 1.15. |
| J14 | Drop 3 / left cheek | Bind the end of the cloth and close its root | PASS | X-232.5. End area 22.617 / 32.397 square mm. One 3.967 edge joins cheek, three edges totaling 35.891 / 40.756 meet wrap. The end is gold through its depth at Z165. |
| J15 | Drop 3 / right cheek | Bind the end of the cloth and close its root | PASS | X232.5. End area 22.617 / 32.397 square mm. One 3.967 edge joins cheek, three edges totaling 35.891 / 40.756 meet wrap. The end is gold through its depth at Z165. |
| J16 | Side cheeks / wrap | Close the cabinet around all three steps | PASS | Each side shares 21 edges totaling 985.815 with the wrap in addition to the three end roots. Neither side has an internal double wall. |
| J17 | Rear / upper tread / base | Carry the top into the back and foot | PASS | Top runs to Y156.75, Z183. The 0.75 bevel returns to Y157.5, Z182.25. Vertical back and underside share the full lower edge. |
| J18 | Sole / ground / collision | Support all tiers on a common plane | PASS | All three box bottoms tile the rendered ground region at Z0. Projected mass center is interior at both levels and all nine deck probes agree. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

最下段の木地に赤い線が入らないよう布地の境界を調整し、金襴の端6面にそれぞれ金の質感を割り当てた。
