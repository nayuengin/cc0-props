# Independent Adversarial 3D Review — `bath-water-bucket`

- **Final Verdict**: **PASS** (Round 4)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T02:33:23.152800+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: An open wooden wash tub or bucket, built from vertical staves with two brass hoops.
- **Summary**: The open tub reads correctly, but the wood finish breaks into jagged bands across the inner and outer walls in the hero, close views and both detail levels. The defect is in the material itself. The 228 x 228 x 145 mm bucket is a closed, outward shell of 1920 triangles or 960 at the lower level. Neither UV channel has a collapsed or overlapping triangle under either FBX triangulation or in GLB. No self-intersections were found. The six texture outputs match the embedded channels, including the discontinuity.

### Structural Review

- **fastening**: The sloped wall, turned rim, two raised hoops, inset floor and projecting foot form a continuous shell. Both hoops follow the taper all the way around. Stave divisions are surface details.
- **load_path**: The 10 mm floor transitions into the wall and the surrounding foot ring, leaving the middle of the underside recessed. The two hoops encircle the wall above that ring.
- **stability**: The floor contacts lie on radii 96 and 104 mm. The projected uniform-volume centroid is central, about 103.8 mm inside the support hull, or 103.1 mm in the LOD.
- **material_grain_direction**: Vertical seams and fibers follow the staves and the floor grain crosses the base. Sharp patches on the walls interrupt the fibers and repeat around all sides. The metal bands remain visually distinct.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Annular foot | PASS |
| P002 | Recessed bottom board | PASS |
| P003 | Lower hoop | PASS |
| P004 | Upper hoop | PASS |
| P005 | Tapered wall and stave seams | FAIL F1 |
| P006 | Turned rim | FAIL F1 |
| P007 | Inner wall | FAIL F1 |
| P008 | Collision proxy | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Foot / ground | bear | PASS | Both levels retain the level 8 mm wide annular foot at zero. |
| J002 | Bottom / foot | support | PASS | The underside is recessed by 4 mm. The top of the bottom board is at 14 mm, with a tapered return to the inner wall. |
| J003 | Wall / rim / inside | turn | PASS | The top edge has a 7 mm flat rim and two bevels. The 10 mm wall below it continues into the floor without gaps. |
| J004 | Lower hoop / wall | bind | PASS | The band covers the wall between 19 and 29 mm height and projects 1.4 mm at each side of its profile. |
| J005 | Upper hoop / wall | bind | PASS | The band covers the wall between 113 and 123 mm height and projects 1.4 mm at each side of its profile. |
| J006 | Stave faces / finish | shade | FAIL F1 | The surface discontinuity crosses the grain on the outside and inside and is independent of the actual hoop edges. |
| J007 | Convex collision hull / foot and rim | approximate | PASS | The closed 60-triangle proxy matches height and width. Its foot shares the floor and has 90.3 percent support intersection over union. As a single convex envelope it spans the open mouth. |

### Findings

- **F1 [S2]** — `Wood on both wall faces, especially around the two hoops and midway down the inside. See 04_closeup_joints.png, the top preview and textures/albedo.png.`
  - *Observed*: The grain changes abruptly across jagged contours. In the inside-wall strip at rows 34 through 311, 606 of 984 sampled columns have an adjacent-row color jump above 45 levels in at least one channel. At pixel (648,81) to (648,82) the RGB values change from (236,210,170) to (184,143,92) and roughness jumps from 74 to 158. Similar steps surround both bands on the outside. They persist in all reimports.
  - *Impact*: The contrasting patches read as peeling finish across nearly every stave. They dominate the clean wood even at the full-object distance, and the enlarged rim preview shows stair steps.
  - *Fix*: Remove discontinuities from the wood color and roughness variation. Preserve the vertical stave seams and narrow end grain, then inspect the entire circumference and the interior in the same close and reimport views.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-26T11:59:21+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A shallow, open Japanese wooden wash tub with tapered vertical staves and two brass hoops.
- **Summary**: The tapered bucket stands on a continuous annular foot. Both hoops follow the stave profile and the wood direction changes correctly at the bottom board. The baked occlusion adds dense speckles across the exposed inner wall and floor under ambient light.

### Structural Review

- **fastening**: The stave joints are shaded lines on one sealed wall. The two hoop profiles project 1.4 from the wall at all four edges, without detached strips. The bottom board turns up at the perimeter into the lower stave profile.
- **load_path**: The rim returns from radius 112.6 to 105.6 at height 145. Wall thickness at 60 is about 9.65 on a profile ray. The inner wall opens from radius 96.2 at 16.5 to 104 at 143.6. The bottom panel extends from height 4 to 14 and feeds load into the foot.
- **stability**: Actual contact area at zero is 5012.21 / 4969.33 square mm on 96 / 48 triangles. The volume centroid projects on the axis at height 58.417. Its margin inside the outer support hull is 103.78 / 103.11.
- **material_grain_direction**: All 24 stave divisions are darker than their centers on the outer wood above, below and between the hoops and on the inner wall at height 64.2. Grain runs up the sides, across the top ends and horizontally over both sides of the floor. The mottling on the inner faces is isolated to occlusion.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Annular foot and recessed underside | PASS |
| 0b | Interior board and inner stave faces | FAIL F01 |
| 0c | Exterior staves and rolled top ends | PASS |
| 0d | Lower brass hoop | PASS |
| 0e | Upper brass hoop | PASS |
| C | Convex external proxy | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Foot to floor | Upright support | PASS | The flat annulus spans radii 96-104 at zero. The central underside clears the plane by 4. |
| J02 | Floor to staves | Seal the bottom | PASS | The board turns from radius 92 at 14 into the sides at 95 and 96.2. No open edge on either level. |
| J03 | Lower hoop to staves | Bind the base | PASS | From heights 19 to 29 the outer radii are 107.4 to 108, stepping onto 106 and 106.6. All 24 divisions continue below and above the metal. |
| J04 | Upper hoop to staves | Bind the opening | PASS | Heights 113-123. The raised radii 113.2 and 113.82 return to 111.8 and 112.42 all around. |
| J05 | Outer to inner staves | Close the rim | PASS | A 7 wide flat joins the two bevels. The top divisions turn across it without breaking the contour. |
| J06 | Proxy to floor | Maintain the foot plane | PASS | Eight coplanar points at zero surround the axis. No tilted or elevated sole. |

### Findings

- **F01 [S2]** — `textures/ao.png and the GLB occlusion channel, open inner wall and bottom panel of both levels`
  - *Observed*: At image pixels (514,109) and (514,110) the same RGB (201,164,121) receives AO 96 and 32. In the 55 by 55 patch starting at (471,104), vertical neighboring differences have standard deviation 17.07 in AO versus 0.70 across albedo channels. The bottom patch at (741,850) has AO difference deviation 25.61, including 64 to 143 at (795,852-853).
  - *Impact*: With the camera and wood color fixed, applying the supplied map produces a speckled inner surface across the accessible bowl. At 60 percent ambient contribution the wall patch has vertical RGB difference deviation 4.08, rising to 9.94 in ambient-only light. This obscures the smooth vertical fibers and adds coarse stippling between the floor growth lines.
  - *Fix*: Reduce bake noise on the inner strip and circular floor island while retaining the broad darkening and foot contact. Repack the same occlusion in the GLB. Compare the interior with and without AO on both levels under fixed diffuse light.

## Round 4 — PASS

- **Reviewed At**: `2026-12-26T12:19:52+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: An open wooden bathing bucket with pale upright staves, two brass-colored hoops and a gently flared rim.
- **Summary**: The flared bath bucket reads clearly from above, at eye level and at a distance. The two raised hoops, inset bottom and all 24 stave divisions remain aligned on reduction. The inner wood retains its grain under occlusion with no fixed speckle field.

### Structural Review

- **fastening**: A single closed shell forms the staved wall, both projecting bands, two beveled lip edges and a continuous bottom rebate. The stave divisions are material details. No unsupported plates or free strips.
- **load_path**: The 10 mm floor at the center spans to an inner shoulder, transferring load into the foot ring. The side wall at Z 88.1 is 9.66 mm thick at the radial vertices. Both 10 mm high bands project 1.4 mm and return into the wall.
- **stability**: The full and reduced volume centroids project at the axis at Z 58.42. Annular contact areas at Z 0 are 5012.21 and 4969.33 square mm with support hull margins 103.78 and 103.11. The collision solid also has a level base at zero and a 96.08 mm support margin.
- **material_grain_direction**: Long fibers run up the sides, short end grain crosses the lip and the inset floor and underside have transverse grain. At Z 11.5, 47.1, 100.2, 129.6 and 142.3 all 24 outer divisions were darker than their stave centers on both levels. The metallic mask stays on the hoops.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Tapered staved shell including 24 stave divisions | PASS |
| 0b | Double bevel and rim end grain | PASS |
| 0c | Upper and lower metal hoops | PASS |
| 0d | Inset floor and interior fillet | PASS |
| 0e | Annular foot and recessed underside | PASS |
| proxy | Octagonal solid collider | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0a to 0b | rim closure | PASS | At Z 143.6 radii 104 and 114 give a 10 mm rim. Bevels turn into a 7 mm crown between radii 105.6 and 112.6 at Z 145. All stave seams continue over the crown. |
| J02 | 0a to 0c lower | hoop seat | PASS | Z 19 to 29. The lower return steps from radius 106 to 107.4 and the top returns from 108 to 106.6. No visible gap, misplaced metal or separate back face. |
| J03 | 0a to 0c upper | hoop seat | PASS | Z 113 to 123. Both radial steps measure 1.4, from 111.8 to 113.2 below and 113.82 to 112.42 above. Both levels preserve the continuous ring. |
| J04 | 0a to 0d | inner bottom turn | PASS | The floor extends to radius 92 at Z 14 then rises via radius 95 at Z 14.5 to 96.2 at Z 16.5. Both levels retain a continuous wood boundary. |
| J05 | 0d to 0e | floor and foot | PASS | The underside is 4 mm above ground under the central plate. The return through radius 95 at Z 3 reaches the annulus at radii 96 to 104. No unsupported insert or central protrusion. |
| J06 | 0e to proxy | static floor seating | PASS | The eight floor vertices lie at radius 104. In directions halfway between them the base reaches 96.083 mm, still within the full foot annulus. All sectors seat at the same height. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

Smoothed the growth rings and reduced roughness variation in the wood without removing the radial stave joints. Increased occlusion samples to suppress noise on the interior and floor.
