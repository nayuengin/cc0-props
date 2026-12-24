# Independent Adversarial 3D Review — `espresso-machine-compact`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=6`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=3`, `S3=3`
- **Blind Identification**: A compact home espresso machine in stainless steel: gauge, three lamps and three toggles on a black fascia, a wooden-handled portafilter with two spouts above a slotted drip tray, a steam wand on the right and a cup rail on top.
- **Summary**: The machine is instantly recognisable and its joints, drip tray and wand are soundly built. Rejected for three S2 defects: a false crease across both flat side panels, a blurred and faceted walnut handle, and an LOD1 that visibly differs from LOD0.

### Structural Review

- **fastening**: PASS - Every load-bearing joint overlaps or is seated; nothing is only stuck to a surface.
- **load_path**: PASS - Head and group load runs through the column into the base and four feet.
- **stability**: PASS - Stability margin is 0.098 m.
- **material_grain_direction**: N/A - Metal appliance; the one wooden part is covered by F02.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | column_and_head | FAIL |
| P02 | base_housing | PASS |
| P03 | drip_tray_grate | PASS |
| P04 | feet (4) | PASS |
| P05 | control_fascia, lamps and toggles | PASS |
| P06 | gauge bezel, dial, ticks, needle, hub and lens | PASS |
| P07 | group_head and portafilter_basket | PASS |
| P08 | spout_boss, bayonet lugs and spouts | PASS |
| P09 | handle_neck and walnut_handle | FAIL |
| P10 | steam wand: socket, ball, tube, grip and nozzle | PASS |
| P11 | cup_rail, posts and cup_warmer_ribs | PASS |
| P12 | power_inlet and inlet_pins | PASS |
| P13 | rear_louvres | PASS |
| P14 | FBX and GLB re-imports | PASS |
| P15 | LOD1 re-import | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | feet <-> base_housing | grounding | PASS | Feet stand at z=0 and run 4.5 mm into the base. |
| J02 | base_housing <-> column_and_head | seated joint | PASS | The column runs 6 mm into the base; the brew-axis section shows the overlap. |
| J03 | base_housing <-> drip_tray_grate | seated in recess | PASS | The grate sits 2 mm below the base top. Its slots are real openings above a real cavity. |
| J04 | column_and_head <-> group_head | seated joint | PASS | The section shows the top of the group head embedded in the underside of the head. |
| J05 | group_head <-> portafilter_basket | bayonet lock | PASS | 5.5 mm overlap, with a bayonet lug visible in Macro 3. |
| J06 | portafilter_basket <-> handle_neck <-> walnut_handle | socket and ferrule | PASS | The neck enters the basket by about 5.5 mm and the handle by about 7.7 mm, with a metal collar at the wood. |
| J07 | portafilter_basket <-> spout_boss <-> spouts | boss | PASS | The boss overlaps the basket by 2 mm and both spouts grow out of it. |
| J08 | column_and_head <-> wand_socket <-> wand_ball | ball joint | PASS | The socket runs 4 mm into the side panel. The ball overlaps the socket face by only 0.6 mm, but no gap is visible in any view. |
| J09 | wand_ball <-> wand_tube <-> wand_nozzle | tube traced at both ends | PASS | The tube starts inside the ball and overlaps the nozzle by 6.5 mm. |
| J10 | column_and_head <-> rail posts <-> cup_rail | post mounting | PASS | Flared posts run 3 mm into the top and 1.2 mm into the rail. |

### Findings

- **F01 [S2]** — `Both side panels of column_and_head (01, 02 Left and Right, 03 clay, 06 FBX and GLB)`
  - *Observed*: A diagonal fold of light and dark runs from the top rear corner to the inner elbow on a panel that should be flat. It also appears in untextured clay, and the wireframe has a triangulation edge along the same diagonal, so this is a vertex-normal problem and not a texture.
  - *Impact*: The largest surface of the machine looks creased or dented, even at normal viewing distance. It spoils the flat stainless-steel look.
  - *Fix*: Give each flat side panel constant normals: apply face-area-weighted normals, or mark the panel boundary sharp, or add a narrow support loop inside the bevel. Re-bake and re-export, then check in the clay view that each side shades as one even plane.
- **F02 [S2]** — `walnut_handle (04 Macro 3, 01)`
  - *Observed*: The grain dissolves into a brown blur with a hard-cornered dark patch, and the outline shows straight facets. In the hero view the handle looks lumpy.
  - *Impact*: This is the part a user would grab and look at. It reads as moulded brown resin instead of turned walnut.
  - *Fix*: Give the handle a larger UV island aligned with its length, use a finer lengthwise walnut grain and remove the dark patch. Add profile segments so the outline looks lathe-turned. The prop is at 4992 of 5000 triangles, so take them from hidden or flat parts.
- **F03 [S2]** — `LOD1 re-import (06, middle panel)`
  - *Observed*: LOD1 does not match LOD0. The side panel shades differently, a light vertical strip appears on the column edge, part of the cup rail turns white and looks thinner, and a black patch appears beside the group-head lug.
  - *Impact*: The machine will visibly change when the LOD switches.
  - *Fix*: After fixing F01, rebuild LOD1 from the corrected mesh and transfer normals from LOD0. Protect the cup rail and group head from edge collapse, then compare LOD0 and LOD1 again from the same camera.
- **F04 [S3]** — `rear_louvres (02 Back)`
  - *Observed*: The rear vents are four raised slats with no visible openings between them.
  - *Impact*: They suggest ventilation without providing it, but only the back is affected.
  - *Fix*: Optional: cut shallow real slots under the slats.
- **F05 [S3]** — `Portafilter spouts (05, right panel)`
  - *Observed*: Both spout legs are filled solid in the section and no bore is visible. No view shows the outlets from below, so this could not be confirmed directly.
  - *Impact*: If the outlets are closed, it would show only when looking up from tray level.
  - *Fix*: Optional: if the ends are closed, cut a real bore at least 3 mm deep in each spout and add a close-up from below.
- **F06 [S3]** — `Indicator lamps and bezels (04 Macro 4)`
  - *Observed*: The lit lenses look like flat pastel discs with no dome shading, and the bezels are visibly polygonal.
  - *Impact*: Minor loss of realism on small parts.
  - *Fix*: Optional: use deeper lens colours with slightly weaker emission so the dome shading shows.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=6`
- **Blind Identification**: A compact home espresso machine in satin stainless steel: a pressure gauge, three indicator lamps and three toggles on a black fascia, a wooden-handled portafilter with two spouts above a slotted drip tray, a steam wand on the right and a cup rail on top.
- **Summary**: All three round 1 S2 defects are resolved: the side panels shade evenly in clay and PBR, the walnut handle has clear lengthwise grain and a smooth outline, and LOD1 matches LOD0 from the same camera. No S0, S1 or S2 defects were found, and the six S3 items are optional polish.

### Structural Review

- **fastening**: PASS - Every joint checked overlaps or is seated. The wand ball is the shallowest at 0.6 mm.
- **load_path**: PASS - Group head and portafilter load runs through the head and column into the base and four feet.
- **stability**: PASS - The machine stands at z=0 with a stability margin of 0.0976 m.
- **material_grain_direction**: PASS - The walnut grain runs along the length of the handle.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | column_and_head | PASS |
| P02 | base_housing | PASS |
| P03 | drip_tray_grate | PASS |
| P04 | feet (4) | PASS |
| P05 | control_fascia, lamps and toggles | PASS |
| P06 | pressure gauge: bezel, dial, ticks, needle and lens | PASS |
| P07 | group_head and portafilter_basket | PASS |
| P08 | spout_boss, bayonet lugs and spouts | PASS |
| P09 | handle_neck and walnut_handle | PASS |
| P10 | steam wand: socket, ball, tube, grip and nozzle | PASS |
| P11 | cup_rail, posts and cup_warmer_ribs | PASS |
| P12 | power_inlet and inlet_pins | PASS |
| P13 | rear_louvres | PASS |
| P14 | FBX and GLB re-imports | PASS |
| P15 | LOD1 re-import | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | feet <-> base_housing | grounding | PASS | The feet stand at z=0 and meet the base with no visible gap in Macros 1 and 2 or in the underside view. They are merged into the base part, so the overlap depth cannot be read from the metrics. |
| J02 | base_housing <-> column_and_head | seated joint | PASS | The column starts at z=0.048 and the base top is at z=0.054, a 6 mm overlap. The black strip in the section lies in that overlap and is not a gap. |
| J03 | base_housing <-> drip_tray_grate | seated in recess | PASS | The underside of the grate is 2 mm below the base top, and both sections show open slots above a real cavity. Scaled from the section, the grate is a few millimetres wider than the cavity, so it rests on the rim. |
| J04 | column_and_head <-> group_head | seated joint | PASS | The section shows the top of the group head running into the head. The black strip lies inside the head outline, so it marks overlapping solids and not a gap. |
| J05 | group_head <-> portafilter_basket | bayonet lock | PASS | 5.5 mm overlap in height, with a bayonet lug visible in Macro 3. |
| J06 | portafilter_basket <-> handle_neck <-> walnut_handle | socket and ferrule | PASS | The neck enters the basket by 5.6 mm and the handle by 7.7 mm, with a metal collar at the wood. |
| J07 | portafilter_basket <-> spout_boss <-> spouts | boss | PASS | The boss overlaps the basket by 2 mm and both spouts grow out of it. |
| J08 | column_and_head <-> wand_socket <-> wand_ball | ball joint | PASS | The socket runs 4 mm into the side panel. The ball overlaps the socket by only 0.6 mm, but no gap is visible in any view. |
| J09 | wand_ball <-> wand_tube <-> wand_nozzle | tube traced at both ends | PASS | The tube starts inside the ball, passes through the grip and overlaps the nozzle by 6.5 mm in height. |
| J10 | column_and_head <-> rail posts <-> cup_rail | post mounting | PASS | The posts run 3 mm into the top and 1.2 mm into the rail, which is a closed loop. |
| J11 | column_and_head <-> control_fascia | inset panel | PASS | The fascia is set 4 mm into the head and stands 3 mm proud of it. |
| J12 | control_fascia <-> gauge, toggles and lamps | panel-mounted controls | PASS | Behind the front face of the fascia, the gauge runs 4 mm deep, the toggles 3 mm and the lamps 2 mm. |
| J13 | column_and_head <-> power_inlet and rear_louvres | inset fittings | PASS | Both are set about 3.5 mm into the back panel. |

### Findings

- **F01 [S3]** — `walnut_handle (04 Macro 3)`
  - *Observed*: Remainder of round 1 F02. The grain now runs lengthwise, the dark patch is gone and the outline is smooth, but the grain lines break into small stair-steps at macro distance.
  - *Impact*: The wood looks slightly pixelated when held very close. It does not show in the hero or orthographic views.
  - *Fix*: Optional: raise the texel density of the handle, or align its UV island with the texture rows, then re-bake.
- **F02 [S3]** — `Steel side panels and column front (02 Right and Left, 04 Macros 1 and 3)`
  - *Observed*: Small faint pits are scattered evenly over the steel, and no brushing direction is visible in any view, although the descriptions say brushed or hairline stainless steel.
  - *Impact*: Up close the steel looks slightly pitted and does not quite match its listing. At normal distance it still reads clearly as satin stainless steel.
  - *Fix*: Optional: replace the pits with fine directional brushing in the roughness and normal maps, or describe the finish as satin.
- **F03 [S3]** — `LOD1 (06 middle panel, metrics.json)`
  - *Observed*: LOD1 has 4346 triangles against 4988 in LOD0, a reduction of only 13%.
  - *Impact*: LOD1 looks right but saves little rendering cost.
  - *Fix*: Optional: simplify small parts such as gauge ticks, lamp bezels, toggle nuts and inlet pins, and leave the cup rail, group head and panel normals as they are.
- **F04 [S3]** — `rear_louvres (02 Back)`
  - *Observed*: Unchanged from round 1 F04: four raised slats with no visible openings between them.
  - *Impact*: They suggest ventilation without providing it, but only the back is affected.
  - *Fix*: Optional: cut shallow real slots under the slats.
- **F05 [S3]** — `Indicator lamps, toggle tips and gauge bezel (04 Macro 4)`
  - *Observed*: Unchanged from round 1 F06: the lit lenses look like flat pastel discs and their bezels are visibly polygonal. The toggle tips and the gauge bezel edge also show facets at this distance.
  - *Impact*: Minor loss of realism on small parts at macro distance. The lamps and gauge look round in the hero view.
  - *Fix*: Optional: use deeper lens colours with slightly weaker emission so the dome shading shows, and add a few segments to the bezels.
- **F06 [S3]** — `Portafilter spouts (05 right panel)`
  - *Observed*: Follow-up to round 1 F05. The lowest few millimetres of both spouts appear grey instead of cut orange, which would fit a short bore, but no view looks up into the outlets, so this is unconfirmed.
  - *Impact*: If the outlets are closed, it would show only when looking up from tray level.
  - *Fix*: Optional: add a close-up from below. If the ends are closed, cut a real bore at least 3 mm deep in each spout.
