# Independent Adversarial 3D Review — `hardcover-book-stack`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=5`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=1`, `S2=2`, `S3=3`
- **Blind Identification**: Three hardcover books stacked at loose angles, green, burgundy and navy, with gold lines on the spines, a gold frame on the top cover and a ribbon bookmark. Object and use were clear at first glance.
- **Summary**: The stack is recognisable at once and soundly built, with real board overhang, concave page edges and firm contact between the books. It is rejected because a board corner cuts through the ribbon, and because neither the pages nor the covers carry enough material detail for close viewing.

### Structural Review

- **fastening**: PASS - Boards, spine and page block overlap in every book; nothing is floating.
- **load_path**: PASS - Each book lies flat on the one below, down to the ground.
- **stability**: PASS - Centre of mass at z=56.2 mm with a 68.3 mm margin.
- **material_grain_direction**: PASS - Page lines run parallel to the boards on every edge.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | green_spine, burgundy_spine and navy_spine | FAIL |
| P02 | upper and lower boards of all three books | FAIL |
| P03 | green_pages, burgundy_pages and navy_pages | FAIL |
| P04 | raised spine bands (13) | PASS |
| P05 | gold foil lines on the spines (13 pieces) | PASS |
| P06 | cover_border and cover_lozenge | PASS |
| P07 | ribbon | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | green book <-> ground | grounding | PASS | Lower board and spine both rest at z=0. |
| J02 | green_upper_board <-> burgundy_lower_board | resting contact | PASS | Surfaces at 43.0 mm and 42.9 mm: 0.1 mm lap, no gap. |
| J03 | burgundy_upper_board <-> navy_lower_board | resting contact | PASS | Surfaces at 80.9 mm and 80.8 mm: 0.1 mm lap, no gap. |
| J04 | boards <-> page blocks | binding | PASS | Each page block laps its boards by 0.2 mm, and the boards overhang the pages as they should. |
| J05 | spines <-> boards | hinge | PASS | Each spine shell overlaps its boards. The joint is untidy at the lower corner (F05). |
| J06 | ribbon <-> navy_pages | insertion | PASS | Upper end traced: the ribbon continues about 20 mm into the page block. |
| J07 | ribbon <-> burgundy_upper_board edge | drape | FAIL | The board corner shows through the ribbon at the fold (F01). |
| J08 | ribbon free end | loose end | PASS | Lower end traced: it hangs in front of the burgundy pages and stops at z=52.4 mm, as a loose ribbon should. |

### Findings

- **F01 [S1]** — `ribbon where it folds over the burgundy board (Macro 2)`
  - *Observed*: A thin dark-red line crosses the full width of the ribbon at the fold. It lines up with the board's top edge on both sides, and the ribbon's other fold has no such line.
  - *Impact*: The board corner cuts through the ribbon, which is an unintended penetration on the most eye-catching detail of the stack.
  - *Fix*: Lift the fold until the underside of the ribbon clears the board corner by 0.3-0.5 mm, and add one or two segments to round it. Check the same spot in macro and in LOD1.
- **F02 [S2]** — `page blocks of all three books (Macro 2, Macro 3, Macro 4)`
  - *Observed*: Macro 3 shows the fore-edge as nearly plain beige with faint bands several millimetres wide. Macro 2 and Macro 4 show the other edges as broad ribs. No view shows thin leaf lines.
  - *Impact*: Paper is the main material cue of a closed book and is visible on three of its four sides, but up close it reads as plaster or planed wood.
  - *Fix*: Add leaf lines with uneven spacing and tone to albedo and normal on all page edges, at the finest pitch the 1024 map can hold. Enlarge the page-edge UV islands, taking the space from hidden faces.
- **F03 [S2]** — `covers and spines (Macro 1, Macro 4)`
  - *Observed*: The covers are smooth matte colour with soft cloudy patches. There is no cloth weave or leather grain at macro distance.
  - *Impact*: The largest surfaces of the prop could be cloth, leather or painted plastic; the material cannot be identified up close.
  - *Fix*: Choose one binding material and add its texture to normal and roughness, for example a fine bookcloth weave, with slight wear only at corners and spine ends.
- **F04 [S3]** — `LOD1 (metrics.json)`
  - *Observed*: LOD1 has 1948 triangles, the same as the main model, and the same file size (206348 bytes).
  - *Impact*: It matches the main model but saves nothing at distance.
  - *Fix*: Simplify the bands, foil and page grooves for LOD1, or stop listing an LOD1 for this prop.
- **F05 [S3]** — `lower corner between spine and board of the green book (Macro 4)`
  - *Observed*: The lower board ends in a small stepped notch with a dark gap next to the pointed corner of the spine.
  - *Impact*: It looks like a modelling leftover instead of a book hinge.
  - *Fix*: Run the board up to the inside of the spine, or bridge the groove with a strip of cover material.
- **F06 [S3]** — `gold foil lines on the spines (Macro 1, Macro 4)`
  - *Observed*: The lines stop short of the hinges with blunt square ends, and one line in Macro 4 shows a visible side wall.
  - *Impact*: They look like thin metal strips instead of stamped foil.
  - *Fix*: Extend the lines to the hinge grooves and sink them until they sit almost flush with the cover.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=5`
- **Blind Identification**: Three old hardcover books, green, burgundy and navy, stacked at loose angles, with gold lines on the spines, a gold frame on the top cover and a yellow ribbon bookmark. Recognised at once as a stack of books for a desk or shelf.
- **Summary**: Passed: the ribbon folds cleanly over the board edge, the page edges show leaf lines, and the covers read as leather and cloth, so all round-1 S1 and S2 findings are resolved. Five minor points remain, mainly an LOD1 that saves only 6.5 % of the triangles.

### Structural Review

- **fastening**: PASS - Boards, pages and spine shell connect in every book, and nothing floats.
- **load_path**: PASS - Each book lies flat on the one below, down to the ground.
- **stability**: PASS - The centre of mass is at z = 56.3 mm, with a 58.7 mm margin.
- **material_grain_direction**: PASS - The page lines run parallel to the boards on every visible edge.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | green_spine, burgundy_spine and navy_spine | PASS |
| P02 | Boards of all three books | PASS |
| P03 | Page blocks of all three books | PASS |
| P04 | Raised spine bands (13) | PASS |
| P05 | Gold foil on the spines (13 pieces) | PASS |
| P06 | cover_border and cover_lozenge | PASS |
| P07 | ribbon | PASS |
| P08 | FBX, LOD1 and GLB exports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Green book <-> Ground | grounding | PASS | The lower board and the spine both start at z = 0.0 mm. |
| J02 | Green book <-> Burgundy book | resting contact | PASS | The surfaces are at 43.0 mm and 42.9 mm: 0.1 mm lap, no gap. |
| J03 | Burgundy book <-> Navy book | resting contact | PASS | The surfaces are at 80.9 mm and 80.8 mm: 0.1 mm lap, no gap. |
| J04 | Boards <-> Page blocks | binding | PASS | Boards and pages form one closed mesh per book, and the boards overhang the pages on the three open sides. |
| J05 | Spines <-> Boards and page blocks | hinge | PASS | Each spine shell wraps the rounded back of its book in the section. The lower outside corner is still untidy (F03). |
| J06 | ribbon <-> Navy pages | insertion | PASS | Upper end traced: the ribbon continues about 20 mm into the page block. |
| J07 | ribbon <-> Burgundy upper board edge | drape | PASS | Round-1 F01 (S1) is resolved: in Macro 2 the ribbon folds over the board edge and no red line crosses it. |
| J08 | ribbon free end | loose end | PASS | Lower end traced: it hangs in front of the burgundy pages and ends at z = 52.4 mm, as a loose ribbon should. |

### Findings

- **F01 [S3]** — `LOD1 (metrics.json)`
  - *Observed*: LOD1 has 1822 triangles against 1948 in LOD0 (6.5 % fewer), and the file is only 1.3 % smaller.
  - *Impact*: It matches LOD0 in shape but saves almost nothing at distance.
  - *Fix*: Leave out the raised spine bands in LOD1 (780 triangles in LOD0) and keep the gold lines.
- **F02 [S3]** — `Green and burgundy covers (Macro 1, Macro 4)`
  - *Observed*: The green and burgundy covers now read as grained leather and the navy cover as woven cloth, so round-1 F03 is resolved. Up close, the leather grain consists of dark, high-contrast blotches with slightly blocky edges, larger than real leather grain.
  - *Impact*: At very close range the grain looks partly printed.
  - *Fix*: Make the pattern about half as large, lower its colour contrast, and let the normal and roughness maps carry more of the grain.
- **F03 [S3]** — `Lower corner between spine and board of the green book (Macro 4)`
  - *Observed*: The small step between the pointed corner of the spine and the lower board is still there. This repeats round-1 F05.
  - *Impact*: It looks like a modelling leftover instead of a book hinge.
  - *Fix*: Run the board up to the inside of the spine, or bridge the groove with a strip of cover material.
- **F04 [S3]** — `Page edges (Macro 3)`
  - *Observed*: Thin, uneven leaf lines are now visible on every page edge, so round-1 F02 is resolved. Some smooth bands a few millimetres wide remain between them.
  - *Impact*: In those bands the paper looks slightly like planed wood at macro distance.
  - *Fix*: Fill the smooth bands with more thin lines of uneven tone.
- **F05 [S3]** — `Gold lines on the spines (Macro 1, Macro 4)`
  - *Observed*: The lines now reach the hinges and sit nearly flush, which resolves round-1 F06. They follow the curved spine in a few straight pieces, so each line has visible kinks.
  - *Impact*: Only noticeable at macro distance.
  - *Fix*: Add two or three segments to the curve of the spine and the foil. Only 52 triangles are free under the 2000 cap, so take the rest from the raised bands.
