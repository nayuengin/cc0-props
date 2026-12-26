# Independent Adversarial 3D Review — `new-year-kite`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T13:16:58+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: An upright rectangular Japanese kite or display panel with a red sun above a snow-capped Mount Fuji, lashed to a projecting bamboo lattice.
- **Summary**: The projecting ends, edge bindings and rear X frame distinguish a Japanese kite from a flat print. The red disc, dark slope and white peak retain separate values in a ten-view size and lighting check. All 31 components have a load path in both exports. The three spar ends and matching collision boxes share a flat placement plane.

### Structural Review

- **fastening**: Each of twelve grid crossings has a closed wrap. Four corners have diagonal ends nested between the spars, and eight other crossings have short pegs bridging the depth offset. A thirteenth wrap retains the central lap. The sheet covers the returns of the three inner wraps.
- **load_path**: The sail bears on all three upright spars. Horizontal spars transfer load through eight pegs and the bound corners. Both diagonals reach the corners, cross at the central upright, and resist racking. Removing the sheet and individual wraps in magnified views exposed the underlying connections.
- **stability**: Full and reduced uniform-volume component sums put the centre at (0,-4.738,266.983) and (0,-4.655,266.972). Inside margins on the narrow three-tip support hull are 1.958 and 2.405. This is a thin static decorative kite. The collision file places the same three supports flat at Z0.
- **material_grain_direction**: Grain follows each upright, crosspiece and sloping brace. Pale fibres follow the bindings. The sail has subdued paper variation and a clear reverse. Magnified perimeter, front, back, greyscale and relit checks retain a clean print with no transfer onto the bamboo.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0 | Printed sail, reverse and perimeter | PASS |
| 1,2,3 | Three vertical spars with foot and crown ends | PASS |
| 4,5,6,7 | Four full-width cross spars | PASS |
| 8,9 | Opposite diagonal braces | PASS |
| 11,14,16,18,20,22,24,27 | Eight spacer pegs | PASS |
| 10,12,13,15,19,21,25,26,28,29 | Ten edge bindings | PASS |
| 17,23,30 | Three internal bindings | PASS |
| C0-C7 | Static collision envelope, three verticals and four bars | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0 to 1,2,3 | Sail backing | PASS | Sheet spans Y -8.45 to -7.17, thickness 1.28. The three fronts at -7.37 overlap the backing by 0.20, leaving 1.08 to the print. Lower sheet edges at Z12.5 or 12.81 clear the tips. |
| J02 | 1,2,3 to floor | Three point positions with flat end faces | PASS | X -190,0,190. Contact areas total 80.194 square mm with 27 ground vertices and hull 1569.53 full, 122.880 with 15 vertices and hull 1986.56 reduced. No lower cord or paper contact. |
| J03 | 1 and 3 to 4 and 7 via 8,9 | Four bound corners | PASS | 8 joins lower left to upper right, 9 joins lower right to upper left. Both meet the uprights and cross spars near the ends. The full bevel tapers free at the very tip and then seats to Y +/-2.37 against faces at +/-2.25. The reduced ends keep these seats. |
| J04 | 1,2,3 to 4,5,6,7 via pegs | Bridge the internal 4.5 gap | PASS | Pegs span Y -3.25 to 3.25, seating by 1 at each end. Bottom 11 and top 27 on the centre spar. Middle rows 14,16,18 at Z178 and 20,22,24 at Z345 link each upright. Both levels retain their pegs without breakthrough. |
| J05 | 10,12,13 and 26,28,29 to sheet and bars 4,7 | Top and bottom lashings | PASS | All six loop over the outer face, including over the three lower supports. Front band inner face -8.29 seats 0.16 into the paper and rear inner face 7.26 seats 0.11 into the rail. Lowest wrap at Z6.779. |
| J06 | 15,19,21,25 to side edges and bars 5,6 | Secure middle sides | PASS | All four turn around the sheet sides, straddle an upright and return over the crosspiece. Magnified views from both sides preserve the projecting tips and continuous closed bands. |
| J07 | 17,23 to 2 and 5,6 | Internal grid lashings | PASS | The inner returns are between Y -8.06 and -7.25, beneath 0.39 of front sheet, seating into the upright by 0.12. Rear bands return against the crosspieces at Y7.26. No front bleed or detached end. |
| J08 | 8,9 to 5,6 | Staggered crossing depths | PASS | At Z178.02 and 345.01, 9 reaches Y2.343 and 2.341 against the crosspieces at 2.25. The opposite brace 8 passes forward with gaps about 1.44 and 1.56 full, 1.45 and 1.57 reduced. That brace is fixed at its ends and centre. |
| J09 | 8,9 to 2 and 30 | Bound central lap | PASS | Section X0.1 Z267.8 gives upright rear Y -2.25, brace 8 from -2.33 to 0.045, brace 9 from -0.045 to 2.33 and rear binding from 2.21 to 5.23. The lap overlap is 0.09. The 3.42-wide band continues under the sheet, without appearing in the print. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
