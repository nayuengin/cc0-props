# Independent Adversarial 3D Review — `rainbow-xylophone`

- **Final Verdict**: **PASS** (Round 3)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T04:50:35.529407+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A toy xylophone with seven rainbow bars on a sloping wooden frame. Each bar has two round gold fasteners.
- **Summary**: All seven graduated bars rest on both rails with a 3 mm gap to each neighbor. The four side screw marks sit almost 7 mm behind the rail centerlines and leave too little material at the receiving edges. Primary FBX and GLB contain 1,734 triangles and LOD1 has 1,034. All three have 15 closed shells, outward corner normals and no solid crossings. Both UV sets have zero collapsed or overlapping triangles under both FBX triangulations and in the GLB. The reloaded dimensions agree at 265 by 190 by 100.19 mm.

### Structural Review

- **fastening**: Each raised brass pin centers on a receiving rail, leaving 14 mm of wood below the 10 mm bar. Both rails seat against the cheeks over their full end faces. The four flush slotted fasteners marked on the outside do not center on those faces. A hidden shank is not represented, so its routing can only be checked from the marked axes and available wood.
- **load_path**: The two bearing strips under each bar transfer load into 238 mm wooden rails. Each rail meets a cheek at either end. The 13.5 mm cheeks bear on a pair of 14 mm high feet each. The rail end fastener placement weakens the credibility of the lateral restraint.
- **stability**: All four flat feet reach zero. Together they supply 868.8 square mm of actual contact. The equal-density centroid projects 75.20 mm inside the support hull at full resolution and 75.19 mm inside in LOD1. The four proxy feet also reach zero and cover 864 square mm inside the visible footprints.
- **material_grain_direction**: The light grain runs across the long spans of the rails and follows the length of the side boards. The bar paint is more reflective than the visible wood. Metallic response is concentrated on the raised dome heads and slotted side details. The six 1024 square images agree with the GLB albedo, normal and packed channels, including the inverse roughness alpha.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Left sloping cheek | PASS |
| P002 | Right sloping cheek | PASS |
| P003 | Front cross rail | PASS |
| P004 | Rear cross rail | PASS |
| P005 | Left front foot | PASS |
| P006 | Left front flush screw detail | FAIL |
| P007 | Left rear foot | PASS |
| P008 | Left rear flush screw detail | FAIL |
| P009 | Right front foot | PASS |
| P010 | Right front flush screw detail | FAIL |
| P011 | Right rear foot | PASS |
| P012 | Right rear flush screw detail | FAIL |
| P013 | Red bar, 174 by 31 by 10 mm | PASS |
| P014 | Red bar front brass head | PASS |
| P015 | Red bar rear brass head | PASS |
| P016 | Orange bar, 166 by 31 by 10 mm | PASS |
| P017 | Orange bar front brass head | PASS |
| P018 | Orange bar rear brass head | PASS |
| P019 | Yellow bar, 158 by 31 by 10 mm | PASS |
| P020 | Yellow bar front brass head | PASS |
| P021 | Yellow bar rear brass head | PASS |
| P022 | Lime bar, 150 by 31 by 10 mm | PASS |
| P023 | Lime bar front brass head | PASS |
| P024 | Lime bar rear brass head | PASS |
| P025 | Green bar, 142 by 31 by 10 mm | PASS |
| P026 | Green bar front brass head | PASS |
| P027 | Green bar rear brass head | PASS |
| P028 | Blue bar, 134 by 31 by 10 mm | PASS |
| P029 | Blue bar front brass head | PASS |
| P030 | Blue bar rear brass head | PASS |
| P031 | Violet bar, 126 by 31 by 10 mm | PASS |
| P032 | Violet bar front brass head | PASS |
| P033 | Violet bar rear brass head | PASS |
| P034 | UCX 01 for left front foot | PASS |
| P035 | UCX 02 for left rear foot | PASS |
| P036 | UCX 03 for left cheek | PASS |
| P037 | UCX 04 for front rail | PASS |
| P038 | UCX 05 for right front foot | PASS |
| P039 | UCX 06 for right rear foot | PASS |
| P040 | UCX 07 for right cheek | PASS |
| P041 | UCX 08 for rear rail | PASS |
| P042 | UCX 09 for red bar | PASS |
| P043 | UCX 10 for orange bar | PASS |
| P044 | UCX 11 for yellow bar | PASS |
| P045 | UCX 12 for lime bar | PASS |
| P046 | UCX 13 for green bar | PASS |
| P047 | UCX 14 for blue bar | PASS |
| P048 | UCX 15 for violet bar | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Left front foot / left cheek | Support the side board | PASS | A flat 217.2 square mm glue land at height 14 mm sits fully inside the board at X -125.75 and Y -72 mm. |
| J002 | Left front foot / ground | Establish a coplanar stance | PASS | The 217.2 square mm lower land is flush at zero on both levels. The matching proxy contacts 216 square mm entirely inside that land. |
| J003 | Left cheek / front cross rail | Seat the full end grain | PASS | The chamfered 16 by 14 mm rail seats across 220.87 square mm against the inner wall. No gap or intrusion appears at either level. |
| J004 | Left front screw / rail end | Restrain separation and racking | FAIL | The textured center at Y -32.48 mm misses the seat center at Y -39.4 mm. Its projected axis lies within 1.35 mm of the rail edge. |
| J005 | Left rear foot / left cheek | Support the side board | PASS | A flat 217.2 square mm glue land at height 14 mm sits fully inside the board at X -125.75 and Y 72 mm. |
| J006 | Left rear foot / ground | Establish a coplanar stance | PASS | The 217.2 square mm lower land is flush at zero on both levels. The matching proxy contacts 216 square mm entirely inside that land. |
| J007 | Left cheek / rear cross rail | Seat the full end grain | PASS | The chamfered 16 by 14 mm rail seats across 220.87 square mm against the inner wall. No gap or intrusion appears at either level. |
| J008 | Left rear screw / rail end | Restrain separation and racking | FAIL | The textured center at Y 50.19 mm misses the seat center at Y 43.26 mm. Its projected axis lies within 1.35 mm of the rail edge. |
| J009 | Right front foot / right cheek | Support the side board | PASS | A flat 217.2 square mm glue land at height 14 mm sits fully inside the board at X 125.75 and Y -72 mm. |
| J010 | Right front foot / ground | Establish a coplanar stance | PASS | The 217.2 square mm lower land is flush at zero on both levels. The matching proxy contacts 216 square mm entirely inside that land. |
| J011 | Right cheek / front cross rail | Seat the full end grain | PASS | The chamfered 16 by 14 mm rail seats across 220.87 square mm against the inner wall. No gap or intrusion appears at either level. |
| J012 | Right front screw / rail end | Restrain separation and racking | FAIL | The textured center at Y -32.48 mm misses the seat center at Y -39.4 mm. Its projected axis lies within 1.35 mm of the rail edge. |
| J013 | Right rear foot / right cheek | Support the side board | PASS | A flat 217.2 square mm glue land at height 14 mm sits fully inside the board at X 125.75 and Y 72 mm. |
| J014 | Right rear foot / ground | Establish a coplanar stance | PASS | The 217.2 square mm lower land is flush at zero on both levels. The matching proxy contacts 216 square mm entirely inside that land. |
| J015 | Right cheek / rear cross rail | Seat the full end grain | PASS | The chamfered 16 by 14 mm rail seats across 220.87 square mm against the inner wall. No gap or intrusion appears at either level. |
| J016 | Right rear screw / rail end | Restrain separation and racking | FAIL | The textured center at Y 50.19 mm misses the seat center at Y 43.26 mm. Its projected axis lies within 1.35 mm of the rail edge. |
| J017 | Red bar / front rail | Carry gravity on the inclined seat | PASS | At X -102 mm the 16 degree faces overlap over 391.50 square mm, increasing to 418.50 in LOD1 as the lower bevel simplifies. Separation remains below 0.00001 mm. |
| J018 | Red front head / bar and rail | Locate the bar along the slope | PASS | The 4.03 mm crown rises continuously from the surface at X -102 mm and local run -24.532 mm after undoing the tilt. A normal ray through the head traverses the center of the 14 mm deep receiving rail. |
| J019 | Red bar / rear rail | Carry gravity on the inclined seat | PASS | At X -102 mm the 16 degree faces overlap over 391.50 square mm, increasing to 418.50 in LOD1 as the lower bevel simplifies. Separation remains below 0.00001 mm. |
| J020 | Red rear head / bar and rail | Locate the bar along the slope | PASS | The 4.03 mm crown rises continuously from the surface at X -102 mm and local run 61.468 mm after undoing the tilt. A normal ray through the head traverses the center of the 14 mm deep receiving rail. |
| J021 | Orange bar / front rail | Carry gravity on the inclined seat | PASS | At X -68 mm the 16 degree faces overlap over 391.50 square mm, increasing to 418.50 in LOD1 as the lower bevel simplifies. Separation remains below 0.00001 mm. |
| J022 | Orange front head / bar and rail | Locate the bar along the slope | PASS | The 4.03 mm crown rises continuously from the surface at X -68 mm and local run -24.532 mm after undoing the tilt. A normal ray through the head traverses the center of the 14 mm deep receiving rail. |
| J023 | Orange bar / rear rail | Carry gravity on the inclined seat | PASS | At X -68 mm the 16 degree faces overlap over 391.50 square mm, increasing to 418.50 in LOD1 as the lower bevel simplifies. Separation remains below 0.00001 mm. |
| J024 | Orange rear head / bar and rail | Locate the bar along the slope | PASS | The 4.03 mm crown rises continuously from the surface at X -68 mm and local run 61.468 mm after undoing the tilt. A normal ray through the head traverses the center of the 14 mm deep receiving rail. |
| J025 | Red / orange bar | Keep adjacent striking surfaces separate | PASS | The 34 mm center pitch and 31 mm widths preserve 3 mm of air at both levels and in the separate convex proxies. |
| J026 | Yellow bar / front rail | Carry gravity on the inclined seat | PASS | At X -34 mm the 16 degree faces overlap over 391.50 square mm, increasing to 418.50 in LOD1 as the lower bevel simplifies. Separation remains below 0.00001 mm. |
| J027 | Yellow front head / bar and rail | Locate the bar along the slope | PASS | The 4.03 mm crown rises continuously from the surface at X -34 mm and local run -24.532 mm after undoing the tilt. A normal ray through the head traverses the center of the 14 mm deep receiving rail. |
| J028 | Yellow bar / rear rail | Carry gravity on the inclined seat | PASS | At X -34 mm the 16 degree faces overlap over 391.50 square mm, increasing to 418.50 in LOD1 as the lower bevel simplifies. Separation remains below 0.00001 mm. |
| J029 | Yellow rear head / bar and rail | Locate the bar along the slope | PASS | The 4.03 mm crown rises continuously from the surface at X -34 mm and local run 61.468 mm after undoing the tilt. A normal ray through the head traverses the center of the 14 mm deep receiving rail. |
| J030 | Orange / yellow bar | Keep adjacent striking surfaces separate | PASS | The 34 mm center pitch and 31 mm widths preserve 3 mm of air at both levels and in the separate convex proxies. |
| J031 | Lime bar / front rail | Carry gravity on the inclined seat | PASS | At X 0 mm the 16 degree faces overlap over 391.50 square mm, increasing to 418.50 in LOD1 as the lower bevel simplifies. Separation remains below 0.00001 mm. |
| J032 | Lime front head / bar and rail | Locate the bar along the slope | PASS | The 4.03 mm crown rises continuously from the surface at X 0 mm and local run -24.532 mm after undoing the tilt. A normal ray through the head traverses the center of the 14 mm deep receiving rail. |
| J033 | Lime bar / rear rail | Carry gravity on the inclined seat | PASS | At X 0 mm the 16 degree faces overlap over 391.50 square mm, increasing to 418.50 in LOD1 as the lower bevel simplifies. Separation remains below 0.00001 mm. |
| J034 | Lime rear head / bar and rail | Locate the bar along the slope | PASS | The 4.03 mm crown rises continuously from the surface at X 0 mm and local run 61.468 mm after undoing the tilt. A normal ray through the head traverses the center of the 14 mm deep receiving rail. |
| J035 | Yellow / lime bar | Keep adjacent striking surfaces separate | PASS | The 34 mm center pitch and 31 mm widths preserve 3 mm of air at both levels and in the separate convex proxies. |
| J036 | Green bar / front rail | Carry gravity on the inclined seat | PASS | At X 34 mm the 16 degree faces overlap over 391.50 square mm, increasing to 418.50 in LOD1 as the lower bevel simplifies. Separation remains below 0.00001 mm. |
| J037 | Green front head / bar and rail | Locate the bar along the slope | PASS | The 4.03 mm crown rises continuously from the surface at X 34 mm and local run -24.532 mm after undoing the tilt. A normal ray through the head traverses the center of the 14 mm deep receiving rail. |
| J038 | Green bar / rear rail | Carry gravity on the inclined seat | PASS | At X 34 mm the 16 degree faces overlap over 391.50 square mm, increasing to 418.50 in LOD1 as the lower bevel simplifies. Separation remains below 0.00001 mm. |
| J039 | Green rear head / bar and rail | Locate the bar along the slope | PASS | The 4.03 mm crown rises continuously from the surface at X 34 mm and local run 61.468 mm after undoing the tilt. A normal ray through the head traverses the center of the 14 mm deep receiving rail. |
| J040 | Lime / green bar | Keep adjacent striking surfaces separate | PASS | The 34 mm center pitch and 31 mm widths preserve 3 mm of air at both levels and in the separate convex proxies. |
| J041 | Blue bar / front rail | Carry gravity on the inclined seat | PASS | At X 68 mm the 16 degree faces overlap over 391.50 square mm, increasing to 418.50 in LOD1 as the lower bevel simplifies. Separation remains below 0.00001 mm. |
| J042 | Blue front head / bar and rail | Locate the bar along the slope | PASS | The 4.03 mm crown rises continuously from the surface at X 68 mm and local run -24.532 mm after undoing the tilt. A normal ray through the head traverses the center of the 14 mm deep receiving rail. |
| J043 | Blue bar / rear rail | Carry gravity on the inclined seat | PASS | At X 68 mm the 16 degree faces overlap over 391.50 square mm, increasing to 418.50 in LOD1 as the lower bevel simplifies. Separation remains below 0.00001 mm. |
| J044 | Blue rear head / bar and rail | Locate the bar along the slope | PASS | The 4.03 mm crown rises continuously from the surface at X 68 mm and local run 61.468 mm after undoing the tilt. A normal ray through the head traverses the center of the 14 mm deep receiving rail. |
| J045 | Green / blue bar | Keep adjacent striking surfaces separate | PASS | The 34 mm center pitch and 31 mm widths preserve 3 mm of air at both levels and in the separate convex proxies. |
| J046 | Violet bar / front rail | Carry gravity on the inclined seat | PASS | At X 102 mm the 16 degree faces overlap over 391.50 square mm, increasing to 418.50 in LOD1 as the lower bevel simplifies. Separation remains below 0.00001 mm. |
| J047 | Violet front head / bar and rail | Locate the bar along the slope | PASS | The 4.03 mm crown rises continuously from the surface at X 102 mm and local run -24.532 mm after undoing the tilt. A normal ray through the head traverses the center of the 14 mm deep receiving rail. |
| J048 | Violet bar / rear rail | Carry gravity on the inclined seat | PASS | At X 102 mm the 16 degree faces overlap over 391.50 square mm, increasing to 418.50 in LOD1 as the lower bevel simplifies. Separation remains below 0.00001 mm. |
| J049 | Violet rear head / bar and rail | Locate the bar along the slope | PASS | The 4.03 mm crown rises continuously from the surface at X 102 mm and local run 61.468 mm after undoing the tilt. A normal ray through the head traverses the center of the 14 mm deep receiving rail. |
| J050 | Blue / violet bar | Keep adjacent striking surfaces separate | PASS | The 34 mm center pitch and 31 mm widths preserve 3 mm of air at both levels and in the separate convex proxies. |
| J051 | Left cheek / red bar | Leave clearance for the end bar | PASS | The facing edges remain 1.5 mm apart. The apparent shoulder gap does not interrupt the underlying rail seat. |
| J052 | Right cheek / violet bar | Leave clearance for the end bar | PASS | The facing edges remain 1.5 mm apart. The apparent shoulder gap does not interrupt the underlying rail seat. |
| J053 | UCX 01 / left front foot | Approximate the closed volume | PASS | The 12 triangle proxy covers the center of the foot from 0 to 14 mm. |
| J054 | UCX 02 / left rear foot | Approximate the closed volume | PASS | The 12 triangle proxy covers the center of the foot from 0 to 14 mm. |
| J055 | UCX 03 / left cheek | Approximate the closed volume | PASS | The 12 triangle wedge follows the board slope and sits at 14 mm on the foot pair. |
| J056 | UCX 04 / front rail | Approximate the closed volume | PASS | The 12 triangle box shares the rail span and the 16 by 14 mm tilted section before chamfers. |
| J057 | UCX 05 / right front foot | Approximate the closed volume | PASS | The 12 triangle proxy covers the center of the foot from 0 to 14 mm. |
| J058 | UCX 06 / right rear foot | Approximate the closed volume | PASS | The 12 triangle proxy covers the center of the foot from 0 to 14 mm. |
| J059 | UCX 07 / right cheek | Approximate the closed volume | PASS | The 12 triangle wedge follows the board slope and sits at 14 mm on the foot pair. |
| J060 | UCX 08 / rear rail | Approximate the closed volume | PASS | The 12 triangle box shares the rail span and the 16 by 14 mm tilted section before chamfers. |
| J061 | UCX 09 / red bar | Approximate the closed volume | PASS | The 16 triangle convex envelope includes the two crown peaks and the lower seating plane. It leaves the neighboring gap free. |
| J062 | UCX 10 / orange bar | Approximate the closed volume | PASS | The 16 triangle convex envelope includes the two crown peaks and the lower seating plane. It leaves the neighboring gap free. |
| J063 | UCX 11 / yellow bar | Approximate the closed volume | PASS | The 16 triangle convex envelope includes the two crown peaks and the lower seating plane. It leaves the neighboring gap free. |
| J064 | UCX 12 / lime bar | Approximate the closed volume | PASS | The 16 triangle convex envelope includes the two crown peaks and the lower seating plane. It leaves the neighboring gap free. |
| J065 | UCX 13 / green bar | Approximate the closed volume | PASS | The 16 triangle convex envelope includes the two crown peaks and the lower seating plane. It leaves the neighboring gap free. |
| J066 | UCX 14 / blue bar | Approximate the closed volume | PASS | The 16 triangle convex envelope includes the two crown peaks and the lower seating plane. It leaves the neighboring gap free. |
| J067 | UCX 15 / violet bar | Approximate the closed volume | PASS | The 16 triangle convex envelope includes the two crown peaks and the lower seating plane. It leaves the neighboring gap free. |

### Findings

- **S2-01 [S2]** — `All four slotted fastener marks on the outer cheeks, at both ends of each rail`
  - *Observed*: Sampling the metallic mask through the exported face UVs places the front and rear screw centers at approximately (Y,Z) = (-32.48,48.40) and (50.19,72.11) mm. The corresponding rail end centroids are (-39.40,48.42) and (43.26,72.12) mm. Each screw axis is about 6.93 mm aft of the target in all three files, leaving just 1.34 to 1.35 mm to the edge of the receiving wood.
  - *Impact*: The marked heads span about 9.2 mm. A perpendicular shaft over 2.7 mm in diameter would break through the edge, and even a 2.5 mm shaft would leave roughly 0.1 mm of wood. These four fasteners give an unreliable account of how the thin frame is held together.
  - *Fix*: Project the actual rail end centroids straight through the side boards. Shift the slotted details about 6.93 mm toward the front in every affected texture channel. Recheck the centers against the rail ends in both levels and the GLB, retaining the existing rail seats.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-26T05:16:28.958829+00:00`
- **Severity**: `S0=1`, `S1=1`, `S2=0`, `S3=0`
- **Blind Identification**: A small toy xylophone with seven rainbow bars of graduated length, two gold pegs per bar, and a pale wooden frame on four short feet.
- **Summary**: The seven graduated bars and the open wooden frame read clearly. Sectioning the exported solids exposes four unsupported rail ends and fourteen integral caps with no engagement below the bars. The 1,734-triangle GLB and FBX and the 1,034-triangle LOD1 agree. All 15 display shells are closed and outward facing. Both UV channels have positive triangle areas and no overlap on either FBX diagonal. Reimport views and dimensions agree, including the open underside.

### Structural Review

- **fastening**: Both rails terminate on uncut side panels. The four slotted screw marks are surface detail only. The fourteen gold domes rise 4.03 mm from the bar faces and end as part of the solid bars. Each bar rests flat on two angled rails. No pin crosses the bar underside. The four small wood pads are in broad compression under the cheeks.
- **load_path**: Vertical force on a bar has two 391.5 square mm seats in the main mesh and two 418.5 square mm seats in LOD1. The 238 mm rails end on vertical faces that lack a shear seat or fastener. This interrupts the route into the side panels. From each panel the two feet have 217.2 square mm each against the panel and the floor.
- **stability**: The uniform-density center projects 75.20 mm inside the foot hull. Adding a vertical load equal to the total weight at the least favorable projected vertex still leaves 30.63 mm. The fifteen convex proxies preserve the two support rails, seven separate bars, side panels and four ground patches totaling 864 square mm at zero height. Overall balance does not secure the loose members.
- **material_grain_direction**: Fine grain runs along the cross rails and the length of the side panels. The small feet show vertical grain. Colored coatings and reflective gold caps are distinct. All six 1024-square maps match the GLB channels and smoothness conversion.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Red tone bar | FAIL |
| P002 | Red front gold head | FAIL |
| P003 | Red rear gold head | FAIL |
| P004 | Orange tone bar | FAIL |
| P005 | Orange front gold head | FAIL |
| P006 | Orange rear gold head | FAIL |
| P007 | Yellow tone bar | FAIL |
| P008 | Yellow front gold head | FAIL |
| P009 | Yellow rear gold head | FAIL |
| P010 | Lime tone bar | FAIL |
| P011 | Lime front gold head | FAIL |
| P012 | Lime rear gold head | FAIL |
| P013 | Green tone bar | FAIL |
| P014 | Green front gold head | FAIL |
| P015 | Green rear gold head | FAIL |
| P016 | Blue tone bar | FAIL |
| P017 | Blue front gold head | FAIL |
| P018 | Blue rear gold head | FAIL |
| P019 | Purple tone bar | FAIL |
| P020 | Purple front gold head | FAIL |
| P021 | Purple rear gold head | FAIL |
| P022 | Front rail | FAIL |
| P023 | Rear rail | FAIL |
| P024 | Left side panel | FAIL |
| P025 | Left front slotted screw detail | FAIL |
| P026 | Left front foot | PASS |
| P027 | Left rear slotted screw detail | FAIL |
| P028 | Left rear foot | PASS |
| P029 | Right side panel | FAIL |
| P030 | Right front slotted screw detail | FAIL |
| P031 | Right front foot | PASS |
| P032 | Right rear slotted screw detail | FAIL |
| P033 | Right rear foot | PASS |
| P034 | Left front foot proxy | PASS |
| P035 | Left rear foot proxy | PASS |
| P036 | Left cheek proxy | PASS |
| P037 | Front rail proxy | PASS |
| P038 | Right front foot proxy | PASS |
| P039 | Right rear foot proxy | PASS |
| P040 | Right cheek proxy | PASS |
| P041 | Rear rail proxy | PASS |
| P042 | Red bar proxy | PASS |
| P043 | Orange bar proxy | PASS |
| P044 | Yellow bar proxy | PASS |
| P045 | Lime bar proxy | PASS |
| P046 | Green bar proxy | PASS |
| P047 | Blue bar proxy | PASS |
| P048 | Purple bar proxy | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Red front head / bar | Retain the bar | FAIL | At x = -102 mm the dome is part of the unbored bar. There is no shaft below the face. See S1-01. |
| J002 | Red bar / front rail | Inclined seat and lateral restraint | FAIL | Bearing areas are 391.5 and 418.5 square mm at the two levels. No engagement along the pin axis. See S1-01. |
| J003 | Red rear head / bar | Retain the bar | FAIL | At x = -102 mm the dome is part of the unbored bar. There is no shaft below the face. See S1-01. |
| J004 | Red bar / rear rail | Inclined seat and lateral restraint | FAIL | Bearing areas are 391.5 and 418.5 square mm at the two levels. No engagement along the pin axis. See S1-01. |
| J005 | Orange front head / bar | Retain the bar | FAIL | At x = -68 mm the dome is part of the unbored bar. There is no shaft below the face. See S1-01. |
| J006 | Orange bar / front rail | Inclined seat and lateral restraint | FAIL | Bearing areas are 391.5 and 418.5 square mm at the two levels. No engagement along the pin axis. See S1-01. |
| J007 | Orange rear head / bar | Retain the bar | FAIL | At x = -68 mm the dome is part of the unbored bar. There is no shaft below the face. See S1-01. |
| J008 | Orange bar / rear rail | Inclined seat and lateral restraint | FAIL | Bearing areas are 391.5 and 418.5 square mm at the two levels. No engagement along the pin axis. See S1-01. |
| J009 | Red / Orange | Separate the two bars | PASS | The 34 mm spacing and 31 mm widths preserve a 3 mm clear gap. |
| J010 | Yellow front head / bar | Retain the bar | FAIL | At x = -34 mm the dome is part of the unbored bar. There is no shaft below the face. See S1-01. |
| J011 | Yellow bar / front rail | Inclined seat and lateral restraint | FAIL | Bearing areas are 391.5 and 418.5 square mm at the two levels. No engagement along the pin axis. See S1-01. |
| J012 | Yellow rear head / bar | Retain the bar | FAIL | At x = -34 mm the dome is part of the unbored bar. There is no shaft below the face. See S1-01. |
| J013 | Yellow bar / rear rail | Inclined seat and lateral restraint | FAIL | Bearing areas are 391.5 and 418.5 square mm at the two levels. No engagement along the pin axis. See S1-01. |
| J014 | Orange / Yellow | Separate the two bars | PASS | The 34 mm spacing and 31 mm widths preserve a 3 mm clear gap. |
| J015 | Lime front head / bar | Retain the bar | FAIL | At x = 0 mm the dome is part of the unbored bar. There is no shaft below the face. See S1-01. |
| J016 | Lime bar / front rail | Inclined seat and lateral restraint | FAIL | Bearing areas are 391.5 and 418.5 square mm at the two levels. No engagement along the pin axis. See S1-01. |
| J017 | Lime rear head / bar | Retain the bar | FAIL | At x = 0 mm the dome is part of the unbored bar. There is no shaft below the face. See S1-01. |
| J018 | Lime bar / rear rail | Inclined seat and lateral restraint | FAIL | Bearing areas are 391.5 and 418.5 square mm at the two levels. No engagement along the pin axis. See S1-01. |
| J019 | Yellow / Lime | Separate the two bars | PASS | The 34 mm spacing and 31 mm widths preserve a 3 mm clear gap. |
| J020 | Green front head / bar | Retain the bar | FAIL | At x = 34 mm the dome is part of the unbored bar. There is no shaft below the face. See S1-01. |
| J021 | Green bar / front rail | Inclined seat and lateral restraint | FAIL | Bearing areas are 391.5 and 418.5 square mm at the two levels. No engagement along the pin axis. See S1-01. |
| J022 | Green rear head / bar | Retain the bar | FAIL | At x = 34 mm the dome is part of the unbored bar. There is no shaft below the face. See S1-01. |
| J023 | Green bar / rear rail | Inclined seat and lateral restraint | FAIL | Bearing areas are 391.5 and 418.5 square mm at the two levels. No engagement along the pin axis. See S1-01. |
| J024 | Lime / Green | Separate the two bars | PASS | The 34 mm spacing and 31 mm widths preserve a 3 mm clear gap. |
| J025 | Blue front head / bar | Retain the bar | FAIL | At x = 68 mm the dome is part of the unbored bar. There is no shaft below the face. See S1-01. |
| J026 | Blue bar / front rail | Inclined seat and lateral restraint | FAIL | Bearing areas are 391.5 and 418.5 square mm at the two levels. No engagement along the pin axis. See S1-01. |
| J027 | Blue rear head / bar | Retain the bar | FAIL | At x = 68 mm the dome is part of the unbored bar. There is no shaft below the face. See S1-01. |
| J028 | Blue bar / rear rail | Inclined seat and lateral restraint | FAIL | Bearing areas are 391.5 and 418.5 square mm at the two levels. No engagement along the pin axis. See S1-01. |
| J029 | Green / Blue | Separate the two bars | PASS | The 34 mm spacing and 31 mm widths preserve a 3 mm clear gap. |
| J030 | Purple front head / bar | Retain the bar | FAIL | At x = 102 mm the dome is part of the unbored bar. There is no shaft below the face. See S1-01. |
| J031 | Purple bar / front rail | Inclined seat and lateral restraint | FAIL | Bearing areas are 391.5 and 418.5 square mm at the two levels. No engagement along the pin axis. See S1-01. |
| J032 | Purple rear head / bar | Retain the bar | FAIL | At x = 102 mm the dome is part of the unbored bar. There is no shaft below the face. See S1-01. |
| J033 | Purple bar / rear rail | Inclined seat and lateral restraint | FAIL | Bearing areas are 391.5 and 418.5 square mm at the two levels. No engagement along the pin axis. See S1-01. |
| J034 | Blue / Purple | Separate the two bars | PASS | The 34 mm spacing and 31 mm widths preserve a 3 mm clear gap. |
| J035 | Left panel / Red bar | Outer bar clearance | PASS | The panel is 1.5 mm outside the nearest bar edge in both levels. |
| J036 | Left panel / front rail | Transfer rail shear into the panel | FAIL | The rail stops at x = -119 mm against the unbroken vertical panel. Seat depth is zero. See S0-01. |
| J037 | Left front screw mark / rail end | Secure the end through the side | FAIL | Only the slot appears in the material. No screw or receiving bore reaches the end. See S0-01. |
| J038 | Left panel / Left front foot | Compression pad | PASS | A 217.2 square mm face meets the panel at height 14 mm and y = -72 mm. |
| J039 | Left front foot / floor | Flat bearing | PASS | The pad reaches zero height on 217.2 square mm at both levels. |
| J040 | Left panel / rear rail | Transfer rail shear into the panel | FAIL | The rail stops at x = -119 mm against the unbroken vertical panel. Seat depth is zero. See S0-01. |
| J041 | Left rear screw mark / rail end | Secure the end through the side | FAIL | Only the slot appears in the material. No screw or receiving bore reaches the end. See S0-01. |
| J042 | Left panel / Left rear foot | Compression pad | PASS | A 217.2 square mm face meets the panel at height 14 mm and y = 72 mm. |
| J043 | Left rear foot / floor | Flat bearing | PASS | The pad reaches zero height on 217.2 square mm at both levels. |
| J044 | Right panel / Purple bar | Outer bar clearance | PASS | The panel is 1.5 mm outside the nearest bar edge in both levels. |
| J045 | Right panel / front rail | Transfer rail shear into the panel | FAIL | The rail stops at x = 119 mm against the unbroken vertical panel. Seat depth is zero. See S0-01. |
| J046 | Right front screw mark / rail end | Secure the end through the side | FAIL | Only the slot appears in the material. No screw or receiving bore reaches the end. See S0-01. |
| J047 | Right panel / Right front foot | Compression pad | PASS | A 217.2 square mm face meets the panel at height 14 mm and y = -72 mm. |
| J048 | Right front foot / floor | Flat bearing | PASS | The pad reaches zero height on 217.2 square mm at both levels. |
| J049 | Right panel / rear rail | Transfer rail shear into the panel | FAIL | The rail stops at x = 119 mm against the unbroken vertical panel. Seat depth is zero. See S0-01. |
| J050 | Right rear screw mark / rail end | Secure the end through the side | FAIL | Only the slot appears in the material. No screw or receiving bore reaches the end. See S0-01. |
| J051 | Right panel / Right rear foot | Compression pad | PASS | A 217.2 square mm face meets the panel at height 14 mm and y = 72 mm. |
| J052 | Right rear foot / floor | Flat bearing | PASS | The pad reaches zero height on 217.2 square mm at both levels. |
| J053 | Proxy 01 / Left front foot | Simple collision fit | PASS | The convex foot reaches zero on 216 square mm. |
| J054 | Proxy 02 / Left rear foot | Simple collision fit | PASS | The convex foot reaches zero on 216 square mm. |
| J055 | Proxy 03 / Left cheek | Simple collision fit | PASS | The panel covers the same 13.5 mm width above the feet. |
| J056 | Proxy 04 / Front rail | Simple collision fit | PASS | The convex rail follows the 238 mm span below the angled seats. |
| J057 | Proxy 05 / Right front foot | Simple collision fit | PASS | The convex foot reaches zero on 216 square mm. |
| J058 | Proxy 06 / Right rear foot | Simple collision fit | PASS | The convex foot reaches zero on 216 square mm. |
| J059 | Proxy 07 / Right cheek | Simple collision fit | PASS | The panel covers the same 13.5 mm width above the feet. |
| J060 | Proxy 08 / Rear rail | Simple collision fit | PASS | The convex rail follows the 238 mm span below the angled seats. |
| J061 | Proxy 09 / Red bar | Simple collision fit | PASS | The convex hull follows the inclined bar and both cap peaks, preserving the side clearance. |
| J062 | Proxy 10 / Orange bar | Simple collision fit | PASS | The convex hull follows the inclined bar and both cap peaks, preserving the side clearance. |
| J063 | Proxy 11 / Yellow bar | Simple collision fit | PASS | The convex hull follows the inclined bar and both cap peaks, preserving the side clearance. |
| J064 | Proxy 12 / Lime bar | Simple collision fit | PASS | The convex hull follows the inclined bar and both cap peaks, preserving the side clearance. |
| J065 | Proxy 13 / Green bar | Simple collision fit | PASS | The convex hull follows the inclined bar and both cap peaks, preserving the side clearance. |
| J066 | Proxy 14 / Blue bar | Simple collision fit | PASS | The convex hull follows the inclined bar and both cap peaks, preserving the side clearance. |
| J067 | Proxy 15 / Purple bar | Simple collision fit | PASS | The convex hull follows the inclined bar and both cap peaks, preserving the side clearance. |

### Findings

- **S0-01 [S0]** — `All four cross-rail ends at the left and right cheeks`
  - *Observed*: Both rails span x = -119 to +119 mm. At each screw axis a solid cheek fills the next 13.5 mm outboard. All four ends meet vertical faces over 220.875 square mm with 0 mm insertion. The visible screw slots have no matching shafts, bores or keyed seats in either detail level.
  - *Impact*: The frame shows fasteners but supplies no bearing or mechanical engagement to carry the rails and seven bars into the cheeks.
  - *Fix*: Seat each rail in a matching shallow housing with a bottom shoulder or model engaged dowels or screws and matching bores. Preserve cheek wall thickness and check all four ends in axial section in both levels.
- **S1-01 [S1]** — `Fourteen gold pin heads across both support rails`
  - *Observed*: Each cap is continuous with a 10 mm thick solid bar. In coordinates normal to the 16 degree slope the rail spans 50.4045 to 64.4045 mm and the bar begins at 64.4045 mm across every pin axis. Neither mating face has a hole, projection or stop.
  - *Impact*: The apparent pins cannot locate the bars on the incline or keep their spacing under a strike.
  - *Fix*: Give both rows real locating pins seated in the rails, with matching clearance holes through the bars. Keep the caps above the faces and verify clearance, insertion and the open bar gaps in the exported meshes.

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T05:50:13.165612+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A small wooden toy xylophone with seven rainbow bars, two golden pin heads on each bar and sloping wooden side rails on short feet.
- **Summary**: A small xylophone is readable from the graduated color bars, paired pin rows and open wood frame. I checked the four rail ends, feet, both bar supports, pin seats and undersides in additional close views and sections. All 29 closed pieces remain present in the GLB and main FBX at 1,988 triangles and the LOD at 1,680. The 50 physical component contacts are consistent across all three files. The notched sides in the LOD contain concave 25-corner faces. I tested their original polygon boundaries and used constrained triangulation to preserve the cutouts. In both UV sets the 1,438 main and 1,074 reduced FBX polygons are valid with zero area overlaps. The resulting triangles and GLB also have no UV overlap or collapse, crossed surfaces or reversed normals. The reimport comparison preserves the two rows, material assignments and 265 by 190 by 100.21 mm envelope.

### Structural Review

- **fastening**: Each metal pin has a square shank through a larger hole in the painted bar and a fitted socket in the wood rail. Every head covers the bar opening. The rails bear in machined notches through the sloped side pieces. The slotted end details are surface relief. Actual bearing comes from the wood shoulders. All four foot blocks have flat attachment surfaces.
- **load_path**: The seven bars each rest across two rails 86 mm apart along the slope. Both ends of each rail have a real bottom seat in the side pieces. Load passes through these two sides to four solid feet. The side cutouts and bar holes provide clearance where needed, with no unintended penetrations.
- **stability**: The four contact pads at x=+/-125.75 and y=+/-72 mm are level at zero. In both meshes the uniform-volume center projects at least 74.97 mm inside their support hull. The 15 convex collision pieces retain the open underside and gaps between bars. Each proxy foot fits inside the corresponding actual contact pad.
- **material_grain_direction**: Side grain follows the 190 mm length and the transverse rails carry grain along their span. Sampled color changes are lower along both wood members than across them. Fine paint texture has no strong transverse grain. The paired heads are metallic while the colored tops and pale wood are dielectric. The six 1024-square map files match the packed and unpacked material channels including smoothness. The four end slots read as shallow, flush hardware.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Red bar, 174 mm long | PASS |
| P002 | Red bar low pin and head | PASS |
| P003 | Red bar high pin and head | PASS |
| P004 | Orange bar, 166 mm long | PASS |
| P005 | Orange bar low pin and head | PASS |
| P006 | Orange bar high pin and head | PASS |
| P007 | Yellow bar, 158 mm long | PASS |
| P008 | Yellow bar low pin and head | PASS |
| P009 | Yellow bar high pin and head | PASS |
| P010 | Lime bar, 150 mm long | PASS |
| P011 | Lime bar low pin and head | PASS |
| P012 | Lime bar high pin and head | PASS |
| P013 | Green bar, 142 mm long | PASS |
| P014 | Green bar low pin and head | PASS |
| P015 | Green bar high pin and head | PASS |
| P016 | Blue bar, 134 mm long | PASS |
| P017 | Blue bar low pin and head | PASS |
| P018 | Blue bar high pin and head | PASS |
| P019 | Violet bar, 126 mm long | PASS |
| P020 | Violet bar low pin and head | PASS |
| P021 | Violet bar high pin and head | PASS |
| P022 | Left notched cheek | PASS |
| P023 | Left low foot | PASS |
| P024 | Left high foot | PASS |
| P025 | Right notched cheek | PASS |
| P026 | Right low foot | PASS |
| P027 | Right high foot | PASS |
| P028 | Low cross rail with two end shoulders | PASS |
| P029 | High cross rail with two end shoulders | PASS |
| P030 | Collision hull 01, left low foot | PASS |
| P031 | Collision hull 02, left high foot | PASS |
| P032 | Collision hull 03, left cheek | PASS |
| P033 | Collision hull 04, low rail | PASS |
| P034 | Collision hull 05, right low foot | PASS |
| P035 | Collision hull 06, right high foot | PASS |
| P036 | Collision hull 07, right cheek | PASS |
| P037 | Collision hull 08, high rail | PASS |
| P038 | Collision hull 09, red bar | PASS |
| P039 | Collision hull 10, orange bar | PASS |
| P040 | Collision hull 11, yellow bar | PASS |
| P041 | Collision hull 12, lime bar | PASS |
| P042 | Collision hull 13, green bar | PASS |
| P043 | Collision hull 14, blue bar | PASS |
| P044 | Collision hull 15, violet bar | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Red bar / low rail | Bear the bar on the inclined support | PASS | The 174 mm bar at x=-102 mm is 10 mm thick. Its lower face bears on 461.28 square mm here at both detail levels. |
| J002 | Red low pin / red bar | Locate the bar with side clearance | PASS | The 3.10 mm square shank clears the 3.94 mm opening by 0.42 mm per side. The head seats over 68.82 square mm in the main mesh and 60.24 in the LOD. |
| J003 | Red low pin / low rail | Anchor the pin below the bar | PASS | All four shank walls fit the rail for 9.5 mm, totaling 117.8 square mm of contact. The tip leaves 0.4 mm to the socket floor and 4.1 mm of wood remains below the socket. |
| J004 | Collision hull 09 / hull 04 | Keep bar collision on its rail | PASS | The two convex pieces meet over 496 square mm. The bar proxy spans the small pin opening. |
| J005 | Red bar / high rail | Bear the bar on the inclined support | PASS | The 174 mm bar at x=-102 mm is 10 mm thick. Its lower face bears on 461.28 square mm here at both detail levels. |
| J006 | Red high pin / red bar | Locate the bar with side clearance | PASS | The 3.10 mm square shank clears the 3.94 mm opening by 0.42 mm per side. The head seats over 68.82 square mm in the main mesh and 60.24 in the LOD. |
| J007 | Red high pin / high rail | Anchor the pin below the bar | PASS | All four shank walls fit the rail for 9.5 mm, totaling 117.8 square mm of contact. The tip leaves 0.4 mm to the socket floor and 4.1 mm of wood remains below the socket. |
| J008 | Collision hull 09 / hull 08 | Keep bar collision on its rail | PASS | The two convex pieces meet over 496 square mm. The bar proxy spans the small pin opening. |
| J009 | Orange bar / low rail | Bear the bar on the inclined support | PASS | The 166 mm bar at x=-68 mm is 10 mm thick. Its lower face bears on 461.28 square mm here at both detail levels. |
| J010 | Orange low pin / orange bar | Locate the bar with side clearance | PASS | The 3.10 mm square shank clears the 3.94 mm opening by 0.42 mm per side. The head seats over 68.82 square mm in the main mesh and 60.24 in the LOD. |
| J011 | Orange low pin / low rail | Anchor the pin below the bar | PASS | All four shank walls fit the rail for 9.5 mm, totaling 117.8 square mm of contact. The tip leaves 0.4 mm to the socket floor and 4.1 mm of wood remains below the socket. |
| J012 | Collision hull 10 / hull 04 | Keep bar collision on its rail | PASS | The two convex pieces meet over 496 square mm. The bar proxy spans the small pin opening. |
| J013 | Orange bar / high rail | Bear the bar on the inclined support | PASS | The 166 mm bar at x=-68 mm is 10 mm thick. Its lower face bears on 461.28 square mm here at both detail levels. |
| J014 | Orange high pin / orange bar | Locate the bar with side clearance | PASS | The 3.10 mm square shank clears the 3.94 mm opening by 0.42 mm per side. The head seats over 68.82 square mm in the main mesh and 60.24 in the LOD. |
| J015 | Orange high pin / high rail | Anchor the pin below the bar | PASS | All four shank walls fit the rail for 9.5 mm, totaling 117.8 square mm of contact. The tip leaves 0.4 mm to the socket floor and 4.1 mm of wood remains below the socket. |
| J016 | Collision hull 10 / hull 08 | Keep bar collision on its rail | PASS | The two convex pieces meet over 496 square mm. The bar proxy spans the small pin opening. |
| J017 | Red bar / orange bar | Keep the bars separate | PASS | The 34 mm center spacing leaves 3.0 mm between the widest edges, 4.2 mm on the LOD and 3.0 mm on the proxies. |
| J018 | Yellow bar / low rail | Bear the bar on the inclined support | PASS | The 158 mm bar at x=-34 mm is 10 mm thick. Its lower face bears on 461.28 square mm here at both detail levels. |
| J019 | Yellow low pin / yellow bar | Locate the bar with side clearance | PASS | The 3.10 mm square shank clears the 3.94 mm opening by 0.42 mm per side. The head seats over 68.82 square mm in the main mesh and 60.24 in the LOD. |
| J020 | Yellow low pin / low rail | Anchor the pin below the bar | PASS | All four shank walls fit the rail for 9.5 mm, totaling 117.8 square mm of contact. The tip leaves 0.4 mm to the socket floor and 4.1 mm of wood remains below the socket. |
| J021 | Collision hull 11 / hull 04 | Keep bar collision on its rail | PASS | The two convex pieces meet over 496 square mm. The bar proxy spans the small pin opening. |
| J022 | Yellow bar / high rail | Bear the bar on the inclined support | PASS | The 158 mm bar at x=-34 mm is 10 mm thick. Its lower face bears on 461.28 square mm here at both detail levels. |
| J023 | Yellow high pin / yellow bar | Locate the bar with side clearance | PASS | The 3.10 mm square shank clears the 3.94 mm opening by 0.42 mm per side. The head seats over 68.82 square mm in the main mesh and 60.24 in the LOD. |
| J024 | Yellow high pin / high rail | Anchor the pin below the bar | PASS | All four shank walls fit the rail for 9.5 mm, totaling 117.8 square mm of contact. The tip leaves 0.4 mm to the socket floor and 4.1 mm of wood remains below the socket. |
| J025 | Collision hull 11 / hull 08 | Keep bar collision on its rail | PASS | The two convex pieces meet over 496 square mm. The bar proxy spans the small pin opening. |
| J026 | Orange bar / yellow bar | Keep the bars separate | PASS | The 34 mm center spacing leaves 3.0 mm between the widest edges, 4.2 mm on the LOD and 3.0 mm on the proxies. |
| J027 | Lime bar / low rail | Bear the bar on the inclined support | PASS | The 150 mm bar at x=0 mm is 10 mm thick. Its lower face bears on 461.28 square mm here at both detail levels. |
| J028 | Lime low pin / lime bar | Locate the bar with side clearance | PASS | The 3.10 mm square shank clears the 3.94 mm opening by 0.42 mm per side. The head seats over 68.82 square mm in the main mesh and 60.24 in the LOD. |
| J029 | Lime low pin / low rail | Anchor the pin below the bar | PASS | All four shank walls fit the rail for 9.5 mm, totaling 117.8 square mm of contact. The tip leaves 0.4 mm to the socket floor and 4.1 mm of wood remains below the socket. |
| J030 | Collision hull 12 / hull 04 | Keep bar collision on its rail | PASS | The two convex pieces meet over 496 square mm. The bar proxy spans the small pin opening. |
| J031 | Lime bar / high rail | Bear the bar on the inclined support | PASS | The 150 mm bar at x=0 mm is 10 mm thick. Its lower face bears on 461.28 square mm here at both detail levels. |
| J032 | Lime high pin / lime bar | Locate the bar with side clearance | PASS | The 3.10 mm square shank clears the 3.94 mm opening by 0.42 mm per side. The head seats over 68.82 square mm in the main mesh and 60.24 in the LOD. |
| J033 | Lime high pin / high rail | Anchor the pin below the bar | PASS | All four shank walls fit the rail for 9.5 mm, totaling 117.8 square mm of contact. The tip leaves 0.4 mm to the socket floor and 4.1 mm of wood remains below the socket. |
| J034 | Collision hull 12 / hull 08 | Keep bar collision on its rail | PASS | The two convex pieces meet over 496 square mm. The bar proxy spans the small pin opening. |
| J035 | Yellow bar / lime bar | Keep the bars separate | PASS | The 34 mm center spacing leaves 3.0 mm between the widest edges, 4.2 mm on the LOD and 3.0 mm on the proxies. |
| J036 | Green bar / low rail | Bear the bar on the inclined support | PASS | The 142 mm bar at x=34 mm is 10 mm thick. Its lower face bears on 461.28 square mm here at both detail levels. |
| J037 | Green low pin / green bar | Locate the bar with side clearance | PASS | The 3.10 mm square shank clears the 3.94 mm opening by 0.42 mm per side. The head seats over 68.82 square mm in the main mesh and 60.24 in the LOD. |
| J038 | Green low pin / low rail | Anchor the pin below the bar | PASS | All four shank walls fit the rail for 9.5 mm, totaling 117.8 square mm of contact. The tip leaves 0.4 mm to the socket floor and 4.1 mm of wood remains below the socket. |
| J039 | Collision hull 13 / hull 04 | Keep bar collision on its rail | PASS | The two convex pieces meet over 496 square mm. The bar proxy spans the small pin opening. |
| J040 | Green bar / high rail | Bear the bar on the inclined support | PASS | The 142 mm bar at x=34 mm is 10 mm thick. Its lower face bears on 461.28 square mm here at both detail levels. |
| J041 | Green high pin / green bar | Locate the bar with side clearance | PASS | The 3.10 mm square shank clears the 3.94 mm opening by 0.42 mm per side. The head seats over 68.82 square mm in the main mesh and 60.24 in the LOD. |
| J042 | Green high pin / high rail | Anchor the pin below the bar | PASS | All four shank walls fit the rail for 9.5 mm, totaling 117.8 square mm of contact. The tip leaves 0.4 mm to the socket floor and 4.1 mm of wood remains below the socket. |
| J043 | Collision hull 13 / hull 08 | Keep bar collision on its rail | PASS | The two convex pieces meet over 496 square mm. The bar proxy spans the small pin opening. |
| J044 | Lime bar / green bar | Keep the bars separate | PASS | The 34 mm center spacing leaves 3.0 mm between the widest edges, 4.2 mm on the LOD and 3.0 mm on the proxies. |
| J045 | Blue bar / low rail | Bear the bar on the inclined support | PASS | The 134 mm bar at x=68 mm is 10 mm thick. Its lower face bears on 461.28 square mm here at both detail levels. |
| J046 | Blue low pin / blue bar | Locate the bar with side clearance | PASS | The 3.10 mm square shank clears the 3.94 mm opening by 0.42 mm per side. The head seats over 68.82 square mm in the main mesh and 60.24 in the LOD. |
| J047 | Blue low pin / low rail | Anchor the pin below the bar | PASS | All four shank walls fit the rail for 9.5 mm, totaling 117.8 square mm of contact. The tip leaves 0.4 mm to the socket floor and 4.1 mm of wood remains below the socket. |
| J048 | Collision hull 14 / hull 04 | Keep bar collision on its rail | PASS | The two convex pieces meet over 496 square mm. The bar proxy spans the small pin opening. |
| J049 | Blue bar / high rail | Bear the bar on the inclined support | PASS | The 134 mm bar at x=68 mm is 10 mm thick. Its lower face bears on 461.28 square mm here at both detail levels. |
| J050 | Blue high pin / blue bar | Locate the bar with side clearance | PASS | The 3.10 mm square shank clears the 3.94 mm opening by 0.42 mm per side. The head seats over 68.82 square mm in the main mesh and 60.24 in the LOD. |
| J051 | Blue high pin / high rail | Anchor the pin below the bar | PASS | All four shank walls fit the rail for 9.5 mm, totaling 117.8 square mm of contact. The tip leaves 0.4 mm to the socket floor and 4.1 mm of wood remains below the socket. |
| J052 | Collision hull 14 / hull 08 | Keep bar collision on its rail | PASS | The two convex pieces meet over 496 square mm. The bar proxy spans the small pin opening. |
| J053 | Green bar / blue bar | Keep the bars separate | PASS | The 34 mm center spacing leaves 3.0 mm between the widest edges, 4.2 mm on the LOD and 3.0 mm on the proxies. |
| J054 | Violet bar / low rail | Bear the bar on the inclined support | PASS | The 126 mm bar at x=102 mm is 10 mm thick. Its lower face bears on 461.28 square mm here at both detail levels. |
| J055 | Violet low pin / violet bar | Locate the bar with side clearance | PASS | The 3.10 mm square shank clears the 3.94 mm opening by 0.42 mm per side. The head seats over 68.82 square mm in the main mesh and 60.24 in the LOD. |
| J056 | Violet low pin / low rail | Anchor the pin below the bar | PASS | All four shank walls fit the rail for 9.5 mm, totaling 117.8 square mm of contact. The tip leaves 0.4 mm to the socket floor and 4.1 mm of wood remains below the socket. |
| J057 | Collision hull 15 / hull 04 | Keep bar collision on its rail | PASS | The two convex pieces meet over 496 square mm. The bar proxy spans the small pin opening. |
| J058 | Violet bar / high rail | Bear the bar on the inclined support | PASS | The 126 mm bar at x=102 mm is 10 mm thick. Its lower face bears on 461.28 square mm here at both detail levels. |
| J059 | Violet high pin / violet bar | Locate the bar with side clearance | PASS | The 3.10 mm square shank clears the 3.94 mm opening by 0.42 mm per side. The head seats over 68.82 square mm in the main mesh and 60.24 in the LOD. |
| J060 | Violet high pin / high rail | Anchor the pin below the bar | PASS | All four shank walls fit the rail for 9.5 mm, totaling 117.8 square mm of contact. The tip leaves 0.4 mm to the socket floor and 4.1 mm of wood remains below the socket. |
| J061 | Collision hull 15 / hull 08 | Keep bar collision on its rail | PASS | The two convex pieces meet over 496 square mm. The bar proxy spans the small pin opening. |
| J062 | Blue bar / violet bar | Keep the bars separate | PASS | The 34 mm center spacing leaves 3.0 mm between the widest edges, 4.2 mm on the LOD and 3.0 mm on the proxies. |
| J063 | Left cheek / end bar | Maintain clearance to the frame | PASS | The side starts at an absolute x of 119 mm. The end bar stops at 117.5 mm and at 116.9 mm in the reduced mesh. |
| J064 | Left cheek / low rail | Seat the rail end in the side notch | PASS | The 16 mm rail fits the 16.24 mm notch and bears on 185.5 square mm. The end is inset 0.25 mm from the outside face. Its screw relief sits inside this boundary. |
| J065 | Left low foot / cheek | Support the frame at the corner | PASS | The flat foot top and cheek bottom share 217.2 square mm at height 14 mm in both detail levels. |
| J066 | Left low foot / plane | Provide level support | PASS | The beveled foot ends in a 12 by 18.1 mm pad at z=0. No lower vertex protrudes. |
| J067 | Collision hull 03 / hull 04 | Support the rail proxy inside the cheek | PASS | At the section 125 mm from center the rail enters the simplified side over 208.62 square mm. The visible timber uses a notch here. |
| J068 | Collision hull 01 / hull 03 and plane | Match the corner support | PASS | The proxy foot bears on 216 square mm at z=0 and shares 216 square mm with the side at height 14. Its base falls entirely inside the visible pad. |
| J069 | Left cheek / high rail | Seat the rail end in the side notch | PASS | The 16 mm rail fits the 16.24 mm notch and bears on 185.5 square mm. The end is inset 0.25 mm from the outside face. Its screw relief sits inside this boundary. |
| J070 | Left high foot / cheek | Support the frame at the corner | PASS | The flat foot top and cheek bottom share 217.2 square mm at height 14 mm in both detail levels. |
| J071 | Left high foot / plane | Provide level support | PASS | The beveled foot ends in a 12 by 18.1 mm pad at z=0. No lower vertex protrudes. |
| J072 | Collision hull 03 / hull 08 | Support the rail proxy inside the cheek | PASS | At the section 125 mm from center the rail enters the simplified side over 208.62 square mm. The visible timber uses a notch here. |
| J073 | Collision hull 02 / hull 03 and plane | Match the corner support | PASS | The proxy foot bears on 216 square mm at z=0 and shares 216 square mm with the side at height 14. Its base falls entirely inside the visible pad. |
| J074 | Right cheek / end bar | Maintain clearance to the frame | PASS | The side starts at an absolute x of 119 mm. The end bar stops at 117.5 mm and at 116.9 mm in the reduced mesh. |
| J075 | Right cheek / low rail | Seat the rail end in the side notch | PASS | The 16 mm rail fits the 16.24 mm notch and bears on 185.5 square mm. The end is inset 0.25 mm from the outside face. Its screw relief sits inside this boundary. |
| J076 | Right low foot / cheek | Support the frame at the corner | PASS | The flat foot top and cheek bottom share 217.2 square mm at height 14 mm in both detail levels. |
| J077 | Right low foot / plane | Provide level support | PASS | The beveled foot ends in a 12 by 18.1 mm pad at z=0. No lower vertex protrudes. |
| J078 | Collision hull 07 / hull 04 | Support the rail proxy inside the cheek | PASS | At the section 125 mm from center the rail enters the simplified side over 208.62 square mm. The visible timber uses a notch here. |
| J079 | Collision hull 05 / hull 07 and plane | Match the corner support | PASS | The proxy foot bears on 216 square mm at z=0 and shares 216 square mm with the side at height 14. Its base falls entirely inside the visible pad. |
| J080 | Right cheek / high rail | Seat the rail end in the side notch | PASS | The 16 mm rail fits the 16.24 mm notch and bears on 185.5 square mm. The end is inset 0.25 mm from the outside face. Its screw relief sits inside this boundary. |
| J081 | Right high foot / cheek | Support the frame at the corner | PASS | The flat foot top and cheek bottom share 217.2 square mm at height 14 mm in both detail levels. |
| J082 | Right high foot / plane | Provide level support | PASS | The beveled foot ends in a 12 by 18.1 mm pad at z=0. No lower vertex protrudes. |
| J083 | Collision hull 07 / hull 08 | Support the rail proxy inside the cheek | PASS | At the section 125 mm from center the rail enters the simplified side over 208.62 square mm. The visible timber uses a notch here. |
| J084 | Collision hull 06 / hull 07 and plane | Match the corner support | PASS | The proxy foot bears on 216 square mm at z=0 and shares 216 square mm with the side at height 14. Its base falls entirely inside the visible pad. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

ねじ中心を桟の中心線に移動。左右の側板を厚くして桟の両端を受け、音板14枚に穴を開けて真鍮のピンを通し、桟に9.5mm差し込んだ。
