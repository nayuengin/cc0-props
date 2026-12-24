# Independent Adversarial 3D Review — `woven-basket-pothos`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=7`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=1`, `S2=3`, `S3=2`
- **Blind Identification**: A trailing houseplant with heart-shaped green leaves and cream streaks (pothos) in a round coiled or woven basket. Reads at once as indoor plant decor. Only one handle is visible from this angle, and it looks like a twig pushed into the basket wall rather than a carrying loop.
- **Summary**: The basket, nursery pot, soil and rooting are real geometry, and the plant is recognisable at once. It is rejected on one S1 (rope handles pushed into the wall with no fitting) and three S2 findings (rope that reads as crumpled paper, straight-edged leaves, and black slivers at the leaf joints).

### Structural Review

- **fastening**: FAIL - The rope handles have no visible fastening to the basket.
- **load_path**: FAIL - Plant, pot and basket carry down to the ground correctly, but lifting by the handles would load bare rope ends pushed into the wall.
- **stability**: PASS - Centre of mass is near the axis at 120.9 mm height with an 84.8 mm stability margin.
- **material_grain_direction**: PASS - Coils run around the body and the stitch bands cross them.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | basket_body | PASS |
| P02 | basket_rim_rope | FAIL |
| P03 | basket_handles (2) | FAIL |
| P04 | nursery_pot | PASS |
| P05 | soil | PASS |
| P06 | pothos_stems (22) | FAIL |
| P07 | pothos_leaves (22) | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | basket_body <-> ground | grounding | PASS | Flat base at z 0.0 mm with a clean contact shadow in Macro 1. |
| J02 | basket_handles <-> basket_body | handle termination | FAIL | Ends sink into the coil wall with no socket, wrap, knot or loop. See F01. |
| J03 | basket_rim_rope <-> basket_body | rim binding | PASS | Rope overlaps the top of the body by 7.8 mm (z 152.2 to 160.0 mm); no gap in Macro 2. |
| J04 | nursery_pot <-> basket floor | resting contact | PASS | Pot base at z 11.5 mm sits on the basket floor in the section, with a real air gap around its sides. |
| J05 | soil <-> nursery_pot | fill | PASS | Soil fills the pot from z 14.0 to 156.0 mm. |
| J06 | pothos_stems <-> soil | planted | PASS | Stems continue below the soil surface, the deepest to z 81.7 mm. |
| J07 | pothos_stems <-> pothos_leaves | attachment | FAIL | Leaves are connected, but black slivers show at several junctions. See F04. |
| J08 | trailing vines <-> rim | drape | PASS | Vines cross the rim and run through to their leaves; no vine ends in mid-air. |

### Findings

- **F01 [S1]** — `basket_handles; Macro 3 side_handle_socket, section handle_ends_in_basket_wall, Top view`
  - *Observed*: The rope handle meets the outer face of the top coil at a shallow angle and stops in a ragged, crumpled stub with small dark gaps around it. There is no socket, wrap, stitch, knot or loop through the wall. The close-up covers one end; the Top and Front views show no fitting at the others either. In the section the ends only merge into the wall.
  - *Impact*: A carrying handle pushed into the wall without a fitting is a mandatory fix under the handle rule. In the hero view it reads as a twig stuck into the basket.
  - *Fix*: Give all four ends a real termination. Either lay the last 25 to 30 mm flat along the top coil and bind it with 3 to 4 turns of cord that hide the cut end, or pass the rope through an opening under the rim and finish it with a knot on the inside. No dark gaps may remain at the contact.
- **F02 [S2]** — `basket_rim_rope and basket_handles; Macro 2 and Macro 3`
  - *Observed*: The twisted rope has so few sides that it forms sharp triangular creases. It reads as crumpled kraft paper or cloth, with no visible strands or fibres.
  - *Impact*: Rope is not readable as a material on the rim, the most visible edge of the basket, or on the handles.
  - *Fix*: Use a rounder rope section with clearly rounded strands, or a round tube with strand lines in the normal and albedo maps, and shade it smoothly across the twist. LOD0 is at 4964 of 5000 triangles, so take the budget from basket_body (1316) or the hidden sides of nursery_pot (236).
- **F03 [S2]** — `pothos_leaves; 01_hero_blind, Macro 2, Macro 4`
  - *Observed*: The lower half of most leaves in the mound is a plain V with long straight edges, and the lobes show hard corners. The trailing leaves are better shaped but still angular.
  - *Impact*: The 22 leaves make up most of the silhouette, and they read as folded paper kites even in the hero view.
  - *Fix*: Move vertices from the leaf interior to the outline and give the sides a convex curve with a short drawn-out tip. About 20 outline points with 7 interior points per side keeps the current 64 triangles per leaf.
- **F04 [S2]** — `leaf and petiole junctions; 02_multiview_sheet Right, Left and Back views`
  - *Observed*: Short pure-black slivers appear where petioles meet leaves: on the left side of the foliage in the Right view, on the right shoulder and at the left trailing leaf in the Left view, and on an upper right leaf in the Back view. Nothing else on the plant is black.
  - *Impact*: They look like holes or burnt texture on a healthy plant, and they are visible at normal viewing distance.
  - *Fix*: Check the faces at these junctions. The likely cause is occlusion baked to black on petiole ends that sit inside a leaf. End each petiole at the leaf notch without poking through, limit how dark the baked occlusion can get there, and re-render the same three views to confirm.
- **F05 [S3]** — `trailing vines in pothos_stems; Macro 2 and Macro 3`
  - *Observed*: The vines bend in a few hard kinks instead of a smooth curve.
  - *Impact*: They look like bent wire at close range.
  - *Fix*: Move rings from the straight upright petioles to the bends of the trailing vines.
- **F06 [S3]** — `basket_body in LOD1; 06_export_reimport_compare`
  - *Observed*: The regular coil and stitch pattern becomes uneven and patchy in LOD1. The overall shape, rim opening and handles are preserved.
  - *Impact*: The basket surface may visibly shift when the LOD switches.
  - *Fix*: Protect the coil edge loops during decimation and take the reduction from the inner wall, nursery pot and soil.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=7`
- **Blind Identification**: A variegated pothos houseplant, with a mound of heart-shaped leaves and a few trailing vines, in a round coiled basket with a rope rim. One rope loop handle shows on the right; the other is hidden behind leaves. It reads at once as indoor plant decor. The review request had already named the prop, so this confirms that it is recognisable but is not a true blind test.
- **Summary**: All four blocking findings from round 1 are resolved: every handle end is lashed to the top coil with a three-turn binding, the rim and handles read as twisted rope, the leaves have curved heart outlines, and the black slivers at the leaf joints are gone from the Right, Left and Back views. No S0, S1 or S2 issue was found in the six evidence images or metrics; seven optional S3 polish items remain, including the vine bends and LOD1 pattern shift carried over from round 1.

### Structural Review

- **fastening**: PASS - Each of the four rope handle ends is lashed to the top coil with a three-turn binding that covers the cut end.
- **load_path**: PASS - Lifting load runs from the handle rope through the bindings into the top coil of the wall. Plant, soil and pot rest on the basket floor and the ground.
- **stability**: PASS - Centre of mass is 2.8 mm off the axis at 124.2 mm height, with an 84.6 mm stability margin.
- **material_grain_direction**: PASS - Coils run around the body with the wraps crossing them, and the strand lines twist along the rim and handle ropes.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | basket_body | PASS |
| P02 | basket_rim_rope | PASS |
| P03 | basket_handles (2) | PASS |
| P04 | handle_bindings (4) | PASS |
| P05 | nursery_pot | PASS |
| P06 | soil | PASS |
| P07 | pothos_stems (22) | PASS |
| P08 | pothos_leaves (22) | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | basket_body <-> ground | grounding | PASS | Lowest point is z 0.0 mm and the section shows a flat base on the floor. A trailing leaf hides part of the contact line in Macro 1; the visible parts show a clean contact shadow and no gap. |
| J02 | basket_handles <-> handle_bindings | handle termination | PASS | Round 1 F01 (S1) is resolved. All four ends pass into a three-turn binding, seen in Macro 3 and in the Right, Left and Top views. The rope stops about 4 mm inside the binding ends in Y, so no cut end is exposed. |
| J03 | handle_bindings <-> basket_body | lashing seat | PASS | The bindings are seated in the top coil. In the handle section both cut bindings meet the cut wall, and Macro 3 shows no gap around them. |
| J04 | basket_rim_rope <-> basket_body | rim binding | PASS | The rope overlaps the top of the body by 7.8 mm (z 152.2 to 160.0 mm) and runs as a closed ring with no loose end. |
| J05 | nursery_pot <-> basket floor | resting contact | PASS | The pot base at z 11.5 mm sits on the basket floor in the section, with a real air gap around its sides. |
| J06 | soil <-> nursery_pot | fill | PASS | Soil fills the pot from z 14.0 to 156.0 mm, below the pot rim at 165.0 mm. |
| J07 | pothos_stems <-> soil | planted | PASS | Stems continue below the soil surface, the deepest to z 80.6 mm. |
| J08 | pothos_stems <-> pothos_leaves | attachment | PASS | Round 1 F04 (S2) is resolved. No black slivers show in the Right, Left or Back views, and no leaf floats. A minor close-range remainder is listed in F06. |
| J09 | trailing vines <-> rim | drape | PASS | Vines cross the rim and run through to their leaves; none ends in mid-air. The hard bends are listed in F01. |

### Findings

- **F01 [S3]** — `trailing vines in pothos_stems; Right and Left views above the rim, Macro 2 and Macro 3`
  - *Observed*: The vines still turn in a few hard corners. Where they cross the rim they form flat-topped arches that show against the background in the side views. Carried over from round 1 F05.
  - *Impact*: They look like bent wire from the side and at close range. They are thin, connected at both ends and mostly hidden by leaves from the front.
  - *Fix*: Move rings from the straight upright petioles to the rim crossing and the hanging bends, so that each turn is spread over at least 4 rings.
- **F02 [S3]** — `handle_bindings; right edge of Macro 2, Front and Back views where the handles meet the basket`
  - *Observed*: The outer end of the binding is a flat polygon that renders very dark brown next to light tan turns. In the Front and Back views it shows as small dark spots beside the handles.
  - *Impact*: The spots can pass for small holes at a glance, although the mesh is closed and the rope end is covered.
  - *Fix*: Dome the end cap by moving its centre vertex outward, and check the baked occlusion on that face.
- **F03 [S3]** — `pothos_leaves outline; Macro 1, Macro 2 and Macro 4`
  - *Observed*: Round 1 F03 (S2) is resolved: the leaves read as curved hearts with drawn-out tips in the hero and multiview images. At close range the outline still shows straight segments, most clearly at the single corner on each side where the tip begins.
  - *Impact*: Slight low-poly look when the plant is held close to the face.
  - *Fix*: Add one outline point per side just above the tip. This costs 88 triangles for 22 leaves, which can come from the hidden inner wall of basket_body.
- **F04 [S3]** — `pothos_leaves texture; Macro 1, Macro 2 and Macro 4`
  - *Observed*: Fine, evenly spaced ribs run along the blade and across the cream streaks, and the streak edges are stair-stepped.
  - *Impact*: Pothos side veins angle out from the midrib, so the ribs look like corduroy up close. They are faint in the hero image.
  - *Fix*: Replace the parallel ribs with soft side veins angled from the midrib, and give the leaf islands more texture space.
- **F05 [S3]** — `basket_body surface; Macro 2, Macro 3 and Underside view`
  - *Observed*: The wraps around each coil are mostly colour with little relief, the brown bands kink halfway up each coil, and a hard-edged darker strip runs directly below the rim rope. The flat base shows radial stripes converging on the centre, with no coil rings visible at this size.
  - *Impact*: The coils are real geometry and the basket reads correctly at normal distance, but the weave looks printed at close range.
  - *Fix*: Deepen the grooves between wraps in the normal map, keep the bands straight across each coil, soften the strip below the rim, and add concentric coil rings to the base.
- **F06 [S3]** — `leaf and petiole junctions; Macro 4`
  - *Observed*: A petiole ends as a short square stub at the notch of the lower left leaf, and one leaf base near the upper middle still shades to almost black.
  - *Impact*: Noticeable only at close range. Neither shows in the three views that failed in round 1.
  - *Fix*: Taper the petiole end into the midrib and raise the minimum baked occlusion at the leaf bases.
- **F07 [S3]** — `basket_body in LOD1; 06_export_reimport_compare`
  - *Observed*: The stitch pattern is still less regular in LOD1 than in LOD0. The rim opening, handles and overall size are preserved, and the top is only 1.5 mm lower. Carried over from round 1 F06.
  - *Impact*: The basket surface may shift slightly when the LOD switches.
  - *Fix*: Keep the coil edge loops during decimation and take the reduction from the inner wall, nursery pot and soil.
