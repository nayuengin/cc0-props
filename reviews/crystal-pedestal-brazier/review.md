# Independent Adversarial 3D Review — `crystal-pedestal-brazier`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=3`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=3`
- **Blind Identification**: A fantasy stone pedestal: stepped octagonal plinth, fluted shaft with glowing cyan runes, and a flared capital carrying a cluster of glowing cyan crystals held by thin iron claws. It reads as a magic crystal stand or light source for a temple or dungeon. The white edge lines on the crystals already looked jagged at this distance.
- **Summary**: The construction is strong: seated stone stages, bolted claws, real rune channels, clean normals and matching exports. It is rejected on one point, the pixelated stair-stepped edge lines on the crystals, which are the focal point of the prop and are visible even in the hero view.

### Structural Review

- **fastening**: PASS - Claw plates are bolted into the slab, and the stone stages are seated into each other.
- **load_path**: PASS - Crystals to matrix, capital, shaft, base and ground is continuous in both sections.
- **stability**: PASS - Centre of mass is centred with a 229 mm margin.
- **material_grain_direction**: N/A - No wood parts.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Pedestal_Base | PASS |
| P02 | Pedestal_Shaft | PASS |
| P03 | Pedestal_Rune_Inlay | PASS |
| P04 | Pedestal_Capital | PASS |
| P05 | Pedestal_Matrix | PASS |
| P06 | Pedestal_Crystal_Main | FAIL |
| P07 | Pedestal_Crystal_0 to Pedestal_Crystal_7 | FAIL |
| P08 | Pedestal_Claw_0 to Pedestal_Claw_3 | PASS |
| P09 | Pedestal_Claw_Plate_0 to Pedestal_Claw_Plate_3 | PASS |
| P10 | Pedestal_Claw_Bolts | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Pedestal_Base <-> ground | grounding | PASS | Flat underside at z=0.000; continuous contact line in Macro 1. |
| J02 | Pedestal_Shaft <-> Pedestal_Base | tenon seat | PASS | 12 mm bbox overlap (shaft foot 0.195, base top 0.207). |
| J03 | Pedestal_Capital <-> Pedestal_Shaft | tenon seat | PASS | 12 mm bbox overlap (capital underside 0.618, shaft top 0.630). |
| J04 | Pedestal_Rune_Inlay <-> shaft channels | inlay in cut channels | PASS | Real recessed channels with side walls in Macro 2, not painted marks. |
| J05 | Pedestal_Matrix <-> Pedestal_Capital socket | seated in recess | PASS | Matrix reaches 19.5 mm below the slab top. |
| J06 | Crystals <-> Pedestal_Matrix | rooted in matrix rock | PASS | All crystal roots start between z=0.721 and 0.731, inside the matrix height range. |
| J07 | Claws <-> plates <-> Pedestal_Capital | forged foot on bolted plate | PASS | Claws pass through the plates and 4 mm into the slab. |
| J08 | Pedestal_Claw_Bolts <-> Pedestal_Capital | fastener | PASS | Bolts reach 18.4 mm below the slab top; anchors visible in the right section. |
| J09 | Claw tips <-> Pedestal_Crystal_Main | light retaining contact | PASS | Tips meet the crystal faces in Macro 4. The crystal is carried by the matrix, so this is not the main support. See F04. |

### Findings

- **F01 [S2]** — `Pedestal_Crystal_Main and Pedestal_Crystal_0 to 7 - 01 hero, 04 Macro 4`
  - *Observed*: The white edge lines on the crystals are stair-stepped and jump sideways along the edges. The effect is severe in Macro 4 and already visible in the hero. The checker squares on the main crystal are also large, which points to low texel density there. The faces between the lines are flat, opaque cyan.
  - *Impact*: The crystals are the focal point and the light source of the prop, and up close they look like a low-resolution pixelated texture. This fails close-up inspection.
  - *Fix*: Stop baking the edge lines as a mask at texel resolution. Map the existing bevel faces to a plain edge-colour swatch so the lines follow the geometry exactly, or give the crystal islands at least twice their current texel density. Add a soft root-to-tip gradient so the faces do not look flat. Only 102 triangles are free under the 5000 limit, and the swatch approach needs none.
- **F02 [S3]** — `Pedestal_Rune_Inlay, right-hand panel - 01 hero`
  - *Observed*: The glowing strokes sit deep in narrow channels, so from an oblique angle the diamonds break up into separate dashes.
  - *Impact*: The rune is clear from the front but hard to read from the three-quarter view.
  - *Fix*: Optional: raise the inlay so the recess is about 1-2 mm deep, or widen the channels.
- **F03 [S3]** — `Stone surfaces - Macro 1 and Macro 2`
  - *Observed*: The stone is a smooth, nearly uniform taupe with faint mottling. meta.json calls it granite, but no mineral grain is visible, and the small chips read as dark specks at distance.
  - *Impact*: It still reads as stone and is distinct from the iron and crystal, but it is plain at close range.
  - *Fix*: Optional: add fine granite speckle to albedo and roughness, and make a few chips larger and less regular.
- **F04 [S3]** — `Claw tips - Macro 4`
  - *Observed*: The claws end in blunt rounded tips that only touch the crystal faces, although the description calls them talons.
  - *Impact*: The grip looks weak up close.
  - *Fix*: Optional: taper the tips to a point and let them hook slightly over a crystal edge.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=3`
- **Blind Identification**: A fantasy stone pedestal: stepped octagonal plinth, fluted shaft with glowing cyan runes, and a flared capital carrying a cluster of glowing cyan crystals held by four thin iron claws. It reads as a magic light source or altar stand for a temple or dungeon.
- **Summary**: PASS: the stair-stepped crystal edge lines that caused the round 1 rejection are gone, and the lines are now straight and sharp in both the hero view and Macro 4. Joints, grounding, normals and exports hold up, and the three remaining points are optional polish.

### Structural Review

- **fastening**: PASS - Claw plates are bolted into the slab, and the stone stages are seated into each other.
- **load_path**: PASS - Crystals to matrix, capital, shaft, base and ground is continuous in both sections.
- **stability**: PASS - Centre of mass is centred with a 229 mm margin.
- **material_grain_direction**: N/A - No wood parts.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Pedestal_Base | PASS |
| P02 | Pedestal_Shaft | PASS |
| P03 | Pedestal_Rune_Inlay | PASS |
| P04 | Pedestal_Capital | PASS |
| P05 | Pedestal_Matrix | PASS |
| P06 | Pedestal_Crystal_Main | PASS |
| P07 | Pedestal_Crystal_0 to Pedestal_Crystal_7 | PASS |
| P08 | Pedestal_Claw_0 to Pedestal_Claw_3 | PASS |
| P09 | Pedestal_Claw_Plate_0 to Pedestal_Claw_Plate_3 | PASS |
| P10 | Pedestal_Claw_Bolts | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Pedestal_Base <-> ground | grounding | PASS | Flat underside at z=0.000; continuous contact line in Macro 1. |
| J02 | Pedestal_Shaft <-> Pedestal_Base | tenon seat | PASS | 12 mm overlap (shaft foot 0.195, base top 0.207). |
| J03 | Pedestal_Capital <-> Pedestal_Shaft | tenon seat | PASS | 12 mm overlap (capital underside 0.618, shaft top 0.630). |
| J04 | Pedestal_Rune_Inlay <-> shaft channels | inlay in cut channels | PASS | The wireframe shows the rune outlines cut into the shaft, so they are not painted. The strokes now also read clearly in the three-quarter hero view, which resolves round 1 F02. |
| J05 | Pedestal_Matrix <-> Pedestal_Capital socket | seated in recess | PASS | Matrix reaches 19.5 mm below the slab top; the socket wall is visible beside it in Macro 3. |
| J06 | Crystals <-> Pedestal_Matrix | rooted in matrix rock | PASS | All crystal roots start between z=0.721 and 0.731, inside the matrix. The dark area under the main crystal in 05-left matches this overlap, so I read it as a section-fill artefact. |
| J07 | Claws <-> plates <-> Pedestal_Capital | forged foot on bolted plate | PASS | Claws pass through the plates and 4 mm into the slab; plates are set 1.9 mm into the slab. |
| J08 | Pedestal_Claw_Bolts <-> Pedestal_Capital | fastener | PASS | Bolts reach 18.4 mm below the slab top; two square heads per plate are visible in Macro 3. |
| J09 | Claw tips <-> Pedestal_Crystal_Main | light retaining contact | PASS | The tips are slimmer than in round 1 and meet the crystal in Macro 4, one of them over an edge. The matrix carries the weight of the crystal. |

### Findings

- **F01 [S3]** — `Stone surfaces - 04 Macro 1, Macro 2 and Macro 3`
  - *Observed*: The stone is still a smooth, nearly uniform grey-brown with faint mottling. No mineral grain is visible, although both descriptions say granite. Unchanged since round 1 (F03).
  - *Impact*: It reads as stone and is clearly distinct from the iron and crystal, but it covers most of the prop and looks plain at close range.
  - *Fix*: Optional: add fine light and dark speckle to albedo and roughness, or drop the word granite from the descriptions.
- **F02 [S3]** — `Pedestal_Claw_0 to Pedestal_Claw_3, upper bend - 04 Macro 4`
  - *Observed*: The curve of each claw is made of short straight runs with visible corners.
  - *Impact*: It looks smooth in the hero view. Up close it is slightly low-poly, though on forged iron it can pass as hammer work.
  - *Fix*: Optional: add one more ring per claw at the tightest part of the bend. That costs about 64 triangles in total, and 102 are free under the 5000 limit.
- **F03 [S3]** — `LOD1 - 06 and metrics.json`
  - *Observed*: LOD1 has 3864 tris against 4898, a saving of 21 percent. Shape, claws, runes and materials match.
  - *Impact*: It is a valid LOD but brings little performance benefit at distance.
  - *Fix*: Optional: aim for about 50 percent by simplifying the flutes and plinth mouldings first, keeping claws, runes and crystal outlines.
