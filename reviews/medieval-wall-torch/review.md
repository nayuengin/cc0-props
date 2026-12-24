# Independent Adversarial 3D Review — `medieval-wall-torch`

- **Final Verdict**: **PASS** (Round 3)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=4`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=4`, `S3=0`
- **Blind Identification**: Wall-mounted medieval torch: concave diamond iron backplate with bolts, two bracket arms gripping a leaning knobbly dark-wood shaft, and an iron claw basket holding a lit flame. Purpose (castle/dungeon wall light) was recognised immediately, but the flame itself read as a solid cream-yellow shard.
- **Summary**: Structure, joints, normals and FBX/GLB scale are sound and the prop is instantly recognisable. It is rejected on quality: a faceted plastic-looking flame, unreadable iron and cloth materials, polygonal round ironwork, and LOD1 losing the wall bolts.

### Structural Review

- **fastening**: PASS - Plate, feet, arms, rings and shaft are connected by bolts, rivets and full clamp rings with measurable overlap at every joint.
- **load_path**: PASS - Flame/cup/shaft -> two closed rings -> arms -> riveted feet -> backplate -> wall bolts is continuous in both sections.
- **stability**: PASS - Wall-mounted prop; lowest point is the backplate tip at z = 0, so floor stability does not apply.
- **material_grain_direction**: PASS - Shaft grain runs lengthwise, but its band edges are serrated at macro range (F02).

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Diamond backplate | PASS |
| P02 | Square-headed wall bolts (x4) - missing in LOD1 | FAIL |
| P03 | Bracket foot plates and rivets (upper/lower) | PASS |
| P04 | Bracket arms (upper/lower) | PASS |
| P05 | Bracket rings (upper/lower) - polygonal rims | FAIL |
| P06 | Oak shaft - kinked outline, serrated grain | FAIL |
| P07 | Butt ferrule - polygonal rim | FAIL |
| P08 | Ember cup / shaft socket | PASS |
| P09 | Basket claws (x6) | PASS |
| P10 | Pitch-soaked cloth - reads as wood | FAIL |
| P11 | Flame core and licks | FAIL |
| P12 | Forged-iron material (all metal parts) | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Backplate <-> wall (4 square bolts) | fastener | PASS | Bolt heads seated 3 mm into the 7 mm plate in LOD0/GLB; lost in LOD1 (see F04). |
| J02 | Bracket feet <-> backplate | fastener | PASS | Two rivets per foot; foot overlaps plate face by 1.5 mm. |
| J03 | Bracket arms <-> bracket feet | weld | PASS | Arm end embedded about 2.5 mm into the foot plate. |
| J04 | Bracket arms <-> bracket rings | weld | PASS | Arm root overlaps the ring wall by about 5.5 mm on both brackets. |
| J05 | Bracket rings <-> oak shaft | clamp | PASS | Full closed rings wrap the shaft; ring wall visible on both sides in section. |
| J06 | Oak shaft <-> ember cup | socket | PASS | Shaft enters the cup socket by about 38 mm. |
| J07 | Butt ferrule <-> oak shaft | ferrule | PASS | About 27 mm sleeve overlap. |
| J08 | Basket claws <-> ember cup | weld | PASS | Claws rooted along the cup wall, no floating tips at the base. |
| J09 | Pitch cloth <-> cup, flame <-> cloth | seating | PASS | Cloth packed into the cup and flame root overlaps it by about 30 mm, but the cut lower rim of the flame is exposed (F01). |

### Findings

- **F01 [S2]** — `Flame core and two licks - 01 hero, 02 Front/Left/Right/Top, 06 all panels`
  - *Observed*: The flame is an opaque closed shell in nearly uniform pale cream-yellow with clearly straight polygon segments along both silhouette edges. The two orange licks read as flat slivers pasted onto the core, and the core's lower rim is a hard polygonal edge sitting over the cloth instead of emerging from it.
  - *Impact*: The flame is the focal point and purpose of the prop, yet it reads as a painted plastic shard and fails close-up inspection.
  - *Fix*: Rebuild the flame with a smoother S-curve silhouette (more rings and sides), branch the licks out of the core with tapered roots, drive a vertical colour ramp (deep orange base -> yellow -> pale tip) at moderated emission, and sink the flame root into the cloth so no cut rim shows. Pay for it by removing hidden inner faces and simplifying rivets.
- **F02 [S2]** — `Ironwork, cloth and shaft texture - 04 Macros 1-4, 01 hero`
  - *Observed*: Backplate, feet, arms and rings are smooth uniform mid-grey with only faint edge shading: no hammer marks, scale, roughness variation or edge wear. Rivet heads are irregular low-poly nubs, the pitch-soaked cloth reads as a turned brown wooden collar, and shaft grain bands have serrated zig-zag edges (512 px atlas).
  - *Impact*: Material identity rests only on grey versus brown; the forged-iron and tarred-cloth story is not visible and the metal looks like grey plastic at VR distance.
  - *Fix*: Add low-amplitude hammered height/normal and roughness break-up with darker recesses and lightly burnished edges to all iron; give the cloth visible wrapped strips with frayed edges and a tar sheen; smooth the grain function so bands are not stair-stepped and raise the atlas to 1024 px.
- **F03 [S2]** — `Bracket rings, butt ferrule, shaft outline - 04 Macros 1/2/3/4, 02 Left/Right, 05 left`
  - *Observed*: Both bracket rings and the butt ferrule show distinct straight segments and corner points on their rims, and the shaft outline has abrupt angular kinks, including a step at mid-shaft visible in the side views and the section.
  - *Impact*: Round forged ironwork and the turned shaft expose low-poly construction on prominent silhouettes.
  - *Fix*: Raise the visible outer rims of rings and ferrule to about 20-24 segments (drop hidden inner detail to compensate) and spread shaft bumps over several loops so they read as intentional knots instead of kinks.
- **F04 [S2]** — `LOD1 backplate - 06 Re-import LOD1 panel versus FBX and GLB panels`
  - *Observed*: The square-headed wall bolts present on the plate in the FBX and GLB re-imports are absent in the LOD1 re-import; the LOD1 plate renders as a bare sheet (1382 versus 1982 tris).
  - *Impact*: LOD parity breaks: the only visible wall fixing pops off at the LOD switch and the lighter mesh looks unfastened.
  - *Fix*: Exclude the bolts (and bracket rivets) from small-part removal or bake them into the LOD1 plate as raised pyramids, and take the reduction from the shaft, cup and rings instead.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=3`
- **Blind Identification**: A wall-mounted medieval torch: an orange and yellow flame in an iron claw basket on a leaning wooden shaft, held by two ring brackets on a pointed diamond-shaped iron backplate with square bolts. Its purpose as a castle or dungeon light was clear at once, but the dark spots on the iron looked like animal print.
- **Summary**: The flame, round ironwork and shaft from round 1 are fixed, and every joint overlaps properly. It is still rejected because the iron is covered in evenly spread, flat dark spots that look like animal print and hide the wall bolts, so the LOD1 bolt fix could not be fully confirmed.

### Structural Review

- **fastening**: PASS - Bolts, rivets, arms and closed rings all overlap the parts they hold.
- **load_path**: PASS - Flame, cup and shaft -> two rings -> arms -> riveted feet -> backplate -> wall bolts is continuous.
- **stability**: PASS - Wall-mounted, so floor stability does not apply; the lowest point is the backplate tip at z = 0.
- **material_grain_direction**: PASS - The shaft grain runs lengthwise, and its bands are no longer serrated.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | torch_backplate (shape) | PASS |
| P02 | torch_wall_head_anchor_0 to 3 (wall bolts, LOD0) | PASS |
| P03 | Bracket feet and peened rivet heads | PASS |
| P04 | Bracket arms | PASS |
| P05 | Bracket rings | PASS |
| P06 | torch_oak_shaft | PASS |
| P07 | torch_butt_ferrule | PASS |
| P08 | torch_ember_cup | PASS |
| P09 | torch_basket_claw_0 to 4 | PASS |
| P10 | torch_pitch_cloth | PASS |
| P11 | torch_flame_core and flame licks | PASS |
| P12 | Forged-iron material (all iron parts) | FAIL |
| P13 | LOD1 re-import (overall shape matches; only the left wall bolt could be confirmed) | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | torch_backplate <-> wall bolts | fastener | PASS | The bolt heads seat 3 mm into the plate in LOD0. In LOD1 only the left bolt can be made out in 06; see F01. |
| J02 | Bracket feet <-> torch_backplate | fastener | PASS | Each foot overlaps the plate by 1.5 mm and has two rivets. |
| J03 | Bracket arms <-> bracket feet | weld | PASS | The arm ends seat 2.5 mm into the feet. |
| J04 | Bracket arms <-> bracket rings | weld | PASS | The arms overlap the ring walls by about 5.5 mm on both brackets. |
| J05 | Bracket rings <-> torch_oak_shaft | clamp | PASS | Closed rings wrap the shaft and appear on both sides of it in the section. |
| J06 | torch_oak_shaft <-> torch_ember_cup | socket | PASS | The section shows the shaft running well into the cup socket. |
| J07 | torch_butt_ferrule <-> torch_oak_shaft | ferrule | PASS | The ferrule covers the lower end of the shaft by almost 30 mm. |
| J08 | Basket claws <-> torch_ember_cup | weld | PASS | The claws are rooted on the cup wall, and none float. |
| J09 | torch_pitch_cloth <-> torch_ember_cup, torch_flame_core <-> torch_pitch_cloth | seating | PASS | The cloth is packed into the cup, and the flame root sinks about 33 mm into the cloth, so no cut rim shows. |

### Findings

- **F01 [S2]** — `All iron parts: backplate, feet, arms, rings, ferrule and cup (01, 02 Front and Back, 04 Macros 1 to 4, 06)`
  - *Observed*: The iron is covered in dark, soft-edged round spots of similar size, spread evenly over every part. Up close they have no lit or shaded side, so they look painted on and not like hammer dents. The metal between them shows almost no sheen.
  - *Impact*: The largest surface reads as leopard print or spotted stone instead of forged iron, so round 1 F02 is only partly fixed. The spots also hide the wall bolts in 06, where only the left bolt can be made out in LOD1, so the fix for round 1 F04 cannot be fully confirmed.
  - *Fix*: Take the dark spots out of the albedo. Put shallow dents of varied size into the normal map, with small roughness changes, so that they catch light on one side, and keep the light edge wear. Then add a LOD1 close-up of the backplate that shows all four bolts.
- **F02 [S3]** — `torch_pitch_cloth (01, 02 Front)`
  - *Observed*: The cloth now shows horizontal wraps, but its brown is close to that of the shaft, and no close-up shows it.
  - *Impact*: At a distance it can still be mistaken for wood.
  - *Fix*: Optional: make the cloth darker and glossier with a few frayed ends, and add a close-up of the basket.
- **F03 [S3]** — `torch_flame_lick_0 (01, 06)`
  - *Observed*: The right lick has a hard dark-orange edge where it crosses the yellow core.
  - *Impact*: It looks slightly like a separate petal, although the flame as a whole now reads well.
  - *Fix*: Optional: fade the colour of the lick into the core along that edge.
- **F04 [S3]** — `torch_backplate outline (01, 04 Macro 2) and rivet heads (04 Macros 3 and 4)`
  - *Observed*: Each concave side of the plate is made of a few straight segments with clear corners, and the rivet heads have lumpy outlines with streaky texture.
  - *Impact*: Slightly crude at close range; it can still pass as hand-cut iron.
  - *Fix*: Optional: add two or three points to each side of the plate, and even out the rivet heads.

## Round 3 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=4`
- **Blind Identification**: A wall-mounted medieval torch: an orange and yellow flame in an iron claw basket on a leaning dark wooden shaft, held by two ring brackets on a pointed diamond-shaped iron backplate with square bolts. Its purpose as a castle or dungeon light was clear at once, and the backplate looked like dark, worn iron. The request had already given the prop name and the round 2 findings, so this was not a fully blind test.
- **Summary**: The round 2 S2 is resolved: the iron now shows irregular dents that catch the light instead of flat dark spots, and all four wall bolts can be made out in LOD1. Joints, load path, normals and exports are sound, and the four remaining findings are optional polish.

### Structural Review

- **fastening**: PASS - Bolts, rivets, arms and closed rings all overlap the parts they hold.
- **load_path**: PASS - Flame, cup and shaft -> two rings -> arms -> riveted feet -> backplate -> wall bolts is continuous. If the shaft slipped, the wider cup socket would stop on the upper ring.
- **stability**: PASS - Wall-mounted, so floor stability does not apply; the lowest point is the backplate tip at z = 0.
- **material_grain_direction**: PASS - The shaft grain runs lengthwise.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | torch_backplate | PASS |
| P02 | torch_wall_head_anchor_0 to 3 (wall bolts) | PASS |
| P03 | Bracket feet and peened rivet heads | PASS |
| P04 | Bracket arms | PASS |
| P05 | Bracket rings | PASS |
| P06 | torch_oak_shaft | PASS |
| P07 | torch_butt_ferrule | PASS |
| P08 | torch_ember_cup | PASS |
| P09 | torch_basket_claw_0 to 4 (no close-up; judged from 01, 02 and metrics) | PASS |
| P10 | torch_pitch_cloth (no close-up; judged from 01, 02 and 05) | PASS |
| P11 | torch_flame_core, torch_flame_lick_0 and torch_flame_lick_1 | PASS |
| P12 | Forged-iron material (all iron parts) | PASS |
| P13 | FBX, LOD1 and GLB re-imports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | torch_backplate <-> wall bolts | fastener | PASS | The bolt heads seat 3 mm into the plate. With the dark spots gone, all four bolts can also be made out on the LOD1 plate in 06, though each is only a few pixels wide. |
| J02 | Bracket feet <-> torch_backplate | fastener | PASS | Each foot overlaps the plate by 1.5 mm and has two rivets. |
| J03 | Bracket arms <-> bracket feet | weld | PASS | The arm ends seat 2.5 mm into the feet. |
| J04 | Bracket arms <-> bracket rings | weld | PASS | The arms overlap the rings by about 5.5 mm on both brackets, and Macros 3 and 4 show no gap. |
| J05 | Bracket rings <-> torch_oak_shaft | clamp | PASS | The rings appear on both sides of the shaft in the section. Their mesh counts (70 vertices, 140 triangles) match a closed ring with a real through-hole. |
| J06 | torch_oak_shaft <-> torch_ember_cup | socket | PASS | The section shows the shaft running well into the cup socket. It also shows an enclosed space under the cloth, which cannot be seen from outside. |
| J07 | torch_butt_ferrule <-> torch_oak_shaft | ferrule | PASS | The ferrule covers the lower end of the shaft by about 29 mm. |
| J08 | Basket claws <-> torch_ember_cup | weld | PASS | The claws are rooted on the cup wall in 01 and 02, and none float. No macro shows the roots. |
| J09 | torch_pitch_cloth <-> torch_ember_cup, torch_flame_core <-> torch_pitch_cloth | seating | PASS | The cloth fills the cup rim in the section, and the flame root sinks about 33 mm into the cloth. |

### Findings

- **F01 [S3]** — `Bracket rings and torch_butt_ferrule (04 Macros 1, 3 and 4)`
  - *Observed*: The round 2 S2 is resolved: the dark spots are gone, and the plate, arms and feet show irregular dents with a lit side and a shaded side. The rings and ferrule, however, are an even mid-grey with few dents and no clear highlight.
  - *Impact*: Up close they look smoother than the hand-forged plate, a little like painted metal. They still read clearly as metal next to the wood.
  - *Fix*: Optional: carry smaller dents and some roughness variation onto the rings and ferrule.
- **F02 [S3]** — `torch_pitch_cloth and the basket (01, 02 Front)`
  - *Observed*: Unchanged from round 2: the wraps are a brown close to that of the shaft, and no close-up shows the basket.
  - *Impact*: At a distance the cloth can be mistaken for wood, and the claw roots could only be judged from the wider views and the metrics.
  - *Fix*: Optional: make the cloth darker and glossier with a few frayed ends, and add a close-up of the basket.
- **F03 [S3]** — `torch_flame_lick_0 and torch_flame_lick_1 (01, 02 Left and Right, 06)`
  - *Observed*: The licks still have a hard dark-orange edge where they cross the yellow core.
  - *Impact*: They look slightly like separate petals, although the flame as a whole reads well.
  - *Fix*: Optional: fade the colour of the licks into the core along that edge.
- **F04 [S3]** — `torch_backplate outline (02 Back, 04 Macro 2) and rivet heads (04 Macros 3 and 4)`
  - *Observed*: Little changed from round 2: each concave side of the plate is made of a few straight segments with clear corners, and the rivet heads are slightly lumpy.
  - *Impact*: Slightly crude at close range, but it passes as chisel-cut iron and the silhouette stays strong.
  - *Fix*: Optional: add two or three points to each side of the plate, and even out the rivet heads.
