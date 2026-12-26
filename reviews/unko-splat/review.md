# Independent Adversarial 3D Review — `unko-splat`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T11:27:29.949616+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A brown splatted or melted poop toy with a little swirl on top, splayed lobes and a dizzy face with spiral eyes.
- **Summary**: The six lobes spread around a shallow body with a small central curl. Both spirals and the pinched mouth are legible in the front and macro views. The side and rear views confirm a low, self-supporting toy.

### Structural Review

- **fastening**: The lobes belong to one continuous rim, with an unbroken transition into the raised center. The low camera angle and two section views show no separate plates or interior intersections.
- **load_path**: The 66 mm peak feeds into a collar 71.28 by 50.16 mm across at a height of 44 mm. The body widens to 159.79 mm at 17 mm above the sole and carries the curl across one flat contact patch.
- **stability**: Assuming uniform density, the center of volume is 22.27 mm high. Its projection lies 35.68 mm inside the actual contact boundary at full detail and 35.73 mm inside at LOD1.
- **material_grain_direction**: The two spiral strokes end cleanly inside the front lobe. The cheek marks stay separate from the eyes and the pink mouth retains a dark closed border. The broad rear lobes carry the same fine satin surface as the front. The six 1024 square texture maps agree with the GLB color, normal and packed channels. Metalness is zero and smoothness alpha equals inverse roughness.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Six-lobed base | PASS |
| P002 | Raised collar | PASS |
| P003 | Small curled tip | PASS |
| P004 | Pair of spiral eyes | PASS |
| P005 | Pinched mouth and cheeks | PASS |
| P006 | Flat sole | PASS |
| P007 | Reduced mesh | PASS |
| P008 | Convex collision mesh | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Lobes / collar | Support the center without gaps | PASS | All six lobes are visible from above. The outer span narrows continuously from 100.15 mm at 42 mm high to 71.28 mm at 44 mm. |
| J002 | Collar / tip | Close the curl without folded surfaces | PASS | Triangle pairs 112/152, 313/353 and 1158/1198 in the full mesh were flagged by an edge test. Each shares one vertex. For each pair the two remaining vertices of one triangle lie strictly on the same side of the other plane, ruling out penetration. The final band narrows to 5.4 by 3.8 mm before closing. |
| J003 | Face / body | Keep the graphic flush with the curved surface | PASS | The face is confined to the front of the albedo map. The clay view shows uninterrupted volume beneath the print, and the reduced mesh carries the same expression. |
| J004 | Sole / floor | Provide continuous bearing at zero height | PASS | The union of all coplanar ground triangles is a single polygon with no holes. Areas are 6218.14 and 6120.78 square mm at full and reduced detail. |
| J005 | Collision mesh / floor | Keep collision support at the visible base | PASS | The closed 72-triangle convex proxy reaches the same floor and summit. Contact covers 6749.38 square mm with its center of volume projected 39.27 mm inside the boundary. |
| J006 | FBX / GLB / LOD1 | Preserve geometry and surface mapping | PASS | The full exports share all positions and have 1920 triangles each. LOD1 has 960. Width reduces from 159.79 to 155.26 mm at LOD1. Depth and height remain 126.16 and 66 mm. The six lobes and central curl remain distinct. Both UV sets on all three meshes have zero collapsed triangles and zero positive-area intersections. Face and corner normal dot products exceed 0.765. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
