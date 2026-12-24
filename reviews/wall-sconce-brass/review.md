# Independent Adversarial 3D Review — `wall-sconce-brass`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=3`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=3`, `S3=3`
- **Blind Identification**: A brass wall light: round backplate, gooseneck arm, domed shade holder with thumbscrews and a glowing white glass globe. Object and use were clear at first glance.
- **Summary**: The sconce is recognisable and well constructed, with the arm socketed at both ends and the globe properly clamped. It is rejected because the globe is a flat glowing shape with no visible ribs or glass quality, LOD1 visibly damages the brass, and the knurled holder looks like a mesh error up close.

### Structural Review

- **fastening**: PASS - Two wall screws and three thumbscrews are present, correctly oriented and seated.
- **load_path**: PASS - Globe to thumbscrews to gallery to arm to hub to backplate is continuous.
- **stability**: PASS - Wall-mounted, so the negative free-standing margin (-11.1 mm) is expected.
- **material_grain_direction**: N/A - No wood or other directional material.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | backplate | PASS |
| P02 | mounting_screw_left and mounting_screw_right | PASS |
| P03 | hub_collar | PASS |
| P04 | gooseneck_arm | PASS |
| P05 | knurled_gallery | FAIL |
| P06 | milk_glass_globe | FAIL |
| P07 | lampholder | PASS |
| P08 | bulb | PASS |
| P09 | thumbscrew_0 to thumbscrew_2 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | backplate <-> wall | flush mounting | PASS | Flat rear face at y=109.7 mm, the rearmost point of the prop. |
| J02 | mounting screws <-> backplate | fastener | PASS | Slotted heads face the installer and the screws are seated in the plate. They end 5 mm short of the wall side, which is hidden in use. |
| J03 | hub_collar <-> backplate | boss | PASS | Hub reaches y=100.2 mm and the plate starts at y=98.2 mm: 2 mm lap. |
| J04 | gooseneck_arm <-> hub_collar | socket | PASS | Wall end traced: the arm runs about 15 mm into the hub. |
| J05 | gooseneck_arm <-> knurled_gallery neck | socket | PASS | Lamp end traced: the section shows the arm inside the neck collar. |
| J06 | milk_glass_globe neck <-> knurled_gallery | seating | PASS | Globe top at z=169.2 mm and gallery bottom at z=150 mm: 19 mm inside the holder. |
| J07 | thumbscrews <-> globe neck | clamp | PASS | Screw tips reach 28.8 mm from the globe axis against a neck radius of about 31 mm, so they grip the glass. |
| J08 | bulb <-> lampholder <-> knurled_gallery | socket | PASS | Bulb sits 6 mm into the lampholder, and the section shows the lampholder meeting the gallery dome. |

### Findings

- **F01 [S2]** — `milk_glass_globe (hero, all side views, underside, Macro 1)`
  - *Observed*: The globe is close to a single flat cream tone, with no highlight and no edge falloff. The vertical ribs named in the description show only as a scalloped outline in the top view. Macro 1 also shows straight segments along the lower outline.
  - *Impact*: The largest part of the lamp reads as a white cut-out instead of glowing milk glass, and its main design feature cannot be seen.
  - *Fix*: Lower the emission strength and vary the emission map: brighter at bulb height, darker towards the neck and in the grooves between ribs. Keep the surface glossy enough for a highlight, and add profile rings to smooth the outline.
- **F02 [S2]** — `LOD1 re-import (06_export_reimport_compare.png)`
  - *Observed*: LOD1 shows a dark burnt-looking patch on the lower arm, a neck collar rounded into a ball, torn pale edges along the gallery band and ragged streaks around the backplate rim. FBX and GLB are clean. The lowest point of LOD1 also moves up to z=0.97 mm.
  - *Impact*: Every part is still present, but the brass looks damaged as soon as LOD1 loads.
  - *Fix*: Build LOD1 from the source shapes with fewer segments, or protect UV seams and sharp edges during decimation. Remove the hidden bulb, lampholder and inner globe wall first, since that costs nothing visually.
- **F03 [S2]** — `knurled_gallery (Macro 2, hero)`
  - *Observed*: The knurled ring appears as wide flat slabs that barely read from the front, with a stair-stepped outline at both sides and a ragged line where it meets the lower band. A blurred near-black patch surrounds the front thumbscrew where it enters the band, and it is visible in the hero too.
  - *Impact*: At the visual centre of the lamp, the knurl looks like a mesh error and the patch looks like a burn.
  - *Fix*: Use finer, even teeth (48 or more, in geometry or the normal map) with a straight lower edge. Reduce the dark patch around the thumbscrew and add a small boss or washer where the shank enters.
- **F04 [S3]** — `mounting screws (Macro 3)`
  - *Observed*: The screw slot bends into an S shape and the head shades like a coffee bean.
  - *Impact*: Noticeable only at close range.
  - *Fix*: Mark the slot edges sharp so the slot stays straight and the head stays flat.
- **F05 [S3]** — `milk_glass_globe inner wall (05_cross_section.png)`
  - *Observed*: The inner wall is a coarse polygon of about eleven sides inside a smooth outer wall, so the glass thickness changes visibly around the globe.
  - *Impact*: Hidden in use because the globe is opaque, but it spends triangles without a visible result.
  - *Fix*: Match the inner wall to the outer one, or remove it below the neck and spend the triangles on the outline.
- **F06 [S3]** — `milk_glass_globe, UV checker panel`
  - *Observed*: The checks break into narrow vertical slivers along the ribs.
  - *Impact*: No seam shows with the current plain glass, but any emission gradient added for F01 could show breaks.
  - *Fix*: Unwrap the globe as one strip with a single seam on the wall side.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=3`
- **Blind Identification**: A brass wall light with a round backplate and stepped hub, a gooseneck arm, a domed shade holder with a knurled ring and thumbscrews, and a ribbed, softly glowing milk-glass globe. Object and use are clear at first glance.
- **Summary**: All three round 1 S2 defects are fixed: the globe shows clear ribs, highlights and a soft glow gradient, LOD1 matches the full model without damaged brass, and the knurled ring has fine, even teeth with no burnt patch at the thumbscrew. No S0, S1 or S2 issue was found in any of the six evidence images, and the three S3 notes are optional.

### Structural Review

- **fastening**: PASS - Two slotted wall screws and three thumbscrews are present, correctly oriented and seated.
- **load_path**: PASS - The path from globe to thumbscrews, gallery, ferrule, arm, hub, boss and backplate is continuous.
- **stability**: PASS - Wall-mounted, so the negative free-standing margin (-14.8 mm) is expected.
- **material_grain_direction**: N/A - No wood or other directional material.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | backplate and backplate_boss | PASS |
| P02 | mounting_screw_left and mounting_screw_right | PASS |
| P03 | hub_collar | PASS |
| P04 | gooseneck_arm | PASS |
| P05 | gallery_cup, gallery_ferrule and knurled ring | PASS |
| P06 | milk_glass_globe | PASS |
| P07 | lampholder and bulb | PASS |
| P08 | thumbscrew_0 to thumbscrew_2 | PASS |
| P09 | FBX, LOD1 and GLB exports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | backplate <-> wall | flush mounting | PASS | The rear face is flat and is the rearmost point of the prop (y = 109.8 mm). |
| J02 | mounting screws <-> backplate | fastener | PASS | The heads face the installer and the shanks run into the plate. The slots are now straight and cleanly cut (Macro 3). |
| J03 | hub_collar <-> backplate_boss <-> backplate | boss | PASS | The hub overlaps the boss by 2.0 mm, and the boss overlaps the plate by 3.2 mm. Macros 3 and 4 show no gap. |
| J04 | gooseneck_arm <-> hub_collar | socket | PASS | Wall end traced: the arm runs 15.2 mm into the hub. |
| J05 | gooseneck_arm <-> gallery_ferrule <-> gallery_cup | socket | PASS | Lamp end traced: the arm passes right through the ferrule and ends 5.2 mm below the top of the gallery cup. |
| J06 | milk_glass_globe neck <-> gallery_cup | seating | PASS | The top of the globe is 19.2 mm above the lower edge of the holder. |
| J07 | thumbscrews <-> globe neck | clamp | PASS | The screw tips reach 28.8 mm from the globe axis, and the section shows one meeting the glass neck. |
| J08 | bulb <-> lampholder <-> gallery_cup | socket | PASS | The bulb sits 6.0 mm inside the lampholder, which meets the gallery dome in the section. |

### Findings

- **F01 [S3]** — `hub_collar and thumbscrews: 04_closeup_joints.png Macros 2 and 3`
  - *Observed*: At macro range, the round edges of the hub show straight segments, and the thumbscrew heads look slightly crumpled.
  - *Impact*: Both read as clean turned parts in the hero and side views, so this matters only at very close range.
  - *Fix*: Optional: give the hub about 28 segments and mark the edges of the thumbscrew heads sharp. Only 10 triangles are free, so take the extra from the hidden inner wall of the globe.
- **F02 [S3]** — `milk_glass_globe: UV checker panel in 03_clay_wire_sheet.png`
  - *Observed*: The checks still break into narrow vertical slivers on the left side of the globe.
  - *Impact*: No seam is visible in any render, but anyone who repaints the globe will have to work across many small islands.
  - *Fix*: Optional: unwrap the globe as one strip with a single seam on the wall side.
- **F03 [S3]** — `Globe interior and gooseneck arm: 05_cross_section.png`
  - *Observed*: The inner wall of the globe is still a coarser polygon than the outer wall. The arm is a solid bar with no channel for wiring.
  - *Impact*: Both are hidden in use because the globe is opaque and the arm is closed at both ends.
  - *Fix*: Optional: no change is needed for release.
