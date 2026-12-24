# Independent Adversarial 3D Review — `paper-floor-lamp`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=5`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=4`
- **Blind Identification**: Japanese andon-style floor lamp: a square wooden lattice frame around a glowing cylindrical paper shade, on a dark square plinth, with a power cord and plug at the back. Its purpose as an ambient floor light was clear at once.
- **Summary**: Structure, joinery, cord routing and exports all hold up, and the lamp is recognised at once. It is rejected on one S2 defect: the wood, its main material, loses its grain and turns blocky at close range.

### Structural Review

- **fastening**: PASS - Every frame member is housed into its neighbour; nothing is only surface-glued.
- **load_path**: PASS - Shade to carriers to bottom ring to stiles to plinth to pads to floor.
- **stability**: PASS - Stability margin is 136.8 mm with the centre of mass at 557 mm height.
- **material_grain_direction**: PASS - Faint streaks follow the length of each member, but the grain is barely legible (see F01) and the exposed rail ends show no end grain.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Plinth and four pads | PASS |
| P02 | Corner stiles x4 | PASS |
| P03 | Top and bottom ring rails x8 | PASS |
| P04 | Lattice crossbars x32 and uprights x8 | PASS |
| P05 | Washi shade (open tube with real wall) | PASS |
| P06 | Shade carriers x2 and top pins x4 | PASS |
| P07 | Post, flange, socket and bulb | PASS |
| P08 | Flex, grommet, boots, switch and plug | PASS |
| P09 | Wood surface quality at close range | FAIL |
| P10 | FBX, LOD1 and GLB re-imports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Pads <-> Floor | grounding | PASS | Pads sit at z=0.000 and hold the plinth 7 mm clear of the floor. Contact shadow is visible in Macro 1. |
| J02 | Stiles <-> Plinth | mortise | PASS | Each stile runs 12.5 mm below the plinth's top surface. |
| J03 | Face rails <-> Side rails <-> Stiles | cogged lap | PASS | Rails overlap by 14 mm in height at each corner, and the stile passes through both and shows above the top ring. |
| J04 | Crossbars <-> Stiles | mortise | PASS | 4 mm housing at each end. |
| J05 | Uprights <-> Ring rails | mortise | PASS | 6 mm housing at top and bottom. |
| J06 | Shade <-> Carriers and pins | seating | PASS | The shade foot sits on two crossed carriers that are housed 4 mm into the bottom rails. Four pins from the top rails hold the upper edge. |
| J07 | Post <-> Plinth and flange | mortise | PASS | The post enters the plinth by 18 mm and carries a seated brass flange. |
| J08 | Flex <-> Socket, post bore and grommet | cord routing | PASS | The section shows a real bore through post and plinth. The cord leaves through a brass grommet with a strain-relief boot. |
| J09 | Flex <-> Switch and plug | cord termination | PASS | Boots are fitted at both switch entries and at the plug. No cord end is loose. |

### Findings

- **F01 [S2]** — `Cedar frame and dark plinth, 04_closeup_joints.png Macro 1, 2 and 3`
  - *Observed*: At close range the cedar stiles and rails show only soft brown blotches with no legible grain. The plinth sides break into dark patches with hard, stair-stepped edges. Compared with the 16 mm stile in Macro 3, each step is roughly 2 mm.
  - *Impact*: Wood is the main visible material of this lamp. Within about a metre in VR the cedar reads as painted clay and the plinth as pixelated, so the surface detail is not sufficient for close-up inspection.
  - *Fix*: Give the wood a larger share of the 1024 px texture. Shrink the UV islands of the shade's inner wall and of hidden faces such as tenon ends and undersides, and share UV space between repeated lattice bars where the bake allows it. Then add finer grain lines along each member and end-grain rings on the exposed rail ends. Re-bake and confirm that grain is visible in Macro 2 and 3 and that the plinth patches no longer show steps.
- **F02 [S3]** — `Washi shade, 03_clay_wire_sheet.png clay panel`
  - *Observed*: The horizontal rib lines on the shade exist only in the texture. The clay view shows a plain cylinder.
  - *Impact*: The shade loses some of its paper-over-rib character under raking light.
  - *Fix*: Optional: strengthen the rib lines in the normal map, or add shallow ring relief if the budget allows.
- **F03 [S3]** — `Top rim of the shade, 04_closeup_joints.png Macro 2`
  - *Observed*: The rim outline shows short straight segments.
  - *Impact*: Slight faceting is visible when looking down into the lamp.
  - *Fix*: Optional: add radial segments to the shade and recover the triangles from hidden faces. The model already uses 4,966 of 5,000.
- **F04 [S3]** — `Power cord, 04_closeup_joints.png Macro 4`
  - *Observed*: The cord has a hard kink just after the grommet and a milder one before the plug.
  - *Impact*: The braided cord looks slightly stiff at those bends.
  - *Fix*: Optional: add one or two rings at the tight bends.
- **F05 [S3]** — `05_cross_section.png, top_ring_joinery panel`
  - *Observed*: The section fills the shade's opening with a solid disc. The top view and Macro 2 both show an open tube, so this is a capping error in the diagnostic image and not a model fault.
  - *Impact*: The shade's wall thickness cannot be read from this panel.
  - *Fix*: Make the section cap respect inner loops, then re-render this panel.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=5`
- **Blind Identification**: Japanese andon-style floor lamp: a tall square wooden lattice frame around a glowing cylindrical paper shade, standing on a dark square plinth, with a power cord and plug at the back. Its use as a soft room light was clear at once.
- **Summary**: The round 1 S2 defect is fixed: the cedar and the plinth now show clear grain and end grain at close range, with no stepped patches. Structure, cord routing and all three exports hold up, and only five optional S3 items remain.

### Structural Review

- **fastening**: PASS - Every frame member is housed into its neighbour; no load-bearing joint relies on surface contact alone.
- **load_path**: PASS - Shade to carriers to bottom ring to stiles to plinth to pads to floor.
- **stability**: PASS - The metrics give a 136.8 mm margin. Measured to the outer edge of the four pads, which are what touches the floor, it is about 123 mm. With the centre of mass at 557 mm, the lamp tolerates a tilt of about 12 degrees.
- **material_grain_direction**: PASS - Grain lines follow the length of each stile, rail and bar, and the rail ends and plinth side show end grain.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Plinth and four pads | PASS |
| P02 | Corner stiles x4 | PASS |
| P03 | Top and bottom ring rails x8 | PASS |
| P04 | Lattice crossbars x32 and uprights x8 | PASS |
| P05 | Washi shade (open tube) | PASS |
| P06 | Shade carriers x2 and top pins x4 | PASS |
| P07 | Post, flange, socket and bulb | PASS |
| P08 | Flex, grommet, boots, switch and plug | PASS |
| P09 | Wood surface quality at close range (round 1 F01) | PASS |
| P10 | FBX, LOD1 and GLB re-imports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Pads <-> Floor | grounding | PASS | Pads sit at z = 0 and hold the plinth 7 mm clear of the floor. Macro 1 shows their contact shadows. |
| J02 | Stiles <-> Plinth | mortise | PASS | Each stile runs 12.5 mm below the top of the plinth. Macro 3 shows no gap at the foot. |
| J03 | Face rails <-> Side rails <-> Stiles | cogged lap | PASS | The crossing rails overlap by 14 mm in height. The stile passes through both and stands 12 mm above the top ring. |
| J04 | Crossbars <-> Stiles | mortise | PASS | Each end is housed 4 mm into the stile. |
| J05 | Uprights <-> Ring rails | mortise | PASS | Each end is housed 6 mm into the rail. |
| J06 | Shade <-> Carriers and pins | seating | PASS | The shade foot is let 0.5 mm and 2.5 mm into the two carriers, which are housed 4 mm into the bottom rails. Four pins run 5 mm into the top rails and pass through the shade wall. |
| J07 | Post <-> Plinth and flange | mortise | PASS | The post enters the plinth by 18 mm, and the brass flange is seated 0.8 mm into its top. |
| J08 | Flex <-> Socket, post bore and grommet | cord routing | PASS | The section shows the cord running inside the post and plinth. It leaves through a brass grommet with a strain-relief boot. |
| J09 | Flex <-> Switch and plug | cord termination | PASS | Boots cover the cord at both switch entries and at the plug. No cord end is loose. |

### Findings

- **F01 [S3]** — `Plinth top and sides, 04_closeup_joints.png Macro 3`
  - *Observed*: Round 1 F01 is resolved: the cedar shows clear grain and the stepped patches on the plinth are gone. On the plinth, the new grain lines have nearly the same spacing and contrast everywhere.
  - *Impact*: At close range the plinth looks slightly like corduroy, although it still reads as dark wood.
  - *Fix*: Optional: vary the spacing, width and contrast of the grain lines, and add one or two wider figure bands on the plinth top.
- **F02 [S3]** — `Washi shade, 03_clay_wire_sheet.png clay panel`
  - *Observed*: The horizontal ribs of the shade exist only in the texture. The clay view shows a plain cylinder (round 1 F02, unchanged).
  - *Impact*: The shade loses some of its paper-over-rib character under raking light.
  - *Fix*: Optional: strengthen the rib lines in the normal map.
- **F03 [S3]** — `Shade rim, 04_closeup_joints.png Macro 2; switch body and grommet, Macro 4`
  - *Observed*: The outlines show short straight segments at close range (round 1 F03 for the rim, unchanged).
  - *Impact*: Slight faceting is visible when looking down into the shade or closely at the switch. The rim looks round in the hero view.
  - *Fix*: Optional: add radial segments to the shade rim first. The model already uses 4,966 of 5,000 triangles, so recover them from hidden faces.
- **F04 [S3]** — `Power cord, 04_closeup_joints.png Macro 4`
  - *Observed*: The cord bends sharply just after the grommet and again, more mildly, between the switch and the plug (round 1 F04, unchanged).
  - *Impact*: The cloth-covered cord looks slightly stiff at those bends.
  - *Fix*: Optional: add one or two rings at each tight bend.
- **F05 [S3]** — `05_cross_section.png, top_ring_joinery panel`
  - *Observed*: The section still fills the shade opening with a solid disc (round 1 F05, unchanged). The top view and Macro 2 both show an open tube, so this is a capping error in the diagnostic image and not a model fault.
  - *Impact*: The thickness of the shade wall cannot be read from this panel.
  - *Fix*: Make the section cap respect inner loops, then re-render this panel.
