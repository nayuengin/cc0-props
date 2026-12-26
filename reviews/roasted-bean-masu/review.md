# Independent Adversarial 3D Review — `roasted-bean-masu`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T02:23:38.832618+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=0`
- **Blind Identification**: A square Japanese wooden measuring cup or masu with finger-jointed corners and a heaped serving of golden soybeans.
- **Summary**: The finger-jointed box, grain alignment and floor bearing hold up in the close views. The heaped surface loses the separation of individual beans and one FBX quad can fold on triangulation. The 1,992-triangle full mesh and 1,376-triangle LOD have two closed components and no zero-area or overlapping UV faces on either channel. Reimport views retain the mound and the finger pattern.

### Structural Review

- **fastening**: End-grain bands alternate at each exterior corner. Small offsets and top and bottom bevels support the joint pattern. The wood is a continuous closed mesh. The fill is a second closed solid resting on the interior floor.
- **load_path**: The lower perimeter of the fill rests at 8 mm on the wooden floor. The floor runs continuously to the four walls. Only the bottom bearing touches the wood in the triangle tests.
- **stability**: The visible support spans the square base at height zero. The projected volume center has 41.60 mm of margin. The collision shape has the same floor plane and 99.6 percent support intersection over union.
- **material_grain_direction**: The broad panels follow the horizontal board lengths. Darker end grain alternates between adjacent faces at all four corners. Seed tones vary with pale hilum outlines, but the skins run into straight cell sides at close range. All six texture files agree with the embedded channel data.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Front panel | PASS |
| P002 | Back panel | PASS |
| P003 | Left panel | PASS |
| P004 | Right panel | PASS |
| P005 | Beveled rim and floor | PASS |
| P006 | Collision hull | PASS |
| P007 | Exposed bean mound | FAIL F1 |
| P008 | Right edge of fill in both FBX files | FAIL F2 |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Front left / adjacent boards | Finger joint | PASS | Seven alternating end and side bands meet around the corner. The rim and lower bevel remain closed through the transition. |
| J002 | Front right / adjacent boards | Finger joint | PASS | Seven alternating end and side bands meet around the corner. The rim and lower bevel remain closed through the transition. |
| J003 | Back left / adjacent boards | Finger joint | PASS | Seven alternating end and side bands meet around the corner. The rim and lower bevel remain closed through the transition. |
| J004 | Back right / adjacent boards | Finger joint | PASS | Seven alternating end and side bands meet around the corner. The rim and lower bevel remain closed through the transition. |
| J005 | Floor / walls | Joined shell | PASS | An 8 mm floor and approximately 8 mm walls enclose a 69 mm opening. No exterior gap appears at the bottom bevel. |
| J006 | Floor / ground | Broad support | PASS | A continuous bottom at zero height supports the projected center well inside the bevel. |
| J007 | Fill / floor | Gravity contact | PASS | Sixteen bottom vertices reach the 8 mm floor across a span of 64.58 mm. Contact tests find no side-wall penetration. |
| J008 | Exposed seeds / neighboring seeds | Loose stacked shapes | FAIL F1 | The 85 local peaks join in a continuous polygonal patch without sufficient separation along the outer row. |
| J009 | Right fill edge / adjoining surface | Stable triangulation | FAIL F2 | Changing the FBX quad diagonal reverses face-to-normal alignment on one visible triangle. |
| J010 | Collision mesh / assembled box | Approximate the loaded silhouette | PASS | The 50-triangle hull maintains the support, 70 mm peak and box perimeter. The maximum sampled outward plane error is 0.68 mm. |

### Findings

- **F1 [S2]** — `Bean surface in the top view and close-ups 1 and 3`
  - *Observed*: The mound reads as one continuous honeycomb. The centers carry seed marks, but adjacent angular sides run into common walls. Several cells stretch toward the rim and end in a flat brown strip. The upper faces above the 44.5 mm skirt form a continuous patch across 92.62 percent of the opening, with no intervening holes or downward returns on the bean edges in either detail level.
  - *Impact*: Several of the exposed beans read as columns fused to their neighbors, especially along the inner rim and from above. The marks alone do not explain the shape of loose roasted beans.
  - *Fix*: Keep the concealed fill. Round the exposed shoulders back under selected beans, introduce irregular small recesses and partial overlaps supported by the mound, and remove the flat strip at the rim. Recheck the top and grazing views of each corner in both detail levels.
- **F2 [S2]** — `Inner right edge of the fill near (33.38, -21.04, 48.00) mm, FBX polygon 1152 and LOD polygon 958, zero-based`
  - *Observed*: One warped quad remains in each FBX. Splitting corners 0 to 2 gives a 3.00 square mm triangle with geometric normal dot stored normal of -0.0516 at all three corners. A projection looking from the positive Y and Z side exposes this triangle through the opening. The other diagonal used by the GLB gives positive dots of 0.976 and 0.861.
  - *Impact*: A reader using the first diagonal creates a folded sliver with shading facing away from its surface. The local contour differs from the GLB in a close view.
  - *Fix*: Resolve this quad into explicit triangles using the GLB diagonal, or rebuild the edge during the fill revision. Verify agreement between face and corner normals on the final FBX triangles for both detail levels.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T02:53:09.226937+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A square Japanese wooden measuring box with interlocking corner joints and a mound of roasted soybeans.
- **Summary**: The alternating end grain and small hilum marks make the box and beans recognizable at this scale. The 2,000-triangle GLB and FBX and the 1,578-triangle lower mesh retain 62 closed shells. Both triangulations of each FBX were checked. No reversed shading normals, zero-area UVs or positive-area overlaps in either channel were found. The reimport views preserve the raised mound, the lip and the corner pattern.

### Structural Review

- **fastening**: The base, four walls and alternating corner fingers form one continuous solid. The fill rests on the inside floor. Sixty separate closed beans touch its profiled upper surface. The walls confine the contents without any bean extending through a wall.
- **load_path**: Each bean bears on the modeled fill. Intersecting the horizontal projections of the opposing triangles and evaluating vertical separation at the clipped vertices gives a maximum absolute seating error below 0.000003 mm in every export. The fill bears at 8 mm above the ground plane.
- **stability**: The flat base has a 41.63 mm support margin about the uniform-density centroid projection. The 52-triangle convex collision proxy also rests on the ground with 99.6 percent footprint overlap by intersection over union. It smooths the relief of the mound.
- **material_grain_direction**: Horizontal pale grain on all four long faces stops at darker end-grain tabs. The narrow exposed rim stays distinct from the warm speckled beans. The six 1024-pixel maps agree with the export packing, including the roughness conversion to smoothness.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Inset floor and bevel | PASS |
| P002 | Front wall and rim | PASS |
| P003 | Right wall and rim | PASS |
| P004 | Rear wall and rim | PASS |
| P005 | Left wall and rim | PASS |
| P006 | Profiled interior bean bed | PASS |
| P007 | Bean 01 | PASS |
| P008 | Bean 02 | PASS |
| P009 | Bean 03 | PASS |
| P010 | Bean 04 | PASS |
| P011 | Bean 05 | PASS |
| P012 | Bean 06 | PASS |
| P013 | Bean 07 | PASS |
| P014 | Bean 08 | PASS |
| P015 | Bean 09 | PASS |
| P016 | Bean 10 | PASS |
| P017 | Bean 11 | PASS |
| P018 | Bean 12 | PASS |
| P019 | Bean 13 | PASS |
| P020 | Bean 14 | PASS |
| P021 | Bean 15 | PASS |
| P022 | Bean 16 | PASS |
| P023 | Bean 17 | PASS |
| P024 | Bean 18 | PASS |
| P025 | Bean 19 | PASS |
| P026 | Bean 20 | PASS |
| P027 | Bean 21 | PASS |
| P028 | Bean 22 | PASS |
| P029 | Bean 23 | PASS |
| P030 | Bean 24 | PASS |
| P031 | Bean 25 | PASS |
| P032 | Bean 26 | PASS |
| P033 | Bean 27 | PASS |
| P034 | Bean 28 | PASS |
| P035 | Bean 29 | PASS |
| P036 | Bean 30 | PASS |
| P037 | Bean 31 | PASS |
| P038 | Bean 32 | PASS |
| P039 | Bean 33 | PASS |
| P040 | Bean 34 | PASS |
| P041 | Bean 35 | PASS |
| P042 | Bean 36 | PASS |
| P043 | Bean 37 | PASS |
| P044 | Bean 38 | PASS |
| P045 | Bean 39 | PASS |
| P046 | Bean 40 | PASS |
| P047 | Bean 41 | PASS |
| P048 | Bean 42 | PASS |
| P049 | Bean 43 | PASS |
| P050 | Bean 44 | PASS |
| P051 | Bean 45 | PASS |
| P052 | Bean 46 | PASS |
| P053 | Bean 47 | PASS |
| P054 | Bean 48 | PASS |
| P055 | Bean 49 | PASS |
| P056 | Bean 50 | PASS |
| P057 | Bean 51 | PASS |
| P058 | Bean 52 | PASS |
| P059 | Bean 53 | PASS |
| P060 | Bean 54 | PASS |
| P061 | Bean 55 | PASS |
| P062 | Bean 56 | PASS |
| P063 | Bean 57 | PASS |
| P064 | Bean 58 | PASS |
| P065 | Bean 59 | PASS |
| P066 | Bean 60 | PASS |
| P067 | Convex collision proxy | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Front wall / floor | integral corner | PASS | Continuous transition to an 8 mm base with an inside chamfer at the floor. |
| J002 | Right wall / floor | integral corner | PASS | Continuous transition to an 8 mm base with an inside chamfer at the floor. |
| J003 | Rear wall / floor | integral corner | PASS | Continuous transition to an 8 mm base with an inside chamfer at the floor. |
| J004 | Left wall / floor | integral corner | PASS | Continuous transition to an 8 mm base with an inside chamfer at the floor. |
| J005 | Front right wall ends | finger joint | PASS | Seven alternating bands read through adjacent faces. The welded shell closes along the corner and cap. |
| J006 | Rear right wall ends | finger joint | PASS | Seven alternating bands read through adjacent faces. The welded shell closes along the corner and cap. |
| J007 | Rear left wall ends | finger joint | PASS | Seven alternating bands read through adjacent faces. The welded shell closes along the corner and cap. |
| J008 | Front left wall ends | finger joint | PASS | Seven alternating bands read through adjacent faces. The welded shell closes along the corner and cap. |
| J009 | Box / ground | support | PASS | The bottom face starts at zero. The outer bevel leaves a broad square landing. |
| J010 | Fill / floor | seat | PASS | The lower perimeter rests at 8 mm. The center is relieved and does not occupy the floor. |
| J011 | Fill / walls | contain | PASS | The fill reaches 34.08 mm from the center within walls at 34.50 mm. |
| J012 | Bean 01 / fill | surface contact | PASS | Contact at (-27.41, -25.98, 50.08) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J013 | Bean 02 / fill | surface contact | PASS | Contact at (-21.17, -25.40, 53.09) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J014 | Bean 03 / fill | surface contact | PASS | Contact at (-11.07, -26.52, 55.77) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J015 | Bean 04 / fill | surface contact | PASS | Contact at (-3.12, -28.05, 55.27) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J016 | Bean 05 / fill | surface contact | PASS | Contact at (5.96, -27.26, 55.59) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J017 | Bean 06 / fill | surface contact | PASS | Contact at (10.74, -29.67, 54.59) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J018 | Bean 07 / fill | surface contact | PASS | Contact at (18.19, -27.72, 53.07) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J019 | Bean 08 / fill | surface contact | PASS | Contact at (28.65, -28.65, 48.34) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J020 | Bean 09 / fill | surface contact | PASS | Contact at (-26.65, -16.96, 54.16) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J021 | Bean 10 / fill | surface contact | PASS | Contact at (-16.74, -22.14, 55.80) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J022 | Bean 11 / fill | surface contact | PASS | Contact at (-10.09, -17.91, 59.40) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J023 | Bean 12 / fill | surface contact | PASS | Contact at (-0.92, -18.21, 59.28) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J024 | Bean 13 / fill | surface contact | PASS | Contact at (7.57, -18.92, 58.99) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J025 | Bean 14 / fill | surface contact | PASS | Contact at (17.17, -19.21, 56.86) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J026 | Bean 15 / fill | surface contact | PASS | Contact at (23.54, -19.20, 54.87) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J027 | Bean 16 / fill | surface contact | PASS | Contact at (-27.28, -10.34, 55.03) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J028 | Bean 17 / fill | surface contact | PASS | Contact at (-22.00, -13.59, 57.06) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J029 | Bean 18 / fill | surface contact | PASS | Contact at (-11.78, -10.65, 60.62) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J030 | Bean 19 / fill | surface contact | PASS | Contact at (-3.50, -11.66, 60.83) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J031 | Bean 20 / fill | surface contact | PASS | Contact at (2.72, -13.04, 60.65) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J032 | Bean 21 / fill | surface contact | PASS | Contact at (13.09, -9.24, 60.39) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J033 | Bean 22 / fill | surface contact | PASS | Contact at (21.42, -14.66, 57.11) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J034 | Bean 23 / fill | surface contact | PASS | Contact at (29.63, -8.63, 54.02) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J035 | Bean 24 / fill | surface contact | PASS | Contact at (-26.88, -1.52, 56.38) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J036 | Bean 25 / fill | surface contact | PASS | Contact at (-19.29, -3.03, 59.26) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J037 | Bean 26 / fill | surface contact | PASS | Contact at (-9.80, -6.70, 61.47) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J038 | Bean 27 / fill | surface contact | PASS | Contact at (-1.30, -4.31, 61.77) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J039 | Bean 28 / fill | surface contact | PASS | Contact at (8.72, -2.97, 61.95) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J040 | Bean 29 / fill | surface contact | PASS | Contact at (16.34, -1.85, 60.33) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J041 | Bean 30 / fill | surface contact | PASS | Contact at (26.05, -4.90, 56.38) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J042 | Bean 31 / fill | surface contact | PASS | Contact at (-27.83, 6.50, 55.24) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J043 | Bean 32 / fill | surface contact | PASS | Contact at (-22.40, 3.98, 58.17) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J044 | Bean 33 / fill | surface contact | PASS | Contact at (-10.85, 3.03, 61.89) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J045 | Bean 34 / fill | surface contact | PASS | Contact at (-2.77, 1.86, 62.09) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J046 | Bean 35 / fill | surface contact | PASS | Contact at (4.59, 1.07, 62.19) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J047 | Bean 36 / fill | surface contact | PASS | Contact at (14.80, 5.08, 60.40) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J048 | Bean 37 / fill | surface contact | PASS | Contact at (20.25, 1.72, 59.13) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J049 | Bean 38 / fill | surface contact | PASS | Contact at (27.42, 5.36, 55.60) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J050 | Bean 39 / fill | surface contact | PASS | Contact at (-25.20, 13.18, 55.76) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J051 | Bean 40 / fill | surface contact | PASS | Contact at (-19.23, 13.36, 57.95) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J052 | Bean 41 / fill | surface contact | PASS | Contact at (-6.77, 11.79, 60.81) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J053 | Bean 42 / fill | surface contact | PASS | Contact at (-0.35, 11.59, 60.84) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J054 | Bean 43 / fill | surface contact | PASS | Contact at (7.90, 10.90, 60.92) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J055 | Bean 44 / fill | surface contact | PASS | Contact at (19.01, 11.98, 58.20) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J056 | Bean 45 / fill | surface contact | PASS | Contact at (26.74, 13.42, 54.92) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J057 | Bean 46 / fill | surface contact | PASS | Contact at (-29.09, 21.62, 50.98) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J058 | Bean 47 / fill | surface contact | PASS | Contact at (-20.86, 21.37, 54.83) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J059 | Bean 48 / fill | surface contact | PASS | Contact at (-11.21, 20.94, 58.01) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J060 | Bean 49 / fill | surface contact | PASS | Contact at (-3.20, 18.71, 59.08) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J061 | Bean 50 / fill | surface contact | PASS | Contact at (4.76, 19.54, 58.74) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J062 | Bean 51 / fill | surface contact | PASS | Contact at (14.59, 18.67, 57.89) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J063 | Bean 52 / fill | surface contact | PASS | Contact at (18.52, 22.02, 55.29) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J064 | Bean 53 / fill | surface contact | PASS | Contact at (26.86, 17.82, 53.70) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J065 | Bean 54 / fill | surface contact | PASS | Contact at (-23.54, 27.64, 51.43) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J066 | Bean 55 / fill | surface contact | PASS | Contact at (-13.92, 30.45, 53.28) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J067 | Bean 56 / fill | surface contact | PASS | Contact at (-8.24, 28.62, 55.03) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J068 | Bean 57 / fill | surface contact | PASS | Contact at (-1.23, 29.27, 54.77) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J069 | Bean 58 / fill | surface contact | PASS | Contact at (8.62, 30.90, 54.10) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J070 | Bean 59 / fill | surface contact | PASS | Contact at (16.56, 27.39, 53.71) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J071 | Bean 60 / fill | surface contact | PASS | Contact at (26.15, 26.39, 50.57) mm in the full mesh. The reduced mesh retains the seat. No through-cut into adjacent beans. |
| J072 | Proxy / footprint | match support | PASS | Co-grounded with the visible base. The footprint differs by less than 0.68 mm at the boundary. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

Remodelled the beans as individual rounded solids and set the affected face diagonals explicitly to preserve their orientation in both exports.
