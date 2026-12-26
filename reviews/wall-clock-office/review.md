# Independent Adversarial 3D Review — `wall-clock-office`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T02:44:55.804892+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A round pale wood analogue wall clock with raised hour markers, black hour and minute hands, and a slim red seconds hand.
- **Summary**: The hands indicate 10:08:35 with consistent angular positions. The dial, twelve markers, layered hands and recessed rear fittings form one continuous closed shell. The 1926-triangle full exports and 1546-triangle reduced export preserve the mount and the stack. No inverted corner normals, collapsed UV triangles or positive-area intersections in either UV set were found, including both FBX quad splits.

### Structural Review

- **fastening**: The dial carries the hub and applied markers. Four cross-head details sit just inside the rear plane. The hanging slot has a real retaining lip and a larger chamber behind it.
- **load_path**: The central boss and dial transfer to the surrounding case. The case can hang from the upper end of the slot, with the flat rear bearing against the wall.
- **stability**: The slot is above the mass centre and aligned with the vertical axis. The simple external collider retains the rear plane, height, depth and all four points at the bottom datum. Its lateral chords fall inside the rounded rim.
- **material_grain_direction**: Pale grain runs across the face and follows the perimeter on the case. The dark backing and hands, red seconds hand and copper-coloured markers stay distinct under close lighting. The six map files and packed material agree.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Rounded case | PASS |
| P002 | Recessed dial | PASS |
| P003 | Back plate | PASS |
| P004 | Keyhole with internal chamber | PASS |
| P005 | Centre boss | PASS |
| P006 | Hour hand | PASS |
| P007 | Minute hand | PASS |
| P008 | Seconds hand | PASS |
| P009 | Red pin cap | PASS |
| P010 | Hour marker 12 | PASS |
| P011 | Hour marker 1 | PASS |
| P012 | Hour marker 2 | PASS |
| P013 | Hour marker 3 | PASS |
| P014 | Hour marker 4 | PASS |
| P015 | Hour marker 5 | PASS |
| P016 | Hour marker 6 | PASS |
| P017 | Hour marker 7 | PASS |
| P018 | Hour marker 8 | PASS |
| P019 | Hour marker 9 | PASS |
| P020 | Hour marker 10 | PASS |
| P021 | Hour marker 11 | PASS |
| P022 | Upper left cross-head screw detail | PASS |
| P023 | Upper right cross-head screw detail | PASS |
| P024 | Lower left cross-head screw detail | PASS |
| P025 | Lower right cross-head screw detail | PASS |
| P026 | External collision hull | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Case / dial | carry dial | PASS | Continuous transition from the inner rim to the face at y = -9.50 mm. The raised outer lip ends at -24 mm. |
| J002 | Back / case | close rear | PASS | The rear bevel and flush plate meet all around the circumference. |
| J003 | Slot / plate | retain fastener | PASS | The neck is 9.56 mm wide and the opening expands beyond 22 mm. A 3.50 mm lip overhangs a further 12.85 mm of internal space in both detail levels. |
| J004 | Boss / dial | anchor hands | PASS | The roughly 20 mm hub rises directly from the dial without an annular gap. |
| J005 | Hour hand / boss | seat hand | PASS | The root meets the boss. The hand runs to radius 82 mm at 304.29 degrees clockwise from vertical and has 2.70 mm depth. |
| J006 | Minute hand / boss | seat hand | PASS | The root meets the boss. The hand runs to radius 116 mm at 51.5 degrees clockwise from vertical and has 2.30 mm depth. |
| J007 | Seconds hand / boss | seat hand | PASS | The root meets the boss. The hand runs to radius 98 mm at 210 degrees clockwise from vertical and has 1.35 mm depth. |
| J008 | Hour / minute / seconds hands | clear adjacent layers | PASS | A 1.05 mm clear space separates each successive pair beyond the boss. The minute hand also clears the raised hour markers. |
| J009 | Pin cap / boss | close spindle | PASS | The red centre rises from the black hub to -22.55 mm, still behind the rim. |
| J010 | Hour marker 12 / dial | seat marker | PASS | The bevelled strip at 0 degrees is rooted on the dial, stands 2.05 mm proud and ends near radius 124 mm, inside the bezel. |
| J011 | Hour marker 1 / dial | seat marker | PASS | The bevelled strip at 30 degrees is rooted on the dial, stands 2.05 mm proud and ends near radius 124 mm, inside the bezel. |
| J012 | Hour marker 2 / dial | seat marker | PASS | The bevelled strip at 60 degrees is rooted on the dial, stands 2.05 mm proud and ends near radius 124 mm, inside the bezel. |
| J013 | Hour marker 3 / dial | seat marker | PASS | The bevelled strip at 90 degrees is rooted on the dial, stands 2.05 mm proud and ends near radius 124 mm, inside the bezel. |
| J014 | Hour marker 4 / dial | seat marker | PASS | The bevelled strip at 120 degrees is rooted on the dial, stands 2.05 mm proud and ends near radius 124 mm, inside the bezel. |
| J015 | Hour marker 5 / dial | seat marker | PASS | The bevelled strip at 150 degrees is rooted on the dial, stands 2.05 mm proud and ends near radius 124 mm, inside the bezel. |
| J016 | Hour marker 6 / dial | seat marker | PASS | The bevelled strip at 180 degrees is rooted on the dial, stands 2.05 mm proud and ends near radius 124 mm, inside the bezel. |
| J017 | Hour marker 7 / dial | seat marker | PASS | The bevelled strip at 210 degrees is rooted on the dial, stands 2.05 mm proud and ends near radius 124 mm, inside the bezel. |
| J018 | Hour marker 8 / dial | seat marker | PASS | The bevelled strip at 240 degrees is rooted on the dial, stands 2.05 mm proud and ends near radius 124 mm, inside the bezel. |
| J019 | Hour marker 9 / dial | seat marker | PASS | The bevelled strip at 270 degrees is rooted on the dial, stands 2.05 mm proud and ends near radius 124 mm, inside the bezel. |
| J020 | Hour marker 10 / dial | seat marker | PASS | The bevelled strip at 300 degrees is rooted on the dial, stands 2.05 mm proud and ends near radius 124 mm, inside the bezel. |
| J021 | Hour marker 11 / dial | seat marker | PASS | The bevelled strip at 330 degrees is rooted on the dial, stands 2.05 mm proud and ends near radius 124 mm, inside the bezel. |
| J022 | Upper left cross-head screw detail / backing | seat rear detail | PASS | The head face at 23.95 mm sits inside the 24 mm back plane with the surrounding recess reaching 23.03 mm. No proud edge interferes with the wall. |
| J023 | Upper right cross-head screw detail / backing | seat rear detail | PASS | The head face at 23.95 mm sits inside the 24 mm back plane with the surrounding recess reaching 23.03 mm. No proud edge interferes with the wall. |
| J024 | Lower left cross-head screw detail / backing | seat rear detail | PASS | The head face at 23.95 mm sits inside the 24 mm back plane with the surrounding recess reaching 23.03 mm. No proud edge interferes with the wall. |
| J025 | Lower right cross-head screw detail / backing | seat rear detail | PASS | The head face at 23.95 mm sits inside the 24 mm back plane with the surrounding recess reaching 23.03 mm. No proud edge interferes with the wall. |
| J026 | Hull / case | approximate outer body | PASS | The closed 64-triangle hull has the same 48 mm depth and 299.19 mm height. Its width is 277.16 mm against 300 mm at the widest visual rim. It bridges dial and mounting recesses as a simple exterior proxy. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
