# Independent Adversarial 3D Review — `alloy-wheel-tire`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=5`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=4`, `S3=3`
- **Blind Identification**: A passenger-car wheel: a black low-profile tire on a silver alloy rim with five pairs of spokes, five lug nuts, a centre cap and a brass valve stem. Recognised at once as a car part for a garage, workshop or tire shop.
- **Summary**: Rejected on four S2 findings: the wheel is visibly polygonal, the spokes meet the rim and hub without fillets, the back of the hub has no stud holes, and the shoulder lugs are unbevelled boxes. Exports, normals, grounding and the hollow tire section are sound, so the fixes are local and mostly a matter of moving triangles from hidden to visible surfaces.

### Structural Review

- **fastening**: FAIL - The five nuts sit in real recessed pockets, but the hub has no stud holes behind them (F03).
- **load_path**: PASS - The first section shows solid material from the hub through spoke and barrel to the bead, sidewall and tread.
- **stability**: PASS - The contact patch is flat at z=0, the centre of mass is above it, and the stability margin is 59 mm.
- **material_grain_direction**: N/A - Cast alloy, moulded rubber, brass and steel.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | tire_casing | FAIL |
| P02 | shoulder_lugs | FAIL |
| P03 | rim | FAIL |
| P04 | twin_spokes | FAIL |
| P05 | hub | FAIL |
| P06 | center_cap | PASS |
| P07 | lug_nuts | PASS |
| P08 | valve_grommet | PASS |
| P09 | valve_stem | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | tire_casing <-> ground | grounding | PASS | The tread has a flattened contact patch at z=0 and Macro 4 shows it resting on the floor. |
| J02 | tire_casing bead <-> rim flange | bead seat | PASS | The first section shows both beads closed onto the flanges around a real air cavity with solid sidewalls. |
| J03 | twin_spokes <-> rim | one-piece casting | FAIL | The spoke ends are embedded in the barrel, so there is no gap, but they meet it with a hard line and no fillet (F02). |
| J04 | twin_spokes <-> hub | one-piece casting | FAIL | Solid in section, but the spokes run into the side of a flat disc with a hard step (F02). |
| J05 | lug_nuts <-> hub | fastener | FAIL | The nuts sit about 7.5 mm below the hub face in real pockets, but there are no stud holes behind them (F03). The second section panel renders as a closed dark chamber and does not show the nut seats, so Macro 1 was used instead. |
| J06 | center_cap <-> hub bore | press fit | PASS | The cap is recessed in a chamfered bore with a narrow, believable shadow gap. |
| J07 | valve_grommet <-> rim | snap-in grommet | PASS | The stem passes through a rubber collar seated in the rim. There is a baked smudge around it (F07). |
| J08 | valve_stem <-> valve_grommet | sleeve | PASS | The brass stem starts inside the rubber sleeve and ends in a cap. Neither end floats. |
| J09 | shoulder_lugs <-> tire_casing | moulded tread | FAIL | The lugs are separate boxes laid over the casing with a visible ledge at the sidewall (F04). |

### Findings

- **F01 [S2]** — `Rim lip, bead circle and tread ring - 01 hero, 02 Back view, 04 Macro 2 and Macro 3`
  - *Observed*: The rim lip is a chain of straight chords with corners of about 10 degrees (Macro 2), and the tread ribs kink at the same interval (Macro 3). It shows without zooming in: the rear flange in the Back view and the rim edge in the hero both read as polygons. The counts in metrics.json (tire_casing 952 = 34 x 28 vertices, rim 306 = 34 x 9) point to only 34 segments around the wheel, so chords are about 43 mm on the rim and 59 mm on the tread.
  - *Impact*: A wheel is judged on its roundness. Visible faceting on the main silhouette is an S2 defect by itself.
  - *Fix*: Use at least 48 segments on the visible tread, sidewall and bead rings, and 64 on the rim lip if the budget allows. The model is already at 4962 of 5000 triangles, so take them from surfaces nobody sees: the fully modelled inside of the tire cavity (part of the 28-point casing profile) and the 858 triangles in the hub and centre cap.
- **F02 [S2]** — `Spoke ends at the rim barrel and at the hub - 04 Macro 2, 04 Macro 1 (left edge), 02 Front view`
  - *Observed*: Each spoke meets the barrel as a square-cut, chamfered bar with a knife-edge intersection line and no fillet. At the hub the spokes run into the side of a flat disc with a hard step. The section shows the metal is continuous, so this is a shape problem, not a gap.
  - *Impact*: A one-piece alloy wheel reads as ten bars pushed between a disc and a ring, which is the primitive look this gate rejects.
  - *Fix*: Add one loop about 20-25 mm before each spoke end and flare the end section (roughly 30-40 % wider and thicker) so the spoke blends into the barrel and the hub, or bridge the end loops into the rim and hub meshes.
- **F03 [S2]** — `Hub mounting face - 02 Back (+Y) view`
  - *Observed*: The back of the hub is a plain disc with a faint polygon in the middle. There are no stud holes behind the five lug nuts.
  - *Impact*: The nuts have nothing to thread onto, so the fastening does not make sense, and the blank face is in plain view whenever the wheel is seen from behind.
  - *Fix*: Cut five stud holes (about 14-16 mm across) into the rear mounting pad in line with the nut pockets, as through-holes or at least 10 mm deep, and give the centre bore a visible chamfered edge. Use real geometry, not dark paint.
- **F04 [S2]** — `Tread shoulder lugs - 04 Macro 3 and Macro 4`
  - *Observed*: The 68 shoulder lugs are bare 8-vertex boxes (544 vertices and 816 triangles in metrics.json) laid over the casing. Their edges are razor sharp, their tops are flat instead of following the tread radius, and each one ends in a hard ledge above the sidewall.
  - *Impact*: The tread reads as tiles stuck onto the tire instead of grooves moulded into the rubber, and the flat tops add to the polygonal outline.
  - *Fix*: Form the lateral grooves in the casing itself, or bevel the exposed block edges by 1.5-2 mm, curve the tops to the tread radius and sink the outer ends flush with the sidewall.
- **F05 [S3]** — `LOD1 tread - 06 middle panel`
  - *Observed*: LOD1 keeps every opening, all spokes and the valve, but the decimation lands on the tread: the shoulder lugs turn into uneven wedges and the right-hand outline becomes ragged.
  - *Impact*: The silhouette is rougher than it needs to be for a 29 % reduction (4962 to 3508 triangles).
  - *Fix*: Protect the outer tread and rim rings when building LOD1, and remove tire cavity, nut and cap detail first.
- **F06 [S3]** — `Tire sidewall - 01 hero, 04 Macro 4`
  - *Observed*: The sidewall is completely smooth, with no bead rib, rim-protector line or size marking.
  - *Impact*: One of the largest surfaces in the hero view has nothing to look at up close.
  - *Fix*: Add one or two raised concentric ribs and a fictional, brand-free size marking in the normal map.
- **F07 [S3]** — `Rim around the valve grommet - 04 Macro 2`
  - *Observed*: A blurry black and brown smudge is baked onto the rim around the base of the grommet.
  - *Impact*: It looks like a stain on otherwise clean metal at close range.
  - *Fix*: Lower the baked occlusion there, and check that rubber and brass colours do not bleed into the rim's texture island.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=5`
- **Blind Identification**: A passenger-car wheel: a black low-profile tire on a silver alloy rim with five pairs of spokes, five lug nuts in deep pockets, a round centre cap and a small brass valve stem. Recognised at once as a car part for a garage, workshop or tire shop.
- **Summary**: PASS: all four round 1 S2 findings are fixed - the wheel reads as round at normal distance, the spokes flare into rim and hub, the hub has real stud holes, and the tread grooves are cut into the casing itself. Normals, grounding and exports are sound, and the five remaining S3 notes are optional, the most useful being a cleaner LOD1 tread and longer spoke flares.

### Structural Review

- **fastening**: PASS - Five nuts sit in recessed pockets with real stud holes behind them.
- **load_path**: PASS - The first section shows solid material from the hub through spoke and barrel to the bead, sidewall and tread.
- **stability**: PASS - The contact patch is flat at z=0, the centre of mass is above it, and the stability margin is 62 mm.
- **material_grain_direction**: N/A - Cast alloy, moulded rubber, brass and steel.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | tire_casing (tread, shoulder grooves and sidewall) | PASS |
| P02 | rim | PASS |
| P03 | twin_spokes | PASS |
| P04 | hub (nut pockets, stud holes and centre bore) | PASS |
| P05 | center_cap | PASS |
| P06 | lug_nuts | PASS |
| P07 | valve_grommet | PASS |
| P08 | valve_stem | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | tire_casing <-> ground | grounding | PASS | The bounding box starts at z=0.000, the tread is flattened at the bottom in the Front view, and Macro 4 shows it resting on the floor without a gap. |
| J02 | tire_casing bead <-> rim flange | bead seat | PASS | The first section shows the casing closed onto the rim on both sides of a real air cavity. No gap is visible along the flange in Macro 2. |
| J03 | twin_spokes <-> rim | one-piece casting | PASS | The first section shows continuous metal from spoke to barrel. The spoke ends now flare where they meet the barrel, but only over a few millimetres (F02). |
| J04 | twin_spokes <-> hub | one-piece casting | PASS | Solid in section. The spoke faces now run almost level into the hub, and only a thin line marks the hub edge in Macro 1 (F02). |
| J05 | lug_nuts <-> hub | fastener | PASS | The nut faces sit 7.5 mm below the hub face. The hub is a closed mesh with 354 vertices and 728 triangles, which works out to six through-holes: the centre bore and five stud holes. The Back view shows the holes in line with the nuts. The second section panel is still an unreadable dark chamber, so it was not used. |
| J06 | center_cap <-> hub bore | press fit | PASS | The cap closes the front of the bore with no visible gap in Macro 1, and its 35.2 mm radius matches the bore measured in the Back view (about 34 mm). The bore is now open at the back, as on a real wheel. |
| J07 | valve_grommet <-> rim | snap-in grommet | PASS | The rubber collar is set into the barrel near the front lip. The smudge baked around it remains (F04). |
| J08 | valve_stem <-> valve_grommet | sleeve | PASS | The brass stem starts inside the rubber collar and ends in a cap, so neither end floats. |
| J09 | shoulder grooves <-> tire_casing | moulded tread | PASS | The separate lug boxes from round 1 are gone. The grooves are now cut into the single casing mesh and run out into the sidewall in Macro 4. |

### Findings

- **F01 [S3]** — `Tread ribs, sidewall step, rim lip and nut pockets - 04 Macro 1 to 4`
  - *Observed*: Straight chords can still be seen at macro range, with corners of roughly 7-8 degrees on the tire and 6-7 degrees on the rim lip, compared with about 10 degrees in round 1. This fits about 48 segments on the tire (estimated from the images) and 60 on the rim (420 vertices = 60 x 7), up from 34 on both. The nut pockets and cap ring also show flat sides in Macro 1. The hero and all elevations now read as round.
  - *Impact*: A slight low-poly look at very close range only. It no longer affects the silhouette at normal viewing distance.
  - *Fix*: Optional. The model is at 4998 of 5000 triangles, so extra tire segments would have to be paid for elsewhere, for example from the 728-triangle hub.
- **F02 [S3]** — `Spoke ends - 01 hero, 04 Macro 1 and Macro 2`
  - *Observed*: The flare at the rim end is only a few millimetres long, so it looks like a small hook in the hero and meets the barrel along a hard line with a small dark nick in Macro 2. A thin line still marks the edge of the hub disc in Macro 1.
  - *Impact*: The wheel reads as one casting overall, but up close the joints look cut rather than moulded.
  - *Fix*: Spread the flare over the last 20-25 mm with one more loop, and blend the normals where the spokes meet the barrel and hub.
- **F03 [S3]** — `LOD1 tread - 06 middle panel`
  - *Observed*: LOD1 keeps the spokes, nuts, valve and every opening, but the grooves on the near shoulder collapse into pale patches and the right-hand outline is lumpy.
  - *Impact*: The switch from LOD0 to LOD1 will be noticeable on the tread, although only 30 % of the triangles are removed (4998 to 3502).
  - *Fix*: Protect the tread and shoulder vertices during decimation, and take the reduction from the tire cavity, nuts and cap first.
- **F04 [S3]** — `Rim around the valve grommet - 04 Macro 2`
  - *Observed*: A blurry brown and black smudge is still baked onto the rim around the base of the grommet.
  - *Impact*: It looks like a stain on otherwise clean metal at close range.
  - *Fix*: Give the rubber, brass and rim UV islands more bake margin so their colours do not bleed, and lower the baked occlusion at the grommet.
- **F05 [S3]** — `Tire sidewall - 01 hero, 04 Macro 4`
  - *Observed*: The outer sidewall has a raised step near the rim, but the rest of it is blank, with no fine ribs or size marking.
  - *Impact*: One of the largest surfaces in the hero view has little to look at up close.
  - *Fix*: Add one or two fine concentric ribs and a fictional, brand-free size marking in the normal map.
