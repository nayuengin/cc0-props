# Independent Adversarial 3D Review — `fortune-bean-packets`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T03:56:27.357900+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: Two small triangular folded paper packets, yellow and pink, decorated with plum blossoms. The diagonal end seams suggest wrapped sweets or little paper pyramids.
- **Summary**: The pair reads as two sealed paper parcels. A narrow crease at the pink lower corner resolves into a folded return under magnification. Side and bottom views, through sections and isolated oblique views show the surface closing cleanly. I found two closed, outward shells with no crossed walls in the 1,920-triangle GLB and FBX and the 960-triangle reduced FBX. Neither UV channel had collapsed or overlapping triangle interiors, including checks of both quad diagonals. The enclosed contents cannot be identified through the paper.

### Structural Review

- **fastening**: Each packet has a continuous wrapper with two triangular side folds. Their converging edges connect to a central crease running to the tip. A cross section at 18.9 mm shows about 0.53 mm of fold relief on the main mesh and 0.45 mm on the reduced mesh. No loose corner, detached seam or unsealed tip is exposed. The enclosed volume represents an opaque parcel and gives no separate measure of paper gauge.
- **load_path**: Each wrapper carries its own volume through the sloping faces and tucked ends into a broad flat bottom. The rolled lower edge widens from 50.22 by 36.22 mm at the floor to 52 by 38 mm at 1 mm above the floor. Both bottoms have downward normals.
- **stability**: Each foot covers about 1,817 square mm at zero height. For uniform fill the centroids lie at X = -27 and +27 mm, Y = 0 and height 13.93 mm. Both projections sit 18.11 mm inside the nearest foot edge. Separate closed convex proxies preserve the two supports, each with a footprint intersection over union of 0.9989.
- **material_grain_direction**: The white and warm gold blossoms on yellow and cream and red blossoms on pink follow the sloping faces. The fine paper texture continues over the narrow folds and pale underside. Oblique views of both levels preserve the petals and matte highlights with no exposed atlas border. The six 1,024-square maps and embedded channels agree, with zero metal and a mean roughness near 191 out of 255.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Yellow flat bottom and rolled edge | PASS |
| P002 | Yellow front panel | PASS |
| P003 | Yellow back panel | PASS |
| P004 | Yellow left triangular return | PASS |
| P005 | Yellow right triangular return | PASS |
| P006 | Yellow left upper seam | PASS |
| P007 | Yellow right upper seam | PASS |
| P008 | Yellow sealed point | PASS |
| P009 | Yellow blossom print and paper finish | PASS |
| P010 | Yellow individual convex proxy | PASS |
| P011 | Pink flat bottom and rolled edge | PASS |
| P012 | Pink front panel | PASS |
| P013 | Pink back panel | PASS |
| P014 | Pink left triangular return | PASS |
| P015 | Pink right triangular return | PASS |
| P016 | Pink left upper seam | PASS |
| P017 | Pink right upper seam | PASS |
| P018 | Pink sealed point | PASS |
| P019 | Pink blossom print and paper finish | PASS |
| P020 | Pink individual convex proxy | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Yellow bottom / floor | seat | PASS | The flat foot lies at zero height beneath X = -27 mm in both detail levels. Its projected center has an 18.11 mm margin. |
| J002 | Yellow front panel / bottom | rolled fold | PASS | The bottom turns up to the sloping face through the first millimeter. The edge stays closed from one corner to the other. |
| J003 | Yellow back panel / bottom | rolled fold | PASS | The bottom turns up to the sloping face through the first millimeter. The edge stays closed from one corner to the other. |
| J004 | Yellow left return / bottom | tuck | PASS | The lower end rolls out to X = -53 mm at 1 mm height. The corner closes on the same shell as the bottom. |
| J005 | Yellow left return / front panel | diagonal fold | PASS | At 10.01 mm height the diagonal crosses about 10 mm from the midline. A shallow ridge survives reduction and runs to the central crease without crossing the adjoining face. |
| J006 | Yellow left return / back panel | diagonal fold | PASS | At 10.01 mm height the diagonal crosses about 10 mm from the midline. A shallow ridge survives reduction and runs to the central crease without crossing the adjoining face. |
| J007 | Yellow left return / upper seam | fold convergence | PASS | The two diagonal legs meet near the center at 18.9 mm height. The indentation above them continues toward the point without an exposed cut. |
| J008 | Yellow left seam / sealed point | closure | PASS | The seam is still recessed at 36.4 mm height. At 54.7 mm the packet retains a finite section about 0.8 by 0.6 mm before closing at 55 mm. |
| J009 | Yellow right return / bottom | tuck | PASS | The lower end rolls out to X = -1 mm at 1 mm height. The corner closes on the same shell as the bottom. |
| J010 | Yellow right return / front panel | diagonal fold | PASS | At 10.01 mm height the diagonal crosses about 10 mm from the midline. A shallow ridge survives reduction and runs to the central crease without crossing the adjoining face. |
| J011 | Yellow right return / back panel | diagonal fold | PASS | At 10.01 mm height the diagonal crosses about 10 mm from the midline. A shallow ridge survives reduction and runs to the central crease without crossing the adjoining face. |
| J012 | Yellow right return / upper seam | fold convergence | PASS | The two diagonal legs meet near the center at 18.9 mm height. The indentation above them continues toward the point without an exposed cut. |
| J013 | Yellow right seam / sealed point | closure | PASS | The seam is still recessed at 36.4 mm height. At 54.7 mm the packet retains a finite section about 0.8 by 0.6 mm before closing at 55 mm. |
| J014 | Yellow front and back / sealed point | closure | PASS | The sloping faces taper into a shared closed tip. Neither level exposes an internal surface or a floating cap. |
| J015 | Yellow blossom print / wrapper | surface registration | PASS | Main and reduced oblique views preserve the blossom silhouettes across the sloped face. The faint pattern continues over the tucked ends and underside. |
| J016 | Yellow convex proxy / parcel | outer envelope | PASS | A separate closed 22-triangle hull reaches the floor and the 55 mm tip. Its support footprint matches the individual packet to 0.9989 intersection over union. |
| J017 | Pink bottom / floor | seat | PASS | The flat foot lies at zero height beneath X = 27 mm in both detail levels. Its projected center has an 18.11 mm margin. |
| J018 | Pink front panel / bottom | rolled fold | PASS | The bottom turns up to the sloping face through the first millimeter. The edge stays closed from one corner to the other. |
| J019 | Pink back panel / bottom | rolled fold | PASS | The bottom turns up to the sloping face through the first millimeter. The edge stays closed from one corner to the other. |
| J020 | Pink left return / bottom | tuck | PASS | The lower end rolls out to X = 1 mm at 1 mm height. The corner closes on the same shell as the bottom. |
| J021 | Pink left return / front panel | diagonal fold | PASS | At 10.01 mm height the diagonal crosses about 10 mm from the midline. A shallow ridge survives reduction and runs to the central crease without crossing the adjoining face. |
| J022 | Pink left return / back panel | diagonal fold | PASS | At 10.01 mm height the diagonal crosses about 10 mm from the midline. A shallow ridge survives reduction and runs to the central crease without crossing the adjoining face. |
| J023 | Pink left return / upper seam | fold convergence | PASS | The two diagonal legs meet near the center at 18.9 mm height. The indentation above them continues toward the point without an exposed cut. |
| J024 | Pink left seam / sealed point | closure | PASS | The seam is still recessed at 36.4 mm height. At 54.7 mm the packet retains a finite section about 0.8 by 0.6 mm before closing at 55 mm. |
| J025 | Pink right return / bottom | tuck | PASS | The lower end rolls out to X = 53 mm at 1 mm height. The corner closes on the same shell as the bottom. |
| J026 | Pink right return / front panel | diagonal fold | PASS | At 10.01 mm height the diagonal crosses about 10 mm from the midline. A shallow ridge survives reduction and runs to the central crease without crossing the adjoining face. |
| J027 | Pink right return / back panel | diagonal fold | PASS | At 10.01 mm height the diagonal crosses about 10 mm from the midline. A shallow ridge survives reduction and runs to the central crease without crossing the adjoining face. |
| J028 | Pink right return / upper seam | fold convergence | PASS | The two diagonal legs meet near the center at 18.9 mm height. The indentation above them continues toward the point without an exposed cut. |
| J029 | Pink right seam / sealed point | closure | PASS | The seam is still recessed at 36.4 mm height. At 54.7 mm the packet retains a finite section about 0.8 by 0.6 mm before closing at 55 mm. |
| J030 | Pink front and back / sealed point | closure | PASS | The sloping faces taper into a shared closed tip. Neither level exposes an internal surface or a floating cap. |
| J031 | Pink blossom print / wrapper | surface registration | PASS | Main and reduced oblique views preserve the blossom silhouettes across the sloped face. The faint pattern continues over the tucked ends and underside. |
| J032 | Pink convex proxy / parcel | outer envelope | PASS | A separate closed 22-triangle hull reaches the floor and the 55 mm tip. Its support footprint matches the individual packet to 0.9989 intersection over union. |
| J033 | Yellow packet / pink packet | separate supports | PASS | The main and reduced wrappers stop at X = -1 and +1 mm along their closest edges. The two collision hulls preserve the 2 mm gap. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
