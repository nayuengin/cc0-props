# Independent Adversarial 3D Review — `bonbori-lantern`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T02:20:25.547084+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A Japanese pedestal lantern with a round pink paper shade painted with plum flowers, dark vertical ribs, a black stand and gold trim and finial.
- **Summary**: The lantern has an intact outer surface with eight ribs, legible blossoms and continuous collars. The 1,976-triangle GLB and FBX and 1,240-triangle LOD have no reversed, degenerate or self-intersecting faces or UV area failures in either channel. The reimports retain the silhouette. Reject the collision mesh because it closes the open space around the post.

### Structural Review

- **fastening**: The turned base, flared post roots, head sockets, eight raised ribs and finial form one connected exterior. The shade is enclosed and the surface represents paper over a frame. The section shows no internal lamp assembly.
- **load_path**: The finial and upper cap bear on the framed shade, which sits on the lower socket. The 10 mm shaft broadens into the base at 28.10 mm above ground.
- **stability**: The projection of the volume center lies on the axis, 32.32 mm inside the support polygon. The collider shares the floor height and covers the base well but substantially overstates the shaft width.
- **material_grain_direction**: Horizontal paper striations pass behind the evenly spaced dark ribs. Sampling around both exported detail levels preserves both blossom sprays and their branches. Black lacquer and the smoother gold fittings are distinct. The external maps match the embedded albedo, normal, occlusion and metallic and roughness channels, including the inverse smoothness conversion.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Stepped lacquer base and gold rim | PASS |
| P002 | Flared post and gold band | PASS |
| P003 | Lower socket | PASS |
| P004 | Blossom paper exterior | PASS |
| P005 | Upper cap | PASS |
| P006 | Gold finial | PASS |
| P007 | Reduced exterior | PASS |
| P008 | Shade rib at 22.5 degrees | PASS |
| P009 | Shade rib at 67.5 degrees | PASS |
| P010 | Shade rib at 112.5 degrees | PASS |
| P011 | Shade rib at 157.5 degrees | PASS |
| P012 | Shade rib at 202.5 degrees | PASS |
| P013 | Shade rib at 247.5 degrees | PASS |
| P014 | Shade rib at 292.5 degrees | PASS |
| P015 | Shade rib at 337.5 degrees | PASS |
| P016 | Collision mesh | FAIL F1 |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Foot / floor | Support | PASS | The 32.60 mm bottom radius is level with the ground and the lower bevel extends to 34 mm. |
| J002 | Base / post | Anchored flare | PASS | The upper base land joins a 6.31 mm radius flare and narrows to the 5 mm shaft through continuous faces. |
| J003 | Gold ring / shaft | Trim | PASS | The gold band follows a local radius change to 5.28 mm. No loose ring or overlapping sheet appears. |
| J004 | Shaft / lower socket | Seat | PASS | The shaft widens into a collar at height 134 mm. A connected shoulder leads to the shade at 142.33 mm. |
| J005 | Rib 1 / lower socket, paper and upper collar | Tie the frame together | PASS | The dark strip at 22.5 degrees stays continuous over the curved panels and reaches the black fittings at both ends. The full and simplified wrap samples both show this contact. |
| J006 | Rib 2 / lower socket, paper and upper collar | Tie the frame together | PASS | The dark strip at 67.5 degrees stays continuous over the curved panels and reaches the black fittings at both ends. The full and simplified wrap samples both show this contact. |
| J007 | Rib 3 / lower socket, paper and upper collar | Tie the frame together | PASS | The dark strip at 112.5 degrees stays continuous over the curved panels and reaches the black fittings at both ends. The full and simplified wrap samples both show this contact. |
| J008 | Rib 4 / lower socket, paper and upper collar | Tie the frame together | PASS | The dark strip at 157.5 degrees stays continuous over the curved panels and reaches the black fittings at both ends. The full and simplified wrap samples both show this contact. |
| J009 | Rib 5 / lower socket, paper and upper collar | Tie the frame together | PASS | The dark strip at 202.5 degrees stays continuous over the curved panels and reaches the black fittings at both ends. The full and simplified wrap samples both show this contact. |
| J010 | Rib 6 / lower socket, paper and upper collar | Tie the frame together | PASS | The dark strip at 247.5 degrees stays continuous over the curved panels and reaches the black fittings at both ends. The full and simplified wrap samples both show this contact. |
| J011 | Rib 7 / lower socket, paper and upper collar | Tie the frame together | PASS | The dark strip at 292.5 degrees stays continuous over the curved panels and reaches the black fittings at both ends. The full and simplified wrap samples both show this contact. |
| J012 | Rib 8 / lower socket, paper and upper collar | Tie the frame together | PASS | The dark strip at 337.5 degrees stays continuous over the curved panels and reaches the black fittings at both ends. The full and simplified wrap samples both show this contact. |
| J013 | Upper cap / finial | Secured neck | PASS | The gold root starts on the cap at 232 mm, narrows to a radius of 3.30 mm and flares continuously into the ball. |
| J014 | Collider / floor | Ground alignment | PASS | The octagonal collision base starts at zero and its support polygon has 91.1 percent intersection over union with the visible one. |
| J015 | Collider / post | Preserve the open waist | FAIL F1 | The collision section is 94.73 mm wide across a 10 mm post at height 120 mm. |

### Findings

- **F1 [S2]** — `Collider FBX, open space between base and shade`
  - *Observed*: The single 62-triangle convex mesh spans the base and shade. At a height of 120 mm the visible shaft runs from -5.00 to +5.00 mm along X, while the collider runs from -47.364 to +47.364 mm. The point 35 mm off axis is inside the collider and clear of the shaft at heights 70, 100 and 120 mm.
  - *Impact*: A lateral approach to the post meets an invisible surface up to 42.36 mm before the shaft at the measured section. This prevents close placement through most of the open space below the shade.
  - *Fix*: Provide separate simple convex shapes for the base, shaft and lantern head. Keep their common axis and zero floor plane. Check horizontal sections at 70, 100 and 120 mm and confirm that a point 35 mm off axis clears each shaft section.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T02:35:55.792039+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A Japanese bonbori standing lantern with a rounded pink blossom shade and gold accents on a dark post and foot.
- **Summary**: The 245 mm lantern retains a narrow central post, eight raised ribs, closed ends and different blossom sprays on its two faces. Inspection of the six sheets, six previews and exported triangles found no floating details, surface crossings or flipped faces. GLB and FBX have 1,976 triangles and LOD1 has 1,240. The two UV channels have no collapsed triangles or positive-area overlap, including both diagonal choices in each FBX. Three separate collision volumes follow the stepped foot, slim post and rounded head.

### Structural Review

- **fastening**: One continuous exterior joins the rounded foot to the post through a tapered boss. A flared cup supports the shade. The upper cap narrows to a neck under the gold knob. The bands and ribs follow the profile without loose decorative faces.
- **load_path**: The knob, cap and paper shade center on the lower cup. The 10 mm stem transfers the load to the raised boss and the broad flat foot.
- **stability**: The flat sole at zero height has a 32.6 mm radius. The projected volume centroid falls near its center. The collision sole shares that plane and leaves about 31 mm of support to the nearest edge. The stem proxy spans 10.7 by 9.27 mm through the middle of the post.
- **material_grain_direction**: Fine horizontal paper lines cross the pink panels between vertical dark ribs. The red blossoms remain legible on both sides. Dark lacquer follows the stepped base and pole. Reflective gold accents pick out the foot, band and finial.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Flat sole and stepped lacquer plinth | PASS |
| P002 | Gold foot reveal | PASS |
| P003 | Socket and post | PASS |
| P004 | Gold collar | PASS |
| P005 | Lower shade cup | PASS |
| P006 | Pink paper globe and blossom sprays | PASS |
| P007 | Eight raised ribs | PASS |
| P008 | Upper cap | PASS |
| P009 | Neck and gold knob | PASS |
| P010 | Three collision solids | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Sole / ground | bear | PASS | Coplanar lower ring at zero on both detail levels and the foot proxy. |
| J002 | Plinth / gold reveal / shoulder | trim | PASS | The concentric ledge at 13 mm runs between radii 27 and 32.5 mm. |
| J003 | Shoulder / post socket | seat | PASS | The step narrows from 14.65 to 6.31 mm radius at 28.1 mm high. |
| J004 | Socket / upright | support | PASS | A continuous taper reaches 5 mm radius at 30.75 mm high. |
| J005 | Upright / gold collar | wrap | PASS | The band rises from 5 to 5.28 mm radius over the shaft with no detached shell. |
| J006 | Upright / cup | support | PASS | The neck expands into a level bearing under the cup at 134 mm. |
| J007 | Cup / globe | seat | PASS | At 142.33 mm the shade expands from the 15.82 mm lip without piercing it. |
| J008 | Rib 1 / shade and end caps | brace | PASS | The vertical ridge follows the curved panel to both end fittings. The maximum rib radius is 56 mm against a 55.14 mm panel at the equator. |
| J009 | Rib 2 / shade and end caps | brace | PASS | The vertical ridge follows the curved panel to both end fittings. The maximum rib radius is 56 mm against a 55.14 mm panel at the equator. |
| J010 | Rib 3 / shade and end caps | brace | PASS | The vertical ridge follows the curved panel to both end fittings. The maximum rib radius is 56 mm against a 55.14 mm panel at the equator. |
| J011 | Rib 4 / shade and end caps | brace | PASS | The vertical ridge follows the curved panel to both end fittings. The maximum rib radius is 56 mm against a 55.14 mm panel at the equator. |
| J012 | Rib 5 / shade and end caps | brace | PASS | The vertical ridge follows the curved panel to both end fittings. The maximum rib radius is 56 mm against a 55.14 mm panel at the equator. |
| J013 | Rib 6 / shade and end caps | brace | PASS | The vertical ridge follows the curved panel to both end fittings. The maximum rib radius is 56 mm against a 55.14 mm panel at the equator. |
| J014 | Rib 7 / shade and end caps | brace | PASS | The vertical ridge follows the curved panel to both end fittings. The maximum rib radius is 56 mm against a 55.14 mm panel at the equator. |
| J015 | Rib 8 / shade and end caps | brace | PASS | The vertical ridge follows the curved panel to both end fittings. The maximum rib radius is 56 mm against a 55.14 mm panel at the equator. |
| J016 | Globe / upper cap | close | PASS | The upper profile returns to an 18.2 mm seat below the wider cap. |
| J017 | Upper cap / knob | retain | PASS | A short neck joins the cap at 232 mm and the rounded finial closes at 245 mm. |
| J018 | Foot / stem / head proxies | join | PASS | The three closed solids meet at 28.1 and 134 mm. Their narrow middle section leaves clear space beside the pole. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

Split the collision mesh into a base, post and shade. At the 10 mm post the collision section is now 10.70 by 9.27 mm.
