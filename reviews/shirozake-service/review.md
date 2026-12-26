# Independent Adversarial 3D Review — `shirozake-service`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T04:08:46.419211+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: An ivory ceramic sake flask with a flared neck and two small matching footed cups, all decorated with red and pink plum blossoms and narrow gold edging.
- **Summary**: A flared ceramic flask and two smaller footed cups are identifiable without context. The three separate shells retain open interiors, flat bearing rings and coherent painted sprays. Both FBX triangulations and the GLB have zero collapsed or overlapping faces on both UV channels, coherent normals and no self intersections. The 1,936 triangle main mesh and 1,360 triangle LOD1 retain the same overall 122 by 128 by 103 mm envelope. The cup well in the fourth macro is too tightly cropped to show its rim. Direct sections and 36 additional views of the exported meshes resolved the wells, lips, feet, rear decoration and neck. The flask collision hull gives false contacts well outside the neck.

### Structural Review

- **fastening**: Each vessel is a single closed ceramic shell. The foot, recessed underside, inner floor, wall and lip join continuously. The three vessels stand apart and have no mechanical connections. All decoration lies on the glazed surfaces.
- **load_path**: The flask neck and shoulder load the rounded wall and its annular foot. Each cup transfers load from the rim through the tapered side and lower bowl to its own ring. No piece depends on another for support.
- **stability**: All three rings lie at Z 0. Assuming uniform density the flask centre projects to X 0 and Y 23 mm and the two cups to X plus or minus 37 and Y -40 mm. The smallest support margin across both resolutions is 23.53 mm for the flask and 11.59 mm for each cup. The aligned proxy bases retain margins of 20.78 and 10.39 mm respectively.
- **material_grain_direction**: The ivory glaze is smooth and nonfibrous. Pink and red flowers, brown stems, gold centres and narrow gilt bands follow the curvature. Every sampled outer lip bevel centroid retains a metallic value of at least 203 out of 255 and the foot stripe remains continuous on both levels. The six 1024 square maps agree at pixel level with the corresponding embedded and packed channels.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Flask foot ring | PASS |
| P002 | Flask recessed base | PASS |
| P003 | Flask inner floor and belly | PASS |
| P004 | Flask shoulder | PASS |
| P005 | Flask neck and bore | PASS |
| P006 | Flask gilt lip | PASS |
| P007 | Flask front flowering spray | PASS |
| P008 | Flask left rear spray | PASS |
| P009 | Flask right rear spray | PASS |
| P010 | Flask lower collision hull | PASS |
| P011 | Flask upper collision profile | FAIL |
| P012 | Left cup foot ring | PASS |
| P013 | Left cup recessed base and well | PASS |
| P014 | Left cup wall | PASS |
| P015 | Left cup gilt rim | PASS |
| P016 | Left cup blossom spray | PASS |
| P017 | Left cup collision hull | PASS |
| P018 | Right cup foot ring | PASS |
| P019 | Right cup recessed base and well | PASS |
| P020 | Right cup wall | PASS |
| P021 | Right cup gilt rim | PASS |
| P022 | Right cup blossom spray | PASS |
| P023 | Right cup collision hull | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Flask foot / ground | Bear on a level surface | PASS | At Z 0 the ring spans radii 20 to 24 mm. Its contact area measures 546.63 square mm on the main mesh and 538.82 on LOD1. |
| J002 | Flask foot / recessed base | Clear the centre of the underside | PASS | The underside rises to Z 3.50 mm at radius 19 mm and remains continuous across the central disk. |
| J003 | Flask base / inner floor | Close the fluid cavity | PASS | The inner floor at Z 8 mm leaves 4.50 mm of ceramic above the outer recess. |
| J004 | Flask belly / shoulder | Retain a hollow transition | PASS | At Z 54 mm the outer and inner radii measure 36.70 and 34.00 mm. Both wall surfaces run into the neck without a cap. |
| J005 | Shoulder / neck | Preserve a continuous bore | PASS | The inner profile narrows to radius 10 mm near Z 80 mm and opens towards the lip. The section remains hollow through the transition. |
| J006 | Neck / flared rim | Give the mouth material thickness | PASS | At Z 90 mm the neck has 3.10 mm of radial thickness. At Z 103 mm the rim spans radii 16.00 to 18.60 mm. |
| J007 | Flask rim / gilt finish | Follow the outer bevel | PASS | All 48 main and 32 reduced bevel triangle centres read 204 out of 255 metallic. |
| J008 | Flask foot / gilt stripe | Continue the painted line | PASS | Sampled peaks reach at least 200 out of 255 around the foot on both meshes. |
| J009 | Front spray / flask glaze | Keep the floral decoration legible | PASS | Oblique close views preserve the blossom centres, branch junctions and clean spaces between motifs through the reduction. |
| J010 | Left rear spray / flask glaze | Keep the floral decoration legible | PASS | Oblique close views preserve the blossom centres, branch junctions and clean spaces between motifs through the reduction. |
| J011 | Right rear spray / flask glaze | Keep the floral decoration legible | PASS | Oblique close views preserve the blossom centres, branch junctions and clean spaces between motifs through the reduction. |
| J012 | Left cup / ground | Rest on its own ring | PASS | The foot centred at X -37 and Y -40 mm spans radii 9.65 to 12.00 mm at Z 0. Contact area is 155.76 square mm on the main mesh and 152.63 on LOD1. |
| J013 | Left cup foot / floor | Carry the well above the table | PASS | The underside lifts to Z 3.5 mm and the inner floor begins at Z 7 mm. The centre retains 3.5 mm of ceramic. |
| J014 | Left cup floor / tapered wall | Form an open bowl | PASS | The flat floor ends at radius 9 mm. The interior slopes into the wall and stays open to the mouth on both meshes. |
| J015 | Left cup wall / lip | Maintain a continuous drinking edge | PASS | The top annulus spans radii 21.7 to 23.6 mm at Z 30 mm. The outer bevel reaches radius 24 mm at Z 29.4 mm. |
| J016 | Left cup / gilding | Follow the rim and foot | PASS | All 32 main and 24 reduced outer bevel samples retain their metal response. Each sampled foot strip peaks at 196 out of 255 or higher. |
| J017 | Left cup / painted spray | Seat the image on the curved face | PASS | The branch and flower centres remain in register beneath the rim. No projecting or detached ornaments are present. |
| J018 | Left cup / flask | Avoid interpenetration | PASS | The closest surfaces are 9.01 mm apart on the main mesh and 9.29 mm apart on the reduced mesh. |
| J019 | Left cup / collision hull | Keep the exterior proxy separate | PASS | The closed 20 triangle convex hull follows the foot and mouth radii at Z 0 and Z 30 and stays 8.32 mm from the flask hull. It simplifies the exterior and fills the well. |
| J020 | Right cup / ground | Rest on its own ring | PASS | The foot centred at X 37 and Y -40 mm spans radii 9.65 to 12.00 mm at Z 0. Contact area is 155.76 square mm on the main mesh and 152.63 on LOD1. |
| J021 | Right cup foot / floor | Carry the well above the table | PASS | The underside lifts to Z 3.5 mm and the inner floor begins at Z 7 mm. The centre retains 3.5 mm of ceramic. |
| J022 | Right cup floor / tapered wall | Form an open bowl | PASS | The flat floor ends at radius 9 mm. The interior slopes into the wall and stays open to the mouth on both meshes. |
| J023 | Right cup wall / lip | Maintain a continuous drinking edge | PASS | The top annulus spans radii 21.7 to 23.6 mm at Z 30 mm. The outer bevel reaches radius 24 mm at Z 29.4 mm. |
| J024 | Right cup / gilding | Follow the rim and foot | PASS | All 32 main and 24 reduced outer bevel samples retain their metal response. Each sampled foot strip peaks at 196 out of 255 or higher. |
| J025 | Right cup / painted spray | Seat the image on the curved face | PASS | The branch and flower centres remain in register beneath the rim. No projecting or detached ornaments are present. |
| J026 | Right cup / flask | Avoid interpenetration | PASS | The closest surfaces are 9.01 mm apart on the main mesh and 9.29 mm apart on the reduced mesh. |
| J027 | Right cup / collision hull | Keep the exterior proxy separate | PASS | The closed 20 triangle convex hull follows the foot and mouth radii at Z 0 and Z 30 and stays 8.32 mm from the flask hull. It simplifies the exterior and fills the well. |
| J028 | Left cup / right cup | Keep the two rims separate | PASS | The closest gap is 26.00 mm on both levels and between their two simplified hulls. |
| J029 | Flask base / collision hull | Seat the simplified envelope | PASS | The flask proxy has a 24 mm base radius at Z 0. Its base footprint overlaps the visual support hull with an intersection over union of 0.837 on the main mesh. |
| J030 | Flask neck / collision hull | Leave room around the narrow neck | FAIL | The single 44 triangle hull is closed and convex but bridges the shoulder to the lip. It overreaches by 14.25 mm per side at Z 81 mm. |

### Findings

- **S2-01 [S2]** — `shirozake-service_collider.fbx, UCX_shirozake-service_01 between the shoulder and flared lip`
  - *Observed*: The convex flask hull runs directly from radius 37 mm at Z 55 to radius 19 mm at Z 103. At the waist of the neck, Z 81 mm, the visible diameter is 26.00 mm on the main mesh and LOD1. The hull is 54.50 mm across X there and its horizontal section covers 3.68 times the area enclosed by the main outline.
  - *Impact*: A 20 mm diameter sphere can travel along Y at X 24 or -24 and Z 83 mm with 0.81 mm of free space to the ceramic on either level. The centre line itself passes 2.34 mm inside the projected collision hull. Contact occurs in visibly empty space on both sides of the neck.
  - *Fix*: End the shoulder hull at the narrow transition. Fit a separate short convex neck and flared rim profile without bridging back to the belly. Keep the three ground contacts and gaps between vessels. Repeat both 20 mm sphere sweeps beside the neck and verify that the visible neck still registers direct hits.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T13:30:58+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A coordinated white porcelain sake service with a short-necked pouring flask and two low footed cups, all with gold edging and red plum blossom branches.
- **Summary**: The bulbous flask and two low cups keep their open wells, thin gold edges and separate foot rings in the side, underside and reduced views. Isolating the cups in both exports resolves the almost blank Macro 4 and the apparently detached orange detail in the section. There is no fourth object. No blocking defect found.

### Structural Review

- **fastening**: Each vessel is a continuous closed ceramic wall from the inside floor around the lip to the underside. The bands, flowers and dots are surface finishes. There are no loose fittings or hidden connectors.
- **load_path**: The flask shoulder and cup walls narrow into annular feet with recessed undersides. Minimum horizontal clearances to the flask are 8.488 and 8.778 mm at full and reduced detail. The two cups have 26 mm between rims.
- **stability**: Each vessel balances independently. Projected solid centroids lie on the foot axes. Support margins for flask and each cup are 23.795 and 11.769 mm at full detail, 23.539 and 11.591 mm at reduced detail. All three touch Z=0.
- **material_grain_direction**: Clean white glaze inside and out. Flower branches follow the belly and bowls, gilding follows the rims. Grayscale, separate-component and repeated views keep gilt distinct from the white interior. Under two lights the overlapping contours on the red flower move with shading and read as shallow layered enamel relief.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0 | Open flask, continuous inner floor, neck, flared rim, gilt bands and foot. 1104 and 736 triangles. | PASS |
| 1 | Left cup at (-37,-40), bowl, well, gilt lip, floral exterior and foot. 416 and 312 triangles. | PASS |
| 2 | Right cup at (37,-40), bowl, well, gilt lip, floral exterior and foot. 416 and 312 triangles. | PASS |
| C0-C4 | Five convex collider solids for three independent vessels. | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0 floor to belly | Contain liquid above the foot recess | PASS | Center floor Z3.5 to 8. Of 72 radial probes at Z31.5, thinnest walls 2.778 and 2.746 mm. |
| J02 | 0 belly to throat to lip | Maintain an open pouring path | PASS | Throat radius 10 at Z80. At Z79.9 the radial minima are 3.408 and 3.369 mm and at Z102.7 they are 2.853 and 2.820 mm. Lip top radii 16 to 18.6 at Z103. All 72 outer samples at Z102.7 on each level have metallic 204. |
| J03 | 0 foot to ground | Carry the flask independently | PASS | The 24 and 16 sided rings bear between radii 20 and 24 at (0,23), areas 546.626 and 538.818 mm2. |
| J04 | 1 well to bowl and rim | Keep the cup open with an intact floor | PASS | Center floor Z3.5 to 7. Minimum radial wall across 72 angles at Z14, 21, 29.8 is 2.533, 2.426, 2.050 mm full and 2.494, 2.389, 2.018 reduced. At Z30 the lip spans radii 21.7 to 23.6. At Z29.8 every outer sample is metallic 204 and the well is dielectric. |
| J05 | 1 foot to ground | Support the cup separately | PASS | Ring at (-37,-40), radii 9.65 to 12, 16 and 12 sides at Z0. Actual annular contact 155.760 and 152.633 mm2. |
| J06 | 2 well to bowl and rim | Keep the cup open with an intact floor | PASS | Center floor Z3.5 to 7. Minimum radial wall across 72 angles at Z14, 21, 29.8 is 2.533, 2.426, 2.050 mm full and 2.494, 2.389, 2.018 reduced. At Z30 the lip spans radii 21.7 to 23.6. At Z29.8 every outer sample is metallic 204 and the well is dielectric. |
| J07 | 2 foot to ground | Support the cup separately | PASS | Ring at (37,-40), radii 9.65 to 12, 16 and 12 sides at Z0. Actual annular contact 155.760 and 152.633 mm2. |
| J08 | C0 to C1 to C2 and ground | Approximate the flask outline | PASS | Adjacent sections meet at common planes. Bottom radius 24, mouth radius 19. No lift or protrusion below ground. |
| J09 | C3 and C4 to ground | Approximate the cups independently | PASS | Both run from radius 12 at the foot to 24 at the top. No bridges between pieces. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

Split the collision mesh at the shoulder and neck. Both 20 mm probes have a minimum axis distance of 10.086 mm in the final FBX. The neck still registers at radius 13 mm.
