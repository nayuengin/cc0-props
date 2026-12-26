# Independent Adversarial 3D Review — `bowling-pin`

- **Final Verdict**: **PASS** (Round 5)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T01:07:11.810738+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=3`, `S3=0`
- **Blind Identification**: A single upright bowling pin with an off-white body, two red neck stripes and a dark ring at the foot.
- **Summary**: The pin is recognizable and mechanically coherent. The GLB has one connected solid, 994 distinct positions, 1984 triangles and two UV sets. Reimported FBX and GLB preserve the 122 by 122 by 381 mm envelope. The 1328-triangle LOD1 changes the upper stripe. Visible paint steps and a missing bearing-rim close-up also block acceptance.

### Structural Review

- **fastening**: The continuous solid carries painted bands and a dark heel finish. It needs no separate hardware. The underside has a modeled recess.
- **load_path**: Vertical load passes from the solid crown through the narrow neck, flared body and heel onto the annulus. The center is clear of the ground.
- **stability**: The signed-volume centroid of the GLB is on the axis at approximately Z 150.16 mm. Its projection is 27.37 mm inside the support hull of the exact ground vertices. This is a static uniform-density estimate.
- **material_grain_direction**: The glossy off-white coating has no exposed grain. The paint runs circumferentially and the darker heel is distinct. Stripe edge quality and LOD continuity fail the close-up check.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Tenpin | FAIL F1, F2, F3 |
| P002 | Crown | PASS |
| P003 | Neck and shoulders | PASS |
| P004 | Lower painted band | FAIL F2 |
| P005 | Upper painted band | FAIL F2, F3 |
| P006 | Belly and tapered heel | PASS |
| P007 | Bearing rim and underside recess | UNVERIFIED F1 |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Crown / neck | Transition through solid profile | PASS | The head and neck share continuous loops. The neck radius reaches 24.8 mm and the section stays solid. |
| J002 | Neck / lower painted band | Flush painted finish | FAIL F2 | The band lies in the surface texture without a raised shell. Both stripe edges show stair steps. |
| J003 | Neck / upper painted band | Flush painted finish preserved across detail levels | FAIL F2, F3 | No floating decal. The upper boundary changes height around the LOD1 neck and the full mesh has stepped paint edges. |
| J004 | Neck / belly | Transfer loads through shoulders | PASS | The shoulders continue into the 61 mm radius belly. No disconnected components or cut-through. |
| J005 | Belly / bearing rim | Seat foot continuously | PASS | The heel and dark foot are part of one closed mesh. The rim flares outward from radius 27.5 mm at the floor to 28.7 mm at Z 0.6 mm. |
| J006 | Bearing rim / floor | Stand on an annular contact | PASS | Two 32-point rings at radii 22.2 and 27.5 mm share Z 0. No full-detail vertex lies below the floor. |
| J007 | Bearing rim / central relief | Raise the center off the ground and finish the inner bevel | UNVERIFIED F1 | The central underside is raised 2.6 mm. The geometric bevel is present. The dedicated macro does not show its final surface. |

### Findings

- **F1 [S2]** — `Macro 2, bearing rim, top right of 04_closeup_joints.png`
  - *Observed*: The 640 by 480 inspection tile contains only a gray field. RGB values span 145 to 156. The multiview underside is too distant to resolve the rim surface. The GLB allows the dimensions to be checked but the close-up does not show the underside finish.
  - *Impact*: The bearing edge and recessed bottom cannot be inspected under the final material at close range.
  - *Fix*: Hide the floor for a low oblique underside view, frame the full contact annulus, and confirm the central relief and outer bevel are legible after capture. Keep a separate floor-contact view.
- **F2 [S2]** — `Both painted bands on the neck, macro 3`
  - *Observed*: All four stripe edges have distinct stair steps and notches, particularly on the right side of the upper stripe and along the bottom of the lower stripe. Bilinear albedo sampling at 0.1 mm height and 0.5 degree angular intervals shows about 0.3 to 0.4 mm of axial variation at the boundaries in the exported GLB and full FBX.
  - *Impact*: The high contrast stripe edges look chipped against a smooth glossy surface even though the neck geometry remains circular.
  - *Fix*: Align the band boundaries to straight UV rows or use accurately filtered coverage at the paint edge. Recheck each edge around the full circumference in the exported maps and the same macro.
- **F3 [S2]** — `Upper stripe in the center LOD1 tile of 06_export_reimport_compare.png`
  - *Observed*: The top edge dips visibly in LOD1. Sampling the exported FBX UVs against the albedo at half-degree intervals and 0.1 mm height steps gives a top edge at 283.2 to 285.3 mm in LOD1 versus 284.9 to 285.3 mm in the full mesh. The stripe narrows to 9.9 mm versus a minimum of 11.4 mm at full detail. Both quad diagonal choices reproduce the dip.
  - *Impact*: The stripe changes shape at the detail transition. The notch remains visible in the reduced comparison image.
  - *Fix*: Retain the band support rings and their UV positions during reduction, or reproject the simplified neck onto the original paint coordinates. Compare the two bands in matched reimports.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-26T01:13:40.005566+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=3`, `S3=0`
- **Blind Identification**: A white bowling pin with a rounded crown, twin red bands around the neck and a dark bottom edge.
- **Summary**: The pin is recognizable. The bearing rim and its actual recessed center are now legible. Full FBX and GLB have 1984 triangles and LOD1 has 1328. All retain the 122 by 122 by 381 mm envelope and two UV sets. A long dark seam, blurred paint and a residual LOD1 stripe dip block acceptance.

### Structural Review

- **fastening**: The closed body and foot are a single connected solid. No independent fitting or protruding paint layer is needed.
- **load_path**: The crown loads the neck and broad belly, which bear on the annular foot. The centered relief clears the ground.
- **stability**: The signed-volume centroid is on axis at Z 150.16 mm. Its projection lies 27.37 mm inside the convex hull of the 64 exact support vertices. This is a static uniform-density estimate.
- **material_grain_direction**: The off-white gloss has no visible grain. Both painted stripes have overly broad transitions. A dark rear seam cuts through the continuous coating.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Tenpin | FAIL F1, F2, F3 |
| P002 | Upper crown | PASS |
| P003 | Rear surface from heel to head | FAIL F1 |
| P004 | Lower stripe | FAIL F1, F2 |
| P005 | Upper stripe | FAIL F1, F2, F3 |
| P006 | Support ring and recessed center | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Crown / neck | Maintain solid curvature | PASS | The rounded head and 24.8 mm minimum-radius neck share a continuous solid section. |
| J002 | Rear UV seam / continuous outer wall | Carry the finish around the back | FAIL F1 | There is no open geometric edge. The oversized U range carries the edge of the cylindrical island into black texels. |
| J003 | Neck / lower stripe | Keep the painted edge flush and clearly defined | FAIL F1, F2 | The band is in the surface color. Its top blends across about half the stripe width and the back seam interrupts its color. |
| J004 | Neck / upper stripe | Keep the paint profile through reduction | FAIL F1, F2, F3 | The circumferential edge is blurred and intersected by the seam. LOD1 shifts the upper boundary downward by up to 1.3 mm elsewhere. |
| J005 | Neck / belly | Carry the head through the shoulder | PASS | The monolithic body widens to a radius of 61 mm at Z 111 mm with a continuous silhouette. |
| J006 | Heel / contact ring | Seat the body on the rim | PASS | Both the floor-level close-up and the oblique underside macro show the transition. The flat annulus is 5.3 mm wide. |
| J007 | Ring / center relief | Raise the center | PASS | The central surface is raised 2.6 mm, with physical inner bevels visible in macro 4 and the section. |
| J008 | Ring / floor | Stand upright | PASS | Two 32-point rings meet the support plane at radii 22.2 and 27.5 mm. There are no full-detail vertices below Z 0. |

### Findings

- **F1 [S2]** — `Back and top views in 02_multiview_sheet.png, extending from the heel past both neck stripes`
  - *Observed*: A thin dark stripe runs almost the entire height of the back and appears radially in the top view. At 101.25 degrees around the vertical axis, 23 positions on the GLB and full FBX span Z 0.6 to 360 mm with U 1.00143754 on one edge of the UV seam. LOD1 has 17 such positions. At Z 111 and 255 mm the wrap samples black pixels along the left texture border. The same positions on the other side of the seam have painted colors.
  - *Impact*: The finish appears split along a visible line through the body and bands. The exported mesh is physically closed.
  - *Fix*: Fit the full cylindrical island and its padding inside the texture, align the seam vertices to the same physical angle and extend matched colors into both gutters. Recheck the back and top in all three exports with repeating sampling.
- **F2 [S2]** — `Paint edges in macro 2 and the four standing views`
  - *Observed*: The edges have broad pink halos, most pronounced above the lower stripe. Away from the back seam, axial sampling in the GLB at 0.1 mm intervals shows green-channel transitions from 63 to 213 over about 6.3 mm at the upper edge of the lower stripe and about 3 mm at the other three edges. The lower stripe itself is about 13 mm wide at mid-contrast.
  - *Impact*: The painted stripes look out of focus. The upper edge of the lower band fades across nearly half its width.
  - *Fix*: Retain the straight UV rows, tighten the paint mask to a narrow antialiased boundary and check the four edges in the same neck macro. Keep a consistent edge profile on both stripes.
- **F3 [S2]** — `Upper stripe in the LOD1 center tile of 06_export_reimport_compare.png`
  - *Observed*: There is a scallop at the upper edge in the reduced mesh. Excluding a 22 degree sector on each side of the rear seam, the full FBX and GLB place the top edge at Z 282.3 mm. LOD1 places it between 281.0 and 282.3 mm. Stripe thickness falls from 10.0 to 10.1 mm in the full model to 8.8 to 10.0 mm in LOD1. Both choices of quad diagonal reproduce the dip.
  - *Impact*: The upper band changes width at the detail transition, independently of the rear seam.
  - *Fix*: Keep the original UV height at neck vertices during simplification or reproject the LOD1 surface to the painted profile. Verify the upper stripe against the full model from front and back.

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T01:19:26.342786+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A freestanding white bowling pin with two red rings around the narrow neck, a round crown and a dark foot.
- **Summary**: The back and top views show an uninterrupted white coat. The four close-ups resolve the foot, painted edges, crown and raised center. Median 10 to 90 percent edge transitions are about 0.6 to 0.7 mm across stripes about 12.7 mm wide. The rear join and both stripe profiles hold through reimport. The 1984-triangle GLB and FBX and the 1328-triangle reduced FBX each measure 122 by 122 by 381 mm to the nearest millimeter. All three form one connected volume with two adjacent triangles per welded edge.

### Structural Review

- **fastening**: The crown, solid neck, belly, heel and foot form one continuous body. The two rings are painted directly onto the neck with no separate shells or floating fittings.
- **load_path**: The crown is carried by a solid neck 49.6 mm across at its tightest point, widening into the belly. The heel transfers its load to the flat annulus, leaving the inner relief clear.
- **stability**: The full geometry has 64 distinct vertices on the ground and none below. The signed-volume centroid is on axis at Z 150.16 mm. Its projection lies 27.37 mm inside the support hull under a uniform-density assumption.
- **material_grain_direction**: A continuous glossy off-white finish, two sharply bounded red bands and a darker foot are visible. There is no exposed directional grain. The seam is unobtrusive and all GLB corner normals agree with their triangle orientation.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Tenpin | PASS |
| P002 | Rounded crown | PASS |
| P003 | Rear surface from foot to crown | PASS |
| P004 | Lower painted stripe | PASS |
| P005 | Upper painted stripe | PASS |
| P006 | Bearing ring and center relief | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Crown / neck | Continue the solid profile | PASS | The crown reaches Z 381 mm. The smooth shoulder feeds into the 24.8 mm minimum-radius neck. Section and normal views show continuous closure. |
| J002 | Rear UV seam / outer wall | Carry the finish across the back | PASS | The paired cylindrical edges sit at U 0.294 and 0.980. At 1200 sample heights, the largest absolute inter-edge color differences were 2, 8 and 8 out of 255. No black border or gap crosses the back or head. |
| J003 | Neck / lower stripe | Keep the first painted ring flush and even | PASS | The lower band starts near Z 245.2 mm. A full turn sampled every 0.5 degree at 0.1 mm height increments gives 12.7 to 12.8 mm width in the GLB and both FBX meshes. |
| J004 | Neck / upper stripe | Preserve the upper paint boundary through reduction | PASS | The band starts near Z 270.2 mm. Its last red sample is at Z 282.8 mm all the way around the GLB and both FBX levels, including both quad diagonal choices. There is no local narrowing. |
| J005 | Neck / belly | Support the head through a continuous shoulder | PASS | The single body widens to a 61 mm radius at Z 111 mm. The section has no separate shell or unsupported inner face. |
| J006 | Heel / bearing ring | Seat the body on its foot | PASS | Macro 1 shows the dark taper meeting the ground. Macro 4 shows a closed annulus. The flat radial bearing width is 5.3 mm. |
| J007 | Ring / center relief | Clear the middle of the footprint | PASS | The central disk stands 2.6 mm above ground. The inside bevels rise through Z 0.45 and 2.1 mm, with no open edge. |
| J008 | Ring / floor | Stand on a level surface | PASS | The full meshes have two 32-point rings at Z 0 mm, radii 22.2 and 27.5 mm. The 24 lowest LOD1 vertices are within 0.003 mm of the plane, including a minimum of -0.00275 mm. This deviation has no visible effect on seating. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 4 — PASS

- **Reviewed At**: `2026-12-26T11:07:30+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A white tenpin bowling pin with two red neck rings, a domed head and a dark base.
- **Summary**: The two red neck bands, high rounded head, heavy lower body and recessed black heel are immediately legible as a bowling pin. The simplified contact now sits flat at the visible base. The reduced display mesh has a 0.002754 mm deviation at its lowest points without a visible change in stance.

### Structural Review

- **fastening**: The domed head, narrow neck, belly and black heel form one continuous closed profile. The paint sits on the neck with no separate strips. The inner heel curves to a sealed recess.
- **load_path**: Load from the crown passes through a solid neck, broad lower body and flared heel to the annular seat. The crown, widest belly and heel are centred on the same vertical axis.
- **stability**: At Z0 the full 32-sided annulus has area 822.220 mm2 and support hull 2360.593 mm2. The full centroid (0,0,150.157) has margin 27.368 mm. LOD1 has four equal minima at -0.00275362 mm and a 1540.499 mm2 support hull with about 19.624 mm margin for its centroid (-0.00036,0.00037,150.114). The convex proxy has a horizontal 2138.998 mm2 patch at Z0.
- **material_grain_direction**: A pale coated surface, two opaque red bands and a dark heel. The coating has no exposed timber grain. Highlights track the light over the crown and belly. The ten-copy comparison in colour and grayscale showed no recurring blotches. The rings remain separate from the rear and at grazing angles.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0 | Integrated recessed heel, rounded body, neck and domed head | PASS |
| 0 surface | Pale coating, two red bands and black protective heel | PASS |
| C0 | Simplified convex collision mesh | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Crown to neck | Join smooth head to narrow section | PASS | Head radius peaks at 36 at Z337. Crown closes at Z381. The solid neck narrows to R24.8 at Z255. No inverted cap, void or separated section. |
| J02 | Neck to belly | Carry the head | PASS | R31.5 at Z215 increases to R50 at Z171 and R61 at Z111. Wire, section and shaded profiles retain the continuous shoulder in both levels. |
| J03 | Red bands to neck | Carry the stripes through the texture seam | PASS | Approximate Z245.05-257.9 and 270.05-282.9. Both encircle the neck, with a roughly 12 mm white separation. No bleed into the crown or dropped sections in LOD1. |
| J04 | Belly to heel | Finish the protective base | PASS | Full profile steps from R32.1 at Z7.8 through R31.2 at 6.8 to R28.7 at 0.6. The coating changes to black near Z7.2 all around. No overlay or unintended protrusion. |
| J05 | Heel to floor | Preserve an annular support | PASS | Flat from radius 22.2 to 27.5 at Z0 with central recess 2.6 mm deep. Reduced heel preserves the opening and four symmetrically spaced minima within 0.003 mm of the support plane. |
| J06 | C0 to heel | Keep the ground contact centred | PASS | Eight vertices at radius 27.5 and Z0, margin 25.407 mm. No lower vertices or tilted base. The octagon is inscribed in the visible full heel. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 5 — PASS

- **Reviewed At**: `2026-12-26T11:47:24+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: Bowling pin with a white lacquer-like finish, twin red neck stripes and a narrow dark foot.
- **Summary**: Recognizable bowling pin with a bottom-heavy profile and a pair of painted stripes. Side, crown, recess, floor and stripe details remain coherent across the two levels. Ten small views, including grayscale and changed lighting, preserve its identity.

### Structural Review

- **fastening**: One solid turned profile from the recessed foot through the shoulders and narrow neck to the rounded head. Both stripes are on the surface. No separate overlapping band faces or unsupported cap.
- **load_path**: At X 0.1 the through-width at Z 337, 255 and 111 is 71.98, 49.58 and 121.98 respectively. The solid shoulder flares into the belly and meets a flared dark foot ending in a 5.3 wide annulus. LOD1 retains 49.12 through the neck on the same cut.
- **stability**: Full mesh centroid Z 150.157 on axis, 27.37 inside the support polygon. The 64 flat triangles at Z 0 cover 822.22 mm2 between radii 22.2 and 27.5. LOD1 minimum Z is -0.00275 at four points replicated every quarter turn. Its centroid moves under 0.001 horizontally. The micrometre-scale deviation does not expose a gap.
- **material_grain_direction**: Uniform glossy coating with fine non-directional variation. No directional timber grain expected across the lacquer. The red paint follows circumference and the foot finish stays dark through the underside recess.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Dark bearing ring and underside recess | PASS |
| 0b | Heel, belly and shoulder | PASS |
| 0c | Neck and two red stripes | PASS |
| 0d | Head and crown | PASS |
| C0 | Convex collision mesh | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0a / floor | Stand on annular foot | PASS | Rays near the axis and radius 24.81 confirm recess and ring at heights 2.60 and 0. LOD1 at the same sample points gives 2.603 and -0.00067. |
| J02 | 0a / 0b | Carry the belly | PASS | Flared wall courses at Z 0.6, 4.2 and 6.8 rise into the finish change. No split or floating dark layer. |
| J03 | 0b / 0c | Narrow to the neck | PASS | Solid uninterrupted profile from radius 50 at Z 171 to 24.8 at 255. Both levels retain a smooth highlight. |
| J04 | 0c / paint | Keep stripes in registration | PASS | The twin annular markings and intervening white remain distinct on front, back and side views of each level. |
| J05 | 0c / 0d | Round off the head | PASS | Continuous expansion to radius 36 at Z 337, then successive rings converge at 381. No inverted fan or open pole. |
| J06 | C0 / 0a / floor | Maintain standing height | PASS | Convex octagon and displayed ring share the bottom plane and axis. The proxy ends at the crown height. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

Replaced the overlapping charts with a continuous cylindrical strip and separate end disks. Aligned the red bands and the reduced mesh, adjusted the bottom view, and remade the convex proxy with level support at the foot.
