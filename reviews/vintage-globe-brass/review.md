# Independent Adversarial 3D Review — `vintage-globe-brass`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=6`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=4`
- **Blind Identification**: A desktop globe of the Earth, tilted on a brass half-ring with a ball finial, a turned brass stem and a round dark wood base. It reads clearly as a globe for a study or classroom. The task brief had already named the prop, so the test was not fully blind.
- **Summary**: The pivots, fork, rivet, stem and base are soundly joined and all three exports match, with no S0 or S1 defect found. The prop is rejected because the globe's outline is visibly faceted and the walnut base reads as rippled sand instead of finished wood.

### Structural Review

- **fastening**: PASS - The rivet passes through both tines and the arm, and both pivots pass through the arm into the globe.
- **load_path**: PASS - The globe's weight runs through the two pivots, arm, rivet, fork and stem into the pedestal and felt pad.
- **stability**: PASS - The centre of mass is about 70 mm inside the support edge, and the lowest point is at z = 0.
- **material_grain_direction**: PASS - The grain runs one way across the base, as in a piece turned from a single board. Its scale and relief are wrong (F02).

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | FeltPad | PASS |
| P02 | WalnutPedestal | FAIL |
| P03 | BrassStem | PASS |
| P04 | ForkTineFront / ForkTineBack | PASS |
| P05 | ForkRivet | PASS |
| P06 | MeridianArm | PASS |
| P07 | LatitudeMarks | PASS |
| P08 | NorthPivotFinial | PASS |
| P09 | SouthPivotNut | PASS |
| P10 | GlobeSphere | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | FeltPad <-> floor | grounding | PASS | The pad sits at z = 0. |
| J02 | WalnutPedestal <-> FeltPad | inset pad | PASS | The pad is set 1.8 mm into the pedestal and carries it, so the wooden rim clears the floor by 1.2 mm. |
| J03 | BrassStem <-> WalnutPedestal | tenon | PASS | The stem goes 19 mm into the pedestal, and the section view agrees. |
| J04 | ForkTineFront, ForkTineBack <-> BrassStem | seated | PASS | Both tines are set 6.5 mm into the head of the stem. |
| J05 | ForkRivet <-> fork tines <-> MeridianArm | fastener | PASS | The rivet passes through both tines and the arm, and stands 2.4 mm proud on each side. There is no gap between the arm and the tines. |
| J06 | NorthPivotFinial <-> MeridianArm <-> GlobeSphere | pivot pin | PASS | The pin passes through the arm, and its washer is sunk into the globe at the pole. |
| J07 | SouthPivotNut <-> MeridianArm <-> GlobeSphere | pivot pin | PASS | Macro 2 shows a continuous nut, pin and washer. The section view has black patches here and at the stem joints. They coincide with overlapping parts, and metrics.json reports no open or non-manifold edges, so they are probably overlapping cut caps and not voids. This was not confirmed, and the normals panel does not show this joint. |
| J08 | LatitudeMarks <-> MeridianArm | surface marking | PASS | The marks stand 0.3 mm proud on both faces of the arm (F05). |

### Findings

- **F01 [S2]** — `GlobeSphere outline: 01_hero_blind, 02_multiview_sheet Front view, 05_cross_section, 04_closeup_joints Macro 2`
  - *Observed*: The outline of the globe is made of visible straight segments. The corners show in the hero and front views and are obvious along the lower edge in Macro 2. The vertex count and bounds fit about 40 segments by 18 rings, or roughly 10 degrees per ring.
  - *Impact*: The sphere is the main silhouette of this prop, so its facets are noticeable at normal desk distance.
  - *Fix*: Raise the sphere to about 28 rings, or 6-7 degrees per step. That adds about 800 triangles and the prop is at 4,916 of 5,000, so recover them from WalnutPedestal (1,016), BrassStem (716) and LatitudeMarks (176).
- **F02 [S2]** — `WalnutPedestal material: 04_closeup_joints Macro 1, 01_hero_blind`
  - *Observed*: The grain is drawn as bands several millimetres wide with deep, soft-edged relief. The base looks like rippled sand in the hero view and like terraced terrain in Macro 1.
  - *Impact*: A turned and finished walnut base should be smooth with fine grain. The material already looks wrong in the hero view and is misread up close.
  - *Fix*: Reduce the normal relief on the base to almost nothing, narrow the grain bands to about 1-3 mm with low contrast, and use a satin finish with roughness of about 0.3-0.4.
- **F03 [S3]** — `GlobeSphere map: 04_closeup_joints Macro 4`
  - *Observed*: Some graticule lines break into stair steps, the coast outlines are blurred and ragged, and small dark specks appear inland. The map has no labels.
  - *Impact*: The map holds up in the hero view but looks low-resolution up close, where a visitor would read it.
  - *Fix*: Supersample the albedo bake, give the globe more texture space or a 2048 map, and remove the inland specks. Labels are optional.
- **F04 [S3]** — `NorthPivotFinial and MeridianArm: 04_closeup_joints Macro 2 and Macro 3`
  - *Observed*: The finial ball and the pole washer have about 12 visible sides, and the curve of the arm shows straight segments.
  - *Impact*: The brass hardware looks low-poly at macro distance.
  - *Fix*: If triangles remain after F01, give the finial ball and washer at least 16 sides.
- **F05 [S3]** — `LatitudeMarks: 04_closeup_joints Macro 2 and Macro 3`
  - *Observed*: The marks are thick dark bars that stand 0.3 mm proud of the arm. The one in Macro 3 crosses the chamfered edge.
  - *Impact*: They look like stuck-on strips instead of engraved graduations.
  - *Fix*: Move the marks into the albedo and normal maps as thin engraved lines. This also frees 176 triangles for F01.
- **F06 [S3]** — `LOD1: 06_export_reimport_compare, metrics.json`
  - *Observed*: LOD1 keeps 3,584 of 4,916 triangles (72.9%). Its shape and supports are intact.
  - *Impact*: The distance model saves little rendering cost.
  - *Fix*: Aim for about half of the LOD0 count, taking most of it from the pedestal, stem and pivots and keeping the globe outline round.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=6`
- **Blind Identification**: A desktop globe of the Earth, tilted on a brass half-ring with a ball finial, a turned brass stem and a round dark wood base. It reads clearly as a globe for a study or classroom, and its outline looks round. The task brief had already named the prop, so the test was not fully blind.
- **Summary**: Round 1 F01 is resolved, because the globe's outline now looks round at normal viewing distance, and round 1 F02 is reduced to fine ribbing on the walnut base that shows only up close (S3). The joints are sound, all three exports match and no S0, S1 or S2 defect was found.

### Structural Review

- **fastening**: PASS - The rivet passes through both tines and the arm, and both pivots pass through the arm into the globe.
- **load_path**: PASS - The globe's weight runs through the two pivots, arm, rivet, fork and stem into the pedestal and felt pad.
- **stability**: PASS - metrics.json gives a 70 mm margin for the centre of mass, and the lowest point is at z = 0.
- **material_grain_direction**: PASS - The grain runs one way across the base, as in a piece turned from a single board.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | FeltPad | PASS |
| P02 | WalnutPedestal | PASS |
| P03 | BrassStem | PASS |
| P04 | ForkTineFront / ForkTineBack | PASS |
| P05 | ForkRivet | PASS |
| P06 | MeridianArm | PASS |
| P07 | NorthPivotFinial | PASS |
| P08 | SouthPivotNut | PASS |
| P09 | GlobeSphere | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | FeltPad <-> floor | grounding | PASS | The pad sits at z = 0. |
| J02 | WalnutPedestal <-> FeltPad | inset pad | PASS | The pad is set 1.8 mm into the pedestal and carries it, so the wooden rim clears the floor by 1.2 mm. |
| J03 | BrassStem <-> WalnutPedestal | tenon | PASS | The stem goes 19 mm into the pedestal, and the section view agrees. |
| J04 | ForkTineFront, ForkTineBack <-> BrassStem | seated | PASS | Both tines are set 6.5 mm into the head of the stem. |
| J05 | ForkRivet <-> fork tines <-> MeridianArm | fastener | PASS | The rivet passes through both tines and the arm, and stands 2.4 mm proud on each side. There is no gap between the arm and the tines. |
| J06 | NorthPivotFinial <-> MeridianArm <-> GlobeSphere | pivot pin | PASS | The pin passes through the arm, and its washer is sunk into the globe at the pole. |
| J07 | SouthPivotNut <-> MeridianArm <-> GlobeSphere | pivot pin | PASS | Macro 2 shows a continuous nut, pin and washer. The section view still shows black patches here and small dark ones at the stem and fork. They sit where parts overlap, and metrics.json reports no open or non-manifold edges, so they are probably overlapping cut caps and not voids. The evidence does not confirm this. |

### Findings

- **F01 [S3]** — `WalnutPedestal material: 04_closeup_joints Macro 1`
  - *Observed*: Round 1 F02 is reduced to a close-range issue. The hero and multiview images show a smooth satin base, but in Macro 1 the fine grain lines still break up the highlight, so the surface looks ribbed, like the layer lines of a 3D print.
  - *Impact*: A finished walnut base should have a continuous sheen. The base still reads as wood and the ribbing does not show at hero distance, so it is not blocking.
  - *Fix*: Remove the grain from the normal map on the base, and even out the roughness between light and dark grain, so that only the albedo carries it.
- **F02 [S3]** — `GlobeSphere map: 04_closeup_joints Macro 4, 01_hero_blind`
  - *Observed*: The graticule lines are now smooth, but small dark specks remain inland: at least two in Macro 4 and one in Africa in the hero view. The map has no labels.
  - *Impact*: The specks look like dirt or printing errors when a visitor reads the map up close.
  - *Fix*: Filter out map features smaller than the coast outline. Labels are optional.
- **F03 [S3]** — `NorthPivotFinial, SouthPivotNut and MeridianArm: 04_closeup_joints Macro 2 and Macro 3`
  - *Observed*: Straight segments are visible on the finial ball, the south washer and nut, and the curve of the arm.
  - *Impact*: The brass hardware looks low-poly at macro distance. It looks round in the hero view.
  - *Fix*: Optional: add segments. The prop is at 4,990 of 5,000 triangles, so they would have to come from another part.
- **F04 [S3]** — `MeridianArm graduations: 04_closeup_joints Macro 2 and Macro 3`
  - *Observed*: The marks are now part of the texture and no longer stand proud of the arm. They are soft-edged black dashes, and the one in Macro 3 does not reach either edge of the arm.
  - *Impact*: They look like ink dashes instead of engraved graduations.
  - *Fix*: Start each mark at one edge of the arm, make the marks thinner, and give the arm more texture space.
- **F05 [S3]** — `LOD1: 06_export_reimport_compare, metrics.json`
  - *Observed*: LOD1 keeps 3,544 of 4,990 triangles (71.0%). Its shape and supports are intact in the one angle shown.
  - *Impact*: The distance model saves little rendering cost.
  - *Fix*: Aim for about half of the LOD0 count, taking most of it from the pedestal, stem and pivots and keeping the globe outline round.
- **F06 [S3]** — `GlobeSphere UV0: 03_clay_wire_sheet UV0 Checker`
  - *Observed*: A zigzag UV seam crosses the visible side of the globe. None of the renders shows a line there.
  - *Impact*: It is harmless in this evidence, but a seam through the map can show as a thin line at distance in the engine, which these renders do not test.
  - *Fix*: Look at the globe from a distance in Unity, and increase the texture bleed around the UV islands if a line appears.
