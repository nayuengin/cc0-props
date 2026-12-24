# Independent Adversarial 3D Review — `brass-bankers-lamp`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=5`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=3`, `S3=4`
- **Blind Identification**: A brass banker's / library desk lamp: stepped oval base, S-curved stem, half-cylinder tinted glass shade on a yoke, glowing bulb in a brass socket, bead pull chain, and a coiled brown cord with a two-blade plug. Object and use were clear at once, but the shade read as pale grey-teal and almost clear, not as the green glass expected on this type of lamp.
- **Summary**: The structure is sound: every joint is seated, the cord and chain are traced at both ends, and the lamp is stable and grounded. It is rejected for a washed-out shade that differs between export formats, a visibly segmented gooseneck, and thumbscrews that break down at close range.

### Structural Review

- **fastening**: PASS - Every joint has a modelled fastener, collar or seat, and no load-bearing part is only surface-glued.
- **load_path**: PASS - Glass and socket to yoke, hub, gooseneck, collar, base and felt pad is continuous in both sections.
- **stability**: PASS - Centre of mass is inside the base footprint with a 58.5 mm margin.
- **material_grain_direction**: N/A - No wood parts.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | felt_pad | PASS |
| P02 | stepped_base | PASS |
| P03 | arm_collar | PASS |
| P04 | gooseneck_arm | FAIL |
| P05 | yoke_hub | PASS |
| P06 | hub_screw_stud + hub_screw_head | FAIL |
| P07 | shade_yoke | PASS |
| P08 | left/right washer + screw_stud + screw_head | FAIL |
| P09 | emerald_glass_shade | FAIL |
| P10 | socket_nipple + lamp_socket | PASS |
| P11 | edison_bulb | PASS |
| P12 | chain_spout + chain_balls + chain_wire + acorn_finial | PASS |
| P13 | cord_grommet + braided_cord | PASS |
| P14 | plug_body + plug_blade_l + plug_blade_r | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | felt_pad <-> ground | grounding | PASS | Pad underside at z=0.000; continuous contact line in Macro 1. |
| J02 | stepped_base <-> felt_pad | seated pad | PASS | 2.5 mm bbox overlap (base underside 0.0025, pad top 0.005). |
| J03 | gooseneck_arm <-> stepped_base / arm_collar | socketed stem with collar | PASS | Arm runs 5.2 mm into the base and is held by the collar up to z=0.0545; the seat is visible in the left section. |
| J04 | gooseneck_arm <-> yoke_hub | stem seated in hub | PASS | 4.5 mm bbox overlap in Y. |
| J05 | shade_yoke <-> yoke_hub + hub_screw | strap clamped by thumbscrew | PASS | Strap passes through the hub and the screw stud enters the hub by 8 mm. |
| J06 | emerald_glass_shade <-> yoke via side studs and washers | pivot fastener through glass | PASS | Studs pass through the glass end walls into the yoke arms on both sides; washers bear on the outer glass face. |
| J07 | lamp_socket <-> socket_nipple <-> shade_yoke | threaded nipple mount | PASS | Nipple overlaps the socket by 2.5 mm and reaches into the right yoke arm. |
| J08 | edison_bulb <-> lamp_socket | bulb in socket | PASS | 4.5 mm bbox overlap; continuous in the right section. |
| J09 | pull chain <-> chain_spout and acorn_finial | both chain ends traced | PASS | Top bead sits in the spout and the last bead enters the acorn by 1.9 mm. The chain clears the yoke strap. |
| J10 | braided_cord <-> cord_grommet <-> stepped_base | cord entry with grommet | PASS | Cord passes through the brass grommet and into the base. |
| J11 | braided_cord <-> plug_body <-> plug blades | strain relief and blade seating | PASS | Cord ends in the moulded strain relief; blades are embedded by 5 mm. |

### Findings

- **F01 [S2]** — `emerald_glass_shade - 01 hero, 02 all views, 06 re-import`
  - *Observed*: In the authored renders and the GLB re-import the shade is a pale grey-teal haze with green only near the bulb. The FBX and LOD1 re-imports show a clearly darker, more saturated green. meta.json describes emerald glass.
  - *Impact*: The green shade is what identifies a banker's lamp, and here it reads as frosted clear plastic. The delivered formats also disagree with each other, so material parity fails.
  - *Fix*: Deepen the glass colour and raise its opacity until the hero reads as emerald at first glance. Use values that survive both exporters (base colour plus alpha, not a transmission-only tint) so the authored, FBX, LOD1 and GLB renders match, then re-render 01, 02 and 06.
- **F02 [S2]** — `gooseneck_arm - 02 Right and Left views, 05 left section; also stepped_base ends in Macro 1 and Macro 4`
  - *Observed*: The S-curve breaks into straight segments with visible corners, clearest on the upper bend. The tight ends of the oval base show similar corners up close.
  - *Impact*: The stem is the main silhouette line of the lamp, so the corners show at normal viewing distance.
  - *Fix*: Space the arm rings by curvature: more rings through the upper bend, fewer on the nearly straight lower stem. Do the same for the base outline, with more points at the tight ends. Only 38 triangles are free under the 5000 limit, so take any extra from the straight run of the cord or the shade.
- **F03 [S2]** — `hub_screw_head, left_screw_head, right_screw_head - Macro 2 and Macro 3`
  - *Observed*: The screw heads look like low-poly nuts with broken light and dark triangles, and no knurl is legible. metrics.json gives 60 vertices per head. The socket shell in Macro 2 also has a coarse polygonal outline.
  - *Impact*: meta.json promises knurled thumbscrews as real geometry. The heads do not hold up at close range, where the shade pivots draw the eye.
  - *Fix*: Rebuild each head as a clean cylinder with a chamfered rim and hard normals at the rim. Then either model regular flutes with flat-shaded sides or carry the knurl in the normal map. Check the shading again in Macro 2 and Macro 3.
- **F04 [S3]** — `yoke_hub to lamp_socket`
  - *Observed*: The mains cord enters the base correctly, but there is no route for the supply wire from the hub to the socket: the yoke is a thin flat strap and no wire is shown.
  - *Impact*: A careful viewer will notice that the bulb has no power feed. No visible cord end is left loose.
  - *Fix*: Optional: run a thin wire or tube from the hub along the yoke to the socket nipple, with a ferrule at each end.
- **F05 [S3]** — `braided_cord - Macro 4`
  - *Observed*: The cord looks like a smooth brown rubber hose. No weave is visible, although meta.json calls it fabric, and the coil shows slight corners.
  - *Impact*: The fabric material is lost at close range.
  - *Fix*: Optional: add a fine braid pattern to the cord's normal and albedo.
- **F06 [S3]** — `LOD1 - 06 re-import`
  - *Observed*: LOD1 saves only 18 percent (4962 to 4062 triangles), and the top deck of the base has a smeared highlight that LOD0 does not have.
  - *Impact*: Small performance gain and a slight shading change at the switch.
  - *Fix*: Optional: reduce the chain, cord and shade further in LOD1 and preserve the base step edges.
- **F07 [S3]** — `edison_bulb - 01 hero and Macro 3`
  - *Observed*: The lit bulb is a flat cream shape without shading or a filament, and its outline shows straight segments in Macro 3.
  - *Impact*: It still reads as a lit bulb, but looks like a cut-out up close.
  - *Fix*: Optional: add an emission gradient or filament glow, and place more rings on the bulb shoulder.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=5`
- **Blind Identification**: A brass banker's / library desk lamp: stepped oval base, S-curved stem, half-cylinder emerald green glass shade with a fluted pivot screw at its end, a lit bulb visible through the glass, a bead pull chain with a finial, and a coiled brown cord with a two-blade plug. Object and use were clear at once, and the green shade now identifies the lamp type immediately.
- **Summary**: PASS: all three R1 S2 findings are resolved - the shade reads as emerald and matches across FBX, LOD1 and GLB, the gooseneck is a smooth curve, and the thumbscrews have clean, regular flutes. No new S0-S2 defect was found; five optional S3 items remain, mainly the flat bulb, the missing cord weave and the small LOD1 saving.

### Structural Review

- **fastening**: PASS - Every joint has a modelled fastener, collar or seat, and no load-bearing part is only surface-glued.
- **load_path**: PASS - Glass and socket to yoke, hub, gooseneck, collar, base and felt pad is continuous across the two sections.
- **stability**: PASS - Centre of mass is inside the base footprint with a 58.2 mm margin.
- **material_grain_direction**: N/A - No wood parts.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | felt_pad | PASS |
| P02 | stepped_base (R1 F02 resolved: no obvious corners at the tight ends) | PASS |
| P03 | arm_collar | PASS |
| P04 | gooseneck_arm (R1 F02 resolved: upper bend is a smooth curve in the Right and Left views) | PASS |
| P05 | yoke_hub | PASS |
| P06 | hub_screw_stud + hub_screw_head (R1 F03 resolved: regular flutes) | PASS |
| P07 | shade_yoke | PASS |
| P08 | left/right washer + screw_stud + screw_head (R1 F03 resolved: regular flutes with a clean chamfered cap) | PASS |
| P09 | emerald_glass_shade (R1 F01 resolved: reads as emerald in the hero, FBX, LOD1 and GLB renders) | PASS |
| P10 | socket_nipple + lamp_socket | PASS |
| P11 | edison_bulb (optional polish in F01) | PASS |
| P12 | chain_spout + chain_balls + chain_wire + acorn_finial | PASS |
| P13 | cord_grommet + braided_cord (optional polish in F02) | PASS |
| P14 | plug_body + plug_blade_l + plug_blade_r | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | felt_pad <-> ground | grounding | PASS | Pad underside at z=0.000 with a continuous contact line in Macro 1. Cord and plug also start at z=0.000. |
| J02 | stepped_base <-> felt_pad | seated pad | PASS | 2.5 mm bbox overlap (base underside 0.0025, pad top 0.005). A thin dark line under the rear half of the base in the left section is at the limit of image resolution; no gap is visible in Macro 1 or Macro 4. |
| J03 | gooseneck_arm <-> stepped_base / arm_collar | socketed stem with collar | PASS | Arm foot at z=0.030 is 5.2 mm below the deck top (0.0352), and the collar surrounds it up to z=0.0545. |
| J04 | gooseneck_arm <-> yoke_hub | stem seated in hub | PASS | 4.4 mm bbox overlap in Y; continuous in the left section and in Macro 3. |
| J05 | shade_yoke <-> yoke_hub + hub_screw | strap clamped by thumbscrew | PASS | Strap passes through the hub body and the screw stud enters the hub by 8.1 mm. |
| J06 | emerald_glass_shade <-> yoke via side studs and washers | pivot fastener through glass | PASS | On both sides the stud (/x/ 0.1124-0.1224) crosses the glass end wall (outer face 0.119) into the yoke arm (outer face 0.1162). Washers bear on the outer glass face. |
| J07 | lamp_socket <-> socket_nipple <-> shade_yoke | threaded nipple mount | PASS | Nipple overlaps the socket by 2.5 mm and runs to the right yoke arm; continuous in Macro 3 and the right section. |
| J08 | edison_bulb <-> lamp_socket | bulb in socket | PASS | 4.5 mm bbox overlap; no gap at the socket mouth in Macro 3. |
| J09 | pull chain <-> chain_spout and acorn_finial | both chain ends traced | PASS | Top bead sits in the spout and the last bead enters the acorn by 1.9 mm. The chain clears the yoke strap by about 16 mm in Y. |
| J10 | braided_cord <-> cord_grommet <-> stepped_base | cord entry with grommet | PASS | Cord runs 8.5 mm into the base through the brass grommet, which is seated 3.5 mm into the base. |
| J11 | braided_cord <-> plug_body <-> plug blades | strain relief and blade seating | PASS | Cord ends in the moulded strain relief in Macro 4; both blades are embedded by 5 mm. |

### Findings

- **F01 [S3]** — `edison_bulb - Macro 3, 01 hero and 02 views`
  - *Observed*: The lit bulb is one flat cream tone with no gradient or filament, and its lower outline in Macro 3 shows straight segments. Through the green shade it appears as a flat pale shape. Carried over from R1 F07.
  - *Impact*: It still reads as a lit bulb, but looks like a cut-out at close range.
  - *Fix*: Optional: add a gradient to the emission map, brightest at the middle and softer toward the neck, and move rings from the neck to the shoulder. Only 2 triangles are free under the 5000 limit, so keep the change triangle-neutral.
- **F02 [S3]** — `braided_cord - Macro 4`
  - *Observed*: The cord is a smooth matte brown with faint mottling and no visible weave, although meta.json calls it fabric. The coil outline shows corners, clearest at its right end. Carried over from R1 F05.
  - *Impact*: The cord reads as rubber rather than woven fabric at close range. It looks correct at hero distance.
  - *Fix*: Optional: add a fine braid to the cord's normal and albedo maps, and shift cord rings from the straight leads into the loops.
- **F03 [S3]** — `yoke_hub to lamp_socket - Macro 3`
  - *Observed*: There is still no route for the supply wire from the hub to the socket: the yoke is a flat strap and no wire is modelled. Carried over from R1 F04.
  - *Impact*: A careful viewer will notice that the bulb has no power feed. No visible cord end is left loose.
  - *Fix*: Optional: run a thin wire along the yoke from the hub to the socket nipple with a ferrule at each end, using triangles saved on the cord or shade.
- **F04 [S3]** — `LOD1 - 06 re-import`
  - *Observed*: LOD1 keeps 4152 of 4998 triangles, a saving of 17 percent, and the top deck of the base has a smeared highlight that the FBX and GLB renders do not show. Carried over from R1 F06.
  - *Impact*: Small performance gain and a slight shading change at the switch. Shape, supports and materials all match.
  - *Fix*: Optional: reduce the chain, cord and shade further in LOD1 and preserve the base step edges.
- **F05 [S3]** — `right_washer in Macro 2; lamp_socket end cap, chain beads and acorn cap in Macro 3`
  - *Observed*: These small turned parts still have polygonal outlines. metrics.json gives 28 vertices per washer and 168 vertices for the whole bead chain.
  - *Impact*: Noticeable only at macro range; each part still reads correctly.
  - *Fix*: Optional: if triangles are freed elsewhere, spend them on the washers first, because they sit beside the thumbscrews where the eye goes.
