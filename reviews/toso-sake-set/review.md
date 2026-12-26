# Independent Adversarial 3D Review — `toso-sake-set`

- **Final Verdict**: **PASS** (Round 3)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 2 — REJECT

- **Reviewed At**: `2026-12-26T04:05:55.084946+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A glossy red teapot or ceremonial pouring kettle with a high gold bail, upturned spout, knobbed cover and gold branches bearing white blossoms.
- **Summary**: The lidded pouring vessel reads clearly from both sides. The open spout, recessed floor, lid register and two pin seats survive export and reduction. In 18 supplementary views the gilded edges and paired flowering sprays remain legible. The upper bow of the collision model misses both sides of the metal handle and cuts into the opening. GLB and FBX have 2,000 triangles, LOD1 has 1,308. All five shells close with consistent winding at both resolutions. No collapsed or overlapping faces were found in either UV set, including alternate quad splits.

### Structural Review

- **fastening**: The foot, vessel wall and spout form one connected shell. The cover bears on the neck and registers inside it. Each pin intersects both the shoulder and its end of the strap without breaching the cavity. The knob is continuous with the cover.
- **load_path**: The cover seats on the annular rim. Body and spout loads reach the table through the foot ring. The arched handle transfers load into opposite sides of the shoulder via two separate pins.
- **stability**: The real foot reaches Z 0 around the full circumference with 558 and 547 square mm of contact at the two resolutions. Uniform material volume projects to X 24.91, Y -0.01 mm on the main mesh and X 24.71, Y -0.03 mm on LOD1, at least 28.76 mm inside the support hull. The octagonal proxy also rests at Z 0.
- **material_grain_direction**: Glossy red lacquer covers the vessel and cover. The gold needles, creamy blossom petals and banding follow the surface on both faces. The metallic lip, knob accent, handle and pin finishes have distinct highlights. No exposed directional wood grain is implied. All six 1024 square maps and the embedded material channels agree.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Annular foot | PASS |
| P002 | Recessed vessel floor | PASS |
| P003 | Lacquered outer body | PASS |
| P004 | Interior wall and open neck | PASS |
| P005 | Spout throat | PASS |
| P006 | Gilded outlet | PASS |
| P007 | Lid skirt and register | PASS |
| P008 | Crown and lifting knob | PASS |
| P009 | Left pivot pin | PASS |
| P010 | Right pivot pin | PASS |
| P011 | Gold arched handle | PASS |
| P012 | Front flowering spray | PASS |
| P013 | Rear flowering spray | PASS |
| P014 | Body and foot collision hull | PASS |
| P015 | Spout collision hull | PASS |
| P016 | Left handle collision segments | FAIL |
| P017 | Central handle collision segment | FAIL |
| P018 | Right handle collision segments | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Foot / ground | Circumferential bearing | PASS | The 32.58 mm outer and 29.65 mm inner radii enclose a continuous flat annulus at Z 0. |
| J002 | Foot / floor | Support the vessel | PASS | The outer underside rises to Z 2.45 mm away from the bearing ring. Its inner floor reaches Z 11.10 mm, leaving 8.65 mm of material. |
| J003 | Floor / vessel wall | Retain a closed base | PASS | The underside and inner wall close through the same shell at both resolutions. |
| J004 | Inner / outer wall | Maintain hollow construction | PASS | The side section near maximum girth retains about 3.4 mm between skins. |
| J005 | Body / spout throat | Provide an open passage | PASS | The central section connects the cavity to the rising spout at about Z 36.3 to 59.6 mm with no intervening cap. |
| J006 | Throat / outlet | Finish the pour edge | PASS | The gilded rim turns into the bore with approximately 1.7 mm of wall at both edges in the centre section. |
| J007 | Body / neck | Form a level seat | PASS | Radii 31.65 to 34.85 mm define a 3.20 mm wide ledge at Z 77.50 mm. |
| J008 | Lid / neck ledge | Bear on the entire perimeter | PASS | The seating loop at radius 32.95 mm lies completely on the ledge over 206.18 mm in the main mesh and 205.70 mm on LOD1. |
| J009 | Lid register / bore | Locate the cover | PASS | The skirt reaches 2.87 mm below the ledge. Its lower ring runs from radius 28.55 to 29.55 mm inside the neck. |
| J010 | Knob / lid | Provide a lifting point | PASS | The approximately 20 mm wide grip rises from the crown in a single closed profile to Z 96 mm. |
| J011 | Knob / bail | Retain access | PASS | The visible bow clears the top of the knob by about 57.4 mm at centre. |
| J012 | Left pin / shoulder | Engage the outer wall | PASS | The 9.30 mm diameter pivot ends at X -6.5 mm within the wall. Its central overlap is about 19 square mm and stops short of the cavity. |
| J013 | Left pin / strap | Anchor the upright | PASS | The strap descends to Z 72.1 mm, 5.05 mm below the pivot crown. The pin crosses the strap with about 18.18 square mm of profile engagement. |
| J014 | Left upright / arch | Continue the metal strap | PASS | The 3.6 mm thick upright curves continuously into the top span without a split or stray face. |
| J015 | Right pin / shoulder | Engage the outer wall | PASS | The 9.30 mm diameter pivot ends at X 61.5 mm within the wall. Its central overlap is about 19 square mm and stops short of the cavity. |
| J016 | Right pin / strap | Anchor the upright | PASS | The strap descends to Z 72.1 mm, 5.05 mm below the pivot crown. The pin crosses the strap with about 18.18 square mm of profile engagement. |
| J017 | Right upright / arch | Continue the metal strap | PASS | The 3.6 mm thick upright curves continuously into the top span without a split or stray face. |
| J018 | Front spray / lacquer | Keep the decoration on the curved face | PASS | Pine needles and blossom edges follow the body in the close views on both meshes. The accents do not float above the surface. |
| J019 | Rear spray / lacquer | Keep the decoration on the curved face | PASS | Pine needles and blossom edges follow the body in the close views on both meshes. The accents do not float above the surface. |
| J020 | Body proxy / support | Place the hull at floor height | PASS | The octagonal base is centred under the ring at Z 0. The convex footprint intersection over union is 0.880. |
| J021 | Spout proxy / body proxy | Protect the projecting end | PASS | The convex projection reaches X -80 mm, overlaps the body at the throat and follows the rising outlet in simplified form. |
| J022 | Left proxy post / bend | Cover the left upright and curve | FAIL | At Z 132 mm the entire proxy slice lies inward of the left strap on both meshes. The lower post also ends 2.53 mm from the body hull in side projection. |
| J023 | Right proxy post / bend | Cover the right upright and curve | FAIL | At Z 132 mm the entire proxy slice lies inward of the right strap on both meshes. The lower post also ends 2.53 mm from the body hull in side projection. |
| J024 | Bend proxies / crown | Preserve the opening | FAIL | The pieces meet each other, but the crown crosses open space at X 27.5 and Z 148 mm in the side projection. |

### Findings

- **S2-01 [S2]** — `toso-sake-set_collider.fbx, both bends of the gold bail and its crown`
  - *Observed*: In millimetres with Z up, the visible bail at Z 132 spans X -12.30 to -8.32 and 63.32 to 67.30. The union of all seven proxy projections spans only -7.52 to -3.85 and 58.85 to 62.52 there. The sections remain disjoint on LOD1. Proxy coverage of the bail projected onto XZ is 65.88 percent on the main mesh and 70.51 percent on LOD1.
  - *Impact*: A sphere 5 mm in diameter travelling along Y at X -10.55 or 65.55 and Z 132 passes through the metal on both levels without hitting any hull. Its centre line misses the nearest hull by 2.659 mm. The converse occurs at X 27.5 and Z 148 where the proxy blocks a path with over 5.30 mm of visual clearance below the crown.
  - *Fix*: Fit shorter convex pieces to both bends and the crown, connect the post ends to the pin seats and preserve the open centre. Check that the two transverse 5 mm sphere sweeps at Z 132 hit the handle and the middle sweep at Z 148 stays clear against both levels.

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T13:25:26+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A red lacquered Japanese pouring pot, likely a sake ewer, with plum and pine sprigs, a narrow curved spout, high gold bail and knobbed lid.
- **Summary**: The single lacquer ewer reads clearly from the high bail and long swept open lip. It stays distinct in grayscale and ten small alternate views. The lid actually bears on the neck, the spout leads to the chamber and both pivots are seated. Exposed gold, white blossoms and fine pine needles remain separated at both levels.

### Structural Review

- **fastening**: Spout and foot are part of the hollow body. A separate knobbed cover drops inside the neck on a locating skirt. Each metal boss enters the neck wall and each bail end terminates within a boss. Static joinery checked with lid and handle alternately isolated.
- **load_path**: The arch bears on opposed bosses at Z72.5. Their roots are embedded in the neck above the flared shoulder, which continues into the closed floor and annular foot. The lid has independent all-around support.
- **stability**: Full and reduced projected centroids (24.914,-0.009) and (24.705,-0.031) lie 29.416 and 28.762 inside the respective support polygons. Actual annular contact at Z0 measures 558.21 and 547.00 mm2, with a recessed center at Z2.45. The collision sole also sits flat.
- **material_grain_direction**: Smooth red lacquer with fine subtle normal variation, directional gold pinstripe along the spout, and separate botanical branches following both cheeks. Both bosses and bail sample metallic 232. No wood texture direction implied.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Annular foot, floor, belly and open neck | PASS |
| 0b | Connected swept tube and gold pouring rim | PASS |
| 1 | Skirted lid, edge trim and integral knob | PASS |
| 2 | Chamfered gold bail and both end tangs | PASS |
| 3 | Spout-side metal boss | PASS |
| 4 | Rear metal boss | PASS |
| C0-C13 | Main and spout hulls, opposed metal supports and segmented arch | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Foot to ground | Continuous planar bearing | PASS | Radii 29.65 to 32.58 at Z0, supported on all sides at both levels. |
| J02 | Foot to body | Recessed but sealed vessel floor | PASS | Center section spans Z2.45 to 11.10. Transverse belly walls near X27 Z40 are 3.50/3.51 thick. |
| J03 | Spout to cavity to lip | Open passage with separate inner and outer surfaces | PASS | Nine segments from (-85,0,81) through (-76.3,0,77.52), (-65,0,76), (-42,0,52) and (-23,0,40) to (27,0,40) clear both meshes. At X-65 the transverse bore is 8.77 with about 1.75 wall per side. Outer and inner lip widths 15.08 and 11.36. |
| J04 | Neck to lid | Support and locate without clipping | PASS | At Z77.5 the entire lower ridge of the lid lies on the flat neck annulus. Measured bearing lengths 206.181/205.703. Skirt ends at Z74.63 with 1 mm radial thickness. At 120 angles near Z77.49 minimum sampled clearance 1.070/0.533. |
| J05 | Lid to knob to grip clearance | Integral pull under open arch | PASS | Cap underside Z78.8 at center, knob rises to 96, inside crown at 153.4. Clear vertical space 57.4. |
| J06 | Boss 3 to left neck | Socket in shoulder | PASS | At Y0.042 Z72.53, neck extends from X-8.173 to -3.949 with tip at -6.5, leaving 2.55 to cavity. Reduced wall at -8.171 to -3.946. |
| J07 | Boss 4 to right neck | Socket in shoulder | PASS | Same section, neck X58.949 to 63.173 and tip X61.5. Reduced X58.946 to 63.171. Neither end breaks into the interior. |
| J08 | Both bail feet to bosses 3 and 4 | Tangs embedded within opposed cylinders | PASS | Bail ends at Z72.1 inside bosses spanning 67.85 to 77.15. End width 8.64 versus boss diameter 9.30. Both arch legs maintain their chamfer and stop short of end faces. |
| J09 | Compound collider to tabletop and handle | Static support with grip clearance | PASS | No lower spike or height offset. Halfspace checks join hulls 3,6 through 13,5 above the body, matching the handle opening. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

Both mounting pins, both uprights and eight chords follow the handle. The final collision FBX covers both shoulder probes and leaves 5.40 mm clear at the crown probe.
