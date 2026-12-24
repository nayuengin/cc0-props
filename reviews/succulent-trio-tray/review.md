# Independent Adversarial 3D Review — `succulent-trio-tray`

- **Final Verdict**: **PASS** (Round 3)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=5`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=4`
- **Blind Identification**: Three small potted succulents in a row on a shallow rectangular wooden tray: a sage rosette (echeveria type) in a light grey faceted pot, a white-banded spiky plant (haworthia type) in a charcoal round pot, and a red-edged jade plant in a beige pot. Reads at once as a windowsill or desk plant set.
- **Summary**: Structure, joinery, grounding, normals and all three exports are sound, and the set is instantly recognisable. It is rejected on one S2: the echeveria and jade leaf tips are visibly square-cut polygons at close range, and they are the subject of the prop.

### Structural Review

- **fastening**: PASS - Floor is let into rails and end boards by 4 mm, end boards are housed 5 mm into the rails and pegged.
- **load_path**: PASS - Plants to soil to pot floor to tray floor to grooved rails to ground, with no break in either section.
- **stability**: PASS - Centre of mass is near the tray centre at 35 mm height with a 62.4 mm stability margin.
- **material_grain_direction**: PASS - Grain runs along the length of the rails and the tray floor.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | tray_floor | PASS |
| P02 | tray_rail_front / tray_rail_back | PASS |
| P03 | tray_end_left / tray_end_right | PASS |
| P04 | tray_pegs (4) | PASS |
| P05 | pot_hexagonal | PASS |
| P06 | pot_cylindrical | PASS |
| P07 | pot_fluted | PASS |
| P08 | soil (3 fills) | PASS |
| P09 | pebbles (31 across 3 pots) | PASS |
| P10 | echeveria_leaves / echeveria_crown | FAIL |
| P11 | haworthia_leaves | PASS |
| P12 | jade_trunk / jade_branch_0-2 | PASS |
| P13 | jade_leaves | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | tray rails <-> ground | grounding | PASS | Rails reach z 0.0 mm; continuous contact line in Macro 1. |
| J02 | tray_floor <-> rails | groove | PASS | Floor edge at y 57.5 mm against rail inner face at 53.5 mm gives a 4 mm seat; visible in the tray_grooves section. |
| J03 | tray_floor <-> end boards | groove | PASS | Floor edge at x 156 mm against end board inner face at 152 mm gives a 4 mm seat. |
| J04 | end boards <-> rails | housed joint | PASS | End boards enter the 9 mm rails by 5 mm; no gap at the corner in Macro 1. |
| J05 | pegs <-> rails | fastener | PASS | Pegs stand 0.9 mm proud of the rail face. Inner peg depth is not shown in the evidence. |
| J06 | pots <-> tray_floor | resting contact | PASS | Pot bases at z 11.2 mm, floor top at 12.0 mm: 0.8 mm seat, no visible gap. |
| J07 | soil <-> pot cavities | fill | PASS | Section shows real pot walls and floors with soil filling the cavity. |
| J08 | echeveria_crown <-> soil | planted | PASS | Crown base at z 57.2 mm is below the soil surface; overlap visible in the lengthwise section. |
| J09 | haworthia_leaves <-> soil | planted | PASS | Leaf bases reach z 62.5 mm and enter the soil in Macro 3. |
| J10 | jade_trunk <-> soil | planted | PASS | Trunk base at z 54.8 mm; embedded in both sections. |
| J11 | jade branches <-> trunk | fork | PASS | Branches start 7 to 8 mm below the trunk top, so they are seated. Visible crease noted in F04. |
| J12 | leaves <-> crown / branches | attachment | PASS | No detached leaf found in Macros 2 to 4. |
| J13 | pebbles <-> soil | resting contact | PASS | Pebbles are partly sunk, with contact shading; none float. |

### Findings

- **F01 [S2]** — `echeveria_leaves and jade_leaves; 04_closeup_joints Macro 2 and Macro 4`
  - *Observed*: Outer echeveria leaves end in wide blunt tips made of two or three straight edges with hard corners; there is no rounded spoon outline and no pointed tip. Side-on jade leaves end in square-cut or trapezoid wedges instead of plump rounded ends. The corners stand out against the plain background on most outer leaves.
  - *Impact*: The plants are the subject of this prop. At hand-held distance the leaves read as folded card rather than fleshy succulent leaves, which is visible faceting on the most prominent silhouettes.
  - *Fix*: Reshape the tips by re-spacing the existing rings. Echeveria: narrow the last ring to about 40 percent of maximum width and close it on one apex vertex to form a short point. Jade: use a rounded obovate end closed on one apex vertex. LOD0 is at 4936 of 5000 triangles, so if the total goes over, drop some of the 31 pebbles (20 triangles each).
- **F02 [S3]** — `pot_fluted; 01_hero_blind, Front view, 06_export_reimport_compare`
  - *Observed*: The flutes are so shallow that the pot reads as a plain faceted cone. LOD1 shows stronger vertical banding than LOD0.
  - *Impact*: The fluted shape named in the metadata is hard to see, and the pot shifts slightly between LODs.
  - *Fix*: Deepen the flutes to about 1.5 to 2 mm and keep the same flute edges in LOD1.
- **F03 [S3]** — `soil; Macros 2 to 4`
  - *Observed*: The soil is a smooth, even brown surface with no crumbs or grain.
  - *Impact*: It reads as soil only from context and looks like smooth clay up close.
  - *Fix*: Add a granular normal and albedo pattern, plus slight height variation if triangles allow.
- **F04 [S3]** — `jade_trunk fork; Macro 4`
  - *Observed*: The branch bases meet the trunk as separate tubes, with a dark notch and a hard crease at the fork.
  - *Impact*: The fork looks assembled rather than grown, but it is seated and stable.
  - *Fix*: Sink the branch bases a little deeper and widen their first ring so the fork blends into the trunk.
- **F05 [S3]** — `tray rails and end boards; Macro 1`
  - *Observed*: The wood grain is smeared, with ragged edges between light and dark patches.
  - *Impact*: The tray looks blurry at very close range. It still reads clearly as wood in all other views.
  - *Fix*: Use a finer grain with smoother transitions, or give the tray more texture space.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=5`
- **Blind Identification**: Three small potted succulents standing in a row in a shallow wooden tray: a sage-green rosette in a light grey faceted pot, a white-banded spiky plant in a charcoal round pot, and a small red-edged jade tree in a beige pot. A windowsill or desk decoration, recognised immediately.
- **Summary**: The round 1 leaf-tip defect is fixed, and structure, grounding, normals and export geometry are sound. It is rejected on one S2: the tray wood is still a low-resolution smear with stair-stepped borders that does not hold up at close range (S3 in round 1; F01 explains the change).

### Structural Review

- **fastening**: PASS - Floor is let into rails and end boards by 4 mm, and end boards are housed 5 mm into the rails and pegged.
- **load_path**: PASS - Plants to soil to pot floor to tray floor to rails to ground, with no break in either section.
- **stability**: PASS - Centre of mass is near the tray centre at 35 mm height with a 62.4 mm stability margin.
- **material_grain_direction**: PASS - Grain runs along the length of the rails, end boards and floor. Its resolution is covered in F01.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | tray_floor | FAIL |
| P02 | tray_rail_front / tray_rail_back | FAIL |
| P03 | tray_end_left / tray_end_right | FAIL |
| P04 | tray_pegs (4) | PASS |
| P05 | pot_hexagonal | PASS |
| P06 | pot_cylindrical | PASS |
| P07 | pot_fluted | PASS |
| P08 | soil (3 fills) | PASS |
| P09 | pebbles (29 across 3 pots) | PASS |
| P10 | echeveria_leaves / echeveria_crown | PASS |
| P11 | haworthia_leaves | PASS |
| P12 | jade_trunk / jade_branch_0-2 | PASS |
| P13 | jade_leaves | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | tray rails <-> ground | grounding | PASS | Rails start at z 0.0 mm; continuous contact line in Macro 1. |
| J02 | tray_floor <-> rails | groove | PASS | Floor edge at y 57.5 mm against rail inner face at 53.5 mm gives a 4 mm seat. The small black mark at the left rail in the second section lies in this overlap zone, so I read it as a section-cap artefact, not a void. |
| J03 | tray_floor <-> end boards | groove | PASS | Floor edge at x 156 mm against end board inner face at 152 mm gives a 4 mm seat. |
| J04 | end boards <-> rails | housed joint | PASS | End boards enter the 9 mm rails by 5 mm; no gap at the corner in Macro 1. |
| J05 | pegs <-> rails | fastener | PASS | Pegs stand 0.9 mm proud of the rail face. Inner peg depth is not shown in the evidence. |
| J06 | pots <-> tray_floor | resting contact | PASS | Pot bases at z 11.2 mm, floor top at 12.0 mm: 0.8 mm seat, no visible gap. |
| J07 | soil <-> pot cavities | fill | PASS | Both sections show real pot walls and floors with soil filling the cavity. |
| J08 | echeveria_crown <-> soil | planted | PASS | Crown base at z 57.2 mm; embedded in the soil in the lengthwise section. |
| J09 | haworthia_leaves <-> soil | planted | PASS | Leaf bases reach z 62.5 mm and enter the soil in Macro 3. |
| J10 | jade_trunk <-> soil | planted | PASS | Trunk base at z 54.8 mm; embedded in both sections. |
| J11 | jade branches <-> trunk | fork | PASS | Branches start 7 to 8 mm below the trunk top, so they are seated. The visible crease is covered in F06. |
| J12 | leaves <-> crown / branches | attachment | PASS | No detached leaf found in Macros 2 to 4. |
| J13 | pebbles <-> soil | resting contact | PASS | Pebbles are partly sunk, with contact shading; none float. |

### Findings

- **F01 [S2]** — `Tray rails and end boards; 04_closeup_joints Macro 1, also visible in 01_hero_blind. The tray floor shows the same blur in Macro 2.`
  - *Observed*: The wood has no fine grain. It is a blur of light and dark patches whose borders break into stair-steps roughly 1 to 3 mm wide, essentially unchanged from round 1. The hero already shows it as a wavy, melted-looking band along the front rail. In the UV checker only about four cells cover the 330 mm rail, so one cell is about 80 mm long. On the oak-cutting-board-knife sheet a cell is about 40 mm, on a texture twice the size. If both sheets use the same checker, the tray has roughly a quarter of that texel density.
  - *Impact*: The tray is the largest surface in the prop and the one nearest the viewer, and it does not hold up at close range. Round 1 graded this S3. It is graded S2 here because the gate lists insufficient close-up detail as S2, and the same stair-stepped grain was S2 on the oak knife handle.
  - *Fix*: Bake this prop at 2048 and give the tray boards a larger share of the UV space, for at least 3 times the current texel density. Replace the broad bands with straight cedar grain at an irregular 1 to 3 mm pitch with soft transitions, and keep the grain almost flat in the normal map. Re-shoot Macro 1 and confirm that no stair-steps remain.
- **F02 [S3]** — `Centre of the echeveria rosette; Macro 2`
  - *Observed*: New in this round: a hard-edged black slit, roughly 4 to 5 mm long and 1 mm high, shows between the front bud leaf and the innermost leaves. Round 1 had closed leaf surfaces there.
  - *Impact*: The slimmer leaf tips appear to have opened a gap into the unlit core, at the point the eye goes to first. It is small and was only noticeable at macro range.
  - *Fix*: Widen or overlap the innermost leaves, or raise echeveria_crown, until no black shows from the Macro 2 camera or from above.
- **F03 [S3]** — `echeveria_leaves, lower right outer leaf; Macro 2`
  - *Observed*: The round 1 S2 on leaf tips is resolved: echeveria leaves now close on a single point, and jade leaves end rounded or tapered. One outer echeveria leaf still ends in a near-vertical cut about 5 mm tall, and leaf outlines still show straight segments at macro range.
  - *Impact*: That leaf looks clipped from this angle. The plants read as natural in the hero.
  - *Fix*: Narrow the shoulder ring of that leaf so that it tapers to a clear point like its neighbours.
- **F04 [S3]** — `pot_fluted; 01_hero_blind, 06_export_reimport_compare`
  - *Observed*: Unchanged from round 1: the flutes are so shallow that LOD0 reads as a faceted cone, while LOD1 shows clear vertical ribs and an uneven lower rim edge.
  - *Impact*: The fluted shape named in the metadata is hard to see, and the pot may visibly change when the LOD switches.
  - *Fix*: Deepen the flutes to about 1.5 to 2 mm in LOD0, and keep the same flute and rim edges and normals in LOD1.
- **F05 [S3]** — `soil; Macros 2 to 4`
  - *Observed*: Unchanged from round 1: the soil is a smooth, even brown surface with no crumbs or grain.
  - *Impact*: It looks like smooth clay up close and reads as soil only from context.
  - *Fix*: Add a granular albedo and normal pattern. The 2048 bake in F01 makes room for it.
- **F06 [S3]** — `jade_trunk fork; Macro 4`
  - *Observed*: Little changed from round 1: the branches meet the trunk with a dark notch and a hard crease.
  - *Impact*: The fork looks assembled rather than grown, but it is seated and stable.
  - *Fix*: Sink the branch bases a little deeper and widen their first ring so that the fork blends into the trunk.

## Round 3 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=5`
- **Blind Identification**: Three small potted succulents standing in a row in a shallow wooden tray: a sage-green rosette in a light grey six-sided pot, a white-banded spiky plant in a charcoal round pot, and a small red-edged jade tree in a beige pot. A windowsill or desk decoration, recognised immediately. The request had already given the prop name and the round 2 findings, so this was not a fully blind test.
- **Summary**: The round 2 S2 is resolved: the tray now shows clean, straight cedar grain on its broad faces at macro range, and the black slit in the rosette is gone. Structure, grounding, normals and exports are sound, and the five remaining findings are optional polish.

### Structural Review

- **fastening**: PASS - Floor is let into the rails and end boards by 4 mm, and the end boards are housed 5 mm into the rails and pegged.
- **load_path**: PASS - Plants to soil to pot floor to tray floor to rails to ground, with no break in either section.
- **stability**: PASS - Centre of mass is near the tray centre at 35 mm height, with a 62.4 mm stability margin.
- **material_grain_direction**: PASS - Grain runs along the length of the rails, end boards and floor.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | tray_floor | PASS |
| P02 | tray_rail_front / tray_rail_back | PASS |
| P03 | tray_end_left / tray_end_right | PASS |
| P04 | tray_pegs (4) | PASS |
| P05 | pot_hexagonal | PASS |
| P06 | pot_cylindrical | PASS |
| P07 | pot_fluted | PASS |
| P08 | soil (3 fills) | PASS |
| P09 | pebbles (29 across 3 pots) | PASS |
| P10 | echeveria_leaves / echeveria_crown | PASS |
| P11 | haworthia_leaves | PASS |
| P12 | jade_trunk / jade_branch_0-2 | PASS |
| P13 | jade_leaves | PASS |
| P14 | FBX, LOD1 and GLB re-imports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | tray rails <-> ground | grounding | PASS | Rails start at z 0.0 mm, and Macro 1 shows a continuous contact line. |
| J02 | tray_floor <-> rails | groove | PASS | Floor edge at y 57.5 mm against the rail inner face at 53.5 mm gives a 4 mm seat. The small black mark at the left rail in the second section lies in this overlap, so I read it as a section-cap artefact, not a void. |
| J03 | tray_floor <-> end boards | groove | PASS | Floor edge at x 156 mm against the end board inner face at 152 mm gives a 4 mm seat. |
| J04 | end boards <-> rails | housed joint | PASS | End boards enter the 9 mm rails by 5 mm; no gap at the corner in Macro 1. |
| J05 | pegs <-> rails | fastener | PASS | Pegs stand 0.9 mm proud of the rail face. Their inner depth is not shown in the evidence. |
| J06 | pots <-> tray_floor | resting contact | PASS | Pot bases at z 11.2 mm, floor top at 12.0 mm: 0.8 mm seat, no visible gap. |
| J07 | soil <-> pot cavities | fill | PASS | Both sections show real pot walls and floors, with soil filling the cavity. |
| J08 | echeveria_crown <-> soil | planted | PASS | Crown base at z 57.2 mm; embedded in the soil in the lengthwise section. |
| J09 | haworthia_leaves <-> soil | planted | PASS | Leaf bases reach z 62.5 mm and enter the soil in Macro 3. |
| J10 | jade_trunk <-> soil | planted | PASS | Trunk base at z 54.8 mm; embedded in both sections. |
| J11 | jade branches <-> trunk | fork | PASS | Branches start 7 to 8 mm below the trunk top, so they are seated. The visible crease is covered in F05. |
| J12 | leaves <-> crown / branches | attachment | PASS | No detached leaf found in Macros 2 to 4. |
| J13 | pebbles <-> soil | resting contact | PASS | Pebbles are partly sunk into the soil; none float. |

### Findings

- **F01 [S3]** — `Rail end face, end-board end and peg at the tray corner; 04_closeup_joints Macro 1`
  - *Observed*: The round 2 S2 is resolved: the broad faces of the tray now show straight cedar grain at roughly 2 mm pitch, with no stair-steps. On the narrow rail end face and the rounded end of the end board, the lines still break into a small zigzag instead of showing end grain. The peg is a plain olive disc.
  - *Impact*: Noticeable only at macro range, on faces about 9 mm wide. The tray holds up at close range as a whole.
  - *Fix*: Optional: give these faces an end-grain pattern and more UV space, and give the pegs a warmer tone with end grain.
- **F02 [S3]** — `echeveria_leaves; Macro 2`
  - *Observed*: The black slit seen in the rosette in round 2 is gone. The lower right outer leaf still ends in a near-vertical cut, and leaf outlines still show straight segments.
  - *Impact*: That leaf looks clipped up close. The plant reads as natural in the hero.
  - *Fix*: Optional: narrow the shoulder ring of that leaf so that it tapers to a clear point like its neighbours.
- **F03 [S3]** — `soil; Macros 2 to 4`
  - *Observed*: The soil now has dark flecks instead of plain brown, but they are flat, soft-edged, stretched sideways and evenly spread.
  - *Impact*: It reads as soil in the hero, but looks like a printed pattern at macro range.
  - *Fix*: Optional: mix in finer crumbs of varied size, and add slight relief in the normal map.
- **F04 [S3]** — `pot_fluted and pot_cylindrical; 01_hero_blind, 06_export_reimport_compare`
  - *Observed*: The LOD0 flutes are still so shallow that the beige pot reads as a faceted cone. LOD1 shows darker vertical ribs on that pot, and vertical streaks on the charcoal pot, which is smooth in LOD0.
  - *Impact*: The pots may visibly change when the LOD switches. Their openings, rims and outlines are intact in LOD1.
  - *Fix*: Optional: deepen the LOD0 flutes to about 1.5 to 2 mm, and transfer the LOD0 normals to the LOD1 pots.
- **F05 [S3]** — `jade_trunk fork; Macro 4`
  - *Observed*: Little changed from round 2: the branches still meet the trunk with a hard crease.
  - *Impact*: The fork looks assembled rather than grown up close, but it is seated and stable.
  - *Fix*: Optional: sink the branch bases a little deeper and widen their first ring so that the fork blends into the trunk.
