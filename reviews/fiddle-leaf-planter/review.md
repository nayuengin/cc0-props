# Independent Adversarial 3D Review — `fiddle-leaf-planter`

- **Final Verdict**: **PASS** (Round 4)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=3`, `S3=3`
- **Blind Identification**: A potted fiddle-leaf fig in a cream ceramic pot, held by a four-legged wooden plant stand. Recognised at once as an indoor houseplant. I did not notice any fluting on the pot before reading the metadata.
- **Summary**: Rejected on three S2 findings: the leaves show ripple and stripe artefacts, the fluting that gives the prop its name cannot be seen, and the front leaf has a spiky base in the hero view. The stand joinery, pot wall, planted trunk, normals and exports are sound.

### Structural Review

- **fastening**: PASS - The stand uses through-tenons at the legs and a half-lap where the rails cross.
- **load_path**: PASS - The pot rests on the crossed rails, which carry the weight through the tenons into four legs.
- **stability**: PASS - The centre of mass is centred at 0.46 m height, with a 104 mm margin.
- **material_grain_direction**: PASS - Grain runs along the length of the legs and rails.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | planter | FAIL |
| P02 | soil | PASS |
| P03 | stand_rail_x | PASS |
| P04 | stand_rail_y | PASS |
| P05 | stand_leg_1 to stand_leg_4 | PASS |
| P06 | fig_trunk | PASS |
| P07 | fig_branch_left | PASS |
| P08 | fig_branch_right | PASS |
| P09 | fig_leaf_01 to fig_leaf_14 | FAIL |
| P10 | fig_petiole_01 to fig_petiole_14 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | stand legs <-> ground | grounding | PASS | All four legs end at z=0, and Macro 1 shows the feet on the floor. |
| J02 | stand rails <-> stand legs | through-tenon | PASS | The rails pass right through the legs and stand about 1.5 mm proud on the outside. The tenon ends are hard to see (F04). |
| J03 | stand_rail_x <-> stand_rail_y | half-lap | PASS | Both rails cross in the same 135-165 mm height band, and the section shows solid material at the crossing. |
| J04 | planter <-> stand rails | resting | PASS | The pot base at z=164 mm sits on the rail tops at z=165 mm, so there is real contact. |
| J05 | soil <-> planter | fill | PASS | The section shows a pot wall with real thickness and soil filling the inside. |
| J06 | fig_trunk <-> soil | planted | PASS | The trunk continues about 75 mm below the soil surface. |
| J07 | fig branches <-> fig_trunk | organic branch | PASS | The branches start inside the trunk with no gap, but there is no swelling at the junction (F05). |
| J08 | fig petioles <-> trunk and branches | leaf node | PASS | The petioles in Macro 3 start inside the wood. None were seen floating. |
| J09 | fig petioles <-> fig leaves | leaf base | PASS | Each petiole overlaps the base of its leaf and leads into the midrib. |

### Findings

- **F01 [S2]** — `Leaf surfaces - 04 Macro 4, 01 hero (outer left and right leaves), 02 Front view`
  - *Observed*: The leaf in Macro 4 is covered in fine parallel ripples that ignore the vein direction, the side veins have stair-stepped edges, and the gloss breaks into white stripes next to each vein. The stripes are still visible at hero distance, and some leaves look speckled in the Front view.
  - *Impact*: The leaves are what this prop is about. The striping makes them look like printed plastic, or like a different, zebra-patterned plant, and it is likely to shimmer in VR.
  - *Fix*: Remove the ripple layer from the leaf normal and albedo, soften the normal strength, and raise leaf roughness so highlights stay broad. Give the leaf islands more texture space, or bake at 2048, so the veins have clean edges.
- **F02 [S2]** — `Pot body - 01 hero, 02 all side views, 03 clay`
  - *Observed*: The name and both descriptions promise a fluted planter with vertical grooves, but the pot looks smooth in the hero, side and clay views. Only faint vertical shading bands show, and they read as low-poly facets. The pot uses 1436 of the 4850 triangles (30 %).
  - *Impact*: The feature the prop is named after cannot be seen, and the triangles spent on it look like a shading error.
  - *Fix*: Cut flutes that clearly read: about 24 to 28 of them, at least 3-4 mm deep with defined ridges, ending cleanly below the rim and above the foot. Confirm they show in the clay render. If the pot is meant to be smooth, simplify it and remove fluting from the name and descriptions.
- **F03 [S2]** — `Leaf outlines - 01 hero and 03 clay (front leaf), 04 Macro 4`
  - *Observed*: The base of the front leaf shows as a row of small spikes, like a crown, in the middle of the hero view. In Macro 4 the leaf edge is a run of straight chords.
  - *Impact*: Soft, rounded violin-shaped lobes identify this species, and the most visible leaf breaks that shape.
  - *Fix*: Round the lobes at the leaf base with a few more outline points and smooth the wave along the edge. The triangles can come from the pot.
- **F04 [S3]** — `Oak stand and bark - 04 Macro 1, Macro 2 and Macro 3`
  - *Observed*: The oak grain and the bark are blurred dark smears with stair-stepped edges, and the through-tenon end in Macro 1 can hardly be told apart from the leg.
  - *Impact*: The stand looks soft up close, and its best joinery detail goes unnoticed.
  - *Fix*: Give the stand and trunk more texture space, and show the tenon end with end grain and a thin joint line.
- **F05 [S3]** — `Branch and petiole junctions - 04 Macro 3`
  - *Observed*: The branches and bright green petioles run straight into the wood with a hard line and no swelling or leaf scar.
  - *Impact*: The junctions look inserted rather than grown.
  - *Fix*: Widen the first ring of each branch into a small collar, and add a slight node bump under each petiole.
- **F06 [S3]** — `Soil surface - 04 Macro 2`
  - *Observed*: The soil is a smooth brown surface with almost no crumb structure.
  - *Impact*: It looks like felt when seen from above.
  - *Fix*: Add stronger grain in the normal map and a few small raised clumps or bark chips.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-26T06:02:14.298333+00:00`
- **Severity**: `S0=0`, `S1=1`, `S2=0`, `S3=0`
- **Blind Identification**: A broad-leaved houseplant, possibly a fiddle-leaf fig, in a cream tapered pot with dark soil on a raised wood stand.
- **Summary**: Two of the fourteen leaf blades cut through their own undersides. The intersections are small in the full mesh and longer in the reduced mesh. The other leaves, branch attachments, pot and timber frame are supported. I checked the six inspection sheets, the six previews, the full GLB and FBX at 4,986 triangles each, the 3,630-triangle reduced FBX and all ten collision bodies. Both UV sets have zero collapsed triangles and zero positive-area overlaps. The normal and tangent checks and the supplied reimport comparison agree with the intact surrounding geometry.

### Structural Review

- **fastening**: Shouldered through tenons hold four uprights to a pair of half-lapped rails. The flared vessel has a 14 mm bottom and approximately 13 to 16 mm side walls. Soil is inset under the rim. The trunk and both branches interlock with their hosts, as do all petioles. Two leaf tips lose thickness locally.
- **load_path**: Each blade transfers to a petiole and branch or trunk. The trunk enters the soil by roughly 70 mm. The vessel rests on both rails at 165 mm, and the rails bear on four legs.
- **stability**: Four flat feet reach the same zero plane. The uniform-density centroid projects about 105 mm within the support polygon. All four collision feet touch that plane and cover the visible pads. Two convex masses approximate the airy canopy and fill some gaps between blades.
- **material_grain_direction**: The uprights carry longitudinal wood grain and the rails read along their spans. Light ceramic, coarse soil and branching bark are distinct. Midribs and lighter undersides follow the curved greenery. All six 2048-square maps match the embedded albedo, tangent normal and packed surface channels.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Flared ceramic pot and rim | PASS |
| P002 | Soil volume | PASS |
| P003 | X rail | PASS |
| P004 | Y rail | PASS |
| P005 | Upright +X | PASS |
| P006 | Upright +Y | PASS |
| P007 | Upright -X | PASS |
| P008 | Upright -Y | PASS |
| P009 | Trunk | PASS |
| P010 | Left fork | PASS |
| P011 | Right fork | PASS |
| P012 | Blade 01 | PASS |
| P013 | Petiole 01 | PASS |
| P014 | Blade 02 | FAIL |
| P015 | Petiole 02 | PASS |
| P016 | Blade 03 | PASS |
| P017 | Petiole 03 | PASS |
| P018 | Blade 04 | PASS |
| P019 | Petiole 04 | PASS |
| P020 | Blade 05 | PASS |
| P021 | Petiole 05 | PASS |
| P022 | Blade 06 | PASS |
| P023 | Petiole 06 | PASS |
| P024 | Blade 07 | PASS |
| P025 | Petiole 07 | PASS |
| P026 | Blade 08 | PASS |
| P027 | Petiole 08 | PASS |
| P028 | Blade 09 | PASS |
| P029 | Petiole 09 | PASS |
| P030 | Blade 10 | PASS |
| P031 | Petiole 10 | PASS |
| P032 | Blade 11 | FAIL |
| P033 | Petiole 11 | PASS |
| P034 | Blade 12 | PASS |
| P035 | Petiole 12 | PASS |
| P036 | Blade 13 | PASS |
| P037 | Petiole 13 | PASS |
| P038 | Blade 14 | PASS |
| P039 | Petiole 14 | PASS |
| P040 | Convex collision body 01 | PASS |
| P041 | Convex collision body 02 | PASS |
| P042 | Convex collision body 03 | PASS |
| P043 | Convex collision body 04 | PASS |
| P044 | Convex collision body 05 | PASS |
| P045 | Convex collision body 06 | PASS |
| P046 | Convex collision body 07 | PASS |
| P047 | Convex collision body 08 | PASS |
| P048 | Convex collision body 09 | PASS |
| P049 | Convex collision body 10 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Pot / soil | Contain fill | PASS | The fill keys into the inside wall and stops 25.24 mm below the rim. No soil escapes the outer shell. |
| J002 | Pot / X rail | Vertical bearing | PASS | At z = 165 mm the bearing area is 3800.04 square mm at full detail and 3794.67 at reduced detail. |
| J003 | Pot / Y rail | Vertical bearing | PASS | At z = 165 mm the bearing area is 3476.04 square mm at full detail and 3470.67 at reduced detail. |
| J004 | X rail / Y rail | Central half lap | PASS | The stepped seats share 1,404 square mm of opposed contact. |
| J005 | +X upright / X rail | Through tenon | PASS | The 18 by 16 mm through tenon seats against the upright with 2,088 square mm total contact. |
| J006 | +X foot / ground and UCX 1 | Floor support | PASS | At zero height a 243.36 square mm collision pad covers 218.86 square mm of the main footprint and 217.72 square mm at reduced detail. |
| J007 | +Y upright / Y rail | Through tenon | PASS | The 18 by 16 mm through tenon seats against the upright with 2,088 square mm total contact. |
| J008 | +Y foot / ground and UCX 2 | Floor support | PASS | At zero height a 243.36 square mm collision pad covers 218.86 square mm of the main footprint and 217.72 square mm at reduced detail. |
| J009 | -X upright / X rail | Through tenon | PASS | The 18 by 16 mm through tenon seats against the upright with 2,088 square mm total contact. |
| J010 | -X foot / ground and UCX 3 | Floor support | PASS | At zero height a 243.36 square mm collision pad covers 218.86 square mm of the main footprint and 217.72 square mm at reduced detail. |
| J011 | -Y upright / Y rail | Through tenon | PASS | The 18 by 16 mm through tenon seats against the upright with 2,088 square mm total contact. |
| J012 | -Y foot / ground and UCX 4 | Floor support | PASS | At zero height a 243.36 square mm collision pad covers 218.86 square mm of the main footprint and 217.72 square mm at reduced detail. |
| J013 | Trunk / soil | Root seating | PASS | The trunk starts at 400.10 mm in fill that reaches about 473.5 mm at the center. |
| J014 | Left fork / trunk | Lateral branch | PASS | The branch enters the trunk near 601 mm. |
| J015 | Right fork / trunk | Lateral branch | PASS | The branch enters the trunk near 697 mm. |
| J016 | Blade 01 / Petiole 01 | Support blade | PASS | The petiole enters the base of the blade at both detail levels. |
| J017 | Petiole 01 / trunk and left fork | Branch attachment | PASS | The stem root intersects the supporting wood at both detail levels. |
| J018 | Blade 01 upper / lower surfaces | Maintain blade thickness | PASS | Twice volume over area is 1.599 mm at full detail and 1.444 mm at reduced detail. No nonadjacent crossing was found. |
| J019 | Blade 02 / Petiole 02 | Support blade | PASS | The petiole enters the base of the blade at both detail levels. |
| J020 | Petiole 02 / trunk | Branch attachment | PASS | The stem root intersects the supporting wood at both detail levels. |
| J021 | Blade 02 upper / lower surfaces | Maintain blade thickness | FAIL | Twice volume over area is 1.709 mm at full detail and 1.575 mm at reduced detail. The tip crosses itself as recorded in S1-01. |
| J022 | Blade 03 / Petiole 03 | Support blade | PASS | The petiole enters the base of the blade at both detail levels. |
| J023 | Petiole 03 / left fork | Branch attachment | PASS | The stem root intersects the supporting wood at both detail levels. |
| J024 | Blade 03 upper / lower surfaces | Maintain blade thickness | PASS | Twice volume over area is 1.585 mm at full detail and 1.441 mm at reduced detail. No nonadjacent crossing was found. |
| J025 | Blade 04 / Petiole 04 | Support blade | PASS | The petiole enters the base of the blade at both detail levels. |
| J026 | Petiole 04 / left fork | Branch attachment | PASS | The stem root intersects the supporting wood at both detail levels. |
| J027 | Blade 04 upper / lower surfaces | Maintain blade thickness | PASS | Twice volume over area is 1.511 mm at full detail and 1.405 mm at reduced detail. No nonadjacent crossing was found. |
| J028 | Blade 05 / Petiole 05 | Support blade | PASS | The petiole enters the base of the blade at both detail levels. |
| J029 | Petiole 05 / right fork | Branch attachment | PASS | The stem root intersects the supporting wood at both detail levels. |
| J030 | Blade 05 upper / lower surfaces | Maintain blade thickness | PASS | Twice volume over area is 1.605 mm at full detail and 1.473 mm at reduced detail. No nonadjacent crossing was found. |
| J031 | Blade 06 / Petiole 06 | Support blade | PASS | The petiole enters the base of the blade at both detail levels. |
| J032 | Petiole 06 / right fork | Branch attachment | PASS | The stem root intersects the supporting wood at both detail levels. |
| J033 | Blade 06 upper / lower surfaces | Maintain blade thickness | PASS | Twice volume over area is 1.613 mm at full detail and 1.5 mm at reduced detail. No nonadjacent crossing was found. |
| J034 | Blade 07 / Petiole 07 | Support blade | PASS | The petiole enters the base of the blade at both detail levels. |
| J035 | Petiole 07 / trunk | Branch attachment | PASS | The stem root intersects the supporting wood at both detail levels. |
| J036 | Blade 07 upper / lower surfaces | Maintain blade thickness | PASS | Twice volume over area is 1.664 mm at full detail and 1.486 mm at reduced detail. No nonadjacent crossing was found. |
| J037 | Blade 08 / Petiole 08 | Support blade | PASS | The petiole enters the base of the blade at both detail levels. |
| J038 | Petiole 08 / left fork | Branch attachment | PASS | The stem root intersects the supporting wood at both detail levels. |
| J039 | Blade 08 upper / lower surfaces | Maintain blade thickness | PASS | Twice volume over area is 1.53 mm at full detail and 1.391 mm at reduced detail. No nonadjacent crossing was found. |
| J040 | Blade 09 / Petiole 09 | Support blade | PASS | The petiole enters the base of the blade at both detail levels. |
| J041 | Petiole 09 / trunk | Branch attachment | PASS | The stem root intersects the supporting wood at both detail levels. |
| J042 | Blade 09 upper / lower surfaces | Maintain blade thickness | PASS | Twice volume over area is 1.588 mm at full detail and 1.468 mm at reduced detail. No nonadjacent crossing was found. |
| J043 | Blade 10 / Petiole 10 | Support blade | PASS | The petiole enters the base of the blade at both detail levels. |
| J044 | Petiole 10 / right fork | Branch attachment | PASS | The stem root intersects the supporting wood at both detail levels. |
| J045 | Blade 10 upper / lower surfaces | Maintain blade thickness | PASS | Twice volume over area is 1.463 mm at full detail and 1.357 mm at reduced detail. No nonadjacent crossing was found. |
| J046 | Blade 11 / Petiole 11 | Support blade | PASS | The petiole enters the base of the blade at both detail levels. |
| J047 | Petiole 11 / trunk | Branch attachment | PASS | The stem root intersects the supporting wood at both detail levels. |
| J048 | Blade 11 upper / lower surfaces | Maintain blade thickness | FAIL | Twice volume over area is 1.587 mm at full detail and 1.444 mm at reduced detail. The tip crosses itself as recorded in S1-01. |
| J049 | Blade 12 / Petiole 12 | Support blade | PASS | The petiole enters the base of the blade at both detail levels. |
| J050 | Petiole 12 / left fork | Branch attachment | PASS | The stem root intersects the supporting wood at both detail levels. |
| J051 | Blade 12 upper / lower surfaces | Maintain blade thickness | PASS | Twice volume over area is 1.507 mm at full detail and 1.41 mm at reduced detail. No nonadjacent crossing was found. |
| J052 | Blade 13 / Petiole 13 | Support blade | PASS | The petiole enters the base of the blade at both detail levels. |
| J053 | Petiole 13 / right fork | Branch attachment | PASS | The stem root intersects the supporting wood at both detail levels. |
| J054 | Blade 13 upper / lower surfaces | Maintain blade thickness | PASS | Twice volume over area is 1.475 mm at full detail and 1.377 mm at reduced detail. No nonadjacent crossing was found. |
| J055 | Blade 14 / Petiole 14 | Support blade | PASS | The petiole enters the base of the blade at both detail levels. |
| J056 | Petiole 14 / trunk | Branch attachment | PASS | The stem root intersects the supporting wood at both detail levels. |
| J057 | Blade 14 upper / lower surfaces | Maintain blade thickness | PASS | Twice volume over area is 1.391 mm at full detail and 1.316 mm at reduced detail. No nonadjacent crossing was found. |
| J058 | UCX 01 / UCX 05 | Rail support | PASS | The +X upright overlaps the simplified rail at the join. |
| J059 | UCX 02 / UCX 06 | Rail support | PASS | The +Y upright overlaps the simplified rail at the join. |
| J060 | UCX 03 / UCX 05 | Rail support | PASS | The -X upright overlaps the simplified rail at the join. |
| J061 | UCX 04 / UCX 06 | Rail support | PASS | The -Y upright overlaps the simplified rail at the join. |
| J062 | UCX 05 / UCX 06 | Rail crossing | PASS | The proxies fill the central lap. |
| J063 | UCX 05 / UCX 07 | Vessel support | PASS | The collision vessel rests on about 3,881 square mm of rail at 165 mm. |
| J064 | UCX 06 / UCX 07 | Vessel support | PASS | The collision vessel rests on about 3,881 square mm of rail at 165 mm. |
| J065 | UCX 07 / UCX 08 | Trunk support | PASS | The trunk proxy bears on 2,400 square mm at 500 mm. |
| J066 | UCX 08 / UCX 09 | Crown support | PASS | The stem proxy overlaps the crown volume. |
| J067 | UCX 08 / UCX 10 | Crown support | PASS | The stem proxy overlaps the crown volume. |
| J068 | UCX 09 / UCX 10 | Crown continuity | PASS | The leaf envelopes overlap between 757.51 and 834.43 mm. |

### Findings

- **S1-01 [S1]** — `Leaf blades 02 and 11 near their outer tips, in both detail levels`
  - *Observed*: In zero-based triangle order the main GLB and FBX pairs 2574/2633 and 4302/4361 intersect for 0.191 and 0.057 mm near (-91.6, 215.8, 680.3) and (135.6, -149.5, 937.2) mm in Z-up coordinates. Reduced FBX pairs 2098/2135 and 3196/3233 cross for 2.191 and 1.469 mm near (-85, 210, 685) and (128, -147, 941) mm. These are opposed surfaces of the same blade with no shared vertices.
  - *Impact*: The undersides break through the upper skin. A depth-tested close inspection exposes a small reverse-facing patch, most pronounced at reduced detail.
  - *Fix*: Align the opposing triangulation near both curled tips or adjust their offsets to preserve positive thickness. Recheck nonadjacent triangle intersections and inspect both sides at both detail levels after export.

## Round 3 — REJECT

- **Reviewed At**: `2026-12-26T15:39:12+09:00`
- **Severity**: `S0=0`, `S1=1`, `S2=0`, `S3=0`
- **Blind Identification**: An indoor broadleaf houseplant, likely a fiddle-leaf fig, in a tapered cream pot filled with soil on a four-legged wood plant stand.
- **Summary**: The pot, fill, interlocking frame, four feet and fourteen leaves are legible and supported. Reject for green polygons piercing the backs of the two upper branches in both detail levels and the top of the main stem in LOD1.

### Structural Review

- **fastening**: Two notched bearers seat across one another. Each passes through an enclosed hole in a leg with shoulders on the inside. The pot can be lowered between the posts onto the rails. Soil fills the shell around the embedded trunk. Both woody forks and every leaf stalk have actual intersections with their supports. Three terminal stalk bases are too wide for the wood behind them.
- **load_path**: Fourteen blades feed into individual petioles, six on the main stem and four on each side shoot. The stem runs more than 72 mm below the exposed soil. Fill and vessel rest across the two top faces at Z165. The lap and four through-tenons distribute load to the posts and their flat chamfered ends.
- **stability**: Each foot presents an eight-vertex 218.86 mm2 contact at Z0 in both detail levels. Support hull area is 44686.36 mm2. Volume-weighted centers using uniform density per closed piece, counting embedded parts, are (0.262,1.401,334.252) and (0.181,1.457,332.354). Projected margins are 105.40 and 105.48 mm. These are geometric stability checks.
- **material_grain_direction**: The two bearer faces read along their respective spans and each post has vertical grain. The tenon ends are distinct from the post faces. Bark follows the bends. Pale midribs align with stalks and branch laterally on the two leaf faces. The soil is granular and the cream fluted ceramic has no directional grain.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0 | Fluted ceramic shell with turned lip | PASS |
| 1 | Soil fill | PASS |
| 2 | X bearer | PASS |
| 3 | Y bearer | PASS |
| 4 | +X post | PASS |
| 5 | +Y post | PASS |
| 6 | -X post | PASS |
| 7 | -Y post | PASS |
| 8 | Main woody stem | FAIL F01 |
| 9 | Negative X shoot | FAIL F01 |
| 10 | Positive X shoot | FAIL F01 |
| 11 | Blade 1 with folded profile and vein pattern | PASS |
| 12 | Petiole 1 | PASS |
| 13 | Blade 2 with folded profile and vein pattern | PASS |
| 14 | Petiole 2 | PASS |
| 15 | Blade 3 with folded profile and vein pattern | PASS |
| 16 | Petiole 3 | PASS |
| 17 | Blade 4 with folded profile and vein pattern | PASS |
| 18 | Petiole 4 | PASS |
| 19 | Blade 5 with folded profile and vein pattern | PASS |
| 20 | Petiole 5 | PASS |
| 21 | Blade 6 with folded profile and vein pattern | PASS |
| 22 | Petiole 6 | PASS |
| 23 | Blade 7 with folded profile and vein pattern | PASS |
| 24 | Petiole 7 | PASS |
| 25 | Blade 8 with folded profile and vein pattern | PASS |
| 26 | Petiole 8 | PASS |
| 27 | Blade 9 with folded profile and vein pattern | PASS |
| 28 | Petiole 9 | PASS |
| 29 | Blade 10 with folded profile and vein pattern | PASS |
| 30 | Petiole 10 | PASS |
| 31 | Blade 11 with folded profile and vein pattern | PASS |
| 32 | Petiole 11 | PASS |
| 33 | Blade 12 with folded profile and vein pattern | PASS |
| 34 | Petiole 12 | FAIL F01 |
| 35 | Blade 13 with folded profile and vein pattern | PASS |
| 36 | Petiole 13 | FAIL F01 |
| 37 | Blade 14 with folded profile and vein pattern | PASS |
| 38 | Petiole 14 | FAIL F01 |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 4 to ground | +X foot supports the frame | PASS | Eight coplanar corners at Z0 spanning 15.60 by 15.60 with clips at the corners. Corresponding collision foot reaches the same plane. |
| J02 | 2 to 4 | Through-tenon at +X | PASS | The 18 by 16 opening at Z142 to 158 has opposed contact including shoulders of 2088 mm2 in each mesh. The rail end extends 1.5 mm beyond the post. |
| J03 | 5 to ground | +Y foot supports the frame | PASS | Eight coplanar corners at Z0 spanning 15.60 by 15.60 with clips at the corners. Corresponding collision foot reaches the same plane. |
| J04 | 3 to 5 | Through-tenon at +Y | PASS | The 18 by 16 opening at Z142 to 158 has opposed contact including shoulders of 2088 mm2 in each mesh. The rail end extends 1.5 mm beyond the post. |
| J05 | 6 to ground | -X foot supports the frame | PASS | Eight coplanar corners at Z0 spanning 15.60 by 15.60 with clips at the corners. Corresponding collision foot reaches the same plane. |
| J06 | 2 to 6 | Through-tenon at -X | PASS | The 18 by 16 opening at Z142 to 158 has opposed contact including shoulders of 2088 mm2 in each mesh. The rail end extends 1.5 mm beyond the post. |
| J07 | 7 to ground | -Y foot supports the frame | PASS | Eight coplanar corners at Z0 spanning 15.60 by 15.60 with clips at the corners. Corresponding collision foot reaches the same plane. |
| J08 | 3 to 7 | Through-tenon at -Y | PASS | The 18 by 16 opening at Z142 to 158 has opposed contact including shoulders of 2088 mm2 in each mesh. The rail end extends 1.5 mm beyond the post. |
| J09 | 2 to 3 | Cross-lap | PASS | Opposed seating area 1404 mm2 around the 18 by 18 center at Z150. Both undersides and the exposed top with the pot hidden show continuous bearers. |
| J10 | 0 to 2 | Rest on X bearer | PASS | Flat opposing surfaces at Z165 overlap by 3800.04 mm2 full and 3794.67 mm2 reduced. |
| J11 | 0 to 3 | Rest on Y bearer | PASS | Flat opposing surfaces at Z165 overlap by 3476.04 mm2 full and 3470.67 mm2 reduced. |
| J12 | 0 to posts 4,5,6,7 | Clearance above bearers | PASS | No shell/post crossings. At Z295 radial probes near all four axes retain about 3.78 mm full and 3.79 mm reduced between pot and wood. |
| J13 | 0 to 1 | Contain soil | PASS | The shell floor spans Z165 to 179, the fill starts at Z178. Wall meets fill at Z463.83 to 466.46 full and 463.81 to 466.43 reduced. At Z453 the 32 radial probes find at least 5.08 and 6.44 mm to the exterior beyond the soil. The 8.1 mm top annulus at Z500 surrounds a recessed surface peaking at Z474.756. |
| J14 | 1 to 8 | Root in fill | PASS | Trunk starts at Z400.10 and 400.43 then breaks the soil surface at Z473.14 to 474.55 and 473.21 to 474.56. |
| J15 | 8 to 9 | Woody fork toward negative X | PASS | Continuous entry at Z604.89 to 627.84 and 604.64 to 627.01. |
| J16 | 8 to 10 | Woody fork toward positive X | PASS | Continuous entry at Z699.59 to 724.30 and 699.92 to 723.52. |
| J17 | 9 to 12 | Overlap below the surface of the central fork | PASS | The 16 full and 14 reduced crossing points all lie inside 8 by directional section. No independent exposed contact. |
| J18 | 8 to 12 | Anchor a petiole to the woody axis | PASS | Root center inside wood in both exports. Full Z609.16 to 620.44, stalk chord 59.59, 0 of 5 base corners outside wood. LOD1 Z609.28 to 620.58, stalk chord 59.59, 0 of 4 base corners outside wood. |
| J19 | 12 to 11 | Taper into the midrib | PASS | Full Z626.16 to 632.43, blade section 2.60 at tip center. LOD1 Z625.98 to 632.10, blade section 2.57 at tip center. Tip center inside in both. Raised green ridge stays on the vein in top and underside checks. |
| J20 | 8 to 14 | Anchor a petiole to the woody axis | PASS | Root center inside wood in both exports. Full Z655.54 to 666.49, stalk chord 61.29, 0 of 5 base corners outside wood. LOD1 Z654.88 to 664.63, stalk chord 61.29, 0 of 4 base corners outside wood. |
| J21 | 14 to 13 | Taper into the midrib | PASS | Full Z678.00 to 685.51, blade section 2.58 at tip center. LOD1 Z677.86 to 685.73, blade section 2.57 at tip center. Tip center inside in both. Raised green ridge stays on the vein in top and underside checks. |
| J22 | 9 to 16 | Anchor a petiole to the woody axis | PASS | Root center inside wood in both exports. Full Z662.98 to 675.31, stalk chord 57.25, 0 of 5 base corners outside wood. LOD1 Z662.51 to 673.18, stalk chord 57.25, 0 of 4 base corners outside wood. |
| J23 | 16 to 15 | Taper into the midrib | PASS | Full Z680.96 to 686.44, blade section 2.61 at tip center. LOD1 Z680.83 to 686.26, blade section 2.59 at tip center. Tip center inside in both. Raised green ridge stays on the vein in top and underside checks. |
| J24 | 9 to 18 | Anchor a petiole to the woody axis | PASS | Root center inside wood in both exports. Full Z699.56 to 712.58, stalk chord 49.19, 0 of 5 base corners outside wood. LOD1 Z699.79 to 712.74, stalk chord 49.19, 0 of 4 base corners outside wood. |
| J25 | 18 to 17 | Taper into the midrib | PASS | Full Z717.64 to 723.79, blade section 2.60 at tip center. LOD1 Z717.48 to 723.90, blade section 2.59 at tip center. Tip center inside in both. Raised green ridge stays on the vein in top and underside checks. |
| J26 | 10 to 20 | Anchor a petiole to the woody axis | PASS | Root center inside wood in both exports. Full Z749.43 to 758.50, stalk chord 56.03, 0 of 5 base corners outside wood. LOD1 Z748.87 to 756.30, stalk chord 56.03, 0 of 4 base corners outside wood. |
| J27 | 20 to 19 | Taper into the midrib | PASS | Full Z767.27 to 772.91, blade section 2.61 at tip center. LOD1 Z767.12 to 772.77, blade section 2.59 at tip center. Tip center inside in both. Raised green ridge stays on the vein in top and underside checks. |
| J28 | 10 to 22 | Anchor a petiole to the woody axis | PASS | Root center inside wood in both exports. Full Z778.81 to 791.73, stalk chord 54.52, 0 of 5 base corners outside wood. LOD1 Z778.68 to 789.09, stalk chord 54.52, 0 of 4 base corners outside wood. |
| J29 | 22 to 21 | Taper into the midrib | PASS | Full Z798.70 to 805.57, blade section 2.57 at tip center. LOD1 Z798.54 to 805.64, blade section 2.56 at tip center. Tip center inside in both. Raised green ridge stays on the vein in top and underside checks. |
| J30 | 8 to 24 | Anchor a petiole to the woody axis | PASS | Root center inside wood in both exports. Full Z754.11 to 767.54, stalk chord 65.41, 0 of 5 base corners outside wood. LOD1 Z752.88 to 766.35, stalk chord 65.41, 0 of 4 base corners outside wood. |
| J31 | 24 to 23 | Taper into the midrib | PASS | Full Z780.61 to 790.87, blade section 2.61 at tip center. LOD1 Z780.50 to 790.38, blade section 2.58 at tip center. Tip center inside in both. Raised green ridge stays on the vein in top and underside checks. |
| J32 | 9 to 26 | Anchor a petiole to the woody axis | PASS | Root center inside wood in both exports. Full Z744.36 to 758.10, stalk chord 54.92, 0 of 5 base corners outside wood. LOD1 Z743.81 to 757.78, stalk chord 54.92, 0 of 4 base corners outside wood. |
| J33 | 26 to 25 | Taper into the midrib | PASS | Full Z764.50 to 772.58, blade section 2.61 at tip center. LOD1 Z764.33 to 772.36, blade section 2.59 at tip center. Tip center inside in both. Raised green ridge stays on the vein in top and underside checks. |
| J34 | 8 to 28 | Anchor a petiole to the woody axis | PASS | Root center inside wood in both exports. Full Z801.76 to 816.12, stalk chord 56.45, 0 of 5 base corners outside wood. LOD1 Z801.69 to 815.35, stalk chord 56.45, 0 of 4 base corners outside wood. |
| J35 | 28 to 27 | Taper into the midrib | PASS | Full Z827.30 to 837.00, blade section 2.58 at tip center. LOD1 Z827.49 to 837.19, blade section 2.57 at tip center. Tip center inside in both. Raised green ridge stays on the vein in top and underside checks. |
| J36 | 10 to 30 | Anchor a petiole to the woody axis | PASS | Root center inside wood in both exports. Full Z814.33 to 828.16, stalk chord 47.91, 0 of 5 base corners outside wood. LOD1 Z815.19 to 827.36, stalk chord 47.91, 0 of 4 base corners outside wood. |
| J37 | 30 to 29 | Taper into the midrib | PASS | Full Z832.24 to 839.06, blade section 2.59 at tip center. LOD1 Z832.16 to 839.61, blade section 2.57 at tip center. Tip center inside in both. Raised green ridge stays on the vein in top and underside checks. |
| J38 | 8 to 32 | Anchor a petiole to the woody axis | PASS | Root center inside wood in both exports. Full Z898.40 to 910.16, stalk chord 55.08, 0 of 5 base corners outside wood. LOD1 Z899.02 to 908.04, stalk chord 55.08, 0 of 4 base corners outside wood. |
| J39 | 32 to 31 | Taper into the midrib | PASS | Full Z927.35 to 936.79, blade section 2.63 at tip center. LOD1 Z927.69 to 936.89, blade section 2.60 at tip center. Tip center inside in both. Raised green ridge stays on the vein in top and underside checks. |
| J40 | 9 to 34 | Anchor a petiole to the woody axis | FAIL F01 | Root center inside wood in both exports. Full Z831.71 to 850.17, stalk chord 50.28, 4 of 5 base corners outside wood. LOD1 Z831.40 to 846.67, stalk chord 50.28, 4 of 4 base corners outside wood. Opposite-side breakthrough in both detail levels. |
| J41 | 34 to 33 | Taper into the midrib | PASS | Full Z865.70 to 876.66, blade section 2.56 at tip center. LOD1 Z865.84 to 877.16, blade section 2.55 at tip center. Tip center inside in both. Raised green ridge stays on the vein in top and underside checks. |
| J42 | 10 to 36 | Anchor a petiole to the woody axis | FAIL F01 | Root center inside wood in both exports. Full Z892.09 to 911.22, stalk chord 49.79, 5 of 5 base corners outside wood. LOD1 Z891.93 to 909.31, stalk chord 49.79, 4 of 4 base corners outside wood. Opposite-side breakthrough in both detail levels. |
| J43 | 36 to 35 | Taper into the midrib | PASS | Full Z925.66 to 937.08, blade section 2.57 at tip center. LOD1 Z925.66 to 936.84, blade section 2.55 at tip center. Tip center inside in both. Raised green ridge stays on the vein in top and underside checks. |
| J44 | 8 to 38 | Anchor a petiole to the woody axis | FAIL F01 | Root center inside wood in both exports. Full Z947.61 to 965.17, stalk chord 42.93, 0 of 5 base corners outside wood. LOD1 Z945.70 to 963.88, stalk chord 42.93, 4 of 4 base corners outside wood. Opposite-side breakthrough in LOD1. |
| J45 | 38 to 37 | Taper into the midrib | PASS | Full Z976.08 to 984.97, blade section 2.54 at tip center. LOD1 Z976.08 to 985.86, blade section 2.53 at tip center. Tip center inside in both. Raised green ridge stays on the vein in top and underside checks. |

### Findings

- **F01 [S1]** — `Terminal petioles 34 and 36 through branches 9 and 10 in GLB and both FBXs. Petiole 38 through trunk 8 in LOD1.`
  - *Observed*: The green base corners emerge on the far side of narrow woody shoots as disconnected triangular patches. Full-detail rear projections measure 0.90 x 3.05 and 0.65 x 1.85 mm. LOD1 reaches 1.60 x 5.30, 1.70 x 3.40 and 1.95 x 4.90 mm. At LOD1 triangle 3430 a green sample (107,132,72) lies 0.602 mm in front of the brown branch face 1901 (120,94,70). The separate petiole faces disappear when those components alone are hidden.
  - *Impact*: Close oblique and rear views show isolated green chips across otherwise continuous bark, separated from the actual leaf junction. The chips enlarge and a third appears on the reduced mesh.
  - *Fix*: Narrow and offset the buried start rings toward their outgoing sides. Seat their corners inside the local wood cross-section on both meshes, including the coarser four-corner bases. Preserve the continuous front emergence. Recheck the five listed rear rays, the silhouette from the sides and the two-sided blade joins.

## Round 4 — PASS

- **Reviewed At**: `2026-12-26T07:07:55.428432+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A broad-leaved houseplant with branching stems and fiddle-shaped green leaves in a tapered cream pot on a four-legged wooden stand.
- **Summary**: The fourteen closed blades, tapering laterals and raised pot remain distinct in all three reloads. The display meshes have 4930 triangles in FBX and GLB and 3574 in LOD1. All 39 FBX components are closed with positive volume. Spatial welding alone merges six fitted wood parts and reports 210 candidate contacts within the stand. The original corner indices and plane intersections resolve them to the lap and mortises. Both UV sets have zero collapsed or area-overlapping triangles in every export, including both quad diagonals tested in FBX. Normals agree with face orientation. The separate and embedded texture channels agree. Crown collision bridges spaces between leaves, as expected for two convex envelopes.

### Structural Review

- **fastening**: The upper X rail seats in the notched Y rail. Four through tenons project 1.5 mm beyond the posts. The pot rests on the rails with a 3.53 mm minimum clearance to each raised post. The soil enters the inner wall and bed slightly but stays inside the ceramic exterior. Each petiole joins a woody node and runs into a blade along its midrib. Only the low front petiole shares both surfaces of a branch fork. No leaf crosses another blade.
- **load_path**: The trunk extends about 73 mm into the soil. The ceramic base is 14 mm thick and the side wall spans 14.2 mm at Z320. The two 18 mm wide rails provide a combined 7276 mm2 of bearing at Z165, with about 7265 mm2 retained at LOD1. A fitted half-lap shares load between the two pairs of legs.
- **stability**: Four equal 218.86 mm2 soles at Z0 enclose the uniform-volume centroid by over 105 mm in both display levels. Each proxy touches the floor over 243.36 mm2. The four contact patches overlap the displayed feet by 218.86 mm2 each at full resolution and 217.72 mm2 each after reduction. The collision crown covers open air between shoots and should be treated as a coarse envelope.
- **material_grain_direction**: Vertical post grain changes to horizontal grain on the two rails. Branch streaks follow the rising axes. Pale vein networks continue from the green petioles. Sheet-like leaves have real edges and lighter tips at the top of the canopy. The light ceramic lip is rounded above darker, rougher soil. The six 2048 square maps give dielectric responses throughout.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Ceramic wall, base and rolled rim | PASS |
| P002 | Mounded soil | PASS |
| P003 | X rail and through tenons | PASS |
| P004 | Y rail and through tenons | PASS |
| P005 | East post | PASS |
| P006 | North post | PASS |
| P007 | West post | PASS |
| P008 | South post | PASS |
| P009 | Rooted leader | PASS |
| P010 | Left lateral | PASS |
| P011 | Right lateral | PASS |
| P012 | Petiole 1 | PASS |
| P013 | Blade 1 | PASS |
| P014 | Petiole 2 | PASS |
| P015 | Blade 2 | PASS |
| P016 | Petiole 3 | PASS |
| P017 | Blade 3 | PASS |
| P018 | Petiole 4 | PASS |
| P019 | Blade 4 | PASS |
| P020 | Petiole 5 | PASS |
| P021 | Blade 5 | PASS |
| P022 | Petiole 6 | PASS |
| P023 | Blade 6 | PASS |
| P024 | Petiole 7 | PASS |
| P025 | Blade 7 | PASS |
| P026 | Petiole 8 | PASS |
| P027 | Blade 8 | PASS |
| P028 | Petiole 9 | PASS |
| P029 | Blade 9 | PASS |
| P030 | Petiole 10 | PASS |
| P031 | Blade 10 | PASS |
| P032 | Petiole 11 | PASS |
| P033 | Blade 11 | PASS |
| P034 | Petiole 12 | PASS |
| P035 | Blade 12 | PASS |
| P036 | Petiole 13 | PASS |
| P037 | Blade 13 | PASS |
| P038 | Petiole 14 | PASS |
| P039 | Blade 14 | PASS |
| P040 | Collision post east | PASS |
| P041 | Collision post north | PASS |
| P042 | Collision post west | PASS |
| P043 | Collision post south | PASS |
| P044 | Collision X rail | PASS |
| P045 | Collision Y rail | PASS |
| P046 | Collision Pot | PASS |
| P047 | Collision Stem | PASS |
| P048 | Collision Lower crown | PASS |
| P049 | Collision Upper crown | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | X rail / east post | Through tenon | PASS | The through opening fits the rail over 2088 mm2 of opposed faces in each display level. The post stays 3.53 mm clear of the pot. |
| J002 | east post / floor | Bear weight | PASS | A beveled foot ends on 218.86 mm2 of flat wood at zero elevation. |
| J003 | Y rail / north post | Through tenon | PASS | The through opening fits the rail over 2088 mm2 of opposed faces in each display level. The post stays 3.53 mm clear of the pot. |
| J004 | north post / floor | Bear weight | PASS | A beveled foot ends on 218.86 mm2 of flat wood at zero elevation. |
| J005 | X rail / west post | Through tenon | PASS | The through opening fits the rail over 2088 mm2 of opposed faces in each display level. The post stays 3.53 mm clear of the pot. |
| J006 | west post / floor | Bear weight | PASS | A beveled foot ends on 218.86 mm2 of flat wood at zero elevation. |
| J007 | Y rail / south post | Through tenon | PASS | The through opening fits the rail over 2088 mm2 of opposed faces in each display level. The post stays 3.53 mm clear of the pot. |
| J008 | south post / floor | Bear weight | PASS | A beveled foot ends on 218.86 mm2 of flat wood at zero elevation. |
| J009 | X rail / Y rail | Half-lap | PASS | The seat at Z150 measures 18 by 18 mm. Including the four shoulders the meeting area is 1404 mm2 with no through-cut. |
| J010 | Pot / X rail | Carry the ceramic foot | PASS | Opposed bearing surfaces coincide at Z165 over 3800.04 mm2 and 3794.67 mm2 in LOD1. |
| J011 | Pot / Y rail | Carry the ceramic foot | PASS | Opposed bearing surfaces coincide at Z165 over 3476.04 mm2 and 3470.67 mm2 in LOD1. |
| J012 | Soil / pot cavity | Contain the planting medium | PASS | The bed starts at Z178 inside the closed 14 mm base. The top meets the inner wall between Z463.8 and Z466.6, over 33 mm below the crown of the lip. |
| J013 | Leader / soil | Root embedment | PASS | The leader starts just above Z400 and exits the mound at Z473.1 to 474.6. It never pierces the pot. |
| J014 | Left lateral / leader | Lower fork | PASS | The fork has an intersection contour from Z604.9 to 627.8, retained from Z604.6 to 627.0 at LOD1. |
| J015 | Right lateral / leader | Upper fork | PASS | The junction extends from Z699.6 to 724.3, retained from Z699.9 to 723.5 at LOD1. |
| J016 | Petiole 1 / leader | Node attachment | PASS | The root contour begins near Z609 mm. The same stem contact survives LOD1. |
| J017 | Petiole 1 / blade 1 | Support the midrib | PASS | Contact starts near Z626 mm along the base of the blade. The reduced closed blade remains attached without crossing other foliage. |
| J018 | Petiole 2 / leader | Node attachment | PASS | The root contour begins near Z656 mm. The same stem contact survives LOD1. |
| J019 | Petiole 2 / blade 2 | Support the midrib | PASS | Contact starts near Z678 mm along the base of the blade. The reduced closed blade remains attached without crossing other foliage. |
| J020 | Petiole 3 / left lateral | Node attachment | PASS | The root contour begins near Z663 mm. The same stem contact survives LOD1. |
| J021 | Petiole 3 / blade 3 | Support the midrib | PASS | Contact starts near Z681 mm along the base of the blade. The reduced closed blade remains attached without crossing other foliage. |
| J022 | Petiole 4 / left lateral | Node attachment | PASS | The root contour begins near Z700 mm. The same stem contact survives LOD1. |
| J023 | Petiole 4 / blade 4 | Support the midrib | PASS | Contact starts near Z718 mm along the base of the blade. The reduced closed blade remains attached without crossing other foliage. |
| J024 | Petiole 5 / right lateral | Node attachment | PASS | The root contour begins near Z749 mm. The same stem contact survives LOD1. |
| J025 | Petiole 5 / blade 5 | Support the midrib | PASS | Contact starts near Z767 mm along the base of the blade. The reduced closed blade remains attached without crossing other foliage. |
| J026 | Petiole 6 / right lateral | Node attachment | PASS | The root contour begins near Z779 mm. The same stem contact survives LOD1. |
| J027 | Petiole 6 / blade 6 | Support the midrib | PASS | Contact starts near Z799 mm along the base of the blade. The reduced closed blade remains attached without crossing other foliage. |
| J028 | Petiole 7 / leader | Node attachment | PASS | The root contour begins near Z754 mm. The same stem contact survives LOD1. |
| J029 | Petiole 7 / blade 7 | Support the midrib | PASS | Contact starts near Z781 mm along the base of the blade. The reduced closed blade remains attached without crossing other foliage. |
| J030 | Petiole 8 / left lateral | Node attachment | PASS | The root contour begins near Z744 mm. The same stem contact survives LOD1. |
| J031 | Petiole 8 / blade 8 | Support the midrib | PASS | Contact starts near Z764 mm along the base of the blade. The reduced closed blade remains attached without crossing other foliage. |
| J032 | Petiole 9 / leader | Node attachment | PASS | The root contour begins near Z802 mm. The same stem contact survives LOD1. |
| J033 | Petiole 9 / blade 9 | Support the midrib | PASS | Contact starts near Z827 mm along the base of the blade. The reduced closed blade remains attached without crossing other foliage. |
| J034 | Petiole 10 / right lateral | Node attachment | PASS | The root contour begins near Z814 mm. The same stem contact survives LOD1. |
| J035 | Petiole 10 / blade 10 | Support the midrib | PASS | Contact starts near Z832 mm along the base of the blade. The reduced closed blade remains attached without crossing other foliage. |
| J036 | Petiole 11 / leader | Node attachment | PASS | The root contour begins near Z898 mm. The same stem contact survives LOD1. |
| J037 | Petiole 11 / blade 11 | Support the midrib | PASS | Contact starts near Z927 mm along the base of the blade. The reduced closed blade remains attached without crossing other foliage. |
| J038 | Petiole 12 / left lateral | Node attachment | PASS | The root contour begins near Z835 mm. The same stem contact survives LOD1. |
| J039 | Petiole 12 / blade 12 | Support the midrib | PASS | Contact starts near Z866 mm along the base of the blade. The reduced closed blade remains attached without crossing other foliage. |
| J040 | Petiole 13 / right lateral | Node attachment | PASS | The root contour begins near Z896 mm. The same stem contact survives LOD1. |
| J041 | Petiole 13 / blade 13 | Support the midrib | PASS | Contact starts near Z926 mm along the base of the blade. The reduced closed blade remains attached without crossing other foliage. |
| J042 | Petiole 14 / leader | Node attachment | PASS | The root contour begins near Z950 mm. The same stem contact survives LOD1. |
| J043 | Petiole 14 / blade 14 | Support the midrib | PASS | Contact starts near Z976 mm along the base of the blade. The reduced closed blade remains attached without crossing other foliage. |
| J044 | Petiole 1 / left lateral | Shared fork | PASS | The low root also enters the branch at Z603 to 614. Both contacts stay local to this one crotch. |
| J045 | Collision post east / floor | Locate the sole | PASS | The 15.6 mm square foot reaches Z0 and includes the full display footprint to measurement tolerance. |
| J046 | Collision post east / X proxy rail | Connect across the mortise | PASS | The simplified solids overlap over 486 mm2 at Z150. |
| J047 | Collision post north / floor | Locate the sole | PASS | The 15.6 mm square foot reaches Z0 and includes the full display footprint to measurement tolerance. |
| J048 | Collision post north / Y proxy rail | Connect across the mortise | PASS | The simplified solids overlap over 486 mm2 at Z150. |
| J049 | Collision post west / floor | Locate the sole | PASS | The 15.6 mm square foot reaches Z0 and includes the full display footprint to measurement tolerance. |
| J050 | Collision post west / X proxy rail | Connect across the mortise | PASS | The simplified solids overlap over 486 mm2 at Z150. |
| J051 | Collision post south / floor | Locate the sole | PASS | The 15.6 mm square foot reaches Z0 and includes the full display footprint to measurement tolerance. |
| J052 | Collision post south / Y proxy rail | Connect across the mortise | PASS | The simplified solids overlap over 486 mm2 at Z150. |
| J053 | X / Y proxy rails | Join the cross | PASS | A 324 mm2 intersection replaces the lap at Z150. |
| J054 | Pot proxy / X proxy rail | Seat the pot | PASS | The proxy base meets this rail over 3880.59 mm2 at Z165. |
| J055 | Pot proxy / Y proxy rail | Seat the pot | PASS | The proxy base meets this rail over 3880.59 mm2 at Z165. |
| J056 | Stem / pot proxies | Close the lip opening | PASS | The 60 by 40 mm stem box meets the capped pot at Z500. |
| J057 | Lower crown / stem proxies | Connect foliage | PASS | The lower hull encompasses the 2400 mm2 stem section at Z700. |
| J058 | Upper crown / stem proxies | Tie in the upper foliage | PASS | The upper hull meets the stem from Z808.2 to 810 and overlaps by about 83 mm2 at Z809. |
| J059 | Upper / lower crown proxies | Cover the continuous canopy | PASS | The two convex hulls overlap over 852.5 mm2 at Z788. The gaps between individual leaves are simplified. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

葉の表裏28面を個別に展開して葉脈と縁を作り直し、鉢の縦溝16本、土の粒、枝の付け根、木目と脚のほぞ穴を追加。葉先2か所を中央の葉脈に収束させ、両LODの自己交差を解消。末端3本の葉柄の根元を半径2.1 mmに絞り、裏側5方向から木部を突き抜けないことを確認。
