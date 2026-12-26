# Independent Adversarial 3D Review — `okame-mask`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T15:25:43+09:00`
- **Severity**: `S0=0`, `S1=1`, `S2=1`, `S3=0`
- **Blind Identification**: A smiling Japanese Okame or Otafuku festival mask. Pale round cheeks with blush, black parted hair, high dot brows, open crescent eye slits, a small red mouth and temple holes for ties.
- **Summary**: Both crescent eyes and temple holes are open. The face reads at small scale. The lower lip carries a baked glint. At the outer lower corners of the eyes the normal map reverses surface shading.

### Structural Review

- **fastening**: The raised nose, cheeks and folded lips are integral to the shell. Nineteen shared edges at either end of each eye and ten around each temple hole connect the wall to front and rear. The continuous outer rim closes the form.
- **load_path**: The shell carries the relief into the perimeter. A hand, wearer or separately fitted ties through the two clear openings would support it. No strings or unattached ornaments are present.
- **stability**: The chin reaches Z0 at one point X0 Y38.504 in both LODs. Volume centroids project to Y3.886 / 4.139. The proxy meets Z0 along X +/-7 at Y39. This is a mask supported externally and cannot stand unsupported in the upright pose.
- **material_grain_direction**: Curved painted lines follow the center part down to the temples. The brown brows, blush and small nostril marks read as paint. Finer pale finish on the face and matte mottling on the inside remain distinct. Lip highlight and corner shading need correction.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P0 | Matte concave inside, 724 / 454 triangles | PASS |
| P1 | Painted outer face, 724 / 454 triangles | FAIL F01 |
| P2 | -X crescent reveal, 114 / 38 triangles | FAIL F02 |
| P3 | -X temple hole, 60 / 20 triangles | PASS |
| P4 | +X crescent reveal, 114 / 38 triangles | FAIL F02 |
| P5 | +X temple hole, 60 / 20 triangles | PASS |
| P6 | Outer return, 192 / 128 triangles | PASS |
| L | Paired lip relief and red paint | FAIL F01 |
| H | Center part, dark locks, high brows and cheek blush | PASS |
| N | Rounded nose, bridge and nostril marks | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | P0 to P2 | Matte concave inside to -X crescent reveal | FAIL F02 | Shared edges 19 / 19, length 111.01 / 111.01 mm. Height 98.00 to 112.40 mm. |
| J02 | P0 to P3 | Matte concave inside to -X temple hole | PASS | Shared edges 10 / 10, length 33.52 / 33.52 mm. Height 102.39 to 109.61 mm. |
| J03 | P0 to P4 | Matte concave inside to +X crescent reveal | FAIL F02 | Shared edges 19 / 19, length 111.01 / 111.01 mm. Height 98.00 to 112.40 mm. |
| J04 | P0 to P5 | Matte concave inside to +X temple hole | PASS | Shared edges 10 / 10, length 33.52 / 33.52 mm. Height 102.39 to 109.61 mm. |
| J05 | P0 to P6 | Matte concave inside to Outer return | PASS | Shared edges 48 / 32, length 616.45 / 615.86 mm. Height 1.41 to 203.49 mm. |
| J06 | P1 to P2 | Painted outer face to -X crescent reveal | PASS | Shared edges 19 / 19, length 111.01 / 111.01 mm. Height 98.00 to 112.40 mm. |
| J07 | P1 to P3 | Painted outer face to -X temple hole | PASS | Shared edges 10 / 10, length 37.49 / 37.49 mm. Height 102.39 to 109.61 mm. |
| J08 | P1 to P4 | Painted outer face to +X crescent reveal | PASS | Shared edges 19 / 19, length 111.01 / 111.01 mm. Height 98.00 to 112.40 mm. |
| J09 | P1 to P5 | Painted outer face to +X temple hole | PASS | Shared edges 10 / 10, length 37.49 / 37.49 mm. Height 102.39 to 109.61 mm. |
| J10 | P1 to P6 | Painted outer face to Outer return | PASS | Shared edges 48 / 32, length 616.45 / 615.86 mm. Height 1.41 to 203.49 mm. |
| J11 | L to P1 | Continuous lip relief | FAIL F01 | Solid lip-to-face transition with actual recess between upper and lower lips. The gloss cue remains in albedo. |
| J12 | N to P1 | Support relief | PASS | Nose and both cheeks merge directly into the face. |
| J13 | P3 and P5 to external support | Allow a tie | PASS | No visual mesh hits through X +/-79.92 Z105.94 along Y. |
| J14 | P6 to C0 | Chin height | PASS | Lowest visual and convex proxy vertices coincide at Z0. The shape needs external support. |
| J15 | C0 to C1 | Compound contact | PASS | The central convex body and side volume overlap. |
| J16 | C0 to C2 | Compound contact | PASS | The central convex body and side volume overlap. |

### Findings

- **F01 [S1]** — `Lower lip at X0 Z48.5, close-up 04 and albedo.png`
  - *Observed*: An isolated horizontal pale oval remains centered on the lower lip with lighting disabled and under opposite light directions on both meshes. Top origin pixel (333,840) is RGB237/98/76, versus 214/59/41 at (333,847), 211/58/41 at (333,834) and 216/60/42 at both (310,840) and (357,840). The center normal is 129/128/255 and AO 254. The GLB contains the same albedo.
  - *Impact*: The lower lip appears permanently lit from the same direction, including on the shadowed side.
  - *Fix*: Keep the two-tone lipstick and crease but remove the local glint from base color. Let roughness and lip curvature carry the moving highlight. Compare unlit and opposing lights on both LODs.
- **F02 [S2]** — `P2 and P4 lower outer eye returns beside P0, full triangles 823 / 1720 and LOD1 triangles 477 / 988`
  - *Observed*: Of the normal texels with blue below 128, 16 centers actually lie inside the mapped triangles, seven at -X and nine at +X. Top origin (288,120) reads 128/128/0 and (782,120) reads 129/128/0. At X +/-60.500 Y3.950 Z98.175 the full interpolated normals already oppose the face with dot -0.197. The reduced geometry starts at dot 1 here and the tangent map reverses it. AO is 4 and 5. Rays to the rear above along (+/-0.25,1,1.5) clear the adjacent geometry on both meshes.
  - *Impact*: A small abrupt shading reversal and dark fleck appear at each eye corner in rear close views.
  - *Fix*: Correct the corner smoothing and rebake the eye return normals and AO with the neighboring shell excluded from unintended projection. Inspect both rear eye tips under raking light and check all sampled normal texels on both LODs.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T06:53:20.178913+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A smiling Japanese Okame or Otafuku face mask with round blushing cheeks, crescent eye holes, black painted hair, red lips and side tie holes.
- **Summary**: A single hollow mask retains four through openings in the 1988-triangle FBX and GLB and the 1152-triangle LOD1 FBX. Both UV sets are free of collapsed and overlapping faces in all three files. I checked the six evidence sheets, the preview set and enlarged views inside and outside both eyes, both tie holes, the lips, chin and crown. The coarser inside rim shows wider facets under grazing light, with continuous normals across the brow and no cracks or inverted faces.

### Structural Review

- **fastening**: One closed shell connects the front and lining around the perimeter and all four cutouts. The mirrored temple holes provide real tie points with over 7.2 mm of projected material to the outer contour at either detail level. No separate strap or stand is present.
- **load_path**: The continuous brow, eye bridge and cheeks connect both tie points to the chin. Depth along the front axis is 7.7 mm at the nose, lips, cheek and forehead samples. The openings retain solid side walls into the rear cavity.
- **stability**: The upright placement touches zero at the chin at Y = 38.50 mm. The projected center lies near Y = 3.89 mm, so this mask requires external support to stay upright. The middle collision hull meets zero along a 14 mm edge. Both lateral hulls start 9 mm higher, following the raised cheeks. The coarse hulls cover the small openings and part of the rear recess.
- **material_grain_direction**: Painted strands follow the center part down toward the temples. The pale outer face, warmer matte lining, blush and glossy lips read distinctly under angled light. The nonmetallic 1024 px maps match the GLB channels, including the packed smoothness conversion.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Front shell | PASS |
| P002 | Interior lining | PASS |
| P003 | Crown and hairline | PASS |
| P004 | Chin rim | PASS |
| P005 | Left cheek | PASS |
| P006 | Right cheek | PASS |
| P007 | Nose relief | PASS |
| P008 | Sculpted lips | PASS |
| P009 | Left eye | PASS |
| P010 | Right eye | PASS |
| P011 | Left tie hole | PASS |
| P012 | Right tie hole | PASS |
| P013 | Central convex hull | PASS |
| P014 | Negative X side hull | PASS |
| P015 | Positive X side hull | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Hairline / brow | carry painted strands over relief | PASS | The central part remains centered in front and elevated views. No hard normal split occurs across the upper brow. |
| J002 | Front / lining at outer rim | close the shell | PASS | A single watertight oriented surface encloses the wall. The top, side and chin views show a continuous return edge. |
| J003 | Nose / face | preserve relief | PASS | The section at X = 0 and Z = 80 mm runs from Y = -40.51 to -32.81 mm. The hollow relief continues into the lining. |
| J004 | Lips / chin | integrate raised contours | PASS | The upper and lower lips project from the same mesh as the chin. Their red boundary follows the shallow sculpted crease. |
| J005 | Negative X eye / lining | leave a clear viewing slit | PASS | The ray at X = -38.5, Z = 106 mm clears both surfaces. Projected open area is 322 square mm at full detail and 345 square mm on LOD1. |
| J006 | Negative X tie hole / temple | allow a cord to pass | PASS | At X = -80, Z = 106 mm the ray passes through. The full-detail opening is 4.45 x 6.07 mm in front projection with a continuous lined edge. |
| J007 | Negative X cheek / jaw | connect lower face to the rim | PASS | The section below both openings at Z = 60.2 mm remains one continuous curved band across the jaw. |
| J008 | Negative X collision hull / central hull | cover the lateral cheek | PASS | The convex side piece overlaps the center in low sections and tapers away toward the upper temple. It reaches 91 mm from center. |
| J009 | Positive X eye / lining | leave a clear viewing slit | PASS | The ray at X = 38.5, Z = 106 mm clears both surfaces. Projected open area is 322 square mm at full detail and 345 square mm on LOD1. |
| J010 | Positive X tie hole / temple | allow a cord to pass | PASS | At X = 80, Z = 106 mm the ray passes through. The full-detail opening is 4.45 x 6.07 mm in front projection with a continuous lined edge. |
| J011 | Positive X cheek / jaw | connect lower face to the rim | PASS | The section below both openings at Z = 60.2 mm remains one continuous curved band across the jaw. |
| J012 | Positive X collision hull / central hull | cover the lateral cheek | PASS | The convex side piece overlaps the center in low sections and tapers away toward the upper temple. It reaches 91 mm from center. |
| J013 | Chin / placement plane | locate lowest point | PASS | Both visible meshes reach Z = 0 without a buried face. The single point locates the shell for placement and needs a support for upright balance. |
| J014 | Central hull / placement plane | retain collision height | PASS | The lowest hull edge runs from X = -7 to +7 mm at Y = 39 mm on Z = 0. The compound spans 206 mm vertically. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

下唇の固定ハイライトを削り、目の内壁を頬のふくらみに沿わせて両端の法線を修正。両LODの目と紐穴4か所の開口と縁を再確認した。顎が床に着く配置で、直立展示には紐か背面の支持が必要。
