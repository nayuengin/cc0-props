# Independent Adversarial 3D Review — `kagami-mochi-sanbo`

- **Final Verdict**: **PASS** (Round 4)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=5`, `S3=3`
- **Blind Identification**: A Japanese New Year kagami-mochi: two stacked round white rice cakes topped with a leafy daidai orange, set on red-bordered white paper over a pale unpainted wooden sanbo stand with jewel-shaped cutouts. Object and purpose (seasonal offering and display) were clear from the hero image alone, before meta.json was read. The leaf already looked jagged at this distance.
- **Summary**: REJECT: the structure, load path, real cutouts, outward normals and FBX/LOD1/GLB parity all hold, with no S0 or S1 findings. Five S2 defects must be fixed before acceptance: the faceted leaf, its striped texture, the sawtooth red paper border, the broken wood grain on the tray corners, and the polygonal outlines of the daidai and mochi.

### Structural Review

- **fastening**: PASS - The drum is housed about 1.5 mm into the tray and two cleats are let into the tray floor. No load-bearing part is only surface-glued.
- **load_path**: PASS - The section shows a continuous path from daidai to upper mochi, lower mochi, paper, tray floor, drum walls and ground. The tray overhangs the drum by 35 mm per side, but the load sits directly above the drum.
- **stability**: PASS - The centre of mass at (0.0001, 0.0005, 0.1118) m lies over a +/-70 mm base with a 69.5 mm stability margin, and the prop is grounded at z=0.
- **material_grain_direction**: FAIL - On the chamfered corners of the tray rim, the long horizontal grain turns into steep arcs that look like end grain. See F04.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | sanbo_drum | PASS |
| P02 | sanbo_tray | FAIL |
| P03 | sanbo_cleats | PASS |
| P04 | folded_paper | FAIL |
| P05 | mochi_lower | FAIL |
| P06 | mochi_upper | FAIL |
| P07 | daidai | FAIL |
| P08 | daidai_leaf_and_stem | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | sanbo_drum <-> ground | grounding | PASS | min_z is 0.0 and the lower edge of the drum meets the floor cleanly in Macro 1. |
| J02 | sanbo_drum <-> sanbo_tray | housed seat | PASS | Drum top at z=0.1215 m sits about 1.5 mm into the tray underside at z=0.120 m. Both section views show the walls meeting the tray floor with no gap. |
| J03 | sanbo_cleats <-> sanbo_tray | housed seat | PASS | Cleat tops at z=0.1212 m are let about 1.2 mm into the tray floor. The right-hand section shows both cleats in contact. |
| J04 | sanbo_cleats <-> sanbo_drum | locating | PASS | Cleat ends reach +/-65.5 mm in Y inside a drum whose outer faces are at +/-70 mm, so they register against the front and back walls. They stand clear of the left and right walls, where the housed seat does the locating. |
| J05 | folded_paper <-> sanbo_tray rim | fold-over drape | PASS | Paper tops out at z=0.1417 m over a rim at z=0.141 m, with no z-fighting or rim poking through. All four flaps hang down to z=0.105 m. |
| J06 | mochi_lower <-> folded_paper | resting contact | PASS | The section shows the cake bearing on the flat centre of the paper, and Macro 2 and 4 show a continuous contact shadow. |
| J07 | mochi_upper <-> mochi_lower | soft pressed contact | PASS | About 1.4 mm of overlap (0.1626 m against 0.1640 m) reads as soft dough settling, with no gap. |
| J08 | daidai <-> mochi_upper | nested contact | PASS | About 2.1 mm of overlap (0.1938 m against 0.1959 m). The fruit sits in the cake rather than balancing on a point. |
| J09 | stem and calyx <-> daidai | socketed with calyx collar | PASS | The part starts at z=0.2321 m, below the fruit top at z=0.2360 m, and the star-shaped calyx covers the entry point. |
| J10 | petiole <-> leaf blade | continuous growth | FAIL | The petiole meets the blade in a kinked, spur-like knot of polygons in Macro 3. See F01. |
| J11 | tray rim and drum board <-> their own closing ends | lap seam | PASS | Both rings are closed with no gap or break, but no lap seam is shown. See F06 (S3). |

### Findings

- **F01 [S2]** — `Daidai leaf geometry: Macro 3, hero, clay view`
  - *Observed*: The upper margin of the leaf is five straight segments with hard corners, and the lower margin is almost a single straight line. The petiole joins the blade in a kinked, spur-like knot. In clay the leaf reads as a small pennant on a pole, and in the hero view its outer end looks cut off straight.
  - *Impact*: The leaf is the highest point of the silhouette and stands alone against the background, so its facets are obvious even at hero distance.
  - *Fix*: Rebuild the blade with about 10 outline points per side running to a drawn-out tip, keeping the centre fold and adding a slight curl. Taper the petiole into the blade base as one continuous strip, with a small swelling where it leaves the stem.
- **F02 [S2]** — `Daidai leaf texture: Macro 3, top view, hero`
  - *Observed*: High-contrast light and dark green stripes run parallel across the whole blade at even spacing, ignoring the centre fold. There is no midrib line, and no side veins branch from one. In the top view the pattern looks like hatching.
  - *Impact*: The leaf reads as striped cloth or moire instead of a citrus leaf, so its material fails close-up inspection.
  - *Fix*: Draw the veins in leaf-local UVs: one pale midrib along the fold and 7 to 9 faint side veins per half, mirrored about the midrib and curving towards the margin. Keep the contrast low, and make the upper face darker and glossier than the underside.
- **F03 [S2]** — `Red border of the folded paper: Macro 2, Macro 4, hero, top view`
  - *Observed*: The inner edge of the red band is a stair-stepped sawtooth along both arms of the flap in Macro 2, and the band on the far rim has a nick in it in Macro 4. The left and right bands already look ragged in the hero view. The outer edge, which is real geometry, is clean.
  - *Impact*: The crisp red edge is the defining feature of this ceremonial paper. Here it reads as a low-resolution painted texture.
  - *Fix*: Add an edge loop along the inner boundary of the band and map the red and white zones to separate UV regions with at least 4 px of bleed, so that geometry defines the edge. Alternatively, rotate the paper UV island so all four borders run parallel to the texel grid.
- **F04 [S2]** — `Chamfered corners of the tray rim: hero (front corner), front and left views, right edge of Macro 2`
  - *Observed*: The adjoining rim faces show long horizontal grain, but on the chamfers it turns into steep curved arcs that look like end grain. The grain on the rim, and on the drum in Macro 1, is also made of broad, smeared bands with torn-looking edges.
  - *Impact*: meta.json describes the stand as bent thin board, so the grain must carry on around each corner. The break makes the rim look sawn from a solid block, and it sits at the nearest point of the hero view.
  - *Fix*: Unwrap the rim as one strip with U running along the perimeter, and carry the same grain across the chamfers instead of projecting a 3D wood pattern. In the same pass, replace the broad bands on the tray and drum with fine, nearly straight, low-contrast cypress grain.
- **F05 [S2]** — `Outlines of the daidai (Macro 3, side views) and both mochi (Macro 4)`
  - *Observed*: The daidai outline is a visible polygon in Macro 3, and its corners can still be picked out in the side views at 0.77 mm/px. In Macro 4 the right-hand edges of both mochi turn through angular corners instead of a continuous curve.
  - *Impact*: The fruit and the two cakes are the subject of the prop, and faceted curves on prominent silhouettes fail the gate.
  - *Fix*: Redistribute triangles rather than adding them, since 1988 of 2000 are used. Collapse rings hidden in contact areas (underside of both mochi, top of the lower mochi under the upper one, base of the daidai), then place them on the tight side curve of each mochi and around the daidai profile until no corner shows in Macro 3 and 4.
- **F06 [S3]** — `Drum back panel and tray rim: back view, hero, cross-section`
  - *Observed*: No lap seam, lacing or saw kerf is visible on the drum or the tray rim in any view. The back panel is a blank face and the vertical corners look sharp.
  - *Impact*: The stand is described as kerf-bent thin board, but nothing shows how the board closes on itself. This affects authenticity, not validity.
  - *Fix*: Add a shallow lap joint with two or three cherry-bark stitches on the back of the drum and on the tray rim, and round the outer vertical corners slightly.
- **F07 [S3]** — `Surface of both mochi: Macro 4, hero`
  - *Observed*: Both cakes are an almost uniform grey-white with a smooth sheen on the shoulder, and they are close in tone to the paper beneath them.
  - *Impact*: They are clean and recognisable, but at close range the surface could pass for plaster or polished stone.
  - *Fix*: Use a slightly warmer white than the paper, add a matte starch bloom through the roughness map, and add very soft hand-formed unevenness.
- **F08 [S3]** — `Daidai peel: Macro 3`
  - *Observed*: The highlight on the peel breaks into angular patches, because the surface relief is coarse compared with real citrus pores.
  - *Impact*: The peel looks slightly like hammered plastic at close range.
  - *Fix*: Use finer, shallower pore dimples in the normal map and vary the roughness gently so the highlight stays soft and continuous.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T01:52:46.298662+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: Japanese kagami mochi with two flattened white cakes, a leafy orange and a red-edged paper on a pale wooden offering stand with pierced sides.
- **Summary**: The stack rests on a continuous folded sheet, a raised tray and a pierced wooden drum. All 13 component contacts remain present in the 2,000-triangle GLB and FBX and 1,622-triangle LOD1. The 11 shells are closed. Neither UV set has collapsed triangles or positive-area overlaps, including alternate FBX quad splits. The GLB and the exposed FBX surfaces retain outward shading.

### Structural Review

- **fastening**: The rear seam marks follow the wrapped drum and tray rim. Both crosspieces enter the front and back wall and the underside of the tray. The sheet drapes over all four sides. The fruit, calyx, stem and leaf meet without a visible gap.
- **load_path**: The fruit sits in a shallow contact patch in the upper cake. The lower cake spreads its weight over the paper and 5 mm tray floor. The two crosspieces and 6 mm drum wall carry the tray to the lower rim. The three through-openings retain continuous wood above and below.
- **stability**: The base spans 140 mm across the flats. Its 16 lowest vertices lie on the ground plane. The projected centre of the combined solids has a 69.39 mm margin inside the support polygon under a uniform density assumption. The fruit stays near the centre.
- **material_grain_direction**: The pale wood grain runs around the bent sides and along the crosspieces. The paper has a distinct red border and a solid folded edge. Subtly varied matte white cakes contrast with the orange peel and the green calyx, stalk and leaf.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Pierced drum and bearing rim | PASS |
| P002 | Tray floor and bent rim | PASS |
| P003 | Negative X crosspiece | PASS |
| P004 | Positive X crosspiece | PASS |
| P005 | Folded paper and red edging | PASS |
| P006 | Lower cake | PASS |
| P007 | Upper cake | PASS |
| P008 | Orange | PASS |
| P009 | Calyx | PASS |
| P010 | Stem | PASS |
| P011 | Leaf and petiole | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Drum / ground | Seat the entire lower ring | PASS | The bevel terminates at z = 0 mm. No foot floats or projects below the ground. |
| J002 | Drum / tray | Support the tray perimeter | PASS | The drum reaches z = 121.5 mm, 1.5 mm into the underside of the tray. The internal rim is continuous. |
| J003 | Negative X crosspiece / drum | Bridge front and back | PASS | Both ends enter the walls by 1.5 mm above the tops of the openings. No exposed end pierces the outside. |
| J004 | Negative X crosspiece / tray | Brace the underside | PASS | The 12 mm wide piece reaches z = 121.2 mm, seated 1.2 mm into the tray floor. |
| J005 | Positive X crosspiece / drum | Bridge front and back | PASS | Both ends enter the walls by 1.5 mm above the tops of the openings. No exposed end pierces the outside. |
| J006 | Positive X crosspiece / tray | Brace the underside | PASS | The 12 mm wide piece reaches z = 121.2 mm, seated 1.2 mm into the tray floor. |
| J007 | Tray floor / sheet | Support the stack | PASS | The bottom of the sheet at z = 124.94 mm sits 0.06 mm into the floor. The upper paper face stays clear. |
| J008 | Front tray rim / paper fold | Carry the fold over the lip | PASS | The fold crosses the 141 mm rim and turns down outside the wood to z = 105 mm. The red edge stays continuous. |
| J009 | Right tray rim / paper fold | Carry the fold over the lip | PASS | The fold crosses the 141 mm rim and turns down outside the wood to z = 105 mm. The red edge stays continuous. |
| J010 | Back tray rim / paper fold | Carry the fold over the lip | PASS | The fold crosses the 141 mm rim and turns down outside the wood to z = 105 mm. The red edge stays continuous. |
| J011 | Left tray rim / paper fold | Carry the fold over the lip | PASS | The fold crosses the 141 mm rim and turns down outside the wood to z = 105 mm. The red edge stays continuous. |
| J012 | Paper / lower cake | Provide a broad bearing | PASS | The cake base seats 0.40 mm into the paper over a contact width of about 106 mm. It remains above the wood. |
| J013 | Lower / upper cake | Keep the stack seated | PASS | The two rounded skins meet over roughly 68 mm across. The 1.4 mm overlap at the crown is contained within the soft cakes. |
| J014 | Upper cake / fruit | Keep the fruit centred | PASS | The peel meets the flattened crown at z = 196.22 mm over a contact width of about 19 mm. |
| J015 | Fruit / calyx | Seat the lobes | PASS | The green cap crosses the peel around the stem and its underside is concealed. |
| J016 | Fruit / stem | Anchor the stalk | PASS | The stem enters the fruit below z = 236 mm. The stalk base remains inside the orange. |
| J017 | Calyx / stem | Close the stem socket | PASS | Their surfaces meet around the base of the stalk without a light gap. |
| J018 | Stem / petiole | Attach the leaf | PASS | The branch enters the stalk between z = 245.21 and 247.48 mm. The GLB triangulation is clean. An alternate long diagonal of a concave FBX root quad would reverse a 0.237 square mm triangle entirely inside the stalk, at least 0.15 mm below its surface in both detail levels. It cannot affect the exposed leaf. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T02:09:23.142316+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A kagami mochi offering with two round rice cakes, a citrus fruit and leaf on red-edged paper over a pierced wooden sanbo.
- **Summary**: Two uneven rice cakes, a leaf-topped fruit and the four red folds remain clear from all sides. The three openings have inner walls and the rear face closes the stand. All 18 retained files match their hashes. Only the collision mesh changed. GLB and FBX contain 2,000 triangles each, and LOD1 contains 1,622. All eleven shells are closed with outward winding. Both UV sets have zero collapsed triangles and zero positive-area overlaps. The concave leaf end lies inside the stem. Its FBX polygon normal agrees with both triangles on the internal diagonal, also present in GLB. The 52-triangle convex collider seats on the same floor.

### Structural Review

- **fastening**: The octagonal drum holds the tray between two parallel cleats. Paper wraps the rim without opening a seam. The underside supports stop inside the tray. The fruit retains its calyx and a thick stem around the leaf root.
- **load_path**: Fruit weight passes through the upper and lower cakes and folded paper to the tray, across both cleats and the drum wall to the complete bottom rim.
- **stability**: Sixteen visual floor points at zero enclose the projected volume centroid with a 69.39 mm margin. The convex proxy has eight floor points, about 98.4 percent of that support area and a footprint boundary within 1.15 mm of the original. It follows the 216 mm square, 259.86 mm high envelope and bridges the openings and undercuts.
- **material_grain_direction**: Light horizontal grain wraps the drum. The cut edges and darker interior remain distinct from the white paper and cakes. The red edging follows the folds, the citrus has a dimpled peel and the leaf veins branch from a central rib. Exported views retain those distinctions.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Three-window drum and rear seam | PASS |
| P002 | Square tray and raised rim | PASS |
| P003 | Left cleat | PASS |
| P004 | Right cleat | PASS |
| P005 | Red-edged folded sheet | PASS |
| P006 | Lower cake | PASS |
| P007 | Upper cake | PASS |
| P008 | Citrus | PASS |
| P009 | Calyx | PASS |
| P010 | Stem | PASS |
| P011 | Leaf and buried root | PASS |
| P012 | Convex collision proxy | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Drum / floor | carry the assembly | PASS | The level rim has a 140 mm span and neither the paper nor the cleats descend to the floor. |
| J002 | Drum / tray | seat | PASS | The drum rises to 121.5 mm against the 120 mm tray underside. |
| J003 | Left cleat / drum | register the tray | PASS | The 12 by 131 mm bar at x=-40 mm meets the inside of the drum at both ends. |
| J004 | Left cleat / tray | secure | PASS | The bar spans heights 108 to 121.2 mm and engages the underside without appearing on the top. |
| J005 | Right cleat / drum | register the tray | PASS | The 12 by 131 mm bar at x=40 mm meets the inside of the drum at both ends. |
| J006 | Right cleat / tray | secure | PASS | The bar spans heights 108 to 121.2 mm and engages the underside without appearing on the top. |
| J007 | Folded sheet / tray | bear on the tray and drape outside it | PASS | The sheet crosses the rim and turns down at four corners. Its edge returns to 105 mm height, clear of the drum. |
| J008 | Lower cake / sheet | rest | PASS | The 125.50 mm bottom meets the central sheet inside the lip. No tray surface cuts through the cake. |
| J009 | Upper cake / lower cake | rest | PASS | The upper base at 162.85 mm seats on the lower crown at 164.25 mm. |
| J010 | Fruit / upper cake | rest | PASS | The fruit starts at 194.08 mm and beds into the 196.22 mm crown. |
| J011 | Calyx / fruit | attach | PASS | The lobed base straddles the peel near the top of the fruit. |
| J012 | Stem / fruit | anchor | PASS | The stem starts at 233.63 mm below the fruit crown at 236.94 mm. |
| J013 | Stem / calyx | join | PASS | The stalk passes through the central region and clears the calyx tips. |
| J014 | Leaf / stem | insert | PASS | All four end vertices lie between 0.15 and 1.44 mm inside the stem hull. The correct internal diagonal produces two positive 1.17 square mm triangles. |
| J015 | Collider / drum and floor | approximate the support | PASS | The convex shape has 28 vertices. Only its bottom ring rests at zero. The broad upper contour does not turn into a full-width floor contact. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 4 — PASS

- **Reviewed At**: `2026-12-26T11:39:46+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: Japanese New Year kagami mochi. Two stacked rice cakes, a small orange with stem and green leaf, red-bordered white paper and a wooden offering pedestal with open cutouts.
- **Summary**: Recognizable stacked New Year offering from the silhouette alone. The three open walls, solid rear seam, braces beneath the deck, four hanging points and fruit attachments remain distinct on close inspection. Reduced and repeated views keep the load-bearing contacts.

### Structural Review

- **fastening**: The tray engages the wall ring and two cross supports. Paper lies in the tray and turns over four rim edges. The cakes and citrus sit in shallow seats. The calyx and stalk engage the peel, with the leaf base inside the stalk.
- **load_path**: Leaf to stem and calyx to citrus, then both cakes to the paper and deck. Deck contact extends around all walls and over both rails. The rails enter the front and rear walls above the cutouts.
- **stability**: Continuous Z0 perimeter of 3197.253 mm2, support hull 19581.255 mm2. Uniform-volume centroids project at least 69.389 inside the outer hull in both displays and 68.816 for full display against proxy.
- **material_grain_direction**: Wood grain tracks the horizontal boards around the upright walls and tray. The rear join marks follow the seam. Red ink follows all folded points. Rice has a softer surface than the mottled peel, and the central vein follows the arch of the leaf.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0 | Hollow stand with three pierced faces, rear seam and floor ring | PASS |
| 1 | Octagonal tray floor and raised perimeter | PASS |
| 2 | Negative-X cross rail | PASS |
| 3 | Positive-X cross rail | PASS |
| 4 | Red-bordered paper with four folded points | PASS |
| 5 | Lower rice cake | PASS |
| 6 | Upper rice cake | PASS |
| 7 | Citrus fruit | PASS |
| 8 | Calyx | PASS |
| 9 | Stalk | PASS |
| 10 | Leaf blade and petiole | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0 / floor | Support ring | PASS | Sixteen flat triangles meet Z0. The 6 thick walls at radius 64-70 remain continuous below the cutouts. Both side openings pass a ray at Y2.09 Z37.14 and the front opens onto the rear wall at Z50.07. |
| J02 | 0 / 1 | Wall top into deck | PASS | Z120-121.5 engagement within a 5 thick deck. The central hollow remains open underneath. |
| J03 | 2 / 0 | Rail to both end walls | PASS | X -46 to -34, Y ends at +/-65.5 within 1.5 of wall stock beyond the inner faces at +/-64. Rail starts at Z108 above all holes. |
| J04 | 3 / 0 | Rail to both end walls | PASS | X 34 to 46. Both ends enter by 1.5 at the same height with no exterior exposure. |
| J05 | 2 / 1 | Negative-X underside brace | PASS | Width 12 with upper 1.2 seated in the deck. Lower face stays below Z120. |
| J06 | 3 / 1 | Positive-X underside brace | PASS | Top at 121.2 inside the tray, over a 131 long span. |
| J07 | 4 / 1 | Paper bed and four turns | PASS | Central paper Z124.94-125.90 engages the deck by 0.06. All four folds rise over the rim. Gap 0.027 at radius 101.5 closes to a 0.004 overlap near 103.21. Hanging points remain outside the wood. |
| J08 | 5 / 4 | Lower cake seat | PASS | Bottom 125.50 is 0.40 into the paper, still 0.50 clear of wood. Broad contact reaches about 53 from center. |
| J09 | 6 / 5 | Upper cake seat | PASS | Central overlap 1.403 at both levels, contact extends about 34 from center without cutting through the lower profile. |
| J10 | 7 / 6 | Fruit seat | PASS | Seat reaches about 9.5 either side along X at Z196.216. At (0.32,-2.87) embed is 2.016 full and 1.916 reduced. |
| J11 | 8 / 7 | Calyx into peel | PASS | At (1.2,-4.2) it spans Z233.83-236.78 across the peel at 235.74. The green tips remain on the fruit. |
| J12 | 9 / 7 | Stem anchor | PASS | At (0.32,-2.87) the stem starts at 233.83, about 2.03 inside the orange at both levels. |
| J13 | 9 / 8 | Stem through calyx | PASS | The stem passes through the calyx up to Z237.35 at their intersection and continues into open air. |
| J14 | 10 / 9 | Leaf base to stalk | PASS | Root engages the stalk between Z245.21 and 247.48. Blade thickness along vertical rays at X30.66 and 40.13 measures 0.418 and 0.341 respectively. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

Reseated the supporting tray, fruit, leaf and stem and adjusted the ribbon and wood grain. Checked that the stem covers the leaf root in both meshes. The collision proxy now starts at the floor.
