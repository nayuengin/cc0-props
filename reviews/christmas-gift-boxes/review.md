# Independent Adversarial 3D Review — `christmas-gift-boxes`

- **Final Verdict**: **PASS** (Round 3)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=4`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=4`
- **Blind Identification**: Three lidded gift boxes with crossed ribbons and multi-loop bows: large crimson with gold ribbon, medium dark green with cream ribbon, small tan with red ribbon. The purpose was immediately clear: Christmas present decoration. The crimson body and the small tan box looked like vertical-grained wood, not paper.
- **Summary**: REJECT: the visible evidence shows no structural, grounding, normal or export defect, but the crimson and cream papers read as vertical wood grain and the bow outlines are visibly faceted up close (2 x S2). Fix both, and re-cut the crimson section so its walls and cavity can be verified in the next round.

### Structural Review

- **fastening**: PASS - Ribbons wrap lid and body as closed loops, and bow loops and tails end inside the knots.
- **load_path**: PASS - The lid rests on the body rim and the walls carry down to the ribbon crossing on the floor. This is directly visible only on pine; see F03 for crimson.
- **stability**: PASS - Flat bases, centre of mass inside the footprint, stability margin 0.142 m.
- **material_grain_direction**: FAIL - Crimson and cream paper shows vertical wood-like streaks on the sides, while the cream lid top shows a woven grid (F01).

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | crimson_body (paper reads as wood, F01; interior not shown, F03) | FAIL |
| P02 | crimson_lid | PASS |
| P03 | crimson_band_0 and crimson_band_1 | PASS |
| P04 | crimson_loop_0 to crimson_loop_5 (faceted outline, F02) | FAIL |
| P05 | crimson_tail_0 and crimson_tail_1 (faceted outline, F02) | FAIL |
| P06 | crimson_knot (optional polish, F04) | PASS |
| P07 | pine_body | PASS |
| P08 | pine_lid | PASS |
| P09 | pine_band_0 and pine_band_1 | PASS |
| P10 | pine_loop_0 to pine_loop_3 (faceted outline, F02) | FAIL |
| P11 | pine_tail_0 and pine_tail_1 (faceted outline, F02; dark notch edge, F05) | FAIL |
| P12 | pine_knot (optional polish, F04) | PASS |
| P13 | cream_body (paper reads as wood, F01) | FAIL |
| P14 | cream_lid (paper pattern differs between top and sides, F01) | FAIL |
| P15 | cream_band_0 and cream_band_1 | PASS |
| P16 | cream loops and tails (no macro supplied; same segment counts as the failing bows, F02) | FAIL |
| P17 | cream_knot (no macro supplied; judged from hero and metrics) | PASS |
| P18 | Normals view, all visible exterior faces (no red) | PASS |
| P19 | FBX, LOD1 and GLB re-imports (shape, bounds and material match) | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Box bodies <-> floor | grounding | PASS | The ribbon crossing touches the floor at z=0.0 and carries the bodies at z=0.0008. Macro 4 shows the ribbon wrapping under the bottom edge. |
| J02 | Lids <-> body rims | seating | PASS | The pine section shows the lid plate resting on the body rim with no gap. Crimson is hidden by the section cap (F03) and cream was not sectioned; their heights fit the same seat (crimson body top 0.2454, lid top 0.2480; cream 0.0862 and 0.0880). |
| J03 | Ribbon bands <-> lid lip and body | wrap | PASS | Macro 2 shows the ribbon stepping from lid to body as one continuous strip, with no gap or clipping. |
| J04 | band_0 <-> band_1 | overlap | PASS | One ribbon passes over the other on the top and underside with no visible z-fighting. Outer faces differ by 0.4 mm on top and 0.3 mm underneath. |
| J05 | Knots <-> bands and lids | embed | PASS | Each knot base sits 1 mm below the lid top (crimson 0.2470 against 0.2480), so there is no gap. |
| J06 | Bow loops <-> knots | embed | PASS | Both ends of the loops pinch into the knot in Macros 1 and 3, with no loose end. Cream was checked from the hero view and bounding boxes only. |
| J07 | Ribbon tails <-> knots and lids | embed and rest | PASS | Tail roots leave from under the knot and the strips lie on the lid. The lowest point of every tail equals its lid top height. |
| J08 | Box <-> box | clearance | PASS | The top view shows clear gaps between all three boxes. |

### Findings

- **F01 [S2]** — `crimson_body, cream_body and cream_lid (01 hero; 02 Front, Left, Right, Top and Underside; 04 Macro 4; 06 all panels)`
  - *Observed*: The side faces carry long vertical streaks that read as planked or stained wood. This was noted in the blind test, before meta.json was read; meta.json calls the materials linen paper and washi. The same cream paper changes character by face: the lid top shows a woven grid, the sides show only vertical streaks. In Macro 4 the streaks are blurred bands with no paper fibre.
  - *Impact*: Two of the three boxes read as timber, so the wrapping paper is not recognisable as paper. The mismatch between top and sides also breaks the impression of one wrapped sheet.
  - *Fix*: Remove the long vertical streaks from the albedo and normal maps. Map the paper grain per face through UVs or box projection so top and sides show the same pattern at the same scale; the current pattern looks like it varies only in X and Y, which would give a grid on top and streaks on the sides. Use faint non-directional fibre mottling for the washi and an even, fine cross-weave for the linen. If the 1024 map cannot resolve the weave, leave it out and use plain matte paper like the pine box, which reads correctly.
- **F02 [S2]** — `Bow loops and tails on crimson and pine (04 Macro 1 and Macro 3); the cream bow has the same segment counts but no macro`
  - *Observed*: Loop and tail outlines are visibly polygonal at close range. The pine tails turn in abrupt corners partway along their edges, and the loops show straight segments with corners where they widen from the knot. The outlines look acceptable at hero distance. Each tail has only 42 to 46 vertices.
  - *Impact*: The bow is the focal point and the top silhouette of every box. Up close in VR it reads as folded card instead of satin ribbon.
  - *Fix*: Stay within the 5000 triangle limit (4932 used). Re-space the existing cross-sections along each loop so they are dense at the flare beside the knot and at the tip, and sparse on straight runs. Trim each knot from 156 to about 96 triangles (see F04) and use that saving plus the 68 unused triangles for about 5 more cross-sections per tail, roughly 240 triangles in total. Soften the tail wave and width change until no outline corner is visible in the macros. Add a macro of the cream bow.
- **F03 [S3]** — `05_cross_section.png, left panel (crimson_lid_ribbon_bow)`
  - *Observed*: The crimson cut face is one solid orange sheet with a diagonal shading crease. No wall, cavity or lid seat is visible. The pine box cut by the same plane shows thin walls and an open cavity.
  - *Impact*: Wall thickness and lid seating of the largest box are not demonstrated. This is probably a section-tool artifact and not a solid mesh: crimson_body has the same 76 triangles and 40 vertices as the visibly hollow pine_body, and the cut passes through the knot, so it likely runs lengthwise through the closed ring of crimson_band_0 and the cap fills the whole ring.
  - *Fix*: Move the crimson section plane off the ribbon, for example to y=0.125 (crimson_band_0 spans y=0.0681 to 0.1096), and confirm that walls, cavity and lid seat are visible. If the box still cuts solid, model it hollow like the pine box. The next review must re-check this panel.
- **F04 [S3]** — `crimson_knot and pine_knot (04 Macro 1 and Macro 3)`
  - *Observed*: The knot is a smooth rounded block with no ribbon edge, wrap or crease. The loops simply enter it.
  - *Impact*: Up close the centre of the bow reads as a soft lump instead of ribbon wrapped around the loops.
  - *Fix*: Model the knot as a short ribbon strip wrapped over the loop roots, with two visible side edges and tucked ends. A closed strip of about 12 cross-sections needs about 96 triangles, fewer than the current 156.
- **F05 [S3]** — `V-notch of the right pine tail (04 Macro 3, lower-right corner)`
  - *Observed*: One edge of the notch shows as a near-black line, while the other ribbon edges in the panel are grey-beige. The panel is named for the notched tails but crops the notches out of frame.
  - *Impact*: It could be a contact shadow or a badly baked notch wall; the evidence does not show which. If baked, it would be a visible black sliver on a cream ribbon.
  - *Fix*: Check that the notch wall faces have non-zero UV area and correct baked albedo and AO. Re-frame the macro so both notches are fully visible.
- **F06 [S3]** — `LOD1 (06 centre panel, metrics.json)`
  - *Observed*: LOD1 keeps 3642 of 4932 triangles, a reduction of about 26 percent. Shape, bounds and material match LOD0.
  - *Impact*: Nothing is broken, but LOD1 saves little at distance.
  - *Fix*: Aim for roughly half of LOD0 by removing loop and tail cross-sections, while keeping every loop, the lid overhang and the ribbon steps.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=4`
- **Blind Identification**: Three lidded Christmas gift boxes with crossed ribbons and loop bows: large crimson with gold ribbon, medium dark green with cream ribbon, small tan with red ribbon. Recognised immediately as wrapped presents. The wood-like look noted in round 1 is gone.
- **Summary**: Both S2 findings from round 1 are settled: the wrapping reads as plain matte paper and the bows read as ribbon, and the new crimson section shows thin walls and a seated lid. The prop is still rejected because one notch edge on the red bow renders almost black (1 x S2), the same fault reported on the pine bow in round 1.

### Structural Review

- **fastening**: PASS - Each ribbon wraps lid and body as a closed loop, and bow loops and tails end inside the knots.
- **load_path**: PASS - Both sections show thin walls and an open cavity, with the lid plate resting on the rim and the walls carrying down to the floor.
- **stability**: PASS - Flat bases and a stability margin of 0.142 m.
- **material_grain_direction**: N/A - Paper and ribbon only; the wood-like streaks from round 1 are gone.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | crimson_body, pine_body and cream_body (plain matte paper, no wood-like streaks) | PASS |
| P02 | crimson_lid, pine_lid and cream_lid | PASS |
| P03 | Ribbon bands on all three boxes | PASS |
| P04 | Bow loops on all three boxes (slight corners remain, F02) | PASS |
| P05 | crimson_tail_0 and crimson_tail_1 (notch ends not shown in any macro) | PASS |
| P06 | pine_tail_0 and pine_tail_1 (dark notch edge from round 1 is gone) | PASS |
| P07 | cream_tail_0 (near-black notch edge, F01) | FAIL |
| P08 | cream_tail_1 | PASS |
| P09 | Knots on all three boxes (optional polish, F03) | PASS |
| P10 | Normals view, all visible exterior faces (no red) | PASS |
| P11 | FBX, LOD1 and GLB re-imports (shape, bounds and material match) | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Box bodies <-> floor | grounding | PASS | The ribbon crossing touches the floor at z=0.0 and the bodies sit at z=0.0008. Macro 4 shows the red ribbon wrapping under the bottom edge. |
| J02 | Lids <-> body rims | seating | PASS | Both sections now show the lid plate resting on the body rim. The cream box was not sectioned, but its heights fit the same seat (body top 0.0862, lid top 0.0880). |
| J03 | Ribbon bands <-> lid lip and body | wrap | PASS | Macro 4 shows the ribbon stepping from lid to body as one continuous strip, with no gap or clipping. |
| J04 | band_0 <-> band_1 | overlap | PASS | One ribbon passes over the other on the top and underside with no visible z-fighting. On the crimson box the outer faces differ by 0.4 mm on top and 0.3 mm underneath. |
| J05 | Knots <-> bands and lids | embed | PASS | Each knot base sits 1 mm below its lid top (0.2470 and 0.2480, 0.1490 and 0.1500, 0.0870 and 0.0880), so there is no gap. |
| J06 | Bow loops <-> knots | embed | PASS | No loose loop end in Macros 1 to 3. On the red bow the lower roots show through the front of the knot (F03). |
| J07 | Ribbon tails <-> knots and lids | embed and rest | PASS | Tail roots leave from under the knot. The lowest point of every tail is within 0.1 mm of its lid top. |
| J08 | Box <-> box | clearance | PASS | The top view shows clear gaps between all three boxes. |

### Findings

- **F01 [S2]** — `Right tail of the red bow on the small box, cream_tail_0 (04 Macro 3, lower right)`
  - *Observed*: One edge of the V-notch is a crisp near-black line, roughly 10 mm long. The other three notch edges in the same panel are red under the same light, and the matching edge on the pine bow in Macro 2 is beige, so a shadow does not explain it. Metrics show no open or missing faces, which points to a bad UV or bake on that face. The same fault was reported on the pine bow in round 1 (F05).
  - *Impact*: The bow is the focal point of the box. At close range a black edge on a red ribbon over cream paper looks burnt or torn.
  - *Fix*: Give every notch wall its own UV area, at least 4 pixels wide with 4 pixels of padding in the 2048 map, or join it to the island of the ribbon face. Then re-bake albedo and AO. Check all six tails, because the gold notches are out of frame in Macro 1. Re-shoot Macro 1 and Macro 3 with both notches fully visible.
- **F02 [S3]** — `Ribbon tails on all three bows, and loop outlines to a lesser degree (04 Macro 1, 2 and 3)`
  - *Observed*: The bows now read as ribbon, but each tail still turns in one visible corner where it stops widening, and the loops show a few slight angles. None of this is visible at hero distance.
  - *Impact*: Slight angularity at very close range. Recognition and material reading are not affected.
  - *Fix*: Ease the tail width into its full value with a smooth curve instead of a sudden stop. This needs no extra triangles, so do it in the same pass as F01.
- **F03 [S3]** — `Knots (04 Macro 1, 2 and 3)`
  - *Observed*: The knots are smooth rounded blocks with no crease. On the red bow the roots of the two lower loops cut through the front of the knot and nearly meet in the middle.
  - *Impact*: The centre of the bow looks like a small cushion instead of ribbon wrapped around the loops.
  - *Fix*: Shorten the lower loop roots on the red bow by about 3 mm so that they end inside the knot, and add a crease or two raised side edges to each knot.
- **F04 [S3]** — `Cream ribbon and flat ribbon bands (04 Macro 2 and Macro 4)`
  - *Observed*: The gold and red loops show a soft sheen, but the cream ribbon and the flat bands look as matte as the wrapping paper.
  - *Impact*: Ribbon and paper are told apart mainly by colour and shape, although the description calls the ribbon satin.
  - *Fix*: Lower the ribbon roughness to about 0.35-0.45 and add a fine weave across its width in the normal map.
- **F05 [S3]** — `LOD1 (06 centre panel, metrics.json)`
  - *Observed*: LOD1 keeps 3614 of 4980 triangles, a reduction of about 27 percent. Shape, bounds and material match LOD0.
  - *Impact*: Nothing is broken, but LOD1 saves little at distance.
  - *Fix*: Aim for about half of LOD0 by removing cross-sections from loops and tails, while keeping every loop, the lid overhang and the ribbon steps.

## Round 3 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=4`
- **Blind Identification**: Three lidded gift boxes with crossed ribbons and loop bows: a large crimson box with gold ribbon, a medium dark green box with cream ribbon and a small tan box with red ribbon. Recognised at once as wrapped Christmas presents.
- **Summary**: The near-black notch edge behind the round 2 rejection is gone, and the notch edges on all six tails now match their ribbon colour. The six evidence images and the metrics show no S0, S1 or S2 defect, so the prop passes with four optional S3 notes.

### Structural Review

- **fastening**: PASS - Each ribbon wraps lid and body as a closed loop, and bow loops and tails end inside the knots.
- **load_path**: PASS - Both sections show thin walls and an open cavity, with the lid plate resting on the rim and the walls carrying down to the floor. The small orange block beside the crimson box is most likely a corner of the pine lid left by the cut (about 34 mm high, like that lid), not a loose part.
- **stability**: PASS - Flat bases and a stability margin of 0.142 m.
- **material_grain_direction**: N/A - Paper and ribbon only.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | crimson_body, pine_body and cream_body (plain matte paper, clean) | PASS |
| P02 | crimson_lid, pine_lid and cream_lid | PASS |
| P03 | Ribbon bands on all three boxes, including the underside | PASS |
| P04 | Bow loops on all three boxes (slight angles remain, F02) | PASS |
| P05 | crimson_tail_0 and crimson_tail_1 (both notches now in frame, all edges gold) | PASS |
| P06 | pine_tail_0 and pine_tail_1 (all notch edges beige) | PASS |
| P07 | cream_tail_0 (the near-black notch edge from round 2 is gone) | PASS |
| P08 | cream_tail_1 (all notch edges red) | PASS |
| P09 | Knots on all three boxes (optional polish, F01) | PASS |
| P10 | Normals view, all visible exterior faces (no red) | PASS |
| P11 | UV0 checker on boxes and ribbons (no severe stretch visible) | PASS |
| P12 | FBX, LOD1 and GLB re-imports (shape, bounds and material match) | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Box bodies <-> floor | grounding | PASS | The ribbon crossing touches the floor at z=0.0 and the bodies sit at z=0.0008. Macro 4 shows the red ribbon wrapping under the bottom edge. |
| J02 | Lids <-> body rims | seating | PASS | Both sections show the lid plate resting on the body rim with the lip hanging outside the wall. The cream box was not sectioned, but its heights fit the same seat (body top 0.0862, lid top 0.0880). |
| J03 | Ribbon bands <-> lid lip and body | wrap | PASS | Macro 4 shows the ribbon stepping from lid to body as one continuous strip, with no gap or clipping. |
| J04 | band_0 <-> band_1 | overlap | PASS | One ribbon passes over the other with no visible z-fighting. On all three boxes the outer faces differ by 0.4 mm on top and 0.3 mm underneath. |
| J05 | Knots <-> bands and lids | embed | PASS | Each knot base sits 1 mm below its lid top (0.2470 and 0.2480, 0.1490 and 0.1500, 0.0870 and 0.0880), so there is no gap. |
| J06 | Bow loops <-> knots | embed | PASS | No loose loop end in Macros 1 to 3. On the red bow the lower loop roots still show on the front of the knot (F01). |
| J07 | Ribbon tails <-> knots and lids | embed and rest | PASS | Tail roots leave from under the knot. The lowest point of every tail is within 0.1 mm of its lid top, and all tail tips end on the lid. |
| J08 | Box <-> box | clearance | PASS | Bounds leave 16 mm between crimson and pine and 22 mm between crimson and cream. The top view shows clear floor between cream and pine. |

### Findings

- **F01 [S3]** — `Knots (04 Macro 3 for the red bow, Macro 1 and 2 for the other two)`
  - *Observed*: On the red bow the roots of the two lower loops still run across nearly half of the front of the knot each and almost meet in the middle. The knots on all three bows are smooth rounded blocks with no crease.
  - *Impact*: At very close range the centre of the bow looks like a small cushion instead of ribbon wrapped around the loops. It stays S3 as in round 2: the loops are meant to sit inside the knot, nothing is loose, and in the same red ribbon the overlap reads as a fold.
  - *Fix*: Shorten the lower loop roots on the red bow by about 3 mm so that they end inside the knot, and add a crease or two raised side edges to each knot.
- **F02 [S3]** — `Ribbon tails and loop outlines on all three bows (04 Macro 1, 2 and 3)`
  - *Observed*: Each tail still turns in one visible corner on its outer edge where it stops widening, and the loop outlines show a few slight angles. None of this is visible in the hero or the 1.36 mm/px views.
  - *Impact*: Slight angularity at very close range. Recognition and material reading are not affected.
  - *Fix*: Ease the tail width into its full value with a smooth curve instead of a sudden stop. This needs no extra triangles.
- **F03 [S3]** — `Cream ribbon and flat ribbon bands (04 Macro 2 and Macro 4)`
  - *Observed*: The gold and red loops show a soft sheen, but the cream ribbon and the flat bands look as matte as the wrapping paper.
  - *Impact*: Ribbon and paper are told apart mainly by colour and shape, although the description calls the ribbon satin.
  - *Fix*: Lower the ribbon roughness to about 0.35-0.45 and add a fine weave across its width in the normal map.
- **F04 [S3]** — `LOD1 (06 centre panel, metrics.json)`
  - *Observed*: LOD1 keeps 3614 of 4980 triangles, a reduction of about 27 percent. The right face of the crimson lid also looks slightly lighter near its front corner than in the FBX panel, but the panel is too small to tell why.
  - *Impact*: Every loop, lid and ribbon is still there and the bounds match within 0.2 mm, so nothing is broken. LOD1 just saves little at distance.
  - *Fix*: Aim for about half of LOD0 by removing cross-sections from loops and tails, while keeping every loop, the lid overhang and the ribbon steps. Check the lid normals after the reduction.
