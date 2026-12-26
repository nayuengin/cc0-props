# Independent Adversarial 3D Review — `setsubun-soybeans`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T05:13:13.151473+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=1`
- **Blind Identification**: A small pile of pale golden beans, likely roasted soybeans. The dark short scars on several of the rounded seeds are visible along one side.
- **Summary**: Twenty-four rounded seeds form a low three-tier stack. All 15 floor contacts and 36 inter-seed contacts persist through the 1,920-triangle GLB and FBX and the 1,536-triangle LOD1. Each seed is a closed outward-facing solid. Sections and isolated underside views explain the gaps between the contact points. Both UV sets have positive area and zero overlap on both FBX diagonals and in GLB. Reimport images and measured dimensions agree. The overhead spacing is unusually regular.

### Structural Review

- **fastening**: Each seed rests freely on a flat base or in the pocket between four seeds. I measured all nine pockets at both detail levels. The largest separation at a bearing is below 0.000002 mm. No crossing of skins, buried hardware or continuous coincident surface is needed.
- **load_path**: The two upper seeds bear on the seven middle seeds, which transfer load through 28 separate contacts to the bottom layer. All 15 seeds in that layer have their own flat footprint at zero height.
- **stability**: Every seed center projected inside its own support polygon with over 0.55 mm clearance at the bottom and over 1.98 mm in both upper tiers, assuming uniform density. The combined center projects 10.29 mm inside the base hull. The closed 62-triangle proxy reaches the same zero plane and top. Its envelope bridges the small gaps in this 56.52 mm wide group.
- **material_grain_direction**: The skins have fine mottling, a darker lengthwise hilum on visible sides and a soft nonmetallic response. The marks turn with the seeds. The six 1024-square images agree with the embedded base color, normal and packed surface channels, including the inverse roughness in smoothness.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Base seed 01 | PASS |
| P002 | Base seed 02 | PASS |
| P003 | Base seed 03 | PASS |
| P004 | Base seed 04 | PASS |
| P005 | Base seed 05 | PASS |
| P006 | Base seed 06 | PASS |
| P007 | Base seed 07 | PASS |
| P008 | Base seed 08 | PASS |
| P009 | Base seed 09 | PASS |
| P010 | Base seed 10 | PASS |
| P011 | Base seed 11 | PASS |
| P012 | Base seed 12 | PASS |
| P013 | Base seed 13 | PASS |
| P014 | Base seed 14 | PASS |
| P015 | Base seed 15 | PASS |
| P016 | Middle seed 16 | PASS |
| P017 | Middle seed 17 | PASS |
| P018 | Middle seed 18 | PASS |
| P019 | Middle seed 19 | PASS |
| P020 | Middle seed 20 | PASS |
| P021 | Middle seed 21 | PASS |
| P022 | Middle seed 22 | PASS |
| P023 | Crown seed 23 | PASS |
| P024 | Crown seed 24 | PASS |
| P025 | Convex group collision shell | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Seed 01 / floor | Flat resting patch | PASS | Ground at 0 mm. The pad spans 4.65 square mm in both full exports and approximately 3.29 square mm in LOD1. |
| J002 | Seed 02 / floor | Flat resting patch | PASS | Ground at 0 mm. The pad spans 4.65 square mm in both full exports and approximately 3.29 square mm in LOD1. |
| J003 | Seed 03 / floor | Flat resting patch | PASS | Ground at 0 mm. The pad spans 4.65 square mm in both full exports and approximately 3.29 square mm in LOD1. |
| J004 | Seed 04 / floor | Flat resting patch | PASS | Ground at 0 mm. The pad spans 4.65 square mm in both full exports and approximately 3.29 square mm in LOD1. |
| J005 | Seed 05 / floor | Flat resting patch | PASS | Ground at 0 mm. The pad spans 4.65 square mm in both full exports and approximately 3.29 square mm in LOD1. |
| J006 | Seed 06 / floor | Flat resting patch | PASS | Ground at 0 mm. The pad spans 4.65 square mm in both full exports and approximately 3.29 square mm in LOD1. |
| J007 | Seed 07 / floor | Flat resting patch | PASS | Ground at 0 mm. The pad spans 4.65 square mm in both full exports and approximately 3.29 square mm in LOD1. |
| J008 | Seed 08 / floor | Flat resting patch | PASS | Ground at 0 mm. The pad spans 4.65 square mm in both full exports and approximately 3.29 square mm in LOD1. |
| J009 | Seed 09 / floor | Flat resting patch | PASS | Ground at 0 mm. The pad spans 4.65 square mm in both full exports and approximately 3.29 square mm in LOD1. |
| J010 | Seed 10 / floor | Flat resting patch | PASS | Ground at 0 mm. The pad spans 4.65 square mm in both full exports and approximately 3.29 square mm in LOD1. |
| J011 | Seed 11 / floor | Flat resting patch | PASS | Ground at 0 mm. The pad spans 4.65 square mm in both full exports and approximately 3.29 square mm in LOD1. |
| J012 | Seed 12 / floor | Flat resting patch | PASS | Ground at 0 mm. The pad spans 4.65 square mm in both full exports and approximately 3.29 square mm in LOD1. |
| J013 | Seed 13 / floor | Flat resting patch | PASS | Ground at 0 mm. The pad spans 4.65 square mm in both full exports and approximately 3.29 square mm in LOD1. |
| J014 | Seed 14 / floor | Flat resting patch | PASS | Ground at 0 mm. The pad spans 4.65 square mm in both full exports and approximately 3.29 square mm in LOD1. |
| J015 | Seed 15 / floor | Flat resting patch | PASS | Ground at 0 mm. The pad spans 4.65 square mm in both full exports and approximately 3.29 square mm in LOD1. |
| J016 | Seed 16 / seed 01 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.00 mm to the support boundary from the upper seed center in GLB. |
| J017 | Seed 16 / seed 02 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.00 mm to the support boundary from the upper seed center in GLB. |
| J018 | Seed 16 / seed 06 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.00 mm to the support boundary from the upper seed center in GLB. |
| J019 | Seed 16 / seed 07 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.00 mm to the support boundary from the upper seed center in GLB. |
| J020 | Seed 17 / seed 02 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.03 mm to the support boundary from the upper seed center in GLB. |
| J021 | Seed 17 / seed 03 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.03 mm to the support boundary from the upper seed center in GLB. |
| J022 | Seed 17 / seed 07 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.03 mm to the support boundary from the upper seed center in GLB. |
| J023 | Seed 17 / seed 08 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.03 mm to the support boundary from the upper seed center in GLB. |
| J024 | Seed 18 / seed 03 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.10 mm to the support boundary from the upper seed center in GLB. |
| J025 | Seed 18 / seed 04 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.10 mm to the support boundary from the upper seed center in GLB. |
| J026 | Seed 18 / seed 08 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.10 mm to the support boundary from the upper seed center in GLB. |
| J027 | Seed 18 / seed 09 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.10 mm to the support boundary from the upper seed center in GLB. |
| J028 | Seed 19 / seed 04 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.03 mm to the support boundary from the upper seed center in GLB. |
| J029 | Seed 19 / seed 05 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.03 mm to the support boundary from the upper seed center in GLB. |
| J030 | Seed 19 / seed 09 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.03 mm to the support boundary from the upper seed center in GLB. |
| J031 | Seed 19 / seed 10 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.03 mm to the support boundary from the upper seed center in GLB. |
| J032 | Seed 20 / seed 06 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.18 mm to the support boundary from the upper seed center in GLB. |
| J033 | Seed 20 / seed 07 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.18 mm to the support boundary from the upper seed center in GLB. |
| J034 | Seed 20 / seed 11 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.18 mm to the support boundary from the upper seed center in GLB. |
| J035 | Seed 20 / seed 12 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.18 mm to the support boundary from the upper seed center in GLB. |
| J036 | Seed 21 / seed 07 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 1.99 mm to the support boundary from the upper seed center in GLB. |
| J037 | Seed 21 / seed 08 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 1.99 mm to the support boundary from the upper seed center in GLB. |
| J038 | Seed 21 / seed 12 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 1.99 mm to the support boundary from the upper seed center in GLB. |
| J039 | Seed 21 / seed 13 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 1.99 mm to the support boundary from the upper seed center in GLB. |
| J040 | Seed 22 / seed 08 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.06 mm to the support boundary from the upper seed center in GLB. |
| J041 | Seed 22 / seed 09 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.06 mm to the support boundary from the upper seed center in GLB. |
| J042 | Seed 22 / seed 13 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.06 mm to the support boundary from the upper seed center in GLB. |
| J043 | Seed 22 / seed 14 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.06 mm to the support boundary from the upper seed center in GLB. |
| J044 | Seed 23 / seed 16 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.29 mm to the support boundary from the upper seed center in GLB. |
| J045 | Seed 23 / seed 17 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.29 mm to the support boundary from the upper seed center in GLB. |
| J046 | Seed 23 / seed 20 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.29 mm to the support boundary from the upper seed center in GLB. |
| J047 | Seed 23 / seed 21 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.29 mm to the support boundary from the upper seed center in GLB. |
| J048 | Seed 24 / seed 17 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.31 mm to the support boundary from the upper seed center in GLB. |
| J049 | Seed 24 / seed 18 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.31 mm to the support boundary from the upper seed center in GLB. |
| J050 | Seed 24 / seed 21 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.31 mm to the support boundary from the upper seed center in GLB. |
| J051 | Seed 24 / seed 22 | One of four gravity contacts | PASS | The skins meet within 0.000002 mm in both detail levels. This pocket leaves 2.31 mm to the support boundary from the upper seed center in GLB. |
| J052 | Convex shell / floor | Group collision footprint | PASS | The actual bottom face occupies 926.23 square mm at 0 mm. The proxy top is 17.22 mm high. |

### Findings

- **S3-01 [S3]** — `Overhead view of the floor layer`
  - *Observed*: All fifteen bases align in three parallel rows of five. Centers are 10.56 to 11.24 mm apart along the rows and 8.78 to 9.26 mm apart across them.
  - *Impact*: The straight edges give this small heap a carefully arranged look from above.
  - *Fix*: For a looser scatter, offset the exposed rear corner seed that carries no upper contact. Retain its flat sole and recheck the outer envelope.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T14:45:30+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A pile of dry tan soybeans with dark seed scars, plus a loose bean to the right.
- **Summary**: Three layers of dry soybeans and a loose seed. Each upper bean rests in a pocket between four lower beans. The small dark hila, irregular rounded bodies and warm dry surface survive back, underside, untextured, grayscale and repeated distant views. No exposed breaks at the stacked contacts.

### Structural Review

- **fastening**: Loose solids. Fifteen flat spots touch the plane. No stems or joining hardware. The separate bean 14 is 4.50550 mm from the group by nearest vertex to face in both meshes.
- **load_path**: Two top beans bear on four middle beans each. Each of the seven middle beans bears on four of the fourteen grouped bottom beans. All 36 interfaces checked by clipping opposing projected triangles and minimizing vertical clearance over each overlap. Eleven edge hits at pairs 9/18 and 10/19 resolve to rounding at the same contact points. Extreme signed gaps across both meshes -0.000000472 to +0.00000127 mm.
- **stability**: Uniform solid centroids lie inside each local support footprint in both meshes. The aggregate projected centroid has 10.48941 / 10.48978 mm clearance to the floor contact hull boundary. An auxiliary static force and moment balance with nonnegative vertical forces succeeds for the main mesh with vertical reactions alone. LOD1 requires some lateral reaction in this model, infeasible with lateral components limited to 0 or 1% of vertical, feasible at 5% with residual below 6e-13. This assesses possible support paths only, without a friction or motion simulation.
- **material_grain_direction**: Dry lightly mottled skin with individual oriented dark seed scars. All 24 inspected in isolation and assembled. Some shortening or bending at reduced detail, most apparent on isolated 5 and 19. The bend on 5 is largely occluded by its neighbor. The visible marks remain continuous at use distance. No metal flecks, unrelated colors or directional wood grain.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0 | Base bean 0, skin and hilum, 80 / 64 triangles | PASS |
| 1 | Base bean 1, skin and hilum, 80 / 64 triangles | PASS |
| 2 | Base bean 2, skin and hilum, 80 / 64 triangles | PASS |
| 3 | Base bean 3, skin and hilum, 80 / 64 triangles | PASS |
| 4 | Base bean 4, skin and hilum, 80 / 64 triangles | PASS |
| 5 | Base bean 5, skin and hilum, 80 / 64 triangles | PASS |
| 6 | Base bean 6, skin and hilum, 80 / 64 triangles | PASS |
| 7 | Base bean 7, skin and hilum, 80 / 64 triangles | PASS |
| 8 | Base bean 8, skin and hilum, 80 / 64 triangles | PASS |
| 9 | Base bean 9, skin and hilum, 80 / 64 triangles | PASS |
| 10 | Base bean 10, skin and hilum, 80 / 64 triangles | PASS |
| 11 | Base bean 11, skin and hilum, 80 / 64 triangles | PASS |
| 12 | Base bean 12, skin and hilum, 80 / 64 triangles | PASS |
| 13 | Base bean 13, skin and hilum, 80 / 64 triangles | PASS |
| 14 | Loose bean 14, skin and hilum, 80 / 64 triangles | PASS |
| 15 | Middle bean 15, skin and hilum, 80 / 64 triangles | PASS |
| 16 | Middle bean 16, skin and hilum, 80 / 64 triangles | PASS |
| 17 | Middle bean 17, skin and hilum, 80 / 64 triangles | PASS |
| 18 | Middle bean 18, skin and hilum, 80 / 64 triangles | PASS |
| 19 | Middle bean 19, skin and hilum, 80 / 64 triangles | PASS |
| 20 | Middle bean 20, skin and hilum, 80 / 64 triangles | PASS |
| 21 | Middle bean 21, skin and hilum, 80 / 64 triangles | PASS |
| 22 | Top bean 22, skin and hilum, 80 / 64 triangles | PASS |
| 23 | Top bean 23, skin and hilum, 80 / 64 triangles | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0 on floor | flat seat | PASS | Z=0, 9 / 5 vertices. Footprint approximately 4.65 / 3.29 mm2. Own center margin 0.9825 / 0.7121 mm. |
| J02 | 1 on floor | flat seat | PASS | Z=0, 9 / 5 vertices. Footprint approximately 4.65 / 3.29 mm2. Own center margin 0.8041 / 0.5793 mm. |
| J03 | 2 on floor | flat seat | PASS | Z=0, 9 / 5 vertices. Footprint approximately 4.65 / 3.29 mm2. Own center margin 0.922 / 0.6591 mm. |
| J04 | 3 on floor | flat seat | PASS | Z=0, 9 / 5 vertices. Footprint approximately 4.65 / 3.29 mm2. Own center margin 0.8994 / 0.6686 mm. |
| J05 | 4 on floor | flat seat | PASS | Z=0, 9 / 5 vertices. Footprint approximately 4.65 / 3.29 mm2. Own center margin 0.8529 / 0.5665 mm. |
| J06 | 5 on floor | flat seat | PASS | Z=0, 9 / 5 vertices. Footprint approximately 4.65 / 3.29 mm2. Own center margin 0.801 / 0.5702 mm. |
| J07 | 6 on floor | flat seat | PASS | Z=0, 9 / 5 vertices. Footprint approximately 4.65 / 3.29 mm2. Own center margin 0.8872 / 0.6827 mm. |
| J08 | 7 on floor | flat seat | PASS | Z=0, 9 / 5 vertices. Footprint approximately 4.65 / 3.29 mm2. Own center margin 0.8608 / 0.6882 mm. |
| J09 | 8 on floor | flat seat | PASS | Z=0, 9 / 5 vertices. Footprint approximately 4.65 / 3.29 mm2. Own center margin 0.8813 / 0.6347 mm. |
| J10 | 9 on floor | flat seat | PASS | Z=0, 9 / 5 vertices. Footprint approximately 4.65 / 3.29 mm2. Own center margin 0.954 / 0.6791 mm. |
| J11 | 10 on floor | flat seat | PASS | Z=0, 9 / 5 vertices. Footprint approximately 4.65 / 3.29 mm2. Own center margin 0.9529 / 0.676 mm. |
| J12 | 11 on floor | flat seat | PASS | Z=0, 9 / 5 vertices. Footprint approximately 4.65 / 3.29 mm2. Own center margin 0.9237 / 0.654 mm. |
| J13 | 12 on floor | flat seat | PASS | Z=0, 9 / 5 vertices. Footprint approximately 4.65 / 3.29 mm2. Own center margin 0.8531 / 0.611 mm. |
| J14 | 13 on floor | flat seat | PASS | Z=0, 9 / 5 vertices. Footprint approximately 4.65 / 3.29 mm2. Own center margin 0.9478 / 0.676 mm. |
| J15 | 14 on floor | flat seat | PASS | Z=0, 9 / 5 vertices. Footprint approximately 4.65 / 3.29 mm2. Own center margin 0.7952 / 0.5585 mm. |
| J16 | 15 on 0 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 1.99869 / 1.99903 mm. |
| J17 | 15 on 1 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 1.99869 / 1.99903 mm. |
| J18 | 15 on 5 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 1.99869 / 1.99903 mm. |
| J19 | 15 on 6 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 1.99869 / 1.99903 mm. |
| J20 | 16 on 1 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.02909 / 2.03009 mm. |
| J21 | 16 on 2 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.02909 / 2.03009 mm. |
| J22 | 16 on 6 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.02909 / 2.03009 mm. |
| J23 | 16 on 7 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.02909 / 2.03009 mm. |
| J24 | 17 on 2 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.10356 / 2.10251 mm. |
| J25 | 17 on 3 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.10356 / 2.10251 mm. |
| J26 | 17 on 7 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.10356 / 2.10251 mm. |
| J27 | 17 on 8 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.10356 / 2.10251 mm. |
| J28 | 18 on 3 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.02996 / 2.0291 mm. |
| J29 | 18 on 4 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.02996 / 2.0291 mm. |
| J30 | 18 on 8 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.02996 / 2.0291 mm. |
| J31 | 18 on 9 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.02996 / 2.0291 mm. |
| J32 | 19 on 5 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.18113 / 2.17999 mm. |
| J33 | 19 on 6 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.18113 / 2.17999 mm. |
| J34 | 19 on 10 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.18113 / 2.17999 mm. |
| J35 | 19 on 11 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.18113 / 2.17999 mm. |
| J36 | 20 on 6 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 1.98506 / 1.98413 mm. |
| J37 | 20 on 7 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 1.98506 / 1.98413 mm. |
| J38 | 20 on 11 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 1.98506 / 1.98413 mm. |
| J39 | 20 on 12 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 1.98506 / 1.98413 mm. |
| J40 | 21 on 7 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.0596 / 2.0577 mm. |
| J41 | 21 on 8 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.0596 / 2.0577 mm. |
| J42 | 21 on 12 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.0596 / 2.0577 mm. |
| J43 | 21 on 13 | seed to seed contact | PASS | Z about 6.1374 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.0596 / 2.0577 mm. |
| J44 | 22 on 15 | seed to seed contact | PASS | Z about 11.001 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.29234 / 2.29425 mm. |
| J45 | 22 on 16 | seed to seed contact | PASS | Z about 11.001 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.29234 / 2.29425 mm. |
| J46 | 22 on 19 | seed to seed contact | PASS | Z about 11.001 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.29234 / 2.29425 mm. |
| J47 | 22 on 20 | seed to seed contact | PASS | Z about 11.001 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.29234 / 2.29425 mm. |
| J48 | 23 on 16 | seed to seed contact | PASS | Z about 11.001 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.311 / 2.31101 mm. |
| J49 | 23 on 17 | seed to seed contact | PASS | Z about 11.001 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.311 / 2.31101 mm. |
| J50 | 23 on 20 | seed to seed contact | PASS | Z about 11.001 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.311 / 2.31101 mm. |
| J51 | 23 on 21 | seed to seed contact | PASS | Z about 11.001 mm. Gap magnitude under 0.0000013 mm in both meshes. Four supports enclose own center by 2.311 / 2.31101 mm. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

並びが規則的に見えた端の一粒を回転させ、山から離して配置。両段の接点36か所を照合。
