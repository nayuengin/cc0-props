# Independent Adversarial 3D Review — `unko-log`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T11:24:58.553626+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A sleeping brown poop log with closed eyes. In isolation it could also suggest a sausage or a bean. The short upturned end and the companion swirl helped identify it.
- **Summary**: The long body rests on a flattened sole. Its single raised end is visible in profile and from behind. The three arcs of the sleeping face and both cheeks remain separate at reduced detail. The cut views show continuous material beneath the raised end.

### Structural Review

- **fastening**: Both FBX levels and the GLB form one closed, outward-facing shell after matching identical positions. Each edge has two opposing uses. The face is printed onto the body and needs no separate fastener.
- **load_path**: The short crest blends into the right shoulder. At a height of 64.23 mm the section spans 31.52 by 17.14 mm. At 40.23 mm the body spans 178.08 by 63.35 mm.
- **stability**: The uniform-density center lies 28.31 mm above the floor and 2.72 mm to the right of center. Its projection falls 19.00 mm inside the contact edge at full detail and 18.99 mm inside at reduced detail.
- **material_grain_direction**: The smooth brown surface has a subtle, nondirectional grain. Broad highlights follow the upper curve in the side and oblique views. The face has no raised lines or openings. All six maps are 1024 pixels square. The embedded normal, albedo and packed occlusion, roughness and metalness channels match the source pixels. Smoothness alpha is inverse roughness. Metalness is zero.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Rounded left end | PASS |
| P002 | Long central body | PASS |
| P003 | Raised right end | PASS |
| P004 | Left eyelid | PASS |
| P005 | Right eyelid | PASS |
| P006 | Curved smile | PASS |
| P007 | Left cheek | PASS |
| P008 | Right cheek | PASS |
| P009 | Flat sole | PASS |
| P010 | Reduced body | PASS |
| P011 | Convex proxy | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Left end / main body | Round off the horizontal end | PASS | Both the front and rear contours turn down to the sole. The end view shows one rounded cross section without a cap seam. |
| J002 | Right shoulder / raised end | Keep the crest supported | PASS | The crest spans 10.64 by 10.34 mm at a height of 72.23 mm. Its high point sits 64 mm to the right of center at height 75.2 mm in both meshes. |
| J003 | Face / long side | Retain the sleeping expression | PASS | All five high-contrast regions map to the front. The eyelid centers are about 44 mm apart. The largest shift in sampled print positions in LOD1 is below 0.356 mm. No print crosses to the opposite side. |
| J004 | Sole / floor | Rest along the long axis | PASS | At height zero the union of all coplanar triangles gives one patch without holes, 3930.94 square mm at full detail and 3899.43 square mm on LOD1. |
| J005 | Proxy / body | Keep a stable simplified volume | PASS | The 78-triangle convex proxy reaches the same 75.2 mm height and rests on 3565.10 square mm. Its center projects 18.67 mm inside the bearing edge. |
| J006 | FBX / GLB / LOD1 | Retain dimensions, normals and UV coverage | PASS | The exports measure 180 by 68 by 75.2 mm. Full detail has 1936 triangles and LOD1 has 1056. The lowest silhouette overlap across the three principal projections is 99.15 percent for LOD1. Both UV sets have zero collapsed triangles and zero positive-area intersections. No surface crossings were detected. All corner normals face out, with a minimum face dot product above 0.38. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
