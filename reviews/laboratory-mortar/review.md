# Independent Adversarial 3D Review — `laboratory-mortar`

- **Final Verdict**: **PASS** (Round 3)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T01:49:09.965555+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A small cream glazed ceramic pouring bowl or mortar, with a flared lip, an open spout and a raised ring foot.
- **Summary**: The spout opens into a deep, matte bowl and the integral ring supports a substantial grinding floor. The 1,920-triangle GLB and FBX and 1,440-triangle LOD1 retain the 123 by 112 by 69 mm envelope, channel and underside recess. All three contain one closed outward-facing solid with no self-crossings. Both UV sets have zero collapsed triangles and zero positive-area overlaps, including both diagonal choices in the FBX files.

### Structural Review

- **fastening**: The foot, bowl and pouring lip form one ceramic body. A rising shoulder joins the foot to the grinding floor. Both sides of the channel flow directly into the wall.
- **load_path**: The central floor is 9.8 mm thick between z = 3.0 and 12.8 mm. The thick lower curve transmits the bowl weight and central downward force to the continuous ring.
- **stability**: The 5.1 mm wide annular foot bears on 64 floor vertices in both full exports and 48 on LOD1. Assuming uniform ceramic density, the projected centroid lies 30.42 mm inside the contact hull on the full model and 30.30 mm on LOD1. The spout has little effect on the balance.
- **material_grain_direction**: The cream exterior carries a soft glaze reflection. A slightly warmer tone, fine normal variation and higher roughness distinguish the grinding well and contact band. The roughness channel samples near 143 of 255 in the well and 28 on the glazed wall.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Annular foot | PASS |
| P002 | Recessed underside | PASS |
| P003 | Lower shoulder | PASS |
| P004 | Grinding floor | PASS |
| P005 | Bowl wall | PASS |
| P006 | Rolled rim | PASS |
| P007 | Pouring channel and tip | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Foot / floor | Level annular bearing | PASS | At z = 0 mm the ring spans radii 25.6 to 30.7 mm about the bowl centre. No part projects below it. |
| J002 | Foot / underside | Preserve the underside relief | PASS | The inner bevel rises to the underside 3 mm above the bearing plane. |
| J003 | Foot / shoulder | Distribute the load | PASS | The foot flares into the thick lower shell between z = 8.9 and 12.5 mm, with no separate seam. |
| J004 | Shoulder / grinding floor | Carry pressure through the lower body | PASS | The section shows uninterrupted material beneath the curved working surface, including 9.8 mm at the centre. |
| J005 | Grinding floor / wall | Leave the bowl accessible | PASS | The interior rises continuously from z = 12.8 mm into the curved side without a ledge or opening. |
| J006 | Wall / rim | Turn the outer skin into the lining | PASS | At the back, outer and inner profiles reach radii 56 and 48.8 mm near the rounded lip. |
| J007 | Rim / channel, near flank | Retain the pouring path | PASS | The near side flares toward the tip without folding or closing the throat in the oblique and top views. |
| J008 | Rim / channel, far flank | Retain the pouring path | PASS | The opposite return is continuous in the back and top views. The crest dips from 69 to 66.1 mm at the spout. |
| J009 | Channel / tip | Keep a solid pouring edge | PASS | The tip projects 11 mm beyond the circular body. Inner and outer contours meet through a rounded section with no capped channel or thin sheet. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T02:10:24.530038+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A cream glazed ceramic pouring bowl with an open rounded body, a short pinched spout and a raised circular foot.
- **Summary**: The first view identifies a footed pouring vessel. The thick floor, matte inner surface and lowered pouring channel support the mortar reading in section. Both full exports have 1,920 triangles and LOD1 has 1,440. Each has one outward closed shell with no self-crossing. Both UV sets were clear of collapsed triangles and positive-area overlap on all three meshes. All 18 retained hashes match. The revised 64-triangle convex proxy rests at zero and approximates the exterior, spanning the open bowl.

### Structural Review

- **fastening**: The rim turns into a continuous inner wall and the spout is drawn out of that wall. Base, shoulder and foot are one piece. The wireframe and underside reveal no fitted or unsupported pieces.
- **load_path**: The 9.8 mm central floor transfers pressure to the thick shoulder and annular foot. A recessed underside leaves the middle clear of the ground.
- **stability**: The center of volume lies 30.42 mm inside the visual support boundary and 30.30 mm inside it at LOD1. The proxy shares the zero plane with an eight-point footprint. It retains 90.6 percent of the visual support hull area. The largest measured inward difference against a proxy plane is 8.68 mm on the curved belly. The simple convex proxy bridges the cavity.
- **material_grain_direction**: The cream glaze reflects along the lip while the working surface stays soft and diffuse. Median encoded roughness at sampled inner and outer triangle centers is 143 and 28 respectively on both detail levels. Ceramic has no linear grain.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Recess and annular foot | PASS |
| P002 | Shoulder and outer bowl | PASS |
| P003 | Grinding floor and inner bowl | PASS |
| P004 | Rounded rim | PASS |
| P005 | Lowered spout and channel | PASS |
| P006 | Convex proxy | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Annular foot / floor | stand flat | PASS | The lower ring runs from 25.6 to 30.7 mm radius at zero. The central underside is recessed by 3 mm. |
| J002 | Foot / shoulder | carry the bowl | PASS | A rounded return at 8.9 to 12.5 mm joins the outer wall without a crack or separate collar. |
| J003 | Shoulder / grinding floor | resist pressure | PASS | The center rises from 3 mm on the underside to 12.8 mm inside. Both perpendicular sections show solid material. |
| J004 | Inner wall / floor | form a working hollow | PASS | The shallow center curves into the side wall continuously. No interior face crosses the bowl. |
| J005 | Outer wall / rim / inner wall | seal the top edge | PASS | A rounded return gives the rim visible thickness and a normal crown height of 69 mm. |
| J006 | Pouring channel / rim | provide a clear outlet | PASS | The spout crest drops to 66.1 mm and the tip projects 11 mm beyond the regular radius. The channel remains open on both levels. |
| J007 | Collider / foot and exterior | simplified contact | PASS | The 34-vertex hull reaches 69 mm and has 0.35 mm lateral inset on the four extreme sides. Its floor outline is within 2.34 mm of the visual support hull. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T02:40:25.762919+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A heavy white ceramic mortar with a flared pouring lip and a thick ring foot.
- **Summary**: The mortar measures 123 by 112 by 69 mm. Its depressed pouring lip, rounded grinding surface and continuous ring foot remain distinct in the six evidence sheets and all six previews. The full exports have 1,920 triangles and LOD1 has 1,440. The three meshes have consistent outward normals, closed edges and no intersecting faces. Both UV channels have positive triangle area and no overlap on either FBX diagonal or in GLB. The convex proxy follows the external outline including the lowered lip and covers the open cavity.

### Structural Review

- **fastening**: The porcelain is continuous through the annular foot, shoulder, thick wall and spout. Both sides of the lip return into the basin. The pour channel is cut into the rim profile without an added wedge.
- **load_path**: The inner floor reaches 12.8 mm above ground over a 3 mm underside recess, leaving 9.8 mm at the center. The curved wall and floor spread the load into the integral ring.
- **stability**: The 5.1 mm wide bearing land has an outer radius of 30.7 mm. The projected centroid is within 0.14 mm of the foot center despite the spout. The collision base has 90.6 percent intersection over union with the convex footprint of the ring and rests on the same plane.
- **material_grain_direction**: The subtly warm interior has a roughness code of 143 in the working area. The glazed outside and rim read 28. The reflective edge is continuous across the spout. The ceramic finish has no directional grain or metallic patches.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Annular foot | PASS |
| P002 | Underside recess | PASS |
| P003 | Rounded shoulder | PASS |
| P004 | Glazed wall | PASS |
| P005 | Rim | PASS |
| P006 | Pouring lip and channel | PASS |
| P007 | Matte grinding basin | PASS |
| P008 | Exterior collision hull | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Foot / ground | bear | PASS | At zero height the bearing surface spans radii 25.6 to 30.7 mm on both meshes. |
| J002 | Recess / foot | return | PASS | The base recess steps down from 3 mm through the inner bevel to the bearing ring. |
| J003 | Foot / shoulder | carry | PASS | The outer radius eases from 31.4 to 32 mm between heights 8.9 and 10.7 mm. No horizontal split crosses the load path. |
| J004 | Shoulder / lower basin | support | PASS | The shoulder widens directly into the lower wall around a substantial grinding floor. |
| J005 | Outside / rounded rim / inside | close | PASS | The exterior returns at 69 mm into the inner surface, with a wall around 7 mm thick near the ordinary lip. |
| J006 | near rim / spout | guide | PASS | The rounded wall flares into the lip without a separate flap, hole or internal obstruction. |
| J007 | far rim / spout | guide | PASS | The rounded wall flares into the lip without a separate flap, hole or internal obstruction. |
| J008 | Spout tip / channel | pour | PASS | The crest drops from 69 to 66.1 mm. The channel continues to the open bowl at both detail levels. |
| J009 | Grinding wall / floor | contain | PASS | The inner curve descends smoothly from 22.6 mm through 17.9 and 14.65 mm toward the low center at 12.8 mm. |
| J010 | Exterior hull / mortar | approximate | PASS | The closed 64-triangle convex hull retains the foot, spout and 69 mm height. Its extreme horizontal bounds lie 0.35 mm inside each end. The open interior is outside the scope of this exterior hull. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

Aligned the collision footprint with the base. The convex proxy covers the opening, as it is intended for exterior placement.
