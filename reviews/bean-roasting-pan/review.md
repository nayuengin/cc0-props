# Independent Adversarial 3D Review — `bean-roasting-pan`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T03:33:49.238728+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A small, straight-sided black frying pan with a rolled rim, a pale wooden handle and two small gold-colored fasteners on a dark neck.
- **Summary**: The straight pan wall, open cooking surface, rolled lip and two fastener heads read at the supplied viewing scales. Sections and opposing close views resolve the dark socket. The FBX and GLB at 1,888 triangles and the 1,304-triangle lower level retain four closed shells, three intended contacts and outward normals. Both UV channels have positive face area and no area overlaps across the tested triangulations. Reimport evidence, image channels and material assignments agree. The two convex collision pieces follow the exterior and cover the mouth of the vessel.

### Structural Review

- **fastening**: The flared socket seats in the wall over a 28 mm height, with 3.6 mm of engagement along the centerline. A continuous stepped shoulder carries the wooden portion. Both rounded fastener heads seat on the socket. Their buried portions and the internal attachment inside the handle are represented by the exterior assembly.
- **load_path**: The grip transfers lifting load into the collared neck and the broad attachment on the wall. The rounded return joins that wall to the 5 mm floor. The flat base bears the stationary load.
- **stability**: The 182 mm bearing diameter surrounds the equal-density center projection with 37.3 mm of clearance at full resolution and 37.7 mm at the lower level. The 92-triangle compound proxy touches the same ground plane, with 0.960 footprint IoU on the base. Its separate raised handle keeps the space below the shaft clear.
- **material_grain_direction**: Broad light and dark growth lines follow the grip length and curve across the end grain. Cross sections at 61, 115 and 159 mm along X show no abrupt albedo discontinuity at a shared face boundary. The dark pan and socket remain metallic, the grip dielectric and the two warm heads more reflective than the wall. External maps match the embedded channels.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Pan floor, curved return, upright wall and rolled lip | PASS |
| P002 | Flared socket, retaining collar and tapered wooden grip | PASS |
| P003 | Inboard fastener head | PASS |
| P004 | Outboard fastener head | PASS |
| P005 | Basin collision hull | PASS |
| P006 | Handle collision hull | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Basin / support plane | Stable bearing | PASS | The flat bottom spans radius 91 mm at Z zero. Both detail levels preserve the bearing plane. |
| J002 | Basin floor / side wall / lip | Continuous shell | PASS | The 5 mm bottom turns into a 5.4 mm wall and returns over a 3.6 mm wide crown at Z 48 mm. No open edge or self-crossing. |
| J003 | Socket / outer wall | Anchored handle | PASS | The socket starts at X 7 mm, between the inner face at 5.2 and the outer face at 10.6 mm. It stays outside the cavity at both levels. |
| J004 | Wooden grip / retaining collar | Seat the reduced grip end | PASS | One closed profile steps down to a 22.6 mm diameter at X 48 mm. The material boundary follows this seat on both levels. |
| J005 | Inboard head / socket | Recessed cap | PASS | The 6.5 mm head at X 23 mm begins at Z 38.5 mm. Its full base is inside the curved seat on both exports. The crown stands above the neck at 41.25 mm. |
| J006 | Outboard head / socket | Recessed cap | PASS | The 6.5 mm head at X 37 mm begins at Z 38.5 mm. Its full base is inside the curved seat on both exports. The crown stands above the neck at 41.25 mm. |
| J007 | Basin hull / ground | Approximate the base | PASS | Twelve perimeter points lie on Z zero and the convex hull spans the full rim height. The simple external volume fills the bowl. |
| J008 | Handle hull / basin hull | Compound exterior | PASS | The handle hull begins at X 10 mm within the rim envelope and rises 10.9 mm above the ground. The two pieces overlap at the neck without a gap. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
