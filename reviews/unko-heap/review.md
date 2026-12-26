# Independent Adversarial 3D Review — `unko-heap`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T11:27:29.966612+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A winking brown poop mascot with a laughing mouth, broad lobed base, stacked coils and a tilted tip.
- **Summary**: The winking face sits on a broad scalloped base beneath a second, offset tier and a swept cap. Both changes in profile remain visible from the rear and side. The section views show a continuous solid.

### Structural Review

- **fastening**: The tiers meet along closed rings. Their offset lobes form real changes in contour around the body. There are no internal discs, loose tiers or separate facial pieces.
- **load_path**: The 136 mm summit bears on the 66 mm wide neck, then the middle tier and a 104.12 mm wide waist. The bottom tier spreads the weight across a scalloped flat sole.
- **stability**: Assuming uniform density, the center of volume is 47.57 mm high. Its projection lies 31.92 mm inside the actual contact boundary at full detail and 31.92 mm inside at LOD1.
- **material_grain_direction**: The single white dot is printed inside the open eye. The other eye has two joined dark strokes. The pink tongue sits fully within the laughing mouth and both cheeks stay clear of the corners. The rear scallops carry a soft satin finish. The six 1024 square texture maps agree with the GLB color, normal and packed channels. Metalness is zero and smoothness alpha equals inverse roughness.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Scalloped base | PASS |
| P002 | Offset middle tier | PASS |
| P003 | Swept upper tier | PASS |
| P004 | Open eye and wink | PASS |
| P005 | Smile, tongue and cheeks | PASS |
| P006 | Flat sole | PASS |
| P007 | Reduced mesh | PASS |
| P008 | Convex collision mesh | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Lower / middle tier | Carry the offset scallops | PASS | The width contracts to 104.12 mm at 64 mm high and returns to 115.63 mm at 78 mm. The valley follows the contour in the rear view with no open boundary. |
| J002 | Middle tier / cap | Support the leaning peak | PASS | The neck spans 66 by 50.16 mm at 101 mm high. The final ring at 135.6 mm is 5.2 by 3.95 mm across and closes to the summit. |
| J003 | Face / body | Keep the graphic flush with the curved surface | PASS | The face is confined to the front of the albedo map. The clay view shows uninterrupted volume beneath the print, and the reduced mesh carries the same expression. |
| J004 | Sole / floor | Provide continuous bearing at zero height | PASS | The union of all coplanar ground triangles is a single polygon with no holes. Areas are 5750.30 and 5709.83 square mm at full and reduced detail. |
| J005 | Collision mesh / floor | Keep collision support at the visible base | PASS | The closed 78-triangle convex proxy reaches the same floor and summit. Contact covers 5977.76 square mm with its center of volume projected 35.74 mm inside the boundary. |
| J006 | FBX / GLB / LOD1 | Preserve geometry and surface mapping | PASS | The full exports share all positions and have 1920 triangles each. LOD1 has 1344. The main mesh spans 156.77 by 116.06 by 136 mm. LOD1 spans 158.15 by 116.15 by 136 mm and retains both changes in contour. Both UV sets on all three meshes have zero collapsed triangles and zero positive-area intersections. Face and corner normal dot products exceed 0.330. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
