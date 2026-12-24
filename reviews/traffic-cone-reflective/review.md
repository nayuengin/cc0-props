# Independent Adversarial 3D Review — `traffic-cone-reflective`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=4`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=2`, `S2=1`, `S3=2`
- **Blind Identification**: An orange traffic safety cone with two white collars, an open top and a heavy black rubber base. Object and use were obvious. Even at this distance the orange foot looked ragged where it meets the black base.
- **Summary**: The cone is instantly recognisable, truly hollow, grounded and very stable. It is rejected because the foot and base cut through each other along a ragged seam, the LOD1 band is broken by orange spikes, and the reflective bands look like plain white paint.

### Structural Review

- **fastening**: FAIL - The cone is captured by the base, but the foot and seat surfaces cut through each other instead of meeting at a clean seat (F01).
- **load_path**: PASS - Hollow shell to base to four corner pads to ground is continuous in both sections, with real wall thickness.
- **stability**: PASS - Centre of mass is centred with a 178 mm margin.
- **material_grain_direction**: N/A - No wood parts.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | rubber_base | PASS |
| P02 | orange_cone | FAIL |
| P03 | lower_band | FAIL |
| P04 | upper_band | FAIL |
| P05 | pad_fr + pad_fl + pad_br + pad_bl | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | corner pads <-> ground | grounding | PASS | All four pads at z=0.000; contact visible in Macro 1. |
| J02 | corner pads <-> rubber_base | embedded feet | PASS | 3 mm bbox overlap (pad top 0.007, base underside 0.004). |
| J03 | orange_cone foot <-> rubber_base lip | foot captured in a moulded seat | FAIL | Held in height (foot at 0.007, lip top at 0.043), but the visible seam is an irregular intersection line with uneven gaps. See F01. |
| J04 | lower_band <-> cone recess | band set in moulded recess | FAIL | Clean in LOD0; the orange body cuts through the band in LOD1. See F02. |
| J05 | upper_band <-> cone recess | band set in moulded recess | PASS | Clean in LOD0 and LOD1. |

### Findings

- **F01 [S1]** — `orange_cone foot to rubber_base lip - 01 hero, 02 Top view, 04 Macro 2`
  - *Observed*: The visible edge of the orange foot is not a ring. In the Top view it is an irregular, roughly eight-sided outline. In Macro 2 it is a kinked line, and the dark band between it and the lip varies clearly in width. In the hero, dark wedge gaps open at the left and right of the foot. The uneven corners suggest this edge is where the foot surface cuts through the base surface at a shallow angle, not a modelled edge.
  - *Impact*: Unintended penetration and uneven gaps at the one load-bearing joint, visible from the hero angle. Nearly coplanar surfaces like these may also flicker at distance in a real-time engine.
  - *Fix*: Give the cone foot and the base seat the same radial segment count and the same angular phase. Offset the seat so the full outer edge of the foot sits clear of it and either ends under the lip or leaves a constant 1-2 mm reveal. Only 48 triangles are free under the 2000 limit. Confirm a clean circular seam in the Top view and Macro 2.
- **F02 [S1]** — `LOD1 lower_band - 06 re-import`
  - *Observed*: In the LOD1 re-import, several orange spikes cut into the white lower band along its top and bottom edges. The FBX and GLB LOD0 re-imports are clean.
  - *Impact*: LOD1 is visibly broken on the most prominent marking of the prop, and the damage will pop in when the LOD switches.
  - *Fix*: Do not decimate the cone, recesses and bands blindly. Build LOD1 from the same generator with one lower radial count for the body and both bands together, or lock the band and recess edge loops during decimation. Then re-render 06.
- **F03 [S2]** — `lower_band and upper_band material - 01 hero, 02 all views, 04 Macro 4`
  - *Observed*: Both bands are flat matte light grey in every view, with no highlight, prism pattern or sheeting edge. metallic.png is only 334 bytes, which is consistent with a constant map.
  - *Impact*: Reflective is in the name of the prop, yet the bands cannot be told apart from white paint.
  - *Fix*: Add a fine honeycomb or prism cell pattern to the normal and roughness maps inside the band UVs, and lower the band roughness so it catches a clear highlight against the matte orange shell. Show the result in Macro 4.
- **F04 [S3]** — `Open top rim - Macro 3`
  - *Observed*: The wall thickness is real, but the rim shows visible polygon corners at close range.
  - *Impact*: Noticeable only when looking closely at the top.
  - *Fix*: Optional: soften the rim normals or add segments at the rim if the budget allows after F01.
- **F05 [S3]** — `orange_cone and rubber_base surfaces`
  - *Observed*: The orange shell and rubber are clean and uniform, with no mould line, grain or scuffs.
  - *Impact*: Acceptable as a new cone, but plain at close range.
  - *Fix*: Optional: add light scuffing where cones really wear, at the base edges and along the stacking contact line.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=4`
- **Blind Identification**: An orange traffic safety cone with two light grey honeycomb reflective collars, an open top and a heavy black square base. Object and use were obvious, and the orange foot meets the base in a clean ring. The task brief had already named the prop, so the test was not fully blind.
- **Summary**: All three blocking findings from round 1 are resolved: the foot meets the base in a clean ring, the LOD1 bands are intact, and the collars now show a prismatic honeycomb that catches the light. No S0, S1 or S2 defect was found, and the four remaining S3 items are optional polish.

### Structural Review

- **fastening**: PASS - The flared foot is captured under the base lip, and both collars sit on the shell without gaps.
- **load_path**: PASS - Load runs from the hollow shell through the foot and base into four corner pads, and the section shows real wall thickness.
- **stability**: PASS - The centre of mass is centred, with a 178 mm margin in metrics.json.
- **material_grain_direction**: N/A - No wood parts.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | rubber_base | PASS |
| P02 | orange_cone | PASS |
| P03 | lower_band | PASS |
| P04 | upper_band | PASS |
| P05 | pad_fr + pad_fl + pad_br + pad_bl | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | corner pads <-> ground | grounding | PASS | All four pads have their lowest point at z = 0.000 in metrics.json, and Macro 1 shows one pad meeting the floor. |
| J02 | corner pads <-> rubber_base | embedded feet | PASS | The pads reach 3 mm into the base (pad top 0.007, base underside 0.004). |
| J03 | orange_cone foot <-> rubber_base lip | foot captured in a moulded seat | PASS | Round 1 F01 is resolved. The seam is a clean ring in the Top view, and the dark strip beside it has an even width in Macro 2. The foot radius is 150.5 mm and the visible seam is at about 144 mm, so about 6 mm of the foot runs under the lip. |
| J04 | lower_band <-> orange_cone | raised collar seated on the shell | PASS | Round 1 F02 is resolved. The band edges are clean in the FBX, LOD1 and GLB re-imports. |
| J05 | upper_band <-> orange_cone | raised collar seated on the shell | PASS | The collar stands slightly proud of the shell in Macro 4 with no visible gap, and it is clean in LOD1. |

### Findings

- **F01 [S3]** — `Open top rim and foot edge: 04_closeup_joints Macro 2 and Macro 3`
  - *Observed*: Straight segments are visible along the rim and the foot edge at close range.
  - *Impact*: Noticeable only at macro distance. Both edges look round in the hero and multiview images.
  - *Fix*: Optional: add radial segments. The prop is at 1,936 of 2,000 triangles, so they would have to come from elsewhere in the model.
- **F02 [S3]** — `LOD1: 06_export_reimport_compare, metrics.json`
  - *Observed*: LOD1 keeps 1,506 of 1,936 triangles (77.8%). The shape, top opening and bands are intact in the one angle shown. The underside of LOD1 is not shown.
  - *Impact*: The distance model saves little rendering cost.
  - *Fix*: Aim for about half of the LOD0 count, using one lower segment count for the cone, base and bands together so that the seams stay aligned.
- **F03 [S3]** — `lower_band and upper_band pattern: 04_closeup_joints Macro 4`
  - *Observed*: The honeycomb cells are about 11 mm wide, estimated from the 67 mm band radius in metrics.json, and the bright glints have ragged edges.
  - *Impact*: Real prismatic sheeting has cells only a few millimetres wide, so the pattern looks oversized up close. It still reads clearly as reflective material, which resolves round 1 F03.
  - *Fix*: Optional: halve the cell size if the texture resolution can hold it.
- **F04 [S3]** — `orange_cone and rubber_base surfaces: 04_closeup_joints Macro 1 to Macro 3`
  - *Observed*: The orange shell and the rubber base are clean and uniform, with no mould line, grain or scuffs.
  - *Impact*: Acceptable for a new cone, but plain at close range.
  - *Fix*: Optional: add light scuffs where cones really wear, at the base corners and along the stacking contact line.
