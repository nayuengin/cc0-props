# Independent Adversarial 3D Review — `zodiac-sheep-figurine`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T14:02:37+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=0`
- **Blind Identification**: Small off-white sheep or ram statuette with a round body, four short legs, a simple painted face and a pair of curled gold horns, standing on a rectangular red plinth.
- **Summary**: Ram on a red stand identified blind. Static support, horn anchoring and base contacts are intact. Two surface defects remain. Both inner hind legs show short reversed shading streaks, and the reduced mesh picks up gold at the pole of the white rump.

### Structural Review

- **fastening**: The painted features follow the face. Each curled horn has a buried root ring and a second seating zone along its outer turn. Four legs are integral to the torso. The hooves are seated 0.18 into the platform, whose feet terminate 1 inside its underside.
- **load_path**: The paired curls seat into the head and shoulders. Four broad hoof sections at z=25 transfer the load through a 16 thick platform and four corner blocks. No free component, open wall or coplanar area conflict.
- **stability**: Each foot has a 356.50 square mm contact surface at z=0 on both levels. The hull of the 36 contact vertices is 16024.50 square mm. The projected volume centroids clear the boundary by 58.494 / 58.488. Collision contacts are also planar at zero.
- **material_grain_direction**: Glazed ivory body and red base have fine isotropic variation. Metallic gold is confined to the horns except at F02. The brown muzzle and paired eyes stay centered and aligned. Both horn spirals remain open in side and isolated views.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Painted head, eyes and forked muzzle | PASS |
| 0b | Rounded torso including rear pole | FAIL F02 |
| 1 | Curled gilded horn at -48 | PASS |
| 2 | Curled gilded horn at 48 | PASS |
| 3 | Beveled red platform with separate top and bottom surfaces | PASS |
| 0 leg (-27,-23) | Foreleg | PASS |
| 0 leg (-27,36) | Hind leg | FAIL F01 |
| 0 leg (27,-23) | Foreleg | PASS |
| 0 leg (27,36) | Hind leg | FAIL F01 |
| 4 | Red plinth foot (-49,-59) | PASS |
| 5 | Red plinth foot (49,-59) | PASS |
| 6 | Red plinth foot (-49,59) | PASS |
| 7 | Red plinth foot (49,59) | PASS |
| C0-C5 | Six convex collision pieces | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0a / 0b | Join head to body | PASS | 24 / 16 shared edges at the head chart boundary near y=-45. No detached face overlay. |
| J02 | Rump / horn chart padding | Keep metallic treatment on gilding | FAIL F02 | LOD1 triangles 334, 337, 340 and 343 converge on stray gold samples. |
| J03 | 1 / 0a | Anchor broad root | PASS | Root center (-15,-43,131), radius 9. All eight / six root vertices inside the head. No exposed cap. |
| J04 | 1 / 0b | Seat outer turn while keeping the inner curl free | PASS | Secondary contact at rings 5 to 11 / 5 to 8, counted from ring zero. 23 / 16 sections curve over 154.79 / 152.15 of centerline. Radius reaches 11.3 then tapers to 2.1 at (-48,-40,112.5). No self-crossing or puncture through the opposite side. |
| J05 | 2 / 0a | Anchor broad root | PASS | Root center (15,-43,131), radius 9. All eight / six root vertices inside the head. No exposed cap. |
| J06 | 2 / 0b | Seat outer turn while keeping the inner curl free | PASS | Secondary contact at rings 5 to 11 / 5 to 8, counted from ring zero. 23 / 16 sections curve over 154.79 / 152.15 of centerline. Radius reaches 11.3 then tapers to 2.1 at (48,-40,112.5). No self-crossing or puncture through the opposite side. |
| J07 | Platform top / sides / underside | Carry figurine | PASS | Top z=25 and bottom z=9, 12 / 8 shared perimeter edges per face. Full and reduced surfaces stay closed at all corners. |
| J08 | 0 leg (-27,-23) / torso | Blend leg into body | PASS | Ten shared edges per leg on both levels. Continuous lit transition. |
| J09 | 0 leg (-27,-23) / 3 | Seat hoof | PASS | Foot at z=24.82. Section at platform surface is 271.78 / 263.92 square mm. No visible gap or exposed cap. |
| J10 | 0 leg (-27,36) / torso | Blend leg into body | FAIL F01 | Ten shared edges per leg on both levels. Normal discontinuity on the inner rear edge. |
| J11 | 0 leg (-27,36) / 3 | Seat hoof | PASS | Foot at z=24.82. Section at platform surface is 271.78 / 264.29 square mm. No visible gap or exposed cap. |
| J12 | 0 leg (27,-23) / torso | Blend leg into body | PASS | Ten shared edges per leg on both levels. Continuous lit transition. |
| J13 | 0 leg (27,-23) / 3 | Seat hoof | PASS | Foot at z=24.82. Section at platform surface is 271.78 / 263.92 square mm. No visible gap or exposed cap. |
| J14 | 0 leg (27,36) / torso | Blend leg into body | FAIL F01 | Ten shared edges per leg on both levels. Normal discontinuity on the inner rear edge. |
| J15 | 0 leg (27,36) / 3 | Seat hoof | PASS | Foot at z=24.82. Section at platform surface is 271.78 / 264.29 square mm. No visible gap or exposed cap. |
| J16 | 4 / 3 | Support slab | PASS | Foot top at 10, platform underside at 9. Closed shoulder inserts by 1 with no side breakthrough. |
| J17 | 4 / table / C1 | Ground the foot | PASS | Chamfered 19 by 19 lower face spans 356.50 square mm. Both render meshes and the 22 by 22 proxy face share z=0. |
| J18 | 5 / 3 | Support slab | PASS | Foot top at 10, platform underside at 9. Closed shoulder inserts by 1 with no side breakthrough. |
| J19 | 5 / table / C3 | Ground the foot | PASS | Chamfered 19 by 19 lower face spans 356.50 square mm. Both render meshes and the 22 by 22 proxy face share z=0. |
| J20 | 6 / 3 | Support slab | PASS | Foot top at 10, platform underside at 9. Closed shoulder inserts by 1 with no side breakthrough. |
| J21 | 6 / table / C2 | Ground the foot | PASS | Chamfered 19 by 19 lower face spans 356.50 square mm. Both render meshes and the 22 by 22 proxy face share z=0. |
| J22 | 7 / 3 | Support slab | PASS | Foot top at 10, platform underside at 9. Closed shoulder inserts by 1 with no side breakthrough. |
| J23 | 7 / table / C4 | Ground the foot | PASS | Chamfered 19 by 19 lower face spans 356.50 square mm. Both render meshes and the 22 by 22 proxy face share z=0. |
| J24 | C1-C4 / C0 / C5 | Connect the collision stack | PASS | All four boxes meet C0 at z=9. C5 bottom spans x from -37 to 37 and y from -35 to 48 on C0 at z=25. |

### Findings

- **F01 [S2]** — `Inner rear leg transitions near (+/-11.62,50.56,46.63), full GLB and FBX faces 662 and 803, LOD1 faces 434 and 535`
  - *Observed*: Both upper corners have face-to-normal dot about -0.192. Along each shared edge, a 1201-point sweep finds about 4.22 mm with normal map blue below 127. At UV pixels (186.508,209) and (968.508,209) from the bottom left the legs read (128,128,0), while the adjacent body faces read (128,128,255). With the base present, lit projections from (+/-0.34,0.95,-0.27) show a thin dark slash on either side. It disappears with tangent normal mapping off.
  - *Impact*: The inner edges catch broken, inverted lighting at close range even though the mesh is closed.
  - *Fix*: Adjust the inner hind-leg transition triangles and split or reweight the two corner normals to keep them outward. Rebake the tangent normals on the final triangles and inspect both seams from low rear angles for reversed texels and streaks.
- **F02 [S2]** — `White rump, LOD1 FBX rear pole (0,74,85), triangles 334, 337, 340 and 343`
  - *Observed*: The pole samples metallic 91.25 to 109.5 on four sectors where the white body should read zero. A rear ray at x=-0.085, z=85.07 hits face 340 with RGB 240/215/180 and metallic 66.91, versus full face 530 with RGB 245/231/212 and metallic zero. The affected wedge is visible without lighting. In a three-step 2x2 box-filter test, metallic above 20 reaches 3.47 mm from the pole on LOD1.
  - *Impact*: A small gold fleck and false specular response appear on the plain rear surface when detail is reduced.
  - *Fix*: Keep both body pole fans inside a shared ivory, zero-metallic margin. Constrain the horn dilation or inset and repack the reduced fan, then recheck the back in albedo and metallic through the first mip levels.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T05:27:55.401283+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A small white ram figurine with painted eyes and muzzle, large gold spiral horns, and a square red lacquered display stand.
- **Summary**: The ram and lacquer stand remain legible on reimport. Both full exports have 1,928 triangles and the reduced FBX has 1,208. I found eight closed solids in each, no reversed faces, no self-crossing shell, and no zero-area or overlapping triangles in either UV set on the tested triangulations. The only shell crossings occur at the two attached curls, the four hoof seats and the four stand foot seats. The 138 by 156 mm base stays fixed as overall height changes from 150.14 to 148.67 mm.

### Structural Review

- **fastening**: The head, ankles and body make a single molded form. Each curl has a buried root and a second broad contact on the cheek. No tip breaks through the face. The four flat hooves sit 0.18 mm into the platform. Four feet have a concealed 1 mm return inside the 16 mm platform.
- **load_path**: The curls bear on the head and cheeks. Body weight passes through four integral legs into the tabletop of the stand, then into four spread feet. Each pad lies entirely within its receiving surface.
- **stability**: The uniform-density projection is at least 33.42 mm inside the hoof support hull and 58.49 mm inside the floor support hull across the two levels. The bottom faces of the four visible feet cover 1,426 square mm at z=0. The corresponding four collider soles are level there.
- **material_grain_direction**: Cream glaze, painted facial features, gold spirals and red lacquer have distinct surface response without directional wood grain. The gold has high metallic response where the cream and lacquer are dielectric. All six 1024-square map files agree with their decoded GLB channels, including the inverted roughness in smoothness alpha.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Integral body and head | PASS |
| P002 | Painted eyes and muzzle | PASS |
| P003 | Negative X gold spiral | PASS |
| P004 | Positive X gold spiral | PASS |
| P005 | Beveled lacquer platform | PASS |
| P006 | Leg at (-27, -23) mm | PASS |
| P007 | Leg at (27, -23) mm | PASS |
| P008 | Leg at (-27, 36) mm | PASS |
| P009 | Leg at (27, 36) mm | PASS |
| P010 | Stand foot at (-49, -59) mm | PASS |
| P011 | Stand foot at (49, -59) mm | PASS |
| P012 | Stand foot at (-49, 59) mm | PASS |
| P013 | Stand foot at (49, 59) mm | PASS |
| P014 | Six convex collision solids | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | negative X spiral root / temple | Anchor the curl | PASS | At x=-25 mm the shared section measures 83.67 square mm at full resolution and 53.41 at reduced resolution. The root is concealed. |
| J002 | negative X spiral return / cheek | Seat the outer bend | PASS | At x=-44 mm the shared area is 327.02 and 260.19 square mm, respectively. It drops to zero at x=-53 mm. The free curl retains an open center. |
| J003 | negative X spiral tip / adjacent turn | Keep a readable spiral | PASS | Oblique and head-on inspection and a triangle crossing test show an intact exposed tip without self-intersection at either level. |
| J004 | positive X spiral root / temple | Anchor the curl | PASS | At x=25 mm the shared section measures 85.61 square mm at full resolution and 56.98 at reduced resolution. The root is concealed. |
| J005 | positive X spiral return / cheek | Seat the outer bend | PASS | At x=44 mm the shared area is 331.64 and 268.75 square mm, respectively. It drops to zero at x=53 mm. The free curl retains an open center. |
| J006 | positive X spiral tip / adjacent turn | Keep a readable spiral | PASS | Oblique and head-on inspection and a triangle crossing test show an intact exposed tip without self-intersection at either level. |
| J007 | Leg at (-27, -23) mm / trunk | Integral support | PASS | The ankle continues into the body in one closed shell. Its section at z=29 mm is 427.87 square mm, reduced to 369.16. |
| J008 | Leg at (-27, -23) mm / platform | Plant the hoof | PASS | The 259.68 square mm pad starts at z=24.82 mm. Through the upper surface at z=25 mm the section is 271.79 square mm, reduced to 264. No lifted side. |
| J009 | Leg at (27, -23) mm / trunk | Integral support | PASS | The ankle continues into the body in one closed shell. Its section at z=29 mm is 427.87 square mm, reduced to 369.16. |
| J010 | Leg at (27, -23) mm / platform | Plant the hoof | PASS | The 259.68 square mm pad starts at z=24.82 mm. Through the upper surface at z=25 mm the section is 271.79 square mm, reduced to 264. No lifted side. |
| J011 | Leg at (-27, 36) mm / trunk | Integral support | PASS | The ankle continues into the body in one closed shell. Its section at z=29 mm is 434.3 square mm, reduced to 381.05. |
| J012 | Leg at (-27, 36) mm / platform | Plant the hoof | PASS | The 259.68 square mm pad starts at z=24.82 mm. Through the upper surface at z=25 mm the section is 271.79 square mm, reduced to 264.43. No lifted side. |
| J013 | Leg at (27, 36) mm / trunk | Integral support | PASS | The ankle continues into the body in one closed shell. Its section at z=29 mm is 434.3 square mm, reduced to 381.05. |
| J014 | Leg at (27, 36) mm / platform | Plant the hoof | PASS | The 259.68 square mm pad starts at z=24.82 mm. Through the upper surface at z=25 mm the section is 271.79 square mm, reduced to 264.43. No lifted side. |
| J015 | Belly / platform | Leave the underside raised | PASS | The center ray reaches the belly at z=35.427 mm, leaving 10.427 mm of clear space over the top in both meshes. |
| J016 | Stand foot at (-49, -59) mm / stand | Fit the top of the foot | PASS | All 466 square mm of the top seat are inside the platform footprint. The top is at z=10 mm and the lower face of the platform at z=9 mm. |
| J017 | Stand foot at (-49, -59) mm / ground | Level support | PASS | The 356.50 square mm beveled sole lies at z=0 at both resolutions. |
| J018 | Stand foot at (-49, -59) mm / matching collider | Match the floor position | PASS | A 22 by 22 mm square proxy surrounds the full sole at the same elevation and reaches the underside of the platform at z=9 mm. |
| J019 | Stand foot at (49, -59) mm / stand | Fit the top of the foot | PASS | All 466 square mm of the top seat are inside the platform footprint. The top is at z=10 mm and the lower face of the platform at z=9 mm. |
| J020 | Stand foot at (49, -59) mm / ground | Level support | PASS | The 356.50 square mm beveled sole lies at z=0 at both resolutions. |
| J021 | Stand foot at (49, -59) mm / matching collider | Match the floor position | PASS | A 22 by 22 mm square proxy surrounds the full sole at the same elevation and reaches the underside of the platform at z=9 mm. |
| J022 | Stand foot at (-49, 59) mm / stand | Fit the top of the foot | PASS | All 466 square mm of the top seat are inside the platform footprint. The top is at z=10 mm and the lower face of the platform at z=9 mm. |
| J023 | Stand foot at (-49, 59) mm / ground | Level support | PASS | The 356.50 square mm beveled sole lies at z=0 at both resolutions. |
| J024 | Stand foot at (-49, 59) mm / matching collider | Match the floor position | PASS | A 22 by 22 mm square proxy surrounds the full sole at the same elevation and reaches the underside of the platform at z=9 mm. |
| J025 | Stand foot at (49, 59) mm / stand | Fit the top of the foot | PASS | All 466 square mm of the top seat are inside the platform footprint. The top is at z=10 mm and the lower face of the platform at z=9 mm. |
| J026 | Stand foot at (49, 59) mm / ground | Level support | PASS | The 356.50 square mm beveled sole lies at z=0 at both resolutions. |
| J027 | Stand foot at (49, 59) mm / matching collider | Match the floor position | PASS | A 22 by 22 mm square proxy surrounds the full sole at the same elevation and reaches the underside of the platform at z=9 mm. |
| J028 | Animal hull / platform hull | Keep the support chain closed | PASS | The plate runs from z=9 to 25 mm. The animal hull begins at 25 and covers the projected area of all four hoof pads. This simple envelope bridges the shallow belly recess and omits the outermost curl ridges. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

後脚の付け根の曲率を直し、尾側を独立した円盤UVに変更。脚の暗い筋と背面への金属色の混入を両LODで再検査。
