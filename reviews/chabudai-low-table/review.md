# Independent Adversarial 3D Review — `chabudai-low-table`

- **Final Verdict**: **PASS** (Round 3)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=5`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=4`
- **Blind Identification**: A round, low Japanese dining table (chabudai) in dark walnut-like wood, with four outward-bowed folding legs, brass pivot pins and diagonal lock struts. Object and purpose were clear at once.
- **Summary**: REJECT: the bowed legs show visible polygon kinks and the strut-foot hinge plates have no fasteners (2 x S2). Load path, stability, visible normals and FBX/LOD1/GLB parity pass, and both fixes fit the triangle budget if the knuckle pins are simplified.

### Structural Review

- **fastening**: FAIL - Knuckles, keepers, apron and battens are housed 4-5 mm into the top and the legs are pinned, but the strut-foot hinge plates have no fasteners (F02).
- **load_path**: PASS - Top to housed cheeks to brass pin to leg to floor, with a diagonal strut from mid-leg to a keeper under the top.
- **stability**: PASS - Stability margin 0.2435 m, centre of mass on the axis at z=0.294 m, all feet at z=0.
- **material_grain_direction**: PASS - Grain runs along the legs and struts and around the apron ring.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | walnut_tabletop | PASS |
| P02 | under_apron_ring | PASS |
| P03 | batten_left / batten_right | PASS |
| P04 | bowed legs x4 | FAIL |
| P05 | knuckle cheeks x8 | PASS |
| P06 | brass knuckle pins x4 | PASS |
| P07 | strut-foot hinge plates and lugs x4 | FAIL |
| P08 | lock struts x4 | PASS |
| P09 | strut pins x4 | PASS |
| P10 | strut keepers x4 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | walnut_tabletop <-> under_apron_ring | housing | PASS | Ring top z=0.309 vs tabletop underside z=0.304: 5 mm seated. |
| J02 | walnut_tabletop <-> battens | housing | PASS | Batten top z=0.308 vs underside z=0.304: 4 mm seated. The dark sliver between them in 05-left lies in this overlap zone, so I read it as a section-fill artefact, not a gap. |
| J03 | battens <-> under_apron_ring | housing | PASS | Batten ends reach about 0.331 m from centre against a ring with a 0.345 m outer radius; 05-left shows them meeting. |
| J04 | walnut_tabletop <-> knuckle cheeks | housing | PASS | Cheek top z=0.308: 4 mm seated. |
| J05 | knuckle cheeks <-> leg tongue (knuckle pin) | fastener | PASS | The brass pin spans both cheeks and the tongue; rotation clearance is visible at the leg shoulder in Macro 3. |
| J06 | leg <-> hinge plate | fastener | FAIL | No screw or rivet is modelled; see F02. |
| J07 | hinge lug <-> lock strut (strut pin) | fastener | PASS | Pin head is visible in the rounded strut end in Macro 1. |
| J08 | lock strut <-> strut keeper | mortise | PASS | Strut head reaches z=0.3043 inside the keeper (z=0.279-0.308); the entry is visible in Macro 4. |
| J09 | strut keeper <-> walnut_tabletop | housing | PASS | Keeper top z=0.308: 4 mm seated. |
| J10 | leg feet <-> floor | grounding | PASS | All four legs have z min 0.0; Macro 2 shows a flat, softly bevelled foot. |

### Findings

- **F01 [S2]** — `Bowed legs x4, inner and outer outline; 04 Macro 1`
  - *Observed*: The bow is made of straight chords. On the left leg the outline changes direction abruptly about 115 mm and 55 mm above the floor (roughly 7 and 10 degrees, measured off the image). The right-hand leg in the same frame has a similar corner near hinge height.
  - *Impact*: The bowed legs define the silhouette below the top. The frame covers only about 0.5 m, close to what someone seated at the table sees, so the curve reads as low-poly.
  - *Fix*: Add 6-8 cross-section rings per leg between shoulder and foot, placed on a smooth curve so that no outline kink exceeds about 3 degrees (roughly +150-200 tris per leg). The asset is at 7948 of 8000 tris, so recover them from the knuckle pins (320 tris each, 1280 in total, on 19 mm parts) and from the dense rim rows of the tabletop (2308 tris).
- **F02 [S2]** — `hinge_plate_* and hinge_lug_* x4, inner face of each leg at z about 0.15 m; 04 Macro 1 and metrics.json`
  - *Observed*: metrics.json lists each plate and lug as a plain 28-triangle prism and contains no screw or rivet part. In Macro 1 the brass plate stands proud of the leg face with no fastener head visible. No close-up of this joint was supplied, so I could not tell whether the plate is let into the leg; that is why this is S2 and not S1.
  - *Impact*: The plate carries the thrust of the lock strut, the part that stops the leg from folding. As modelled it looks glued to the surface.
  - *Fix*: Let the plate 1-2 mm into the leg and add two low-poly countersunk screws per plate. Add a macro camera on one strut foot so the joint can be checked.
- **F03 [S3]** — `walnut_tabletop; 01 hero and 02 Top view`
  - *Observed*: One continuous, evenly spaced grain field covers the full 850 mm, with no visible board joint or tone change. meta.json describes the top as edge-glued.
  - *Impact*: The listing describes a feature the viewer cannot see, and the largest surface looks closer to printed laminate than to joined boards.
  - *Fix*: Split the top texture into 5-7 boards with offset grain, a slight tone shift and a thin glue line each, or remove the edge-glued wording from both descriptions.
- **F04 [S3]** — `Wood surface on the foot, knuckle cheek and underside of the top; 04 Macro 2, 3 and 4`
  - *Observed*: The grain under the top is rendered as raised ridges a few millimetres apart, and the dark bands on the foot and cheek have saw-tooth edges.
  - *Impact*: Up close it reads as brushed or rough-sawn timber, coarser than a finished walnut table.
  - *Fix*: Reduce the wood normal strength by about half and soften the noise that breaks up the edges of the dark bands.
- **F05 [S3]** — `Apron ring lower edge and brass pin collars; 04 Macro 3`
  - *Observed*: Straight segments are visible along the ring and around the pin collar.
  - *Impact*: Only noticeable with the camera within about 20 cm, under the table.
  - *Fix*: If triangles remain after F01, add segments to the apron ring; otherwise leave it.
- **F06 [S3]** — `LOD1; 06 and metrics.json`
  - *Observed*: LOD1 has 6466 tris against 7948, a saving of only 18.6 percent. Shape, supports and materials match.
  - *Impact*: It is a valid LOD but brings little performance benefit at distance.
  - *Fix*: Aim for about 50 percent by simplifying pins, lugs and rim rows first while keeping legs and struts intact.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=1`, `S2=0`, `S3=4`
- **Blind Identification**: A round, low Japanese dining table (chabudai) in dark brown wood with four outward-bowed legs. Diagonal struts with small brass fittings behind the legs show that the legs fold. Object and purpose were clear at once.
- **Summary**: REJECT: a corner of the brass hinge lug shows through the rounded foot of the lock strut (S1, unintended penetration). Both round 1 S2 findings are fixed and the rest of the structure and exports pass, so shortening the lugs by about 2 mm should clear the only blocker.

### Structural Review

- **fastening**: PASS - Hinge plates now have two screws each. Cheeks, keepers, apron and battens are housed 4-5 mm into the top, and legs and struts are pinned.
- **load_path**: PASS - Top to housed cheeks to brass pin to leg to floor, with a diagonal strut from mid-leg to a keeper under the top.
- **stability**: PASS - Stability margin 0.2436 m, centre of mass on the axis at z=0.294 m, all feet at z=0.
- **material_grain_direction**: PASS - Grain runs along the legs and struts and around the apron ring.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | walnut_tabletop | PASS |
| P02 | under_apron_ring | PASS |
| P03 | batten_left / batten_right | PASS |
| P04 | bowed legs x4 | PASS |
| P05 | knuckle cheeks x8 | PASS |
| P06 | brass knuckle pins x4 | PASS |
| P07 | hinge plates x4 and hinge screws x8 | PASS |
| P08 | hinge lugs x4 | FAIL |
| P09 | lock struts x4 | PASS |
| P10 | strut pins x4 | PASS |
| P11 | strut keepers x4 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | walnut_tabletop <-> under_apron_ring | housing | PASS | Ring top z=0.309 vs tabletop underside z=0.304: 5 mm seated. |
| J02 | walnut_tabletop <-> battens | housing | PASS | Batten top z=0.308 vs underside z=0.304: 4 mm seated. The dark sliver between them in 05-left lies in this overlap zone, so I read it as a section-fill artefact, not a gap. |
| J03 | battens <-> under_apron_ring | housing | PASS | Batten ends reach about 0.33 m from centre against a ring with a 0.345 m outer radius; 05-left shows them meeting. |
| J04 | walnut_tabletop <-> knuckle cheeks | housing | PASS | Cheek top z=0.308: 4 mm seated. |
| J05 | knuckle cheeks <-> leg tongue (knuckle pin) | fastener | PASS | The brass pin and collar pass through the cheek, and rotation clearance is visible at the leg shoulder in Macro 2. |
| J06 | leg <-> hinge plate | fastener | PASS | Round 1 F02 resolved: Macro 3 shows two slotted screws per plate, and the plate is let into the leg with only a thin edge showing. |
| J07 | hinge lug <-> lock strut (strut pin) | fastener | FAIL | The pin joins strut and lug correctly, but a corner of the lug shows through the strut foot; see F01. |
| J08 | lock strut <-> strut keeper | mortise | PASS | The strut head enters a real open mortise in Macro 4 and reaches z=0.3043, touching the tabletop underside at z=0.304. |
| J09 | strut keeper <-> walnut_tabletop | housing | PASS | Keeper top z=0.308: 4 mm seated. |
| J10 | leg feet <-> floor | grounding | PASS | All four legs have z min 0.0 and flat feet in Macro 1. The same view shows a smooth leg outline without kinks, so round 1 F01 is resolved. |

### Findings

- **F01 [S1]** — `hinge_lug_* and the foot of lock_strut_* x4; 04 Macro 3, lower edge of the strut foot`
  - *Observed*: A short brass line, about 4 mm long, crosses the rounded lower edge of the strut foot, away from the pin. From the bounding boxes, the lug's lower inner corner lies about 8.4 mm from the pin axis (assuming a lug about 5 mm wide), and the strut foot's radius is also about 8.4 mm, so the corner sits right at the wood surface and breaks through. Only one hinge is shown close up, but the other three have mirrored dimensions.
  - *Impact*: Metal showing through solid wood is an unintended penetration, which this gate treats as a mandatory fix. It stands well under 1 mm proud and is only visible from close range under the table, but it is on the joint that was reworked this round.
  - *Fix*: Shorten the inner end of each lug by about 2 mm, or cut back its lower inner corner by the same amount, so that about 1 mm of wood covers it. Shortening costs no triangles (7964 of 8000 are used). Re-shoot Macro 3 to confirm.
- **F02 [S3]** — `Underside of the top, apron ring and knuckle cheeks; 04 Macro 2 and Macro 4`
  - *Observed*: The grain is embossed as raised ridges a few millimetres apart, strongest on the apron ring and the underside of the top. Not improved since round 1 (F04). No close-up of the upper face was supplied, so I could not check the relief there.
  - *Impact*: Up close it looks like brushed or rough-sawn timber, not a finished walnut table.
  - *Fix*: Optional: reduce the wood normal strength by about half and add one macro of the tabletop surface.
- **F03 [S3]** — `walnut_tabletop; 01 hero and 02 Top view`
  - *Observed*: The top shows broad, faint tone changes but no board joints, while both descriptions still call it edge-glued.
  - *Impact*: The listing describes a feature the viewer cannot make out.
  - *Fix*: Optional: add thin glue lines between 5-7 boards, or remove the edge-glued wording from both descriptions.
- **F04 [S3]** — `Knuckle pin collar and strut pin head; 04 Macro 2 and Macro 3`
  - *Observed*: The collar outline shows about 16 straight sides, and the strut pin head is also visibly polygonal.
  - *Impact*: Only noticeable with the camera within about 20 cm, under the table.
  - *Fix*: Optional: use more sides and fewer rings on the knuckle pins. For example, 24 sides with 6 rings needs 288 triangles against 320 now.
- **F05 [S3]** — `LOD1; 06 and metrics.json`
  - *Observed*: LOD1 has 5894 tris against 7964, a saving of 26 percent (18.6 percent in round 1). Shape, supports and materials match.
  - *Impact*: It is a valid LOD, but the performance benefit at distance is still small.
  - *Fix*: Optional: aim for about 50 percent by simplifying pins, screws and rim rows first while keeping legs and struts intact.

## Round 3 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=5`
- **Blind Identification**: A round, low Japanese dining table (chabudai) in dark brown wood with four outward-bowed legs. Diagonal struts with small brass fittings behind the legs suggest that the legs fold. Object and purpose were clear at once.
- **Summary**: PASS: the only round 2 blocker is fixed, because the brass line that crossed the strut foot no longer appears from the same camera. I found no S0, S1 or S2 issue in the structure, normals, UVs or exports, and the five remaining S3 items are optional polish.

### Structural Review

- **fastening**: PASS - Cheeks, keepers, apron and battens are housed 4-5 mm into the top. Legs and struts are pinned, and the hinge plates are screwed to the legs with two screws each.
- **load_path**: PASS - Top to housed cheeks to brass pin to leg to floor, with a diagonal strut from mid-leg to a keeper under the top.
- **stability**: PASS - Stability margin 0.2436 m, centre of mass on the axis at z=0.294 m, all four legs reach z=0.
- **material_grain_direction**: PASS - Grain runs along the legs and struts and around the apron ring, and the battens cross the tabletop grain.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | walnut_tabletop | PASS |
| P02 | under_apron_ring | PASS |
| P03 | batten_left / batten_right | PASS |
| P04 | bowed legs x4 | PASS |
| P05 | knuckle cheeks x8 | PASS |
| P06 | brass knuckle pins x4 | PASS |
| P07 | hinge plates x4 and hinge screws x8 | PASS |
| P08 | hinge lugs x4 | PASS |
| P09 | lock struts x4 | PASS |
| P10 | strut pins x4 | PASS |
| P11 | strut keepers x4 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | walnut_tabletop <-> under_apron_ring | housing | PASS | Ring top z=0.309 vs tabletop underside z=0.304: 5 mm seated. |
| J02 | walnut_tabletop <-> battens | housing | PASS | Batten top z=0.308 vs underside z=0.304: 4 mm seated. The thin dark sliver between them in 05-left lies inside this overlap, so I read it as a section-fill artefact, not a gap. |
| J03 | battens <-> under_apron_ring | housing | PASS | The outer corners of the batten ends reach about 0.334 m from centre, inside the ring's 0.345 m outer radius. The ring's inner radius is not in the metrics, but 05-left shows the batten running up to the ring. |
| J04 | walnut_tabletop <-> knuckle cheeks | housing | PASS | Cheek top z=0.308: 4 mm seated. |
| J05 | knuckle cheeks <-> leg tongue (knuckle pin) | fastener | PASS | Macro 2 shows the brass pin collar seated on the cheek face, and rotation clearance is visible at the leg shoulder. |
| J06 | leg <-> hinge plate | fastener | PASS | Macro 3 shows two slotted screws in the plate, which is let into the leg with only a thin edge showing. |
| J07 | hinge lug <-> lock strut (strut pin) | fastener | PASS | Round 2 F01 resolved. In the round 2 Macro 3 a short brass line crossed the lower edge of the strut foot; from the same camera in round 3 that edge is plain wood. The lug's bounding box still puts a square corner about 8.4 mm from the pin axis, equal to the foot radius, so its overall size looks unchanged and the corner appears to have been cut back. Only one hinge is shown close up; the other three have mirrored bounding boxes and the same triangle counts. |
| J08 | lock strut <-> strut keeper | mortise | PASS | The strut head enters a real open mortise in Macro 4 and reaches z=0.3043, touching the tabletop underside at z=0.304. |
| J09 | strut keeper <-> walnut_tabletop | housing | PASS | Keeper top z=0.308: 4 mm seated. |
| J10 | leg feet <-> floor | grounding | PASS | All four legs have z min 0.0, and Macro 1 shows flat feet with contact shadows and smooth leg outlines. |

### Findings

- **F01 [S3]** — `Underside of the top and apron ring; 04 Macro 2 and Macro 4`
  - *Observed*: The grain is embossed as raised ridges a few millimetres apart, strongest on the apron ring and the underside of the top. Unchanged since round 2 (F02). There is still no close-up of the upper face, so I could not check the relief there.
  - *Impact*: Up close under the table it looks brushed or rough-sawn, not like finished walnut. It still reads clearly as wood, so it does not block acceptance.
  - *Fix*: Optional: reduce the wood normal strength by about half and add one macro of the tabletop surface.
- **F02 [S3]** — `walnut_tabletop; 01 hero and 02 Top view`
  - *Observed*: The top shows broad, faint tone changes but no board joints, while both descriptions still call it edge-glued. Unchanged since round 2 (F03).
  - *Impact*: The listing describes a feature the viewer cannot make out.
  - *Fix*: Optional: add thin glue lines between 5-7 boards, or remove the edge-glued wording from both descriptions.
- **F03 [S3]** — `Knuckle pin collar and strut pin head; 04 Macro 2 and Macro 3`
  - *Observed*: The collar outline shows about 16 straight sides, and the strut pin head is also visibly polygonal. Unchanged since round 2 (F04).
  - *Impact*: Only noticeable at very close range under the table.
  - *Fix*: Optional: use more sides and fewer rings on the knuckle pins. For example, 24 sides with 6 rings needs 288 triangles against 320 now.
- **F04 [S3]** — `LOD1; 06 and metrics.json`
  - *Observed*: LOD1 has 5894 tris against 7964, a saving of 26 percent, the same as in round 2 (F05). Shape, supports and materials match.
  - *Impact*: It is a valid LOD, but the performance benefit at distance is small.
  - *Fix*: Optional: aim for about 50 percent by simplifying pins, screws and rim rows first while keeping legs and struts intact.
- **F05 [S3]** — `Legs; 04 Macro 3`
  - *Observed*: The boundaries between light and dark grain on the leg are stepped like saw teeth instead of tapering off smoothly.
  - *Impact*: Only noticeable with the camera very close to a leg. In the hero and multiview images the grain looks natural.
  - *Fix*: Optional: soften the colour transition in the wood grain, or add finer noise along its edges.
