# Independent Adversarial 3D Review — `watermelon-wedge`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T04:39:05.432371+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A cut watermelon wedge with red flesh, seven exposed dark seeds and a pale rind edged in green.
- **Summary**: The wedge is a continuous volume with four cuts converging at one tip. Seven embedded seed details on each broad face retain their distinct positions through LOD1. The flat central patch on the striped rind supports the cut fruit. I found no detached detail, open seam, crossed face or unsupported contact in the six sheets, close views and exported geometry.

### Structural Review

- **fastening**: The four cut surfaces and curved skin share edges. The FBX contains a single closed orientable shell in both levels. Matching GLB positions across attribute splits recover the same shell. The pith and seeds are surface details with continuous supporting flesh.
- **load_path**: At 65 mm above ground the solid spans 145.31 by 39.70 mm. It widens below and transfers its weight through the rind into one flat contact polygon. The central section has no internal plane or thin backing.
- **stability**: With uniform density the center of volume is 39.07 mm high and projects 41.00 mm inside the contact boundary. Surface areas at ground are 5894.97 and 5855.33 square mm at full and reduced detail. The convex proxy shares this ground plane and retains 36.03 mm of margin.
- **material_grain_direction**: Pale pith follows the curved cuts. Fine fibers run toward the base and broken green stripes cross the rind. The fourteen mapped seeds have outward normal relief, zero metalness and roughness near 60/255 against cut surfaces averaging 93 to 98/255 at triangle centers. The highlight shifts across a seed when the light moves. Six 1024 square maps agree with the embedded channels, including inverse roughness in smoothness alpha.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Solid flesh and pointed apex | PASS |
| P002 | Front cut | PASS |
| P003 | Rear cut | PASS |
| P004 | Left end cut | PASS |
| P005 | Right end cut | PASS |
| P006 | Pith and green cut edge | PASS |
| P007 | Striped skin and flat bearing surface | PASS |
| P008 | Reduced mesh | PASS |
| P009 | Single convex collision mesh | PASS |
| P010 | Front seed 1 relief | PASS |
| P011 | Front seed 2 relief | PASS |
| P012 | Front seed 3 relief | PASS |
| P013 | Front seed 4 relief | PASS |
| P014 | Front seed 5 relief | PASS |
| P015 | Front seed 6 relief | PASS |
| P016 | Front seed 7 relief | PASS |
| P017 | Rear seed 1 relief | PASS |
| P018 | Rear seed 2 relief | PASS |
| P019 | Rear seed 3 relief | PASS |
| P020 | Rear seed 4 relief | PASS |
| P021 | Rear seed 5 relief | PASS |
| P022 | Rear seed 6 relief | PASS |
| P023 | Rear seed 7 relief | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Four cut faces / tip | Terminate in a closed point | PASS | All four fans share one point at height 126 mm. The span narrows to 9.53 by 2.60 mm at height 122 mm with no reversed cap. |
| J002 | Front cut / left end | Close the sloping edge | PASS | Both cuts share the full edge from the tip to height 42.04 mm. The pale band and red transition track the corner on both levels. |
| J003 | Front cut / right end | Close the sloping edge | PASS | Both cuts share the full edge from the tip to height 42.04 mm. The pale band and red transition track the corner on both levels. |
| J004 | Rear cut / left end | Close the sloping edge | PASS | Both cuts share the full edge from the tip to height 42.04 mm. The pale band and red transition track the corner on both levels. |
| J005 | Rear cut / right end | Close the sloping edge | PASS | Both cuts share the full edge from the tip to height 42.04 mm. The pale band and red transition track the corner on both levels. |
| J006 | Front cut / skin | Wrap the cut to the outer rind | PASS | The boundary has 46 common segments at full detail and 24 in LOD1. The edge is green on both sides and no gap opens at the tips. |
| J007 | Rear cut / skin | Wrap the cut to the outer rind | PASS | The boundary has 46 common segments at full detail and 24 in LOD1. The edge is green on both sides and no gap opens at the tips. |
| J008 | Left cut / skin | Wrap the cut to the outer rind | PASS | The boundary has 18 common segments at full detail and 10 in LOD1. The edge is green on both sides and no gap opens at the tips. |
| J009 | Right cut / skin | Wrap the cut to the outer rind | PASS | The boundary has 18 common segments at full detail and 10 in LOD1. The edge is green on both sides and no gap opens at the tips. |
| J010 | Front seed 1 / red flesh | Seat shallow relief inside the cut | PASS | Dark core at lateral -56.43 mm and height 53.59 mm on both meshes. The normal slopes outward and the roughness mask follows the core. |
| J011 | Front seed 2 / red flesh | Seat shallow relief inside the cut | PASS | Dark core at lateral -32.51 mm and height 72.48 mm on both meshes. The normal slopes outward and the roughness mask follows the core. |
| J012 | Front seed 3 / red flesh | Seat shallow relief inside the cut | PASS | Dark core at lateral -22.61 mm and height 40.41 mm on both meshes. The normal slopes outward and the roughness mask follows the core. |
| J013 | Front seed 4 / red flesh | Seat shallow relief inside the cut | PASS | Dark core at lateral 1.39 mm and height 61.24 mm on both meshes. The normal slopes outward and the roughness mask follows the core. |
| J014 | Front seed 5 / red flesh | Seat shallow relief inside the cut | PASS | Dark core at lateral 19.43 mm and height 82.17 mm on both meshes. The normal slopes outward and the roughness mask follows the core. |
| J015 | Front seed 6 / red flesh | Seat shallow relief inside the cut | PASS | Dark core at lateral 29.43 mm and height 40.17 mm on both meshes. The normal slopes outward and the roughness mask follows the core. |
| J016 | Front seed 7 / red flesh | Seat shallow relief inside the cut | PASS | Dark core at lateral 49.40 mm and height 55.95 mm on both meshes. The normal slopes outward and the roughness mask follows the core. |
| J017 | Rear seed 1 / red flesh | Seat shallow relief inside the cut | PASS | Dark core at lateral -56.44 mm and height 58.05 mm on both meshes. The normal slopes outward and the roughness mask follows the core. |
| J018 | Rear seed 2 / red flesh | Seat shallow relief inside the cut | PASS | Dark core at lateral -40.39 mm and height 46.07 mm on both meshes. The normal slopes outward and the roughness mask follows the core. |
| J019 | Rear seed 3 / red flesh | Seat shallow relief inside the cut | PASS | Dark core at lateral -19.37 mm and height 57.13 mm on both meshes. The normal slopes outward and the roughness mask follows the core. |
| J020 | Rear seed 4 / red flesh | Seat shallow relief inside the cut | PASS | Dark core at lateral -4.44 mm and height 82.24 mm on both meshes. The normal slopes outward and the roughness mask follows the core. |
| J021 | Rear seed 5 / red flesh | Seat shallow relief inside the cut | PASS | Dark core at lateral 7.62 mm and height 41.20 mm on both meshes. The normal slopes outward and the roughness mask follows the core. |
| J022 | Rear seed 6 / red flesh | Seat shallow relief inside the cut | PASS | Dark core at lateral 27.46 mm and height 67.46 mm on both meshes. The normal slopes outward and the roughness mask follows the core. |
| J023 | Rear seed 7 / red flesh | Seat shallow relief inside the cut | PASS | Dark core at lateral 52.47 mm and height 48.53 mm on both meshes. The normal slopes outward and the roughness mask follows the core. |
| J024 | Rind / ground | Carry weight on a real contact patch | PASS | The single bearing polygon lies at height zero at both levels. There is no isolated low corner. |
| J025 | Convex proxy / rind | Keep ground and outer shape aligned | PASS | The 42-triangle proxy is closed and contacts 4859.17 square mm at height zero. The least matching of its three orthogonal projections covers 97.72 percent by intersection over union. |
| J026 | FBX / GLB / LOD1 | Preserve geometry, shading and UVs through export | PASS | The main meshes have 1784 triangles and LOD1 has 548. The files and reimport records agree on 200 by 82 by 126 mm. No nonadjacent surface intersections, zero-area UV triangles or positive-area UV overlaps were found in either channel. Face and corner normal dot products exceed 0.96. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
