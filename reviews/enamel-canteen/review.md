# Independent Adversarial 3D Review — `enamel-canteen`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T06:36:10.304800+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A flattened turquoise canteen with a black ribbed screw cap and a double-stitched brown leather harness around its waist and underneath.
- **Summary**: The cap, enamel flask and stitched cradle read clearly from the anonymous view. The folded strap forms a real bearing surface under the vessel, and both ends disappear inside the raised waist band without a visible cut-through. All three visual exports and both collision solids retain this support arrangement.

### Structural Review

- **fastening**: The cap flares over the recessed circular neck. The waist belt is a continuous raised zone of the closed exterior. Each end of the separate cradle passes under the belt from 52 to 53.5 mm height, with both tips entirely enclosed by 52.6 mm. The hidden overlap is consistent with an inset joint.
- **load_path**: The enamel base begins at 2 mm, inside the 3 mm cradle pad. The pad transmits the central load to the floor. Its two upright ends follow the lower contours into opposite sides of the belt, which surrounds the widest section of the flask.
- **stability**: The flat 886.61 square mm strap footprint surrounds the uniform-volume center projection with 14.2 mm of support in its narrow direction. Both visual detail levels sit at zero height. The 840 square mm proxy patch lies entirely inside the visible support.
- **material_grain_direction**: The pale enamel has a smooth broad reflection. The more diffuse leather shows fine irregular grain and paired pale seams following each strap, including the underside and both tight outer curves. The dark cap ribs run axially around the grip. These surfaces remain dielectric in the exported textures.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Curved lower flask | PASS |
| P002 | Left shoulder | PASS |
| P003 | Right shoulder | PASS |
| P004 | Circular neck | PASS |
| P005 | Recessed cap seat | PASS |
| P006 | Ribbed cap skirt | PASS |
| P007 | Beveled cap crown | PASS |
| P008 | Waist band front | PASS |
| P009 | Waist band back | PASS |
| P010 | Left belt turn | PASS |
| P011 | Right belt turn | PASS |
| P012 | Upper belt edge and seam | PASS |
| P013 | Lower belt edge and seam | PASS |
| P014 | Front cradle leg and stitching | PASS |
| P015 | Rear cradle leg and stitching | PASS |
| P016 | Front return | PASS |
| P017 | Rear return | PASS |
| P018 | Sole of cradle | PASS |
| P019 | Main collision hull | PASS |
| P020 | Neck and cap collision hull | PASS |
| P021 | Visual texture atlas | PASS |
| P022 | Lightmap atlas | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Cradle sole / floor | Provide level support | PASS | Both mesh levels have a planar leather pad spanning 28.4 by 32 mm at height zero. |
| J002 | Cradle sole / flask bottom | Bear the vessel | PASS | The central pad fills Z 0 to 3 mm and the flask begins at 2 mm. The hidden 1 mm overlap leaves 2 mm of visible leather with no gap. |
| J003 | Front return / sole | Keep the sling continuous | PASS | At Y -24 mm the strap spans heights 3.64 to 7.63 mm and the flask starts at 6.28 mm. The fold remains one closed piece. |
| J004 | Front leg / flask | Fit the wall without piercing the visible surface | PASS | At height 32 mm the leg runs from 31.30 to 34.31 mm off center against a 32.30 mm vessel radius along this line. The exposed skin stays outside the flask. |
| J005 | Front end / waist band | Tuck the leg under the circumferential band | PASS | A vertical probe 34 mm off center finds the band at 52 mm and the strap to 53.5 mm. No exposed blunt end appears in either detail level. |
| J006 | Rear return / sole | Keep the sling continuous | PASS | At Y 24 mm the strap spans heights 3.64 to 7.63 mm and the flask starts at 6.28 mm. The fold remains one closed piece. |
| J007 | Rear leg / flask | Fit the wall without piercing the visible surface | PASS | At height 32 mm the leg runs from 31.30 to 34.31 mm off center against a 32.30 mm vessel radius along this line. The exposed skin stays outside the flask. |
| J008 | Rear end / waist band | Tuck the leg under the circumferential band | PASS | A vertical probe 34 mm off center finds the band at 52 mm and the strap to 53.5 mm. No exposed blunt end appears in either detail level. |
| J009 | Left belt turn / front and rear spans | Wrap the flask | PASS | The belt stays continuous around the narrow tip. Both stitch lines follow the turn without an exposed break. |
| J010 | Left shoulder / neck | Transition into the closure | PASS | The shoulder tapers to a 16.1 mm neck radius at 123 mm height. The shell has no open edge there. |
| J011 | Right belt turn / front and rear spans | Wrap the flask | PASS | The belt stays continuous around the narrow tip. Both stitch lines follow the turn without an exposed break. |
| J012 | Right shoulder / neck | Transition into the closure | PASS | The shoulder tapers to a 16.1 mm neck radius at 123 mm height. The shell has no open edge there. |
| J013 | Lower waist edge / lower flask | Stand proud of the enamel | PASS | The cross section grows from a 33.4 mm half depth below the edge to 36 mm at the belt face. The leather edge is beveled. |
| J014 | Upper waist edge / shoulder | Return to the glazed wall | PASS | The belt rolls in at height 74 mm and returns to about 33.36 mm half depth at 74.5 mm. |
| J015 | Neck / cap | Seat the closure | PASS | The neck steps down to radius 15 mm below a cap flare to 18.1 mm at Z 131 mm. No light gap or protruding neck is visible. |
| J016 | Cap skirt / crown | Finish the grip | PASS | The radius contracts from 19 mm to 17 mm through the upper bevel and the crown closes at 152 mm. |
| J017 | Main collision hull / floor | Align collision and appearance | PASS | The 28 by 30 mm proxy face at zero height lies inside the leather support, with a measured intersection of 840 square mm. |
| J018 | Main hull / cap hull | Avoid a collision gap at the neck | PASS | The two convex solids share a 3 mm height interval. Their overlapping section at height 114 mm measures 922.34 square mm. |
| J019 | GLB / FBX / reduced FBX | Retain the silhouette, contact and material | PASS | 1960, 1960 and 1480 triangles respectively. The two oriented closed components at each level span 192 by 72 by 152 mm. No intracomponent crossing or inverted shading normal was found. |
| J020 | Texture UVs / lightmap UVs | Preserve clean maps | PASS | Both layouts in each visual export are within the unit square and have no collapsed or overlapping triangle area. |
| J021 | Standalone / embedded maps | Preserve the finish | PASS | All six 1024 square image files match their GLB channels including the inverted roughness used for smoothness. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
