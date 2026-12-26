# Independent Adversarial 3D Review — `tachibana-tree`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T16:21:48+09:00`
- **Severity**: `S0=0`, `S1=1`, `S2=0`, `S3=1`
- **Blind Identification**: A decorative miniature citrus tree bearing orange fruit and white blossoms, planted in a square slatted wooden tub.
- **Summary**: The feet reach the floor, but their horizontal positions differ between the full size tree, the lighter mesh and the collision shape. The entire planter moves by 4.02 mm when detail changes. The trunk, leaf sprays, three fruit and three blossoms form one continuous solid in each version.

### Structural Review

- **fastening**: The ornament is one closed shell from the four raised feet through the ribbed box, soil, trunk, folded foliage and flowers. The six grooves along each face cut 3.4 mm into the surface. The 7 mm rim stands 5 mm above the soil. All eight edges of the trunk base meet the soil in a shared ring.
- **load_path**: Fruit and flowers meet their supporting shoots through closed loops. The shoots branch from a continuous trunk, which enters the planter through a 15.71 mm wide section. Weight transfers through the solid plinth to all four feet. The repeated slats are shaped ribs on the body.
- **stability**: Each 14.6 mm square sole carries 213.16 square mm at zero height. Assuming uniform solid density, the projected centre of mass lies 32.21 mm inside the support hull in the GLB and 32.40 mm inside in the lighter FBX. Both are stable individually. The collision feet match the lighter version alone.
- **material_grain_direction**: The trunk grain rises along the principal stem. The ribs carry vertical lines and the rails carry horizontal marks. The folded leaf surfaces have midribs, the fruit has fine pores and the flowers have distinct pale rims. The colours remain legible in side and rear views.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Left front foot | Flat and integral, with the offset described in F01 |
| P02 | Right front foot | Flat and integral, with the offset described in F01 |
| P03 | Left rear foot | Flat and integral, with the offset described in F01 |
| P04 | Right rear foot | Flat and integral, with the offset described in F01 |
| P05 | Front ribbed wall | Six incised channels between lower and upper rails |
| P06 | Rear ribbed wall | Six incised channels between lower and upper rails |
| P07 | Left ribbed wall | Six incised channels between lower and upper rails |
| P08 | Right ribbed wall | Six incised channels between lower and upper rails |
| P09 | Recessed soil and trunk | An octagonal root continues through the top surface |
| P10 | Lower front leaves | Closed foliage with folded faces and attached tips |
| P11 | Upper right tip | Closed foliage with folded faces and attached tips |
| P12 | Upper left tip | Closed foliage with folded faces and attached tips |
| P13 | Lower left spray | Closed foliage with folded faces and attached tips |
| P14 | Lower right spray | Closed foliage with folded faces and attached tips |
| P15 | Rear centre spray | Closed foliage with folded faces and attached tips |
| P16 | Left fruit spray | Closed foliage with folded faces and attached tips |
| P17 | Right fruit spray | Closed foliage with folded faces and attached tips |
| P18 | Rear left spray | Closed foliage with folded faces and attached tips |
| P19 | Rear right spray | Closed foliage with folded faces and attached tips |
| P20 | Top fruit spray | Closed foliage with folded faces and attached tips |
| P21 | Left fruit | Rounded orange body with a real stalk junction |
| P22 | Right fruit | Rounded orange body with a real stalk junction |
| P23 | Upper fruit | Rounded orange body with a real stalk junction |
| P24 | Left front flower | Petal edges and twig remain connected |
| P25 | Right front flower | Petal edges and twig remain connected |
| P26 | Rear flower | Petal edges and twig remain connected |
| P27 | Collision assembly | Eight closed boxes including four feet, displaced from the visible full size planter |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Left front foot to plinth | Carry the planter | Continuous | The foot rises 4 mm into the shared bottom plane of the base. |
| J02 | Right front foot to plinth | Carry the planter | Continuous | The foot rises 4 mm into the shared bottom plane of the base. |
| J03 | Left rear foot to plinth | Carry the planter | Continuous | The foot rises 4 mm into the shared bottom plane of the base. |
| J04 | Right rear foot to plinth | Carry the planter | Continuous | The foot rises 4 mm into the shared bottom plane of the base. |
| J05 | Left front sole to floor | Level contact | Offset F01 | The visible sole and its collision box each reach zero height. Their centres differ horizontally by 4.02 mm. |
| J06 | Right front sole to floor | Level contact | Offset F01 | The visible sole and its collision box each reach zero height. Their centres differ horizontally by 4.02 mm. |
| J07 | Left rear sole to floor | Level contact | Offset F01 | The visible sole and its collision box each reach zero height. Their centres differ horizontally by 4.02 mm. |
| J08 | Right rear sole to floor | Level contact | Offset F01 | The visible sole and its collision box each reach zero height. Their centres differ horizontally by 4.02 mm. |
| J09 | Front ribs to lower rail | Join the box | Continuous | The entire ribbed section shares the rail boundary at 11 mm. |
| J10 | Front ribs to upper rail | Join the box | Continuous | The entire ribbed section shares the rail boundary at 39 mm. |
| J11 | Rear ribs to lower rail | Join the box | Continuous | The entire ribbed section shares the rail boundary at 11 mm. |
| J12 | Rear ribs to upper rail | Join the box | Continuous | The entire ribbed section shares the rail boundary at 39 mm. |
| J13 | Left ribs to lower rail | Join the box | Continuous | The entire ribbed section shares the rail boundary at 11 mm. |
| J14 | Left ribs to upper rail | Join the box | Continuous | The entire ribbed section shares the rail boundary at 39 mm. |
| J15 | Right ribs to lower rail | Join the box | Continuous | The entire ribbed section shares the rail boundary at 11 mm. |
| J16 | Right ribs to upper rail | Join the box | Continuous | The entire ribbed section shares the rail boundary at 39 mm. |
| J17 | Soil to trunk | Support the canopy | Continuous | The root ring is at 41 mm, surrounded by an uninterrupted 56 mm square soil bed. |
| J18 | Lower front leaves to branch | Support the folded blades | Continuous | 12 shared boundary edges centred at height 73.33 mm in both versions. |
| J19 | Upper right tip to branch | Support the folded blades | Continuous | 4 shared boundary edges centred at height 132.5 mm in both versions. |
| J20 | Upper left tip to branch | Support the folded blades | Continuous | 4 shared boundary edges centred at height 132.5 mm in both versions. |
| J21 | Lower left spray to branch | Support the folded blades | Continuous | 4 shared boundary edges centred at height 72.34 mm in both versions. |
| J22 | Lower right spray to branch | Support the folded blades | Continuous | 4 shared boundary edges centred at height 72.98 mm in both versions. |
| J23 | Rear centre spray to branch | Support the folded blades | Continuous | 4 shared boundary edges centred at height 85.8 mm in both versions. |
| J24 | Left fruit spray to branch | Support the folded blades | Continuous | 6 shared boundary edges centred at height 102.62 mm in both versions. |
| J25 | Right fruit spray to branch | Support the folded blades | Continuous | 6 shared boundary edges centred at height 107.15 mm in both versions. |
| J26 | Rear left spray to branch | Support the folded blades | Continuous | 6 shared boundary edges centred at height 123.07 mm in both versions. |
| J27 | Rear right spray to branch | Support the folded blades | Continuous | 4 shared boundary edges centred at height 121.42 mm in both versions. |
| J28 | Top fruit spray to branch | Support the folded blades | Continuous | 4 shared boundary edges centred at height 128.3 mm in both versions. |
| J29 | Left fruit to shoot | Retain the fruit | Continuous | The joint at height 97.78 mm has a 19.73 square mm section in the main mesh and 18.60 in the lighter one. |
| J30 | Right fruit to shoot | Retain the fruit | Continuous | The joint at height 102.6 mm has a 19.73 square mm section in the main mesh and 18.60 in the lighter one. |
| J31 | Upper fruit to shoot | Retain the fruit | Continuous | The joint at height 127.69 mm has a 19.73 square mm section in the main mesh and 18.60 in the lighter one. |
| J32 | Left front blossom to twig | Retain the petals | Continuous | Four shared edges enclose 5.48 square mm at height 123.38 mm. |
| J33 | Right front blossom to twig | Retain the petals | Continuous | Four shared edges enclose 5.48 square mm at height 126.37 mm. |
| J34 | Rear blossom to twig | Retain the petals | Continuous | Four shared edges enclose 5.48 square mm at height 136.37 mm. |

### Findings

- **F01 [S1]** — `All four feet, complete planter, lighter mesh and collision mesh`
  - *Observed*: In horizontal FBX X and Z coordinates the centroid of the four soles is (-0.5000, -3.9883) mm in the main FBX and GLB, but (0, 0) in the lighter FBX and collision mesh. The offset is 4.0195 mm across all 225 planter vertices.
  - *Impact*: At a common transform the planter slides as the detail level changes. Each collision foot extends nearly 4 mm beyond the corresponding visible sole in depth, more than a quarter of its width.
  - *Fix*: Use one ground reference at the centre of the four soles for all exports. Keep it fixed when reducing crown geometry. Check the four foot rectangles and the trunk centre in both detail levels and the collision mesh at the same transform.
- **F02 [S3]** — `Transition between the green shoots and the three fruit, especially the underside of the left junction`
  - *Observed*: In the full model 39 green corner normals and one petal corner normal lean past the local triangle plane. The minimum dot product is -0.522. The lighter model has 31 such corners. The faces themselves remain correctly wound.
  - *Impact*: The deep crease shows local shading changes in a close side view. No hole or detached part appears with backface culling.
  - *Fix*: Consider splitting the shading normals where the shoot turns into the fruit collar, then compare the same close side view under raking light.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T16:32:59+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A miniature flowering citrus tree bearing orange fruit in a square slatted wooden planter with raised feet.
- **Summary**: A small flowering citrus tree with three fruits sits firmly in a slatted square planter. The four feet, the rails, the recessed soil and the trunk seat occupy the same positions at both levels of detail. The branch and fruit junctions retain their shape and outward shading.

### Structural Review

- **fastening**: The trunk, branches, foliage, fruits, flowers and solid planter are a single connected surface. The trunk emerges through an eight-sided boundary in the soil. Leaves and flowers share edges with their supporting shoots. Each fruit meets a green collar all the way around its neck.
- **load_path**: Three fruit collars and three flower stems lead back into branches that merge with the trunk. The trunk connects directly to the middle of the filled box. Four profiled walls run from the upper rim to the lower rail, which distributes the weight to the four feet.
- **stability**: The four level feet have centers at X and Z plus or minus 27 mm, each bearing on a 14.6 by 14.6 mm square. The uniform-density center projects at least 32.24 mm inside the support hull at both detail levels. The collision feet coincide with those same four squares at Y 0 and meet the box at Y 4 mm.
- **material_grain_direction**: The slats show vertical grain, the rails horizontal grain, and the bark follows the trunk and limbs. Leaf veins point away from the shoots. The soil has a coarse dark surface beneath the rim. Dimpled orange peel and white blossoms with gold centers remain distinct from the foliage.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Lower rail and filled planter | A 72 mm square base spans Y 4 to 11 mm. The four faces have real recessed grooves and form continuous corners. |
| P02 | Upper rail and soil | The 70 mm rim has a 56 mm opening and a 7 mm wood border. The soil lies 5 mm below the top. |
| P03 | Front wall | Six grooves are present at both rail junctions. The 3.4 mm deep profile runs through a 28 mm high panel. |
| P04 | Rear wall | Six grooves are present at both rail junctions. The 3.4 mm deep profile runs through a 28 mm high panel. |
| P05 | Left wall | Six grooves are present at both rail junctions. The 3.4 mm deep profile runs through a 28 mm high panel. |
| P06 | Right wall | Six grooves are present at both rail junctions. The 3.4 mm deep profile runs through a 28 mm high panel. |
| P07 | Front left foot | At X -27, Z 27 mm the full 213.16 square mm sole contacts the ground on both visible levels and the collision mesh. |
| P08 | Front right foot | At X 27, Z 27 mm the full 213.16 square mm sole contacts the ground on both visible levels and the collision mesh. |
| P09 | Rear left foot | At X -27, Z -27 mm the full 213.16 square mm sole contacts the ground on both visible levels and the collision mesh. |
| P10 | Rear right foot | At X 27, Z -27 mm the full 213.16 square mm sole contacts the ground on both visible levels and the collision mesh. |
| P11 | Trunk and branches | The trunk has a closed connection to the soil. Every branch belongs to the same connected wood surface. The fork edges show no exposed caps or self-crossings. |
| P12 | Central front foliage | The folded blades are closed and share a 12-edge attachment with the supporting wood. Both levels retain this attachment. |
| P13 | Right tip foliage | The folded blades are closed and share a 4-edge attachment with the supporting wood. Both levels retain this attachment. |
| P14 | Left tip foliage | The folded blades are closed and share a 4-edge attachment with the supporting wood. Both levels retain this attachment. |
| P15 | Lower left foliage | The folded blades are closed and share a 4-edge attachment with the supporting wood. Both levels retain this attachment. |
| P16 | Lower right foliage | The folded blades are closed and share a 4-edge attachment with the supporting wood. Both levels retain this attachment. |
| P17 | Low rear foliage | The folded blades are closed and share a 4-edge attachment with the supporting wood. Both levels retain this attachment. |
| P18 | Left fruiting foliage | The folded blades are closed and share a 6-edge attachment with the supporting wood. Both levels retain this attachment. |
| P19 | Right fruiting foliage | The folded blades are closed and share a 6-edge attachment with the supporting wood. Both levels retain this attachment. |
| P20 | Upper left foliage | The folded blades are closed and share a 6-edge attachment with the supporting wood. Both levels retain this attachment. |
| P21 | Upper right foliage | The folded blades are closed and share a 4-edge attachment with the supporting wood. Both levels retain this attachment. |
| P22 | Central fruiting foliage | The folded blades are closed and share a 4-edge attachment with the supporting wood. Both levels retain this attachment. |
| P23 | Left fruit | The orange skin closes around a collar 4.78 mm wide in X. The lower-detail version retains the collar position and reduces the peel from 108 to 56 triangles. |
| P24 | Right fruit | The orange skin closes around a collar 4.58 mm wide in X. The lower-detail version retains the collar position and reduces the peel from 108 to 56 triangles. |
| P25 | Upper center fruit | The orange skin closes around a collar 5.13 mm wide in X. The lower-detail version retains the collar position and reduces the peel from 108 to 56 triangles. |
| P26 | Left front blossom | The flower has a formed edge and a 2.47 mm wide stem junction in X. Both levels retain the same 64 triangles. |
| P27 | Right front blossom | The flower has a formed edge and a 2.46 mm wide stem junction in X. Both levels retain the same 64 triangles. |
| P28 | Rear blossom | The flower has a formed edge and a 2.43 mm wide stem junction in X. Both levels retain the same 64 triangles. |
| P29 | Collision mesh | Eight closed boxes represent the four feet, planter, trunk and two crown regions. The crown boxes represent the bulk of the foliage, leaving individual leaf tips outside the simplified volume. |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Front left sole to floor | Flat bearing | Seated | The four ground vertices at X -27 and Z 27 mm about the foot center match the collision corners exactly. The sole is at Y 0 in all visible exports. |
| J02 | Front left foot to lower rail | Structural support | Continuous | All four top corners at Y 4 mm are part of the lower rail and coincide with the top corners of the corresponding collision foot. |
| J03 | Front right sole to floor | Flat bearing | Seated | The four ground vertices at X 27 and Z 27 mm about the foot center match the collision corners exactly. The sole is at Y 0 in all visible exports. |
| J04 | Front right foot to lower rail | Structural support | Continuous | All four top corners at Y 4 mm are part of the lower rail and coincide with the top corners of the corresponding collision foot. |
| J05 | Rear left sole to floor | Flat bearing | Seated | The four ground vertices at X -27 and Z -27 mm about the foot center match the collision corners exactly. The sole is at Y 0 in all visible exports. |
| J06 | Rear left foot to lower rail | Structural support | Continuous | All four top corners at Y 4 mm are part of the lower rail and coincide with the top corners of the corresponding collision foot. |
| J07 | Rear right sole to floor | Flat bearing | Seated | The four ground vertices at X 27 and Z -27 mm about the foot center match the collision corners exactly. The sole is at Y 0 in all visible exports. |
| J08 | Rear right foot to lower rail | Structural support | Continuous | All four top corners at Y 4 mm are part of the lower rail and coincide with the top corners of the corresponding collision foot. |
| J09 | Front wall to lower rail | Integral bottom edge | Continuous | The profiled lower edge joins the rail at Y 11 mm. Each recess extends from 32 to 28.6 mm from the center plane. |
| J10 | Front wall to upper rail | Integral top edge | Continuous | At Y 39 mm the six upper recesses line up with those below. The rail projects 3 mm beyond the outer face. |
| J11 | Rear wall to lower rail | Integral bottom edge | Continuous | The profiled lower edge joins the rail at Y 11 mm. Each recess extends from 32 to 28.6 mm from the center plane. |
| J12 | Rear wall to upper rail | Integral top edge | Continuous | At Y 39 mm the six upper recesses line up with those below. The rail projects 3 mm beyond the outer face. |
| J13 | Left wall to lower rail | Integral bottom edge | Continuous | The profiled lower edge joins the rail at Y 11 mm. Each recess extends from 32 to 28.6 mm from the center plane. |
| J14 | Left wall to upper rail | Integral top edge | Continuous | At Y 39 mm the six upper recesses line up with those below. The rail projects 3 mm beyond the outer face. |
| J15 | Right wall to lower rail | Integral bottom edge | Continuous | The profiled lower edge joins the rail at Y 11 mm. Each recess extends from 32 to 28.6 mm from the center plane. |
| J16 | Right wall to upper rail | Integral top edge | Continuous | At Y 39 mm the six upper recesses line up with those below. The rail projects 3 mm beyond the outer face. |
| J17 | Soil to rim | Recessed fill | Continuous | The 56 mm square fill closes the opening at Y 41 mm. The inner rim rises continuously to Y 46 mm. |
| J18 | Trunk to soil | Root seat | Continuous | Eight shared edges surround a footprint 15.71 mm across at X 0, Y 41, Z 0 mm. The junction is part of the closed volume. |
| J19 | Central front growth to wood | Branch support | Continuous | The 12 shared edges have their boundary center at (-0.17, 73.33, 3.45) mm in the full and lower-detail meshes. No gap separates the shoot from the branch. |
| J20 | Right tip growth to wood | Branch support | Continuous | The 4 shared edges have their boundary center at (2.96, 132.5, -0.5) mm in the full and lower-detail meshes. No gap separates the shoot from the branch. |
| J21 | Left tip growth to wood | Branch support | Continuous | The 4 shared edges have their boundary center at (-2.96, 132.5, -0.5) mm in the full and lower-detail meshes. No gap separates the shoot from the branch. |
| J22 | Lower left growth to wood | Branch support | Continuous | The 4 shared edges have their boundary center at (-23.45, 72.34, -3.56) mm in the full and lower-detail meshes. No gap separates the shoot from the branch. |
| J23 | Lower right growth to wood | Branch support | Continuous | The 4 shared edges have their boundary center at (24.73, 72.98, -2.28) mm in the full and lower-detail meshes. No gap separates the shoot from the branch. |
| J24 | Low rear growth to wood | Branch support | Continuous | The 4 shared edges have their boundary center at (0.18, 85.8, -14.81) mm in the full and lower-detail meshes. No gap separates the shoot from the branch. |
| J25 | Left fruiting growth to wood | Branch support | Continuous | The 6 shared edges have their boundary center at (-24.37, 102.62, 11.05) mm in the full and lower-detail meshes. No gap separates the shoot from the branch. |
| J26 | Right fruiting growth to wood | Branch support | Continuous | The 6 shared edges have their boundary center at (24.61, 107.15, 11.05) mm in the full and lower-detail meshes. No gap separates the shoot from the branch. |
| J27 | Upper left growth to wood | Branch support | Continuous | The 6 shared edges have their boundary center at (-16.99, 123.07, -9.09) mm in the full and lower-detail meshes. No gap separates the shoot from the branch. |
| J28 | Upper right growth to wood | Branch support | Continuous | The 4 shared edges have their boundary center at (16.66, 121.42, -7.06) mm in the full and lower-detail meshes. No gap separates the shoot from the branch. |
| J29 | Central fruiting growth to wood | Branch support | Continuous | The 4 shared edges have their boundary center at (-0.18, 128.3, 15.84) mm in the full and lower-detail meshes. No gap separates the shoot from the branch. |
| J30 | Left fruit to collar | Fruit support | Continuous | The contact ring at (-29.09, 97.78, 16.5) mm has 12 shared edges in the full FBX and GLB and eight at lower detail. No surface cuts through the fruit. |
| J31 | Right fruit to collar | Fruit support | Continuous | The contact ring at (31.73, 102.6, 19.56) mm has 12 shared edges in the full FBX and GLB and eight at lower detail. No surface cuts through the fruit. |
| J32 | Upper center fruit to collar | Fruit support | Continuous | The contact ring at (0, 127.69, 28.15) mm has 12 shared edges in the full FBX and GLB and eight at lower detail. No surface cuts through the fruit. |
| J33 | Left front flower to stem | Blossom seat | Continuous | Both levels have four shared edges around (-35.54, 123.38, 21.82) mm at the back of the petals. The stem ends inside the outline of the flower. |
| J34 | Right front flower to stem | Blossom seat | Continuous | Both levels have four shared edges around (31.59, 126.37, 20.81) mm at the back of the petals. The stem ends inside the outline of the flower. |
| J35 | Rear flower to stem | Blossom seat | Continuous | Both levels have four shared edges around (-23.69, 136.37, -19.8) mm at the back of the petals. The stem ends inside the outline of the flower. |
| J36 | Collision box to trunk and crown | Connected collision volume | Continuous | The trunk starts at the top of the box at 46 mm and reaches 74 mm. The lower crown starts at 71 mm and meets the upper crown over a 4.5 mm interval. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

枝葉の広がりを左右で調整して鉢の位置を両LODと衝突形状で揃え、果実の付け根と花弁で裏を向いた法線を修正した。
