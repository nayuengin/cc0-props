# Independent Adversarial 3D Review — `mechanical-keyboard-65-retro`

- **Final Verdict**: **PASS** (Round 1)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=4`

## Round 1 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=4`
- **Blind Identification**: A compact retro 65 percent mechanical keyboard: beige case, off-white and grey keycaps, red Esc and Enter, and a knurled knob at top right. Object and purpose were obvious without metadata.
- **Summary**: PASS with no S0, S1 or S2: caps, switch bars, case, knob, bar foot and cable fittings are all seated, normals are clean, and FBX, LOD1 and GLB match. Four optional S3 items cover USB legibility, keycap shape, section framing and connector finish.

### Structural Review

- **fastening**: PASS - Caps, knob, bar foot, bolts and cable fittings are all seated, with no floating part visible.
- **load_path**: PASS - Keycaps to switch bars to case to bar foot and pads to ground is legible in the section.
- **stability**: PASS - Grounded at z=0 with a 50.7 mm stability margin.
- **material_grain_direction**: N/A - Moulded plastic and metal parts only.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | kb_case with key well, knob pocket and USB port | PASS |
| P02 | kb_keycaps_ivory, kb_keycaps_accent and kb_spacebar | PASS |
| P03 | kb_switch_rows | PASS |
| P04 | kb_knob_grip, kb_knob_cap and kb_knob_mark | PASS |
| P05 | kb_usb_shell, kb_usb_plug and kb_usb_sleeve | PASS |
| P06 | kb_braided_cable | PASS |
| P07 | kb_aviator_shell, sleeve, insert and pins | PASS |
| P08 | kb_bar_foot | PASS |
| P09 | kb_rubber_pads | PASS |
| P10 | kb_case_bolts | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | kb_rubber_pads <-> Ground | grounding | PASS | min_z is 0.0: two front pads plus a strip under the bar foot. Macro 4 shows the strip in contact. |
| J02 | kb_bar_foot <-> kb_case | embedded | PASS | The foot meets the case underside with no gap in Macro 4 and in the knob_pocket_and_foot section. |
| J03 | kb_keycaps and kb_spacebar <-> kb_switch_rows | seated on switch bars | PASS | Both sections show each cut cap carried by a bar below it. No cap floats. |
| J04 | kb_switch_rows <-> kb_case | seated on deck | PASS | The bars stand on the case deck in both sections. |
| J05 | kb_knob_grip <-> kb_case pocket | recessed pocket | PASS | Macro 1 shows a real round pocket with clearance, and the section shows the knob bearing on the case. |
| J06 | kb_knob_cap <-> kb_knob_grip | embedded | PASS | 1.8 mm overlap (z 0.0334-0.0352). |
| J07 | kb_usb_shell and kb_usb_plug <-> kb_case port | plug in recessed port | PASS | The shell (y 0.0434-0.0464) and plug nose (from y 0.0456) sit inside the rear face (y 0.049) and overlap each other by 0.8 mm. Contact inside the slot cannot be resolved in 05 (F01, F03). |
| J08 | kb_braided_cable <-> kb_usb_sleeve and kb_aviator_sleeve | strain-relief sleeve | PASS | The cable enters each sleeve by about 6.5 mm, and each sleeve enters its connector by about 1 mm. |
| J09 | kb_aviator_shell <-> Ground | resting free end | PASS | The free end is a real connector with insert and pins, resting on the floor at z=0. The cable does not end in mid-air. |
| J10 | kb_case_bolts <-> kb_case | fastener | PASS | Bolt heads sit against the underside with no visible gap in the side and underside views. |

### Findings

- **F01 [S3]** — `kb_usb_shell and kb_usb_plug at the rear port, 04 Macro 2`
  - *Observed*: The right-angle plug hides its metal shell, the dark slot behind it is visibly larger than the connector, and the rounded ends of the port show a few straight segments. Bounds place the shell and the plug nose inside the case rear face.
  - *Impact*: The plug is seated, but the insertion is hard to read at close range.
  - *Fix*: Shrink the slot to about 0.5 mm clearance around the shell, leave about 1 mm of metal visible, and use at least 6 segments per rounded port end.
- **F02 [S3]** — `kb_keycaps_ivory and kb_keycaps_accent, 04 Macros 1 and 3`
  - *Observed*: Keycap corners are single flat chamfers, which gives octagonal tops, and the tops have no visible dish.
  - *Impact*: The caps look simplified at roughly 10 cm; at normal desk distance they read correctly.
  - *Fix*: Add a shallow dish through the normal map. If triangles allow, use two-segment corners on Esc, Enter and the outer columns.
- **F03 [S3]** — `05_cross_section.png, both panels`
  - *Observed*: The keyboard fills only about 115 px and 170 px of the 560 px panels, roughly 1 mm per pixel. Caps, switch bars, case, knob and bar foot are legible; the inside of the USB slot is not.
  - *Impact*: This is an evidence limit, not an asset defect: USB seating had to be judged from bounds and Macro 2.
  - *Fix*: Frame the section cameras to the cut part's bounds and add a separate crop for the USB port.
- **F04 [S3]** — `kb_usb_plug, 04 Macro 2`
  - *Observed*: The brushed-metal finish smears into a blotchy highlight along the top bevel, and the side face is a flat grey.
  - *Impact*: The plug reads closer to painted plastic than to brushed metal.
  - *Fix*: Give the connector UV islands more texture resolution and a cleaner bevel normal.
