# Independent Adversarial 3D Review — `pour-over-kettle`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=2`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=1`, `S2=1`, `S3=2`
- **Blind Identification**: Matte-black gooseneck pour-over coffee kettle with a turned wooden lid knob, a stepped lid and a side loop handle held by two bright metal brackets. Purpose: controlled pouring of hot water for drip coffee. Recognised immediately, but the brackets already looked torn and star-shaped at this distance.
- **Summary**: The kettle is instantly recognisable, with a real hollow spout, thin walls, a seated lid and riveted handle sleeves, and its re-imports match. It is rejected because both handle flanges cut through the body wall as jagged shards (S1) and the gooseneck, lid step and base bead are visibly faceted (S2).

### Structural Review

- **fastening**: FAIL - the sleeves, through-rivets and knob screw are real, but both boss flanges are cut by the body wall instead of seating on it (F01).
- **load_path**: PASS - handle, rivets, sleeves and wall overlap continuously in the section.
- **stability**: PASS - centre of mass is centred at z = 62.3 mm with a 70.8 mm margin.
- **material_grain_direction**: PASS - the walnut bands run along the turning axis of the knob.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | KettleBody cone wall and rim | PASS |
| P02 | KettleBody base bead | FAIL |
| P03 | KettleLid (step, brim, three vents) | FAIL |
| P04 | KettleKnob | PASS |
| P05 | KettleKnobScrew | PASS |
| P06 | KettleSpout | FAIL |
| P07 | KettleHandle | PASS |
| P08 | KettleUpperBoss and KettleLowerBoss | FAIL |
| P09 | KettleUpperBossRivet and KettleLowerBossRivet | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | KettleBody base <-> Floor | grounding | PASS | The base starts at z = 0.0 mm, and macro 1 shows contact. |
| J02 | KettleSpout <-> KettleBody | hollow welded joint | PASS | The section shows an open bore through the wall, with a flared collar outside. |
| J03 | KettleLid <-> KettleBody rim | skirt seat | PASS | The lid skirt reaches 7 mm below the body rim. |
| J04 | KettleKnob <-> KettleLid | fastener | PASS | A screw runs from below the lid top 14 mm into the knob, and the knob is seated 1.5 mm into the lid. |
| J05 | KettleUpperBoss flange <-> KettleBody wall | welded flange | FAIL | The curved wall cuts the flat octagonal flange unevenly and leaves pointed shards (F01). |
| J06 | KettleLowerBoss flange <-> KettleBody wall | welded flange | FAIL | Same defect as J05, visible in the hero view (F01). |
| J07 | KettleHandle ends <-> Boss sleeves | socket | PASS | The section shows both handle ends inside their sleeves, with about 12 mm of engagement at the upper boss. |
| J08 | Boss rivets <-> Boss sleeves and handle | fastener | PASS | Each rivet spans 22 mm across the sleeve, with a domed head visible in macro 4. |

### Findings

- **F01 [S1]** — `KettleUpperBoss and KettleLowerBoss flanges against the body wall (01 hero, 04 macro 4, 06 re-imports)`
  - *Observed*: The flat octagonal flange is cut unevenly by the tapered, curved wall. Macro 4 shows pointed shards above and below the sleeve and a lopsided rim that stands proud on one side and is buried on the other. In the hero view both brackets have a torn, star-like outline.
  - *Impact*: This is an unintended penetration at the joint that carries a filled kettle. It is also the brightest detail on a black body, so it looks like broken metal at first glance.
  - *Fix*: Rebuild each flange as a saddle plate that follows the wall. Project an oval or 16-sided outline onto the body surface, offset it outward by 1.0-1.5 mm, and keep that thickness constant around the whole perimeter. Sink only the hidden back face about 0.5 mm into the wall, and run the sleeve out of the plate with a 1 mm fillet.
- **F02 [S2]** — `KettleSpout tip and bends (04 macros 1 and 2), with the same fault on the lid step (04 macro 3) and base bead (04 macro 1)`
  - *Observed*: The spout mouth is an obvious polygon of roughly 10-12 sides, and the outer contour of the upper and lower bends breaks into straight chords. The lid step and base bead also show straight segments on their silhouettes.
  - *Impact*: The gooseneck is the defining feature of this product, and at close range it fails as a visibly faceted curve on a prominent silhouette.
  - *Fix*: Use at least 16 sides on the spout with one ring per 8-10 degrees of bend, and 48 segments on the lid step and base bead. Only 24 triangles are free under the 5000 cap, so recover the extra from the knob (744) and the two rivet parts (376 in total), which are over-tessellated for their size.
- **F03 [S3]** — `KettleKnob surface (04 macro 3)`
  - *Observed*: The walnut figure consists of broad smeared patches with blocky borders and no fine grain.
  - *Impact*: The knob reads as wood at normal distance but looks like glossy caramel in close-up.
  - *Fix*: Raise the knob's texel density, add fine streaks along the turning axis, and soften the colour transitions.
- **F04 [S3]** — `Lid steam vents (04 macro 3, 05 sections, 06 LOD1)`
  - *Observed*: The three vents look like real holes in macro 3, but neither section passes through one, and they are too small to confirm in the LOD1 image.
  - *Impact*: The evidence does not prove their depth or that they survive in LOD1.
  - *Fix*: Add a section through one vent and a macro of the LOD1 lid to the next evidence set.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=2`
- **Blind Identification**: Matte-black gooseneck kettle with a wooden lid knob and a side loop handle held by two bright metal sleeves. Purpose: pouring hot water slowly for drip coffee. The sleeves looked like clean, round fittings.
- **Summary**: Passed: both handle flanges now sit evenly on the wall without shards, and the spout and lid curves are smooth enough for close viewing, so the round-1 S1 and S2 findings are resolved. The hollow spout, vents, lid seat, riveted handle and re-imports all check out, and two minor points remain.

### Structural Review

- **fastening**: PASS - The flanges sit evenly on the wall, rivets pass through sleeve and handle, and a screw holds the knob.
- **load_path**: PASS - Handle, sleeves, flanges and wall connect without a break in the section.
- **stability**: PASS - The centre of mass is centred at z = 62.5 mm, with a 71.8 mm margin.
- **material_grain_direction**: PASS - The grain runs along the turning axis at the neck of the knob and curves over the ball, as in turned wood.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | KettleBody wall, rim and base bead | PASS |
| P02 | KettleLid with three steam vents | PASS |
| P03 | KettleKnob | PASS |
| P04 | KettleKnobScrew | PASS |
| P05 | KettleSpout | PASS |
| P06 | KettleHandle | PASS |
| P07 | KettleUpperBoss and KettleLowerBoss | PASS |
| P08 | KettleUpperBossRivet and KettleLowerBossRivet | PASS |
| P09 | FBX, LOD1 and GLB exports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | KettleBody <-> Ground | grounding | PASS | The base starts at z = 0.0 mm. |
| J02 | KettleSpout <-> KettleBody | hollow welded joint | PASS | The lengthwise section shows an open bore from the body to the tip, and the second section shows the opening in the wall from inside. Outside, a flared collar closes the joint without a gap (Macro 1). |
| J03 | KettleLid <-> KettleBody rim | skirt seat | PASS | The lid skirt reaches down to z = 117 mm, 7 mm below the rim at 124 mm. |
| J04 | KettleLid <-> Steam vents | through-holes | PASS | Macro 3 shows depth in all three vents. The closed lid mesh (420 vertices, 848 triangles) has the count of a solid with exactly three through-holes, and the count for the whole model gives the same result in LOD0 and LOD1, which indicates that the openings survive in LOD1. The vent is too small to judge in the new section view. |
| J05 | KettleKnob <-> KettleLid | fastener | PASS | The screw runs 14 mm into the knob, and the knob sits 1.5 mm into the lid top. |
| J06 | KettleUpperBoss flange <-> KettleBody wall | welded flange | PASS | Macro 4 shows an even, round flange that follows the wall, with no shards and no gap. This resolves round-1 F01 at the upper boss. |
| J07 | KettleLowerBoss flange <-> KettleBody wall | welded flange | PASS | The flange has the same clean, round seat in the hero view and in all three re-imports. This resolves round-1 F01 at the lower boss. |
| J08 | KettleHandle ends <-> Boss sleeves | socket | PASS | The section shows both handle ends inside their sleeves, with about 12 mm of engagement at the upper boss. |
| J09 | Boss rivets <-> Boss sleeves and KettleHandle | fastener | PASS | Each rivet spans 22 mm across the sleeve, and a domed head shows in Macro 4. |

### Findings

- **F01 [S3]** — `KettleSpout bends (Macros 1 and 2), KettleBody shoulder (Macros 2 and 4), base bead (Macro 1), flange rim and rivet head (Macro 4)`
  - *Observed*: The spout mouth and lid step are now smooth. Each spout segment turns by about 10 degrees (my estimate from Macros 1 and 2), close to the density requested in round 1, so round-1 F02 is resolved. Slight corners remain on the spout bends, at the body shoulder, on the left edge of the base bead, and on the flange rim and rivet head.
  - *Impact*: They show only when the part fills the view. The outline holds up in the hero and side views.
  - *Fix*: Optional. The model uses 4992 of 5000 triangles, so take some from the knob (572) and add one ring at the body shoulder and one or two in each spout bend.
- **F02 [S3]** — `KettleKnob (Macro 3)`
  - *Observed*: The wood figure is now clear, but the dark stripes are broad and evenly bold.
  - *Impact*: The knob looks closer to zebrawood than to the walnut named in the metadata.
  - *Fix*: Lower the stripe contrast and add finer, uneven lines between the stripes.
