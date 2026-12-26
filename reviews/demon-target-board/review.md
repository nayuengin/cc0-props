# Independent Adversarial 3D Review — `demon-target-board`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T16:00:05+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A freestanding round bullseye target with concentric red and ivory rings, a horned oni face at the centre and a timber easel with a screwed lower rail.
- **Summary**: The concentric rings, central horned face, timber ledge and three splayed feet identify a small freestanding target. Both visible levels retain the face print, rounded disk edge, rear block, all five fastener heads and all three ground patches. Static assembly and collision support agree. No visible gap, intrusive intersection, detached hardware or material fault found.

### Structural Review

- **fastening**: Seat the disk on the ledge and fit the 104 x 48 x 12 rear block against its back. The two front legs are tied by the 300 x 42 x 18 rail and held at the rear block with the third leg. At X=-29,0,29 the three rear head axes coincide with 22 of leg stock, 12 of block and 18 of disk in order. The front pair at X=+/-115 aligns through 42 of ledge into 22 of leg. All five seats touch. The slotted heads imply screws with space for concealed shanks. The shanks are not modeled. The kicked rear leg is a single solid with a flat upper land, with no movable hinge implied.
- **load_path**: Disk to lower rail at its tangent and to the broad rear pad. The pad bears on all three uprights. The rail links the two front legs, the upper rear land feeds the long rear foot, and all three flat ends bear on Z=0. Removing the rail exposes the load-bearing contact areas on both front legs. Hiding the circular board and then the side members exposes the full pad and the continuous rear strut. No additional isolated insert.
- **stability**: Eight ground vertices per foot in each visible FBX, GLB and collider, maximum absolute Z below 1e-11 mm. Foot areas 502.016, 502.016 and 404.353 square mm. Support hull 33906.769 square mm. Uniform-volume centroid (0,-39.021,183.471) full and (0,-39.018,183.420) reduced. Inside margins 45.960 and 45.963. The collision footprint coincides with those three pads.
- **material_grain_direction**: Wood grain follows both rails and runs down each sloped leg. The disk backing has horizontal grain. On broad faces, standard deviations of sampled brightness differences for a 3 mm offset along versus across grain are 2.32 vs 7.35 on the disk, 2.15 vs 4.32 and 1.97 vs 5.35 on the front legs, 2.04 vs 5.60 rear, 2.24 vs 3.90 ledge and 2.04 vs 4.96 block. The clean paint and five warm metal heads remain distinguishable in grazing light. No repeated damage, ground dirt transferred to upper faces or fixed highlight.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0 | Target disk, printed face and rolled rim | PASS |
| 1 | Negative-X front leg | PASS |
| 2 | Positive-X front leg | PASS |
| 3 | Rear leg and upper land | PASS |
| 4 | Lower ledge | PASS |
| 5 | Rear mounting block | PASS |
| 6 | Negative-X rear screw head | PASS |
| 7 | Central rear screw head | PASS |
| 8 | Positive-X rear screw head | PASS |
| 9 | Negative-X front screw head | PASS |
| 10 | Positive-X front screw head | PASS |
| C | Seven convex collision volumes | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0 to 4 | Rest the disk on the ledge | PASS | In disk coordinates the bottom and the ledge top coincide at height 43.485. They meet over a 14.00 mm tangent line at X=0 between the two rim bevels at both levels. |
| J02 | 0 to 5 | Hold the disk against the stand | PASS | At the rear face the pad covers X=-52 to +52 over 45.2 mm of flat height. Contact area 4700.80 square mm with opposing surfaces. |
| J03 | 1 to 4 | Carry the ledge | PASS | Projected opposing patch 291.84 square mm. Axis at X=-115 passes through both rail and leg. No gap or exposed double surface. |
| J04 | 1 to 5 | Seat the splayed front leg | PASS | 664.32 square mm contact on the mounting block with screw centre in supported stock. The upper inside corner stops at absolute X=14, clear of the middle leg ending at 11. |
| J05 | 2 to 4 | Carry the ledge | PASS | Projected opposing patch 291.84 square mm. Axis at X=115 passes through both rail and leg. No gap or exposed double surface. |
| J06 | 2 to 5 | Seat the splayed front leg | PASS | 664.32 square mm contact on the mounting block with screw centre in supported stock. The upper inside corner stops at absolute X=14, clear of the middle leg ending at 11. |
| J07 | 3 to 5 | Seat the rear leg | PASS | The 19.2 by 22 flat land gives 422.40 square mm of bearing. The leg turns rearward below the block without a gap at the bend. |
| J08 | 6 to 1 | Seat a slotted brass head | PASS | X=-29 mm. Head projects 2.90 mm. Hidden seat 129.35 square mm full and 124.17 reduced. Normal and albedo retain the shallow slot in each export. |
| J09 | 7 to 3 | Seat a slotted brass head | PASS | X=0 mm. Head projects 2.90 mm. Hidden seat 129.35 square mm full and 124.17 reduced. Normal and albedo retain the shallow slot in each export. |
| J10 | 8 to 2 | Seat a slotted brass head | PASS | X=29 mm. Head projects 2.90 mm. Hidden seat 129.35 square mm full and 124.17 reduced. Normal and albedo retain the shallow slot in each export. |
| J11 | 9 to 4 | Seat a slotted brass head | PASS | X=-115 mm. Head projects 2.90 mm. Hidden seat 129.35 square mm full and 124.17 reduced. Normal and albedo retain the shallow slot in each export. |
| J12 | 10 to 4 | Seat a slotted brass head | PASS | X=115 mm. Head projects 2.90 mm. Hidden seat 129.35 square mm full and 124.17 reduced. Normal and albedo retain the shallow slot in each export. |
| J13 | 1 to floor | Bear on the entire cut end | PASS | 502.016 square mm at Z=0. All eight corners coincide with the matching collision foot in both levels. |
| J14 | 2 to floor | Bear on the entire cut end | PASS | 502.016 square mm at Z=0. All eight corners coincide with the matching collision foot in both levels. |
| J15 | 3 to floor | Bear on the entire cut end | PASS | 404.353 square mm at Z=0. All eight corners coincide with the matching collision foot in both levels. |
| J16 | Collision legs to block and rail | Preserve the tripod openings and joints | PASS | All three upper lands meet the block and both front legs meet the rail. The two rear hulls meet at the bend. |
| J17 | Collision disk to rail and block | Intercept at the visible target | PASS | The central 18 mm section and the local bottom and rear planes agree with the visible disk. Rail and block are tangent to the proxy. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
