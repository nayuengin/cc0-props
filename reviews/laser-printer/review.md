# Independent Adversarial 3D Review — `laser-printer`

- **Final Verdict**: **PASS** (Round 3)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T13:52:58+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=0`
- **Blind Identification**: A compact off-white desktop printer, with two blue top buttons for power and paper, a dark output opening with two sheet guides and a recessed pull in the lower paper drawer.
- **Summary**: The printer has a clear output bay, seated guides, supported drawer and stable base. Reject for serrated color transfer on both blue controls and the four black rubber feet in both detail levels.

### Structural Review

- **fastening**: One continuous mesh. Slots, pull, button collars, drawer reveal and guide ramps all have joined edges. Static closed cassette and simulated discharge path with an opaque end. No claim of movement.
- **load_path**: The sloped top rests on 51 mm side pillars around the output bay and a solid rear. The lower housing bears through four flared rubber feet. At x=0.29 y=-95.08 the cavity spans z=81.5 to 148.5, with 76.5 below to the base and 40.474 above to the sloped top.
- **stability**: Contact at z=0 across all four feet. Full/LOD1 contact areas 535.62/473.50 square mm per pad, support hull areas 87272.82/86462.25. Uniform-volume centers (0.064,21.394,100.947) and (0.066,21.415,100.886) lie 110.45/109.28 mm inside support in plan.
- **material_grain_direction**: Fine molded plastic stipple, darker matte output bay, warmer cassette, glossier cyan caps with crisp white symbols, rubber pads. No directional grain required. The colors of adjacent materials extend unevenly onto the two caps and four feet.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P0 | Outer shell and rounded side supports | PASS |
| P1 | Inclined deck | PASS |
| P2 | Power button and collar | FAIL F01 |
| P3 | Paper button and collar | FAIL F01 |
| P4 | Rear grille and 18 inset vents | PASS |
| P5 | Front surround and stepped reveals | PASS |
| P6 | Cassette sides | PASS |
| P7 | Beveled drawer front and inset pull | PASS |
| P8 | Lower left corner of output recess | PASS |
| P9 | Output side walls and ceiling | PASS |
| P10 | Rear of output bay and delivery slot | PASS |
| P11 | Output tray | PASS |
| Guide -78 | Ramped paper guide | PASS |
| Guide 78 | Ramped paper guide | PASS |
| P12 | Underside | PASS |
| Foot (-163,-103) | Rubber pad | FAIL F02 |
| Foot (-163,119) | Rubber pad | FAIL F02 |
| Foot (163,-103) | Rubber pad | FAIL F02 |
| Foot (163,119) | Rubber pad | FAIL F02 |
| C0-C12 | Convex static collision pieces | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | P0 / P1 | Close roof | PASS | 20/12 shared edges around the 368 x 262 deck rising from z=185.512 to 218. |
| J02 | P1 / P2 | Support cap | FAIL F01 | At (102,-92) the radius 16.1 seat shares 20/12 edges. The cap rises 7 above the local roof with a 12.75 radius top. Dark streaks extend above the collar. |
| J03 | P1 / P3 | Support cap | FAIL F01 | At (144,-92) the radius 16.1 seat shares 20/12 edges. The cap rises 7 above the local roof with a 12.75 radius top. Dark streaks extend above the collar. |
| J04 | P0 / P4 | Close rear wall | PASS | Four connected perimeter edges spanning x=+/-183, z=12..156. |
| J05 | P4 / vent returns 1-18 | Recess simulated vents | PASS | Rays into each recess from x=-72.25 to 72.25 at pitch 8.5 with 0.11 offset, z=123.018 reached y=155.4, or 4.6 below the rear plane, on both levels. Dark inserts remain separated. |
| J06 | P0 / P5 | Support both front openings | PASS | Four shared perimeter edges at y=-144. Narrow solid web separates tray and output. |
| J07 | P5 / P6 | Seat cassette | PASS | 16/8 edges, y=-141.8, x=+/-155, z=16.5..73.5. Consistent gap outline. |
| J08 | P6 / P7 | Support face | PASS | 16/8 shared edges at y=-157.5, transitioning to y=-160. |
| J09 | P7 / finger recess | Retain material behind grip | PASS | 90 x 17.4 mouth tapering to a surface at y=-147.5. Recess 12.5 deep with 5.7 remaining to cassette seat. |
| J10 | P5 / P8,P9,P11 | Seat bay perimeter | PASS | 4+15+1 / 2+9+1 joined edges at y=-141 around 308 x 67 opening. |
| J11 | P8 / P9,P11 | Round lower left corner | PASS | Two longitudinal shared edges 112 long at x=-154 and -145. |
| J12 | P9 / P11 | Round lower right corner | PASS | Shared edge 112 long at x=145. |
| J13 | P10 / P8,P9,P11 | Seat inner back | PASS | 4+15+1 / 2+9+1 joined edges at y=-29. |
| J14 | P10 / delivery slot | Recess paper outlet | PASS | 272 x 10.92 mouth at z=110. Behind lip, dark inset ends at y=-12, 17 deep. Clear of both guides. |
| J15 | P11 / Guide -78 | Support outgoing sheet | PASS | Continuous 14.2 x 84 footprint at z=81.5, y=-127..-43. Crest z=92.786 below the outlet. |
| J16 | P11 / Guide 78 | Support outgoing sheet | PASS | Continuous 14.2 x 84 footprint at z=81.5, y=-127..-43. Crest z=92.786 below the outlet. |
| J17 | P0 / P12 | Close base | PASS | 20/12 shared edges, 388 x 282 at z=5. |
| J18 | P12 / Foot (-163,-103) | Seat rubber | FAIL F02 | Radius 15 seat welded at z=5. Pale case color extends in pointed streaks down the rubber. |
| J19 | Foot (-163,-103) / floor | Support printer | PASS | Radius 13.5 flat bottom. 11/7 vertices on z=0 with a matching centered collision pad. |
| J20 | P12 / Foot (-163,119) | Seat rubber | FAIL F02 | Radius 15 seat welded at z=5. Pale case color extends in pointed streaks down the rubber. |
| J21 | Foot (-163,119) / floor | Support printer | PASS | Radius 13.5 flat bottom. 11/7 vertices on z=0 with a matching centered collision pad. |
| J22 | P12 / Foot (163,-103) | Seat rubber | FAIL F02 | Radius 15 seat welded at z=5. Pale case color extends in pointed streaks down the rubber. |
| J23 | Foot (163,-103) / floor | Support printer | PASS | Radius 13.5 flat bottom. 11/7 vertices on z=0 with a matching centered collision pad. |
| J24 | P12 / Foot (163,119) | Seat rubber | FAIL F02 | Radius 15 seat welded at z=5. Pale case color extends in pointed streaks down the rubber. |
| J25 | Foot (163,119) / floor | Support printer | PASS | Radius 13.5 flat bottom. 11/7 vertices on z=0 with a matching centered collision pad. |
| J26 | C0 / C1,C2,C7,C10 / C3-C6 | Preserve drawer and bay | PASS | Boxes touch along the base, rear and sides to the stepped top. No bridge across the open bay. |
| J27 | C0 / C8,C9,C11,C12 | Maintain pad support | PASS | All four feet touch z=5 and share floor z=0. |

### Findings

- **F01 [S2]** — `Both button skirts P2 and P3. Visible in 04_closeup_joints Macro 2 and the closeup preview.`
  - *Observed*: Dark collar color rises into the cyan cap in narrow pointed streaks. In the roof-parallel section z-0.124*(y+92)=191, 1.644 above the seat, adjacent full triangles 394 and 396 give RGB (97,147,166) and (123,199,226) only 1.73 mm apart. The second button spans green 147..199. On LOD1 at height 193 in that frame the two buttons still span green 137..198 and 135..199.
  - *Impact*: The two exposed controls appear frayed around their lower edges. The jagged band rises and changes shape on the reduced mesh. Unlit views confirm the color is baked into the surface.
  - *Fix*: Give the dark collar and cyan skirt separate padded material regions or unwrap the skirt as a strip aligned to the true edge in both meshes. Keep the symbols and recheck at the Macro 2 angle without lighting.
- **F02 [S2]** — `P12 underside where the shell meets each black rubber pad.`
  - *Observed*: The light casing color forms teeth on each rubber side. At z=4.5 the red channel ranges from 34..35 to peaks of 157..164 on the full pads and 114..130 on LOD1. At the right front pad full triangle 1853 samples (163,160,155) near UV (0.9350,0.4814) and LOD1 triangle 1092 samples (130,127,125) near (0.9383,0.4912). Even 1.5 mm below the seat the full red peak is 111.
  - *Impact*: The four pads show bright cuts descending into dark rubber and a ragged dark fringe on the pale base in low or underside views. These also appear with shading disabled.
  - *Fix*: Separate the pad walls from the casing in the atlas and pad each material independently. Check color, roughness and metallic around all four seats on both tessellations.

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T14:20:13+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A compact white desktop printer, with a dark output bay, pull-out lower paper tray and two turquoise control buttons on top.
- **Summary**: The sloped cap, marked keys, recessed delivery bay and lower cassette read as a desktop printer. Both sizes retain an open delivery bay with two rising guides, a recessed feed exit, the rear vent pattern and four level pads. The magnified rim and foot boundaries separate the materials cleanly. No support, penetration or shading defect found.

### Structural Review

- **fastening**: One welded static solid with 21 UV regions C0 to C20. The drawer-like front is recessed around its perimeter, the controls have integral tapered collars and the two guide ribs grow out of the bay floor. At the front centre the cassette projects 16 and the finger recess returns 12.5, leaving solid backing.
- **load_path**: The roof and controls span the bay with side and rear support. At (0.1,-130.3) the roof section measures 33.041/30.860 over the Z=148.5 ceiling. The cassette and guides bear through the lower body to four foot roots at Z=5.
- **stability**: Each of the four Z=0 patches spans 535.62/473.50 square mm. Uniform centres (0.064,21.394,100.947) and (0.063,21.418,100.884) project inside the two support hulls by 110.446/109.274. All four pads carry the same base height.
- **material_grain_direction**: Fine nondirectional plastic texture on the warm shell and darker cassette. White power and paper legends follow the sloping top and remain aligned. Ribs run in the delivery direction. All vents run vertically. Close, masked, grayscale, relit, mapped-normal and ten-instance views preserve material separation.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| C0 | Main wraparound shell | PASS |
| C1 | Sloping top | PASS |
| C2 | Power collar | PASS |
| C3 | Power key side | PASS |
| C4 | Power legend and crown | PASS |
| C5 | Paper collar | PASS |
| C6 | Paper key side | PASS |
| C7 | Paper legend and crown | PASS |
| C8 | Rear panel and vents | PASS |
| C9 | Front fascia and reveals | PASS |
| C10 | Cassette return | PASS |
| C11 | Cassette front and finger pull | PASS |
| C12 | Lower left bay radius | PASS |
| C13 | Bay sides and ceiling | PASS |
| C14 | Rear wall and delivery slit | PASS |
| C15 | Bay floor and guide ribs | PASS |
| C16 | Underside | PASS |
| C17 | Front left pad | PASS |
| C18 | Front right pad | PASS |
| C19 | Rear right pad | PASS |
| C20 | Rear left pad | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | C0 / C9 | front closure | PASS | 4 shared perimeter edges. No crack, inverted fillet or stray strip at the panel return. |
| J02 | C0 / C8 | rear closure | PASS | 4 shared perimeter edges. No crack, inverted fillet or stray strip at the panel return. |
| J03 | C0 / C1 | top closure | PASS | 20/12 shared perimeter edges. No crack, inverted fillet or stray strip at the panel return. |
| J04 | C0 / C16 | bottom closure | PASS | 20/12 shared perimeter edges. No crack, inverted fillet or stray strip at the panel return. |
| J05 | C1 / C2 | Control centred on (102,-92) | PASS | 20/12 common edges. 32.2 wide collar starts flush on the sloped top and rises 1.25. |
| J06 | C2 / C3 | Control centred on (102,-92) | PASS | 20/12 common edges. The button skirt rises from 1.25 to 5.80 over the local roof. |
| J07 | C3 / C4 | Control centred on (102,-92) | PASS | 20/12 common edges. The rounded cap rises to 7.00. The legend stays on the face. |
| J08 | C1 / C5 | Control centred on (144,-92) | PASS | 20/12 common edges. 32.2 wide collar starts flush on the sloped top and rises 1.25. |
| J09 | C5 / C6 | Control centred on (144,-92) | PASS | 20/12 common edges. The button skirt rises from 1.25 to 5.80 over the local roof. |
| J10 | C6 / C7 | Control centred on (144,-92) | PASS | 20/12 common edges. The rounded cap rises to 7.00. The legend stays on the face. |
| J11 | C9 / C10 | Cassette seat | PASS | 16/8 edges at Y=-141.8. The side return reaches Y=-157.5 and meets the bevel around the full perimeter. |
| J12 | C10 / C11 | Cassette lip and grip | PASS | 16/8 edges at Y=-157.5. Pull bottom spans X=+/-41.2 and Z=49.1 to 58.9 at Y=-147.5. A continuous skin separates it from the bay. |
| J13 | C9 / C12 | front left fillet | PASS | 4/2 shared edges in the welded bay, Y=-141 to -29 and Z=81.5 to 148.5. Corner and section checks show no open edge or overlap. |
| J14 | C9 / C13 | front lintel and sides | PASS | 15/9 shared edges in the welded bay, Y=-141 to -29 and Z=81.5 to 148.5. Corner and section checks show no open edge or overlap. |
| J15 | C9 / C15 | front floor edge | PASS | 1 shared edges in the welded bay, Y=-141 to -29 and Z=81.5 to 148.5. Corner and section checks show no open edge or overlap. |
| J16 | C12 / C13 | left vertical tangent | PASS | 1 shared edges in the welded bay, Y=-141 to -29 and Z=81.5 to 148.5. Corner and section checks show no open edge or overlap. |
| J17 | C12 / C14 | rear left fillet | PASS | 4/2 shared edges in the welded bay, Y=-141 to -29 and Z=81.5 to 148.5. Corner and section checks show no open edge or overlap. |
| J18 | C12 / C15 | left floor tangent | PASS | 1 shared edges in the welded bay, Y=-141 to -29 and Z=81.5 to 148.5. Corner and section checks show no open edge or overlap. |
| J19 | C13 / C14 | rear lintel and sides | PASS | 15/9 shared edges in the welded bay, Y=-141 to -29 and Z=81.5 to 148.5. Corner and section checks show no open edge or overlap. |
| J20 | C13 / C15 | right floor tangent | PASS | 1 shared edges in the welded bay, Y=-141 to -29 and Z=81.5 to 148.5. Corner and section checks show no open edge or overlap. |
| J21 | C14 / C15 | rear floor edge | PASS | 1 shared edges in the welded bay, Y=-141 to -29 and Z=81.5 to 148.5. Corner and section checks show no open edge or overlap. |
| J22 | C14 wall / delivery slit | Inset paper exit | PASS | The 17-deep recess ends at Y=-12 with a 267.48 x 6.4 back. Both guides stop below it. |
| J23 | C15 floor / guide X=-78 | Rising paper guide | PASS | Root spans 14.2 x 84 along Y=-127 to -43. Top rises from Z=86.690 at Y=-123.1 to 91.825 at Y=-58.1, below the delivery slit. |
| J24 | C15 floor / guide X=78 | Rising paper guide | PASS | Root spans 14.2 x 84 along Y=-127 to -43. Top rises from Z=86.690 at Y=-123.1 to 91.825 at Y=-58.1, below the delivery slit. |
| J25 | C8 rear panel / vent returns | Eighteen recessed vents | PASS | Centre rays on an 8.5 pitch reach Y=155.4 in every vent and Y=160 on all 17 bridges. The dark grooves stay distinct on both meshes. |
| J26 | C16 / C17 | Integrated ground pad | PASS | Root at (-163,-103,5) shares 10/6 edges with underside. Continuous dark skirt to Z=0 with no shell-coloured wedges. |
| J27 | C16 / C18 | Integrated ground pad | PASS | Root at (163,-103,5) shares 10/6 edges with underside. Continuous dark skirt to Z=0 with no shell-coloured wedges. |
| J28 | C16 / C19 | Integrated ground pad | PASS | Root at (163,119,5) shares 10/6 edges with underside. Continuous dark skirt to Z=0 with no shell-coloured wedges. |
| J29 | C16 / C20 | Integrated ground pad | PASS | Root at (-163,119,5) shares 10/6 edges with underside. Continuous dark skirt to Z=0 with no shell-coloured wedges. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

独立した島に4脚と2個のボタン座を配置。さらに青いボタンの側面を展開し直し、実出力の縞模様を解消。両LODでボタン下周の色と4脚のゴムを再検査。
