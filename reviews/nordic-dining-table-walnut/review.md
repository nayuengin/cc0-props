# Independent Adversarial 3D Review — `nordic-dining-table-walnut`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=4`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=1`, `S2=1`, `S3=3`
- **Blind Identification**: A rectangular dining table in walnut-like brown wood, mid-century or Scandinavian in style: thin top with rounded corners, apron, and four splayed tapered legs ending in brass-coloured caps. Object and purpose were recognised immediately. Note: the prop id in the assignment already names the object, so the test was not fully blind.
- **Summary**: Rejected for one S1 and one S2, both on the brass cuffs: a black rectangle in the groove under the collar, and a flat yellow finish without the hairline brushing the description promises. Structure, joinery, grounding, visible normals, UVs and the FBX, LOD1 and GLB re-imports showed no blocking defects.

### Structural Review

- **fastening**: PASS - Each leg post is bolted to a steel corner plate, each plate is screwed to both rails, and screwed buttons hold the top.
- **load_path**: PASS - Floor to cuff to leg; the leg shoulder bears on the apron and the post reaches the underside of the top at z=0.712.
- **stability**: PASS - The centre of mass is central, min_z is 0.0 and the stability margin is 0.388 m.
- **material_grain_direction**: PASS - Grain runs along the length of the top, rails and legs, and the short edge of the top shows an end-grain pattern (Macro 4).

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Tabletop | PASS |
| P02 | Long apron rails (2) | PASS |
| P03 | Short apron rails (2) | PASS |
| P04 | Centre rail | PASS |
| P05 | Tabletop buttons and screws (6 sets) | PASS |
| P06 | Legs (4) | PASS |
| P07 | Brass cuffs (4) | FAIL |
| P08 | Steel corner braces (4) | PASS |
| P09 | Leg bolts (8) | PASS |
| P10 | Brace screws (8) | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Brass cuff <-> Floor | grounding | PASS | min_z is 0.0 and Macro 3 shows the flat base of the cuff resting on the floor. |
| J02 | Leg <-> Brass cuff | socket | FAIL | The leg sits 18 mm inside the cuff (z 0.022 to 0.040), but a black patch shows in the cuff's groove at that height. See F01. |
| J03 | Leg shoulder <-> Apron underside | shoulder bearing | PASS | The shoulder meets the apron with only a thin shadow line (Macro 2). |
| J04 | Leg post <-> Corner brace | fastener | PASS | Two hex bolts per corner pass through the plate toward the post (Macro 1). |
| J05 | Corner brace <-> Apron rails | fastener | PASS | One screw per flange, reaching 13 mm into the rail according to the part bounding boxes. |
| J06 | Long rail <-> Short rail | mitre | PASS | Corners are closed in the plan section and show a fine chamfered mitre line in Macro 2. |
| J07 | Centre rail <-> Long rails | tenon | PASS | The centre rail runs 14 mm into each long rail; the plan section shows continuous contact. |
| J08 | Tabletop <-> Apron | bearing and fastener | PASS | Rails and top meet at z=0.712. Six buttons reach 6 mm into the rails and their screws go 8 mm into the top. |
| J09 | Board <-> Board | edge joint | PASS | The V-groove seam is real geometry and runs out through the end edge (Macro 4). |

### Findings

- **F01 [S1]** — `Brass cuff, groove under the collar - 04_closeup_joints.png, Macro 3 (brass_cuff_ground), left of centre`
  - *Observed*: One short segment of the groove is near-black: a sharp-edged rectangle about 4 mm wide that fills the height of the groove, while the rest of the groove is brass. The leg runs inside the cuff at this height (z 0.022 to 0.040). From the bounding boxes, the cuff wall outside the leg is only an estimated 1 to 1.5 mm thick, so a groove cut into it leaves very little brass over the wood.
  - *Impact*: It reads as a slot or a missing piece of metal on the table's main accent part. The likely causes are the wooden leg breaking through the groove floor or a failed bake on a single face. The evidence cannot separate the two, because neither section image cuts through a cuff.
  - *Fix*: Check all four cuffs. Slim the leg inside the cuff or make the groove shallower so that at least 0.5 mm of brass covers the wood all the way round. If the geometry is already clear, repair that face's UV island (size, overlap, margin) and re-bake. Re-shoot Macro 3 and add a cross-section through one cuff.
- **F02 [S2]** — `Brass cuffs, surface finish - 04_closeup_joints.png, Macro 3, and 01_hero_blind.png`
  - *Observed*: The cuff is an almost uniform khaki-yellow with a faint gradient. No hairline streaks, directional highlight or reflections are visible, although the steel brace in Macro 1 clearly reads as metal in the same studio. meta.json describes a hairline finish (Japanese) and brushed brass (English).
  - *Impact*: Up close the cuffs look like matte yellow plastic or paint, and the published description promises a finish the asset does not show.
  - *Fix*: Add fine brushed streaks to the cuffs in both roughness and normal, lower the base roughness so highlights break along them, and give the cuffs enough UV area for the streaks to resolve. Confirm that metallic is 1.0 on the cuffs.
- **F03 [S3]** — `Wood surfaces - 04_closeup_joints.png, Macros 2 and 4`
  - *Observed*: The grain consists of broad, soft-edged bands with no visible pores. The overall colour is a mid taupe-brown, while the Japanese description says deep chocolate.
  - *Impact*: It is clearly wood at normal viewing distance, but from a seated position it looks closer to printed laminate than to open-pored walnut.
  - *Fix*: Add fine dark pore dashes along the grain and deepen the albedo slightly, or adjust the colour wording in the description.
- **F04 [S3]** — `Collider - metrics.json (collider_triangles = 12)`
  - *Observed*: The collider has 12 triangles, which is a single box for a table with four separate legs.
  - *Impact*: One box either fills the space under the table, blocking chairs and knees, or leaves the legs without collision. The evidence does not show which.
  - *Fix*: Use five boxes: one for the top and apron, and one per leg (60 triangles).
- **F05 [S3]** — `Corner brace flange screws - 04_closeup_joints.png, Macro 1`
  - *Observed*: The screw heads are smooth domes with no drive recess, next to correctly shaped hex bolts.
  - *Impact*: They read as rivets. This is only visible from below.
  - *Fix*: Add a simple cross or hex recess to the heads; 1,344 triangles remain before the 8,000 limit.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=4`
- **Blind Identification**: A rectangular dining table in brown, walnut-like wood: thin top with rounded corners, recessed apron and four splayed, tapered legs ending in brass-coloured caps. Object and purpose were clear at once. The prop id and the round 1 findings were in the assignment, so the test was not fully blind.
- **Summary**: PASS: both round 1 blockers are resolved, with no dark patch left in the visible cuff groove and clear brushing on the brass, and no new S0, S1 or S2 defect was found. Four optional items remain: soft wood grain, a sheen step on one outer board, a single-box collider and plain brace screw heads.

### Structural Review

- **fastening**: PASS - Each leg post is bolted to a steel corner plate, each plate is screwed to both rails, and screwed buttons hold the top.
- **load_path**: PASS - Floor to cuff to leg; the leg shoulder bears on the apron and the post reaches the underside of the top at z=0.712.
- **stability**: PASS - The centre of mass is central, min_z is 0.0 and the stability margin is 0.388 m.
- **material_grain_direction**: PASS - Grain runs along the length of the top, rails and legs, and the short edge of the top shows an end-grain pattern (Macro 4).

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Tabletop | PASS |
| P02 | Long apron rails (2) | PASS |
| P03 | Short apron rails (2) | PASS |
| P04 | Centre rail | PASS |
| P05 | Tabletop buttons and screws (6 sets) | PASS |
| P06 | Legs (4) | PASS |
| P07 | Brass cuffs (4) | PASS |
| P08 | Steel corner braces (4) | PASS |
| P09 | Leg bolts (8) | PASS |
| P10 | Brace screws (8) | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Brass cuff <-> Floor | grounding | PASS | min_z is 0.0 and Macro 3 shows the flat base of the cuff resting on the floor. |
| J02 | Leg <-> Brass cuff | socket | PASS | Round 1 F01 is resolved: the groove in Macro 3 is brass along its whole visible length. The leg now sits 36 mm deep in the cuff (z 0.004 to 0.040), and the cuff extends 3.3 mm beyond the leg on both axes in the bounding boxes. No section cuts through a cuff, so the wall thickness rests on those numbers. |
| J03 | Leg shoulder <-> Apron underside | shoulder bearing | PASS | The shoulder meets the apron with only a thin shadow line (Macro 2). The pale strips on either side of the leg read as the rail undersides at a grazing angle, not as gaps. |
| J04 | Leg post <-> Corner brace | fastener | PASS | Two hex bolts per corner pass through the plate toward the post (Macro 1). |
| J05 | Corner brace <-> Apron rails | fastener | PASS | One screw per flange, reaching 13 mm into the 24 mm rail according to the bounding boxes. |
| J06 | Long rail <-> Short rail | mitre | PASS | Corners are closed in the plan section and show a fine chamfered mitre line in Macro 2. |
| J07 | Centre rail <-> Long rails | tenon | PASS | The centre rail runs 14 mm into each long rail; the plan section shows continuous contact. |
| J08 | Tabletop <-> Apron | bearing and fastener | PASS | Rails and top meet at z=0.712. Six buttons reach 6 mm into the rails and their screws go 8 mm into the top. |
| J09 | Board <-> Board | edge joint | PASS | The V-groove seam is real geometry and runs out through the end edge (Macro 4). |

### Findings

- **F01 [S3]** — `Wood surfaces - 04_closeup_joints.png, Macros 2 and 4`
  - *Observed*: The grain is still made of broad, soft-edged bands with no visible pores, and the colour is a mid brown while the Japanese description says deep chocolate.
  - *Impact*: It is clearly wood at normal viewing distance, but from a seated position it looks closer to printed laminate than to open-pored walnut.
  - *Fix*: Add fine dark pore dashes along the grain and deepen the albedo slightly, or adjust the colour wording in the description.
- **F02 [S3]** — `Tabletop, far outer board - 01_hero_blind.png and the FBX and GLB views in 06_export_reimport_compare.png`
  - *Observed*: The far outer board is darker than its neighbour on the left and lighter on the right, with a hard edge along the seam. The Top view shows no colour difference there, and the step is absent in LOD1.
  - *Impact*: It passes for natural board variation, but it depends on the viewing angle and disappears at the LOD switch.
  - *Fix*: The probable cause is smooth shading pulled by the rounded edge. Use face-weighted normals or add a support edge inside the round-over, then compare the hero view with LOD1.
- **F03 [S3]** — `Collider - metrics.json (collider_triangles = 12)`
  - *Observed*: The collider still has 12 triangles, which is a single box for a table with four separate legs.
  - *Impact*: One box either fills the space under the table, blocking chairs and knees, or leaves the legs without collision. The evidence does not show which.
  - *Fix*: Use five boxes: one for the top and apron, and one per leg (60 triangles).
- **F04 [S3]** — `Corner brace flange screws - 04_closeup_joints.png, Macro 1`
  - *Observed*: The screw heads are still smooth domes with no drive recess, next to correctly shaped hex bolts.
  - *Impact*: They read as rivets. This is only visible from below.
  - *Fix*: Add a simple cross or hex recess to the heads; 512 triangles remain before the 8,000 limit.
