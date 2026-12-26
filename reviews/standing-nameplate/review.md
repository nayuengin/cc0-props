# Independent Adversarial 3D Review — `standing-nameplate`

- **Final Verdict**: **PASS** (Round 3)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T10:47:44+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A freestanding wooden desk nameplate. A blank cream plaque sits on a triangular wood block with a domed brass fastener at each end.
- **Summary**: The anonymous view reads as a desk nameplate. The ridge, blank face, brass rim and two fasteners remain distinct through reimport and reduction. No external breach, missing support or exposed material spill found.

### Structural Review

- **fastening**: Place the plate parallel to the front slope and drive the two pins normal to it at X -78 and +78. The pin heads overlap the face seat, both shanks pass through the plate and stop inside the wood.
- **load_path**: The plate bears against the full slope and the pins resist sliding and rotation. The solid block carries the load directly to a flat underside.
- **stability**: Four corners at X +/-104.44 and Y +/-35.55 define a 14851.37 square mm footprint at Z 0 in both exports. Equal-density shell centroids including embedded overlaps are (0,-0.57357,23.77584) and (0,-0.57318,23.77571), at least 34.976 mm inside that footprint.
- **material_grain_direction**: Longitudinal grain crosses front, crown, back and bottom and turns into transverse bands on the ends. The unlettered cream centre stays distinct from the bright rim and domes even in grey. Ten adjacent views repeat the stock grain without conspicuous identical stains or baked glare.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0 | Solid wooden wedge, flat base, both ends, crown and slopes | PASS |
| 1 | Rounded plaque with a blank face and rolled metal edge | PASS |
| 2 | Left pin from dome through shank to tip | PASS |
| 3 | Right pin from dome through shank to tip | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0 to tabletop | Support the full assembly | PASS | The 208.88 x 71.10 bottom is planar at zero. Lower edge rounds rise above the support rectangle. |
| J02 | 1 to 0 | Centre and seat the plate | PASS | 176 x 43 x 1.95 plate. The flat slope provides 16.44 mm lateral clearance and over 11.61 mm along the slope at both long edges. All four corners meet the slope with no daylight. |
| J03 | 2 to 1 | Clamp the face | PASS | At X -78 the 8 mm dome leaves 6 mm to the nearest plate end. Its shoulder reaches 7.30 mm diameter 0.14 mm below the face. The outer lip rounds away from the seat. The reduced head retains the same dimensions with 12 instead of 24 segments. |
| J04 | 2 to 0 | Anchor the pin | PASS | The 2.72 mm shank at X -78 tapers to 2.16 mm and ends 7.50 mm into the front slope. The ray through the pin axis crosses about 64.34 mm of wood. No exit through the back or underside. |
| J05 | 3 to 1 | Clamp the face | PASS | At X 78 the 8 mm dome leaves 6 mm to the nearest plate end. Its shoulder reaches 7.30 mm diameter 0.14 mm below the face. The outer lip rounds away from the seat. The reduced head retains the same dimensions with 12 instead of 24 segments. |
| J06 | 3 to 0 | Anchor the pin | PASS | The 2.72 mm shank at X 78 tapers to 2.16 mm and ends 7.50 mm into the front slope. The ray through the pin axis crosses about 64.34 mm of wood. No exit through the back or underside. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T11:10:15+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A freestanding wooden desk nameplate, with a broad wedge base and two brass fasteners holding a blank ivory plaque. I recognize this design from my previous inspection.
- **Summary**: The blank face, angled block and paired brass heads read as a desk nameplate. Both heads remain visibly seated and the plaque stays distinct in close-ups and a ten-view grayscale comparison. The current convex proxy sits on exactly the same four corners as the block.

### Structural Review

- **fastening**: Two pins at X = -78 and +78 pass through the plaque into the wood. Sections along (0,-2,1)/sqrt(5) place both tips at 25.67174, the plaque back at 32.72174, the wooden face at 33.17174, the plaque front at 34.67174 and both crowns at 37.27174. These hidden overlaps model static insertion. No exposed crossing or open seat.
- **load_path**: The 176 x 43 x 1.95 plaque bears on the wedge over the broad face. The two heads restrain the ends and their shanks transfer shear into the same solid block. The wedge tapers from its wide footprint to a narrow flat crest.
- **stability**: The display meshes and collision base all span X +/-104.44 and Y +/-35.55 at Z=0. The two bottom triangles total 14851.36780 square mm. Uniform shell-volume centroids (0,-0.57357,23.77584) and (0,-0.57318,23.77571) give support margins 34.97643 and 34.97682. No tilted contact or unsupported assembly.
- **material_grain_direction**: The dark wood bands run along the 210 mm length on the sloped faces and base. With the plaque hidden, the front still has wood through the mounting area. The lighter face, narrow brass return and domes keep distinct responses under changed light.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0 | Beveled wedge including foot, crest, slopes and end grain | PASS |
| 1 | Blank inset plaque, light field and brass return | PASS |
| 2 | Left brass head and shank | PASS |
| 3 | Right brass head and shank | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0 / floor and collision proxy | Flat static support | PASS | All ground vertices at Z=0 shared by the proxy and both levels. Support surrounds the projected centroid by more than 34.97. |
| J02 | 0 / 1 | Flush mounting bed | PASS | 0.45 of the 1.95 stock lies inside the wood, leaving a continuous 1.50 raised face with rounded margins. |
| J03 | 2 / 1 | Left head secures plate | PASS | 8 diameter crown stands 2.60 proud and spans the 2.72 shank. The nearest plaque edge clears the head by 6. Contact at both levels, no annular gap. |
| J04 | 2 / 0 | Left shank captured in wood | PASS | 7.50 of insertion along the slope normal. The ray offset by 0.137 along X from the shank axis meets the rear face at -31.18865, leaving over 56 of wood behind the tip. |
| J05 | 3 / 1 | Right head secures plate | PASS | 8 diameter crown stands 2.60 proud and spans the 2.72 shank. The nearest plaque edge clears the head by 6. Contact at both levels, no annular gap. |
| J06 | 3 / 0 | Right shank captured in wood | PASS | 7.50 of insertion along the slope normal. The ray offset by 0.137 along X from the shank axis meets the rear face at -31.18865, leaving over 56 of wood behind the tip. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T11:37:07+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: Freestanding desk name plaque. A wedge of wood with a blank cream label on its inclined face and one round brass stud near each end.
- **Summary**: A legible blank desk sign with a broad, stable wedge. The domes and recessed brass edge remain distinct at grazing angles. Repeated small views and desaturation preserve the panel and fasteners at both levels.

### Structural Review

- **fastening**: Two continuous domed pins anchor the plate through its broad seat. Cuts along the front normal (0,-2,1) normalized and views from behind the isolated plaque show shanks at both ends.
- **load_path**: Each pin enters solid wood. The plate also bears directly against the slope. The solid wedge takes both loads to its full-width flat base.
- **stability**: Four floor vertices at Z0 bound 14851.368 mm2 at both levels. Uniform-volume centroid projects 34.976 mm inside the nearest boundary on the full model and 34.977 on LOD1.
- **material_grain_direction**: The long grain runs across the sign along X, changes direction at the cut ends, and wraps the eased crown. Gold lips and heads contrast with the pale enamel across the front.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0 | Walnut-toned solid wedge, cut ends, crown and eased base | PASS |
| 1 | Enamel field, rounded gold perimeter and back seat | PASS |
| 2 | Left brass dome and integral shaft | PASS |
| 3 | Right brass dome and integral shaft | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0 / floor | Flat support | PASS | The full and reduced bottoms both have two flat floor triangles. The proxy repeats the entire footprint. |
| J02 | 1 / 0 | Inset plate bed | PASS | The 1.950 plate overlaps the slope by 0.450, leaving 1.500 exposed. Both long edges and the short rounded ends are seated. |
| J03 | 2 / 1 | Clamp left end | PASS | At X -76 the underside enters the face by 0.260 full and 0.257 reduced. The head rises 2.600 above the plaque at the shaft. |
| J04 | 3 / 1 | Clamp right end | PASS | At X +76 the shoulder enters the enamel by 0.260 full and 0.257 reduced. The crown stands 2.600 proud. |
| J05 | 2 / 0 | Left peg seat | PASS | At X -78 the 2.72 diameter shank enters 7.500 into the wedge and retains 56.48 of solid stock along the sample ray. |
| J06 | 3 / 0 | Right peg seat | PASS | At X +78 the buried tip is 7.500 below the slope and well inside both the end face and rear wall. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
