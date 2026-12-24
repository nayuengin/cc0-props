# Independent Adversarial 3D Review — `bicycle-wheel-rack`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=3`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=3`
- **Blind Identification**: An inverted-U bicycle parking stand in galvanised steel tube, with a low crossbar and two base plates bolted to the ground. Recognised at once as street furniture for locking up bikes, although it could also pass for a short guard rail.
- **Summary**: Rejected on one S2 finding: the arch bends, which make up the whole silhouette, are visibly faceted at close range. Structure, welds, anchoring, normals, grounding and all three exports hold up, so moving triangles from the bolts to the bends is the only blocking fix.

### Structural Review

- **fastening**: PASS - Each plate is held by four hex bolts with washers, and their shanks are set into the plate.
- **load_path**: PASS - Loads on the arch and crossbar pass through embedded, welded joints into two plates on the ground.
- **stability**: PASS - The centre of mass is centred, with an 80 mm margin even before counting the anchor bolts.
- **material_grain_direction**: N/A - All steel.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | pipe_arch | FAIL |
| P02 | crossbar | PASS |
| P03 | base_plate_l | PASS |
| P04 | base_plate_r | PASS |
| P05 | anchors_l | PASS |
| P06 | anchors_r | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | base_plate_l / base_plate_r <-> ground | grounding | PASS | Both plates lie flat at z=0, and Macro 4 shows an even contact line with no gap. |
| J02 | pipe_arch <-> base plates | weld | PASS | The pipe ends sit 7 mm inside the 12 mm plates, with a flared weld fillet around each leg. |
| J03 | crossbar <-> pipe_arch legs | weld | PASS | The bar runs about 22 mm past the inner wall of each leg and has a weld collar at both ends. The collar is lumpy up close (F02). |
| J04 | anchors <-> base plates | fastener | PASS | Hex heads sit on washers, and the shanks sink 9 mm into the 12 mm plates. |

### Findings

- **F01 [S2]** — `Arch bends - 04 Macro 3 (arch_bend)`
  - *Observed*: The inner and outer edges of the bend are a chain of straight chords with corners of about 10 degrees, and at least five corners are visible in one frame. That is only 8 to 9 segments per 90-degree bend. The arch still looks smooth at hero distance, but the facets are obvious at close range. Meanwhile the eight anchor bolts use 736 of the 1992 triangles (37 %).
  - *Impact*: The bent arch is the entire silhouette of this prop, and a bike rack is something people stand right next to. Visible faceting on the main curve is an S2 defect.
  - *Fix*: Give each bend 14 to 16 segments (about 6 degrees per step). Stay under 2000 triangles by cutting each anchor from 92 to about 50 triangles, and lower the pipe's side count if more is needed, since smooth shading hides that better than a faceted bend.
- **F02 [S3]** — `Crossbar weld collar - 04 Macro 2`
  - *Observed*: The weld collar is uneven, with a peak at the top and flat facets around its edge.
  - *Impact*: Up close it looks more like putty than a weld bead.
  - *Fix*: Make it a regular bead 5-6 mm wide that follows the curve where the bar meets the leg.
- **F03 [S3]** — `Pipe just above the base weld - 04 Macro 4`
  - *Observed*: Soft dark vertical blotches appear on the pipe directly above the weld fillet.
  - *Impact*: They look like uneven baked shading rather than dirt with a cause.
  - *Fix*: Even out the baked occlusion around the fillet, or replace it with a thin, deliberate dust line at the base.
- **F04 [S3]** — `Pipe section - 05 left panel`
  - *Observed*: The arch and crossbar are solid rods in section, although the description calls the arch a steel pipe.
  - *Impact*: No visible effect, because the base plates seal both ends and no open pipe end is exposed.
  - *Fix*: Nothing needed now. Model a 3-4 mm wall if an open end is ever shown.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=3`
- **Blind Identification**: An inverted-U bicycle parking stand in galvanised steel tube, with a low crossbar and two base plates bolted to the ground. Recognised at once as street furniture for locking up bikes, although it could also pass for a short guard rail.
- **Summary**: PASS: the only round 1 S2 finding is fixed - each arch bend now turns in steps of about 6 degrees and reads as a smooth curve, with only faint corners in the macro. Structure, welds, anchoring, normals, grounding and all three exports hold up, and the three remaining S3 notes are optional.

### Structural Review

- **fastening**: PASS - Each plate is held by four hex bolts with washers, and their shanks are set into the plate.
- **load_path**: PASS - Loads on the arch and crossbar pass through embedded, welded joints into two plates on the ground.
- **stability**: PASS - The centre of mass is centred, with an 80 mm margin even before counting the anchor bolts.
- **material_grain_direction**: N/A - All steel.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | pipe_arch | PASS |
| P02 | crossbar | PASS |
| P03 | base_plate_l | PASS |
| P04 | base_plate_r | PASS |
| P05 | anchors_l | PASS |
| P06 | anchors_r | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | base_plate_l / base_plate_r <-> ground | grounding | PASS | Both plates start at z=0.000, and Macro 4 shows an even contact line with no gap. |
| J02 | pipe_arch <-> base plates | weld | PASS | The pipe ends at z=0.005, 7 mm inside the 12 mm plates, with a flared weld around each leg. |
| J03 | crossbar <-> pipe_arch legs | weld | PASS | The bar runs about 22 mm past the inner wall of each leg and has a weld collar at both ends. The collar is still uneven up close (F01). |
| J04 | anchors <-> base plates | fastener | PASS | Hex heads sit on washers, and the shanks go 9 mm into the 12 mm plates. The second section panel shows two of them seated in the plate. The heads still read clearly after the cut from 92 to 70 triangles each. |

### Findings

- **F01 [S3]** — `Crossbar weld collar - 04 Macro 2`
  - *Observed*: The weld collar still has a peak at the top and flat facets around its edge.
  - *Impact*: Up close it looks more like putty than a weld bead.
  - *Fix*: Make it a regular bead 5-6 mm wide that follows the curve where the bar meets the leg.
- **F02 [S3]** — `Pipe just above the base weld - 04 Macro 1 and Macro 4`
  - *Observed*: Soft dark vertical blotches are still visible on the pipe directly above the weld.
  - *Impact*: They look like uneven baked shading rather than dirt with a cause.
  - *Fix*: Even out the baked occlusion around the weld, or replace it with a thin, deliberate dust line at the base.
- **F03 [S3]** — `Pipe section - 05 both panels`
  - *Observed*: The arch and crossbar are solid in section, although the description calls the arch a steel pipe.
  - *Impact*: No visible effect, because the base plates and legs close every pipe end.
  - *Fix*: Nothing needed now. Model a 3-4 mm wall if an open end is ever shown.
