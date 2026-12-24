# Independent Adversarial 3D Review — `wooden-bar-stool-espresso`

- **Final Verdict**: **PASS** (Round 3)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=6`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=5`
- **Blind Identification**: A tall backless bar stool in dark espresso-stained wood: round seat, four splayed lathe-turned legs with a bead near the top, and a brass foot ring held by a brass collar on each leg. Purpose: seating at a bar or high counter. Recognized immediately; matches meta.json.
- **Summary**: REJECT: structure, grounding, normals and export parity all pass, but the brass hardware and turned legs show polygonal outlines in every macro frame (one S2). Move triangles from lengthwise rings and hidden geometry into radial segments within the 8000 cap; the other five findings are optional polish.

### Structural Review

- **fastening**: PASS - Legs are blind-tenoned 32.3 mm into the collar, four screws tie the collar to the seat, and two rivets hold each bracket to its leg. No load-bearing joint is only surface-glued.
- **load_path**: PASS - Sitting load goes from the seat to the collar, then through the tenons and legs to the glides. Foot load goes from the ring to the knuckles, bridges, riveted bands and legs.
- **stability**: PASS - Center of mass is centered at height 0.528 m, and the glides reach about 0.198 m out on each side, which gives a tipping angle of about 20 degrees. Normal for a 750 mm bar stool.
- **material_grain_direction**: PASS - Leg grain runs lengthwise and seat grain runs in one direction across the top.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | seat (dished round top) | PASS |
| P02 | ring_collar (annular collar under the seat) | PASS |
| P03 | foot_ring (segmented curve, F01) | FAIL |
| P04 | leg_0 to leg_3 (faceted bead, F01) | FAIL |
| P05 | glide_0 to glide_3 (10-sided, F01) | FAIL |
| P06 | bracket_0 to bracket_3 (faceted band and knuckle, F01) | FAIL |
| P07 | rivets, 2 per bracket (angular heads, F01) | FAIL |
| P08 | seat_screw_0 to seat_screw_3 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | seat <-> ring_collar | face contact | PASS | Seat bottom z 0.7108 and collar top z 0.7118 overlap by 1.0 mm. The section shows continuous solid contact with no gap. |
| J02 | seat_screw_0-3 <-> ring_collar + seat | fastener | PASS | Screws span z 0.6795 to 0.7262, so they cross the joint and reach 15.4 mm into the seat. Heads are visible on the collar underside in Macro 3 and the underside view. |
| J03 | leg_0-3 <-> ring_collar | mortise | PASS | Leg tops reach z 0.7077 inside a collar spanning z 0.6754 to 0.7118: 32.3 mm engaged, stopping 3.1 mm below the seat. The section shows solid wood between the tenons and the collar bore. |
| J04 | bracket band <-> leg | wrap-around band | PASS | Macro 1 shows the band closed around the leg with no visible gap, and Macro 2 shows real rim thickness. Mesh counts (220 vertices, 444 triangles, no open edges) require at least two real through-holes per bracket. |
| J05 | rivets <-> bracket band + leg | fastener | PASS | Each rivet is about 11 mm long in metrics.json, enough to cross the band wall and enter the leg. |
| J06 | foot_ring <-> bracket knuckles | captured in bore | PASS | The ring is one closed loop with no loose ends and passes through four bored knuckles. Clearance is visible and nothing fixes the ring in place (F04). |
| J07 | bracket knuckle <-> bracket band | solid bridge | PASS | Macro 2 shows a solid bar joining knuckle and band with no gap. |
| J08 | glide_0-3 <-> leg_0-3 | seated pad | PASS | Glide top z 0.0062 and leg bottom z 0.0040 give 2.2 mm of seating. The leg end is cut level with the floor. |
| J09 | glide_0-3 <-> floor | grounding | PASS | All four glides have min z 0.0, and Macro 4 shows a contact shadow under the foot. |

### Findings

- **F01 [S2]** — `Macro 1-4: bracket band and knuckle, rivet heads, foot ring, leg bead, glides`
  - *Observed*: Round parts have visibly polygonal outlines in all four macro frames. Macro 2: the band rim and knuckle end faces show straight edges (roughly 12 sides), and the foot ring turns in straight segments with corners on both sides of the knuckle. Macro 1: rivet heads read as angular bumps, not domes. Macro 3: the leg bead outline is made of flat segments. Macro 4: the glide is a plain polygon, and its 18.8 x 17.9 mm bounding box in metrics.json matches a 10-sided shape. Seat and collar edges are only faintly segmented and can stay as they are.
  - *Impact*: The brass ring with its brackets and the turned legs are what define this stool. Smooth shading hides the facets on the surfaces but not at the outlines, so these parts look low-poly when a VRChat user sits on the stool or leans in. This meets the S2 rule for visible faceted curves on prominent silhouettes.
  - *Fix*: Add radial segments and pay for them with lengthwise rings and hidden geometry. Use 16 sides on the legs, glides, band and knuckle, at least 80 segments around the foot ring, and at least 10 sides on each rivet dome with its skirt sunk 1 mm into the band. Example split within the 8000 cap: legs 16x14 (444 tris each), glides 16x3 (92 each), foot ring 80x8 (1280), rivets 10x3 as a single shell (56 each), seat 48x9 (860), collar 48x6 (576), screws unchanged (84 each), up to 585 per bracket. Total 7984.
- **F02 [S3]** — `Macro 1: rivets; meta.json descriptions`
  - *Observed*: The rivets read as the same brass as the band, but both the Japanese and English descriptions say they are darker.
  - *Impact*: The published text does not match the model, and the rivets get lost against the band.
  - *Fix*: Give the rivets a clearly darker bronze albedo, or remove that wording from both descriptions.
- **F03 [S3]** — `Macro 1-2: foot ring and brackets`
  - *Observed*: The brass shows mottled, slightly lumpy noise. No directional brush lines are visible, although both descriptions call it brushed.
  - *Impact*: It reads closer to hammered or cast brass than to the stated finish.
  - *Fix*: Reduce the low-frequency bump and add fine streaks to roughness and normal, running along the ring and around the bands. Otherwise correct the text.
- **F04 [S3]** — `Macro 2: foot ring at the open end of the knuckle`
  - *Observed*: A dark clearance line is visible between the tube and the bore, and nothing fixes the ring: no set screw, pin or braze.
  - *Impact*: The closed knuckles still hold the ring, so this is not a structural failure, but a real foot ring built this way would turn and rattle.
  - *Fix*: Sweep the knuckle bore along the arc of the ring and close the clearance to about 0.2 mm, or add a set screw on the underside of each knuckle.
- **F05 [S3]** — `05_cross_section.png, right panel`
  - *Observed*: The cut face fills the whole inside of the foot ring, and each leg with its band is one solid circle. The hero and underside views show the ring is open, so this is a capping error in the evidence, not asset geometry.
  - *Impact*: Band wall thickness and the fit between band and leg cannot be read from the section. The through-holes were confirmed from Macro 2 and the mesh counts instead; the band wall thickness was not measured.
  - *Fix*: Cap nested loops as rings (outer minus inner), or cut vertically through one knuckle, and re-render the panel for the next round.
- **F06 [S3]** — `Top view: seat; Macro 3-4: grain edges`
  - *Observed*: The seat top carries evenly spaced wavy stripes across its full 356 mm width with no cathedral figure or board variation. Up close the dark bands have stepped edges and no fine pores are visible, although the descriptions say open-pore ash.
  - *Impact*: It still reads as wood, but looks procedural on the surface users see most.
  - *Fix*: Vary the ring spacing, add a cathedral area near the seat center and fine pore streaks, and soften the stepped band edges.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=5`
- **Blind Identification**: Recorded before opening meta.json: a tall backless bar stool in dark espresso-stained wood with a round seat, four splayed turned legs with a bead near the top, and a brass foot ring held by a brass bracket on each leg. Purpose: seating at a bar or high counter. Recognized immediately.
- **Summary**: REJECT: the foot ring, legs, glides and rivets are now smooth, but the four brackets are unchanged from round 1 and their knuckle ends and band rims still show straight segments in Macro 2 (one S2, prior F01 partly fixed). Structure, grounding, normals and export parity all pass, so adding radial segments to the brackets is the only blocking fix left.

### Structural Review

- **fastening**: PASS - Legs are blind-tenoned up to 32.3 mm into the collar, four screws tie the collar to the seat, and each bracket is a closed band around its leg. The rivets are modelled as seated heads only.
- **load_path**: PASS - Sitting load goes from the seat to the collar, then through the tenons and legs to the glides. Foot load goes from the ring to the knuckles, bridges, bands and legs.
- **stability**: PASS - Center of mass is centered at height 0.525 m, and the glides reach about 0.198 m out on each side, which gives a tipping angle of about 21 degrees.
- **material_grain_direction**: PASS - Leg grain runs lengthwise and seat grain runs in one direction across the top.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | seat (dished round top) | PASS |
| P02 | ring_collar (annular collar under the seat) | PASS |
| P03 | foot_ring (outline now smooth) | PASS |
| P04 | leg_0 to leg_3 (bead outline now smooth) | PASS |
| P05 | glide_0 to glide_3 (now round) | PASS |
| P06 | bracket_0 to bracket_3 (faceted knuckle and band, F01) | FAIL |
| P07 | rivets, 2 per bracket (domes now round) | PASS |
| P08 | seat_screw_0 to seat_screw_3 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | seat <-> ring_collar | face contact | PASS | Seat bottom z 0.7108 and collar top z 0.7118 overlap by 1.0 mm. The section shows continuous solid contact. |
| J02 | seat_screw_0-3 <-> ring_collar + seat | fastener | PASS | Screws span z 0.6795 to 0.7262 and reach 15.4 mm into the seat. A head is visible on the collar underside in Macro 3. |
| J03 | leg_0-3 <-> ring_collar | mortise | PASS | Leg tops at z 0.7077 sit up to 32.3 mm inside the collar (z 0.6754 to 0.7118) and stop 3.1 mm below the seat. The section shows solid wood with no gap. |
| J04 | bracket band <-> leg | wrap-around band | PASS | The band closes fully around the leg in Macro 1 and 2, with real rim thickness and no visible gap. Its outline is the problem, not its fit (F01). |
| J05 | rivets <-> bracket band | fastener | PASS | Changed since round 1: each rivet is now a dome with a short skirt, 3.1 mm deep overall, and no longer has a shank reaching the leg. Round 1 proposed this to save hidden triangles. The domes sit in the band wall with no gap in Macro 1. |
| J06 | foot_ring <-> bracket knuckles | captured in bore | PASS | The ring is one closed loop through four bored knuckles, so it has no loose ends and cannot come out. A clearance line is still visible at the knuckle mouth (F04). |
| J07 | bracket knuckle <-> bracket band | solid bridge | PASS | Macro 2 shows a solid bar joining knuckle and band with no gap. |
| J08 | glide_0-3 <-> leg_0-3 | seated pad | PASS | Glide top z 0.0062 and leg bottom z 0.0040 give 2.2 mm of seating. |
| J09 | glide_0-3 <-> floor | grounding | PASS | All four glides have min z 0.0, and Macro 4 shows a contact shadow under the foot. |

### Findings

- **F01 [S2]** — `bracket_0 to bracket_3: knuckle end rims and band rims (Macro 2, also the lower band edge in Macro 1)`
  - *Observed*: Prior F01 is only partly fixed. The foot ring, leg beads, glides and rivet domes now have smooth outlines, but the brackets did not change: metrics.json still lists 220 vertices and 444 triangles each, and their outlines match the saved round 1 macro frames. In Macro 2 both knuckle ends and the upper and lower band rims are still made of straight segments with readable corners, roughly 12 to 16 sides by eye.
  - *Impact*: The brackets are the brightest detail on the stool and the center of its close-up view. Next to the smooth ring and legs they now stand out as the one low-poly part, which still meets the S2 rule for visible faceted curves.
  - *Fix*: Give the knuckle at least 16 sides and the band at least 20, then confirm that no corners are readable in Macro 1 and 2. To stay within 8000 triangles, rebuild the foot ring at 80 x 8 (1280 triangles, frees 320) and simplify the hidden shanks of the four seat screws (about 40 triangles each). That allows up to about 570 triangles per bracket.
- **F02 [S3]** — `Macro 1: rivets; meta.json descriptions`
  - *Observed*: Unchanged from round 1. The rivets read as the same brass as the band, but the Japanese and English descriptions both say they are darker.
  - *Impact*: The published text does not match the model, and the rivets get lost against the band.
  - *Fix*: Give the rivets a clearly darker bronze albedo, or remove that wording from both descriptions.
- **F03 [S3]** — `Macro 1-2: foot ring and brackets`
  - *Observed*: Unchanged from round 1. The brass shows mottled, slightly lumpy noise with no directional brush lines, although both descriptions call it brushed.
  - *Impact*: It reads closer to hammered or cast brass than to the stated finish.
  - *Fix*: Reduce the low-frequency bump and add fine streaks to roughness and normal, running along the ring and around the bands. Otherwise correct the text.
- **F04 [S3]** — `Macro 2: foot ring at the open end of the knuckle`
  - *Observed*: Unchanged from round 1. A dark clearance line is visible between the tube and the bore, and no set screw, pin or braze fixes the ring.
  - *Impact*: The closed knuckles hold the ring, so this is not a structural failure, but a real ring built this way would turn and rattle.
  - *Fix*: While rebuilding the knuckle for F01, sweep its bore along the arc of the ring and close the clearance to about 0.2 mm.
- **F05 [S3]** — `05_cross_section.png, right panel`
  - *Observed*: Unchanged from round 1. The cut face fills the whole inside of the foot ring, and each leg with its band is one solid circle. The hero and underside views show the ring is open, so this is a capping error in the evidence, not asset geometry.
  - *Impact*: Band wall thickness and the fit between band and leg cannot be read from the section. They were judged from Macro 1 and 2 instead, and the wall thickness was not measured.
  - *Fix*: Cap nested loops as rings (outer minus inner), or cut vertically through one knuckle, and re-render the panel.
- **F06 [S3]** — `Top view: seat; Macro 3-4: grain edges`
  - *Observed*: Unchanged from round 1. The seat top carries evenly spaced wavy stripes across its full width. Up close the dark bands have stepped edges and no fine pores are visible, although the descriptions say open-pore ash.
  - *Impact*: It still reads as wood, but looks procedural on the surface users see most.
  - *Fix*: Vary the ring spacing, add a cathedral area near the seat center and fine pore streaks, and soften the stepped band edges.

## Round 3 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=6`
- **Blind Identification**: Recorded before opening meta.json: a tall backless bar stool in dark espresso-stained wood with a round seat, four splayed turned legs with a bead near the top, and a brass foot ring held by a brass bracket on each leg. Purpose: seating at a bar or high counter. Recognized immediately, although the review brief had already named the prop.
- **Summary**: PASS: the brackets were rebuilt with more geometry (256 vertices and 516 triangles each, up from 220 and 444) and chamfered rims, and they now read as round in Macro 1 and 2, which resolves prior F01, the only blocking finding. Structure, grounding, normals, UVs and export parity all pass with no regression against the saved round 2 clay, macro and re-import sheets, and the six remaining S3 items are optional polish.

### Structural Review

- **fastening**: PASS - Legs are blind-tenoned up to 32.0 mm into the collar, four screws tie the collar to the seat, and each bracket is a closed band around its leg. The rivets are modelled as seated heads only.
- **load_path**: PASS - Sitting load goes from the seat to the collar, then through the tenons and legs to the glides. Foot load goes from the ring to the knuckles, bridges, bands and legs.
- **stability**: PASS - Center of mass is centered at height 0.525 m, and the glides reach about 0.198 m out on each side, which gives a tipping angle of about 21 degrees.
- **material_grain_direction**: PASS - Leg grain runs lengthwise and seat grain runs in one direction across the top.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | seat (dished round top) | PASS |
| P02 | ring_collar (annular collar under the seat) | PASS |
| P03 | foot_ring (closed loop) | PASS |
| P04 | leg_0 to leg_3 (turned, with bead) | PASS |
| P05 | glide_0 to glide_3 | PASS |
| P06 | bracket_0 to bracket_3 (rims now chamfered and rounder, prior F01 resolved) | PASS |
| P07 | rivets, 2 per bracket | PASS |
| P08 | seat_screw_0 to seat_screw_3 | PASS |
| P09 | FBX, GLB and LOD1 re-imports (same shape, scale and materials; LOD1 keeps the ring and all four brackets) | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | seat <-> ring_collar | face contact | PASS | Seat bottom z 0.7108 and collar top z 0.7118 overlap by 1.0 mm. The section shows continuous solid contact. |
| J02 | seat_screw_0-3 <-> ring_collar + seat | fastener | PASS | Screws span z 0.6795 to 0.7262 and reach 15.4 mm into the seat. A head is visible on the collar underside in Macro 3. |
| J03 | leg_0-3 <-> ring_collar | mortise | PASS | Leg tops at z 0.7074 sit up to 32.0 mm inside the collar (z 0.6754 to 0.7118) and stop 3.4 mm below the seat. The section shows solid wood around the tenon with no gap. |
| J04 | bracket band <-> leg | wrap-around band | PASS | The band closes fully around the leg in Macro 1 and 2 with no visible gap. Each bracket is a closed mesh of 256 vertices and 516 triangles, which fits a single body with two real through holes (band and knuckle). |
| J05 | rivets <-> bracket band | fastener | PASS | Each dome is 3.1 mm deep overall and sits in the band wall with no gap in Macro 1 and 2. The rebuilt band did not leave any rivet floating. |
| J06 | foot_ring <-> bracket knuckles | captured in bore | PASS | The ring is one closed loop through four bored knuckles, so it has no loose ends and cannot come out. A thin clearance line is still visible at the knuckle mouth (F04). |
| J07 | bracket knuckle <-> bracket band | solid bridge | PASS | Macro 2 shows a solid neck joining knuckle and band with no gap. |
| J08 | glide_0-3 <-> leg_0-3 | seated pad | PASS | Glide top z 0.0062 and leg bottom z 0.0040 give 2.2 mm of seating. |
| J09 | glide_0-3 <-> floor | grounding | PASS | All four glides have min z 0.0, and Macro 4 shows a contact shadow under the foot. |

### Findings

- **F02 [S3]** — `Macro 1: rivets; meta.json descriptions`
  - *Observed*: Carried over from round 2. The rivet domes are almost the same color as the band, but the Japanese and English descriptions both say they are darker.
  - *Impact*: The published text does not match the model, and the rivets get lost against the band.
  - *Fix*: Give the rivets a clearly darker bronze albedo, or remove that wording from both descriptions.
- **F03 [S3]** — `Macro 1-2: foot ring and brackets`
  - *Observed*: Carried over from round 2. The brass shows mottled, slightly lumpy noise with no directional brush lines, although both descriptions call it brushed.
  - *Impact*: It still reads clearly as brass, but closer to a cast or hammered finish than to the stated one.
  - *Fix*: Reduce the low-frequency bump and add fine streaks to roughness and normal, running along the ring and around the bands. Otherwise correct the text.
- **F04 [S3]** — `Macro 2: foot ring at the open end of the knuckle`
  - *Observed*: Carried over from round 2. A thin dark clearance line is visible between the tube and the bore on the outer side of the arc, which fits a straight bore around a curved tube. No set screw, pin or braze fixes the ring.
  - *Impact*: The closed knuckles hold the ring, so this is not a structural failure, but a real ring built this way could turn and rattle.
  - *Fix*: Sweep the bore along the arc of the ring and close the clearance to about 0.2 mm.
- **F05 [S3]** — `05_cross_section.png, right panel`
  - *Observed*: Carried over from round 2. The cut face fills the whole inside of the foot ring with overlapping polygons, and each leg with its band is one solid circle. The hero and underside views show the ring is open, so this is a capping error in the evidence, not asset geometry.
  - *Impact*: Band wall thickness cannot be measured from the section. The band and its fit were judged from Macro 1 and 2 and from the mesh counts in metrics.json instead.
  - *Fix*: Cap nested loops as rings (outer minus inner), or cut vertically through one knuckle, and re-render the panel.
- **F06 [S3]** — `Top view: seat; Macro 3-4: grain edges`
  - *Observed*: Carried over from round 2. The seat top carries evenly spaced wavy stripes across its full width. Up close the dark bands have stepped edges and no fine pores are visible, although both descriptions mention open pores.
  - *Impact*: It reads as wood, but looks procedural on the surface users see most.
  - *Fix*: Vary the ring spacing, add a cathedral area near the seat center and fine pore streaks, and soften the stepped band edges.
- **F07 [S3]** — `Macro 3: lower outer edge of ring_collar; Macro 1-2: lower band edge, knuckle rims and rivet domes`
  - *Observed*: New entry, but not a regression: the collar edge looks the same in the round 2 macro. Slight corners can be found on the collar edge where it curves away at lower right, and fainter ones on the bracket rims and rivet domes.
  - *Impact*: They show only at macro distance. The seat, collar, ring and brackets all read as round in the hero, multi-view, clay and re-import sheets, so this does not reach the S2 rule for prominent silhouettes.
  - *Fix*: Optional. Add radial segments to the collar only if the triangles come from hidden surfaces, because the model already uses 7988 of 8000. Do not take them from the foot ring or brackets.
