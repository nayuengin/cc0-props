# Independent Adversarial 3D Review — `hina-arare-bowl`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T03:04:03.348005+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A dark lacquer footed bowl with a gold rim and gold blossom motifs, heaped with small pink, yellow, green and white rice puffs or festival sweets.
- **Summary**: A footed lacquer bowl holds an illustrated mound and 37 separately modeled rice puffs. Every puff has a supporting triangular sole. All five mesh and triangulation checks preserve these seats. The six evidence panels and the six published views give a consistent account of the shape and finish.

### Structural Review

- **fastening**: The foot, curved body and rolled lip form one continuous ceramic-like lacquered shell. Twelve bottom vertices of the mound bear on the flat interior at 17 mm. Each top puff lies on a flat triangular facet in contact with the mound. Two seats missed by a strict crossing query are within 0.000002 mm of the surface.
- **load_path**: A 9.4 mm central floor carries the mound to the annular base. The outer puffs bear on faces inclined by about 27 degrees. Their projected volume centers lie within the individual support triangles. Contact between the puffs is unnecessary for that support.
- **stability**: The projected volume center has a 31.72 mm margin in the main support hull, 31.24 mm in the reduced mesh. The 56-triangle solid exterior collider reaches the same 140 x 140 x 84 mm envelope, seats at zero and spans the contents. It simplifies the flanks by up to 6.61 mm. This is a static assembly with no simulation of loose grains.
- **material_grain_direction**: The plum flowers, reflective gold edging and smooth dark coating wrap around the bowl. Soft speckles on the four puff colors and the less reflective mound contrast with the polished body. No directional wood grain is exposed. The printed lower layer is visible through gaps between the raised pieces. The external maps match the embedded material channels.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Annular foot | PASS |
| P002 | Bowl floor and curved wall | PASS |
| P003 | Gilded lip and plum decorations | PASS |
| P004 | Textured lower mound | PASS |
| P005 | Pink puff 01 | PASS |
| P006 | Ivory puff 02 | PASS |
| P007 | Yellow puff 03 | PASS |
| P008 | Green puff 04 | PASS |
| P009 | Pink puff 05 | PASS |
| P010 | Ivory puff 06 | PASS |
| P011 | Green puff 07 | PASS |
| P012 | Green puff 08 | PASS |
| P013 | Ivory puff 09 | PASS |
| P014 | Pink puff 10 | PASS |
| P015 | Yellow puff 11 | PASS |
| P016 | Ivory puff 12 | PASS |
| P017 | Green puff 13 | PASS |
| P018 | Yellow puff 14 | PASS |
| P019 | Pink puff 15 | PASS |
| P020 | Ivory puff 16 | PASS |
| P021 | Yellow puff 17 | PASS |
| P022 | Green puff 18 | PASS |
| P023 | Pink puff 19 | PASS |
| P024 | Yellow puff 20 | PASS |
| P025 | Pink puff 21 | PASS |
| P026 | Green puff 22 | PASS |
| P027 | Ivory puff 23 | PASS |
| P028 | Pink puff 24 | PASS |
| P029 | Ivory puff 25 | PASS |
| P030 | Green puff 26 | PASS |
| P031 | Yellow puff 27 | PASS |
| P032 | Ivory puff 28 | PASS |
| P033 | Pink puff 29 | PASS |
| P034 | Green puff 30 | PASS |
| P035 | Pink puff 31 | PASS |
| P036 | Yellow puff 32 | PASS |
| P037 | Ivory puff 33 | PASS |
| P038 | Green puff 34 | PASS |
| P039 | Ivory puff 35 | PASS |
| P040 | Pink puff 36 | PASS |
| P041 | Yellow puff 37 | PASS |
| P042 | Exterior collision hull | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Foot / support plane | bear | PASS | The seat spans radii 28.65 to 32.40 mm at zero. The 7.6 mm central recess stays clear. |
| J002 | Foot / floor | carry | PASS | The foot joins the shell at a 33 mm radius. The floor reaches 17 mm above the base. |
| J003 | Outer wall / gilded lip / return | close | PASS | The return spans radii 66.25 to 69.21 mm across the crown at 53 mm height with an uninterrupted interior wall. |
| J004 | Mound / floor | seat | PASS | The lower ring sits at a radius of 29.9 mm on the 32 mm inner flat. The center rises 0.42 mm from the ring. |
| J005 | Mound / inner wall | clear | PASS | The widest section of the fill reaches a radius of 61.35 mm at 40 mm height and stays inside the wall. |
| J006 | Pink puff 01 / mound | rest | PASS | At center XY (-0.14, 0.12) mm the projected seat area is 11.44 square mm with a 1.35 mm margin. The nearest other puff or wall is 1.693 mm away. |
| J007 | Ivory puff 02 / mound | rest | PASS | At center XY (17.97, 4.88) mm the projected seat area is 11.18 square mm with a 1.35 mm margin. The nearest other puff or wall is 1.331 mm away. |
| J008 | Yellow puff 03 / mound | rest | PASS | At center XY (4.85, 17.78) mm the projected seat area is 11.34 square mm with a 1.25 mm margin. The nearest other puff or wall is 0.941 mm away. |
| J009 | Green puff 04 / mound | rest | PASS | At center XY (-13.38, 13.32) mm the projected seat area is 11.33 square mm with a 1.18 mm margin. The nearest other puff or wall is 0.941 mm away. |
| J010 | Pink puff 05 / mound | rest | PASS | At center XY (-18.08, -5.08) mm the projected seat area is 12.28 square mm with a 1.31 mm margin. The nearest other puff or wall is 0.886 mm away. |
| J011 | Ivory puff 06 / mound | rest | PASS | At center XY (-4.84, -18.13) mm the projected seat area is 11.67 square mm with a 1.28 mm margin. The nearest other puff or wall is 0.989 mm away. |
| J012 | Green puff 07 / mound | rest | PASS | At center XY (12.85, -13.24) mm the projected seat area is 11.62 square mm with a 1.23 mm margin. The nearest other puff or wall is 0.989 mm away. |
| J013 | Green puff 08 / mound | rest | PASS | At center XY (34.83, 9.16) mm the projected seat area is 11.52 square mm with a 1.44 mm margin. The nearest other puff or wall is 1.293 mm away. |
| J014 | Ivory puff 09 / mound | rest | PASS | At center XY (25.66, 25.58) mm the projected seat area is 11.69 square mm with a 1.39 mm margin. The nearest other puff or wall is 1.409 mm away. |
| J015 | Pink puff 10 / mound | rest | PASS | At center XY (9.26, 34.88) mm the projected seat area is 11.41 square mm with a 1.21 mm margin. The nearest other puff or wall is 1.432 mm away. |
| J016 | Yellow puff 11 / mound | rest | PASS | At center XY (-9.28, 35.22) mm the projected seat area is 12.25 square mm with a 1.34 mm margin. The nearest other puff or wall is 1.432 mm away. |
| J017 | Ivory puff 12 / mound | rest | PASS | At center XY (-25.84, 26.09) mm the projected seat area is 11.94 square mm with a 1.26 mm margin. The nearest other puff or wall is 0.702 mm away. |
| J018 | Green puff 13 / mound | rest | PASS | At center XY (-35.06, 9.20) mm the projected seat area is 12.20 square mm with a 1.34 mm margin. The nearest other puff or wall is 0.702 mm away. |
| J019 | Yellow puff 14 / mound | rest | PASS | At center XY (-35.13, -9.62) mm the projected seat area is 11.29 square mm with a 1.27 mm margin. The nearest other puff or wall is 0.886 mm away. |
| J020 | Pink puff 15 / mound | rest | PASS | At center XY (-26.05, -25.64) mm the projected seat area is 11.89 square mm with a 1.32 mm margin. The nearest other puff or wall is 1.434 mm away. |
| J021 | Ivory puff 16 / mound | rest | PASS | At center XY (-9.32, -34.83) mm the projected seat area is 11.95 square mm with a 1.24 mm margin. The nearest other puff or wall is 1.191 mm away. |
| J022 | Yellow puff 17 / mound | rest | PASS | At center XY (9.36, -35.34) mm the projected seat area is 11.77 square mm with a 1.29 mm margin. The nearest other puff or wall is 1.191 mm away. |
| J023 | Green puff 18 / mound | rest | PASS | At center XY (25.56, -25.82) mm the projected seat area is 11.69 square mm with a 1.42 mm margin. The nearest other puff or wall is 1.223 mm away. |
| J024 | Pink puff 19 / mound | rest | PASS | At center XY (35.07, -9.46) mm the projected seat area is 11.40 square mm with a 1.44 mm margin. The nearest other puff or wall is 1.223 mm away. |
| J025 | Yellow puff 20 / mound | rest | PASS | At center XY (54.11, 4.49) mm the projected seat area is 11.89 square mm with a 1.49 mm margin. The nearest other puff or wall is 0.958 mm away. |
| J026 | Pink puff 21 / mound | rest | PASS | At center XY (49.40, 22.82) mm the projected seat area is 11.59 square mm with a 1.17 mm margin. The nearest other puff or wall is 0.958 mm away. |
| J027 | Green puff 22 / mound | rest | PASS | At center XY (38.14, 38.19) mm the projected seat area is 11.51 square mm with a 1.18 mm margin. The nearest other puff or wall is 1.667 mm away. |
| J028 | Ivory puff 23 / mound | rest | PASS | At center XY (22.68, 49.16) mm the projected seat area is 11.59 square mm with a 1.18 mm margin. The nearest other puff or wall is 1.470 mm away. |
| J029 | Pink puff 24 / mound | rest | PASS | At center XY (4.60, 54.23) mm the projected seat area is 12.05 square mm with a 1.16 mm margin. The nearest other puff or wall is 1.292 mm away. |
| J030 | Ivory puff 25 / mound | rest | PASS | At center XY (-13.83, 52.14) mm the projected seat area is 11.43 square mm with a 1.29 mm margin. The nearest other puff or wall is 1.330 mm away. |
| J031 | Green puff 26 / mound | rest | PASS | At center XY (-31.02, 44.31) mm the projected seat area is 11.39 square mm with a 1.23 mm margin. The nearest other puff or wall is 1.864 mm away. |
| J032 | Yellow puff 27 / mound | rest | PASS | At center XY (-44.53, 30.79) mm the projected seat area is 12.15 square mm with a 1.14 mm margin. The nearest other puff or wall is 0.061 mm away. |
| J033 | Ivory puff 28 / mound | rest | PASS | At center XY (-52.83, 14.45) mm the projected seat area is 11.87 square mm with a 1.15 mm margin. The nearest other puff or wall is 0.061 mm away. |
| J034 | Pink puff 29 / mound | rest | PASS | At center XY (-54.33, -4.88) mm the projected seat area is 12.08 square mm with a 1.32 mm margin. The nearest other puff or wall is 0.505 mm away. |
| J035 | Green puff 30 / mound | rest | PASS | At center XY (-49.43, -22.54) mm the projected seat area is 12.03 square mm with a 1.15 mm margin. The nearest other puff or wall is 0.505 mm away. |
| J036 | Pink puff 31 / mound | rest | PASS | At center XY (-38.22, -38.33) mm the projected seat area is 11.96 square mm with a 1.32 mm margin. The nearest other puff or wall is 0.936 mm away. |
| J037 | Yellow puff 32 / mound | rest | PASS | At center XY (-22.93, -49.57) mm the projected seat area is 11.63 square mm with a 1.17 mm margin. The nearest other puff or wall is 0.936 mm away. |
| J038 | Ivory puff 33 / mound | rest | PASS | At center XY (-4.76, -53.94) mm the projected seat area is 11.62 square mm with a 1.22 mm margin. The nearest other puff or wall is 1.211 mm away. |
| J039 | Green puff 34 / mound | rest | PASS | At center XY (14.18, -52.14) mm the projected seat area is 11.37 square mm with a 1.39 mm margin. The nearest other puff or wall is 1.360 mm away. |
| J040 | Ivory puff 35 / mound | rest | PASS | At center XY (30.70, -44.41) mm the projected seat area is 12.20 square mm with a 1.38 mm margin. The nearest other puff or wall is 1.351 mm away. |
| J041 | Pink puff 36 / mound | rest | PASS | At center XY (44.06, -31.22) mm the projected seat area is 11.47 square mm with a 1.39 mm margin. The nearest other puff or wall is 1.351 mm away. |
| J042 | Yellow puff 37 / mound | rest | PASS | At center XY (52.39, -14.19) mm the projected seat area is 11.40 square mm with a 1.29 mm margin. The nearest other puff or wall is 1.254 mm away. |
| J043 | Collider / bowl and contents | register | PASS | Eight bottom points have a 29.93 mm support margin at the same ground plane. One convex hull covers the filled bowl. |
| J044 | Main / reduced geometry | preserve | PASS | The 1982 and 1560 triangle meshes each contain 39 closed shells. There are no self-intersections or inverted normals. Both UV channels have zero collapsed or overlapping faces with either FBX diagonal. The worst seating discrepancy across the 37 soles is below 0.000004 mm. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
