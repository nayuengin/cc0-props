# Independent Adversarial 3D Review — `camping-mess-tin`

- **Final Verdict**: **PASS** (Round 3)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 2 — REJECT

- **Reviewed At**: `2026-12-26T06:33:23.085472+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A closed rectangular camping mess tin with a close-fitting metal lid and a folding wire handle with a black grip lying over the top.
- **Summary**: The closed tin, captured wire axle and folded grip are structurally legible. The hero and close oblique views show a conspicuous rectangular break in the brushed metal reflection where the flat wall runs into each corner. This persists in both detail levels and warrants a shading correction.

### Structural Review

- **fastening**: The barrel embeds 1.25 mm into the end wall across an 18 mm span. A continuous wire passes through its bore, with a 4.2 mm section seated against the lower side of a 4.8 mm opening. Its bends lie beyond both end faces. The two grip shoulders are continuous with the exposed wire.
- **load_path**: In the folded pose the coated loop rests on the lid over 880.04 square mm in the full mesh and 1353.24 square mm in the reduced mesh. The two risers return through the sleeve into the end wall. The rolled perimeter and wall carry the load to the broad flat base.
- **stability**: The floor patches measure 14041.67 and 14024.00 square mm at zero height. The proxy floor contains both patches. A uniform solid centroid projects about 45 mm inside the footprint. No separate part extends below the base.
- **material_grain_direction**: Fine horizontal brushing follows the walls, and the dark grip has a distinct nonmetallic response. Matching texture coordinates at the rounded transitions rule out a painted stripe as the cause of the abrupt highlight cutoff. Split normals cause the discontinuity in both detail levels.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Flat base | PASS |
| P002 | Bottom radius | PASS |
| P003 | Lower wall at front right corner | FAIL |
| P004 | Lower wall at back right corner | FAIL |
| P005 | Lower wall at front left corner | FAIL |
| P006 | Lower wall at back left corner | FAIL |
| P007 | Lid skirt at front right corner | FAIL |
| P008 | Lid skirt at back right corner | FAIL |
| P009 | Lid skirt at front left corner | FAIL |
| P010 | Lid skirt at back left corner | FAIL |
| P011 | Recessed lid joint | PASS |
| P012 | Rolled edge | PASS |
| P013 | Lid crown | PASS |
| P014 | Barrel mounting land | PASS |
| P015 | Barrel bore and both rims | PASS |
| P016 | Hinge crosswire | PASS |
| P017 | Negative Y elbow and riser | PASS |
| P018 | Positive Y elbow and riser | PASS |
| P019 | Negative Y upper bend and exposed wire | PASS |
| P020 | Positive Y upper bend and exposed wire | PASS |
| P021 | Negative Y grip shoulder and sleeve | PASS |
| P022 | Positive Y grip shoulder and sleeve | PASS |
| P023 | Coated return bend | PASS |
| P024 | UCX 01 body | PASS |
| P025 | UCX 02 grip | PASS |
| P026 | UCX 03 hinge | PASS |
| P027 | Full and reduced texture UVs | PASS |
| P028 | Full and reduced lightmap UVs | PASS |
| P029 | Embedded and standalone material maps | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Base / floor | Support the entire tin | PASS | The planar bottom reaches zero height over a 158 by 90 mm rounded footprint in both meshes. |
| J002 | Base / lower wall | Turn the sheet into the upright wall | PASS | The bottom roll joins the sides within a closed outward-facing shell. |
| J003 | Front right lower wall / adjacent flat spans | Carry the metal highlight around both tangencies | FAIL | Both tangencies have a normal split of 18.59 degrees at 41 mm in the full mesh and 20.06 degrees in LOD1. |
| J004 | Front right lid radius / adjacent flat spans | Continue the skirt smoothly around both tangencies | FAIL | Both tangencies split by 32.54 degrees at 45.75 mm in full detail and 33.67 degrees in LOD1. |
| J005 | Back right lower wall / adjacent flat spans | Carry the metal highlight around both tangencies | FAIL | Both tangencies have a normal split of 18.59 degrees at 41 mm in the full mesh and 20.06 degrees in LOD1. |
| J006 | Back right lid radius / adjacent flat spans | Continue the skirt smoothly around both tangencies | FAIL | Both tangencies split by 32.54 degrees at 45.75 mm in full detail and 33.67 degrees in LOD1. |
| J007 | Front left lower wall / adjacent flat spans | Carry the metal highlight around both tangencies | FAIL | Both tangencies have a normal split of 18.59 degrees at 41 mm in the full mesh and 20.06 degrees in LOD1. |
| J008 | Front left lid radius / adjacent flat spans | Continue the skirt smoothly around both tangencies | FAIL | Both tangencies split by 32.54 degrees at 45.75 mm in full detail and 33.67 degrees in LOD1. |
| J009 | Back left lower wall / adjacent flat spans | Carry the metal highlight around both tangencies | FAIL | Both tangencies have a normal split of 18.59 degrees at 41 mm in the full mesh and 20.06 degrees in LOD1. |
| J010 | Back left lid radius / adjacent flat spans | Continue the skirt smoothly around both tangencies | FAIL | Both tangencies split by 32.54 degrees at 45.75 mm in full detail and 33.67 degrees in LOD1. |
| J011 | Wall / closed lid | Seat the lid around the wall | PASS | An actual recessed step moves the end profile from X 80.4 to 79.4 mm at the seam, then out to 82 mm at the roll. The closed exterior is continuous. |
| J012 | Skirt / crown | Close the top | PASS | The profile returns over the upper shoulder to the 62 mm top plane without an open edge. |
| J013 | Barrel land / end wall | Fix the hinge to the vessel | PASS | The mounting land extends from the wall at X 80.4 to 79.15 mm. At the center it crosses the wall between heights 25.40 and 34.60 mm in full detail, wholly within the mounting area. |
| J014 | Barrel bore / crosswire | Capture the axle with working clearance | PASS | The wire seats at Z 27.6 mm across the 18 mm long bore. The top of the aperture is 32.4 mm and the wire reaches 31.8 mm. Measured bearing patches are 20.26 and 31.31 square mm. |
| J015 | Negative Y bore exit / wire elbow | Keep the bent return clear of the rim | PASS | The bore ends at 9 mm from center and the straight axle continues to 10.5 mm before the bend. |
| J016 | Negative Y riser / rolled edge | Pass outside the lid | PASS | At height 45.1 mm the inner wire is at X 83.7 mm and the roll at 81.89 mm. There is no side penetration. |
| J017 | Negative Y upper bend / grip shoulder | Anchor the coating on the metal core | PASS | The 4.2 mm wire widens at the grip shoulder to the 11 mm sleeve within one closed surface. There is no unsupported end cap. |
| J018 | Negative Y sleeve / lid | Support the folded loop | PASS | At the sleeve centerline, vertical rays at X -60, 0 and 67 mm span the 62 to 73 mm grip above the top plane. |
| J019 | Negative Y sleeve / return bend | Close the grip loop | PASS | Continuous coated bend joins the parallel runs without an open cut or detached tip. |
| J020 | Positive Y bore exit / wire elbow | Keep the bent return clear of the rim | PASS | The bore ends at 9 mm from center and the straight axle continues to 10.5 mm before the bend. |
| J021 | Positive Y riser / rolled edge | Pass outside the lid | PASS | At height 45.1 mm the inner wire is at X 83.7 mm and the roll at 81.89 mm. There is no side penetration. |
| J022 | Positive Y upper bend / grip shoulder | Anchor the coating on the metal core | PASS | The 4.2 mm wire widens at the grip shoulder to the 11 mm sleeve within one closed surface. There is no unsupported end cap. |
| J023 | Positive Y sleeve / lid | Support the folded loop | PASS | At the sleeve centerline, vertical rays at X -60, 0 and 67 mm span the 62 to 73 mm grip above the top plane. |
| J024 | Positive Y sleeve / return bend | Close the grip loop | PASS | Continuous coated bend joins the parallel runs without an open cut or detached tip. |
| J025 | UCX 01 / floor | Match visual support | PASS | The 14928.08 square mm collision patch lies at zero and contains both visual patches in full. |
| J026 | UCX 02 / UCX 01 | Connect the raised grip envelope | PASS | The grip box begins at 57 mm, 4.8 mm inside the body proxy, and ends at the 73 mm grip height. |
| J027 | UCX 03 / UCX 01 | Cover the protruding pivot and wire | PASS | The end proxy starts at X 79 mm, overlaps the main envelope by 2.2 mm and extends to X 91 mm. All three proxies are closed and convex. |
| J028 | GLB / FBX / reduced FBX | Keep the physical envelope and connections | FAIL | 1892, 1892 and 1100 triangles respectively form three closed oriented components in each export. Visual dimensions are 182 by 105 by 73 mm. The normal defect persists across exports. |
| J029 | UV0 / UV1 | Retain usable texture and bake layouts | PASS | Both channels in all three visual files are inside the unit square without zero-area faces or positive-area overlaps. |
| J030 | Embedded maps / standalone maps | Retain the material response | PASS | The 1024 square maps preserve the metallic brushed body and the dielectric grip. The corner break occurs despite matching UVs. |

### Findings

- **S2-01 [S2]** — `Eight flat-to-radius transitions around the lid skirt and lower shell, most visible at the front right in 01_hero_blind.png.`
  - *Observed*: At X 60.5, Y -51.7, Z 45.75 mm, coincident skirt corners share the same base UV but their normals differ by 32.54 degrees in FBX and GLB, and 33.67 degrees in LOD1. This repeats at all eight tangencies. The lower wall also splits by 18.59 degrees at Z 41 mm in the full mesh. Across the front right edge in row 410 of the hero the mean RGB level jumps from about 124 to 157 over two pixels.
  - *Impact*: Broad side panels read as flat rectangular inserts against the curved metal. Reflections terminate at straight vertical lines across otherwise continuous pressed surfaces, visible in the overall view and more strongly under oblique light.
  - *Fix*: Share a consistent profile normal between the plane and the first corner vertex at every tangent on both detail levels. Keep the straight spans planar and prevent the lip bevel from tilting the skirt normals. Preserve the actual lid groove. Recheck the hero and a grazing highlight across each corner after FBX and GLB reimport.

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T16:13:58+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A closed rectangular brushed aluminium camping mess tin, with a black-sleeved folding wire handle tucked over the lid and attached to a pivot on the short side.
- **Summary**: PASS for the closed static mess tin. Both bare wire legs clear the rolled rim, the sleeved return lies on the lid and the pin seats in a real through-bore. The broad sole and collision proxy agree on the support plane. All six views, magnified joints and the two exported detail levels show the same assembly.

### Structural Review

- **fastening**: The folded handle is a single continuous loop. Its transverse segment runs through the lug, with the outward bends retaining it on both sides. The rear of the lug is set into the short wall by 1.25. The lid seam is a stepped exterior profile, not an operable lid or a claim about an unseen internal cavity.
- **load_path**: The pin rests on the bore floor at Z27.6. The two straight runs and the return of the black grip transfer weight to the lid at Z62. The surrounding rolled shoulders and side wall lead to the flat sole. No separate end discs or floating collars.
- **stability**: The solid-envelope centroid projects to (-4.24,0) at both detail levels, 45 inside the nearest straight sole edge. Actual horizontal contact areas are 14041.67 and 14024.00 square mm, with 14928.08 on the proxy. All at Z0.
- **material_grain_direction**: Fine horizontal brushing wraps the long walls. Flat caps and linearly brushed wires retain distinct direction at the turn. The dark return has a softer, non-metal finish with clean boundaries on both end faces. No cross-material flecks on either side. The narrow darkened rebate follows a real undercut. AO lies under the folded grip and behind the lug when they are hidden, consistent with this fixed pose.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Flat sole and rounded lower shoulders | PASS |
| 0b | Four side walls and corners | PASS |
| 0c | Neck recess, rolled lid edge and skirt | PASS |
| 0d | Lid shoulder and top | PASS |
| 1a | Negative Y wire leg and elbows | PASS |
| 1b | Positive Y wire leg and elbows | PASS |
| 1c | Grip, both end bevels and curved return | PASS |
| 1d | Transverse wire pin | PASS |
| 2 | Mounting lug, bore and flared root | PASS |
| C0-C2 | Body, folded grip and pivot collision hulls | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0a to floor | Stable ground contact | PASS | 24 full and 16 reduced sole vertices bound the same flat footprint extents at Z0, with no point below the sole. |
| J02 | 0a to 0b | Formed lower corners | PASS | Four successive rises at Z0.5, 2, 4 and 6.5 expand from Y45 to 50.9. Shared sole perimeter 471.60 full and 470.96 reduced. |
| J03 | 0b to 0c | Closed rim joint | PASS | Wall recedes 1.0 to the throat at Z42, then turns outward 1.5 at Z42.8. Minimum underside ledge at corners 1.482 full and 1.449 reduced. No line of sight through the joint. |
| J04 | 0c to 0d | Skirt to closed top | PASS | Rolled edge spans Z43.6 to 45 at Y +/-52.5. Skirt steps to 51.7 and rounds inward to meet the top at 47.2 and Z62. All cap edges shared. |
| J05 | 2 to 0b | Embedded fixed lug | PASS | X79.15 to 80.4 is embedded. Actual wall crossings at Y within +/-9 and Z25.40 to 34.60 full, 25.92 to 34.08 reduced. Bore starts at X83.4, giving 3.0 from the wall. |
| J06 | 1d to 2 | Captive pivot | PASS | At X85.8 the bore is 4.8 across, pin 4.2. Pin is 0.3 below centre, bottom flush and top clearance 0.6 with zero polygon area outside bore. Opposed bearing contact 20.26 / 31.31 square mm. End rim minimum gauge 2.20. With slack centred the pin circumscribed radius clears the bore by 0.226 / 0.127. |
| J07 | 1d to 1a | Bent return past lug mouth | PASS | Shared 12/8-edge ring at Y-10.5, 1.5 past the lug face, followed by a radius 7 bend to Y-17.5. No contact with the lug ends. |
| J08 | 1a to 0c | Clear rolled edge | PASS | Complete wire projection along Y leaves 1.70 to the maximum body profile including the lip at both LODs. Upper elbow rises from Z60.5 to centre height 67.5. |
| J09 | 1a to 1c | Coating ends on wire | PASS | 12/8 shared edges at X69 and Y-17.5. Diameter 4.2 enters a bevel rising to 11 at X68.25. The metallic switch is confined to the circular shoulder. |
| J10 | 1d to 1b | Bent return past lug mouth | PASS | Shared 12/8-edge ring at Y+10.5, 1.5 past the lug face, followed by a radius 7 bend to Y+17.5. No contact with the lug ends. |
| J11 | 1b to 0c | Clear rolled edge | PASS | Complete wire projection along Y leaves 1.70 to the maximum body profile including the lip at both LODs. Upper elbow rises from Z60.5 to centre height 67.5. |
| J12 | 1b to 1c | Coating ends on wire | PASS | 12/8 shared edges at X69 and Y+17.5. Diameter 4.2 enters a bevel rising to 11 at X68.25. The metallic switch is confined to the circular shoulder. |
| J13 | 1c to 0d | Grip support | PASS | Folded grip bottom at Z62. Opposed actual contact 880.04 / 1353.24 square mm, no same-facing overlap or penetrations. The curved end at X-77 lies within the lid. |
| J14 | C0 to C1, C2 and floor | Coarse contact volume | PASS | Connected proxy spans from the 12-vertex sole at Z0 to the grip top at Z73. Only the body touches the floor. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

側面、取っ手、蓋のUVの重なりを解消。さらに蓋の縁と胴の平面から丸みに移る8か所の分割法線を調整し、継ぎ目の角度差をなくした。
