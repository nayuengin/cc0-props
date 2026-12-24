# Independent Adversarial 3D Review — `spellbook-lectern`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=6`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=1`, `S2=2`, `S3=3`
- **Blind Identification**: Carved wooden lectern on a four-footed turned pedestal with brass collars, holding a large open book with a star-in-circle diagram and ribbon markers - clearly a wizard's spellbook stand. Use was obvious at once, although the page text read as rows of black bars rather than writing.
- **Summary**: The lectern is instantly recognisable, structurally convincing and within budget. It is rejected for inverted normals on the curled page corner, plus placeholder-looking pages and brass/oak materials that fail at close range.

### Structural Review

- **fastening**: PASS - Column courses, head block, brackets and screwed lip are all seated; left/right foot tenons need a clean section to confirm (F04).
- **load_path**: PASS - Desk -> head block/brackets -> abacus -> capital -> shaft -> vase -> hub -> feet -> pads, continuous in the side section.
- **stability**: PASS - COM at z 0.876 m stays 164 mm inside a 480 mm four-foot base.
- **material_grain_direction**: PASS - Vertical grain on hub and column reads correctly; texture artefacts are covered by F03.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Foot pads (x4) | PASS |
| P02 | Scroll feet (x4) | PASS |
| P03 | Stepped hub | PASS |
| P04 | Turned vase - grain pinch on foot torus | FAIL |
| P05 | Fluted shaft, capital, abacus | PASS |
| P06 | Brass collars, lip, corner guards - flat mustard material | FAIL |
| P07 | Head block, battens, scroll brackets - smeared head-block texture | FAIL |
| P08 | Desk board and crest star | PASS |
| P09 | Leather cover and page gatherings | PASS |
| P10 | Curled leaf - inverted faces | FAIL |
| P11 | Script and rubric drawings | FAIL |
| P12 | Ribbon markers | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Foot pads <-> ground | grounding | PASS | min_z = 0 with flat pads; COM margin 164 mm. |
| J02 | Scroll feet <-> foot pads | seating | PASS | Scroll bottoms sink about 3.4 mm into the pads. |
| J03 | Front/back scroll feet <-> hub | tenon | PASS | About 40 mm insertion, continuous in the side section. |
| J04 | Left/right scroll feet <-> hub | tenon | PASS | Same 40 mm bounding-box insertion as front/back, but the front section shows dark rectangles there; re-render required (F04). |
| J05 | Hub <-> vase <-> shaft <-> capital <-> abacus | stacked tenon with brass collars | PASS | 7-15 mm overlap at each course; collars cover the shaft ends. |
| J06 | Abacus <-> head block <-> desk board | seating | PASS | Head block seated 6 mm into the abacus, its sloped top meets the desk underside, battens and scroll brackets brace the board. |
| J07 | Brass lip <-> desk front edge | fastener | PASS | Four screws through the lip. |
| J08 | Book cover <-> desk and lip | resting contact | PASS | Cover lies on the slope and is stopped by the lip. |
| J09 | Ribbon markers <-> book | bound at spine head | PASS | Lower ends hang free over the lip as expected; head-end anchorage is not shown (F05). |

### Findings

- **F01 [S1]** — `Right page, lower outer corner (curled leaf) - 03 Normals panel`
  - *Observed*: A red/salmon patch is visible on the upward-facing right page at its lower outer corner while the rest of the model is blue.
  - *Impact*: Red marks inverted faces on an exterior surface: with backface culling that corner renders as a hole or shades wrongly, exactly where the book is inspected.
  - *Fix*: Recalculate outward normals on the curled leaf after bending; if the curl folds the thin leaf through itself, enlarge the curl radius or rebuild it as a consistently wound sheet, then re-render the normals panel with zero red.
- **F02 [S2]** — `Open pages: script and magic circle - 04 Macro 4, 01 hero, 02 Top`
  - *Observed*: Text is made of solid black rectangular dashes that look like redaction bars, and the magic circle's inner ring is a visible low-sided polygon with straight segments also on the outer ring; all lines have constant width.
  - *Impact*: The pages are the closest-inspected surface of a spellbook prop and look like placeholder graphics at reading distance.
  - *Fix*: Replace the bars with glyph-like strokes or runes (varied words, an illuminated initial, marginal notes) in the texture instead of about 900 tris of raised bars and lines, and redraw the circle with smooth curves and an inner rune band.
- **F03 [S2]** — `Brass trim and oak texture - 04 Macros 1-3, 02 Front`
  - *Observed*: Lip and collars are flat uniform mustard yellow with no highlight, polish variation or tarnish. Oak grain bands have stair-stepped edges on the vase and legs, pinch into a bright knot on the vase foot torus, and smear into blurred horizontal streaks on the head-block face in Macro 3.
  - *Impact*: Brass reads as painted wood and the oak breaks down at inspection distance on the parts nearest the player.
  - *Fix*: Lower brass roughness and add darker tarnish in grooves with brighter worn edges; smooth the grain function, map turned parts cylindrically around their axis to remove the pinch, and correct the head block UV scale to match its neighbours.
- **F04 [S3]** — `Left/right foot tenons in hub - 05 front section`
  - *Observed*: Two dark rectangles appear inside the hub roughly 55-95 mm from the axis, where the left/right tenons sit, while the identical front/back feet are solid in the side section and metrics show equal 40 mm insertion.
  - *Impact*: Most likely a section-rendering artefact, but the seating of two load-bearing feet is not cleanly proven.
  - *Fix*: Re-render the section with the cut plane offset by a few millimetres; if a real void remains, make tenon and mortise coincide on all four feet.
- **F05 [S3]** — `Scroll feet and ribbon heads - 04 Macros 1 and 4`
  - *Observed*: Scroll-foot ends are plain faceted discs with no carved spiral, and both ribbons run parallel to the gutter instead of converging at the spine head.
  - *Impact*: Minor loss of craft and plausibility at close range.
  - *Fix*: Cut a shallow spiral groove into the volute faces and start both ribbons from one point under the headband before they diverge.
- **F06 [S3]** — `LOD1 export - metrics.json versus 06 LOD1 panel`
  - *Observed*: metrics lists 6410 LOD1 triangles but the re-imported LOD1 file has 6388, while FBX and GLB counts match exactly.
  - *Impact*: Suggests degenerate or duplicate faces in LOD1 that the importer drops; no visual break seen.
  - *Fix*: Clean degenerate and duplicate faces after decimation and re-export until the counts agree.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=6`
- **Blind Identification**: Dark carved wooden lectern on a fluted column with brass collars and four scroll feet, holding a large open book with a decorated initial, handwritten script, a hexagram magic circle and ribbon markers. I read it at once as a wizard's spellbook stand, and the pages now read as real writing.
- **Summary**: All three blocking findings from round 1 are fixed: the curled leaf shows no inverted faces, the pages carry real lettering and a smooth rune circle, and the brass and oak hold up in the macros. No S0, S1 or S2 defect was found in the six evidence images or the metrics, so the lectern passes with six optional S3 notes.

### Structural Review

- **fastening**: PASS - Every column course, foot, bracket and the head block is seated by a measurable overlap, and the lip is screwed.
- **load_path**: PASS - Desk -> head block and brackets -> abacus -> capital -> shaft -> vase -> hub -> feet -> pads, continuous in the side section.
- **stability**: PASS - COM at z 0.831 m stays 167 mm inside the 480 mm four-foot base.
- **material_grain_direction**: PASS - Vertical grain on the hub, vase and column and lengthwise grain on the desk read correctly; the feet are blotchy but not misdirected (F02).

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Foot pads (x4) | PASS |
| P02 | Scroll feet and scroll eyes (x4) | PASS |
| P03 | Stepped octagonal hub | PASS |
| P04 | Turned vase - grain now wraps cleanly, no pinch on the foot torus | PASS |
| P05 | Fluted shaft, capital, abacus | PASS |
| P06 | Brass collars, lip, screws, corner guards - tarnished grooves and edge highlights added | PASS |
| P07 | Head block, battens, scroll brackets - grain soft but consistent with neighbours | PASS |
| P08 | Desk board, crest star and studs | PASS |
| P09 | Leather cover and page blocks | PASS |
| P10 | Curled leaf - no red left in the normals panel | PASS |
| P11 | Script, illuminated initial and magic circle - redrawn as lettering with a smooth rune ring | PASS |
| P12 | Ribbon markers - now converge at the spine head | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Foot pads <-> ground | grounding | PASS | min_z = 0 on four flat pads; stability margin 167 mm. |
| J02 | Scroll feet <-> foot pads | seating | PASS | Scroll bottoms sink 3.4 mm into the pads; Macro 1 shows clean contact. |
| J03 | Front/back scroll feet <-> hub | tenon | PASS | 40 mm insertion, solid in the side section. |
| J04 | Left/right scroll feet <-> hub | tenon | PASS | Same 40 mm insertion as front/back. The hub mesh has no pocket, so the dark rectangles in the front section are not a void (F01). |
| J05 | Hub <-> vase <-> shaft <-> capital <-> abacus | stacked tenon with brass collars | PASS | Overlaps of 8, 13, 15 and 7.5 mm; collars cover both shaft ends. |
| J06 | Abacus <-> head block <-> desk board | seating | PASS | Head block sits 6 mm into the abacus and its sloped top meets the desk underside. |
| J07 | Scroll brackets <-> head block and battens | tenon and bearing | PASS | 14 mm into the head block and 15 mm across each batten. |
| J08 | Brass lip <-> desk front edge | fastener | PASS | Lip touches the desk edge and carries four screw heads. |
| J09 | Book cover <-> desk and lip | resting contact | PASS | Cover lies on the slope and is stopped by the lip, with no visible gap. |
| J10 | Curled leaf <-> right page block | bound sheet | PASS | Closed thin sheet lying on the page block; only the outer corner lifts. |
| J11 | Ribbon markers <-> book | bound at spine head | PASS | Both ribbons start at the spine head, follow the gutter and hang plumb over the lip. |

### Findings

- **F01 [S3]** — `Left/right foot tenons and bracket joints - 05 front section`
  - *Observed*: The two dark rectangles from round 1 are still present, about 60-97 mm from the axis. The mirrored bracket joints also differ from each other: a full-height dark line on the left, a small dark square on the right.
  - *Impact*: Evidence quality only. The hub's 144 vertices and 284 triangles equal an uncut 8-sided, 18-ring solid, and all four feet enter it by the same 40 mm, so there is no void. The section cap most likely leaves areas unfilled where two solids overlap.
  - *Fix*: Cap each part separately, or merge the parts before cutting, so overlapping tenons render as solid orange.
- **F02 [S3]** — `Scroll feet - 04 Macro 1`
  - *Observed*: The new scroll eyes are 8-sided cones with smooth shading and read as a crease rather than a carved spiral. The oak on the scroll and arm is cloudy and blotchy beside the clean vertical grain on the hub.
  - *Impact*: Small loss of craft at floor level; not noticeable in the hero or multiview images.
  - *Fix*: Cut a shallow spiral groove or use a bevelled round button with at least 16 sides, and run the grain along the arm of the foot.
- **F03 [S3]** — `Turned vase outline - 04 Macro 2`
  - *Observed*: The belly and neck outline shows short straight segments at macro distance; the vase has 22 sides and 17 rings.
  - *Impact*: Visible only from very close, low viewpoints; the outline looks smooth in the hero and multiview images.
  - *Fix*: Add rings at the belly and neck, paid for by simplifying the two collars, which use 528 triangles each.
- **F04 [S3]** — `Brass lip and screws - 04 Macro 3`
  - *Observed*: The grooves now carry dark tarnish and the rolled edges catch light, but the broad face is still an even pale gold with a few grey smudges, and the screw heads are plain discs without slots.
  - *Impact*: The lip reads as brass but remains the plainest metal part, directly in front of the reader.
  - *Fix*: Add fine lengthwise brushing and a soft roughness variation to the broad face, and cut a slot with a dark rim into each screw head.
- **F05 [S3]** — `Page script and rune ring - 04 Macro 4`
  - *Observed*: Letter and rune edges are soft at macro distance.
  - *Impact*: The text stays legible but blurs slightly when a player leans in to read it.
  - *Fix*: Give the two page faces a larger share of the 2048 atlas, about 1.5 times their current texel density.
- **F06 [S3]** — `LOD1 export - metrics.json and 06 LOD1 panel`
  - *Observed*: LOD1 has 6546 triangles against 7934 in LOD0, a saving of only 17.5%. The authored and re-imported LOD1 counts now match.
  - *Impact*: Shape and materials are intact, but the LOD gives little performance benefit.
  - *Fix*: Reduce the collars, shaft flutes and page blocks more strongly, aiming for about half of LOD0, while keeping the feet, brackets and ribbons.
