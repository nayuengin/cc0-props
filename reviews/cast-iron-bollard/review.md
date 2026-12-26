# Independent Adversarial 3D Review — `cast-iron-bollard`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T13:21:38+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A dark green cast-metal street bollard with a domed cap, twin gold rings and a wide ornamented circular foot.
- **Summary**: The broad, weighted foot, taper and paired bright rings identify a bollard from all sides. The dark shaft and double step below the dome survive grayscale, alternate light and ten small projections. The reduced relief is more angular in isolation but retains all sixteen lobes. No missing support or persistent edge contamination found.

### Structural Review

- **fastening**: Continuous casting from sole to pole of the dome. Relief and both bands follow the same indexed surface. No loose rings, fasteners or independent cap requiring an unseen fixture.
- **load_path**: The dome feeds into a neck of nominal diameter 136, broadening through the taper and lower shoulder to a flat foot. The sections are filled across the axis with no breaks.
- **stability**: Centered volume centroids at Z255.559 and 255.340 project inside the 32 and 20 sided sole polygons at Z0. Margins 164.205 and 162.969, footprint areas 84981.35 and 84129.88 mm2. The separate collision file also rests on a broad centered face.
- **material_grain_direction**: Fine nondirectional cast texture across the dark finish. Brighter, smoother metallic bands follow the raised horizontal rims. Pole compression does not redirect a distinctive motif.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Solid sole and chamfered drum | PASS |
| 0b | All sixteen lobes and recessed lower collar | PASS |
| 0c | Shoulder and tapered shaft | PASS |
| 0d | Lower ring, recessed waist and upper ring | PASS |
| 0e | Upper lip and round crown | PASS |
| C0-C2 | Base, stem and cap collision hulls | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Sole to ground | Broad flat bearing | PASS | Z0 cap at radius 165 on both displayed meshes, no projecting center or lower edge. |
| J02 | Drum to relief | Integral ledge | PASS | Outer radius 170 rolls back along the top ledge before the lobes start. Four circumferential close views show no gaps. |
| J03 | Relief to shaft shoulder | Load through integral core | PASS | At Z92 all sixteen peaks reach radius 153 from valleys at 135 in both levels. The grooves return to a continuous collar at Z111-119. |
| J04 | Shoulder to taper | Solid change of section | PASS | Lower flare narrows into the stem before reaching radius 69 at Z551. No opposing surfaces or hidden joint. |
| J05 | Shaft to lower band | Raised finish on casting | PASS | Z567-587 rolls to radius 77 with no separate floating skin. |
| J06 | Lower band to waist to upper band | Clear dark cutback | PASS | Z590-608 radius 68, second band Z611-631. Both remain distinct from below and above. |
| J07 | Upper ring to crown | Continuous stepped lip | PASS | Dark neck above Z634 expands to radius 87 under the dome, returning to a closed pole at Z766. |
| J08 | C0 to C1 to C2 and ground | Static collision support | PASS | Connected face footprints at Z146 and Z560. Entire octagon on ground, no extra height below or above. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
