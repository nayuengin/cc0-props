# Independent Adversarial 3D Review — `omikuji-cylinder`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T11:55:34+09:00`
- **Severity**: `S0=0`, `S1=1`, `S2=0`, `S3=0`
- **Blind Identification**: An octagonal Japanese omikuji fortune-stick shaker with a small off-center dispensing hole, red body, gold bands and plum blossoms.
- **Summary**: The red octagonal shaker has a genuine rolled dispensing hole, a deep empty chamber and an unbroken base. The supplied convex proxy cuts across the rear right corner deeply enough to pass through the inner wall over most of the height.

### Structural Review

- **fastening**: The top, chamber wall, raised gold bands and base turn into each other in one continuous shell. The bevels change section without introducing detached caps or stacked coplanar surfaces.
- **load_path**: Top thickness 5.92. Each of the eight side flats measures 4.841 through the body and 6.447 through the bands. The walls lead down to a 5.85 base. The hollow interval along the central ray runs from 5.85 to 180.08.
- **stability**: The sole is flat at 0 with 5765.74 / 5765.47 square mm of support. Volume centroids (-0.045,-0.031,92.881) and (-0.044,-0.030,92.884) project 41.66 inside the support boundary. The proxy has the correct upright height and seats on eight vertices with 32.31 margin.
- **material_grain_direction**: The lacquer sheen follows the flats and rolled edges. Both flowers and their buds stay on the front panel with aligned metallic detail. The raised gold strips wrap all eight corners. There is no exposed directional timber.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Flat sole, interior floor and lower band | PASS |
| 0b | Eight red faces and front plum spray | PASS |
| 0c | Upper band and top plate | PASS |
| 0d | Turned bore and chamber | PASS |
| C | Convex collision mesh | FAIL F01 |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Sole to floor | Upright support | PASS | 40 / 24 level triangles at zero. |
| J02 | Lower band to body | Continuous outside return | PASS | The band steps inward between 12.89 and 15.04 around all eight flats, leaving a continuous wall. |
| J03 | Body to upper band | Carry the top | PASS | The matching step runs from 170.96 to 173.11 and remains closed on both meshes. |
| J04 | Bore to chamber | Provide a through opening centered at (19,13) | PASS | The axial ray hits only the floor at 0 and 5.85. The top radius 7.41 tapers to 6.18 between 181 and 184.84 then opens to 7.12 on the interior. Minimum clear diameter 12.254 / 12.123 on the 24 / 16 sided throat. |
| J05 | Proxy to floor | Static support | PASS | Eight points at zero support the centered body. |
| J06 | Proxy to rear right wall | Represent the side boundary | FAIL F01 | The diagonal face runs behind the inside wall even halfway up the shaft. |

### Findings

- **F01 [S1]** — `omikuji-cylinder_collider.fbx, +X/+Y corner from lower band to upper band`
  - *Observed*: The rear right corner is omitted. At X=18 and Z=92.23 the outer wall lies at Y=42.614 / 42.576 and the inner wall at 35.893 in both levels. The proxy stops at 29.925. Its diagonal side plane cuts 13.465 into each gold band.
  - *Impact*: A side contact along negative Y at this section reaches the collision boundary only after crossing the entire visible wall and extending 5.97 into the chamber. A flat obstacle aligned with the diagonal face can intersect both bands and the full-height red corner at once.
  - *Fix*: Rebuild the proxy with one support corner per octagonal sector on each ring. Preserve the flat sole and overall height. Recheck all eight directions against both bands and the mid-wall section, especially the missing rear right sector.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T12:16:55+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A vermilion octagonal omikuji fortune-stick dispenser with a small offset outlet in the lid, gold bands and plum blossoms.
- **Summary**: The plum motif, octagonal body and offset through-hole identify the dispenser. The hollow chamber and rolled lips survive reduction. The collision solid supports all eight corners and rests flush on the same plane.

### Structural Review

- **fastening**: Each level is one continuous watertight shell. Band shoulders, inset end plates, aperture lining and the inside corners all have returns with no open edges. The plum is surface decoration.
- **load_path**: The roof blends into all eight walls. Flat wall sections measure 4.84 mm at mid-height and transfer load through the lower shoulder into a 5.85 mm floor.
- **stability**: The full and reduced support footprints are 5765.74 and 5765.47 square mm. Both lie at zero. The solid centroid projects within 0.06 mm of center with at least 41.66 mm clearance to the support boundary.
- **material_grain_direction**: The plum runs up the front flat and stops before the arrises. The metallic masks follow the blossom strokes and the two bands. Plain lacquer has no timber grain or directional break.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Octagonal shaft and chamber | PASS |
| 0b | Upper band and roof | PASS |
| 0c | Off-axis outlet with turned lip | PASS |
| 0d | Lower band, floor and red return | PASS |
| surface | Front plum, rim masks and lacquer | PASS |
| proxy | Octagonal convex collision solid | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0a to 0b | upper shoulder | PASS | The shaft flat at radius 42.949 widens from Z 170.96 to an outer flat at 44.555 by Z 173.11. All eight upper returns connect. |
| J02 | 0b to 0c | through-hole | PASS | Centered at (19,13). The 5.92 mm roof turns from radius 7.41 through 6.55 to the 6.18 throat, then flares to 7.12 inside. Minimum clear widths across the 24 and 16 sided throats are 12.25 and 12.12. |
| J03 | 0c to 0a | open chamber | PASS | The vertical ray at (18,12) intersects only the floor at Z 0 and 5.85. At (0.1,0) it also hits Z 180.08 and 186. Chamber height 174.23. |
| J04 | 0a to 0d | lower shoulder and floor | PASS | All eight lower band faces return to the body between Z 12.89 and 15.04. The inside corner rises from Z 5.85 to 6.92. No open sliver or internal overlap. |
| J05 | surface to 0a | motif and finish registration | PASS | Metallic flower probes at Z 54.02 through 131.98 remain on the front. The other seven flats sample red at mid-height. Both levels preserve the branch and two blossoms. |
| J06 | proxy to 0d | floor and corner support | PASS | Both footprints are horizontal at Z 0. Each of the eight diagonal supports remains under the corresponding rim corner and the simplified shoulder error stays below half a millimeter. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

Replaced the clipped collision corner with a regular eight-sided shell and level base. Compared all eight corners with the visible mesh.
