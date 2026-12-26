# Independent Adversarial 3D Review — `lacquer-zoni-bowl`

- **Final Verdict**: **PASS** (Round 3)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T02:17:56.604452+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A covered Japanese lacquer soup bowl with a red foot and lid, a raised ring grip and gold wave motifs below two narrow gold bands.
- **Summary**: The two closed shells read as a covered lacquer bowl. Both formats preserve a 122 mm diameter, 114 mm overall height, recessed base and nested lid. Inspection of the section and mesh places all inter-shell contacts on the seating line. The 1,984-triangle body and 1,320-triangle LOD retain positive normal alignment and two UV sets with no collapsed or overlapping faces. Reimport views retain the profile, ring and gold decoration.

### Structural Review

- **fastening**: The handle is an integral hollow ring on the lid. The lip bears on the mouth under gravity, with a smaller inner skirt to center it. The bowl and its foot are continuous.
- **load_path**: The raised grip and dome load a circular edge at 82 mm, then the turned wall and foot. The 7.9 mm central bottom separates the bowl cavity from the foot recess.
- **stability**: The support annulus has radii of 24.20 and 26.23 mm at zero height. The projected volume center is concentric with the foot and lies 25.73 mm inside the support hull. The convex collision mesh has an octagonal base on the same plane.
- **material_grain_direction**: Smooth red lacquer has a continuous surface without visible wood fibers. Both narrow gold rings and the repeating wave crests close around the bowl in cylindrical samples of the two detail levels. The standalone albedo, normal, AO, roughness, metal and smoothness data match the packed maps.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Bowl wall and flared mouth | PASS |
| P002 | Bowl floor and recessed foot | PASS |
| P003 | Lid crown and recessed grip | PASS |
| P004 | Lid edge and inner skirt | PASS |
| P005 | Gold decoration and lacquer | PASS |
| P006 | Simplified bowl and lid | PASS |
| P007 | Convex collision mesh | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Grip / lid crown | Integral handle | PASS | A 2.74 mm upper land rounds into the open grip. Its floor is 7 mm above the inner dome at the center. |
| J002 | Lid / mouth | Seat | PASS | The 58.60 mm radius edge occupies the 57.70 to 60.52 mm mouth land. Contact samples in both meshes are confined to 82 mm height. |
| J003 | Skirt / internal wall | Centering clearance | PASS | The skirt reaches 4.4 mm below the seat and has an outer radius at most 56 mm below it. The shell test finds no wall crossing below the seat. |
| J004 | Wall / floor / foot | Continuous turn | PASS | The lower flare closes into the foot with a recessed underside and no detached disk or self crossing. |
| J005 | Foot / ground | Annular support | PASS | Both the 16-sided base and the 12-sided simplified version sit flat at zero height. |
| J006 | Gold bands / bowl | Surface decoration | PASS | The parallel bands and staggered arcs follow the curved wall across the wrap and remain aligned at the lower detail level. |
| J007 | Collision mesh / bowl and floor | Approximate the closed form | PASS | The closed 60-triangle hull has the same bounds and a 92.4 percent overlap by union area of support polygons. It simplifies the foot and covers the grip recess. Maximum measured visual vertex distance beyond a hull plane is 6.31 mm or less. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T02:47:34.132938+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A red lacquered Japanese soup bowl on a foot ring with a domed lid, raised ring handle and gold wave decoration.
- **Summary**: The red bowl and domed lid form two closed shells. The only contacts occur at the 82 mm bearing line. The inner lip clears the bowl wall. Both export formats and LOD1 preserve the open vessel under the lid, foot recess, ring grip and gold ornament. The 1984 and 1320 triangle meshes show no inverted normals, self crossings, zero-area UV faces or positive UV overlaps on either channel, including both FBX quad splits.

### Structural Review

- **fastening**: The flanged lid rests on the mouth and a short internal skirt locates it. The grip and foot are continuous with their respective shells.
- **load_path**: The lid transfers through its circular seat to the upper edge, then through a curved wall and thick central floor to the foot ring.
- **stability**: The volume centre projects to the middle of the base. The support margin is 25.73 mm at full resolution, 25.34 mm at reduced resolution and 24.23 mm for the external collision hull.
- **material_grain_direction**: Opaque red lacquer follows the rounded volume with restrained gloss. Both gold lines and the repeating waves remain aligned around the lower and upper courses. All six maps agree with the material channels. No exposed wood grain is required on the coated surface.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Recessed foot ring | PASS |
| P002 | Bowl floor | PASS |
| P003 | Curved sidewall and gilded waves | PASS |
| P004 | Mouth with twin gold lines | PASS |
| P005 | Lid seating flange | PASS |
| P006 | Internal locating skirt | PASS |
| P007 | Domed cover | PASS |
| P008 | Hollow ring grip | PASS |
| P009 | External collision hull | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Foot / ground | stand level | PASS | A flat annulus between radii 24.20 and 26.23 mm lies at zero height. It surrounds a recessed underside. |
| J002 | Foot / vessel floor | carry vessel | PASS | The foot meets the shell around radius 26.90 mm. The central floor runs from 9.5 to 17.4 mm and is closed on both sides. |
| J003 | Floor / sidewall | retain cavity | PASS | A continuous inner return leaves a hollow basin, with no fold through the flared lower wall. |
| J004 | Wall / mouth | finish rim | PASS | The mouth is rounded over to a 2.82 mm wide bearing ring from radius 57.70 to 60.52 mm. |
| J005 | Mouth / flange | support lid | PASS | The radius 58.60 mm lid edge seats on the mouth. All 300 full mesh and 240 reduced mesh triangle contact pairs are confined to z = 82 mm with zero vertical overlap. |
| J006 | Internal skirt / vessel | centre lid | PASS | The 4.4 mm deep skirt enters the mouth. Horizontal perimeter sampling at 0.01 mm height intervals found at least 0.70 mm of clearance even with alternate FBX splits. |
| J007 | Skirt / dome | form cover | PASS | A 2.90 mm skirt end curves out to the flange. The dome has a 7 mm central web below the ring recess. |
| J008 | Grip / cover | lift lid | PASS | The grip blends into the crown at height 102.4 mm. The 9 mm deep recessed grip ends in a 2.74 mm rim at 114 mm. |
| J009 | Hull / closed vessel | approximate exterior | PASS | The 60-triangle convex hull matches the 122 by 122 by 114 mm envelope and the base height. It spans the recesses and smooths the shoulders around the grip and foot. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
