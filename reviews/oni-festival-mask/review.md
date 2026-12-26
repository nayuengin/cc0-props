# Independent Adversarial 3D Review — `oni-festival-mask`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T15:19:29+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A red Japanese oni mask. Two ridged yellow horns, curled dark hair and heavy brows, two open eyes, visible nostrils, teeth and two ivory upturned fangs, and small cord holes near the temples.
- **Summary**: The mask reads clearly and all four apertures pass through. Under the +X fang and around the +X horn a row of bright teeth in the paint crosses onto the dark face. Both LODs and the embedded albedo reproduce this edge defect.

### Structural Review

- **fastening**: The front relief and tan return form one closed shell. Both ten-sided horn roots and both eight-sided fang roots share the entire circumference with the face. Ends are capped. Eyes and cord holes have front and rear loops joined by walls.
- **load_path**: Loads from the horn and tusk tips flow through the root loops into the mask shell. A wearer, hand or external tie at the two temple holes must support it. The cord itself is absent. Apertures admit projected circles over 4 mm in diameter.
- **stability**: Chin at Z0 is a single point Y38.959 / 39.035. Uniform volume centroid projects to Y7.742 / 8.045. C0 has a line X +/-8 at Y39, Z0. Neither is a freestanding pose. A mask has no pedestal and both visual and proxy need external support.
- **material_grain_direction**: Fine substrate texture follows the colored shell. Curl lines turn with the hair and ridges wrap the horns. Brow, teeth and nostril paint are surface motifs. The back has a matte tan finish. The isolated +X edge speckles differ from the broad designed color boundaries.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P0 | Inner surface, 630 / 402 triangles | PASS |
| P1 | Face, hair, brow and mouth painting, 602 / 374 triangles | FAIL F01 |
| P2 | -X eye reveal, 72 / 24 triangles | PASS |
| P3 | -X tie hole, 48 / 16 triangles | PASS |
| P4 | -X horn, 100 / 60 triangles | PASS |
| P5 | -X horn tip, 10 / 10 triangles | PASS |
| P6 | -X tusk, 64 / 48 triangles | PASS |
| P7 | -X tusk tip, 8 / 8 triangles | PASS |
| P8 | +X eye reveal, 72 / 24 triangles | PASS |
| P9 | +X tie hole, 48 / 16 triangles | PASS |
| P10 | +X horn, 100 / 60 triangles | FAIL F01 |
| P11 | +X horn tip, 10 / 10 triangles | PASS |
| P12 | +X tusk, 64 / 48 triangles | FAIL F01 |
| P13 | +X tusk tip, 8 / 8 triangles | PASS |
| P14 | Outer return and chin, 160 / 112 triangles | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | P0 to P2 | Inner surface to -X eye reveal | PASS | Shared edges 12 / 12, length 102.20 / 102.20 mm. Height 98.00 to 119.00 mm. |
| J02 | P0 to P3 | Inner surface to -X tie hole | PASS | Shared edges 8 / 8, length 29.83 / 29.83 mm. Height 95.10 to 102.90 mm. |
| J03 | P0 to P8 | Inner surface to +X eye reveal | PASS | Shared edges 12 / 12, length 102.20 / 102.20 mm. Height 98.00 to 119.00 mm. |
| J04 | P0 to P9 | Inner surface to +X tie hole | PASS | Shared edges 8 / 8, length 29.83 / 29.83 mm. Height 95.10 to 102.90 mm. |
| J05 | P0 to P14 | Inner surface to Outer return and chin | PASS | Shared edges 40 / 28, length 621.87 / 621.09 mm. Height 1.96 to 204.04 mm. |
| J06 | P1 to P2 | Face, hair, brow and mouth painting to -X eye reveal | PASS | Shared edges 12 / 12, length 102.20 / 102.20 mm. Height 98.00 to 119.00 mm. |
| J07 | P1 to P3 | Face, hair, brow and mouth painting to -X tie hole | PASS | Shared edges 8 / 8, length 31.11 / 31.11 mm. Height 95.10 to 102.90 mm. |
| J08 | P1 to P4 | Face, hair, brow and mouth painting to -X horn | PASS | Shared edges 10 / 10, length 103.15 / 103.15 mm. Height 165.78 to 188.22 mm. |
| J09 | P1 to P6 | Face, hair, brow and mouth painting to -X tusk | PASS | Shared edges 8 / 8, length 57.62 / 57.62 mm. Height 29.40 to 44.60 mm. |
| J10 | P1 to P8 | Face, hair, brow and mouth painting to +X eye reveal | PASS | Shared edges 12 / 12, length 102.20 / 102.20 mm. Height 98.00 to 119.00 mm. |
| J11 | P1 to P9 | Face, hair, brow and mouth painting to +X tie hole | PASS | Shared edges 8 / 8, length 31.11 / 31.11 mm. Height 95.10 to 102.90 mm. |
| J12 | P1 to P10 | Face, hair, brow and mouth painting to +X horn | FAIL F01 | Shared edges 10 / 10, length 103.15 / 103.15 mm. Height 165.78 to 188.22 mm. |
| J13 | P1 to P12 | Face, hair, brow and mouth painting to +X tusk | FAIL F01 | Shared edges 8 / 8, length 57.62 / 57.62 mm. Height 29.40 to 44.60 mm. |
| J14 | P1 to P14 | Face, hair, brow and mouth painting to Outer return and chin | PASS | Shared edges 40 / 28, length 621.87 / 621.09 mm. Height 1.96 to 204.04 mm. |
| J15 | P4 to P5 | -X horn to -X horn tip | PASS | Shared edges 10 / 10, length 16.56 / 16.56 mm. Height 223.17 to 223.93 mm. |
| J16 | P6 to P7 | -X tusk to -X tusk tip | PASS | Shared edges 8 / 8, length 13.16 / 13.16 mm. Height 61.19 to 62.21 mm. |
| J17 | P10 to P11 | +X horn to +X horn tip | PASS | Shared edges 10 / 10, length 16.56 / 16.56 mm. Height 223.17 to 223.93 mm. |
| J18 | P12 to P13 | +X tusk to +X tusk tip | PASS | Shared edges 8 / 8, length 13.16 / 13.16 mm. Height 61.19 to 62.21 mm. |
| J19 | P14 to C0 | Lowest contact | PASS | Point and line coincide in height. The mask requires support in this orientation. |
| J20 | P3 and P9 to outside support | Allow an external tie | PASS | Two clear openings at X +/-79.92 and Z98.94. No loose cord ends on the visual. |
| J21 | C0 to C1 | Compound convex coverage | PASS | The overlapping convex solids connect the simplified cheek and horn volumes to the center. |
| J22 | C0 to C3 | Compound convex coverage | PASS | The overlapping convex solids connect the simplified cheek and horn volumes to the center. |
| J23 | C1 to C2 | Compound convex coverage | PASS | The overlapping convex solids connect the simplified cheek and horn volumes to the center. |
| J24 | C3 to C4 | Compound convex coverage | PASS | The overlapping convex solids connect the simplified cheek and horn volumes to the center. |

### Findings

- **F01 [S2]** — `Albedo edge padding at P1 to P12 and P1 to P10, +X side only. Check close-up 04 and a low oblique unlit view.`
  - *Observed*: The mouth side of FBX triangle 975 / LOD1 593 at X37.801 Z30.558 samples RGB232/210/170 and returns to 66/15/8 just 0.4 mm inward. Across this 7.59 mm edge the red channel swings from 70 to 232, versus 63 to 66 on the matching -X edge. Hair beside the horn on triangle 933 / 569 at X57.983 Z185.998 reaches 242/173/55, versus a peak red of 69 on the mirrored hair. In albedo.png the nearest texels (448,908) and (515,392), top origin, are ivory and yellow respectively just outside the face chart by 0.046 and 0.012 pixels. The GLB has the same pixels.
  - *Impact*: Bilinear filtering produces a serrated row of ivory dots under one fang and gold flecks in the dark hair. These remain with lighting disabled. The opposite roots have clean edges.
  - *Fix*: Extend the dark mouth and hair into their own chart padding, and extend yellow and ivory independently from the matching horn and tusk islands. Recheck the whole perimeter of both pairs with bilinear filtering from below and from the side on all three exports.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T15:54:49+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A red Japanese oni face mask with two yellow horns, black curls and eyebrows, eye cutouts, holes near the temples and two curved ivory tusks.
- **Summary**: The paired eye cutouts, painted scowl, two horns and upturned tusks read as an oni mask from a distance and in grayscale. The concave back, rolled perimeter and slanted tie holes form a single solid in both levels. No visible separation, surface puncture, shading break or loss of the design in the reduced mesh. Assess as a mask requiring support when displayed upright.

### Structural Review

- **fastening**: All 18 chart boundaries are shared geometry. Each horn has a ten-edge seat and each tusk has an eight-edge seat. Isolating the face reveals openings exactly at those roots. The eyes and the tie holes have walls joining face to lining. No unsupported ornaments or overlapping bases.
- **load_path**: The two horn seats and both tusk bends transfer into the cheek and brow shell. Front to lining along Y is 7.70 at X=0 and Z=14,42,81,119,197. A quarter-mm grid over overlapping front and lining gives 6.916 to 8.421 full and 6.944 to 8.493 reduced. Rays along Y at X=+/-35 Z=108 and X=+/-80.1 Z=99 clear both eye and tie pairs. Tie bores move 2.8 inward toward the back. Each has a 7.8 high aperture surrounded by solid material.
- **stability**: Chin touches Z=0 at one point X=0 Y=38.959 or 39.035. Uniform-volume centres are (0,7.742,114.538) and (0,8.045,114.133). Neither mesh balances upright on the chin. An external restraint or mount is needed for display. There is no strap or stand in the model. Allow 41.676 behind the origin for the rear edge.
- **material_grain_direction**: The subtly mottled red face and natural tan backing read as a painted molded shell. Curls follow the brow, dark lines follow the teeth and horn bands wrap each taper. The eyes and rim transition from red to tan inside the reveal. The tusks retain ivory albedo even on their shaded inner curves. No directional wood grain or fixed specular glints.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0 | Tan lining | PASS |
| 1 | Painted red shell including curls, brows, nose, cheeks, mouth and teeth | PASS |
| 2 | Negative-X eye wall | PASS |
| 3 | Negative-X tie wall | PASS |
| 4 | Negative-X horn | PASS |
| 5 | Negative-X horn cap | PASS |
| 6 | Negative-X tusk | PASS |
| 7 | Negative-X tusk cap | PASS |
| 8 | Positive-X eye wall | PASS |
| 9 | Positive-X tie wall | PASS |
| 10 | Positive-X horn | PASS |
| 11 | Positive-X horn cap | PASS |
| 12 | Positive-X tusk | PASS |
| 13 | Positive-X tusk cap | PASS |
| 14 | Rounded perimeter | PASS |
| C | Five convex proxy shells including the narrow chin edge | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0 Tan lining to 14 Rounded perimeter | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 40/28 edges, length 621.87/621.09 mm. Full Z 1.96 to 204.04 mm. |
| J02 | 1 Painted red shell including curls, brows, nose, cheeks, mouth and teeth to 14 Rounded perimeter | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 40/28 edges, length 621.87/621.09 mm. Full Z 1.96 to 204.04 mm. |
| J03 | 0 Tan lining to 3 Negative-X tie wall | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 29.83/29.83 mm. Full Z 95.10 to 102.90 mm. |
| J04 | 1 Painted red shell including curls, brows, nose, cheeks, mouth and teeth to 3 Negative-X tie wall | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 31.11/31.11 mm. Full Z 95.10 to 102.90 mm. |
| J05 | 1 Painted red shell including curls, brows, nose, cheeks, mouth and teeth to 4 Negative-X horn | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 10/10 edges, length 103.15/103.15 mm. Full Z 165.78 to 188.22 mm. |
| J06 | 1 Painted red shell including curls, brows, nose, cheeks, mouth and teeth to 6 Negative-X tusk | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 57.62/57.62 mm. Full Z 29.40 to 44.60 mm. |
| J07 | 0 Tan lining to 2 Negative-X eye wall | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 12/12 edges, length 102.20/102.20 mm. Full Z 98.00 to 119.00 mm. |
| J08 | 1 Painted red shell including curls, brows, nose, cheeks, mouth and teeth to 2 Negative-X eye wall | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 12/12 edges, length 102.20/102.20 mm. Full Z 98.00 to 119.00 mm. |
| J09 | 4 Negative-X horn to 5 Negative-X horn cap | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 10/10 edges, length 16.56/16.56 mm. Full Z 223.17 to 223.93 mm. |
| J10 | 6 Negative-X tusk to 7 Negative-X tusk cap | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 13.16/13.16 mm. Full Z 61.19 to 62.21 mm. |
| J11 | 0 Tan lining to 9 Positive-X tie wall | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 29.83/29.83 mm. Full Z 95.10 to 102.90 mm. |
| J12 | 1 Painted red shell including curls, brows, nose, cheeks, mouth and teeth to 9 Positive-X tie wall | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 31.11/31.11 mm. Full Z 95.10 to 102.90 mm. |
| J13 | 1 Painted red shell including curls, brows, nose, cheeks, mouth and teeth to 10 Positive-X horn | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 10/10 edges, length 103.15/103.15 mm. Full Z 165.78 to 188.22 mm. |
| J14 | 1 Painted red shell including curls, brows, nose, cheeks, mouth and teeth to 12 Positive-X tusk | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 57.62/57.62 mm. Full Z 29.40 to 44.60 mm. |
| J15 | 0 Tan lining to 8 Positive-X eye wall | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 12/12 edges, length 102.20/102.20 mm. Full Z 98.00 to 119.00 mm. |
| J16 | 1 Painted red shell including curls, brows, nose, cheeks, mouth and teeth to 8 Positive-X eye wall | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 12/12 edges, length 102.20/102.20 mm. Full Z 98.00 to 119.00 mm. |
| J17 | 10 Positive-X horn to 11 Positive-X horn cap | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 10/10 edges, length 16.56/16.56 mm. Full Z 223.17 to 223.93 mm. |
| J18 | 12 Positive-X tusk to 13 Positive-X tusk cap | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 13.16/13.16 mm. Full Z 61.19 to 62.21 mm. |
| J19 | Proxy body, flanks and horns | Connect the coarse contact volumes | PASS | Each body to flank intersection accommodates a ball of radius 2.45 mm and each flank to horn intersection a radius of 1.59 mm. |
| J20 | Mask and collision chin to datum | Keep a common placement height | PASS | Both visible levels and the collision mesh reach Z=0. All require external support when upright. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

ベイクでUV島の外周に同じ島の色を延ばす方式に変更。向かって片側の牙・角の色が唇と髪に混じる問題を両LODで再測定した。顎が床に着く設計で、立てて飾る場合は紐や台で固定する。
