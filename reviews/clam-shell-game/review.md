# Independent Adversarial 3D Review — `clam-shell-game`

- **Final Verdict**: **PASS** (Round 5)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T16:29:13+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: Two shallow Japanese ceramic sake cups with gold bands and different painted landscape motifs inside, one with pines and one with a red building.
- **Summary**: The pair is stable and has two different painted interiors, but the first view reads as sake cups. The smooth high edge and the pattern centered under each base give both halves the appearance of turned bowls. The overhead outline alone suggests the intended shells.

### Structural Review

- **fastening**: These are two separate pieces placed open side up. Each bowl, lip and underside forms one continuous closed volume. No fastener or connecting hinge is expected between the displayed halves.
- **load_path**: The thin lip thickens toward the bowl floor. The underside flattens into a separate bearing area on each half. Neither side relies on its neighbor to remain upright.
- **stability**: The two full-size bearing areas each measure 121.84 square mm and coincide with the actual collision footprints. At lower detail the contact area is 120.85 square mm and the maximum difference between the footprint boundaries is 0.087 mm. Uniform-density centers project at least 4.46 mm inside the respective support polygons at both levels.
- **material_grain_direction**: The metallic gold bands follow the inner lips, and the two painted scenes stay inside the borders. The exterior has fine ridges and soft alternating bands, but their shared center on the bottom makes them read like marks on turned pottery. Neither half shows a localized raised hinge end from which the exterior bands spread.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Left painted interior | The pine tree and bridge remain legible from above. The floor at X -35, Z 0 mm is 2.388 mm thick. |
| P02 | Left rim and high edge | The rolled edge has finite thickness and no break in the perimeter. There is no localized hinge shoulder at its high end. |
| P03 | Left exterior | The growth pattern forms concentric rings around the center of the flattened underside. The exterior and the painted bowl do not cross. |
| P04 | Left bearing surface | Flat closed bottom at Y 0 mm with 28 boundary points at full resolution, 20 at lower detail. |
| P05 | Left collision assembly | One center and 14 closed radial sectors together describe the underside and peripheral walls. The opening remains clear. |
| P06 | Right painted interior | The pavilion and blossoms remain legible from above. The floor at X 35, Z 0 mm is 2.388 mm thick. |
| P07 | Right rim and high edge | The rolled edge has finite thickness and no break in the perimeter. There is no localized hinge shoulder at its high end. |
| P08 | Right exterior | The growth pattern forms concentric rings around the center of the flattened underside. The exterior and the painted bowl do not cross. |
| P09 | Right bearing surface | Flat closed bottom at Y 0 mm with 28 boundary points at full resolution, 20 at lower detail. |
| P10 | Right collision assembly | One center and 14 closed radial sectors together describe the underside and peripheral walls. The opening remains clear. |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Left inner face to outer face | Lip closure | Continuous | All angular sections remain connected. The smallest sampled separations between outer and inner wall profiles at the lip are 0.440 mm at full resolution and 0.444 mm at lower detail. |
| J02 | Left wall to floor | Integral transition | Continuous | The side wall turns into the solid floor at X -35 mm. The center section is closed, and there are no overlaid or detached caps. |
| J03 | Left underside to ground | Distributed support | Seated | The full mesh and collision mesh contact the plane at Y 0 mm over 121.84 square mm each. The lower-detail surface also reaches Y 0 mm over an area, with no low protrusions. |
| J04 | Left collision center to sectors | Continuous support | Continuous | Each of the 14 sectors shares four vertex positions with the center and six with its next neighbor. All sectors end at or above the bearing plane. |
| J05 | Right inner face to outer face | Lip closure | Continuous | All angular sections remain connected. The smallest sampled separations between outer and inner wall profiles at the lip are 0.440 mm at full resolution and 0.444 mm at lower detail. |
| J06 | Right wall to floor | Integral transition | Continuous | The side wall turns into the solid floor at X 35 mm. The center section is closed, and there are no overlaid or detached caps. |
| J07 | Right underside to ground | Distributed support | Seated | The full mesh and collision mesh contact the plane at Y 0 mm over 121.84 square mm each. The lower-detail surface also reaches Y 0 mm over an area, with no low protrusions. |
| J08 | Right collision center to sectors | Continuous support | Continuous | Each of the 14 sectors shares four vertex positions with the center and six with its next neighbor. All sectors end at or above the bearing plane. |
| J09 | Left half to right half | Separate display pieces | Separated | The closest X extents leave 5.01 mm clear at full resolution and 5.80 mm at lower detail. The two shapes are mirror images about X 0. |

### Findings

- **F01 [S2]** — `Both valves, especially the high end of the rim and the exterior growth pattern in the full and lower-detail meshes.`
  - *Observed*: The first view suggested two sake cups. The entire upper lip on each full mesh follows a single tilted plane within 0.000002 mm. The high end has the same smooth transition as the rest of the edge. The underside bands circle the center of the flat base. The close profile, underside and clay views show no raised beak or short shoulder at the hinge end.
  - *Impact*: The painted scenes establish a Japanese decorative theme, but from the front and side the two halves still read as tableware. Even the underside reinforces this reading. The missing shell features make the matching game difficult to identify at normal viewing angles.
  - *Fix*: Shape a small raised beak and short hinge shoulder near the high edge of each valve, mirrored across the pair. Let the exterior bands spread out from that area toward the wide edge. Preserve the painted interiors, usable wall thickness and flat supports. Check the front, oblique and underside views at both detail levels.

## Round 3 — REJECT

- **Reviewed At**: `2026-12-26T16:39:07+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: Two painted clam shells for a Japanese matching game. Each has a pointed hinge end, a gold inner band and a different landscape inside.
- **Summary**: The paired valves now read as painted shells. Both retain a distinct beak and a change of slope on either side of the hinge. The full mesh and the two companion FBX files use different depth origins. This moves the contact patch of each valve and shifts the silhouette when changing detail levels.

### Structural Review

- **fastening**: Each valve consists of one closed shell. The outer face turns over the lip into the gilded interior, including at the pointed end. Both paintings follow the inner wall. No separate panels, pins or physical hinge connect the two loose game pieces.
- **load_path**: The rim and raised shoulder carry through the curved side into the thickened centre and its flattened oval seat. All 28 radial profiles on each full valve and all 20 on each reduced valve have positive wall separation. The two meshes stay apart by at least 5.01 mm across the set.
- **stability**: At Y = 0 the full mesh has a 121.749 mm² seat on each side. The reduced seat covers 120.688 mm². Assuming uniform material density, the projected centre of mass lies 4.60 mm inside each full FBX seat, at least 4.57 mm inside the GLB seats and 4.76 mm inside the reduced seats. All pieces rest individually on the same plane. The collider seats are displaced in depth.
- **material_grain_direction**: The pale outer surface carries curved growth marks crossed by finer streaks toward the raised hinge. On the inside a gold band follows the changing rim height. The left scene contains a pine and bridge, the right a roof and blossom tree. Both shorelines remain legible at the reduced resolution. Exterior face samples have a median metallic value of 0, with peaks of 182 out of 255 on the gilded interior.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Left outer valve and seat | Continuous underside with a flat oval bearing area, a curved flank and no exposed edges. |
| P02 | Left hinge and shoulders | A raised point stands 2.59 mm above the plane extended from the broad outer lip at both detail levels. Both flanks fall away from the tip. |
| P03 | Left rim and inner wall | The gold band and narrow pale lip continue through the point. The bowl has an open mouth, a closed floor and an interior surface visible with back faces culled. |
| P04 | Left painted scene | The pine, bridge and water stay inside the border in all three exports. |
| P05 | Left collision base and fourteen wall sectors | Fifteen closed solids meet at their boundaries and reach the floor. The floor outline is translated relative to the full mesh as detailed in F01. |
| P06 | Right outer valve and seat | Continuous underside with a flat oval bearing area, a curved flank and no exposed edges. |
| P07 | Right hinge and shoulders | A raised point stands 2.59 mm above the plane extended from the broad outer lip at both detail levels. Both flanks fall away from the tip. |
| P08 | Right rim and inner wall | The gold band and narrow pale lip continue through the point. The bowl has an open mouth, a closed floor and an interior surface visible with back faces culled. |
| P09 | Right painted scene | The roof, blossoms and water remain on the inner surface in all three exports. |
| P10 | Right collision base and fourteen wall sectors | Fifteen closed solids meet at their boundaries and reach the floor. The floor outline is translated relative to the full mesh as detailed in F01. |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Left hinge to shoulders | Continuous shell | Continuous | The outer rim departs from its best fit plane by 2.77 mm at both levels. The crest passes into the adjacent shoulders without a separate wedge or a split. |
| J02 | Left outer wall to inner wall | Rolled lip | Continuous | The smallest projected separation between the outer and inner profiles at the lip is 0.467 mm at full detail and 0.466 mm at reduced detail. No profile crosses the opposing wall. |
| J03 | Left inner wall to bearing surface | Thickened shell floor | Continuous | The centre floor is 2.388 mm above the supporting face in both FBX exports. The centre and perimeter are closed. |
| J04 | Left painting and gold border to inner wall | Surface decoration | Mapped | The finish is carried by the inner wall and has no separate floating or overlapping faces. |
| J05 | Left valve to tabletop | Direct support | Seated | The full mesh and GLB each have 28 floor triangles around the centre. The reduced mesh has 20. All touch Y = 0, with no vertex below this plane. |
| J06 | Left collision base to wall sectors | Continuous collision coverage | Continuous | All fourteen sectors share four vertices with the centre and six with the next sector, including the last to first connection. All contact the floor. |
| J07 | Left collision seat to visible seat | Same placement for all exports | Offset in depth | The collision floor centroid is at Z = 0.05627 mm. The full seat centroid is at 2.06543 mm and the reduced seat centroid is at 0.05598 mm. Only 93.255 mm² of the full seat lies on the collision seat. |
| J08 | Right hinge to shoulders | Continuous shell | Continuous | The outer rim departs from its best fit plane by 2.77 mm at both levels. The crest passes into the adjacent shoulders without a separate wedge or a split. |
| J09 | Right outer wall to inner wall | Rolled lip | Continuous | The smallest projected separation between the outer and inner profiles at the lip is 0.467 mm at full detail and 0.466 mm at reduced detail. No profile crosses the opposing wall. |
| J10 | Right inner wall to bearing surface | Thickened shell floor | Continuous | The centre floor is 2.388 mm above the supporting face in both FBX exports. The centre and perimeter are closed. |
| J11 | Right painting and gold border to inner wall | Surface decoration | Mapped | The finish is carried by the inner wall and has no separate floating or overlapping faces. |
| J12 | Right valve to tabletop | Direct support | Seated | The full mesh and GLB each have 28 floor triangles around the centre. The reduced mesh has 20. All touch Y = 0, with no vertex below this plane. |
| J13 | Right collision base to wall sectors | Continuous collision coverage | Continuous | All fourteen sectors share four vertices with the centre and six with the next sector, including the last to first connection. All contact the floor. |
| J14 | Right collision seat to visible seat | Same placement for all exports | Offset in depth | The collision floor centroid is at Z = 0.05627 mm. The full seat centroid is at 2.06543 mm and the reduced seat centroid is at 0.05598 mm. Only 93.255 mm² of the full seat lies on the collision seat. |
| J15 | Left and right valves | Separate resting pieces | Clear | Their mirrored contours remain clear across the centre gap of 5.01 mm at full detail and 5.80 mm at reduced detail. |

### Findings

- **F01 [S2]** — `Both valves in clam-shell-game_lod1.fbx and all thirty solids in clam-shell-game_collider.fbx`
  - *Observed*: With the same origin the full FBX and GLB span Z = -26.50915 to +26.50915 mm. LOD1 and the collider span -28.51831 to +24.50000 mm. The corresponding outer hinge tips move by -2.00915 mm along Z. A union of the triangles on Y = 0 shows the same displacement on each collision seat.
  - *Impact*: Changing detail levels moves both shells across the tabletop by 3.8 percent of their depth. Each collision seat extends 28.494 mm² beyond the visible full seat and misses the same area at the opposite edge. This affects placement near an edge and contact with nearby objects.
  - *Fix*: Apply the full mesh depth offset to the reduced vertices and every collision solid before export, keeping the existing floor height and common origin. Check the two tip positions and overlay the floor triangles at a fixed transform. Both full seats should coincide with the collision seats and the reduced seats should differ only by the coarser contour.

## Round 5 — PASS

- **Reviewed At**: `2026-12-26T16:46:35+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A pair of painted clam shells for a matching game. The raised pointed hinge and shoulders distinguish them from small dishes. Each shell has a gold border and a different scene inside.
- **Summary**: Both pieces have the pointed hinge, sloping shoulders and broad curved edge of painted clam shells. The matching outer tips and floor outlines now stay in place across the full mesh, reduced mesh and collision geometry. Both interior scenes remain distinct in the reduced mesh.

### Structural Review

- **fastening**: The two valves are separate game pieces. Each forms one closed solid from the flattened underside around the outer flank and lip to the inner painting. The hinge is part of the shell outline. The decoration follows the shell surface, with no protruding panels or loose trim.
- **load_path**: Each raised hinge blends into both shoulders. From there the curved walls carry down to an oval bearing surface. All 28 radial sections per valve at each detail level show positive wall separation. The centre is 2.388 mm thick, and the clear distance between the two shells is 5.011 mm.
- **stability**: All floor triangles lie at Y = 0 and no vertex falls below the plane. Each visible and collision footprint covers 121.74856 square millimetres. Assuming uniform density, the projected centres of mass lie 4.605 mm inside the two full FBX outlines, 4.575 and 4.629 mm inside the GLB outlines and 4.760 mm inside the two reduced outlines.
- **material_grain_direction**: The pale exterior has curved growth marks and finer lines that spread away from the hinge. On the inside, the gold border narrows and rises toward the hinge. The metallic channel has a median of zero on the outside and peaks at 182 out of 255 on the inner gilding. The pine, bridge, roof and blossoms follow the inner wall without seams crossing them.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Left valve and seat | The curved outer surface broadens into a continuous flat contact area. The bearing perimeter keeps all 28 points at both levels. |
| P02 | Left hinge and shoulders | Two changes of slope flank the raised beak. The high point is offset from the centre and gives the shell a distinct profile from above and behind. |
| P03 | Left lip and cavity | The inner wall turns over the edge to meet the outer surface. The gold band and pale border continue around the point. The bowl remains open and the floor remains closed. |
| P04 | Left painted interior | Pine branches and a red bridge retain their placement against the blue water in both detail levels and the GLB. |
| P05 | Left collision base and fourteen wall sectors | All fifteen solids are closed. Their combined floor triangles reproduce the visible bearing outline and their outer hinge tip coincides with the shell tip. |
| P06 | Right valve and seat | The curved outer surface broadens into a continuous flat contact area. The bearing perimeter keeps all 28 points at both levels. |
| P07 | Right hinge and shoulders | Two changes of slope flank the raised beak. The high point is offset from the centre and gives the shell a distinct profile from above and behind. |
| P08 | Right lip and cavity | The inner wall turns over the edge to meet the outer surface. The gold band and pale border continue around the point. The bowl remains open and the floor remains closed. |
| P09 | Right painted interior | The dark roof, red bays, blossom tree and blue water are visible in both detail levels and the GLB. |
| P10 | Right collision base and fourteen wall sectors | All fifteen solids are closed. Their combined floor triangles reproduce the visible bearing outline and their outer hinge tip coincides with the shell tip. |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Left hinge to shoulders | One continuous ridge | Continuous | The outer tip rises 2.586 mm above the plane extended from the broad lip. At both detail levels the outer ring departs from its overall best fit plane by up to 2.769 mm. Both shoulders flow into the point. |
| J02 | Left outer flank to inner wall | Continuous edge | Continuous | All 28 projected radial profiles have a lip separation of at least 0.466 mm in both meshes. Below the lip the smallest measured separation is 0.546 mm at full detail and 0.533 mm at reduced detail. |
| J03 | Left inner wall to bearing surface | Thickened floor | Continuous | The inner surface closes at 2.388 mm above the centre of the flat seat at both levels. The side wall meets this floor without a gap or crossing. |
| J04 | Left painting and gilding to inner wall | Surface finish | Mapped | The coloured scene and border share the wall geometry. Close projections from the inner and outer sides show no image on the wrong face. |
| J05 | Left shell to tabletop | Direct support | Seated | Twenty-eight floor triangles form the same oval in both FBX meshes and the GLB. The projected centre of mass falls within this area in all three meshes. |
| J06 | Left collision base to wall sectors | Unbroken collision coverage | Continuous | Each of the fourteen sectors shares four vertices with the central solid and six with the following sector, including the return to the first. The base and every sector meet the ground plane. |
| J07 | Left collision seat to visible seat | Common floor outline | Aligned | The union of 26 collision floor triangles matches all 28 visible floor triangles in area and perimeter. Their centroids coincide at X = -35.02289 mm and Z = 2.06543 mm. The maximum outline distance is 0 mm. |
| J08 | Left hinge across detail levels and collision mesh | Fixed outer tip | Aligned | The outer tip stays at (-38.06859, 28.99494, -26.50915) mm in both detail levels, the GLB and the collision solids. The depth offset is zero. |
| J09 | Right hinge to shoulders | One continuous ridge | Continuous | The outer tip rises 2.586 mm above the plane extended from the broad lip. At both detail levels the outer ring departs from its overall best fit plane by up to 2.769 mm. Both shoulders flow into the point. |
| J10 | Right outer flank to inner wall | Continuous edge | Continuous | All 28 projected radial profiles have a lip separation of at least 0.466 mm in both meshes. Below the lip the smallest measured separation is 0.546 mm at full detail and 0.533 mm at reduced detail. |
| J11 | Right inner wall to bearing surface | Thickened floor | Continuous | The inner surface closes at 2.388 mm above the centre of the flat seat at both levels. The side wall meets this floor without a gap or crossing. |
| J12 | Right painting and gilding to inner wall | Surface finish | Mapped | The coloured scene and border share the wall geometry. Close projections from the inner and outer sides show no image on the wrong face. |
| J13 | Right shell to tabletop | Direct support | Seated | Twenty-eight floor triangles form the same oval in both FBX meshes and the GLB. The projected centre of mass falls within this area in all three meshes. |
| J14 | Right collision base to wall sectors | Unbroken collision coverage | Continuous | Each of the fourteen sectors shares four vertices with the central solid and six with the following sector, including the return to the first. The base and every sector meet the ground plane. |
| J15 | Right collision seat to visible seat | Common floor outline | Aligned | The union of 26 collision floor triangles matches all 28 visible floor triangles in area and perimeter. Their centroids coincide at X = +35.02289 mm and Z = 2.06543 mm. The maximum outline distance is 0 mm. |
| J16 | Right hinge across detail levels and collision mesh | Fixed outer tip | Aligned | The outer tip stays at (+38.06859, 28.99494, -26.50915) mm in both detail levels, the GLB and the collision solids. The depth offset is zero. |
| J17 | Left and right shells | Separate pieces | Clear | The mirrored outlines retain a 5.011 mm gap through the closest approach. No supporting joint is required between the pieces. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

殻頂と両肩に起伏をつけ、殻頂から成長線が広がるように変更した。殻の中心と接地部分の分割数を両LODとコライダーで揃えた。
