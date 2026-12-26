# Independent Adversarial 3D Review — `office-footrest`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T11:23:43+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: Low circular storage stool or ottoman with a dark padded lid, pale wood shell and brown side pull. Without a scale cue it also resembles a lidded round box.
- **Summary**: The anonymous image reads as a small ottoman. A 390 mm padded crown over a 270 mm high body with a recessed floor ring and side grip is consistent with a footrest. The construction is fixed, with no usable storage volume. Isolated strap ends and matching root shadows were checked separately. The dark pad, light drum and curved pull remain distinct in repeated small views.

### Structural Review

- **fastening**: Foot, drum, cushion seat and piping are regions of one closed mesh. A separate thick strap has two ends inset into the drum. Concealed anchoring is geometrically plausible. There are no exposed screws or extension through another surface.
- **load_path**: The crowned top narrows to radius 177 at Z 201 to 199 and transfers load through the drum to the 20 high foot. At radius 173 a vertical ray passes through continuous material from Z 20 to about 255.4. The outer reveal is limited to the rim.
- **stability**: The center underside is recessed to Z 3. The actual Z 0 annular contact spans radii 141 to 155 with areas 12997.86 and 12952.76 square mm on full and reduced meshes. Projected uniform volume centroid (8.376,-0.071) stays 154.67 and 154.27 mm inside their support hulls.
- **material_grain_direction**: Pronounced wavy bands on the pale drum change into end grain on opposing sides and straight lines on the underside. There is no isolated rotated patch across the wall. The padded crown carries a fine weave and contrasting piping. The leather-colored loop has a distinct smoother finish.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Recessed round foot and dark floor ring | PASS |
| 0b | Pale wooden drum and top shoulder | PASS |
| 0c | Fabric crown, raised piping and support neck | PASS |
| 1 | Brown side strap with softened edges and two captive ends | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0a to floor | Ring contact | PASS | 128 and 72 vertices at Z 0. Vertical samples at radii 142 and 152 reach ground, those at 132 and 158 first meet Z 3 and 20. |
| J02 | 0a to 0b | Integral inset plinth | PASS | The profile goes from radius 155 at Z 20 to 183 at the same height before the outer roundover. No open disk or coincident cap. |
| J03 | 0b to 0c | Broad central cushion support | PASS | The gap outside the central seat measures 2.42 full and 2.40 reduced near radius 181 on the side opposite the grip. Inward of the 177 radius neck there is no gap. |
| J04 | 0c piping to crown | Continuous raised welt | PASS | Radii 192 at Z 215.2, 195 at 218 and 192.2 at 220.9 form a real ridge between the fabric lobes. |
| J05 | 1 lower end to 0b | Lower embedded tab | PASS | Along the grip direction (-0.866025,-0.5) the cap is at 178. Lower crossings lie at 191.510 to 191.897 full, 191.038 to 192 reduced, Z 81.40 to 86.60 across width 22. |
| J06 | 1 upper end to 0b | Upper embedded tab | PASS | Same radial insertion at Z 174.40 to 179.60. Upper and lower entries stay clear of the shoulder and plinth. At Z 125 clear depth is 41.76 full and 41.56 reduced before a 5.20 thick strap. |
| J07 | proxy to 0a and 0c | Simple floor and height registration | PASS | Bottom and apex heights coincide with the display mesh. The octagonal bottom supports the projected center without tilting. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
