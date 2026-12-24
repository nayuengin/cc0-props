# Independent Adversarial 3D Review — `claw-hammer-hickory`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=3`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=3`
- **Blind Identification**: A claw hammer lying on its side: wooden handle, dark forged head, bright octagonal poll and two split, curved claws. Its purpose (driving and pulling nails) is clear at first sight.
- **Summary**: Recognition, joinery, grounding and exports all hold up, including a real through-eye with two wedges. Rejected for one S2: the saw-tooth bake edge between the neck and the poll, which is plainly visible in the close-up.

### Structural Review

- **fastening**: PASS - Through-eye tenon locked by a wooden and a steel wedge, all modelled as geometry.
- **load_path**: PASS - Striking load runs from the poll through the neck and cheeks into the tenon and handle without a break.
- **stability**: PASS - Rests on poll, claws and butt; stability margin is 0.040 m.
- **material_grain_direction**: PASS - Grain runs along the length of the handle.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | forged_head: cheeks, neck and poll | FAIL |
| P02 | forged_head: split claws | PASS |
| P03 | hickory_handle | PASS |
| P04 | wooden_wedge | PASS |
| P05 | steel_wedge | PASS |
| P06 | LOD1, FBX and GLB re-imports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | forged_head <-> hickory_handle | through-eye tenon | PASS | The eye is a real through-hole: the head mesh has 387 vertices and 774 triangles, which means one hole. The tenon end shows in the eye in Macro 1, and the X=-0.148 section shows it seated between the cheeks. |
| J02 | hickory_handle <-> wooden_wedge | wedge | PASS | The wedge is real geometry, 14 mm deep and 0.2 mm proud of the tenon end. |
| J03 | hickory_handle <-> steel_wedge | fastener | PASS | The wedge is 14 mm deep, crosses the wooden wedge diagonally and stands 0.6 mm proud. |
| J04 | forged_head <-> ground | grounding | PASS | Head minimum z is 0.0. The poll and claws share the same 35 mm width, so both reach the ground. |
| J05 | hickory_handle butt <-> ground | grounding | PASS | Handle minimum z is 0.0, with a contact shadow under the butt in Macro 4. |

### Findings

- **F01 [S2]** — `Boundary between the dark forged neck and the bright poll (04 Macro 1, right side)`
  - *Observed*: On the upper facet the boundary is a white saw-tooth edge, with teeth of roughly 1 mm judged from the image scale. The lower facet and the claw boundary in Macro 3 are clean. The whole prop is baked at 512 px.
  - *Impact*: This is a hand-held prop and the head is where users look. The stepped edge reads as a texture error instead of a ground steel edge, so it fails close-up inspection.
  - *Fix*: Place the bright/dark material boundary on a UV seam, or rotate that island so the ring edge runs parallel to the texel grid, then re-bake with enough margin. If it still steps, give the head more UV area or bake at 1024 px. Re-shoot Macro 1 to confirm a clean edge all the way round.
- **F02 [S3]** — `Handle surface and butt (01, 04 Macro 1 and Macro 4)`
  - *Observed*: The growth bands are several millimetres wide with ragged, comb-like edges. On the butt they wrap round the end like stacked laminate.
  - *Impact*: It still reads as wood, but more like coarse softwood or laminate than hickory.
  - *Fix*: Optional: narrow the ring spacing, lower the contrast and show finer end grain on the butt and tenon.
- **F03 [S3]** — `Strike face and claws (04 Macro 2 and Macro 3)`
  - *Observed*: The strike face is completely flat with no crown. The V notch has plain vertical walls without a nail-gripping bevel, and the claw tips are cut square.
  - *Impact*: The function is still clear, but the working surfaces look simplified up close.
  - *Fix*: Optional: add a slight crown to the strike face, a small bevel along the inner edges of the notch and a sharpened bevel at the claw tips.
- **F04 [S3]** — `Neck and cheek-to-claw outline (04 Macro 1, 03 wireframe)`
  - *Observed*: The neck and cheek curves show short straight segments, while the handle uses 1076 of the 1938 triangles in closely spaced rings.
  - *Impact*: Triangles are spent on a nearly straight shape while the more visible head stays slightly angular.
  - *Fix*: Optional: remove some handle rings and use those triangles to smooth the neck and claw-root curves, staying within the 2000 limit.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=3`
- **Blind Identification**: A claw hammer lying on its side: light wooden handle, dark forged head, bright octagonal striking poll and two split claws curving back. Its use, driving and pulling nails, is clear at first sight.
- **Summary**: The saw-tooth edge between neck and poll that caused the round 1 rejection is gone: the boundary is clean in Macro 1, now baked at 1024 px. Joinery, grounding, normals and all three exports hold up with no regression, and only three optional S3 notes remain.

### Structural Review

- **fastening**: PASS - Through-eye tenon locked by a wooden and a steel wedge, all modelled as geometry.
- **load_path**: PASS - Striking load runs from the poll through the neck and cheeks into the tenon and handle without a break.
- **stability**: PASS - Rests on poll, claws and butt; stability margin is 0.040 m.
- **material_grain_direction**: PASS - Grain runs along the length of the handle.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | forged_head: cheeks, neck and poll | PASS |
| P02 | forged_head: split claws | PASS |
| P03 | hickory_handle | PASS |
| P04 | wooden_wedge | PASS |
| P05 | steel_wedge | PASS |
| P06 | FBX, LOD1 and GLB re-imports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | forged_head <-> hickory_handle | through-eye tenon | PASS | The tenon fills the eye in Macro 1 and shows as a separate oval between the cheeks in the X=-0.148 section. The head mesh (387 vertices, 774 triangles) has the count of a closed solid with one through-hole. |
| J02 | hickory_handle <-> wooden_wedge | wedge | PASS | The wedge is 14 mm long and ends 0.2 mm proud of the tenon. The Y=-0.014 section draws it as a dark line of the wedge's size instead of a filled cap, but Macro 1 shows the slot closed at the surface. |
| J03 | hickory_handle <-> steel_wedge | fastener | PASS | The wedge is 14 mm long, set diagonally across the wooden wedge, and stands 0.6 mm proud of the tenon. |
| J04 | forged_head <-> ground | grounding | PASS | Head minimum z is 0.0. Poll and claws reach the same level in the Right view. |
| J05 | hickory_handle butt <-> ground | grounding | PASS | Handle minimum z is 0.0, with a contact shadow under the butt in Macro 4. |

### Findings

- **F01 [S3]** — `Handle surface and butt (01, 04 Macro 1 and Macro 4)`
  - *Observed*: Unchanged from round 1: the growth bands are several millimetres wide with ragged edges, and on the butt they look like stacked layers.
  - *Impact*: It reads clearly as wood, but closer to coarse softwood than to hickory.
  - *Fix*: Optional: narrow the ring spacing, lower the contrast and add finer end grain on the butt and tenon.
- **F02 [S3]** — `Strike face and claws (04 Macro 2 and Macro 3)`
  - *Observed*: Unchanged from round 1: the strike face is completely flat, the V notch has plain walls without a nail-gripping bevel, and the claw tips are cut square.
  - *Impact*: The function is clear, but the working surfaces look simplified up close.
  - *Fix*: Optional: add a slight crown to the strike face, a small bevel along the inner edges of the notch and a sharpened bevel at the claw tips.
- **F03 [S3]** — `Neck and cheek outline (04 Macro 1 and Macro 2)`
  - *Observed*: Unchanged from round 1: the neck curve is made of short straight segments that show at macro distance. They are not noticeable in the hero or top view.
  - *Impact*: The head looks slightly angular when held close to the eye.
  - *Fix*: Optional: only 62 triangles are left in the 2000 budget, so remove some of the closely spaced handle rings (the handle uses 1076 triangles) and spend them on smoothing the neck.
