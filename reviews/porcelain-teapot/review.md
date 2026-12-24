# Independent Adversarial 3D Review — `porcelain-teapot`

- **Final Verdict**: **PASS** (Round 3)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=3`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=3`, `S3=3`
- **Blind Identification**: White glazed porcelain teapot of the Japanese dobin type, with an overhead bamboo bail handle held by brass collars, a drop-in lid with a ball knob and steam hole, and a side spout. Purpose: brewing and pouring tea. Recognised immediately.
- **Summary**: The construction is valid: a hollow spout open to the cavity, a drop-in lid, socketed handle ends and a grounded foot ring, with matching FBX, LOD1 and GLB re-imports. It is rejected on three S2 defects: a visibly faceted spout, a faceted gallery rim with unblended lugs, and thorn-like bamboo nodes with a serrated wire binding.

### Structural Review

- **fastening**: PASS - both handle ends are socketed over lugs and enclosed by a binding, and the lid flange sits inside the gallery.
- **load_path**: PASS - handle, lugs, shoulder, body and foot ring form a continuous path in the section.
- **stability**: PASS - centre of mass at z = 56.5 mm with a 27.9 mm margin inside the foot ring.
- **material_grain_direction**: PASS - the bamboo streaks follow the handle axis.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Body (bowl and lid gallery rim) | FAIL |
| P02 | FootRing | PASS |
| P03 | Spout | FAIL |
| P04 | Lid (with steam hole) | PASS |
| P05 | LidKnob | PASS |
| P06 | BambooHandle | FAIL |
| P07 | Lug_+1 and Lug_-1 | FAIL |
| P08 | WireWrap_+1 and WireWrap_-1 | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | FootRing <-> Floor | grounding | PASS | The ring starts at z = 0.0 mm, and macro 4 shows continuous contact. |
| J02 | FootRing <-> Body | fused ceramic | PASS | 1.6 mm vertical overlap (ring top 8.8 mm, body bottom 7.2 mm). |
| J03 | Spout <-> Body | hollow fused joint | PASS | The section shows an open channel from the body cavity to the tip. |
| J04 | Lid <-> Body gallery | drop-in seat | PASS | The lid flange reaches 9.3 mm below the rim, and an even seating gap is visible in macro 2. |
| J05 | LidKnob <-> Lid | fused ceramic | PASS | The knob is sunk 3 mm into the lid crown. |
| J06 | Lugs <-> Body shoulder | luted ceramic | PASS | The lug roots merge with the wall in the section. The unblended surface finish is covered in F02. |
| J07 | BambooHandle ends <-> Lugs | socket | PASS | The lugs enter the bamboo ends by about 10 mm, and both handle ends terminate on a lug. |
| J08 | WireWraps <-> Handle ends and lugs | binding | PASS | Both wraps enclose the socket zone (z = 90.9-100.3 mm). The coil shape is covered in F03. |

### Findings

- **F01 [S2]** — `Spout contour and tip (01 hero, 02 front and back, 04 macro 1)`
  - *Observed*: The spout is a chain of straight segments. Macro 1 shows several hard corners along the upper contour and a distinct elbow corner on the underside, and the same kinks are visible at normal scale in the front and back views. The tip is a plain pipe end with no pouring lip.
  - *Impact*: The spout is the most prominent curve on the object. It reads as a bent low-poly pipe instead of formed porcelain: visible faceting on a prominent silhouette.
  - *Fix*: Resample the spout with rings concentrated at the elbow (no more than about 8-10 degrees of turn per ring) and 16-20 sides, and add a slightly flared pouring lip. Only 28 triangles are free under the 5000 cap, so recover the extra from the knob (356), the foot ring (300) and the hidden lid underside.
- **F02 [S2]** — `Lid gallery rim (04 macro 2) and both handle lugs (04 macro 3)`
  - *Observed*: The raised gallery ring is visibly built from straight chords on its inner and outer edges. The lugs show flat facets and end in a sharp, unblended corner where they meet the shoulder.
  - *Impact*: Glossy white porcelain reveals every chord, and the lugs look pressed onto the body instead of luted and smoothed under the glaze.
  - *Fix*: Use 48 segments on the gallery ring and the matching lid edge only. Give each lug 12 or more sides and a 3-4 mm concave fillet into the shoulder, with normals transferred from the body across the blend.
- **F03 [S2]** — `BambooHandle nodes and both WireWraps (01 hero, 02 side views, 04 macro 3)`
  - *Observed*: Each bamboo node is a thin ridge with a triangular profile, so in the hero view it sticks out of the silhouette as a pair of small thorns. The brass binding has a saw-tooth outline and polygonal coils, and no start or tucked end of the wire is visible.
  - *Impact*: The handle reads as a thorny plastic tube and the binding as a serrated metal ring, although the listing describes bamboo bound with brass wire.
  - *Fix*: Shape each node as a rounded double ridge 2.5-3 mm long that rises only 0.4-0.6 mm. Model the binding as 3-4 turns of round wire about 1.2 mm thick with smooth normals and one visible tucked tail. Separate the brass and bamboo hues more clearly.
- **F04 [S3]** — `Steam hole in the lid (04 macro 2)`
  - *Observed*: A pale vertical smear runs from the knob down to the hole, and the upper rim of the hole dissolves into it.
  - *Impact*: The shading artefact makes the hole look like a dent.
  - *Fix*: Add a tight support loop around the hole and split or weight the normals at its rim.
- **F05 [S3]** — `Junction of body and unglazed foot ring (04 macro 4)`
  - *Observed*: Light and dark triangular wedges alternate along the glaze line above the foot ring.
  - *Impact*: The glaze boundary looks like a shading error in close-up.
  - *Fix*: Place the glaze boundary on a dedicated edge loop with a support loop above it, then re-bake.
- **F06 [S3]** — `Body cavity (05, both sections)`
  - *Observed*: The inner wall is a coarse polygon inside a smooth exterior, so the wall thickness varies visibly around the section.
  - *Impact*: This is hidden while the lid is on, but the wall does not look like an even ceramic body in section.
  - *Fix*: Match the inner profile to the outer one at a constant offset of about 3 mm.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=1`, `S2=0`, `S3=3`
- **Blind Identification**: White glazed porcelain teapot of the Japanese dobin type, with an arched bamboo handle bound in brass wire, a drop-in lid with a ball knob and steam hole, and a side spout. Purpose: brewing and pouring tea. Recognised immediately.
- **Summary**: The three round 1 S2 defects are fixed: the spout, gallery rim and lugs are smooth, the nodes are low, and the binding reads as round wire with a tucked tail. Rejected on one S1: at the spout-side handle socket, the porcelain lug breaks through the bamboo sleeve, visibly so in the hero view and in every export.

### Structural Review

- **fastening**: FAIL - The spout-side lug breaks through the bamboo sleeve that should enclose it. The other side is sound.
- **load_path**: PASS - The section shows a continuous path from handle through lugs, shoulder and body to the foot ring.
- **stability**: PASS - Centre of mass is 56.2 mm high with a 28.1 mm margin inside the foot ring.
- **material_grain_direction**: PASS - The bamboo streaks run along the handle.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Body (bowl and lid gallery rim) | PASS |
| P02 | FootRing | PASS |
| P03 | Spout | PASS |
| P04 | Lid (with steam hole) | PASS |
| P05 | LidKnob | PASS |
| P06 | BambooHandle | FAIL |
| P07 | Lug_-1 and WireWrap_-1 (side away from the spout) | PASS |
| P08 | Lug_+1 and WireWrap_+1 (spout side) | FAIL |
| P09 | FBX, LOD1 and GLB exports (match the authored model, including F01) | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | FootRing <-> Floor | grounding | PASS | min_z is 0.00 mm, and Macro 4 shows continuous contact. |
| J02 | FootRing <-> Body | fused ceramic | PASS | The parts overlap by 1.6 mm, and the glaze line above the ring is now clean. |
| J03 | Spout <-> Body | hollow fused joint | PASS | The section shows an open channel from the body cavity to the tip. The outer blend is smooth in Macro 1. |
| J04 | Lid <-> Body gallery | drop-in seat | PASS | The lid flange reaches 9.3 mm below the rim, and Macro 2 shows a regular seating gap. |
| J05 | LidKnob <-> Lid | fused ceramic | PASS | The foot of the knob is sunk 1.3 mm into the lid crown. |
| J06 | Lugs <-> Body shoulder | luted ceramic | PASS | The lug now flows into the shoulder with a concave fillet (Macro 3). |
| J07 | BambooHandle <-> Lug_-1 | socket | PASS | The lug runs 10 mm into the bamboo, and a clean closed cuff shows below the wire (Macro 3). |
| J08 | BambooHandle <-> Lug_+1 (spout side) | socket | FAIL | The porcelain lug breaks out through the bamboo sleeve. See F01. |
| J09 | WireWraps <-> Handle ends | binding | PASS | Round wire with several turns and one tucked tail in Macro 3. The spout-side wrap surrounds the faulty sleeve in J08. |

### Findings

- **F01 [S1]** — `Spout-side handle socket (BambooHandle, Lug_+1, WireWrap_+1): 01 hero, front and back views in 02, right edge of Macro 2, all panels in 06`
  - *Observed*: White porcelain pushes out through the bamboo at the spout-side lug. White spikes show above the brass wire, and only a few brown points of bamboo are left below it. The other side has a clean, closed cuff (Macro 3). Metrics also show that the two ends differ: the handle reaches 5.8 mm outward from the centre of Lug_-1 but only 5.0 mm outward from the centre of Lug_+1.
  - *Impact*: This is an unintended penetration at a load-bearing joint. It is visible in the hero view and in the FBX, LOD1 and GLB exports.
  - *Fix*: Centre the handle end on Lug_+1 (x = 21.95 mm) and give it the same thickness as the other end. Keep the top of the lug at least 0.5 mm smaller in radius than the sleeve, measured to the flat sides of the sleeve and not to its corners. Add a macro view of this joint, because the current close-ups show only the other one in full.
- **F02 [S3]** — `LidKnob: 04_closeup_joints.png Macros 2 and 3`
  - *Observed*: The outline of the knob shows visible corners at macro range. Round 1 suggested taking triangles from the knob, and it went from 356 to 252.
  - *Impact*: The knob still looks round in the hero view, but it is the part a hand reaches for.
  - *Fix*: Optional: return about 80 triangles to the knob. Take them from the underside of the lid, which is hidden in use.
- **F03 [S3]** — `BambooHandle arch and nodes: 01 hero, front and back views in 02`
  - *Observed*: The nodes are now low double ridges, but they still show as tiny pointed ticks on the outline. The arch between them has slight corners.
  - *Impact*: Much better than the thorns in round 1, and minor at normal distance.
  - *Fix*: Optional: round the crest of each node, and space the rings of the arch evenly between nodes.
- **F04 [S3]** — `Steam hole and lid gap: 04_closeup_joints.png Macro 2`
  - *Observed*: The hole is real and shows black from above, but at this angle its lit inner wall makes it look like a small grey bead. A faint reddish tint shows at its lower edge and along the lid gap.
  - *Impact*: Slightly confusing at close range only.
  - *Fix*: Optional: darken the inside of the hole in the albedo or AO map, and widen the texture margin so that neighbouring colours do not bleed into the white glaze.

## Round 3 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=3`
- **Blind Identification**: White glazed porcelain teapot of the Japanese dobin type, with an arched bamboo handle bound with brass wire, a lid with a ball knob and steam hole, and a side spout. Recognised at once as a pot for brewing and pouring tea.
- **Summary**: Passed: the S1 defect from round 2 is fixed, and the spout-side lug no longer breaks through the bamboo in any view or export. The three remaining findings are optional close-range polish (S3), and no regressions were found.

### Structural Review

- **fastening**: PASS - The bamboo encloses both lugs and is bound with brass wire. Lugs, spout, foot ring and knob are fused ceramic.
- **load_path**: PASS - The section shows a continuous path from the handle through the lugs, shoulder and body wall to the foot ring.
- **stability**: PASS - The centre of mass is 56.4 mm high, with a 28.0 mm stability margin.
- **material_grain_direction**: PASS - The bamboo streaks run along the handle.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Body (bowl and lid gallery rim) | PASS |
| P02 | FootRing | PASS |
| P03 | Spout | PASS |
| P04 | Lid (with steam hole) | PASS |
| P05 | LidKnob | PASS |
| P06 | BambooHandle | PASS |
| P07 | Lug_-1 and WireWrap_-1 (side away from the spout) | PASS |
| P08 | Lug_+1 and WireWrap_+1 (spout side) | PASS |
| P09 | FBX, LOD1 and GLB exports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | FootRing <-> Floor | grounding | PASS | min_z is 0.00 mm, and Macro 4 shows continuous contact. |
| J02 | FootRing <-> Body | fused ceramic | PASS | The parts overlap by 1.6 mm, and the line between glaze and bare ring is clean in Macro 4. |
| J03 | Spout <-> Body | hollow fused joint | PASS | The section shows an open channel from the body cavity to the tip, and the outer blend is smooth in Macro 1. |
| J04 | Lid <-> Body gallery | drop-in seat | PASS | The lid flange reaches 9.3 mm below the rim, and Macro 2 shows a regular seating gap. |
| J05 | LidKnob <-> Lid | fused ceramic | PASS | The foot of the knob is sunk 1.3 mm into the lid crown. |
| J06 | Lugs <-> Body shoulder | luted ceramic | PASS | Both lugs flow into the shoulder with a concave fillet (Macros 2 and 3). |
| J07 | BambooHandle <-> Lug_-1 | socket | PASS | The lug runs 10 mm into the bamboo, and the cuff below the wire is closed (Macro 3). |
| J08 | BambooHandle <-> Lug_+1 (spout side) | socket | PASS | Round 2 F01 (S1) is resolved. Macro 3 now shows this joint in full: the lug runs 10 mm into the bamboo and the cuff below the wire is closed. No white shows through the bamboo in 01, in the front and back views of 02, or in the FBX, LOD1 and GLB panels of 06. The handle now reaches about 5.4 mm outward from the lug centre, up from 5.0 mm in round 2. |
| J09 | WireWraps <-> Handle ends | binding | PASS | Both wraps are round wire with several turns seated on the bamboo. The tail of each wrap is turned up and lies against the bamboo, so no wire ends in mid-air. |

### Findings

- **F01 [S3]** — `LidKnob: Macros 2 and 3`
  - *Observed*: Unchanged from round 2 F02. The knob still has 252 triangles, and its outline shows visible corners at macro range.
  - *Impact*: The knob looks round in the hero and side views, but it is the part a hand reaches for.
  - *Fix*: Optional: add about 80 triangles to the knob and take them from the underside of the lid, which is hidden in use. Only 28 triangles are free under the 5000 cap.
- **F02 [S3]** — `BambooHandle: 01 hero, front and back views in 02, cuffs in Macros 2 and 3`
  - *Observed*: The nodes still show as small pointed ticks on the outline, and the arch between them has slight corners. The cut lower edge of the cuffs also shows straight sides at macro range.
  - *Impact*: Minor at normal distance, where the handle reads as bent bamboo.
  - *Fix*: Optional: round the crest of each node, and space the rings of the arch evenly between nodes.
- **F03 [S3]** — `Steam hole and lid gap: Macro 2`
  - *Observed*: Unchanged from round 2 F04. The hole is real, but its lit inner wall makes it look like a small grey bead from this angle. A faint reddish tint shows at its lower edge and along the lid gap.
  - *Impact*: Slightly confusing at close range only.
  - *Fix*: Optional: darken the inside of the hole in the albedo or AO map, and widen the texture margin so that neighbouring colours do not bleed into the white glaze.
