# Independent Adversarial 3D Review — `dumbbell-rubber`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T02:01:16.762105+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A fixed-weight dumbbell with dark hexagonal rubber heads, turquoise perimeter stripes and a silver knurled handle.
- **Summary**: Both hexagonal heads and the stepped handle remain recognizable in the full 1,920-triangle exports and the 960-triangle LOD1. The 266 by 122 by 107.79 mm bounds, floor flats, stripe positions and inset faces agree across the exports. Each mesh is a single closed shell with consistent winding, outward normals and no nonadjacent triangle intersections. Both UV channels have positive triangle areas and no area overlaps under either FBX quad split. The close views and additional projections of both collars, ends and lower faces show no detached edges or material breaks.

### Structural Review

- **fastening**: The bar flares through two integral metal shoulders into the rubber-covered heads. The section shows a solid continuous junction on both ends. The outer discs are recessed facets of the same mesh. The stripes are a flush change of finish.
- **load_path**: The 30 mm diameter grip widens through a 35.2 mm collar to a 38 mm seat on each side. The rubber neck flares to 48 mm before meeting the inner face of the weight. The two heads bear on matching flat sides.
- **stability**: Both contact patches extend from 68 to 122 mm from the centre along the bar and span 57.31 mm transversely. The centroid of the enclosed volume is on the central axis at a height of 53.89 mm. Its projection is 28.66 mm inside the support polygon at both detail levels. The flats prevent free rolling.
- **material_grain_direction**: The grip has crossing diagonal knurl lines. Sampling its normal map across the longitudinal UV seam shows the diamond pattern continuing around the cylinder. The smoother metal shoulders stop at a distinct matte rubber surface. The turquoise stripes stay parallel to the head ends on all six facets.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Central knurled steel grip | PASS |
| P002 | Left stepped metal collar | PASS |
| P003 | Left flared rubber seat | PASS |
| P004 | Left hexagonal weight | PASS |
| P005 | Left turquoise band | PASS |
| P006 | Left outer rim | PASS |
| P007 | Left recessed end face | PASS |
| P008 | Right stepped metal collar | PASS |
| P009 | Right flared rubber seat | PASS |
| P010 | Right hexagonal weight | PASS |
| P011 | Right turquoise band | PASS |
| P012 | Right outer rim | PASS |
| P013 | Right recessed end face | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Grip / left collar | Widen the bar into the weight | PASS | The central knurl ends 46 mm from centre. A short bevel expands from radius 15 to 17.6 mm. The polished collar continues to 53 mm from centre. |
| J002 | Left collar / rubber seat | Seat the metal shoulder | PASS | The metallic channel ends on a continuous ring 54 mm from centre. Both detail levels have a closed join with no exposed gap beneath the collar. |
| J003 | Left rubber seat / head | Spread the load into the head | PASS | The seat reaches radius 24 mm on the continuous inner face 57 mm from centre. The section and oblique underside projection agree. |
| J004 | Left head / band | Start the coloured strip | PASS | The strip starts 110.5 mm from centre, flush on the side flats and rounded corners. |
| J005 | Left band / outer rim | Complete the strip before the bevel | PASS | The 5.5 mm wide band ends 6 mm before the outer bevel. There is no second skin or raised lip. |
| J006 | Left rim / recessed face | Close the outside of the head | PASS | The face sits 3 mm below the rim. A short slope joins the two hexagons without a hole or intersecting cap. |
| J007 | Left head / ground | Support the bar on a level flat | PASS | The flat is coplanar with the opposite head at floor height. Corner bevels rise clear of the contact patch. |
| J008 | Grip / right collar | Widen the bar into the weight | PASS | The central knurl ends 46 mm from centre. A short bevel expands from radius 15 to 17.6 mm. The polished collar continues to 53 mm from centre. |
| J009 | Right collar / rubber seat | Seat the metal shoulder | PASS | The metallic channel ends on a continuous ring 54 mm from centre. Both detail levels have a closed join with no exposed gap beneath the collar. |
| J010 | Right rubber seat / head | Spread the load into the head | PASS | The seat reaches radius 24 mm on the continuous inner face 57 mm from centre. The section and oblique underside projection agree. |
| J011 | Right head / band | Start the coloured strip | PASS | The strip starts 110.5 mm from centre, flush on the side flats and rounded corners. |
| J012 | Right band / outer rim | Complete the strip before the bevel | PASS | The 5.5 mm wide band ends 6 mm before the outer bevel. There is no second skin or raised lip. |
| J013 | Right rim / recessed face | Close the outside of the head | PASS | The face sits 3 mm below the rim. A short slope joins the two hexagons without a hole or intersecting cap. |
| J014 | Right head / ground | Support the bar on a level flat | PASS | The flat is coplanar with the opposite head at floor height. Corner bevels rise clear of the contact patch. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
