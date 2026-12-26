# Independent Adversarial 3D Review — `specimen-jar`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T02:55:15.357911+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A clear specimen or sample jar with a ribbed orange screw cap and a blank white label.
- **Summary**: The transparent jar, ribbed orange cover and wrapped paper remain legible on reimport. GLB and FBX contain 1,812 triangles, with 1,332 in the reduced FBX. All three closed shells have consistent winding and outward normals. Both UV channels have positive triangle area and no overlapping interiors within each exported mesh under either FBX triangulation. The separate glass and opaque objects reuse atlas space. Each has its own material and UV layout. Independent horizontal cuts at 25.02, 42.015 and 55.97 mm find a hollow tube throughout the label height. The triangles visible across the diagnostic cut in sheet 05 do not occur in those mesh sections.

### Structural Review

- **fastening**: The cover bears on the mouth under gravity and extends 12 mm down the neck. Its skirt has 1 mm nominal radial clearance and provides lateral capture. This is a seated cover. No screw thread or locking seal is modeled. The paper follows the wall facets with 0.29 mm exposed relief.
- **load_path**: The lid transfers through the 3.2 mm rim into the molded shoulder, 3.5 mm side wall and thick bottom. The raised central underside leaves the continuous outer foot on the ground.
- **stability**: The 36 to 39 mm annular foot has a 38.57 mm margin about the projected uniform-density centroid. The convex collision proxy has a 35.01 mm support margin and the same base and top heights. Its eight-sided footprint approximates the round wall, inset by up to 5.08 mm near the lower body.
- **material_grain_direction**: Both FBX files specify 0.22 glass opacity and the GLB has the same alpha with transmission. Paper roughness near 219/255 and cap roughness near 102/255 distinguish the surfaces. The packed image channels agree with the six separate maps. The molded ribs retain even spacing when reduced from forty to twenty.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Annular foot | PASS |
| P002 | Recessed bottom | PASS |
| P003 | Clear side wall | PASS |
| P004 | Tapered shoulder | PASS |
| P005 | Neck and rim | PASS |
| P006 | Lid roof | PASS |
| P007 | Lid skirt and ribs | PASS |
| P008 | Paper label | PASS |
| P009 | Collision hull | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Foot / ground | bear | PASS | Both radial boundaries of the foot are at zero, with 56 ground vertices. |
| J002 | Foot / bottom | integral transition | PASS | The underside recess rises to 1.8 mm. The cavity floor at 6.5 mm leaves 4.7 mm of central glass. |
| J003 | Bottom / side | continuous glass | PASS | A sloped internal fillet leads into the cavity at 8 mm. The heel and outer wall are continuous. |
| J004 | Side / shoulder | continuous glass | PASS | The outer taper starts at 74 mm. Independent inner and outer profiles preserve a clear cavity through the turn. |
| J005 | Shoulder / neck | continuous glass | PASS | The inner radius reaches 33.8 mm as the exterior narrows to 37 mm. The neck ends at 100.1 mm. |
| J006 | Mouth / lid roof | seat | PASS | The flat underside at 100 mm receives the rim with 0.10 mm of concealed overlap. The opening is covered and clear below the roof. |
| J007 | Neck / skirt | lateral guide | PASS | The inside skirt radius of 38 mm clears the 37 mm neck. The lower edge stops 6 mm above the shoulder. |
| J008 | Lid skirt / roof | molded joint | PASS | The ribbed profile at radii 41.65 to 43 mm rolls into a stepped top bevel without a separate thin sheet. |
| J009 | Paper / side wall | bond | PASS | A 0.35 mm curved shell at radii 42.94 to 43.29 mm follows the wall between 25 and 56 mm. A hidden 0.06 mm inset avoids a coplanar front surface. Both vertical ends and both edges stay outside the cavity. |
| J010 | Collision hull / jar | approximate outer envelope | PASS | One closed convex hull with 76 triangles begins at the support plane. Its support polygon has a 0.902 intersection over union with the visible support hull and bridges the shallow neck recess. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

Reused the baked label material in the reduced mesh, leaving just the glass and surface material slots.
