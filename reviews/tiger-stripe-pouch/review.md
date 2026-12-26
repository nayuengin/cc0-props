# Independent Adversarial 3D Review — `tiger-stripe-pouch`

- **Final Verdict**: **PASS** (Round 4)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 2 — REJECT

- **Reviewed At**: `2026-12-26T15:45:17+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A mustard yellow cloth drawstring pouch with tiger stripes, a dark blue bow, two knotted tails and a gathered, flared mouth.
- **Summary**: The bow is connected and the pouch stands on its base. The gathered mouth ends in a wide, visibly planar patch of yellow fabric in both detail levels. It reads as a shallow flat-bottomed socket from above.

### Structural Review

- **fastening**: Side panels and an oval base close the body. A continuous raised drawstring band pinches the pleated rim. The front knot bridges both return loops and two hanging ends. Hiding the knot exposes all six cut roots, normally enclosed.
- **load_path**: The knot overlaps the front of the band by 2.883 mm at X 0.05, Z 127 in the full mesh and 1.764 mm at reduced detail. The shell broadens below the neck into the 98 by 58 mm seat.
- **stability**: 32 coplanar vertices at zero enclose 4435.57 square mm. Projected uniform component-volume centers (0.057,1.849) and (0.058,1.885) fall 28.36 and 28.40 mm inside the support hull.
- **material_grain_direction**: The side pattern turns with the fabric, with matching stripes at the side seam and a separate unprinted bottom. The slightly lustrous navy cord has finer ribbing across its length. In grayscale, opposite light directions and a ten-view array the large markings remain printed motifs. No baked glints or detached dye patches were visible.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Striped side panels and plain oval base | PASS |
| 0b | Navy cinch and raised folded yellow rim | PASS |
| 0c | Visible inside closure at Z 134 | FAIL F01 |
| 1 | Left return loop | PASS |
| 2 | Left hanging cord with thickened end | PASS |
| 3 | Right return loop | PASS |
| 4 | Right hanging cord with thickened end | PASS |
| 5 | Central binding | PASS |
| C0,C1 | Lower and upper collision hulls | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0 base to sides and ground | Close the underside and support the body | PASS | 32 shared boundary edges around a 248.69 mm perimeter, no bottom penetration or gap. |
| J02 | 0 shoulder to band to flared hem | Hold gathered folds | PASS | The side profile narrows from X 81.29 to 32.69, rounds out to 36.36 across the cord and rises back to the hem. Continuous mesh in both exports. |
| J03 | 0 inner wall to closure | Converge the folds beneath the tie | FAIL F01 | All 32 inner edges meet a level unpleated patch spanning 53.66 by 32.87 mm. See F01. |
| J04 | 0 to 5 | Secure the front knot | PASS | 40 and 34 strict intersection points at the band, clear of the inner cuff. |
| J05 | 1 to 5 | Capture both left loop ends | PASS | 42 and 40 crossing points. Both end rings entirely within the knot by ray parity, six then five vertices each. The loop turns around X -58.94 and returns without piercing the bag. |
| J06 | 3 to 5 | Capture both right loop ends | PASS | 42 and 39 crossing points. Both end rings enclosed, both openings remain clear. |
| J07 | 2 to 5 and left tip | Secure left free end | PASS | 23 and 18 crossing points. Root ring enclosed, terminal flare ends on a sealed face above Z 48.18. |
| J08 | 4 to 5 and right tip | Secure right free end | PASS | 23 and 16 crossing points. Root enclosed. At X 40, Z 49 the rear of the tip clears the fabric by 1.52 and 1.54 mm. |
| J09 | C1 to C0 to ground | Approximate the tied profile and floor | PASS | 4 mm overlap at the neck and zero base elevation in collider and both visible meshes. |

### Findings

- **F01 [S2]** — `Component 0, inner mouth in 02 and 05, full exports and LOD1 polygon 481`
  - *Observed*: The pleats stop abruptly at a perfectly horizontal 1131.95 square mm fabric patch at Z 134. It spans 53.66 by 32.87 mm, with the same weave as the bag. A front view elevated 45 degrees still exposes about 393 square mm of projected flat surface, measured at 0.2 mm per pixel.
  - *Impact*: The exposed center looks like a rigid floor across the neck of a tied cloth pouch. The broad flat join breaks the drawstring gathering at a common tabletop viewing angle.
  - *Fix*: Carry the existing pleats inward and down through the neck, narrowing into a small recessed closure. Preserve the rolled edge, bow anchors and floor. Recheck the top, elevated front and section in both detail levels.

## Round 3 — REJECT

- **Reviewed At**: `2026-12-26T07:10:33.224152+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A soft yellow drawstring pouch with dark tiger stripes, a gathered flaring mouth and a navy bow with knotted tassel ends.
- **Summary**: The bag itself has a stable flat base, a continuous folded lip and five independent joins into the front knot. All six shells are closed, with no nonadjacent self-intersection. The 1968 triangle GLB and FBX and 1648 triangle LOD1 retain both bow openings and the sealed central recess. All normals face outward. Neither UV channel has collapsed triangles or positive-area overlap under either tested FBX triangulation. The embedded texture channels agree with the six 1024 square source maps. The public detail image fails to show the knot or any attachment, even though additional views of the exported geometry confirm those connections.

### Structural Review

- **fastening**: A continuous molded band surrounds the gathered neck. The center knot enters the front of the band. Both ends of each loop and the roots of both hanging ties terminate in the knot. The stop and flare on each tie form one uninterrupted shell. The close side views of the exports show no exposed loose cut ends.
- **load_path**: Each tie and bow loop transfers to the middle wrap, then to the circumferential band. The walls taper out from the cinch into the broad lower body, ending on a continuous oval sole. The upper recess closes at Z113. It represents a fastened pouch.
- **stability**: Both display levels have a flat 4435.57 mm2 footprint at Z0. The projected uniform-volume centroid is at least 28.35 mm inside the support hull. The lower convex proxy overlaps the visible sole over 4262.21 mm2. The upper proxy covers the folded neck and bridges its recess. Individual flexible ties are outside the simple proxy.
- **material_grain_direction**: The yellow body has a crosswise weave and broken edges to the dark stripe print. The stripes continue across the narrow side seams. Ribs on the blue cord run across the bent loops and hanging ties. The band is darker and less rough than the bag. Both materials are nonmetallic.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Flat oval base | PASS |
| P002 | Striped sack and side seams | PASS |
| P003 | Folded mouth and recessed throat | PASS |
| P004 | Integral neck cord | PASS |
| P005 | Front wrap | PASS |
| P006 | Left bow loop | PASS |
| P007 | Right bow loop | PASS |
| P008 | Left hanging cord | PASS |
| P009 | Right hanging cord | PASS |
| P010 | Left stop and flared end | PASS |
| P011 | Right stop and flared end | PASS |
| P012 | Lower collision hull | PASS |
| P013 | Upper collision hull | PASS |
| P014 | Public knot close-up and matching evidence crop | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Base / floor | Rest on a flat surface | PASS | The continuous 98 by 58 mm footprint reaches Z0 with 4435.57 mm2 of actual surface. |
| J002 | Base / sack | Support the filled volume | PASS | The flattened base transitions into the bulged side walls without a second layer or open perimeter. |
| J003 | Sack / gathered mouth | Retain the closed recess | PASS | The central pinch ends at Z113 below the undulating lip. At Z149 the side folds still have about 6.5 mm of radial thickness. |
| J004 | Mouth / neck cord | Constrict the folds | PASS | The blue neck band is part of the closed body surface at Z122.6 to 133.6 in both levels. |
| J005 | Neck cord / front wrap | Hold the knot | PASS | The insertion spans about 19.81 mm across the front at full detail and 18.58 mm at LOD1. It stays clear of the throat. |
| J006 | Left loop / front wrap | Close both legs of the loop | PASS | The two returns meet the knot at X-10.94 to -9.08 mm. The clear front opening is 366.12 mm2 at full detail and 366.12 mm2 at LOD1. |
| J007 | Left loop / sack | Keep the free bow off the shoulder | PASS | The loop clears the bag by at least 1.57 mm at full detail and 2.26 mm in LOD1. |
| J008 | Left tie / front wrap | Anchor the free end | PASS | The tie emerges through the lower front of the wrap at Z119.3 to 124.8 in the main mesh. The reduced tie still enters the wrap, with more than 1.2 mm to the neighboring loop. |
| J009 | Left tie / terminal stop | Thicken the end of the cord | PASS | The section grows from roughly 33 mm2 at Z73 to 108 mm2 at Z61, narrows and flares again at the end. This remains one closed shell. |
| J010 | Left stop and flare / sack | Keep the tassel clear of the fabric | PASS | The minimum free clearance is 0.189 mm and 0.303 mm in LOD1. There is no penetration. |
| J011 | Right loop / front wrap | Close both legs of the loop | PASS | The two returns meet the knot at X9.19 to 11.06 mm. The clear front opening is 366.12 mm2 at full detail and 429.76 mm2 at LOD1. |
| J012 | Right loop / sack | Keep the free bow off the shoulder | PASS | The loop clears the bag by at least 1.57 mm at full detail and 2.26 mm in LOD1. |
| J013 | Right tie / front wrap | Anchor the free end | PASS | The tie emerges through the lower front of the wrap at Z119.3 to 124.8 in the main mesh. The reduced tie still enters the wrap, with more than 1.2 mm to the neighboring loop. |
| J014 | Right tie / terminal stop | Thicken the end of the cord | PASS | The section grows from roughly 33 mm2 at Z73 to 108 mm2 at Z61, narrows and flares again at the end. This remains one closed shell. |
| J015 | Right stop and flare / sack | Keep the tassel clear of the fabric | PASS | The minimum free clearance is 0.146 mm and 1.099 mm in LOD1. There is no penetration. |
| J016 | Lower hull / ground | Represent the flat sole | PASS | The proxy reaches Z0 and covers 4262.21 mm2 of the actual footprint. |
| J017 | Lower hull / upper hull | Cover the neck | PASS | The convex pieces overlap from Z120 to Z124 with 2106.10 mm2 in common at Z122. The top reaches Z154. |

### Findings

- **S2-01 [S2]** — `previews/closeup.webp and the Knot panel in 04_closeup_joints.png`
  - *Observed*: The full 640 by 480 public crop shows only a dark area of ribbed cord. All 307200 pixels have more blue than red. The wrap edge, loop entries, neck band and yellow fabric are all outside the frame. The Knot panel repeats the crop.
  - *Impact*: The published detail view looks like a dark swatch. It provides no readable view of the knot or its attachment to the cinch.
  - *Fix*: Center the close-up near the front wrap at Z128 mm and show a field about 52 to 60 mm wide. Include the complete 22 mm wrap, the roots of both loops and both hanging cords, and some contrasting cloth. Regenerate the public close-up and knot panel and inspect both at delivery size.

## Round 4 — PASS

- **Reviewed At**: `2026-12-26T16:27:02+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A yellow fabric drawstring purse with dark tiger stripes, tied at a gathered mouth with a navy bow and two tasseled cords.
- **Summary**: A tied fabric purse with a deeply gathered mouth. The interior folds converge below the binding and the bow stays supported. The top, underside, side seams and suspended ends read consistently in both exports and at both levels of detail.

### Structural Review

- **fastening**: Six closed solids. The belt is a raised part of the main shell. Only the central binding crosses that belt, both arms of each bow and the two tails. All six buried cord ends were checked with the knot removed and by sectioning the assembled knot.
- **load_path**: The two loops and the independent tails feed into the same binding. At X 0, Z 127.5 the binding overlaps the front belt by 3.217 / 1.890. All terminal flares share geometry with their cords. The lower body expands to the shoulders and rests on a single continuous floor panel.
- **stability**: Uniform solid centroid projections (0.05745,1.84489) / (0.05768,1.88288) have margins 28.355 / 28.393. Contact spans X -48.9442 to 49.0558 and Y -26.5583 to 31.4417 at Z 0 in the display and collision meshes.
- **material_grain_direction**: Fine diagonal cloth weave beneath horizontal broken-edged stripes, with a narrow line down each side and cord fibers following the bow. The rear-left stripe terminates on the separate ground panel. At three of 32 perimeter edge midpoints the red change exceeds 40, up to 200.27. Underside magnification shows a clean cut at the base boundary, confined to Z 0. No colored fringe on the flanks or cord.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0.body | Striped pouch, shoulders and side seams | PASS |
| 0.foot | Bottom contact panel | PASS |
| 0.neck | Raised encircling cord | PASS |
| 0.mouth | Folded lip and gathered interior | PASS |
| 5 | Central bow binding | PASS |
| 1 | left bow loop | PASS |
| 2 | left hanging cord with terminal knot and flare | PASS |
| 3 | right bow loop | PASS |
| 4 | right hanging cord with terminal knot and flare | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0.foot to 0.body and floor | Support the loaded shape | PASS | 32 shared perimeter edges spanning 248.689. No floor intrusion, lifted seam or disconnected bottom in either mesh. |
| J02 | 0.body to 0.neck | Gather the shoulders | PASS | The body narrows into the raised navy band around Z 123 to 133. Continuous perimeter rings and no separate floating tie. |
| J03 | 0.neck to 0.mouth | Turn the fabric inward | PASS | The open folded rim returns through 32 sections down to the 15.308 perimeter closure. No shelf across the neck, no opening through the bag. |
| J04 | 5 to 0.neck | Capture the bow | PASS | Central crossover is confined to the matching navy band around Z 123.67 to 131.89 across both levels, with no orange cloth poking through. |
| J05 | 1 upper to 5 | Anchor the outgoing loop | PASS | At X -3.9442 Y -27.5583 Z 132. All cap vertices inside. Minimum vertical cover 1.4118 / 0.5588. All 13 strand sections keep radius 3.55. |
| J06 | 1 lower to 5 | Retain the loop return | PASS | Center Z 123. Minimum vertical cover 1.3963 / 0.5462. Open bend clears the body and the tail. |
| J07 | 2 to 5 | Suspend the free end | PASS | Center Y -35.0583 Z 126. Minimum cap vertex cover along Y 0.8497 / 0.2808. No loose end at the binding. |
| J08 | 2 to terminal flare | Keep one continuous finishing knot | PASS | Radius increases from 3.45 to 6.6 at Z 61, narrows to 4.2 then flares to 6.2. Minimum forward vertex clearance to the bag 0.197 / 0.315. No material crossing into the pouch. |
| J09 | 3 upper to 5 | Anchor the outgoing loop | PASS | At X 4.0558 Y -27.5583 Z 132. All cap vertices inside. Minimum vertical cover 1.4118 / 1.0855. All 13 strand sections keep radius 3.55. |
| J10 | 3 lower to 5 | Retain the loop return | PASS | Center Z 123. Minimum vertical cover 1.3963 / 1.0699. Open bend clears the body and the tail. |
| J11 | 4 to 5 | Suspend the free end | PASS | Center Y -35.0583 Z 126. Minimum cap vertex cover along Y 0.8497 / 0.3337. No loose end at the binding. |
| J12 | 4 to terminal flare | Keep one continuous finishing knot | PASS | Radius increases from 3.45 to 6.6 at Z 61, narrows to 4.2 then flares to 6.2. Minimum forward vertex clearance to the bag 0.15 / 1.133. No material crossing into the pouch. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

紐の交差とUVの重複を修正。口の内側を結び紐の下へ絞り、平らな閉じ面を約1132から9.76平方ミリに縮めた。接写に結び目と両脇の紐、布地が入るよう構図を変えた。
