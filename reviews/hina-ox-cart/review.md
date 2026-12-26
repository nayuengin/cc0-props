# Independent Adversarial 3D Review — `hina-ox-cart`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T16:05:52+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A miniature Japanese ceremonial ox carriage with paired spoked wheels, a black and gold arched roof, reed blinds, hanging red tassels and two long shafts propped on feet.
- **Summary**: The two shafts, propped ends, paired open wheels, reed screens and swept roof identify a stationary ceremonial carriage miniature. The floor, both axle paths, all spoke roots and both hanging ornaments remain connected in each export. No blocking discrepancy found.

### Structural Review

- **fastening**: Each shaft grows from the chassis with a four-edge root. Axles bridge the clearances to the hubs. Closed spoke and tyre sections, corner posts painted onto the solid cabin, the four seated eaves and the crown make a plausible fixed ornament. The two cord ends are integral to the underside.
- **load_path**: The finial and roof load the four walls and deck. Axle stubs transmit load to the 24 spokes, rims and floor. The two shafts also rest on their own flared feet. These are fixed display components.
- **stability**: Both levels have two 125.070 mm2 wheel flats and two 108.000 mm2 feet at Z0. Projecting the solids of uniform density puts their centres (-49.550,-0.207,97.746) and (-49.553,-0.168,97.810) inside the 15814.23 mm2 support polygon by 9.033 and 9.030. The four collider contacts surround both projections.
- **material_grain_direction**: Horizontal reed bands cross vertical red ties and narrow battens. Tassel fibres descend to flat grouped ends. Lacquer, gold edge bands, rings and flower sprays follow the local outline. Opposite panels are different and the matching pair of cords faces the display side. No conspicuous directional dirt or painted light streak on ten views.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0A | Decorated chassis and floor | PASS |
| 0B | Solid cabin, three rolled screen patterns, floral side and corner borders | PASS |
| 0C | Curved roof, fascia, gold bands and underside | PASS |
| 0D | Finial base, stepped dome and tip | PASS |
| near shaft | Gilded shaft and end cap | PASS |
| near stand | Flared foot and stem | PASS |
| near axle | Axle stub, hub, stepped boss and central cover | PASS |
| near rim | Lacquered open wheel and rim band | PASS |
| near spoke 0 deg | Radial member measured from +X toward +Z | PASS |
| near spoke 30 deg | Radial member measured from +X toward +Z | PASS |
| near spoke 60 deg | Radial member measured from +X toward +Z | PASS |
| near spoke 90 deg | Radial member measured from +X toward +Z | PASS |
| near spoke 120 deg | Radial member measured from +X toward +Z | PASS |
| near spoke 150 deg | Radial member measured from +X toward +Z | PASS |
| near spoke 180 deg | Radial member measured from +X toward +Z | PASS |
| near spoke 210 deg | Radial member measured from +X toward +Z | PASS |
| near spoke 240 deg | Radial member measured from +X toward +Z | PASS |
| near spoke 270 deg | Radial member measured from +X toward +Z | PASS |
| near spoke 300 deg | Radial member measured from +X toward +Z | PASS |
| near spoke 330 deg | Radial member measured from +X toward +Z | PASS |
| far shaft | Gilded shaft and end cap | PASS |
| far stand | Flared foot and stem | PASS |
| far axle | Axle stub, hub, stepped boss and central cover | PASS |
| far rim | Lacquered open wheel and rim band | PASS |
| far spoke 0 deg | Radial member measured from +X toward +Z | PASS |
| far spoke 30 deg | Radial member measured from +X toward +Z | PASS |
| far spoke 60 deg | Radial member measured from +X toward +Z | PASS |
| far spoke 90 deg | Radial member measured from +X toward +Z | PASS |
| far spoke 120 deg | Radial member measured from +X toward +Z | PASS |
| far spoke 150 deg | Radial member measured from +X toward +Z | PASS |
| far spoke 180 deg | Radial member measured from +X toward +Z | PASS |
| far spoke 210 deg | Radial member measured from +X toward +Z | PASS |
| far spoke 240 deg | Radial member measured from +X toward +Z | PASS |
| far spoke 270 deg | Radial member measured from +X toward +Z | PASS |
| far spoke 300 deg | Radial member measured from +X toward +Z | PASS |
| far spoke 330 deg | Radial member measured from +X toward +Z | PASS |
| cord X-106.5 | Red suspension, knot, gold collar and brush | PASS |
| cord X2.5 | Red suspension, knot, gold collar and brush | PASS |
| C | Nine solid collision proxies | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0A to 0B | Seat the cabin | PASS | Deck thickness 21. All four wall edges close a 100 x 92 seat at Z61. Four 71 high corners carry the frame to Z132. |
| J02 | 0B to 0C | Hold eaves clear of the wheels | PASS | The 384 perimeter is shared at Z132. Projection 17 on the ends and 16.5 laterally. Roof thickness 12 to 33. Both 125-wide end edges and the curved side profiles meet the fascia. |
| J03 | 0C to 0D | Secure the cap | PASS | The gold 16 square at Z165 surrounds a 14-wide integral neck, 12 or 6 shared edges. Top closes at Z174 in both. The reduced dome is more angular at magnification. |
| J04 | 0A to near shaft | Take thrust at the deck | PASS | Root 9 x 10 at X2, centred at Y-38. Matching 38 perimeter at closed end X119, all four sides joined. |
| J05 | near shaft to stand | Prop the shaft | PASS | Four shared edges enclose 12 x 9 at Z45, with a narrower 8 x 6 stem at Z38. |
| J06 | near stand to floor | Support forward load | PASS | Continuous 12 x 9 flat at X76 to 88 and Z0 in both meshes, matched to the centre of the collision foot. |
| J07 | 0A to near axle | Secure shaft | PASS | Eight shared edges of perimeter 42.861 surround the 14-wide axle at absolute Y48. It bridges 6 to the wheel face at absolute Y54. |
| J08 | near axle to hub and boss | Retain wheel | PASS | Eight edges at inner hub, 18-wide seat at outer Y magnitude 63.5. Ring steps to the closed end at 67.5. Central through-section at X-51.8 Z50.1 has no internal breaks. |
| J09 | near rim to floor | Support rear load | PASS | Complete flat from X-58.583 to -45.417 at absolute Y54 to 63.5, continuous Z0. Rim clears the cabin by 8 above the deck. |
| J10 | near hub through near spoke 0 deg to rim | Maintain an unbroken radial bridge | PASS | Both LODs give a continuous radius of 50 at absolute Y58.7, from X-52 Z50 to the outer tread. Widths 2.950, 3.311 and 3.772 at radii 15, 26 and 40. Solid 9.5 depth through all three probes. Gaps open on both sides. |
| J11 | near hub through near spoke 30 deg to rim | Maintain an unbroken radial bridge | PASS | Both LODs give a continuous radius of 50 at absolute Y58.7, from X-52 Z50 to the outer tread. Widths 2.950, 3.311 and 3.772 at radii 15, 26 and 40. Solid 9.5 depth through all three probes. Gaps open on both sides. |
| J12 | near hub through near spoke 60 deg to rim | Maintain an unbroken radial bridge | PASS | Both LODs give a continuous radius of 50 at absolute Y58.7, from X-52 Z50 to the outer tread. Widths 2.950, 3.311 and 3.772 at radii 15, 26 and 40. Solid 9.5 depth through all three probes. Gaps open on both sides. |
| J13 | near hub through near spoke 90 deg to rim | Maintain an unbroken radial bridge | PASS | Both LODs give a continuous radius of 50 at absolute Y58.7, from X-52 Z50 to the outer tread. Widths 2.950, 3.311 and 3.772 at radii 15, 26 and 40. Solid 9.5 depth through all three probes. Gaps open on both sides. |
| J14 | near hub through near spoke 120 deg to rim | Maintain an unbroken radial bridge | PASS | Both LODs give a continuous radius of 50 at absolute Y58.7, from X-52 Z50 to the outer tread. Widths 2.950, 3.311 and 3.772 at radii 15, 26 and 40. Solid 9.5 depth through all three probes. Gaps open on both sides. |
| J15 | near hub through near spoke 150 deg to rim | Maintain an unbroken radial bridge | PASS | Both LODs give a continuous radius of 50 at absolute Y58.7, from X-52 Z50 to the outer tread. Widths 2.950, 3.311 and 3.772 at radii 15, 26 and 40. Solid 9.5 depth through all three probes. Gaps open on both sides. |
| J16 | near hub through near spoke 180 deg to rim | Maintain an unbroken radial bridge | PASS | Both LODs give a continuous radius of 50 at absolute Y58.7, from X-52 Z50 to the outer tread. Widths 2.950, 3.311 and 3.772 at radii 15, 26 and 40. Solid 9.5 depth through all three probes. Gaps open on both sides. |
| J17 | near hub through near spoke 210 deg to rim | Maintain an unbroken radial bridge | PASS | Both LODs give a continuous radius of 50 at absolute Y58.7, from X-52 Z50 to the outer tread. Widths 2.950, 3.311 and 3.772 at radii 15, 26 and 40. Solid 9.5 depth through all three probes. Gaps open on both sides. |
| J18 | near hub through near spoke 240 deg to rim | Maintain an unbroken radial bridge | PASS | Both LODs give a continuous radius of 50 at absolute Y58.7, from X-52 Z50 to the outer tread. Widths 2.950, 3.311 and 3.772 at radii 15, 26 and 40. Solid 9.5 depth through all three probes. Gaps open on both sides. |
| J19 | near hub through near spoke 270 deg to rim | Maintain an unbroken radial bridge | PASS | Both LODs give a continuous radius of 50 at absolute Y58.7, from X-52 Z50 to the outer tread. Widths 2.950, 3.311 and 3.772 at radii 15, 26 and 40. Solid 9.5 depth through all three probes. Gaps open on both sides. |
| J20 | near hub through near spoke 300 deg to rim | Maintain an unbroken radial bridge | PASS | Both LODs give a continuous radius of 50 at absolute Y58.7, from X-52 Z50 to the outer tread. Widths 2.950, 3.311 and 3.772 at radii 15, 26 and 40. Solid 9.5 depth through all three probes. Gaps open on both sides. |
| J21 | near hub through near spoke 330 deg to rim | Maintain an unbroken radial bridge | PASS | Both LODs give a continuous radius of 50 at absolute Y58.7, from X-52 Z50 to the outer tread. Widths 2.950, 3.311 and 3.772 at radii 15, 26 and 40. Solid 9.5 depth through all three probes. Gaps open on both sides. |
| J22 | 0A to far shaft | Take thrust at the deck | PASS | Root 9 x 10 at X2, centred at Y+38. Matching 38 perimeter at closed end X119, all four sides joined. |
| J23 | far shaft to stand | Prop the shaft | PASS | Four shared edges enclose 12 x 9 at Z45, with a narrower 8 x 6 stem at Z38. |
| J24 | far stand to floor | Support forward load | PASS | Continuous 12 x 9 flat at X76 to 88 and Z0 in both meshes, matched to the centre of the collision foot. |
| J25 | 0A to far axle | Secure shaft | PASS | Eight shared edges of perimeter 42.861 surround the 14-wide axle at absolute Y48. It bridges 6 to the wheel face at absolute Y54. |
| J26 | far axle to hub and boss | Retain wheel | PASS | Eight edges at inner hub, 18-wide seat at outer Y magnitude 63.5. Ring steps to the closed end at 67.5. Central through-section at X-51.8 Z50.1 has no internal breaks. |
| J27 | far rim to floor | Support rear load | PASS | Complete flat from X-58.583 to -45.417 at absolute Y54 to 63.5, continuous Z0. Rim clears the cabin by 8 above the deck. |
| J28 | far hub through far spoke 0 deg to rim | Maintain an unbroken radial bridge | PASS | Both LODs give a continuous radius of 50 at absolute Y58.7, from X-52 Z50 to the outer tread. Widths 2.950, 3.311 and 3.772 at radii 15, 26 and 40. Solid 9.5 depth through all three probes. Gaps open on both sides. |
| J29 | far hub through far spoke 30 deg to rim | Maintain an unbroken radial bridge | PASS | Both LODs give a continuous radius of 50 at absolute Y58.7, from X-52 Z50 to the outer tread. Widths 2.950, 3.311 and 3.772 at radii 15, 26 and 40. Solid 9.5 depth through all three probes. Gaps open on both sides. |
| J30 | far hub through far spoke 60 deg to rim | Maintain an unbroken radial bridge | PASS | Both LODs give a continuous radius of 50 at absolute Y58.7, from X-52 Z50 to the outer tread. Widths 2.950, 3.311 and 3.772 at radii 15, 26 and 40. Solid 9.5 depth through all three probes. Gaps open on both sides. |
| J31 | far hub through far spoke 90 deg to rim | Maintain an unbroken radial bridge | PASS | Both LODs give a continuous radius of 50 at absolute Y58.7, from X-52 Z50 to the outer tread. Widths 2.950, 3.311 and 3.772 at radii 15, 26 and 40. Solid 9.5 depth through all three probes. Gaps open on both sides. |
| J32 | far hub through far spoke 120 deg to rim | Maintain an unbroken radial bridge | PASS | Both LODs give a continuous radius of 50 at absolute Y58.7, from X-52 Z50 to the outer tread. Widths 2.950, 3.311 and 3.772 at radii 15, 26 and 40. Solid 9.5 depth through all three probes. Gaps open on both sides. |
| J33 | far hub through far spoke 150 deg to rim | Maintain an unbroken radial bridge | PASS | Both LODs give a continuous radius of 50 at absolute Y58.7, from X-52 Z50 to the outer tread. Widths 2.950, 3.311 and 3.772 at radii 15, 26 and 40. Solid 9.5 depth through all three probes. Gaps open on both sides. |
| J34 | far hub through far spoke 180 deg to rim | Maintain an unbroken radial bridge | PASS | Both LODs give a continuous radius of 50 at absolute Y58.7, from X-52 Z50 to the outer tread. Widths 2.950, 3.311 and 3.772 at radii 15, 26 and 40. Solid 9.5 depth through all three probes. Gaps open on both sides. |
| J35 | far hub through far spoke 210 deg to rim | Maintain an unbroken radial bridge | PASS | Both LODs give a continuous radius of 50 at absolute Y58.7, from X-52 Z50 to the outer tread. Widths 2.950, 3.311 and 3.772 at radii 15, 26 and 40. Solid 9.5 depth through all three probes. Gaps open on both sides. |
| J36 | far hub through far spoke 240 deg to rim | Maintain an unbroken radial bridge | PASS | Both LODs give a continuous radius of 50 at absolute Y58.7, from X-52 Z50 to the outer tread. Widths 2.950, 3.311 and 3.772 at radii 15, 26 and 40. Solid 9.5 depth through all three probes. Gaps open on both sides. |
| J37 | far hub through far spoke 270 deg to rim | Maintain an unbroken radial bridge | PASS | Both LODs give a continuous radius of 50 at absolute Y58.7, from X-52 Z50 to the outer tread. Widths 2.950, 3.311 and 3.772 at radii 15, 26 and 40. Solid 9.5 depth through all three probes. Gaps open on both sides. |
| J38 | far hub through far spoke 300 deg to rim | Maintain an unbroken radial bridge | PASS | Both LODs give a continuous radius of 50 at absolute Y58.7, from X-52 Z50 to the outer tread. Widths 2.950, 3.311 and 3.772 at radii 15, 26 and 40. Solid 9.5 depth through all three probes. Gaps open on both sides. |
| J39 | far hub through far spoke 330 deg to rim | Maintain an unbroken radial bridge | PASS | Both LODs give a continuous radius of 50 at absolute Y58.7, from X-52 Z50 to the outer tread. Widths 2.950, 3.311 and 3.772 at radii 15, 26 and 40. Solid 9.5 depth through all three probes. Gaps open on both sides. |
| J40 | 0C to cord X-106.5 | Hang from the near eave | PASS | Integral octagonal or pentagonal root at Y-55.25 Z132. Width 2 or 1.81. Upper cord descends to Z122, swells at the knot and resumes near Z116. |
| J41 | cord X-106.5 to tassel end | Hold the fringe under its collar | PASS | Continuous collar and flared brush terminate in a closed base at Z74. Minimum projected rim clearance 4.349 in both. No tassel intersects a spoke or panel. |
| J42 | 0C to cord X2.5 | Hang from the near eave | PASS | Integral octagonal or pentagonal root at Y-55.25 Z132. Width 2 or 1.81. Upper cord descends to Z122, swells at the knot and resumes near Z116. |
| J43 | cord X2.5 to tassel end | Hold the fringe under its collar | PASS | Continuous collar and flared brush terminate in a closed base at Z74. Minimum projected rim clearance 4.349 full and 5.275 reduced. No tassel intersects a spoke or panel. |
| J44 | Collision support to wheel and shaft footprints | Reproduce the four resting regions | PASS | Two wheel boxes and two feet reach the same plane as both visual levels. No support is missing or lower than the display surface. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
