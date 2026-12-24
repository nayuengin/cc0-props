# Independent Adversarial 3D Review — `retro-crt-monitor`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=4`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=4`
- **Blind Identification**: A beige 1990s CRT computer monitor with a deep bezel, dark screen, two small knobs, a green power light, a round power button and a swivel foot. Object and era were clear at once. The screen looked grainy and matte rather than like glass.
- **Summary**: The monitor is instantly recognisable, with real vents, ports and controls, a sound tilt foot and matching exports. It is rejected because the room is visible straight through the side vents and because the screen reads as a grainy matte panel instead of glass.

### Structural Review

- **fastening**: PASS - Shell halves are lapped, and the controls and ports are seated in real openings.
- **load_path**: PASS - Housing to collar, dome, disc and ground is continuous in the left section.
- **stability**: PASS - Centre of mass is inside the foot with a 99.8 mm margin.
- **material_grain_direction**: N/A - No wood parts.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | crt_bezel | PASS |
| P02 | crt_housing | FAIL |
| P03 | crt_swivel_base | PASS |
| P04 | crt_tilt_collar | PASS |
| P05 | crt_picture_tube | PASS |
| P06 | crt_faceplate_glass | FAIL |
| P07 | crt_blank_badge | PASS |
| P08 | crt_dial_0 + crt_dial_1 with marks | PASS |
| P09 | crt_power_button | PASS |
| P10 | crt_power_led | PASS |
| P11 | crt_port_tray | PASS |
| P12 | crt_power_inlet + crt_power_pins | PASS |
| P13 | crt_vga_shell + crt_vga_insert | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | crt_swivel_base <-> ground | grounding | PASS | Disc underside at z=0.000; clean contact line in Macro 2. |
| J02 | crt_swivel_base <-> crt_tilt_collar | dome nested in collar | PASS | The dome rises through the collar (dome top 0.0606, collar 0.039 to 0.060). Judged from the left section; see F06 for the right one. |
| J03 | crt_tilt_collar <-> crt_housing | seated support | PASS | 3 mm bbox overlap (collar top 0.060, housing underside 0.057). |
| J04 | crt_bezel <-> crt_housing | lapped shell joint | PASS | 18.5 mm lap in Y with a clean parting seam all round. |
| J05 | crt_faceplate_glass <-> crt_bezel | glass captured behind the aperture | PASS | The glass edge is hidden behind the bezel lip on all sides. |
| J06 | Dials, LED and power button <-> bezel chin | seated controls | PASS | All are set into the chin; the button has a real clearance ring in Macro 1. |
| J07 | crt_port_tray <-> crt_housing | recessed bay | PASS | The tray sits inside a real opening, 2.3 mm behind the rear face. |
| J08 | Power inlet and VGA connector <-> crt_port_tray | panel-mounted sockets | PASS | Both are embedded in the tray wall; the inlet cavity and pins are real geometry. |

### Findings

- **F01 [S2]** — `crt_housing side vents - 02 Right and Left views, 05 left section`
  - *Observed*: The side slots appear split into black and bright sections. The bright parts are the studio backdrop seen straight through both side walls, and the black part is the tube. The left section shows a shell with nothing inside except the tube.
  - *Impact*: From either side a player can see the room through the monitor, so it reads as an empty shell. A real monitor has a chassis or shield behind the slots.
  - *Fix*: Block the line of sight with dark internal baffles, for example one thin plate 10-20 mm inside each side wall, attached to the housing floor or wall so it does not float. Two simple plates fit in the 50 free triangles. The slots must read as evenly dark in the Right and Left views.
- **F02 [S2]** — `crt_faceplate_glass - 01 hero, 02 Front and Underside, 04 Macro 1, 06 re-import`
  - *Observed*: The screen is a dark, grainy, matte panel. No clear highlight or reflection follows the glass, so its convex shape cannot be seen. The grain stays at pixel size in both the hero and the close-up, which points to render sampling noise in the glass and not to a texture.
  - *Impact*: The glass face is the main surface of this prop, and its material is unreadable. The evidence does not show that it works as glass.
  - *Fix*: Make the faceplate a dark, low-roughness surface with a clear highlight that follows the curve, using an opaque or plain alpha-blended material instead of refraction. Keep a constant gap between the back of the glass and the tube face. Re-render all views without grain.
- **F03 [S3]** — `crt_vga_shell - Macro 3`
  - *Observed*: The VGA flange and jack screws are the same grey as the tray, so only thin shadow lines show their shape.
  - *Impact*: The connector partly dissolves into the tray at close range.
  - *Fix*: Optional: give the connector shell a brighter, smoother metal than the tray.
- **F04 [S3]** — `UV0 checker - 03`
  - *Observed*: The checker squares on the bezel and housing are several times larger than those on the screen.
  - *Impact*: Texture detail is spent on the plain screen while the chin and shell, seen up close, get less.
  - *Fix*: Optional: shrink the screen islands and give the space to the bezel and chin.
- **F05 [S3]** — `crt_housing rear and top - 01 hero, 02 Back view, 03 clay, Macro 4`
  - *Observed*: The rear shell is smooth and bare, with no screws, rating label or moulded plastic texture. The taper into the rear box looks soft and slightly pinched at the top corner.
  - *Impact*: The rear looks plain compared with the detailed front.
  - *Fix*: Optional: add a fine plastic grain, screw recesses in the normal map and a blank rating plate, and tighten the taper corner.
- **F06 [S3]** — `05 right section (pedestal_tilt_joint)`
  - *Observed*: This panel is filled solid across a housing that the left section shows as hollow, and the tube appears as a hole. It looks like a capping error in the diagnostic image, not a fault in the asset.
  - *Impact*: The panel cannot be used as proof of the tilt joint, which was judged from the left section instead.
  - *Fix*: Optional: fix the cap fill for nested outlines, or cut only the collar and foot, and re-render this panel.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=4`
- **Blind Identification**: A beige 1990s CRT computer monitor with a deep bezel, a dark screen, two small knobs, a green power light, a round power button, side vents and a swivel foot. Object and era were clear at once. The task brief had already named the prop, so the test was not fully blind.
- **Summary**: PASS: both round-1 S2 findings are resolved, because baffles now make the side slots evenly dark and the screen is free of grain, with clear reflections in the Front and Underside views. No S0, S1 or S2 defect was found, and of the four optional S3 points the one-sided black line in the case seam is the most worthwhile to fix.

### Structural Review

- **fastening**: PASS - The shell halves are lapped, and the controls, ports and new vent baffles are all seated.
- **load_path**: PASS - Both sections show an unbroken path from the housing to the collar, dome, foot and ground.
- **stability**: PASS - The centre of mass is 103.9 mm inside the edge of the foot, and the lowest point is at z = 0.
- **material_grain_direction**: N/A - No wood parts.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | crt_bezel | PASS |
| P02 | crt_housing | PASS |
| P03 | crt_vent_baffles | PASS |
| P04 | crt_swivel_base | PASS |
| P05 | crt_tilt_collar | PASS |
| P06 | crt_picture_tube | PASS |
| P07 | crt_faceplate_glass | PASS |
| P08 | crt_blank_badge | PASS |
| P09 | crt_dial_0 + crt_dial_1 with marks | PASS |
| P10 | crt_power_button | PASS |
| P11 | crt_power_led | PASS |
| P12 | crt_port_tray | PASS |
| P13 | crt_power_inlet + crt_power_pins | PASS |
| P14 | crt_vga_shell + crt_vga_insert | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | crt_swivel_base <-> ground | grounding | PASS | The underside of the foot is at z = 0, with a clean contact line in Macro 2. |
| J02 | crt_swivel_base <-> crt_tilt_collar | dome nested in collar | PASS | Both sections show the collar resting on the dome (dome top z 0.0606 m, collar z 0.039 to 0.060 m). |
| J03 | crt_tilt_collar <-> crt_housing | seated support | PASS | 3 mm overlap (collar top z 0.060 m, housing underside z 0.057 m). |
| J04 | crt_bezel <-> crt_housing | lapped shell joint | PASS | The shells lap by 18.5 mm. The seam's colour differs between the right side and the rest (F01). |
| J05 | crt_faceplate_glass <-> crt_bezel | glass captured behind the opening | PASS | The glass edge is hidden behind the bezel lip on all sides. The glass shows clear reflections in the Front and Underside views, and a soft gradient in the hero view. |
| J06 | crt_picture_tube <-> crt_faceplate_glass, crt_bezel | tube seated behind the glass | PASS | The left section shows a thin, even gap between the glass and the tube face, and the rim of the tube meets the bezel. |
| J07 | crt_vent_baffles <-> crt_housing | internal light block | PASS | Both plates stand on the housing floor (plate bottom z 0.060 m, housing underside z 0.057 m). The slots read evenly dark in the Right and Left views. |
| J08 | Dials, LED and power button <-> bezel chin | seated controls | PASS | All are set into the chin, and the button has a real clearance ring in Macro 1. |
| J09 | crt_port_tray <-> crt_housing | recessed bay | PASS | The tray sits inside a real opening, 2.3 mm behind the rear face. |
| J10 | Power inlet and VGA connector <-> crt_port_tray | panel-mounted sockets | PASS | Both are set into the back wall of the tray. The inlet cavity, pins and VGA holes are real geometry, and the VGA plate now stands out from the tray. |

### Findings

- **F01 [S3]** — `Seam between crt_bezel and crt_housing, right side (+X): 01_hero_blind, 02_multiview_sheet Right view, 06_export_reimport_compare`
  - *Observed*: A hard black line runs along the right seam from about z = 0.075 m to z = 0.355 m and stops about 35 mm below the top edge. The left side and the top show the same seam as a soft beige groove. In the clay panel the right seam is only a faint groove, so the black appears to come from the texture and not from an open gap.
  - *Impact*: At normal distance it passes for a case seam. Up close, the abrupt end and the mismatch with the left side look like a baking error.
  - *Fix*: Check the baked albedo and AO on the faces inside the right seam, give those UV islands more margin and re-bake. Confirm that the Right and Left views match.
- **F02 [S3]** — `Screen opening and control recess: 04_closeup_joints Macro 1`
  - *Observed*: The lower corner of the screen opening and the round end of the control recess are made of visible straight segments.
  - *Impact*: The moulded curves look slightly low-poly at macro distance. The hero view is not affected.
  - *Fix*: If triangles can be freed elsewhere, add segments to these corners. The prop is at 4,988 of 5,000 triangles.
- **F03 [S3]** — `crt_housing: 02_multiview_sheet Back view, 04_closeup_joints Macro 4`
  - *Observed*: The case is smooth and bare, with no moulded plastic grain, screw recesses or rating label. Round 1 noted the same.
  - *Impact*: The back looks plain next to the detailed front.
  - *Fix*: Add a fine plastic grain and screw recesses to the normal map, and a blank rating plate to the albedo.
- **F04 [S3]** — `LOD1: 06_export_reimport_compare, metrics.json`
  - *Observed*: LOD1 keeps 3,794 of 4,988 triangles (76.1%). Its shape, screen opening and controls match in the comparison view.
  - *Impact*: The distance model saves little rendering cost.
  - *Fix*: Aim for about half of the LOD0 count, starting with the VGA insert, the dials and the internal tube.
