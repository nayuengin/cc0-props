# Independent Adversarial 3D Review — `andon-floor-lantern`

- **Final Verdict**: **PASS** (Round 1)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=6`

## Round 1 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=6`
- **Blind Identification**: A Japanese andon floor lantern: a square pale-wood frame with paper panels behind a thin lattice, a band of crossed bars at the top, an open top with warm light inside, a bent-wood carrying handle with a wrapped grip, and a low footed plinth. Its use is clear at first sight: a portable, internally lit lamp that stands on the floor of a Japanese-style room. The assignment text already contained the prop id, so this was not a fully blind test; the identification rests only on what the image shows.
- **Summary**: The evidence shows a recognisable, grounded andon lantern with seated and pegged joints, no inverted faces in the normals view, and matching FBX, LOD1 and GLB re-imports; no S0, S1 or S2 defect was found. Six optional S3 items remain, mainly soft wood and washi detail, an under-defined rattan wrap and an overexposed lamp core.

### Structural Review

- **fastening**: PASS - Spline keys, square pegs at the rail joints and pegged handle sockets are all visible as real parts. No load-bearing joint relies on surface contact alone.
- **load_path**: PASS - Lifting load runs from the handle through the pegged sockets, upper rails and stiles to the plinth. Standing load runs from the stiles through the plinth to the four corner feet.
- **stability**: PASS - The centre of mass is centred at z = 0.264 m, with a 0.150 m support margin on a 0.301 m square footprint.
- **material_grain_direction**: PASS - Macros 1 and 3 show the grain following the length of the plinth members, rails, stiles and handle.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Mitred plinth frame with arched cut-outs and corner feet | PASS |
| P02 | Walnut spline keys at the plinth corners | PASS |
| P03 | Base panel inside the plinth | PASS |
| P04 | Four corner stiles with chamfered tops | PASS |
| P05 | Four lower rails | PASS |
| P06 | Four upper rails | PASS |
| P07 | Kumiko grid bars | PASS |
| P08 | Crossed tasuki band | PASS |
| P09 | Four washi panels | PASS |
| P10 | Square walnut pegs | PASS |
| P11 | Bent-wood handle | PASS |
| P12 | Rattan grip wrap | PASS |
| P13 | Brass lamp seat | PASS |
| P14 | Emissive lamp core | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Plinth feet <-> ground | grounding | PASS | metrics.json gives min z = 0.0, and Macro 1 shows the foot edge meeting the studio floor, which is placed 0.2 mm lower. |
| J02 | Plinth member <-> plinth member | mitre with spline keys | PASS | Macro 1 shows a fine mitre seam on the top and the corner edge, crossed by two walnut keys that wrap both faces. The keys stand 0.4 mm proud of the plinth, and no z-fighting is visible. |
| J03 | Corner stile <-> plinth | mortise and tenon | PASS | The vertical members reach down to z = 0.015, while the plinth top is at about z = 0.044 (scaled from the front view). The stiles are therefore seated roughly 29 mm deep. |
| J04 | Lower rail <-> corner stile | pegged tenon | PASS | Macro 1 shows both rails running into the stile without a gap, with a raised square peg on each stile face. |
| J05 | Upper rail <-> corner stile | pegged tenon | PASS | The hero, front and side views show a peg at each visible top corner. The stiles continue 14 mm above the rails. |
| J06 | Bent handle, both ends <-> upper rails | pegged socket | PASS | The handle bottom is at z = 0.540 and the rail top at z = 0.560, so each end is seated 20 mm deep. The right-hand section shows both ends inside the rails, and the left and right views show a peg at each end. |
| J07 | Kumiko grid <-> stiles and rails | housed bar ends | PASS | In Macros 1 and 2, every visible bar end meets the frame without a gap. No z-fighting is visible where bars cross. |
| J08 | Tasuki diagonals <-> grid corners | lapped crossing and corner seating | PASS | Macro 2 shows the visible ends meeting their corners, and one bar reads as passing over the other at each crossing. |
| J09 | Washi panels <-> kumiko and frame | pasted sheet | PASS | The four sheets are closed boxes with real thickness (32 vertices, 48 triangles in total). The section shows them directly behind the bars. |
| J10 | Base panel <-> plinth | housed panel | PASS | Both sections show the panel reaching the plinth on each side, and the underside view shows no opening around it. |
| J11 | Brass lamp seat <-> base panel | seated flange | PASS | Both sections show the flange resting on the panel with no visible gap. |
| J12 | Lamp core <-> brass lamp seat | socket | PASS | The lamp bottom is at z = 0.084 and the brass top at z = 0.090, a 6 mm insertion. No cord is modelled, so there is no loose wire end to trace. |
| J13 | Rattan wrap <-> handle crown | wrapped sleeve | PASS | The wrap rises about 1.7 mm above the bare handle at the crown, and no z-fighting is visible. |

### Findings

- **F01 [S3]** — `Wood in Macro 1 and Macro 3; washi in Macro 2`
  - *Observed*: The wood grain is soft, and some streaks end in blocky steps. The washi shows only faint mottling, with no distinct fibres. A single 1024 px atlas covers the whole prop.
  - *Impact*: Up close, the two main materials look smoother than real hinoki and handmade paper. Both still read correctly and the grain direction is clear, so this does not block acceptance.
  - *Fix*: Raise the atlas to 2048 px, or enlarge the UV islands of the plinth, rails and handle. Add fine grain lines to the wood albedo and normal maps, and a few long fibres to the washi albedo and emission maps.
- **F02 [S3]** — `Rattan grip wrap at the handle crown (hero, front view, clay view)`
  - *Observed*: The wrap reads as a brown sleeve, with only faint striping at one end in the hero. In the clay view it cannot be told apart from the bare handle, and no macro covers it.
  - *Impact*: The grip is recognised by colour alone, so the winding is not convincing up close.
  - *Fix*: Deepen the grooves between strands to about 0.8 mm, vary the strand colour slightly and model a tucked tail at each end. Add a macro of the wrap to the evidence.
- **F03 [S3]** — `Lamp core in Macro 4, and the brass seat below it`
  - *Observed*: The lamp core is clipped to flat white with no visible form shading. The brass seat cannot be made out in any textured view.
  - *Impact*: Seen from above, the core looks like a flat cut-out and the metal part goes unnoticed.
  - *Fix*: Lower the core emission and add a falloff toward its edges and base, so that the tube shape and the brass collar become visible. Add a steeper macro looking down at the seat.
- **F04 [S3]** — `05_cross_section.png, right panel, both handle sockets; a smaller mark at the lamp neck`
  - *Observed*: Dark unfilled patches appear where the handle, rail and peg meet. They are consistent with overlapping closed solids rather than a cut mortise.
  - *Impact*: The seating depth is sound and nothing shows on the outside, but the section does not show a clean tenon in its pocket.
  - *Fix*: Cut a 20 mm deep mortise into each upper rail with about 0.2 mm clearance, plus a matching peg hole, so that the section caps cleanly.
- **F05 [S3]** — `LOD1 in metrics.json and 06_export_reimport_compare.png`
  - *Observed*: LOD1 keeps 3206 of the 4646 triangles, or 69%.
  - *Impact*: The silhouette, openings and supports are preserved, but the performance saving is small.
  - *Fix*: Remove the chamfers on the lattice bars and pegs in LOD1 and aim for about 50% of the full triangle count. Keep the open top and both handle sockets.
- **F06 [S3]** — `Arched cut-outs of the plinth feet in Macro 1`
  - *Observed*: Each curve reads as a short run of straight segments at macro range.
  - *Impact*: The faceting is slight and only noticeable up close, near the floor.
  - *Fix*: Add two or three segments per curve. 354 triangles remain in the budget.
