# Independent Adversarial 3D Review — `desk-fan-retro`

- **Final Verdict**: **PASS** (Round 3)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=3`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=1`, `S2=4`, `S3=1`
- **Blind Identification**: A retro desk fan: chrome wire guard, four brass-coloured blades, sage-green motor housing and stand, and a round base with one red and three cream push buttons.
- **Summary**: The fan is recognisable and stands firmly, but its guard is attached to the motor housing by bare wire ends with no mounting hardware (S1). It is also rejected for four S2 defects: a black wire section, noisy blades that do not read as brass, faceted main curves and a degraded LOD1 guard.

### Structural Review

- **fastening**: FAIL - The guard has no mounting hardware where it meets the motor housing.
- **load_path**: FAIL - The guard, rim and medallion are carried only by bare wire ends at the housing edge.
- **stability**: PASS - Stability margin is 0.066 m.
- **material_grain_direction**: N/A - Metal, enamel, rubber and plastic only.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | rubber_ring | PASS |
| P02 | cast_base | FAIL |
| P03 | neck_column | PASS |
| P04 | pivot_knuckle, pivot_ears, thumb_screw and pivot_nut | PASS |
| P05 | button_deck and speed buttons | PASS |
| P06 | motor_housing | FAIL |
| P07 | oscillation_knob | PASS |
| P08 | fan_blades | FAIL |
| P09 | spinner_hub and motor_shaft | PASS |
| P10 | guard_wires | FAIL |
| P11 | guard_rim | PASS |
| P12 | medallion_plate and medallion_badge | PASS |
| P13 | mains_inlet | PASS |
| P14 | LOD1 re-import | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | rubber_ring <-> ground | grounding | PASS | The ring sits at z=0 with a continuous contact line in Macro 4. |
| J02 | cast_base <-> rubber_ring | seated ring | PASS | 3.5 mm overlap. |
| J03 | cast_base <-> neck_column | socket | PASS | The neck runs about 24 mm into the base through a modelled collar. |
| J04 | pivot_knuckle <-> pivot_ears <-> thumb_screw and pivot_nut | clamped tilt pivot | PASS | The ears grip the knuckle. Screw and nut each seat 1.5 mm into the ears; no through-bolt is modelled, but nothing looks open. |
| J05 | pivot_ears <-> motor_housing | seated joint | PASS | The ears run well into the underside of the housing. |
| J06 | motor_housing <-> motor_shaft <-> spinner_hub | shaft | PASS | The shaft overlaps both the housing and the hub, and the section confirms it. |
| J07 | spinner_hub <-> fan_blades | blade root | PASS | The blade roots enter the hub in Macro 1. |
| J08 | guard_wires (front) <-> medallion_plate | socket | PASS | Each front spoke enters the edge of the plate. |
| J09 | guard_wires <-> guard_rim | welded wire | PASS | The spokes reach the rim with no visible free ends. |
| J10 | guard_wires (rear) <-> motor_housing | guard mounting | FAIL | Bare wire ends land on the front edge of the housing with no ring, lug, clip or screw. See F01. |
| J11 | button_deck <-> speed buttons | seated buttons | PASS | The buttons start below the deck surface and are separated by real gaps. |

### Findings

- **F01 [S1]** — `Rear guard spokes where they meet motor_housing (04 Macro 1 lower right, 02 Left and Right)`
  - *Observed*: The rear spokes drop from the rear ring to the front edge of the housing and simply stop there. In Macro 1 one spoke shows a bare, blunt end on the housing face. No mounting ring, lug, clip or screw is visible, and the part list contains none.
  - *Impact*: The whole guard, rim and medallion hang from unfitted wire ends. A real guard would fall off, and the bare ends are visible through the front.
  - *Fix*: Add a mounting ring on the front of the motor housing, or at least three lugs with screw heads. Run every rear spoke at least 2 mm into it so that no blunt end is visible, and add a close-up of this joint.
- **F02 [S2]** — `Outer section of one front spoke, upper left in the hero view (01, 02 Top, all three panels of 06)`
  - *Observed*: One wire section is solid black while the rest of the guard is chrome. The normals view is blue there, so this looks like a failed bake or UV island and not an inverted face.
  - *Impact*: It is an obvious texture error in the main view, and it is present in FBX, LOD1 and GLB.
  - *Fix*: Find the UV island of that wire section, fix its overlap, zero area or missing margin, and re-bake. Check that the albedo, metallic and AO maps have no black patch there, and inspect every other wire island.
- **F03 [S2]** — `fan_blades (01, 02 Front and Back, 04 Macro 1 and Macro 2, 06)`
  - *Observed*: The blades carry a coarse, even speckle in the wide views and look like flat khaki with pits up close. They have almost no metallic reflection and do not match the smoother brass hub beside them.
  - *Impact*: The most prominent feature reads as cork, sandpaper or glitter paint instead of brass. The noise is uniform and has no physical cause.
  - *Fix*: Remove the high-frequency noise from the albedo, roughness and normal maps. Use a clean brass with smooth roughness variation and, at most, faint radial brushing, and match it to the hub.
- **F04 [S2]** — `Base outline, motor housing outline and guard profile (04 Macros 1 to 4, 02 Left and Right)`
  - *Observed*: Straight segments and corners are visible on the base rim and rubber ring, on the lower outline of the motor housing, on the inner guard ring, on the thumbscrew and on the medallion disc. From the side, the front guard bulge is only a few straight lines.
  - *Impact*: These are the main curves of a rounded retro design, and up close they look low-poly.
  - *Fix*: Add segments to the base rim, housing outline and guard profile first. The prop is at 4968 of 5000 triangles, so free some by using fewer sides on thin wires and removing hidden faces.
- **F05 [S2]** — `LOD1 re-import (06, middle panel)`
  - *Observed*: The chrome rim picks up brown and gold patches, more wire sections turn dark, and the wires on the left look broken into dashes.
  - *Impact*: The guard visibly degrades when the LOD switches.
  - *Fix*: Do not run edge-collapse decimation on the guard. Build its LOD1 with fewer wire sides or fewer whole rings and keep the UVs on their chrome islands. Then compare LOD0 and LOD1 again.
- **F06 [S3]** — `mains_inlet (02 Back and Right, 01)`
  - *Observed*: The inlet looks like a plain black block at the back of the base. No contact pins or cord are visible.
  - *Impact*: It is hard to recognise as a power socket, but it is small and at the rear.
  - *Fix*: Optional: add visible pins inside a clearly readable recess, or a short cord with a strain relief.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=3`
- **Blind Identification**: A retro desk fan: chrome wire guard, four gold or brass blades, sage-green motor housing with dark vent slots, a leaning neck, and a round base with one red and three cream push buttons. The purpose was clear at once.
- **Summary**: The guard now bolts to the housing through a real mounting plate, the black wire is gone, LOD1 matches LOD0, and the remaining faceting is minor. It is still rejected for two S2 defects: the blades keep the coarse speckle from round 1, and the middle vent slot on the left of the motor housing is oversized and partly grey.

### Structural Review

- **fastening**: PASS - The guard now bolts to the housing through a mounting plate, and the tilt pivot has a screw and nut.
- **load_path**: PASS - Guard and medallion -> rear spokes -> mounting plate -> housing -> pivot -> neck -> base is continuous.
- **stability**: PASS - Stability margin is 65 mm.
- **material_grain_direction**: N/A - Metal, enamel, rubber and plastic only.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | cast_base_rubber_foot | PASS |
| P02 | neck_column | PASS |
| P03 | pivot_knuckle, pivot_ears, thumb_screw and pivot_nut | PASS |
| P04 | button_deck and speed buttons | PASS |
| P05 | mains_inlet | PASS |
| P06 | motor_housing | FAIL |
| P07 | oscillation_knob | PASS |
| P08 | fan_rotor (blades and hub) | FAIL |
| P09 | motor_shaft | PASS |
| P10 | front spokes and front rings | PASS |
| P11 | rear spokes and rear_ring | PASS |
| P12 | guard_rim | PASS |
| P13 | guard_mount_plate and guard_mount_bolts | PASS |
| P14 | medallion_plate and medallion_badge | PASS |
| P15 | LOD1 re-import | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | cast_base_rubber_foot <-> ground | grounding | PASS | The lowest point is z = 0, and Macro 4 shows a continuous contact line. |
| J02 | cast_base_rubber_foot <-> neck_column | socket | PASS | The neck runs about 24 mm into the base. |
| J03 | pivot_knuckle <-> pivot_ears <-> thumb_screw and pivot_nut | clamped tilt pivot | PASS | The ears grip the knuckle, and the screw and nut each seat 1.5 mm into the ears. |
| J04 | pivot_ears <-> motor_housing | seated joint | PASS | The ears run into the underside of the housing with no visible gap. |
| J05 | motor_housing <-> guard_mount_plate <-> guard_mount_bolts | fastener | PASS | A mounting plate with hex bolt heads now sits against the front of the housing. This fixes round 1 F01. |
| J06 | rear spokes <-> guard_mount_plate | socket | PASS | The rear spokes end about 7 to 8 mm inside the edge of the plate, and no bare ends are exposed in Macro 3. |
| J07 | front spokes <-> medallion_plate | socket | PASS | The front spokes end about 7 mm inside the edge of the plate. |
| J08 | front and rear spokes <-> guard_rim | welded wire | PASS | The spokes reach the rim, and no free ends are visible. |
| J09 | motor_housing <-> motor_shaft <-> fan_rotor hub | shaft | PASS | The shaft overlaps both the housing and the hub, and the section confirms it. |
| J10 | fan_rotor hub <-> blades | blade root | PASS | The blade roots enter the hub in Macro 1. |
| J11 | button_deck <-> speed buttons | seated buttons | PASS | The buttons start below the deck surface, with real gaps between them. |
| J12 | cast_base_rubber_foot <-> mains_inlet | seated block | PASS | The inlet runs about 12 mm into the rear of the base. |

### Findings

- **F01 [S2]** — `Blades of fan_rotor (02 Front, Back, Right and Underside, 04 Macros 1 and 2, all three panels of 06)`
  - *Observed*: The blades still show coarse brown speckle in the wide views. Up close they are smoother than in round 1, but Macro 1 shows faint crease lines, Macro 2 shows a grainy band, and the blades are pale khaki beside a much shinier, deeper gold hub.
  - *Impact*: The most prominent part reads as glitter paint or crumpled foil and not as clean brass. Round 1 F03 is only partly fixed.
  - *Fix*: Remove the remaining fine noise from the blade normal and roughness maps, smooth the blade shading so that no crease lines show, and give the blades the same brass colour and roughness as the hub. Check the result at the image sizes used in 02 and 06 as well as in close-up.
- **F02 [S2]** — `Middle vent slot on the left side of motor_housing (02 Left)`
  - *Observed*: The middle slot looks about three times as tall as the other four, and part of it is dark grey instead of black. The Right view shows five equal slots.
  - *Impact*: It looks like a cutting or baking error on the main body and is visible from a normal side view.
  - *Fix*: Check whether the cut itself is too large or a dark patch is baked beside it. Correct it so that all five slots match the right side, and add a close-up of the left side of the housing.
- **F03 [S3]** — `Lower outline of motor_housing (04 Macro 2), blade edges (04 Macros 1 and 2), rear_ring (04 Macro 2)`
  - *Observed*: Short straight segments are still visible up close. The base, rubber foot and medallion outlines are now smooth.
  - *Impact*: Slightly low-poly at very close range; the wide views look round.
  - *Fix*: Optional: move triangles from hidden faces to the housing outline and the blade edges.
- **F04 [S3]** — `mains_inlet (02 Back and Right)`
  - *Observed*: The inlet is still a plain black block with no visible pins or cord.
  - *Impact*: It is hard to recognise as a power socket, but it is small and at the rear.
  - *Fix*: Optional: add a recess with visible pins, or a short cord with a strain relief.
- **F05 [S3]** — `LOD1 (06, metrics.json)`
  - *Observed*: LOD1 matches LOD0 visually but has 4318 triangles against 4994, a saving of only about 14%.
  - *Impact*: Switching to LOD1 gives little performance benefit.
  - *Fix*: Optional: reduce hidden and small parts further in LOD1 while keeping the guard intact.

## Round 3 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=3`
- **Blind Identification**: A retro desk fan: chrome wire guard, four brass-coloured blades, sage-green motor housing with black vent slots, a leaning neck, and a round base with one red and three cream push buttons. The purpose was clear at once.
- **Summary**: Both blocking defects from round 2 are fixed: the blades are smooth, even brass with no speckle in 02, 04 and 06, and the left side of the housing now shows five equal vent slots, which also read as real recesses in the untextured clay view. The guard, pivot and shaft joints are seated and the three exports match, so only three optional S3 points remain.

### Structural Review

- **fastening**: PASS - The guard bolts to the housing through a mounting plate, and the tilt pivot has a thumb screw and nut.
- **load_path**: PASS - Guard and medallion -> rear spokes -> mounting plate -> housing -> pivot -> neck -> base is continuous.
- **stability**: PASS - Stability margin is 65.4 mm with the centre of mass at z = 175 mm.
- **material_grain_direction**: N/A - Metal, enamel, rubber and plastic only.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | cast_base_rubber_foot | PASS |
| P02 | neck_column | PASS |
| P03 | pivot_knuckle, pivot_ears, thumb_screw and pivot_nut | PASS |
| P04 | button_deck and speed buttons | PASS |
| P05 | mains_inlet | PASS |
| P06 | motor_housing | PASS |
| P07 | oscillation_knob | PASS |
| P08 | fan_rotor (blades and hub) | PASS |
| P09 | motor_shaft | PASS |
| P10 | front spokes and front rings | PASS |
| P11 | rear spokes and rear_ring | PASS |
| P12 | guard_rim | PASS |
| P13 | guard_mount_plate and guard_mount_bolts | PASS |
| P14 | medallion_plate and medallion_badge | PASS |
| P15 | FBX, LOD1 and GLB re-imports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | cast_base_rubber_foot <-> ground | grounding | PASS | The lowest point is z = 0, and Macro 4 shows a continuous contact line. |
| J02 | cast_base_rubber_foot <-> neck_column | socket | PASS | The neck starts at z = 36 mm inside a base that reaches z = 60 mm: 24 mm seated. |
| J03 | neck_column <-> pivot_knuckle | seated joint | PASS | The neck top at z = 175.3 mm runs well into the knuckle, which spans z = 159.5 to 184.5 mm. |
| J04 | pivot_knuckle <-> pivot_ears <-> thumb_screw and pivot_nut | clamped tilt pivot | PASS | The ears hold the knuckle from both sides, and the screw and nut each seat 1.5 mm into the ears. |
| J05 | pivot_ears <-> motor_housing | seated joint | PASS | The ears reach z = 201.5 mm, about 17 mm above the lowest point of the housing, and the second section panel shows them entering it. |
| J06 | motor_housing <-> guard_mount_plate <-> guard_mount_bolts | fastener | PASS | The plate sits against the front of the housing with four hex bolt heads. No gap is visible in Macro 3. |
| J07 | rear spokes <-> guard_mount_plate | socket | PASS | The rear spokes end about 7 mm inside the edge of the plate, and no bare ends are exposed in Macro 3. |
| J08 | front spokes <-> medallion_plate | socket | PASS | The front spokes end about 7 to 8 mm inside the edge of the plate. |
| J09 | front and rear spokes <-> guard_rim | welded wire | PASS | The outer ends of the spokes reach the rim, and no free ends are visible. |
| J10 | motor_housing <-> motor_shaft <-> fan_rotor hub | shaft | PASS | The shaft overlaps both the housing and the hub, and the first section panel confirms it. |
| J11 | fan_rotor hub <-> blades | blade root | PASS | The blade roots enter the hub in Macros 1 and 3. |
| J12 | fan_rotor <-> guard wires | running clearance | PASS | No blade touches a front or rear wire in the Right, Left and Top views. |
| J13 | button_deck <-> speed buttons | seated buttons | PASS | The buttons start below the deck surface, with real gaps between them. |
| J14 | cast_base_rubber_foot <-> button_deck | seated block | PASS | The deck sinks into the base, and no gap is visible along its lower edge in Macro 4. |
| J15 | cast_base_rubber_foot <-> mains_inlet | seated block | PASS | The inlet runs about 12 mm into the rear of the base. |
| J16 | motor_housing <-> oscillation_knob | stem seating | PASS | The first section panel shows the knob stem entering the top of the housing. |

### Findings

- **F01 [S3]** — `Lower outline of motor_housing, blade edges and rear_ring (04 Macros 1 and 2), flare of the base (04 Macro 4)`
  - *Observed*: Straight segments are still visible up close, most clearly along the underside of the housing in Macro 2. In Macro 4 the flare of the base is two straight slopes that meet at a visible corner.
  - *Impact*: Slightly low-poly at very close range; in the hero and the wide views the housing and blades look round.
  - *Fix*: Optional: move triangles from hidden faces to the housing profile, the blade edges and the base flare.
- **F02 [S3]** — `mains_inlet (02 Back and Right)`
  - *Observed*: The inlet is still a small black block with no visible pins or cord.
  - *Impact*: It is hard to recognise as a power socket, but it is small and at the rear.
  - *Fix*: Optional: add visible pins in a recess, or a short cord with a strain relief.
- **F03 [S3]** — `LOD1 (06, metrics.json)`
  - *Observed*: LOD1 has 4316 triangles against 4992, a saving of about 14%. It matches LOD0 visually, and its vertex and triangle counts fit the same topology, so no spoke or ring is missing.
  - *Impact*: Switching to LOD1 gives little performance benefit.
  - *Fix*: Optional: reduce hidden and small parts further in LOD1 while keeping the guard intact.
