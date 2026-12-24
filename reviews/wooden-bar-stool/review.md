# Independent Adversarial 3D Review — `wooden-bar-stool`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=3`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=2`, `S2=3`, `S3=3`
- **Blind Identification**: A tall bar stool for sitting at a high counter: pale round wooden seat on a darker wooden ring collar, four splayed lathe-turned dark legs with a bead near the top, and a brass foot ring clamped to each leg by brass bands. Object and purpose were clear before reading metadata. The front foot is cropped by the bottom of the frame.
- **Summary**: REJECT: the stool is recognisable, grounded and stable, but its seat screws stop 8.4 mm short of the seat and a bracket lug breaks through as a visible shard beside the foot ring. Half-buried screw heads, faceted brass and bead curves, and dark LOD1 damage at the collar must also be fixed before re-review.

### Structural Review

- **fastening**: FAIL - The four seat screws end inside the collar and never reach the seat. The band rivets do enter the legs.
- **load_path**: PASS - Vertical load runs continuously from seat to collar, tenons, legs, glides and floor. The seat has no restraint against lifting or sliding until F01 is fixed.
- **stability**: PASS - Centre of mass is (0, 0, 0.526) m and glide centres sit at about +/-0.1885 m in x and y, giving a tipping angle of about 20 degrees.
- **material_grain_direction**: PASS - Leg grain follows each splayed leg's axis. Seat and collar grain runs in plane, and the seat rim is consistent with the grain on top.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Dished round seat | PASS |
| P02 | Ring collar under seat (LOD0) | PASS |
| P03 | Turned legs with bead x4 (bead facets, F04) | FAIL |
| P04 | Foot glides x4 | PASS |
| P05 | Brass foot ring | PASS |
| P06 | Bracket bands x4 (scalloped rim, F04) | FAIL |
| P07 | Bracket knuckles x4 (torn rim and facets, F02/F04) | FAIL |
| P08 | Bracket lugs x4 (exposed shard, F02) | FAIL |
| P09 | Band rivets x8 | PASS |
| P10 | Seat screws x4 (too short and badly seated, F01/F03) | FAIL |
| P11 | LOD1 mesh (dark damage at collar, F05) | FAIL |
| P12 | FBX and GLB re-imports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Foot glides x4 <-> Floor | grounding | PASS | All four glides have min z = 0.0000 m, and Macro 4 shows a contact shadow with no float. |
| J02 | Legs x4 <-> Foot glides x4 | inset glide | PASS | Bounds overlap by 2.2 mm (leg min z 0.0040 m, glide max z 0.0062 m). No gap on the side visible in Macro 4. |
| J03 | Leg tenons x4 <-> Ring collar | mortise | PASS | Tenon tops reach z = 0.7076 m inside a collar spanning 0.6754-0.7118 m, roughly 30 mm of engagement. The left cross-section panel shows the tenons seated in the collar. |
| J04 | Seat <-> Ring collar | fastener | FAIL | Screw tips stop 8.4 mm below the seat, so nothing fastens it. Only a 1.0 mm surface overlap exists. See F01. |
| J05 | Bracket bands x4 <-> Legs x4 | wrap band with rivets | PASS | The band wraps the leg with no visible gap in Macro 1 and 2. Rivet bounds indicate about 8 mm of penetration into the leg. |
| J06 | Bracket lug <-> Knuckle / Band / Foot ring | bridging lug | FAIL | A lug corner breaks out as a shard between knuckle and band, and the block also runs through the ring tube. See F02. |
| J07 | Foot ring <-> Knuckles x4 | captured ring | PASS | The ring is one closed loop passing through all four knuckles, with no loose end. The internal fit is unverified because the right cross-section panel is capped incorrectly (F06). |
| J08 | Seat screw heads x4 <-> Collar underside | countersunk or proud screw head | FAIL | The head is partly swallowed by the collar surface, with a black crescent at its edge. See F03. |

### Findings

- **F01 [S1]** — `seat_screw_0 to seat_screw_3, seat-to-collar joint (metrics.json part bounds)`
  - *Observed*: All four seat screws end at z = 0.7024 m. The seat's lowest point is z = 0.7108 m and the collar's top is z = 0.7118 m, so the tips stop 8.4 mm short of the seat and stay entirely inside the collar. Seat and collar share only a 1.0 mm overlap.
  - *Impact*: The main load-bearing joint has no working fastener. The seat only rests on the collar, which is the surface-glued joint the gate prohibits.
  - *Fix*: Lengthen each screw along its current axis so the tip reaches about z = 0.726 m, roughly 15 mm into the seat, while staying at least 10 mm below the dished top. Confirm in metrics.json that every seat_screw bbox max z is at least 0.722 m.
- **F02 [S1]** — `bracket_lug_0 to bracket_lug_3 at the knuckle/band junction (04_closeup_joints.png, Macro 2)`
  - *Observed*: A pale triangular corner of the lug block sticks out between the knuckle barrel and the leg band, and the knuckle's end rim beside it breaks into a ragged spur. The lug top (z = 0.2961 m) is 0.6 mm above the knuckle top (0.2955 m). The lug's bounding-box centre (radius about 0.185 m, z about 0.286 m) lies inside the foot-ring tube (centreline radius about 0.180 m, tube radius about 7.6 mm), so the block runs through the ring. The knuckle's 60 vertices and 116 triangles (2V-4) also imply a closed solid with no bore.
  - *Impact*: This is visible unintended penetration on the stool's signature joint. Up close it reads as a broken shard instead of a lug holding the ring.
  - *Fix*: Simplest fix: delete the separate lug block. By bounds, the knuckle already overlaps the band by about 3 mm, so join them with a small fillet or gusset that stays below the knuckle crown. If a distinct lug is wanted, move the ring inward about 5 mm so the lug fits between the knuckle wall and the band without entering the ring tube. Preferably give the knuckle a real bore. Re-render Macro 2 and confirm that no corner or torn rim remains.
- **F03 [S2]** — `Seat screw heads on the collar underside (04_closeup_joints.png, Macro 3)`
  - *Observed*: The screw head shows only as an irregular, flattened brass patch partly swallowed by the collar surface, with a black crescent along its upper-right edge. No countersink or recess is visible around it.
  - *Impact*: It reads as a rendering glitch, not a seated screw, and the underside is easy to inspect in VRChat.
  - *Fix*: Either model a shallow counterbore with the whole head visible inside it, or let the full dome sit proud of the surface. Align each head to the local collar surface and re-bake so no black occluded texels show at its edge.
- **F04 [S2]** — `Bracket band rim, knuckle barrel and turned leg bead (04_closeup_joints.png, Macro 1 to 3)`
  - *Observed*: The band's top rim is a scalloped polygon, the knuckle barrel has hard-cornered flats, and the leg bead has a lumpy polygonal outline. The foot ring and the collar's outer edge show milder kinks. The 12 rivets and screws use 140 triangles each, 1,680 in total or 21% of the 7,900-triangle mesh, while a band has 168 and a knuckle 116.
  - *Impact*: The brass hardware and turned beads are the main decorative features, and their curves break into facets at close VRChat inspection distance.
  - *Fix*: Reduce each rivet and screw to about 60 triangles, which frees about 960. Spend them on the band (24 or more radial segments), the knuckle (16 or more) and the leg bead (18 or more), staying under the 8,000 limit. Dropping the lug blocks (F02) frees another 176.
- **F05 [S2]** — `LOD1 panel, lower right edge of the collar and top of the front leg (06_export_reimport_compare.png)`
  - *Observed*: LOD1 shows a dark smear on the collar's lower right edge and a dark wedge at the top of the front leg just under the collar. Neither appears in the FBX or GLB panels.
  - *Impact*: The mismatch is visible at a distance where LOD1 would be used, so the seat-to-leg joint can visibly pop when the LOD switches.
  - *Fix*: Preserve the edge loops where the legs enter the collar and the UV island borders during decimation, or build LOD1 from lower segment counts. A likely cause, not confirmed, is occluded texels from the hidden tenon being pulled into view. Re-render and confirm that the LOD1 panel matches the FBX panel.
- **F06 [S3]** — `05_cross_section.png, right panel (evidence image, not the mesh)`
  - *Observed*: The cut cap fills the whole interior of the foot ring as a solid orange disc with overlapping dark triangles. Every other view shows an open ring, so this is a capping artifact.
  - *Impact*: Band wall thickness, the ring's fit in the knuckle and the lug seating cannot be verified from this panel. This is an evidence gap, not a confirmed asset defect.
  - *Fix*: Replace the horizontal cut with a vertical cut through one leg's diagonal plane (x = y). It would show the tenon, band, lug, knuckle, ring tube and glide in one section and avoid capping a ring shape.
- **F07 [S3]** — `01_hero_blind.png, front leg`
  - *Observed*: The front foot is cropped by the bottom of the frame.
  - *Impact*: The hero image hides one ground contact and looks poorly framed. Grounding itself is confirmed by metrics.json and Macro 4.
  - *Fix*: Pull the hero camera back or lower its target so all four feet and their contact shadows are in frame.
- **F08 [S3]** — `Walnut texture on the collar underside and legs (04_closeup_joints.png, Macro 1, 3 and 4)`
  - *Observed*: The dark grain bands have stair-stepped edges and form contour-map-like rings on the collar underside.
  - *Impact*: The material still reads as wood at normal distance but looks pixelated and patterned up close.
  - *Fix*: Supersample the wood bake, lower the contrast of the dark rings, and add fine pore streaks to the roughness and normal maps.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=3`
- **Blind Identification**: A tall bar stool for a high counter: pale round wooden seat on a dark wooden collar, four splayed dark wooden legs with a turned bead near the top, and a brass foot ring held to each leg by a brass band. The object and its purpose were clear before reading metadata, and all four feet are now in frame.
- **Summary**: PASS: all five mandatory round 1 findings are fixed; the seat screws now run 15.4 mm into the seat, each bracket is one solid with a real bore for the foot ring, the screw heads and main curves are clean, and LOD1 matches the FBX. Three optional S3 items remain: faceted rivet heads, stair-stepped walnut grain up close, and a cross-section panel that is capped incorrectly.

### Structural Review

- **fastening**: PASS - The seat screws now pass through the collar and 15.4 mm into the seat, the brackets are riveted into the legs, and the leg tenons sit inside the collar.
- **load_path**: PASS - Seat load runs through the collar, tenons, legs and glides to the floor. Foot load runs from the ring through the knuckle bores, webs, bands and rivets into the legs.
- **stability**: PASS - Centre of mass is (0, 0, 0.528) m and glide centres sit at about +/-0.1885 m in x and y, giving a tipping angle of about 20 degrees.
- **material_grain_direction**: PASS - Leg grain follows each splayed leg's axis. Seat and collar grain runs in plane, and the seat rim is consistent with the grain on top.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Dished round seat | PASS |
| P02 | Ring collar under seat, with a real central opening | PASS |
| P03 | Turned legs with bead x4: bead is now round, round 1 F04 resolved | PASS |
| P04 | Foot glides x4 | PASS |
| P05 | Brass foot ring (closed loop) | PASS |
| P06 | One-piece brackets x4 (band, web and bored knuckle): shard and scalloped rim are gone, round 1 F02 and F04 resolved | PASS |
| P07 | Band rivets x8: sound, heads slightly faceted (F01) | PASS |
| P08 | Seat screws x4: length and head seating fixed, round 1 F01 and F03 resolved | PASS |
| P09 | Normals and UV0 checker: no red faces or severe stretch in the one view provided | PASS |
| P10 | LOD1 mesh: no dark damage at the collar or leg tops, round 1 F05 resolved | PASS |
| P11 | FBX and GLB re-imports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Foot glides x4 <-> Floor | grounding | PASS | All four glides have min z = 0.0000 m, and Macro 4 shows a contact shadow with no float. |
| J02 | Legs x4 <-> Foot glides x4 | inset glide | PASS | Bounds overlap by 2.2 mm (leg min z 0.0040 m, glide max z 0.0062 m). |
| J03 | Leg tenons x4 <-> Ring collar | mortise | PASS | Tenon tops reach z = 0.7077 m inside a collar spanning 0.6754-0.7118 m, about 32 mm of engagement. The left cross-section panel shows them seated, and Macro 3 shows no gap at the entry. |
| J04 | Seat <-> Ring collar | fastener | PASS | All four screw tips reach z = 0.7262 m, which is 15.4 mm into the seat (seat min z 0.7108 m). No tip shows on the seat top in the hero or top view. |
| J05 | Bracket bands x4 <-> Legs x4 | wrap band with rivets | PASS | The band wraps the leg with no visible gap in Macros 1 and 2. Each rivet is about 11 mm long and runs through the band into the leg. |
| J06 | Bracket knuckle <-> Band | one-piece web | PASS | Macro 2 shows a clean web and no protruding corner. 220 vertices and 444 triangles match one closed solid with two through-openings, one for the leg and one for the ring. |
| J07 | Foot ring <-> Knuckle bores x4 | captured ring | PASS | The ring is a closed loop running through all four bores. Macro 2 shows a thin clearance at the knuckle mouth, under 1 mm by estimate, which reads as a slip fit. |
| J08 | Seat screw heads x4 <-> Collar underside | proud screw head | PASS | Macro 3 shows a complete low brass dome with no black texels at its edge. |

### Findings

- **F01 [S3]** — `rivet_0_0 to rivet_3_1 (04_closeup_joints.png, Macro 1); foot ring and collar edge (Macros 2 and 3)`
  - *Observed*: The rivet heads appear to be 8-sided and look like small lumpy polygons, where round 1 showed smooth domes. This follows from the round 1 advice to cut their triangles. The foot ring and the collar's outer edge also show slight straight segments.
  - *Impact*: The rivets are about 8 mm wide, so this shows only at macro distance and does not affect the stool's silhouette.
  - *Fix*: Optional: model each rivet as one closed shell with a 12-sided, two-ring dome and a short hidden shank. That takes about 70 triangles, against 72 now.
- **F02 [S3]** — `Walnut texture on the legs and collar underside (04_closeup_joints.png, Macros 1, 3 and 4)`
  - *Observed*: The 2048 px bake is sharper than in round 1, but the dark grain bands still have stair-stepped edges and form contour-map-like rings on the collar underside.
  - *Impact*: The material clearly reads as wood at normal distance; the grain looks slightly pixelated up close.
  - *Fix*: Optional: soften the light-to-dark transition in the ring pattern, bake at 4096 px and downsample to 2048 px, and slightly lower the contrast of the dark rings.
- **F03 [S3]** — `05_cross_section.png, right panel (evidence image, not the mesh)`
  - *Observed*: As in round 1, the cut cap fills the inside of the foot ring with a solid orange disc. Every other view shows an open ring.
  - *Impact*: The band wall and the ring's fit cannot be measured from this panel. They were checked instead from Macros 1 and 2 and from the bracket's vertex and triangle counts.
  - *Fix*: Optional: replace the horizontal cut with a vertical cut through one leg's diagonal plane (x = y), which would show the tenon, band, knuckle, ring and glide in one section.
