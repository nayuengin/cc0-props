# Independent Adversarial 3D Review — `hamaya-arrow`

- **Final Verdict**: **PASS** (Round 4)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T14:07:00+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: Japanese ceremonial arrow, a hamaya, with red and ivory bands, feather vanes, a red cord bow and a small hanging gold bell. The lower end has a gold ferrule.
- **Summary**: The paired fletching, striped shaft and bow read as a ceremonial arrow even when small, desaturated or repeated. A view up at the hanging bell reveals jagged radial breaks in its dark slit. The defect becomes pronounced in the reduced mesh.

### Structural Review

- **fastening**: The shaft, blunt ferrule, collar and cap form a single continuous solid. Both feather roots seat in the shaft and the knot covers both ends of each bow loop and the top of the tail. The eye is set into the bell and the right cord passes through the eye.
- **load_path**: The bell loads the top of the eye against the inside of the right loop. The knot is anchored in the three collar ridges. The body is a hand-held or externally supported ornament. No unsupported trim was found after hiding the shaft and cord separately.
- **stability**: On the tip the two meshes touch Z=0 over 12.000 and 11.314 square mm centered at (0,11.5). Uniform-solid centroids (4.81,8.26,260.68) and (4.75,8.36,261.37) project 3.76 and 3.74 outside those polygons. A hand or rack is needed to hold an arrow upright. The tip is not a standing base.
- **material_grain_direction**: Lengthwise wood grain follows the cylinder. Feather lines follow each sloping vane. Woven red ridges turn with the cord and the smooth bright gold response stays distinct from the dyed wraps. The bell's bottom material discontinuity is detailed in F01.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0 | Continuous shaft, rounded 20 mm ferrule, central wraps and upper cap | PASS |
| 1 | Left vane with 4.038 mm root and 1.288 mm outer tip thickness | PASS |
| 2 | Right vane with mirrored solid edge | PASS |
| 3 | 39 mm bell, flared equator and underside slit | FAIL F01 |
| 4 | Gold suspension eye with open center | PASS |
| 5 | Central red knot | PASS |
| 6 | Left bow loop | PASS |
| 7 | Right load-bearing loop | PASS |
| 8 | Free-ended tie | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0 to tip plane | Rest on blunt tip | PASS | Visible and proxy minima coincide at zero. The 4 mm end is a contact point for display with external support. |
| J02 | 0 to 1 | Left feather socket | PASS | Root X=-5.3 lies inside the radius 7 shaft. The side exits at Z=342.65 to 424.11, or 342.44 to 424.11 in LOD1. |
| J03 | 0 to 2 | Right feather socket | PASS | The opposite X=5.3 root stays buried with matching exit heights. No open underside on either vane. |
| J04 | 0 to 5 | Wrapped collar grips knot | PASS | Intersection spans Z=325.20 to 338.88 full and 325.20 to 337.99 reduced. No opposing surface breaks through the far side. |
| J05 | 5 to 6 | Both left returns terminate in knot | PASS | Contacts span Z=327.53 to 336.61 and 327.79 to 336.33. Neither cap is exposed. |
| J06 | 5 to 7 | Both right returns terminate in knot | PASS | Z=326.96 to 336.89 and 327.11 to 336.69. The loop stays open above the bell. |
| J07 | 5 to 8 | Tail buried at top only | PASS | Enters knot at Z=325.20 to 327.58 and 325.24 to 328.03. Hangs clear of the shaft and bell. |
| J08 | 7 to 4 | Thread through eye | PASS | Axial ray at (23.85,-2.5) sees the cord top at Z=319.349/319.312 against the eye underside at 319.030. The 0.319/0.282 compression is internal to the contact and leaves side clearance. |
| J09 | 4 to 3 | Eye sunk into crown | PASS | Eye low point Z=309.95 and cap Z=313.55. Both sides have a continuous seat and open passage above. |

### Findings

- **F01 [S2]** — `Bell underside, component 3, Z=276.5 around (23.85,-2.50), full triangles 920 to 935 and LOD1 triangles 456 to 467`
  - *Observed*: The dark painted sound slit pinches into a sawtooth fan at the bottom pole. Across the full mesh seam at (22.217,-0.867,276.5) the red and metal channels jump by about 167 and 185. In LOD1 the coincident pole corners of triangles 466 and 467 sample RGB (251,198,97) metal 219 and RGB (36,26,7) metal 0. Bright gold wedges visibly cut into the slit and dark spikes extend beyond its edges.
  - *Impact*: The underside faces a viewer looking up at the suspended ornament. The slit reads as a torn starburst in close view and changes shape on the LOD transition.
  - *Fix*: Map the bottom onto a continuous planar patch with one pole sample, or give the slit its own continuous support geometry. Rebake color and metal masks for the actual UVs of both meshes. Check the entire slit from below and obliquely in both exports.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-26T05:35:35.461074+00:00`
- **Severity**: `S0=0`, `S1=1`, `S2=0`, `S3=0`
- **Blind Identification**: A ceremonial arrow with white fletching, alternating red and pale shaft bands, a gold tip and a small gold bell on a red bow.
- **Summary**: The tapered shaft, bind, paired vanes and threaded bell read clearly in the anonymous view. The underside of the bell fails a close inspection. A painted slit with dark round ends runs over a closed metal surface in both exports and the reduced mesh. The full meshes have 1,928 triangles and the reduced mesh has 924. All three measure 87 by 44 by 465 mm and keep nine closed shells. I checked the two UV sets under both FBX quad splits and in the GLB, with no collapsed triangles or positive-area overlaps. Winding, vertex normals and the GLB tangent frame are consistent.

### Structural Review

- **fastening**: The ferrule, three rolls of binding and upper cap share continuous rings with the shaft. Both vane roots enter the shaft. Each bow loop returns to the knot. The hanging cord passes through the bell eye with a small compression at the top of the opening. The bell has an actual suspension eye but lacks relief at the sound slot.
- **load_path**: The bell crown bears through two roots of the eye, the right cord loop, the central knot and the wrapped collar into the shaft. The free tail hangs clear of the shaft. The vane sockets give broad bearing along the shaft.
- **stability**: The bottom tip and its proxy reach z = 0. The visual contact area is 12.00 square mm at full detail and 11.31 at reduced detail. The uniform-density center projects 3.81 and 3.75 mm outside the respective tip outlines. The shaft requires a grip or another support for upright display. The tip alone cannot hold this pose.
- **material_grain_direction**: Pale grain follows the long shaft. Short oblique striations follow the feather barbs, while finer ribbing follows the red binding. The metallic tip and bell contrast with the matte cord. The six 1024-square maps and packed channels agree. The dark slot loses metallic response yet stays level with the neighboring metal.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Rounded tip and lower ferrule | PASS |
| P002 | Banded wooden shaft | PASS |
| P003 | Upper ferrule and end cap | PASS |
| P004 | Three raised binding turns | PASS |
| P005 | Negative X vane | PASS |
| P006 | Positive X vane | PASS |
| P007 | Knot | PASS |
| P008 | Negative X bow loop | PASS |
| P009 | Positive X suspension loop | PASS |
| P010 | Free tail | PASS |
| P011 | Bell eye | PASS |
| P012 | Bell body and equator | PASS |
| P013 | Bell sound slot and paired ports | FAIL |
| P014 | Tapered tip proxy | PASS |
| P015 | Shaft proxy | PASS |
| P016 | Negative and positive vane proxies | PASS |
| P017 | Bell and bow proxies | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Tip / lower ferrule | Transfer force through the rounded end | PASS | A continuous taper grows from a 2 mm contact radius to 10 mm at z = 15 mm. |
| J002 | Lower ferrule / shaft | Seat around the wood | PASS | The shared rings step down to the 7 mm shaft radius at z = 55.2 mm without a split or an exposed overlap. |
| J003 | Shaft / top cap | Close the upper end | PASS | The radius steps from 7 to 7.7 mm and tapers back to 3.4 mm at the closed end at z = 465 mm. |
| J004 | Shaft / binding | Retain the bow | PASS | Three raised turns at 327, 331.5 and 336.1 mm share the underlying shaft profile and reach a radius of 10.5 mm. |
| J005 | Negative X vane / shaft | Embed the thick root along the shaft | PASS | The root begins at radius 5.3 mm and sits 1.7 mm into the shaft over an 81 mm run. At z = 371.1 mm the seated section is 5.72 square mm at full detail and 5.15 at reduced detail. Thickness falls from 4.04 to 1.29 mm toward the outer edge. |
| J006 | Positive X vane / shaft | Embed the thick root along the shaft | PASS | The root begins at radius 5.3 mm and sits 1.7 mm into the shaft over an 81 mm run. At z = 371.1 mm the seated section is 5.72 square mm at full detail and 5.15 at reduced detail. Thickness falls from 4.04 to 1.29 mm toward the outer edge. |
| J007 | Knot / binding | Secure both loops to the shaft | PASS | A section at z = 332.1 mm has a shared area of 52.55 square mm at full detail and 41.44 at reduced detail. |
| J008 | Negative X bow loop lower end / knot | Close the lower return | PASS | The retained cross sections at z = 329.4 mm measure 6.75 and 4.59 square mm in the full and reduced meshes. |
| J009 | Negative X bow loop upper end / knot | Close the upper return | PASS | The retained cross sections at z = 334.6 mm measure 13.27 and 11.36 square mm in the full and reduced meshes. |
| J010 | Positive X bow loop lower end / knot | Close the lower return | PASS | The retained cross sections at z = 329.4 mm measure 8.95 and 7.38 square mm in the full and reduced meshes. |
| J011 | Positive X bow loop upper end / knot | Close the upper return | PASS | The retained cross sections at z = 334.6 mm measure 9.61 and 7.43 square mm in the full and reduced meshes. |
| J012 | Free tail / knot | Terminate the loose cord inside the knot | PASS | The tail seats over 11.30 and 8.36 square mm at z = 327.2 mm. It runs clear of the shaft by at least 0.62 and 0.96 mm. |
| J013 | Suspension loop / eye | Thread the cord through the eye | PASS | The cord crosses the opening and bears against its inner top with about 0.32 mm and 0.28 mm of local compression. Clearance remains below the cord and on its sides. |
| J014 | Near eye root / bell crown | Hold the metal eye in the crown | PASS | The root enters the crown over 8.83 square mm at full detail and 5.83 at reduced detail on the z = 313.5 mm slice. |
| J015 | Far eye root / bell crown | Hold the metal eye in the crown | PASS | The root enters the crown over 8.83 square mm at full detail and 5.83 at reduced detail on the z = 313.5 mm slice. |
| J016 | Bell / adjacent shaft and bow | Leave room below the eye | PASS | The nearest shaft gaps are 1.50 and 1.59 mm and the nearest loop gaps are 1.48 and 1.57 mm. |
| J017 | Sound slot and ports / lower bell | Open the metal shell at the acoustic slit | FAIL | The dark marks follow the continuous cap and lower wall. No cut edges or inner faces occur at the slit or ports. |
| J018 | Tip and tip proxy / ground | Agree on the lower contact plane | PASS | The proxy touches at z = 0 with 10.39 square mm of contact, overlapping 10.39 and 10.26 square mm of the two visual footprints. |
| J019 | Tip proxy / shaft proxy | Join the collision along the axis | PASS | The hulls meet at z = 54 mm over 127.31 square mm. |
| J020 | Negative X vane proxy / shaft proxy | Keep the fin attached | PASS | A 3.6 mm thick tapered hull spans z = 342 to 452 mm with 4.25 square mm inside the shaft on the 383.7 mm slice. |
| J021 | Positive X vane proxy / shaft proxy | Keep the fin attached | PASS | A 3.6 mm thick tapered hull spans z = 342 to 452 mm with 4.25 square mm inside the shaft on the 383.7 mm slice. |
| J022 | Bow proxy / shaft proxy | Attach the simplified cross member | PASS | The hull reaches the shaft near the upper edge, with 0.19 square mm of shared section at z = 334.9 mm. The thin tail is outside the simplified hull. |
| J023 | Bell proxy / bow proxy | Cover the pendant | PASS | The bell hull starts at 276.5 mm and joins the bow over 2.44 square mm at z = 318.9 mm. All six hulls are closed and convex. |

### Findings

- **S1-01 [S1]** — `Bell underside along the dark slit and both round ports, centered near x = 23.85 mm and y = -2.50 mm`
  - *Observed*: An underside view shows dark slit and port markings on a continuous surface. On the GLB, full FBX and reduced FBX, the dark sample at (23.87, 0.02) and gold sample at (26.36, -2.48) both lie on the flat z = 276.50 mm cap. Their albedo values are (35, 25, 7) and (249, 197, 96). An axial ray near the middle of the slit crosses only z = 276.50 and 313.55 mm. The bell keeps uninterrupted rings above the cap and no return walls at either end of the marking.
  - *Impact*: The apparent opening stays flush when viewed obliquely or from below. The sound slot and ports have no physical depth, inner shadow or occlusion, even on the full mesh.
  - *Fix*: Cut a narrow slot with a recessed dark interior and round end ports into the lower bell. Give the opening a visible inner lip and return walls on both levels of detail. Reallocate segments from straight shaft runs if needed, then check the underside and a grazing cross section after export, including the UV charts for the new walls.

## Round 4 — PASS

- **Reviewed At**: `2026-12-26T06:08:41.640765+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A Japanese ceremonial arrow or hamaya charm with a red and white striped shaft, white fletching, gold fittings and a small gold bell tied on a red bow.
- **Summary**: The blunt gold tip, striped staff, paired vanes and red bow carrying a slotted bell identify a ceremonial arrow. The six inspection sheets, six previews and the reimport comparison agree with the 1,992-triangle GLB and FBX and the 1,004-triangle reduced FBX. Both levels have nine closed shells with consistent winding, no same-shell intersections, positive corner normal alignment and no collapsed or overlapping triangles in either UV set. Both keep the threaded eye, the bell opening and the tip contact at zero.

### Structural Review

- **fastening**: The shaft, terminal fittings and ribbed wrap form one continuous body. Opposed vane roots key into the shaft and the front knot enters the wrap. Both loops and the loose end seat in the knot. The right loop runs through a real metal eye embedded into the crown of the hollow bell.
- **load_path**: The bell hangs from the inside of the eye on the lower strand of the right loop, which closes into the knot and wrapped collar. The shaft carries those attachments and the vanes. The lower ferrule terminates at the ground plane.
- **stability**: The complete bounding box is centered over the origin and the tip contacts the floor at y = 11.5 mm. Treat this as a carried or externally supported arrow. With uniform volume weighting the projected center lies 0.55 mm beyond the small end face at full detail and 0.30 mm beyond it at reduced detail. The pose does not imply a freestanding base.
- **material_grain_direction**: The shaft grain follows its length under the red bands. Fine diagonal texture follows each vane, and the cord has a distinct strand direction. Warm metallic end fittings and bell contrast with the matte knot and vanes. The six 1024-square source maps agree with the embedded color, normal and surface channels.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Gold lower ferrule | PASS |
| P002 | Striped shaft | PASS |
| P003 | Top cap | PASS |
| P004 | Left vane | PASS |
| P005 | Right vane | PASS |
| P006 | Wrapped collar | PASS |
| P007 | Knot | PASS |
| P008 | Left bow loop | PASS |
| P009 | Right bow loop | PASS |
| P010 | Hanging end | PASS |
| P011 | Bell eye | PASS |
| P012 | Slotted bell shell | PASS |
| P013 | Collision hull 01 | PASS |
| P014 | Collision hull 02 | PASS |
| P015 | Collision hull 03 | PASS |
| P016 | Collision hull 04 | PASS |
| P017 | Collision hull 05 | PASS |
| P018 | Collision hull 06 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Ferrule / floor | Locate the lower end | PASS | The 2 mm radius land has a 12.00 square mm contact area at full detail and 11.31 at reduced detail, at zero height. |
| J002 | Lower ferrule / shaft | Seat the ferrule | PASS | The continuous shoulder narrows from 10 mm radius to 7 mm by 55.2 mm height. |
| J003 | Shaft / top cap | Close the upper end | PASS | The gold termination widens from 7 to 7.7 mm and closes at 465 mm. |
| J004 | Left vane / shaft | Hold the fletching | PASS | A root inset up to 1.7 mm meets the shaft along about 81 mm of height. The vane tapers from 3.34 to 2.08 mm between the 15 and 32.5 mm offsets on both meshes. |
| J005 | Right vane / shaft | Hold the fletching | PASS | A root inset up to 1.7 mm meets the shaft along about 81 mm of height. The vane tapers from 3.34 to 2.08 mm between the 15 and 32.5 mm offsets on both meshes. |
| J006 | Collar / shaft | Retain the bow | PASS | Raised wraps are continuous with the 7 mm radius shaft and reach 10.5 mm radius. |
| J007 | Knot / collar | Bind the front of the wrap | PASS | The knot keys into the wrapped zone from 325.2 to about 338.9 mm at full detail and 338.8 mm at reduced detail. |
| J008 | Left loop / knot | Return both strands into the knot | PASS | The strand contacts the left face on the lower and upper runs between 327.5 and 336.6 mm. The opening stays clear. |
| J009 | Right loop / knot | Transfer the bell load | PASS | Both strand ends enter the right face between about 327 and 337 mm. No break or crossing of the loop was found. |
| J010 | Loose cord / knot | Retain the hanging end | PASS | The end seats in the knot around 325 to 328 mm and falls clear of the bell. |
| J011 | Right loop / eye | Thread and bear on the inner arch | PASS | The 6.06 mm clear bore carries a strand about 4.32 mm high. A central section shows local seating into the inner crown by 0.32 mm at full detail and 0.28 mm at reduced detail, consistent with cord compression. Both sides of the eye remain open and the cord stays clear of the outside of the arch. |
| J012 | Eye / shell | Anchor the eye | PASS | The loop base at 309.95 mm embeds into a solid crown spanning 309 to 313.55 mm. It clears the cavity. |
| J013 | Bell shell / cavity | Keep the slit open | PASS | Rays through the slit reach the inside of the crown. Three mm off center the lower shell has about 1.86 mm of wall at full detail and 1.70 mm at reduced detail. |
| J014 | Bell / shaft and cord | Maintain hanging clearance | PASS | The shell clears the shaft by 1.50 mm and the supporting cord by 1.48 mm. The reduced clearances are 1.59 and 1.57 mm respectively. |
| J015 | UCX 01 / floor and ferrule | Register the tip | PASS | The convex tip reaches the same zero plane and overlaps 10.39 square mm of the full end face and 10.26 square mm of the reduced one. |
| J016 | UCX 01 / UCX 02 | Span the shaft | PASS | The two hulls share 127.31 square mm at height 54 mm. |
| J017 | UCX 03 / UCX 02 | Include the vane | PASS | The thin tapered hull intersects the shaft proxy at the embedded root and follows the oblique silhouette. |
| J018 | UCX 04 / UCX 02 | Include the vane | PASS | The thin tapered hull intersects the shaft proxy at the embedded root and follows the oblique silhouette. |
| J019 | UCX 06 / UCX 02 | Connect the bow proxy | PASS | The broad bow hull intersects the shaft near its collar. It simplifies the open loops and omits the slender free end. |
| J020 | UCX 05 / UCX 06 | Include the suspended bell | PASS | The bell hull meets the bow proxy near the top of the eye and stays separated from the shaft proxy. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

鈴の下の絵柄を実際に抜いた響き穴と中空の殻に置き換えました。内側を深くして、紐を通す輪の根元が空洞に突き出さないようにしました。
