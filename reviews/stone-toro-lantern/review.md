# Independent Adversarial 3D Review — `stone-toro-lantern`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=4`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=1`
- **Blind Identification**: Tall Kasuga-type Japanese stone lantern: hexagonal base with lotus petals, banded round post, lotus platform, pierced firebox with a warm glow and moon cut-out, flared roof with curled corners and a jewel finial. Purpose (garden or shrine light) was clear immediately, but the surface looked more like plaster or clay than granite.
- **Summary**: Silhouette, real pierced firebox, stacked joinery, normals and LOD parity are all solid. It is rejected because the granite reads as flat clay and the warabite scrolls look like separate tubes glued on the roof with exposed cut ends.

### Structural Review

- **fastening**: PASS - Stacked stone courses are seated 8-20 mm into each other; only the ornamental scrolls lack an integrated root (F02).
- **load_path**: PASS - Jewel -> roof -> firebox walls -> chudai -> shaft -> lotus -> base is a continuous compression path in both sections.
- **stability**: PASS - Centred COM at z 0.611 m with a 227 mm margin on a 516 x 454 mm base.
- **material_grain_direction**: N/A - Carved stone.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Kiso base with recessed kozama panels | PASS |
| P02 | Base lotus petals | PASS |
| P03 | Sao shaft with bands | PASS |
| P04 | Chudai lotus | PASS |
| P05 | Chudai slab | PASS |
| P06 | Firebox with arch, sun and moon openings | PASS |
| P07 | Candle dish, candle and flame | PASS |
| P08 | Kasa roof | PASS |
| P09 | Warabite corner scrolls (x6) | FAIL |
| P10 | Hoju jewel | PASS |
| P11 | Granite material (all stone parts) | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Kiso base <-> ground | grounding | PASS | Flat hexagonal underside at z = 0. |
| J02 | Base lotus <-> kiso base | stacked seat | PASS | 9 mm overlap. |
| J03 | Shaft <-> base lotus | tenon | PASS | 13 mm overlap. |
| J04 | Shaft <-> chudai lotus | tenon | PASS | 14 mm overlap. |
| J05 | Chudai lotus <-> chudai slab | stacked seat | PASS | 12 mm overlap; clean contact line in Macro 2. |
| J06 | Firebox <-> chudai slab | stacked seat | PASS | 8 mm overlap; real hollow interior with wall thickness in section. |
| J07 | Roof <-> firebox | stacked seat | PASS | 8 mm overlap. |
| J08 | Hoju jewel <-> roof apex | tenon | PASS | 20 mm overlap. |
| J09 | Warabite scrolls <-> roof corners | carved in one piece | FAIL | Separate tubes laid on the roof with blunt tail ends exposed in Macro 4. |
| J10 | Candle dish and candle <-> firebox floor | resting | PASS | Dish seated in the floor, candle and flame stacked on it. |

### Findings

- **F01 [S2]** — `All stone surfaces - 04 Macros 1-4, 01 hero, 06`
  - *Observed*: At macro distance every stone part is an almost uniform warm grey with only soft faint smudges; no mica or feldspar speckle, tool marks or roughness variation are visible despite a 2048 px atlas.
  - *Impact*: The granite named in the metadata is not readable, so the lantern looks like clay or matte plastic at VR inspection distance.
  - *Fix*: Add crisp multi-scale granite speckle (dark mica, pale feldspar, grey quartz) to albedo and roughness, subtle bush-hammered height on flat faces, and restrained lichen or water staining only on upward ledges and the roof.
- **F02 [S2]** — `Warabite corner scrolls - 04 Macro 4, 01 hero, 02 Front/Left`
  - *Observed*: Each scroll is a separate constant-diameter tube laid on the roof corner. Its blunt cut tail end is exposed on the roof face at two corners, it does not blend into the hip ridge, the tube is visibly faceted, and the scroll facing the camera reads as an upright thumb-like nub.
  - *Impact*: The most ornate part of the silhouette looks like a worm glued onto the roof instead of being carved from its corner.
  - *Fix*: Grow each scroll from the hip ridge with a tapered root merged into the roof mesh, taper it along the curl, use rounder cross-sections with more segments in the curl, close it in a spiral tip, and leave no exposed end caps.
- **F03 [S3]** — `Kozama panels on the base - 04 Macro 1`
  - *Observed*: The panels are real recesses, but their cusped outlines are coarse straight-segment polygons.
  - *Impact*: Slightly crude at close range; recognition and structure are unaffected.
  - *Fix*: Add points along each cusp so the lobes read as smooth arcs.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=4`
- **Blind Identification**: A tall hexagonal Japanese stone lantern in speckled grey granite: stepped base, round banded post, wide platform, firebox with an arched window and a crescent moon, curved roof with curled corners, and an onion-shaped jewel on top. Its purpose as a garden or shrine light was clear at once.
- **Summary**: Both round 1 S2 findings are fixed: the surface now reads as speckled granite, and the corner scrolls grow out of the roof mesh with tapered roots and no exposed ends. Structure, real openings, normals and LOD1 are sound, and the four remaining notes are optional polish.

### Structural Review

- **fastening**: PASS - Every stone course is seated 8 to 20 mm into the next, and the scrolls are part of the roof.
- **load_path**: PASS - Jewel -> roof -> firebox walls -> platform -> shaft -> lotus -> base is continuous in both sections.
- **stability**: PASS - The centre of mass is centred at z = 0.605 m, with a 227 mm stability margin.
- **material_grain_direction**: N/A - Carved stone.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | toro_kiso_base with recessed panels | PASS |
| P02 | toro_kiso_lotus | PASS |
| P03 | toro_sao_shaft with bands | PASS |
| P04 | toro_chudai_lotus | PASS |
| P05 | toro_chudai_slab | PASS |
| P06 | toro_hibukuro_firebox with arch, sun and moon openings | PASS |
| P07 | toro_candle_dish, toro_candle and toro_candle_flame | PASS |
| P08 | toro_kasa_roof with warabite corner scrolls | PASS |
| P09 | toro_hoju_jewel | PASS |
| P10 | Granite material (all stone parts) | PASS |
| P11 | LOD1 re-import | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | toro_kiso_base <-> ground | grounding | PASS | Flat hexagonal underside at z = 0, with a clean contact line in Macro 1. |
| J02 | toro_kiso_lotus <-> toro_kiso_base | stacked seat | PASS | 9 mm overlap. |
| J03 | toro_sao_shaft <-> toro_kiso_lotus | tenon | PASS | 13 mm overlap. |
| J04 | toro_sao_shaft <-> toro_chudai_lotus | tenon | PASS | 11 mm overlap. |
| J05 | toro_chudai_lotus <-> toro_chudai_slab | stacked seat | PASS | 12 mm overlap, with no gap in Macro 2. |
| J06 | toro_hibukuro_firebox <-> toro_chudai_slab | stacked seat | PASS | 8 mm overlap. The section shows a hollow firebox with real wall thickness. |
| J07 | toro_kasa_roof <-> toro_hibukuro_firebox | stacked seat | PASS | 8 mm overlap. |
| J08 | toro_hoju_jewel <-> toro_kasa_roof | tenon | PASS | 20 mm overlap. |
| J09 | Warabite scrolls <-> roof corners | carved in one piece | PASS | The scrolls are now part of the roof mesh, with tapered roots, spiral tips and no exposed cut ends. This fixes round 1 F02. |
| J10 | toro_candle_dish and toro_candle <-> firebox floor | resting | PASS | The dish seats 7 mm into the platform top, the candle 7 mm into the dish, and the flame 4 mm into the candle. |

### Findings

- **F01 [S3]** — `Side faces of toro_kiso_base and the lotus petals (01, 02, 04 Macros 1 and 2)`
  - *Observed*: The recessed base panels named in the metadata can barely be seen. Macro 1 shows only a few faint lines that look like scratches. The strong speckle also hides much of the petal relief that is clear in the clay view.
  - *Impact*: Some carved detail is lost, but recognition, structure and silhouette are unaffected.
  - *Fix*: Optional: darken the recess edges, make the panels slightly deeper, and use smaller or lower-contrast speckle.
- **F02 [S3]** — `Granite texture on the slab edge and petals (04 Macro 2), firebox (04 Macro 3) and roof near the scrolls (04 Macro 4)`
  - *Observed*: The grains stretch into streaks on sloping and bevelled faces, and their edges look stair-stepped on the firebox. The UV checker shows no severe stretch.
  - *Impact*: The stone still reads clearly as granite, but the texture is noticeable at very close range.
  - *Fix*: Optional: use the same speckle scale in every direction, and give the firebox and roof more texture space.
- **F03 [S3]** — `toro_candle and toro_candle_flame (02 Front and Back, 04 Macro 3)`
  - *Observed*: The candle body looks as bright as the flame and shows no shading, so the two merge into one flat cream shape.
  - *Impact*: The candle looks simplified when viewed through the arch.
  - *Fix*: Optional: limit the glow to the flame and the top few millimetres of wax.
- **F04 [S3]** — `Outline of toro_chudai_lotus and the shaft band (04 Macro 2), roof eave (04 Macro 4)`
  - *Observed*: The curves are made of a few straight segments with visible corners at close range.
  - *Impact*: Slightly low-poly up close; the wide views look smooth.
  - *Fix*: Optional: add a few profile points there and take the triangles from toro_hoju_jewel, which uses 958.
