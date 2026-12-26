# Independent Adversarial 3D Review — `setsubun-door-plaque`

- **Final Verdict**: **PASS** (Round 3)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 2 — REJECT

- **Reviewed At**: `2026-12-26T16:09:20+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A small wooden votive plaque or ema for Setsubun, with a pointed top, a red loop threaded through a hole and a printed sardine above spiny holly leaves and red berries.
- **Summary**: The sardine, spiny holly and red hanging loop identify the wooden seasonal plaque without a label. The two loops, binding, drilled board and flat base hold up under inspection. Both long edge faces show repeated crosswise grain inconsistent with the front and back of a single plank.

### Structural Review

- **fastening**: The lower cord passes through a real flared bore and bends up on both sides. Both ends finish inside the central red binding. Two separate upper tails are seated in it and form the hook loop. The top of the wood is clear of the binding.
- **load_path**: The 8 mm bridge above the centre of the bore bears on the lower cord. The binding transfers load into the upper arch, open for a hook. On a shelf the visible board instead bears over its full lower flat.
- **stability**: Visual centres under the sum of uniform component volumes are at Z64.699 and 64.601, X and Y zero to 0.001. Both visual levels and the collision board have the same 106 x 10 flat at Z0, 1060 mm2 and 5 mm margin. Endpoint overlaps are internal to the binding and symmetric.
- **material_grain_direction**: The face grain runs up the board, but the two long edges show regular bars across the thickness throughout the straight runs. The ends and cut bevels are distinct from these side strips. Red cord fibres follow the turns, with a visible change to circumferential winding at the binding.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | One-piece board with bevels and upper bridge | PASS |
| 0b | Left and right long grain faces | FAIL F01 |
| 0c | Drilled and eased cord hole | PASS |
| 0d | Front printed sardine, fins, spots and tail | PASS |
| 0e | Holly stem with three veined leaves and three berries | PASS |
| 1 | Lower red loop and both concealed ends | PASS |
| 2 | Upper hanging loop and both concealed ends | PASS |
| 3 | Two-lobed wound binding | PASS |
| C | Four simplified collision volumes | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Board to long sides | Continue the cut around both large faces | FAIL F01 | Both 448.721 perimeters use 38 edges at Y +/-6. Geometry closes, but the side pattern changes orientation over both full heights. |
| J02 | Bore to front and back | Allow passage through the wood | PASS | Each eased mouth has 38 edges and perimeter 40.654. Internal height 10.7 at X0, widening to 12.7 at the mouths. Through-ray at X0 Z121.7 clear even with the rope. |
| J03 | Lower cord to bore | Suspend at the inner top | PASS | Across the 10-wide flat inner span at X0 the top of the lower loop is 126.999885 and 126.999483 versus the bore at 127.000004. Seating offsets 0.000119 and 0.000522. No gap visible or crossing detected. At X1.4 Z130 both legs clear the outer bevels. |
| J04 | Lower tail Y-1 to binding | Retain the threaded cord | PASS | 12 or 8 edge closed cap inside the wrap. Minimum vertical cover 3.209. Intersections localized within Z137 to 140.269. |
| J05 | Upper tail X-1 to binding | Anchor the suspension loop | PASS | 12 or 8 edge closed cap inside the wrap. Minimum vertical cover 2.677. Entry around Z147.83 to 148.60. Masking the wrap exposes the four terminations. |
| J06 | Lower tail Y+1 to binding | Retain the threaded cord | PASS | 12 or 8 edge closed cap inside the wrap. Minimum vertical cover 3.209. Intersections localized within Z137 to 140.269. |
| J07 | Upper tail X+1 to binding | Anchor the suspension loop | PASS | 12 or 8 edge closed cap inside the wrap. Minimum vertical cover 2.677. Entry around Z147.83 to 148.60. Masking the wrap exposes the four terminations. |
| J08 | Binding to wood peak | Avoid false load path | PASS | Minimum binding height 137 clears the wood apex at 135 by 2. Both winding end planes close. |
| J09 | Upper arch to hanging space | Provide hook clearance | PASS | At Y0 Z163.03 the aperture spans 13.169 and 13.200 between inner walls. Crown section Z169.6 to 174.4. Entire turn continuous in both meshes. |
| J10 | Fish and holly to wood | Surface printing only | PASS | Pigment stays on the front plane, with no duplicate film. Separate leaves, berry contours and fish detail remain legible. Back clear. |
| J11 | Lower edge and collision board to floor | Hold the rest height | PASS | Full projection of downward faces yields matching rectangles X -53 to 53 and Y -5 to 5 at Z0 in both visible meshes and proxy. |

### Findings

- **F01 [S2]** — `Wood component 0, both straight sides X +/-55, Z3 to 113, full and reduced. See 02 left and right and the oblique hero.`
  - *Observed*: Both long sides carry regular horizontal bands across their entire thickness. The unprinted front and back have vertical lines. The strongest side variation runs up Z with an 8.46 mm period while the broad faces vary mainly across X. The switch occurs immediately at both vertical bevels.
  - *Impact*: In side and oblique views the long edges resemble strips of repeated end grain attached across the vertical grain of a single board. This discontinuity remains visible from the blank rear with the artwork removed from view.
  - *Fix*: Give both straight side faces lengthwise fibres aligned with the board height. Carry them through the side bevels and reserve cross-cut detail for the ends. Recheck both long sides against the blank back and the illustrated face in both exports.

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T16:23:28+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A house-shaped wooden Setsubun charm plaque with a sardine, holly sprig and knotted red suspension cord.
- **Summary**: The pierced wooden plaque, printed fish and holly, and two red loops read clearly. The lower loop bears on the upper wall of the hole within a micron, and all four strand ends are enclosed. Magnified views support the grain direction and show no exposed cord cuts, ink spill or damaging seams.

### Structural Review

- **fastening**: Four closed components. Removing the lower strand reveals the full passage. Removing the red binding exposes two ends from each loop. Crossings only occur at the four entries into the binding, with both end pairs buried.
- **load_path**: The 4.8 diameter lower cord traverses the entire board between its bends. Its crown nearly touches the flat central seat at Z 127. At the central section the bridge carries the plaque through 8 mm of wood. Both loops enter the same solid binding.
- **stability**: The centered suspension and the base align with X and Y near zero. Uniform solid centroid Z 64.69929 / 64.60142. Base, LOD1 and collider all provide 1059.99996 square mm of actual ground contact, with 5 mm minimum support margin.
- **material_grain_direction**: Vertical grain on both broad faces continues lengthwise on the left and right. At approximately 0.5 mm increments over 210 by 21 samples per straight side, mean absolute red change through the thickness versus vertically was 3.85/1.73 and 4.40/1.74. Transverse cut marks occur at the sloping ends and sole. Strand fibers follow the two bends and the binding wraps across them.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0.body | 12 mm thick board with two roof slopes and rounded corners | PASS |
| 0.bore | Through hole, rim bevels and bridge | PASS |
| 0.front.fish | Printed blue sardine and outline | PASS |
| 0.front.holly | Three holly leaves, veins, twig and berries | PASS |
| 0.back | Unprinted back | PASS |
| 0.foot | Beveled bottom edge | PASS |
| 1 | Lower red loop threaded through board | PASS |
| 2 | Upper red hanging loop | PASS |
| 3 | Double-ridged binding around both pairs of ends | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | front face to side wrap | Seal the wood perimeter | PASS | 38 continuous edges, perimeter 448.721 at Y -6. No detached corner or color transfer to the side. |
| J02 | front rim to 0.bore | Keep a real aperture | PASS | 38 shared edges along a 40.654 perimeter. The bevel transitions to the inner wall at Y -5. Inside width at Z 121.62 is 10.982. |
| J03 | 1 front bend to 3 | Hold the lower strand | PASS | From the transverse run at Y -6.7 to the bend at Y -10.8 and the end center at Y -3.1, Z 142. At Z 129 the inner bend clears the face by over 2.40. At least 3.208 mm vertical enclosure at every end vertex. |
| J04 | 2 left end to 3 | Retain the hanging loop | PASS | End center X -3.6, Z 145. End vertices are enclosed by at least 2.676 mm vertically. Exit at the top shoulder leaves a real opening 13.16 / 13.20 wide near Z 163. |
| J05 | rear face to side wrap | Seal the wood perimeter | PASS | 38 continuous edges, perimeter 448.721 at Y 6. No detached corner or color transfer to the side. |
| J06 | rear rim to 0.bore | Keep a real aperture | PASS | 38 shared edges along a 40.654 perimeter. The bevel transitions to the inner wall at Y 5. Inside width at Z 121.62 is 10.982. |
| J07 | 1 rear bend to 3 | Hold the lower strand | PASS | From the transverse run at Y 6.7 to the bend at Y 10.8 and the end center at Y 3.1, Z 142. At Z 129 the inner bend clears the face by over 2.40. At least 3.208 mm vertical enclosure at every end vertex. |
| J08 | 2 right end to 3 | Retain the hanging loop | PASS | End center X 3.6, Z 145. End vertices are enclosed by at least 2.676 mm vertically. Exit at the top shoulder leaves a real opening 13.16 / 13.20 wide near Z 163. |
| J09 | 1 to 0.bore | Seat the lower loop beneath the bridge | PASS | Crown Z 126.99988 / 126.99948 against 127.00000, gaps about 0.00012 / 0.00052. Cord underside Z 122.20011 / 122.20052 clears the lower bore at Z 116.30. No wood crossings. |
| J10 | 3 to roof | Avoid unintended support through the binding | PASS | Binding starts at Z 136.99999, about 2 above the crest. Both strand paths account for the separation. |
| J11 | 0.front.fish and 0.front.holly to face | Keep ink on the planar front | PASS | Fish fins, leaf points, berry rims and twig remain within the same front chart. Side, rim and back projections are bare wood. No offset overlay or flicker. |
| J12 | 0.foot to floor and proxy | Keep placement flush | PASS | Display and proxy bottom faces coincide over X +/-53, Y +/-5 at Z 0. Neither bevel lifts the flat support. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

赤い組紐の端面でUVの重なりを解消し、木札の縁の法線を調整。さらに左右の側面に横縞が出ていた木目は板の三次元座標から生成し、両LODで繊維の向きを揃えた。
