# Independent Adversarial 3D Review — `sardine-platter`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T16:33:29+09:00`
- **Severity**: `S0=0`, `S1=1`, `S2=2`, `S3=0`
- **Blind Identification**: Two whole grilled fish side by side, heads to the left and forked tails to the right on a long shallow grey ceramic serving plate. A cut green citrus wedge rests on a serrated leaf beside the tails.
- **Summary**: The two grilled fish and garnish are identifiable at table distance. All nine solids have credible support. Reject for fixed catchlights in both pupils, a break in the citrus layers on the second cut and exposed circular end caps across both mouths.

### Structural Review

- **fastening**: The saucer rises from an integral rectangular foot through the sloping wall to a rolled lip and a flat well. Whole fish are browned before plating. Each dorsal fin and forked tail enters its own body. A folded leaf lies directly on the dish and carries a freshly cut citrus quarter. No mechanical fastening or movement is implied.
- **load_path**: Sectioning each resting solid at the surface below it gives connected projected support regions for both fish, leaf and wedge. The shallow overlaps at the seats are internal. Fin roots remain inside the adjacent body for a finite distance, with no floating lobe. Loads pass from the well through the closed stoneware base to the full foot ring.
- **stability**: Combined signed-volume centroid projections (-10.340,-0.094) and (-10.157,-0.089) fall inside the foot polygon with 35.906 and 35.911 clearance to its convex boundary. Each individual food group also projects inside its own seat. This is a static check using uniform volume weights.
- **material_grain_direction**: Speckles vary across the grey glaze with a buff dry foot and lip. No wood grain is implied. Dark skin runs down the dorsal side, with paler belly, browned scale marks, gill lines and fan-like fin streaks. The two skins vary locally. Leaf veins branch to the toothed edge from a continuous stem. The vertical cut of the citrus fails to carry the outer layers. Both glints and both blunt snout caps persist under changed light.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Integral buff foot and recessed underside | PASS |
| 0b | Glazed well, walls, corners and turned rim | PASS |
| 1a,4a | Pupils of both fish | FAIL F01 |
| 1b,4b | Two snouts and mouth terminations | FAIL F03 |
| 1c,4c | Grilled flanks, gill markings and tail stalks | PASS |
| 2 | Front fish, forked caudal fin | PASS |
| 3 | Front fish, dorsal fin | PASS |
| 5 | Rear fish, forked caudal fin | PASS |
| 6 | Rear fish, dorsal fin | PASS |
| 7 | Shiso blade, stem, serrations and veins | PASS |
| 8a | Citrus shell, seated base and horizontal cut | PASS |
| 8b | Longitudinal citrus cut | FAIL F02 |
| C0-C3 | Plate, two fish and citrus collision hulls | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0a / table | Keep the entire foot level | PASS | Projected union of all downward triangles at Z0 is one ring of 2851.999/2847.195 square mm, 5 wide on the straight runs. Recess Z6.1. No point below ground. |
| J02 | 0a / 0b | Carry both portions continuously | PASS | The underside rises to the well floor at Z17.4, giving 11.3 central thickness. At X137.32 and 141.33, Y6.3, vertical ceramic sections measure 5.57 and 3.37. Closed corner loops step up to Z27 on both meshes. |
| J03 | 0b / 1 | Seat the front fish | PASS | Z17.28 minimum. Clipping to Z17.4 gives 1003.948/1279.595 square mm of contact projection from X -89.179 to -14.050. Centroid including fins inside with 6.976/8.808 to hull edge. |
| J04 | 0b / 4 | Seat the rear fish | PASS | Same 0.12 maximum settle and 1003.948/1279.595 square mm over X -85.579 to -10.450. Group centroid margin 6.145/8.022. |
| J05 | 1 / 2 | Anchor both front tail lobes | PASS | Root spans X37.2..42.2. At (39.30,-20.73), fin Z22.977..25.707 lies inside body 21.480..26.874 and 21.532..26.810. Tapers from 2.86 to 1.372 at long tip. |
| J06 | 4 / 5 | Anchor rear fork | PASS | Root spans X40.8..45.8. At (43.15,21.55), fin Z22.990..25.704 lies inside body 21.461..26.792 and 21.510..26.730. The two fork notches and tips remain distinct. |
| J07 | 1 / 3 | Seat front dorsal edge | PASS | At X -43.11 Z27.85 the fin spans Y -5.070..0.476 and is embedded to Y -2.335/-2.363. Fin tip Y0.689 stays clear of rear body minimum Y2.261. |
| J08 | 4 / 6 | Seat rear dorsal edge | PASS | Same section gives Y34.670..39.771 and exit Y37.431/37.406. Both fins have closed tips of thickness at least 1.294. |
| J09 | 0b / 7 | Rest the leaf below the citrus | PASS | Z17.296..18.886 in central seat. Area under Z17.4 measures 1253.584/1235.645 square mm, combined centroid margin 14.600/14.434. Both ends curl up from this seat, leaf Z thickness 1.590. Left edge X69.374 clears farthest tail X64.8. |
| J10 | 7 / 8 | Support fruit over leaf | PASS | Z18.78..34.30. At (96,-11) the base enters the upper leaf by 0.106 and remains 1.38 above the plate. Support section 193.516/192.548 square mm. Fruit centroid lies inside with a margin of 3.011/3.020. |
| J11 | 8a / 8b | Keep the fruit layers continuous at both ends of the cut | FAIL F02 | The two cut planes share an edge, but the rind and pith stop at the horizontal face. |
| J12 | 1b,4b / 1c,4c | Close each mouth without cutting off surface markings | FAIL F03 | The 16/12 edge loops close topologically, but show a mismatched disk at each snout. |
| J13 | C0 / table and C1-C3 | Preserve ground height and approximate the plated contents | PASS | All four convex shells have paired edges. The three upper shells overlap the plate hull above ground, with no lower protrusion or separate hovering proxy. |

### Findings

- **F01 [S1]** — `1 and 4, upper-left of each pupil. 04 macro 2 and exported base color.`
  - *Observed*: Exactly 51 and 49 bright texels in the two pupils (RGB above 245,239,210 and roughness <=68). At XY (-109.920,-13.711) and (-106.304,28.733) the full meshes give RGB 254,244,222 vs 101,70,42 only 2.2 along +X. Roughness is 64 in both spots. LOD1 reproduces both dots at Y -13.513 and 28.915. Each white disk stays fixed to the same part of the pupil in unlit and reverse-light views.
  - *Impact*: The eyes display a permanent specular reflection even under backlighting, repeated on both servings.
  - *Fix*: Remove the two white dots from base color, keeping the pupil and iris. Use roughness and the normal response for any glint. Check with opposing lights in both exported levels.
- **F02 [S2]** — `8, rear vertical cut of the citrus, facing (-0.315,0.949,0).`
  - *Observed*: The 564.47 square mm upright cut has a pale central stripe but yellow flesh extends directly to both outer edges. In both levels, measuring from (96,-4) along the cut at radius +/-19.25, 0.12 in from the top edge gives pith RGB 254,250,207 and 253,250,206. Only 0.12 down on the vertical cut the corresponding samples are 241,226,83 and 214,200,73. At radius +/-21 the green rind likewise changes directly to yellow.
  - *Impact*: At rear three-quarter angles both concentric outer layers end abruptly at the top, leaving a flat yellow panel where the second knife cut should expose the same peel and white pith.
  - *Fix*: Continue both layers around the curved perimeter of the vertical section and align them with the top cut at both corners. Check the exposed side from the rear and above.
- **F03 [S2]** — `1 and 4, snout ends at X -126.3 and -122.7.`
  - *Observed*: The mouth line and dark dorsal color terminate against a flat round tan plug at each nose. All 14/10 cap triangle centers per fish are visible from (-1,0.17,0.245) with the plate in place. Each disk covers 6.659/6.525 square mm. At the rear fish seam near (-122.7,26.162,26.045) cap RGB 232,204,173 meets 63,44,36 on the flank. LOD1 near (-122.7,26.131,26.025) gives 232,203,170 against 66,48,40.
  - *Impact*: Seen over the left rim the fish look cut off at the mouth. The identical abrupt disks and pinched markings stand out on both heads.
  - *Fix*: Shape the tips into continuous lips or blend the caps into the heads, carrying the closed mouth line and skin colors through the end without the exposed disk. Check both snouts just above the rim.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T16:55:16+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: Two grilled whole fish served side by side on a long grey ceramic plate. A green citrus wedge rests on a saw-edged leaf at the right end.
- **Summary**: Both exported levels retain two fish, their forked tails and raised fins, a serrated leaf and a citrus wedge on a footed dish. The pupils respond to the light without painted white dots, the mouth lines run over the pointed snouts and both edges of the vertical cut carry peel and pith. No S0, S1 or S2 defect found.

### Structural Review

- **fastening**: One continuous ceramic shell incorporates the foot, well and lip. Each tail and dorsal fin has a buried root. Gravity seats both fish and the leaf in the well, with the citrus resting on the leaf. The eight intersecting component pairs are confined to those seats and roots.
- **load_path**: The fish and garnish bear separately on the ceramic floor. The citrus bears on the broad part of the leaf, clear of the serrations. Sections through X 95, Y -10.35 cross the recessed underside, leaf base, well, citrus base, leaf top and upper cut at Z 6.10, 17.296, 17.40, 18.78, 18.886 and 34.30 respectively. The annular foot transfers the load to Z 0.
- **stability**: Uniform-volume centroid estimates are (-10.341,-0.094,16.689) and (-10.158,-0.088,16.605) at full and reduced detail, with projected margins of 35.906 and 35.912 inside the foot hull. Each fish including fins, the loaded leaf and the wedge also project inside their own support hulls.
- **material_grain_direction**: Grill streaks cross the length of the fish against a dark back and pale belly. Fin rays follow the fins. Veins branch from the leaf midrib. The wedge partitions radiate to the pith. Glaze pools at the dish edge and the foot has a matte granular finish. The patterns follow their surfaces in both levels.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Ceramic well and turned rim | PASS |
| 0b | Integral ring foot and underside recess | PASS |
| 1a | Near fish body, skin and gill | PASS |
| 1b | Near pupil, iris and projecting mouth | PASS |
| 2 | Near forked tail | PASS |
| 3 | Near dorsal fin | PASS |
| 4a | Far fish body, skin and gill | PASS |
| 4b | Far pupil, iris and projecting mouth | PASS |
| 5 | Far forked tail | PASS |
| 6 | Far dorsal fin | PASS |
| 7 | Leaf, stem and serrations | PASS |
| 8a | Citrus peel and pith | PASS |
| 8b | Vertical and radial cut faces | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0b to ground | Planar ring seat | PASS | Contact at Z 0 spans X +/-113 and Y +/-36 outside and X +/-108 and Y +/-31 inside. Measured footprint 2851.999 and 2847.195 mm2, without a lower protrusion. |
| J02 | 0b to 0a | Foot rises into well | PASS | Underside recess Z 6.1 and well Z 17.4 leave 11.3 of solid ceramic. The foot and floor share continuous geometry. |
| J03 | 0a well to lip | Continuous thick return | PASS | Vertical sections at Y 41.7, 45.5, 49.2 and 52.5 span 9.2545, 8.1077, 7.7719 and 2.7583. The last spans Z 23.775 to 26.533 below the Z 27 lip. |
| J04 | 0a to 1a | Seat near fish | PASS | Belly Z 17.28 enters the well by 0.12 over X -89.179 to -14.050. Projected clipped area 1003.95 and 1279.59 mm2. Loaded centroid margins 6.976 and 8.809. |
| J05 | 1a to 1b | Continuous head surface | PASS | Pigment and iris meet skin without a separate floating disk. The mouth line reaches the apex at X -127.24 in both levels. |
| J06 | 1a to 2 | Buried tail root | PASS | Intersection X 37.243 to 42.2 at full and 37.321 to 42.2 reduced. Tail thickness 1.372 to 2.860, with at least 5.47 clearance over the well beyond the root. |
| J07 | 1a to 3 | Set dorsal root | PASS | Intersection X -56.84 to -29.18 and -57.126 to -29.033. Thickness 1.294 to 1.8592. The fin ends at Y 0.689 before the far fish starts at 2.2605. |
| J08 | 0a to 4a | Seat far fish | PASS | Belly Z 17.28 enters the well by 0.12 over X -85.579 to -10.45. Projected clipped area 1003.95 and 1279.59 mm2. Loaded centroid margins 6.145 and 8.022. |
| J09 | 4a to 4b | Continuous head surface | PASS | The gold iris meets the mottled cheek. The dark mouth wraps the apex at X -123.64 with no flat colour cap in either level. |
| J10 | 4a to 5 | Buried tail root | PASS | Intersection X 40.844 to 45.8 and 40.921 to 45.8. Tail thickness 1.372 to 2.860. Tail ends at X 64.8 before leaf begins at 69.3744. |
| J11 | 4a to 6 | Set dorsal root | PASS | Intersection X -53.248 to -25.710 and -53.54 to -25.56. Thickness 1.294 to 1.8592. No exposed inner stub or contact with the other fish. |
| J12 | 0a to 7 | Broad leaf seat | PASS | Leaf base Z 17.296 enters the well by 0.104. Paired leaf surfaces are 1.590 apart with raised tips to 22.541. Projected clipped area 1253.584 and 1235.644 mm2. Loaded margins 14.60 and 14.43. |
| J13 | 7 to 8 | Wedge compresses leaf surface | PASS | Base Z 18.78 meets the Z 18.886 leaf with 0.106 overlap at X 85.430 to 107.106. Contact areas 193.516 and 192.548 mm2. Centroid margins 3.011 and 3.020. No penetration through the leaf. |
| J14 | 8a to 8b | Peel surrounds both cut faces | PASS | Green outer rind, white pith and flesh follow both vertical edges into the radial top. The bottom bevel shows the same order on both levels. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

瞳に描かれた白い点を除いて光沢を法線と粗さで表した。すだちの皮と白い層を両断面に通し、鰯の鼻先を丸めて口線をつないだ。
