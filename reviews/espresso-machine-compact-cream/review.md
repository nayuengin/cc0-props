# Independent Adversarial 3D Review — `espresso-machine-compact-cream`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=7`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=4`
- **Blind Identification**: A compact retro home espresso machine in cream, with a chrome group head, a wooden-handled twin-spout portafilter, a steam wand, a slotted drip tray, a pressure gauge, three toggles with lamps and a cup rail on top. Object and purpose were obvious without metadata.
- **Summary**: REJECT on one S2: the walnut portafilter grip has blurred, stair-stepped grain and a polygonal profile at close range. All load-bearing joints are seated, the tray cavity and grate slots are real, normals are clean, and FBX, LOD1 and GLB match.

### Structural Review

- **fastening**: PASS - Every load-bearing part overlaps its support. The wand ball seat is the shallowest at 0.6 mm (F04).
- **load_path**: PASS - Portafilter to group head to head to column to base to feet is continuous in the brew-axis section.
- **stability**: PASS - Grounded at z=0 with a 97.6 mm stability margin.
- **material_grain_direction**: PASS - Walnut grain runs along the portafilter handle and the wand grip.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | base_housing with four feet | PASS |
| P02 | column_and_head | PASS |
| P03 | drip_tray_grate and tray cavity | PASS |
| P04 | control_fascia | PASS |
| P05 | pressure_gauge, ticks, needle and lens | PASS |
| P06 | toggle_switches | PASS |
| P07 | indicator_lamps | PASS |
| P08 | group_head | PASS |
| P09 | portafilter_basket and handle_neck | PASS |
| P10 | walnut_handle | FAIL |
| P11 | spout_boss, bayonet lugs and spouts | PASS |
| P12 | wand_socket, wand_ball, wand_tube, wand_grip and wand_nozzle | PASS |
| P13 | cup_rail and four rail posts | PASS |
| P14 | cup_warmer_ribs | PASS |
| P15 | power_inlet and inlet_pins | PASS |
| P16 | rear_louvres | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Feet <-> Ground | grounding | PASS | min_z is 0.0; all four feet are visible from below and Macros 1 and 2 show contact shadows. |
| J02 | column_and_head <-> base_housing | embedded | PASS | Bounds overlap 6 mm (z 0.048-0.054). The dark slivers in 05 line up with overlaps like this one, so I read them as embed zones, not gaps. |
| J03 | group_head <-> column_and_head | embedded flange | PASS | Group head top (z 0.2125) sits about 3.5 mm inside the head underside, measured at about z 0.209 in the front view. |
| J04 | portafilter_basket <-> group_head | bayonet | PASS | 5.5 mm overlap (z 0.178-0.1835), with bayonet lugs at the seam. |
| J05 | handle_neck <-> portafilter_basket | embedded | PASS | The neck enters the basket wall by about 5.6 mm in Y; continuous in the brew-axis section. |
| J06 | walnut_handle <-> handle_neck | ferrule | PASS | About 7.7 mm overlap in Y, with a metal ferrule visible in Macro 3. The joint is sound; the grip itself fails on F01. |
| J07 | spout_boss and spouts <-> portafilter_basket | embedded | PASS | The boss overlaps the basket by 2 mm and both spouts merge into it in section. Outlet bores cannot be resolved at this section scale. |
| J08 | wand_socket <-> column_and_head | flange | PASS | Embedded 4 mm in the side wall (x 0.0885-0.0925). |
| J09 | wand_ball <-> wand_socket | ball socket | PASS | Closed with no visible gap, but the overlap is only 0.6 mm (F04). |
| J10 | wand_tube <-> wand_ball, wand_grip and wand_nozzle | sleeve | PASS | The tube starts inside the ball, passes through the grip and enters the nozzle by 6.5 mm. Both ends are terminated. |
| J11 | rail posts <-> column_and_head and cup_rail | embedded | PASS | Posts enter the top by 3 mm and the rail by 1.2 mm; the rail is a closed loop. |
| J12 | drip_tray_grate <-> base_housing | seated ledge | PASS | The rim rests on a ledge at both ends in section, above a real tray cavity. |
| J13 | control_fascia, gauge, toggles and lamps <-> head front | embedded | PASS | The fascia is embedded 4 mm in the head; gauge, toggles and lamps are embedded 2-4 mm in the fascia. |
| J14 | power_inlet <-> column rear | embedded | PASS | Embedded about 3.5 mm, with pins set back 0.8 mm behind the rim. |

### Findings

- **F01 [S2]** — `walnut_handle (portafilter grip), 04 Macro 3 and 03 UV checker`
  - *Observed*: The dark grain lines break into blurred, stair-stepped dashes, and the lower profile toward the butt is a run of straight segments with visible corners. In the UV checker a single square covers most of the grip while the gauge carries a far finer pattern, so the grip gets comparatively little texture resolution.
  - *Impact*: This is the front-most part, the natural grab point and the main wood accent. Macro 3 corresponds to a viewing distance of roughly 25-30 cm in VR, and there the grip looks low-resolution next to crisp chrome. That is insufficient detail for close-up inspection.
  - *Fix*: Enlarge the walnut_handle UV island to about 5 px/mm (roughly 360 x 450 px), taking space from hidden or rear housing faces, align the grain with the island axis and re-bake; check wand_grip at the same density. Rebuild the grip at about 14 sides x 16 rings (448 tris, 440 now) with rings concentrated at the butt. The total stays at 4996 of 5000.
- **F02 [S3]** — `base_housing, column_and_head and control_fascia: 01 hero and 04 Macros 1, 2 and 4`
  - *Observed*: The cream coating shows no clear highlight and no reflection of the nearby chrome, so it reads as satin-matte. meta.json describes it as glossy.
  - *Impact*: The listing text and the asset disagree, and the largest surface looks plain.
  - *Fix*: Lower the coating roughness to about 0.25-0.35 with a faint orange-peel normal, or change the description to satin.
- **F03 [S3]** — `rear_louvres, 02 Back and 05 brew_axis_section`
  - *Observed*: The four louvres are solid wedges on a solid back panel; no slot is visible under any hood.
  - *Impact*: From behind they read as pressed trim rather than a working vent.
  - *Fix*: Cut a 1.5-2 mm slot or shallow pocket under each hood, funded by the indicator lamps (336 tris for three 12 mm lamps).
- **F04 [S3]** — `wand_ball to wand_socket, metrics.json bounds`
  - *Observed*: The ball is cut flat (11.3 mm deep against about 14.1 mm across) and overlaps the socket by only 0.6 mm (x 0.0999-0.1005).
  - *Impact*: No gap is visible, but the ball is butted against the socket rather than captured by it.
  - *Fix*: Extend the ball at least 3 mm into the socket and add a retaining lip around it.
- **F05 [S3]** — `toggle_switches and indicator_lamps, 04 Macro 4`
  - *Observed*: The toggle levers and balls show a small number of flat sides, and the lamp lenses are evenly lit discs with no dome or edge falloff.
  - *Impact*: The small controls look simplified at close range.
  - *Fix*: Move triangles from the lamp bezels to the toggle levers and add a radial falloff to the lamp emission.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=7`
- **Blind Identification**: A compact retro home espresso machine with a cream-beige housing, a chrome group head, a wooden-handled portafilter with two spouts, a steam wand with a wooden grip, a slotted drip tray, a pressure gauge, three lamps, three toggles and a cup rail on top. The object and its purpose were obvious before I read any metadata.
- **Summary**: PASS: the only round 1 S2 is resolved, because the walnut portafilter grip now has sharp, continuous grain and a smooth profile at close range, and I found no new S0, S1 or S2 defect. Load-bearing joints are seated, the tray cavity and grate slots are real, normals are clean, and FBX, LOD1 and GLB keep the authored shape and scale; seven optional S3 items remain.

### Structural Review

- **fastening**: PASS - Load-bearing parts overlap their supports by 1.2 to 7.8 mm. The wand ball is the exception at 0.6 mm (F03).
- **load_path**: PASS - Portafilter to group head, head, column, base and feet is continuous in the brew-axis section.
- **stability**: PASS - Grounded at z=0 with a 97.6 mm stability margin.
- **material_grain_direction**: PASS - Walnut grain runs lengthwise on the portafilter handle and the wand grip.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | base_housing with four feet | PASS |
| P02 | column_and_head | PASS |
| P03 | drip_tray_grate and tray cavity | PASS |
| P04 | control_fascia | PASS |
| P05 | pressure_gauge, ticks, needle and lens | PASS |
| P06 | toggle_switches | PASS |
| P07 | indicator_lamps | PASS |
| P08 | group_head | PASS |
| P09 | portafilter_basket and handle_neck | PASS |
| P10 | walnut_handle (failed in round 1, now fixed) | PASS |
| P11 | spout_boss, bayonet lugs and spouts | PASS |
| P12 | wand_socket, wand_ball, wand_tube, wand_grip and wand_nozzle | PASS |
| P13 | cup_rail and four rail posts | PASS |
| P14 | cup_warmer_ribs | PASS |
| P15 | power_inlet and inlet_pins | PASS |
| P16 | rear_louvres | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Feet <-> Ground | grounding | PASS | min_z is 0.0. All four feet are visible from below, and Macros 1 and 2 show contact shadows. |
| J02 | column_and_head <-> base_housing | embedded | PASS | Bounds overlap by 6 mm (z 0.048-0.054). The black bands in 05 line up with overlaps like this one, and no gap shows at the same joints in 02 or 04, so I read them as embed zones. |
| J03 | group_head <-> column_and_head | embedded flange | PASS | The group head top (z 0.2125) sits about 3.5 mm inside the head underside, measured at about z 0.209 in the front view. Macro 3 shows it closed. |
| J04 | portafilter_basket <-> group_head | bayonet | PASS | 5.5 mm overlap (z 0.178-0.1835), with bayonet lugs at the seam. |
| J05 | handle_neck <-> portafilter_basket | embedded | PASS | The neck enters the basket wall by 5.5 mm (y -0.0524 to -0.0469) and is continuous in the brew-axis section. |
| J06 | walnut_handle <-> handle_neck | ferrule | PASS | 7.8 mm overlap (y -0.0768 to -0.069) with a metal ferrule in Macro 3. Round 1 F01 is resolved: grain lines are continuous and sharp, the profile is smooth through to the butt, the part has 508 triangles (440 before), and the UV checker shows three to four squares along the grip instead of one. |
| J07 | spout_boss and spouts <-> portafilter_basket | embedded | PASS | The boss overlaps the basket by 2 mm (z 0.1475-0.1495) and both spouts merge into the boss. In section the lower end of each leg shows chrome instead of cut orange, which is consistent with open bores, but the scale is too small to confirm it. |
| J08 | wand_socket <-> column_and_head | flange | PASS | Embedded 4 mm in the side wall (x 0.0885-0.0925). |
| J09 | wand_ball <-> wand_socket | ball socket | PASS | Closed with no visible gap, but the overlap is still only 0.6 mm (F03). |
| J10 | wand_tube <-> wand_ball, wand_grip and wand_nozzle | sleeve | PASS | The tube starts inside the ball, runs through the wooden grip and enters the nozzle by 6.5 mm (z 0.0843-0.0908), so both ends are terminated. |
| J11 | rail posts <-> column_and_head and cup_rail | embedded | PASS | Posts enter the housing top by 3 mm and the rail by 1.2 mm. The rail is a closed loop. |
| J12 | drip_tray_grate <-> base_housing | seated ledge | PASS | The rim sits 2 mm below the housing top and rests on a ledge at both ends in section, above a real tray cavity. |
| J13 | control_fascia, gauge, toggles and lamps <-> head front | embedded | PASS | The fascia is embedded 4 mm in the head. In the fascia, the gauge is embedded 4 mm, the toggles 3 mm and the lamps 2 mm. |
| J14 | power_inlet <-> column rear | embedded | PASS | Embedded 3.5 mm, with the pins set back 0.8 mm behind the rim in a real recess. |
| J15 | gauge_needle and gauge_lens <-> pressure_gauge | hub and bezel | PASS | The needle is held by the central hub, 2.1 mm behind the lens. The lens sits 2.5 mm behind the front edge of the bezel. |
| J16 | cup_warmer_ribs and rear_louvres <-> column_and_head | embedded | PASS | The ribs are embedded 1.2 mm in the top and the louvres 3.4 mm in the rear wall. |

### Findings

- **F01 [S3]** — `base_housing, column_and_head and control_fascia: 01 hero and 04 Macros 1, 2 and 4; meta.json descriptions`
  - *Observed*: Carried over from round 1 (F02). The cream coating shows no clear highlight and no reflection of the nearby chrome, so it reads as satin-matte and closer to beige than cream. Both descriptions in meta.json still call it glossy.
  - *Impact*: The listing text and the asset disagree, and the largest surface looks plain.
  - *Fix*: Change the wording to satin in description_ja and description_en, or lower the coating roughness to about 0.25-0.35 and re-bake.
- **F02 [S3]** — `rear_louvres, 02 Back and 05 brew_axis_section`
  - *Observed*: Carried over from round 1 (F03). The four louvres are solid wedges on a closed rear panel, and no slot is visible under any hood.
  - *Impact*: From behind they read as pressed trim rather than a working vent.
  - *Fix*: Cut a 1.5-2 mm slot or shallow pocket under each hood. Only 2 triangles are left in the budget, so take them from indicator_lamps (336 triangles for three 12 mm lamps).
- **F03 [S3]** — `wand_ball to wand_socket, metrics.json bounds and 01 hero`
  - *Observed*: Carried over from round 1 (F04). The bounds still overlap by only 0.6 mm (x 0.0999-0.1005), and the ball is cut flat where it meets the socket.
  - *Impact*: No gap is visible, but the ball looks butted against the socket rather than captured by it.
  - *Fix*: Extend the ball at least 3 mm into the socket and add a retaining lip around it.
- **F04 [S3]** — `toggle_switches and indicator_lamps in 04 Macro 4; drip_tray_grate corners in 04 Macros 1 and 2`
  - *Observed*: Partly carried over from round 1 (F05). The toggle balls and lever tips have an octagonal outline, and the lamp lenses are evenly lit flat discs. The rounded corners of the grate also show a few straight facets in the mirror finish.
  - *Impact*: These small parts look simplified at about 20-25 cm. At normal viewing distance the facets are close to one pixel deep, so they do not affect the main silhouette.
  - *Fix*: Move triangles from the lamp bezels to the toggle balls and levers (about 12 sides) and to the grate corners, and add a radial falloff to the lamp emission.
- **F05 [S3]** — `gauge_lens and gauge_needle, 06 FBX and LOD1 panels against the GLB panel`
  - *Observed*: The gauge needle reads dark grey in the FBX and LOD1 re-imports but red in the GLB re-import and in 01. The dial and needle stay visible in all three. The lens material is the likely cause, because the needle uses the same shared material in every file.
  - *Impact*: The red accent on the gauge is muted for FBX users. Shape, scale and all other materials match.
  - *Fix*: Give the lens a neutral tint and a low alpha (about 0.10-0.15) in the FBX export material, then re-render the FBX and LOD1 panels and confirm that the needle reads red. Check the lens in Unity as well.
- **F06 [S3]** — `LOD1, metrics.json and 06`
  - *Observed*: LOD1 has 4342 triangles against 4998 in the full model, a reduction of only 13%.
  - *Impact*: The shape is fully preserved, but LOD1 saves little rendering cost at a distance.
  - *Fix*: Aim for about 2500 triangles by thinning walnut_handle, toggle_switches, indicator_lamps and pressure_gauge. Keep the grate slots, rail posts and wand intact.
- **F07 [S3]** — `walnut_handle and wand_grip, 01 hero and 04 Macro 3`
  - *Observed*: The grain is now sharp, but the dark lines run at nearly even spacing and contrast along the sides of both grips. The top view shows a more natural cathedral figure.
  - *Impact*: From hero distance the grips can be mistaken for fluted or ribbed wood.
  - *Fix*: Vary the spacing and contrast of the grain lines and add a low-frequency tone variation. This is a texture-only change.
