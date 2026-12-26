# Independent Adversarial 3D Review — `soap-pump-bottle`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T05:23:51.581747+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A countertop liquid soap or lotion dispenser. A silver push pump and a bent spout sit above a pear-shaped ivory bottle with a dark teal band at the foot.
- **Summary**: The ivory dispenser reads at once. The raised pump, flared socket and drilled lip survive reduction. The closed GLB and FBX surfaces have 1,984 triangles and the reduced FBX has 1,376. Both UV channels have zero collapsed faces and zero positive-area overlaps under either FBX triangulation. Face orientation, six texture maps, material assignments and reimport dimensions agree. The single convex collider blocks a large open space under the pump arm.

### Structural Review

- **fastening**: One continuous closed surface runs from the foot through the shoulder, stepped closure and exposed piston to the push head. The nozzle root broadens into the side of the head and the metal turns back inside the outlet. The exposed assembly has no detached body, intersecting shells or unsupported butt joint.
- **load_path**: A force centred on the top bears down the 18.2 mm stem into the broad collar and tapered bottle, then through the annular foot. A small lateral load on the spout has a continuous flared junction with the actuator.
- **stability**: With the spout included, the overall bounds centre lies above the origin. The body axis is 6.48 mm to the right. The uniform-density centroid projects 28.87 mm inside the support hull in the full mesh and 28.79 mm inside at the lower level. Both feet reach zero elevation and the collision base is also level.
- **material_grain_direction**: The narrow teal stripe follows the flare of the ceramic and remains below the widest part. The pale glaze and brushed silver have clearly separate responses. Centroid samples put the glaze at zero metallic and the metal around 249 of 255. All six 1024-square maps match the embedded channels and the smoothness conversion. There is no exposed wood grain.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Recessed bottom | PASS |
| P002 | Annular foot and chamfer | PASS |
| P003 | Teal glaze stripe | PASS |
| P004 | Fluted ceramic body | PASS |
| P005 | Tapered shoulder and seat | PASS |
| P006 | Metal retaining collar | PASS |
| P007 | Exposed piston | PASS |
| P008 | Push head and top bevel | PASS |
| P009 | Flared nozzle socket | PASS |
| P010 | Outlet arm and bend | PASS |
| P011 | Lip and recessed bore | PASS |
| P012 | Convex collision mesh 01 | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Bottom / foot | Provide relief behind the bearing annulus | PASS | The central base is recessed 2 mm. The 25.5 to 29 mm radial foot is flat across the ring. |
| J002 | Foot / placement surface | Support the bottle without a gap | PASS | At zero elevation the true annular contact is 597.55 square mm in the GLB and FBX and 595.42 square mm in the reduced FBX. |
| J003 | Foot / lower flare | Carry the weight of the bulb | PASS | An outer bevel transitions into the flare through the 1 mm and 8 mm profiles. The stripe follows the surface without any second coincident shell. |
| J004 | Bulb / shoulder | Narrow into the closure | PASS | The uninterrupted shell reaches an 86 mm maximum diameter at 37 mm height then narrows to the seat at 106 mm. The shallow fluting remains visible in section. |
| J005 | Shoulder / metal collar | Seat the closure | PASS | The 18.5 mm shoulder radius steps inward to 16.9 mm on the seat before the metal bevel reaches radius 18 mm. The fine dark joint has no open gap. |
| J006 | Collar / piston | Guide the raised shaft | PASS | An annular ledge at 122.1 mm around the centred shaft leaves 6.9 mm of exposed height below the head. The shaft is circumferentially continuous. |
| J007 | Piston / push head | Carry the actuator | PASS | The 9.1 mm radius shaft meets the stepped underside of the 11.6 mm radius push head at 129 mm. The top edge is bevelled below the flat 156 mm cap. |
| J008 | Head / nozzle socket | Resist the arm moment | PASS | A flared section roughly 6.6 mm high enters a continuous side patch on the actuator. No coincident socket cap, detached rim or reversed faces. |
| J009 | Socket / arm / elbow | Direct the outlet away from the wall | PASS | The slim 5.5 mm tube leaves the root, then follows the downturn with intact outer faces. Its lower lip is clear of the shoulder. |
| J010 | Elbow / lip / bore | Give the outlet a visible opening | PASS | The tilted mouth has an outer radius of 2.47 mm and inner radius of 1.69 mm at the lip. It steps to a 1.44 mm radius recess with a dark end roughly 5.84 mm inside. The visible bore survives reduction. The enclosed bottle and actuator are solid internally. |
| J011 | Collider / base and body | Represent the grounded volume | PASS | The 90-triangle proxy is closed and convex. It has a 2358.36 square mm base at zero height within the outer outline and reaches the top of the head. |
| J012 | Collider / free space below nozzle | Allow approach under the arm | FAIL | The central vertical at x = -31 mm is visibly empty from 68.40 to 146.45 mm high. The collider covers that entire interval and blocks the sphere in S2-01. |

### Findings

- **S2-01 [S2]** — `Collider 01 beneath the projecting pump arm, between the outlet and bottle shoulder`
  - *Observed*: A single convex surface spans the bulb and the far spout. At 119 mm height on the centre plane the visible collar starts at x = -11.52 mm, while the collider begins at x = -45.90 mm. A 24 mm diameter sphere centred at x = -31 mm, y = 0 and height 120 mm lies entirely inside that collider. Its centre is 12.50 mm from the closest hull plane and 19.48 mm from the nearest visible triangle in each of the three exports.
  - *Impact*: The 24 mm probe has 7.48 mm of free space to the real surfaces yet collides throughout. A hand or neighbouring object encounters an invisible barrier well below the thin outlet.
  - *Fix*: Separate the bottle and upright pump from the projecting nozzle in the simplified collision mesh. Use a narrow additional convex piece along the spout. Keep the base at zero and verify that the probe clears the underside while the actuator and arm still register contact.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T05:46:04.214934+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A cream, pear-shaped liquid soap or lotion dispenser. A teal band runs around the foot. A metal collar, narrower plunger and round push head carry a short downturned side spout.
- **Summary**: The silhouette, recessed outlet, metal pump and glazed foot identify a soap dispenser from both sides. I checked the opposite socket angles, the underside, collar and bore in additional views of the exported geometry. The dark line under the collar follows a bevel and contact shading. The static exterior is continuous from the recessed foot to the outlet. I found no open seams, unintended intersections, reversed faces or unsupported pieces. GLB and FBX each have 1,984 triangles. The 1,376-triangle LOD preserves the footprint, 98.95 by 86 by 156 mm envelope and recessed outlet. Both UV sets in each file have zero collapsed or overlapping triangles. The reimport comparison retained the materials and proportions.

### Structural Review

- **fastening**: The small opening is built into the bent tube. An expanding socket joins that tube into the push head, with a continuous ring into the centered plunger and a wider beveled ferrule seated in the shoulder. There are no hidden floating end caps. These are fixed exterior surfaces. The bore ends within the bend and the opaque vessel has a solid interior.
- **load_path**: The overhung spout returns into the broad head through an enlarged root. The central stem takes the head into the collar, supported all around by the tapered shoulder. The body widens and turns into an annular foot around a raised center.
- **stability**: On both meshes the level foot spans radii 25.5 to 29 mm at z=0. The contact areas are 597.55 and 595.42 square mm. The uniform-volume center projects more than 28.7 mm inside the support hull in either case. The proxy stands on the same plane and encloses this projected center. Its upper sections simplify the taper, plunger and bend.
- **material_grain_direction**: The restrained vertical relief follows the vessel. The teal stripe wraps the lower slope with no loose trim geometry. Samples on the glaze and pump separate nonmetallic ceramic from reflective metal at metallic values of 0 and 249 out of 255. Highlights turn at the flared socket and rolled edge. No directional wood grain is implied. All six 1024-square source maps agree with the corresponding embedded or reconstructed channels, including inverted roughness for smoothness.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Recessed underside | PASS |
| P002 | Contact ring | PASS |
| P003 | Glazed lower body and teal band | PASS |
| P004 | Fluted belly | PASS |
| P005 | Shoulder and neck seat | PASS |
| P006 | Beveled pump collar | PASS |
| P007 | Exposed plunger | PASS |
| P008 | Push head and lid bevel | PASS |
| P009 | Flared tube socket | PASS |
| P010 | Straight spout | PASS |
| P011 | Downturned elbow | PASS |
| P012 | Outlet rim and blind bore | PASS |
| P013 | Lower collision hull | PASS |
| P014 | Pump collision hull | PASS |
| P015 | Spout collision hull | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Foot / plane | Support the vessel | PASS | The full annulus lies on z=0, with the center recessed by 2 mm and no geometry below the ring. |
| J002 | Underside / ring | Return around the recessed base | PASS | The inner edge turns from radius 25.5 at the plane to radius 23.5 at the raised center in both exports. |
| J003 | Ring / lower slope | Spread load into the foot | PASS | From radius 29 the outside rises to 30.6 at 1 mm and 34 at 8 mm. The teal stripe crosses the sloped surface without a second skin. |
| J004 | Lower body / belly / shoulder | Maintain a continuous supporting wall | PASS | The maximum radius reaches 43 mm at height 37 and the shoulder narrows to 20.2 at 104 mm. Side and oblique checks show continuous fluting. |
| J005 | Shoulder / collar | Seat the metal closure | PASS | At z=106 the shoulder leaves a 1.6 mm radial ledge around the lower bevel. The main cross section still spans 898.64 square mm at 106.1. No daylight separates the two finishes. |
| J006 | Collar / plunger | Carry the pump stem | PASS | The ferrule top returns into a 9.1 mm radius stem at height 122.1. The exposed length is 6.9 mm. |
| J007 | Plunger / head | Support the button centrally | PASS | At z=129 the underside projects by 2.5 mm radially and meets the stem all around. The upper edge bevels into a flat top at z=156. |
| J008 | Push head / socket | Anchor the projecting arm | PASS | At x=-6 the flaring root has sections of 30.55 and 33.55 square mm. Both are continuous with the head, including the lower corners seen from behind. |
| J009 | Socket / tube | Ease from flared root into narrow shaft | PASS | Both meshes transition through a 3.07 mm radius to 2.75 mm. The straight octagonal section measures 21.39 square mm. |
| J010 | Shaft / elbow | Turn the outlet down | PASS | The small facets change direction in successive rings before the lip. Neither mesh has a triangle crossing through the bend. |
| J011 | Elbow / lip / bore | Give the outlet a real recess and material thickness | PASS | The front radii are 2.47 and 1.69 mm. The inner radius drops to 1.44 mm with a recessed end 5.84 mm along the outlet axis. The minimum measured inner-to-outer clearance is 0.554 mm at the bend in both meshes. |
| J012 | Lower hull / plane | Approximate the body support | PASS | The convex base has 2378.71 square mm on z=0. It overlaps 341.72 and 348.99 square mm of the actual contact rings and fills the shallow center recess. |
| J013 | Lower hull / pump hull | Carry collision through the shoulder | PASS | The two hulls share 916.41 square mm at z=106. The upper hull covers the narrower exposed stem as a single volume. |
| J014 | Pump hull / spout hull | Cover the overhang | PASS | The third convex hull enters the pump proxy with 19.52 square mm of shared section at x=-4. It reaches the outlet within 0.13 mm in x. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

ノズル下の空間を塞いでいた単一の凸包を胴、首、ポンプの3個に分割。直径24mmの球との隙間を確認。
