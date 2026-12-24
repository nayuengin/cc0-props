# Independent Adversarial 3D Review — `open-leather-journal`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=5`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=2`, `S2=5`, `S3=1`
- **Blind Identification**: An open blank notebook or journal with a tan cover edged in pale dashed stitching, a red cord bookmark draped over the left page and a black-and-gold fountain pen lying on the right page. Use: writing. Recognised immediately, although the cover reads as leather from its colour and stitching rather than from its surface.
- **Summary**: The object is recognised at once and its parts are seated without floating pieces, but LOD1 is visibly broken and the gutter thread is buried in the pages (two S1). The stitches, page edges, pen, cord and cover also fall short at close range (five S2), so the prop is rejected.

### Structural Review

- **fastening**: FAIL - the sewn gutter does not exist for the viewer because its thread is buried in the pages (F02). The page blocks, perimeter stitches and pen parts are seated.
- **load_path**: PASS - the pen rests on the page, the page blocks rest on the cover and the cover lies flat on the ground.
- **stability**: PASS - the 310 x 214 mm cover is the base and the stability margin is 107 mm.
- **material_grain_direction**: N/A - there is no structural wood.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | cover | FAIL |
| P02 | stitching, cover perimeter | FAIL |
| P03 | stitching, gutter thread | FAIL |
| P04 | pages_left and pages_right | FAIL |
| P05 | loose_leaf | PASS |
| P06 | bookmark_cord | FAIL |
| P07 | pen_body, pen_cap_band and pen_barrel_ring | FAIL |
| P08 | pen_nib, pen_feed and pen_nib_slit | PASS |
| P09 | pen_clip and pen_finial | PASS |
| P10 | LOD1 mesh | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | cover <-> ground | grounding | PASS | The cover lies flat at z=0 and Macro 4 shows continuous contact at the corner. |
| J02 | pages_left and pages_right <-> cover | seat | PASS | The page blocks start at z=0.0030 against a cover top at z=0.0032, so they sit 0.2 mm into the cover. 05 shows no gap. |
| J03 | loose_leaf <-> gutter | binding | PASS | The leaf reaches x=0 at the gutter. Its lifted fore-edge reads as a natural curl. |
| J04 | bookmark_cord head end <-> gutter | anchor | PASS | The Top and Back views show the cord leaving the head of the gutter near cover level, which is plausible for a marker glued to the spine. |
| J05 | bookmark_cord tail end <-> page edge, cover and ground | drape | PASS | The cord drops over the page edge and the cover and ends in a small thickened tip at z=0.0005. It does not stop in mid-air. |
| J06 | gutter thread <-> pages_left and pages_right | sewn binding | FAIL | The thread is buried in the pages and only breaks through as slivers (F02). |
| J07 | perimeter stitching <-> cover | seat | PASS | The stitching starts at z=0.0028, 0.4 mm below the cover top, so it does not float. Its shape fails separately under F03. |
| J08 | pen_body <-> pages_right | rest contact | PASS | Macro 2 shows a contact shadow with no gap under the cap and barrel. |
| J09 | pen_nib and pen_feed <-> grip section | socket | PASS | The nib and feed run back inside the grip section and leave it through the flared lip in Macro 1. |
| J10 | pen_clip <-> cap and pen_finial | clip root | PASS | The clip runs up the cap and meets the finial in the hero view. |

### Findings

- **F01 [S1]** — `LOD1 mesh (06, centre panel)`
  - *Observed*: A large dark gradient covers the right page and ends in a hard line beside the gutter. The pen has lost its gold nib, cap band and barrel ring and ends in a blunt dark stub. The stitches are no longer visible along the cover edge. Metrics record 1376 LOD1 triangles at build but 1360 after re-import.
  - *Impact*: LOD1 looks like a stained page with a broken pen. It does not match the authored shape, shading or materials.
  - *Fix*: Build LOD1 part by part. Keep the nib, feed, cap band and barrel ring. Reduce the page blocks by removing edge layers while leaving the loops of the top surface alone, then recompute normals with a hard edge between page top and fore-edge. Remove the triangles that are lost on export. Re-render 06 and confirm an evenly lit page, a gold nib, both gold rings and visible stitches.
- **F02 [S1]** — `Gutter thread (04 Macro 3, gutter_stitching)`
  - *Observed*: The macro is meant to show the gutter stitching, but no stitch is visible. A few irregular tan slivers break through the paper along the crease and disappear again.
  - *Impact*: The thread cuts through the page surfaces instead of lying on the fold, so it reads as torn paper or dried glue. The sewn gutter named in the description is missing for the viewer.
  - *Fix*: Open a real valley 1.5 to 2 mm wide between the page blocks and lay 4 to 6 thread segments on the fold, each at least 0.3 mm clear of the paper with both ends entering the fold. If the budget does not allow that, delete the gutter thread, leave a clean crease and remove the claim from the description. Re-shoot Macro 3.
- **F03 [S2]** — `Perimeter stitching (04 Macro 4)`
  - *Observed*: Each stitch is a flat white diamond with pointed ends. There is no round thread, needle hole or groove. Metrics list 365 vertices and 438 triangles, which matches 73 spindles of five vertices and six triangles each.
  - *Impact*: The stitching is the main craft detail of the cover. At close range it reads as diamond-shaped chips scattered on the edge.
  - *Fix*: Use blunt-ended, rounded stitches whose ends dip into the leather inside a shallow groove. Alternatively, model only the groove and bake the thread into normal and albedo, which frees roughly 400 triangles for F05 and F06.
- **F04 [S2]** — `Page block edges (01, 04 Macro 4)`
  - *Observed*: The edges are built from about five zigzag layers, each roughly 4 mm thick, with no fine leaf lines in the geometry or the texture.
  - *Impact*: The block reads as corrugated board or laminated foam rather than a stack of paper.
  - *Fix*: Flatten the edge to a nearly straight face with two or three slightly offset leaf groups, and add fine page lines at a 0.2 to 0.4 mm pitch in albedo and normal, with small variations in length and tone.
- **F05 [S2]** — `Fountain pen (04 Macro 1 and Macro 2)`
  - *Observed*: The pen body has 12 sides. The barrel ring and the flared grip lip show clear polygon corners in Macro 1, and the cap step and cap band show straight segments in Macro 2.
  - *Impact*: The pen is the item a viewer will look at most closely, and its round silhouette is visibly faceted.
  - *Fix*: Use at least 20 segments on the grip lip, barrel ring, cap lip and cap band, with a small bevel on each gold ring. Take the triangles from the stitching (F03).
- **F06 [S2]** — `Bookmark cord (01, 02 Top)`
  - *Observed*: The cord is a chain of straight segments with visible corners across the left page. Its surface is a smooth, uniform red with no braid or fibre.
  - *Impact*: It is the strongest colour accent on the prop, and it reads as a bent plastic tube instead of the braided cord named in the description.
  - *Fix*: Resample the path with a smooth curve so that no corner is visible in the Top view, and add a braid or twist pattern in normal and albedo with a slightly frayed or knotted tail.
- **F07 [S2]** — `Cover (02 Underside, 04 Macro 4)`
  - *Observed*: The cover is a single flat slab, 3.2 mm thick, with no spine crease or hinge line. Macro 4 shows a smooth, even tan surface with no pores, creases or darker burnished edge, and the underside has only faint mottling.
  - *Impact*: Up close the material reads as painted board or plastic, not saddle leather, and the underside gives no sign that the object folds.
  - *Fix*: Add two shallow hinge grooves and a slight spine ridge, a visible leather grain in normal and roughness, and a darker burnished edge. Keep wear light and limited to the corners and the spine.
- **F08 [S3]** — `Pages and nib (01, 04 Macro 1)`
  - *Observed*: The pages are completely blank, and the nib has a slit but no breather hole.
  - *Impact*: Neither harms recognition, but both leave the closest view a little empty.
  - *Fix*: Optionally add faint ruled lines to the page albedo and a small breather hole at the top of the nib slit.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=5`
- **Blind Identification**: An open journal with a brown stitched leather cover and cream pages, a red cord bookmark across the left page and a black-and-gold fountain pen on the right page. Its use for writing was clear at once, and leather, paper, cord and metal could be told apart.
- **Summary**: All seven S1 and S2 findings from round 1 are resolved: LOD1 is clean, the gutter thread lies visibly on the fold, and the stitches, page edges, pen, cord and cover hold up at close range. No S0, S1 or S2 defect was found in the six evidence images, and the five remaining items are optional polish.

### Structural Review

- **fastening**: PASS - The gutter thread now shows as a sewn binding, the page blocks sit 0.2 mm into the cover, and the nib sits inside the grip.
- **load_path**: PASS - The pen rests on the page, the page blocks rest on the cover and the cover lies flat on the ground.
- **stability**: PASS - The 310 x 214 mm cover is the base and the stability margin is 107 mm.
- **material_grain_direction**: N/A - There is no structural wood.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | cover (leather grain and two hinge grooves now visible) | PASS |
| P02 | Perimeter stitching (rounded twisted thread with needle holes) | PASS |
| P03 | gutter_thread_1 to gutter_thread_4 | PASS |
| P04 | pages_left and pages_right (fine leaf lines on the edges) | PASS |
| P05 | loose_leaf (join not shown up close, F02) | PASS |
| P06 | bookmark_cord (smooth curve, braided surface, knotted tail) | PASS |
| P07 | pen_body, pen_cap_band and pen_barrel_ring (slight corners remain, F03) | PASS |
| P08 | pen_nib, pen_feed and pen_nib_slit (breather hole added) | PASS |
| P09 | pen_clip and pen_finial | PASS |
| P10 | Normals view, all visible exterior faces (no red) | PASS |
| P11 | FBX, LOD1 and GLB re-imports (shape, bounds and material match) | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | cover <-> ground | grounding | PASS | The cover lies flat at z=0 and Macro 4 shows continuous contact at the corner. |
| J02 | pages_left and pages_right <-> cover | seat | PASS | The page blocks start at z=0.0030 against a cover top at z=0.0032, so they sit 0.2 mm into the cover. Both sections show no gap. |
| J03 | gutter threads <-> page fold | sewn binding | PASS | Macro 3 shows the thread lying on the floor of the fold with both ends dipping into the paper. The Top view shows all four segments. |
| J04 | loose_leaf <-> pages_left | lifted leaf | PASS | The leaf merges into the page with no step or gap visible in the hero, Top or section views. No macro of the join was supplied (F02). |
| J05 | bookmark_cord head end <-> gutter | anchor | PASS | The Top and Back views show the cord leaving the head of the gutter near cover level, which is plausible for a marker fixed to the spine. |
| J06 | bookmark_cord tail end <-> page edge, cover and ground | drape | PASS | The cord drops over the page edge and the cover and ends in a knotted tail lying on the floor at z=0.0003. |
| J07 | perimeter stitching <-> cover | seat | PASS | The thread sits in the leather between dark needle holes and follows the rounded corner in Macro 4. |
| J08 | pen <-> pages_right | rest contact | PASS | Both sections show the pen resting on the page, and Macro 2 shows a contact shadow with no gap. |
| J09 | pen_nib and pen_feed <-> grip section | socket | PASS | The nib leaves the grip through the flared lip in Macro 1, with no gap around it. |
| J10 | pen_clip <-> cap and pen_finial | clip root | PASS | The clip runs up the cap and meets the finial in the hero and Top views. |

### Findings

- **F01 [S3]** — `Ruled lines on the pages (04 Macro 1, 2 and 3)`
  - *Observed*: The faint ruled lines change direction in small corners where the page bends, because the curve is made of few segments. The page shading itself is smooth.
  - *Impact*: Noticeable only at very close range, where the lines look slightly bent instead of flowing with the page.
  - *Fix*: Fade the lines out before the first bend, or move a few triangles from the cord to the page curve near the gutter.
- **F02 [S3]** — `loose_leaf on the left page (02 Left and Back, metrics.json)`
  - *Observed*: The lifted leaf now starts about 88 mm from the gutter and merges into the page there; in round 1 it ran all the way to the gutter. No seam is visible in the supplied views, but no macro shows the join. From the left, the gap under the leaf is a near-black slot along the whole fore-edge.
  - *Impact*: It reads as a naturally lifted leaf from normal angles. The join is unconfirmed at close range, and the slot looks darker than a gap between cream pages should.
  - *Fix*: Supply a macro of the join with ruled lines crossing it, and lighten the baked AO on the underside of the leaf and on the page below it.
- **F03 [S3]** — `Pen barrel ring, grip lip and cap lip, and the rounded cover corner (04 Macro 1, 2 and 4)`
  - *Observed*: The curves are much smoother than in round 1, but slight corners can still be found on these outlines.
  - *Impact*: Visible only at macro distance on small parts.
  - *Fix*: If triangles can be freed, add segments to the grip lip and cap lip first.
- **F04 [S3]** — `Page block corner over the stitching (04 Macro 4)`
  - *Observed*: The square page corner reaches the stitch row where the cover corner is rounded, and its tip touches one stitch.
  - *Impact*: The corner looks slightly crowded. It does not read as a structural fault.
  - *Fix*: Move the stitch line about 1 mm outward at the corners, or trim the page block by about 1 mm.
- **F05 [S3]** — `LOD1 (06 centre panel, metrics.json)`
  - *Observed*: LOD1 keeps 1650 of 1994 triangles, a reduction of about 17 percent. It now matches LOD0, including the nib, gold rings and stitches, and the triangle count is unchanged after re-import.
  - *Impact*: Nothing is broken, but LOD1 saves little at distance.
  - *Fix*: Aim for about 1000 to 1200 triangles by simplifying the cord, the gutter thread and the pen barrel, while keeping the nib, rings and page curve.
