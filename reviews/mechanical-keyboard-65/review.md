# Independent Adversarial 3D Review — `mechanical-keyboard-65`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=3`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=2`
- **Blind Identification**: Compact mechanical keyboard in a dark grey case with sculpted off-white keycaps, red Esc and Enter accents and a brass rotary knob at the top right. Purpose: typing input on a desk.
- **Summary**: Rejected: the layout, knob pocket, cable termination and grounding are correct, but the keycap legends are unreadable smears at close range and decimation breaks the key grid and knob in LOD1. Raise legend texel density and rebuild LOD1 from simple keycaps instead of decimating.

### Structural Review

- **fastening**: PASS - plug seated in a recessed port, cable captured by sleeves at both ends, knob seated in its pocket
- **load_path**: PASS - keycaps to switch rows to case to bar foot and pads
- **stability**: PASS - 0.051 m stability margin, COM centred
- **material_grain_direction**: N/A - metal and plastic

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Case | PASS |
| P02 | Off-white keycaps | FAIL |
| P03 | Accent keycaps (Esc, Enter) | FAIL |
| P04 | Switch support rows | PASS |
| P05 | Knurled brass knob and indicator mark | PASS |
| P06 | USB-C port shell, plug and sleeve | PASS |
| P07 | Braided cable | PASS |
| P08 | Aviator connector (sleeve, shell, insert, pins) | PASS |
| P09 | Brass bar foot | PASS |
| P10 | Rubber pads | PASS |
| P11 | LOD1 mesh | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | keycaps <-> switch rows | seating | PASS | Sections show the keycaps resting on the row supports with real gaps beneath. |
| J02 | knob <-> case pocket | recess | PASS | The knob sits in a real circular pocket in the case (Macro 1 and section). |
| J03 | USB-C plug <-> port shell | socket | PASS | The plug enters a port shell recessed behind the case wall (section and back view); Macro 2 does not frame the port itself. |
| J04 | cable <-> USB plug sleeve | strain relief | PASS | The cable runs into the orange sleeve with no gap (Macro 2). |
| J05 | cable <-> aviator connector | strain relief | PASS | The far end terminates in a brass aviator connector resting on the desk; no free end. |
| J06 | bar foot <-> case underside | seating | PASS | The foot meets the case bottom and sets the typing angle (Macro 4). |
| J07 | rubber pads <-> ground | grounding | PASS | Min z = 0.0 across the front pads and rear strip. |

### Findings

- **F01 [S2]** — `All keycap legends (kb_keycaps_ivory, kb_keycaps_accent) - 04 Macro 1 and Macro 3`
  - *Observed*: Keycap edges render sharp, but every legend is a smeared low-resolution blob. DEL is barely readable and the Esc legend is an illegible white smudge.
  - *Impact*: Legends are the main close-up detail of a desk keyboard, and unreadable lettering fails close-up VRChat inspection.
  - *Fix*: Give the keycap top faces a dedicated UV block at 6+ texels/mm, either by shrinking hidden surfaces (case underside, keycap undersides, switch bars) or by moving to a 2048 atlas. Bake the legends without blur and confirm that Esc and DEL are clearly readable in Macros 1 and 3.
- **F02 [S2]** — `LOD1 re-import (06 middle panel) - key grid, right-hand cluster and knob`
  - *Observed*: In LOD1 the key grid becomes irregular with dark slivers between caps, most visibly around Enter and the arrow keys, and the brass knob shows dark patches. FBX and GLB are clean.
  - *Impact*: The regular key grid looks damaged at the LOD switch, so LOD1 does not match the authored shape.
  - *Fix*: Build LOD1 procedurally instead of decimating: one tapered box per key (about 10 tris) reusing the LOD0 top-face UVs, a closed 12-16 segment knob and a simplified case, with uniform gaps between keys.
- **F03 [S3]** — `kb_braided_cable - 04 Macro 2`
  - *Observed*: The braided sleeve shows blurry pixel noise instead of a readable weave. The macro is aimed at the USB-C port but leaves the port out of frame.
  - *Impact*: The cable material is not convincing up close, and the port connection can only be checked in other views.
  - *Fix*: Add a helical braid pattern to the normal and albedo maps at higher texel density, and re-aim the macro at the plug entering the port.
- **F04 [S3]** — `kb_switch_rows under the keycaps - 05 sections and metrics (60 tris)`
  - *Observed*: Each key row rests on one continuous box rather than individual switch housings.
  - *Impact*: Visible only through key gaps at grazing angles.
  - *Fix*: If budget can be reallocated, split the bars into per-key switch stubs or add a visible switch plate.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=3`
- **Blind Identification**: Compact mechanical keyboard with cream keycaps, red Esc and Enter keys, a dark grey case and a brass rotary knob at the top right. Purpose: typing at a desk. Most key legends were already readable at this distance.
- **Summary**: Passed: legends such as ESC and DEL are now sharp in close-up, and LOD1 keeps a regular key grid and a clean knob, so both round-1 S2 findings are resolved. The cable was traced to a fitting at both ends, the knob, port, foot and pads are properly seated, and three minor points remain.

### Structural Review

- **fastening**: PASS - The plug sits in a recessed port, sleeves hold the cable at both ends, the knob sits in its pocket, and four bolts are modelled in the case underside.
- **load_path**: PASS - Keycaps bear on the switch rows, then on the case, the bar foot and the pads.
- **stability**: PASS - The centre of mass is close to the middle at z = 16.9 mm, with a 50.7 mm margin.
- **material_grain_direction**: N/A - Metal, plastic and rubber.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Case | PASS |
| P02 | Off-white keycaps and spacebar | PASS |
| P03 | Accent keycaps (Esc, Enter) | PASS |
| P04 | Switch support rows | PASS |
| P05 | Knurled brass knob, cap and indicator mark | PASS |
| P06 | USB-C port shell, plug and sleeve | PASS |
| P07 | Braided cable | PASS |
| P08 | Aviator connector (sleeve, shell, insert, pins) | PASS |
| P09 | Brass bar foot | PASS |
| P10 | Rubber pads | PASS |
| P11 | Case bolts | PASS |
| P12 | FBX, LOD1 and GLB exports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Keycaps <-> Switch rows | seating | PASS | Both sections show the keycaps seated on the row supports, with real gaps between the rows. |
| J02 | Knob <-> Case pocket | recess | PASS | The grip starts at z = 23.9 mm, below the highest point of the case at 28.4 mm. Macro 1 shows the open ring of the pocket around it. |
| J03 | USB-C plug <-> Port | socket | PASS | The plug nose enters a real recess in the back wall (Macro 2) and overlaps the port shell by 0.8 mm. |
| J04 | Cable <-> USB plug sleeve | strain relief | PASS | The braided cable runs into the orange sleeve without a gap. The red tint on the case wall above the sleeve does not appear in the back view, so I read it as a reflection and not as a baked stain. |
| J05 | Cable <-> Aviator connector | strain relief | PASS | The cable runs 6.5 mm into the connector sleeve, and the connector lies on the desk at z = 0.0 mm. There is no free end. |
| J06 | Bar foot <-> Case underside | seating | PASS | The foot meets the case bottom without a gap and sets the typing angle (Macro 4). |
| J07 | Rubber pads <-> Ground | grounding | PASS | The pads reach z = 0.0 mm. Macro 4 shows the rear strip in contact with the ground. |

### Findings

- **F01 [S3]** — `LOD1 (metrics.json, middle panel of the re-import comparison)`
  - *Observed*: The key grid and knob are now clean, so round-1 F02 is resolved. LOD1 still has 3952 of 4996 triangles (21 % fewer), and the re-import drops 4 more (3948), probably degenerate faces.
  - *Impact*: The saving at distance is small.
  - *Fix*: Remove parts that cannot be seen at LOD1 distance first, such as the switch rows, case bolts and connector pins, and simplify the knob flutes. Clean up zero-area faces before export.
- **F02 [S3]** — `kb_switch_rows, seen through the key gaps (05 sections)`
  - *Observed*: Each key row still rests on one continuous box (5 boxes, 60 triangles in total) instead of individual switches. This repeats round-1 F04.
  - *Impact*: Only noticeable through the key gaps at low viewing angles.
  - *Fix*: If triangles become available, split the boxes into individual switch housings where the gaps are visible.
- **F03 [S3]** — `Keycap corners (Macro 1, Macro 3) and rim of the USB-C recess (Macro 2)`
  - *Observed*: Each keycap corner is a single flat chamfer, and the rounded ends of the port recess show corners.
  - *Impact*: The keycaps look slightly cut at macro distance, but their shape and row profile read correctly.
  - *Fix*: Soften the keycap corners with the normal map, and move a few triangles from the knob (472 for grip and cap) to the rim of the recess.
