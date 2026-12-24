# Independent Adversarial 3D Review — `camping-led-lantern`

- **Final Verdict**: **PASS** (Round 3)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=4`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=3`, `S3=3`
- **Blind Identification**: A small camping lantern: olive metal base and vented cap, clear chimney between three grey guard rods, warm vertical light tubes, a brass dimmer knob, a charging port with a rubber cover and a wire carry handle. Object and use were clear at first glance.
- **Summary**: The lantern is recognisable and structurally sound, with every joint seated and both handle ends anchored. It is rejected for a faceted handle and outline, a dark shading band above the USB port that worsens in LOD1, and light rods that are plain boxes.

### Structural Review

- **fastening**: PASS - Every part overlaps its host by 2.5-7 mm; nothing is floating.
- **load_path**: PASS - Handle to bosses to cap to three pillars to body to base is continuous.
- **stability**: PASS - Centre of mass at z=93 mm over the middle of the base, 59.5 mm margin.
- **material_grain_direction**: N/A - No wood or other directional material.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | rubber_base_ring | FAIL |
| P02 | body_collar | FAIL |
| P03 | USB port recess and usb_tongue | PASS |
| P04 | usb_flap and usb_flap_plug | PASS |
| P05 | dimmer_knob and knob_mark | PASS |
| P06 | vented_cap | FAIL |
| P07 | led_mount_lower and led_mount_upper | PASS |
| P08 | led_filament_0 to led_filament_5 | FAIL |
| P09 | guard_pillar_0 to guard_pillar_2 | PASS |
| P10 | wire_bail | FAIL |
| P11 | hinge_boss_0 and hinge_boss_180 | PASS |
| P12 | clear_cylinder | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | rubber_base_ring <-> ground | grounding | PASS | Flat underside at z=0; stability margin 59.5 mm. |
| J02 | body_collar <-> rubber_base_ring | seating | PASS | Body starts at z=20 mm and the base tops out at z=23 mm, so the body sits 3 mm deep. The black wedge in the section is this overlap, not a gap. |
| J03 | guard pillars <-> body_collar and vented_cap | mortise | PASS | Pillars run z 59-156 mm: 5 mm into the body and 7 mm into the cap. |
| J04 | clear_cylinder <-> body_collar and vented_cap | seating | PASS | Cylinder runs z 61-152 mm: 3 mm seated at each end. |
| J05 | LED rods <-> LED mounts | socket | PASS | Rods run z 66.5-145.5 mm: 2.5 mm into each mount. |
| J06 | LED mounts <-> body_collar and vented_cap | seating | PASS | Both mounts overlap their host part by 3 mm. |
| J07 | wire_bail <-> hinge bosses | pivot | PASS | Both ends traced: each turns inward and enters the boss centre (Macro 3 for one end, second section panel for both). |
| J08 | hinge bosses <-> vented_cap ring | fastener | PASS | Bosses start at x=49.5 mm, about 3 mm inside the ring wall. |
| J09 | dimmer_knob <-> body_collar | shaft seating | PASS | Knob reaches y=-51 mm against a body radius of 55 mm: 4 mm seated. |
| J10 | usb_flap <-> body_collar | flap hinge | PASS | Attached to the body with no gap, but there is no visible strap to the port (see F05). |

### Findings

- **F01 [S2]** — `wire_bail, rubber_base_ring and cap eave (hero, Macro 1, Macro 3)`
  - *Observed*: The carry handle is a visibly kinked polyline in the hero image, and Macro 3 shows it as a flat-sided strip instead of round wire (125 vertices, consistent with a five-sided section). Macro 1 shows straight segments along the rubber base outline, and Macro 3 shows hard corners on the cap eave.
  - *Impact*: The handle, base and cap form the whole outline of the lantern, so it looks low-poly even at hero distance.
  - *Fix*: Give the wire at least 8 sides and about 32 path segments, and give the base and cap outlines at least 32 segments. The prop already uses 1990 of 2000 triangles, so take them from the cap's hidden interior and the double-walled cylinder, or move the prop to the medium tier.
- **F02 [S2]** — `body_collar around the USB port (hero, front view, Macro 2, all three re-import panels)`
  - *Observed*: A dark vertical band, exactly as wide as the port, runs from the top edge of the body down to the opening. LOD1 adds more dark wedges on the olive body on both sides of the port.
  - *Impact*: It reads as a stain or a broken surface on the most visible face, and it gets worse when LOD1 loads.
  - *Fix*: Stop the port cut from bending the cylinder's normals: add a support loop around the opening or set the port in a small flat boss, then apply weighted normals. Re-bake and check the same area in LOD1.
- **F03 [S2]** — `led_filament_0 to led_filament_5 (Macro 4, hero)`
  - *Observed*: The light source is six flat cream slabs with sharp vertical edges. Metrics list 8 vertices and 12 triangles for each one, which is a plain box. There is no filament, tube end or change in brightness.
  - *Impact*: This is the focal point of the lantern, seen through a clear cylinder, and it looks like painted sticks instead of LEDs.
  - *Fix*: Make each rod a round tube with at least 8 sides and dark or metal end caps, and add a brighter core line to the emission map. Using three or four rods instead of six keeps the triangle cost low.
- **F04 [S3]** — `dimmer_knob (Macro 1, Macro 2)`
  - *Observed*: The rim is about ten coarse zigzag points, although the description calls the knob knurled.
  - *Impact*: Up close it reads as a low-poly polygon more than a grip surface.
  - *Fix*: Add fine knurling in the normal map, or change the description to a scalloped knob.
- **F05 [S3]** — `usb_flap (Macro 2)`
  - *Observed*: The rubber flap sits just below the port with no strap or hinge joining it to the opening.
  - *Impact*: It looks like a separate block stuck to the body.
  - *Fix*: Add a thin rubber strap from the top edge of the flap to the lower edge of the port.
- **F06 [S3]** — `05_cross_section.png, second panel (cap interior)`
  - *Observed*: The cap interior is drawn partly filled with crumpled orange triangles, while the first panel shows a clean cavity and the front view shows daylight through the vents. I read this as a capping fault in the section render, not a mesh defect.
  - *Impact*: This panel cannot be used to judge the cap cavity.
  - *Fix*: Move the section plane slightly off the vertex ring and render the panel again.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=2`
- **Blind Identification**: A small LED camping lantern: olive metal body and vented domed cap, black rubber base, clear chimney between three steel guard rods, four glowing vertical light tubes, a brass dimmer knob, a charging port with an open rubber cover and a round wire carry handle. Object and use were clear at first glance.
- **Summary**: The dark band at the USB port and the box-shaped light rods from round 1 are fixed, the handle is smooth, every joint is seated, and FBX, LOD1 and GLB match. It is still rejected because the rubber base outline, flagged in round 1, remains visibly polygonal up close and the cap dome shows straight steps in every side view.

### Structural Review

- **fastening**: PASS - Every part overlaps its host by 1.5 mm or more; nothing is floating.
- **load_path**: PASS - Handle to through-pin to cap to three pillars to body to base is continuous.
- **stability**: PASS - Centre of mass at z=93 mm over the middle of the base, 58.9 mm margin.
- **material_grain_direction**: N/A - No wood or other directional material.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | rubber_base_ring | FAIL |
| P02 | body_collar | PASS |
| P03 | usb_port_boss and usb_tongue | PASS |
| P04 | usb_flap and usb_flap_plug | PASS |
| P05 | dimmer_knob and knob_mark | PASS |
| P06 | vented_cap | FAIL |
| P07 | hinge_pin | PASS |
| P08 | led_mount_lower and led_mount_upper | PASS |
| P09 | led_filament_0 to led_filament_3 | PASS |
| P10 | guard_pillar_0 to guard_pillar_2 | PASS |
| P11 | wire_bail | PASS |
| P12 | clear_cylinder | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | rubber_base_ring <-> ground | grounding | PASS | Flat underside at z=0; stability margin 58.9 mm. |
| J02 | body_collar <-> rubber_base_ring | seating | PASS | Body starts at z=20 mm, below the top of the base shoulder, and the base rises inside it to z=52.8 mm. I read the dark roof-shaped line in the section as this overlap, not a gap. |
| J03 | guard pillars <-> body_collar and vented_cap | mortise | PASS | Pillars run z 59-156 mm: 5 mm into the body and 7 mm into the cap. |
| J04 | clear_cylinder <-> body_collar and vented_cap | seating | PASS | Cylinder runs z 61-150.5 mm: 3 mm seated in the body and 1.5 mm in the cap. |
| J05 | LED rods <-> LED mounts | socket | PASS | Rods run z 66.5-145.5 mm: 2.5 mm into each mount. |
| J06 | LED mounts <-> body_collar and vented_cap | seating | PASS | Lower mount sits 3 mm into the body, upper mount 1.5 mm into the cap. |
| J07 | wire_bail <-> hinge_pin ends | pivot | PASS | Both ends traced: each turns inward and enters the centre of the brass pin end (Macro 3 for one end, second section panel for both). |
| J08 | hinge_pin <-> vented_cap | fastener | PASS | Now one continuous rod from x=-60.2 to x=60.2 mm through the cap floor, so the handle load goes straight into the cap. |
| J09 | dimmer_knob <-> body_collar | shaft seating | PASS | Knob reaches y=-51 mm against a body wall at 54.7 mm: 3.7 mm seated. |
| J10 | usb_port_boss <-> body_collar | seating | PASS | Boss sits about 5 mm inside the body wall (estimated from its bounding box). The opening is a real recess with a tongue inside. |
| J11 | usb_flap <-> usb_port_boss | flap hinge | PASS | Top of the flap overlaps the lower edge of the boss by about 2 mm, so it now hangs from the port. Round 1 F05 is resolved. |

### Findings

- **F01 [S2]** — `rubber_base_ring outline (Macro 1, Macro 2) and vented_cap dome profile (Front, Back, Right and Left views)`
  - *Observed*: Round 1 F01 is only partly fixed. The handle is now smooth (264 vertices, consistent with 8 sides and 32 path segments). The lower edge of the rubber base in Macro 1 is still a row of straight segments, each roughly 20 mm long, which matches a 20-sided ring (101 vertices). The body has 30 sides, so the seam where it meets the base is an uneven polyline in Macro 1 and Macro 2. In the four side views the dome outline is also made of about three straight steps per side.
  - *Impact*: The base is the widest outline and the dome is the top outline, so the lantern still looks low-poly when it is held or seen up close on a table.
  - *Fix*: Give the base at least 30 segments, aligned with the body's 30 so the seam is clean, and add one more ring to the dome profile. The prop already uses 2000 of 2000 triangles, so free some first. For example, a 30-segment base with four profile rings adds 40, a dome ring adds about 50, and cutting the handle from 32 to 26 path segments frees 96. Moving the prop to the medium tier also works.
- **F02 [S3]** — `dimmer_knob (Macro 1, Macro 2) and description_en`
  - *Observed*: The rim still has about ten coarse V-shaped points, while the English description calls the knob knurled. Unchanged from round 1 F04.
  - *Impact*: Up close it reads as a scalloped or low-poly knob, not a knurled one.
  - *Fix*: Change the description to a scalloped knob, or add fine knurling in the normal map.
- **F03 [S3]** — `05_cross_section.png, cap interior in both panels`
  - *Observed*: Both panels now draw crumpled orange triangles across the cap cavity; in round 1 only the second panel did. Light passes straight through opposite vents in the Front and Right views, so I read this as a capping fault in the section render, not solid geometry.
  - *Impact*: The section cannot be used to judge the cap cavity.
  - *Fix*: Fill the cut face with the cavity treated as a hole, or shift the section plane slightly, and render both panels again.

## Round 3 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=4`
- **Blind Identification**: A compact LED camping lantern: olive metal body and domed, vented cap, black rubber base, clear chimney with steel guard rods around glowing vertical light tubes, a brass knob, a charging port with an open rubber cover, and a wire carry handle. Object and use were clear at first glance.
- **Summary**: The one blocking defect from round 2 is fixed: base and body now share an even, finer outline, and the dome reads as a curve in all four side views. Every joint is seated, no inverted normals are visible, and FBX, LOD1 and GLB match, so only four optional S3 points remain.

### Structural Review

- **fastening**: PASS - Every load-bearing part overlaps its host by 1.5 mm or more; nothing is floating.
- **load_path**: PASS - Handle to through-pin to cap to three pillars to body to base is continuous.
- **stability**: PASS - Centre of mass at z=93 mm over the middle of the base, 59.4 mm margin.
- **material_grain_direction**: N/A - No wood or other directional material.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | rubber_base_ring | PASS |
| P02 | body_collar | PASS |
| P03 | usb_port_boss and usb_tongue | PASS |
| P04 | usb_flap and usb_flap_plug | PASS |
| P05 | dimmer_knob and knob_mark | PASS |
| P06 | vented_cap | PASS |
| P07 | hinge_pin | PASS |
| P08 | led_mount_lower and led_mount_upper | PASS |
| P09 | led_filament_0 to led_filament_3 | PASS |
| P10 | guard_pillar_0 to guard_pillar_2 | PASS |
| P11 | wire_bail | PASS |
| P12 | clear_cylinder | PASS |
| P13 | FBX, LOD1 and GLB re-imports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | rubber_base_ring <-> ground | grounding | PASS | Flat underside at z=0; stability margin 59.4 mm. |
| J02 | body_collar <-> rubber_base_ring | seating | PASS | Body starts at z=20 mm, just below the shoulder surface it meets, and the base rises inside it to z=52.8 mm. The dark roof-shaped line in the section follows this overlap; I do not read it as a gap. |
| J03 | guard pillars <-> body_collar and vented_cap | mortise | PASS | Pillars run z 59-156 mm: 5 mm into the body and 7 mm into the cap. |
| J04 | clear_cylinder <-> body_collar and vented_cap | seating | PASS | Cylinder runs z 61-150.5 mm: 3 mm seated in the body and 1.5 mm in the cap. |
| J05 | LED rods <-> LED mounts | socket | PASS | Rods run z 66.5-145.5 mm: 2.5 mm into each mount. |
| J06 | LED mounts <-> body_collar and vented_cap | seating | PASS | Lower mount sits 3 mm into the body, upper mount 1.5 mm into the cap. |
| J07 | wire_bail <-> hinge_pin ends | pivot | PASS | Both ends traced: each turns inward at the centre height of the pin (z=155.5 mm) and enters the brass pin end (Macro 3 for one end, second section panel for both). |
| J08 | hinge_pin <-> vented_cap | fastener | PASS | One continuous rod from x=-60.2 to x=60.2 mm through the cap, so the handle load goes straight into the cap. |
| J09 | dimmer_knob <-> body_collar | shaft seating | PASS | Knob reaches y=-51 mm against a body wall at y=-55 mm: about 4 mm seated on the centre line. |
| J10 | usb_port_boss <-> body_collar | seating | PASS | Boss sits about 5 mm inside the body wall (estimated from its bounding box). The opening is a real recess with a tongue inside. |
| J11 | usb_flap <-> usb_port_boss | flap hinge | PASS | Top of the flap overlaps the lower edge of the boss by 2.2 mm, so it hangs from the port. |

### Findings

- **F01 [S3]** — `rubber_base_ring and body_collar edges (Macro 1, Macro 2), vented_cap lower edge and dome (Macro 3)`
  - *Observed*: Round 2 F01 (S2) is fixed. Base and body now have 97 vertices each, and the edge spacing in Macro 1 fits 32 segments on both, so the seam between them is an even curve. At 32 segments the base outline is at most about 0.3 mm off a true circle, against 0.8 mm with the earlier 20. The dome reads as a curve in all four side views. Short straight segments can still be made out in the macros.
  - *Impact*: Only noticeable at macro distance; the hero, side and top views look round.
  - *Fix*: Optional: if the prop ever moves to a larger triangle budget, raise the base, body and cap to 40 or more segments.
- **F02 [S3]** — `dimmer_knob (Macro 1, Macro 2)`
  - *Observed*: The rim still has about a dozen coarse V-shaped points. The English description now says scalloped instead of knurled, so text and model agree.
  - *Impact*: The knob looks slightly low-poly up close.
  - *Fix*: Optional: round the notches, or add fine ridges in the normal map.
- **F03 [S3]** — `05_cross_section.png, cap interior in both panels`
  - *Observed*: Both panels still draw crumpled orange triangles across the cap cavity, as in round 2. The other evidence speaks against real geometry there: the mesh has no open or non-manifold edges, the cap's 263 vertices and 550 triangles fit one cavity with eight openings, and light passes straight through opposite vents in the side views.
  - *Impact*: This is an evidence problem, not a model defect: the section alone cannot be used to judge the cap cavity.
  - *Fix*: Optional: fill the cut face with the cavity treated as a hole, or shift the section plane slightly, and render both panels again.
- **F04 [S3]** — `LOD1 (06, metrics.json)`
  - *Observed*: LOD1 has 1664 triangles against 1998, a saving of about 17%. It matches LOD0 visually, and its vertex and triangle counts fit the same topology, so no part is lost and no vent is closed.
  - *Impact*: Switching to LOD1 gives little performance benefit.
  - *Fix*: Optional: reduce the handle (460 triangles in LOD0) and the small parts further in LOD1.
