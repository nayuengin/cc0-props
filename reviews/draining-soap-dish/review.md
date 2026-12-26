# Independent Adversarial 3D Review — `draining-soap-dish`

- **Final Verdict**: **PASS** (Round 5)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T11:31:00+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A shallow cream ceramic dish with a blue rim and low foot, possibly a soap or small serving dish.
- **Summary**: The raised soap supports and three-quarter silhouette survive reduction and the ten-view color and grayscale check. A close view with the supplied occlusion applied exposes a stretched, streaked wall abutting granular shading in the basin. The directional change follows a UV seam on both levels.

### Structural Review

- **fastening**: The recessed foot, dish wall, lip and all three runners are one closed molded piece. The blue stripe is surface color.
- **load_path**: Runner crests carry the soap over real low channels. At midspan, grooves at Z11 have 8 of body above the underside recess at Z3. Water can collect below the raised bar in the closed basin.
- **stability**: The centered volume projects inside the support ring with margins 23.936 and 23.877. The actual flat annular patches cover 723.20 and 714.93 square mm at Z0. The underside is recessed except at the foot.
- **material_grain_direction**: Ivory glaze and continuous blue band are plausible. The stretched AO strokes along the inner wall interrupt an otherwise smooth glaze on the visible transition to the pool.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Perimeter foot and recessed underside | PASS |
| 0b | Basin, inner return and glazed outer wall | FAIL F01 |
| 0c | Three integral longitudinal runners and intervening channels | PASS |
| 0d | Rolled edge and blue stripe | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0a to floor and proxy | Ring contact | PASS | Both levels seat at Z0. Midspan bearing width 3 per side from /Y/ 21 to 24, with the proxy on the same plane. |
| J02 | 0a to 0b | Continuous base | PASS | A section through the center runs from Z3 to 17 under the center crown and Z3 to 11 under the troughs. No open underside. |
| J03 | 0b wall to pool | Smooth glazed return | FAIL F01 | Wall sections at Z22 are about 5.94 along Y and 5.91 along X. Geometry joins, but the AO field changes texture and value at the UV boundary. |
| J04 | 0c negative-Y runner to 0b | Integral support | PASS | Crown at Y -13.2, Z17. Both ends merge into the pool, with relief down to Z11 toward the central channel. |
| J05 | 0c center runner to 0b | Integral support | PASS | At Y0 the full crown is level between X +/-32.48, then drops to 16.94 at +/-43.68. The simplified crown still reaches 17 and tapers to both ends. |
| J06 | 0c positive-Y runner to 0b | Integral support | PASS | Crown at Y13.2, Z17 with full-height returns to X +/-30.920 on the full mesh. Both ends lower into the dish at both levels. |
| J07 | 0d to 0b | Integral coated lip | PASS | Inspected stripe corners and opposite sides without light. Blue follows the outer bevel, with no separate overlay or break in pigment. |

### Findings

- **F01 [S2]** — `Inner wall to basin seam at Z11, positive Y. Full FBX triangles 927 and 1937, LOD1 triangles 753 and 1549. Same layout in the full GLB.`
  - *Observed*: On the same 27.04 mm full edge the wall receives 17.55 texture pixels and the basin 148.12. The LOD1 common edge receives 20.48 versus 199.59. Sampling both UVs at 1001 positions shows AO 154 versus 189 at (13.220,23.138,11) and 152 versus 206 on LOD1 at (11.756,22.933,11). In the AO and ambient-shaded close view, horizontal streaks turn abruptly to granular speckle along the join.
  - *Impact*: The interior reads as two different surface finishes with a visible shading seam in indirect light. The effect remains in the reduced mesh and the embedded AO. The unlit glaze is clean.
  - *Fix*: Redistribute the wall strip by arc length and section height to approach basin texel density. Rebake and filter occlusion across the matched border with padding. Check both exports in close ambient light along the inner walls, including the mirrored side, and retain the clean blue band.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-26T02:49:27.495226+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A shallow elongated white glazed dish or soap tray with a single blue line around the rim and a short foot.
- **Summary**: The three draining ridges and recessed foot are solid, but the blue border loses nearly half its width at four places in the reduced export. The taper is visible in the middle reimport panel. The 1944-triangle GLB and FBX and 1552-triangle LOD1 have one closed shell each. Both UV sets have zero collapsed triangles and zero positive-area overlaps on either FBX quad split. The defect concerns where the reduced mesh samples the rim colour.

### Structural Review

- **fastening**: One continuous shell links all three raised ribs, basin, rim and foot. Cross sections show the rib roots merging into the base with no detached runners.
- **load_path**: The ridges feed into an 8 mm central floor below the channels. The floor spans a recessed base and transfers to the continuous perimeter foot.
- **stability**: The volume centre projects centrally. The support margin is 23.94 mm in the full mesh, 23.88 mm in the lower detail mesh and 23.78 mm in the simple hull.
- **material_grain_direction**: The glazed body has a consistent pale surface and no directional grain. The blue edge stays aligned on the full exports. The reduced mesh takes in a wedge of the adjacent white glaze on each side of each long run. Texture channel packing matches the supplied maps.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Recessed base | PASS |
| P002 | Perimeter foot | PASS |
| P003 | Basin floor | PASS |
| P004 | Right and left returns | PASS |
| P005 | Long flared walls | PASS |
| P006 | Blue glazed rim | PASS |
| P007 | Front rib | PASS |
| P008 | Centre rib | PASS |
| P009 | Rear rib | PASS |
| P010 | Drainage channels | PASS |
| P011 | Simple collision hull | PASS |
| P012 | Reduced mesh blue glazed rim | FAIL F1 |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Foot / ground | stand level | PASS | The contact ring is 3 mm wide at its transverse centre section and sits at z = 0. |
| J002 | Foot / basin | raise bottom | PASS | The underside rises to 3 mm and the foot joins the curved lower shoulder without a gap. |
| J003 | Floor / ends and walls | retain water below ridges | PASS | The basin closes across both ends. Transverse walls widen from 27 mm inner half-width at 15 mm height to 31 mm at 26.2 mm. |
| J004 | Front rib / basin | raise soap above water | PASS | The ridge near y = -13.2 mm rises to 17 mm above ground and blends into the 11 mm channel floor. Both ends taper into the dish. |
| J005 | Centre rib / basin | raise soap above water | PASS | The ridge near y = 0 mm rises to 17 mm above ground and blends into the 11 mm channel floor. Both ends taper into the dish. |
| J006 | Rear rib / basin | raise soap above water | PASS | The ridge near y = 13.2 mm rises to 17 mm above ground and blends into the 11 mm channel floor. Both ends taper into the dish. |
| J007 | Walls / rolled rim | close shell | PASS | The outer return at 25.3 mm reaches the 27 mm lip and turns back into the dish, leaving no open boundary. |
| J008 | Reduced lip / painted border | maintain band width | FAIL F1 | The simplified bevel crosses the colour boundary on four long chords. |
| J009 | Hull / dish | approximate external body | PASS | The closed 36-triangle exterior hull follows the foot plane, width and height. It spans the open basin and is 2 mm short at each end. |

### Findings

- **F1 [S2]** — `LOD1 blue lip on both long sides near x = +/-32 mm, FBX polygons 26, 41, 386 and 401`
  - *Observed*: The reduced mesh joins the centre of each long edge to x = +/-44.71 mm in a single chord across a bent colour boundary. Bilinear sampling across the front at x = 32.01 mm gives 2.58 mm of blue on the full exports and 1.40 or 1.37 mm on the two LOD1 triangulations. One LOD1 polygon 26 triangle samples RGB 245,242,235 at its centre inside the painted bevel. All four wedges are evident in direct surface samples, and the front pinch is visible in 06_export_reimport_compare.png.
  - *Impact*: The sole contrasting trim visibly narrows and widens across otherwise uniform sides on a detail switch. The white intrusion covers roughly 30 mm along a single run.
  - *Fix*: Retain the intermediate vertices near x = +/-32 mm on both lip loops in LOD1, or map the bevel to a straight band with matching boundaries and padding. Recheck the stripe width across all four runs in both triangulations and compare the reimport views at matched scale.

## Round 3 — REJECT

- **Reviewed At**: `2026-12-26T03:01:21.972336+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A shallow, elongated white ceramic dish with a blue stripe around the rolled lip and a recessed foot, possibly a soap tray.
- **Summary**: The three raised rests, pool and ring foot form one sound body. The painted stripe spans the lip in both resolutions, but four transitions between split and shared corner normals pinch reflections into visible triangular marks. Correct the shading before acceptance.

### Structural Review

- **fastening**: A single contiguous ceramic solid encloses the rim and foot. The three crests taper into the basin at both ends. No separate glued or floating pieces are present.
- **load_path**: The three rests rise from the 11 mm pool floor to 17 mm. The floor retains 8 mm over the central underside recess. Both end walls turn back over the foot.
- **stability**: There are 112 planar bearing vertices at zero and approximately 23.94 mm of support around the central mass projection. The 36-triangle convex proxy has 23.78 mm of support and spans 134 x 72 x 27 mm. It bridges the open top and omits up to 7.24 mm of the convex outer flank as a simple exterior approximation.
- **material_grain_direction**: The off-white ceramic and blue band have no directional grain. The six standalone maps agree with the embedded channels. The blue albedo is continuous across all 56 lip spans. The reflected highlight at each compound corner is sensitive to the diagonal used to interpolate its normals.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Ring foot and central recess | PASS |
| P002 | Pool and outer shell | PASS |
| P003 | Left runner | PASS |
| P004 | Center runner | PASS |
| P005 | Right runner | PASS |
| P006 | Blue glazed lip | FAIL F1 |
| P007 | Convex exterior collider | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Ring foot / level plane | bear | PASS | The annular seat is 3 mm wide at both axial sections with no point below zero. |
| J002 | Foot / basin floor | carry | PASS | The underside rises to 3 mm under the 11 mm low troughs. There is no separate overlap or gap. |
| J003 | Left rest / floor | lift | PASS | The central section crosses the 17 mm high crest at Y -13.2 mm in both resolutions. |
| J004 | Left rest / Negative X end | blend | PASS | The 16.94 mm crest falls to 13.43 mm and then 11 mm without a separate cap or a seam. |
| J005 | Left rest / Positive X end | blend | PASS | The 16.94 mm crest falls to 13.43 mm and then 11 mm without a separate cap or a seam. |
| J006 | Center rest / floor | lift | PASS | The central section crosses the 17 mm high crest at Y 0 mm in both resolutions. |
| J007 | Center rest / Negative X end | blend | PASS | The 16.94 mm crest falls to 13.43 mm and then 11 mm without a separate cap or a seam. |
| J008 | Center rest / Positive X end | blend | PASS | The 16.94 mm crest falls to 13.43 mm and then 11 mm without a separate cap or a seam. |
| J009 | Right rest / floor | lift | PASS | The central section crosses the 17 mm high crest at Y 13.2 mm in both resolutions. |
| J010 | Right rest / Negative X end | blend | PASS | The 16.94 mm crest falls to 13.43 mm and then 11 mm without a separate cap or a seam. |
| J011 | Right rest / Positive X end | blend | PASS | The 16.94 mm crest falls to 13.43 mm and then 11 mm without a separate cap or a seam. |
| J012 | Outer wall / rolled lip / inner wall | close | PASS | The section runs from the 25.3 mm outer shoulder over a 27 mm ridge to the 26.2 mm return. The surface is closed. |
| J013 | Stripe / bevel normals | glaze | FAIL F1 | Four sharp-to-smooth transitions pinch the reflected edge in the near views. |
| J014 | Display shell / reduced geometry | preserve | PASS | One closed shell at 1944 and 1496 triangles with three integral crests and a 138 x 72 x 27 mm envelope. No crossed faces, inverted normals, zero areas or overlaps in either UV set under both FBX diagonal choices. |
| J015 | Convex proxy / foot | register | PASS | Eight low vertices form a stable contact patch on the same plane. The support hull overlap ratio is 0.938. |

### Findings

- **F1 [S2]** — `Blue bevel at all four corners, near absolute X 58.39 and Y 24.39 mm. Zero-based FBX polygons 131, 416, 551, 836 and LOD1 polygons 95, 304, 403, 612.`
  - *Observed*: Macro 2 and closeup.webp show a pale triangular wedge intruding from the lower edge of the stripe. Macro 4 shows a thin pointed streak. The crease at Z 25.3 mm ends mid-transition. Along each affected bevel edge the two shading normals differ by 34.61 degrees, against a median of 2.85 degrees around the lip. At the same projected quad center, flipping the FBX diagonal changes the interpolated normal by 13.33 degrees at both resolutions while the sampled blue stays constant. The GLB retains the same abrupt corner variation.
  - *Impact*: A conspicuous triangular reflection makes the glazed stripe look chipped in the published close-up. The shape of this artifact can change across importers.
  - *Fix*: Keep the lower bevel boundary consistently split or consistently rounded around the complete lip. Set continuous corner normals within the bevel and lock the export diagonals after correcting the transition. Inspect all four turns with the same close light on both resolutions and refresh the close-up.

## Round 5 — PASS

- **Reviewed At**: `2026-12-26T03:11:08.751627+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A low, elongated white soap dish on a shallow foot, with a blue band just below the rim.
- **Summary**: The raised runners and collecting channels are clear in transverse sections and in oblique views of the exported pieces. I inspected all six raw sheets and six previews. Both full exports have 1,944 triangles and the reduced FBX has 1,496. The dish remains one closed outward-oriented solid with no self-intersections. UV0 and UV1 have no collapsed triangles or positive-area overlaps under either FBX diagonal. The 138 by 72 by 27 mm envelope and the runner heights agree across the three reimport views and files.

### Structural Review

- **fastening**: Foot, recessed underside, basin, three runners and turned rim share a single continuous ceramic shell. The exposed raised features taper back into the basin at both ends. There are no applied floating strips or separate feet.
- **load_path**: The three crests rise 6 mm above the water channels. Their roots spread the load into an approximately 8 mm central floor, which spans to the annular foot. The rim bridges the outer wall and inner return.
- **stability**: The 112 coplanar foot vertices define a centered 100 by 48 mm outer footprint. The uniform-volume center projects 23.94 mm inside the support boundary at both resolutions. The recessed field above the surface cannot rock the dish.
- **material_grain_direction**: The nonmetallic glaze has no directional grain. A narrow blue bevel tracks the whole rim. Interior samples across all 112 blue triangles on each export retain the band color, with red values 65 to 66. Normals agree at shared positions along the band, including its four turns. All six 1024 px maps match the embedded or derived channels.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Recessed underside | PASS |
| P002 | Annular foot | PASS |
| P003 | Tapered outer wall | PASS |
| P004 | Rolled lip and blue line | PASS |
| P005 | Inner wall | PASS |
| P006 | Ridged basin floor | PASS |
| P007 | Front runner | PASS |
| P008 | Center runner | PASS |
| P009 | Back runner | PASS |
| P010 | Convex collision proxy | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Foot / supporting plane | support | PASS | Both transverse and longitudinal cuts show 3 mm wide contact flats, centered around the 3 mm high underside recess. |
| J002 | Foot / underside | join | PASS | The inner edge rises continuously to the recessed floor without a loose ring. The simplified return preserves the gap. |
| J003 | Foot / outer wall | join | PASS | A flared shoulder joins the base to the curved body at the 5 to 7 mm levels. |
| J004 | Underside / basin floor | thickness | PASS | Channel bottoms at 11 mm sit above the 3 mm underside. There is no cut through the base. |
| J005 | Front outer wall / rim | join | PASS | The outer edge at 25.3 mm turns into the 27 mm crown. The blue bevel is continuous through both adjoining corners in the full and reduced models. |
| J006 | Front rim / inner wall | return | PASS | The lip returns inward to 26.2 mm before descending to the open basin. The 15 mm level lies well inside the outer profile. |
| J007 | Rear outer wall / rim | join | PASS | The outer edge at 25.3 mm turns into the 27 mm crown. The blue bevel is continuous through both adjoining corners in the full and reduced models. |
| J008 | Rear rim / inner wall | return | PASS | The lip returns inward to 26.2 mm before descending to the open basin. The 15 mm level lies well inside the outer profile. |
| J009 | Left end outer wall / rim | join | PASS | The outer edge at 25.3 mm turns into the 27 mm crown. The blue bevel is continuous through both adjoining corners in the full and reduced models. |
| J010 | Left end rim / inner wall | return | PASS | The lip returns inward to 26.2 mm before descending to the open basin. The 15 mm level lies well inside the outer profile. |
| J011 | Right end outer wall / rim | join | PASS | The outer edge at 25.3 mm turns into the 27 mm crown. The blue bevel is continuous through both adjoining corners in the full and reduced models. |
| J012 | Right end rim / inner wall | return | PASS | The lip returns inward to 26.2 mm before descending to the open basin. The 15 mm level lies well inside the outer profile. |
| J013 | Front runner / floor | support | PASS | The 17 mm crest at transverse coordinate -13.2 mm blends down to the 11 mm basin through solid sloping flanks. |
| J014 | Front runner / left end | transition | PASS | The crest slopes down through the approximately 16.94 and 13.43 mm end stations and merges with the collection surface. No exposed cap or intersecting strip. |
| J015 | Front runner / right end | transition | PASS | The crest slopes down through the approximately 16.94 and 13.43 mm end stations and merges with the collection surface. No exposed cap or intersecting strip. |
| J016 | Center runner / floor | support | PASS | The 17 mm crest at transverse coordinate 0 mm blends down to the 11 mm basin through solid sloping flanks. |
| J017 | Center runner / left end | transition | PASS | The crest slopes down through the approximately 16.94 and 13.43 mm end stations and merges with the collection surface. No exposed cap or intersecting strip. |
| J018 | Center runner / right end | transition | PASS | The crest slopes down through the approximately 16.94 and 13.43 mm end stations and merges with the collection surface. No exposed cap or intersecting strip. |
| J019 | Back runner / floor | support | PASS | The 17 mm crest at transverse coordinate 13.2 mm blends down to the 11 mm basin through solid sloping flanks. |
| J020 | Back runner / left end | transition | PASS | The crest slopes down through the approximately 16.94 and 13.43 mm end stations and merges with the collection surface. No exposed cap or intersecting strip. |
| J021 | Back runner / right end | transition | PASS | The crest slopes down through the approximately 16.94 and 13.43 mm end stations and merges with the collection surface. No exposed cap or intersecting strip. |
| J022 | Convex proxy / exterior | approximate envelope | PASS | One closed 36-triangle convex body has a 134 by 72 by 27 mm envelope and eight floor vertices. Ground hull overlap is 93.8 percent. The proxy spans the open basin and underside recess, with the largest inward approximation about 7.24 mm at the rounded shoulder. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

Repacked the basin and walls to keep the seam continuous. Retained the lip outline in both meshes, aligned its lower split normals and triangulation, and unwrapped the blue band onto its own straight strip. Checked all four corners again.
