# Independent Adversarial 3D Review — `kadomatsu-new-year`

- **Final Verdict**: **PASS** (Round 6)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=3`, `S3=4`
- **Blind Identification**: Japanese New Year kadomatsu: three green bamboo culms cut on the slant at stepped heights, small pine sprigs, and a knotted red-and-white twisted rope around a round base. Use: New Year entrance decoration. The base read as a ribbed wooden tub, not as straw.
- **Summary**: REJECT: recognition, planting depth, load path, grounding, real cavities and export parity all hold, with no S0 or S1 findings. Three S2 defects block acceptance: the straw drum does not read as straw, the rope and knot are faceted and lack fibre detail, and the pine sprigs are sparse with black shading errors.

### Structural Review

- **fastening**: PASS - Culms are planted about 150 mm deep and pine stems roughly 20 to 30 mm deep. The rope is a closed two-strand loop seated in the drum waist.
- **load_path**: PASS - Load runs from the culms through the soil to a drum floor of about 12 mm and then to the ground, with a drum wall of about 17 mm visible in section.
- **stability**: PASS - Grounded at z=0, centre of mass near the axis at a height of 0.179 m, stability margin 0.118 m.
- **material_grain_direction**: PASS - Bamboo streaks run along the culms and the drum streaks run vertically, as upright straw should. The missing straw detail is covered by F01.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Straw drum | FAIL |
| P02 | Soil bed | PASS |
| P03 | Tall bamboo culm with inner wall | PASS |
| P04 | Middle bamboo culm with inner wall | PASS |
| P05 | Short bamboo culm with inner wall | PASS |
| P06 | Red and white rope strands | FAIL |
| P07 | Red and white hitch loops | FAIL |
| P08 | Red and white rope tails | FAIL |
| P09 | Pine stems (x6) | PASS |
| P10 | Pine needles (x6 sprigs) | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Straw drum <-> Ground | grounding | PASS | Drum bottom is at z=0.000 and Macro 4 shows a continuous contact line along the base edge. |
| J02 | Soil bed <-> Straw drum | seated fill | PASS | Soil fills the drum from z=0.012 to z=0.174, on a floor of about 12 mm and inside a wall of about 17 mm. No gap at the wall in section or in Macro 3. |
| J03 | Tall culm <-> Soil bed | planted | PASS | Culm bottom is at z=0.022, about 150 mm below the soil surface. The left section panel shows a dark sliver along the front edge of the buried culm. The soil part has only 49 vertices, too few to contain a bored pocket, so this is judged a section-fill artefact and not a real void. |
| J04 | Middle and short culms <-> Soil bed | planted | PASS | Both culm bottoms are at z=0.022, about 150 mm deep, and the right section panel shows continuous soil around them. |
| J05 | Culm inner walls <-> Culm skins | nested shell | PASS | The openings are real cavities that stop at a node floor (z=0.475, 0.365 and 0.251). Macro 1 shows no gap or z-fighting between the green skin and the pale wall. |
| J06 | Rope strands <-> Drum waist | cinched wrap | PASS | Both strands are closed loops with no loose ends. They sit in a narrowed waist and touch the drum wall in both section panels. |
| J07 | Hitch loops <-> Rope and drum | tie | PASS | Each loop wraps the rope fully. The rear of the loops reaches y=-0.1033, about 11 mm inside the drum face. This is hidden behind the rope and plausible as a tie passed through straw, so it is not counted as a defect. |
| J08 | Rope tails <-> Hitch loops | cord continuation | PASS | Tail tops overlap the hitch loops by about 12 mm in height and the lower ends hang free as cut ends. Nothing floats, but the junction is a hard crease; see F02. |
| J09 | Pine stems <-> Soil bed | planted | PASS | Stem bottoms are at z=0.142 to 0.145, roughly 20 to 30 mm below the soil surface, and the left section panel shows two of them entering the soil. |
| J10 | Pine needles <-> Pine stems | attachment | PASS | Needle bases start on the stems in Macro 3. No floating needle is visible. |

### Findings

- **F01 [S2]** — `Straw drum: 01 hero, 02 side views, 03 clay, 04 Macro 3 and Macro 4`
  - *Observed*: The drum shows no straw. In clay it is an almost plain cylinder with a slightly notched edge. Macro 4 shows only soft vertical streaks, with no stalks, bundles or stray fibres. In Macro 3 the rim is a blank flat band whose outer edge is a saw-tooth with one peak and one valley per lobe.
  - *Impact*: The metadata describes a straw-wrapped drum, but the blind view read it as a ribbed wooden tub. The largest part of the prop fails material readability in both clay and PBR.
  - *Fix*: Rebuild the outer wall as rounded, slightly irregular straw bundles with at least three vertices per lobe, pinched at the rope and flared at the top and bottom. End the rim in uneven cut stalk ends instead of a flat band. Add stalks 3 to 5 mm wide, colour variation and stray fibres to the albedo, normal and roughness maps, and give the drum more UV area so the stalks stay sharp in Macro 4.
- **F02 [S2]** — `Rope strands, hitch loops and tails: 04 Macro 2, also visible in 01 hero`
  - *Observed*: The cords are smooth tubes with very few sides (vertex counts of 270, 45 and 30 fit a five-sided section) and widely spaced rings. In Macro 2 the twist breaks into straight, kinked segments, and the tops of the hitch loops have hard polygon corners. No fibre or ply detail is visible. Each tail meets its hitch loop at a hard crease.
  - *Impact*: The knot is the front focal point, and it reads as modelling putty pushed together instead of tied cord. The faceting is obvious at close range.
  - *Fix*: Use about 8 sides on the hitch loops and tails, and clearly more rings per twist on the rope (a single lofted two-lobe section would save triangles). Sweep each hitch loop and its tail as one continuous cord with a finished cut end. Add a fine diagonal ply pattern to the normal, albedo and roughness maps. The prop already uses 4950 of 5000 triangles, so free some by merging each culm skin with its separate inner wall part.
- **F03 [S2]** — `Six pine sprigs: 04 Macro 3, 01 hero, 02 front and back views`
  - *Observed*: Each sprig has only 34 needles, and each needle is a smooth-shaded tetrahedron (136 vertices and 136 triangles per sprig, smooth_ratio 1.0). In Macro 3 several needles have near-black faces next to bright green ones, although the normals view shows no inverted faces. The needles are single, about 40 mm long and widely splayed, so much of each stem is bare.
  - *Impact*: Pine is the namesake element of a kadomatsu. Here it reads as thin thorny twigs with a weak silhouette, and the black faces look like shading errors at close range.
  - *Fix*: Use fewer but fuller branches. Pair the needles at the base, lengthen them to about 70 to 90 mm, sweep them forward along the twig and bunch them toward the tip until most of the stem is covered. Remove the black faces with flat shading or custom normals that point outward from the twig. Keep the longer needles clear of the culms and the drum rim.
- **F04 [S3]** — `Slanted cut rims of the three culms: 04 Macro 1`
  - *Observed*: The outer and inner rim loops show straight segments and visible corners at macro range (vertex counts fit 20 sides). At hero distance they read as smooth ellipses.
  - *Impact*: Slight low-poly look on the signature cut, noticeable only at very close range.
  - *Fix*: Raise the culms to 24 to 28 sides, using the triangles freed by merging each skin with its inner wall part.
- **F05 [S3]** — `Soil surface between the culms and the rim: 04 Macro 3, 02 top view`
  - *Observed*: The soil is a smooth, even brown surface with no grain, and its outline against the drum wall is made of long straight segments.
  - *Impact*: It reads as soil only from context.
  - *Fix*: Add granular normal and colour variation, or cover the surface with moss, gravel or cut straw, and round the outline.
- **F06 [S3]** — `Culm skin and cavity textures: 04 Macro 1 and Macro 3, 03 UV checker`
  - *Observed*: The culm streaks are soft at macro range, and the cavity wall in Macro 1 has blocky streaks that end abruptly. In the UV checker, the squares on the culms and drum are far larger than those on the rope and needles.
  - *Impact*: The largest visible surfaces receive the least texture detail.
  - *Fix*: Repack UV0 so the culms and drum take a larger share of the 1024 map, and regenerate the bamboo streaks at a finer scale with soft ends.
- **F07 [S3]** — `LOD1: 06 re-import comparison and metrics.json`
  - *Observed*: LOD1 has 4078 triangles against 4950 in the main mesh, only 17.6% fewer. Shape, openings, rope and materials all match.
  - *Impact*: Parity is good, but LOD1 saves little at a distance.
  - *Fix*: Aim for about half the main triangle count by reducing needles, rope sides and culm sides, while keeping the cavities open and the rope continuous.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-26T01:05:01.068454+00:00`
- **Severity**: `S0=0`, `S1=1`, `S2=2`, `S3=0`
- **Blind Identification**: A Japanese New Year kadomatsu arrangement with three diagonally cut green bamboo culms, pine sprigs and a straw-wrapped base tied with a red and white cord.
- **Summary**: The three hollow cuts, five planted sprigs and broad straw drum read clearly. The tie intersects itself at the front and ends inside the wall. The cord and bamboo both have conspicuous color leaks. Six views include the reimport comparison. The FBX and GLB retain the 4946-triangle silhouette and two UV sets. The 3814-triangle LOD differs in height by about 0.43 mm. The measured GLB confirms the defects survive export.

### Structural Review

- **fastening**: The soil holds all eight stems. All 120 individual needles meet their branches. The cord grips the waist but the two tucked ends and crossing fail the section check.
- **load_path**: Pine needles load the five stems. Their roots and the three culms bear into packed fill above the closed 10 mm base, then onto the floor. The decorative loop is peripheral.
- **stability**: The base has 96 vertices on the ground. The projected uniform-volume centroid lies about 119 mm inside their convex hull. This is a static estimate with embedded plant volumes counted in the fill.
- **material_grain_direction**: The straw ribs and green skin run lengthwise. Pine tips follow their stems and the soil has no dominant axis. The rim material bleeds down vertical skin panels and the rope colors stray across the helical path.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | kadomatsu_straw_drum | FAIL F1 |
| P002 | kadomatsu_soil | PASS |
| P003 | kadomatsu_culm_tall | FAIL F3 |
| P004 | kadomatsu_culm_middle | FAIL F3 |
| P005 | kadomatsu_culm_short | FAIL F3 |
| P006 | kadomatsu_cinched_rope | FAIL F1, F2 |
| P007 | kadomatsu_hitch_red | FAIL F1 |
| P008 | kadomatsu_hitch_white | FAIL F1 |
| P009 | kadomatsu_pine_stem_0 | PASS |
| P010 | kadomatsu_pine_needles_0 | PASS |
| P011 | kadomatsu_pine_stem_1 | PASS |
| P012 | kadomatsu_pine_needles_1 | PASS |
| P013 | kadomatsu_pine_stem_2 | PASS |
| P014 | kadomatsu_pine_needles_2 | PASS |
| P015 | kadomatsu_pine_stem_3 | PASS |
| P016 | kadomatsu_pine_needles_3 | PASS |
| P017 | kadomatsu_pine_stem_4 | PASS |
| P018 | kadomatsu_pine_needles_4 | PASS |
| N001 | kadomatsu_pine_needles_0 needle 01 | PASS |
| N002 | kadomatsu_pine_needles_0 needle 02 | PASS |
| N003 | kadomatsu_pine_needles_0 needle 03 | PASS |
| N004 | kadomatsu_pine_needles_0 needle 04 | PASS |
| N005 | kadomatsu_pine_needles_0 needle 05 | PASS |
| N006 | kadomatsu_pine_needles_0 needle 06 | PASS |
| N007 | kadomatsu_pine_needles_0 needle 07 | PASS |
| N008 | kadomatsu_pine_needles_0 needle 08 | PASS |
| N009 | kadomatsu_pine_needles_0 needle 09 | PASS |
| N010 | kadomatsu_pine_needles_0 needle 10 | PASS |
| N011 | kadomatsu_pine_needles_0 needle 11 | PASS |
| N012 | kadomatsu_pine_needles_0 needle 12 | PASS |
| N013 | kadomatsu_pine_needles_0 needle 13 | PASS |
| N014 | kadomatsu_pine_needles_0 needle 14 | PASS |
| N015 | kadomatsu_pine_needles_0 needle 15 | PASS |
| N016 | kadomatsu_pine_needles_0 needle 16 | PASS |
| N017 | kadomatsu_pine_needles_0 needle 17 | PASS |
| N018 | kadomatsu_pine_needles_0 needle 18 | PASS |
| N019 | kadomatsu_pine_needles_0 needle 19 | PASS |
| N020 | kadomatsu_pine_needles_0 needle 20 | PASS |
| N021 | kadomatsu_pine_needles_0 needle 21 | PASS |
| N022 | kadomatsu_pine_needles_0 needle 22 | PASS |
| N023 | kadomatsu_pine_needles_0 needle 23 | PASS |
| N024 | kadomatsu_pine_needles_0 needle 24 | PASS |
| N025 | kadomatsu_pine_needles_1 needle 01 | PASS |
| N026 | kadomatsu_pine_needles_1 needle 02 | PASS |
| N027 | kadomatsu_pine_needles_1 needle 03 | PASS |
| N028 | kadomatsu_pine_needles_1 needle 04 | PASS |
| N029 | kadomatsu_pine_needles_1 needle 05 | PASS |
| N030 | kadomatsu_pine_needles_1 needle 06 | PASS |
| N031 | kadomatsu_pine_needles_1 needle 07 | PASS |
| N032 | kadomatsu_pine_needles_1 needle 08 | PASS |
| N033 | kadomatsu_pine_needles_1 needle 09 | PASS |
| N034 | kadomatsu_pine_needles_1 needle 10 | PASS |
| N035 | kadomatsu_pine_needles_1 needle 11 | PASS |
| N036 | kadomatsu_pine_needles_1 needle 12 | PASS |
| N037 | kadomatsu_pine_needles_1 needle 13 | PASS |
| N038 | kadomatsu_pine_needles_1 needle 14 | PASS |
| N039 | kadomatsu_pine_needles_1 needle 15 | PASS |
| N040 | kadomatsu_pine_needles_1 needle 16 | PASS |
| N041 | kadomatsu_pine_needles_1 needle 17 | PASS |
| N042 | kadomatsu_pine_needles_1 needle 18 | PASS |
| N043 | kadomatsu_pine_needles_1 needle 19 | PASS |
| N044 | kadomatsu_pine_needles_1 needle 20 | PASS |
| N045 | kadomatsu_pine_needles_1 needle 21 | PASS |
| N046 | kadomatsu_pine_needles_1 needle 22 | PASS |
| N047 | kadomatsu_pine_needles_1 needle 23 | PASS |
| N048 | kadomatsu_pine_needles_1 needle 24 | PASS |
| N049 | kadomatsu_pine_needles_2 needle 01 | PASS |
| N050 | kadomatsu_pine_needles_2 needle 02 | PASS |
| N051 | kadomatsu_pine_needles_2 needle 03 | PASS |
| N052 | kadomatsu_pine_needles_2 needle 04 | PASS |
| N053 | kadomatsu_pine_needles_2 needle 05 | PASS |
| N054 | kadomatsu_pine_needles_2 needle 06 | PASS |
| N055 | kadomatsu_pine_needles_2 needle 07 | PASS |
| N056 | kadomatsu_pine_needles_2 needle 08 | PASS |
| N057 | kadomatsu_pine_needles_2 needle 09 | PASS |
| N058 | kadomatsu_pine_needles_2 needle 10 | PASS |
| N059 | kadomatsu_pine_needles_2 needle 11 | PASS |
| N060 | kadomatsu_pine_needles_2 needle 12 | PASS |
| N061 | kadomatsu_pine_needles_2 needle 13 | PASS |
| N062 | kadomatsu_pine_needles_2 needle 14 | PASS |
| N063 | kadomatsu_pine_needles_2 needle 15 | PASS |
| N064 | kadomatsu_pine_needles_2 needle 16 | PASS |
| N065 | kadomatsu_pine_needles_2 needle 17 | PASS |
| N066 | kadomatsu_pine_needles_2 needle 18 | PASS |
| N067 | kadomatsu_pine_needles_2 needle 19 | PASS |
| N068 | kadomatsu_pine_needles_2 needle 20 | PASS |
| N069 | kadomatsu_pine_needles_2 needle 21 | PASS |
| N070 | kadomatsu_pine_needles_2 needle 22 | PASS |
| N071 | kadomatsu_pine_needles_2 needle 23 | PASS |
| N072 | kadomatsu_pine_needles_2 needle 24 | PASS |
| N073 | kadomatsu_pine_needles_3 needle 01 | PASS |
| N074 | kadomatsu_pine_needles_3 needle 02 | PASS |
| N075 | kadomatsu_pine_needles_3 needle 03 | PASS |
| N076 | kadomatsu_pine_needles_3 needle 04 | PASS |
| N077 | kadomatsu_pine_needles_3 needle 05 | PASS |
| N078 | kadomatsu_pine_needles_3 needle 06 | PASS |
| N079 | kadomatsu_pine_needles_3 needle 07 | PASS |
| N080 | kadomatsu_pine_needles_3 needle 08 | PASS |
| N081 | kadomatsu_pine_needles_3 needle 09 | PASS |
| N082 | kadomatsu_pine_needles_3 needle 10 | PASS |
| N083 | kadomatsu_pine_needles_3 needle 11 | PASS |
| N084 | kadomatsu_pine_needles_3 needle 12 | PASS |
| N085 | kadomatsu_pine_needles_3 needle 13 | PASS |
| N086 | kadomatsu_pine_needles_3 needle 14 | PASS |
| N087 | kadomatsu_pine_needles_3 needle 15 | PASS |
| N088 | kadomatsu_pine_needles_3 needle 16 | PASS |
| N089 | kadomatsu_pine_needles_3 needle 17 | PASS |
| N090 | kadomatsu_pine_needles_3 needle 18 | PASS |
| N091 | kadomatsu_pine_needles_3 needle 19 | PASS |
| N092 | kadomatsu_pine_needles_3 needle 20 | PASS |
| N093 | kadomatsu_pine_needles_3 needle 21 | PASS |
| N094 | kadomatsu_pine_needles_3 needle 22 | PASS |
| N095 | kadomatsu_pine_needles_3 needle 23 | PASS |
| N096 | kadomatsu_pine_needles_3 needle 24 | PASS |
| N097 | kadomatsu_pine_needles_4 needle 01 | PASS |
| N098 | kadomatsu_pine_needles_4 needle 02 | PASS |
| N099 | kadomatsu_pine_needles_4 needle 03 | PASS |
| N100 | kadomatsu_pine_needles_4 needle 04 | PASS |
| N101 | kadomatsu_pine_needles_4 needle 05 | PASS |
| N102 | kadomatsu_pine_needles_4 needle 06 | PASS |
| N103 | kadomatsu_pine_needles_4 needle 07 | PASS |
| N104 | kadomatsu_pine_needles_4 needle 08 | PASS |
| N105 | kadomatsu_pine_needles_4 needle 09 | PASS |
| N106 | kadomatsu_pine_needles_4 needle 10 | PASS |
| N107 | kadomatsu_pine_needles_4 needle 11 | PASS |
| N108 | kadomatsu_pine_needles_4 needle 12 | PASS |
| N109 | kadomatsu_pine_needles_4 needle 13 | PASS |
| N110 | kadomatsu_pine_needles_4 needle 14 | PASS |
| N111 | kadomatsu_pine_needles_4 needle 15 | PASS |
| N112 | kadomatsu_pine_needles_4 needle 16 | PASS |
| N113 | kadomatsu_pine_needles_4 needle 17 | PASS |
| N114 | kadomatsu_pine_needles_4 needle 18 | PASS |
| N115 | kadomatsu_pine_needles_4 needle 19 | PASS |
| N116 | kadomatsu_pine_needles_4 needle 20 | PASS |
| N117 | kadomatsu_pine_needles_4 needle 21 | PASS |
| N118 | kadomatsu_pine_needles_4 needle 22 | PASS |
| N119 | kadomatsu_pine_needles_4 needle 23 | PASS |
| N120 | kadomatsu_pine_needles_4 needle 24 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | kadomatsu_straw_drum / Support plane | Continuous standing contact | PASS | The closed base has 96 ground vertices at Z 0 mm. Its central floor is 10 mm thick. |
| J002 | kadomatsu_straw_drum / kadomatsu_soil | Retain packed fill | PASS | The fill follows the drum cavity. Its bottom seats 0.5 mm into the floor and its radius exceeds the inner wall radius by 1.5 mm. This shallow contact is contained in the straw and soil. |
| J003 | kadomatsu_straw_drum / kadomatsu_culm_tall | Clear straw rim | PASS | The upright stops at Z 22 mm and clears the straw side wall and base. |
| J004 | kadomatsu_soil / kadomatsu_culm_tall | Root the culm | PASS | The lower end sits approximately 149.0 mm below the mound. The tip reaches 613 mm and the cut wall is about 6.4 to 6.8 mm thick. |
| J005 | kadomatsu_culm_tall / kadomatsu_cinched_rope | Clear external tie | PASS | No contact between the outer winding and this culm. |
| J006 | kadomatsu_straw_drum / kadomatsu_culm_middle | Clear straw rim | PASS | The upright stops at Z 22 mm and clears the straw side wall and base. |
| J007 | kadomatsu_soil / kadomatsu_culm_middle | Root the culm | PASS | The lower end sits approximately 148.5 mm below the mound. The tip reaches 495 mm and the cut wall is about 6.4 to 6.8 mm thick. |
| J008 | kadomatsu_culm_middle / kadomatsu_cinched_rope | Clear external tie | PASS | No contact between the outer winding and this culm. |
| J009 | kadomatsu_straw_drum / kadomatsu_culm_short | Clear straw rim | PASS | The upright stops at Z 22 mm and clears the straw side wall and base. |
| J010 | kadomatsu_soil / kadomatsu_culm_short | Root the culm | PASS | The lower end sits approximately 148.5 mm below the mound. The tip reaches 377 mm and the cut wall is about 6.4 to 6.8 mm thick. |
| J011 | kadomatsu_culm_short / kadomatsu_cinched_rope | Clear external tie | PASS | No contact between the outer winding and this culm. |
| J012 | kadomatsu_culm_tall / kadomatsu_culm_middle | Separate culms | PASS | The broad bounds meet but the bamboo surfaces remain separate. |
| J013 | kadomatsu_culm_tall / kadomatsu_culm_short | Separate culms | PASS | The broad bounds meet but the bamboo surfaces remain separate. |
| J014 | kadomatsu_straw_drum / kadomatsu_cinched_rope | Cinch the straw waist | PASS | The loop contacts the compressed waist around the drum. The front hitch is checked separately. |
| J015 | kadomatsu_soil / kadomatsu_cinched_rope | Keep cord outside fill | PASS | The wrapping stays outside the soil. |
| J016 | kadomatsu_straw_drum / kadomatsu_hitch_red | Seat red tuck against straw | FAIL F1 | The inner end is capped inside the wall near X 11.79 mm, Y -94.43 mm, Z 88 mm. |
| J017 | kadomatsu_straw_drum / kadomatsu_hitch_white | Seat white tuck against straw | FAIL F1 | The inner end is capped inside the wall near X -6.21 mm, Y -94.43 mm, Z 88 mm. |
| J018 | kadomatsu_cinched_rope / kadomatsu_hitch_red | Pass red leg over winding | FAIL F1 | The red tail and the loop overlap by 3.990 mm at the front section. |
| J019 | kadomatsu_cinched_rope / kadomatsu_hitch_white | Pass white leg around winding | FAIL F1 | The white leg meets the loop and dives into the wall behind it. Its terminal tuck has no free channel. |
| J020 | kadomatsu_hitch_red / kadomatsu_hitch_white | Cross hanging legs | PASS | The white leg passes in front at center. A measured section gives about 0.016 mm clearance there. The two strands meet elsewhere. |
| J021 | kadomatsu_straw_drum / kadomatsu_pine_stem_0 | Clear the straw rim | PASS | The stem emerges inside the rim and reaches the exterior above it without clipping the straw. |
| J022 | kadomatsu_soil / kadomatsu_pine_stem_0 | Anchor pine stem | PASS | The stem starts about 29 mm below the local soil level and exits through the mound. |
| J023 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 | Carry needle spray | PASS | All 24 individual needle roots meet the branch. Each root was tested separately. |
| J024 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 needle 01 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J025 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 needle 02 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J026 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 needle 03 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J027 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 needle 04 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J028 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 needle 05 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J029 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 needle 06 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J030 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 needle 07 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J031 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 needle 08 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J032 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 needle 09 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J033 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 needle 10 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J034 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 needle 11 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J035 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 needle 12 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J036 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 needle 13 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J037 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 needle 14 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J038 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 needle 15 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J039 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 needle 16 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J040 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 needle 17 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J041 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 needle 18 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J042 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 needle 19 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J043 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 needle 20 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J044 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 needle 21 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J045 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 needle 22 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J046 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 needle 23 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J047 | kadomatsu_pine_stem_0 / kadomatsu_pine_needles_0 needle 24 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J048 | kadomatsu_straw_drum / kadomatsu_pine_stem_1 | Clear the straw rim | PASS | The stem emerges inside the rim and reaches the exterior above it without clipping the straw. |
| J049 | kadomatsu_soil / kadomatsu_pine_stem_1 | Anchor pine stem | PASS | The stem starts about 29 mm below the local soil level and exits through the mound. |
| J050 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 | Carry needle spray | PASS | All 24 individual needle roots meet the branch. Each root was tested separately. |
| J051 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 needle 01 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J052 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 needle 02 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J053 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 needle 03 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J054 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 needle 04 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J055 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 needle 05 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J056 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 needle 06 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J057 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 needle 07 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J058 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 needle 08 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J059 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 needle 09 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J060 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 needle 10 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J061 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 needle 11 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J062 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 needle 12 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J063 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 needle 13 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J064 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 needle 14 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J065 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 needle 15 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J066 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 needle 16 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J067 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 needle 17 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J068 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 needle 18 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J069 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 needle 19 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J070 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 needle 20 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J071 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 needle 21 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J072 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 needle 22 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J073 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 needle 23 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J074 | kadomatsu_pine_stem_1 / kadomatsu_pine_needles_1 needle 24 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J075 | kadomatsu_straw_drum / kadomatsu_pine_stem_2 | Clear the straw rim | PASS | The stem emerges inside the rim and reaches the exterior above it without clipping the straw. |
| J076 | kadomatsu_soil / kadomatsu_pine_stem_2 | Anchor pine stem | PASS | The stem starts about 29 mm below the local soil level and exits through the mound. |
| J077 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 | Carry needle spray | PASS | All 24 individual needle roots meet the branch. Each root was tested separately. |
| J078 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 needle 01 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J079 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 needle 02 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J080 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 needle 03 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J081 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 needle 04 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J082 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 needle 05 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J083 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 needle 06 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J084 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 needle 07 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J085 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 needle 08 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J086 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 needle 09 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J087 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 needle 10 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J088 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 needle 11 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J089 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 needle 12 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J090 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 needle 13 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J091 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 needle 14 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J092 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 needle 15 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J093 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 needle 16 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J094 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 needle 17 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J095 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 needle 18 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J096 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 needle 19 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J097 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 needle 20 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J098 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 needle 21 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J099 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 needle 22 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J100 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 needle 23 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J101 | kadomatsu_pine_stem_2 / kadomatsu_pine_needles_2 needle 24 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J102 | kadomatsu_straw_drum / kadomatsu_pine_stem_3 | Clear the straw rim | PASS | The stem emerges inside the rim and reaches the exterior above it without clipping the straw. |
| J103 | kadomatsu_soil / kadomatsu_pine_stem_3 | Anchor pine stem | PASS | The stem starts about 29 mm below the local soil level and exits through the mound. |
| J104 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 | Carry needle spray | PASS | All 24 individual needle roots meet the branch. Each root was tested separately. |
| J105 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 needle 01 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J106 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 needle 02 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J107 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 needle 03 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J108 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 needle 04 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J109 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 needle 05 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J110 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 needle 06 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J111 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 needle 07 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J112 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 needle 08 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J113 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 needle 09 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J114 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 needle 10 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J115 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 needle 11 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J116 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 needle 12 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J117 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 needle 13 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J118 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 needle 14 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J119 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 needle 15 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J120 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 needle 16 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J121 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 needle 17 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J122 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 needle 18 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J123 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 needle 19 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J124 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 needle 20 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J125 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 needle 21 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J126 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 needle 22 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J127 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 needle 23 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J128 | kadomatsu_pine_stem_3 / kadomatsu_pine_needles_3 needle 24 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J129 | kadomatsu_straw_drum / kadomatsu_pine_stem_4 | Clear the straw rim | PASS | The stem emerges inside the rim and reaches the exterior above it without clipping the straw. |
| J130 | kadomatsu_soil / kadomatsu_pine_stem_4 | Anchor pine stem | PASS | The stem starts about 29 mm below the local soil level and exits through the mound. |
| J131 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 | Carry needle spray | PASS | All 24 individual needle roots meet the branch. Each root was tested separately. |
| J132 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 needle 01 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J133 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 needle 02 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J134 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 needle 03 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J135 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 needle 04 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J136 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 needle 05 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J137 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 needle 06 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J138 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 needle 07 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J139 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 needle 08 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J140 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 needle 09 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J141 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 needle 10 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J142 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 needle 11 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J143 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 needle 12 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J144 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 needle 13 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J145 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 needle 14 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J146 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 needle 15 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J147 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 needle 16 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J148 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 needle 17 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J149 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 needle 18 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J150 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 needle 19 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J151 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 needle 20 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J152 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 needle 21 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J153 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 needle 22 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J154 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 needle 23 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |
| J155 | kadomatsu_pine_stem_4 / kadomatsu_pine_needles_4 needle 24 | Attach individual needle | PASS | The exported needle root intersects its parent stem. |

### Findings

- **F1 [S1]** — `Front hitch at the waist, including both tucked ends (macro 2)`
  - *Observed*: The red leg cuts into the body of the wound cord. At X 2.808 mm and Z 100.005 mm the front wrap spans Y -122.424 to -97.437 mm and the red leg spans -128.422 to -118.434 mm. They occupy 3.990 mm of the same depth out of a 9.988 mm leg. Both hitch pieces end in caps set into the straw wall behind the wrap.
  - *Impact*: The hitch loses the over-under path at its main crossing. The line appears to pass through solid fibers and terminate inside the drum.
  - *Fix*: Route each tucked end between the wrap and straw, provide clearance by shaping the wrap at the tuck and seat the red leg on the front surface. Preserve a readable crossing. Recheck longitudinal and transverse sections and a side close-up of the tie.
- **F2 [S2]** — `Red and white winding on both sides of the hitch (macro 2)`
  - *Observed*: Large triangular flecks of each color interrupt the other strand. Four interior albedo samples per triangle in the GLB found red and white on 95 of 1320 ring triangles, including 33 on the front. The separate hanging ends have no equivalent contamination.
  - *Impact*: The most conspicuous knot detail reads as chipped paint. Strand boundaries jump across the mesh diagonals.
  - *Fix*: Align the two color regions with the twist, separate the islands at the color boundary and dilate each into its own gutter. Rebake and inspect both sides of the hitch and the back of the winding at the exported resolution.
- **F3 [S2]** — `Green outer walls immediately below all three slanted bamboo cuts (hero and macro 1)`
  - *Observed*: Pale cut material extends down the vertical exterior in angular patches. A green wedge is visible on the inside wall. On the tall, middle and short culms, vertical outward triangles with pale albedo at the centroid cover approximately 1551, 1149 and 1631 square millimeters respectively. These triangles are outside the sloping rim.
  - *Impact*: The cut surface does not follow the physical wall thickness. Long pale panels break the continuity of the green skin.
  - *Fix*: Separate exterior, interior and cut annulus UVs. Restrict the cut color to its actual rim, keep pale fibers on the inner wall and provide padding from the green outer islands. Check the front and rear of each opening after export.

## Round 3 — REJECT

- **Reviewed At**: `2026-12-26T10:23:19+09:00`
- **Severity**: `S0=0`, `S1=1`, `S2=1`, `S3=0`
- **Blind Identification**: A kadomatsu for a New Year entrance. Three staggered green bamboo tubes have diagonal cuts, pine sprigs stand around their feet and a red and white cord circles the straw base.
- **Summary**: The two short cords at the front lack a secure attachment. The second UV set puts the outside and inside of the bamboo and parts of the waist cord on overlapping lightmap texels. Both problems persist in the lighter mesh.

### Structural Review

- **fastening**: The drum has a closed bottom and captures the fill. Three culms and five sprigs penetrate the fill. The waist ring seats in the straw. The two separate capped ends pass over it without a supporting seat at the tucked ends.
- **load_path**: The fill surrounds each culm for at least 145.84 mm and each sprig for over 28 mm. The floor of the drum is 10 mm thick. The front cords lack a load path from the tucked ends to the ring.
- **stability**: Static, level floor at Z=0 mm. Equal density per closed shell, including buried overlap, gives a centre of (1.69,16.92,128.83) mm and a 118.71 mm margin inside the hull of 96 bottom vertices. LOD1 bottom ranges from -0.00766 to 0 mm. Its 48 nominal base vertices give a 119.01 mm margin at the same datum.
- **material_grain_direction**: Fibres run up the straw and culms. The pale cut edges turn around each opening. The darker brown stems rise through the fill and the green blades taper independently. The waist stripe follows the twist.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0 | Fluted straw drum, rim and closed bottom | PASS |
| 1 | Mounded fill | PASS |
| 2 | Rear bamboo, hollow cut and nodes. Section through Z=510 mm gives minimum wall 6.526 / 6.348 mm in full / LOD1 | FAIL F02 |
| 3 | Left bamboo, hollow cut and nodes. Section through Z=397 mm gives minimum wall 6.526 / 6.226 mm in full / LOD1 | FAIL F02 |
| 4 | Right bamboo, hollow cut and nodes. Section through Z=283 mm gives minimum wall 6.520 / 6.376 mm in full / LOD1 | FAIL F02 |
| 5 | Twisted red and white waist ring | FAIL F02 |
| 6 | Red front hook and hanging end | FAIL F01 |
| 7 | White front hook and hanging end | FAIL F01 |
| 8, 9-32 | Pine sprig 1, one stem and 24 tapered blades | PASS |
| 33, 34-57 | Pine sprig 2, one stem and 24 tapered blades | PASS |
| 58, 59-82 | Pine sprig 3, one stem and 24 tapered blades | PASS |
| 83, 84-107 | Pine sprig 4, one stem and 24 tapered blades | PASS |
| 108, 109-132 | Pine sprig 5, one stem and 24 tapered blades | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Drum to ground | Stand | PASS | 96 flat bottom vertices at Z=0 mm. LOD1 nominal plane varies by 0.00766 mm. |
| J02 | Fill to drum bottom | Seat | PASS | Fill starts at 9.5 mm, compressing into the closed 10 mm bottom by 0.5 mm. |
| J03 | Fill to inner wall | Retain | PASS | 102 mm fill radius seats in the 100.5 mm inner rim. Covered overlap only. |
| J04-06 | Culms 2, 3, 4 to fill | Anchor | PASS | All roots terminate at Z=22 mm, leaving 12 mm to the inner floor. Full mesh minimum embedment is 146.26, 145.84 and 145.93 mm. |
| J07-09 | Culms 2-3, 3-4 and 4-2 | Separate | PASS | Closest surfaces clear by 1.377, 4.059 and 2.563 mm. LOD1 clears by 1.572, 4.041 and 2.213 mm. |
| J10 | Stem 8 to fill | Anchor | PASS | Stem starts near Z=138 mm and crosses the soil surface near Z=167 mm. |
| J15-38 | Blades 9-32 to stem 8 | Attach | PASS | 24 of 24 roots cross their stem. Tapered ends are closed. |
| J11 | Stem 33 to fill | Anchor | PASS | Stem starts near Z=138 mm and crosses the soil surface near Z=167 mm. |
| J39-62 | Blades 34-57 to stem 33 | Attach | PASS | 24 of 24 roots cross their stem. Tapered ends are closed. |
| J12 | Stem 58 to fill | Anchor | PASS | Stem starts near Z=138 mm and crosses the soil surface near Z=167 mm. |
| J63-86 | Blades 59-82 to stem 58 | Attach | PASS | 24 of 24 roots cross their stem. Tapered ends are closed. |
| J13 | Stem 83 to fill | Anchor | PASS | Stem starts near Z=138 mm and crosses the soil surface near Z=167 mm. |
| J87-110 | Blades 84-107 to stem 83 | Attach | PASS | 24 of 24 roots cross their stem. Tapered ends are closed. |
| J14 | Stem 108 to fill | Anchor | PASS | Stem starts near Z=138 mm and crosses the soil surface near Z=167 mm. |
| J111-134 | Blades 109-132 to stem 108 | Attach | PASS | 24 of 24 roots cross their stem. Tapered ends are closed. |
| J135 | Waist ring to drum | Bind | PASS | Distributed contact around the waist between Z=89.92 and 110.65 mm. No breakthrough to fill. |
| J136-137 | Red and white tucked ends to straw | Pinch | FAIL F01 | Neither tip is clamped against the straw in the full mesh. LOD1 opens the white gap and clips the red tip. |
| J138-139 | Red and white hooks to ring | Carry | FAIL F01 | The upper bends clear the ring. Only the red front face has a one-point tangency. |
| J140 | Crossed red and white hooks | Restrain | FAIL F01 | Near tangency at the front gives no fastening for the white cord. |
| J141-142 | Hanging red and white tips to floor | Clear | PASS | Both closed ends stop at Z=17 mm in both resolutions. |

### Findings

- **F01 [S1]** — `Front red and white tucked cords, FBX shells 6 and 7, closeups 2 and 3`
  - *Observed*: Sections at X=11.288 and -5.712 mm show two individually capped hooks. At the back of the loop the red and white tips clear the ring by 0.810 and 0.710 mm. They clear the straw by 0.0100 and 0.0017 mm. At the front, red touches the ring only at (2.788,-132.832,100) and approaches white to 0.000015 mm. In LOD1 the white cord remains 0.449 mm from the ring and 0.987 mm from the straw. The red tip clips the straw near Z=90.84-92.38 mm in LOD1.
  - *Impact*: The white hook is suspended with no supporting contact above it or pinch at the tucked end. The two front tangencies provide no upward support. The apparent fastening comes apart when viewed from below or in section.
  - *Fix*: Seat each tucked end firmly between the wrap and straw over a short length, or join it to its matching strand. Keep the loaded bend in contact with the ring. Preserve those contact surfaces during simplification and check them from below and in both sections.
- **F02 [S2]** — `UVMap_Lightmap / TEXCOORD_1 on the three culms and the waist ring`
  - *Observed*: Positive-area intersections between non-adjacent triangle pairs total 435 in each full export (110, 117, 120, 88 by shell) and 246 in LOD1 (62, 66, 64, 54). One additional LOD1 pair shares an edge and folds over. At UV (2.5/128,13.5/128), full triangles 1147 and 1246 address (-16.98,26.38,514.22) and (2.88,74.37,514.95) mm. LOD1 triangles 620 and 642 also share that texel centre.
  - *Impact*: A single baked texel cannot retain independent lighting for the inside and outside of the tube. Sampling unpadded 512-square UV space gives 46 conflicting texel centres in each full mesh and 40 in LOD1, before any filtering.
  - *Fix*: Cut separate non-overlapping charts for each culm interior and exterior and split the twist where it folds. Repack the lightmap layer after simplification, then test triangle intersection areas and padding on both exports. Keep the colour UVs intact.

## Round 4 — PASS

- **Reviewed At**: `2026-12-26T01:46:49.568765+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A kadomatsu arrangement with three staggered hollow bamboo stalks, pine sprays and a straw-wrapped round base tied with red and white cord.
- **Summary**: The three hollow cuts, compressed straw waist and two-colour binding remain legible in the close views and on reimport. The 4,998-triangle GLB and FBX and the 4,302-triangle LOD1 each contain 131 closed shells. Both UV sets stay inside the unit square with zero collapsed triangles and zero positive-area overlaps, including both diagonal choices for FBX quads. No reversed corners or nonadjacent self-crossings were detected in any shell. Additional direct projections from the GLB resolved the back of the hitch and each pine spray from two sides.

### Structural Review

- **fastening**: The fill reaches the inside floor and engages the sides of the drum. The culms enter it by more than 145 mm and each twig enters by about 29 mm. The tight band, two splices and trailing ends form a continuous binding. The red and white tails pass at different depths. Overlap between paired needle bases within the same flexible tuft is part of the dense branching form. Each of the 120 forked elements also enters its own stem. None reaches another spray or the bamboo.
- **load_path**: Needles feed into five stems. The stems and three culms bear in the fill, which rests on the 10 mm base inside the cinched drum. The base bears on the floor.
- **stability**: The main mesh has 96 base vertices on the floor. With uniform density per solid, the projected centroid is 118.67 mm inside the support hull. LOD1 shifts the lowest point down by 0.008 mm and retains an approximately 119 mm margin across its bearing rim.
- **material_grain_direction**: Vertical straw fibres follow the ridged sides. Green axial bands stop at the sloping rims, with a pale cut face and a darker inner wall. Both colours of cord carry a diagonal lay. Dark stems separate the green spray bases from the soil.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Pleated straw drum and integral floor | PASS |
| P002 | Soil fill | PASS |
| P003 | Tall bamboo | PASS |
| P004 | Middle bamboo | PASS |
| P005 | Short bamboo | PASS |
| P006 | Red and white twisted band | PASS |
| P007 | Red splice and tail | PASS |
| P008 | White splice and tail | PASS |
| P009 | Front pine stem | PASS |
| P010 | Front pine fork 01 | PASS |
| P011 | Front pine fork 02 | PASS |
| P012 | Front pine fork 03 | PASS |
| P013 | Front pine fork 04 | PASS |
| P014 | Front pine fork 05 | PASS |
| P015 | Front pine fork 06 | PASS |
| P016 | Front pine fork 07 | PASS |
| P017 | Front pine fork 08 | PASS |
| P018 | Front pine fork 09 | PASS |
| P019 | Front pine fork 10 | PASS |
| P020 | Front pine fork 11 | PASS |
| P021 | Front pine fork 12 | PASS |
| P022 | Front pine fork 13 | PASS |
| P023 | Front pine fork 14 | PASS |
| P024 | Front pine fork 15 | PASS |
| P025 | Front pine fork 16 | PASS |
| P026 | Front pine fork 17 | PASS |
| P027 | Front pine fork 18 | PASS |
| P028 | Front pine fork 19 | PASS |
| P029 | Front pine fork 20 | PASS |
| P030 | Front pine fork 21 | PASS |
| P031 | Front pine fork 22 | PASS |
| P032 | Front pine fork 23 | PASS |
| P033 | Front pine fork 24 | PASS |
| P034 | Right front pine stem | PASS |
| P035 | Right front pine fork 01 | PASS |
| P036 | Right front pine fork 02 | PASS |
| P037 | Right front pine fork 03 | PASS |
| P038 | Right front pine fork 04 | PASS |
| P039 | Right front pine fork 05 | PASS |
| P040 | Right front pine fork 06 | PASS |
| P041 | Right front pine fork 07 | PASS |
| P042 | Right front pine fork 08 | PASS |
| P043 | Right front pine fork 09 | PASS |
| P044 | Right front pine fork 10 | PASS |
| P045 | Right front pine fork 11 | PASS |
| P046 | Right front pine fork 12 | PASS |
| P047 | Right front pine fork 13 | PASS |
| P048 | Right front pine fork 14 | PASS |
| P049 | Right front pine fork 15 | PASS |
| P050 | Right front pine fork 16 | PASS |
| P051 | Right front pine fork 17 | PASS |
| P052 | Right front pine fork 18 | PASS |
| P053 | Right front pine fork 19 | PASS |
| P054 | Right front pine fork 20 | PASS |
| P055 | Right front pine fork 21 | PASS |
| P056 | Right front pine fork 22 | PASS |
| P057 | Right front pine fork 23 | PASS |
| P058 | Right front pine fork 24 | PASS |
| P059 | Right rear pine stem | PASS |
| P060 | Right rear pine fork 01 | PASS |
| P061 | Right rear pine fork 02 | PASS |
| P062 | Right rear pine fork 03 | PASS |
| P063 | Right rear pine fork 04 | PASS |
| P064 | Right rear pine fork 05 | PASS |
| P065 | Right rear pine fork 06 | PASS |
| P066 | Right rear pine fork 07 | PASS |
| P067 | Right rear pine fork 08 | PASS |
| P068 | Right rear pine fork 09 | PASS |
| P069 | Right rear pine fork 10 | PASS |
| P070 | Right rear pine fork 11 | PASS |
| P071 | Right rear pine fork 12 | PASS |
| P072 | Right rear pine fork 13 | PASS |
| P073 | Right rear pine fork 14 | PASS |
| P074 | Right rear pine fork 15 | PASS |
| P075 | Right rear pine fork 16 | PASS |
| P076 | Right rear pine fork 17 | PASS |
| P077 | Right rear pine fork 18 | PASS |
| P078 | Right rear pine fork 19 | PASS |
| P079 | Right rear pine fork 20 | PASS |
| P080 | Right rear pine fork 21 | PASS |
| P081 | Right rear pine fork 22 | PASS |
| P082 | Right rear pine fork 23 | PASS |
| P083 | Right rear pine fork 24 | PASS |
| P084 | Left rear pine stem | PASS |
| P085 | Left rear pine fork 01 | PASS |
| P086 | Left rear pine fork 02 | PASS |
| P087 | Left rear pine fork 03 | PASS |
| P088 | Left rear pine fork 04 | PASS |
| P089 | Left rear pine fork 05 | PASS |
| P090 | Left rear pine fork 06 | PASS |
| P091 | Left rear pine fork 07 | PASS |
| P092 | Left rear pine fork 08 | PASS |
| P093 | Left rear pine fork 09 | PASS |
| P094 | Left rear pine fork 10 | PASS |
| P095 | Left rear pine fork 11 | PASS |
| P096 | Left rear pine fork 12 | PASS |
| P097 | Left rear pine fork 13 | PASS |
| P098 | Left rear pine fork 14 | PASS |
| P099 | Left rear pine fork 15 | PASS |
| P100 | Left rear pine fork 16 | PASS |
| P101 | Left rear pine fork 17 | PASS |
| P102 | Left rear pine fork 18 | PASS |
| P103 | Left rear pine fork 19 | PASS |
| P104 | Left rear pine fork 20 | PASS |
| P105 | Left rear pine fork 21 | PASS |
| P106 | Left rear pine fork 22 | PASS |
| P107 | Left rear pine fork 23 | PASS |
| P108 | Left rear pine fork 24 | PASS |
| P109 | Left front pine stem | PASS |
| P110 | Left front pine fork 01 | PASS |
| P111 | Left front pine fork 02 | PASS |
| P112 | Left front pine fork 03 | PASS |
| P113 | Left front pine fork 04 | PASS |
| P114 | Left front pine fork 05 | PASS |
| P115 | Left front pine fork 06 | PASS |
| P116 | Left front pine fork 07 | PASS |
| P117 | Left front pine fork 08 | PASS |
| P118 | Left front pine fork 09 | PASS |
| P119 | Left front pine fork 10 | PASS |
| P120 | Left front pine fork 11 | PASS |
| P121 | Left front pine fork 12 | PASS |
| P122 | Left front pine fork 13 | PASS |
| P123 | Left front pine fork 14 | PASS |
| P124 | Left front pine fork 15 | PASS |
| P125 | Left front pine fork 16 | PASS |
| P126 | Left front pine fork 17 | PASS |
| P127 | Left front pine fork 18 | PASS |
| P128 | Left front pine fork 19 | PASS |
| P129 | Left front pine fork 20 | PASS |
| P130 | Left front pine fork 21 | PASS |
| P131 | Left front pine fork 22 | PASS |
| P132 | Left front pine fork 23 | PASS |
| P133 | Left front pine fork 24 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Straw drum / floor | Continuous level support | PASS | The basal rim reaches z = 0 mm on 96 vertices in both full exports. |
| J002 | Soil / drum bottom | Seat the soil on the closed base | PASS | The fill starts at 9.5 mm and beds 0.5 mm into the internal floor. |
| J003 | Soil / inner sidewall | Fill the perimeter without spilling | PASS | The 102 mm fill radius beds against a 100.5 mm inner radius. Its crown stays below the straw edge. |
| J004 | Tall bamboo / soil | Embed the full foot | PASS | The foot starts at 22 mm and the sloping soil meets the stalk at 168.26 to 173.74 mm. |
| J005 | Tall bamboo / hollow mouth | Keep a continuous wall around the opening | PASS | The cut reaches 613 mm. The 6.4 mm radial lip closes around the pale bore and the cavity ends at a node. |
| J006 | Middle bamboo / soil | Embed the full foot | PASS | The foot starts at 22 mm and the sloping soil meets the stalk at 167.84 to 173.17 mm. |
| J007 | Middle bamboo / hollow mouth | Keep a continuous wall around the opening | PASS | The cut reaches 495 mm. The 6.4 mm radial lip closes around the pale bore and the cavity ends at a node. |
| J008 | Short bamboo / soil | Embed the full foot | PASS | The foot starts at 22 mm and the sloping soil meets the stalk at 167.93 to 173.09 mm. |
| J009 | Short bamboo / hollow mouth | Keep a continuous wall around the opening | PASS | The cut reaches 377 mm. The 6.4 mm radial lip closes around the pale bore and the cavity ends at a node. |
| J010 | Tall bamboo / middle bamboo | Separate inclined cuts and raised nodes | PASS | No triangle crosses the neighbouring culm in the main exports or LOD1. |
| J011 | Tall bamboo / short bamboo | Separate inclined cuts and raised nodes | PASS | No triangle crosses the neighbouring culm in the main exports or LOD1. |
| J012 | Middle bamboo / short bamboo | Separate inclined cuts and raised nodes | PASS | No triangle crosses the neighbouring culm in the main exports or LOD1. |
| J013 | Twisted band / drum | Grip the recessed straw waist | PASS | Contact falls between 89.92 and 110.65 mm on the main mesh and occurs in all 24 angular sectors. |
| J014 | Red tail / binding | Join over the band and hang freely | PASS | A continuous splice leads to the capped end at 17 mm above the floor. The return has a visible opening. |
| J015 | White tail / binding | Join over the band and hang freely | PASS | A continuous splice leads to the capped end at 17 mm above the floor. The return has a visible opening. |
| J016 | White tail / red tail | Cross at separate depths | PASS | The white tail passes in front of the red one. The back and underside projections and the surface intersection test show no cut-through. |
| J017 | Front pine stem / soil | Plant the stem below the free surface | PASS | The stem starts near 138 mm and emerges between 166.65 and 167.26 mm clear of the straw edge. |
| J018 | Front pine fork 01 / stem | Root the fork in its own twig | PASS | Stem contact at z = 196.10 to 203.01 mm. Other fork bases sharing this tuft at the contact region include 2, 3, 4. |
| J019 | Front pine fork 02 / stem | Root the fork in its own twig | PASS | Stem contact at z = 197.53 to 205.07 mm. Other fork bases sharing this tuft at the contact region include 1, 3, 4, 5, 6. |
| J020 | Front pine fork 03 / stem | Root the fork in its own twig | PASS | Stem contact at z = 197.97 to 205.49 mm. Other fork bases sharing this tuft at the contact region include 1, 2, 4, 5, 6, 7. |
| J021 | Front pine fork 04 / stem | Root the fork in its own twig | PASS | Stem contact at z = 200.51 to 209.14 mm. Other fork bases sharing this tuft at the contact region include 1, 2, 3, 5, 6, 7, 8. |
| J022 | Front pine fork 05 / stem | Root the fork in its own twig | PASS | Stem contact at z = 201.55 to 209.50 mm. Other fork bases sharing this tuft at the contact region include 2, 3, 4, 6, 7, 8, 9. |
| J023 | Front pine fork 06 / stem | Root the fork in its own twig | PASS | Stem contact at z = 202.60 to 211.03 mm. Other fork bases sharing this tuft at the contact region include 2, 3, 4, 5, 7, 8, 9, 10, 11. |
| J024 | Front pine fork 07 / stem | Root the fork in its own twig | PASS | Stem contact at z = 204.78 to 213.51 mm. Other fork bases sharing this tuft at the contact region include 3, 4, 5, 6, 8, 9, 10, 11, 12. |
| J025 | Front pine fork 08 / stem | Root the fork in its own twig | PASS | Stem contact at z = 205.13 to 214.05 mm. Other fork bases sharing this tuft at the contact region include 4, 5, 6, 7, 9, 10, 11, 12, 13. |
| J026 | Front pine fork 09 / stem | Root the fork in its own twig | PASS | Stem contact at z = 207.54 to 216.04 mm. Other fork bases sharing this tuft at the contact region include 5, 6, 7, 8, 10, 11, 12, 13, 14. |
| J027 | Front pine fork 10 / stem | Root the fork in its own twig | PASS | Stem contact at z = 208.94 to 217.70 mm. Other fork bases sharing this tuft at the contact region include 6, 7, 8, 9, 11, 12, 13, 14, 15. |
| J028 | Front pine fork 11 / stem | Root the fork in its own twig | PASS | Stem contact at z = 209.37 to 218.25 mm. Other fork bases sharing this tuft at the contact region include 6, 7, 8, 9, 10, 12, 13, 14, 15, 16, 19. |
| J029 | Front pine fork 12 / stem | Root the fork in its own twig | PASS | Stem contact at z = 211.50 to 220.44 mm. Other fork bases sharing this tuft at the contact region include 7, 8, 9, 10, 11, 13, 14, 15, 16, 17, 20. |
| J030 | Front pine fork 13 / stem | Root the fork in its own twig | PASS | Stem contact at z = 212.14 to 221.39 mm. Other fork bases sharing this tuft at the contact region include 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 21, 22. |
| J031 | Front pine fork 14 / stem | Root the fork in its own twig | PASS | Stem contact at z = 213.25 to 223.18 mm. Other fork bases sharing this tuft at the contact region include 9, 10, 11, 12, 13, 15, 16, 17, 18, 19, 20, 22, 23. |
| J032 | Front pine fork 15 / stem | Root the fork in its own twig | PASS | Stem contact at z = 215.06 to 224.52 mm. Other fork bases sharing this tuft at the contact region include 10, 11, 12, 13, 14, 16, 17, 18, 19, 20, 21, 22, 23, 24. |
| J033 | Front pine fork 16 / stem | Root the fork in its own twig | PASS | Stem contact at z = 215.07 to 223.85 mm. Other fork bases sharing this tuft at the contact region include 11, 12, 13, 14, 15, 17, 18, 19, 20, 21, 22, 23, 24. |
| J034 | Front pine fork 17 / stem | Root the fork in its own twig | PASS | Stem contact at z = 217.27 to 224.47 mm. Other fork bases sharing this tuft at the contact region include 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 24. |
| J035 | Front pine fork 18 / stem | Root the fork in its own twig | PASS | Stem contact at z = 217.99 to 224.21 mm. Other fork bases sharing this tuft at the contact region include 13, 14, 15, 16, 17, 19, 20, 21, 22, 23, 24. |
| J036 | Front pine fork 19 / stem | Root the fork in its own twig | PASS | Stem contact at z = 218.56 to 224.37 mm. Other fork bases sharing this tuft at the contact region include 11, 14, 15, 16, 17, 18, 20, 21, 22, 23, 24. |
| J037 | Front pine fork 20 / stem | Root the fork in its own twig | PASS | Stem contact at z = 220.20 to 224.54 mm. Other fork bases sharing this tuft at the contact region include 12, 14, 15, 16, 17, 18, 19, 21, 22, 23, 24. |
| J038 | Front pine fork 21 / stem | Root the fork in its own twig | PASS | Stem contact at z = 220.33 to 224.44 mm. Other fork bases sharing this tuft at the contact region include 13, 15, 16, 17, 18, 19, 20, 22, 23, 24. |
| J039 | Front pine fork 22 / stem | Root the fork in its own twig | PASS | Stem contact at z = 221.64 to 224.10 mm. Other fork bases sharing this tuft at the contact region include 13, 14, 15, 16, 17, 18, 19, 20, 21, 23, 24. |
| J040 | Front pine fork 23 / stem | Root the fork in its own twig | PASS | Stem contact at z = 222.58 to 224.35 mm. Other fork bases sharing this tuft at the contact region include 14, 15, 16, 17, 18, 19, 20, 21, 22, 24. |
| J041 | Front pine fork 24 / stem | Root the fork in its own twig | PASS | Stem contact at z = 222.03 to 224.47 mm. Other fork bases sharing this tuft at the contact region include 15, 16, 17, 18, 19, 20, 21, 22, 23. |
| J042 | Right front pine stem / soil | Plant the stem below the free surface | PASS | The stem starts near 138 mm and emerges between 166.61 and 167.22 mm clear of the straw edge. |
| J043 | Right front pine fork 01 / stem | Root the fork in its own twig | PASS | Stem contact at z = 197.68 to 205.07 mm. Other fork bases sharing this tuft at the contact region include 2. |
| J044 | Right front pine fork 02 / stem | Root the fork in its own twig | PASS | Stem contact at z = 200.09 to 207.74 mm. Other fork bases sharing this tuft at the contact region include 1, 3. |
| J045 | Right front pine fork 03 / stem | Root the fork in its own twig | PASS | Stem contact at z = 202.42 to 209.88 mm. Other fork bases sharing this tuft at the contact region include 2, 4. |
| J046 | Right front pine fork 04 / stem | Root the fork in its own twig | PASS | Stem contact at z = 207.52 to 216.91 mm. Other fork bases sharing this tuft at the contact region include 3, 5. |
| J047 | Right front pine fork 05 / stem | Root the fork in its own twig | PASS | Stem contact at z = 208.49 to 215.78 mm. Other fork bases sharing this tuft at the contact region include 4, 6. |
| J048 | Right front pine fork 06 / stem | Root the fork in its own twig | PASS | Stem contact at z = 212.86 to 220.66 mm. Other fork bases sharing this tuft at the contact region include 5, 7. |
| J049 | Right front pine fork 07 / stem | Root the fork in its own twig | PASS | Stem contact at z = 215.60 to 224.30 mm. Other fork bases sharing this tuft at the contact region include 6, 8. |
| J050 | Right front pine fork 08 / stem | Root the fork in its own twig | PASS | Stem contact at z = 217.87 to 226.30 mm. Other fork bases sharing this tuft at the contact region include 7, 9, 10. |
| J051 | Right front pine fork 09 / stem | Root the fork in its own twig | PASS | Stem contact at z = 221.33 to 230.70 mm. Other fork bases sharing this tuft at the contact region include 8, 10, 11. |
| J052 | Right front pine fork 10 / stem | Root the fork in its own twig | PASS | Stem contact at z = 223.82 to 233.02 mm. Other fork bases sharing this tuft at the contact region include 8, 9, 11, 12. |
| J053 | Right front pine fork 11 / stem | Root the fork in its own twig | PASS | Stem contact at z = 226.30 to 236.56 mm. Other fork bases sharing this tuft at the contact region include 9, 10, 12, 13. |
| J054 | Right front pine fork 12 / stem | Root the fork in its own twig | PASS | Stem contact at z = 229.73 to 239.66 mm. Other fork bases sharing this tuft at the contact region include 10, 11, 13, 14. |
| J055 | Right front pine fork 13 / stem | Root the fork in its own twig | PASS | Stem contact at z = 231.09 to 241.62 mm. Other fork bases sharing this tuft at the contact region include 11, 12, 14, 15, 16. |
| J056 | Right front pine fork 14 / stem | Root the fork in its own twig | PASS | Stem contact at z = 234.47 to 245.06 mm. Other fork bases sharing this tuft at the contact region include 12, 13, 15, 16, 17, 18. |
| J057 | Right front pine fork 15 / stem | Root the fork in its own twig | PASS | Stem contact at z = 236.79 to 247.42 mm. Other fork bases sharing this tuft at the contact region include 13, 14, 16, 17, 18, 19. |
| J058 | Right front pine fork 16 / stem | Root the fork in its own twig | PASS | Stem contact at z = 238.55 to 249.52 mm. Other fork bases sharing this tuft at the contact region include 13, 14, 15, 17, 18, 19, 20, 21. |
| J059 | Right front pine fork 17 / stem | Root the fork in its own twig | PASS | Stem contact at z = 242.06 to 252.48 mm. Other fork bases sharing this tuft at the contact region include 14, 15, 16, 18, 19, 20, 21, 22. |
| J060 | Right front pine fork 18 / stem | Root the fork in its own twig | PASS | Stem contact at z = 243.31 to 254.16 mm. Other fork bases sharing this tuft at the contact region include 14, 15, 16, 17, 19, 20, 21, 22, 23. |
| J061 | Right front pine fork 19 / stem | Root the fork in its own twig | PASS | Stem contact at z = 245.74 to 255.02 mm. Other fork bases sharing this tuft at the contact region include 15, 16, 17, 18, 20, 21, 22, 23, 24. |
| J062 | Right front pine fork 20 / stem | Root the fork in its own twig | PASS | Stem contact at z = 248.23 to 255.23 mm. Other fork bases sharing this tuft at the contact region include 16, 17, 18, 19, 21, 22, 23, 24. |
| J063 | Right front pine fork 21 / stem | Root the fork in its own twig | PASS | Stem contact at z = 249.12 to 255.20 mm. Other fork bases sharing this tuft at the contact region include 16, 17, 18, 19, 20, 22, 23, 24. |
| J064 | Right front pine fork 22 / stem | Root the fork in its own twig | PASS | Stem contact at z = 251.64 to 255.21 mm. Other fork bases sharing this tuft at the contact region include 17, 18, 19, 20, 21, 23, 24. |
| J065 | Right front pine fork 23 / stem | Root the fork in its own twig | PASS | Stem contact at z = 252.59 to 254.88 mm. Other fork bases sharing this tuft at the contact region include 18, 19, 20, 21, 22, 24. |
| J066 | Right front pine fork 24 / stem | Root the fork in its own twig | PASS | Stem contact at z = 253.22 to 255.13 mm. Other fork bases sharing this tuft at the contact region include 19, 20, 21, 22, 23. |
| J067 | Right rear pine stem / soil | Plant the stem below the free surface | PASS | The stem starts near 138 mm and emerges between 166.60 and 167.22 mm clear of the straw edge. |
| J068 | Right rear pine fork 01 / stem | Root the fork in its own twig | PASS | Stem contact at z = 199.71 to 206.86 mm. Other fork bases sharing this tuft at the contact region include 2. |
| J069 | Right rear pine fork 02 / stem | Root the fork in its own twig | PASS | Stem contact at z = 202.44 to 209.70 mm. Other fork bases sharing this tuft at the contact region include 1, 3. |
| J070 | Right rear pine fork 03 / stem | Root the fork in its own twig | PASS | Stem contact at z = 207.26 to 215.00 mm. Other fork bases sharing this tuft at the contact region include 2, 4. |
| J071 | Right rear pine fork 04 / stem | Root the fork in its own twig | PASS | Stem contact at z = 212.36 to 220.11 mm. Other fork bases sharing this tuft at the contact region include 3, 5. |
| J072 | Right rear pine fork 05 / stem | Root the fork in its own twig | PASS | Stem contact at z = 214.59 to 222.69 mm. Other fork bases sharing this tuft at the contact region include 4, 6. |
| J073 | Right rear pine fork 06 / stem | Root the fork in its own twig | PASS | Stem contact at z = 220.27 to 230.09 mm. Other fork bases sharing this tuft at the contact region include 5, 7. |
| J074 | Right rear pine fork 07 / stem | Root the fork in its own twig | PASS | Stem contact at z = 223.59 to 232.45 mm. Other fork bases sharing this tuft at the contact region include 6, 8. |
| J075 | Right rear pine fork 08 / stem | Root the fork in its own twig | PASS | Stem contact at z = 227.28 to 236.43 mm. Other fork bases sharing this tuft at the contact region include 7, 9. |
| J076 | Right rear pine fork 09 / stem | Root the fork in its own twig | PASS | Stem contact at z = 231.85 to 241.75 mm. Other fork bases sharing this tuft at the contact region include 8, 10. |
| J077 | Right rear pine fork 10 / stem | Root the fork in its own twig | PASS | Stem contact at z = 235.01 to 245.07 mm. Other fork bases sharing this tuft at the contact region include 9, 11. |
| J078 | Right rear pine fork 11 / stem | Root the fork in its own twig | PASS | Stem contact at z = 239.61 to 248.97 mm. Other fork bases sharing this tuft at the contact region include 10, 12. |
| J079 | Right rear pine fork 12 / stem | Root the fork in its own twig | PASS | Stem contact at z = 243.52 to 253.05 mm. Other fork bases sharing this tuft at the contact region include 11, 13. |
| J080 | Right rear pine fork 13 / stem | Root the fork in its own twig | PASS | Stem contact at z = 246.47 to 256.16 mm. Other fork bases sharing this tuft at the contact region include 12, 14. |
| J081 | Right rear pine fork 14 / stem | Root the fork in its own twig | PASS | Stem contact at z = 250.49 to 260.43 mm. Other fork bases sharing this tuft at the contact region include 13, 15, 16. |
| J082 | Right rear pine fork 15 / stem | Root the fork in its own twig | PASS | Stem contact at z = 253.10 to 263.69 mm. Other fork bases sharing this tuft at the contact region include 14, 16, 17. |
| J083 | Right rear pine fork 16 / stem | Root the fork in its own twig | PASS | Stem contact at z = 256.17 to 267.63 mm. Other fork bases sharing this tuft at the contact region include 14, 15, 17, 18. |
| J084 | Right rear pine fork 17 / stem | Root the fork in its own twig | PASS | Stem contact at z = 259.99 to 271.10 mm. Other fork bases sharing this tuft at the contact region include 15, 16, 18, 19, 20. |
| J085 | Right rear pine fork 18 / stem | Root the fork in its own twig | PASS | Stem contact at z = 262.19 to 273.95 mm. Other fork bases sharing this tuft at the contact region include 16, 17, 19, 20, 21, 22, 23. |
| J086 | Right rear pine fork 19 / stem | Root the fork in its own twig | PASS | Stem contact at z = 265.78 to 277.62 mm. Other fork bases sharing this tuft at the contact region include 17, 18, 20, 21, 22, 23, 24. |
| J087 | Right rear pine fork 20 / stem | Root the fork in its own twig | PASS | Stem contact at z = 268.27 to 277.48 mm. Other fork bases sharing this tuft at the contact region include 17, 18, 19, 21, 22, 23, 24. |
| J088 | Right rear pine fork 21 / stem | Root the fork in its own twig | PASS | Stem contact at z = 270.34 to 277.46 mm. Other fork bases sharing this tuft at the contact region include 18, 19, 20, 22, 23, 24. |
| J089 | Right rear pine fork 22 / stem | Root the fork in its own twig | PASS | Stem contact at z = 273.21 to 277.63 mm. Other fork bases sharing this tuft at the contact region include 18, 19, 20, 21, 23, 24. |
| J090 | Right rear pine fork 23 / stem | Root the fork in its own twig | PASS | Stem contact at z = 274.35 to 277.50 mm. Other fork bases sharing this tuft at the contact region include 18, 19, 20, 21, 22, 24. |
| J091 | Right rear pine fork 24 / stem | Root the fork in its own twig | PASS | Stem contact at z = 275.85 to 277.24 mm. Other fork bases sharing this tuft at the contact region include 19, 20, 21, 22, 23. |
| J092 | Left rear pine stem / soil | Plant the stem below the free surface | PASS | The stem starts near 138 mm and emerges between 166.61 and 167.22 mm clear of the straw edge. |
| J093 | Left rear pine fork 01 / stem | Root the fork in its own twig | PASS | Stem contact at z = 199.02 to 206.34 mm. Other fork bases sharing this tuft at the contact region include 2. |
| J094 | Left rear pine fork 02 / stem | Root the fork in its own twig | PASS | Stem contact at z = 201.07 to 208.43 mm. Other fork bases sharing this tuft at the contact region include 1, 3. |
| J095 | Left rear pine fork 03 / stem | Root the fork in its own twig | PASS | Stem contact at z = 206.62 to 214.48 mm. Other fork bases sharing this tuft at the contact region include 2, 4. |
| J096 | Left rear pine fork 04 / stem | Root the fork in its own twig | PASS | Stem contact at z = 210.07 to 218.42 mm. Other fork bases sharing this tuft at the contact region include 3, 5. |
| J097 | Left rear pine fork 05 / stem | Root the fork in its own twig | PASS | Stem contact at z = 213.18 to 220.84 mm. Other fork bases sharing this tuft at the contact region include 4, 6. |
| J098 | Left rear pine fork 06 / stem | Root the fork in its own twig | PASS | Stem contact at z = 217.28 to 228.88 mm. Other fork bases sharing this tuft at the contact region include 5, 7. |
| J099 | Left rear pine fork 07 / stem | Root the fork in its own twig | PASS | Stem contact at z = 221.20 to 229.81 mm. Other fork bases sharing this tuft at the contact region include 6, 8. |
| J100 | Left rear pine fork 08 / stem | Root the fork in its own twig | PASS | Stem contact at z = 225.84 to 234.03 mm. Other fork bases sharing this tuft at the contact region include 7, 9. |
| J101 | Left rear pine fork 09 / stem | Root the fork in its own twig | PASS | Stem contact at z = 229.15 to 238.24 mm. Other fork bases sharing this tuft at the contact region include 8, 10. |
| J102 | Left rear pine fork 10 / stem | Root the fork in its own twig | PASS | Stem contact at z = 231.98 to 241.22 mm. Other fork bases sharing this tuft at the contact region include 9, 11. |
| J103 | Left rear pine fork 11 / stem | Root the fork in its own twig | PASS | Stem contact at z = 236.24 to 246.08 mm. Other fork bases sharing this tuft at the contact region include 10, 12. |
| J104 | Left rear pine fork 12 / stem | Root the fork in its own twig | PASS | Stem contact at z = 239.04 to 249.30 mm. Other fork bases sharing this tuft at the contact region include 11, 13. |
| J105 | Left rear pine fork 13 / stem | Root the fork in its own twig | PASS | Stem contact at z = 242.01 to 252.99 mm. Other fork bases sharing this tuft at the contact region include 12, 14, 15. |
| J106 | Left rear pine fork 14 / stem | Root the fork in its own twig | PASS | Stem contact at z = 245.90 to 256.75 mm. Other fork bases sharing this tuft at the contact region include 13, 15, 16. |
| J107 | Left rear pine fork 15 / stem | Root the fork in its own twig | PASS | Stem contact at z = 248.01 to 259.56 mm. Other fork bases sharing this tuft at the contact region include 13, 14, 16, 17. |
| J108 | Left rear pine fork 16 / stem | Root the fork in its own twig | PASS | Stem contact at z = 251.79 to 262.97 mm. Other fork bases sharing this tuft at the contact region include 14, 15, 17, 18, 19. |
| J109 | Left rear pine fork 17 / stem | Root the fork in its own twig | PASS | Stem contact at z = 254.73 to 265.50 mm. Other fork bases sharing this tuft at the contact region include 15, 16, 18, 19, 20, 21. |
| J110 | Left rear pine fork 18 / stem | Root the fork in its own twig | PASS | Stem contact at z = 256.89 to 268.41 mm. Other fork bases sharing this tuft at the contact region include 16, 17, 19, 20, 21, 22, 23. |
| J111 | Left rear pine fork 19 / stem | Root the fork in its own twig | PASS | Stem contact at z = 260.53 to 271.35 mm. Other fork bases sharing this tuft at the contact region include 16, 17, 18, 20, 21, 22, 23, 24. |
| J112 | Left rear pine fork 20 / stem | Root the fork in its own twig | PASS | Stem contact at z = 262.21 to 271.18 mm. Other fork bases sharing this tuft at the contact region include 17, 18, 19, 21, 22, 23, 24. |
| J113 | Left rear pine fork 21 / stem | Root the fork in its own twig | PASS | Stem contact at z = 264.73 to 271.15 mm. Other fork bases sharing this tuft at the contact region include 17, 18, 19, 20, 22, 23, 24. |
| J114 | Left rear pine fork 22 / stem | Root the fork in its own twig | PASS | Stem contact at z = 267.22 to 271.35 mm. Other fork bases sharing this tuft at the contact region include 18, 19, 20, 21, 23, 24. |
| J115 | Left rear pine fork 23 / stem | Root the fork in its own twig | PASS | Stem contact at z = 268.15 to 271.42 mm. Other fork bases sharing this tuft at the contact region include 18, 19, 20, 21, 22, 24. |
| J116 | Left rear pine fork 24 / stem | Root the fork in its own twig | PASS | Stem contact at z = 269.95 to 271.27 mm. Other fork bases sharing this tuft at the contact region include 19, 20, 21, 22, 23. |
| J117 | Left front pine stem / soil | Plant the stem below the free surface | PASS | The stem starts near 138 mm and emerges between 166.60 and 167.21 mm clear of the straw edge. |
| J118 | Left front pine fork 01 / stem | Root the fork in its own twig | PASS | Stem contact at z = 197.19 to 204.88 mm. Other fork bases sharing this tuft at the contact region include 2. |
| J119 | Left front pine fork 02 / stem | Root the fork in its own twig | PASS | Stem contact at z = 199.03 to 205.98 mm. Other fork bases sharing this tuft at the contact region include 1, 3. |
| J120 | Left front pine fork 03 / stem | Root the fork in its own twig | PASS | Stem contact at z = 202.53 to 211.47 mm. Other fork bases sharing this tuft at the contact region include 2, 4. |
| J121 | Left front pine fork 04 / stem | Root the fork in its own twig | PASS | Stem contact at z = 205.94 to 213.02 mm. Other fork bases sharing this tuft at the contact region include 3, 5. |
| J122 | Left front pine fork 05 / stem | Root the fork in its own twig | PASS | Stem contact at z = 209.06 to 216.77 mm. Other fork bases sharing this tuft at the contact region include 4, 6. |
| J123 | Left front pine fork 06 / stem | Root the fork in its own twig | PASS | Stem contact at z = 212.20 to 221.43 mm. Other fork bases sharing this tuft at the contact region include 5, 7. |
| J124 | Left front pine fork 07 / stem | Root the fork in its own twig | PASS | Stem contact at z = 214.42 to 223.18 mm. Other fork bases sharing this tuft at the contact region include 6, 8. |
| J125 | Left front pine fork 08 / stem | Root the fork in its own twig | PASS | Stem contact at z = 218.49 to 227.77 mm. Other fork bases sharing this tuft at the contact region include 7, 9. |
| J126 | Left front pine fork 09 / stem | Root the fork in its own twig | PASS | Stem contact at z = 221.00 to 230.33 mm. Other fork bases sharing this tuft at the contact region include 8, 10, 11. |
| J127 | Left front pine fork 10 / stem | Root the fork in its own twig | PASS | Stem contact at z = 223.38 to 232.73 mm. Other fork bases sharing this tuft at the contact region include 9, 11, 12. |
| J128 | Left front pine fork 11 / stem | Root the fork in its own twig | PASS | Stem contact at z = 226.91 to 237.06 mm. Other fork bases sharing this tuft at the contact region include 9, 10, 12, 13. |
| J129 | Left front pine fork 12 / stem | Root the fork in its own twig | PASS | Stem contact at z = 228.85 to 238.80 mm. Other fork bases sharing this tuft at the contact region include 10, 11, 13, 14. |
| J130 | Left front pine fork 13 / stem | Root the fork in its own twig | PASS | Stem contact at z = 232.35 to 241.88 mm. Other fork bases sharing this tuft at the contact region include 11, 12, 14, 15, 16. |
| J131 | Left front pine fork 14 / stem | Root the fork in its own twig | PASS | Stem contact at z = 235.25 to 244.75 mm. Other fork bases sharing this tuft at the contact region include 12, 13, 15, 16, 17. |
| J132 | Left front pine fork 15 / stem | Root the fork in its own twig | PASS | Stem contact at z = 236.63 to 246.80 mm. Other fork bases sharing this tuft at the contact region include 13, 14, 16, 17, 18, 19. |
| J133 | Left front pine fork 16 / stem | Root the fork in its own twig | PASS | Stem contact at z = 239.95 to 250.02 mm. Other fork bases sharing this tuft at the contact region include 13, 14, 15, 17, 18, 19, 20, 21. |
| J134 | Left front pine fork 17 / stem | Root the fork in its own twig | PASS | Stem contact at z = 241.44 to 252.42 mm. Other fork bases sharing this tuft at the contact region include 14, 15, 16, 18, 19, 20, 21, 22. |
| J135 | Left front pine fork 18 / stem | Root the fork in its own twig | PASS | Stem contact at z = 243.73 to 255.07 mm. Other fork bases sharing this tuft at the contact region include 15, 16, 17, 19, 20, 21, 22, 23. |
| J136 | Left front pine fork 19 / stem | Root the fork in its own twig | PASS | Stem contact at z = 246.56 to 255.64 mm. Other fork bases sharing this tuft at the contact region include 15, 16, 17, 18, 20, 21, 22, 23, 24. |
| J137 | Left front pine fork 20 / stem | Root the fork in its own twig | PASS | Stem contact at z = 247.61 to 255.34 mm. Other fork bases sharing this tuft at the contact region include 16, 17, 18, 19, 21, 22, 23, 24. |
| J138 | Left front pine fork 21 / stem | Root the fork in its own twig | PASS | Stem contact at z = 250.21 to 255.46 mm. Other fork bases sharing this tuft at the contact region include 16, 17, 18, 19, 20, 22, 23, 24. |
| J139 | Left front pine fork 22 / stem | Root the fork in its own twig | PASS | Stem contact at z = 251.69 to 255.34 mm. Other fork bases sharing this tuft at the contact region include 17, 18, 19, 20, 21, 23, 24. |
| J140 | Left front pine fork 23 / stem | Root the fork in its own twig | PASS | Stem contact at z = 252.50 to 255.52 mm. Other fork bases sharing this tuft at the contact region include 18, 19, 20, 21, 22, 24. |
| J141 | Left front pine fork 24 / stem | Root the fork in its own twig | PASS | Stem contact at z = 253.96 to 255.64 mm. Other fork bases sharing this tuft at the contact region include 19, 20, 21, 22, 23. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 5 — PASS

- **Reviewed At**: `2026-12-26T02:06:48.367260+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A Japanese New Year kadomatsu arrangement with three diagonal-cut bamboo culms, pine sprigs and a straw base bound in red and white cord.
- **Summary**: The three cut culms, five pine sprays and bound straw drum agree in all views and on reimport. I verified the 18 retained hashes and the change to the collision FBX. Both 4,998-triangle exports and the 4,302-triangle LOD1 have 131 closed, outward-facing components with zero self-intersections. Inter-component contacts follow the planting, binding and needle roots. Both UV sets have zero collapsed or overlapping faces on either FBX split. The floor, rope and pine bases were also checked in additional direct projections.

### Structural Review

- **fastening**: Each of the 120 individual needles intersects its own stem on both levels. All five stems and three bamboo bases are sunk into the fill. The cord is a continuous closed component, in contact with the compressed drum in every 15-degree sector. Two tails emerge from the front hitch without exposed breaks.
- **load_path**: The culms start at height 22 mm within the fill. The lower fill touches the 10 mm bottom of the drum. The bamboo hollows stop at internal nodes, with walls about 6.4 mm thick at the cut. The two helical colours bind the outer straw around its waist.
- **stability**: The broad 96-point base starts at zero with a 118.67 mm geometric support margin. The LOD1 minimum differs by 0.008 mm below zero. The closed 44-triangle convex collider has eight points at zero and retains 89.60 percent of the visible support hull area. It tapers around the foliage and the high cut. Small spaces among stems and needles lie inside the simplified envelope.
- **material_grain_direction**: Bamboo fibres run along the stalks with a lighter radial band at each slanted cut. The straw runs vertically with short cut ends on the rim and underside. The alternating cord colours have diagonal fibre marks following the twist. The fan of needles on each stem has a consistent rooted direction.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Straw drum | PASS |
| P002 | Soil fill | PASS |
| P003 | Tall bamboo | PASS |
| P004 | Middle bamboo | PASS |
| P005 | Short bamboo | PASS |
| P006 | Red and white rope with two tails | PASS |
| P007 | Collision hull | PASS |
| P008 | Front pine stem | PASS |
| P009 | Front spray, needle 1 | PASS |
| P010 | Front spray, needle 2 | PASS |
| P011 | Front spray, needle 3 | PASS |
| P012 | Front spray, needle 4 | PASS |
| P013 | Front spray, needle 5 | PASS |
| P014 | Front spray, needle 6 | PASS |
| P015 | Front spray, needle 7 | PASS |
| P016 | Front spray, needle 8 | PASS |
| P017 | Front spray, needle 9 | PASS |
| P018 | Front spray, needle 10 | PASS |
| P019 | Front spray, needle 11 | PASS |
| P020 | Front spray, needle 12 | PASS |
| P021 | Front spray, needle 13 | PASS |
| P022 | Front spray, needle 14 | PASS |
| P023 | Front spray, needle 15 | PASS |
| P024 | Front spray, needle 16 | PASS |
| P025 | Front spray, needle 17 | PASS |
| P026 | Front spray, needle 18 | PASS |
| P027 | Front spray, needle 19 | PASS |
| P028 | Front spray, needle 20 | PASS |
| P029 | Front spray, needle 21 | PASS |
| P030 | Front spray, needle 22 | PASS |
| P031 | Front spray, needle 23 | PASS |
| P032 | Front spray, needle 24 | PASS |
| P033 | Front right pine stem | PASS |
| P034 | Front right spray, needle 1 | PASS |
| P035 | Front right spray, needle 2 | PASS |
| P036 | Front right spray, needle 3 | PASS |
| P037 | Front right spray, needle 4 | PASS |
| P038 | Front right spray, needle 5 | PASS |
| P039 | Front right spray, needle 6 | PASS |
| P040 | Front right spray, needle 7 | PASS |
| P041 | Front right spray, needle 8 | PASS |
| P042 | Front right spray, needle 9 | PASS |
| P043 | Front right spray, needle 10 | PASS |
| P044 | Front right spray, needle 11 | PASS |
| P045 | Front right spray, needle 12 | PASS |
| P046 | Front right spray, needle 13 | PASS |
| P047 | Front right spray, needle 14 | PASS |
| P048 | Front right spray, needle 15 | PASS |
| P049 | Front right spray, needle 16 | PASS |
| P050 | Front right spray, needle 17 | PASS |
| P051 | Front right spray, needle 18 | PASS |
| P052 | Front right spray, needle 19 | PASS |
| P053 | Front right spray, needle 20 | PASS |
| P054 | Front right spray, needle 21 | PASS |
| P055 | Front right spray, needle 22 | PASS |
| P056 | Front right spray, needle 23 | PASS |
| P057 | Front right spray, needle 24 | PASS |
| P058 | Rear right pine stem | PASS |
| P059 | Rear right spray, needle 1 | PASS |
| P060 | Rear right spray, needle 2 | PASS |
| P061 | Rear right spray, needle 3 | PASS |
| P062 | Rear right spray, needle 4 | PASS |
| P063 | Rear right spray, needle 5 | PASS |
| P064 | Rear right spray, needle 6 | PASS |
| P065 | Rear right spray, needle 7 | PASS |
| P066 | Rear right spray, needle 8 | PASS |
| P067 | Rear right spray, needle 9 | PASS |
| P068 | Rear right spray, needle 10 | PASS |
| P069 | Rear right spray, needle 11 | PASS |
| P070 | Rear right spray, needle 12 | PASS |
| P071 | Rear right spray, needle 13 | PASS |
| P072 | Rear right spray, needle 14 | PASS |
| P073 | Rear right spray, needle 15 | PASS |
| P074 | Rear right spray, needle 16 | PASS |
| P075 | Rear right spray, needle 17 | PASS |
| P076 | Rear right spray, needle 18 | PASS |
| P077 | Rear right spray, needle 19 | PASS |
| P078 | Rear right spray, needle 20 | PASS |
| P079 | Rear right spray, needle 21 | PASS |
| P080 | Rear right spray, needle 22 | PASS |
| P081 | Rear right spray, needle 23 | PASS |
| P082 | Rear right spray, needle 24 | PASS |
| P083 | Rear left pine stem | PASS |
| P084 | Rear left spray, needle 1 | PASS |
| P085 | Rear left spray, needle 2 | PASS |
| P086 | Rear left spray, needle 3 | PASS |
| P087 | Rear left spray, needle 4 | PASS |
| P088 | Rear left spray, needle 5 | PASS |
| P089 | Rear left spray, needle 6 | PASS |
| P090 | Rear left spray, needle 7 | PASS |
| P091 | Rear left spray, needle 8 | PASS |
| P092 | Rear left spray, needle 9 | PASS |
| P093 | Rear left spray, needle 10 | PASS |
| P094 | Rear left spray, needle 11 | PASS |
| P095 | Rear left spray, needle 12 | PASS |
| P096 | Rear left spray, needle 13 | PASS |
| P097 | Rear left spray, needle 14 | PASS |
| P098 | Rear left spray, needle 15 | PASS |
| P099 | Rear left spray, needle 16 | PASS |
| P100 | Rear left spray, needle 17 | PASS |
| P101 | Rear left spray, needle 18 | PASS |
| P102 | Rear left spray, needle 19 | PASS |
| P103 | Rear left spray, needle 20 | PASS |
| P104 | Rear left spray, needle 21 | PASS |
| P105 | Rear left spray, needle 22 | PASS |
| P106 | Rear left spray, needle 23 | PASS |
| P107 | Rear left spray, needle 24 | PASS |
| P108 | Front left pine stem | PASS |
| P109 | Front left spray, needle 1 | PASS |
| P110 | Front left spray, needle 2 | PASS |
| P111 | Front left spray, needle 3 | PASS |
| P112 | Front left spray, needle 4 | PASS |
| P113 | Front left spray, needle 5 | PASS |
| P114 | Front left spray, needle 6 | PASS |
| P115 | Front left spray, needle 7 | PASS |
| P116 | Front left spray, needle 8 | PASS |
| P117 | Front left spray, needle 9 | PASS |
| P118 | Front left spray, needle 10 | PASS |
| P119 | Front left spray, needle 11 | PASS |
| P120 | Front left spray, needle 12 | PASS |
| P121 | Front left spray, needle 13 | PASS |
| P122 | Front left spray, needle 14 | PASS |
| P123 | Front left spray, needle 15 | PASS |
| P124 | Front left spray, needle 16 | PASS |
| P125 | Front left spray, needle 17 | PASS |
| P126 | Front left spray, needle 18 | PASS |
| P127 | Front left spray, needle 19 | PASS |
| P128 | Front left spray, needle 20 | PASS |
| P129 | Front left spray, needle 21 | PASS |
| P130 | Front left spray, needle 22 | PASS |
| P131 | Front left spray, needle 23 | PASS |
| P132 | Front left spray, needle 24 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Straw drum / ground | Support the arrangement | PASS | The fluted base sits on a broad plane. The close-up and underside show no stray end below the base. |
| J002 | Fill / drum | Seat the planting | PASS | The fill starts at height 9.5 mm against the 10 mm floor. The buried overlap stays inside the closed straw base. |
| J003 | Tall bamboo / fill | Anchor the culm | PASS | The lower end is embedded more than 140 mm into the fill and clears the bottom of the drum. The culm is clear of both neighbours. |
| J004 | Tall bamboo / slanted rim and hollow | Close the wall around an open cut | PASS | The 31 mm outer radius surrounds a 24.6 mm inner radius. The highest edge is at 613 mm and the hollow terminates at height 480 mm. |
| J005 | Middle bamboo / fill | Anchor the culm | PASS | The lower end is embedded more than 140 mm into the fill and clears the bottom of the drum. The culm is clear of both neighbours. |
| J006 | Middle bamboo / slanted rim and hollow | Close the wall around an open cut | PASS | The 30 mm outer radius surrounds a 23.6 mm inner radius. The highest edge is at 495 mm and the hollow terminates at height 370 mm. |
| J007 | Short bamboo / fill | Anchor the culm | PASS | The lower end is embedded more than 140 mm into the fill and clears the bottom of the drum. The culm is clear of both neighbours. |
| J008 | Short bamboo / slanted rim and hollow | Close the wall around an open cut | PASS | The 29 mm outer radius surrounds a 22.6 mm inner radius. The highest edge is at 377 mm and the hollow terminates at height 256 mm. |
| J009 | Braided cord / straw | Bind the compressed waist | PASS | All 24 angular sectors have contact in the full exports and LOD1. The outside of the braid clears the straw between turns. |
| J010 | Red and white turns / front tails | Secure the tied ends | PASS | Top and lower views show the crossover and returned ends. The entire rope is closed and free of self-crossings. The lowest tail stops 17 mm above ground. |
| J011 | Front stem / fill | Anchor the spray | PASS | The stem begins near 137.51 mm within the fill and passes through the soil surface with no break above the rim. |
| J012 | Front spray, needle 1 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J013 | Front spray, needle 2 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J014 | Front spray, needle 3 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J015 | Front spray, needle 4 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J016 | Front spray, needle 5 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J017 | Front spray, needle 6 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J018 | Front spray, needle 7 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J019 | Front spray, needle 8 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J020 | Front spray, needle 9 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J021 | Front spray, needle 10 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J022 | Front spray, needle 11 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J023 | Front spray, needle 12 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J024 | Front spray, needle 13 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J025 | Front spray, needle 14 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J026 | Front spray, needle 15 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J027 | Front spray, needle 16 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J028 | Front spray, needle 17 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J029 | Front spray, needle 18 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J030 | Front spray, needle 19 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J031 | Front spray, needle 20 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J032 | Front spray, needle 21 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J033 | Front spray, needle 22 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J034 | Front spray, needle 23 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J035 | Front spray, needle 24 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J036 | Front right stem / fill | Anchor the spray | PASS | The stem begins near 137.51 mm within the fill and passes through the soil surface with no break above the rim. |
| J037 | Front right spray, needle 1 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J038 | Front right spray, needle 2 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J039 | Front right spray, needle 3 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J040 | Front right spray, needle 4 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J041 | Front right spray, needle 5 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J042 | Front right spray, needle 6 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J043 | Front right spray, needle 7 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J044 | Front right spray, needle 8 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J045 | Front right spray, needle 9 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J046 | Front right spray, needle 10 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J047 | Front right spray, needle 11 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J048 | Front right spray, needle 12 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J049 | Front right spray, needle 13 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J050 | Front right spray, needle 14 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J051 | Front right spray, needle 15 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J052 | Front right spray, needle 16 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J053 | Front right spray, needle 17 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J054 | Front right spray, needle 18 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J055 | Front right spray, needle 19 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J056 | Front right spray, needle 20 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J057 | Front right spray, needle 21 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J058 | Front right spray, needle 22 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J059 | Front right spray, needle 23 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J060 | Front right spray, needle 24 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J061 | Rear right stem / fill | Anchor the spray | PASS | The stem begins near 137.51 mm within the fill and passes through the soil surface with no break above the rim. |
| J062 | Rear right spray, needle 1 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J063 | Rear right spray, needle 2 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J064 | Rear right spray, needle 3 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J065 | Rear right spray, needle 4 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J066 | Rear right spray, needle 5 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J067 | Rear right spray, needle 6 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J068 | Rear right spray, needle 7 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J069 | Rear right spray, needle 8 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J070 | Rear right spray, needle 9 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J071 | Rear right spray, needle 10 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J072 | Rear right spray, needle 11 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J073 | Rear right spray, needle 12 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J074 | Rear right spray, needle 13 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J075 | Rear right spray, needle 14 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J076 | Rear right spray, needle 15 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J077 | Rear right spray, needle 16 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J078 | Rear right spray, needle 17 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J079 | Rear right spray, needle 18 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J080 | Rear right spray, needle 19 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J081 | Rear right spray, needle 20 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J082 | Rear right spray, needle 21 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J083 | Rear right spray, needle 22 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J084 | Rear right spray, needle 23 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J085 | Rear right spray, needle 24 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J086 | Rear left stem / fill | Anchor the spray | PASS | The stem begins near 137.51 mm within the fill and passes through the soil surface with no break above the rim. |
| J087 | Rear left spray, needle 1 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J088 | Rear left spray, needle 2 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J089 | Rear left spray, needle 3 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J090 | Rear left spray, needle 4 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J091 | Rear left spray, needle 5 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J092 | Rear left spray, needle 6 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J093 | Rear left spray, needle 7 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J094 | Rear left spray, needle 8 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J095 | Rear left spray, needle 9 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J096 | Rear left spray, needle 10 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J097 | Rear left spray, needle 11 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J098 | Rear left spray, needle 12 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J099 | Rear left spray, needle 13 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J100 | Rear left spray, needle 14 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J101 | Rear left spray, needle 15 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J102 | Rear left spray, needle 16 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J103 | Rear left spray, needle 17 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J104 | Rear left spray, needle 18 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J105 | Rear left spray, needle 19 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J106 | Rear left spray, needle 20 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J107 | Rear left spray, needle 21 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J108 | Rear left spray, needle 22 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J109 | Rear left spray, needle 23 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J110 | Rear left spray, needle 24 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J111 | Front left stem / fill | Anchor the spray | PASS | The stem begins near 137.51 mm within the fill and passes through the soil surface with no break above the rim. |
| J112 | Front left spray, needle 1 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J113 | Front left spray, needle 2 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J114 | Front left spray, needle 3 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J115 | Front left spray, needle 4 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J116 | Front left spray, needle 5 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J117 | Front left spray, needle 6 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J118 | Front left spray, needle 7 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J119 | Front left spray, needle 8 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J120 | Front left spray, needle 9 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J121 | Front left spray, needle 10 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J122 | Front left spray, needle 11 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J123 | Front left spray, needle 12 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J124 | Front left spray, needle 13 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J125 | Front left spray, needle 14 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J126 | Front left spray, needle 15 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J127 | Front left spray, needle 16 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J128 | Front left spray, needle 17 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J129 | Front left spray, needle 18 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J130 | Front left spray, needle 19 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J131 | Front left spray, needle 20 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J132 | Front left spray, needle 21 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J133 | Front left spray, needle 22 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J134 | Front left spray, needle 23 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J135 | Front left spray, needle 24 / stem | Root the needle | PASS | This closed six-triangle needle meets the stem of its own spray in the full and reduced meshes. |
| J136 | Collision hull / drum and stalks | Follow the broad footprint and tallest stalk | PASS | Outside dimensions are 324.43 by 303.64 by 613 mm, with the same floor and top height as the primary model. The hull omits local scallops and spans the gaps between foliage and bamboo. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 6 — PASS

- **Reviewed At**: `2026-12-26T02:31:42.871377+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A kadomatsu with three diagonal-cut bamboo stalks, pine sprays and a straw planter bound with a red and white cord.
- **Summary**: The diagonal hollow cuts, pale rims, dark nodes, five sprays and twisted two-color binding remain distinct in the close views and reimports. The main files have 4998 triangles and the LOD has 4302. The 131 closed shells at either level have positive volume and no self-crossings. Both UV sets are free of zero-area faces and positive-area overlaps in GLB and on either diagonal in both FBXs. The textures match their packed channels. The tallest tip changes by less than 0.44 mm at the lower level.

### Structural Review

- **fastening**: The soil is contained by a closed straw drum and supports three separately inserted culms and five stems. All 120 needles touch their own stems. The red and white tie is a single closed form cinched around the waist, with both hanging ends above the floor.
- **load_path**: The culms and stems enter the fill below its free surface. The fill bears against the drum walls and bottom, which transfers the weight to a flat continuous base.
- **stability**: The main export has 96 points on the ground and a projected uniform-volume centroid 118.7 mm inside its support hull. The LOD retains 24 points and a 119 mm margin. The proxy shares the floor plane.
- **material_grain_direction**: Green longitudinal streaks follow the bamboo and the cut edges turn into pale inner walls. Vertical straw fibers change to short end texture at the rim and base. The two cord colors have diagonal fiber marks. Stems and needles differ from the cut bamboo and soil.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | kadomatsu_straw_drum | PASS |
| P002 | kadomatsu_soil | PASS |
| P003 | kadomatsu_culm_tall | PASS |
| P004 | kadomatsu_culm_middle | PASS |
| P005 | kadomatsu_culm_short | PASS |
| P006 | kadomatsu_cinched_rope | PASS |
| P007 | kadomatsu_pine_stem_0 | PASS |
| P008 | kadomatsu_pine_needles_0 | PASS |
| P009 | kadomatsu_pine_stem_1 | PASS |
| P010 | kadomatsu_pine_needles_1 | PASS |
| P011 | kadomatsu_pine_stem_2 | PASS |
| P012 | kadomatsu_pine_needles_2 | PASS |
| P013 | kadomatsu_pine_stem_3 | PASS |
| P014 | kadomatsu_pine_needles_3 | PASS |
| P015 | kadomatsu_pine_stem_4 | PASS |
| P016 | kadomatsu_pine_needles_4 | PASS |
| P017 | Red loop and tail | PASS |
| P018 | White loop and tail | PASS |
| P019 | Convex collision hull | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Straw drum / ground | bear | PASS | The broad scalloped bottom rests at zero. The lowest point on the cord is 17 mm above the floor. |
| J002 | Drum / soil | contain | PASS | The floor is 10 mm thick. Soil starts 0.5 mm inside the floor and overlaps the inner wall by about 1.5 mm, with the sloped surface below the straw lip. |
| J003 | Tall bamboo / soil | embed | PASS | The foot ends at 22 mm height, over 140 mm below the soil surface. It contacts only fill and clears the other culms. |
| J004 | Tall bamboo / nodes / open cut | form | PASS | The 31 mm outer radius continues into a sloping rim from 520 to 613 mm with a 6.4 mm radial wall. The cavity closes at the node near 480 mm. |
| J005 | Middle bamboo / soil | embed | PASS | The foot ends at 22 mm height, over 140 mm below the soil surface. It contacts only fill and clears the other culms. |
| J006 | Middle bamboo / nodes / open cut | form | PASS | The 30 mm outer radius continues into a sloping rim from 405 to 495 mm with a 6.4 mm radial wall. The cavity closes at the node near 370 mm. |
| J007 | Short bamboo / soil | embed | PASS | The foot ends at 22 mm height, over 140 mm below the soil surface. It contacts only fill and clears the other culms. |
| J008 | Short bamboo / nodes / open cut | form | PASS | The 29 mm outer radius continues into a sloping rim from 290 to 377 mm with a 6.4 mm radial wall. The cavity closes at the node near 256 mm. |
| J009 | Pine stem 0 / fill | embed | PASS | The stem runs from 137.51 to 224.57 mm and passes through the fill without emerging through the drum. |
| J010 | Pine needles 0 / stem 0 | branch | PASS | All 24 needle solids in this spray meet their stem at both detail levels. Neighboring bases interleave in the tuft, with separate tapered tips and no detached foliage. |
| J011 | Pine stem 1 / fill | embed | PASS | The stem runs from 137.51 to 255.32 mm and passes through the fill without emerging through the drum. |
| J012 | Pine needles 1 / stem 1 | branch | PASS | All 24 needle solids in this spray meet their stem at both detail levels. Neighboring bases interleave in the tuft, with separate tapered tips and no detached foliage. |
| J013 | Pine stem 2 / fill | embed | PASS | The stem runs from 137.51 to 277.63 mm and passes through the fill without emerging through the drum. |
| J014 | Pine needles 2 / stem 2 | branch | PASS | All 24 needle solids in this spray meet their stem at both detail levels. Neighboring bases interleave in the tuft, with separate tapered tips and no detached foliage. |
| J015 | Pine stem 3 / fill | embed | PASS | The stem runs from 137.51 to 271.44 mm and passes through the fill without emerging through the drum. |
| J016 | Pine needles 3 / stem 3 | branch | PASS | All 24 needle solids in this spray meet their stem at both detail levels. Neighboring bases interleave in the tuft, with separate tapered tips and no detached foliage. |
| J017 | Pine stem 4 / fill | embed | PASS | The stem runs from 137.51 to 255.66 mm and passes through the fill without emerging through the drum. |
| J018 | Pine needles 4 / stem 4 | branch | PASS | All 24 needle solids in this spray meet their stem at both detail levels. Neighboring bases interleave in the tuft, with separate tapered tips and no detached foliage. |
| J019 | Twisted cord / straw waist | bind | PASS | Contact samples extend around all 24 angular sectors of the waist. The tie presses into the ribbing without disappearing through the wall. |
| J020 | Red return / twisted band | splice | PASS | The curved return meets the band and descends on the front. The close views from either side of the knot agree with a continuous shell and no self-crossings. |
| J021 | White return / twisted band | splice | PASS | The curved return meets the band and descends on the front. The close views from either side of the knot agree with a continuous shell and no self-crossings. |
| J022 | Collision hull / drum / foliage | approximate | PASS | The closed 44-triangle hull follows the base, outer sprays and tallest tip, spanning spaces between individual stems. Its floor footprint overlaps the support hull by 89.6 percent intersection over union. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

Reworked the cord and knot around the bundle. The loops now share connected edges at the tie. Preserved the join and separate UV islands at both detail levels to prevent pigment bleeding onto the stalks.
