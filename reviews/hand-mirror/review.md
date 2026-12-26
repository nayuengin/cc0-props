# Independent Adversarial 3D Review — `hand-mirror`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T05:38:08.384291+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=1`
- **Blind Identification**: A round hand mirror with a brass rim and a dark blue handle with gold edging. The plain gray face gives little sense of reflected surroundings and resembles a magnifier at first glance.
- **Summary**: The circular face, lacquered grip and gold bevel identify a hand mirror. The face has a real recessed edge. Under an angular test light the response changes with view direction. The neutral hero makes this harder to read than the underside and rear views. The GLB and FBX have 1,840 triangles each, and the reduced FBX has 904. All three preserve one closed shell measuring 132 by 14 by 242 mm, with no unintended intersections. Both UV sets have zero collapsed or overlapping triangles in the GLB and under both FBX diagonal choices. Face winding, vertex normals and the GLB tangent frame are consistent. The reduced frontal silhouette overlaps the full one by 99.60 percent of their union.

### Structural Review

- **fastening**: The front seat, raised gold bezel, decorated back and flared grip form one closed body. Continuous shoulders replace a separate joint at the neck. Both faces have an uninterrupted inner ledge. The blossom branch is a surface decoration.
- **load_path**: The circular head feeds into both shoulders of the grip. A transverse slice through the transition at z = 115.025 mm gives 621.9 square mm of solid section at full detail and 623.8 at reduced detail. The narrow grip at z = 85.95 mm retains 284.76 square mm at both levels.
- **stability**: The grip and lower collision hull share the entire 9 by 11.3 mm flat at z = 0. The uniform-density centroid at z = 151.90 mm, or 151.77 mm at reduced detail, projects centrally with only 4.50 mm to the nearest edge. This is a tall, hand-held form with little tolerance for tilt when stood on end.
- **material_grain_direction**: The front disk uses a smooth light neutral base, a metallic value of 253/255, roughness of 28/255 and a flat tangent normal. The blue lacquer reads evenly along both sides of the grip. The raised gold rim has subtle surface variation. The branch and petals lie cleanly on the rear panel. All six 1024-square image maps match the corresponding packed values.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Reflective disk | PASS |
| P002 | Dark inner edge | PASS |
| P003 | Front gold bevel | PASS |
| P004 | Outer barrel of the bezel | PASS |
| P005 | Rear gold bevel | PASS |
| P006 | Lacquered backing | PASS |
| P007 | Branch and blossoms | PASS |
| P008 | Left flared shoulder | PASS |
| P009 | Right flared shoulder | PASS |
| P010 | Waisted grip and gold edges | PASS |
| P011 | Flat heel and rounded corners | PASS |
| P012 | Head collision hull | PASS |
| P013 | Upper shoulder collision hull | PASS |
| P014 | Neck collision hull | PASS |
| P015 | Grip collision hull | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Reflective disk / dark inner edge | Set the perimeter of the mirror | PASS | The optically flat region extends to radius 61.30 mm. A 0.65 mm dark border shares the y = -5.55 mm plane and meets the bezel without a gap. |
| J002 | Inner edge / front gold bevel | Seat the reflective face below the lip | PASS | From radius 61.95 to 64.65 mm the profile rises by 1.45 mm. The entire annulus stays joined in the 80 and 32 sector meshes. |
| J003 | Front bevel / outer barrel | Turn the edge toward the back | PASS | A 1.35 mm radial chamfer carries the outer lip to the 66 mm radius. Side and upper views show a continuous return. |
| J004 | Outer barrel / rear bevel | Close the rim around the backing | PASS | The exposed barrel spans y = -5.65 to +5.65 mm with a matching rear return up to y = 7 mm. |
| J005 | Rear bevel / lacquered backing | Retain the inset rear face | PASS | The gold trim steps down to y = 5.55 mm. The head section through the disk is 11.10 mm thick and closed all the way to the dark border. |
| J006 | Branch and blossoms / backing | Keep the decoration flush | PASS | Side, rear and grazing views show a painted motif on the back face. No competing surface or floating petal geometry occurs. |
| J007 | Left shoulder / bezel | Spread the head load into the handle | PASS | The side wall flares continuously into the bezel. Half-width grows from 16.35 mm at z = 108.9 mm to 25.26 mm at z = 115.025 mm. Oblique views and sections show no cut-through or detached sliver. |
| J008 | Left shoulder / grip | Carry the side and gold trim through the neck | PASS | The joined profile widens from 10.30 mm off center at z = 85.95 mm to 12.50 mm at 101.5 mm. The front and rear edge bevels meet the shoulder. |
| J009 | Right shoulder / bezel | Spread the head load into the handle | PASS | The side wall flares continuously into the bezel. Half-width grows from 16.35 mm at z = 108.9 mm to 25.26 mm at z = 115.025 mm. Oblique views and sections show no cut-through or detached sliver. |
| J010 | Right shoulder / grip | Carry the side and gold trim through the neck | PASS | The joined profile widens from 10.30 mm off center at z = 85.95 mm to 12.50 mm at 101.5 mm. The front and rear edge bevels meet the shoulder. |
| J011 | Grip / heel | Close the end in a rounded transition | PASS | At z = 10.5 mm the section spans 28.21 by 14 mm. It narrows to the centered 9 by 11.3 mm flat without losing the side return. |
| J012 | Heel and grip proxy / ground | Keep the origin and contact consistent | PASS | Both visual levels and the proxy share the same 101.70 square mm contact patch at z = 0, including the corners. |
| J013 | Grip proxy / neck proxy | Close the lower hull junction | PASS | The matching end faces meet over 267.80 square mm at z = 86 mm. |
| J014 | Neck proxy / shoulder proxy | Maintain collision through the flare | PASS | The matching end faces meet over 382.20 square mm at z = 107 mm. |
| J015 | Shoulder proxy / head proxy | Complete the connection below the round head | PASS | At z = 115.024 mm the full shoulder top meets the head over 656.68 square mm. All four convex hulls close. Their combined front projection overlaps the visual outline by 98.98 percent of the union. |

### Findings

- **S3-01 [S3]** — `Neutral hero image, center of the reflective face`
  - *Observed*: The reflected gray field is close in tone to the studio behind the rim. At a glance the circular center can read as a magnifier. The front and underside views and a test with directional environment contrast distinguish the solid reflective surface.
  - *Impact*: The hero conveys the mirror finish less clearly than the other views. The geometry and material already support the intended effect.
  - *Fix*: For the display image, place a broad light or dark card in the reflected field while keeping the camera and silhouette. Preserve the neutral inspection image and leave the face texture free of fixed highlights.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T06:13:11.807754+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A round handheld vanity mirror with a bright metal rim and a flared dark blue handle edged in gold.
- **Summary**: The hand mirror is recognizable in the unlabeled view. I checked all six sheets, the six preview images and independent front, rear, shoulder, rim and end views of the exported geometry. The 132 x 14 x 242 mm main FBX and GLB have 1,840 triangles each. The 904-triangle reduced FBX retains 99.60% front silhouette intersection over union and both inset faces. All three are single closed solids after joining coincident positions. I found no self-crossings, inverted surface normals, zero-area faces or positive-area overlaps on either UV set. Both UV sets have 12 islands with a minimum gap of 20 texels at 1024. The six supplied texture maps agree with the embedded GLB channels, including the smoothness conversion. All three reimports retain scale, two UV layers and material coverage.

### Structural Review

- **fastening**: The reflective center, dark perimeter line, beveled surround, painted reverse and grip meet along shared edges of one shell. A 1.45 mm raised rim protects each face. The flared neck flows into the lower arc on both sides without a detached collar, buried cap or unsupported ornament.
- **load_path**: The 11.10 mm central section thickens to 14 mm across the raised lip. Load passes through both shoulders into a 14 mm deep grip. Cross sections at 109 and 84 mm above the end have 456.20 and 285.58 square mm of material respectively in both versions.
- **stability**: The end and the lower hull share a 9.0 x 11.3 mm contact patch at zero height. Uniform-density balance falls 4.5 mm inside its narrow edge, with the center about 152 mm up. This is a handheld, top-heavy shape with little upright tipping margin. Laid flat, the raised surround and grip share the support plane, with the balance point inside the support polygon in both versions.
- **material_grain_direction**: The pale flowers and gold branch remain continuous across the dark reverse. Fine variations follow the gold surround and the navy grip has a restrained lacquer finish. No exposed directional timber grain is implied. The mirror center samples RGB 235, 237, 240 with metallic 253 and roughness 28 on an eight-bit scale. Its brightness changes with viewing angle in an independent environment-lighting test. The diagonal highlight in the hero is absent from the color map. Actual reflections depend on scene lighting and renderer support.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Reflective circular face | PASS |
| P002 | Narrow dark inner border | PASS |
| P003 | Front lip and outer gold wall | PASS |
| P004 | Reverse lip | PASS |
| P005 | Lacquered back with flowering branch | PASS |
| P006 | Left and right shoulders | PASS |
| P007 | Waisted grip with gold chamfers | PASS |
| P008 | Rounded handle end with flat bearing surface | PASS |
| P009 | UCX 01 head | PASS |
| P010 | UCX 02 lower grip | PASS |
| P011 | UCX 03 waist and upper grip | PASS |
| P012 | UCX 04 shoulder transition | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Mirror face / inner border | Seat the polished face concentrically | PASS | The radius changes from 61.30 to 61.95 mm across the dark line at a constant 5.55 mm offset from the midplane. The flat normals and material separation survive the change from 80 to 32 face sectors. |
| J002 | Inner border / front lip | Protect the reflective surface | PASS | The front edge climbs from the inset to 7 mm at radius 64.65 mm. No crack or second coplanar skin appears in the oblique close views. |
| J003 | Front lip / outer wall / reverse lip | Enclose the disk edge | PASS | Both crests roll into the 66 mm outer radius. The outside wall spans 11.30 mm in depth before the two chamfers. |
| J004 | Reverse lip / painted back | Enclose the recessed reverse | PASS | The opposite radial section returns to the inset at 5.55 mm. The branch terminates at the surround without a floating decal or visible split in the flower design. |
| J005 | Left shoulder / lower arc | Transfer load from the head into the neck | PASS | The left shoulder reaches 21.52 mm from center at 113 mm height at both resolutions. Front and rear chamfers continue into the rim, with no open edge or self-intersection. |
| J006 | Right shoulder / lower arc | Transfer load from the head into the neck | PASS | The right shoulder reaches 21.52 mm from center at 113 mm height at both resolutions. Front and rear chamfers continue into the rim, with no open edge or self-intersection. |
| J007 | Neck / grip | Maintain a solid load-bearing waist | PASS | Width increases from 20.66 mm at 84 mm height to 26.16 mm at 103 mm height. Both versions retain full depth and a continuous section. |
| J008 | Grip / end | Round the grip into a bearing surface | PASS | Both outlines widen to 29.30 mm near 15 mm height and taper to the same flat end. The gold edge follows the curve on both sides. |
| J009 | Handle end / ground / UCX 02 | Align the bottom-centered origin | PASS | The visual and collision floor polygons coincide over 101.70 square mm at zero height for both levels of detail. |
| J010 | UCX 02 / UCX 03 | Join the lower grip to the waist | PASS | The two convex solids abut over 267.80 square mm at 86 mm height with no gap. |
| J011 | UCX 03 / UCX 04 | Widen the proxy at the shoulders | PASS | The solids share 382.20 square mm at 107 mm height with no gap. |
| J012 | UCX 04 / UCX 01 | Join the shoulder proxy to the disk | PASS | The two hulls meet over 656.68 square mm at 115.024 mm height. All four hulls are closed and convex. |
| J013 | Combined hulls / visual shell | Approximate the head and grip without obstructing the waist | PASS | The front, side and top silhouette intersections over union are 98.98%, 96.53% and 99.80% against the main shell. The shallow face recesses are bridged within the raised lip depth. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

表紙の撮影時に細長い光源を映し込み、鏡面と周囲の背景を区別しやすくしました。
