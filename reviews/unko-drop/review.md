# Independent Adversarial 3D Review — `unko-drop`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T11:27:29.931164+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A round brown droplet toy with a curved point and surprised face, blush and an open mouth. Resembles a chestnut or a chocolate drop.
- **Summary**: The anonymous view reads as a surprised brown drop. The round silhouette is less specific than a coiled pile and could also suggest a chestnut, but its swept tip, O mouth and rounded body all read clearly at preview size. The clay profile and underside show a single freestanding toy.

### Structural Review

- **fastening**: The rounded body narrows from 110 mm at its widest point to a 16 mm span at 97.5 mm above the base. The small inclined peak closes on a single point with no inserted spike.
- **load_path**: The peak loads the continuous shoulder and broad body above a flat 54 by 48.6 mm oval. The profile section stays solid through the bend.
- **stability**: Assuming uniform density, the center of volume is 42.71 mm high. Its projection lies 24.22 mm inside the actual contact boundary at full detail and 24.10 mm inside at LOD1.
- **material_grain_direction**: Two dark ovals carry small printed white dots. Both cheek ellipses and the complete dark ring around the pink mouth stay on the front. The rear and underside have a fine, uniform molded finish. The six 1024 square texture maps agree with the GLB color, normal and packed channels. Metalness is zero and smoothness alpha equals inverse roughness.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Round body | PASS |
| P002 | Swept tip | PASS |
| P003 | Pair of printed eyes | PASS |
| P004 | O mouth and cheeks | PASS |
| P005 | Flat sole | PASS |
| P006 | Reduced mesh | PASS |
| P007 | Convex collision mesh | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Shoulder / peak | Carry the sloping tip | PASS | The final ring spans 3.2 by 2.88 mm at 107.7 mm high. Its fan closes at 108 mm, without a cut or a seam at the bend. |
| J002 | Face / body | Keep the graphic flush with the curved surface | PASS | The face is confined to the front of the albedo map. The clay view shows uninterrupted volume beneath the print, and the reduced mesh carries the same expression. |
| J003 | Sole / floor | Provide continuous bearing at zero height | PASS | The union of all coplanar ground triangles is a single polygon with no holes. Areas are 2052.73 and 2037.73 square mm at full and reduced detail. |
| J004 | Collision mesh / floor | Keep collision support at the visible base | PASS | The closed 78-triangle convex proxy reaches the same floor and summit. Contact covers 1855.73 square mm with its center of volume projected 22.48 mm inside the boundary. |
| J005 | FBX / GLB / LOD1 | Preserve geometry and surface mapping | PASS | The full exports share all positions and have 1840 triangles each. LOD1 has 1104. Both levels span 110 by 99 by 108 mm. Both UV sets on all three meshes have zero collapsed triangles and zero positive-area intersections. Face and corner normal dot products exceed 0.940. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
