# Independent Adversarial 3D Review — `steel-filing-cabinet`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T12:14:28+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A pale green metal office filing cabinet with three closed drawers, recessed pulls, blank card holders and a black plinth.
- **Summary**: The three-drawer filing cabinet reads in silhouette and at a distance. All six pressed runners bear on the case. The supplied occlusion map adds visible fixed stippling to the pull recesses on all three fronts at close range.

### Structural Review

- **fastening**: Each finished front, grip, label surround, tray and its two runners form one continuous shell. Four cross-head details seat in the recessed back. The shelf edges, sides, cap and dark foot are continuous.
- **load_path**: Each pair of longitudinal bottom ridges reaches its shelf along two 315 mm edges. Shelves return into the side walls and back, then the integral plinth carries the case to the floor.
- **stability**: Both levels stand at zero with contact hull areas 235603.55 and 235601.45 square mm. The full solid-volume centroid (0,36.04,342.91) projects 179.46 mm inside the support. Each closed drawer projects near (0,-67.8) inside its runner rectangle.
- **material_grain_direction**: Low-contrast paint, pale cards and reflective rims separate correctly. No directional wood grain applies. Isolating the occlusion term revealed the same type of speckle in each recess.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Case cheeks, back, dividers, cap and three shelf beds | PASS |
| 0b | Inset black plinth and lower case return | PASS |
| 0c | Four recessed cross-head rear fasteners | PASS |
| 1 | Closed drawer 1 including tray walls, floor, pressed runners, face, pull and card frame | PASS |
| 2 | Closed drawer 2 including tray walls, floor, pressed runners, face, pull and card frame | PASS |
| 3 | Closed drawer 3 including tray walls, floor, pressed runners, face, pull and card frame | PASS |
| materials | Occlusion on three recessed grips and adjacent faces | FAIL F01 |
| proxy | Plinth, body and three projected grip boxes | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0a to 0b | continuous load path | PASS | No internal separation at the Z 50 step. The dark foot spans X +/-302 and Y -181.5 to 218.5 at Z 29. |
| J02 | 0c to 0a | seated rear hardware | PASS | All four cross slots at X +/-267 and Z 105 or 639 are recessed to Y 225.65. The surrounding rear skin is at 225.8 and the head rims rise above it. |
| J03 | 1 to 0a | runner support and closed clearances | PASS | Both ridges at X +/-238 run from Y -155 to 160 and meet the shelf at Z 59 within 0.00002 mm in both levels. The 8 mm floor is relieved 9 mm above the shelf elsewhere. Side walls are 11 mm thick with 13 mm of side clearance. Rear gap 6 mm. Face spans Z 62 to 258 with 3 mm at both edges. |
| J04 | 1 front to pull and label | formed lips and grip opening | PASS | At Z 131 the recess extends 32 mm back from the lip to Y -198. Its front opening spans X +/-62 at mid height. Under the upper lip at Z 146 the inner space is about 22.18 mm deep. The pale insert at Y -197.3 sits behind its Y -199.25 frame. |
| J05 | 2 to 0a | runner support and closed clearances | PASS | Both ridges at X +/-238 run from Y -155 to 160 and meet the shelf at Z 271 within 0.00002 mm in both levels. The 8 mm floor is relieved 9 mm above the shelf elsewhere. Side walls are 11 mm thick with 13 mm of side clearance. Rear gap 6 mm. Face spans Z 274 to 470 with 3 mm at both edges. |
| J06 | 2 front to pull and label | formed lips and grip opening | PASS | At Z 343 the recess extends 32 mm back from the lip to Y -198. Its front opening spans X +/-62 at mid height. Under the upper lip at Z 358 the inner space is about 22.18 mm deep. The pale insert at Y -197.3 sits behind its Y -199.25 frame. |
| J07 | 3 to 0a | runner support and closed clearances | PASS | Both ridges at X +/-238 run from Y -155 to 160 and meet the shelf at Z 483 within 0.00002 mm in both levels. The 8 mm floor is relieved 9 mm above the shelf elsewhere. Side walls are 11 mm thick with 13 mm of side clearance. Rear gap 6 mm. Face spans Z 486 to 682 with 3 mm at both edges. |
| J08 | 3 front to pull and label | formed lips and grip opening | PASS | At Z 555 the recess extends 32 mm back from the lip to Y -198. Its front opening spans X +/-62 at mid height. Under the upper lip at Z 570 the inner space is about 22.18 mm deep. The pale insert at Y -197.3 sits behind its Y -199.25 frame. |
| J09 | proxy to case and pulls | ground and forward extent | PASS | Zero floor offset. The foot and body meet at Z 50 and each grip box returns to Y -195. |

### Findings

- **F01 [S2]** — `Front pull wells at X 0, Y -198, Z 131 / 343 / 555, both levels. textures/ao.png and the red channel of GLB texture 1.`
  - *Observed*: Fixed light and dark flecks appear across the flat dark wells when sampling occlusion. In 15 x 15 texel windows centered on (1896,366), (1896,234) and (1896,102) from top left the standard deviation of vertical neighbor differences in 8-bit AO is 35.17, 32.83 and 32.87. Corresponding base color differences are 1.45, 1.68 and 1.48. The lower patch spans 48 to 143 in AO. The flecks disappear with occlusion removed.
  - *Impact*: At hand distance, especially with indirect illumination, the recessed metal looks peppered across all three fronts. A diffuse comparison using 60 percent indirect light raised the difference deviations to 4.09, 4.01 and 3.72, and fully indirect to 8.68, 8.27 and 8.05. The field also shows under the card frames. Silhouette, support and distant use remain intact.
  - *Fix*: Increase occlusion sampling or denoise per surface while preserving contact shadows under the lips. Repack the corrected AO in the GLB and recheck each recess and label under indirect light on both levels.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T12:29:54+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A sage green three-drawer steel filing cabinet. Broad fronts carry blank card frames above recessed metal pulls. A sheet top slightly overhangs the casing, which rests on a dark inset kick plate.
- **Summary**: Three distinct drawers remain legible from the small monochrome and repeated views through close inspection. Six raw sheets and supplemental front, back, underside, isolated drawer and frame views show supported trays, open finger cups and inset labels at both levels. No stray geometry, interfering panels or conspicuous AO mottling.

### Structural Review

- **fastening**: The cap, pocket walls, two partitions, inset rear with four screw reliefs and dark plinth share a continuous shell. Each tray has an integral front, two pressed runners, a rolled pull with a closed back and a shallow stepped label frame.
- **load_path**: Two 315 mm lines per drawer at X=+/-238, Y=-155 to 160 rest on the pocket floors at Z=59, 271 and 483. These ridges carry the 8 mm tray floors. The 10 mm shelves transfer the load through side walls into the plinth. No unsupported piece behind the faces.
- **stability**: For each drawer the uniform-volume center projects near (0,-67.84) or (0,-67.78) inside its runner rectangle. The closed assembly projects near (0,36.04). The beveled foot ends on a Z=0 footprint bounded by X=+/-299 and Y=-178.5 to 215.5. Area 235603.55 / 235601.45 square mm, support margin 179.46.
- **material_grain_direction**: Sage paint stays uniform across the rolled case and trays. Fine highlights follow the metal pull rims, card surrounds and screw heads. Cream inserts are matte. The graphite cups and black base remain distinct without streaks across the painted surfaces.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Plinth, side walls, overhanging cap and two internal shelves | PASS |
| 0b | Rear return and four recessed cross heads | PASS |
| 1a | Drawer 1, open tray, left and right ridges and front return | PASS |
| 1b | Drawer 1 finger cup, label rim and inset card | PASS |
| 2a | Drawer 2, open tray, left and right ridges and front return | PASS |
| 2b | Drawer 2 finger cup, label rim and inset card | PASS |
| 3a | Drawer 3, open tray, left and right ridges and front return | PASS |
| 3b | Drawer 3 finger cup, label rim and inset card | PASS |
| C0-C4 | Convex plinth, case and three pull volumes | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0a / floor | Carry the closed cabinet | PASS | Continuous bottom face to the rounded outline at Z=0. The 50 mm high recessed plinth connects through a 9 mm lower deck. |
| J02 | 0a / 0b | Box in the drawer pockets | PASS | Cavity half-width 281 and outer half-width 307.5 leave 26.5 mm side walls. Rear stops at Y=173 before the back skin at 225.8. Roof above Z=685 reaches 720. |
| J03 | 0b / screw details | Seat the four heads | PASS | Centers at X=+/-267 and Z=105,639. Each uses 113 local vertices on both levels. Face at Y=227.15 and cross floor at 225.65 give a 1.50 mm recess. All tied to the panel. |
| J04 | 0a / 1a | Two runners support one tray | PASS | At Z=59, left and right contact lines verified near both ends and mid-length on both levels. Probe separation under 0.00001 mm. Front spans Z=62-258, leaving 3 mm above and below and 5 mm per side. Side walls 11 mm thick. Rear at Y=167 leaves 6 mm. |
| J05 | 1a / 1b | Retain the pull and label | PASS | At Z=131 the pull returns from Y=-230 to -198, depth 32. At Y=-217 the opening is 34.2 mm high. The panel closes behind it to Y=-162. At Z=199 the card sits at Y=-197.3, recessed 1.95 behind the rim at -199.25. |
| J06 | 0a / 2a | Two runners support one tray | PASS | At Z=271, left and right contact lines verified near both ends and mid-length on both levels. Probe separation under 0.00001 mm. Front spans Z=274-470, leaving 3 mm above and below and 5 mm per side. Side walls 11 mm thick. Rear at Y=167 leaves 6 mm. |
| J07 | 2a / 2b | Retain the pull and label | PASS | At Z=343 the pull returns from Y=-230 to -198, depth 32. At Y=-217 the opening is 34.2 mm high. The panel closes behind it to Y=-162. At Z=411 the card sits at Y=-197.3, recessed 1.95 behind the rim at -199.25. |
| J08 | 0a / 3a | Two runners support one tray | PASS | At Z=483, left and right contact lines verified near both ends and mid-length on both levels. Probe separation under 0.00001 mm. Front spans Z=486-682, leaving 3 mm above and below and 5 mm per side. Side walls 11 mm thick. Rear at Y=167 leaves 6 mm. |
| J09 | 3a / 3b | Retain the pull and label | PASS | At Z=555 the pull returns from Y=-230 to -198, depth 32. At Y=-217 the opening is 34.2 mm high. The panel closes behind it to Y=-162. At Z=623 the card sits at Y=-197.3, recessed 1.95 behind the rim at -199.25. |
| J10 | C0 / C1 / C2-C4 | Match the resting pose and handle reach | PASS | Plinth and case meet at Z=50 to export precision. Pull blocks centered at Z=131,343,555 retain the foremost plane and leave the ground footprint unchanged. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

Resampled the occlusion map at higher precision to remove fixed grain in the three recessed pulls.
