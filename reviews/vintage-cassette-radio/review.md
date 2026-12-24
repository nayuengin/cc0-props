# Independent Adversarial 3D Review — `vintage-cassette-radio`

- **Final Verdict**: **PASS** (Round 3)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=8`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=2`, `S2=0`, `S3=4`
- **Blind Identification**: A 1980s-style portable stereo radio-cassette recorder (boombox) with two round speakers, a cassette window showing two reels, piano-style transport keys, an FM/AM tuning scale, two knobs, a folding metal handle and a telescopic antenna. Use: playing tapes and radio. Recognised immediately.
- **Summary**: LOD0 is a convincing radio-cassette with real cavities, a pinned handle and four grounded feet, but both speaker cones have inverted normals and will disappear in Unity. LOD1 also loses its feet, knobs, keys and lugs and floats 8.1 mm above the ground, so the prop is rejected on two S1 findings.

### Structural Review

- **fastening**: PASS - in LOD0 the handle bar is pinned through both lugs and the antenna is held by its swivel and clip; LOD1 loses the lugs (F02).
- **load_path**: PASS - in LOD0 the carrying load runs from handle to pins to lugs to cabinet, and the weight runs through four feet to the ground; LOD1 has no feet (F02).
- **stability**: PASS - the LOD0 stability margin is 45 mm; the LOD1 base starts 8.1 mm above the ground (F02).
- **material_grain_direction**: N/A - there is no wood.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | radio_cabinet | PASS |
| P02 | radio_baffle and radio_control_panel | PASS |
| P03 | speaker bezels, bezel cloth and surrounds (L/R) | PASS |
| P04 | radio_speaker_cone_l and radio_speaker_cone_r | FAIL |
| P05 | speaker dust caps and magnets (L/R) | PASS |
| P06 | deck well, deck door and deck window | PASS |
| P07 | cassette, tape packs, hubs and spindles | PASS |
| P08 | dial plate, marks, needle and dial window | PASS |
| P09 | six transport keys and key slot | PASS |
| P10 | volume and tuning knobs with pointers | PASS |
| P11 | band switch and power lamp | PASS |
| P12 | handle bar, grip, lugs and pins | PASS |
| P13 | antenna, swivel and clip | PASS |
| P14 | four rubber feet (LOD0) | PASS |
| P15 | battery hatch, latch, spec plate and cabinet screws | PASS |
| P16 | LOD1 mesh | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | radio_foot (x4) <-> ground | grounding | PASS | All four feet reach z=0 in LOD0 and Macro 4 shows contact. |
| J02 | radio_foot (x4) <-> radio_cabinet | seat | PASS | The feet run 2.8 mm up into the cabinet base, so they are not surface-glued. |
| J03 | radio_handle_bar <-> radio_handle_lugs through radio_handle_pin | hinge pin | PASS | Macro 3 shows the bar end between two lug plates with a pin through them. Metrics put the pin inside the bounds of the bar and both plates. |
| J04 | radio_handle_lugs <-> radio_cabinet top | moulded-in mount | PASS | The lugs sit 1.4 mm into the top shell and share its material, so they read as moulded with the case. |
| J05 | radio_antenna <-> radio_antenna_swivel | socket | PASS | The rod starts inside the swivel post. The other end is a free tip, as on a real folded antenna. |
| J06 | radio_antenna <-> radio_antenna_clip | rest clip | PASS | The rod is held near mid-span by a clip that is seated 2 mm into the cabinet top. |
| J07 | radio_speaker_cone_l/r <-> speaker surround and baffle | driver mount | FAIL | The cones are positioned correctly, but their visible faces are inverted (F01). |
| J08 | cassette <-> deck spindles, deck well and deck door | nested assembly | PASS | The left panel of 05 shows a real recessed well behind the door, and Macro 1 shows the spindles inside the toothed hubs. |
| J09 | radio_transport_key_1..6 <-> radio_key_slot | key slot | PASS | The keys pass through a real opening in the baffle and meet the slot plate behind it. |
| J10 | radio_knob_volume and radio_knob_tuning <-> radio_control_panel | seat | PASS | Both knobs overlap the panel front by 0.4 mm and show no gap in the Top view. |
| J11 | LOD1 body <-> feet, handle lugs, knobs and keys | LOD parity | FAIL | The supports and controls are missing in LOD1 (F02). |

### Findings

- **F01 [S1]** — `radio_speaker_cone_l and radio_speaker_cone_r (03, Normals panel)`
  - *Observed*: Both speaker cones are solid red in the normals view, which means their visible faces point into the cabinet. They are open single-sided shells of 72 triangles each. The whole prop has 1343 boundary edges.
  - *Impact*: With backface culling in Unity the cones will vanish from the front, leaving the dust caps hanging in open holes with the cabinet interior visible.
  - *Fix*: Flip both cones so their normals face the front (-Y), or give each cone a closed wall about 0.8 mm thick. The Normals panel must be completely blue. Check the remaining open shells at the same time.
- **F02 [S1]** — `LOD1 mesh (06, centre panel, and metrics reimport.lod1)`
  - *Observed*: All four feet, both knobs, all six transport keys, the power lamp, the band switch and the white tape hubs are gone, and the handle lugs are no longer visible. The key bay is an empty black slot. The flat silver baffle shows warped, chrome-like smears around the speakers. The LOD1 box starts at z=0.00812 instead of 0, and its depth is 0.1207 m instead of 0.1284 m.
  - *Impact*: LOD1 floats 8.1 mm above the ground, loses its supports and its controls, and has broken shading on the main front face.
  - *Fix*: Build LOD1 part by part instead of collapsing the whole mesh. Keep the feet as simple boxes, the knobs as 12-sided cylinders, the keys as six simple wedges, and keep the lugs, pins, lamp and hubs. Take the reduction from the two perforated bezels (536 triangles each) and the handle bar (316). Leave the baffle and control panel undecimated so they stay flat. LOD1 must return to z=0 and to 0.128 m depth.
- **F03 [S3]** — `Speakers (04 Macro 2 and Macro 4)`
  - *Observed*: The cone is a featureless brown-grey surface. The surround and the outer bezel ring show short straight segments, and the perforations are hexagonal at macro distance.
  - *Impact*: The speakers look round and convincing in the hero view but plain at very close range.
  - *Fix*: While fixing F01, add two or three concentric ribs and a paper texture to the cone in normal and albedo, and a crisp rim where the dust cap meets the cone.
- **F04 [S3]** — `Cabinet sides (02 Right and Left)`
  - *Observed*: On the right side the front half shows a pebbled surface while the rear half looks smooth. The left side looks smooth on both halves.
  - *Impact*: The two halves of one cabinet do not look like the same moulded plastic.
  - *Fix*: Check the normal strength and texel density of the side UV islands and use the same pebble grain on both halves and both sides.
- **F05 [S3]** — `Band switch (01, metrics radio_band_switch_plate and radio_band_switch_slider)`
  - *Observed*: The slot is a black plate standing 0.6 mm proud of the panel, with the slider sitting on top of it.
  - *Impact*: It reads as a switch from normal distance, but up close there is no slot for the slider to move in.
  - *Fix*: Cut a shallow recess about 1.5 mm deep into the control panel and seat the slider inside it.
- **F06 [S3]** — `Printed marks (metrics: dial marks, spec print, cassette stripes, key symbols)`
  - *Observed*: The printing is made of separate single-sided planes. The dial marks and the spec print sit only 0.3 mm in front of their plates.
  - *Impact*: Planes this close to a surface can flicker at a distance in VRChat. They also use about 145 triangles in a prop that has only 55 to spare.
  - *Fix*: Bake the printed marks into the albedo of the dial plate, spec plate, cassette and keys, and spend the recovered triangles on F05.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=1`, `S2=0`, `S3=6`
- **Blind Identification**: A 1980s-style portable stereo radio-cassette player (boombox). I saw two round speakers with perforated rings, a cassette window with two reels, six piano-style keys, an FM/AM tuning scale with an orange needle, two knobs, a folding metal carry handle and a telescopic antenna lying along the top. Use: playing tapes and radio. Recognised immediately.
- **Summary**: Both S1 defects from round 1 are fixed: the normals view is fully blue, and LOD1 keeps its feet, controls and ground contact. The rebuilt speaker cones have only 12 sides and leave black gaps of up to about 1 mm against their surrounds, so the prop is rejected on one new S1 finding.

### Structural Review

- **fastening**: PASS - the handle bar is pinned through both lugs, the antenna is held by its swivel and clip, and the feet, lugs, swivel and clip are seated in the cabinet. The one visible joint that does not close is the speaker cone rim (F01).
- **load_path**: PASS - the carrying load runs from the handle through the pins and lugs into the cabinet, and the weight runs through four feet to the ground. LOD1 shows the same supports.
- **stability**: PASS - the centre of mass is over the feet with a 44.6 mm margin, and the model starts at z=0.
- **material_grain_direction**: N/A - there is no wood.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | radio_cabinet | PASS |
| P02 | radio_baffle and radio_control_panel | PASS |
| P03 | speaker bezels, bezel cloth and surrounds (L/R) | PASS |
| P04 | radio_speaker_cone_l and radio_speaker_cone_r | FAIL |
| P05 | speaker dust caps and magnets (L/R) | PASS |
| P06 | deck well, deck door and deck window | PASS |
| P07 | cassette halves, stripes, tape packs, hubs and spindles | PASS |
| P08 | dial plate, marks, needle and dial window | PASS |
| P09 | six transport keys, key symbols and key slot | PASS |
| P10 | volume and tuning knobs with pointers | PASS |
| P11 | band switch and power lamp | PASS |
| P12 | handle bar, grip, lugs and pins | PASS |
| P13 | antenna, swivel and clip | PASS |
| P14 | four rubber feet | PASS |
| P15 | battery hatch, latch, spec plate and cabinet screws | PASS |
| P16 | LOD1 mesh | PASS |
| P17 | FBX and GLB exports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | radio_foot (x4) <-> ground | grounding | PASS | LOD0 and LOD1 both start at z=0, and Macro 4 shows the foot touching the floor. |
| J02 | radio_foot (x4) <-> radio_cabinet | seat | PASS | The feet run 2.8 mm up into the cabinet base, so they are not surface-glued. |
| J03 | radio_handle_bar <-> radio_handle_lugs through radio_handle_pin | hinge pin | PASS | Macro 3 shows the bar end between two lug plates with the pin through them. Both ends of the handle are held this way. |
| J04 | radio_handle_lugs <-> radio_cabinet top | moulded-in mount | PASS | The lugs sit 1.4 mm into the top shell and share its material. |
| J05 | radio_antenna <-> radio_antenna_swivel | socket | PASS | The rod starts 8.8 mm inside the swivel post. The other end is a free tip, as on a real folded antenna. |
| J06 | radio_antenna <-> radio_antenna_clip | rest clip | PASS | The rod rests in a clip about two thirds of the way along, and the clip is seated 2 mm into the cabinet top. |
| J07 | radio_speaker_cone_l/r <-> radio_speaker_surround_l/r | bonded rim | FAIL | The corners of the 12-sided cone reach the surround, but the straight sides between them leave black gaps (F01). |
| J08 | radio_speaker_cone_l/r <-> speaker magnet and dust cap | seat | PASS | The cone neck overlaps the magnet by 2.2 mm and the dust cap covers the neck. The right panel of 05 shows both drivers behind the baffle. |
| J09 | cassette <-> deck spindles, deck well and deck door | nested assembly | PASS | 05 shows a real recessed well behind the door, and Macro 1 shows the spindles inside the toothed hubs. The missing side wall of the cassette is hidden (F07). |
| J10 | radio_transport_key_1..6 <-> radio_key_slot | key slot | PASS | The keys pass through a real opening in the baffle and overlap the slot plate behind it by 0.3 mm. |
| J11 | radio_knob_volume and radio_knob_tuning <-> radio_control_panel | seat | PASS | Both knobs overlap the panel front by 0.4 mm and show no gap in the Top view. |
| J12 | LOD1 <-> LOD0 | LOD parity | PASS | The feet, lugs, knobs, keys, lamp, switch and tape hubs are all present in LOD1. Its height and depth match LOD0 and its width differs by 0.24 mm. |

### Findings

- **F01 [S1]** — `radio_speaker_cone_l and radio_speaker_cone_r against their surrounds (04, Macro 2)`
  - *Observed*: The rebuilt cone has only 12 sides, so its edge is a visible polygon inside a much rounder surround. Black crescent-shaped gaps show between its straight sides and the surround on the left and bottom of Macro 2. A 12-sided rim with a 33 mm radius falls up to 1.1 mm short of a true circle, which matches the size of the gaps.
  - *Impact*: The speakers are the largest features on the front. At close range the cones look like cut polygons, and the gaps read as open slits into the dark cabinet.
  - *Fix*: Rebuild each cone with 36 sides to match the surround, and tuck its rim at least 1 mm under the inner edge of the surround all the way round. A single wall facing the front (-Y) is enough because the cabinet is closed behind it. That costs 72 triangles per cone, 44 fewer in total than now. Macro 2 must then show no black slivers, and the Normals panel must stay completely blue.
- **F02 [S3]** — `LOD1 mesh (06, centre panel, and metrics lod1_triangles)`
  - *Observed*: LOD1 now matches LOD0 in shape, but it has 4465 triangles against 4989, a cut of only 10.5%.
  - *Impact*: It is safe to use but saves almost nothing when the radio is far away, which is the reason to have an LOD1.
  - *Fix*: Aim for at least 30% below LOD0 (about 3500 triangles) without closing any opening. Use fewer sides on the bezels, surrounds, knobs and tape reels, four-sided bezel holes, and a simpler handle bar and cabinet bevel, and move the printed marks into the texture. Keep the feet, lugs, knobs and keys in place.
- **F03 [S3]** — `Speaker cones and dust caps (04, Macro 2)`
  - *Observed*: The cone is still a plain brown-grey surface, and the dust cap fades into it without a clear edge. This is unchanged since round 1 (F03).
  - *Impact*: The speakers look convincing in the hero view but plain at close range.
  - *Fix*: While rebuilding the cones for F01, add two or three concentric ribs and a fine paper grain in the normal and albedo maps, and a thin dark line where the cap meets the cone.
- **F04 [S3]** — `Cabinet sides (02, Right and Left)`
  - *Observed*: The front half of the right side shows a pebbled surface and the rear half looks smooth. The left side looks smooth on both halves. This is unchanged since round 1 (F04).
  - *Impact*: The two halves of one cabinet do not look like the same moulded plastic.
  - *Fix*: Use the same grain size and normal strength on both halves and both sides, and check that the side UV islands have the same texel density.
- **F05 [S3]** — `Band switch (01, and metrics for radio_band_switch_plate and radio_band_switch_slider)`
  - *Observed*: The black slot plate still stands 0.6 mm proud of the control panel, with the slider on top of it. This is unchanged since round 1 (F05).
  - *Impact*: It reads as a switch from normal distance, but up close there is no slot for the slider to move in.
  - *Fix*: Cut a recess about 1.5 mm deep into the control panel and seat the slider inside it.
- **F06 [S3]** — `Printed marks (metrics: dial marks, spec print, cassette stripes, key symbols)`
  - *Observed*: The printing is still made of separate single-sided planes that use 145 triangles. The dial marks and spec print sit 0.3 mm in front of their plates, and the cassette stripes 0.2 mm. This is unchanged since round 1 (F06).
  - *Impact*: Planes this close to a surface can flicker at a distance in VRChat, and they take triangles from a prop that has only 11 to spare.
  - *Fix*: Bake the marks into the albedo of the dial plate, spec plate, cassette and keys, and spend the recovered triangles on F05 and F07.
- **F07 [S3]** — `Cassette shell (metrics: radio_cassette_front and radio_cassette_back)`
  - *Observed*: The cassette is made of two separate 2.9 mm plates with 6.8 mm of open space between them. No part forms the side walls, so nothing joins the front half to the rear half.
  - *Impact*: The deck door hides the open edge from normal viewpoints, so this does not block acceptance. It would show if the deck were opened or the cassette were reused on its own.
  - *Fix*: Join the two halves with a simple side wall (8 triangles).

## Round 3 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=8`
- **Blind Identification**: A 1980s-style portable stereo radio-cassette player (boombox). I saw two round speakers behind perforated silver rings, a cassette window with two reels, six piano-style keys with playback symbols, an FM/AM tuning scale with an orange needle, two knobs, a small slide switch, a metal carry handle with a black grip, and a telescopic antenna lying along the top. Use: playing tapes and listening to the radio. Recognised immediately.
- **Summary**: The S1 defect from round 2 is fixed: the speaker cones now sit behind their surrounds with no visible black gaps, and the normals view is fully blue. I found no S0, S1 or S2 defects in the six evidence images or the metrics, so the prop passes with eight optional S3 items.

### Structural Review

- **fastening**: PASS - the handle bar is pinned through both pairs of lugs, the antenna is held by its swivel and clip, and the feet, lugs, bezels, knobs and keys all overlap the parts that carry them.
- **load_path**: PASS - the carrying load runs from the handle through the pins and lugs into the cabinet top. The weight runs through the cabinet walls, which 05 shows as continuous, into four feet.
- **stability**: PASS - the centre of mass is over the feet with a 44.6 mm margin, and the model starts at z=0.
- **material_grain_direction**: N/A - there is no wood.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | radio_cabinet | PASS |
| P02 | radio_baffle and radio_control_panel | PASS |
| P03 | speaker bezels, bezel cloth and surrounds (L/R) | PASS |
| P04 | radio_speaker_cone_l and radio_speaker_cone_r | PASS |
| P05 | speaker dust caps and magnets (L/R) | PASS |
| P06 | deck well, deck door and deck window | PASS |
| P07 | cassette halves, stripes, tape packs, hubs and spindles | PASS |
| P08 | dial plate, marks, needle and dial window | PASS |
| P09 | six transport keys, key symbols and key slot | PASS |
| P10 | volume and tuning knobs with pointers | PASS |
| P11 | band switch and power lamp | PASS |
| P12 | handle bar, grip, lugs and pins | PASS |
| P13 | antenna, swivel and clip | PASS |
| P14 | four rubber feet | PASS |
| P15 | battery hatch, latch, spec plate and cabinet screws | PASS |
| P16 | LOD1 mesh | PASS |
| P17 | FBX and GLB exports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | radio_foot (x4) <-> ground | grounding | PASS | LOD0, LOD1, FBX and GLB all start at z=0, and Macro 4 shows the foot touching the floor. |
| J02 | radio_foot (x4) <-> radio_cabinet | seat | PASS | The feet run 2.8 mm up into the cabinet base, so they are not surface-glued. |
| J03 | radio_handle_bar <-> radio_handle_lugs through radio_handle_pin | hinge pin | PASS | Macro 3 shows the bar end between two lug plates with the pin through them. The metrics show mirrored parts at the other end. |
| J04 | radio_handle_lugs <-> radio_cabinet top | moulded-in mount | PASS | The lugs sit 1.4 mm into the top shell. |
| J05 | radio_antenna <-> radio_antenna_swivel | socket | PASS | The rod starts 8.8 mm inside the swivel post, and the post sits 2 mm into the cabinet top. The other end is a free tip, as on a real folded antenna. |
| J06 | radio_antenna <-> radio_antenna_clip | rest clip | PASS | The rod rests in a clip about two thirds of the way along, and the clip is seated 2 mm into the cabinet top. |
| J07 | radio_speaker_cone_l/r <-> radio_speaker_surround_l/r | covered rim | PASS | The S1 finding from round 2 (F01) is fixed. The cone rim now has 18 sides and a radius of 35.6 mm, or 35.1 mm at its narrowest, and the surround covers it all the way round. Macro 2 shows no black gap between the two parts. They still do not touch in depth (F02). |
| J08 | radio_speaker_cone_l/r <-> speaker magnet and dust cap | seat | PASS | The cone neck overlaps the magnet by 2.2 mm and the dust cap covers the neck. The right panel of 05 shows both drivers behind the baffle. |
| J09 | radio_speaker_bezel_l/r <-> radio_baffle | seat | PASS | The bezels overlap the baffle front by 0.5 mm, and Macro 4 shows no gap along the lower edge. |
| J10 | radio_deck_door <-> radio_deck_well | seat | PASS | The door reaches 0.5 mm past the front edge of the well, and 05 shows a real recessed well behind it. |
| J11 | cassette <-> deck spindles and deck well | nested assembly | PASS | Macro 1 shows both spindles inside the toothed hubs. The cassette has no side walls, but the door hides this (F07). |
| J12 | radio_transport_key_1..6 <-> radio_key_slot | key slot | PASS | The keys pass through a real opening in the baffle and overlap the slot plate behind it by 0.3 mm. |
| J13 | radio_knob_volume and radio_knob_tuning <-> radio_control_panel | seat | PASS | Both knobs overlap the panel front by 0.4 mm and show no gap in the Top view. |
| J14 | radio_dial_needle <-> radio_control_panel | captured ends | PASS | The needle runs 0.6 mm past the dial window at the top and bottom, within the thickness of the panel, so it does not float in front of the scale. |
| J15 | radio_battery_hatch <-> radio_cabinet rear wall | inset panel | PASS | The hatch sits 2.4 mm into the rear wall and stands 0.4 mm proud of it. |
| J16 | LOD1 <-> LOD0 | LOD parity | PASS | The feet, lugs, knobs, keys, lamp, switch and reels are all present in LOD1, and the bezel perforations are still visible. Height and depth match LOD0 and the width differs by 0.24 mm. The bezels look coarser (F01). |
| J17 | FBX and GLB <-> authored model | export parity | PASS | Both files have 4989 triangles, the same bounding box as the authored model and both materials. The FBX and GLB panels in 06 look the same. |

### Findings

- **F01 [S3]** — `LOD1 speaker bezels (06, centre panel)`
  - *Observed*: The inner edge of both bezels is now a visible polygon with roughly ten sides, while LOD0 beside it looks round. The perforations and all supports are still there. LOD1 has 3642 triangles against 4989, a cut of 27%, so F02 from round 2 is mostly met.
  - *Impact*: The speakers may visibly change shape when the engine switches from LOD0 to LOD1. No opening is closed, no support is lost and the outline of the radio is unchanged, so this does not block acceptance.
  - *Fix*: Give the bezel opening in LOD1 at least 16 sides. Save triangles on parts that cannot be seen instead, such as the magnets and the rear faces of the cones.
- **F02 [S3]** — `radio_speaker_cone_l/r against radio_speaker_surround_l/r (metrics)`
  - *Observed*: The back of the surround is at Y -45.2 mm and the front of the cone is at Y -44.6 mm. The rim is covered by the surround but sits 0.6 mm behind it, so the two parts do not touch.
  - *Impact*: The surround hides this space in every supplied view and the cabinet is closed behind it, so it does not block acceptance. A real cone would be bonded to its surround.
  - *Fix*: Move the inner edge of each surround back until it sinks about 0.5 mm into the cone face. This needs no extra triangles.
- **F03 [S3]** — `Speaker cones and dust caps (04, Macro 2)`
  - *Observed*: The cone shape is now correct, but its surface is still plain brown-grey and the dust cap fades into it without a clear edge. The surface has not changed since round 1.
  - *Impact*: The speakers look convincing in the hero view but plain at close range.
  - *Fix*: Add two or three concentric ribs and a fine paper grain in the normal and albedo maps, and a thin dark line where the cap meets the cone.
- **F04 [S3]** — `Cabinet sides (02, Right, Left and Underside)`
  - *Observed*: In the Right view the front half shows a pebbled grain and the rear half looks smooth. The left side looks smooth in the Left view but strongly pebbled in the Underside view. The mismatch on the right side has not changed since round 1.
  - *Impact*: The two halves of the cabinet do not look like the same moulded plastic.
  - *Fix*: Use the same grain size and normal strength on both halves and both sides, and check that the side UV islands have the same texel density.
- **F05 [S3]** — `Band switch (01, and metrics for radio_band_switch_plate and radio_band_switch_slider)`
  - *Observed*: The black plate still stands 0.6 mm proud of the control panel, with the slider on top of it. This has not changed since round 1.
  - *Impact*: It reads as a switch from normal distance, but up close there is no slot for the slider to move in.
  - *Fix*: Cut a recess about 1.5 mm deep into the control panel and seat the slider inside it.
- **F06 [S3]** — `Printed marks (metrics: dial marks, spec print, cassette stripes, key symbols)`
  - *Observed*: The printing is still made of separate single-sided planes that use 145 triangles. The dial marks and spec print sit 0.3 mm in front of their plates and the cassette stripes 0.2 mm. None of the renders shows flicker.
  - *Impact*: Planes this close to a surface can flicker at long range, and they take triangles from a prop that has only 11 to spare.
  - *Fix*: Bake the marks into the albedo of the dial plate, spec plate, cassette and keys, and use the recovered triangles for F05, F07 and F08.
- **F07 [S3]** — `Cassette shell (metrics: radio_cassette_front and radio_cassette_back)`
  - *Observed*: The cassette is still two separate 2.9 mm plates with 6.8 mm of open space between them and no side walls. This has not changed since round 2.
  - *Impact*: The deck door hides the open edge from outside, so this does not block acceptance. It would show if the deck were opened or the cassette were reused on its own.
  - *Fix*: Join the two halves with a simple side wall (8 triangles).
- **F08 [S3]** — `LOD0 speaker bezels (04, Macro 2 and Macro 4)`
  - *Observed*: At macro range the inner edge of the bezel shows straight segments with corners, and the perforations are six-sided. In the hero and Front views the opening looks round.
  - *Impact*: The facets show only when a speaker fills the view, and they are not on the outline of the radio.
  - *Fix*: Add sides to the inner edge of the bezel, using triangles freed by F06. The perforations can stay six-sided if that is the intended design.
