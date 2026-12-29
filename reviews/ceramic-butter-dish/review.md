# Independent Adversarial 3D Review — `ceramic-butter-dish`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 2 — PASS

- **Reviewed At**: `2026-12-29T02:46:10Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: 8f8f83ba7c.png　バターを載せて覆う、受け皿付きの角形バターケースに見える。上のつまみを持って蓋を外す構造。細かい斑点のある乳白色の釉薬と紺の一本線、底の茶色い高台から陶器に見える。外形に明らかな破綻は見えない。蓋の下端が皿の縁に隠れ、内側の空洞と座りはこの角度では判断できない。
- **Summary**: The tray, hollow cover and integral grip retain support, clearance and the continuous blue band in both detail levels. The static exports pass the technical review within the small-prop budget.

### Structural Review

- **fastening**: PASS - Form tray with foot and lid with grip as two ceramic bodies. Fixed features are continuous material. Only the removable cover rests on matching surfaces. No sliding or folding hardware required.
- **load_path**: PASS - Grip to crown to skirt to tray to foot. Lid-off service and storage share the same upright tray orientation. A test block x=±52, y=±28, z=12..57 mm has zero unsupported area, >=7.47 mm lateral clearance to projected wall triangles and 20.5 mm overhead. A straight lift above 45 mm clears that block for sideways removal.
- **stability**: PASS - FBX axes +Y up, +Z front, +X coordinate, UnitScaleFactor 100 cm per unit. GLB metres. In (X,-Z,Y) inspection coordinates the bottom centre is (0,0,0) and dimensions are 0.172 by 0.124 by 0.098 m. Equal density solid volumes give centre heights 30.425 / 30.469 mm and support margins 50.25 mm. Full tray and lid centres lie on axis at 9.373 and 55.138 mm. The lid centre projects 45.30 mm inside its seat hull. A vertical point load anywhere on the test footprint remains >=21.25 mm inside the foot hull. The metrics height 34.66 mm matches the area-weighted centre 34.661 mm. Its reported 51 mm margin exceeds the actual sole margin by 0.75 mm. Neither difference changes stability.
- **material_grain_direction**: N/A - Ceramic bodies have no structural timber grain.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Tray and raised rim | PASS |
| P02 | Recessed underside and integral foot ring | PASS |
| P03 | Removable hollow cover and crown | PASS |
| P04 | Pinch grip | PASS |
| P05 | Glaze, dark blue band and contrasting foot | PASS |
| P06 | Full FBX, GLB and LOD1 geometry and shading | PASS |
| P07 | Opaque material and texture references | PASS |
| P08 | Compound collision envelope for closed prop | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | P04 grip <-> P03 crown | integral ceramic | PASS | Shared closed shell with no intervening caps. At z=85.1 the single solid section measures 778.03 mm² on both versions. On axis the material runs uninterrupted from 77.5 to 98 mm. cu_01 shows a blended root around (144,252). |
| J02 | P03 lower lip <-> P01 bed | removable gravity seat | PASS | cu_03 near (463,326) and section 05. At z=12 mm the lip has bounds ±69.30 by ±45.30 mm. All 40 full / 24 LOD1 coincident triangle pairs face opposite directions and form one concealed annulus of 1314.23 / 1297.25 mm². Uncovered area 0 mm², gap 0 throughout. No other triangle interference. Projecting the entire lid against all tray faces rising above the seat gives 1.985 / 2.000 mm minimum horizontal separation. For vertical travel h>0 the bed clearance is h and the rim is fully below the lip for h>12 mm. Reversal and stops retrace the same clear path. This is geometric separability within one mesh, not an animated object. |
| J03 | P01 tray <-> P02 foot | integral ceramic | PASS | 05 and 02 underside. Continuous single tray shell from the bed through the underside shoulder into the closed ring, no internal contact faces or separate glued base. |
| J04 | P02 foot <-> table | grounding | PASS | Actual floor z=0, independent of the photographic floor at -0.2 mm. Union of all coplanar sole triangles is one complete ring with one hole in each version. Areas 2097.80 / 2069.78 mm², total inner plus outer boundary lengths 905.38 / 902.28 mm. Zero gap on the ring, no vertex below the plane. |
| J05 | P08 collision base <-> table | grounding | PASS | Bottom z=0, projected contact patch 14540.78 mm² and central support margin 50.25 mm. The compound approximates the outline rather than the recessed underside. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
