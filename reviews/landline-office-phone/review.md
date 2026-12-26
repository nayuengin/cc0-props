# Independent Adversarial 3D Review — `landline-office-phone`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T13:42:48+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A cream corded desktop telephone with a dark handset, a coiled cord, twelve push buttons and a blue clock display reading 12:00.
- **Summary**: REJECT. The desk phone reads clearly and stands on all four pads. Pale triangular streaks run from the bottom plate down the dark pad walls on every foot, even in unlit albedo.

### Structural Review

- **fastening**: The wedge has a bottom plate, raised keys and a recessed display. The two receiver seats and both cord entries share closed loops with the adjacent surfaces. The housing has depth for the switches and internal cord anchors. The receiver and keys depict a stationary on-hook state.
- **load_path**: The receiver bears on two broad seats. The shell carries them to the plate and four flared pads. The cord hangs between its two entries without acting as a leg.
- **stability**: Full and LOD1 have four flat contact polygons of 186.49 and 171.30 square mm each at z=0. The projected uniform-volume centroid clears the support boundary by 57.99 and 56.84 mm respectively.
- **material_grain_direction**: Moulded plastic, glass and rubber require no directional grain. Screen roughness at (38.1,59.6) is 42/255 against about 100 on the deck, with a flatter sheen on the feet. The four pad boundaries fail the unlit test.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P0,1,14,21 | Wedge, plate, left panel and recessed screen | PASS |
| P2 | Key * | PASS |
| P3 | Key 0 | PASS |
| P4 | Key # | PASS |
| P5 | Key 7 | PASS |
| P6 | Key 8 | PASS |
| P7 | Key 9 | PASS |
| P8 | Key 4 | PASS |
| P9 | Key 5 | PASS |
| P10 | Key 6 | PASS |
| P11 | Key 1 | PASS |
| P12 | Key 2 | PASS |
| P13 | Key 3 | PASS |
| P15,16,19 | Receiver, two ends and arched grip | PASS |
| P17,18 | Rear and front receiver seats | PASS |
| P20 | Coiled lead and two through-wall entries | PASS |
| P14 feet | Four dark rubber feet | FAIL F01 |
| C0-20 | Compound collision mesh | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | P1 to P2 | Raised key * | PASS | Both meshes share all eight edges of the 28 x 18.2 footprint. Crown rises 5.76 vertically above the local deck. Legend centered and clear. |
| J02 | P1 to P3 | Raised key 0 | PASS | Both meshes share all eight edges of the 28 x 18.2 footprint. Crown rises 5.76 vertically above the local deck. Legend centered and clear. |
| J03 | P1 to P4 | Raised key # | PASS | Both meshes share all eight edges of the 28 x 18.2 footprint. Crown rises 5.76 vertically above the local deck. Legend centered and clear. |
| J04 | P1 to P5 | Raised key 7 | PASS | Both meshes share all eight edges of the 28 x 18.2 footprint. Crown rises 5.76 vertically above the local deck. Legend centered and clear. |
| J05 | P1 to P6 | Raised key 8 | PASS | Both meshes share all eight edges of the 28 x 18.2 footprint. Crown rises 5.76 vertically above the local deck. Legend centered and clear. |
| J06 | P1 to P7 | Raised key 9 | PASS | Both meshes share all eight edges of the 28 x 18.2 footprint. Crown rises 5.76 vertically above the local deck. Legend centered and clear. |
| J07 | P1 to P8 | Raised key 4 | PASS | Both meshes share all eight edges of the 28 x 18.2 footprint. Crown rises 5.76 vertically above the local deck. Legend centered and clear. |
| J08 | P1 to P9 | Raised key 5 | PASS | Both meshes share all eight edges of the 28 x 18.2 footprint. Crown rises 5.76 vertically above the local deck. Legend centered and clear. |
| J09 | P1 to P10 | Raised key 6 | PASS | Both meshes share all eight edges of the 28 x 18.2 footprint. Crown rises 5.76 vertically above the local deck. Legend centered and clear. |
| J10 | P1 to P11 | Raised key 1 | PASS | Both meshes share all eight edges of the 28 x 18.2 footprint. Crown rises 5.76 vertically above the local deck. Legend centered and clear. |
| J11 | P1 to P12 | Raised key 2 | PASS | Both meshes share all eight edges of the 28 x 18.2 footprint. Crown rises 5.76 vertically above the local deck. Legend centered and clear. |
| J12 | P1 to P13 | Raised key 3 | PASS | Both meshes share all eight edges of the 28 x 18.2 footprint. Crown rises 5.76 vertically above the local deck. Legend centered and clear. |
| J13 | P0 to P1, P14 and P21 | Case closure | PASS | Deck, underside and side panel loops have 16/12, 20/16 and 4/4 joined edges in full/LOD1. No internal doubled cap. |
| J14 | P1 deck to LCD | Seat display below rim | PASS | z minus 0.35y is 58 on deck, 58.91 on rim and 56.50 at the display. The step is present in both exports. |
| J15 | P15 and P19 to P16 | Receiver caps and grip | PASS | Each end joins on 12/8 edges. At x=-54.4, y=5.5 the grip section spans z=79.155..104.466 and clears the deck by 19.23. |
| J16 | P1 to P17 to P16 | Rear support | PASS | 34 x 24 footprint, vertical height 4.2 to 4.6 with two complete rectangular loops. |
| J17 | P1 to P18 to P16 | Front support | PASS | 34 x 19 footprint, height 3.95 to 4.3. Both ends bear on the slope. |
| J18 | P19 to P20 | Receiver cable outlet | PASS | Loop centred at (-54,-66,52), diameter 6.06 across the circumscribed circle. Five shared sides in full, four in LOD1. |
| J19 | P20 turns to P21 | Cable travel and case inlet | PASS | Traced all 57/49 rings to the shared entry loop at (-88,-26,15). Centreline lengths 278.69/282.39, tightest three-point radii 4.44/4.74. Faceted bends remain closed with no crossing. Lowest points z=11.99/12.12. |
| J20 | P14 foot at (-65, -53) to base | Seat rubber against plate | FAIL F01 | Joined rim radius 10 at z=5 and flat contact at z=0. Cream spikes intrude onto the dark sidewall. |
| J21 | P14 foot at (82, -53) to base | Seat rubber against plate | FAIL F01 | Joined rim radius 10 at z=5 and flat contact at z=0. Cream spikes intrude onto the dark sidewall. |
| J22 | P14 foot at (-65, 71) to base | Seat rubber against plate | FAIL F01 | Joined rim radius 10 at z=5 and flat contact at z=0. Cream spikes intrude onto the dark sidewall. |
| J23 | P14 foot at (82, 71) to base | Seat rubber against plate | FAIL F01 | Joined rim radius 10 at z=5 and flat contact at z=0. Cream spikes intrude onto the dark sidewall. |
| J24 | C9-12 to C0 and floor | Match actual support | PASS | Each foot meets C0 at z=5 and the floor at z=0, with the same centre as its display counterpart. |

### Findings

- **F01 [S2]** — `P14, upper sidewalls of all four rubber feet. Example full triangle 921 and LOD1 triangle 610.`
  - *Observed*: Low oblique albedo projections show repeated pointed cream streaks descending from the plate. At (-55.188,-53,4.5), UV (0.09473,0.65152), bilinear RGB reaches (150,144,132) against dark rubber near (36,36,38). At z=4.0 the red channel still reaches 103, one mm below the join. Peak red at z=4.5 on the other feet is 139 to 147. The pattern persists with lighting and AO disabled.
  - *Impact*: The cream shell visibly bleeds into the rubber in underside close-ups. The streaks recur on all four supports in both levels of detail.
  - *Fix*: Separate and pad the foot walls from the plate at the material change, or remap and rebake that boundary to hold the full rubber tone down the wall. Recheck all four from grazing angles with bilinear albedo and roughness in both LODs.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T13:57:53+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: Corded desk telephone. Dark handset on the left, a coiled line curling around the front left corner, twelve raised dialing keys and a blue display reading 12:00.
- **Summary**: Corded desktop phone identifiable before disclosure. All twelve legends, the recessed blue readout, both receiver seats and the cord remain distinct across the two levels. Magnified pad rims retain dark rubber up to the cream shell. No actionable defect in the static exports.

### Structural Review

- **fastening**: One closed body. The raised keys, inset screen, flared pads, cord terminal rings and two receiver seats meet along actual shared boundaries. The handset is in its resting pose.
- **load_path**: The two 34 mm wide seats bridge the receiver to the inclined deck. The four walls carry it to the underside and all four pads. The flexible cord is clear of the table.
- **stability**: Both levels have four finite contact patches at z=0. The uniform-volume centroid projects 57.985 / 56.843 inside the support polygon. The proxy support has 57.865 margin for the full mesh centroid.
- **material_grain_direction**: Molded casing, charcoal receiver, rubber cord and pads have fine nondirectional variation. Upright key legends, four signal bars and 12:00 align with the incline. The glass is smoother than the bezel.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P0, P25 | Beveled wedge casing and cord-side wall | PASS |
| P1 | Inclined deck with recessed LCD, frame and printed readout | PASS |
| P14 | Underside panel | PASS |
| P2 | Raised dialing key * | PASS |
| P3 | Raised dialing key 0 | PASS |
| P4 | Raised dialing key # | PASS |
| P5 | Raised dialing key 7 | PASS |
| P6 | Raised dialing key 8 | PASS |
| P7 | Raised dialing key 9 | PASS |
| P8 | Raised dialing key 4 | PASS |
| P9 | Raised dialing key 5 | PASS |
| P10 | Raised dialing key 6 | PASS |
| P11 | Raised dialing key 1 | PASS |
| P12 | Raised dialing key 2 | PASS |
| P13 | Raised dialing key 3 | PASS |
| P15 | Tapered rubber pad at (-65,-53) | PASS |
| P16 | Tapered rubber pad at (82,-53) | PASS |
| P17 | Tapered rubber pad at (82,71) | PASS |
| P18 | Tapered rubber pad at (-65,71) | PASS |
| P19, P20, P23 | Handset ends and arched handle | PASS |
| P21 | Rear receiver seat | PASS |
| P22 | Front receiver seat | PASS |
| P24 | Coiled cord with two attachments | PASS |
| C0-C20 | Compound static collision envelope | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | P0 / P25 | Close the sidewall | PASS | Four shared enclosing edges in both levels, cord socket internal to the side panel. |
| J02 | P0 / P1 | Close the top | PASS | 16 / 12 shared edges around the z=58+0.35y deck. |
| J03 | P0 / P14 | Close the bottom | PASS | 20 / 16 shared edges around the z=5 panel. |
| J04 | P1 frame / LCD | Protect the screen | PASS | Continuous rim, z-0.35y=58.91. The 85.2 by 31.2 projected screen sits at 56.5, a 2.41 drop. No open edge or overprint across the rim. |
| J05 | P2 / P1 | Seat the key | PASS | Center (1,-48), 28 by 18.2 footprint, eight shared edges at both levels. Top rises 5.76 vertically. Legend * stays within its cap. |
| J06 | P3 / P1 | Seat the key | PASS | Center (37,-48), 28 by 18.2 footprint, eight shared edges at both levels. Top rises 5.76 vertically. Legend 0 stays within its cap. |
| J07 | P4 / P1 | Seat the key | PASS | Center (73,-48), 28 by 18.2 footprint, eight shared edges at both levels. Top rises 5.76 vertically. Legend # stays within its cap. |
| J08 | P5 / P1 | Seat the key | PASS | Center (1,-23.5), 28 by 18.2 footprint, eight shared edges at both levels. Top rises 5.76 vertically. Legend 7 stays within its cap. |
| J09 | P6 / P1 | Seat the key | PASS | Center (37,-23.5), 28 by 18.2 footprint, eight shared edges at both levels. Top rises 5.76 vertically. Legend 8 stays within its cap. |
| J10 | P7 / P1 | Seat the key | PASS | Center (73,-23.5), 28 by 18.2 footprint, eight shared edges at both levels. Top rises 5.76 vertically. Legend 9 stays within its cap. |
| J11 | P8 / P1 | Seat the key | PASS | Center (1,-0.5), 28 by 18.2 footprint, eight shared edges at both levels. Top rises 5.76 vertically. Legend 4 stays within its cap. |
| J12 | P9 / P1 | Seat the key | PASS | Center (37,-0.5), 28 by 18.2 footprint, eight shared edges at both levels. Top rises 5.76 vertically. Legend 5 stays within its cap. |
| J13 | P10 / P1 | Seat the key | PASS | Center (73,-0.5), 28 by 18.2 footprint, eight shared edges at both levels. Top rises 5.76 vertically. Legend 6 stays within its cap. |
| J14 | P11 / P1 | Seat the key | PASS | Center (1,22.5), 28 by 18.2 footprint, eight shared edges at both levels. Top rises 5.76 vertically. Legend 1 stays within its cap. |
| J15 | P12 / P1 | Seat the key | PASS | Center (37,22.5), 28 by 18.2 footprint, eight shared edges at both levels. Top rises 5.76 vertically. Legend 2 stays within its cap. |
| J16 | P13 / P1 | Seat the key | PASS | Center (73,22.5), 28 by 18.2 footprint, eight shared edges at both levels. Top rises 5.76 vertically. Legend 3 stays within its cap. |
| J17 | P15 / P14 | Carry base | PASS | 8 / 6 welded edges at z=5. No cream rim in enlarged low-angle views. |
| J18 | P15 / table / C9 | Ground the prop | PASS | Flat z=0 surface of 186.491 / 171.303 square mm. Proxy square shares its center and base plane. |
| J19 | P16 / P14 | Carry base | PASS | 8 / 6 welded edges at z=5. No cream rim in enlarged low-angle views. |
| J20 | P16 / table / C10 | Ground the prop | PASS | Flat z=0 surface of 186.491 / 171.303 square mm. Proxy square shares its center and base plane. |
| J21 | P17 / P14 | Carry base | PASS | 8 / 6 welded edges at z=5. No cream rim in enlarged low-angle views. |
| J22 | P17 / table / C11 | Ground the prop | PASS | Flat z=0 surface of 186.491 / 171.303 square mm. Proxy square shares its center and base plane. |
| J23 | P18 / P14 | Carry base | PASS | 8 / 6 welded edges at z=5. No cream rim in enlarged low-angle views. |
| J24 | P18 / table / C12 | Ground the prop | PASS | Flat z=0 surface of 186.491 / 171.303 square mm. Proxy square shares its center and base plane. |
| J25 | P19 / P20 | Close rear end | PASS | 12 / 8 common edges at y=78, z=92 to 111. |
| J26 | P23 / P20 | Close mouthpiece | PASS | 12 / 8 common edges at y=-66, z=43 to 60, with a fitted cord exit. |
| J27 | P21 / P1 / P20 | Support rear end | PASS | Four welded edges at each end of the seat across y=44 to 68. Vertical rise 4.2 to 4.6. A vertical ray at (-54.03,55.2) traverses material from z=5 to 116.933. |
| J28 | P22 / P1 / P20 | Support mouthpiece | PASS | Four welded edges per end across y=-57 to -38. Rise 3.95 to 4.3. At (-54.03,-47.2) material is continuous from z=5 to 74.674. |
| J29 | P20 / P1 | Leave finger clearance | PASS | At (-54.03,0.2), deck z=58.07, grip underside 76.889 / 76.286, outside 101.889 / 101.829. Open gap remains between the supports. |
| J30 | P24 / P23 | Connect to handset | PASS | Five / four common ring edges centered at (-54,-66,52). |
| J31 | P24 / P25 | Connect to case | PASS | Five / four common ring edges at (-88,-26,15). Sampled centerline lengths 278.694 / 282.392, maximum section radii 3.087 / 3.134. Segments three or more apart have sampled center distances at least 7.32 / 7.28. Lowest cord z=11.99 / 12.12. |
| J32 | C0-C8 / C9-C12 / C13-C20 | Keep body and receiver supported above the four proxy feet | PASS | Foot tops meet C0 at z=5. Body and stepped deck support the receiver envelope. C20 overlaps C0 and both remaining cord boxes, clear of the table. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

Gave the four rubber feet dedicated UV islands on both levels. Checked the sidewalls again near the bottom housing.
