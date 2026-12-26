# Independent Adversarial 3D Review — `calligraphy-inkstone`

- **Final Verdict**: **PASS** (Round 3)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T01:54:05.636667+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A rectangular black calligraphy inkstone with a long shallow rubbing surface sloping into a deeper reservoir at one end.
- **Summary**: A gently inclined bed feeds the open, deeper well. The 146 by 76 by 23 mm stone remains a single closed solid in both 1,004-triangle exports and the 672-triangle LOD1. Direct checks found no self-crossings, inconsistent edge directions, inward faces or open edges. Both UV sets are in range with no zero-area triangles or positive-area overlaps, including both FBX diagonal choices.

### Structural Review

- **fastening**: The underside, rounded sides, raised lip, rubbing bed and well form one continuous carved piece. No separate attachment or detached skin appears in the sections.
- **load_path**: The centre of the bed retains 19.83 mm of stone below it. The well retains a 7.70 mm floor and 10.2 mm of side wall at z = 16.7 mm. The base supports both portions directly.
- **stability**: The planar base spans 141.2 by 71.2 mm before the bevel. The projected centre of uniform stone lies 5.88 mm toward the shallow end, 35.60 mm inside the contact hull. The full exports share 24 floor vertices at z = 0. LOD1 reaches 0.0021 mm below that plane, with 12 vertices within 0.005 mm of its lowest point and no visible lift.
- **material_grain_direction**: The stone is matte charcoal with fine low-contrast variation across bed, rim and well. Centreline samples give roughness around 173 of 255, zero metallic and subtle normal variation. The top and oblique views show no cut across the stone grain.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Bearing plane | PASS |
| P002 | Base bevel | PASS |
| P003 | Outer sides and rounded corners | PASS |
| P004 | Raised lip | PASS |
| P005 | Rubbing bed | PASS |
| P006 | Transition slope | PASS |
| P007 | Reservoir floor | PASS |
| P008 | Reservoir walls | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Base / support plane | Seat the slab | PASS | An unbroken flat underside reaches the bearing plane. The ground close-up and measured plate agree. |
| J002 | Base / lower bevel | Protect the bottom edge | PASS | The bevel starts at y = 35.6 mm on the long side, rising 2.3 mm before the straight wall. |
| J003 | Bevel / outer walls | Carry the upper load | PASS | All four corners retain continuous faces from the lower rounding to the lip. The opposite long sides remain parallel. |
| J004 | Outer walls / lip | Contain the recess | PASS | The long outer side reaches y = 38 mm. The crest spans y = 33.1 to 36.5 mm at the transverse section through the well. |
| J005 | Lip / rubbing bed | Retain a shallow recess | PASS | The rounded inner edge drops from z = 23 mm to 20.5 mm at the shallow end. The bed descends another 0.75 mm over 71.8 mm along its centreline. |
| J006 | Bed / transition | Lead into the well | PASS | The slope begins at x = 8 mm and descends through z = 18.8, 16.7 and 11.4 mm. The line at the change of slope in the close-up has no corresponding gap or reversed step. |
| J007 | Transition / reservoir floor | Leave the flow path open | PASS | The centreline descends to z = 7.7 mm at x = 31 mm. The floor runs level through x = 54 mm. The LOD1 centre stays within 0.04 mm of this elevation. |
| J008 | Floor / front wall | Keep the near corner solid | PASS | The floor turns up from y = -19 mm through a curved return into the near wall, with no interior breakthrough. |
| J009 | Floor / back wall | Keep the far corner solid | PASS | The opposite return rises from y = 19 mm to the continuous raised lip. The depth below the crest is 15.3 mm. |
| J010 | Floor / end wall and lip | Close the end of the well | PASS | The far end rises from x = 54 mm to x = 62.8 mm at z = 16.7 mm and joins the inner rim without a hole or cap across the basin. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T02:11:33.264253+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A dark rectangular inkstone with rounded corners, a raised rim, a flat rubbing surface and a deeper well near one end.
- **Summary**: The broad grinding bed slopes into a rounded well beside one short edge. Both longitudinal and transverse cuts show solid stone beneath and around the hollow. All 17 retained files matched their hashes. GLB and FBX have 1,004 triangles each. The 672-triangle LOD keeps the well and the rim. The three exports are closed, outward and free from self-intersections. Both UV channels have zero collapsed triangles and zero overlapping area across the tested triangulations. Only the convex proxy changed.

### Structural Review

- **fastening**: The four outside corners, raised lip, rubbing bed, slope and well share one continuous shell. The angular change at the top of the slope follows the carved transition. There is no inserted plate or detached rim.
- **load_path**: Pressure transfers directly from the gently sloping bed to the broad underside. The well leaves 7.7 mm of stone at its floor, with extra material at the curved wall returns.
- **stability**: The 146 by 76 mm block has 24 coplanar footprint vertices at zero. Its projected volume center has 35.60 mm of clearance to the support boundary. LOD1 ranges from -0.0021 to 23.0019 mm and preserves the flat resting silhouette.
- **material_grain_direction**: Muted, cool dark gray and subtle mottling continue across the exposed edges and recess. Roughness around 174 out of 255 gives a matte stone response. The checker changes scale on the sides without a distracting pattern break in the final material.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Flat underside and lower bevel | PASS |
| P002 | Four outer faces and rounded corners | PASS |
| P003 | Continuous top rim | PASS |
| P004 | Grinding bed | PASS |
| P005 | Descending slope | PASS |
| P006 | Reservoir walls and floor | PASS |
| P007 | Convex collision proxy | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Underside / floor | stable seat | PASS | A 141.2 by 71.2 mm support envelope reaches the floor without a raised corner. |
| J002 | Underside / walls | round over the base | PASS | The underside meets the straight sides through a bevel ending 2.3 mm above the floor. |
| J003 | Walls / rim | contain the bed | PASS | The exterior turns toward a 3.4 mm wide flat rim band at 23 mm along the straight runs. |
| J004 | Rim / bed | contain the shallow end | PASS | The center section steps down from the rounded edge to the 20.5 mm grinding surface. |
| J005 | Bed / slope | feed the reservoir | PASS | The bed drops to 19.75 mm before the steeper roll into the well. There is no uphill obstruction. |
| J006 | Slope / well floor | catch liquid | PASS | The centerline descends through heights 16.7, 11.4 and 8.15 mm to a 7.7 mm floor. |
| J007 | Well / outer walls | retain thickness | PASS | At x=40 mm, the inner sides at height 16.7 mm are 10.2 mm inside the outside planes. Both cuts show intact returns. |
| J008 | Proxy / floor and body | approximate exterior | PASS | The closed 32-vertex, 60-triangle convex mesh spans 0 to 23 mm and covers 95.4 percent of the support hull. Its floor outline is within 3.44 mm of the visual support. It bridges the well and trims the outer corners, with up to 4.96 mm of measured inset against a side plane. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T02:39:10.147654+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A dark rectangular inkstone with rounded corners, a broad rubbing surface and a deeper ink well at one end.
- **Summary**: The solid black inkstone retains a flat base, a shallow grinding bed and a smoothly recessed end well across all three exports. Measurements give 146 by 76 by 23 mm, 1,004 triangles in GLB and FBX and 672 in LOD1. The mesh has one outward-facing closed component. Neither UV set has a collapsed or overlapping triangle, including both triangulations of the FBX faces. The six raw views and six previews show a restrained matte finish, rounded lip and clean underside. The 60-triangle convex collider approximates the outside of the slab. Its top spans the internal recess.

### Structural Review

- **fastening**: The bottom, sidewalls, lip, grinding bed and well form a single carved piece. The central section leaves 7.7 mm of stone below the deepest surface and a 3.4 mm wide flat crest inside each exterior bevel.
- **load_path**: The bed drops from 20.5 to 19.75 mm over the broad grinding area. The well descends through a continuous shoulder into the solid slab. The perimeter and the stone beneath the well transfer loads to the flat underside.
- **stability**: The projected volume centroid is 5.88 mm toward the thick end, with 35.6 mm of edge clearance. The exterior proxy shares the floor plane and 95.4 percent footprint intersection over union. Its flat top covers the 15.3 mm deep well, so this is an exterior collision approximation.
- **material_grain_direction**: The slate has fine low-contrast mottling, broad diffuse highlights and nonmetallic roughness. No directional grain is needed. The interior remains darker at the cove with the same tone across the rim and exterior.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Flat underside | PASS |
| P002 | Rounded lower bevel | PASS |
| P003 | Four sidewalls and corner radii | PASS |
| P004 | Raised rim | PASS |
| P005 | Grinding bed | PASS |
| P006 | Slope into the well | PASS |
| P007 | Well floor and inner walls | PASS |
| P008 | Exterior slab collider | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Underside / ground | bear | PASS | The 24 lower perimeter vertices sit at zero. The reduced mesh keeps the same plane to within 0.001 mm. |
| J002 | Bottom / sidewalls | support | PASS | The lower bevel rolls through a 2.3 mm rise into the four full-height walls. |
| J003 | front left corner / adjacent walls | turn | PASS | The rounded corner is closed across the vertical face, crest and underside without a split or doubled surface. |
| J004 | front right corner / adjacent walls | turn | PASS | The rounded corner is closed across the vertical face, crest and underside without a split or doubled surface. |
| J005 | rear left corner / adjacent walls | turn | PASS | The rounded corner is closed across the vertical face, crest and underside without a split or doubled surface. |
| J006 | rear right corner / adjacent walls | turn | PASS | The rounded corner is closed across the vertical face, crest and underside without a split or doubled surface. |
| J007 | Sidewalls / raised rim | contain | PASS | The walls begin rounding over at 21.5 mm and meet the 23 mm crest. |
| J008 | Rim / grinding bed | recess | PASS | The lip returns to the bed via a short inner bevel. Both side edges continue to the well. |
| J009 | Bed / entrance slope | drain | PASS | The surface descends through 18.8, 16.7 and 11.4 mm with no raised barrier. |
| J010 | Slope / well floor | blend | PASS | The centerline levels at 7.7 mm from x=31 to 54 mm. LOD1 retains about 7.73 mm. |
| J011 | Well floor / end and sidewalls | contain | PASS | The transverse cut at x=44 mm shows about 38 mm of flat bottom and mirrored curved transitions into solid walls. |
| J012 | Exterior proxy / slab | approximate outer body | PASS | The collision mesh is closed and convex. Both horizontal half-extents are 0.78 mm inside the visual extremes and both reach 23 mm in height. The proxy provides exterior contact only. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
