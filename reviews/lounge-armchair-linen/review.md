# Independent Adversarial 3D Review — `lounge-armchair-linen`

- **Final Verdict**: **PASS** (Round 1)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=3`

## Round 1 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=3`
- **Blind Identification**: A Scandinavian mid-century lounge armchair with an oak frame, sloping armrests, a slatted back and seat, and two thick oatmeal-coloured linen cushions. Recognised at once as living-room or lounge seating.
- **Summary**: Passes with no S0, S1 or S2 findings: every frame joint is seated, the cushions rest on real slats, and the materials and exports hold up across all six evidence images. The three S3 notes are optional polish.

### Structural Review

- **fastening**: PASS - Wedged through-tenons at the front legs, blind tenons at the rear posts, and capped bolts on the front and rear rails.
- **load_path**: PASS - Seat load goes from cushion to slats, side rails and legs. Back load goes from cushion to slats and crest rail, then into the rear posts.
- **stability**: PASS - Four feet at z=0, centre of mass inside the footprint, 277 mm margin.
- **material_grain_direction**: PASS - Grain follows the length of the legs, posts, rails, slats and arms, and the exposed tenon end has a different, end-grain pattern.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | front_leg_L / front_leg_R | PASS |
| P02 | rear_post_L / rear_post_R | PASS |
| P03 | side_rail_L / side_rail_R | PASS |
| P04 | armrest_L / armrest_R | PASS |
| P05 | tenon_wedge_L / tenon_wedge_R | PASS |
| P06 | front_rail_bolt_L / front_rail_bolt_R | PASS |
| P07 | rear_rail_bolt_L / rear_rail_bolt_R | PASS |
| P08 | front_rail | PASS |
| P09 | rear_rail | PASS |
| P10 | crest_rail | PASS |
| P11 | back_slat_0 to back_slat_2 | PASS |
| P12 | seat_slat_0 to seat_slat_5 | PASS |
| P13 | seat_cushion | PASS |
| P14 | back_cushion | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | front legs and rear posts <-> ground | grounding | PASS | All four feet are cut flat at z=0, and Macro 1 shows the front foot on the floor. |
| J02 | side rails <-> front legs and rear posts | mortise | PASS | The side-frame section shows the rail ends seated inside both the leg and the post. |
| J03 | front_rail <-> front legs | mortise and bolt | PASS | The rail enters each leg by 11 mm and is backed by a capped bolt on the outside. |
| J04 | rear_rail <-> rear posts | mortise and bolt | PASS | The rail enters each post by 10 mm and is backed by a capped bolt. |
| J05 | armrests <-> front legs | wedged through-tenon | PASS | The leg passes through the armrest, stands slightly proud and carries a real dark wedge (Macro 2). |
| J06 | armrests <-> rear posts | blind tenon | PASS | The section shows the armrest continuing into the post, and Macro 3 shows a tight shoulder with no gap. |
| J07 | back slats and crest_rail <-> rear posts | mortise | PASS | The ends sit 12 mm inside the posts, and Macro 4 shows clean shoulders. |
| J08 | seat slats <-> side rails | housed joint | PASS | The slats enter the rails by 10 mm at each end. |
| J09 | seat_cushion <-> seat slats and front_rail | resting | PASS | The cushion section shows it lying on the slats. The top of the front rail is level with the slat deck. |
| J10 | back_cushion <-> back slats and seat_cushion | resting | PASS | The cushion leans on the slats and rests on the back of the seat cushion, with soft contact and no visible clipping. |

### Findings

- **F01 [S3]** — `Oak grain - 04 Macro 2, Macro 3 and Macro 4`
  - *Observed*: The grain bands have ragged, stepped edges at close range and look a little like contour lines on a map.
  - *Impact*: The wood reads correctly as oak at normal distance, and only looks less natural when the viewer is very close.
  - *Fix*: Smooth the band edges, make the dark lines thinner, and add fine pores along the grain.
- **F02 [S3]** — `Linen weave - 04 Macro 4, 01 hero`
  - *Observed*: The weave shows as squares of about 3-4 mm, which is coarse for linen, and faint curved moire lines appear on the cushion faces in the hero.
  - *Impact*: It still reads as woven fabric, but slightly closer to a waffle weave.
  - *Fix*: Reduce the weave spacing to about 1-1.5 mm and keep its normal strength low so it does not shimmer at distance.
- **F03 [S3]** — `Cushion mesh - 03 wireframe`
  - *Observed*: Each cushion uses 1932 triangles, many of them in dense corner rings that fan into long slivers towards the middle of each face. No shading artefact is visible.
  - *Impact*: No visible effect now, but the middle of the cushion has few points to shape.
  - *Fix*: Spread the loops more evenly across the faces, which would also allow a slight sitting hollow for a used, comfortable look.
