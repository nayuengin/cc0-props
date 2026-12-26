# Independent Adversarial 3D Review — `ehomaki-roll`

- **Final Verdict**: **PASS** (Round 3)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T11:14:06+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A whole, upright, thick maki sushi roll. I see a dark nori wrapper enclosing rice, yellow omelet and several green, brown and red fillings at the cut end.
- **Summary**: The dark sheet, narrow folded edge and two rice-filled cut ends identify an upright sushi roll. Registering both ends by world X and Y confirms the seven fillings in the same order, with small differences in their cut shapes. The stepped rear seam and contact ring survive reduction. Neither the ten grayscale views nor the magnified cap and lap views reveal stray bright patches, gaps or a detached skin.

### Structural Review

- **fastening**: A single closed solid represents compressed rice and filling restrained by a continuous nori sheet. The rear lip has relief in the mesh. The grains and fillings share the cap surface with local color, normal and roughness detail. Each cut end has a continuous dark edge. No loose sliver or unsupported ingredient geometry.
- **load_path**: The full-height body transfers load through the rice end to an annular contact, with a slightly recessed center. A section at X=0.13, Y=0 runs from Z=0.31209 to 99.95575 in the full mesh and 0.31136 to 99.95905 in LOD1. At the rear groove the cross section still spans over 54.
- **stability**: Ground rings of radius 20.4 and 23.6 at Z=0. The 94 / 54 floor triangles contact 440.86491 / 437.41281 square mm. Support hulls span 1743.92136 / 1730.26614 square mm. Volume centroids (0.00204,-0.00866,49.96168) and (0.00903,-0.01621,49.97317) have 23.53097 and 23.37967 margins. The coarse collision base also surrounds the axis.
- **material_grain_direction**: The nori has fine irregular wrinkles and olive flecks with a narrow vertical overlap on the back. The exposed rice reads as short pale grains. The two brown fillings have different internal striping, and red, light green, dark green and two yellow regions remain distinct on both ends under changing light.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Nori side, lower and upper returns and rear overlap | PASS |
| 0b | Rice at both cut faces and the recessed bottom with contact annulus | PASS |
| 0c | Seven textured filling regions on the same solid | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0a / rear lap | Overlapped wrap | PASS | At Z=50 the lip at X=0 reaches Y=27.50 and the recess at X=-0.32207 reaches Y=26.83807 in both meshes. This step is continuous from bottom to top. The narrow dark line coincides with the junction. |
| J02 | 0a / 0b upper rim | Turned edge on cut rice | PASS | At (-1,-26.7) the top has nori RGB 31/38/22 at Z=99.12633 full and 99.08445 reduced. At (2,23.5) both have cream rice 225/212/192. No side bleed. |
| J03 | 0a / 0b lower rim | Lower folded edge | PASS | At the same outer coordinate the lower surface reads nori at Z=0.88583 / 0.91724. The rice inward at (2,23.5) reaches Z=0.00983 / 0.04086. |
| J04 | 0c speckled yellow / 0b | Corresponding filling within rice | PASS | Both levels have lower and upper cut RGB 249/215/78 and 242/187/60 at world XY (-7,11). The ingredient stays within the rice ring. |
| J05 | 0c leafy green / 0b | Corresponding filling within rice | PASS | Both levels have lower and upper cut RGB 87/133/35 and 78/120/31 at world XY (7,12). The ingredient stays within the rice ring. |
| J06 | 0c cross-striped brown / 0b | Corresponding filling within rice | PASS | Both levels have lower and upper cut RGB 131/84/47 and 111/67/36 at world XY (-12,0.5). The ingredient stays within the rice ring. |
| J07 | 0c long brown strip / 0b | Corresponding filling within rice | PASS | Both levels have lower and upper cut RGB 155/105/62 and 154/104/61 at world XY (1,-2). The ingredient stays within the rice ring. |
| J08 | 0c red and white / 0b | Corresponding filling within rice | PASS | Both levels have lower and upper cut RGB 250/199/181 and 250/157/139 at world XY (13,2). The ingredient stays within the rice ring. |
| J09 | 0c pale green / 0b | Corresponding filling within rice | PASS | Both levels have lower and upper cut RGB 212/230/155 and 214/233/154 at world XY (-10,-10). The ingredient stays within the rice ring. |
| J10 | 0c lower yellow / 0b | Corresponding filling within rice | PASS | Both levels have lower and upper cut RGB 250/203/30 and 245/197/28 at world XY (2,-13). The ingredient stays within the rice ring. |
| J11 | 0b / floor and proxy | Annular footing | PASS | Both display levels and the octagonal collision base touch Z=0. The center remains over the support polygon in all three cases. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T11:49:09+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A whole upright maki sushi roll, likely ehomaki, with a dark seaweed wrapper and rice surrounding yellow, green and pink fillings.
- **Summary**: An upright whole sushi roll is clear in the blind view. The narrow lap in the dark wrapper, irregular cut edges and seven colored fillings survive reimport and reduction. In ten small views the cross section remains legible when exposed. A level side view naturally shows only the wrapper.

### Structural Review

- **fastening**: The ends and wrapped wall form one closed volume. A relief fold along the back changes depth by 0.662 at mid-height. No loose wrapper plane. The rice and seven fillings are details on the two cut faces, without extra overlapping geometry.
- **load_path**: The interior extends continuously between the cuts. Axial probes through all seven filling regions return only a lower and upper surface, separated by more than 99.5. The lower rice rim carries the core on a continuous flat annulus.
- **stability**: Centroid (0.002,-0.009,49.962) and LOD1 (0.009,-0.016,49.973) lie 23.53 and 23.38 inside their support hulls. Ground area 440.865 and 437.413 mm2 respectively. The slightly recessed center leaves the perimeter bearing on Z 0.
- **material_grain_direction**: Nori shows fine crinkles and scattered flecks, with a separate line at its physical fold. Short rice grains surround distinct striped, leafy and solid colored fillings. Both ends register in world coordinates. No bright rice patches on the vertical wrap or directional smear at its ends.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Seaweed wall and rear fold | PASS |
| 0b | Upper cut, rice and rolled lip | PASS |
| 0c | Lower cut, rice and bearing rim | PASS |
| 0d-0j | Seven filling regions on both end faces | PASS |
| C0 | Convex collision mesh | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0a / rear fold | Close the wrapper | PASS | At Z 50 the tips at Y 27.500 and 26.838 share a return. The dark line follows that recess to both lips, including on the reduced mesh. |
| J02 | 0a / 0b | Turn the wrapper over the top edge | PASS | At X 1.5, Y 26 and 26.5, the upper face samples change from rice RGB 249,244,231 to nori 32,38,23 on both levels. |
| J03 | 0a / 0c | Turn in the bottom edge | PASS | The same lower probes give 221,212,195 and 31,38,22. No broken edge under the fold or exposed interior. |
| J04 | 0b / 0c / 0d-0j | Align fillings through the length | PASS | Matched lower and upper samples and both levels at XY (-7,10) yellow, (7,11) leafy green, (13,1.2) pink and white, (2,-2.1) brown, (2,-12) gold, (-9,-10) pale green and (-12,1.3) dark brown. Separate striations remain inside those shapes. |
| J05 | 0c / floor | Support the roll | PASS | Radii 20.4 to 23.6 form the contact strip with 94 and 54 flat triangles. Lower center sample at (2,-2.1) clears the plane by 0.287 and 0.313. |
| J06 | C0 / 0c / floor | Preserve resting height | PASS | Flat eight-point base agrees with Z 0 and encloses the projected mass center. The upper height is also retained. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
