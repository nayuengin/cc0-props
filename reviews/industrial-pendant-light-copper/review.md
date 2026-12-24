# Independent Adversarial 3D Review — `industrial-pendant-light-copper`

- **Final Verdict**: **PASS** (Round 1)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=6`

## Round 1 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=6`
- **Blind Identification**: A ceiling pendant lamp with a copper bell shade, a slotted brass gallery, a dark cloth cord and a stepped brass ceiling canopy with two mounting screws. Its use as overhead lighting was clear at once, even though the bulb cannot be seen from this angle.
- **Summary**: PASS: the lamp is recognisable at once, both cord ends are anchored in real fittings, the gallery slots and hollow canopy are true geometry, and an unbroken load path runs from the shade to the ceiling screws. Six optional items remain, of which the LOD1 underside check in F05 should be done first because the evidence does not show it.

### Structural Review

- **fastening**: PASS - Every load-bearing connection is seated, screwed or bolted. No part is only laid against a surface.
- **load_path**: PASS - The weight runs from shade and guard through the flange, gallery posts and dome into the cord, then to the mounting plate and ceiling screws.
- **stability**: PASS - The lamp hangs on its own axis (centre of mass at x = y = 0). In the display pose it rests on the full rim with a 169 mm margin.
- **material_grain_direction**: PASS - Spinning lines on the copper run around the shade axis, as they should on a spun part.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | shade - spun copper dome with white enamel interior and rolled rim | PASS |
| P02 | collar_flange, vented_collar and collar_dome - slotted brass gallery | PASS |
| P03 | lamp_socket and bulb_screw_base | PASS |
| P04 | bulb_glass, filament_stem and filament_0 to filament_9 | PASS |
| P05 | braided_cord | PASS |
| P06 | strain_relief, canopy_step and canopy_cup | PASS |
| P07 | canopy_mounting_plate and two plate screws | PASS |
| P08 | guard_standoff_0 to guard_standoff_5 and their hex bolts | PASS |
| P09 | guard_rib_0 to guard_rib_5, guard_hub_ring and guard_mid_ring | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | shade rim <-> ground | grounding in display pose | PASS | The full rolled rim rests at z = 0. The wire guard stays 4.3 mm above the floor. |
| J02 | braided_cord <-> canopy_mounting_plate | upper cord anchor | PASS | The section shows the cord running through the hollow canopy cup and ending inside the mounting plate. |
| J03 | braided_cord <-> strain_relief and canopy_step | cord exit fitting | PASS | The cord leaves through a tapered brass strain relief. The strain relief overlaps the canopy step by 2.5 mm. |
| J04 | braided_cord <-> collar_dome and lamp_socket | lower cord anchor | PASS | The cord enters the neck of the dome and ends 7.5 mm inside the top of the socket. Both cord ends are accounted for. |
| J05 | collar_dome <-> vented_collar | seated and brazed | PASS | The posts between the slots seat 1 mm into the dome skirt. The slots are real openings; background light shows through them in Macro 3. |
| J06 | vented_collar <-> collar_flange | seated and brazed | PASS | 2.2 mm vertical overlap. |
| J07 | collar_flange <-> shade neck | clamped neck opening | PASS | The flange passes through the neck opening and overlaps the shade edge from above and inside. |
| J08 | bulb_screw_base <-> lamp_socket | screw socket | PASS | 18 mm of the 23 mm base sits inside the socket. |
| J09 | bulb_glass <-> bulb_screw_base | cemented neck | PASS | The glass neck sits 7 mm inside the base. |
| J10 | filaments <-> filament_stem | wire support | PASS | The ten strands form a closed zigzag: upper ends meet the stem and lower ends meet in pairs. |
| J11 | guard_standoffs <-> shade flare | bolted fastening | PASS | Six bolts pass through the flare, with a hex head outside and a standoff inside. |
| J12 | guard_ribs <-> standoffs, guard_mid_ring and guard_hub_ring | welded wire guard | PASS | Every rib ends in a standoff at one end and in the hub ring at the other. The section shows one rib continuous from side to side. |
| J13 | plate screws <-> canopy_cup and canopy_mounting_plate | ceiling fastening | PASS | Heads sit under the cup, and the shafts pass through the plate and stand 12 mm above the canopy to enter the ceiling. |

### Findings

- **F01 [S3]** — `Canopy tiers, gallery flange and shade rim (04 Macro 1, 3 and 4)`
  - *Observed*: The circular edges show straight segments at macro range, most clearly on the two largest canopy tiers. In the hero and multiview images the same outlines look round.
  - *Impact*: Minor for a fixture that hangs at or near ceiling height.
  - *Fix*: Optional. Raise the canopy parts to 28-32 radial segments. The mesh is at 4998 of 5000 triangles, so remove some profile rings from the shade first.
- **F02 [S3]** — `Canopy screw heads (04 Macro 4)`
  - *Observed*: The slot is so wide for the head that the right-hand screw looks like a broken ring and the left-hand one like a small square hole.
  - *Impact*: Reads as damaged hardware in close-up.
  - *Fix*: Optional. Narrow the slot to about one fifth of the head diameter, or use a plain domed head.
- **F03 [S3]** — `Highlight band on the copper shade (04 Macro 1 and 2)`
  - *Observed*: The fine spinning lines break into a regular comb-like pattern where the highlight falls.
  - *Impact*: Normal-map aliasing that shows at macro range only.
  - *Fix*: Optional. Unwrap the shade as a straight strip so the rings follow texel rows, or weaken the ring normals.
- **F04 [S3]** — `Patina on the brass canopy and copper shade (02 front, back and side views)`
  - *Observed*: Long, soft horizontal streaks make the canopy band in particular look a little like wood grain at mid distance. The patina does vary with height, deeper at the crown and cleaner at the rim, so it is not uniform grime.
  - *Impact*: Slightly weakens the metal reading at mid distance. Copper and brass are still clearly distinguishable.
  - *Fix*: Optional. Shorten and soften the streaks, and let some tarnish gather around the guard bolts and under the gallery flange.
- **F05 [S3]** — `LOD1 (06 middle panel; metrics.json totals)`
  - *Observed*: The rolled rim is brighter at the lower right than in the FBX and GLB panels. The vertex and triangle totals also give an Euler sum of 66 for LOD1 against 68 for LOD0, which suggests that one small closed shell was dropped or altered. LOD1 is shown only from above, so its guard, bulb and filaments could not be checked. This is an open check, not a confirmed defect.
  - *Impact*: Possible small change at the LOD switch. Canopy, cord, gallery slots and shade are all intact in the LOD1 panel. LOD1 also saves only about 13 percent of the triangles.
  - *Fix*: Render LOD1 from below and compare its number of closed shells with LOD0. If a guard part is missing, treat it as S1 and rebuild LOD1. Keep the original rim normals when decimating.
- **F06 [S3]** — `bulb_glass (05 both sections)`
  - *Observed*: The bulb is one closed outer surface without an inner wall, so the section shows it as a filled volume.
  - *Impact*: Fine for alpha-blended real-time glass. A renderer with refraction would treat it as a solid lens.
  - *Fix*: Optional. Add an inner glass wall only if refractive rendering is planned.
