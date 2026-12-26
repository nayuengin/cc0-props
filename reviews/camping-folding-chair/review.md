# Independent Adversarial 3D Review — `camping-folding-chair`

- **Final Verdict**: **PASS** (Round 3)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T15:06:05+09:00`
- **Severity**: `S0=0`, `S1=1`, `S2=0`, `S3=0`
- **Blind Identification**: A folding outdoor camp chair with an olive fabric sling, wood armrests and a silver cross-braced tubular frame with rubber feet.
- **Summary**: The deployed chair reads clearly at thumbnail scale and remains coherent from below and behind. The four feet are grounded in both display meshes and the collision export. The seat collider supports a small flat prop about 30 mm above the fabric even at its nearest point.

### Structural Review

- **fastening**: Two brass heads on each leather reinforcement at Y -197 and -155, Z 264. Each bent front support enters a pad beneath the sling at X +/-186, Y -192, Z 243. The two 18 mm hip pins bridge 4 mm to sleeves at Y 117, Z 357. Upper bends reach the back at X +/-224, Y 202, Z 562. Separate side sleeves at absolute X 236 and 242 are bridged by a 6 mm axle. Sections at Y 0.1, Z 240.1 run continuously through each pivot from absolute X 212 to 269.69.
- **load_path**: The four front diagonals converge on a hub from X -23 to 23 at Z 121 to 173. Lower ends meet the front leg saddles at absolute X 212, Z 62. Each 26 mm wood arm bears on front and rear leg sockets at Z 397. The inclined rear posts are collared at the underside and top of the arms and run down to the rear legs at absolute X 254, Y 101, Z 158. The sling measures 13 mm vertically near the center. The joints describe the deployed static pose.
- **stability**: All four soles on Z 0. Individual sole areas 945.10 / 878.00 square mm at the two detail levels. Front centers (+/-224,-240), rear (+/-254,240). Uniform-volume centroid (0.004,31.365,345.969) / (0.010,31.041,347.681) projects over 228 mm inside the footprint. Each matching collision pad has 1120 square mm of floor contact.
- **material_grain_direction**: Grain runs fore and aft along both arms. The olive weave and sewn edges continue along the sling. The brown end reinforcements and brass faces are localized. Rubber is dark and matte, distinct from the silver tubes. The largest seam color step occurs where rubber meets metal at Z 30. No stray material patches in the close views, unlit samples, rotated-light or reduced views.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P0 | Sling seat and back front, 736 / 460 triangles | PASS |
| P1 | Sling reverse, 732 / 456 triangles | PASS |
| P2 | Front hem, 32 / 20 triangles | PASS |
| P3 | Top hem, 32 / 20 triangles | PASS |
| P4 | Left front trim, 4 / 4 triangles | PASS |
| P5 | Left lower edge, 18 / 18 triangles | PASS |
| P6 | Left middle edge, 6 / 6 triangles | PASS |
| P7 | Left upper edge, 10 / 10 triangles | PASS |
| P8 | Right front trim, 4 / 4 triangles | PASS |
| P9 | Right lower edge, 18 / 18 triangles | PASS |
| P10 | Right middle edge, 6 / 6 triangles | PASS |
| P11 | Right upper edge, 10 / 10 triangles | PASS |
| P12 | Cross brace hub rim, 84 / 52 triangles | PASS |
| P13 | Hub base, 12 / 8 triangles | PASS |
| P14 | Hub crown, 12 / 8 triangles | PASS |
| P15 | Hub front, 22 / 14 triangles | PASS |
| P16 | Hub washer, 96 / 48 triangles | PASS |
| P17 | Hub cap, 16 / 8 triangles | PASS |
| P18 | +X Front sole, 12 / 8 triangles | PASS |
| P19 | +X Front rubber pad, 96 / 64 triangles | PASS |
| P20 | +X Front stub, 24 / 16 triangles | PASS |
| P21 | +X Front lower saddle, 70 / 46 triangles | PASS |
| P22 | +X Front ascending lower rail, 24 / 16 triangles | PASS |
| P23 | +X Front pivot sleeve, 70 / 46 triangles | PASS |
| P24 | +X Front ascending upper rail, 24 / 16 triangles | PASS |
| P25 | +X Hip sleeve, 70 / 46 triangles | PASS |
| P26 | +X Rear armrest foot, 72 / 48 triangles | PASS |
| P27 | +X Rear sole, 12 / 8 triangles | PASS |
| P28 | +X Rear rubber pad, 96 / 64 triangles | PASS |
| P29 | +X Rear diagonal heel, 24 / 16 triangles | PASS |
| P30 | +X Rear post saddle, 70 / 46 triangles | PASS |
| P31 | +X Rear lower rail, 24 / 16 triangles | PASS |
| P32 | +X Rear pivot sleeve, 68 / 44 triangles | PASS |
| P33 | +X Rear upper rail, 24 / 16 triangles | PASS |
| P34 | +X Forearm sleeve, 72 / 48 triangles | PASS |
| P35 | +X Front armrest foot, 72 / 48 triangles | PASS |
| P36 | +X Inboard bearing face, 20 / 12 triangles | PASS |
| P37 | +X Outboard bearing face, 20 / 12 triangles | PASS |
| P38 | +X Side axle, 96 / 48 triangles | PASS |
| P39 | +X Outer cover, 20 / 12 triangles | PASS |
| P40 | +X Pivot rim, 96 / 48 triangles | PASS |
| P41 | +X Pivot head, 16 / 8 triangles | PASS |
| P42 | +X Forward leather cheek, 20 / 12 triangles | PASS |
| P43 | +X Front rivet rim, 96 / 48 triangles | PASS |
| P44 | +X Front rivet face, 16 / 8 triangles | PASS |
| P45 | +X Aft leather cheek, 20 / 12 triangles | PASS |
| P46 | +X Rear rivet rim, 96 / 48 triangles | PASS |
| P47 | +X Rear rivet face, 16 / 8 triangles | PASS |
| P48 | +X Hip attachment on sling, 20 / 12 triangles | PASS |
| P49 | +X Hip pin, 32 / 16 triangles | PASS |
| P50 | +X Hip attachment on rail, 20 / 12 triangles | PASS |
| P51 | +X Lower hub socket, 20 / 12 triangles | PASS |
| P52 | +X Lower diagonal, 32 / 16 triangles | PASS |
| P53 | +X Lower leg socket, 20 / 12 triangles | PASS |
| P54 | +X Upper hub socket, 20 / 12 triangles | PASS |
| P55 | +X Upper diagonal, 32 / 16 triangles | PASS |
| P56 | +X Bent front support, 128 / 64 triangles | PASS |
| P57 | +X Seat underside socket, 20 / 12 triangles | PASS |
| P58 | +X Rear post socket, 20 / 12 triangles | PASS |
| P59 | +X Post heel, 32 / 16 triangles | PASS |
| P60 | +X Post shaft, 32 / 16 triangles | PASS |
| P61 | +X Armrest lower collar, 32 / 16 triangles | PASS |
| P62 | +X Armrest upper collar, 32 / 16 triangles | PASS |
| P63 | +X High post, 32 / 16 triangles | PASS |
| P64 | +X Bent backrest support, 128 / 64 triangles | PASS |
| P65 | +X Backrest socket, 20 / 12 triangles | PASS |
| P66 | +X Armrest front underside, 21 / 15 triangles | PASS |
| P67 | +X Armrest rear inner underside, 18 / 13 triangles | PASS |
| P68 | +X Armrest rear outer underside, 22 / 13 triangles | PASS |
| P69 | +X Armrest edge, 120 / 88 triangles | PASS |
| P70 | +X Armrest top, 31 / 19 triangles | PASS |
| P71 | -X Front sole, 12 / 8 triangles | PASS |
| P72 | -X Front rubber pad, 96 / 64 triangles | PASS |
| P73 | -X Front stub, 24 / 16 triangles | PASS |
| P74 | -X Front lower saddle, 70 / 46 triangles | PASS |
| P75 | -X Front ascending lower rail, 24 / 16 triangles | PASS |
| P76 | -X Front pivot sleeve, 70 / 46 triangles | PASS |
| P77 | -X Front ascending upper rail, 24 / 16 triangles | PASS |
| P78 | -X Hip sleeve, 70 / 46 triangles | PASS |
| P79 | -X Rear armrest foot, 72 / 48 triangles | PASS |
| P80 | -X Rear sole, 12 / 8 triangles | PASS |
| P81 | -X Rear rubber pad, 96 / 64 triangles | PASS |
| P82 | -X Rear diagonal heel, 24 / 16 triangles | PASS |
| P83 | -X Rear post saddle, 70 / 46 triangles | PASS |
| P84 | -X Rear lower rail, 24 / 16 triangles | PASS |
| P85 | -X Rear pivot sleeve, 68 / 44 triangles | PASS |
| P86 | -X Rear upper rail, 24 / 16 triangles | PASS |
| P87 | -X Forearm sleeve, 72 / 48 triangles | PASS |
| P88 | -X Front armrest foot, 72 / 48 triangles | PASS |
| P89 | -X Inboard bearing face, 20 / 12 triangles | PASS |
| P90 | -X Outboard bearing face, 20 / 12 triangles | PASS |
| P91 | -X Side axle, 96 / 48 triangles | PASS |
| P92 | -X Outer cover, 20 / 12 triangles | PASS |
| P93 | -X Pivot rim, 96 / 48 triangles | PASS |
| P94 | -X Pivot head, 16 / 8 triangles | PASS |
| P95 | -X Forward leather cheek, 20 / 12 triangles | PASS |
| P96 | -X Front rivet rim, 96 / 48 triangles | PASS |
| P97 | -X Front rivet face, 16 / 8 triangles | PASS |
| P98 | -X Aft leather cheek, 20 / 12 triangles | PASS |
| P99 | -X Rear rivet rim, 96 / 48 triangles | PASS |
| P100 | -X Rear rivet face, 16 / 8 triangles | PASS |
| P101 | -X Hip attachment on sling, 20 / 12 triangles | PASS |
| P102 | -X Hip pin, 32 / 16 triangles | PASS |
| P103 | -X Hip attachment on rail, 20 / 12 triangles | PASS |
| P104 | -X Lower hub socket, 20 / 12 triangles | PASS |
| P105 | -X Lower diagonal, 32 / 16 triangles | PASS |
| P106 | -X Lower leg socket, 20 / 12 triangles | PASS |
| P107 | -X Upper hub socket, 20 / 12 triangles | PASS |
| P108 | -X Upper diagonal, 32 / 16 triangles | PASS |
| P109 | -X Bent front support, 128 / 64 triangles | PASS |
| P110 | -X Seat underside socket, 20 / 12 triangles | PASS |
| P111 | -X Rear post socket, 20 / 12 triangles | PASS |
| P112 | -X Post heel, 32 / 16 triangles | PASS |
| P113 | -X Post shaft, 32 / 16 triangles | PASS |
| P114 | -X Armrest lower collar, 32 / 16 triangles | PASS |
| P115 | -X Armrest upper collar, 32 / 16 triangles | PASS |
| P116 | -X High post, 32 / 16 triangles | PASS |
| P117 | -X Bent backrest support, 128 / 64 triangles | PASS |
| P118 | -X Backrest socket, 20 / 12 triangles | PASS |
| P119 | -X Armrest front underside, 21 / 15 triangles | PASS |
| P120 | -X Armrest rear inner underside, 18 / 13 triangles | PASS |
| P121 | -X Armrest rear outer underside, 22 / 13 triangles | PASS |
| P122 | -X Armrest edge, 120 / 88 triangles | PASS |
| P123 | -X Armrest top, 31 / 19 triangles | PASS |
| C0 | Seat slab collision volume, Z 219.00 to 266.00 mm | FAIL F01 |
| C1 | Seat to back ramp collision volume, Z 230.00 to 305.00 mm | FAIL F01 |
| C2 | Back collision volume, Z 305.00 to 660.00 mm | PASS |
| C3 | -X Arm collision volume, Z 397.00 to 423.00 mm | PASS |
| C4 | -X Front pad collision volume, Z 0.00 to 28.00 mm | PASS |
| C5 | -X Front leg collision volume, Z 28.00 to 397.00 mm | PASS |
| C6 | -X Rear pad collision volume, Z 0.00 to 28.00 mm | PASS |
| C7 | -X Rear leg collision volume, Z 28.00 to 397.00 mm | PASS |
| C8 | -X Back post collision volume, Z 158.00 to 551.00 mm | PASS |
| C9 | -X Cross brace collision volume, Z 62.00 to 235.00 mm | PASS |
| C10 | +X Arm collision volume, Z 397.00 to 423.00 mm | PASS |
| C11 | +X Front pad collision volume, Z 0.00 to 28.00 mm | PASS |
| C12 | +X Front leg collision volume, Z 28.00 to 397.00 mm | PASS |
| C13 | +X Rear pad collision volume, Z 0.00 to 28.00 mm | PASS |
| C14 | +X Rear leg collision volume, Z 28.00 to 397.00 mm | PASS |
| C15 | +X Back post collision volume, Z 158.00 to 551.00 mm | PASS |
| C16 | +X Cross brace collision volume, Z 62.00 to 235.00 mm | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | P0 to P2 | Sling seat and back front to Front hem | PASS | Shared edges 16 / 10, length 422.13 / 421.52 mm. Height 247.90 to 273.00 mm. |
| J02 | P0 to P3 | Sling seat and back front to Top hem | PASS | Shared edges 16 / 10, length 449.65 / 449.60 mm. Height 648.00 to 660.00 mm. |
| J03 | P0 to P4 | Sling seat and back front to Left front trim | PASS | Shared edges 2 / 2, length 20.97 / 20.97 mm. Height 273.00 to 283.00 mm. |
| J04 | P0 to P5 | Sling seat and back front to Left lower edge | PASS | Shared edges 9 / 9, length 279.45 / 279.45 mm. Height 262.77 to 338.12 mm. |
| J05 | P0 to P6 | Sling seat and back front to Left middle edge | PASS | Shared edges 3 / 3, length 154.67 / 154.67 mm. Height 384.79 to 525.75 mm. |
| J06 | P0 to P7 | Sling seat and back front to Left upper edge | PASS | Shared edges 5 / 5, length 77.44 / 77.44 mm. Height 590.75 to 660.00 mm. |
| J07 | P0 to P8 | Sling seat and back front to Right front trim | PASS | Shared edges 2 / 2, length 20.97 / 20.97 mm. Height 273.00 to 283.00 mm. |
| J08 | P0 to P9 | Sling seat and back front to Right lower edge | PASS | Shared edges 9 / 9, length 279.45 / 279.45 mm. Height 262.77 to 338.12 mm. |
| J09 | P0 to P10 | Sling seat and back front to Right middle edge | PASS | Shared edges 3 / 3, length 154.67 / 154.67 mm. Height 384.79 to 525.75 mm. |
| J10 | P0 to P11 | Sling seat and back front to Right upper edge | PASS | Shared edges 5 / 5, length 77.44 / 77.44 mm. Height 590.75 to 660.00 mm. |
| J11 | P0 to P42 | Sling seat and back front to +X Forward leather cheek | PASS | Shared edges 1 / 1, length 42.00 / 42.00 mm. Height 283.00 to 283.00 mm. |
| J12 | P0 to P45 | Sling seat and back front to +X Aft leather cheek | PASS | Shared edges 1 / 1, length 31.14 / 31.14 mm. Height 280.00 to 283.00 mm. |
| J13 | P0 to P48 | Sling seat and back front to +X Hip attachment on sling | PASS | Shared edges 1 / 1, length 51.12 / 51.12 mm. Height 338.12 to 384.79 mm. |
| J14 | P0 to P65 | Sling seat and back front to +X Backrest socket | PASS | Shared edges 1 / 1, length 70.01 / 70.01 mm. Height 525.75 to 590.75 mm. |
| J15 | P0 to P95 | Sling seat and back front to -X Forward leather cheek | PASS | Shared edges 1 / 1, length 42.00 / 42.00 mm. Height 283.00 to 283.00 mm. |
| J16 | P0 to P98 | Sling seat and back front to -X Aft leather cheek | PASS | Shared edges 1 / 1, length 31.14 / 31.14 mm. Height 280.00 to 283.00 mm. |
| J17 | P0 to P101 | Sling seat and back front to -X Hip attachment on sling | PASS | Shared edges 1 / 1, length 51.12 / 51.12 mm. Height 338.12 to 384.79 mm. |
| J18 | P0 to P118 | Sling seat and back front to -X Backrest socket | PASS | Shared edges 1 / 1, length 70.01 / 70.01 mm. Height 525.75 to 590.75 mm. |
| J19 | P1 to P2 | Sling reverse to Front hem | PASS | Shared edges 16 / 10, length 418.48 / 418.00 mm. Height 236.10 to 253.11 mm. |
| J20 | P1 to P3 | Sling reverse to Top hem | PASS | Shared edges 16 / 10, length 449.65 / 449.60 mm. Height 642.00 to 654.00 mm. |
| J21 | P1 to P4 | Sling reverse to Left front trim | PASS | Shared edges 2 / 2, length 20.97 / 20.97 mm. Height 243.00 to 253.00 mm. |
| J22 | P1 to P5 | Sling reverse to Left lower edge | PASS | Shared edges 9 / 9, length 298.52 / 298.52 mm. Height 245.23 to 327.88 mm. |
| J23 | P1 to P6 | Sling reverse to Left middle edge | PASS | Shared edges 3 / 3, length 154.93 / 154.93 mm. Height 375.21 to 518.25 mm. |
| J24 | P1 to P7 | Sling reverse to Left upper edge | PASS | Shared edges 5 / 5, length 78.39 / 78.39 mm. Height 583.25 to 654.00 mm. |
| J25 | P1 to P8 | Sling reverse to Right front trim | PASS | Shared edges 2 / 2, length 20.97 / 20.97 mm. Height 243.00 to 253.00 mm. |
| J26 | P1 to P9 | Sling reverse to Right lower edge | PASS | Shared edges 9 / 9, length 298.52 / 298.52 mm. Height 245.23 to 327.88 mm. |
| J27 | P1 to P10 | Sling reverse to Right middle edge | PASS | Shared edges 3 / 3, length 154.93 / 154.93 mm. Height 375.21 to 518.25 mm. |
| J28 | P1 to P11 | Sling reverse to Right upper edge | PASS | Shared edges 5 / 5, length 78.39 / 78.39 mm. Height 583.25 to 654.00 mm. |
| J29 | P1 to P42 | Sling reverse to +X Forward leather cheek | PASS | Shared edges 1 / 1, length 42.00 / 42.00 mm. Height 243.00 to 243.00 mm. |
| J30 | P1 to P45 | Sling reverse to +X Aft leather cheek | PASS | Shared edges 1 / 1, length 31.14 / 31.14 mm. Height 243.00 to 246.00 mm. |
| J31 | P1 to P48 | Sling reverse to +X Hip attachment on sling | PASS | Shared edges 1 / 1, length 51.84 / 51.84 mm. Height 327.88 to 375.21 mm. |
| J32 | P1 to P57 | Sling reverse to +X Seat underside socket | PASS | Shared edges 4 / 4, length 148.00 / 148.00 mm. Height 243.00 to 243.00 mm. |
| J33 | P1 to P65 | Sling reverse to +X Backrest socket | PASS | Shared edges 1 / 1, length 70.01 / 70.01 mm. Height 518.25 to 583.25 mm. |
| J34 | P1 to P95 | Sling reverse to -X Forward leather cheek | PASS | Shared edges 1 / 1, length 42.00 / 42.00 mm. Height 243.00 to 243.00 mm. |
| J35 | P1 to P98 | Sling reverse to -X Aft leather cheek | PASS | Shared edges 1 / 1, length 31.14 / 31.14 mm. Height 243.00 to 246.00 mm. |
| J36 | P1 to P101 | Sling reverse to -X Hip attachment on sling | PASS | Shared edges 1 / 1, length 51.84 / 51.84 mm. Height 327.88 to 375.21 mm. |
| J37 | P1 to P110 | Sling reverse to -X Seat underside socket | PASS | Shared edges 4 / 4, length 148.00 / 148.00 mm. Height 243.00 to 243.00 mm. |
| J38 | P1 to P118 | Sling reverse to -X Backrest socket | PASS | Shared edges 1 / 1, length 70.01 / 70.01 mm. Height 518.25 to 583.25 mm. |
| J39 | P2 to P4 | Front hem to Left front trim | PASS | Shared edges 1 / 1, length 20.00 / 20.00 mm. Height 253.00 to 273.00 mm. |
| J40 | P2 to P8 | Front hem to Right front trim | PASS | Shared edges 1 / 1, length 20.00 / 20.00 mm. Height 253.00 to 273.00 mm. |
| J41 | P3 to P7 | Top hem to Left upper edge | PASS | Shared edges 1 / 1, length 10.99 / 10.99 mm. Height 654.00 to 660.00 mm. |
| J42 | P3 to P11 | Top hem to Right upper edge | PASS | Shared edges 1 / 1, length 10.99 / 10.99 mm. Height 654.00 to 660.00 mm. |
| J43 | P4 to P95 | Left front trim to -X Forward leather cheek | PASS | Shared edges 1 / 1, length 40.00 / 40.00 mm. Height 243.00 to 283.00 mm. |
| J44 | P5 to P98 | Left lower edge to -X Aft leather cheek | PASS | Shared edges 1 / 1, length 34.00 / 34.00 mm. Height 246.00 to 280.00 mm. |
| J45 | P5 to P101 | Left lower edge to -X Hip attachment on sling | PASS | Shared edges 1 / 1, length 24.00 / 24.00 mm. Height 327.88 to 338.12 mm. |
| J46 | P6 to P101 | Left middle edge to -X Hip attachment on sling | PASS | Shared edges 1 / 1, length 24.00 / 24.00 mm. Height 375.21 to 384.79 mm. |
| J47 | P6 to P118 | Left middle edge to -X Backrest socket | PASS | Shared edges 1 / 1, length 19.20 / 19.20 mm. Height 518.25 to 525.75 mm. |
| J48 | P7 to P118 | Left upper edge to -X Backrest socket | PASS | Shared edges 1 / 1, length 19.20 / 19.20 mm. Height 583.25 to 590.75 mm. |
| J49 | P8 to P42 | Right front trim to +X Forward leather cheek | PASS | Shared edges 1 / 1, length 40.00 / 40.00 mm. Height 243.00 to 283.00 mm. |
| J50 | P9 to P45 | Right lower edge to +X Aft leather cheek | PASS | Shared edges 1 / 1, length 34.00 / 34.00 mm. Height 246.00 to 280.00 mm. |
| J51 | P9 to P48 | Right lower edge to +X Hip attachment on sling | PASS | Shared edges 1 / 1, length 24.00 / 24.00 mm. Height 327.88 to 338.12 mm. |
| J52 | P10 to P48 | Right middle edge to +X Hip attachment on sling | PASS | Shared edges 1 / 1, length 24.00 / 24.00 mm. Height 375.21 to 384.79 mm. |
| J53 | P10 to P65 | Right middle edge to +X Backrest socket | PASS | Shared edges 1 / 1, length 19.20 / 19.20 mm. Height 518.25 to 525.75 mm. |
| J54 | P11 to P65 | Right upper edge to +X Backrest socket | PASS | Shared edges 1 / 1, length 19.20 / 19.20 mm. Height 583.25 to 590.75 mm. |
| J55 | P12 to P13 | Cross brace hub rim to Hub base | PASS | Shared edges 12 / 8, length 104.49 / 102.63 mm. Height 121.00 to 121.00 mm. |
| J56 | P12 to P14 | Cross brace hub rim to Hub crown | PASS | Shared edges 12 / 8, length 104.49 / 102.63 mm. Height 173.00 to 173.00 mm. |
| J57 | P12 to P15 | Cross brace hub rim to Hub front | PASS | Shared edges 6 / 6, length 164.00 / 164.00 mm. Height 125.00 to 169.00 mm. |
| J58 | P12 to P51 | Cross brace hub rim to +X Lower hub socket | PASS | Shared edges 3 / 3, length 60.00 / 60.00 mm. Height 125.00 to 147.00 mm. |
| J59 | P12 to P54 | Cross brace hub rim to +X Upper hub socket | PASS | Shared edges 3 / 3, length 60.00 / 60.00 mm. Height 147.00 to 169.00 mm. |
| J60 | P12 to P104 | Cross brace hub rim to -X Lower hub socket | PASS | Shared edges 3 / 3, length 60.00 / 60.00 mm. Height 125.00 to 147.00 mm. |
| J61 | P12 to P107 | Cross brace hub rim to -X Upper hub socket | PASS | Shared edges 3 / 3, length 60.00 / 60.00 mm. Height 147.00 to 169.00 mm. |
| J62 | P15 to P16 | Hub front to Hub washer | PASS | Shared edges 16 / 8, length 74.91 / 73.48 mm. Height 135.00 to 159.00 mm. |
| J63 | P16 to P17 | Hub washer to Hub cap | PASS | Shared edges 16 / 8, length 31.21 / 30.61 mm. Height 142.00 to 152.00 mm. |
| J64 | P18 to P19 | +X Front sole to +X Front rubber pad | PASS | Shared edges 12 / 8, length 115.11 / 110.91 mm. Height 0.00 to 0.00 mm. |
| J65 | P19 to P20 | +X Front rubber pad to +X Front stub | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 30.00 to 30.00 mm. |
| J66 | P20 to P21 | +X Front stub to +X Front lower saddle | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 40.00 to 40.00 mm. |
| J67 | P21 to P22 | +X Front lower saddle to +X Front ascending lower rail | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 84.00 to 84.00 mm. |
| J68 | P21 to P53 | +X Front lower saddle to +X Lower leg socket | PASS | Shared edges 4 / 4, length 157.82 / 157.82 mm. Height 44.00 to 80.00 mm. |
| J69 | P22 to P23 | +X Front ascending lower rail to +X Front pivot sleeve | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 217.00 to 217.00 mm. |
| J70 | P23 to P24 | +X Front pivot sleeve to +X Front ascending upper rail | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 263.00 to 263.00 mm. |
| J71 | P23 to P36 | +X Front pivot sleeve to +X Inboard bearing face | PASS | Shared edges 4 / 4, length 167.48 / 167.48 mm. Height 221.00 to 259.00 mm. |
| J72 | P24 to P25 | +X Front ascending upper rail to +X Hip sleeve | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 334.00 to 334.00 mm. |
| J73 | P25 to P26 | +X Hip sleeve to +X Rear armrest foot | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 380.00 to 380.00 mm. |
| J74 | P25 to P50 | +X Hip sleeve to +X Hip attachment on rail | PASS | Shared edges 4 / 4, length 167.48 / 167.48 mm. Height 338.00 to 376.00 mm. |
| J75 | P26 to P67 | +X Rear armrest foot to +X Armrest rear inner underside | PASS | Shared edges 12 / 8, length 82.86 / 79.60 mm. Height 397.00 to 397.00 mm. |
| J76 | P27 to P28 | +X Rear sole to +X Rear rubber pad | PASS | Shared edges 12 / 8, length 115.11 / 110.91 mm. Height 0.00 to 0.00 mm. |
| J77 | P28 to P29 | +X Rear rubber pad to +X Rear diagonal heel | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 30.00 to 30.00 mm. |
| J78 | P29 to P30 | +X Rear diagonal heel to +X Rear post saddle | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 136.00 to 136.00 mm. |
| J79 | P30 to P31 | +X Rear post saddle to +X Rear lower rail | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 180.00 to 180.00 mm. |
| J80 | P30 to P58 | +X Rear post saddle to +X Rear post socket | PASS | Shared edges 4 / 4, length 129.82 / 129.82 mm. Height 140.00 to 176.00 mm. |
| J81 | P31 to P32 | +X Rear lower rail to +X Rear pivot sleeve | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 217.00 to 217.00 mm. |
| J82 | P32 to P33 | +X Rear pivot sleeve to +X Rear upper rail | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 263.00 to 263.00 mm. |
| J83 | P32 to P37 | +X Rear pivot sleeve to +X Outboard bearing face | PASS | Shared edges 4 / 4, length 167.48 / 167.48 mm. Height 221.00 to 259.00 mm. |
| J84 | P32 to P39 | +X Rear pivot sleeve to +X Outer cover | PASS | Shared edges 4 / 4, length 167.48 / 167.48 mm. Height 221.00 to 259.00 mm. |
| J85 | P33 to P34 | +X Rear upper rail to +X Forearm sleeve | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 334.00 to 334.00 mm. |
| J86 | P34 to P35 | +X Forearm sleeve to +X Front armrest foot | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 380.00 to 380.00 mm. |
| J87 | P35 to P66 | +X Front armrest foot to +X Armrest front underside | PASS | Shared edges 12 / 8, length 82.86 / 79.60 mm. Height 397.00 to 397.00 mm. |
| J88 | P36 to P38 | +X Inboard bearing face to +X Side axle | PASS | Shared edges 16 / 8, length 56.19 / 55.11 mm. Height 231.00 to 249.00 mm. |
| J89 | P37 to P38 | +X Outboard bearing face to +X Side axle | PASS | Shared edges 16 / 8, length 56.19 / 55.11 mm. Height 231.00 to 249.00 mm. |
| J90 | P39 to P40 | +X Outer cover to +X Pivot rim | PASS | Shared edges 16 / 8, length 56.19 / 55.11 mm. Height 231.00 to 249.00 mm. |
| J91 | P40 to P41 | +X Pivot rim to +X Pivot head | PASS | Shared edges 16 / 8, length 25.28 / 24.80 mm. Height 235.95 to 244.05 mm. |
| J92 | P42 to P43 | +X Forward leather cheek to +X Front rivet rim | PASS | Shared edges 16 / 8, length 35.58 / 34.90 mm. Height 258.30 to 269.70 mm. |
| J93 | P42 to P45 | +X Forward leather cheek to +X Aft leather cheek | PASS | Shared edges 1 / 1, length 40.00 / 40.00 mm. Height 243.00 to 283.00 mm. |
| J94 | P43 to P44 | +X Front rivet rim to +X Front rivet face | PASS | Shared edges 16 / 8, length 16.01 / 15.71 mm. Height 261.44 to 266.56 mm. |
| J95 | P45 to P46 | +X Aft leather cheek to +X Rear rivet rim | PASS | Shared edges 16 / 8, length 35.58 / 34.90 mm. Height 258.30 to 269.70 mm. |
| J96 | P46 to P47 | +X Rear rivet rim to +X Rear rivet face | PASS | Shared edges 16 / 8, length 16.01 / 15.71 mm. Height 261.44 to 266.56 mm. |
| J97 | P48 to P49 | +X Hip attachment on sling to +X Hip pin | PASS | Shared edges 16 / 8, length 56.19 / 55.11 mm. Height 348.00 to 366.00 mm. |
| J98 | P49 to P50 | +X Hip pin to +X Hip attachment on rail | PASS | Shared edges 16 / 8, length 56.19 / 55.11 mm. Height 348.00 to 366.00 mm. |
| J99 | P51 to P52 | +X Lower hub socket to +X Lower diagonal | PASS | Shared edges 16 / 8, length 45.38 / 44.51 mm. Height 128.00 to 144.00 mm. |
| J100 | P51 to P54 | +X Lower hub socket to +X Upper hub socket | PASS | Shared edges 1 / 1, length 16.00 / 16.00 mm. Height 147.00 to 147.00 mm. |
| J101 | P52 to P53 | +X Lower diagonal to +X Lower leg socket | PASS | Shared edges 16 / 8, length 45.38 / 44.51 mm. Height 54.00 to 70.00 mm. |
| J102 | P54 to P55 | +X Upper hub socket to +X Upper diagonal | PASS | Shared edges 16 / 8, length 45.38 / 44.51 mm. Height 150.00 to 166.00 mm. |
| J103 | P55 to P56 | +X Upper diagonal to +X Bent front support | PASS | Shared edges 16 / 8, length 44.95 / 44.09 mm. Height 204.26 to 217.74 mm. |
| J104 | P56 to P57 | +X Bent front support to +X Seat underside socket | PASS | Shared edges 16 / 8, length 44.95 / 44.09 mm. Height 243.00 to 243.00 mm. |
| J105 | P58 to P59 | +X Rear post socket to +X Post heel | PASS | Shared edges 16 / 8, length 43.44 / 42.61 mm. Height 152.70 to 163.30 mm. |
| J106 | P59 to P60 | +X Post heel to +X Post shaft | PASS | Shared edges 16 / 8, length 46.82 / 45.92 mm. Height 172.00 to 172.00 mm. |
| J107 | P60 to P61 | +X Post shaft to +X Armrest lower collar | PASS | Shared edges 16 / 8, length 46.82 / 45.92 mm. Height 387.00 to 387.00 mm. |
| J108 | P61 to P68 | +X Armrest lower collar to +X Armrest rear outer underside | PASS | Shared edges 16 / 8, length 46.82 / 45.92 mm. Height 397.00 to 397.00 mm. |
| J109 | P62 to P63 | +X Armrest upper collar to +X High post | PASS | Shared edges 16 / 8, length 46.82 / 45.92 mm. Height 435.00 to 435.00 mm. |
| J110 | P62 to P70 | +X Armrest upper collar to +X Armrest top | PASS | Shared edges 16 / 8, length 46.82 / 45.92 mm. Height 423.00 to 423.00 mm. |
| J111 | P63 to P64 | +X High post to +X Bent backrest support | PASS | Shared edges 16 / 8, length 46.82 / 45.92 mm. Height 532.00 to 532.00 mm. |
| J112 | P64 to P65 | +X Bent backrest support to +X Backrest socket | PASS | Shared edges 16 / 8, length 46.82 / 45.92 mm. Height 554.50 to 569.50 mm. |
| J113 | P66 to P67 | +X Armrest front underside to +X Armrest rear inner underside | PASS | Shared edges 1 / 1, length 26.00 / 26.00 mm. Height 397.00 to 397.00 mm. |
| J114 | P66 to P68 | +X Armrest front underside to +X Armrest rear outer underside | PASS | Shared edges 1 / 1, length 38.00 / 38.00 mm. Height 397.00 to 397.00 mm. |
| J115 | P66 to P69 | +X Armrest front underside to +X Armrest edge | PASS | Shared edges 7 / 5, length 430.04 / 426.08 mm. Height 397.00 to 397.00 mm. |
| J116 | P67 to P68 | +X Armrest rear inner underside to +X Armrest rear outer underside | PASS | Shared edges 1 / 1, length 191.00 / 191.00 mm. Height 397.00 to 397.00 mm. |
| J117 | P67 to P69 | +X Armrest rear inner underside to +X Armrest edge | PASS | Shared edges 4 / 3, length 209.02 / 207.04 mm. Height 397.00 to 397.00 mm. |
| J118 | P68 to P69 | +X Armrest rear outer underside to +X Armrest edge | PASS | Shared edges 4 / 3, length 221.02 / 219.04 mm. Height 397.00 to 397.00 mm. |
| J119 | P69 to P70 | +X Armrest edge to +X Armrest top | PASS | Shared edges 15 / 11, length 829.97 / 822.51 mm. Height 423.00 to 423.00 mm. |
| J120 | P71 to P72 | -X Front sole to -X Front rubber pad | PASS | Shared edges 12 / 8, length 115.11 / 110.91 mm. Height 0.00 to 0.00 mm. |
| J121 | P72 to P73 | -X Front rubber pad to -X Front stub | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 30.00 to 30.00 mm. |
| J122 | P73 to P74 | -X Front stub to -X Front lower saddle | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 40.00 to 40.00 mm. |
| J123 | P74 to P75 | -X Front lower saddle to -X Front ascending lower rail | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 84.00 to 84.00 mm. |
| J124 | P74 to P106 | -X Front lower saddle to -X Lower leg socket | PASS | Shared edges 4 / 4, length 157.82 / 157.82 mm. Height 44.00 to 80.00 mm. |
| J125 | P75 to P76 | -X Front ascending lower rail to -X Front pivot sleeve | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 217.00 to 217.00 mm. |
| J126 | P76 to P77 | -X Front pivot sleeve to -X Front ascending upper rail | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 263.00 to 263.00 mm. |
| J127 | P76 to P89 | -X Front pivot sleeve to -X Inboard bearing face | PASS | Shared edges 4 / 4, length 167.48 / 167.48 mm. Height 221.00 to 259.00 mm. |
| J128 | P77 to P78 | -X Front ascending upper rail to -X Hip sleeve | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 334.00 to 334.00 mm. |
| J129 | P78 to P79 | -X Hip sleeve to -X Rear armrest foot | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 380.00 to 380.00 mm. |
| J130 | P78 to P103 | -X Hip sleeve to -X Hip attachment on rail | PASS | Shared edges 4 / 4, length 167.48 / 167.48 mm. Height 338.00 to 376.00 mm. |
| J131 | P79 to P120 | -X Rear armrest foot to -X Armrest rear inner underside | PASS | Shared edges 12 / 8, length 82.86 / 79.60 mm. Height 397.00 to 397.00 mm. |
| J132 | P80 to P81 | -X Rear sole to -X Rear rubber pad | PASS | Shared edges 12 / 8, length 115.11 / 110.91 mm. Height 0.00 to 0.00 mm. |
| J133 | P81 to P82 | -X Rear rubber pad to -X Rear diagonal heel | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 30.00 to 30.00 mm. |
| J134 | P82 to P83 | -X Rear diagonal heel to -X Rear post saddle | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 136.00 to 136.00 mm. |
| J135 | P83 to P84 | -X Rear post saddle to -X Rear lower rail | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 180.00 to 180.00 mm. |
| J136 | P83 to P111 | -X Rear post saddle to -X Rear post socket | PASS | Shared edges 4 / 4, length 129.82 / 129.82 mm. Height 140.00 to 176.00 mm. |
| J137 | P84 to P85 | -X Rear lower rail to -X Rear pivot sleeve | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 217.00 to 217.00 mm. |
| J138 | P85 to P86 | -X Rear pivot sleeve to -X Rear upper rail | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 263.00 to 263.00 mm. |
| J139 | P85 to P90 | -X Rear pivot sleeve to -X Outboard bearing face | PASS | Shared edges 4 / 4, length 167.48 / 167.48 mm. Height 221.00 to 259.00 mm. |
| J140 | P85 to P92 | -X Rear pivot sleeve to -X Outer cover | PASS | Shared edges 4 / 4, length 167.48 / 167.48 mm. Height 221.00 to 259.00 mm. |
| J141 | P86 to P87 | -X Rear upper rail to -X Forearm sleeve | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 334.00 to 334.00 mm. |
| J142 | P87 to P88 | -X Forearm sleeve to -X Front armrest foot | PASS | Shared edges 12 / 8, length 79.11 / 74.91 mm. Height 380.00 to 380.00 mm. |
| J143 | P88 to P119 | -X Front armrest foot to -X Armrest front underside | PASS | Shared edges 12 / 8, length 82.86 / 79.60 mm. Height 397.00 to 397.00 mm. |
| J144 | P89 to P91 | -X Inboard bearing face to -X Side axle | PASS | Shared edges 16 / 8, length 56.19 / 55.11 mm. Height 231.00 to 249.00 mm. |
| J145 | P90 to P91 | -X Outboard bearing face to -X Side axle | PASS | Shared edges 16 / 8, length 56.19 / 55.11 mm. Height 231.00 to 249.00 mm. |
| J146 | P92 to P93 | -X Outer cover to -X Pivot rim | PASS | Shared edges 16 / 8, length 56.19 / 55.11 mm. Height 231.00 to 249.00 mm. |
| J147 | P93 to P94 | -X Pivot rim to -X Pivot head | PASS | Shared edges 16 / 8, length 25.28 / 24.80 mm. Height 235.95 to 244.05 mm. |
| J148 | P95 to P96 | -X Forward leather cheek to -X Front rivet rim | PASS | Shared edges 16 / 8, length 35.58 / 34.90 mm. Height 258.30 to 269.70 mm. |
| J149 | P95 to P98 | -X Forward leather cheek to -X Aft leather cheek | PASS | Shared edges 1 / 1, length 40.00 / 40.00 mm. Height 243.00 to 283.00 mm. |
| J150 | P96 to P97 | -X Front rivet rim to -X Front rivet face | PASS | Shared edges 16 / 8, length 16.01 / 15.71 mm. Height 261.44 to 266.56 mm. |
| J151 | P98 to P99 | -X Aft leather cheek to -X Rear rivet rim | PASS | Shared edges 16 / 8, length 35.58 / 34.90 mm. Height 258.30 to 269.70 mm. |
| J152 | P99 to P100 | -X Rear rivet rim to -X Rear rivet face | PASS | Shared edges 16 / 8, length 16.01 / 15.71 mm. Height 261.44 to 266.56 mm. |
| J153 | P101 to P102 | -X Hip attachment on sling to -X Hip pin | PASS | Shared edges 16 / 8, length 56.19 / 55.11 mm. Height 348.00 to 366.00 mm. |
| J154 | P102 to P103 | -X Hip pin to -X Hip attachment on rail | PASS | Shared edges 16 / 8, length 56.19 / 55.11 mm. Height 348.00 to 366.00 mm. |
| J155 | P104 to P105 | -X Lower hub socket to -X Lower diagonal | PASS | Shared edges 16 / 8, length 45.38 / 44.51 mm. Height 128.00 to 144.00 mm. |
| J156 | P104 to P107 | -X Lower hub socket to -X Upper hub socket | PASS | Shared edges 1 / 1, length 16.00 / 16.00 mm. Height 147.00 to 147.00 mm. |
| J157 | P105 to P106 | -X Lower diagonal to -X Lower leg socket | PASS | Shared edges 16 / 8, length 45.38 / 44.51 mm. Height 54.00 to 70.00 mm. |
| J158 | P107 to P108 | -X Upper hub socket to -X Upper diagonal | PASS | Shared edges 16 / 8, length 45.38 / 44.51 mm. Height 150.00 to 166.00 mm. |
| J159 | P108 to P109 | -X Upper diagonal to -X Bent front support | PASS | Shared edges 16 / 8, length 44.95 / 44.09 mm. Height 204.26 to 217.74 mm. |
| J160 | P109 to P110 | -X Bent front support to -X Seat underside socket | PASS | Shared edges 16 / 8, length 44.95 / 44.09 mm. Height 243.00 to 243.00 mm. |
| J161 | P111 to P112 | -X Rear post socket to -X Post heel | PASS | Shared edges 16 / 8, length 43.44 / 42.61 mm. Height 152.70 to 163.30 mm. |
| J162 | P112 to P113 | -X Post heel to -X Post shaft | PASS | Shared edges 16 / 8, length 46.82 / 45.92 mm. Height 172.00 to 172.00 mm. |
| J163 | P113 to P114 | -X Post shaft to -X Armrest lower collar | PASS | Shared edges 16 / 8, length 46.82 / 45.92 mm. Height 387.00 to 387.00 mm. |
| J164 | P114 to P121 | -X Armrest lower collar to -X Armrest rear outer underside | PASS | Shared edges 16 / 8, length 46.82 / 45.92 mm. Height 397.00 to 397.00 mm. |
| J165 | P115 to P116 | -X Armrest upper collar to -X High post | PASS | Shared edges 16 / 8, length 46.82 / 45.92 mm. Height 435.00 to 435.00 mm. |
| J166 | P115 to P123 | -X Armrest upper collar to -X Armrest top | PASS | Shared edges 16 / 8, length 46.82 / 45.92 mm. Height 423.00 to 423.00 mm. |
| J167 | P116 to P117 | -X High post to -X Bent backrest support | PASS | Shared edges 16 / 8, length 46.82 / 45.92 mm. Height 532.00 to 532.00 mm. |
| J168 | P117 to P118 | -X Bent backrest support to -X Backrest socket | PASS | Shared edges 16 / 8, length 46.82 / 45.92 mm. Height 554.50 to 569.50 mm. |
| J169 | P119 to P120 | -X Armrest front underside to -X Armrest rear inner underside | PASS | Shared edges 1 / 1, length 26.00 / 26.00 mm. Height 397.00 to 397.00 mm. |
| J170 | P119 to P121 | -X Armrest front underside to -X Armrest rear outer underside | PASS | Shared edges 1 / 1, length 38.00 / 38.00 mm. Height 397.00 to 397.00 mm. |
| J171 | P119 to P122 | -X Armrest front underside to -X Armrest edge | PASS | Shared edges 7 / 5, length 430.04 / 426.08 mm. Height 397.00 to 397.00 mm. |
| J172 | P120 to P121 | -X Armrest rear inner underside to -X Armrest rear outer underside | PASS | Shared edges 1 / 1, length 191.00 / 191.00 mm. Height 397.00 to 397.00 mm. |
| J173 | P120 to P122 | -X Armrest rear inner underside to -X Armrest edge | PASS | Shared edges 4 / 3, length 209.02 / 207.04 mm. Height 397.00 to 397.00 mm. |
| J174 | P121 to P122 | -X Armrest rear outer underside to -X Armrest edge | PASS | Shared edges 4 / 3, length 221.02 / 219.04 mm. Height 397.00 to 397.00 mm. |
| J175 | P122 to P123 | -X Armrest edge to -X Armrest top | PASS | Shared edges 15 / 11, length 829.97 / 822.51 mm. Height 423.00 to 423.00 mm. |
| J176 | C0 to P0 | Resting surface of seat | FAIL F01 | An 80 mm square base centered at (0,-42) has at least 30.89 / 29.69 mm of daylight beneath it. |
| J177 | C1 to P0 | Seat transition | FAIL F01 | A vertical probe at (0.27,55) meets the proxy about 54 mm above the visible seat. |
| J178 | C4 to P71 | Ground contact | PASS | Both sole and proxy contact Z 0. The collision footprint is 28 x 40 mm. |
| J179 | C6 to P80 | Ground contact | PASS | Both sole and proxy contact Z 0. The collision footprint is 28 x 40 mm. |
| J180 | C11 to P18 | Ground contact | PASS | Both sole and proxy contact Z 0. The collision footprint is 28 x 40 mm. |
| J181 | C13 to P27 | Ground contact | PASS | Both sole and proxy contact Z 0. The collision footprint is 28 x 40 mm. |

### Findings

- **F01 [S1]** — `Collision FBX, central seat C0 and rear transition C1 above P0`
  - *Observed*: C0 spans X -206 to 206 and Y -226 to 40 at a constant top height of 266. Over X -40 to 40 and Y -82 to -2, the highest visible point is 235.115 in the full exports and 236.313 in the reduced FBX. The rear collision ramp also starts above the visible crease.
  - *Impact*: An 80 mm square flat prop resting on the collider floats 30.89 / 29.69 mm clear of the seat across its entire base. A 120 mm square centered at (0,-50) still clears the fabric by 25.36 / 25.04 mm. This is visible from the front without simulating motion.
  - *Fix*: Replace the flat seat slab with convex strips following the low center and raised edges. Fit the rear ramp to the seat crease. Preserve all four ground pads and recheck the 80 and 120 mm bases on both detail levels.

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T06:44:29.304922+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A folding camp chair with an olive stitched sling, wooden armrests, crossed silver legs, pivoting braces, brown corner reinforcements and black feet.
- **Summary**: Both sides of the chair have real connections at the front reinforcement, lower back, upper sling and scissor pivot. All four feet and their collision shapes reach the floor. The 560 by 520 by 660 mm envelope survives reimport. The 6530-triangle FBX and GLB agree in vertex positions. Both and the 3946-triangle reduced FBX have a closed, outward-facing surface without nonadjacent intersections, collapsed UV faces or positive-area overlap in either UV set.

### Structural Review

- **fastening**: Each front reinforcement wraps around the sling edge above a bent brace and carries two raised studs. In the lower back a pin 18 mm across spans the clearance from the sling to each inner frame sleeve. An upper stay hooks into each thick side hem. The offset side rails meet at 20 mm pivot shafts and the front diagonals terminate at a common bolted hub.
- **load_path**: The slung seat transfers weight at the front through the corner braces and center hub to the two inner legs. The side pins and upper stays connect the back to the side frames. The wooden rests bear on two rail ends per side. The front and rear tubes splay to four broad rubber soles.
- **stability**: Each sole has a level area of 945.1 square mm at full detail and 878.0 at reduced detail. All are contained in the four 1120 square mm collision contacts at zero height. Both uniform-solid centroids project more than 228 mm inside the support hull. The 44 closed convex collision pieces use 1400 triangles in total and follow the open frame and the seat depression.
- **material_grain_direction**: Wood fibers run lengthwise along both armrests. The stitched hems follow the sling edges and the leather reinforcement wraps over the front lip. Fine canvas weave, smooth metal, bright studs and dark rubber remain separable in the close views. The 2048-pixel texture set agrees with the embedded color, normal and packed surface channels.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Sling seat and front hem | PASS |
| P002 | Seat bend and stitched back panel | PASS |
| P003 | Front cross-brace hub | PASS |
| P004 | Hub washer and bolt | PASS |
| P005 | Segmented seat and back collision surface | PASS |
| P006 | Left corner reinforcement | PASS |
| P007 | Left front stud | PASS |
| P008 | Left rear stud | PASS |
| P009 | Left curved upper front brace | PASS |
| P010 | Left lower front diagonal | PASS |
| P011 | Left inner rail and sleeves | PASS |
| P012 | Left outer rail and sleeves | PASS |
| P013 | Left scissor pin and head | PASS |
| P014 | Left lower back attachment pin | PASS |
| P015 | Left curved back stay | PASS |
| P016 | Left wooden armrest | PASS |
| P017 | Left front rubber foot | PASS |
| P018 | Left rear rubber foot | PASS |
| P019 | Left rail and armrest collision shapes | PASS |
| P020 | Left front and rear collision soles | PASS |
| P021 | Right corner reinforcement | PASS |
| P022 | Right front stud | PASS |
| P023 | Right rear stud | PASS |
| P024 | Right curved upper front brace | PASS |
| P025 | Right lower front diagonal | PASS |
| P026 | Right inner rail and sleeves | PASS |
| P027 | Right outer rail and sleeves | PASS |
| P028 | Right scissor pin and head | PASS |
| P029 | Right lower back attachment pin | PASS |
| P030 | Right curved back stay | PASS |
| P031 | Right wooden armrest | PASS |
| P032 | Right front rubber foot | PASS |
| P033 | Right rear rubber foot | PASS |
| P034 | Right rail and armrest collision shapes | PASS |
| P035 | Right front and rear collision soles | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Left corner reinforcement / sling | Spread tension across the seat edge | PASS | The brown patch continues around the curved edge to the underside. Both lower and upper faces meet the side panel. |
| J002 | Left front stud / corner reinforcement | Hold the folded corner | PASS | At 197 mm forward of center the stud rises 3.7 mm past the 208 mm side plane and joins the patch without an exposed gap. |
| J003 | Left rear stud / corner reinforcement | Hold the folded corner | PASS | At 155 mm forward of center the stud rises 3.7 mm past the 208 mm side plane and joins the patch without an exposed gap. |
| J004 | Left reinforcement / bent upper brace | Support the front corner | PASS | The brace rises directly into the thick underside. Its horizontal section at 242 mm height covers 158.7 square mm at full detail and 146.6 at reduced detail. |
| J005 | Left upper brace / center hub | Transfer the front seat load | PASS | The upper branch enters the side of the hub above the lower branch. Both branches are distinct at 135 mm from center. |
| J006 | Left center hub / lower diagonal | Carry the hub to the leg | PASS | The lower branch runs continuously down and out from the hub. At 135 mm from center its section exceeds 147 square mm in both meshes. |
| J007 | Left lower diagonal / front sleeve | Anchor the cross brace | PASS | The rod meets the sleeve near 62 mm height. The section through the rod at 209 mm from center spans 13 by 16 mm. |
| J008 | Left inner and outer rails / side pivot | Connect the offset rails | PASS | The shaft spans the gap between the two sleeves at 240 mm height. At 239 mm from center its cross section measures 306.2 square mm at full detail and 282.8 at reduced detail. |
| J009 | Left lower back / inner rail sleeve | Anchor the sling below the arm | PASS | The 4 mm side clearance is bridged at 357 mm height by a pin with a measured section of 248.0 or 229.1 square mm in the two meshes. |
| J010 | Left outside rail / stay base | Brace the upper back | PASS | The stay rises from the sleeve around 147 mm above the floor and reaches the rear end of the armrest. |
| J011 | Left stay / rear of armrest | Locate the upright through the wood | PASS | The stay aligns across the 26 mm thick armrest. Its section just above and below the wood is 172.2 square mm at full detail and 159.1 at reduced detail. |
| J012 | Left curved stay / upper hem | Support the top of the sling | PASS | A bent tube turns inward into the widened side of the back near 562 mm height. Both meshes preserve a solid connection. |
| J013 | Left outer rail / front armrest underside | Support the wooden rest | PASS | The rail end meets the underside at 397 mm with a section of 502.8 square mm at full detail and 462.2 at reduced detail. |
| J014 | Left inner rail / rear armrest underside | Support the wooden rest | PASS | The rail end meets the underside at 397 mm with a section of 502.8 square mm at full detail and 462.2 at reduced detail. |
| J015 | Left inner rail / front foot | Seat the sloping rail in the rubber | PASS | The rubber surrounds the bottom of the tube and broadens to a flat sole. At 27.95 mm its section exceeds 758 square mm in each mesh. |
| J016 | Left front sole / floor and collision sole | Maintain a level footing | PASS | The 26 by 40 mm contact envelope sits entirely on the corresponding 28 by 40 mm collision footprint at zero height. |
| J017 | Left outer rail / rear foot | Seat the sloping rail in the rubber | PASS | The rubber surrounds the bottom of the tube and broadens to a flat sole. At 27.95 mm its section exceeds 758 square mm in each mesh. |
| J018 | Left rear sole / floor and collision sole | Maintain a level footing | PASS | The 26 by 40 mm contact envelope sits entirely on the corresponding 28 by 40 mm collision footprint at zero height. |
| J019 | Right corner reinforcement / sling | Spread tension across the seat edge | PASS | The brown patch continues around the curved edge to the underside. Both lower and upper faces meet the side panel. |
| J020 | Right front stud / corner reinforcement | Hold the folded corner | PASS | At 197 mm forward of center the stud rises 3.7 mm past the 208 mm side plane and joins the patch without an exposed gap. |
| J021 | Right rear stud / corner reinforcement | Hold the folded corner | PASS | At 155 mm forward of center the stud rises 3.7 mm past the 208 mm side plane and joins the patch without an exposed gap. |
| J022 | Right reinforcement / bent upper brace | Support the front corner | PASS | The brace rises directly into the thick underside. Its horizontal section at 242 mm height covers 158.7 square mm at full detail and 146.6 at reduced detail. |
| J023 | Right upper brace / center hub | Transfer the front seat load | PASS | The upper branch enters the side of the hub above the lower branch. Both branches are distinct at 135 mm from center. |
| J024 | Right center hub / lower diagonal | Carry the hub to the leg | PASS | The lower branch runs continuously down and out from the hub. At 135 mm from center its section exceeds 147 square mm in both meshes. |
| J025 | Right lower diagonal / front sleeve | Anchor the cross brace | PASS | The rod meets the sleeve near 62 mm height. The section through the rod at 209 mm from center spans 13 by 16 mm. |
| J026 | Right inner and outer rails / side pivot | Connect the offset rails | PASS | The shaft spans the gap between the two sleeves at 240 mm height. At 239 mm from center its cross section measures 306.2 square mm at full detail and 282.8 at reduced detail. |
| J027 | Right lower back / inner rail sleeve | Anchor the sling below the arm | PASS | The 4 mm side clearance is bridged at 357 mm height by a pin with a measured section of 248.0 or 229.1 square mm in the two meshes. |
| J028 | Right outside rail / stay base | Brace the upper back | PASS | The stay rises from the sleeve around 147 mm above the floor and reaches the rear end of the armrest. |
| J029 | Right stay / rear of armrest | Locate the upright through the wood | PASS | The stay aligns across the 26 mm thick armrest. Its section just above and below the wood is 172.2 square mm at full detail and 159.1 at reduced detail. |
| J030 | Right curved stay / upper hem | Support the top of the sling | PASS | A bent tube turns inward into the widened side of the back near 562 mm height. Both meshes preserve a solid connection. |
| J031 | Right outer rail / front armrest underside | Support the wooden rest | PASS | The rail end meets the underside at 397 mm with a section of 502.8 square mm at full detail and 462.2 at reduced detail. |
| J032 | Right inner rail / rear armrest underside | Support the wooden rest | PASS | The rail end meets the underside at 397 mm with a section of 502.8 square mm at full detail and 462.2 at reduced detail. |
| J033 | Right inner rail / front foot | Seat the sloping rail in the rubber | PASS | The rubber surrounds the bottom of the tube and broadens to a flat sole. At 27.95 mm its section exceeds 758 square mm in each mesh. |
| J034 | Right front sole / floor and collision sole | Maintain a level footing | PASS | The 26 by 40 mm contact envelope sits entirely on the corresponding 28 by 40 mm collision footprint at zero height. |
| J035 | Right outer rail / rear foot | Seat the sloping rail in the rubber | PASS | The rubber surrounds the bottom of the tube and broadens to a flat sole. At 27.95 mm its section exceeds 758 square mm in each mesh. |
| J036 | Right rear sole / floor and collision sole | Maintain a level footing | PASS | The 26 by 40 mm contact envelope sits entirely on the corresponding 28 by 40 mm collision footprint at zero height. |
| J037 | Seat / curved back | Maintain a continuous sling | PASS | At center the seat is about 13 mm thick. A front-to-back ray through the upper panel at 568 mm crosses about 15.3 mm of material. The bend is continuous in both sections. |
| J038 | Hub / washer / bolt | Locate the brace crossing | PASS | The cap and washer project from the front of the hub in the close view. A depth section at 146 mm spans 30 mm without a gap. |
| J039 | Seat / segmented collision surface | Follow the curved sitting surface | PASS | At the center line 15 mm behind the origin the visual surface is at 229.18 mm and the collision surface at 230.19 mm. The under-seat void remains open. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

座面中央の衝突形状が布から浮くため、凹面に沿って座面を30個の凸体で分割し、脚と背の14個と合わせて44個にした。中央に幅80mmの箱を置いたときの浮きは通常版で30.89mmから3.47mm、軽量版で29.69mmから2.27mmに、120mm幅ではそれぞれ1.45mm、1.13mmに縮小した。
