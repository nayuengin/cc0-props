# Independent Adversarial 3D Review — `fukubukuro-lucky-bag`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T04:34:45.093901+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=0`
- **Blind Identification**: A red paper gift bag with a gold fan, white blossoms, folding cream side gussets and two gold rope handles.
- **Summary**: The paper shell has a genuine interior and four working rope seats. Upper gusset shading breaks into triangles, and the collision body seals the open bag. Direct FBX and GLB inspection gave 1,972 triangles, with 1,348 on LOD1. All three reimports agree at 270 by 120 by 364.78 mm. Their three closed shells have positive volume and no reversed corner normals or self-crossings. Neither UV set has a collapsed triangle or a positive-area overlap, including the alternate FBX diagonals.

### Structural Review

- **fastening**: The panel, folds, rim and eyelet throats form a continuous shell. The two handles are separate continuous solids. Each return goes through a true opening and widens inside to a retaining stop. Sectioning normal to each panel confines all crossing pairs to the last 0.25 mm of the shoulder seat. No rope cuts through the free bore or emerges from solid paper.
- **load_path**: A lifted load runs from the 3 mm floor into the folded front and back, through four flared eyelets to the inner stops and along the two loops. The 14.30 mm stops cannot pull straight through the 11.84 mm openings. Both sides close continuously into the base.
- **stability**: The broad bottom patch covers 31,606 square mm at height zero. The uniform-density center projects to its middle with a 59.02 mm margin on both meshes. The convex body proxy rests on the same plane. Its top creates an erroneous support at 265 mm.
- **material_grain_direction**: The cream paper is matte, the fan and blossoms stay flat on the red face and the gold braid follows the two arches. The metallic eyelets and printed surfaces read separately. All six 1024-pixel maps agree with their embedded channels and the inverse roughness alpha. Both gussets show diagonal shading unrelated to the paper folds.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Bottom panel and edge bevel | PASS |
| P002 | Printed front | PASS |
| P003 | Back and lower fold | PASS |
| P004 | Open rim and inner lining | PASS |
| P005 | Left cream gusset | FAIL |
| P006 | Right cream gusset | FAIL |
| P007 | Front braided loop | PASS |
| P008 | Front left flared eyelet | PASS |
| P009 | Front left stopper | PASS |
| P010 | Front right flared eyelet | PASS |
| P011 | Front right stopper | PASS |
| P012 | Rear braided loop | PASS |
| P013 | Rear left flared eyelet | PASS |
| P014 | Rear left stopper | PASS |
| P015 | Rear right flared eyelet | PASS |
| P016 | Rear right stopper | PASS |
| P017 | Convex bag body proxy | FAIL |
| P018 | Handle collision segment 02 | PASS |
| P019 | Handle collision segment 03 | PASS |
| P020 | Handle collision segment 04 | PASS |
| P021 | Handle collision segment 05 | PASS |
| P022 | Handle collision segment 06 | PASS |
| P023 | Handle collision segment 07 | PASS |
| P024 | Handle collision segment 08 | PASS |
| P025 | Handle collision segment 09 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Base / ground | support | PASS | The base is flat at zero under a 3 mm floor. Both axes center on its actual contact patch. |
| J002 | Front panel / base | load transfer | PASS | The sloping paper continues to the beveled foot. The 1.6 mm horizontal separation between inner and outer panels broadens into the floor. |
| J003 | Front panel / rim | closing edge | PASS | The two surfaces turn across a 0.77 mm lip at 265 mm. The central slot remains open. |
| J004 | Rear panel / base | load transfer | PASS | The sloping paper continues to the beveled foot. The 1.6 mm horizontal separation between inner and outer panels broadens into the floor. |
| J005 | Rear panel / rim | closing edge | PASS | The two surfaces turn across a 0.77 mm lip at 265 mm. The central slot remains open. |
| J006 | Left gusset / base | bottom fold | PASS | The bottom edge enters the side wall without a gap. Slices through the lower crease show a distinct inner surface. |
| J007 | Left gusset / front | corner fold | FAIL | The paper connects around the corner. Interior diagonals show false creases above 220 mm. |
| J008 | Left gusset / rear | corner fold | FAIL | The paper connects around the corner. Interior diagonals show false creases above 220 mm. |
| J009 | Left gusset / center fold | inward pleat | PASS | The center ridge turns inward from just over 130 mm off center near the base fold to 78.20 mm at the lip. The opposite pleat stays clear. |
| J010 | Right gusset / base | bottom fold | PASS | The bottom edge enters the side wall without a gap. Slices through the lower crease show a distinct inner surface. |
| J011 | Right gusset / front | corner fold | FAIL | The paper connects around the corner. Interior diagonals show false creases above 220 mm. |
| J012 | Right gusset / rear | corner fold | FAIL | The paper connects around the corner. Interior diagonals show false creases above 220 mm. |
| J013 | Right gusset / center fold | inward pleat | PASS | The center ridge turns inward from just over 130 mm off center near the base fold to 78.20 mm at the lip. The opposite pleat stays clear. |
| J014 | Front left eyelet / panel | reinforcement | PASS | The ring center is at x -51, y -21.6, height 238 mm. The 19 mm outer shoulder returns through a solid rim. |
| J015 | Front left cord / eyelet | threaded return | PASS | At the straight throat the closest polygon clearance is 0.416 mm, or 0.046 mm on LOD1. The bend stays outside the panel. |
| J016 | Front left stop / inner eyelet | retention | PASS | The cord flares from radius 5.47 to 7.15 mm at axial depths 2.25 to 2.41 mm against the 2.50 mm seat. The end is capped at depth 6.50 mm. Local shoulder engagement is hidden within the seat. |
| J017 | Front right eyelet / panel | reinforcement | PASS | The ring center is at x 51, y -21.6, height 238 mm. The 19 mm outer shoulder returns through a solid rim. |
| J018 | Front right cord / eyelet | threaded return | PASS | At the straight throat the closest polygon clearance is 0.416 mm, or 0.046 mm on LOD1. The bend stays outside the panel. |
| J019 | Front right stop / inner eyelet | retention | PASS | The cord flares from radius 5.47 to 7.15 mm at axial depths 2.25 to 2.41 mm against the 2.50 mm seat. The end is capped at depth 6.50 mm. Local shoulder engagement is hidden within the seat. |
| J020 | Front loop / both returns | continuity | PASS | The unbroken arch terminates in two capped shoulders 102 mm apart. There is no unsupported intermediate tip. |
| J021 | Rear left eyelet / panel | reinforcement | PASS | The ring center is at x -51, y 21.6, height 238 mm. The 19 mm outer shoulder returns through a solid rim. |
| J022 | Rear left cord / eyelet | threaded return | PASS | At the straight throat the closest polygon clearance is 0.416 mm, or 0.046 mm on LOD1. The bend stays outside the panel. |
| J023 | Rear left stop / inner eyelet | retention | PASS | The cord flares from radius 5.47 to 7.15 mm at axial depths 2.25 to 2.41 mm against the 2.50 mm seat. The end is capped at depth 6.50 mm. Local shoulder engagement is hidden within the seat. |
| J024 | Rear right eyelet / panel | reinforcement | PASS | The ring center is at x 51, y 21.6, height 238 mm. The 19 mm outer shoulder returns through a solid rim. |
| J025 | Rear right cord / eyelet | threaded return | PASS | At the straight throat the closest polygon clearance is 0.416 mm, or 0.046 mm on LOD1. The bend stays outside the panel. |
| J026 | Rear right stop / inner eyelet | retention | PASS | The cord flares from radius 5.47 to 7.15 mm at axial depths 2.25 to 2.41 mm against the 2.50 mm seat. The end is capped at depth 6.50 mm. Local shoulder engagement is hidden within the seat. |
| J027 | Rear loop / both returns | continuity | PASS | The unbroken arch terminates in two capped shoulders 102 mm apart. There is no unsupported intermediate tip. |
| J028 | Front loop / rear loop | clearance | PASS | The closest opposing bounds leave 22.59 mm of space between the handles at full detail and 23.16 mm at low detail. |
| J029 | UCX_01 / floor | registration | PASS | The 270 by 120 mm collision foot is at 0 mm and centered under the paper bottom. |
| J030 | UCX_01 / open interior | insertion path | FAIL | The convex top closes the entire storage opening at rim height. |
| J031 | UCX_02 / UCX_01 | Front loop anchorage | PASS | The lower segment overlaps the sloping collision wall near the cord return. |
| J032 | UCX_05 / UCX_01 | Front loop anchorage | PASS | The lower segment overlaps the sloping collision wall near the cord return. |
| J033 | UCX_02 / UCX_03 | Front proxy continuity | PASS | The two closed convex segments share three vertices on their end face. The central grip passage stays open. |
| J034 | UCX_03 / UCX_04 | Front proxy continuity | PASS | The two closed convex segments share three vertices on their end face. The central grip passage stays open. |
| J035 | UCX_04 / UCX_05 | Front proxy continuity | PASS | The two closed convex segments share three vertices on their end face. The central grip passage stays open. |
| J036 | UCX_06 / UCX_01 | Rear loop anchorage | PASS | The lower segment overlaps the sloping collision wall near the cord return. |
| J037 | UCX_09 / UCX_01 | Rear loop anchorage | PASS | The lower segment overlaps the sloping collision wall near the cord return. |
| J038 | UCX_06 / UCX_07 | Rear proxy continuity | PASS | The two closed convex segments share three vertices on their end face. The central grip passage stays open. |
| J039 | UCX_07 / UCX_08 | Rear proxy continuity | PASS | The two closed convex segments share three vertices on their end face. The central grip passage stays open. |
| J040 | UCX_08 / UCX_09 | Rear proxy continuity | PASS | The two closed convex segments share three vertices on their end face. The central grip passage stays open. |

### Findings

- **S2-01 [S2]** — `Left and right gussets, from 220 mm above the floor to the upper rim`
  - *Observed*: Oblique close views show a repeated row of alternating light and dark triangles across the cream paper on both sides. The exported corner normals jump by 12.02 to 13.45 degrees along interior diagonals on a single folded panel. The pattern repeats in the full FBX, GLB and LOD1.
  - *Impact*: The individual triangles become visible as extra creases when the light crosses the side panels.
  - *Fix*: Keep the center fold, the return at each corner and the rim sharp. Interpolate normals within each continuous paper face or flatten the twisted strips. Check both sides under raking light after exporting both levels.
- **S2-02 [S2]** — `Collision mesh UCX_01, upper face across the bag mouth`
  - *Observed*: The visible meshes admit a centered vertical 90 by 14 mm prism down between the handles to the 3 mm interior floor. The nearest surface above that floor stays 4.30 mm away at full detail and 4.58 mm away on LOD1. The solid body proxy instead covers all 1,260 square mm of the test footprint at 265 mm.
  - *Impact*: An item lowered into the open bag hits an invisible shelf 262 mm above the visible inner floor.
  - *Fix*: Use a grounded bottom slab and separate convex wall strips that preserve the open center. Retain both handle passages. Check the same vertical path to the floor against the exported collision pieces.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T04:55:09.170332+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A festive red shopping bag with gold cord handles, cream side gussets, a folding fan and blossom print. It suggests a Japanese New Year gift or lucky bag.
- **Summary**: The red fan-and-blossom bag has a hollow folded shell and two independently retained handles. The 1,972-triangle GLB and FBX and the 1,348-triangle lower level have closed orientable surfaces, outward corner normals, and no zero-area or overlapping triangles on either UV set. Tests included both FBX diagonals. The six reloaded views, six previews and both sides of all four grommets agree with the solid geometry. All detected crossings are confined to the embedded shoulders behind the bores.

### Structural Review

- **fastening**: Each of the four cord ends passes through a genuine flared eyelet. The enlarged inner end seats about 0.09 mm into its backing lip. Sections normal to each bore confirm clear stems and a positive stop all around, including on the reduced mesh.
- **load_path**: Both crowns run continuously into paired stops bearing against the inner flanges. The flanges spread tension into the front and rear sheets. Four edge folds and the two central gusset creases connect these sheets to the 3 mm bottom.
- **stability**: The measured 270 by 120 mm base is level at zero. The uniform-volume center projects centrally with about 59 mm to the support boundary at both levels. About 31,465 square mm of the collision base directly coincide with the visible footprint at zero.
- **material_grain_direction**: Fine matte red and ivory paper texture continues across the upright folds. The radial foil and blossom print stays on the front panel. The diagonal cord relief follows each loop and the gold flanges read as hard fittings. The six 1024-square maps match the embedded channels, including inverse roughness in the smoothness alpha.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Lower folded panel and sole | PASS |
| P002 | Printed front sheet | PASS |
| P003 | Rear folded sheet | PASS |
| P004 | Left pleat | PASS |
| P005 | Right pleat | PASS |
| P006 | Eased mouth and hollow liner | PASS |
| P007 | Front cord arch | PASS |
| P008 | Rear cord arch | PASS |
| P009 | Fan, plum blossoms and branches | PASS |
| P010 | Compound collision shape | PASS |
| P011 | Front left flared eyelet | PASS |
| P012 | Front left retaining button | PASS |
| P013 | Front right flared eyelet | PASS |
| P014 | Front right retaining button | PASS |
| P015 | Rear left flared eyelet | PASS |
| P016 | Rear left retaining button | PASS |
| P017 | Rear right flared eyelet | PASS |
| P018 | Rear right retaining button | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Front panel / bottom | Carry the bag body | PASS | The wall and 3 mm floor share a continuous closed shell. The main wall measures about 1.60 mm front to back. |
| J002 | Front sheet / left gusset | Close folded edge | PASS | The outer and inner folds return to the same rim without an open edge or an intersecting seam. |
| J003 | Front left ferrule / sheet | Reinforce a pierced wall | PASS | The through bore at x = -51 mm and height 238 mm has flares on both faces of the sheet. The rim is integral with the wall. |
| J004 | Front left cord / bore | Guide the carrying cord | PASS | Minimum section clearance is 0.416 mm at full detail and 0.046 mm with the reduced stem. The stem clears the octagon. |
| J005 | Front left stop / inner lip | Prevent pull-through | PASS | The stop covers the bore by at least 1.136 mm at full detail and 0.272 mm at the lower level. The slight shoulder insertion stays inside the flange. |
| J006 | Front left proxy leg / wall | Locate the collision arch | PASS | A center cut at 242.1 mm reaches across the corresponding collision wall. The crown remains hollow. |
| J007 | Front sheet / right gusset | Close folded edge | PASS | The outer and inner folds return to the same rim without an open edge or an intersecting seam. |
| J008 | Front right ferrule / sheet | Reinforce a pierced wall | PASS | The through bore at x = 51 mm and height 238 mm has flares on both faces of the sheet. The rim is integral with the wall. |
| J009 | Front right cord / bore | Guide the carrying cord | PASS | Minimum section clearance is 0.416 mm at full detail and 0.046 mm with the reduced stem. The stem clears the octagon. |
| J010 | Front right stop / inner lip | Prevent pull-through | PASS | The stop covers the bore by at least 1.136 mm at full detail and 0.272 mm at the lower level. The slight shoulder insertion stays inside the flange. |
| J011 | Front right proxy leg / wall | Locate the collision arch | PASS | A center cut at 242.1 mm reaches across the corresponding collision wall. The crown remains hollow. |
| J012 | Front collision arch / adjoining segments | Maintain continuous coverage | PASS | Each of the three internal joins shares the three corners of the adjoining end face. |
| J013 | Rear panel / bottom | Carry the bag body | PASS | The wall and 3 mm floor share a continuous closed shell. The main wall measures about 1.60 mm front to back. |
| J014 | Rear sheet / left gusset | Close folded edge | PASS | The outer and inner folds return to the same rim without an open edge or an intersecting seam. |
| J015 | Rear left ferrule / sheet | Reinforce a pierced wall | PASS | The through bore at x = -51 mm and height 238 mm has flares on both faces of the sheet. The rim is integral with the wall. |
| J016 | Rear left cord / bore | Guide the carrying cord | PASS | Minimum section clearance is 0.416 mm at full detail and 0.046 mm with the reduced stem. The stem clears the octagon. |
| J017 | Rear left stop / inner lip | Prevent pull-through | PASS | The stop covers the bore by at least 1.136 mm at full detail and 0.272 mm at the lower level. The slight shoulder insertion stays inside the flange. |
| J018 | Rear left proxy leg / wall | Locate the collision arch | PASS | A center cut at 242.1 mm reaches across the corresponding collision wall. The crown remains hollow. |
| J019 | Rear sheet / right gusset | Close folded edge | PASS | The outer and inner folds return to the same rim without an open edge or an intersecting seam. |
| J020 | Rear right ferrule / sheet | Reinforce a pierced wall | PASS | The through bore at x = 51 mm and height 238 mm has flares on both faces of the sheet. The rim is integral with the wall. |
| J021 | Rear right cord / bore | Guide the carrying cord | PASS | Minimum section clearance is 0.416 mm at full detail and 0.046 mm with the reduced stem. The stem clears the octagon. |
| J022 | Rear right stop / inner lip | Prevent pull-through | PASS | The stop covers the bore by at least 1.136 mm at full detail and 0.272 mm at the lower level. The slight shoulder insertion stays inside the flange. |
| J023 | Rear right proxy leg / wall | Locate the collision arch | PASS | A center cut at 242.1 mm reaches across the corresponding collision wall. The crown remains hollow. |
| J024 | Rear collision arch / adjoining segments | Maintain continuous coverage | PASS | Each of the three internal joins shares the three corners of the adjoining end face. |
| J025 | Left pleat / sole and rim | Fold the side without capping the mouth | PASS | The inward crease rises from the closed bottom into the turned edge without piercing the opposite fold. |
| J026 | Right pleat / sole and rim | Fold the side without capping the mouth | PASS | The inward crease rises from the closed bottom into the turned edge without piercing the opposite fold. |
| J027 | Mouth / liner | Preserve the opening | PASS | The rim encloses a central opening approximately 152.6 by 32.2 mm between opposing folds and faces. |
| J028 | Collision shell / opening | Keep access to the interior | PASS | The 15 closed convex hulls retain about 153 by 30 mm of opening at the rim and 94 to 99 percent silhouette overlap along the principal views. |
| J029 | Visible and collision soles / support plane | Provide flat support | PASS | The proxy floor has about 31,470 square mm of support at zero and shares nearly all of that contact with the visible base. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

Smoothed the corner normals along the folded gussets without blending the hard creases. Split the collision mesh into individual walls and a floor to keep the opening clear.
