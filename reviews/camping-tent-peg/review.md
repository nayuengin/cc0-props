# Independent Adversarial 3D Review — `camping-tent-peg`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T14:25:03+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A metal tent peg lying on its side. It has a pointed spike and an orange head with a hooked arm, a cord hole and a rounded striking end.
- **Summary**: The bent keeper, open cord eye, striking pad and taper read as a tent peg even at small scale and without the orange finish. Both exports retain an open throat and a flat bearing surface. The head and hook form one closed skin. Magnification shows a more angular elbow on LOD1 but no visible split, material spill or loss of the functional opening at distance.

### Structural Review

- **fastening**: The return, root flare and eye join through common vertices. The coated head widens from the shaft ring at Y64 and narrows beneath the striking pad. The eye goes through both cheeks, with a real bore visible in section. No loose collar, hidden overlapping plate or unsupported hook end.
- **load_path**: The strike face is centered on X16.375 above the long shaft. Two solid rails around the eye connect it to the lower shoulder. The hook flares to a 16 by 12 seat at the outside of that web. The X section at Y81.873 Z8.037 leaves 4.425 / 4.415 of material between the bore and the free outer wall. Cord tension can bear on the curved return.
- **stability**: As laid down, the shaft flat, head, lower cheek and hook provide 606.10 / 597.02 square mm of coplanar contact. The 66 / 46 Z0 vertices span Y -84 to 109. Uniform-solid centroids (11.577,29.827,6.809) and (11.423,30.884,6.826) project 10.774 and 10.976 inside their support hulls. No penetration below zero.
- **material_grain_direction**: Fine axial texture follows the metal stem. Subtle stipple covers the orange hook and head. The irregular light line on the outside bend follows the rounded bevel under opposite lighting. The reduced elbow has a flatter central arc at high enlargement. Neither the normals nor the albedo show a tear.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Capped point, taper and shaft flat | PASS |
| 0b | Flared collar and lower shoulder | PASS |
| 0c | Eye cheeks, lips and bore | PASS |
| 0d | Neck, striking head and metal face | PASS |
| 0e | Side seat and hook bridge | PASS |
| 0f | Bent return, bearing flat and closed finger end | PASS |
| C0-C7 | Eight separate convex collision solids | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | point cap to taper | Close the striking axis at the ground end | PASS | The end ring at Y-109 measures 1.12 across, with 20 / 12 shared edges. It grows to 1.84 across by Y-108.2. |
| J02 | taper to shaft | Preserve a straight load path | PASS | The stem is 12 across from Y-84 to 61, with a flat from Z0 and no internal end face at the transition. |
| J03 | shaft to shoulder | Capture the metal stem | PASS | The common 12.22 ring at Y64 carries 20 / 12 shared edges. The coating widens to 19.7 by Y71 without a gap. |
| J04 | shoulder to eye cheeks | Seat the eye on both sides | PASS | The cheek panels at Z0 and 16 share all four 16 mm sides with the outer shell. No double faces beneath them. |
| J05 | lower cheek to bore | Round the lower opening | PASS | 28 / 16 edges at the lip and the same count at Z1.15. A section through the hole remains clear. |
| J06 | upper cheek to bore | Round the opposite opening | PASS | 28 / 16 edges at Z16 and Z14.85 meet the same 13.7 long barrel. A ray at X16.398 Y82.004 misses both meshes. |
| J07 | eye to striking pad | Carry impact through the two side walls | PASS | The neck contracts to 15.08 wide at Y96-97, then broadens under the metal rim. The closed strike face has a 17.36 by 16 perimeter extent at Y109. |
| J08 | eye to side seat | Join the hook without obstructing the hole | PASS | The entire 16 by 12 rectangular boundary is shared at X6.375. No separate cap closes the root. |
| J09 | seat to bridge | Spread the bridge into the side wall | PASS | At X5.575 the shared loop spans Y75.75 to 88.25, Z2.55 to 13.25, with 20 / 12 edges. |
| J10 | bridge to return | Keep the curved elbow solid | PASS | The outer and inner radii turn together. The finger measures 9.49 / 9.49 across at Y55.662 Z6.187 and leaves over 27 to the shaft. |
| J11 | return to end cap | Close the free end | PASS | The 5.20 by 8.04 end at Y48 shares 20 / 12 edges. Its bottom at 2.48 clears the plane while the nearby finger flat rests on it. |
| J12 | collision pieces to model and plane | Retain the bore, throat and stable rest | PASS | Face contacts join the tip, stem, shoulders, side rails and bent arm. The bore remains open through the 12 by 14 proxy aperture. No box drops below Z0. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
