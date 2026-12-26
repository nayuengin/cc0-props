# Independent Adversarial 3D Review — `spinning-koma`

- **Final Verdict**: **PASS** (Round 4)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T10:57:12+09:00`
- **Severity**: `S0=0`, `S1=1`, `S2=0`, `S3=0`
- **Blind Identification**: A hand-spun wooden toy top with concentric red, ochre, cream and dark green bands, a red spindle and a grey metal point.
- **Summary**: A clear wooden spinning top in the anonymous view. The offset-free profile and termination of the pin survive reduction. The actual visible point rests flat. The separate coarse collision mesh differs from that contact geometry.

### Structural Review

- **fastening**: A single turned shell connects the round handle, crown, belly, shoulder and tip. The exposed pin has a distinct cylindrical edge and annular shoulder. The solid body leaves room for an axial press fit. No hidden pin length can be inferred from this mesh.
- **load_path**: The 11 mm handle transfers twist through its flared root into a 72 mm rim. The continuous taper reaches the shoulder and 5.8 mm pin. The broad rim and central stem can be distinguished without the colored bands.
- **stability**: Full and reduced visible mesh centroids at (0,0,35.56056) under uniform density, radial offset below 1e-12 mm. The flat 4.4 mm end is centered at Z0. Contact area 15.1078/14.9564 mm2 and support margin 2.1894/2.1729 mm. Small static tipping angles 3.52/3.50 degrees suit the narrow pivot. No spin simulation.
- **material_grain_direction**: Irregular rings wrap the turned natural wood. Lacquer has vertical variation and handles the curved rim consistently. Dark local patches on the handle and front band are rougher paint. Ten aligned copies show the same small marks, without a repeating print across a single circumference. Metallic bands and pin remain distinct in greyscale. The glint shifts when relit.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Lower metal pin, rounded transition and contact disc | PASS |
| 0b | Solid wooden taper and shoulder | PASS |
| 0c | Turned belly, lacquer, thin metal borders and stepped color bands | PASS |
| 0d | Crown rings, flared neck, straight spindle and top cap | PASS |
| C | Separate convex collision envelope | FAIL F01 |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0a to floor | Provide a centered bearing | PASS | 32/20 coplanar base triangles with no vertex below the plane in any display mesh. Removing this section would leave the shoulder 8 mm above the surface. |
| J02 | 0a to 0b | Seat the axle | PASS | Radius increases from 2.2 through 2.65 to 2.9 at Z1.1. The pin continues to Z8 with a 1.55 mm annular step out to radius 4.45. Sections cross no air or extra cap. |
| J03 | 0b to 0c | Carry the spinning rim | PASS | Continuous radii from 5.4 at Z8.45 through 24 at Z22.5 to 36 at Z36.5 and 38.7. The concentric bands close across the wrap and there are no floating surface strips. |
| J04 | 0c to 0d | Root the grip and close its end | PASS | Crown radius 6.1 at Z51.9 eases into a 5.5 radius stem from Z52.5 to 72.85. Two final steps close on a radius 4.36 cap at Z74. Both caps inspected from the axis and grazing angles. |
| J05 | C to floor and 0a | Match the pivot contact plane | FAIL F01 | Bottom triangle 32 uses vertices 2,1,0. Only vertex 0 touches a horizontal plane at first contact, 1.931 mm from the visual axis. |

### Findings

- **F01 [S1]** — `spinning-koma_collider.fbx, bottom triangle 32, vertices 2/1/0 at the pin`
  - *Observed*: With the display end on Z0, all three collider base vertices penetrate the plane. Their heights are -0.01532, -0.07365 and -0.61138 mm. The support face is tilted 9.0896 degrees. Its lowest point is 1.931 mm off axis.
  - *Impact*: Placing this upright prop by the collision hull lifts the visible metal foot 0.61138 mm off the floor and leaves one off-center support point. Placing it by the visible foot puts the hull through the floor. This discrepancy is present in the exported geometry without running a simulation.
  - *Fix*: Constrain the convex proxy to a centered planar footprint at Z0 within the 2.2 mm tip radius, retaining vertices on all sides of the axis. Reimport and check the proxy minimum, support polygon and visible tip together at the same origin.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T11:05:50+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A painted wooden spinning top with concentric red, yellow and teal stripes, a red knob and a silver-coloured pin. I recognize this design from my previous inspection.
- **Summary**: The stepped grip, rounded rim, turned wood and short metal pivot read as a spinning top in all three display exports. The collision tip now has a flat centred octagon at the same height as the pin. No lift or off-axis support remains in the upright pose.

### Structural Review

- **fastening**: The spindle flares into the crown. Below the wood the metal shaft meets a full annular shoulder. Both transitions share continuous edge rings. The section is solid. The material break suggests an inserted tip without an exposed joint gap.
- **load_path**: The grip, crown, rim, tapered lower body and short pin share the Z axis. The pin widens away from its flat contact. The shoulder and crown transmit load through solid sections.
- **stability**: The display centroid lies at (0,0,35.56056) in both levels. Full and reduced bottom areas 15.10779 and 14.95642 mm2 have margins 2.18941 and 2.17291 mm. The proxy has a concentric 13.68959 mm2 patch with 2.03253 mm margin. Static upright placement only.
- **material_grain_direction**: Growth bands follow the turned lower profile. The finish shifts from satin wood to gloss lacquer, metallic gold and a cooler scuffed pin. Dark local streaks modulate the paint at the rim and grip. They do not split the bands, open a seam or interrupt the gold line.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0 | Continuous red upper spindle, turned crown and rim, lower wooden body, metal tip and base | PASS |
| 0 surface | Concentric rings, red and teal lacquer, gold stripes and wood grain | PASS |
| C0 | Five-ring convex collision mesh | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Handle to crown | Transfer torque on axis | PASS | Radius 5.5 from Z52.5 to 72.85. Foot blends to R6.1 at Z51.9. Upper end narrows through R5.18 to a flat R4.36 cap. No free rim. |
| J02 | Crown to skirt | Close the turned body | PASS | R36 equator from Z36.5 to 38.7. Continuous concentric sections taper above and below. Same radial levels and ring order at reduced detail. |
| J03 | Lower shoulder to pin | Seat metal tip | PASS | At Z8 the R2.9 shaft meets the R4.45 shoulder over a 1.55 mm radial step. Lower wood then widens to R5.4 at Z8.45. Pin remains centred through both bevels. |
| J04 | Pin to floor | Stand on a small flat pad | PASS | R2.2 at Z0 rises to R2.65 at Z0.38 and R2.9 at 1.1. All 32/20 perimeter vertices and the central cap vertex reach the same plane. |
| J05 | C0 to pin and floor | Preserve axial contact | PASS | All eight bottom vertices at Z0 and R2.2 with centre (0,0). Flat, positive-area contact at zero tilt. No part of the hull falls below the displayed tip. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 3 — REJECT

- **Reviewed At**: `2026-12-26T02:37:46.958263+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=0`
- **Blind Identification**: A painted wooden spinning top with a red handle, yellow and teal stripes and a short grey pivot.
- **Summary**: The 72 by 74 mm top has one closed balanced body, a rounded handle and a centered metal pivot. The full exports have 1,856 triangles and LOD1 has 1,160. The face orientation, intersections and both UV channels passed, including both FBX quad diagonals. Two visible quality issues remain. The convex proxy fills the space needed to approach the handle. Sharp material steps mark the handle, painted bands and lower cone across the previews and reimports.

### Structural Review

- **fastening**: The solid section flares from the 5.8 mm pivot into the lower shoulder and tapers at the top to an 11 mm grip. The pinstripes are surface decoration with no floating geometry.
- **load_path**: The handle, rim, cone and tip share a central axis. Both detail levels carry the solid profile through to the tip without breaks.
- **stability**: The flat 2.2 mm radius tip meets the floor. The geometric centroid projects onto the spin axis with 2.19 mm edge clearance. The collider shares the bottom plane but blocks access beside the handle.
- **material_grain_direction**: The metal and lacquer bands follow the turned shape. The exposed cone has four scalloped steps in brightness and gloss. Hard dark patches break the paint on the grip and across two of the rim colors.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Metal pivot and bearing face | PASS |
| P002 | Lower shoulder | PASS |
| P003 | Solid wooden body | PASS |
| P004 | Rounded rim | PASS |
| P005 | Upper shoulder and handle geometry | PASS |
| P006 | Paint and exposed wood finish | FAIL F2 |
| P007 | Convex collision mesh | FAIL F1 |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Tip / ground | pivot | PASS | The visible contact ring and the proxy are level at zero. The flat footprint overlaps the proxy by 90.6 percent intersection over union. |
| J002 | Tip / shoulder | seat | PASS | At 8 mm the body expands from the 2.9 mm pin radius to a 4.45 mm shoulder. |
| J003 | Shoulder / cone / rim | carry | PASS | A continuous flare reaches a 36 mm radius at 36.5 mm height and has no internal shell. |
| J004 | Rim / upper rings | decorate | FAIL F2 | The bands follow the rim. The dark paint marks and sharp gloss edges persist on the exported material. |
| J005 | Upper shoulder / grip | join | PASS | The solid collar tapers from 6.1 to 5.5 mm radius over 0.6 mm in height. |
| J006 | Grip / end | close | PASS | A rolled edge meets a 4.36 mm radius end disc at 74 mm. |
| J007 | Collision shoulder / grip | clear | FAIL F1 | A continuous convex slope fills either side of the handle. See the measured cross sections in F1. |

### Findings

- **F1 [S2]** — `Collision mesh above the shoulder, between 52.5 and 72.85 mm high`
  - *Observed*: A single 76-triangle convex hull bridges the broad rim directly to the top of the handle. At 53 mm the visual handle is 11 mm across and the hull is 49.66 mm across. At 60 mm the hull is still 36.29 mm across.
  - *Impact*: Contact registers up to 19.33 mm from the grip on each side. A small object approaching the shaft meets an invisible slope before it reaches the painted surface.
  - *Fix*: End the body proxy at the shoulder and give the grip its own coaxial narrow convex volume. Retain the ground plane at the pivot. Check horizontal slices at 53 and 60 mm and verify clearance around the handle.
- **F2 [S2]** — `Painted grip, rim and bare lower cone in the albedo and roughness maps`
  - *Observed*: Close-up panels 3 and 4 show sharply cut dark streaks on the grip and across the red and teal paint. At texture x=160, y=125 to 126, red changes from 230 to 175 and roughness from 15 to 97. The same two endpoint values occur at x=356, y=335 to 336 on the red shoulder. On the exposed cone, roughness jumps from 158 to 72 at x=648, y=556 to 557. The repeated jagged bands are visible in all four side elevations and the reimports.
  - *Impact*: The grip and rim look stained through separate paint colors. The abrupt gloss steps create a stack of scalloped layers across the lower body when viewed close up.
  - *Fix*: Smooth the discontinuities in the source color and roughness variation while preserving the crisp boundaries between painted rings. Inspect the bare cone, front red and teal bands and grip under grazing light after re-exporting both detail levels.

## Round 4 — PASS

- **Reviewed At**: `2026-12-26T02:46:06.054592+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A painted wooden spinning top with a red cylindrical handle, coloured rings and a steel point.
- **Summary**: The 72 by 72 by 74 mm spinning top has a continuous handle, body and pin. Its three convex collision pieces follow those three regions closely. The painted rings remain even through the full circumference. The 1856-triangle FBX and GLB and 1160-triangle LOD1 preserve the same radial profile. Both UV sets had zero collapsed or overlapping triangles in all exports and on both FBX quad splits. No open edges, inverted normals or crossings were found.

### Structural Review

- **fastening**: The handle blends into a bevel on the crown. The lower shoulder meets the metal pin on a continuous circular seat. The section shows solid material along the full axis.
- **load_path**: Force passes down the centred handle through the wide turned body to the lower shoulder and the pin. All three belong to one closed surface.
- **stability**: The projected volume centre is at the middle of the 4.4 mm contact disc. The visual and collision bases both reach zero height. Their support inradii are 2.19 and 1.95 mm respectively. The small resting patch is consistent with the pivot of a top.
- **material_grain_direction**: Undulations in the grain follow the turned lower body. Continuous red, gold and teal bands wrap cleanly, including the slim gold separator. The red handle and grey foot remain distinct in the original and reimport views. The six source maps agree with the packed channels.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Rounded handle end | PASS |
| P002 | Red handle | PASS |
| P003 | Bevel at handle root | PASS |
| P004 | Crown and concentric painted rings | PASS |
| P005 | Striped outer body | PASS |
| P006 | Tapered wooden lower body | PASS |
| P007 | Lower shoulder | PASS |
| P008 | Metal pin and rounded foot | PASS |
| P009 | Body collision volume | PASS |
| P010 | Handle collision volume | PASS |
| P011 | Pin collision volume | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Handle end / shaft | close upper end | PASS | The shaft eases from radius 5.50 to 4.36 mm at its flat cap, 74 mm above the base. |
| J002 | Shaft / crown | seat handle | PASS | The 11 mm shaft expands through a 0.60 mm bevel into the crown at height 51.90 mm. No gap or separate floating shell. |
| J003 | Crown / painted rim | form shoulder | PASS | The crown widens to radius 36 mm at the equator. The paint changes follow the surface with no overlay polygons. |
| J004 | Outer rim / tapered body | turn lower profile | PASS | The profile narrows from the wide band past radius 29.7 mm at height 26.6 mm towards the lower shoulder without a fold. |
| J005 | Taper / lower shoulder | centre pin seat | PASS | The body ends in an annulus with outer radius 4.45 mm at height 8 mm. |
| J006 | Shoulder / pin | anchor tip | PASS | The pin spans the inner radius of 2.9 mm. The adjoining annulus is 1.55 mm wide and the whole turn is closed. |
| J007 | Pin / ground | support on pivot | PASS | The rounded end reduces from 2.90 to 2.20 mm radius and terminates at z = 0 mm for both detail levels. |
| J008 | Pin hull / body hull | carry pivot | PASS | The pin collider ends at the 8 mm seat and covers the bottom contact disc to within 0.26 mm at the perimeter. |
| J009 | Body hull / handle hull | isolate slender shaft | PASS | The body collider ends at 52 mm. At height 61 mm the dedicated shaft hull spans 10.99 by 11.27 mm against an 11 mm visual diameter. |
| J010 | Compound hull / outer shell | approximate silhouette | PASS | All three hulls are closed and convex. The largest visual vertex excursion beyond the union is 3.13 mm or less, near the rounded upper shoulder. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

Gave the steel point a concentric flat end, separated the tip, body and handle collision hulls and smoothed the grain response beneath the lacquer. At 61 mm above the floor the handle measures 11 mm across and the collision hull spans 10.99 by 11.27 mm.
