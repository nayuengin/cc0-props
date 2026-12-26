# Independent Adversarial 3D Review — `miniature-hina-chest`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T16:26:12+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A miniature dark lacquer chest of three drawers with gold plum blossom decoration and hanging ring pulls.
- **Summary**: The three decorated fronts, side sprays and brass-colored loops identify a small lacquer chest at a glance. The fronts are reliefs on a solid miniature. Each pull is fixed into its boss and sits clear of the dark face. The four feet make separate, level contacts in both visible meshes and the collision geometry.

### Structural Review

- **fastening**: The plinth and cap form one continuous profile with the case. The four feet enter its underside. The three fronts enter its face, and each stepped boss embeds into a front. The top arc of each loop beds in the neck of its boss under the cap, giving the appearance of a fixed casting. There are no separate moving drawers or swiveling hinges.
- **load_path**: The case carries the weight of the ornamental fronts and hardware down the full width of the solid plinth. Four tapered pads transfer this load to the surface. The cap and lower molding are integral and do not rely on painted gold edges for structure.
- **stability**: At a uniform density the computed center projects to X 0, Z -1.93 mm, 18.93 mm inside the support hull. Each foot has a flat octagonal footprint of 92.08 square mm. The four collision pads reach the same plane at the same centers and each has 108 square mm of rectangular contact.
- **material_grain_direction**: Opaque lacquer covers the case and feet. There is no exposed wood grain requiring end-grain continuity. The gold outlines follow the moldings, the flower sprays track the front and side panels, and each metal pull has a subtly mottled finish.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Solid case, cap and plinth | The section has a solid core with a 45.2 mm body depth and a 47.6 mm cap and plinth depth. Chamfers and recessed sides have positive thickness. |
| P02 | Front left foot | At X -51, Z 12.8 mm the beveled sole widens into a 7.5 mm tall support. No corner is suspended. |
| P03 | Front right foot | At X 51, Z 12.8 mm the beveled sole widens into a 7.5 mm tall support. No corner is suspended. |
| P04 | Rear left foot | At X -51, Z -19.2 mm the beveled sole widens into a 7.5 mm tall support. No corner is suspended. |
| P05 | Rear right foot | At X 51, Z -19.2 mm the beveled sole widens into a 7.5 mm tall support. No corner is suspended. |
| P06 | Lower false drawer front | The panel is 106 by 17.8 by 3.7 mm at Y 20 mm. Its border and plum spray remain on the panel. |
| P07 | Lower stepped boss | At Y 23.4 mm the circular backing narrows to a 3.3 mm neck and flares out to a retaining cap. |
| P08 | Lower fixed ring | The center is at Y 17.92 mm. A closed, approximately 2.1 mm thick curved section surrounds a clear aperture. The lower edge stays in front of the panel. |
| P09 | Middle false drawer front | The panel is 106 by 17.8 by 3.7 mm at Y 40 mm. Its border and plum spray remain on the panel. |
| P10 | Middle stepped boss | At Y 43.4 mm the circular backing narrows to a 3.3 mm neck and flares out to a retaining cap. |
| P11 | Middle fixed ring | The center is at Y 37.92 mm. A closed, approximately 2.1 mm thick curved section surrounds a clear aperture. The lower edge stays in front of the panel. |
| P12 | Upper false drawer front | The panel is 106 by 17.8 by 3.7 mm at Y 60 mm. Its border and plum spray remain on the panel. |
| P13 | Upper stepped boss | At Y 63.4 mm the circular backing narrows to a 3.3 mm neck and flares out to a retaining cap. |
| P14 | Upper fixed ring | The center is at Y 57.92 mm. A closed, approximately 2.1 mm thick curved section surrounds a clear aperture. The lower edge stays in front of the panel. |
| P15 | Collision solids | Seven closed boxes describe the case, four feet, the bank of fronts and the hardware. Only the four feet reach the ground. The combined front and hardware boxes simplify the spaces between the pulls. |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Cap to case | Upper molding | Continuous | The body widens from 117.6 to 120 mm between Y 69.7 and 71 mm. A continuous bevel closes the top at 75 mm. |
| J02 | Case to plinth | Lower molding | Continuous | Unbroken faces extend from the side walls at Y 10.6 mm to the wider band at 9.4 mm and the inset underside at 6 mm. |
| J03 | Front left foot to plinth | Bearing seat | Continuous | The foot reaches Y 7.5 mm inside the underside at 6 mm. The 1.5 mm seat is confined to the molding, with no exposed top face. |
| J04 | Front left foot to ground | Flat bearing | Seated | The eight sole vertices lie at Y 0. The corresponding 12 by 9 mm collision foot is centered at X -51, Z 12.8 mm and spans Y 0 to 7 mm. |
| J05 | Front right foot to plinth | Bearing seat | Continuous | The foot reaches Y 7.5 mm inside the underside at 6 mm. The 1.5 mm seat is confined to the molding, with no exposed top face. |
| J06 | Front right foot to ground | Flat bearing | Seated | The eight sole vertices lie at Y 0. The corresponding 12 by 9 mm collision foot is centered at X 51, Z 12.8 mm and spans Y 0 to 7 mm. |
| J07 | Rear left foot to plinth | Bearing seat | Continuous | The foot reaches Y 7.5 mm inside the underside at 6 mm. The 1.5 mm seat is confined to the molding, with no exposed top face. |
| J08 | Rear left foot to ground | Flat bearing | Seated | The eight sole vertices lie at Y 0. The corresponding 12 by 9 mm collision foot is centered at X -51, Z -19.2 mm and spans Y 0 to 7 mm. |
| J09 | Rear right foot to plinth | Bearing seat | Continuous | The foot reaches Y 7.5 mm inside the underside at 6 mm. The 1.5 mm seat is confined to the molding, with no exposed top face. |
| J10 | Rear right foot to ground | Flat bearing | Seated | The eight sole vertices lie at Y 0. The corresponding 12 by 9 mm collision foot is centered at X 51, Z -19.2 mm and spans Y 0 to 7 mm. |
| J11 | Lower front to case | Inset relief | Continuous | The panel at Y 20 mm enters the case from Z 19.4 to 18.4 mm and projects to 22.1 mm. Adjacent reliefs are separated by a 2.2 mm reveal. |
| J12 | Lower boss to front | Seated fastener | Continuous | The back at Z 21.4 mm is 0.7 mm inside the face. The 7.4 mm wide flange clears the panel edges. |
| J13 | Lower ring to boss | Fixed pull | Continuous | The top arc at Y 23.4 mm passes into the neck centered on the same height, between the flange and cap. The ring has 1.81 mm clearance from the lacquer in the full mesh and 1.83 mm at lower detail. |
| J14 | Middle front to case | Inset relief | Continuous | The panel at Y 40 mm enters the case from Z 19.4 to 18.4 mm and projects to 22.1 mm. Adjacent reliefs are separated by a 2.2 mm reveal. |
| J15 | Middle boss to front | Seated fastener | Continuous | The back at Z 21.4 mm is 0.7 mm inside the face. The 7.4 mm wide flange clears the panel edges. |
| J16 | Middle ring to boss | Fixed pull | Continuous | The top arc at Y 43.4 mm passes into the neck centered on the same height, between the flange and cap. The ring has 1.81 mm clearance from the lacquer in the full mesh and 1.83 mm at lower detail. |
| J17 | Upper front to case | Inset relief | Continuous | The panel at Y 60 mm enters the case from Z 19.4 to 18.4 mm and projects to 22.1 mm. Adjacent reliefs are separated by a 2.2 mm reveal. |
| J18 | Upper boss to front | Seated fastener | Continuous | The back at Z 21.4 mm is 0.7 mm inside the face. The 7.4 mm wide flange clears the panel edges. |
| J19 | Upper ring to boss | Fixed pull | Continuous | The top arc at Y 63.4 mm passes into the neck centered on the same height, between the flange and cap. The ring has 1.81 mm clearance from the lacquer in the full mesh and 1.83 mm at lower detail. |
| J20 | Collision feet to collision case | Support continuity | Continuous | The top of each of the four pads overlaps the underside of the main box by 1 mm. The case does not bridge the air gap down to the floor. |
| J21 | Collision fronts and pulls to case | Front projection | Continuous | The front box spans Z 19.3 to 22.1 mm, entering the case by 1.3 mm. The hardware box starts at 21.9 mm and ends at 26.9 mm, 0.1 mm short of the outermost cap. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

軽量版の天板を三角化し、背面に余分に入っていた金の三角形を取り除き、引手の輪の陰影を整えた。
