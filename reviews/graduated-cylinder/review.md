# Independent Adversarial 3D Review — `graduated-cylinder`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T02:56:54.188154+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: An open graduated laboratory cylinder with a small pouring lip, blue scale marks and a blue hexagonal foot.
- **Summary**: The spout, hexagonal stand and 26 graduated strokes read clearly at the displayed scale. The transparent wall is subtler against the dark background than in the reimport views. GLB and FBX have 1,960 triangles, the reduced FBX has 1,768 and all preserve 28 closed shells. Winding, normals and both UV channels were checked on the individual glass and opaque meshes, including both FBX triangulations. Each mesh is free of zero-area or overlapping UV triangles. Separate objects reuse UV space.

### Structural Review

- **fastening**: The tube sits in a recessed 15 mm socket. Its lower chamfer clears the collar. All 26 strokes follow the glass facets and terminate on the outer skin, clear of the bore.
- **load_path**: The continuous spout and tube transfer to a solid 6.06 mm central glass bottom, then into the horizontal seat and the underside perimeter of the stand.
- **stability**: The uniform-density centroid falls within the hexagonal support by over 42.35 mm. A separate hexagonal proxy supports the narrow upper collision hull. Both meet at 14 mm and the foot starts at zero. The hulls represent the exterior bulk, bridging the open bore and omitting the local spout projection of about 12 mm at its tip.
- **material_grain_direction**: GLB and both FBX files retain distinct transparent and opaque materials with glass alpha 0.26. The six 1024-pixel maps match the packed channels. Enamel roughness near 63/255 and stand roughness near 82/255 suit the clean molded surfaces.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Hexagonal standing rim | PASS |
| P002 | Recessed base plate | PASS |
| P003 | Raised socket | PASS |
| P004 | Glass bottom | PASS |
| P005 | Hollow tube | PASS |
| P006 | Rolled mouth | PASS |
| P007 | Pouring spout | PASS |
| P008 | Major graduation at 39 mm | PASS |
| P009 | Minor graduation at 48 mm | PASS |
| P010 | Minor graduation at 57 mm | PASS |
| P011 | Minor graduation at 66 mm | PASS |
| P012 | Minor graduation at 75 mm | PASS |
| P013 | Major graduation at 84 mm | PASS |
| P014 | Minor graduation at 93 mm | PASS |
| P015 | Minor graduation at 102 mm | PASS |
| P016 | Minor graduation at 111 mm | PASS |
| P017 | Minor graduation at 120 mm | PASS |
| P018 | Major graduation at 129 mm | PASS |
| P019 | Minor graduation at 138 mm | PASS |
| P020 | Minor graduation at 147 mm | PASS |
| P021 | Minor graduation at 156 mm | PASS |
| P022 | Minor graduation at 165 mm | PASS |
| P023 | Major graduation at 174 mm | PASS |
| P024 | Minor graduation at 183 mm | PASS |
| P025 | Minor graduation at 192 mm | PASS |
| P026 | Minor graduation at 201 mm | PASS |
| P027 | Minor graduation at 210 mm | PASS |
| P028 | Major graduation at 219 mm | PASS |
| P029 | Minor graduation at 228 mm | PASS |
| P030 | Minor graduation at 237 mm | PASS |
| P031 | Minor graduation at 246 mm | PASS |
| P032 | Minor graduation at 255 mm | PASS |
| P033 | Major graduation at 264 mm | PASS |
| P034 | Base collision hull | PASS |
| P035 | Barrel collision hull | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Hexagonal rim / floor | support | PASS | All six sides of the lower band meet the ground. The 2 mm relief keeps the central underside off the floor. |
| J002 | Rim / plate | integral base | PASS | The beveled perimeter ties into the plate with no open edges. The center retains 8 mm of material below the socket. |
| J003 | Plate / socket | integral collar | PASS | The outer transition tapers from 33 to 31.5 mm radius. The top chamfer leaves an annular lip. |
| J004 | Glass bottom / socket floor | bear | PASS | The bottom starts at 9.94 mm against the 10 mm seat, a concealed 0.06 mm engagement. The tube rests on the floor. |
| J005 | Socket / tube | lateral containment | PASS | The socket bore radius of 28.85 mm provides nominal 0.35 mm clearance. The socket reaches 25 mm. |
| J006 | Glass bottom / tube | continuous wall | PASS | The inner floor begins at 16 mm. Radius 26 mm inside and 28.5 mm outside leave a 2.5 mm nominal barrel wall. |
| J007 | Tube / mouth | integral flare | PASS | The profile changes above 277 mm. Sections at 293 and 297.8 mm retain an open center in both mesh levels. |
| J008 | Mouth / spout | continuous pouring edge | PASS | The negative X projection extends to 41.4 mm from center. The upper lip remains closed around the pour opening with the inner return present at both detail levels. |
| J009 | Major graduation at 39 mm / tube | enamel contact | PASS | A 21.97 by 1.52 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J010 | Minor graduation at 48 mm / tube | enamel contact | PASS | A 10.99 by 0.98 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J011 | Minor graduation at 57 mm / tube | enamel contact | PASS | A 10.99 by 0.98 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J012 | Minor graduation at 66 mm / tube | enamel contact | PASS | A 10.99 by 0.98 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J013 | Minor graduation at 75 mm / tube | enamel contact | PASS | A 10.99 by 0.98 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J014 | Major graduation at 84 mm / tube | enamel contact | PASS | A 21.97 by 1.52 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J015 | Minor graduation at 93 mm / tube | enamel contact | PASS | A 10.99 by 0.98 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J016 | Minor graduation at 102 mm / tube | enamel contact | PASS | A 10.99 by 0.98 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J017 | Minor graduation at 111 mm / tube | enamel contact | PASS | A 10.99 by 0.98 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J018 | Minor graduation at 120 mm / tube | enamel contact | PASS | A 10.99 by 0.98 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J019 | Major graduation at 129 mm / tube | enamel contact | PASS | A 21.97 by 1.52 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J020 | Minor graduation at 138 mm / tube | enamel contact | PASS | A 10.99 by 0.98 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J021 | Minor graduation at 147 mm / tube | enamel contact | PASS | A 10.99 by 0.98 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J022 | Minor graduation at 156 mm / tube | enamel contact | PASS | A 10.99 by 0.98 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J023 | Minor graduation at 165 mm / tube | enamel contact | PASS | A 10.99 by 0.98 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J024 | Major graduation at 174 mm / tube | enamel contact | PASS | A 21.97 by 1.52 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J025 | Minor graduation at 183 mm / tube | enamel contact | PASS | A 10.99 by 0.98 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J026 | Minor graduation at 192 mm / tube | enamel contact | PASS | A 10.99 by 0.98 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J027 | Minor graduation at 201 mm / tube | enamel contact | PASS | A 10.99 by 0.98 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J028 | Minor graduation at 210 mm / tube | enamel contact | PASS | A 10.99 by 0.98 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J029 | Major graduation at 219 mm / tube | enamel contact | PASS | A 21.97 by 1.52 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J030 | Minor graduation at 228 mm / tube | enamel contact | PASS | A 10.99 by 0.98 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J031 | Minor graduation at 237 mm / tube | enamel contact | PASS | A 10.99 by 0.98 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J032 | Minor graduation at 246 mm / tube | enamel contact | PASS | A 10.99 by 0.98 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J033 | Minor graduation at 255 mm / tube | enamel contact | PASS | A 10.99 by 0.98 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J034 | Major graduation at 264 mm / tube | enamel contact | PASS | A 21.97 by 1.52 mm projected stroke follows the facets with 0.05 mm inset and 0.21 mm relief. Its position and contact survive reduction. |
| J035 | Base hull / foot | grounded approximation | PASS | Twenty triangles describe the hexagonal prism. Its maximum 3 mm extension at the ground is confined to the foot bevel. |
| J036 | Barrel hull / base hull | compound support | PASS | The 44-triangle tapered barrel hull starts on the upper face of the foot hull. Its envelope covers the shaft at about 29 to 30 mm radius without filling the open space beside the stand. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
