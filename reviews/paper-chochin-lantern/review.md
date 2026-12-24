# Independent Adversarial 3D Review — `paper-chochin-lantern`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=5`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=6`
- **Blind Identification**: A Japanese paper lantern (chochin) with red ends, a cream middle and black collars, hung by a wire bail from a peg on a small wooden post stand. Its use as decorative Japanese-style lighting is clear at once. The task brief had already named the prop, so the test was not fully blind.
- **Summary**: The stand, joinery, bail and all three exports hold up, and no S0 or S1 defect was found. The prop is rejected because the ribs vanish in the shading and the washi reads as satin plastic with a flat glowing band.

### Structural Review

- **fastening**: PASS - The arm is housed in the post and its tenon passes right through. The brace, peg, post and cap are all seated. The tenon pin is loose (F05, S3).
- **load_path**: PASS - The lantern's weight runs from the bail to the peg, arm and brace, then down the post into the base board and runners. The paper body clears the post by 9 mm.
- **stability**: PASS - The centre of mass is 115 mm inside the support edge, and the lowest point is at z = 0.
- **material_grain_direction**: FAIL - The post, arm and base board have grain along their length, but the brace grain runs across it (F04, S3).

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | base_runner_l / base_runner_r | PASS |
| P02 | base_board | PASS |
| P03 | post_shoe | PASS |
| P04 | post / post_cap | PASS |
| P05 | arm / arm_through_tenon | PASS |
| P06 | arm_brace | PASS |
| P07 | tenon_pin | PASS |
| P08 | hanging_peg | PASS |
| P09 | washi_body | FAIL |
| P10 | collar_top | PASS |
| P11 | collar_bottom_cup | PASS |
| P12 | candle / candle_wick / candle_flame | PASS |
| P13 | bail_wire | PASS |
| P14 | bail_rosette_l / bail_rosette_r | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | base_runner_l, base_runner_r <-> floor | grounding | PASS | Both runners sit at z = 0. |
| J02 | base_board <-> base_runner_l, base_runner_r | housed joint | PASS | The board and runners overlap by 2.5 mm, with no gap. |
| J03 | post <-> base_board | mortise | PASS | The post goes 18 mm into the 22.5 mm board, and the section view agrees. |
| J04 | post_shoe <-> base_board | seated collar | PASS | Seated 3 mm deep, but it overhangs the rear edge of the board by 4 mm (F06). |
| J05 | arm, arm_through_tenon <-> post | through mortise and tenon | PASS | The arm is housed 8 mm into the post, and the tenon comes out 13 mm behind it. |
| J06 | tenon_pin <-> arm_through_tenon, post | fastener | PASS | The pin passes through the tenon but stands 4.8 mm off the post, so it does not hold the joint tight (F05). |
| J07 | arm_brace <-> arm, post | mortise | PASS | Both ends are embedded about 12 mm. |
| J08 | hanging_peg <-> arm | socket | PASS | The peg goes 14 mm into the end of the arm. |
| J09 | bail_wire <-> hanging_peg | hook contact | PASS | The wire rests on the peg shaft, and the peg head stops it slipping off. |
| J10 | bail_wire <-> collar_top | socket with rosette | PASS | Both wire ends go 10 mm into the collar through brass rosettes. |
| J11 | washi_body <-> collar_top, collar_bottom_cup | seated edge | PASS | The paper overlaps each collar by 4 mm, with no gap. |
| J12 | candle <-> collar_bottom_cup | seated | PASS | The section view shows the candle standing in the cup. The wick and flame overlap their neighbours, with no gap. |
| J13 | post_cap <-> post | seated cap | PASS | The cap overlaps the top of the post by 6 mm. |

### Findings

- **F01 [S2]** — `washi_body: 04_closeup_joints Macro 3 (top_collar_ribs), 03_clay_wire_sheet clay panel, 01_hero_blind`
  - *Observed*: The bamboo ribs show only as small scallops on the outline. There are no horizontal rib lines across the face of the lantern. The clay panel shows a smooth barrel, and Macro 3, which is framed to show the ribs, shows none.
  - *Impact*: The ribbed paper skin is what defines a chochin, and the description promises it. From the front, the lantern reads as a smooth barrel.
  - *Fix*: Make the ribs visible in the shading. The likely cause is too few rings per rib: with only a crest ring and a valley ring, the averaged normals at both point straight outward and cancel the relief. Use at least four rings per rib, mark the rib crests sharp, or bake the ribs into the normal map. The prop is at 4,978 of 5,000 triangles, so pay for extra rings by simplifying the inner paper shell, which is seen only through the top collar. Confirm that rib lines appear in the clay panel and in Macro 3.
- **F02 [S2]** — `washi_body material and emission: 04_closeup_joints Macro 3, 01_hero_blind, 02_multiview_sheet side views`
  - *Observed*: The red paper is a smooth satin surface with one soft highlight, like vinyl, and shows no paper fibre. The cream band is a single even tone, with no shading around the curve and no brighter area near the candle.
  - *Impact*: The paper does not read as washi. The largest area of the prop looks like a flat, unlit colour at close range.
  - *Fix*: Raise the paper's roughness to about 0.85-0.95 and add fine fibre mottling to the albedo and roughness maps. Lower the overall emission and vary it: brightest around the flame (z about 0.20-0.24 m), fading towards both collars, and slightly darker along each rib.
- **F03 [S3]** — `collar_top and collar_bottom_cup: 04_closeup_joints Macro 3`
  - *Observed*: Wide, wavy wood grain shows in relief through the black finish.
  - *Impact*: The collars read as rough stained wood, not as the glossy black lacquer in the description.
  - *Fix*: Remove the grain relief from both collars and use a smooth coat with roughness of about 0.15-0.25, or change the description.
- **F04 [S3]** — `arm_brace: 04_closeup_joints Macro 2 and Macro 4`
  - *Observed*: On the side face the grain runs close to vertical, well off the diagonal line of the brace. On the lower face the bands cross its width.
  - *Impact*: A brace cut across the grain would split under load. The arm and post beside it have correct grain, so the error shows up close.
  - *Fix*: Rotate the wood mapping on the brace so that the grain follows its long axis.
- **F05 [S3]** — `tenon_pin: metrics.json, 02_multiview_sheet Right view`
  - *Observed*: The pin spans y 0.1308-0.1362 m, while the rear face of the post is at y 0.126 m. That leaves 4.8 mm between them.
  - *Impact*: The pin passes through the tenon but does not pull the arm tight against the post, so it does not do its job.
  - *Fix*: Move the pin forward until it bears on the rear face of the post.
- **F06 [S3]** — `post_shoe: metrics.json, 02_multiview_sheet Right view`
  - *Observed*: The shoe reaches y 0.135 m, but the base board ends at y 0.131 m.
  - *Impact*: The rear 4 mm of the shoe hangs over the edge of the board with nothing under it.
  - *Fix*: Shorten the shoe at the rear or extend the board so that the shoe sits fully on it.
- **F07 [S3]** — `hanging_peg, bail_wire, collar_top: 04_closeup_joints Macro 2 and Macro 3`
  - *Observed*: The peg head is a clear polygon with about 12 sides. The wire bends over the peg in straight segments with hard edges, and the outline of the top collar shows corners.
  - *Impact*: The round hardware looks low-poly at macro distance. It is not noticeable in the hero view.
  - *Fix*: If triangles remain after F01, give the peg head about 20 sides and add segments to the wire where it bends over the peg.
- **F08 [S3]** — `LOD1: 06_export_reimport_compare, metrics.json`
  - *Observed*: LOD1 keeps 3,858 of 4,978 triangles (77.5%). Its shape, openings and supports are intact.
  - *Impact*: The distance model saves little rendering cost.
  - *Fix*: Aim for about half of the LOD0 count, starting with the inner paper shell.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=5`
- **Blind Identification**: A ribbed Japanese paper lantern (chochin) with red ends, a cream middle and black collars, hung by a brass wire from a peg on a wooden stand. Its use as Japanese-style festival or room lighting is clear at once. The task brief had already named the prop, so the test was not fully blind.
- **Summary**: PASS: both round-1 S2 findings are resolved, because the ribs now show in the hero, clay and macro views and the paper reads as matte, fibrous washi that is brighter near the candle. No S0, S1 or S2 defect was found in the joints, normals or exports, and the five remaining points are optional S3 polish.

### Structural Review

- **fastening**: PASS - Every joint in the stand is housed, socketed or pinned, and the tenon pin now holds the arm against the post.
- **load_path**: PASS - The lantern's weight runs from the wire to the peg, arm and brace, then down the post into the base board and runners. The paper body clears the post by 9 mm.
- **stability**: PASS - The centre of mass is 115 mm inside the support edge, and the lowest point is at z = 0.
- **material_grain_direction**: PASS - Grain follows the long axis of the post, arm and brace. The cross-grain brace from round 1 is fixed.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | base_runner_l / base_runner_r | PASS |
| P02 | base_board | PASS |
| P03 | post_shoe | PASS |
| P04 | post / post_cap | PASS |
| P05 | arm / arm_through_tenon | PASS |
| P06 | arm_brace | PASS |
| P07 | tenon_pin | PASS |
| P08 | hanging_peg | PASS |
| P09 | washi_body | PASS |
| P10 | collar_top | PASS |
| P11 | collar_bottom_cup | PASS |
| P12 | candle / candle_wick / candle_flame | PASS |
| P13 | bail_wire | PASS |
| P14 | bail_rosette_l / bail_rosette_r | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | base_runner_l, base_runner_r <-> floor | grounding | PASS | Both runners sit at z = 0. |
| J02 | base_board <-> base_runner_l, base_runner_r | housed joint | PASS | The board and runners overlap by 2.5 mm, with no gap. |
| J03 | post <-> base_board | mortise | PASS | The post goes 18 mm into the 22.5 mm board, and the section view agrees. |
| J04 | post_shoe <-> base_board | seated collar | PASS | Seated 3 mm deep. The shoe now sits fully on the board (rear edge y 0.135 m against 0.138 m), so the round-1 overhang is gone. |
| J05 | arm, arm_through_tenon <-> post | through mortise and tenon | PASS | The arm is housed 8 mm into the post, and the tenon comes out 13 mm behind it. |
| J06 | tenon_pin <-> arm_through_tenon, post | fastener | PASS | The pin now bears on the rear face of the post (pin front y 0.1259 m, post rear y 0.126 m), so the round-1 gap of 4.8 mm is closed. |
| J07 | arm_brace <-> arm, post | mortise | PASS | Both ends are embedded about 12 mm. |
| J08 | hanging_peg <-> arm | socket | PASS | The peg goes 14 mm into the end of the arm. |
| J09 | bail_wire <-> hanging_peg | hook contact | PASS | The wire rests on the peg shaft, and the peg head stops it slipping off. |
| J10 | bail_wire <-> collar_top | socket with rosette | PASS | Both wire ends go 10 mm into the collar through brass rosettes. |
| J11 | washi_body <-> collar_top, collar_bottom_cup | seated edge | PASS | The paper overlaps each collar by 4 mm, with no gap. |
| J12 | candle <-> collar_bottom_cup | seated | PASS | The section view shows the candle standing in the cup. The wick and flame overlap their neighbours, with no gap. |
| J13 | post_cap <-> post | seated cap | PASS | The cap overlaps the top of the post by 6 mm. |

### Findings

- **F01 [S3]** — `washi_body, red bands: 04_closeup_joints Macro 3, 01_hero_blind`
  - *Observed*: The pale fibres in the red paper are roughly 2 mm wide at macro scale and branch like marble veins. In the hero view they read as pale flecks, close to worn paint.
  - *Impact*: The surface does read as matte paper, but real washi fibres are finer and longer.
  - *Fix*: Make the fibres about half as wide, longer and mostly unbranched, and lower their contrast against the red.
- **F02 [S3]** — `bail_wire and collar_top: 04_closeup_joints Macro 2 and Macro 3`
  - *Observed*: The wire bends in visible straight segments on both sides of the peg, and the outline of the top collar shows corners.
  - *Impact*: These round parts look slightly low-poly at macro distance. The hero view is not affected.
  - *Fix*: If triangles can be freed elsewhere, add a few segments to the bends in the wire and a few sides to the collar. The prop is at 4,974 of 5,000 triangles.
- **F03 [S3]** — `base_board: 04_closeup_joints Macro 1`
  - *Observed*: The grain is a set of evenly spaced raised ridges. They carry over the bevel and make the side edge look corrugated.
  - *Impact*: Up close the board looks more like a rippled panel than planed cedar.
  - *Fix*: Lower the normal strength on the board, and vary the spacing and width of the grain lines.
- **F04 [S3]** — `washi_body UV0: 03_clay_wire_sheet UV checker panel`
  - *Observed*: The checker is not badly stretched, but its squares break into horizontal slivers along jagged borders that follow the ribs.
  - *Impact*: The baked texture shows no visible seams. A user who wants to add lettering or a crest to the lantern would have to paint across broken UV islands.
  - *Fix*: Unwrap the outer paper surface as one cylindrical strip with a single vertical seam on the post side.
- **F05 [S3]** — `LOD1: 06_export_reimport_compare, metrics.json`
  - *Observed*: LOD1 keeps 3,856 of 4,974 triangles (77.5%). Its shape, top opening and supports are intact.
  - *Impact*: The distance model saves little rendering cost.
  - *Fix*: Aim for about half of the LOD0 count, starting with the inner paper surface and the candle.
