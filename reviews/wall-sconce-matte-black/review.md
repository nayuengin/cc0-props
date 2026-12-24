# Independent Adversarial 3D Review — `wall-sconce-matte-black`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=5`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=3`
- **Blind Identification**: A wall-mounted sconce: a black swan-neck arm on a round screwed backplate, holding a ribbed milk-glass globe under a cup with a knurled brass ring. Its purpose, wall lighting, was clear before reading any metadata.
- **Summary**: REJECT on one S2: the hub collar, backplate rim and thumbscrews show visible polygon edges on the fixture's main silhouettes. Structure, mounting, normals and exports all passed, so moving triangles from the globe's hidden inner wall to these parts should resolve it.

### Structural Review

- **fastening**: PASS - The globe is clamped by three thumbscrews, both arm ends are socketed, and the plate has two slotted screws.
- **load_path**: PASS - The globe hangs from the thumbscrews and cup. The ferrule, arm, hub and backplate carry the load to the wall without a break.
- **stability**: PASS - The prop is wall-mounted, so the negative freestanding margin in metrics.json (-0.015 m) does not apply.
- **material_grain_direction**: N/A - No wood parts.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Backplate | FAIL |
| P02 | Backplate boss | PASS |
| P03 | Mounting screws (2) | PASS |
| P04 | Hub collar | FAIL |
| P05 | Gooseneck arm | PASS |
| P06 | Gallery ferrule and cup | PASS |
| P07 | Knurled brass ring | PASS |
| P08 | Ribbed milk-glass globe | PASS |
| P09 | Lampholder and bulb | PASS |
| P10 | Thumbscrews (3) | FAIL |
| P11 | Diagnostics: UV0 checker without severe stretch, no red faces in the normals view | PASS |
| P12 | Exports: FBX 4990, LOD1 4008, GLB 4990 triangles, size within 0.5 mm and all parts kept in LOD1 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Backplate <-> Wall | wall mount | PASS | The back is flat and nothing sticks out behind it. |
| J02 | Mounting screws <-> Backplate | fastener | PASS | The heads stand 1.8 mm proud and the screws go 4.2 mm into the plate. They do not reach the wall side; see F04. |
| J03 | Hub collar <-> Boss <-> Backplate | seated flange | PASS | The hub sits 2 mm into the boss and the boss sits 3.2 mm into the plate. |
| J04 | Arm <-> Hub collar | socket | PASS | The arm goes about 15 mm into the collar. |
| J05 | Arm <-> Gallery ferrule | socket | PASS | The section shows the arm end inside the ferrule. The exact depth cannot be read from the metrics. |
| J06 | Ferrule <-> Gallery cup | seated collar | PASS | The two overlap by 3.2 mm in height. |
| J07 | Thumbscrews <-> Cup wall and globe neck | clamp | PASS | The section shows the front screw passing through the cup wall to the glass neck. |
| J08 | Globe neck <-> Gallery cup | insertion | PASS | The neck rises 19 mm inside the cup, with real glass thickness in both sections. |
| J09 | Knurled ring <-> Gallery cup | collar fit | PASS | The ring wraps the cup with no visible gap or overlap flicker. |
| J10 | Bulb <-> Lampholder <-> Cup | socket | PASS | The lampholder is seated in the cup and the bulb sits 6 mm into it. |

### Findings

- **F01 [S2]** — `Hub collar, backplate rim and thumbscrews (04 Macro 2, 3 and 4; thumbscrews also in 01_hero_blind)`
  - *Observed*: Parts that should be round show corners and straight edges. The hub collar reads as a polygon from the front and side; its 161 vertices fit 23 segments on a 49 mm part. The backplate rim breaks into straight runs along its lower edge. The thumbscrew heads are 8-sided with hard facets and look like cut gems.
  - *Impact*: These turned parts define the outline of a minimalist fixture, and users can walk right up to a wall light in VRChat. This is visible faceting on prominent silhouettes.
  - *Fix*: Raise the hub collar to about 36 segments, the backplate by about half, and the thumbscrew heads to at least 12 sides with a smooth-shaded barrel. That needs roughly 550 triangles and only 10 are free. Take them from the globe's inner wall, which the opaque material hides (the globe uses 1956 triangles), and keep the globe a closed solid with real thickness.
- **F02 [S3]** — `Knurled brass ring (04 Macro 2)`
  - *Observed*: The teeth are clear at the front but fade into flat, pale panels at both sides, with a stepped lower edge. The brass shows little tonal variation.
  - *Impact*: The only accent on the fixture looks painted at close range. It still reads as brass in the hero view.
  - *Fix*: Darken the grooves all the way round, strengthen the hairline and roughness variation, and slightly round the tooth tips.
- **F03 [S3]** — `Globe surface (01_hero_blind; 04 Macro 1)`
  - *Observed*: The tan veins and blotches are fairly strong and can look like marble or staining.
  - *Impact*: This weakens the frosted-glass look but does not affect recognition.
  - *Fix*: Lower the vein contrast by about a third and avoid large blotches on the front of the globe.
- **F04 [S3]** — `Back of the backplate and mounting screws (02 Back view; metrics.json)`
  - *Observed*: The back is a plain closed disc, and the screws stop 5 mm short of the wall side.
  - *Impact*: Hidden once mounted. It shows only if the prop is seen from behind.
  - *Fix*: Run the screw shanks through the plate, or add two keyhole slots to the back.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=5`
- **Blind Identification**: A wall-mounted sconce: a matte black gooseneck arm on a round screwed backplate, holding a ribbed milk-glass globe under a black cup with a toothed brass ring and thumbscrews. Its purpose, wall lighting, was clear before reading any metadata.
- **Summary**: PASS: the round 1 S2 is resolved, because the hub collar, backplate rim and thumbscrew heads now read as round, and no S0, S1 or S2 defect was found in the rest of the model. Structure, normals and all three exports check out, and the five S3 notes are optional polish.

### Structural Review

- **fastening**: PASS - The globe is clamped by three thumbscrews, both arm ends are socketed, and the plate has two slotted screws.
- **load_path**: PASS - The globe hangs from the thumbscrews and cup. The ferrule, arm, hub and backplate carry the load to the wall without a break.
- **stability**: PASS - The prop is wall-mounted, so the negative freestanding margin in metrics.json (-0.015 m) does not apply.
- **material_grain_direction**: N/A - No wood parts.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Backplate | PASS |
| P02 | Backplate boss | PASS |
| P03 | Mounting screws (2) | PASS |
| P04 | Hub collar | PASS |
| P05 | Gooseneck arm | PASS |
| P06 | Gallery ferrule and cup | PASS |
| P07 | Knurled brass ring (two halves) | PASS |
| P08 | Ribbed milk-glass globe | PASS |
| P09 | Lampholder and bulb | PASS |
| P10 | Thumbscrews (3) | PASS |
| P11 | Diagnostics: UV0 checker without severe stretch, no red faces in the normals view, 0 non-manifold and 0 boundary edges | PASS |
| P12 | Exports: FBX 4982, LOD1 3912, GLB 4982 triangles (budget 5000), size within 0.2 mm and all parts kept in LOD1 | PASS |
| P13 | Round 1 S2 re-check: vertex counts fit 36 segments on the hub collar (was 23) and 66 on the backplate; thumbscrew heads are round with smooth-shaded barrels (were 8-sided) | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Backplate <-> Wall | wall mount | PASS | The back is flat and nothing sticks out behind it. |
| J02 | Mounting screws <-> Backplate | fastener | PASS | The heads stand 1.8 mm proud with real slots, and the screws go 4.2 mm into the plate. They do not reach the wall side; see F04. |
| J03 | Hub collar <-> Boss <-> Backplate | seated flange | PASS | The hub sits 2 mm into the boss and the boss sits 3.2 mm into the plate. The dark line in the section matches this overlap and is not a gap. |
| J04 | Arm <-> Hub collar | socket | PASS | The arm goes about 15 mm into the collar. |
| J05 | Arm <-> Gallery ferrule | socket | PASS | The section shows the arm end inside the ferrule. The exact depth cannot be read from the metrics. |
| J06 | Ferrule <-> Gallery cup | seated collar | PASS | The two overlap by 6.5 mm in height, and Macro 2 shows no gap where they meet. |
| J07 | Thumbscrews <-> Cup wall and globe neck | clamp | PASS | The screws run about 7 mm inward from the outside of the cup, and the section shows the front one reaching the glass neck. |
| J08 | Globe neck <-> Gallery cup | insertion | PASS | The neck rises 19 mm inside the cup, and both sections show real glass thickness. |
| J09 | Knurled ring <-> Gallery cup | collar fit | PASS | The ring wraps the cup with no visible gap, seam or overlap flicker. |
| J10 | Bulb <-> Lampholder <-> Cup | socket | PASS | The lampholder is seated in the cup and the bulb sits 6 mm into it. |

### Findings

- **F01 [S3]** — `Lower arm bend and mounting-screw heads (04 Macro 3); bottom rim of the gallery cup (04 Macro 2)`
  - *Observed*: In the macros, the outer edge of the arm bend and the ends of the cup rim still show short, slight straight runs, and the 11 mm screw heads show small facets. These parts look unchanged from round 1.
  - *Impact*: Shows only at very close range. The outlines read as smooth in the hero, multi-view and export images.
  - *Fix*: Optional: add rings to the lower arm bend first, then segments to the cup rim. Only 18 triangles are free, so the rest would have to come from the globe (1744 triangles).
- **F02 [S3]** — `Knurled brass ring (04 Macro 2)`
  - *Observed*: Unchanged from round 1 (F02). The teeth are clear at the front but merge into flat, pale panels at both sides, with a stepped lower edge.
  - *Impact*: The only accent on the fixture looks slightly painted at close range. It still reads as brass in the hero view.
  - *Fix*: Optional: darken the grooves all the way round and strengthen the hairline and roughness variation.
- **F03 [S3]** — `Globe surface (01_hero_blind; 04 Macro 1)`
  - *Observed*: Unchanged from round 1 (F03). The tan veins are fairly strong, and a large round blotch sits on the front of the globe.
  - *Impact*: The surface can look like marble or staining instead of frosted glass, but recognition is not affected.
  - *Fix*: Optional: lower the vein contrast by about a third and shift the pattern so that no large blotch sits on the front.
- **F04 [S3]** — `Back of the backplate and mounting screws (02 Back view; metrics.json)`
  - *Observed*: Unchanged from round 1 (F04). The back is a plain closed disc, and the screws stop 5 mm short of the wall side.
  - *Impact*: Hidden once mounted. It shows only if the prop is seen from behind.
  - *Fix*: Optional: run the screw shanks through the plate, or add two keyhole slots to the back.
- **F05 [S3]** — `Globe inner wall (05_cross_section, both sections)`
  - *Observed*: The inner wall is now a coarse polygon, so the glass thickness varies from roughly 3 mm to 10 mm in the section images.
  - *Impact*: Not visible, because the globe material is opaque. It would show only if someone swapped in a transparent glass material.
  - *Fix*: No change needed for the opaque version. For a transparent variant, rebuild the inner wall so that it follows the outer shape at an even thickness.
