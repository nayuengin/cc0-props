# Independent Adversarial 3D Review — `hina-imperial-pair`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T06:41:34.361099+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A pair of Japanese Hina festival dolls on separate patterned plinths, one in a dark robe with a tall black headdress and baton, the other in red with a gold crown and folding fan.
- **Summary**: The two dolls have sound bases, supported ornaments and closed geometry. The rear of each robe has two gold diagonal strokes that run through overlapping clouds and flowers. They form a conspicuous pair of 7-shaped marks in the back preview and both detail levels. Full FBX and GLB measure 1888 triangles each and the reduced FBX measures 1464. Neither UV set has collapsed or overlapping triangles.

### Structural Review

- **fastening**: Each doll forms one continuous closed shell, including its base, robe, neck, head and ornament. The baton and fan connect to the front of the sleeves through short hand sections. At 39.45 mm forward of center each hand measures 15.24 square mm in section. Both accessories have 2.6 mm of front-to-back thickness.
- **load_path**: From the black cap and gold crown the load goes through the heads to necks roughly 23 and 29 mm wide, then into flared robes. The robe sections just above the plinths each cover 5197 square mm at full detail and 4999 at reduced detail. Each lower rim rests directly on the floor.
- **stability**: Separate plinths leave a 12 mm gap. Each floor patch covers 8730.7 square mm at full detail and 8701.9 at reduced detail. Each uniform-density center projects more than 41 mm inside its support. The two convex proxies sit at zero height, each on 8798.4 square mm, with 14 mm of clearance between them.
- **material_grain_direction**: The dark and red ground colors, gold trim, skin, lacquer and fan ribs remain distinct. The plinth diamonds run around the perimeter. On both backs, the gold strokes connect two rows of otherwise separate textile motifs. The breaks occur in both the painted and metallic channels.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Dark doll lower plinth and diamond band | PASS |
| P002 | Dark doll gold plinth top | PASS |
| P003 | Dark robe body and collar | PASS |
| P004 | Dark sleeves and hands | PASS |
| P005 | Baton | PASS |
| P006 | Dark doll neck and face | PASS |
| P007 | Dark doll hair and cap rim | PASS |
| P008 | Black cap wings and shaft | PASS |
| P009 | Red doll lower plinth and diamond band | PASS |
| P010 | Red doll gold plinth top | PASS |
| P011 | Red robe body and collar | PASS |
| P012 | Red sleeves and hands | PASS |
| P013 | Folding fan and pivot | PASS |
| P014 | Red doll neck and face | PASS |
| P015 | Red doll hair | PASS |
| P016 | Gold crown and points | PASS |
| P017 | Dark doll convex proxy | PASS |
| P018 | Red doll convex proxy | PASS |
| P019 | Rear cloud and flower pattern on the dark robe | FAIL |
| P020 | Rear cloud and flower pattern on the red robe | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Dark plinth / floor | Stand independently | PASS | The lower face rests at height zero with over 8700 square mm of support in both meshes. |
| J002 | Dark lower plinth / decorative band / top | Support the seated figure | PASS | The band sits above the black rim and runs continuously up to the top trim at 22 mm. |
| J003 | Dark plinth / robe hem | Distribute weight | PASS | The hem joins the top without a gap. The section at 22.1 mm exceeds 4990 square mm even at reduced detail. |
| J004 | Dark robe / sleeves / hands | Carry the front ornament | PASS | The projecting sleeves flow into a hand section 4.4 by 4.6 mm across at its outer end. |
| J005 | Dark robe / neck / head | Carry the head | PASS | The neck section at 81.5 mm is about 23 mm wide and continuous with the head. |
| J006 | Dark face / hair | Frame the face | PASS | The painted hairline follows the closed head surface without an offset shell. |
| J007 | Dark plinth / convex proxy | Keep floor registration | PASS | The matching proxy rests at zero with a 104 by 84.6 mm base. Its height matches this figure. |
| J008 | Dark rear cloud row / lower flower row | Preserve spacing in the fabric pattern | FAIL | Two diagonal lines cross between rows and merge motifs on this back in both detail levels. |
| J009 | Red plinth / floor | Stand independently | PASS | The lower face rests at height zero with over 8700 square mm of support in both meshes. |
| J010 | Red lower plinth / decorative band / top | Support the seated figure | PASS | The band sits above the black rim and runs continuously up to the top trim at 22 mm. |
| J011 | Red plinth / robe hem | Distribute weight | PASS | The hem joins the top without a gap. The section at 22.1 mm exceeds 4990 square mm even at reduced detail. |
| J012 | Red robe / sleeves / hands | Carry the front ornament | PASS | The projecting sleeves flow into a hand section 4.4 by 4.6 mm across at its outer end. |
| J013 | Red robe / neck / head | Carry the head | PASS | The neck section at 81.5 mm is about 29 mm wide and continuous with the head. |
| J014 | Red face / hair | Frame the face | PASS | The painted hairline follows the closed head surface without an offset shell. |
| J015 | Red plinth / convex proxy | Keep floor registration | PASS | The matching proxy rests at zero with a 104 by 84.6 mm base. Its height matches this figure. |
| J016 | Red rear cloud row / lower flower row | Preserve spacing in the fabric pattern | FAIL | Two diagonal lines cross between rows and merge motifs on this back in both detail levels. |
| J017 | Dark doll hands / baton | Hold the baton in front of the robe | PASS | The hand joins the rear of a 2.6 mm thick baton spanning heights 45.1 to 80.6 mm. Triangulation along the interior diagonal of the concave rear face preserves outward winding. |
| J018 | Hair / black cap rim | Seat the court cap | PASS | The cap rises continuously from the head at 113 mm. |
| J019 | Cap rim / side wings / shaft | Support the projecting black headdress | PASS | Both wings stay joined across the shaft base between heights 120 and 122.3 mm. The upper shaft is about 12 mm across. |
| J020 | Red doll hands / fan pivot | Support the open fan | PASS | The hand joins the rear of the fan. Its solid leaf spans heights 46.7 to 75 mm and is 2.6 mm thick. |
| J021 | Hair / gold crown base | Seat the crown | PASS | The base meets the hair at 110 mm and the section through the band at 113.3 mm exceeds 156 square mm in both meshes. |
| J022 | Gold band / crown points | Carry the pointed rim | PASS | The sides rise from the same shell to the 124 mm apex without loose points. |
| J023 | Dark doll / red doll | Keep the two bases separate | PASS | Both plinths and both convex proxies retain a clear interval without mutual penetration. |

### Findings

- **S2-01 [S2]** — `Rear of both robes, approximately 40 to 60 mm above the floor, on both sides of the center line`
  - *Observed*: Two extra gold cloud clusters on each back overlap the regular pattern. A straight diagonal stroke from each cluster cuts through a flower in the next row. The four merged marks are present in the 1024-pixel albedo and metallic maps around columns 38-76, 445-478, 550-580 and 948-987 at rows 720-796 from the top. They also appear in the rear multiview, back preview and both mesh detail levels.
  - *Impact*: The repeated 77-like marks interrupt the textile pattern across both backs. Metallic reflections emphasize the strokes at an oblique angle.
  - *Fix*: Remove the four diagonal connectors and separate the overlapping cloud and flower repeats. Align the color, metallic and roughness boundaries, then check the rear view and both rear quarter views at full and reduced detail, including the exported previews.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T16:17:29+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: Two ornamental Japanese Hina dolls on adjacent patterned stands, one with a tall black hat and baton, the other with a crown and open fan.
- **Summary**: Each ornament is a single solid figure on its own broad stand. The fan, baton and headpieces keep a distinct outline from the front and side. The close views and centre cuts show solid connections through the hands and heads. Both stands rest at the same height.

### Structural Review

- **fastening**: The blue and red figures each form one closed volume. The plinth, robe, neck, head and ornament share successive rings. The projecting hands narrow into short supports and join the backs of the accessories around complete loops. A casting or carving can carry these details without separate hardware.
- **load_path**: Each accessory loads its own sleeve and robe. The cap and crown bear through the head and a 22 mm wide neck. Each robe continues into a 22 mm tall stand, with no hidden closure across the joint.
- **stability**: On a level plane, the two 103.6 by 84.6 mm soles each have 8730.68 square mm in contact. At uniform solid density the projected centres are 41.57 and 41.46 mm inside their respective support boundaries in the GLB. Both margins exceed 41.59 mm in the lighter mesh. The display carries its own weight.
- **material_grain_direction**: The robes, cheeks, hair, fan ribs and pedestal motifs read as paint on a shaped ornament. The baton has a lengthwise finish. The painted patterns carry no directional structural load. The coloured diamonds continue around the base corners, and the gold and dark finishes have different reflectance.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Left black and gold stand | Rounded footprint, continuous trim and flat underside |
| P02 | Blue robe and folded hands | Patterns stay aligned with the front opening and the rear hem |
| P03 | Left head and court cap | Both wings and stem retain thickness |
| P04 | Baton | 35.5 mm tall with a bevel on its front edge |
| P05 | Right black and gold stand | Continuous trim and flat underside |
| P06 | Red robe and folded hands | The cuff emerges beneath the fan and joins the body |
| P07 | Right head and crown | Crown points and painted red details survive the reduction |
| P08 | Open fan | 47.2 mm span with a continuous edge and painted ribs |
| P09 | Two collision hulls | Two closed meshes of 28 and 36 triangles, aligned with the separate stands |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Left stand to shelf | Level bearing | Seated | The entire sole lies at height zero. The corner bevel begins above the sole. |
| J02 | Right stand to shelf | Level bearing | Seated | The second sole also lies at height zero. The clear space between stands is 12 mm. |
| J03 | Left stand to blue robe | Carry the seated figure | Continuous | The top at 22 mm turns inward and rises into the hem. |
| J04 | Right stand to red robe | Carry the seated figure | Continuous | The same continuous transition is present on the opposite side. |
| J05 | Blue robe to head | Support the head | Continuous | The ring at height 81 mm encloses 370.44 square mm at full detail. |
| J06 | Red robe to head | Support the head | Continuous | The ring at height 81 mm encloses 370.44 square mm at full detail. |
| J07 | Left head to cap and wings | Hold the cap upright | Continuous | A continuous brim leads into the wing roots and the 12 mm wide upper stem. The wings have a 2.3 mm outer edge. |
| J08 | Right head to crown | Hold the crown | Continuous | The hair tapers to a 16 by 14 mm section at 110 mm. The crown flares above it. |
| J09 | Blue robe to hands | Support the central grip | Continuous | The raised cuff narrows from 28.4 mm wide into the grip. |
| J10 | Hands to baton | Support the upright baton | Continuous | A 4.4 by 4.6 mm neck with section area 15.24 square mm joins the 2.6 mm thick baton at its back face. |
| J11 | Red robe to hands | Support the fan | Continuous | The opposite cuff also spans 28.4 mm before it narrows. |
| J12 | Hands to fan | Support the spread fan | Continuous | A 15.24 square mm neck meets the back of the 2.6 mm thick leaf without emerging through its face. |
| J13 | Left collision hull to shelf | Level bearing | Seated | Four bottom vertices at zero enclose 8798.4 square mm. The top reaches 154 mm. |
| J14 | Right collision hull to shelf | Level bearing | Seated | Four bottom vertices at zero enclose 8798.4 square mm. The top reaches 124 mm. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

男雛・女雛の背中で金雲の追加模様が地模様と重なり、数字のように見える箇所を解消。背中は等間隔の地模様だけを残した。
