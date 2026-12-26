# Independent Adversarial 3D Review — `new-year-soba-bowl`

- **Final Verdict**: **PASS** (Round 3)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T14:10:34+09:00`
- **Severity**: `S0=0`, `S1=1`, `S2=0`, `S3=0`
- **Blind Identification**: A deep blue striped bowl of soba noodles in broth with one tempura shrimp, scallion slices and a pink-edged half-round fish cake.
- **Summary**: A readable tempura soba serving, with a stable glazed bowl, a generous reveal above the broth, a pink fish cake and three intact tail fins. The upper scallion cuts visibly into two separate slices. The step survives the LOD change and an oblique view with the bowl in place.

### Structural Review

- **fastening**: The foot, body, lip, recess and soup surface are a continuous mesh. The fish cake and fried shrimp sink partway into the serving. Three fins enter the same battered end. Four scallions meet the liquid, with a fifth spanning two of them.
- **load_path**: At Z=92 the projected uniform-solid centers of the shrimp with fins and the fish cake have 9.86/10.24 and 4.27/4.30 mm of clearance within the hulls of their wetted sections. The top scallion has support on both sides, but the cut faces cross deeply. The bowl loads its annular foot.
- **stability**: On Z=0 the full/reduced contact annuli have inner and outer radii 35.8 and 41, 64/48 vertices and areas 1246.58/1240.34 square mm. Underbody center is recessed by 6. Uniform-solid centroids (-0.20,0.16,62.05) and (-0.18,0.15,62.23) have margins 40.54/40.41 within the support polygons.
- **material_grain_direction**: Vertical glaze stripes follow the bowl profile. Rough mottled batter, smoother orange fins, a smooth steamed fish cake with a pink skin, concentric scallion leaves and curved soba ribbons beneath the liquid are distinct. Desaturated and repeated views retain readable food silhouettes. No grime or persistent white highlights on the dish.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0 | Glazed bowl, recessed foot, broth and noodle surface | PASS |
| 1 | Fried shrimp in batter | PASS |
| 2 | Forward orange tail fin | PASS |
| 3 | Middle orange tail fin | PASS |
| 4 | Rear orange tail fin | PASS |
| 5 | Leaning fish cake with a pink rim | PASS |
| 6 | Scallion at (-63,-4), 9.5 thick | PASS |
| 7 | Lower scallion at (-43.3,20), 9.9 thick | FAIL F01 |
| 8 | Lower scallion at (-68,25.4), 10.4 thick | FAIL F01 |
| 9 | Scallion at (-34.3,44), 8.8 thick | PASS |
| 10 | Upper scallion at (-55,22.6), 9.6 thick | FAIL F01 |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0 to table | Seat the annular foot | PASS | Foot and proxy touch Z=0. Continuous rise to bowl shoulder, clear recessed underside. |
| J02 | 0 wall to broth | Hold contents below rim | PASS | The integral inner wall ends at radius 86. No daylight, pierced vessel or top overflow. |
| J03 | 0 to 1 | Partially submerged batter | PASS | Lowest Z=78.71/79.58. Broad seat under the battered body. Raised tail clears the rim. |
| J04 | 1 to 2 | Front fin inserted | PASS | Full and reduced root crossings at Z=122.88 to 128.47 and 122.26 to 129.53. Free tip capped. |
| J05 | 1 to 3 | Middle fin inserted | PASS | Root exits at Z=124.90 to 129.88 and 124.67 to 129.60. Distinct free end. |
| J06 | 1 to 4 | Rear fin inserted | PASS | Root exits at Z=122.48 to 128.57 and 122.74 to 128.15. No detached tip. |
| J07 | 0 to 5 | Sink lower edge of leaning slice | PASS | Bottom reaches Z=85.54, 6.46 below liquid. The cut face stays inside the bowl and the back clears the batter. |
| J08 | 0 to 6 | Scallion on broth | PASS | Lowest Z=88.65/88.68. Cut ring and through hole intact. |
| J09 | 0 to 7 | Scallion on broth | PASS | Lowest Z=88.41 in both. The lower rim is immersed. |
| J10 | 0 to 8 | Scallion on broth | PASS | Lowest Z=88.69/88.72. No ceramic intersection. |
| J11 | 0 to 9 | Scallion on broth | PASS | Lowest Z=88.69/88.75. Other slices clear the open center. |
| J12 | 7 to 10 | Support a separate upper slice | FAIL F01 | The two flat faces intersect by 0.493 to 1.500 full and 0.526 to 1.460 reduced across their overlapping footprints. |
| J13 | 8 to 10 | Support the opposite side | FAIL F01 | The upper slice cuts 2.021 to 2.261 into the lower one, 2.025 to 2.248 reduced. The visible rim is interrupted. |

### Findings

- **F01 [S1]** — `Scallion stack at (-55,22.6), parts 7 and 8 against 10, above Z=97.5`
  - *Observed*: Intersections of the annular footprints and their fitted cut planes show the 9.6 thick upper ring buried into the two separate lower slices across 132.49 and 120.38 square mm. At (-56.383,28.648) the top slice starts at Z=98.881 while the lower slice continues to 101.142. On that side 15.96 mm of the outer rim is sunk by at least 2.02 mm. LOD1 loses 16.16 mm of rim there. On the other side another 17.39/16.38 mm of rim intersects the cut face.
  - *Impact*: With the bowl assembled, oblique views from both sides show abrupt steps where the lower cut surfaces run into the upper ring. The three slices look fused despite their separate cut faces and open centers.
  - *Fix*: Adjust the heights and tilts of the two supporting cut faces and fit the upper ring to both. Keep any seating overlap confined to a narrow contact. Check the side silhouettes, the central hole, and section depths again at both levels.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-26T14:38:21+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A dark blue pinstriped bowl of soba noodles in broth with one golden shrimp tempura, green onion rounds and a slice of pink-edged fish cake.
- **Summary**: The striped bowl, noodle surface and shrimp with three tail blades read clearly. The upper onion now bears on two lower rings in both meshes. The supplied AO used on the reduced mesh leaves a triangular near-black mark on exposed batter beside the rear tail blade.

### Structural Review

- **fastening**: The rim, filled center and recessed foot form a closed body. Six toppings emerge through the liquid plane. All three tail roots are contained in batter. The fifth onion ring bridges two others on coincident, oppositely facing surfaces.
- **load_path**: The shrimp and fish cake have their projected uniform-solid centers inside their respective intersections with the fill. The upper onion bridges two slices which both enter the broth. The filled bowl carries the arrangement onto the annular base.
- **stability**: Actual foot contact spans radii 35.8 to 41 at Z0, area 1246.58/1240.34 square mm. The full and reduced projected centroids lie 40.54/40.41 mm inside the support hull. The lower onion contacts have a combined stability margin of 9.775/9.273 mm around the center of the upper ring.
- **material_grain_direction**: Light ceramic stripes follow the curved profile. The noodles are raised by the normal pattern on the flat broth. Concentric cut rings, pink fish cake border and irregular batter are distinct from the glaze, also at reduced scale. The exposed AO wedge at the blade root is isolated in F01.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0 | Blue ceramic bowl with unglazed annulus, recessed foot, lip and filled noodle surface | PASS |
| 1 | Tempura coating and tapered shrimp body | FAIL F01 |
| 2 | low red-orange tail blade | PASS |
| 3 | middle red-orange tail blade | PASS |
| 4 | rear red-orange tail blade | PASS |
| 5 | Inclined semicircular fish cake with pink border | PASS |
| 6 | Lower cut green onion ring 6 | PASS |
| 7 | Lower cut green onion ring 7 | PASS |
| 8 | Lower cut green onion ring 8 | PASS |
| 9 | Lower cut green onion ring 9 | PASS |
| 10 | Upper bridging cut green onion ring 10 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0 foot to floor | Keep raised center clear | PASS | Z0 under the entire annulus, with center recessed to Z6. The side rises to Z14.5 and runs into the flared body. |
| J02 | 0 lip to fill | Contain the liquid and noodles | PASS | 4 mm top lip between radii 90 and 94 at Z108. The inside descends to radius 86 and Z92, giving 16 mm of freeboard. |
| J03 | 1 to 0 | Partially submerge the battered shrimp | PASS | Lowest point 78.708/79.585. The footprint at Z92 contains the projected center including the tail with margin 5.94 in GLB, 5.97 in the FBX fan and 6.89 reduced. Clear of the bowl wall. |
| J04 | 2 to 1 | Embed the blade base in the coating | PASS | Parity rays from all seven full and five reduced root vertices start inside the batter. The blade emerges at Z122.88 to 128.47 / 122.26 to 129.53. No blade-to-blade crossings. |
| J05 | 3 to 1 | Embed the blade base in the coating | PASS | Parity rays from all seven full and five reduced root vertices start inside the batter. The blade emerges at Z124.90 to 129.88 / 124.67 to 129.60. No blade-to-blade crossings. |
| J06 | 4 to 1 | Embed the blade base in the coating | FAIL F01 | Parity rays from all seven full and five reduced root vertices start inside the batter. The blade emerges at Z122.48 to 128.57 / 122.74 to 128.15. No blade-to-blade crossings. AO leaks beyond this root on LOD1. |
| J07 | 5 to 0 | Seat slice in broth | PASS | The lower edge enters to Z85.536. Its waterline encloses the projected center with margin 4.27/4.30. The pink edge is clear above the broth. |
| J08 | 6 to 0 | Seat the ring at the fill | PASS | Lowest point Z88.649/88.679 below Z92. Center inside the waterline hull by 11.687/11.093. Hollow center retained. |
| J09 | 7 to 0 | Seat the ring at the fill | PASS | Lowest point Z88.523/88.540 below Z92. Center inside the waterline hull by 11.330/10.729. Hollow center retained. |
| J10 | 8 to 0 | Seat the ring at the fill | PASS | Lowest point Z88.973/88.939 below Z92. Center inside the waterline hull by 11.081/10.466. Hollow center retained. |
| J11 | 9 to 0 | Seat the ring at the fill | PASS | Lowest point Z88.694/88.750 below Z92. Center inside the waterline hull by 10.516/9.956. Hollow center retained. |
| J12 | 10 to 7 | Seat one side of the top ring | PASS | Projected contact 132.490/120.339 square mm. Extremal gaps across every triangle intersection within 0.00000524 mm, including GLB. |
| J13 | 10 to 8 | Seat the other side of the top ring | PASS | Projected contact 120.379/108.372 square mm. Extremal gaps within 0.00000513 mm. No stepped penetration on either side. |

### Findings

- **F01 [S2]** — `LOD1 batter, triangle 649 beside blade 4 at (48.527,45.701,123.525), UV0 (0.95511,0.02220)`
  - *Observed*: The supplied AO leaves a sharply triangular shadow extending from the tail onto open yellow batter. At this visible sample, 1.349 mm from the nearest tail surface, bilinear AO is 0.36/255. Just 0.60 mm away on the same triangle it is 164.13/255. A 256-ray cosine hemisphere over 25 mm at those two points gives open fractions equivalent to 238 and 240/255. The corresponding full-detail view reads 162 at both samples.
  - *Impact*: Applying the supplied AO to the reduced FBX turns the exposed coating almost black in ambient lighting at this tail root. It reads as an angular hole on the rear close view and appears only on reduction.
  - *Fix*: Align the reduced batter UVs and tail outline with the shared occlusion footprint or rebake the local AO for the reduced surface. Check the rear blade from above and behind with AO enabled, preserving the physical root seats and both onion contacts.

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T06:05:28.554449+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A dark striped ceramic bowl of noodles in broth, likely tempura soba, topped with a fried shrimp, sliced scallions and a pink-edged fish cake.
- **Summary**: The striped bowl, soba, tempura, fish cake and scallion stack read clearly from above and on approach. The broth and noodles share a textured surface at 92 mm inside a modeled lip. All eleven shells are closed and consistently wound. The GLB and main FBX contain 1,964 triangles each and the reduced FBX contains 1,380. Neither UV set has collapsed or overlapping triangle area. The six sheets and six published preview files agree with the geometry and the supplied reimport comparison. No unsupported piece or unintended crossing appeared in the contact checks.

### Structural Review

- **fastening**: A continuous ceramic profile links the recessed base to the rim. The filling is part of the same closed volume. The shrimp, fish cake and four lower rings sit partly below the liquid surface. A fifth ring bridges two lower rings. Three tail lobes insert separately into the batter.
- **load_path**: The shrimp including its tail projects inside the support at the surface by more than 6 mm under either tested quad split. The upper scallion projects more than 9 mm inside its two bearing patches. The contents load the body and foot ring.
- **stability**: The level foot at zero height is 5.2 mm wide. The volume centroid projects over 40 mm inside its support polygon at both detail levels. A solid octagonal proxy simplifies the foot recess and touches the same floor. The other two hulls approximate the bowl and rising shrimp.
- **material_grain_direction**: Vertical cream stripes follow the flared dark glaze and end above the plain foot. The warmer strands carry normal detail across the broth. The batter is coarse, the shell lobes orange, the fish cake smooth and the scallion cut faces ringed. All six 1024-square maps correspond to the embedded channels.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Ceramic wall and rim | PASS |
| P002 | Recessed foot | PASS |
| P003 | Integrated broth and soba surface | PASS |
| P004 | Battered shrimp | PASS |
| P005 | Low tail lobe | PASS |
| P006 | Middle tail lobe | PASS |
| P007 | High tail lobe | PASS |
| P008 | Fish cake | PASS |
| P009 | Scallion ring 1 | PASS |
| P010 | Scallion ring 2 | PASS |
| P011 | Scallion ring 3 | PASS |
| P012 | Scallion ring 4 | PASS |
| P013 | Scallion ring 5 | PASS |
| P014 | Foot collision hull | PASS |
| P015 | Body collision hull | PASS |
| P016 | Shrimp collision hull | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Foot / ground | Continuous level bearing | PASS | The annular land from 35.8 to 41 mm radius contacts 1,246.58 square mm at full detail and 1,240.34 at reduced detail. The central recess clears the floor by 6 mm. |
| J002 | Foot / bowl | Carry the body | PASS | A continuous closed profile rises from the foot into the curved body without a second intersecting base. |
| J003 | Broth / wall | Contain the food | PASS | The 86 mm radius surface shares its perimeter with the inner wall at 92 mm. The 4 mm rim stands 16 mm above it. |
| J004 | Soba / broth | Show immersed strands | PASS | Normal relief and color depict the strands on one surface. No duplicate plane or exposed end cuts through the bowl. |
| J005 | Batter / broth | Support the shrimp | PASS | The batter enters the fill by 13.29 mm and cuts about 1,790 square mm at the liquid line on the GLB. |
| J006 | Low tail lobe / batter | Embed the shell end | PASS | The lobe enters the crust near 118.86 mm and reaches 141.6 mm. Both detail levels retain its separate tip. |
| J007 | Middle tail lobe / batter | Embed the shell end | PASS | The lobe enters the crust near 118.86 mm and reaches 150.6 mm. Both detail levels retain its separate tip. |
| J008 | High tail lobe / batter | Embed the shell end | PASS | The lobe enters the crust near 118.86 mm and reaches 152.6 mm. Both detail levels retain its separate tip. |
| J009 | Batter normals / tail roots | Avoid exposed shading reversals | PASS | One alternate diagonal of a twisted FBX quad gives a negative corner dot product at (58.44, 38.11, 128.70) mm. A vertical ray places that corner inside the middle lobe between 127.21 and 129.54 mm. The GLB split has positive dots and no reversal appears on the exposed join. |
| J010 | Fish cake / broth | Support the sloping slice | PASS | The pink-edged slice starts at 85.54 mm, about 6.46 mm below the surface. Its exposed face clears the rim. |
| J011 | Scallion 1 / broth | Seat the ring | PASS | The lower edge enters the broth by 3.35 mm and spans 414.92 square mm at the full-detail surface. The opening survives simplification. |
| J012 | Scallion 2 / broth | Seat the ring | PASS | The lower edge enters the broth by 3.48 mm and spans 389.39 square mm at the full-detail surface. The opening survives simplification. |
| J013 | Scallion 3 / broth | Seat the ring | PASS | The lower edge enters the broth by 3.03 mm and spans 370.78 square mm at the full-detail surface. The opening survives simplification. |
| J014 | Scallion 4 / broth | Seat the ring | PASS | The lower edge enters the broth by 3.31 mm and spans 334.92 square mm at the full-detail surface. The opening survives simplification. |
| J015 | Scallion 5 / scallion 2 | Support the upper ring | PASS | The opposed faces share 132.86 square mm at full detail and 120.67 at reduced detail. No measurable cut through either ring. |
| J016 | Scallion 5 / scallion 3 | Support the upper ring | PASS | The opposed faces share 120.71 square mm at full detail and 108.67 at reduced detail. No measurable cut through either ring. |
| J017 | Foot hull / visible foot | Ground collision | PASS | Both reach zero. The octagon overlaps 754.02 square mm of the main annulus and 774.03 square mm of the reduced annulus on the floor. |
| J018 | Foot hull / body hull | Continuous support | PASS | The two hulls share 4,754.59 square mm at 15 mm. |
| J019 | Body hull / shrimp hull | Continuous upper proxy | PASS | The sloped hull overlaps the upper body from 100 to 108 mm, with a common section of 2,119 square mm at 104 mm. Its high point is 0.6 mm below the tallest tail tip. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

重ねたねぎの切り口を同じ接触面にそろえました。海老の尾と衣は、形状とUVを両LODで合わせて、衣に残っていた三角形の影を取り除きました。
