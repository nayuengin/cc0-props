# Independent Adversarial 3D Review — `jubako-boxes`

- **Final Verdict**: **PASS** (Round 3)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T11:16:30+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A three-tier Japanese lacquered jubako food box with a matching lid, vermilion edging and gold pine sprays.
- **Summary**: The stack reads as three lacquered serving boxes with a lid. All three nesting ridges rest on complete perimeter loops, including the four corners at each height. Removing the upper shells in inspection views revealed hollow red trays with closed bottoms. The delivered mesh is a static closed stack.

### Structural Review

- **fastening**: Gravity seats the continuous lower ridge of each upper piece on a flat red lip at Z=56, 112 and 168. The center of each upper piece projects 3 below the lip to locate the stack laterally. There is line contact around a full loop, with no coplanar face patch. At every seat the upper ridge is at the exact height of the lip, between its inner and outer limits around all four corners.
- **load_path**: Load passes through the lid, the three sets of tray walls and the broad red foot. Straight side walls are 4.80 thick. On a diagonal at Z=27 the corner spans 120.24654 to 124.88299 full and 120.37262 to 125.17262 reduced. The three central floor thicknesses are 6.1, 9.1 and 9.1. The lid has 15 at center. Each cavity has 46.9 clear height in the closed stack.
- **stability**: The display foot lies at Z=0 on 16 / 12 triangles totaling 30187.08224 / 30183.76054 square mm. Each shell and the stack are centered. Uniform-volume stack centroid heights 100.78078 / 100.72405 leave the projected centers 86.90 within their support. The collision base is also level.
- **material_grain_direction**: Opaque black lacquer masks any substrate grain. Gold pine needles and scattered dots follow the panels. Close projections around the left rear corners show terminating needle tips rather than an isolated patch on the rear. The red inner lining, base and continuous trim stay separate from gold across all four sides. The three bands stay legible in ten reduced grayscale views.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0 | Bottom tray, red foot, floor, walls and rim | PASS |
| 1 | Middle tray, locating step, floor, walls and rim | PASS |
| 2 | Upper tray, locating step, floor, walls and rim | PASS |
| 3 | Lid including its inset underside, red line and crown | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0 / ground and collider | Static foot | PASS | No projection below Z=0. Foot and proxy both cover the projected center. |
| J02 | 0 / 1 | Stacking support at Z=56 | PASS | Full and reduced contact loops measure 692.92179 / 692.45158 in length. Minimum distances to inner and outer lip boundaries are 0.92729 and 1.25570 full, 0.88692 and 1.20104 reduced. Equal Z all around. |
| J03 | 0 / 1 corners | Locating step and cavity fit | PASS | At Z=55.35 the side clearances are 0.58 / 0.75942 and the diagonal clearances are 0.56024 / 0.75943. No edge of the inserted step crosses a wall. |
| J04 | 1 / 2 | Stacking support at Z=112 | PASS | Full and reduced contact loops measure 692.92179 / 692.45158 in length. Minimum distances to inner and outer lip boundaries are 0.92729 and 1.25570 full, 0.88692 and 1.20104 reduced. Equal Z all around. |
| J05 | 1 / 2 corners | Locating step and cavity fit | PASS | At Z=111.35 the side clearances are 0.58 / 0.75942 and the diagonal clearances are 0.56024 / 0.75943. No edge of the inserted step crosses a wall. |
| J06 | 2 / 3 | Stacking support at Z=168 | PASS | Full and reduced contact loops measure 692.92179 / 692.45158 in length. Minimum distances to inner and outer lip boundaries are 0.92729 and 1.25570 full, 0.88692 and 1.20104 reduced. Equal Z all around. |
| J07 | 2 / 3 corners | Locating step and cavity fit | PASS | At Z=167.35 the side clearances are 0.58 / 0.75942 and the diagonal clearances are 0.56024 / 0.75943. No edge of the inserted step crosses a wall. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T11:53:10+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A three-tier Japanese jubako food box with a close-fitting lid, black lacquer, red rims and gold pine motifs.
- **Summary**: The stacked trays read separately under flat and grazing light. Removing each upper shell in turn reveals a complete red bowl and a stepped seat. The narrow shadow at each corner follows the return of that seat. Three closed bearing loops keep the stack grounded through all four corners in both meshes.

### Structural Review

- **fastening**: Each upper piece locates on a 3 mm deep register. Its 87.80 half-width ridge bears continuously on the shoulder between 86.84 and 89.10. The inset below it expands from 84.90 to 85.62 inside the 86.20 half-width opening.
- **load_path**: The lid rests at 168, the upper bowl at 112 and the middle bowl at 56. Each joint carries load through a closed line of contact, 692.92 long at full detail and 692.45 at LOD1, into the 4.8 thick perimeter walls. A section at (5,0.82) crosses solid intervals 0-6.1, 53-62.1, 109-118.1 and 165-180 with three clear depths of 46.9.
- **stability**: The flat sole at 0 has 16 / 12 triangles covering 30187.08 / 30183.76 square mm. The volume centroid is on the central axis at height 100.78 / 100.72 with 86.9 of support margin.
- **material_grain_direction**: Gloss follows the rounded rims. Isolated shells show red returns and dark exteriors. Pine sprays follow the folded sides and end above the red rims. The rear remains largely plain. The gold mask stays on the three bowls including the side returns, off the lid. No wood direction is exposed.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0 | Lower tray with flat red underside and black side wall, 0-56 | PASS |
| 1 | Middle tray with recessed foot and red interior, 53-112 | PASS |
| 2 | Upper tray with recessed foot and red interior, 109-168 | PASS |
| 3 | Lid with red underside and dark top, 165-180 | PASS |
| C | Convex proxy for the closed stack | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0 to floor | Seat the lower tray | PASS | Flat at zero over the full central sole at both levels. All four corners turn up evenly. |
| J02 | 0 to 1 | Locate at 56 and carry the next piece | PASS | Section at (87.80,0.82) gives paired faces at 56 with zero gap. The register reaches 53. Projecting the entire bearing loop onto the rim leaves inner and outer margins of at least 0.927 and 1.255, or 0.886 and 1.201 at LOD1. No corner bypasses the seat. |
| J03 | 1 to 2 | Locate at 112 and carry the next piece | PASS | Section at (87.80,0.82) gives paired faces at 112 with zero gap. The register reaches 109. Projecting the entire bearing loop onto the rim leaves inner and outer margins of at least 0.927 and 1.255, or 0.886 and 1.201 at LOD1. No corner bypasses the seat. |
| J04 | 2 to 3 | Locate at 168 and carry the next piece | PASS | Section at (87.80,0.82) gives paired faces at 168 with zero gap. The register reaches 165. Projecting the entire bearing loop onto the rim leaves inner and outer margins of at least 0.927 and 1.255, or 0.886 and 1.201 at LOD1. No corner bypasses the seat. |
| J05 | C to floor | Preserve table contact | PASS | Eight coplanar ground points at zero. Center well inside the projected rim. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
