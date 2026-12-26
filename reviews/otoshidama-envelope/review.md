# Independent Adversarial 3D Review — `otoshidama-envelope`

- **Final Verdict**: **PASS** (Round 3)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T11:02:09+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A small flat Japanese gift envelope or folded packet in ivory, bearing a red plum blossom and two narrow red and gold bands. Most likely a celebratory money envelope.
- **Summary**: The long ivory packet, five red petals, gold stamens and paired lines read as a small celebratory money envelope. The back folds, recessed seam and wrapped edges remain visible without the print. The solid section suits a closed static packet. Full and reduced exports retain the same footprint, fold contacts and printed edges.

### Structural Review

- **fastening**: Both end flaps overlap the central back and terminate the longitudinal seam. All transitions are contiguous within one shell. The closed folds suggest glued paper. There are no loose decals, separate inserts or openable flaps.
- **load_path**: The face and side returns lead into two trapezoidal folded ends on the back. Both ends rest across the width on the table, with the intervening back panel 0.34 mm clear.
- **stability**: At Z0 the two contact regions total 1881.688 and 1881.305 mm2 in full and reduced geometry. Their convex hull spans 7767.25 mm2. Uniform-density centroids (0.00001,0.03579,1.62343) and (0.00004,0.03598,1.62374) have 31.55 mm minimum margin. Convex proxy placement differs by at most 0.052 mm at the deepest display point.
- **material_grain_direction**: Fine, low-contrast paper fibres remain visible in the ivory areas. No imposed wood-like direction or repeated stains. Moving the test light changes the gold response. The flower and stripe order remain distinct in a ten-copy colour and grayscale comparison.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0 | Closed paper packet with upper and lower rear folds, central overlap, four edge rolls and rounded corners | PASS |
| 0 surface | Five-petalled blossom, twelve gold stamens and two printed transverse bands | PASS |
| C0 | Single simplified collision mesh | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Front to four sides and corners | Round the paper over the filled packet | PASS | Flat at Z3 to X +/-31.55, then rounded to +/-32.50. At /X/32.49 the middle section still spans Z1.322 to 1.730. All four corner returns close at both levels. |
| J02 | Rear overlap to both end folds | Close the back seam | PASS | Groove from about X -0.66 to +0.48. Deepest Z0.55 versus Z0.34 on either side, leaving 2.45 mm to the face. The seam ends under each fold. No through cut or duplicate layer. |
| J03 | Upper and lower end folds to table | Spread support at both ends | PASS | At X0 the upper contact runs from about Y43.26 to 61.55 and the lower from -61.55 to -44.26. There are 60/44 ground vertices and 56/40 ground triangles. Fold toes and both sets of diagonal returns survive the reduction. |
| J04 | Printed face to left and right returns | Carry the paired bands just over the fold | PASS | Both sides at Y-12 have red and Y-7 have gold through Z1.75. At Z1.32 both return to unprinted stock. Y-9.5 stays ivory. The flower is confined to the face. No detached foil or bleed onto the back. |
| J05 | C0 to contact ends | Approximate the broad floor support | PASS | Minimum Z +0.01411 mm. Convex support spans both end folds within 0.052 mm of the displayed ground plane. The small inclination has no visible effect on the fold silhouette. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T11:12:02+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A small Japanese gift or money envelope, with a red plum blossom and two red and gold lines wrapped around the cream paper. I recognize this design from the earlier review.
- **Summary**: A sealed gift envelope with two folded ends and a continuous rear seam. Its blossom and stripes remain legible after reduction. Both display meshes and the new collision hull sit flat. The hull spans the shallow rear recess and preserves the support level.

### Structural Review

- **fastening**: One closed shell models the filled envelope. The folded ends and long rear seam are relief in that shell. The top is at Z=3 and the plain back is at Z=0.34, leaving 2.66 of material. The deepest part of the groove reaches about Z=0.55 and leaves 2.45. The motif is printed on the surface. There is no separate flap, movable closure or loose decoration.
- **load_path**: Both ends return to Z=0. Across the longitudinal section the folded pads support the central body from opposite ends. A cross section at X=32.49 and Y=-12 still has stock from Z=1.32213 to 1.73000 on both meshes, with no open edge.
- **stability**: 60 and 44 vertices on the datum form two broad contact patches totaling 1881.68796 and 1881.30491 square mm. Their support hull covers 7767.25018 square mm. Uniform volume centroids (0.00001,0.03579,1.62343) and (0.00004,0.03598,1.62374) are over 31.54 inside the support boundary. The collider rests at the same Z with six coplanar points.
- **material_grain_direction**: The subdued paper fiber stays continuous at the rounded ends. The printed red and gold stripes run crosswise and turn around the left and right edges to the same height. The five petals and twelve stamens stay separate where expected. The underside has neither band nor metallic flecks.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Cream shell, rounded side walls and front printing | PASS |
| 0b | Back, center groove and two end folds | PASS |
| 0c | Red plum and transverse ink and foil bands | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0a / 0b at +Y | Closed upper fold | PASS | Centers at Y=51 read Z=0 and 3 on both meshes. The support pad tapers toward its inner end near Y=43.26. |
| J02 | 0a / 0b at -Y | Closed lower fold | PASS | At Y=-51 the full 3 height returns. The pad tapers near Y=-44.26. Neither end opens or projects below the datum. |
| J03 | 0b / long seam | Stamped rear crease | PASS | At (-0.017,-0.78) the recessed back is at 0.52486 / 0.53692, against 0.34 on plain paper. The crease terminates under the end folds. |
| J04 | 0c / 0a both rims | Printed wrap | PASS | Y=-12 is red and Y=-7 gold at Z=1.75 on both sides. At Z=1.32 both positions are paper. At Y=-9.5 the gap stays clear at both heights on both levels. |
| J05 | 0b / floor and collision hull | Flat support | PASS | 56 and 40 display triangles respectively contact the floor. The proxy shares the floor and top elevation. Its broader contact across the recess is consistent with simplified convex support. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T11:41:24+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: Flat Japanese gift-money packet or pochi envelope. Red plum blossom, gold stamens and parallel red and gold bands on ivory paper.
- **Summary**: The plum and twin bands identify a small presentation packet. Both folded ends, their corner returns and the central back seam remain visible in low-angle underside views. The print registers around both sides even after reduction and remains distinct in small repeated and grayscale views.

### Structural Review

- **fastening**: The front, side returns, recessed seam and folded ends form a single closed shell representing the sealed state. Color and foil stay on the paper surface.
- **load_path**: The broad top and sides connect to two wider end folds. Both folds bear on Z0 while the back field clears the floor by 0.34.
- **stability**: The support hull spans 7767.250 mm2. Its minimum margin about the uniform-volume centroid exceeds 31.549 at either level. Actual contact 1881.688 full and 1881.305 reduced, on two end patches.
- **material_grain_direction**: The ivory field has low-contrast paper fiber. Both colored rules run transversely and turn along the curved side edges. Gold and red remain separate at the flower center.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Continuous packet body, two rounded sides and blossom print | PASS |
| 0b | Negative-Y end fold and returns | PASS |
| 0c | Positive-Y end fold and longitudinal lap | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0b / 0a | Folded short end | PASS | At X0.72 the underside goes from Z0 at Y -52.50 to Z0.34 at -43.51. Front remains continuous at Z3. |
| J02 | 0c / 0a | Opposite flap | PASS | At X0.72 Z0 at Y44.51 rises to 0.258 full or 0.242 reduced at 42.99. No separation or through slot. |
| J03 | 0c / 0a back | Center lap relief | PASS | At Y1.15 the groove near X -0.12 has Z0.496 full and 0.526 reduced versus 0.340 outside. Both ends meet the transverse folds. |
| J04 | 0b / floor | First bearing area | PASS | Z0 patch between Y -61.55 and -44.26 covers 914.862 full and 914.677 reduced. |
| J05 | 0c / floor | Second bearing area | PASS | Z0 patch between Y43.26 and 61.55 covers 966.826 full and 966.628 reduced. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
