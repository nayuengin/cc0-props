# Independent Adversarial 3D Review — `pine-chopstick-rest`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T03:52:08.161660+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A small white ceramic chopstick rest with a shallow saddle, a painted pine tree and a curved blue border.
- **Summary**: The saddle and two high shoulders give the small rest a clear silhouette. All six evidence sheets and six previews were inspected. The main FBX and GLB carry 1,848 triangles each and the reduced FBX carries 920. Each is one closed outward solid with no triangle crossings, collapsed UV faces or positive-area overlaps in either channel, including both quad splits. Export measurements agree with the reimport evidence. The painted pine and both blue lines survive the reduction and the center remains 2.4 mm below the crests.

### Structural Review

- **fastening**: A continuous ceramic body connects the bearing surface, shoulders, end returns, sides and rounded foot. The pine and blue arcs are markings in the material. No floating label, separate fastening or internal butt joint is present.
- **load_path**: The bearing surface is 15.6 mm above the base at midspan. The solid section widens toward the foot, supporting the saddle directly through the center and each crest through its own rounded end.
- **stability**: The true planar patch measures 50.6 by 18.81 mm at Z zero. The uniform-volume centroid lies on the midline, 9.405 mm inside the nearest support edge on both meshes. All three collision pieces reach the same floor. Their combined floor outline has a 0.882 overlap ratio with the visible flat and the median longitudinal profiles overlap by 0.981.
- **material_grain_direction**: The glazed white body and decoration are nonmetallic. Fine branch and needle strokes stay inside the front arch. Each arch remains a single connected stroke in the albedo projection at 0.05 mm per pixel. The six external 1024 square maps match the corresponding embedded data and channel conversions. The glaze shows a smooth highlight across the unpainted shoulders.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Ceramic core | PASS |
| P002 | Concave seat | PASS |
| P003 | Left crest and end return | PASS |
| P004 | Right crest and end return | PASS |
| P005 | Front flank | PASS |
| P006 | Rear flank | PASS |
| P007 | Rounded perimeter foot | PASS |
| P008 | Level contact patch | PASS |
| P009 | Painted trunk and branches | PASS |
| P010 | Three pine needle clusters | PASS |
| P011 | Front blue border | PASS |
| P012 | Rear blue border | PASS |
| P013 | Left convex proxy | PASS |
| P014 | Center convex proxy | PASS |
| P015 | Right convex proxy | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Saddle / ceramic core | Solid section | PASS | Median cuts in both directions show a filled 15.6 mm center with no hollow roof, crossing faces or seam. |
| J002 | Left crest / saddle | Continuous rise | PASS | The profile rises to Z 18 mm at X -18.7 mm on both meshes without a detached lip or an inverted face. |
| J003 | Left end / front and rear flanks | Rounded return | PASS | The upper turn merges into both flanks. Close views retain a continuous glazed edge with no open corner. |
| J004 | Left end / foot | Continuous roll | PASS | The outer reach is 27 mm from center. It rounds inward onto the flat at 25.3 mm, with no subfloor tip. |
| J005 | Left proxy / center proxy | Shared end plane | PASS | The bodies meet 10 mm from center and share the section from floor to 15.6 mm. The outer hull rises another 0.6 mm at the join and reaches the full crest height. Each is a separate closed convex solid. |
| J006 | Left proxy / ground | Level support | PASS | The outer 24-triangle piece extends the contact patch from 10 to 25.7 mm off center without a floor gap. |
| J007 | Right crest / saddle | Continuous rise | PASS | The profile rises to Z 18 mm at X 18.7 mm on both meshes without a detached lip or an inverted face. |
| J008 | Right end / front and rear flanks | Rounded return | PASS | The upper turn merges into both flanks. Close views retain a continuous glazed edge with no open corner. |
| J009 | Right end / foot | Continuous roll | PASS | The outer reach is 27 mm from center. It rounds inward onto the flat at 25.3 mm, with no subfloor tip. |
| J010 | Right proxy / center proxy | Shared end plane | PASS | The bodies meet 10 mm from center and share the section from floor to 15.6 mm. The outer hull rises another 0.6 mm at the join and reaches the full crest height. Each is a separate closed convex solid. |
| J011 | Right proxy / ground | Level support | PASS | The outer 24-triangle piece extends the contact patch from 10 to 25.7 mm off center without a floor gap. |
| J012 | Front flank / saddle | Glazed shoulder | PASS | Sections at the midline and crest show a rounded transition to the crown. The blue arch stays below the bearing surface. |
| J013 | Front flank / foot | Foot radius | PASS | Both flanks taper from the 11 mm half width into the 9.405 mm support half width and retain a closed edge on LOD1. |
| J014 | Front arch / flank | Paint registration | PASS | The blue arc ends about 1.25 mm above ground on each side. The projected blue masks match between main formats and overlap LOD1 by 0.926 without a break. |
| J015 | Rear flank / saddle | Glazed shoulder | PASS | Sections at the midline and crest show a rounded transition to the crown. The blue arch stays below the bearing surface. |
| J016 | Rear flank / foot | Foot radius | PASS | Both flanks taper from the 11 mm half width into the 9.405 mm support half width and retain a closed edge on LOD1. |
| J017 | Rear arch / flank | Paint registration | PASS | The blue arc ends about 1.25 mm above ground on each side. The projected blue masks match between main formats and overlap LOD1 by 0.926 without a break. |
| J018 | Painted trunk / front flank | Glaze detail | PASS | The base of the trunk ends about 0.55 mm above the floor. Its outline stays clear of the bottom contact patch. |
| J019 | Needle clusters / branches | Paint continuity | PASS | The three green clusters stay linked visually to the brown twigs and separate from the arch. The green mask overlaps LOD1 by more than 0.999. |
| J020 | Contact patch / ground | Planar support | PASS | The base covers 951.786 square mm. All contact vertices agree on Z zero and the rounded edges turn upward. |
| J021 | Center proxy / seat and ground | Bearing height | PASS | The 12-triangle central hull is closed and convex. Its top sits at 15.6 mm and its bottom at zero. The simple tapered cross section is locally inset by about 1.8 mm along the flanks. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
