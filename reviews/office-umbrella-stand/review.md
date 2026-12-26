# Independent Adversarial 3D Review — `office-umbrella-stand`

- **Final Verdict**: **PASS** (Round 3)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 2 — REJECT

- **Reviewed At**: `2026-12-26T12:04:39+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A tall freestanding umbrella stand or umbrella bin with vertical slots in the metal cylinder, wood rims and short wooden feet.
- **Summary**: The open mouth, sixteen vents, metal pan and four short feet read as an umbrella stand. The silhouette, joints, materials and stance hold in a ten-view distance check, including grayscale and the reduced mesh. Close overhead inspection with the supplied occlusion channel exposes heavy fixed speckling on the pan and inner cylinder.

### Structural Review

- **fastening**: Rim, vent returns, lower collar and pan are continuous around the shell. Each wooden foot extends 1 mm beyond the underside into the thick base. Rubber pads are integral stepped profiles.
- **load_path**: The inner floor and wall join through a cove. The 27 mm base spreads the load to four feet at (±72,±72) and their pads.
- **stability**: The projected volume centroid is at the center, with 86.62 / 86.27 mm support margins in the two meshes. All four pads terminate at Z0 in each, with total flat contact areas of 2733 / 2645 square mm.
- **material_grain_direction**: Grain runs across the base, follows the wooden rims around the body and turns lengthwise along the short feet. The rubber pads and silver walls have separate responses. The pan's speckles track the occlusion image.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Wooden upper rim and inner return | PASS |
| 0b | Outer cylinder and all sixteen rectangular vents | PASS |
| 0c | Inner cylinder and metal drip tray | FAIL F01 |
| 0d | Wooden lower collar and underside | PASS |
| 1 | Wood foot and dark pad at -72,-72 | PASS |
| 2 | Wood foot and dark pad at -72,72 | PASS |
| 3 | Wood foot and dark pad at 72,-72 | PASS |
| 4 | Wood foot and dark pad at 72,72 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0a to 0b/0c | Bind the mouth | PASS | Outer wall radius 126 steps out to 131 above Z432. Flat lip runs from R115 to R129, then rolls inward to R113. Continuous inner shoulder between Z435 and Z428. |
| J02 | 0b to 0c | Return every slot through the wall | PASS | All sixteen openings are clear at Z170.5 and 331.5, closed just outside at 169.5 and 332.5. Offset rays next to every aperture find both surfaces at all four heights in both levels. Wall thickness nominally 4, slot height 162. |
| J03 | 0c to 0d | Collect water over the foot mounts | PASS | Pan center Z57 and underside Z30. The floor reaches R113, then steps through R119 at Z60 to R122 at Z66. Foot tops stop 26 mm below the pan. |
| J04 | 0b to 0d | Seat the cylinder | PASS | Outer shoulder at Z59 and intact curved lower edge throughout both levels. |
| J05 | 0d to 1 | Support the base | PASS | Foot cap at Z31 seated through Z30. Pad Z0..4, radii 15..16. Intact shoulder, no daylight or exposed penetration in either level. |
| J06 | 0d to 2 | Support the base | PASS | Foot cap at Z31 seated through Z30. Pad Z0..4, radii 15..16. Intact shoulder, no daylight or exposed penetration in either level. |
| J07 | 0d to 3 | Support the base | PASS | Foot cap at Z31 seated through Z30. Pad Z0..4, radii 15..16. Intact shoulder, no daylight or exposed penetration in either level. |
| J08 | 0d to 4 | Support the base | PASS | Foot cap at Z31 seated through Z30. Pad Z0..4, radii 15..16. Intact shoulder, no daylight or exposed penetration in either level. |

### Findings

- **F01 [S2]** — `0c, textures/ao.png and GLB ORM red, tray Z57 and inner wall around the vents`
  - *Observed*: Both levels map the tray center to the same region. In the 45 x 45 patch centered on texel (614,884), top-left origin, vertical neighbor differences have standard deviation 35.64 for AO versus 0.87 for albedo. At (594,866) and the next row AO jumps from 0 to 96 despite colors (203,206,209) and (206,209,211). On the inner wall the patch centered at (434,181) shows AO deviation 23.80 versus 0.51 outside at (434,519).
  - *Impact*: An overhead view and a close look through the rim show fixed coarse stippling over smooth metal when the supplied AO contributes to indirect light. In the 60 percent diagnostic the tray RGB neighbor difference rises to 11.70. Both levels inherit the same distracting texture.
  - *Fix*: Resample the cavity occlusion at higher convergence and filter within the relevant UV islands, retaining shadows at the cove and vent returns. Replace both the loose map and the packed red channel. Verify the same overhead and inner-wall views at both levels with AO applied.

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T12:25:35+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A cylindrical umbrella stand or entryway cane holder. Long narrow open vents surround a tall gray metal sleeve with wood-grained collars at the mouth and base, raised on short round feet.
- **Summary**: The vented drum, rounded open lip and recessed catch pan identify a freestanding umbrella holder. Six raw plates, individual vent and foot close-ups, isolated parts, changed light, monochrome and ten small views across both detail levels preserve the openings and four supports. No visible loose parts, broken vent edges, map patches or stippling on the tray.

### Structural Review

- **fastening**: The sleeve, mouth trim, pan and lower bevel share a continuous profile. Four distinct foot heads enter the base by 1 mm. These are the only shell intersections. Each dark sole is a step in its own foot profile.
- **load_path**: Top rim to 16 solid webs, then a flared pan return and the 27 mm bottom plate. All four 19 mm radius heads seat under the plate, leaving 26 mm above them to the exposed pan floor.
- **stability**: Pads at (X,Y)=(+/-72,+/-72) all rest at Z=0. Pad areas 683.37 / 661.26 square mm each, support hull margins 86.62 / 86.27 mm around the centered uniform-volume estimate. Removing the feet exposes the intact underside at Z=30.
- **material_grain_direction**: Wood lines wrap around the top band, arc across the lower skirt, run across the flat underside and turn upright on the foot barrels. The dark pad is rougher, with a narrow filtered transition at its 4 mm shoulder. No wood streak crosses the vent reveals or exposed tray.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0a | Beveled annular mouth with inward return | PASS |
| 0b | Metal sleeve, sixteen vent surrounds and intervening webs | PASS |
| 0c | Closed catch pan, bottom disk and wood skirt | PASS |
| 1 | Tapered leg and stepped dark pad at (-72,-72) | PASS |
| 2 | Tapered leg and stepped dark pad at (-72,72) | PASS |
| 3 | Tapered leg and stepped dark pad at (72,-72) | PASS |
| 4 | Tapered leg and stepped dark pad at (72,72) | PASS |
| C0-C4 | Dodecagonal body and four foot collision solids | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0a / 0b | Capped sleeve | PASS | Outer radius 131, inner throat 113, flat top radii 115-129 at Z=460. The sloped inner face joins the 122 radius bore at Z=428, with no floating ring. |
| J02 | 0b / 16 vent reveals | Open through sheet | PASS | Probed each 22.5 degree station on both levels. Clear at Z=251. Rays just beyond both ends at Z=169.99 and 332.01 traverse 3.997 mm. At lateral offsets +/-5.5 the two sides traverse 4.010 / 4.016 mm. |
| J03 | 0b / 0c | Seat and seal the bottom | PASS | Bore radius 122 at Z=66, 119 at Z=60 and 113 at Z=57. Inside floor at Z=57 and underside at Z=30. The plate closes the full aperture. |
| J04 | 0c / 1 / ground | Carry the base without rocking | PASS | At (-71.76,-71.60) the post spans Z=0-31 and plate 30-57 in both exports. Intersection loop confined to Z=30. The integral 4 mm shoe ends in a flat 15 mm radius pad. |
| J05 | 0c / 2 / ground | Carry the base without rocking | PASS | At (-71.76,72.40) the post spans Z=0-31 and plate 30-57 in both exports. Intersection loop confined to Z=30. The integral 4 mm shoe ends in a flat 15 mm radius pad. |
| J06 | 0c / 3 / ground | Carry the base without rocking | PASS | At (72.24,-71.60) the post spans Z=0-31 and plate 30-57 in both exports. Intersection loop confined to Z=30. The integral 4 mm shoe ends in a flat 15 mm radius pad. |
| J07 | 0c / 4 / ground | Carry the base without rocking | PASS | At (72.24,72.40) the post spans Z=0-31 and plate 30-57 in both exports. Intersection loop confined to Z=30. The integral 4 mm shoe ends in a flat 15 mm radius pad. |
| J08 | C0 / C1-C4 / ground | Match the static supports | PASS | The four convex top faces meet the drum at Z=30 above centered, coplanar Z=0 contacts. No raised or omitted foot. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

Increased occlusion sampling inside the well and around the drip pan to remove the static grain.
