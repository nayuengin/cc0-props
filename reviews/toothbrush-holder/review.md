# Independent Adversarial 3D Review — `toothbrush-holder`

- **Final Verdict**: **PASS** (Round 3)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T02:15:20.566223+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A handleless Japanese teacup with a short ring foot, tapering white glazed walls, blue vertical brushstrokes and a blue lip.
- **Summary**: The blind image reads as a blue and white cup. Its open beaker form is suitable for holding toothbrushes, although the bare vessel also reads as a teacup. The visual mesh has an unobstructed cavity about 80 mm deep. Both full exports have 1,984 triangles and the reduced mesh has 1,488. Each has one closed outward shell, no self-crossing and no collapsed triangles or positive-area overlaps in either UV channel. The six preview images show the same form. The supplied convex proxy spans the opening.

### Structural Review

- **fastening**: The foot, heel, walls and rounded lip form one ceramic piece. A recessed underside, continuous inner floor and smoothly turned lip are present in the sections and the three exports.
- **load_path**: The contents bear on a 9.25 mm thick center and the load spreads into the ring through the curved shoulder. The tapered walls have roughly 4.4 mm radial thickness near the lower straight section.
- **stability**: A 46.7 mm diameter support ring rests at zero with a 23.24 mm support margin around the projected volume center. At LOD1 the margin remains 23.15 mm. The eight-point bottom of the collision mesh also sits at zero.
- **material_grain_direction**: Eighteen cobalt strokes follow the taper of the outer wall. A full turn of sampled surface colors shows both blue bands continuing without a split at the wrap. The glossy wall and lip have median roughness 41 out of 255 versus 143 at the foot. The supplied 1024-square maps match the embedded channels and the metallic-smoothness packing.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Ring foot and recessed base | PASS |
| P002 | Curved lower shoulder | PASS |
| P003 | Inner floor | PASS |
| P004 | Tapered outer wall and blue pattern | PASS |
| P005 | Rolled lip | PASS |
| P006 | Inner wall and open mouth | PASS |
| P007 | Convex collision proxy | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Ring / ground | seat the cup | PASS | The foot lies between 19.25 and 23.35 mm radius at zero. The middle underside is 3.6 mm higher. |
| J002 | Ring / shoulder | support the wider body | PASS | The 24 mm outer foot radius increases through successive fillets to 30.65 mm at height 9.43 mm. |
| J003 | Shoulder / inner floor | form a solid base | PASS | The floor center is 12.85 mm above the support plane. Both cuts show solid ceramic around the recess. |
| J004 | Inner floor / wall | form the bottom return | PASS | The floor rises gently to 13.2 mm at radius 21.7 mm before rolling into the inner wall. |
| J005 | Outer wall / lip | finish the edge | PASS | The wall flares to 42 mm radius, turns over the blue edge at 93 mm and returns into the opening. |
| J006 | Lip / inner wall | provide clear entry | PASS | The inner diameter at height 90.4 mm is 75.24 mm. A single cavity narrows to 55.16 mm near the lower return at height 19.2 mm. |
| J007 | Proxy / foot and walls | approximate external contact | PASS | A 40-vertex, 76-triangle convex body spans 0 to 93 mm. Its support hull is 90.6 percent of the visual support hull area and within 1.78 mm at the boundary. Its solid top precludes insertion into the cavity under collision. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T02:41:27.982983+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A tall open ceramic tumbler or holder with a cobalt rim, tapered white body, vertical blue strokes and a narrow foot.
- **Summary**: The unlabelled view reads as an open ceramic beaker suitable for holding brushes. The tapered body, blue border and nineteen long blue strokes remain intact on all sides in the raw sheets, previews and reimports. The model measures 84 by 84 by 93 mm. GLB and FBX contain 1,984 triangles and LOD1 contains 1,488. All three meshes are closed, with outward surface orientation, no crossings and no collapsed or overlapping faces in either UV channel. Both FBX diagonals were tested. The separate collision mesh is an exterior envelope.

### Structural Review

- **fastening**: The beaker is a single fired shape. Its recessed foot, flared base, sidewall and rolled rim share one closed surface. The blue strokes and rings lie in the glaze without separate floating faces.
- **load_path**: At the center the interior floor is 12.85 mm high and the underside recess is 3.6 mm high, leaving 9.25 mm of ceramic. The lower wall curves under the floor into the foot. At 19.2 mm height the wall is about 4.45 mm thick.
- **stability**: The volume centroid projects onto the center of the contact ring. The nearest bearing edge of its convex footprint is 23.24 mm away in the full mesh and 23.15 mm away in LOD1. The collision hull starts at the same zero plane.
- **material_grain_direction**: The cobalt strokes align with the taper and end above the lower blue band. Each of the 253 pattern rows contains nineteen blue runs. The glossy wall and lip have a roughness code of 41 while the less reflective contact region reaches 143. No directional grain is present.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Annular foot | PASS |
| P002 | Recessed underside | PASS |
| P003 | Flared lower shoulder | PASS |
| P004 | Tapered wall | PASS |
| P005 | Nineteen cobalt strokes and lower band | PASS |
| P006 | Rolled blue lip | PASS |
| P007 | Lined cavity and floor | PASS |
| P008 | Exterior collision hull | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Foot / ground | bear | PASS | Both meshes have a level annulus at radii 19.25 to 23.35 mm, with a contact width of 4.1 mm. |
| J002 | Foot / recessed underside | close | PASS | The inside foot wall rounds into the recessed underside, leaving the central disc above the ground. |
| J003 | Foot / flared shoulder | support | PASS | At 4.9 mm the outer radius is 24 mm. The shoulder flares to 30.65 mm by 9.43 mm height. |
| J004 | Shoulder / tapered wall | carry | PASS | Both profile rings flow into the long sidewall above the lower blue stripe. |
| J005 | Blue pattern / white glaze | decorate | PASS | The longitudinal marks stop short of both circular bands. No broken or doubled stripe is visible at the wrap. |
| J006 | Exterior / rolled lip | round | PASS | At 90.32 mm the radius reaches 42 mm and turns inward to the high point at 93 mm. |
| J007 | Lip / interior | return | PASS | The rim curves into the 37.62 mm inner radius at 90.4 mm. The opening is unobstructed on both visual meshes. |
| J008 | Interior / floor | close | PASS | The basin curves from a 27.58 mm inner radius through the cove to a closed floor with no pierced triangles. |
| J009 | Collision hull / exterior | approximate | PASS | The 76-triangle convex hull matches height and ground plane with 90.6 percent intersection over union of the two convex support footprints. It spans the opening and supplies exterior contact only. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
