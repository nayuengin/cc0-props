# Independent Adversarial 3D Review — `industrial-pendant-light`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=5`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=1`, `S2=2`, `S3=4`
- **Blind Identification**: A ceiling pendant lamp: deep green enamel bell shade, slotted brass neck, a straight stem and a stepped green ceiling canopy. Object and use were clear. I took the stem to be a cord because of the lamp type; its colour is close to the brass fittings.
- **Summary**: The full-detail lamp is recognisable, with a continuous path from canopy to shade and real openings in the collar. It is rejected because LOD1 loses the guard bolts and damages the collar and canopy, the fabric cord reads as a metal rod, and the ceiling screws are back to front.

### Structural Review

- **fastening**: FAIL - The two ceiling-plate screws face the wrong way and stop inside the plate.
- **load_path**: PASS - Within the lamp, canopy to cord to socket to collar to shade is continuous. The ceiling fixing is covered under fastening.
- **stability**: PASS - Centre of mass is on the cord axis, so the lamp hangs plumb.
- **material_grain_direction**: N/A - No wood or other directional material.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | shade | PASS |
| P02 | vented_collar | FAIL |
| P03 | lamp_socket | PASS |
| P04 | bulb_glass, bulb_screw_base, filament_stem and filaments | PASS |
| P05 | braided_cord | FAIL |
| P06 | strain_relief | PASS |
| P07 | canopy_cup | FAIL |
| P08 | canopy_mounting_plate | PASS |
| P09 | plate_screw_-1 and plate_screw_1 | FAIL |
| P10 | guard_bolt_0 to guard_bolt_5 | FAIL |
| P11 | guard ribs, guard_hub_ring and guard_mid_ring | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | ceiling <-> canopy_mounting_plate | fastener | FAIL | Plate spans z 554.0-556.8 mm and the screws z 555.0-559.4 mm: heads face the ceiling and the screws do not pass through the plate (F03). |
| J02 | canopy_mounting_plate <-> canopy_cup | seating | PASS | 54 mm radius plate sits inside the 55.5 mm cup, 3.2 mm below its rim. |
| J03 | braided_cord <-> strain_relief and canopy_cup | collar | PASS | Upper cord end traced: it passes through the relief and ends at z=555 mm in the mounting plate. |
| J04 | braided_cord <-> vented_collar and lamp_socket | collar and socket | PASS | Lower cord end traced: it enters the collar neck and ends 7.5 mm inside the socket. |
| J05 | vented_collar <-> shade | flange | PASS | Collar base at z=180 mm and shade top at z=190 mm: 10 mm lap, flange sits flush in Macro 2. |
| J06 | lamp_socket <-> vented_collar | seating | PASS | The section shows the socket top meeting the collar dome. |
| J07 | bulb_screw_base <-> lamp_socket | socket | PASS | Screw base reaches 18 mm into the socket. |
| J08 | guard ribs <-> guard bolts (LOD0) | fastener | PASS | Rib ends at about 151 mm radius lie inside the bolts, which span about 142-158 mm. |
| J09 | guard ribs <-> guard bolts (LOD1) | fastener | FAIL | No rim bolt is visible in the LOD1 render (F01). |
| J10 | guard ribs <-> guard_hub_ring and guard_mid_ring | weld | PASS | Rib ends fall inside the hub ring section. Mid ring contact fits the bounds, but no macro was supplied. |

### Findings

- **F01 [S1]** — `LOD1 re-import: guard bolts, vented_collar and canopy_cup (06_export_reimport_compare.png)`
  - *Observed*: None of the four brass rim bolts visible in the FBX and GLB renders appears in the LOD1 render. The collar slots become irregular dark shapes, and the canopy cup shows grey streaks and a broken rim. LOD1 has 3336 triangles against 4980.
  - *Impact*: The bolts are the only fixing for the wire guard, so LOD1 loses a support, and the damage to the collar and canopy will be visible when the LOD switches.
  - *Fix*: Keep the bolts, collar and canopy out of decimation. Take the reduction from the shade (1584 triangles), bulb and filaments by using fewer rings, then export again and compare LOD1 with LOD0.
- **F02 [S2]** — `braided_cord (hero, Macro 3)`
  - *Observed*: Macro 3 shows a smooth, flat tan cylinder with no weave, although the part is described as a braided fabric cord. At hero distance its colour is close to the brass fittings, and it is perfectly straight.
  - *Impact*: It reads as a rigid metal rod, so the fabric is lost on a part that covers about 40 percent of the lamp's height.
  - *Fix*: Give the cord a colour that separates it from the brass (black, dark brown or two-tone), metallic 0 and high roughness, and a visible diagonal braid in both albedo and normal. Enlarge its UV island so the weave survives at 1024.
- **F03 [S2]** — `plate_screw_-1 and plate_screw_1 on canopy_mounting_plate (Macro 4, hero)`
  - *Observed*: Two plain discs with no slot or socket sit on the ceiling side of the plate. By the metrics they end 1 mm short of the plate's underside, so they neither pass through it nor face the installer.
  - *Impact*: The one joint that carries the whole lamp has no working fastening, and the discs are visible in the hero view.
  - *Fix*: Replace the discs with real screw holes or keyhole slots through the plate, or turn the screws round so that slotted heads sit below the plate and the shanks point at the ceiling.
- **F04 [S3]** — `canopy_cup (Macro 3, Macro 4)`
  - *Observed*: The steps and rim of the canopy show straight segments at close range.
  - *Impact*: The stepped underside is the part people see when they look up.
  - *Fix*: Raise the canopy to at least 32 segments, using triangles saved on the shade.
- **F05 [S3]** — `bulb_glass (05_cross_section.png)`
  - *Observed*: The bulb is cut as one solid mass with no glass wall.
  - *Impact*: Harmless with a simple transparent shader, but wrong with a refractive one.
  - *Fix*: Optional: add a thin inner shell if a refractive glass material is planned.
- **F06 [S3]** — `shade, UV checker panel`
  - *Observed*: The left side of the shade breaks into small skewed islands, while the centre has large regular squares.
  - *Impact*: No seam shows in the current bake, but any custom texture would show breaks on the front of the shade.
  - *Fix*: Unwrap the shade as one conical strip with a single seam.
- **F07 [S3]** — `04_closeup_joints.png (missing view)`
  - *Observed*: No macro shows the bulb, socket and guard from below. The underside view shows the guard only as faint grey lines.
  - *Impact*: Below is the main viewing direction for a pendant, and its close-up quality could not be judged.
  - *Fix*: Add an underside macro of the guard, bolts and bulb for the next round.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=5`
- **Blind Identification**: A ceiling pendant lamp: deep green enamel bell shade with brass rim bolts, a slotted brass neck, a dark two-tone braided cord, and a stepped green canopy with two brass screws pointing at the ceiling. Object and use were clear at once, and the cord now reads as fabric.
- **Summary**: PASS: the three blocking findings from round 1 are resolved, because LOD1 keeps the rim bolts, collar slots and canopy, the cord shows a two-tone braid, and slotted screws now run up through the cup and plate. Only optional polish remains, although the underside of the guard has still not been shown in close-up.

### Structural Review

- **fastening**: PASS - The ceiling screws now run head-down through cup and plate with their points up, and six hex bolts hold the guard.
- **load_path**: PASS - The path from ceiling screws to canopy, cord, socket, collar and shade is continuous.
- **stability**: PASS - The centre of mass is on the cord axis, so the lamp hangs plumb.
- **material_grain_direction**: N/A - No wood or other directional material.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | shade | PASS |
| P02 | collar_flange, vented_collar and collar_dome | PASS |
| P03 | lamp_socket | PASS |
| P04 | bulb_glass, bulb_screw_base, filament_stem and filament_0 to filament_9 | PASS |
| P05 | braided_cord | PASS |
| P06 | strain_relief | PASS |
| P07 | canopy_cup and canopy_step | PASS |
| P08 | canopy_mounting_plate | PASS |
| P09 | plate_screw_-1 and plate_screw_1 | PASS |
| P10 | guard_standoff_0 to guard_standoff_5 | PASS |
| P11 | guard_rib_0 to guard_rib_5, guard_hub_ring and guard_mid_ring | PASS |
| P12 | FBX, LOD1 and GLB re-imports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | ceiling <-> canopy (plate screws) | fastener | PASS | Screws span z 528-572 mm. The slotted heads sit under the cup (Macro 3), the shanks pass through the plate at z 554-556.8 mm, and the points stand 12 mm above the cup rim. Place the cup rim, not the screw tips, against the ceiling. |
| J02 | canopy_mounting_plate <-> canopy_cup | seating | PASS | The plate sits 3.2 mm below the cup rim, and Macro 4 shows no gap at the wall. |
| J03 | braided_cord <-> strain_relief and canopy | collar | PASS | Upper cord end traced: it passes through the strain relief and ends at z=555 mm inside the mounting plate. |
| J04 | braided_cord <-> collar_dome and lamp_socket | collar and socket | PASS | Lower cord end traced: it enters the dome neck at z=253 mm and ends 7.5 mm inside the socket. |
| J05 | collar_flange <-> shade | flange | PASS | The flange starts at z=180 mm and the shade top is at z=190 mm, a 10 mm lap. It sits flush in Macro 2. |
| J06 | collar_flange <-> vented_collar <-> collar_dome | seating | PASS | The part bounds overlap by 2.2 mm and 1.0 mm, and Macro 2 shows no gap. |
| J07 | lamp_socket <-> collar_dome | seating | PASS | The socket top is 6 mm above the dome base, and the section shows them in contact. |
| J08 | bulb_screw_base <-> lamp_socket | socket | PASS | The screw base reaches 18 mm into the socket. |
| J09 | guard ribs <-> guard standoffs and shade (LOD0 and LOD1) | fastener | PASS | Rib ends at about 150 mm radius lie inside the bolts, which span about 142-158 mm and have hex heads outside the shade. The bolts are now present in LOD1. |
| J10 | guard ribs <-> guard_hub_ring and guard_mid_ring | weld | PASS | Rib ends fall inside the hub ring. The part bounds fit contact at the mid ring, but no close-up shows it (F01). |

### Findings

- **F01 [S3]** — `Guard, bolt ends and bulb from below (02_multiview_sheet.png, Underside 3/4)`
  - *Observed*: The underside macro requested in round 1 was not added. The guard appears only as thin grey lines and the bolts as small dots.
  - *Impact*: A pendant is seen mainly from below, so the close-up quality of the guard and bulb is still unconfirmed.
  - *Fix*: Add an underside macro that shows the guard, one bolt end, the mid ring contact and the bulb.
- **F02 [S3]** — `LOD1 (06_export_reimport_compare.png, metrics.json)`
  - *Observed*: LOD1 has 4326 triangles against 4998, a saving of about 13 percent.
  - *Impact*: LOD1 looks right but gives little performance gain in a scene with several lamps.
  - *Fix*: Optional: reduce the bulb, filaments, guard wires and shade rings further, and leave the bolts, collar and canopy as they are.
- **F03 [S3]** — `collar_flange (Macro 2) and canopy rim (Macro 4)`
  - *Observed*: Both rims show short straight segments at macro range.
  - *Impact*: This is not visible at hero distance, and the canopy is normally seen from well below.
  - *Fix*: Optional: add segments to these two rims, using triangles saved on the shade.
- **F04 [S3]** — `bulb_glass (05_cross_section.png)`
  - *Observed*: The bulb is still cut as one solid mass with no glass wall.
  - *Impact*: Harmless with a simple transparent shader, but wrong with a refractive one.
  - *Fix*: Optional: add a thin inner shell if a refractive glass material is planned.
- **F05 [S3]** — `shade, UV0 Checker panel (03_clay_wire_sheet.png)`
  - *Observed*: The checks still break into offset pieces at the left and right of the shade.
  - *Impact*: No seam shows in the current bake, but a custom texture would show the breaks.
  - *Fix*: Optional: unwrap the shade as one conical strip with a single seam.
