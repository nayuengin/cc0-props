# Independent Adversarial 3D Review — `unko-swirl`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T11:24:58.539510+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A brown three-tier poop toy with a wide open smile and a curled point.
- **Summary**: Three stepped curves remain distinct from either side and the back. The open smile, tongue, eyes and cheeks sit on the broad lower tier. The underside and both cut views show a solid body with a flat base. Full and reduced meshes retain the curl and the face.

### Structural Review

- **fastening**: Both FBX levels and the GLB form one closed, outward-facing shell after matching identical positions. Each edge has two opposing uses. The face is printed onto the body and needs no separate fastener.
- **load_path**: The top flows through two narrower bands into the base. The body spans 109.76 by 80.81 mm at a height of 51.23 mm and 73.31 by 56.75 mm at 80.23 mm.
- **stability**: The uniform-density center lies 39.51 mm above the floor. Its projection falls 35.90 mm inside the contact edge at full detail and 35.69 mm inside at reduced detail.
- **material_grain_direction**: Fine, nondirectional texture covers the rounded body. The two light dots are part of the eye print. The broad sheen varies across the shoulders in the front, rear and oblique views. All six maps are 1024 pixels square. The embedded normal, albedo and packed occlusion, roughness and metalness channels match the source pixels. Smoothness alpha is inverse roughness. Metalness is zero.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Lower tier | PASS |
| P002 | Middle turn | PASS |
| P003 | Upper turn and curled point | PASS |
| P004 | Left eye and dot | PASS |
| P005 | Right eye and dot | PASS |
| P006 | Left cheek | PASS |
| P007 | Right cheek | PASS |
| P008 | Mouth and tongue | PASS |
| P009 | Oval sole | PASS |
| P010 | Reduced body | PASS |
| P011 | Convex proxy | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Lower tier / middle turn | Keep the lower step continuous | PASS | The sloping groove continues around the back. The center section shows solid material through the step. |
| J002 | Middle turn / upper turn | Support the upper coil | PASS | The opposite views show a second shoulder. Neither side has a separate lip or an open rim. |
| J003 | Upper turn / curl | Close the bent point | PASS | At a height of 115.23 mm the curl spans 10.66 by 7.83 mm. Both meshes end at a height of 119 mm, 18 mm to the right of center. |
| J004 | Face / lower tier | Keep the print on the front | PASS | The sampled high-contrast ink lies between heights 12.42 and 41.88 mm. The largest shift of those samples in LOD1 is 0.591 mm or less. Both cheek patches and the tongue survive reimport. |
| J005 | Sole / floor | Seat the entire flat patch | PASS | At height zero the union of all coplanar triangles gives one patch without holes, 5515.97 square mm on the full mesh and 5453.33 square mm on LOD1. |
| J006 | Proxy / body | Match height and support | PASS | The closed 78-triangle convex hull reaches 119 mm and rests on 4972.43 square mm. Its center projects 33.46 mm inside the bearing edge. |
| J007 | FBX / GLB / LOD1 | Retain dimensions, normals and UV coverage | PASS | The exports measure 140 by 102.9 by 119 mm. Full detail has 1872 triangles and LOD1 has 1040. The lowest silhouette overlap across the three principal projections is 98.79 percent for LOD1. Both UV sets have zero collapsed triangles and zero positive-area intersections. No surface crossings were detected. All corner normals face out, with a minimum face dot product above 0.52. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
