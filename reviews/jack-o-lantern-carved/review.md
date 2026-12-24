# Independent Adversarial 3D Review — `jack-o-lantern-carved`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=5`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=4`, `S3=2`
- **Blind Identification**: A carved Halloween pumpkin lantern (jack-o'-lantern): ribbed orange body, triangular eyes and nose, a zig-zag grin with a warm inner glow, a separately cut lid with a locating notch, and a curved ridged stem. The purpose was obvious at once. The light source itself could not be identified from this angle.
- **Summary**: REJECT: the through-cuts, thick shell, seated candle and matching exports are sound, but four S2 defects remain: a flesh-colour leak beside the nose, stair-stepped texture edges, a polygonal body outline, and a candle that reads as a flat card. Fix the UV seams and masks on the cut edges, add outer rings within the 5000-triangle budget, and shape the glow so the candle and cavity are readable from the front.

### Structural Review

- **fastening**: PASS - The lid is a removable tapered plug keyed by a notch, and the stem is embedded in the lid. No separate fasteners are expected.
- **load_path**: PASS - Lid and stem rest on the opening edge, which is carried by a thick shell down to the ground. The candle stands on the inner floor.
- **stability**: PASS - Centre of mass at z=0.119 m close to the axis, reported margin 0.0448 m.
- **material_grain_direction**: PASS - Stem flutes and fibre bands broadly follow the length of the stem, although the bands are poorly resolved (F02).

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | pumpkin_shell body form and outline (see F03) | FAIL |
| P02 | pumpkin_shell carved openings (real through-cuts, but texture edges fail, see F01 and F02) | FAIL |
| P03 | pumpkin_lid | PASS |
| P04 | pumpkin_stem (stepped colour bands, see F02) | FAIL |
| P05 | candle_wax with candle_run_a and candle_run_b (see F04) | FAIL |
| P06 | candle_wick | PASS |
| P07 | candle_flame | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | pumpkin_shell <-> ground | grounding | PASS | Bounding box starts at z=0.000. Macro 4 shows the rib lobes on the floor with a contact shadow. |
| J02 | pumpkin_lid <-> pumpkin_shell | tapered plug seat with notch key | PASS | Both section panels show a tapered plug with the kerf open at the top and orange continuing below it. The seat is only a few pixels tall, so a closer crop is requested in F05. |
| J03 | pumpkin_stem <-> pumpkin_lid | socket | PASS | Stem starts at z=0.207, below the lid top at 0.2258, and Macro 2 shows no outer gap. Small dark wedges beside the stem foot in the sections are hidden from outside. |
| J04 | candle_wax <-> pumpkin_shell inner floor | seating | PASS | Candle bottom at z=0.0225 meets the inner floor in both panels. The thin dark line in the left panel is at the limit of image resolution. |
| J05 | candle_wick <-> candle_wax | embedded wick | PASS | Wick starts at z=0.0643, below the wax rim at 0.0755. |
| J06 | candle_flame <-> candle_wick | flame on wick | PASS | Flame base z=0.0738 overlaps the wick tip at z=0.0805. |
| J07 | candle_run_a / candle_run_b <-> candle_wax | fused drip | PASS | Drip bounds overlap the candle side and no floating drip is visible. |

### Findings

- **F01 [S2]** — `Outer skin at the viewer's upper-left edge of the nose: Macro 1, also visible in the Front view and the hero`
  - *Observed*: A jagged pale-yellow sliver lies on the orange skin outside the nose cut. It measures roughly 25 x 30 px in Macro 1, about 6-7 mm using the 26 mm nose width as scale. No matching cut is visible in the clay view, so this is flesh or glow colour leaking onto skin faces, not carved geometry.
  - *Impact*: It sits at the centre of the face, the focal point of the prop, and is noticeable even in the hero image. It reads as a texture bug.
  - *Fix*: Assign the flesh and emission masks from the actual cut-wall faces, not from a position or depth threshold. Check the triangles beside the nose cut for a wrongly assigned face or overlapping UVs, then re-bake albedo and emission with skin and flesh in separate islands and at least 8 px of margin. Confirm in Macro 1.
- **F02 [S2]** — `Edges of the viewer's right eye, the nose and the right end of the mouth in Macros 1 and 3, plus the colour bands on pumpkin_stem in Macro 2`
  - *Observed*: The skin-to-flesh transition has a stair-stepped pale or olive fringe along both sides of the right eye, the lower right of the nose and the right corner of the mouth, while other cut edges are clean. The dark bands on the stem also have saw-tooth borders.
  - *Impact*: This is a 28 cm prop that will be viewed at arm's length, and the cut edges are its key craft detail. The stepping looks like a low-resolution mask instead of a knife cut, and the stem reads closer to stencilled wood grain than to dry pumpkin fibre.
  - *Fix*: Place UV seams exactly on every cut edge so skin and flesh are separate islands and the transition is a mesh edge, with at least 8 px of dilation. Raise texel density on the face or bake at 2048 and downsample with anti-aliasing. Replace the hard-threshold stem bands with soft fibre streaks that follow the flutes.
- **F03 [S2]** — `Outer contour of pumpkin_shell: left edge of Macro 1, lower left and right of Macro 4, and all four elevations`
  - *Observed*: The body outline is built from obvious straight chords with corners. The left contour in Macro 1 shows about seven chords, the longest around 130 px or roughly 30 mm. Smooth shading hides the facets inside the form but not at the outline.
  - *Impact*: The rounded body is the main silhouette, and its corners are visible even in the elevation views, so the pumpkin reads as low-poly at grabbing distance.
  - *Fix*: Add vertical rings to the outer skin, concentrated at the widest part and the shoulders, aiming for no more than about 8 degrees of turn per segment. Pay for them by simplifying the inner cavity, which is only seen through the openings, and by cleaning up the triangle fans around the cuts. Stay within 5000 triangles (now 4816).
- **F04 [S2]** — `candle_wax and inner cavity seen through the mouth and eyes: Macro 3, Macro 1 and hero`
  - *Observed*: In Macro 3 the candle appears as an evenly lit cream polygon with hard vertical sides, almost no cylindrical shading, and no visible rim, wick or flame. The cavity wall is a near-uniform orange-yellow, so the eyes in the hero look like flat yellow shapes. Clay and section views prove that the openings, cavity and wall thickness are real.
  - *Impact*: Good modelling is lost from the viewer's side. The candle cannot be recognised through the mouth, and real openings look like painted decals.
  - *Fix*: Make the emission fall off with distance from the flame, strongest at flame height and fading toward the top, bottom and back of the cavity. Limit wax emission to a soft glow in the top 10-15 mm so normal shading describes the cylinder. Adjust the candle height so the flame is visible through the mouth or an eye from the front.
- **F05 [S3]** — `pumpkin_lid seam in Macro 2 and lid seat in 05_cross_section.png`
  - *Observed*: The seam is a near-uniform glowing line of roughly 2-3 mm around the whole lid. The seat below the kerf is only a few pixels tall in the section, so the contact cannot be measured.
  - *Impact*: The even kerf makes the lid look as if it hovers in its opening, and the seat had to be judged at the limit of image resolution.
  - *Fix*: Vary the kerf width and let it nearly close at a few points. Add a magnified section of the lid edge and stem foot.
- **F06 [S3]** — `pumpkin_shell skin in Macros 1 and 4`
  - *Observed*: The skin is a smooth, nearly single-tone orange with a soft gradient and no pores, freckles or small scuffs.
  - *Impact*: It still reads as a pumpkin, but looks slightly waxy at close range.
  - *Fix*: Add fine speckling and slight roughness variation while keeping the skin clean.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=5`
- **Blind Identification**: A carved Halloween pumpkin lantern (jack-o'-lantern): ribbed orange body with fine speckles, triangular eyes and nose, a zig-zag grin lit warmly from inside, a separately cut lid with a locating notch, and a curved fluted stem. The purpose was obvious at once. From the hero angle only the glow is visible, not the candle itself.
- **Summary**: PASS: all four R1 S2 findings are resolved - the colour leak by the nose is gone, cut edges and stem fibres are clean, the body outline is smooth in every elevation, and the flame, wick and wax rim are visible through the mouth. No new S0-S2 defect was found; five optional S3 items remain, led by the flat white, angular flame.

### Structural Review

- **fastening**: PASS - The lid is a removable tapered plug keyed by a notch tab, and the stem foot is embedded in the lid. No separate fasteners are expected.
- **load_path**: PASS - Lid and stem rest in the tapered opening, carried by a thick shell down to the rib lobes on the ground. The candle stands on the inner floor.
- **stability**: PASS - Centre of mass at z=0.120 m, about 0.5 mm from the axis, with a 44.0 mm margin.
- **material_grain_direction**: PASS - Stem fibres follow the twisted flutes.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | pumpkin_shell body form and outline (R1 F03 resolved: smooth in all elevations, only slight corners at macro range) | PASS |
| P02 | pumpkin_shell carved openings (real through-cuts; R1 F01 and F02 resolved: no colour leak by the nose, clean cut edges) | PASS |
| P03 | pumpkin_lid | PASS |
| P04 | pumpkin_stem (R1 F02 resolved: soft fibre streaks along the flutes) | PASS |
| P05 | candle_wax with candle_run_a and candle_run_b (R1 F04 resolved: rim, wick and flame visible through the mouth) | PASS |
| P06 | candle_wick | PASS |
| P07 | candle_flame (optional polish in F01) | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | pumpkin_shell <-> ground | grounding | PASS | Bounding box starts at z=0.000. Macro 4 shows the rib lobes on the floor with a contact shadow. |
| J02 | pumpkin_lid <-> pumpkin_shell | tapered plug seat with notch key | PASS | Both sections show a plug that is wider at the top than at the bottom, so the lid cannot drop through. The notch tab is real geometry in Macro 2. The seat is only a few pixels tall in the section (see F05). |
| J03 | pumpkin_stem <-> pumpkin_lid | socket | PASS | Stem starts at z=0.2112, inside the lid's height range (0.1985-0.2275), and Macro 2 shows no outer gap at the stem foot. |
| J04 | candle_wax <-> pumpkin_shell inner floor | seating | PASS | Candle bottom at z=0.0225 meets the inner floor in both section panels. |
| J05 | candle_wick <-> candle_wax | embedded wick | PASS | Wick starts at z=0.0413, 11.2 mm below the wax rim at 0.0525, and rises from inside the melted well. |
| J06 | candle_flame <-> candle_wick | flame on wick | PASS | Flame base z=0.0548 overlaps the wick tip at z=0.0585 by 3.7 mm; the join is visible in Macro 3. |
| J07 | candle_run_a / candle_run_b <-> candle_wax | fused drip | PASS | Drip bounds overlap the front side of the candle and no floating drip is visible. |

### Findings

- **F01 [S3]** — `candle_flame - Macro 3 and Front view`
  - *Observed*: The flame is flat white with no colour gradient, and its outline in Macro 3 is angular, with roughly eight visible corners.
  - *Impact*: It is recognisable as a flame on a wick, but looks like a paper cut-out at close range in the middle of the mouth.
  - *Fix*: Optional: shade the emission from pale yellow at the core to orange at the tip and edge, and add a ring or two at the shoulder. 76 triangles are free under the 5000 limit.
- **F02 [S3]** — `candle_wax - Macro 1 and Macro 3`
  - *Observed*: The wax is close in brightness and hue to the cavity wall behind it, so the rim has little contrast. In Macro 1 the visible part reads as a pale block beside the wick.
  - *Impact*: The candle is identified mainly by its flame and wick rather than by the wax.
  - *Fix*: Optional: lower the wax emission slightly, or darken the cavity wall directly behind the candle.
- **F03 [S3]** — `pumpkin_shell skin - Macros 1 to 4`
  - *Observed*: The new speckles are soft yellow-green dots of similar size, spread evenly over the skin.
  - *Impact*: They break up the flat orange noted in R1 F06, but look slightly blurry and stamped at close range.
  - *Fix*: Optional: vary the size and density, cluster the speckles toward the shoulders and rib crests, and sharpen the smallest ones.
- **F04 [S3]** — `LOD1 - 06 re-import`
  - *Observed*: The rib valleys appear as thinner, darker lines than in the FBX and GLB renders.
  - *Impact*: Slight shading change at the LOD switch. The outline, openings and materials match.
  - *Fix*: Optional: transfer the LOD0 normals to LOD1, or keep one more edge loop beside each valley.
- **F05 [S3]** — `pumpkin_lid seat and pumpkin_stem foot - 05_cross_section.png`
  - *Observed*: The lid seat is still only a few pixels tall, and small dark wedges remain beside the stem foot in the right section. The magnified section requested in R1 F05 was not added.
  - *Impact*: Both contacts were judged at the limit of image resolution. This is a limit of the evidence; no outer gap is visible in Macro 2.
  - *Fix*: Optional: add a magnified section of the lid edge and stem foot.
