# Independent Adversarial 3D Review — `floor-coat-rack`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T03:29:46.333975+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A freestanding coat or accessory tree with four upturned brass-colored hooks, a turned wooden post and a heavy-looking dark circular foot.
- **Summary**: The turned post and four upturned arms read clearly as a coat tree. All four roots and tips survive the change from 7944 to 4072 triangles. The broad flat top of the weighted foot shows radial shading wedges in a directional highlight. The main FBX, GLB and lower detail FBX form one closed outward-facing solid each. Both UV channels have zero collapsed or overlapping triangles, including either quad diagonal in the FBX files.

### Structural Review

- **fastening**: The central spindle enters a shallow raised socket outlined by a narrow annular groove. Each metal arm has a flared mounting shoe with an uninterrupted transition into the post. Oblique sections through the four shoe axes show solid roots. The surface does not expose internal hardware.
- **load_path**: Each closed tip leads into a bent 32.2 mm nominal diameter arm and then a 47.6 mm shoe. The upper pair share a 106 mm diameter boss, the middle arm bears on another 106 mm boss, and the lower arm joins the 100 mm diameter post. The turned shaft remains at least 87 mm across through the narrow lower neck. The socket transfers the load into a 590 mm wide base.
- **stability**: The flat bottom has a nominal radius of 278 mm. Uniform-density centroid projections are within 1 mm of the axis and have a support margin of 276.74 mm in the main mesh and 276.05 mm at lower detail. Even the longest tip stays within the support footprint. The simplified collision foot starts at zero and the post meets its upper face at 76 mm.
- **material_grain_direction**: The grain runs up the post, follows the turned shoulders and curves across the top end. The gold-colored arms have a median metallic value of 234 out of 255 and the wood is nonmetallic. The dark foot has a separate, finer finish. Its broad annular surface shows the shading problem described below. All six supplied maps match the corresponding embedded or derived channels.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Ground pad | PASS |
| P002 | Base side wall and lower step | PASS |
| P003 | Rounded outer rim | PASS |
| P004 | Socket groove and collar | PASS |
| P005 | Lower wooden stem | PASS |
| P006 | Turned lower bead and necks | PASS |
| P007 | Main wooden shaft | PASS |
| P008 | Middle boss | PASS |
| P009 | Upper taper | PASS |
| P010 | Upper double boss | PASS |
| P011 | Terminal spindle and end grain | PASS |
| P012 | Base and post collision solids | PASS |
| P013 | Two UV sets | PASS |
| P014 | Packed material channels | PASS |
| P015 | Annular top face of base | FAIL F1 |
| P016 | Lower flared shoe | PASS |
| P017 | Lower straight arm | PASS |
| P018 | Lower elbow and tip | PASS |
| P019 | Lower two collision solids | PASS |
| P020 | Middle flared shoe | PASS |
| P021 | Middle straight arm | PASS |
| P022 | Middle elbow and tip | PASS |
| P023 | Middle two collision solids | PASS |
| P024 | Upper right flared shoe | PASS |
| P025 | Upper right straight arm | PASS |
| P026 | Upper right elbow and tip | PASS |
| P027 | Upper right two collision solids | PASS |
| P028 | Upper left flared shoe | PASS |
| P029 | Upper left straight arm | PASS |
| P030 | Upper left elbow and tip | PASS |
| P031 | Upper left two collision solids | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Pad / ground | Broad support | PASS | The sole reaches zero at 65 main and 37 lower detail vertices. The outer step is raised 4 mm and does not undercut the central support. |
| J002 | Pad / base body | Continuous bearing | PASS | The lower shoulder flares from 280 to 289 mm radius at 4 mm height and reaches 295 mm radius at 10 mm. The section has no internal gap. |
| J003 | Base body / rim | Round outside corner | PASS | The 59 mm vertical side between the roundovers is continuous around the foot. |
| J004 | Rim / annular top | Maintain a level plate | FAIL F1 | The rim normal tilts the broad flat surface outward at the outer loop. |
| J005 | Annular top / socket groove | Keep the groove local | FAIL F1 | The inner loop tips inward by more than twelve degrees and produces radial wedges with the outer loop. |
| J006 | Groove / socket | Recessed seat | PASS | The groove drops to 74.5 mm and the lip rises to 77.5 mm. Both transitions retain material underneath. |
| J007 | Socket / stem | Locate post on centerline | PASS | The socket wraps around the 51 mm radius foot of the stem. The axial section is filled and the surrounding ring is unbroken. |
| J008 | Lower stem / bead | Turned shoulder | PASS | The 43.5 mm radius neck flares to 54.2 mm at height 502 mm. |
| J009 | Bead / main shaft | Return to shaft | PASS | The upper neck holds its 43.5 mm radius before widening into the main shaft. |
| J010 | Main shaft / middle boss | Carry middle arm | PASS | The 106 mm diameter seat has continuous shoulders above and below the root. |
| J011 | Middle boss / upper taper | Continue post | PASS | The upper shoulder runs back into the long taper without an applied loose trim ring. |
| J012 | Upper taper / double boss | Carry both top roots | PASS | The top boss has a full 64 mm high constant-radius seat. The two shoe mouths do not cross. |
| J013 | Double boss / terminal | Close crown | PASS | The 45 mm radius upper neck expands to 53 mm, then rounds to a closed end at 1740 mm. |
| J014 | Ground / collision foot | Support at zero | PASS | The 16-sided foot reaches 291 mm in radius and covers the inset pad. The intersection area is 93.50 percent of the union of ground footprints. |
| J015 | Collision foot / collision post | Seat shaft | PASS | The two convex solids meet at 76 mm. The simplified post reaches the full 1740 mm height and leaves the gaps between the arms open. |
| J016 | Lower shoe / post | Seat the arm | PASS | The radial cut at 15 degrees and height 930 mm joins a post radius of 50 mm. The flared shoe blends into a solid arm at radius 58 mm. |
| J017 | Lower shoe / arm | Maintain section | PASS | The horizontal arm has 148 mm of straight run. At radius 129 mm its cross section is 793.6 square mm in the main file and 761.8 at lower detail. |
| J018 | Lower arm / elbow | Bend without a fold | PASS | The bend starts at 206 mm radius. A 25 mm centerline turn retains positive clearance on the inside of the bend in both meshes. |
| J019 | Lower elbow / tip | Close the return | PASS | The upturn centers at radius 231 mm and ends in a rounded closed cap at 1006 mm. No sheet crosses the inside of the bend. |
| J020 | Lower collision arm / post | Block the straight run | PASS | The arm box reaches the simplified shaft and spans the level centered at 930 mm. The simplified shoe omits the fine flare. |
| J021 | Lower collision arm / return | Keep the tip and hook opening | PASS | The arm and end boxes meet over a 27.5 mm vertical interval. The local axial section including the post overlaps the main profile over 94.13 percent of their union and the lower profile over 94.30 percent. |
| J022 | Middle shoe / post | Seat the arm | PASS | The radial cut at 225 degrees and height 1190 mm joins a post radius of 53 mm. The flared shoe blends into a solid arm at radius 61 mm. |
| J023 | Middle shoe / arm | Maintain section | PASS | The horizontal arm has 146 mm of straight run. At radius 129 mm its cross section is 793.6 square mm in the main file and 761.8 at lower detail. |
| J024 | Middle arm / elbow | Bend without a fold | PASS | The bend starts at 207 mm radius. A 25 mm centerline turn retains positive clearance on the inside of the bend in both meshes. |
| J025 | Middle elbow / tip | Close the return | PASS | The upturn centers at radius 232 mm and ends in a rounded closed cap at 1266 mm. No sheet crosses the inside of the bend. |
| J026 | Middle collision arm / post | Block the straight run | PASS | The arm box reaches the simplified shaft and spans the level centered at 1190 mm. The simplified shoe omits the fine flare. |
| J027 | Middle collision arm / return | Keep the tip and hook opening | PASS | The arm and end boxes meet over a 27.5 mm vertical interval. The local axial section including the post overlaps the main profile over 95.06 percent of their union and the lower profile over 95.23 percent. |
| J028 | Upper right shoe / post | Seat the arm | PASS | The radial cut at -15 degrees and height 1540 mm joins a post radius of 53 mm. The flared shoe blends into a solid arm at radius 61 mm. |
| J029 | Upper right shoe / arm | Maintain section | PASS | The horizontal arm has 143 mm of straight run. At radius 129 mm its cross section is 793.6 square mm in the main file and 761.8 at lower detail. |
| J030 | Upper right arm / elbow | Bend without a fold | PASS | The bend starts at 204 mm radius. A 25 mm centerline turn retains positive clearance on the inside of the bend in both meshes. |
| J031 | Upper right elbow / tip | Close the return | PASS | The upturn centers at radius 229 mm and ends in a rounded closed cap at 1616 mm. No sheet crosses the inside of the bend. |
| J032 | Upper right collision arm / post | Block the straight run | PASS | The arm box reaches the simplified shaft and spans the level centered at 1540 mm. The simplified shoe omits the fine flare. |
| J033 | Upper right collision arm / return | Keep the tip and hook opening | PASS | The arm and end boxes meet over a 27.5 mm vertical interval. The local axial section including the post overlaps the main profile over 93.58 percent of their union and the lower profile over 93.71 percent. |
| J034 | Upper left shoe / post | Seat the arm | PASS | The radial cut at 195 degrees and height 1540 mm joins a post radius of 53 mm. The flared shoe blends into a solid arm at radius 61 mm. |
| J035 | Upper left shoe / arm | Maintain section | PASS | The horizontal arm has 143 mm of straight run. At radius 129 mm its cross section is 793.6 square mm in the main file and 761.8 at lower detail. |
| J036 | Upper left arm / elbow | Bend without a fold | PASS | The bend starts at 204 mm radius. A 25 mm centerline turn retains positive clearance on the inside of the bend in both meshes. |
| J037 | Upper left elbow / tip | Close the return | PASS | The upturn centers at radius 229 mm and ends in a rounded closed cap at 1616 mm. No sheet crosses the inside of the bend. |
| J038 | Upper left collision arm / post | Block the straight run | PASS | The arm box reaches the simplified shaft and spans the level centered at 1540 mm. The simplified shoe omits the fine flare. |
| J039 | Upper left collision arm / return | Keep the tip and hook opening | PASS | The arm and end boxes meet over a 27.5 mm vertical interval. The local axial section including the post overlaps the main profile over 93.58 percent of their union and the lower profile over 93.71 percent. |

### Findings

- **F1 [S2]** — `Flat top of the dark circular foot between the socket and rim, main FBX, GLB and lower detail FBX`
  - *Observed*: The annulus at Z 76 mm spans radii 79 to 287 mm. Its 112 coplanar main triangles have shading normals tipped 12.75 degrees inward at the inner edge and 6.32 degrees outward at the rim. The 60 lower detail triangles span 12.21 degrees inward to 6.47 outward. In a directional GGX diagnostic using the exported color and roughness and metallic channels, bright and dark spokes radiate from the socket. The spokes disappear with the same camera, light and texture inputs when only the planar annulus normals are set to the plane normal in memory.
  - *Impact*: The top appears dished and creased around the post under a highlight. The visible fan becomes coarser at the detail transition even though the plate is flat.
  - *Fix*: Keep the annulus normals perpendicular to the plate up to both tangency loops. Confine the changing normals to the socket profile and rounded rim. Retain the recess, then verify both detail levels from above at an oblique reflection angle. A reproducible view vector is (1,1,1.12) with light toward (-0.55,-0.35,0.65) in Z-up coordinates.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T03:40:15.101220+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A freestanding wooden coat or accessory rack with four brass-colored upturned hooks at staggered heights and a dark circular foot.
- **Summary**: The turned stand, four bent hooks and weighted foot read clearly from both sides. The large top annulus at 76 mm stays flat under raking light. The 590 by 590 by 1740 mm main exports contain 7944 triangles, and the reduced FBX has 4072. All three form one closed, outward facing solid without detached ends or crossings. Both UV layers have positive triangle area magnitude and no positive-area overlaps in each export. I checked all six evidence images, six public previews, the reimport measurements, texture channels and all ten convex collision pieces.

### Structural Review

- **fastening**: The foot, recessed central socket, rounded bead and upper collars share a continuous turned profile. Each metal shoe follows its local post radius and grows into a substantial bent arm with a closed tip. The wood and metal meet on a continuous mesh. There is no open seam, protruding spine or unsupported tip.
- **load_path**: The two high hooks feed the same enlarged collar. The lower hooks load the middle collar and main post respectively. The continuous shaft transfers this load down through its flared seat into the broad disc and bearing pad.
- **stability**: The pad touches at zero height on a 278 mm radius. The equal-density centroid of the main mesh is about 397.5 mm above the ground and within 1 mm of the axis. The support margin is 276.7 mm in the main mesh and 276.1 mm in the reduced one. All four outer tip radii are below 249 mm. The simplified disc shares the floor and covers the footprint with an intersection over union of 0.935. This is a geometric check of the unloaded stand.
- **material_grain_direction**: Fine longitudinal wood grain follows the post and turns across its capped end. The shoe, elbow and tip retain a warm reflective finish with sampled metallic and roughness values near 234 and 71 of 255. The shaft reads as nonmetallic. The dark foot and softer lower pad remain distinct. The large horizontal disc face at radii 79 to 287 mm has level corner normals in both meshes, with no visible radial spokes.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Bearing pad | PASS |
| P002 | Rounded dark base disc | PASS |
| P003 | Recessed central socket and lip | PASS |
| P004 | Lower wooden shaft | PASS |
| P005 | Turned bead | PASS |
| P006 | Central hook shaft | PASS |
| P007 | Middle reinforced collar | PASS |
| P008 | Upper shaft | PASS |
| P009 | Upper reinforced collar | PASS |
| P010 | Tapered neck and cap | PASS |
| P011 | Low stepped shoe | PASS |
| P012 | Low metal arm | PASS |
| P013 | Low upturned elbow and cap | PASS |
| P014 | Middle stepped shoe | PASS |
| P015 | Middle metal arm | PASS |
| P016 | Middle upturned elbow and cap | PASS |
| P017 | High left stepped shoe | PASS |
| P018 | High left metal arm | PASS |
| P019 | High left upturned elbow and cap | PASS |
| P020 | High right stepped shoe | PASS |
| P021 | High right metal arm | PASS |
| P022 | High right upturned elbow and cap | PASS |
| P023 | Convex disc proxy | PASS |
| P024 | Convex shaft proxy | PASS |
| P025 | Low arm proxy | PASS |
| P026 | Low return proxy | PASS |
| P027 | Middle arm proxy | PASS |
| P028 | Middle return proxy | PASS |
| P029 | High left arm proxy | PASS |
| P030 | High left return proxy | PASS |
| P031 | High right arm proxy | PASS |
| P032 | High right return proxy | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Bearing pad / floor | Broad flat bearing | PASS | The underside reaches zero over the centered 278 mm radius bearing face, then turns up to radius 280 mm at 2 mm height. |
| J002 | Bearing pad / base disc | Integral stepped underside | PASS | The 4 mm high ledge blends into the bevel and reaches the full 295 mm radius at 10 mm. The lower strip remains closed. |
| J003 | Base disc / socket | Seat in the top annulus | PASS | The flat top ends at radius 79 mm. A shallow recess at 74.5 mm leads to a turned ring at 77.5 mm with no doubled skin. |
| J004 | Socket / lower shaft | Continuous central support | PASS | The raised lip at 54 to 64 mm radius curls into the 51 mm shaft root. Both levels preserve a positive section. |
| J005 | Lower shaft / bead | Turned transition | PASS | The lower flare enters the bead at about 479 mm height and reaches 54.2 mm radius near 502 mm. |
| J006 | Bead / central hook shaft | Neck and recovery | PASS | The rounded shoulder returns through the 43.5 mm neck and joins the central post without a split. |
| J007 | Central hook shaft / middle collar | Reinforced hook seat | PASS | The post widens into the 53 mm radius band starting near 1158 mm. |
| J008 | Middle collar / upper shaft | Carry the upper stem | PASS | The collar returns to the stem near 1222 mm. The axial section stays continuous. |
| J009 | Upper shaft / upper collar | Paired arm support | PASS | The upper band begins at 1508 mm and reaches 53 mm radius under both shoes. |
| J010 | Upper collar / neck and cap | Rounded termination | PASS | The band ends near 1572 mm. The 45 mm neck closes into the cap at 1740 mm and preserves its rim in the reduced mesh. |
| J011 | Low shoe / wooden post | Conforming metal seat | PASS | At azimuth 15 degrees and height 930 mm the shoulder joins the 50 mm radius wood surface and extends to radius 58 mm. The seat follows the local curvature on both sides. |
| J012 | Low shoe / arm | Positive shoulder | PASS | The roughly 48 mm tall shoe reduces to a shaft about 32 mm thick. The reduced profile retains about 45 and 31 mm respectively, without a gap. |
| J013 | Low arm / elbow | Bent solid transition | PASS | The straight run reaches about 206 mm radius before the bend. The centerline rolls through 25 mm into a return at radius 231 mm. |
| J014 | Low elbow / cap | Round off the raised end | PASS | The hook closes at height 1006 mm. Both levels preserve the upturn and keep the outer tip at about 247.1 mm radius inside the pad edge. |
| J015 | Middle shoe / wooden post | Conforming metal seat | PASS | At azimuth 225 degrees and height 1190 mm the shoulder joins the 53 mm radius wood surface and extends to radius 61 mm. The seat follows the local curvature on both sides. |
| J016 | Middle shoe / arm | Positive shoulder | PASS | The roughly 48 mm tall shoe reduces to a shaft about 32 mm thick. The reduced profile retains about 45 and 31 mm respectively, without a gap. |
| J017 | Middle arm / elbow | Bent solid transition | PASS | The straight run reaches about 207 mm radius before the bend. The centerline rolls through 25 mm into a return at radius 232 mm. |
| J018 | Middle elbow / cap | Round off the raised end | PASS | The hook closes at height 1266 mm. Both levels preserve the upturn and keep the outer tip at about 248.1 mm radius inside the pad edge. |
| J019 | High left shoe / wooden post | Conforming metal seat | PASS | At azimuth 195 degrees and height 1540 mm the shoulder joins the 53 mm radius wood surface and extends to radius 61 mm. The seat follows the local curvature on both sides. |
| J020 | High left shoe / arm | Positive shoulder | PASS | The roughly 48 mm tall shoe reduces to a shaft about 32 mm thick. The reduced profile retains about 45 and 31 mm respectively, without a gap. |
| J021 | High left arm / elbow | Bent solid transition | PASS | The straight run reaches about 204 mm radius before the bend. The centerline rolls through 25 mm into a return at radius 229 mm. |
| J022 | High left elbow / cap | Round off the raised end | PASS | The hook closes at height 1616 mm. Both levels preserve the upturn and keep the outer tip at about 245.1 mm radius inside the pad edge. |
| J023 | High right shoe / wooden post | Conforming metal seat | PASS | At azimuth 345 degrees and height 1540 mm the shoulder joins the 53 mm radius wood surface and extends to radius 61 mm. The seat follows the local curvature on both sides. |
| J024 | High right shoe / arm | Positive shoulder | PASS | The roughly 48 mm tall shoe reduces to a shaft about 32 mm thick. The reduced profile retains about 45 and 31 mm respectively, without a gap. |
| J025 | High right arm / elbow | Bent solid transition | PASS | The straight run reaches about 204 mm radius before the bend. The centerline rolls through 25 mm into a return at radius 229 mm. |
| J026 | High right elbow / cap | Round off the raised end | PASS | The hook closes at height 1616 mm. Both levels preserve the upturn and keep the outer tip at about 245.1 mm radius inside the pad edge. |
| J027 | Disc proxy / floor | Match bearing level | PASS | The 16 sided proxy starts at zero, reaches 291 mm radius and ends at the disc top at 76 mm. |
| J028 | Shaft proxy / disc proxy | Central seat | PASS | The octagonal 51 mm radius shaft starts at 76 mm over the disc and extends continuously to 1740 mm. |
| J029 | Low arm proxy / shaft proxy | Approximate the shoe and arm | PASS | The radial box follows the arm at 930 mm. The octagonal shaft leaves about 1.48 mm relief on the center ray, but the full arm footprint intersects it at the shoulder by about 0.31 square mm. |
| J030 | Low return proxy / arm proxy | Pick up the bend | PASS | The two boxes meet at the bend near the 231 mm radial station with about 27.5 mm of shared height and no intervening gap. |
| J031 | Middle arm proxy / shaft proxy | Approximate the shoe and arm | PASS | The radial box follows the arm at 1190 mm. The center section intersects the shaft and the cross section shares about 9.66 square mm with it. |
| J032 | Middle return proxy / arm proxy | Pick up the bend | PASS | The two boxes meet at the bend near the 232 mm radial station with about 27.5 mm of shared height and no intervening gap. |
| J033 | High left arm proxy / shaft proxy | Approximate the shoe and arm | PASS | The radial box follows the arm at 1540 mm. The octagonal shaft leaves about 1.48 mm relief on the center ray, but the full arm footprint intersects it at the shoulder by about 0.31 square mm. |
| J034 | High left return proxy / arm proxy | Pick up the bend | PASS | The two boxes meet at the bend near the 229 mm radial station with about 27.5 mm of shared height and no intervening gap. |
| J035 | High right arm proxy / shaft proxy | Approximate the shoe and arm | PASS | The radial box follows the arm at 1540 mm. The octagonal shaft leaves about 1.48 mm relief on the center ray, but the full arm footprint intersects it at the shoulder by about 0.31 square mm. |
| J036 | High right return proxy / arm proxy | Pick up the bend | PASS | The two boxes meet at the bend near the 229 mm radial station with about 27.5 mm of shared height and no intervening gap. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

Assigned level normals to the flat faces of the disc and collar, preserving the rolled rim. The maximum deviation across the broad top annulus is now below 0.01 degrees.
