# Independent Adversarial 3D Review — `hishi-mochi`

- **Final Verdict**: **PASS** (Round 4)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T01:41:46.140638+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A diamond-shaped hishi mochi sweet with three stacked layers, pink above white above green.
- **Summary**: The 132 by 86 by 44 mm diamond has three visually distinct, evenly pressed layers. Both diagonal cuts show a solid interior. The reimport images and the two 956-triangle exports agree. Both UV channels are within the unit square and have zero collapsed triangles and zero positive-area overlaps in the GLB and under both FBX quad diagonals. Welded edges have two incident faces and every measured corner normal faces outward. The file set and metrics contain no separate LOD1.

### Structural Review

- **fastening**: The stacked sweet is modeled as one bonded solid. Two continuous perimeter creases describe the pressed interfaces. Each layer is approximately 14.67 mm thick with a broad load-bearing section.
- **load_path**: The pink layer bears through the white center and green base. Both intermediate cross sections span about 5705 square millimeters. Only the rounded bottom perimeter rises from the supporting plane.
- **stability**: The volume centroid under uniform density is on the central axis at Z 22 mm. Its projection is about 34.97 mm inside the measured flat support polygon.
- **material_grain_direction**: The three nonmetallic colors are distinct, with mild mottling and soft highlights. No directional grain is expected. The top edge and both creases have continuous material coverage. No sampled triangle center or corner had simultaneous black base color and packed maps.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Hishi Mochi | PASS |
| P002 | Green base | PASS |
| P003 | White middle layer | PASS |
| P004 | Pink upper layer | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Green base / ground | Keep the bottom flat and centered | PASS | Macro 1 shows the rounded base reaching the ground. The flat patch has 24 boundary points at Z 0 and 22 triangles. Its area is approximately 5403 square millimeters. No vertex lies below it. |
| J002 | Green base / white middle | Join the lower pressed layers | PASS | A continuous 24-point contour at Z 14.67 mm steps in 0.82 mm at the long and short tips. The color changes at this slight crease. Macro 2 and both mesh exports show one closed wall with no internal cap or interpenetration. |
| J003 | White middle / pink upper layer | Join the upper pressed layers | PASS | At Z 29.33 mm both layers share the same contour. The solid section reaches the four rounded tips. Macro 3 shows a shallow crease without an open seam. |
| J004 | Upper side / top face | Round over the top rim | PASS | The edge turns in from Z 42.15 to 44 mm. Four intermediate height intervals lead into the flat pink top seen in macro 4. No spike or unshaded strip is apparent. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T02:03:21.053430+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A small diamond-shaped stack of hishi mochi, with pink, white and green layers of rice cake.
- **Summary**: The three layers form one continuous 132 by 86 by 44 mm diamond. Both 956-triangle exports are closed, outward facing and free of nonadjacent intersections. Neither UV channel has collapsed or overlapping faces under either FBX diagonal. All 17 retained file hashes match, including the two visible meshes, textures and previews. Only the collision mesh differs from round 2 among the measured models. Its closed convex surface follows both the bottom and the top of the stack.

### Structural Review

- **fastening**: The pressed layers meet along two continuous shallow grooves. The four corner returns and both cut sections show no light leak or duplicated interior sheet.
- **load_path**: The pink and white layers bear directly on the green layer. All three are about 14.67 mm thick. The narrow edge rounds leave a broad, flat contact area.
- **stability**: The volume centroid is centred 22 mm above the floor with 34.97 mm to the nearest support edge in plan. The visible base and collider start at zero. The collision footprint at floor height covers 99.47 percent of the visible contact area.
- **material_grain_direction**: Quiet, irregular mottling and matte, nonmetallic shading extend across the softened corners. The green, cream and pink transitions follow the two pressed seams without a directional pattern.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Green bottom layer | PASS |
| P002 | White middle layer | PASS |
| P003 | Pink top layer | PASS |
| P004 | Diamond collision hull | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Green base / ground | Keep the stack flat | PASS | All 24 points of the bottom outline sit at zero. The upward rounding is continuous on all sides. |
| J002 | Green / white | Join the lower pressed seam | PASS | The shallow waist at 14.67 mm is welded around the diamond. No open slit appears at the acute corners. |
| J003 | White / pink | Join the upper pressed seam | PASS | The crease at 29.33 mm leaves the full central section continuous. The top surface closes at 44 mm. |
| J004 | Collision hull / stack and ground | Match floor contact and outer silhouette | PASS | The 84-triangle hull spans 131.26 by 85.26 by 44 mm in the same axes and units. Its eight floor vertices sit at zero. The contact outlines differ by at most 0.19 mm and the full plan outlines by 0.78 mm, a close fit for the softened edges. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 4 — PASS

- **Reviewed At**: `2026-12-26T11:45:25+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: Hishi mochi for the Doll Festival. Three stacked diamond-shaped cake slabs in pink, ivory and green, with softly eased edges.
- **Summary**: The diamond profile, three equal courses and pinched edges identify hishi mochi at a glance. Inspection from above, below and around all four tips resolves a soft continuous stack. In ten small projections both recesses still break the silhouette, including in grayscale.

### Structural Review

- **fastening**: One closed shell forms all three courses. Each seam narrows to a shared ring of 24 vertices. A section at X 65.5, Y 0 exits and reenters the exterior at Z 14.460/14.873 and 29.127/29.540. At X 0.1, Y 0.2 the only surfaces are the sole and crown.
- **load_path**: The crown and middle course bear directly on the green base through the full interior. Both waist rings enclose 5705.42 mm2 in plan. No loose cap, internal faces or unsupported corner.
- **stability**: The volume centroid (0,0,22) lies 34.97 inside the bottom support boundary. All 22 triangles of the bottom flat sit at Z 0 and cover 5402.65 mm2.
- **material_grain_direction**: Subtle irregular, nondirectional grain across the rice surfaces. Pink, ivory and green stay distinct along all four flanks. The narrow filtered transition lies within the pinched bevels. No foreign patch on a flat, streaking or metallic glare.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Green foot and lower course | PASS |
| 0b | Ivory middle course | PASS |
| 0c | Pink crown and upper course | PASS |
| C0 | Convex collision mesh | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0a / floor | Provide flat support | PASS | A continuous 24-point rim bounds the flat. The softened corners rise outside it. |
| J02 | 0a / 0b | Press bottom and center courses together | PASS | The Z 14.667 waist returns 0.82 at both long and short tips. The ring has paired edges around the full diamond. |
| J03 | 0b / 0c | Press center and upper courses together | PASS | The Z 29.333 waist has the same depth. All corners show the same rounded transition with the color change in the valley. |
| J04 | 0c / crown | Close the upper roll | PASS | At Z 42.15 to 44 the section tapers smoothly from half extents 66 and 43 to 64.2 and 41.2 with no exposed cut. |
| J05 | C0 / 0a / floor | Preserve height and contact | PASS | The bottom flat sits at the visible base and spans 99.47 percent of its support area. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

Separated the narrow ledges between layers in both UV sets, then regenerated the collision footprint and checked the flat base.
