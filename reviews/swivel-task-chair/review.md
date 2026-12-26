# Independent Adversarial 3D Review — `swivel-task-chair`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T14:52:30+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A high-back swivel office chair on a caster base, with black armrests and light green seat and lumbar pads.
- **Summary**: High-backed swivel chair with a five-spoke base, paired casters, a continuous dark frame, upholstered seat and lumbar insert. The color break at the piston follows its two collars. The seam around the seat continues around the corners. Reduced geometry makes the wheels and pads visibly more angular up close but retains all supports and the silhouette in the ten reduced-size views, including grayscale.

### Structural Review

- **fastening**: One watertight visual mesh per level. Part numbers below identify surface regions in UV chart order. All 138 neighboring pairs share indexed edges at both levels. No strict triangle crossings, coincident faces or reversed contacts. This is a static representation of the swivel, lift and casters. The 272 x 60 back root and the broad 414 x 310 cushion root both join the pan at Z 368. The lumbar patch meets the back around a 342 x 188 opening. Arm ends on both sides have continuous 48 x 22 front and 28 x 26 rear attachment loops.
- **load_path**: Seat, lumbar pad and armrests transfer to the back and pan. The 162 diameter mount joins the pan at Z 333. Its 48 diameter piston is exposed from Z 232 to 285 and enters a lower sleeve seated at Z 155. The central hub feeds five spoke roots with 54 x 60 spans, then 28 x 26 sockets at Z 75, narrow stems and paired wheels. Direct rays through the hub at X 0.1, Y 25 stay inside the mesh from Z 79 to 460. Through the front axle center the connected solid runs from Z 14 to 101.
- **stability**: All ten treads touch Z 0 on four vertices each. Full / reduced floor hulls 258120.90 / 270750.85 mm2. Uniform solid centroids (0.00254,89.38377,514.50805) / (0.00334,89.90198,514.27617), support margins 203.36 / 209.26 mm. All 40 contact vertices of both levels fit their respective caster proxies. No unsupported wheel, float or floor penetration.
- **material_grain_direction**: Fine woven seat and lumbar surfaces, centered stitching around the cushion side band, closely patterned dark back, smooth molded arms and base, lighter piston and wheel centers. Close views from inside and outside both arms show mild stretch under the front bend on dark molded material with no interrupted motif. At the inner rims the round dark tire transition remains near radius 22 mm on both levels, most evident at the corners of the reduced octagon. The inner faces retain the gray hub color out to radius 20.5 mm in the sampled front wheel. No unrelated color on treads or fabric.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P0 | Hub underside, 5 / 5 triangles | PASS |
| P1 | Front hub facet, 20 / 12 triangles | PASS |
| P2 | Front spoke, 158 / 78 triangles | PASS |
| P3 | Front tip, 16 / 8 triangles | PASS |
| P4 | Front axle housing, 22 / 10 triangles | PASS |
| P5 | Front housing end, 8 / 4 triangles | PASS |
| P6 | Front stem and socket, 32 / 32 triangles | PASS |
| P7 | Front first inner wheel, 36 / 16 triangles | PASS |
| P8 | Front first tire, 200 / 80 triangles | PASS |
| P9 | Front first rim, 120 / 48 triangles | PASS |
| P10 | Front first hub cap, 20 / 8 triangles | PASS |
| P11 | Front second inner wheel, 36 / 16 triangles | PASS |
| P12 | Front second tire, 200 / 80 triangles | PASS |
| P13 | Front second rim, 120 / 48 triangles | PASS |
| P14 | Front second hub cap, 20 / 8 triangles | PASS |
| P15 | Right front hub facet, 20 / 12 triangles | PASS |
| P16 | Right front spoke, 158 / 78 triangles | PASS |
| P17 | Right front tip, 16 / 8 triangles | PASS |
| P18 | Right front axle housing, 22 / 10 triangles | PASS |
| P19 | Right front housing end, 8 / 4 triangles | PASS |
| P20 | Right front stem and socket, 32 / 32 triangles | PASS |
| P21 | Right front first inner wheel, 36 / 16 triangles | PASS |
| P22 | Right front first tire, 200 / 80 triangles | PASS |
| P23 | Right front first rim, 120 / 48 triangles | PASS |
| P24 | Right front first hub cap, 20 / 8 triangles | PASS |
| P25 | Right front second inner wheel, 36 / 16 triangles | PASS |
| P26 | Right front second tire, 200 / 80 triangles | PASS |
| P27 | Right front second rim, 120 / 48 triangles | PASS |
| P28 | Right front second hub cap, 20 / 8 triangles | PASS |
| P29 | Right rear hub facet, 20 / 12 triangles | PASS |
| P30 | Right rear spoke, 158 / 78 triangles | PASS |
| P31 | Right rear tip, 16 / 8 triangles | PASS |
| P32 | Right rear axle housing, 22 / 10 triangles | PASS |
| P33 | Right rear housing end, 8 / 4 triangles | PASS |
| P34 | Right rear stem and socket, 32 / 32 triangles | PASS |
| P35 | Right rear first inner wheel, 36 / 16 triangles | PASS |
| P36 | Right rear first tire, 200 / 80 triangles | PASS |
| P37 | Right rear first rim, 120 / 48 triangles | PASS |
| P38 | Right rear first hub cap, 20 / 8 triangles | PASS |
| P39 | Right rear second inner wheel, 36 / 16 triangles | PASS |
| P40 | Right rear second tire, 200 / 80 triangles | PASS |
| P41 | Right rear second rim, 120 / 48 triangles | PASS |
| P42 | Right rear second hub cap, 20 / 8 triangles | PASS |
| P43 | Left rear hub facet, 20 / 12 triangles | PASS |
| P44 | Left rear spoke, 158 / 78 triangles | PASS |
| P45 | Left rear tip, 16 / 8 triangles | PASS |
| P46 | Left rear axle housing, 22 / 10 triangles | PASS |
| P47 | Left rear housing end, 8 / 4 triangles | PASS |
| P48 | Left rear stem and socket, 32 / 32 triangles | PASS |
| P49 | Left rear first inner wheel, 36 / 16 triangles | PASS |
| P50 | Left rear first tire, 200 / 80 triangles | PASS |
| P51 | Left rear first rim, 120 / 48 triangles | PASS |
| P52 | Left rear first hub cap, 20 / 8 triangles | PASS |
| P53 | Left rear second inner wheel, 36 / 16 triangles | PASS |
| P54 | Left rear second tire, 200 / 80 triangles | PASS |
| P55 | Left rear second rim, 120 / 48 triangles | PASS |
| P56 | Left rear second hub cap, 20 / 8 triangles | PASS |
| P57 | Left front hub facet, 20 / 12 triangles | PASS |
| P58 | Left front spoke, 158 / 78 triangles | PASS |
| P59 | Left front tip, 16 / 8 triangles | PASS |
| P60 | Left front axle housing, 22 / 10 triangles | PASS |
| P61 | Left front housing end, 8 / 4 triangles | PASS |
| P62 | Left front stem and socket, 32 / 32 triangles | PASS |
| P63 | Left front first inner wheel, 36 / 16 triangles | PASS |
| P64 | Left front first tire, 200 / 80 triangles | PASS |
| P65 | Left front first rim, 120 / 48 triangles | PASS |
| P66 | Left front first hub cap, 20 / 8 triangles | PASS |
| P67 | Left front second inner wheel, 36 / 16 triangles | PASS |
| P68 | Left front second tire, 200 / 80 triangles | PASS |
| P69 | Left front second rim, 120 / 48 triangles | PASS |
| P70 | Left front second hub cap, 20 / 8 triangles | PASS |
| P71 | Hub top, 29 / 17 triangles | PASS |
| P72 | Lift sleeve, 192 / 96 triangles | PASS |
| P73 | Piston, 48 / 24 triangles | PASS |
| P74 | Pan mount and collar, 288 / 144 triangles | PASS |
| P75 | Pan underside, 42 / 22 triangles | PASS |
| P76 | Pan edge, 68 / 36 triangles | PASS |
| P77 | Pan front top, 26 / 14 triangles | PASS |
| P78 | Seat lower roll, 64 / 32 triangles | PASS |
| P79 | Seat stitched band, 32 / 16 triangles | PASS |
| P80 | Seat upper roll, 64 / 32 triangles | PASS |
| P81 | Seat shoulder, 64 / 32 triangles | PASS |
| P82 | Seat center, 16 / 8 triangles | PASS |
| P83 | Pan rear top, 26 / 14 triangles | PASS |
| P84 | Back shell, 342 / 166 triangles | PASS |
| P85 | Back crown, 16 / 8 triangles | PASS |
| P86 | Lumbar mounting patch, 24 / 16 triangles | PASS |
| P87 | Lumbar return, 64 / 32 triangles | PASS |
| P88 | Lumbar roll, 96 / 48 triangles | PASS |
| P89 | Lumbar face, 16 / 8 triangles | PASS |
| P90 | Right pan side, 20 / 12 triangles | PASS |
| P91 | Right arm upright, 224 / 112 triangles | PASS |
| P92 | Right arm pad, 192 / 96 triangles | PASS |
| P93 | Right rear bridge, 128 / 64 triangles | PASS |
| P94 | Right back anchor, 20 / 12 triangles | PASS |
| P95 | Left pan side, 20 / 12 triangles | PASS |
| P96 | Left arm upright, 224 / 112 triangles | PASS |
| P97 | Left arm pad, 192 / 96 triangles | PASS |
| P98 | Left rear bridge, 128 / 64 triangles | PASS |
| P99 | Left back anchor, 20 / 12 triangles | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | P0 to P1 | Hub underside to Front hub facet | PASS | Shared edges 1 / 1, length 62.31 / 62.31 mm. Height 79.00 to 79.00 mm. |
| J02 | P0 to P15 | Hub underside to Right front hub facet | PASS | Shared edges 1 / 1, length 62.31 / 62.31 mm. Height 79.00 to 79.00 mm. |
| J03 | P0 to P29 | Hub underside to Right rear hub facet | PASS | Shared edges 1 / 1, length 62.31 / 62.31 mm. Height 79.00 to 79.00 mm. |
| J04 | P0 to P43 | Hub underside to Left rear hub facet | PASS | Shared edges 1 / 1, length 62.31 / 62.31 mm. Height 79.00 to 79.00 mm. |
| J05 | P0 to P57 | Hub underside to Left front hub facet | PASS | Shared edges 1 / 1, length 62.31 / 62.31 mm. Height 79.00 to 79.00 mm. |
| J06 | P1 to P2 | Front hub facet to Front spoke | PASS | Shared edges 16 / 8, length 215.48 / 211.60 mm. Height 89.00 to 149.00 mm. |
| J07 | P1 to P15 | Front hub facet to Right front hub facet | PASS | Shared edges 1 / 1, length 76.00 / 76.00 mm. Height 79.00 to 155.00 mm. |
| J08 | P1 to P57 | Front hub facet to Left front hub facet | PASS | Shared edges 1 / 1, length 76.00 / 76.00 mm. Height 79.00 to 155.00 mm. |
| J09 | P1 to P71 | Front hub facet to Hub top | PASS | Shared edges 1 / 1, length 62.31 / 62.31 mm. Height 155.00 to 155.00 mm. |
| J10 | P2 to P3 | Front spoke to Front tip | PASS | Shared edges 16 / 8, length 96.85 / 94.63 mm. Height 78.00 to 98.00 mm. |
| J11 | P2 to P6 | Front spoke to Front stem and socket | PASS | Shared edges 4 / 4, length 108.00 / 108.00 mm. Height 75.00 to 75.00 mm. |
| J12 | P4 to P5 | Front axle housing to Front housing end | PASS | Shared edges 1 / 1, length 14.00 / 14.00 mm. Height 19.00 to 19.00 mm. |
| J13 | P4 to P6 | Front axle housing to Front stem and socket | PASS | Shared edges 1 / 1, length 14.00 / 14.00 mm. Height 48.00 to 48.00 mm. |
| J14 | P4 to P7 | Front axle housing to Front first inner wheel | PASS | Shared edges 11 / 5, length 65.29 / 63.21 mm. Height 14.00 to 48.00 mm. |
| J15 | P4 to P11 | Front axle housing to Front second inner wheel | PASS | Shared edges 11 / 5, length 65.29 / 63.21 mm. Height 14.00 to 48.00 mm. |
| J16 | P5 to P6 | Front housing end to Front stem and socket | PASS | Shared edges 1 / 1, length 14.00 / 14.00 mm. Height 48.00 to 48.00 mm. |
| J17 | P5 to P7 | Front housing end to Front first inner wheel | PASS | Shared edges 4 / 2, length 31.76 / 31.07 mm. Height 19.00 to 48.00 mm. |
| J18 | P5 to P11 | Front housing end to Front second inner wheel | PASS | Shared edges 4 / 2, length 31.76 / 31.07 mm. Height 19.00 to 48.00 mm. |
| J19 | P6 to P7 | Front stem and socket to Front first inner wheel | PASS | Shared edges 1 / 1, length 18.00 / 18.00 mm. Height 48.00 to 48.00 mm. |
| J20 | P6 to P11 | Front stem and socket to Front second inner wheel | PASS | Shared edges 1 / 1, length 18.00 / 18.00 mm. Height 48.00 to 48.00 mm. |
| J21 | P7 to P8 | Front first inner wheel to Front first tire | PASS | Shared edges 20 / 8, length 139.38 / 145.80 mm. Height 9.00 to 53.00 mm. |
| J22 | P8 to P9 | Front first tire to Front first rim | PASS | Shared edges 20 / 8, length 152.05 / 159.06 mm. Height 7.00 to 55.00 mm. |
| J23 | P9 to P10 | Front first rim to Front first hub cap | PASS | Shared edges 20 / 8, length 57.02 / 59.65 mm. Height 22.00 to 40.00 mm. |
| J24 | P11 to P12 | Front second inner wheel to Front second tire | PASS | Shared edges 20 / 8, length 139.38 / 145.80 mm. Height 9.00 to 53.00 mm. |
| J25 | P12 to P13 | Front second tire to Front second rim | PASS | Shared edges 20 / 8, length 152.05 / 159.06 mm. Height 7.00 to 55.00 mm. |
| J26 | P13 to P14 | Front second rim to Front second hub cap | PASS | Shared edges 20 / 8, length 57.02 / 59.65 mm. Height 22.00 to 40.00 mm. |
| J27 | P15 to P16 | Right front hub facet to Right front spoke | PASS | Shared edges 16 / 8, length 215.48 / 211.60 mm. Height 89.00 to 149.00 mm. |
| J28 | P15 to P29 | Right front hub facet to Right rear hub facet | PASS | Shared edges 1 / 1, length 76.00 / 76.00 mm. Height 79.00 to 155.00 mm. |
| J29 | P15 to P71 | Right front hub facet to Hub top | PASS | Shared edges 1 / 1, length 62.31 / 62.31 mm. Height 155.00 to 155.00 mm. |
| J30 | P16 to P17 | Right front spoke to Right front tip | PASS | Shared edges 16 / 8, length 96.85 / 94.63 mm. Height 78.00 to 98.00 mm. |
| J31 | P16 to P20 | Right front spoke to Right front stem and socket | PASS | Shared edges 4 / 4, length 108.00 / 108.00 mm. Height 75.00 to 75.00 mm. |
| J32 | P18 to P19 | Right front axle housing to Right front housing end | PASS | Shared edges 1 / 1, length 14.00 / 14.00 mm. Height 19.00 to 19.00 mm. |
| J33 | P18 to P20 | Right front axle housing to Right front stem and socket | PASS | Shared edges 1 / 1, length 14.00 / 14.00 mm. Height 48.00 to 48.00 mm. |
| J34 | P18 to P21 | Right front axle housing to Right front first inner wheel | PASS | Shared edges 11 / 5, length 65.29 / 63.21 mm. Height 14.00 to 48.00 mm. |
| J35 | P18 to P25 | Right front axle housing to Right front second inner wheel | PASS | Shared edges 11 / 5, length 65.29 / 63.21 mm. Height 14.00 to 48.00 mm. |
| J36 | P19 to P20 | Right front housing end to Right front stem and socket | PASS | Shared edges 1 / 1, length 14.00 / 14.00 mm. Height 48.00 to 48.00 mm. |
| J37 | P19 to P21 | Right front housing end to Right front first inner wheel | PASS | Shared edges 4 / 2, length 31.76 / 31.07 mm. Height 19.00 to 48.00 mm. |
| J38 | P19 to P25 | Right front housing end to Right front second inner wheel | PASS | Shared edges 4 / 2, length 31.76 / 31.07 mm. Height 19.00 to 48.00 mm. |
| J39 | P20 to P21 | Right front stem and socket to Right front first inner wheel | PASS | Shared edges 1 / 1, length 18.00 / 18.00 mm. Height 48.00 to 48.00 mm. |
| J40 | P20 to P25 | Right front stem and socket to Right front second inner wheel | PASS | Shared edges 1 / 1, length 18.00 / 18.00 mm. Height 48.00 to 48.00 mm. |
| J41 | P21 to P22 | Right front first inner wheel to Right front first tire | PASS | Shared edges 20 / 8, length 139.38 / 145.80 mm. Height 9.00 to 53.00 mm. |
| J42 | P22 to P23 | Right front first tire to Right front first rim | PASS | Shared edges 20 / 8, length 152.05 / 159.06 mm. Height 7.00 to 55.00 mm. |
| J43 | P23 to P24 | Right front first rim to Right front first hub cap | PASS | Shared edges 20 / 8, length 57.02 / 59.65 mm. Height 22.00 to 40.00 mm. |
| J44 | P25 to P26 | Right front second inner wheel to Right front second tire | PASS | Shared edges 20 / 8, length 139.38 / 145.80 mm. Height 9.00 to 53.00 mm. |
| J45 | P26 to P27 | Right front second tire to Right front second rim | PASS | Shared edges 20 / 8, length 152.05 / 159.06 mm. Height 7.00 to 55.00 mm. |
| J46 | P27 to P28 | Right front second rim to Right front second hub cap | PASS | Shared edges 20 / 8, length 57.02 / 59.65 mm. Height 22.00 to 40.00 mm. |
| J47 | P29 to P30 | Right rear hub facet to Right rear spoke | PASS | Shared edges 16 / 8, length 215.48 / 211.60 mm. Height 89.00 to 149.00 mm. |
| J48 | P29 to P43 | Right rear hub facet to Left rear hub facet | PASS | Shared edges 1 / 1, length 76.00 / 76.00 mm. Height 79.00 to 155.00 mm. |
| J49 | P29 to P71 | Right rear hub facet to Hub top | PASS | Shared edges 1 / 1, length 62.31 / 62.31 mm. Height 155.00 to 155.00 mm. |
| J50 | P30 to P31 | Right rear spoke to Right rear tip | PASS | Shared edges 16 / 8, length 96.85 / 94.63 mm. Height 78.00 to 98.00 mm. |
| J51 | P30 to P34 | Right rear spoke to Right rear stem and socket | PASS | Shared edges 4 / 4, length 108.00 / 108.00 mm. Height 75.00 to 75.00 mm. |
| J52 | P32 to P33 | Right rear axle housing to Right rear housing end | PASS | Shared edges 1 / 1, length 14.00 / 14.00 mm. Height 19.00 to 19.00 mm. |
| J53 | P32 to P34 | Right rear axle housing to Right rear stem and socket | PASS | Shared edges 1 / 1, length 14.00 / 14.00 mm. Height 48.00 to 48.00 mm. |
| J54 | P32 to P35 | Right rear axle housing to Right rear first inner wheel | PASS | Shared edges 11 / 5, length 65.29 / 63.21 mm. Height 14.00 to 48.00 mm. |
| J55 | P32 to P39 | Right rear axle housing to Right rear second inner wheel | PASS | Shared edges 11 / 5, length 65.29 / 63.21 mm. Height 14.00 to 48.00 mm. |
| J56 | P33 to P34 | Right rear housing end to Right rear stem and socket | PASS | Shared edges 1 / 1, length 14.00 / 14.00 mm. Height 48.00 to 48.00 mm. |
| J57 | P33 to P35 | Right rear housing end to Right rear first inner wheel | PASS | Shared edges 4 / 2, length 31.76 / 31.07 mm. Height 19.00 to 48.00 mm. |
| J58 | P33 to P39 | Right rear housing end to Right rear second inner wheel | PASS | Shared edges 4 / 2, length 31.76 / 31.07 mm. Height 19.00 to 48.00 mm. |
| J59 | P34 to P35 | Right rear stem and socket to Right rear first inner wheel | PASS | Shared edges 1 / 1, length 18.00 / 18.00 mm. Height 48.00 to 48.00 mm. |
| J60 | P34 to P39 | Right rear stem and socket to Right rear second inner wheel | PASS | Shared edges 1 / 1, length 18.00 / 18.00 mm. Height 48.00 to 48.00 mm. |
| J61 | P35 to P36 | Right rear first inner wheel to Right rear first tire | PASS | Shared edges 20 / 8, length 139.38 / 145.80 mm. Height 9.00 to 53.00 mm. |
| J62 | P36 to P37 | Right rear first tire to Right rear first rim | PASS | Shared edges 20 / 8, length 152.05 / 159.06 mm. Height 7.00 to 55.00 mm. |
| J63 | P37 to P38 | Right rear first rim to Right rear first hub cap | PASS | Shared edges 20 / 8, length 57.02 / 59.65 mm. Height 22.00 to 40.00 mm. |
| J64 | P39 to P40 | Right rear second inner wheel to Right rear second tire | PASS | Shared edges 20 / 8, length 139.38 / 145.80 mm. Height 9.00 to 53.00 mm. |
| J65 | P40 to P41 | Right rear second tire to Right rear second rim | PASS | Shared edges 20 / 8, length 152.05 / 159.06 mm. Height 7.00 to 55.00 mm. |
| J66 | P41 to P42 | Right rear second rim to Right rear second hub cap | PASS | Shared edges 20 / 8, length 57.02 / 59.65 mm. Height 22.00 to 40.00 mm. |
| J67 | P43 to P44 | Left rear hub facet to Left rear spoke | PASS | Shared edges 16 / 8, length 215.48 / 211.60 mm. Height 89.00 to 149.00 mm. |
| J68 | P43 to P57 | Left rear hub facet to Left front hub facet | PASS | Shared edges 1 / 1, length 76.00 / 76.00 mm. Height 79.00 to 155.00 mm. |
| J69 | P43 to P71 | Left rear hub facet to Hub top | PASS | Shared edges 1 / 1, length 62.31 / 62.31 mm. Height 155.00 to 155.00 mm. |
| J70 | P44 to P45 | Left rear spoke to Left rear tip | PASS | Shared edges 16 / 8, length 96.85 / 94.63 mm. Height 78.00 to 98.00 mm. |
| J71 | P44 to P48 | Left rear spoke to Left rear stem and socket | PASS | Shared edges 4 / 4, length 108.00 / 108.00 mm. Height 75.00 to 75.00 mm. |
| J72 | P46 to P47 | Left rear axle housing to Left rear housing end | PASS | Shared edges 1 / 1, length 14.00 / 14.00 mm. Height 19.00 to 19.00 mm. |
| J73 | P46 to P48 | Left rear axle housing to Left rear stem and socket | PASS | Shared edges 1 / 1, length 14.00 / 14.00 mm. Height 48.00 to 48.00 mm. |
| J74 | P46 to P49 | Left rear axle housing to Left rear first inner wheel | PASS | Shared edges 11 / 5, length 65.29 / 63.21 mm. Height 14.00 to 48.00 mm. |
| J75 | P46 to P53 | Left rear axle housing to Left rear second inner wheel | PASS | Shared edges 11 / 5, length 65.29 / 63.21 mm. Height 14.00 to 48.00 mm. |
| J76 | P47 to P48 | Left rear housing end to Left rear stem and socket | PASS | Shared edges 1 / 1, length 14.00 / 14.00 mm. Height 48.00 to 48.00 mm. |
| J77 | P47 to P49 | Left rear housing end to Left rear first inner wheel | PASS | Shared edges 4 / 2, length 31.76 / 31.07 mm. Height 19.00 to 48.00 mm. |
| J78 | P47 to P53 | Left rear housing end to Left rear second inner wheel | PASS | Shared edges 4 / 2, length 31.76 / 31.07 mm. Height 19.00 to 48.00 mm. |
| J79 | P48 to P49 | Left rear stem and socket to Left rear first inner wheel | PASS | Shared edges 1 / 1, length 18.00 / 18.00 mm. Height 48.00 to 48.00 mm. |
| J80 | P48 to P53 | Left rear stem and socket to Left rear second inner wheel | PASS | Shared edges 1 / 1, length 18.00 / 18.00 mm. Height 48.00 to 48.00 mm. |
| J81 | P49 to P50 | Left rear first inner wheel to Left rear first tire | PASS | Shared edges 20 / 8, length 139.38 / 145.80 mm. Height 9.00 to 53.00 mm. |
| J82 | P50 to P51 | Left rear first tire to Left rear first rim | PASS | Shared edges 20 / 8, length 152.05 / 159.06 mm. Height 7.00 to 55.00 mm. |
| J83 | P51 to P52 | Left rear first rim to Left rear first hub cap | PASS | Shared edges 20 / 8, length 57.02 / 59.65 mm. Height 22.00 to 40.00 mm. |
| J84 | P53 to P54 | Left rear second inner wheel to Left rear second tire | PASS | Shared edges 20 / 8, length 139.38 / 145.80 mm. Height 9.00 to 53.00 mm. |
| J85 | P54 to P55 | Left rear second tire to Left rear second rim | PASS | Shared edges 20 / 8, length 152.05 / 159.06 mm. Height 7.00 to 55.00 mm. |
| J86 | P55 to P56 | Left rear second rim to Left rear second hub cap | PASS | Shared edges 20 / 8, length 57.02 / 59.65 mm. Height 22.00 to 40.00 mm. |
| J87 | P57 to P58 | Left front hub facet to Left front spoke | PASS | Shared edges 16 / 8, length 215.48 / 211.60 mm. Height 89.00 to 149.00 mm. |
| J88 | P57 to P71 | Left front hub facet to Hub top | PASS | Shared edges 1 / 1, length 62.31 / 62.31 mm. Height 155.00 to 155.00 mm. |
| J89 | P58 to P59 | Left front spoke to Left front tip | PASS | Shared edges 16 / 8, length 96.85 / 94.63 mm. Height 78.00 to 98.00 mm. |
| J90 | P58 to P62 | Left front spoke to Left front stem and socket | PASS | Shared edges 4 / 4, length 108.00 / 108.00 mm. Height 75.00 to 75.00 mm. |
| J91 | P60 to P61 | Left front axle housing to Left front housing end | PASS | Shared edges 1 / 1, length 14.00 / 14.00 mm. Height 19.00 to 19.00 mm. |
| J92 | P60 to P62 | Left front axle housing to Left front stem and socket | PASS | Shared edges 1 / 1, length 14.00 / 14.00 mm. Height 48.00 to 48.00 mm. |
| J93 | P60 to P63 | Left front axle housing to Left front first inner wheel | PASS | Shared edges 11 / 5, length 65.29 / 63.21 mm. Height 14.00 to 48.00 mm. |
| J94 | P60 to P67 | Left front axle housing to Left front second inner wheel | PASS | Shared edges 11 / 5, length 65.29 / 63.21 mm. Height 14.00 to 48.00 mm. |
| J95 | P61 to P62 | Left front housing end to Left front stem and socket | PASS | Shared edges 1 / 1, length 14.00 / 14.00 mm. Height 48.00 to 48.00 mm. |
| J96 | P61 to P63 | Left front housing end to Left front first inner wheel | PASS | Shared edges 4 / 2, length 31.76 / 31.07 mm. Height 19.00 to 48.00 mm. |
| J97 | P61 to P67 | Left front housing end to Left front second inner wheel | PASS | Shared edges 4 / 2, length 31.76 / 31.07 mm. Height 19.00 to 48.00 mm. |
| J98 | P62 to P63 | Left front stem and socket to Left front first inner wheel | PASS | Shared edges 1 / 1, length 18.00 / 18.00 mm. Height 48.00 to 48.00 mm. |
| J99 | P62 to P67 | Left front stem and socket to Left front second inner wheel | PASS | Shared edges 1 / 1, length 18.00 / 18.00 mm. Height 48.00 to 48.00 mm. |
| J100 | P63 to P64 | Left front first inner wheel to Left front first tire | PASS | Shared edges 20 / 8, length 139.38 / 145.80 mm. Height 9.00 to 53.00 mm. |
| J101 | P64 to P65 | Left front first tire to Left front first rim | PASS | Shared edges 20 / 8, length 152.05 / 159.06 mm. Height 7.00 to 55.00 mm. |
| J102 | P65 to P66 | Left front first rim to Left front first hub cap | PASS | Shared edges 20 / 8, length 57.02 / 59.65 mm. Height 22.00 to 40.00 mm. |
| J103 | P67 to P68 | Left front second inner wheel to Left front second tire | PASS | Shared edges 20 / 8, length 139.38 / 145.80 mm. Height 9.00 to 53.00 mm. |
| J104 | P68 to P69 | Left front second tire to Left front second rim | PASS | Shared edges 20 / 8, length 152.05 / 159.06 mm. Height 7.00 to 55.00 mm. |
| J105 | P69 to P70 | Left front second rim to Left front second hub cap | PASS | Shared edges 20 / 8, length 57.02 / 59.65 mm. Height 22.00 to 40.00 mm. |
| J106 | P71 to P72 | Hub top to Lift sleeve | PASS | Shared edges 24 / 12, length 244.35 / 242.25 mm. Height 155.00 to 155.00 mm. |
| J107 | P72 to P73 | Lift sleeve to Piston | PASS | Shared edges 24 / 12, length 150.37 / 149.08 mm. Height 232.00 to 232.00 mm. |
| J108 | P73 to P74 | Piston to Pan mount and collar | PASS | Shared edges 24 / 12, length 150.37 / 149.08 mm. Height 285.00 to 285.00 mm. |
| J109 | P74 to P75 | Pan mount and collar to Pan underside | PASS | Shared edges 24 / 12, length 507.49 / 503.14 mm. Height 333.00 to 333.00 mm. |
| J110 | P75 to P76 | Pan underside to Pan edge | PASS | Shared edges 18 / 10, length 1363.01 / 1334.16 mm. Height 333.00 to 333.00 mm. |
| J111 | P76 to P77 | Pan edge to Pan front top | PASS | Shared edges 7 / 3, length 535.41 / 515.99 mm. Height 368.00 to 368.00 mm. |
| J112 | P76 to P83 | Pan edge to Pan rear top | PASS | Shared edges 9 / 5, length 619.41 / 599.99 mm. Height 368.00 to 368.00 mm. |
| J113 | P76 to P90 | Pan edge to Right pan side | PASS | Shared edges 3 / 3, length 308.00 / 308.00 mm. Height 341.00 to 368.00 mm. |
| J114 | P76 to P95 | Pan edge to Left pan side | PASS | Shared edges 3 / 3, length 308.00 / 308.00 mm. Height 341.00 to 368.00 mm. |
| J115 | P77 to P78 | Pan front top to Seat lower roll | PASS | Shared edges 16 / 8, length 1355.01 / 1326.16 mm. Height 368.00 to 368.00 mm. |
| J116 | P77 to P83 | Pan front top to Pan rear top | PASS | Shared edges 1 / 1, length 458.00 / 458.00 mm. Height 368.00 to 368.00 mm. |
| J117 | P77 to P90 | Pan front top to Right pan side | PASS | Shared edges 1 / 1, length 254.00 / 254.00 mm. Height 368.00 to 368.00 mm. |
| J118 | P77 to P95 | Pan front top to Left pan side | PASS | Shared edges 1 / 1, length 254.00 / 254.00 mm. Height 368.00 to 368.00 mm. |
| J119 | P78 to P79 | Seat lower roll to Seat stitched band | PASS | Shared edges 16 / 8, length 1565.87 / 1524.26 mm. Height 397.00 to 397.00 mm. |
| J120 | P79 to P80 | Seat stitched band to Seat upper roll | PASS | Shared edges 16 / 8, length 1565.87 / 1524.26 mm. Height 415.00 to 415.00 mm. |
| J121 | P80 to P81 | Seat upper roll to Seat shoulder | PASS | Shared edges 16 / 8, length 1405.12 / 1370.72 mm. Height 448.00 to 448.00 mm. |
| J122 | P81 to P82 | Seat shoulder to Seat center | PASS | Shared edges 16 / 8, length 602.25 / 580.62 mm. Height 460.00 to 460.00 mm. |
| J123 | P83 to P84 | Pan rear top to Back shell | PASS | Shared edges 16 / 8, length 631.81 / 621.82 mm. Height 368.00 to 368.00 mm. |
| J124 | P84 to P85 | Back shell to Back crown | PASS | Shared edges 16 / 8, length 653.60 / 644.17 mm. Height 1020.00 to 1020.00 mm. |
| J125 | P84 to P86 | Back shell to Lumbar mounting patch | PASS | Shared edges 8 / 8, length 1316.20 / 1316.20 mm. Height 447.00 to 708.00 mm. |
| J126 | P84 to P94 | Back shell to Right back anchor | PASS | Shared edges 4 / 4, length 296.20 / 296.20 mm. Height 567.00 to 676.00 mm. |
| J127 | P84 to P99 | Back shell to Left back anchor | PASS | Shared edges 4 / 4, length 296.20 / 296.20 mm. Height 567.00 to 676.00 mm. |
| J128 | P86 to P87 | Lumbar mounting patch to Lumbar return | PASS | Shared edges 16 / 8, length 970.69 / 941.50 mm. Height 486.00 to 674.00 mm. |
| J129 | P87 to P88 | Lumbar return to Lumbar roll | PASS | Shared edges 16 / 8, length 1082.60 / 1049.44 mm. Height 476.00 to 684.00 mm. |
| J130 | P88 to P89 | Lumbar roll to Lumbar face | PASS | Shared edges 16 / 8, length 643.31 / 624.86 mm. Height 519.00 to 641.00 mm. |
| J131 | P90 to P91 | Right pan side to Right arm upright | PASS | Shared edges 16 / 8, length 127.48 / 123.60 mm. Height 344.00 to 366.00 mm. |
| J132 | P91 to P92 | Right arm upright to Right arm pad | PASS | Shared edges 16 / 8, length 158.12 / 152.57 mm. Height 626.00 to 626.00 mm. |
| J133 | P92 to P93 | Right arm pad to Right rear bridge | PASS | Shared edges 16 / 8, length 139.90 / 134.91 mm. Height 638.00 to 664.00 mm. |
| J134 | P93 to P94 | Right rear bridge to Right back anchor | PASS | Shared edges 16 / 8, length 91.90 / 86.91 mm. Height 626.00 to 652.00 mm. |
| J135 | P95 to P96 | Left pan side to Left arm upright | PASS | Shared edges 16 / 8, length 127.48 / 123.60 mm. Height 344.00 to 366.00 mm. |
| J136 | P96 to P97 | Left arm upright to Left arm pad | PASS | Shared edges 16 / 8, length 158.12 / 152.57 mm. Height 626.00 to 626.00 mm. |
| J137 | P97 to P98 | Left arm pad to Left rear bridge | PASS | Shared edges 16 / 8, length 139.90 / 134.91 mm. Height 638.00 to 664.00 mm. |
| J138 | P98 to P99 | Left rear bridge to Left back anchor | PASS | Shared edges 16 / 8, length 91.90 / 86.91 mm. Height 626.00 to 652.00 mm. |
| J139 | P8 to floor | Front first tire | PASS | Z 0, footprint 147.298 / 385.219 mm2, covered by box 11. |
| J140 | P12 to floor | Front second tire | PASS | Z 0, footprint 147.298 / 385.219 mm2, covered by box 11. |
| J141 | P22 to floor | Right front first tire | PASS | Z 0, footprint 147.298 / 385.219 mm2, covered by box 15. |
| J142 | P26 to floor | Right front second tire | PASS | Z 0, footprint 147.298 / 385.219 mm2, covered by box 15. |
| J143 | P36 to floor | Right rear first tire | PASS | Z 0, footprint 147.297 / 385.219 mm2, covered by box 19. |
| J144 | P40 to floor | Right rear second tire | PASS | Z 0, footprint 147.297 / 385.219 mm2, covered by box 19. |
| J145 | P50 to floor | Left rear first tire | PASS | Z 0, footprint 147.297 / 385.219 mm2, covered by box 23. |
| J146 | P54 to floor | Left rear second tire | PASS | Z 0, footprint 147.297 / 385.219 mm2, covered by box 23. |
| J147 | P64 to floor | Left front first tire | PASS | Z 0, footprint 147.298 / 385.219 mm2, covered by box 27. |
| J148 | P68 to floor | Left front second tire | PASS | Z 0, footprint 147.298 / 385.219 mm2, covered by box 27. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
