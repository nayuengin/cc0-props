# Independent Adversarial 3D Review — `bathroom-stool`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T14:28:30+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A low wooden stool or step with a thick slab seat, splayed end boards, arched foot openings and a cross stretcher tenoned into the boards.
- **Summary**: The low stool has convincing proportions, a broad footprint and continuous joinery. The stretcher fails close inspection. Its rounded upper edges carry alternating narrow bands of light and dark, most obvious on LOD1. Sampling both sides of the same geometric edges traces these lines to disconnected UV strips placed flush against each other.

### Structural Review

- **fastening**: Both splayed end boards are cut into the seat underside at Z142. The stretcher meets their inner faces with a continuous loop on each side. Each smaller, rounded end-grain tab projects through the opposite face, centered on the stretcher. Section rays confirm solid material between these ends. There are no stacked caps at the joints.
- **load_path**: The 42 thick seat spans between two boards. Each has 32 horizontal thickness across the main body and splits around a 34 high arch below the stretcher. The 24 by 32 stretcher ties the boards at Z62 to 94. Its crown clears the seat underside by 48. The two outer tabs are 17 by 25 with about 2.17 projection along X.
- **stability**: Both levels have four planar pads at Z0. Each spans 25.2 by 48.477 and the total actual bearing area is 4886.46 square mm. The 16 vertices bound a 53547.99 square mm support hull. The uniform-solid centroids (0,0,129.546) and (0,0,129.525) project 87.155 inside the nearest support edge. The arch openings are clear.
- **material_grain_direction**: The seat and rail run lengthwise. The side boards read vertically along the splay, with curved end grain at the soles. Both exposed tenons show crosscuts distinct from the faces around them. F01 affects continuity of the grain and shading across the rail roundovers.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Rounded seat and underside | PASS |
| 0b | Left splayed board with two soles | PASS |
| 0c | Right splayed board with two soles | PASS |
| 0d | Stretcher and upper and lower roundovers | FAIL F01 |
| 0e | Left exposed through-tenon | PASS |
| 0f | Right exposed through-tenon | PASS |
| C0-C7 | Seat, end boards, split feet and rail proxies | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | left board to seat | Support the underside | PASS | At Z142 the interface spans X-127 to -95 and Y-74 to 74. The complete loop has 24 / 16 common edges and no gap. |
| J02 | left rail shoulder to board | Tie the two boards together | PASS | The 24 / 16 edge shared boundary follows the board slope. At Y13.061 Z76.59 the inner and outer faces lie at absolute X108.819 and 140.819. A section at Y0.281 Z78.74 passes straight through the rail and board to the projecting end. |
| J03 | left board to visible tenon | Show a smaller rounded through-end | PASS | The base loop and end face have 24 / 16 common edges each. The narrower 17 by 25 tab is centered at Z78. Its cap reaches absolute X142.535 at Y0.281 Z78.74. |
| J04 | left front foot to floor | Support one side of the arch | PASS | Four corners at Z0 centered at X-141 Y-62.917, area 1221.62 square mm on both levels. No corner below the floor. |
| J05 | left rear foot to floor | Support one side of the arch | PASS | Four corners at Z0 centered at X-141 Y62.917, area 1221.62 square mm on both levels. No corner below the floor. |
| J06 | right board to seat | Support the underside | PASS | At Z142 the interface spans X95 to 127 and Y-74 to 74. The complete loop has 24 / 16 common edges and no gap. |
| J07 | right rail shoulder to board | Tie the two boards together | PASS | The 24 / 16 edge shared boundary follows the board slope. At Y13.061 Z76.59 the inner and outer faces lie at absolute X108.819 and 140.819. A section at Y0.281 Z78.74 passes straight through the rail and board to the projecting end. |
| J08 | right board to visible tenon | Show a smaller rounded through-end | PASS | The base loop and end face have 24 / 16 common edges each. The narrower 17 by 25 tab is centered at Z78. Its cap reaches absolute X142.535 at Y0.281 Z78.74. |
| J09 | right front foot to floor | Support one side of the arch | PASS | Four corners at Z0 centered at X141 Y-62.917, area 1221.62 square mm on both levels. No corner below the floor. |
| J10 | right rear foot to floor | Support one side of the arch | PASS | Four corners at Z0 centered at X141 Y62.917, area 1221.62 square mm on both levels. No corner below the floor. |
| J11 | stretcher flats to roundovers | Carry the wooden finish over the rounded edges | FAIL F01 | The geometric edges match. The corresponding UV edges do not. The visible light and dark stripes follow those splits. |
| J12 | collision assembly to floor and frame | Provide a simple stable footprint | PASS | All four bottoms meet the plane. Each touches its upper board at Z37. The boards meet the seat and both ends of the proxy rail without closing the central space. |

### Findings

- **F01 [S2]** — `Stretcher, especially both upper bevels at Y +/-10 to 12 and Z90.6 to 94. GLB, FBX and LOD1, UV0 and UV1.`
  - *Observed*: The 24 / 16 longitudinal strips occupy a single 1290 by 330 pixel rectangle, but each strip runs backwards in V relative to its neighbors. Adjacent strips have zero gutter while the same physical edge samples different rows. At (20.673,10.599,93.351) full triangles 4538/4541 sample AO 135.1 and 36.5. At (15.537,11.545,92.300) LOD1 triangles 2110/2113 sample 175.0 and 50.3. At (-5.197,12,90.6) full triangles 4532/4535 give RGB (234,207,162) and (210,173,124).
  - *Impact*: A smooth wooden bevel has parallel dark and bright hairlines under occlusion, which turn into broader stripes in the reduced mesh. The base color also jumps. In the lightmap UV the touching edges represent different physical points.
  - *Fix*: Unwrap the stretcher around its cross-section in one consistent direction. Weld corresponding V boundaries, reserve padding at the actual cut and update both UV layers. Rebuild the dependent maps and compare the two upper corners from front and back under the same light at both levels.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T15:00:50+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A low natural wooden step stool with a thick rectangular seat, two splayed arched end boards forming four feet and a horizontal stretcher.
- **Summary**: The arched end boards and the two visible through-tenons distinguish a small wood stool in silhouette, in grey and at ten repeated placements. Both detail levels retain four flat soles and a clear gap above the stretcher. No loose plugs, open cuts or conflicting support planes found.

### Structural Review

- **fastening**: Each splayed board meets the underside at Z 142 over a rounded 32 by 148 footprint, 4725.48 / 4724.44 square mm per side. Broad permanent joints are plausible. The 24 by 32 stretcher ends at both inner faces. The 17 by 25 tenon shoulders show on the outer faces with about 2.17 of projection along X. Hiding the rail reveals matching openings on the two insides. An axial cut at Y 0.1 Z 78.1 meets only the two end faces at +/-142.67.
- **load_path**: The 42 thick seat bears on the tops of both end boards. A transverse check at Y 14 Z 78.01 finds solid 32 horizontal thickness on each side. The boards bridge crowns at Z 34 and transfer load to four separate pads. The brace lies at Z 62 to 94 leaving 28 above the arch crowns and 48 below the seat.
- **stability**: Z 0 has four flat contacts in each mesh, 1221.62 square mm each. Uniform solid centroids (0,0,129.55) and (0,0,129.52) project 87.15 inside the nearest support edge. Both side openings pass rays at Y 0.21 Z 33.2 and meet wood by Z 35. The collider keeps all four contacts and the top height.
- **material_grain_direction**: Grain runs along X on the top, underside and stretcher and climbs the end boards. The cut seat ends, arch cuts, sole ends and small tenon ends show end grain. The changes align with separate pieces. The thin rim transitions on the rounded seat track the bevel, with continuous wood bands and no contrasting atlas patches.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P0 | Seat bullnose and end grain, 1012 / 420 triangles | PASS |
| P1 | Seat upper face, 46 / 30 triangles | PASS |
| P2 | Left arch, edges and soles, 1232 / 504 triangles | PASS |
| P3 | Seat lower face, 96 / 64 triangles | PASS |
| P4 | Left board inside, 163 / 103 triangles | PASS |
| P5 | Left board outside, 163 / 103 triangles | PASS |
| P6 | Left tenon bevel, 96 / 64 triangles | PASS |
| P7 | Left tenon end, 24 / 16 triangles | PASS |
| P8 | Right arch, edges and soles, 1232 / 504 triangles | PASS |
| P9 | Right board inside, 163 / 103 triangles | PASS |
| P10 | Right board outside, 163 / 103 triangles | PASS |
| P11 | Right tenon bevel, 96 / 64 triangles | PASS |
| P12 | Right tenon end, 24 / 16 triangles | PASS |
| P13 | Stretcher and shoulders, 48 / 32 triangles | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | P0 to P1 | Seat bullnose and end grain to Seat upper face | PASS | Shared edges 46 / 30, length 957.04 / 956.92 mm. Height 184.00 to 184.00 mm. |
| J02 | P0 to P3 | Seat bullnose and end grain to Seat lower face | PASS | Shared edges 46 / 30, length 957.04 / 956.92 mm. Height 142.00 to 142.00 mm. |
| J03 | P2 to P3 | Left arch, edges and soles to Seat lower face | PASS | Shared edges 22 / 14, length 71.68 / 71.52 mm. Height 142.00 to 142.00 mm. |
| J04 | P2 to P4 | Left arch, edges and soles to Left board inside | PASS | Shared edges 56 / 36, length 499.38 / 499.22 mm. Height 3.40 to 142.00 mm. |
| J05 | P2 to P5 | Left arch, edges and soles to Left board outside | PASS | Shared edges 56 / 36, length 499.38 / 499.22 mm. Height 3.40 to 142.00 mm. |
| J06 | P3 to P4 | Seat lower face to Left board inside | PASS | Shared edges 1 / 1, length 141.20 / 141.20 mm. Height 142.00 to 142.00 mm. |
| J07 | P3 to P5 | Seat lower face to Left board outside | PASS | Shared edges 1 / 1, length 141.20 / 141.20 mm. Height 142.00 to 142.00 mm. |
| J08 | P3 to P8 | Seat lower face to Right arch, edges and soles | PASS | Shared edges 22 / 14, length 71.68 / 71.52 mm. Height 142.00 to 142.00 mm. |
| J09 | P3 to P9 | Seat lower face to Right board inside | PASS | Shared edges 1 / 1, length 141.20 / 141.20 mm. Height 142.00 to 142.00 mm. |
| J10 | P3 to P10 | Seat lower face to Right board outside | PASS | Shared edges 1 / 1, length 141.20 / 141.20 mm. Height 142.00 to 142.00 mm. |
| J11 | P4 to P13 | Left board inside to Stretcher and shoulders | PASS | Shared edges 24 / 16, length 107.42 / 107.27 mm. Height 62.00 to 94.00 mm. |
| J12 | P5 to P6 | Left board outside to Left tenon bevel | PASS | Shared edges 24 / 16, length 81.23 / 81.13 mm. Height 65.50 to 90.50 mm. |
| J13 | P6 to P7 | Left tenon bevel to Left tenon end | PASS | Shared edges 24 / 16, length 75.41 / 75.35 mm. Height 66.42 to 89.58 mm. |
| J14 | P8 to P9 | Right arch, edges and soles to Right board inside | PASS | Shared edges 56 / 36, length 499.38 / 499.22 mm. Height 3.40 to 142.00 mm. |
| J15 | P8 to P10 | Right arch, edges and soles to Right board outside | PASS | Shared edges 56 / 36, length 499.38 / 499.22 mm. Height 3.40 to 142.00 mm. |
| J16 | P9 to P13 | Right board inside to Stretcher and shoulders | PASS | Shared edges 24 / 16, length 107.42 / 107.27 mm. Height 62.00 to 94.00 mm. |
| J17 | P10 to P11 | Right board outside to Right tenon bevel | PASS | Shared edges 24 / 16, length 81.23 / 81.13 mm. Height 65.50 to 90.50 mm. |
| J18 | P11 to P12 | Right tenon bevel to Right tenon end | PASS | Shared edges 24 / 16, length 75.41 / 75.35 mm. Height 66.42 to 89.58 mm. |
| J19 | Left front sole to ground | P2 bears on a level surface | PASS | 25.20 by 48.48 flat at Z 0 in both LODs, within the corresponding 32 by 59 collider flat. |
| J20 | Left back sole to ground | P2 bears on a level surface | PASS | 25.20 by 48.48 flat at Z 0 in both LODs, within the corresponding 32 by 59 collider flat. |
| J21 | Right front sole to ground | P8 bears on a level surface | PASS | 25.20 by 48.48 flat at Z 0 in both LODs, within the corresponding 32 by 59 collider flat. |
| J22 | Right back sole to ground | P8 bears on a level surface | PASS | 25.20 by 48.48 flat at Z 0 in both LODs, within the corresponding 32 by 59 collider flat. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

貫の木目が面ごとに途切れていたため周方向と長手方向のUVを整理。両LODで継ぎ目が一周の境界だけになることを再確認。
