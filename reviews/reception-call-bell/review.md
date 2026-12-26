# Independent Adversarial 3D Review — `reception-call-bell`

- **Final Verdict**: **PASS** (Round 4)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T01:47:59.488814+00:00`
- **Severity**: `S0=0`, `S1=1`, `S2=0`, `S3=0`
- **Blind Identification**: A brass counter service bell with a silver push button on a black stepped base.
- **Summary**: The foot, central support, free bell edge and material separation are credible. The plunger has no receiving socket. The 1,968-triangle main exports and 1,312-triangle LOD1 retain this connection. Each closed mesh has consistent outward normals and no self-crossings. Both UV sets stay within the unit square with zero collapsed triangles and zero positive-area overlaps under either FBX diagonal.

### Structural Review

- **fastening**: The integral post supports the crown while leaving the flared edge free. The collar and push stem are fused at the shoulder, preventing axial travel.
- **load_path**: The dome meets a 6.1 mm radius post under its crown. The post flares into the base at 8.1 mm radius, transferring weight to the peripheral foot.
- **stability**: With uniform solid density the projected centroid lies on the axis, 42.14 mm inside the actual foot hull on both main exports and 41.68 mm inside on LOD1. The underside centre is recessed 1.3 mm.
- **material_grain_direction**: The dome has fine mottling over a metallic brass response. The cooler metal cap and guide, smooth dark base and rougher foot remain distinct. Highlights move between views.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Annular foot | PASS |
| P002 | Stepped base | PASS |
| P003 | Central post | PASS |
| P004 | Brass dome | PASS |
| P005 | Free skirt lip | PASS |
| P006 | Guide collar | FAIL F1 |
| P007 | Button shaft | FAIL F1 |
| P008 | Push cap | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Foot / floor | Level bearing ring | PASS | 48 vertices at z = 0 mm on the full mesh and 32 on LOD1. Bearing radii are 35.4 and 42.5 mm. |
| J002 | Foot / base | Continuous seat | PASS | The rough lower ring returns into the peripheral step at 1.5 mm with a closed underside. |
| J003 | Base / post | Support the crown | PASS | The post grows from the 14 mm top face through a 1.7 mm high flared root. |
| J004 | Post / dome | Support the dome centrally | PASS | The post reaches the inner crown at 44.9 mm, below the 46.9 mm outer shoulder. |
| J005 | Dome / skirt lip | Retain the hollow shell | PASS | Separate inner and outer wall profiles return across a 1 mm wide edge at the bottom. |
| J006 | Skirt lip / base | Keep the ringing edge clear | PASS | The lip ends at 16.55 mm over a 14 mm base. The 2.55 mm gap is clear all around. |
| J007 | Dome / guide | Seat the collar | PASS | The shoulder is centred and continuous at 5.2 mm radius. |
| J008 | Guide / shaft | Allow an axial stroke | FAIL F1 | The shoulder and shaft share the same radius 3 mm ring at z = 49.35 mm. No socket is present. |
| J009 | Shaft / push cap | Transfer finger pressure to the stem | PASS | The 6 mm diameter shaft spreads into a bevelled 18.1 mm diameter cap. |

### Findings

- **F1 [S1]** — `Button shaft at the guide, z = 49.35 mm, close-up 4 and first cross-section`
  - *Observed*: The 3 mm radius shaft grows directly from the flat shoulder of the collar. Its bottom ring and the inner edge of the shoulder are the same geometry. The GLB, FBX and LOD1 all continue as one solid from the cap through the guide into the support. There is no bore or running clearance.
  - *Impact*: The stem reads as a welded pin at close range. A press would force it straight through a solid guide. The visible joint contradicts the function of the bell.
  - *Fix*: Recess an axial bore into the collar and post. Insert a separate plunger with a narrow visible annular clearance, positive engagement, a retained rest position and enough free depth below for a short press. Keep the support around it. Verify the new interface from above and in axial section for both levels of detail.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T01:55:51.116448+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A brass service bell with a silver push button, a narrow guide collar and a stepped black desk base.
- **Summary**: The button now has a distinct shaft passing through a bored guide, with a captive shoulder and a seated return element. The shell hangs from its crown with a free lower edge. Both the 1,976-triangle GLB and FBX and the 1,560-triangle LOD1 contain two closed, consistently oriented solids. The only contact between them is at the concealed return seat. All three exports preserve the 88 by 88 by 61 mm envelope and have no self-crossings, zero-area UV triangles or positive-area UV overlaps in either channel, including both FBX diagonal choices.

### Structural Review

- **fastening**: The fixed post joins the bell at its crown. A guide above a wider pocket holds the independent plunger. Its shoulder is wider than the bore and narrower than the pocket. A dark waisted insert beneath the shoulder bears against the bottom of the pocket. The axial section and oblique close-up both show clearance around the stem.
- **load_path**: The broad button leads through the shaft to its captive shoulder, then through the compliant insert to the pocket floor. The post flares into the base. The fixed shell carries its own weight through the crown and does not lean on the lower lip.
- **stability**: The ground ring spans radii 35.4 to 42.5 mm at z = 0. The centre of the symmetric assembly projects to the middle of the support polygon with a 41.98 mm margin on the full model and 41.68 mm on LOD1. The button load is axial.
- **material_grain_direction**: The warm metallic dome has subtle variation in its highlight. The cooler polished shaft, collar and cap are distinct from the dark nonmetallic base. The waisted insert has roughness around 209 of 255 and zero metallic, consistent with a flexible seat. The metal shoulder above it has roughness around 58 and full metallic.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Annular foot and recessed underside | PASS |
| P002 | Stepped base | PASS |
| P003 | Central pedestal and pocket | PASS |
| P004 | Brass dome | PASS |
| P005 | Rolled free lip | PASS |
| P006 | Bored guide collar | PASS |
| P007 | Compliant return insert | PASS |
| P008 | Retaining shoulder | PASS |
| P009 | Button shaft | PASS |
| P010 | Push cap | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Foot / ground | Seat the annulus | PASS | The two bearing rings have 40 vertices on the ground plane on the full model and 32 on LOD1. The centre underside is raised 1.3 mm. |
| J002 | Foot / base | Transfer load without a floating strip | PASS | The bevel rises from the bearing ring through radius 43 mm into the 44 mm wide outer radius. Macro views 1 and 2 show the stepped edge sitting flat. |
| J003 | Base / pedestal | Support the central post | PASS | The 14 mm high deck rises from radius 8.1 mm to a 6.1 mm radius post at z = 15.7 mm. The pocket starts well above the deck. |
| J004 | Pedestal / crown | Carry the dome at the centre | PASS | At the inner crown the 6.1 mm radius post joins the shell at z = 44.9 mm. The section shows continuous material around the socket. |
| J005 | Dome / rolled lip | Leave a solid ringing edge | PASS | Inner and outer faces turn around a 1 mm wide lower land. The wall remains closed and the underside is hollow. |
| J006 | Lip / base | Maintain free clearance | PASS | The bottom land is at z = 16.55 mm over the z = 14 mm deck. A 2.55 mm gap continues around the skirt in the low view and both detail levels. |
| J007 | Crown / guide | Support a bored collar | PASS | The collar rises from the shell at z = 46.9 mm to a chamfered ring at z = 49.35 mm with a 3.45 mm bore radius. |
| J008 | Guide / shaft | Allow axial clearance | PASS | The 2.95 mm radius shaft runs through the guide from z = 42.5 to 49.35 mm. Minimum measured polygon-to-polygon clearances are 0.458 mm in both full exports and 0.440 mm in LOD1. No shared ring or bridging faces remain. |
| J009 | Guide / retaining shoulder | Keep the shaft captive | PASS | The shoulder top at z = 42.44 mm lies 0.06 mm below the guide stop. The shoulder projects beyond the bore by at least 0.623 mm on the full model and 0.559 mm on LOD1. |
| J010 | Pocket / retaining shoulder | Avoid rubbing the housing | PASS | The 4.15 mm radius shoulder fits the 4.58 mm radius chamber with at least 0.374 mm of lateral clearance on the full model and 0.351 mm on LOD1. |
| J011 | Pocket floor / return insert | Seat the flexible end | PASS | The return reaches z = 28.31 mm into the seat at z = 28.40 mm. All inter-component intersection traces lie on this hidden seat. The 0.09 mm seating depth leaves the rigid shaft clear. |
| J012 | Return insert / shoulder | Back the shoulder with a yielding section | PASS | The dark insert narrows to radius 1.95 mm and widens again beneath the metal shoulder. Its upper neck meets the shoulder at z = 39.7 mm. |
| J013 | Shoulder / shaft | Transmit the button load | PASS | The stem rises continuously from the shoulder at z = 42.44 mm to the underside of the cap at z = 56.2 mm. |
| J014 | Shaft / cap | Provide a press surface above the collar | PASS | The cap broadens to radius 9.05 mm and closes at z = 61 mm. The underside starts 6.85 mm above the fixed guide top. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T02:12:46.120565+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A counter service bell with a brass dome, a narrow silver push button and a broad dark stepped base.
- **Summary**: The button, flared metallic shell and recessed black base read as a counter bell. The apparent gap below the bell is continuous and the crown connects to a central pedestal. All 17 retained asset hashes match. The only changed file is the simplified collision body. Both full exports have 1,976 triangles and LOD1 has 1,560. All have two closed outward shells with no self-crossing, zero collapsed UV triangles and zero positive-area overlap on either channel.

### Structural Review

- **fastening**: The black support rises through the center of the hollow dome to the crown guide. The captive plunger has a wider internal stop and a smaller shaft through the opening. Every shell crossing measured at the buried socket floor, 28.40 mm above the base, within 3.55 mm of the axis.
- **load_path**: The dome bears on the central support. The plunger seats separately inside the support. Both transfer load through the stepped base into the annular foot and leave the flared lower edge free.
- **stability**: The visual annulus touches zero at 40 vertices. Its projected center of volume has 41.98 mm of support margin, or 41.68 mm at LOD1. The simplified eight-point support also rests at zero with 37.87 mm of margin.
- **material_grain_direction**: The yellow brass shell shows fine surface variation, the silver button has a cooler polished face and the dark base has a softer nonmetal response. Median metallic channel values at the dome, button and base are 255, 255 and 0 at both detail levels. No directional wood grain applies.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Foot ring and underside recess | PASS |
| P002 | Stepped base | PASS |
| P003 | Center pedestal and socket | PASS |
| P004 | Hollow bell and free rim | PASS |
| P005 | Crown guide | PASS |
| P006 | Plunger seat and internal stop | PASS |
| P007 | Button shaft and cap | PASS |
| P008 | Convex collision proxy | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Foot / ground | seat on a ring | PASS | The foot spans radii 35.4 to 42.5 mm at zero, with a central underside 1.3 mm above the floor. |
| J002 | Foot / stepped base | carry the load | PASS | The lower return joins the 44 mm radius step with no detached band. |
| J003 | Base / pedestal | support the dome | PASS | The central flare narrows from an 8.1 mm radius at height 14 to a 6.1 mm radius at 15.7 mm. |
| J004 | Pedestal / crown | suspend the hollow dome | PASS | The column meets the underside at 44.9 mm. The dome has an inner wall and an outer crown, joined to the guide. |
| J005 | Dome edge / base | maintain clearance | PASS | The lower return at 16.55 mm remains 2.55 mm above the top platform. Neither shell cuts the other at the lip. |
| J006 | Socket floor / plunger | seat the internal end | PASS | The hidden lower end reaches 28.31 mm into a seat at 28.40 mm. Only this 0.09 mm bedding intersects the fixed shell, including at LOD1. |
| J007 | Plunger stop / guide shoulder | capture the stem | PASS | The 4.15 mm radius stop ends at 42.44 mm, under the guide shoulder at 42.5 mm. It fits inside the 4.58 mm bore. |
| J008 | Shaft / guide | clear the opening | PASS | The 2.95 mm shaft passes through a 3.45 mm radius opening. The guide wall and silver rim remain intact. |
| J009 | Shaft / cap | carry the button | PASS | The uninterrupted shaft widens under a 9.05 mm radius cap. The cap reaches 61 mm without touching the crown. |
| J010 | Proxy / bell and ground | approximate external contact | PASS | A closed 32-vertex, 60-triangle convex hull reaches 61 mm. It spans the undercuts and button neck. Its zero plane covers 90.4 percent of the visual support hull with a 4.11 mm boundary difference. The largest inset against a side plane is 6.23 mm at the wide base. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 4 — PASS

- **Reviewed At**: `2026-12-26T02:29:42.217455+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A brass counter bell with a silver push button and a low black base.
- **Summary**: The domed bell, lower clearance, guide and raised button read clearly from all sides. The close views and radial profiles agree on the rolled lip, central post and recessed foot. The GLB and main FBX have 1976 triangles and the LOD has 1560. Both closed components retain the same vertical profile, with no self-crossings or reversed faces. UV0 and UV1 have zero collapsed or overlapping triangles in the GLB and under either FBX diagonal. All six maps match the embedded material channels.

### Structural Review

- **fastening**: The stand, post, crown and guide form one continuous body. The button stem passes through the smaller guide bore and has a wider captive shoulder and a waisted lower seat inside the post.
- **load_path**: The crown returns to the central post. The captive plunger bears at the bottom of the socket. The post flares into the broad base and the annular foot takes the load.
- **stability**: The centroid projects at the center of a level annular foot with a 41.98 mm support margin, 41.68 mm in the LOD. The collision hull also starts at zero.
- **material_grain_direction**: The lightly mottled reflective brass dome, silvery button assembly, dark lower base and matte foot have distinct shading. No directional wood grain applies.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Ground ring and recessed underside | PASS |
| P002 | Stepped base | PASS |
| P003 | Center post and socket | PASS |
| P004 | Hollow brass dome and turned lip | PASS |
| P005 | Guide collar | PASS |
| P006 | Waisted lower seat and stop | PASS |
| P007 | Plunger stem | PASS |
| P008 | Button cap | PASS |
| P009 | Convex collision hull | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Foot / ground | bear | PASS | The footprint is an annulus between radii 35.4 and 42.5 mm. The center is raised 1.3 mm. |
| J002 | Foot / base | join | PASS | The contact ring steps into the base with a continuous outer bevel and a recessed underside. |
| J003 | Post / base | brace | PASS | The post flares from radius 6.1 to 8.1 mm where it meets the flat deck at height 14 mm. |
| J004 | Post / dome / collar | carry | PASS | The inner shell rises to 44.9 mm on the post and returns over the solid crown to the guide. There is material through the entire junction. |
| J005 | Dome / lower rim / base | clear | PASS | Separate inner and outer surfaces turn through the 1 mm lip. Its low point is 2.55 mm above the deck in both levels. |
| J006 | Lower plunger / socket floor | seat | PASS | Radial cuts localize the only contact to 0.09 mm of seating inside the enclosed socket floor. The waisted base stays within the bore with no exterior breakthrough. |
| J007 | Shoulder / guide | retain | PASS | The 4.15 mm radius stop fits in a 4.58 mm cavity but cannot exit the 3.45 mm radius throat. Its upper face is 0.06 mm below the shoulder in the post. |
| J008 | Stem / guide | clear | PASS | The 2.95 mm radius stem leaves 0.5 mm nominal radial clearance in the collar. |
| J009 | Cap / stem | join | PASS | The exposed stem widens continuously into the beveled cap and stays clear of the collar. |
| J010 | Collision hull / bell / ground | approximate | PASS | The closed 60-triangle hull reaches the button height of 61 mm. It spans the narrow lip clearance and simplifies the cap neck. Its footprint has 90.4 percent intersection over union with the support hull. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

Opened the bell shell around the button stem and seated it in a guide with a stop. The plunger has 0.50 mm nominal radial clearance and a resilient return support.
