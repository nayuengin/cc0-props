# Independent Adversarial 3D Review — `pour-over-kettle-copper`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=8`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=5`
- **Blind Identification**: A copper gooseneck kettle for pour-over coffee, with a dark wooden lid knob, a black handle with a wooden grip and brass fittings. Object and purpose were clear at first glance.
- **Summary**: REJECT: the construction is sound, with a true hollow spout, a seated lid and a riveted handle, but the grip, ferrules, handle rod and knob are visibly polygonal on the parts seen and held at closest range. Fix F01 and F02 within the triangle budget, then resubmit with the same macro views.

### Structural Review

- **fastening**: PASS - Knob screwed through the lid, handle socketed and cross-riveted at both ends, spout set into a real port.
- **load_path**: PASS - The handle load goes into the body through two seated bosses. The body and spout have real wall thickness.
- **stability**: PASS - The centre of mass is almost over the middle of the base, with a 69.7 mm margin.
- **material_grain_direction**: PASS - Wood grain runs along the grip, and brushing runs around the body and lid.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | KettleBody - hollow tinned body with rolled base bead | PASS |
| P02 | KettleLid - stepped lid with inner skirt and three vents | PASS |
| P03 | KettleKnob - turned walnut finial | FAIL |
| P04 | KettleKnobScrew | PASS |
| P05 | KettleSpout - hollow gooseneck | PASS |
| P06 | KettleHandle - dark polymer rod | FAIL |
| P07 | KettleGrip - walnut grip with brass ferrules | FAIL |
| P08 | KettleUpperBoss and KettleUpperBossRivet | PASS |
| P09 | KettleLowerBoss and KettleLowerBossRivet | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | KettleBody base bead <-> ground | grounding | PASS | The base sits flat at z = 0. |
| J02 | KettleSpout <-> KettleBody | brazed port | PASS | The spout root passes through a real opening in the wall. In section the bore runs from the tip into the tinned interior without a break. |
| J03 | KettleLid <-> KettleBody rim | seated lid | PASS | The lid skirt drops about 7 mm inside the body rim, so the lid is located and cannot slide off. |
| J04 | KettleKnob <-> KettleLid | screw fastening | PASS | KettleKnobScrew runs through the lid and about 14 mm into the knob. The knob base sits on the lid without a gap. |
| J05 | KettleUpperBoss <-> KettleBody | brazed boss | PASS | The boss flange meets the wall with no gap in the section or in Macro 4. |
| J06 | KettleLowerBoss <-> KettleBody | brazed boss | PASS | The boss flange meets the wall with no gap in the section. |
| J07 | KettleHandle <-> KettleUpperBoss | socket and cross rivet | PASS | The rod end sits about 12 mm inside the boss, and a rivet passes through both. |
| J08 | KettleHandle <-> KettleLowerBoss | socket and cross rivet | PASS | Same construction as the upper boss. The section shows rod and rivet overlapping inside the boss. |
| J09 | KettleGrip <-> KettleHandle | sleeve on rod | PASS | The grip surrounds the rod along its full length, and both ferrule ends close onto the rod. |

### Findings

- **F01 [S2]** — `KettleGrip with both brass ferrules, and the KettleHandle rod where it enters them (04 Macro 3; faintly visible in 01 hero)`
  - *Observed*: The whole cross-section is a polygon with about ten flats. The open edge of the lower ferrule shows four or five straight sides with hard corners, and the rod shows flat facets where it enters the upper ferrule.
  - *Impact*: This is the part a user holds and sees at the closest range. The grip and brass rings look clearly low-poly there, which fails the close-up requirement.
  - *Fix*: Rebuild KettleGrip and KettleHandle with at least 16 radial segments, which costs about 340 triangles at the current ring count. The prop is at 4988 of 5000, so save them on surfaces that cannot be seen with the lid closed: the inner body wall, the lid underside and the inner wall of the spout. Keep the real cavities and wall thickness. Confirm in Macro 3 that the ferrule edges read as circles.
- **F02 [S2]** — `KettleKnob crown and base (04 Macro 2)`
  - *Observed*: The crown outline is an obvious polygon with hard corners, and the base ring is angular too. The bounding box and vertex count point to about 13 radial segments.
  - *Impact*: The knob is the highest point of the silhouette and is meant to be a lathe-turned part, so visible corners contradict how it is made.
  - *Fix*: Rebuild the knob with at least 20 radial segments. Using 12 profile rings instead of about 16 keeps the added cost to roughly 65 triangles. Confirm a round crown in Macro 2.
- **F03 [S3]** — `Three lid vents (04 Macro 2)`
  - *Observed*: The vents are real through-holes; the lid's vertex and triangle counts give exactly three. They still show up as flat black ovals with angular outlines and no visible edge thickness.
  - *Impact*: They can be mistaken for painted dots or rubber studs. In LOD1 they are too small to confirm by eye, but the unchanged Euler sum (12 in both LODs) indicates that they were not closed.
  - *Fix*: Optional. Add a small bevel or rolled lip to each hole and keep the hole wall copper-coloured so its thickness can be seen.
- **F04 [S3]** — `Joint between brass ferrules and walnut (04 Macro 3)`
  - *Observed*: Brass and wood share one continuous surface, with no step or seam line where they meet.
  - *Impact*: The ferrules look like painted bands instead of separate metal rings.
  - *Fix*: While fixing F01, raise the brass by about 0.4 mm or cut a fine groove at the joint.
- **F05 [S3]** — `Brushed copper on the body and spout root (04 Macro 1 and 4)`
  - *Observed*: The brushed lines break into a diagonal comb pattern on the body and smear into broad, soft bands around the spout root.
  - *Impact*: Weakens the fine brushed-metal look at close range.
  - *Fix*: Optional. Align the body UV so the brushing follows texel rows, and give the spout its own brushing direction along the tube.
- **F06 [S3]** — `Walnut on the knob (01 hero, 04 Macro 2)`
  - *Observed*: The grain is drawn as bold, high-contrast stripes that resemble zebrawood more than the dark walnut named in the metadata.
  - *Impact*: Reads as wood, but not as the stated species.
  - *Fix*: Optional. Halve the stripe contrast and use finer, less regular lines.
- **F07 [S3]** — `Spout root flange (04 Macro 1)`
  - *Observed*: The flange ends in a bare thin edge against the body, with no solder or braze line.
  - *Impact*: The joint is sound in section but looks pressed on from outside.
  - *Fix*: Optional. Add a small fillet bead around the flange.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=8`
- **Blind Identification**: A copper gooseneck kettle for pour-over coffee, with a stepped lid, a dark turned wooden knob, and a black handle that has a wooden grip, brass ferrules and brass wall fittings. The task text had already named the prop, so this was not strictly blind, but the image alone is unambiguous.
- **Summary**: PASS: both round 1 S2 findings are resolved, because the grip, ferrules, handle rod and knob now read as round in Macro 2 and 3, and no S0, S1 or S2 defect was found in the rest of the model. The spout elbow, base bead, grip sides and body wall are slightly coarser than in round 1, but this shows only at macro range or as soft corners in the side views, so it is recorded as optional S3 polish.

### Structural Review

- **fastening**: PASS - Knob screwed through the lid, handle socketed and cross-riveted at both ends, spout set into a real port.
- **load_path**: PASS - The handle load reaches the body through two seated bosses. Body and spout show real wall thickness in section.
- **stability**: PASS - The centre of mass is about 2 mm from the centre of the base, with a 69.1 mm margin.
- **material_grain_direction**: PASS - Wood grain runs along the grip and up the knob neck, and brushing runs around the body and lid.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | KettleBody - hollow tinned body with rolled base bead and spout port | PASS |
| P02 | KettleLid - stepped lid with inner skirt and three vents | PASS |
| P03 | KettleKnob - turned walnut finial | PASS |
| P04 | KettleKnobScrew | PASS |
| P05 | KettleSpout - hollow gooseneck | PASS |
| P06 | KettleHandle - dark polymer rod | PASS |
| P07 | KettleGrip - walnut grip with raised brass ferrules | PASS |
| P08 | KettleUpperBoss | PASS |
| P09 | KettleUpperBossRivet | PASS |
| P10 | KettleLowerBoss | PASS |
| P11 | KettleLowerBossRivet | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | KettleBody base bead <-> ground | grounding | PASS | The lowest point is z = 0.0 and the base bead rests on the floor with a contact shadow in Macro 1. |
| J02 | KettleSpout <-> KettleBody | brazed port | PASS | The root passes through a real opening in the wall. In section the bore runs unbroken from the tip into the tinned interior, and the second section looks straight into the open port. |
| J03 | KettleLid <-> KettleBody rim | seated lid | PASS | The skirt reaches about 7 mm below the body rim (lid bottom at z 117.0 mm, body top at 124.0 mm), so the lid cannot slide off sideways. |
| J04 | KettleKnob <-> KettleLid | screw fastening | PASS | The screw spans z 130.3 to 147.0 mm and the knob base is at 133.0 mm, so about 14 mm of it sits in the knob. No gap shows under the knob in Macro 2. |
| J05 | KettleUpperBoss <-> KettleBody | brazed boss | PASS | No gap is visible between flange and wall in the section or in Macro 4. |
| J06 | KettleLowerBoss <-> KettleBody | brazed boss | PASS | No gap is visible between flange and wall in the section. |
| J07 | KettleHandle <-> KettleUpperBoss | socket and cross rivet | PASS | The rod end sits up to 12 mm inside the socket, and a cross rivet passes through both. |
| J08 | KettleHandle <-> KettleLowerBoss | socket and cross rivet | PASS | Same construction as the upper boss. The section shows the rod end and the rivet overlapping inside the socket. |
| J09 | KettleGrip <-> KettleHandle | sleeve on rod | PASS | The grip surrounds the rod along its full length, and both ferrule ends close onto the rod without a gap. The grip is modelled as a closed solid around the rod with no separate bore, which cannot be seen from outside. |

### Findings

- **F01 [S3]** — `KettleSpout elbow and KettleBody base bead (04 Macro 1)`
  - *Observed*: The outer contour of the elbow is a run of straight segments with corners of roughly 10 to 13 degrees, and the base bead outline shows long flats. Both are coarser than in the round 1 macro. At hero distance both still read as smooth curves.
  - *Impact*: Noticeable only at macro range. By estimate the flats deviate from the true curve by about 0.2 to 0.3 mm, less than the roughly 0.4 to 0.5 mm on the knob and grip rejected in round 1. It does show that triangles were taken from visible contours.
  - *Fix*: Optional. Add two or three rings through the elbow and more segments on the bead, paid for by thinning the hidden inner body wall and the lid underside.
- **F02 [S3]** — `KettleGrip side contour (04 Macro 3)`
  - *Observed*: The wood between the ferrules is two straight tapers that meet in a soft corner of roughly 4 to 6 degrees halfway down each side. In the round 1 macro this was a smooth barrel curve.
  - *Impact*: The ferrules and the grip cross-section now read as round, which resolves round 1 F01, but the swell of the grip looks slightly bent at very close range.
  - *Fix*: Optional. Add one ring on each side of the middle ring and place all three on a smooth arc, for about 80 triangles.
- **F03 [S3]** — `KettleBody side contour at about 40 percent of its height (02 Left and Right, 03 wireframe, 05 right panel)`
  - *Observed*: The wireframe shows one ring between the base and the shoulder where round 1 had two, so the wall bends at a single soft corner on both sides.
  - *Impact*: Shading stays smooth and the hero view looks right, but the side views lose part of the continuously curved, spun profile.
  - *Fix*: Optional. Restore the second ring near the bend on the outer wall, for about 80 triangles.
- **F04 [S3]** — `KettleKnob (04 Macro 2)`
  - *Observed*: The crown and base now read as round, with only faint flats at the far left and right of the crown. The 256 vertices would fit 16 segments by 16 rings, fewer than the 20 segments requested in round 1, but the images do not confirm the count. Grain contrast is lower than in round 1, though the bands are still wide and regular.
  - *Impact*: The visual target of round 1 F02 is met, so this does not block acceptance.
  - *Fix*: Optional. Use 20 segments by 12 rings, about 476 triangles against the current 508, and make the grain finer and less regular.
- **F05 [S3]** — `Three lid vents (04 Macro 2)`
  - *Observed*: The vents are real through-holes: 420 vertices and 848 triangles in one closed shell give exactly three. They still appear as flat black ovals with slightly angular outlines and no visible edge thickness.
  - *Impact*: They can be mistaken for painted dots or rubber studs. In LOD1 they are too small to confirm by eye, but the unchanged Euler sum (12 in both LODs) indicates that they were not closed.
  - *Fix*: Optional. Add a small bevel or rolled lip to each hole and keep the hole wall copper-coloured.
- **F06 [S3]** — `Brushed copper on the body and spout root (04 Macro 1 and 4)`
  - *Observed*: The brushing still breaks into stepped diagonal lines on the body and smears into broad bands across the spout root.
  - *Impact*: Weakens the fine brushed-metal look at close range. The surface still reads clearly as copper.
  - *Fix*: Optional. Align the body UVs so the brushing follows texel rows, and give the spout its own brushing direction along the tube.
- **F07 [S3]** — `Spout root flange (04 Macro 1)`
  - *Observed*: The flange ends in a thin bare edge with a slightly angular outline and no braze line.
  - *Impact*: The joint is sound in section but looks pressed on from outside.
  - *Fix*: Optional. Add a small fillet bead around the flange.
- **F08 [S3]** — `KettleUpperBoss flange and KettleUpperBossRivet head (04 Macro 4)`
  - *Observed*: The flange outline has small flats, and the lower right edge of the rivet head looks slightly ragged where it meets the socket.
  - *Impact*: Both parts are small, and this is noticeable only at macro range.
  - *Fix*: Optional. Add a few segments to the flange ring and sink the rivet head slightly deeper into the socket.
