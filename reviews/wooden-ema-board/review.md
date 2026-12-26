# Independent Adversarial 3D Review — `wooden-ema-board`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T12:07:49+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A house-shaped wooden ema prayer plaque with a hanging hole, a flowering plum branch and a rising sun.
- **Summary**: The gabled outline, central eye and plum-and-sun print identify an ema even in reduced and grayscale views. The flat reverse remains clear. Checked the entire edge, eye, contact strip, print and all five corners under oblique light and magnification in both meshes.

### Structural Review

- **fastening**: One continuous board with a drilled and eased hole. The print follows the front surface and needs no separate fasteners. No hardware or cord is modeled.
- **load_path**: The unbroken bridge above the eye can take a cord. A vertical section at X0, Y0 gives solid Z0..78, clear Z78..88 and solid Z88..96. The lower edge also provides flat support.
- **stability**: Narrow upright footprint as expected for a hanging plaque. The volume centroid projects to the middle of the 136.2 by 6.6 contact strip at Z0 in both meshes, leaving 3.3 mm to the nearer edge. Collider matches the strip exactly.
- **material_grain_direction**: Light horizontal grain crosses both broad faces with a change of cut at the sloped roof. Plum blossoms and branches, buds and the outlined sun read as ink on wood. Grain and unprinted space remain visible on the reverse.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Body, blank reverse and tapered side edges | PASS |
| 0b | Gable, peak, shoulders and edge bevels | PASS |
| 0c | Through eye and both eased entries | PASS |
| 0d | Plum branch, three flowers, buds and sun print | PASS |
| 0e | Flat underside and bottom corners | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0a to 0b | Carry the gable over both shoulders | PASS | Continuous rounded outer edge between faces Y -4.5 and +4.5. The straight side bands reach Y +/-3.3 before turning through 1.2 mm bevels. No cracks or folded shading at either shoulder or peak. |
| J02 | 0b to 0c | Provide a complete hanging bridge | PASS | Hole centered X0 Z83. Mid-bore radius 5, easing to 5.78 on either face. 32 and 20 radial segments. Through rays clear the center and X4.85 in both. X5.1 hits either return. Centerline wood remaining above is 8 mm. |
| J03 | 0a to 0d | Keep the motif attached to the front | PASS | One painted surface. The left branch meets the bevel at Z about 7. Its boundary softens into the side across less than a texel. In a 0.025 mm vertical scan from Z4 to 14 the minimum green channel rises from 114 at Y -3.3 to at least 181 by Y -3.2. No separate side stripe or rear ghost. Sun and flower samples agree between levels. |
| J04 | 0a to 0e | Terminate both sides in one bearing edge | PASS | The two lower rounds meet the bearing strip at X +/-68.1 in both levels. No hanging corner, internal edge or gap in the underside. |
| J05 | 0e to ground | Seat the board | PASS | Two coplanar bearing triangles. All four contact vertices at zero in both visual files, the lower LOD and the convex proxy. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
