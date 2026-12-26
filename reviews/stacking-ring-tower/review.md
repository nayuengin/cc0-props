# Independent Adversarial 3D Review — `stacking-ring-tower`

- **Final Verdict**: **PASS** (Round 3)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T04:30:15.971125+00:00`
- **Severity**: `S0=0`, `S1=1`, `S2=0`, `S3=0`
- **Blind Identification**: A wooden stacking toy with four rounded rings decreasing in size from turquoise through green and yellow to red, a wood base and a ball finial.
- **Summary**: The four painted rings sit squarely on real annular seats. A continuous wood head traps every ring, preventing the stacking action. Direct checks of both detail levels confirm the same obstruction. The 2,000-triangle FBX and GLB and 1,200-triangle LOD1 match the 160 by 160 by 194 mm reimports. All three have closed oriented surfaces, outward shading normals, and two UV sets with zero flat or overlapping triangles, including both FBX quad diagonals.

### Structural Review

- **fastening**: The base, center post and finial share edges in a single original FBX shell. Each of the other four shells is a closed ring with a genuine through bore. No cap release or alternate assembly joint exists.
- **load_path**: The red ring bears on yellow, then green and turquoise. Their horizontal annuli transfer weight directly into a 29 mm wood base. The post restrains side travel without intersecting any bore in the resting pose.
- **stability**: At both detail levels the bottom sits at 0 mm. The uniform-density center lies on the axis 59.13 mm above ground. The projected margin to the foot boundary is 73.09 mm at full detail and 71.48 mm on LOD1. The convex collision shell also starts at 0 mm.
- **material_grain_direction**: The exposed wood has pale end grain beneath and curved bands around the base and finial. The four smooth opaque coatings have consistent colors on their rounded shoulders. Mean sampled roughness is about 0.22 on paint and 0.33 on wood. All six 1024-pixel maps agree with the embedded channels and inverse roughness in the smoothness alpha.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Beveled wood base and flat underside | PASS |
| P002 | Center post | PASS |
| P003 | Ball finial and post termination | FAIL |
| P004 | Turquoise ring, bore and radiused outer wall | PASS |
| P005 | Green ring, bore and radiused outer wall | PASS |
| P006 | Yellow ring, bore and radiused outer wall | PASS |
| P007 | Red ring, bore and radiused outer wall | PASS |
| P008 | Tapered convex collision proxy | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Base / floor | support | PASS | The foot spans 148 mm between opposite vertices of its flat bottom and has a broad contact patch at zero height. |
| J002 | Base / guide post | guide | PASS | A continuous 20 mm diameter stem rises from the 29 mm seat, with no floating insert or open seam. |
| J003 | Base / Turquoise | bearing | PASS | At 29 mm the flat faces share about 10716 square mm in the full mesh and 10403 square mm on LOD1. Contact stays on the seat. |
| J004 | Turquoise / post | running clearance | PASS | The bore at heights 29 to 60 mm clears the shaft by 1.5 to 2.1 mm radially at the profile vertices. The minimum radial wall at the flat ends is 47.9 mm. |
| J005 | Turquoise / Green | bearing | PASS | At 60 mm the flat faces share about 7273 square mm in the full mesh and 7061 square mm on LOD1. Contact stays on the seat. |
| J006 | Green / post | running clearance | PASS | The bore at heights 60 to 91 mm clears the shaft by 1.5 to 2.1 mm radially at the profile vertices. The minimum radial wall at the flat ends is 37.9 mm. |
| J007 | Green / Yellow | bearing | PASS | At 91 mm the flat faces share about 4492 square mm in the full mesh and 4361 square mm on LOD1. Contact stays on the seat. |
| J008 | Yellow / post | running clearance | PASS | The bore at heights 91 to 122 mm clears the shaft by 1.5 to 2.1 mm radially at the profile vertices. The minimum radial wall at the flat ends is 27.9 mm. |
| J009 | Yellow / Red | bearing | PASS | At 122 mm the flat faces share about 2329 square mm in the full mesh and 2261 square mm on LOD1. Contact stays on the seat. |
| J010 | Red / post | running clearance | PASS | The bore at heights 122 to 153 mm clears the shaft by 1.5 to 2.1 mm radially at the profile vertices. The minimum radial wall at the flat ends is 17.9 mm. |
| J011 | Guide post / ball | release | FAIL | Unbroken sidewall triangles flare from radius 10 at height 154 to radius 24 at 172 mm. No separable mating surfaces occur in the original FBX indices. |
| J012 | Ball / ring removal path | extraction | FAIL | All four bores are smaller than the fixed ball by at least 23.8 mm in diameter. The red ring cannot move off the stem. |
| J013 | Collision hull / floor and stack | coarse collision | PASS | The closed convex 96-triangle proxy follows the taper over the full 0 to 194 mm height. It rounds over the ring steps and bridges the small neck recess. Its 158 by 150.27 mm lower decagon rests on the same plane as the base. |

### Findings

- **S1-01 [S1]** — `Top of the post, from 154 to 194 mm above the floor`
  - *Observed*: The 20 mm post grows directly into a 48 mm diameter wood ball. Its surface is continuous all the way down to the 160 mm base in both FBX meshes and the GLB. All four ring bores measure 23.0 to 24.2 mm. The top ring ends at 153 mm and encounters the expanding neck after about 2 mm of axial lift.
  - *Impact*: Neither end of the post admits a ring. The stack cannot be assembled from these rigid parts or taken apart to restack the rings.
  - *Fix*: Give the ball a distinct removable joint with a real socket and matching tenon, or round off the exposed post within the narrowest bore. Verify the entire withdrawal path for each ring in both detail levels and refresh the section and reimports.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-26T04:47:03.380063+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A toy stacking tower with turquoise, green, yellow and coral rings, a round wooden base and a ball at the top.
- **Summary**: The four 31 mm rings have through bores, stepped bearing lands and unobstructed paths up the spindle once the knob is lifted. The main FBX pinches the two mating end faces into one vertex. The 1,984 triangle primary meshes and 1,272 triangle LOD1 otherwise agree on a 160 by 160 by 194 mm silhouette. Both UV channels have zero collapsed or overlapping triangles across the exported meshes and both FBX triangulation choices. Corner normals face outward and the six 1024 square maps match the embedded channels and inverse roughness packing.

### Structural Review

- **fastening**: The central post grows out of the plinth. Each ring slides freely. A 20.9 mm wide blind socket descends 16 mm over the 20 mm post. The physical clearances work, but the two discs at the stop share only one control point in the main FBX.
- **load_path**: Gravity loads the flat annuli at 122, 91, 60 and 29 mm in turn. The knob seats directly on the spindle at 170 mm, bypassing the top ring. Both paths end in the flat wood foot.
- **stability**: The floor contact covers 16764.6 square mm in the main mesh and 16428.0 in LOD1. The volume centroid lies on axis at heights of 59.23 and 59.13 mm. Its plan margins are 72.58 and 71.48 mm. The separate convex proxy also meets the floor at zero.
- **material_grain_direction**: Concentric end grain on the base, lengthwise fibers on the post and fine curved figure on the rounded cap contrast with glossier turquoise, lime, yellow and coral paint. Sampled mean roughness codes are 83 on wood and 57 on the rings. None of the surfaces reads as metal. The underside, socket, bevels and four external seams retain distinct contours.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Turned base with a flat underside and two beveled shoulders | PASS |
| P002 | Integral cylindrical spindle | PASS |
| P003 | Ball with a recessed stop and a 2.55 mm radial lip | PASS |
| P004 | Turquoise lower ring, 140 mm | PASS |
| P005 | Lime ring, 120 mm | PASS |
| P006 | Yellow ring, 100 mm | PASS |
| P007 | Coral upper ring, 80 mm | PASS |
| P008 | Separate 96 triangle tapered convex collision mesh | PASS |
| P009 | Primary FBX spindle and socket hub topology | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Plinth / floor | Support the entire stack | PASS | The planar lower face reaches zero across the 148 mm nominal diameter on both levels. |
| J002 | Spindle / plinth | Carry the knob and center the rings | PASS | A continuous root at 29 mm connects the 20 mm rod to the 29 mm thick base. No gap or duplicate root plate appears. |
| J003 | Turquoise ring / plinth | Rest on a flat annulus | PASS | Coincident bearing lands at 29 mm give 10715.94 and 10403.25 square mm of overlap at full and reduced detail. No solid penetration. |
| J004 | Turquoise ring / spindle | Allow axial travel | PASS | The opening widens from radius 11.5 to 12.1 mm between 29 and 60 mm. The narrow end clears the full post polygon by 1.358 mm and LOD1 by 1.449 mm. |
| J005 | Lime ring / turquoise | Rest on a flat annulus | PASS | Coincident bearing lands at 60 mm give 7272.99 and 7060.77 square mm of overlap at full and reduced detail. No solid penetration. |
| J006 | Lime ring / spindle | Allow axial travel | PASS | The opening widens from radius 11.5 to 12.1 mm between 60 and 91 mm. The narrow end clears the full post polygon by 1.358 mm and LOD1 by 1.449 mm. |
| J007 | Yellow ring / lime | Rest on a flat annulus | PASS | Coincident bearing lands at 91 mm give 4491.84 and 4360.77 square mm of overlap at full and reduced detail. No solid penetration. |
| J008 | Yellow ring / spindle | Allow axial travel | PASS | The opening widens from radius 11.5 to 12.1 mm between 91 and 122 mm. The narrow end clears the full post polygon by 1.358 mm and LOD1 by 1.449 mm. |
| J009 | Coral ring / yellow | Rest on a flat annulus | PASS | Coincident bearing lands at 122 mm give 2328.72 and 2260.77 square mm of overlap at full and reduced detail. No solid penetration. |
| J010 | Coral ring / spindle | Allow axial travel | PASS | The opening widens from radius 11.5 to 12.1 mm between 122 and 153 mm. The narrow end clears the full post polygon by 1.358 mm and LOD1 by 1.449 mm. |
| J011 | Ball lip / upper ring | Avoid trapping the upper ring against the lip | PASS | The coral land ends at 153 mm and the lip starts at 154 mm. The 1 mm reveal is clear on both meshes. |
| J012 | Socket wall / post | Guide a removable cap | PASS | The cylindrical return has 16 mm engagement. Minimum aligned side clearance is 0.441 mm at full resolution and 0.435 mm in LOD1. |
| J013 | Socket roof / post end | Provide a separable bearing stop | FAIL | The end bears over 306.15 square mm in the primary meshes and 300.00 in LOD1. The main FBX shares a single non-manifold center between the two discs, preventing clean separation. |
| J014 | Convex hull / assembled stack and floor | Provide a simple grounded envelope | PASS | The hull runs from height 0 to 194 mm and tapers through the rings. Actual foot area is 18341.84 square mm. Front, side and top outline overlaps by union area are 90.96, 92.91 and 93.58 percent. |

### Findings

- **S2-01 [S2]** — `Primary FBX, common center of the spindle end and knob socket roof at 170 mm`
  - *Observed*: Raw polygon indices use control point 129 for two disjoint 16-triangle fans with opposite normals. The two neighbor cycles cover indices 112 to 127 and 130 to 145. The point has a disconnected vertex link even though every edge has two faces. There are six edge-connected shells but only five vertex-connected parts. LOD1 keeps all six separate.
  - *Impact*: The only way to slide a ring off is to lift the knob. Selecting linked vertices also picks up the spindle and base. Moving just the knob faces by the 16 mm withdrawal distance pulls the center of all 16 spindle end triangles into a spike. The fault is hidden in the assembled view.
  - *Fix*: Keep the two seated discs at 170 mm and split control point 129 into independent hubs, one per fan. Preserve that split through primary FBX export. Confirm six components by raw control points and lift the knob clear without moving any spindle vertex.

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T05:03:48.797637+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A stacking ring toy with four graduated turquoise, green, yellow and red rings around a post, a pale wooden base and a round wooden top knob.
- **Summary**: The pale knob sits on the post inside its socket. The 1 mm visible separation from the red ring leaves the ring unloaded by the knob. All four bores clear the shaft and every horizontal bearing has substantial area. The GLB and FBX carry 1,984 triangles and LOD1 carries 1,272. All three keep six closed, outward shells and the same 160 by 160 by 194 mm extents. Both UV sets have zero collapsed or overlapping triangles, including the alternate FBX diagonals. The six 1024 px maps match the embedded texture channels. No blocking defect found in the views, close sections, reimports or convex proxy.

### Structural Review

- **fastening**: The post and plinth are continuous. A 16 mm deep socket drops over the post with at least 0.43 mm radial clearance. Its closed end bears on the post tip. Removing the knob provides an unobstructed upward path for each ring.
- **load_path**: The knob transfers its weight through the post. The red, yellow, green and turquoise rings transfer their weight through successively broader flat annular seats to the same plinth.
- **stability**: The flat footprint measures 16,765 square mm. The uniform density center projects centrally with a 72.58 mm margin, or 71.48 mm at LOD1. The collision hull covers both footprints at the same zero plane.
- **material_grain_direction**: End grain circles the plinth axis on the underside. Side grain wraps the eased plinth and knob, and the exposed spindle shows axial streaks. Colored coats have a tighter highlight than the timber. Close inspection reveals no conspicuous atlas breaks.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Turned base with integral upright | PASS |
| P002 | Socketed wooden knob | PASS |
| P003 | Turquoise lower ring | PASS |
| P004 | Green ring | PASS |
| P005 | Yellow ring | PASS |
| P006 | Red upper ring | PASS |
| P007 | Convex collision hull | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Base / spindle | Continuous neck | PASS | The 20 mm diameter post emerges from the top at 29 mm without an interior overlap or separate cap. |
| J002 | Spindle / knob | Removable socket | PASS | At 170 mm the tip bears on 306.15 square mm inside the knob, or 300.00 at LOD1. The mouth has a 2.55 mm radial rim. |
| J003 | Knob / red ring | Removal clearance | PASS | The mouth begins at 154 mm, one millimeter above the red ring. The gap remains present at both resolutions. |
| J004 | Turquoise ring / spindle | Free sliding bore | PASS | From 29 to 60 mm the projected bore clears the post by at least 1.36 mm to two decimals, or 1.45 mm at LOD1. |
| J005 | Green ring / spindle | Free sliding bore | PASS | From 60 to 91 mm the projected bore clears the post by at least 1.36 mm to two decimals, or 1.45 mm at LOD1. |
| J006 | Yellow ring / spindle | Free sliding bore | PASS | From 91 to 122 mm the projected bore clears the post by at least 1.36 mm to two decimals, or 1.45 mm at LOD1. |
| J007 | Red ring / spindle | Free sliding bore | PASS | From 122 to 153 mm the projected bore clears the post by at least 1.36 mm to two decimals, or 1.45 mm at LOD1. |
| J008 | Base / turquoise ring | Planar load transfer | PASS | At 29 mm both full exports have 10715.94 square mm of shared seat. LOD1 has 10403.25. Rounded shoulders stay clear. |
| J009 | Turquoise / green | Planar load transfer | PASS | At 60 mm both full exports have 7272.99 square mm of shared seat. LOD1 has 7060.77. Rounded shoulders stay clear. |
| J010 | Green / yellow | Planar load transfer | PASS | At 91 mm both full exports have 4491.84 square mm of shared seat. LOD1 has 4360.77. Rounded shoulders stay clear. |
| J011 | Yellow / red | Planar load transfer | PASS | At 122 mm both full exports have 2328.72 square mm of shared seat. LOD1 has 2260.77. Rounded shoulders stay clear. |
| J012 | Base / ground | Flat support | PASS | The whole planar underside contacts the floor at zero. No rim dips below it. |
| J013 | Hull / base and floor | Collision coverage | PASS | The closed 96 triangle hull begins at zero with 18,342 square mm of flat contact and reaches 194 mm. Three projected silhouette overlaps range from 91 to 94 percent, rounded. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

Replaced the integral ball with a socketed cap so all four rings can slide off the post. Separated the two center vertices on the bearing plane to keep joining from welding two closed shells together.
