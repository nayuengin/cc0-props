# Independent Adversarial 3D Review — `hagoita-paddle`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T11:19:25+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: Japanese wooden hagoita paddle with a red handle and a bird perched on a flowering plum branch.
- **Summary**: The broad taper, rounded shoulders and shorter red grip identify a hagoita even in small desaturated views. The crest, five open plum flowers and perched bird remain readable from above. All ten repeated samples preserve the silhouette. No loose backing, edge stripe or flat duplicate of the painted face appeared in underside and grazing views.

### Structural Review

- **fastening**: One continuous carved blank. The apparent handle joint is a change of surface finish. No separate grip sleeve, adhesive gap or floating artwork.
- **load_path**: Blade widens from the solid neck into the head. At Y -144, -56.5, -55, -40, -24, 50 and 140, vertical rays at X 1.2 traverse a single interval Z 0 to 16 on both levels.
- **stability**: The broad flat underside supports the grip and head together. Actual Z 0 triangle areas are 22734.42 and 22737.88 square mm. Full volume centroid (0,41.169,8) projects 51.40 mm inside the contact hull.
- **material_grain_direction**: Long grain passes through the grip and neck and spreads into the natural wood on the reverse. End and shoulder edges show changes in ring direction. The red coating still shows grain and has a tighter highlight.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | One-piece head, neck and beveled outside walls | PASS |
| 0b | Integral rounded grip and lacquer boundary | PASS |
| 0c | Bird, feet, plum branches and blossoms on the face | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0b to 0a | Integral handle root | PASS | Half width at Z 8 grows from 17.50 at Y -56.5 to 20.72 at -38 and 32.07 at -24 on the full mesh. Both shoulders are closed and solid at both levels. |
| J02 | red finish to natural wood | Finish cutoff across two faces and two sides | PASS | Sampling at 0.05 mm steps, the last green channel value under 120 falls at Y -56.15 to -56.10 across the grip in both meshes. No staggered seam. |
| J03 | 0c to 0a | Flush artwork | PASS | The legs land on the branch in direct face views. Color and roughness follow the top UVs without a raised or coincident decal. |
| J04 | 0a and 0b to floor | Continuous horizontal bearing | PASS | 76 and 48 bottom vertices at Z 0. The perimeter rounds up to Z 2.42 without a second lower rim. |
| J05 | proxy to displayed blank | Static support and coarse outline | PASS | Proxy contacts Z 0 and Z 16 on opposing flats. Grip clearance reflects the convex approximation quantified above. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
