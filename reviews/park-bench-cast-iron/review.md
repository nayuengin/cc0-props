# Independent Adversarial 3D Review — `park-bench-cast-iron`

- **Final Verdict**: **PASS** (Round 3)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=2`
- **Blind Identification**: Recorded before opening meta.json: a park or garden bench with two scrolled dark iron end frames, timber slats for the seat and back, armrests, bolt-down feet and a tie rod under the seat. Identified immediately, no ambiguity.
- **Summary**: REJECT: structure, bolting, bracing, grounding and exports all pass, but the cast-iron scrollwork shows polygon corners and blunt cut ends at seated distance, which is an S2 defect. Redistribute triangles along the curves and finish the volute ends, then re-shoot Macro 3 and Macro 4.

### Structural Review

- **fastening**: PASS - Each of the nine slats is bolted at both ends and at the centre, 27 bolts in total. The rod, strut and straps are all connected.
- **load_path**: PASS - Slats bear on ledges and flanges cast into the end frames, which stand on four pads. The straps, strut and tie rod brace the middle of the span.
- **stability**: PASS - Centre of mass is 0.470 m high and well inside the footprint, with a 0.268 m stability margin.
- **material_grain_direction**: PASS - Grain follows the length of every slat.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | end_casting_left | FAIL |
| P02 | end_casting_right | FAIL |
| P03 | seat_slat_1 to seat_slat_5 | PASS |
| P04 | back_slat_1 to back_slat_4 | PASS |
| P05 | seat_carriage_bolts | PASS |
| P06 | back_carriage_bolts | PASS |
| P07 | seat_strap | PASS |
| P08 | back_strap | PASS |
| P09 | tie_rod | PASS |
| P10 | centre_strut | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | foot pads <-> floor | grounding | PASS | Pads sit at z 0.000 m. Anchor holes show a crisp rim and dark interior in Macro 2, but their full depth is not visible from that angle. |
| J02 | legs <-> foot pads | one-piece casting | PASS | The leg runs into the pad with no gap in Macro 2. There is no casting fillet, see F02. |
| J03 | seat slats <-> end casting ledges | bolted bearing | PASS | Slats end at x +/-0.693 m and the ledges start at +/-0.630 m, giving 63 mm of bearing. The section shows bolts passing through and out below. |
| J04 | back slats <-> end casting flanges | bolted bearing | PASS | The Back view shows wide flanges behind the slat ends, with one bolt per slat. |
| J05 | seat and back slats <-> seat_strap / back_strap | bolted centre support | PASS | Every slat has a centre bolt into the strap behind or below it. |
| J06 | seat_strap <-> back_strap | lap joint | PASS | The straps overlap by about 8 mm in Y and 14 mm in Z at the seat-to-back bend. |
| J07 | centre_strut <-> seat_strap | compression support | PASS | The strut top at z 0.4185 m runs into the strap, confirmed in the tie-rod section. |
| J08 | centre_strut <-> tie_rod | collar | PASS | Macro 1 shows a collar around the rod at the foot of the strut. |
| J09 | tie_rod <-> end castings | boss | PASS | The rod reaches x +/-0.7285 m and ends inside a boss on the lower scroll at each side. |
| J10 | arms and scrolls <-> posts, seat rails and rear legs | one-piece casting, both ends traced | PASS | The arm joins the front and back posts, the arm scroll touches the seat rail, and the lower scroll joins the rear leg. The free volute ends are ornamental; their finish is covered in F01. |

### Findings

- **F01 [S2]** — `end_casting_left and end_casting_right: arm, arm scroll and front volute (04 Macro 3 and Macro 4)`
  - *Observed*: At seated viewing distance the scrollwork breaks into straight runs. In Macro 4 the curved bar beside the back post turns by roughly 15 to 20 degrees at single joints and has a hard corner before its level run. In Macro 3 the front volute is a short polygon chain, and both it and the arm scroll end in a flat, blunt cut.
  - *Impact*: The scrolled castings define this prop and sit right beside a seated user. The visible corners and cut ends make them look like bent tube segments instead of a poured casting.
  - *Fix*: Space the rings by curvature so that no joint turns more than about 8 to 10 degrees, with the closest spacing in the tight curls. The prop is at 7926 of 8000 triangles, so take them from straight leg and post sections and from the 27 bolts, which use 1566. Finish each free volute end with a taper or a rounded button.
- **F02 [S3]** — `Leg to foot pad transition (04 Macro 2)`
  - *Observed*: The leg meets the pad without a visible casting fillet.
  - *Impact*: It looks slightly less like a single casting at close range. The joint itself is closed.
  - *Fix*: Add a small one-segment fillet if triangles allow.
- **F03 [S3]** — `Back slats (04 Macro 3)`
  - *Observed*: The grain breaks into ragged, stair-stepped dashes at close range.
  - *Impact*: The slats still read clearly as wood, but the pattern looks procedural up close.
  - *Fix*: Smooth the grain noise along the length of the slat so that the lines stay continuous.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-26T05:57:04.558993+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A full-size park bench. Warm horizontal wood slats are bolted to dark scrollwork metal arms and legs, with a lower stretcher and four square mounting feet.
- **Summary**: The timber and iron bench is readily identifiable. The GLB and main FBX have 7,994 triangles each and the reduced FBX has 5,170. All three have 91 closed shells, the same 204 contacting pairs and two UV sets without collapsed or overlapping triangles. Material separation, board spacing and through fasteners survive reimport. Reject the supplied collision mesh because both front arm posts are missed completely through an open span and the upper legs diverge from the visible castings.

### Structural Review

- **fastening**: Each of the nine slats has three distinct domed heads and three 12 mm square shanks at x = -655, 0 and 655 mm. Section cuts through all 27 fasteners show head engagement, wood penetration and passage through a supporting strap. Short square tails project through the straps. The slat ends terminate inside the cast side rails. Each end of the lower tie passes through a boss and into an outer cap.
- **load_path**: The five seat and four back boards bear on two pairs of end straps and a central pair. The curved rails convey reactions to the front posts and raked rear legs. The middle seat strap is linked to the transverse tie by a short central stay. The tie loads the lower scrolls at both ends. Arm loads return to the front upstands, rear rails and upper scrolls.
- **stability**: The 1,520 by 620 mm base has four 120 by 105 by 14 mm mounting shoes at zero elevation. All eight anchor bores are open. The uniform-volume centroid projects about 45 mm behind the origin with about 265 mm to the rear tipping edge. All four collision feet share the floor plane and footprint limits. The side proxies depart from the castings above the floor.
- **material_grain_direction**: The nine rounded boards show warm grain lengthwise along the unsupported spans. Their sampled metallic channel is zero, against about 224 of 255 for the dark casting and 255 for the brighter head hardware. Cast surfaces are rougher than the heads. Highlights follow the curved profiles. Six 2048-square source maps and embedded textures were examined.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Left front leg and continuous seat and back casting | PASS |
| P002 | Left rear leg | PASS |
| P003 | Left armrest with curled nose | PASS |
| P004 | Left front arm support | PASS |
| P005 | Left upper scroll | PASS |
| P006 | Left lower scroll | PASS |
| P007 | Left seat strap | PASS |
| P008 | Left back strap | PASS |
| P009 | Left front mounting shoe | PASS |
| P010 | Left rear mounting shoe | PASS |
| P011 | Left tie boss | PASS |
| P012 | Right front leg and continuous seat and back casting | PASS |
| P013 | Right rear leg | PASS |
| P014 | Right armrest with curled nose | PASS |
| P015 | Right front arm support | PASS |
| P016 | Right upper scroll | PASS |
| P017 | Right lower scroll | PASS |
| P018 | Right seat strap | PASS |
| P019 | Right back strap | PASS |
| P020 | Right front mounting shoe | PASS |
| P021 | Right rear mounting shoe | PASS |
| P022 | Right tie boss | PASS |
| P023 | Seat board 1 | PASS |
| P024 | Seat board 2 | PASS |
| P025 | Seat board 3 | PASS |
| P026 | Seat board 4 | PASS |
| P027 | Seat board 5 | PASS |
| P028 | Seat board 1 left head | PASS |
| P029 | Seat board 1 left shank | PASS |
| P030 | Seat board 1 middle head | PASS |
| P031 | Seat board 1 middle shank | PASS |
| P032 | Seat board 1 right head | PASS |
| P033 | Seat board 1 right shank | PASS |
| P034 | Seat board 2 left head | PASS |
| P035 | Seat board 2 left shank | PASS |
| P036 | Seat board 2 middle head | PASS |
| P037 | Seat board 2 middle shank | PASS |
| P038 | Seat board 2 right head | PASS |
| P039 | Seat board 2 right shank | PASS |
| P040 | Seat board 3 left head | PASS |
| P041 | Seat board 3 left shank | PASS |
| P042 | Seat board 3 middle head | PASS |
| P043 | Seat board 3 middle shank | PASS |
| P044 | Seat board 3 right head | PASS |
| P045 | Seat board 3 right shank | PASS |
| P046 | Seat board 4 left head | PASS |
| P047 | Seat board 4 left shank | PASS |
| P048 | Seat board 4 middle head | PASS |
| P049 | Seat board 4 middle shank | PASS |
| P050 | Seat board 4 right head | PASS |
| P051 | Seat board 4 right shank | PASS |
| P052 | Seat board 5 left head | PASS |
| P053 | Seat board 5 left shank | PASS |
| P054 | Seat board 5 middle head | PASS |
| P055 | Seat board 5 middle shank | PASS |
| P056 | Seat board 5 right head | PASS |
| P057 | Seat board 5 right shank | PASS |
| P058 | Back board 1 | PASS |
| P059 | Back board 2 | PASS |
| P060 | Back board 3 | PASS |
| P061 | Back board 4 | PASS |
| P062 | Back board 1 left head | PASS |
| P063 | Back board 1 left shank | PASS |
| P064 | Back board 1 middle head | PASS |
| P065 | Back board 1 middle shank | PASS |
| P066 | Back board 1 right head | PASS |
| P067 | Back board 1 right shank | PASS |
| P068 | Back board 2 left head | PASS |
| P069 | Back board 2 left shank | PASS |
| P070 | Back board 2 middle head | PASS |
| P071 | Back board 2 middle shank | PASS |
| P072 | Back board 2 right head | PASS |
| P073 | Back board 2 right shank | PASS |
| P074 | Back board 3 left head | PASS |
| P075 | Back board 3 left shank | PASS |
| P076 | Back board 3 middle head | PASS |
| P077 | Back board 3 middle shank | PASS |
| P078 | Back board 3 right head | PASS |
| P079 | Back board 3 right shank | PASS |
| P080 | Back board 4 left head | PASS |
| P081 | Back board 4 left shank | PASS |
| P082 | Back board 4 middle head | PASS |
| P083 | Back board 4 middle shank | PASS |
| P084 | Back board 4 right head | PASS |
| P085 | Back board 4 right shank | PASS |
| P086 | Central seat strap | PASS |
| P087 | Central back strap | PASS |
| P088 | Lower cross tie | PASS |
| P089 | Left tie cap | PASS |
| P090 | Right tie cap | PASS |
| P091 | Central stay | PASS |
| P092 | UCX_00 front seat | PASS |
| P093 | UCX_01 rear seat | PASS |
| P094 | UCX_02 seat to back bend | PASS |
| P095 | UCX_03 lower back | PASS |
| P096 | UCX_04 upper back | PASS |
| P097 | UCX_05 left front leg | FAIL |
| P098 | UCX_06 left rear leg | FAIL |
| P099 | UCX_07 left arm | FAIL |
| P100 | UCX_08 left arm post | FAIL |
| P101 | UCX_09 right front leg | FAIL |
| P102 | UCX_10 right rear leg | FAIL |
| P103 | UCX_11 right arm | FAIL |
| P104 | UCX_12 right arm post | FAIL |
| P105 | UCX_13 lower tie | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Left front leg and continuous seat and back casting / Left rear leg | Join the rear leg to the main rail | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 850.27 at x = -699.64, 850.27 at x = -699.64, 743.43 at x = -699.64 mm. |
| J002 | Left front leg and continuous seat and back casting / Left armrest with curled nose | Return the arm to the back upright | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 402.86 at x = -699.70, 402.86 at x = -699.70, 318.07 at x = -699.70 mm. |
| J003 | Left front leg and continuous seat and back casting / Left front arm support | Foot the arm post in the front leg | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 1256.03 at x = -699.84, 1256.03 at x = -699.84, 1316.02 at x = -699.84 mm. |
| J004 | Left front leg and continuous seat and back casting / Left upper scroll | Attach the upper scroll to the casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 271.55 at x = -699.87, 271.55 at x = -699.87, 157.97 at x = -699.87 mm. |
| J005 | Left front leg and continuous seat and back casting / Left lower scroll | Brace the front leg with the lower scroll | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 381.60 at x = -699.85, 381.60 at x = -699.85, 344.24 at x = -699.85 mm. |
| J006 | Left front leg and continuous seat and back casting / Left seat strap | Carry the seat strap on the rail | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 3700.28 at x = -692.28, 3700.28 at x = -692.28, 3700.20 at x = -692.28 mm. |
| J007 | Left front leg and continuous seat and back casting / Left back strap | Carry the back strap on the upright | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 3119.04 at x = -692.28, 3119.04 at x = -692.28, 3119.04 at x = -692.28 mm. |
| J008 | Left front leg and continuous seat and back casting / Left front mounting shoe | Plant the front leg on the shoe | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 491.76 at x = -699.62, 491.76 at x = -699.62, 491.76 at x = -699.62 mm. |
| J009 | Left front leg and continuous seat and back casting / Seat board 1 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 1485.70 at x = -691.36, 1485.70 at x = -691.36, 1485.70 at x = -691.36 mm. |
| J010 | Left front leg and continuous seat and back casting / Seat board 2 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 1485.70 at x = -691.36, 1485.70 at x = -691.36, 1484.92 at x = -691.36 mm. |
| J011 | Left front leg and continuous seat and back casting / Seat board 3 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 1485.70 at x = -691.36, 1485.70 at x = -691.36, 1485.70 at x = -691.36 mm. |
| J012 | Left front leg and continuous seat and back casting / Seat board 4 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 1485.70 at x = -691.36, 1485.70 at x = -691.36, 1485.70 at x = -691.36 mm. |
| J013 | Left front leg and continuous seat and back casting / Seat board 5 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 1485.70 at x = -691.36, 1485.70 at x = -691.36, 1485.70 at x = -691.36 mm. |
| J014 | Left front leg and continuous seat and back casting / Back board 1 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 1530.70 at x = -691.36, 1530.70 at x = -691.36, 1530.70 at x = -691.36 mm. |
| J015 | Left front leg and continuous seat and back casting / Back board 2 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 1530.70 at x = -691.36, 1530.70 at x = -691.36, 1530.63 at x = -691.36 mm. |
| J016 | Left front leg and continuous seat and back casting / Back board 3 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 1530.70 at x = -691.36, 1530.70 at x = -691.36, 1372.31 at x = -691.36 mm. |
| J017 | Left front leg and continuous seat and back casting / Back board 4 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 1530.70 at x = -691.36, 1530.70 at x = -691.36, 1481.18 at x = -691.36 mm. |
| J018 | Left rear leg / Left lower scroll | Brace the rear leg with the lower scroll | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 535.06 at x = -699.85, 535.06 at x = -699.85, 622.13 at x = -699.85 mm. |
| J019 | Left rear leg / Left seat strap | Return the rear leg to the seat strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 488.85 at x = -692.40, 488.85 at x = -692.40, 440.98 at x = -692.40 mm. |
| J020 | Left rear leg / Left rear mounting shoe | Plant the rear leg on the shoe | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 461.52 at x = -699.64, 461.52 at x = -699.64, 461.52 at x = -699.64 mm. |
| J021 | Left rear leg / Seat board 4 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 182.11 at x = -691.48, 182.11 at x = -691.48, 178.46 at x = -691.48 mm. |
| J022 | Left rear leg / Seat board 5 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 93.14 at x = -691.48, 93.14 at x = -691.48, 48.73 at x = -691.48 mm. |
| J023 | Left armrest with curled nose / Left front arm support | Support the arm curl on the post | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 109.14 at x = -699.84, 109.14 at x = -699.84, 105.59 at x = -699.84 mm. |
| J024 | Left armrest with curled nose / Left upper scroll | Prop the arm with the upper scroll | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 250.54 at x = -699.87, 250.54 at x = -699.87, 364.54 at x = -699.87 mm. |
| J025 | Left armrest with curled nose / Back board 3 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 204.81 at x = -691.84, 204.81 at x = -691.84, 202.00 at x = -691.84 mm. |
| J026 | Left upper scroll / Seat board 2 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 48.59 at x = -691.73, 48.59 at x = -691.73, 41.26 at x = -691.73 mm. |
| J027 | Left upper scroll / Back board 2 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 57.88 at x = -691.73, 57.88 at x = -691.73, 46.26 at x = -691.73 mm. |
| J028 | Left lower scroll / Left seat strap | Return the lower scroll to the seat strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 82.18 at x = -691.72, 82.18 at x = -691.72, 70.04 at x = -691.72 mm. |
| J029 | Left lower scroll / Left tie boss | Seat the tie boss in the lower scroll | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 744.98 at x = -699.85, 744.98 at x = -699.85, 722.75 at x = -699.85 mm. |
| J030 | Left lower scroll / Lower cross tie | Engage the tie with the lower casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 298.07 at x = -699.85, 298.07 at x = -699.85, 297.86 at x = -699.85 mm. |
| J031 | Left seat strap / Seat board 1 | Support the board on the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 68.84 at x = -661.06, 68.84 at x = -661.06, 68.84 at x = -661.06 mm. |
| J032 | Left seat strap / Seat board 2 | Support the board on the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 43.49 at x = -661.06, 43.49 at x = -661.06, 43.49 at x = -661.06 mm. |
| J033 | Left seat strap / Seat board 3 | Support the board on the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 82.24 at x = -661.06, 82.24 at x = -661.06, 82.24 at x = -661.06 mm. |
| J034 | Left seat strap / Seat board 4 | Support the board on the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 126.00 at x = -661.06, 126.00 at x = -661.06, 126.00 at x = -661.06 mm. |
| J035 | Left seat strap / Seat board 5 | Support the board on the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 118.52 at x = -661.06, 118.52 at x = -661.06, 118.52 at x = -661.06 mm. |
| J036 | Left seat strap / Seat board 1 left shank | Anchor the through fastener in the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 120.17 at x = -654.92, 120.17 at x = -654.92, 120.17 at x = -654.92 mm. |
| J037 | Left seat strap / Seat board 2 left shank | Anchor the through fastener in the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 120.13 at x = -654.92, 120.13 at x = -654.92, 120.13 at x = -654.92 mm. |
| J038 | Left seat strap / Seat board 3 left shank | Anchor the through fastener in the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 120.20 at x = -654.92, 120.20 at x = -654.92, 120.20 at x = -654.92 mm. |
| J039 | Left seat strap / Seat board 4 left shank | Anchor the through fastener in the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 120.16 at x = -654.92, 120.16 at x = -654.92, 120.16 at x = -654.92 mm. |
| J040 | Left seat strap / Seat board 5 left shank | Anchor the through fastener in the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 120.15 at x = -654.92, 120.15 at x = -654.92, 120.15 at x = -654.92 mm. |
| J041 | Left back strap / Back board 1 | Support the board on the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 49.48 at x = -661.06, 49.48 at x = -661.06, 49.48 at x = -661.06 mm. |
| J042 | Left back strap / Back board 2 | Support the board on the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 50.55 at x = -661.06, 50.55 at x = -661.06, 50.55 at x = -661.06 mm. |
| J043 | Left back strap / Back board 3 | Support the board on the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 45.58 at x = -661.06, 45.58 at x = -661.06, 45.58 at x = -661.06 mm. |
| J044 | Left back strap / Back board 4 | Support the board on the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.17 at x = -661.06, 17.17 at x = -661.06, 17.17 at x = -661.06 mm. |
| J045 | Left back strap / Back board 1 left shank | Anchor the through fastener in the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 120.15 at x = -654.92, 120.15 at x = -654.92, 120.15 at x = -654.92 mm. |
| J046 | Left back strap / Back board 2 left shank | Anchor the through fastener in the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 120.16 at x = -654.92, 120.16 at x = -654.92, 120.16 at x = -654.92 mm. |
| J047 | Left back strap / Back board 3 left shank | Anchor the through fastener in the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 120.17 at x = -654.92, 120.17 at x = -654.92, 120.17 at x = -654.92 mm. |
| J048 | Left back strap / Back board 4 left shank | Anchor the through fastener in the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 120.02 at x = -654.92, 120.02 at x = -654.92, 120.02 at x = -654.92 mm. |
| J049 | Left tie boss / Lower cross tie | Engage the tie with the lower casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 300.00 at x = -699.76, 300.00 at x = -699.76, 300.00 at x = -699.76 mm. |
| J050 | Left tie boss / Left tie cap | Retain the end of the transverse tie | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 613.37 at x = -715.99, 613.37 at x = -715.99, 613.37 at x = -715.99 mm. |
| J051 | Right front leg and continuous seat and back casting / Right rear leg | Join the rear leg to the main rail | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 850.27 at x = 700.36, 850.27 at x = 700.36, 743.43 at x = 700.36 mm. |
| J052 | Right front leg and continuous seat and back casting / Right armrest with curled nose | Return the arm to the back upright | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 402.86 at x = 700.30, 402.86 at x = 700.30, 318.07 at x = 700.30 mm. |
| J053 | Right front leg and continuous seat and back casting / Right front arm support | Foot the arm post in the front leg | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 1256.03 at x = 700.16, 1256.03 at x = 700.16, 1316.02 at x = 700.16 mm. |
| J054 | Right front leg and continuous seat and back casting / Right upper scroll | Attach the upper scroll to the casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 271.55 at x = 700.13, 271.55 at x = 700.13, 157.97 at x = 700.13 mm. |
| J055 | Right front leg and continuous seat and back casting / Right lower scroll | Brace the front leg with the lower scroll | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 381.60 at x = 700.15, 381.60 at x = 700.15, 344.24 at x = 700.15 mm. |
| J056 | Right front leg and continuous seat and back casting / Right seat strap | Carry the seat strap on the rail | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 3700.28 at x = 692.28, 3700.28 at x = 692.28, 3700.20 at x = 692.28 mm. |
| J057 | Right front leg and continuous seat and back casting / Right back strap | Carry the back strap on the upright | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 3119.04 at x = 692.28, 3119.04 at x = 692.28, 3119.04 at x = 692.28 mm. |
| J058 | Right front leg and continuous seat and back casting / Right front mounting shoe | Plant the front leg on the shoe | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 491.76 at x = 700.39, 491.76 at x = 700.39, 491.76 at x = 700.39 mm. |
| J059 | Right front leg and continuous seat and back casting / Seat board 1 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 1485.70 at x = 691.36, 1485.70 at x = 691.36, 1485.70 at x = 691.36 mm. |
| J060 | Right front leg and continuous seat and back casting / Seat board 2 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 1485.70 at x = 691.36, 1485.70 at x = 691.36, 1484.92 at x = 691.36 mm. |
| J061 | Right front leg and continuous seat and back casting / Seat board 3 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 1485.70 at x = 691.36, 1485.70 at x = 691.36, 1485.70 at x = 691.36 mm. |
| J062 | Right front leg and continuous seat and back casting / Seat board 4 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 1485.70 at x = 691.36, 1485.70 at x = 691.36, 1485.70 at x = 691.36 mm. |
| J063 | Right front leg and continuous seat and back casting / Seat board 5 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 1485.70 at x = 691.36, 1485.70 at x = 691.36, 1485.70 at x = 691.36 mm. |
| J064 | Right front leg and continuous seat and back casting / Back board 1 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 1530.70 at x = 691.36, 1530.70 at x = 691.36, 1530.70 at x = 691.36 mm. |
| J065 | Right front leg and continuous seat and back casting / Back board 2 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 1530.70 at x = 691.36, 1530.70 at x = 691.36, 1530.63 at x = 691.36 mm. |
| J066 | Right front leg and continuous seat and back casting / Back board 3 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 1530.70 at x = 691.36, 1530.70 at x = 691.36, 1372.31 at x = 691.36 mm. |
| J067 | Right front leg and continuous seat and back casting / Back board 4 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 1530.70 at x = 691.36, 1530.70 at x = 691.36, 1481.18 at x = 691.36 mm. |
| J068 | Right rear leg / Right lower scroll | Brace the rear leg with the lower scroll | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 535.06 at x = 700.15, 535.06 at x = 700.15, 622.13 at x = 700.15 mm. |
| J069 | Right rear leg / Right seat strap | Return the rear leg to the seat strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 488.85 at x = 692.40, 488.85 at x = 692.40, 440.98 at x = 692.40 mm. |
| J070 | Right rear leg / Right rear mounting shoe | Plant the rear leg on the shoe | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 461.52 at x = 700.36, 461.52 at x = 700.36, 461.52 at x = 700.36 mm. |
| J071 | Right rear leg / Seat board 4 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 182.11 at x = 691.48, 182.11 at x = 691.48, 178.46 at x = 691.48 mm. |
| J072 | Right rear leg / Seat board 5 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 93.14 at x = 691.48, 93.14 at x = 691.48, 48.73 at x = 691.48 mm. |
| J073 | Right armrest with curled nose / Right front arm support | Support the arm curl on the post | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 109.14 at x = 700.16, 109.14 at x = 700.16, 105.59 at x = 700.16 mm. |
| J074 | Right armrest with curled nose / Right upper scroll | Prop the arm with the upper scroll | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 250.54 at x = 700.13, 250.54 at x = 700.13, 364.54 at x = 700.13 mm. |
| J075 | Right armrest with curled nose / Back board 3 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 197.54 at x = 691.84, 197.54 at x = 691.84, 195.40 at x = 691.84 mm. |
| J076 | Right upper scroll / Seat board 2 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 48.59 at x = 691.77, 48.59 at x = 691.77, 41.26 at x = 691.77 mm. |
| J077 | Right upper scroll / Back board 2 | Capture the board end within the side casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 57.88 at x = 691.77, 57.88 at x = 691.77, 46.26 at x = 691.77 mm. |
| J078 | Right lower scroll / Right seat strap | Return the lower scroll to the seat strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 82.18 at x = 691.78, 82.18 at x = 691.78, 70.04 at x = 691.78 mm. |
| J079 | Right lower scroll / Right tie boss | Seat the tie boss in the lower scroll | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 744.98 at x = 700.15, 744.98 at x = 700.15, 722.75 at x = 700.15 mm. |
| J080 | Right lower scroll / Lower cross tie | Engage the tie with the lower casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 298.07 at x = 700.15, 298.07 at x = 700.15, 297.86 at x = 700.15 mm. |
| J081 | Right seat strap / Seat board 1 | Support the board on the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 68.84 at x = 661.94, 68.84 at x = 661.94, 68.84 at x = 661.94 mm. |
| J082 | Right seat strap / Seat board 2 | Support the board on the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 43.49 at x = 661.94, 43.49 at x = 661.94, 43.49 at x = 661.94 mm. |
| J083 | Right seat strap / Seat board 3 | Support the board on the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 82.24 at x = 661.94, 82.24 at x = 661.94, 82.24 at x = 661.94 mm. |
| J084 | Right seat strap / Seat board 4 | Support the board on the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 126.00 at x = 661.94, 126.00 at x = 661.94, 126.00 at x = 661.94 mm. |
| J085 | Right seat strap / Seat board 5 | Support the board on the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 118.52 at x = 661.94, 118.52 at x = 661.94, 118.52 at x = 661.94 mm. |
| J086 | Right seat strap / Seat board 1 right shank | Anchor the through fastener in the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 120.17 at x = 655.08, 120.17 at x = 655.08, 120.17 at x = 655.08 mm. |
| J087 | Right seat strap / Seat board 2 right shank | Anchor the through fastener in the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 120.13 at x = 655.08, 120.13 at x = 655.08, 120.13 at x = 655.08 mm. |
| J088 | Right seat strap / Seat board 3 right shank | Anchor the through fastener in the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 120.20 at x = 655.08, 120.20 at x = 655.08, 120.20 at x = 655.08 mm. |
| J089 | Right seat strap / Seat board 4 right shank | Anchor the through fastener in the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 120.16 at x = 655.08, 120.16 at x = 655.08, 120.16 at x = 655.08 mm. |
| J090 | Right seat strap / Seat board 5 right shank | Anchor the through fastener in the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 120.15 at x = 655.08, 120.15 at x = 655.08, 120.15 at x = 655.08 mm. |
| J091 | Right back strap / Back board 1 | Support the board on the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 49.48 at x = 661.94, 49.48 at x = 661.94, 49.48 at x = 661.94 mm. |
| J092 | Right back strap / Back board 2 | Support the board on the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 50.55 at x = 661.94, 50.55 at x = 661.94, 50.55 at x = 661.94 mm. |
| J093 | Right back strap / Back board 3 | Support the board on the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 45.58 at x = 661.94, 45.58 at x = 661.94, 45.58 at x = 661.94 mm. |
| J094 | Right back strap / Back board 4 | Support the board on the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.17 at x = 661.94, 17.17 at x = 661.94, 17.17 at x = 661.94 mm. |
| J095 | Right back strap / Back board 1 right shank | Anchor the through fastener in the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 120.15 at x = 655.08, 120.15 at x = 655.08, 120.15 at x = 655.08 mm. |
| J096 | Right back strap / Back board 2 right shank | Anchor the through fastener in the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 120.16 at x = 655.08, 120.16 at x = 655.08, 120.16 at x = 655.08 mm. |
| J097 | Right back strap / Back board 3 right shank | Anchor the through fastener in the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 120.17 at x = 655.08, 120.17 at x = 655.08, 120.17 at x = 655.08 mm. |
| J098 | Right back strap / Back board 4 right shank | Anchor the through fastener in the end strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 120.02 at x = 655.08, 120.02 at x = 655.08, 120.02 at x = 655.08 mm. |
| J099 | Right tie boss / Lower cross tie | Engage the tie with the lower casting | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 300.00 at x = 700.24, 300.00 at x = 700.24, 300.00 at x = 700.24 mm. |
| J100 | Right tie boss / Right tie cap | Retain the end of the transverse tie | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 612.72 at x = 716.01, 612.72 at x = 716.01, 612.72 at x = 716.01 mm. |
| J101 | Seat board 1 / Seat board 1 left head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.77 at x = -654.85, 17.77 at x = -654.85, 17.73 at x = -654.86 mm. |
| J102 | Seat board 1 / Seat board 1 left shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.12 at x = -654.92, 275.12 at x = -654.92, 275.12 at x = -654.92 mm. |
| J103 | Seat board 1 / Seat board 1 middle head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.77 at x = 0.15, 17.77 at x = 0.15, 17.73 at x = 0.14 mm. |
| J104 | Seat board 1 / Seat board 1 middle shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.12 at x = 0.08, 275.12 at x = 0.08, 275.12 at x = 0.08 mm. |
| J105 | Seat board 1 / Seat board 1 right head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.77 at x = 655.15, 17.77 at x = 655.15, 17.73 at x = 655.14 mm. |
| J106 | Seat board 1 / Seat board 1 right shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.12 at x = 655.08, 275.12 at x = 655.08, 275.12 at x = 655.08 mm. |
| J107 | Seat board 1 / Central seat strap | Support the board on the centre strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 68.84 at x = 0.27, 68.84 at x = 0.27, 68.84 at x = 0.27 mm. |
| J108 | Seat board 2 / Seat board 2 left head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.77 at x = -654.85, 17.77 at x = -654.85, 17.73 at x = -654.86 mm. |
| J109 | Seat board 2 / Seat board 2 left shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.12 at x = -654.92, 275.12 at x = -654.92, 275.12 at x = -654.92 mm. |
| J110 | Seat board 2 / Seat board 2 middle head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.77 at x = 0.15, 17.77 at x = 0.15, 17.73 at x = 0.14 mm. |
| J111 | Seat board 2 / Seat board 2 middle shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.12 at x = 0.08, 275.12 at x = 0.08, 275.12 at x = 0.08 mm. |
| J112 | Seat board 2 / Seat board 2 right head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.77 at x = 655.15, 17.77 at x = 655.15, 17.73 at x = 655.14 mm. |
| J113 | Seat board 2 / Seat board 2 right shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.12 at x = 655.08, 275.12 at x = 655.08, 275.12 at x = 655.08 mm. |
| J114 | Seat board 2 / Central seat strap | Support the board on the centre strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 43.49 at x = 0.27, 43.49 at x = 0.27, 43.49 at x = 0.27 mm. |
| J115 | Seat board 3 / Seat board 3 left head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.77 at x = -654.85, 17.77 at x = -654.85, 17.73 at x = -654.86 mm. |
| J116 | Seat board 3 / Seat board 3 left shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.12 at x = -654.92, 275.12 at x = -654.92, 275.12 at x = -654.92 mm. |
| J117 | Seat board 3 / Seat board 3 middle head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.77 at x = 0.15, 17.77 at x = 0.15, 17.73 at x = 0.14 mm. |
| J118 | Seat board 3 / Seat board 3 middle shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.12 at x = 0.08, 275.12 at x = 0.08, 275.12 at x = 0.08 mm. |
| J119 | Seat board 3 / Seat board 3 right head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.77 at x = 655.15, 17.77 at x = 655.15, 17.73 at x = 655.14 mm. |
| J120 | Seat board 3 / Seat board 3 right shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.12 at x = 655.08, 275.12 at x = 655.08, 275.12 at x = 655.08 mm. |
| J121 | Seat board 3 / Central seat strap | Support the board on the centre strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 82.24 at x = 0.27, 82.24 at x = 0.27, 82.24 at x = 0.27 mm. |
| J122 | Seat board 4 / Seat board 4 left head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.77 at x = -654.85, 17.77 at x = -654.85, 17.73 at x = -654.86 mm. |
| J123 | Seat board 4 / Seat board 4 left shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.12 at x = -654.92, 275.12 at x = -654.92, 275.12 at x = -654.92 mm. |
| J124 | Seat board 4 / Seat board 4 middle head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.77 at x = 0.15, 17.77 at x = 0.15, 17.73 at x = 0.14 mm. |
| J125 | Seat board 4 / Seat board 4 middle shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.12 at x = 0.08, 275.12 at x = 0.08, 275.12 at x = 0.08 mm. |
| J126 | Seat board 4 / Seat board 4 right head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.77 at x = 655.15, 17.77 at x = 655.15, 17.73 at x = 655.14 mm. |
| J127 | Seat board 4 / Seat board 4 right shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.12 at x = 655.08, 275.12 at x = 655.08, 275.12 at x = 655.08 mm. |
| J128 | Seat board 4 / Central seat strap | Support the board on the centre strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 126.00 at x = 0.27, 126.00 at x = 0.27, 126.00 at x = 0.27 mm. |
| J129 | Seat board 5 / Seat board 5 left head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.77 at x = -654.85, 17.77 at x = -654.85, 17.73 at x = -654.86 mm. |
| J130 | Seat board 5 / Seat board 5 left shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.12 at x = -654.92, 275.12 at x = -654.92, 275.12 at x = -654.92 mm. |
| J131 | Seat board 5 / Seat board 5 middle head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.77 at x = 0.15, 17.77 at x = 0.15, 17.73 at x = 0.14 mm. |
| J132 | Seat board 5 / Seat board 5 middle shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.12 at x = 0.08, 275.12 at x = 0.08, 275.12 at x = 0.08 mm. |
| J133 | Seat board 5 / Seat board 5 right head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.77 at x = 655.15, 17.77 at x = 655.15, 17.73 at x = 655.14 mm. |
| J134 | Seat board 5 / Seat board 5 right shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.12 at x = 655.08, 275.12 at x = 655.08, 275.12 at x = 655.08 mm. |
| J135 | Seat board 5 / Central seat strap | Support the board on the centre strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 132.27 at x = 0.27, 132.27 at x = 0.27, 132.27 at x = 0.27 mm. |
| J136 | Seat board 1 left head / Seat board 1 left shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = -654.92, 24.04 at x = -654.92, 24.04 at x = -654.92 mm. |
| J137 | Seat board 1 middle head / Seat board 1 middle shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = 0.08, 24.04 at x = 0.08, 24.04 at x = 0.08 mm. |
| J138 | Seat board 1 middle shank / Central seat strap | Anchor the through fastener in the centre strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 96.14 at x = 0.08, 96.14 at x = 0.08, 96.14 at x = 0.08 mm. |
| J139 | Seat board 1 right head / Seat board 1 right shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = 655.08, 24.04 at x = 655.08, 24.04 at x = 655.08 mm. |
| J140 | Seat board 2 left head / Seat board 2 left shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = -654.92, 24.04 at x = -654.92, 24.04 at x = -654.92 mm. |
| J141 | Seat board 2 middle head / Seat board 2 middle shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = 0.08, 24.04 at x = 0.08, 24.04 at x = 0.08 mm. |
| J142 | Seat board 2 middle shank / Central seat strap | Anchor the through fastener in the centre strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 96.10 at x = 0.08, 96.10 at x = 0.08, 96.10 at x = 0.08 mm. |
| J143 | Seat board 2 right head / Seat board 2 right shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = 655.08, 24.04 at x = 655.08, 24.04 at x = 655.08 mm. |
| J144 | Seat board 3 left head / Seat board 3 left shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = -654.92, 24.04 at x = -654.92, 24.04 at x = -654.92 mm. |
| J145 | Seat board 3 middle head / Seat board 3 middle shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = 0.08, 24.04 at x = 0.08, 24.04 at x = 0.08 mm. |
| J146 | Seat board 3 middle shank / Central seat strap | Anchor the through fastener in the centre strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 96.16 at x = 0.08, 96.16 at x = 0.08, 96.16 at x = 0.08 mm. |
| J147 | Seat board 3 right head / Seat board 3 right shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = 655.08, 24.04 at x = 655.08, 24.04 at x = 655.08 mm. |
| J148 | Seat board 4 left head / Seat board 4 left shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = -654.92, 24.04 at x = -654.92, 24.04 at x = -654.92 mm. |
| J149 | Seat board 4 middle head / Seat board 4 middle shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = 0.08, 24.04 at x = 0.08, 24.04 at x = 0.08 mm. |
| J150 | Seat board 4 middle shank / Central seat strap | Anchor the through fastener in the centre strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 96.12 at x = 0.08, 96.12 at x = 0.08, 96.12 at x = 0.08 mm. |
| J151 | Seat board 4 right head / Seat board 4 right shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = 655.08, 24.04 at x = 655.08, 24.04 at x = 655.08 mm. |
| J152 | Seat board 5 left head / Seat board 5 left shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = -654.92, 24.04 at x = -654.92, 24.04 at x = -654.92 mm. |
| J153 | Seat board 5 middle head / Seat board 5 middle shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = 0.08, 24.04 at x = 0.08, 24.04 at x = 0.08 mm. |
| J154 | Seat board 5 middle shank / Central seat strap | Anchor the through fastener in the centre strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 96.11 at x = 0.08, 96.11 at x = 0.08, 96.11 at x = 0.08 mm. |
| J155 | Seat board 5 right head / Seat board 5 right shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = 655.08, 24.04 at x = 655.08, 24.04 at x = 655.08 mm. |
| J156 | Back board 1 / Back board 1 left head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.94 at x = -654.85, 17.94 at x = -654.85, 17.90 at x = -654.86 mm. |
| J157 | Back board 1 / Back board 1 left shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.17 at x = -654.92, 275.17 at x = -654.92, 275.17 at x = -654.92 mm. |
| J158 | Back board 1 / Back board 1 middle head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.94 at x = 0.15, 17.94 at x = 0.15, 17.90 at x = 0.14 mm. |
| J159 | Back board 1 / Back board 1 middle shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.17 at x = 0.08, 275.17 at x = 0.08, 275.17 at x = 0.08 mm. |
| J160 | Back board 1 / Back board 1 right head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.94 at x = 655.15, 17.94 at x = 655.15, 17.90 at x = 655.14 mm. |
| J161 | Back board 1 / Back board 1 right shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.17 at x = 655.08, 275.17 at x = 655.08, 275.17 at x = 655.08 mm. |
| J162 | Back board 1 / Central back strap | Support the board on the centre strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 29.43 at x = 0.26, 29.43 at x = 0.26, 29.43 at x = 0.26 mm. |
| J163 | Back board 2 / Back board 2 left head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.94 at x = -654.85, 17.94 at x = -654.85, 17.90 at x = -654.86 mm. |
| J164 | Back board 2 / Back board 2 left shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.17 at x = -654.92, 275.17 at x = -654.92, 275.17 at x = -654.92 mm. |
| J165 | Back board 2 / Back board 2 middle head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.94 at x = 0.15, 17.94 at x = 0.15, 17.90 at x = 0.14 mm. |
| J166 | Back board 2 / Back board 2 middle shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.17 at x = 0.08, 275.17 at x = 0.08, 275.17 at x = 0.08 mm. |
| J167 | Back board 2 / Back board 2 right head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.94 at x = 655.15, 17.94 at x = 655.15, 17.90 at x = 655.14 mm. |
| J168 | Back board 2 / Back board 2 right shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.17 at x = 655.08, 275.17 at x = 655.08, 275.17 at x = 655.08 mm. |
| J169 | Back board 2 / Central back strap | Support the board on the centre strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 38.20 at x = 0.26, 38.20 at x = 0.26, 38.20 at x = 0.26 mm. |
| J170 | Back board 3 / Back board 3 left head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.94 at x = -654.85, 17.94 at x = -654.85, 17.90 at x = -654.86 mm. |
| J171 | Back board 3 / Back board 3 left shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.16 at x = -654.92, 275.16 at x = -654.92, 275.16 at x = -654.92 mm. |
| J172 | Back board 3 / Back board 3 middle head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.94 at x = 0.15, 17.94 at x = 0.15, 17.90 at x = 0.14 mm. |
| J173 | Back board 3 / Back board 3 middle shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.16 at x = 0.08, 275.16 at x = 0.08, 275.16 at x = 0.08 mm. |
| J174 | Back board 3 / Back board 3 right head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.94 at x = 655.15, 17.94 at x = 655.15, 17.90 at x = 655.14 mm. |
| J175 | Back board 3 / Back board 3 right shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.16 at x = 655.08, 275.16 at x = 655.08, 275.16 at x = 655.08 mm. |
| J176 | Back board 3 / Central back strap | Support the board on the centre strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 33.88 at x = 0.26, 33.88 at x = 0.26, 33.88 at x = 0.26 mm. |
| J177 | Back board 4 / Back board 4 left head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.94 at x = -654.85, 17.94 at x = -654.85, 17.90 at x = -654.86 mm. |
| J178 | Back board 4 / Back board 4 left shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.16 at x = -654.92, 275.16 at x = -654.92, 275.16 at x = -654.92 mm. |
| J179 | Back board 4 / Back board 4 middle head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.94 at x = 0.15, 17.94 at x = 0.15, 17.90 at x = 0.14 mm. |
| J180 | Back board 4 / Back board 4 middle shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.16 at x = 0.08, 275.16 at x = 0.08, 275.16 at x = 0.08 mm. |
| J181 | Back board 4 / Back board 4 right head | Seat the dome in the crown | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 17.94 at x = 655.15, 17.94 at x = 655.15, 17.90 at x = 655.14 mm. |
| J182 | Back board 4 / Back board 4 right shank | Carry the shank through the board | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 275.16 at x = 655.08, 275.16 at x = 655.08, 275.16 at x = 655.08 mm. |
| J183 | Back board 4 / Central back strap | Support the board on the centre strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 10.21 at x = 0.26, 10.21 at x = 0.26, 10.21 at x = 0.26 mm. |
| J184 | Back board 1 left head / Back board 1 left shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = -654.92, 24.04 at x = -654.92, 24.04 at x = -654.92 mm. |
| J185 | Back board 1 middle head / Back board 1 middle shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = 0.08, 24.04 at x = 0.08, 24.04 at x = 0.08 mm. |
| J186 | Back board 1 middle shank / Central back strap | Anchor the through fastener in the centre strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 91.31 at x = 0.08, 91.31 at x = 0.08, 91.31 at x = 0.08 mm. |
| J187 | Back board 1 right head / Back board 1 right shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = 655.08, 24.04 at x = 655.08, 24.04 at x = 655.08 mm. |
| J188 | Back board 2 left head / Back board 2 left shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = -654.92, 24.04 at x = -654.92, 24.04 at x = -654.92 mm. |
| J189 | Back board 2 middle head / Back board 2 middle shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = 0.08, 24.04 at x = 0.08, 24.04 at x = 0.08 mm. |
| J190 | Back board 2 middle shank / Central back strap | Anchor the through fastener in the centre strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 91.32 at x = 0.08, 91.32 at x = 0.08, 91.32 at x = 0.08 mm. |
| J191 | Back board 2 right head / Back board 2 right shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = 655.08, 24.04 at x = 655.08, 24.04 at x = 655.08 mm. |
| J192 | Back board 3 left head / Back board 3 left shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = -654.92, 24.04 at x = -654.92, 24.04 at x = -654.92 mm. |
| J193 | Back board 3 middle head / Back board 3 middle shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = 0.08, 24.04 at x = 0.08, 24.04 at x = 0.08 mm. |
| J194 | Back board 3 middle shank / Central back strap | Anchor the through fastener in the centre strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 91.33 at x = 0.08, 91.33 at x = 0.08, 91.33 at x = 0.08 mm. |
| J195 | Back board 3 right head / Back board 3 right shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = 655.08, 24.04 at x = 655.08, 24.04 at x = 655.08 mm. |
| J196 | Back board 4 left head / Back board 4 left shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = -654.92, 24.04 at x = -654.92, 24.04 at x = -654.92 mm. |
| J197 | Back board 4 middle head / Back board 4 middle shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = 0.08, 24.04 at x = 0.08, 24.04 at x = 0.08 mm. |
| J198 | Back board 4 middle shank / Central back strap | Anchor the through fastener in the centre strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 91.22 at x = 0.08, 91.22 at x = 0.08, 91.22 at x = 0.08 mm. |
| J199 | Back board 4 right head / Back board 4 right shank | Join the dome to the square fastener | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 24.04 at x = 655.08, 24.04 at x = 655.08, 24.04 at x = 655.08 mm. |
| J200 | Central seat strap / Central back strap | Return the middle back strap into the seat strap | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 27.69 at x = 0.26, 27.69 at x = 0.26, 27.69 at x = 0.26 mm. |
| J201 | Central seat strap / Central stay | Brace the middle of the seat to the tie | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 92.77 at x = 0.21, 92.77 at x = 0.21, 92.77 at x = 0.21 mm. |
| J202 | Lower cross tie / Left tie cap | Retain the end of the transverse tie | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 300.00 at x = -716.97, 300.00 at x = -716.97, 300.00 at x = -716.97 mm. |
| J203 | Lower cross tie / Right tie cap | Retain the end of the transverse tie | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 300.00 at x = 717.03, 300.00 at x = 717.03, 300.00 at x = 717.03 mm. |
| J204 | Lower cross tie / Central stay | Brace the middle of the seat to the tie | PASS | Shared YZ section in square millimetres for GLB, FBX and LOD1 respectively, 300.00 at x = 0.21, 300.00 at x = 0.21, 300.00 at x = 0.21 mm. |
| J205 | Left front mounting shoe / floor and UCX_05 | Support the leg at the floor | PASS | The perforated shoe bears over 11,843.58 square mm at z = 0. Its collision base has the same limits and fills both anchor bores. |
| J206 | Left rear mounting shoe / floor and UCX_06 | Support the leg at the floor | PASS | The perforated shoe bears over 11,843.58 square mm at z = 0. Its collision base has the same limits and fills both anchor bores. |
| J207 | Right front mounting shoe / floor and UCX_09 | Support the leg at the floor | PASS | The perforated shoe bears over 11,843.58 square mm at z = 0. Its collision base has the same limits and fills both anchor bores. |
| J208 | Right rear mounting shoe / floor and UCX_10 | Support the leg at the floor | PASS | The perforated shoe bears over 11,843.58 square mm at z = 0. Its collision base has the same limits and fills both anchor bores. |
| J209 | UCX_00 / UCX_01 | Maintain seat and back contact | PASS | The adjacent hulls have the same four vertices along their shared boundary. The combined hulls cover at least 90 percent of each board section at x = 40 mm. |
| J210 | UCX_01 / UCX_02 | Maintain seat and back contact | PASS | The adjacent hulls have the same four vertices along their shared boundary. The combined hulls cover at least 90 percent of each board section at x = 40 mm. |
| J211 | UCX_02 / UCX_03 | Maintain seat and back contact | PASS | The adjacent hulls have the same four vertices along their shared boundary. The combined hulls cover at least 90 percent of each board section at x = 40 mm. |
| J212 | UCX_03 / UCX_04 | Maintain seat and back contact | PASS | The adjacent hulls have the same four vertices along their shared boundary. The combined hulls cover at least 90 percent of each board section at x = 40 mm. |
| J213 | UCX_13 / lower tie | Follow the transverse brace | PASS | The 20 mm square proxy is centred on the tie at y = -30 and z = 275. It spans the two end bosses. |
| J214 | UCX_05 / Left front leg | Approximate the visible side casting | FAIL | At z = 382, the upper front leg section ends 14.94 mm before the hull. |
| J215 | UCX_06 / Left rear leg | Approximate the visible side casting | FAIL | At z = 405, the rear leg section ends 22.86 mm before this hull. |
| J216 | UCX_07 / Left armrest | Approximate the visible side casting | FAIL | The proxy ends at y = -218 and misses the front curl near y = -290 at z = 600. |
| J217 | UCX_08 / Left arm post | Approximate the visible side casting | FAIL | There is no common section at z = 500. The proxy lies in the opening behind the post. |
| J218 | UCX_09 / Right front leg | Approximate the visible side casting | FAIL | At z = 382, the upper front leg section ends 14.94 mm before the hull. |
| J219 | UCX_10 / Right rear leg | Approximate the visible side casting | FAIL | At z = 405, the rear leg section ends 22.86 mm before this hull. |
| J220 | UCX_11 / Right armrest | Approximate the visible side casting | FAIL | The proxy ends at y = -218 and misses the front curl near y = -290 at z = 600. |
| J221 | UCX_12 / Right arm post | Approximate the visible side casting | FAIL | There is no common section at z = 500. The proxy lies in the opening behind the post. |

### Findings

- **S2-01 [S2]** — `Collision FBX, side pieces UCX_05 through UCX_12, particularly UCX_08 and UCX_12`
  - *Observed*: In millimetres with Z up, at x = +/-700 and z = 500 the cast front arm posts span y = -303.08 to -279.77. The corresponding proxy spans -234 to -203, leaving a 45.77 mm gap, or 45.31 mm against LOD1. The entire proxy strip between heights 464 and 552 occupies empty space. The horizontal pieces stop at y = -218 before the front curls. The front and rear leg proxies also miss their respective leg sections by 14.94 mm at z = 382 and 22.86 mm at z = 405 on both sides.
  - *Impact*: A transverse probe at y = -291 and z = 500 crosses visible iron without hitting any hull. The same probe at y = -218 stops in the opening. A frontal approach can enter about 69 mm past the leading surface. This is a displaced obstacle on both sides of the bench.
  - *Fix*: Keep the four floor footprints. Follow the front and rear legs to their curved knees with short tapered convex pieces. Place each front arm support along its actual sweep near y = -291 at z = 500, connect it to the leg and extend the upper hull over the curled nose. Leave the space behind the post open. Check both sides at the quoted heights against the main and reduced meshes.

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T06:24:10.898501+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: An outdoor park bench with horizontal wooden seat and back slats, dark curved metal armrests, curled side braces and four mounting plates.
- **Summary**: The slats, stepped iron end frames, curved arms, four drilled feet and center brace remain recognizable from front, rear, above and below. The GLB and main FBX each have 7,994 triangles and the lighter FBX has 5,170. All three retain 91 closed shells after position welding, with no reversed face normals, intra-shell crossings, collapsed UV faces or positive-area overlaps on either UV set. Reimported proportions and all six preview crops agree. The 47 convex collision pieces approximate the support surfaces and preserve the space under the seat.

### Structural Review

- **fastening**: Each of the nine planks has three distinct domed heads and 39 mm shanks. I traced every shank through its 23 mm plank and a side or center bearer. The square ends appear on the opposite side. Ends fitted into the iron stay confined to the end frames. The curl joints meet their uprights in both levels of detail.
- **load_path**: The two end frames carry both sets of planks. Midspan seat and back straps join at the bend, and the seat strap meets a center strut on a through rod. The rod seats in bosses at both lower scrolls. Each scroll bridges both legs of its end frame.
- **stability**: The four 14 mm plates have two open holes each. Each rests on 11,844 square mm of net surface at zero elevation, entirely inside the corresponding 120 by 105 mm proxy base. At 10 mm height the front and rear leg sections engage about 3,035 and 2,691 square mm respectively. The projected uniform-density centroid clears the support boundary by over 265 mm in both meshes.
- **material_grain_direction**: The brown fibers run along the 1,386 mm length of the slats. Their metallic value is zero, against about 224 of 255 on the dark castings and 255 on the brighter bolt heads. The embedded images agree with the six 2048-square texture files including packed channels.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Left front leg, seat rail and back upright | PASS |
| P002 | Left rear leg | PASS |
| P003 | Left rolled arm | PASS |
| P004 | Left arm post | PASS |
| P005 | Left upper scroll | PASS |
| P006 | Left lower scroll | PASS |
| P007 | Left seat bearer | PASS |
| P008 | Left back bearer | PASS |
| P009 | Left front footplate | PASS |
| P010 | Left rear footplate | PASS |
| P011 | Left rod boss | PASS |
| P012 | Right front leg, seat rail and back upright | PASS |
| P013 | Right rear leg | PASS |
| P014 | Right rolled arm | PASS |
| P015 | Right arm post | PASS |
| P016 | Right upper scroll | PASS |
| P017 | Right lower scroll | PASS |
| P018 | Right seat bearer | PASS |
| P019 | Right back bearer | PASS |
| P020 | Right front footplate | PASS |
| P021 | Right rear footplate | PASS |
| P022 | Right rod boss | PASS |
| P023 | Seat plank 1 | PASS |
| P024 | Seat plank 2 | PASS |
| P025 | Seat plank 3 | PASS |
| P026 | Seat plank 4 | PASS |
| P027 | Seat plank 5 | PASS |
| P028 | Seat plank 1 left dome | PASS |
| P029 | Seat plank 1 left shank | PASS |
| P030 | Seat plank 1 center dome | PASS |
| P031 | Seat plank 1 center shank | PASS |
| P032 | Seat plank 1 right dome | PASS |
| P033 | Seat plank 1 right shank | PASS |
| P034 | Seat plank 2 left dome | PASS |
| P035 | Seat plank 2 left shank | PASS |
| P036 | Seat plank 2 center dome | PASS |
| P037 | Seat plank 2 center shank | PASS |
| P038 | Seat plank 2 right dome | PASS |
| P039 | Seat plank 2 right shank | PASS |
| P040 | Seat plank 3 left dome | PASS |
| P041 | Seat plank 3 left shank | PASS |
| P042 | Seat plank 3 center dome | PASS |
| P043 | Seat plank 3 center shank | PASS |
| P044 | Seat plank 3 right dome | PASS |
| P045 | Seat plank 3 right shank | PASS |
| P046 | Seat plank 4 left dome | PASS |
| P047 | Seat plank 4 left shank | PASS |
| P048 | Seat plank 4 center dome | PASS |
| P049 | Seat plank 4 center shank | PASS |
| P050 | Seat plank 4 right dome | PASS |
| P051 | Seat plank 4 right shank | PASS |
| P052 | Seat plank 5 left dome | PASS |
| P053 | Seat plank 5 left shank | PASS |
| P054 | Seat plank 5 center dome | PASS |
| P055 | Seat plank 5 center shank | PASS |
| P056 | Seat plank 5 right dome | PASS |
| P057 | Seat plank 5 right shank | PASS |
| P058 | Back plank 1 | PASS |
| P059 | Back plank 2 | PASS |
| P060 | Back plank 3 | PASS |
| P061 | Back plank 4 | PASS |
| P062 | Back plank 1 left dome | PASS |
| P063 | Back plank 1 left shank | PASS |
| P064 | Back plank 1 center dome | PASS |
| P065 | Back plank 1 center shank | PASS |
| P066 | Back plank 1 right dome | PASS |
| P067 | Back plank 1 right shank | PASS |
| P068 | Back plank 2 left dome | PASS |
| P069 | Back plank 2 left shank | PASS |
| P070 | Back plank 2 center dome | PASS |
| P071 | Back plank 2 center shank | PASS |
| P072 | Back plank 2 right dome | PASS |
| P073 | Back plank 2 right shank | PASS |
| P074 | Back plank 3 left dome | PASS |
| P075 | Back plank 3 left shank | PASS |
| P076 | Back plank 3 center dome | PASS |
| P077 | Back plank 3 center shank | PASS |
| P078 | Back plank 3 right dome | PASS |
| P079 | Back plank 3 right shank | PASS |
| P080 | Back plank 4 left dome | PASS |
| P081 | Back plank 4 left shank | PASS |
| P082 | Back plank 4 center dome | PASS |
| P083 | Back plank 4 center shank | PASS |
| P084 | Back plank 4 right dome | PASS |
| P085 | Back plank 4 right shank | PASS |
| P086 | Center seat strap | PASS |
| P087 | Center back strap | PASS |
| P088 | Through rod | PASS |
| P089 | Left cap | PASS |
| P090 | Right cap | PASS |
| P091 | Center strut | PASS |
| P092 | Collision 00 front seat | PASS |
| P093 | Collision 01 main seat | PASS |
| P094 | Collision 02 rear transition | PASS |
| P095 | Collision 03 lower back | PASS |
| P096 | Collision 04 upper back | PASS |
| P097 | Collision 05 Left front foot | PASS |
| P098 | Collision 06 Left rear foot | PASS |
| P099 | Collision 07 Left front leg 1 | PASS |
| P100 | Collision 08 Left front leg 2 | PASS |
| P101 | Collision 09 Left front leg 3 | PASS |
| P102 | Collision 10 Left front leg 4 | PASS |
| P103 | Collision 11 Left front leg 5 | PASS |
| P104 | Collision 12 Left rear leg 1 | PASS |
| P105 | Collision 13 Left rear leg 2 | PASS |
| P106 | Collision 14 Left rear leg 3 | PASS |
| P107 | Collision 15 Left rear leg 4 | PASS |
| P108 | Collision 16 Left arm post 1 | PASS |
| P109 | Collision 17 Left arm post 2 | PASS |
| P110 | Collision 18 Left arm post 3 | PASS |
| P111 | Collision 19 Left curl 1 | PASS |
| P112 | Collision 20 Left curl 2 | PASS |
| P113 | Collision 21 Left curl 3 | PASS |
| P114 | Collision 22 Left arm rail 1 | PASS |
| P115 | Collision 23 Left arm rail 2 | PASS |
| P116 | Collision 24 Left arm rail 3 | PASS |
| P117 | Collision 25 Right front foot | PASS |
| P118 | Collision 26 Right rear foot | PASS |
| P119 | Collision 27 Right front leg 1 | PASS |
| P120 | Collision 28 Right front leg 2 | PASS |
| P121 | Collision 29 Right front leg 3 | PASS |
| P122 | Collision 30 Right front leg 4 | PASS |
| P123 | Collision 31 Right front leg 5 | PASS |
| P124 | Collision 32 Right rear leg 1 | PASS |
| P125 | Collision 33 Right rear leg 2 | PASS |
| P126 | Collision 34 Right rear leg 3 | PASS |
| P127 | Collision 35 Right rear leg 4 | PASS |
| P128 | Collision 36 Right arm post 1 | PASS |
| P129 | Collision 37 Right arm post 2 | PASS |
| P130 | Collision 38 Right arm post 3 | PASS |
| P131 | Collision 39 Right curl 1 | PASS |
| P132 | Collision 40 Right curl 2 | PASS |
| P133 | Collision 41 Right curl 3 | PASS |
| P134 | Collision 42 Right arm rail 1 | PASS |
| P135 | Collision 43 Right arm rail 2 | PASS |
| P136 | Collision 44 Right arm rail 3 | PASS |
| P137 | Collision 45 tie rod | PASS |
| P138 | Collision 46 center strut | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Left rear leg / rail | brace the seat | PASS | The flared rear leg joins the continuous end frame beneath the two rear planks. |
| J002 | Left rolled arm / back upright | tie the arm into the back | PASS | The terminal meets the casting near 626 to 650 mm height. The third back plank ends inside this junction. |
| J003 | Left post / frame | carry the front of the arm | PASS | A broad root intersects the front leg around the seat bend. |
| J004 | Left post / front curl | support the rolled end | PASS | The curl fits onto the post over a band at about 553 to 564 mm. Close views show a stepped seam with no open gap. |
| J005 | Left upper scroll / arm | brace the arm | PASS | The curved rib joins the underside near its rear third. |
| J006 | Left upper scroll / frame | close the scroll root | PASS | The casting meets the frame. Contacts at the second seat and second back planks fall within the outermost 2.5 mm of their ends. |
| J007 | Left lower scroll / front leg | carry the rod load forward | PASS | The lower scroll joins the front casting below the seat. |
| J008 | Left lower scroll / rear leg | carry the rod load aft | PASS | The rear return engages the leg above its foot. |
| J009 | Left seat bearer / frame, rear leg and lower scroll | support the planks | PASS | The inner flange connects to all three iron members. |
| J010 | Left back bearer / upright | support the back rails | PASS | The inclined return meets the upright behind the boards. |
| J011 | Left front leg / front plate | spread the load | PASS | The flared base seats 8 mm into the footplate with both anchor holes clear. |
| J012 | Left rear leg / rear plate | spread the load | PASS | The rear leg enters the plate from above and ends 6 mm clear of the floor. |
| J013 | Left front plate / floor | establish contact | PASS | The entire net bottom face lies at the base plane. |
| J014 | Left rear plate / floor | establish contact | PASS | The entire net bottom face lies at the same height as the front. |
| J015 | Left rod boss / lower scroll | reinforce the socket | PASS | A thickened ring centers the tie on the brace at 275 mm. |
| J016 | Left rod / boss and scroll | join the end frames | PASS | The rod penetrates the boss and scroll and projects 2 mm beyond the boss into its cap. |
| J017 | Left cap / rod and boss | secure the tie | PASS | The terminal overlaps the rod by 4 mm and returns onto the boss. |
| J018 | Right rear leg / rail | brace the seat | PASS | The flared rear leg joins the continuous end frame beneath the two rear planks. |
| J019 | Right rolled arm / back upright | tie the arm into the back | PASS | The terminal meets the casting near 626 to 650 mm height. The third back plank ends inside this junction. |
| J020 | Right post / frame | carry the front of the arm | PASS | A broad root intersects the front leg around the seat bend. |
| J021 | Right post / front curl | support the rolled end | PASS | The curl fits onto the post over a band at about 553 to 564 mm. Close views show a stepped seam with no open gap. |
| J022 | Right upper scroll / arm | brace the arm | PASS | The curved rib joins the underside near its rear third. |
| J023 | Right upper scroll / frame | close the scroll root | PASS | The casting meets the frame. Contacts at the second seat and second back planks fall within the outermost 2.5 mm of their ends. |
| J024 | Right lower scroll / front leg | carry the rod load forward | PASS | The lower scroll joins the front casting below the seat. |
| J025 | Right lower scroll / rear leg | carry the rod load aft | PASS | The rear return engages the leg above its foot. |
| J026 | Right seat bearer / frame, rear leg and lower scroll | support the planks | PASS | The inner flange connects to all three iron members. |
| J027 | Right back bearer / upright | support the back rails | PASS | The inclined return meets the upright behind the boards. |
| J028 | Right front leg / front plate | spread the load | PASS | The flared base seats 8 mm into the footplate with both anchor holes clear. |
| J029 | Right rear leg / rear plate | spread the load | PASS | The rear leg enters the plate from above and ends 6 mm clear of the floor. |
| J030 | Right front plate / floor | establish contact | PASS | The entire net bottom face lies at the base plane. |
| J031 | Right rear plate / floor | establish contact | PASS | The entire net bottom face lies at the same height as the front. |
| J032 | Right rod boss / lower scroll | reinforce the socket | PASS | A thickened ring centers the tie on the brace at 275 mm. |
| J033 | Right rod / boss and scroll | join the end frames | PASS | The rod penetrates the boss and scroll and projects 2 mm beyond the boss into its cap. |
| J034 | Right cap / rod and boss | secure the tie | PASS | The terminal overlaps the rod by 4 mm and returns onto the boss. |
| J035 | Seat plank 1 / left frame | locate the end | PASS | The board end seats behind the inner lip at about 686 mm from center and stops at 693 mm. |
| J036 | Seat plank 1 / right frame | locate the end | PASS | The board end seats behind the inner lip at about 686 mm from center and stops at 693 mm. |
| J037 | Seat plank 2 / left frame | locate the end | PASS | The board end seats behind the inner lip at about 686 mm from center and stops at 693 mm. |
| J038 | Seat plank 2 / right frame | locate the end | PASS | The board end seats behind the inner lip at about 686 mm from center and stops at 693 mm. |
| J039 | Seat plank 3 / left frame | locate the end | PASS | The board end seats behind the inner lip at about 686 mm from center and stops at 693 mm. |
| J040 | Seat plank 3 / right frame | locate the end | PASS | The board end seats behind the inner lip at about 686 mm from center and stops at 693 mm. |
| J041 | Seat plank 4 / left frame | locate the end | PASS | The board end seats behind the inner lip at about 686 mm from center and stops at 693 mm. |
| J042 | Seat plank 4 / right frame | locate the end | PASS | The board end seats behind the inner lip at about 686 mm from center and stops at 693 mm. |
| J043 | Seat plank 5 / left frame | locate the end | PASS | The board end seats behind the inner lip at about 686 mm from center and stops at 693 mm. |
| J044 | Seat plank 5 / right frame | locate the end | PASS | The board end seats behind the inner lip at about 686 mm from center and stops at 693 mm. |
| J045 | Seat plank 1 left dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J046 | Seat plank 1 left shank / plank / left bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J047 | Seat plank 1 center dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J048 | Seat plank 1 center shank / plank / center bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J049 | Seat plank 1 right dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J050 | Seat plank 1 right shank / plank / right bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J051 | Seat plank 2 left dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J052 | Seat plank 2 left shank / plank / left bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J053 | Seat plank 2 center dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J054 | Seat plank 2 center shank / plank / center bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J055 | Seat plank 2 right dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J056 | Seat plank 2 right shank / plank / right bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J057 | Seat plank 3 left dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J058 | Seat plank 3 left shank / plank / left bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J059 | Seat plank 3 center dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J060 | Seat plank 3 center shank / plank / center bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J061 | Seat plank 3 right dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J062 | Seat plank 3 right shank / plank / right bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J063 | Seat plank 4 left dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J064 | Seat plank 4 left shank / plank / left bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J065 | Seat plank 4 center dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J066 | Seat plank 4 center shank / plank / center bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J067 | Seat plank 4 right dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J068 | Seat plank 4 right shank / plank / right bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J069 | Seat plank 5 left dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J070 | Seat plank 5 left shank / plank / left bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J071 | Seat plank 5 center dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J072 | Seat plank 5 center shank / plank / center bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J073 | Seat plank 5 right dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J074 | Seat plank 5 right shank / plank / right bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J075 | Back plank 1 / left frame | locate the end | PASS | The board end seats behind the inner lip at about 686 mm from center and stops at 693 mm. |
| J076 | Back plank 1 / right frame | locate the end | PASS | The board end seats behind the inner lip at about 686 mm from center and stops at 693 mm. |
| J077 | Back plank 2 / left frame | locate the end | PASS | The board end seats behind the inner lip at about 686 mm from center and stops at 693 mm. |
| J078 | Back plank 2 / right frame | locate the end | PASS | The board end seats behind the inner lip at about 686 mm from center and stops at 693 mm. |
| J079 | Back plank 3 / left frame | locate the end | PASS | The board end seats behind the inner lip at about 686 mm from center and stops at 693 mm. |
| J080 | Back plank 3 / right frame | locate the end | PASS | The board end seats behind the inner lip at about 686 mm from center and stops at 693 mm. |
| J081 | Back plank 4 / left frame | locate the end | PASS | The board end seats behind the inner lip at about 686 mm from center and stops at 693 mm. |
| J082 | Back plank 4 / right frame | locate the end | PASS | The board end seats behind the inner lip at about 686 mm from center and stops at 693 mm. |
| J083 | Back plank 1 left dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J084 | Back plank 1 left shank / plank / left bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J085 | Back plank 1 center dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J086 | Back plank 1 center shank / plank / center bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J087 | Back plank 1 right dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J088 | Back plank 1 right shank / plank / right bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J089 | Back plank 2 left dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J090 | Back plank 2 left shank / plank / left bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J091 | Back plank 2 center dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J092 | Back plank 2 center shank / plank / center bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J093 | Back plank 2 right dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J094 | Back plank 2 right shank / plank / right bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J095 | Back plank 3 left dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J096 | Back plank 3 left shank / plank / left bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J097 | Back plank 3 center dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J098 | Back plank 3 center shank / plank / center bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J099 | Back plank 3 right dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J100 | Back plank 3 right shank / plank / right bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J101 | Back plank 4 left dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J102 | Back plank 4 left shank / plank / left bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J103 | Back plank 4 center dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J104 | Back plank 4 center shank / plank / center bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J105 | Back plank 4 right dome / plank and shank | retain the face | PASS | The head seats about 1 mm into the wood and overlaps its shank by 2 mm. |
| J106 | Back plank 4 right shank / plank / right bearer | clamp the board | PASS | The shank crosses the full board and metal support and emerges on the far side in both meshes. |
| J107 | Center back strap / seat strap | close the bend | PASS | The two straps overlap over a 37 mm span at the turn. |
| J108 | Center strut / seat strap | carry midspan load | PASS | The flared head engages the strap between the two middle bolt positions. |
| J109 | Center strut / through rod | transfer load to the end scrolls | PASS | The lower boss surrounds the rod at midspan. |
| J110 | Collision seat / transitioned back | follow the plank envelope | PASS | Five convex pieces join along the slope changes and bridge the board gaps. |
| J111 | Left front collision plate / floor and leg | keep the bench grounded | PASS | The proxy foot reaches zero, overlaps the first leg section and carries the chain of five pieces to the seat. |
| J112 | Left rear collision plate / floor and leg | keep the bench grounded | PASS | The proxy foot reaches zero, overlaps the first leg section and carries the chain of four pieces to the seat. |
| J113 | Left collision post / curl / arm / back | follow the arm | PASS | The segments meet from the front frame up to the rolled end and along the arm to the back. |
| J114 | Right front collision plate / floor and leg | keep the bench grounded | PASS | The proxy foot reaches zero, overlaps the first leg section and carries the chain of five pieces to the seat. |
| J115 | Right rear collision plate / floor and leg | keep the bench grounded | PASS | The proxy foot reaches zero, overlaps the first leg section and carries the chain of four pieces to the seat. |
| J116 | Right collision post / curl / arm / back | follow the arm | PASS | The segments meet from the front frame up to the rolled end and along the arm to the back. |
| J117 | Collision crossbar / center link / seat | represent the underframe | PASS | The link joins the horizontal bar to the seat. Fine scrollwork is omitted from the simplified envelope. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

鋳物の腕と渦巻きを約9度刻みで曲げ、端部と脚板の角を丸めた。木目は各板に沿って通した。腕の支柱、前の巻き、4枚の脚板を含めて衝突形状を47個の凸体で取り直し、接地を再確認した。
