# Independent Adversarial 3D Review — `setsubun-garland`

- **Final Verdict**: **PASS** (Round 3)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 2 — REJECT

- **Reviewed At**: `2026-12-26T07:22:15.173479+00:00`
- **Severity**: `S0=0`, `S1=1`, `S2=0`, `S3=0`
- **Blind Identification**: A Setsubun hanging garland on a twisted straw rope with two end loops, white folded paper streamers, red and blue horned ogre plaques and a gold bean pod or tassel in the middle.
- **Summary**: The looped straw rope, two painted faces, zigzag papers and bean pod read as one hanging ornament. On the back of each paper a corner of the reduced cord exits the white face. This produces a fine brown line at both joints under magnification. The full mesh seats the cord cleanly. Full FBX and GLB have 1972 triangles, reduced FBX has 1508, and all three have 20 closed outward shells. Neither UV channel has collapsed or overlapping triangles. The six maps, normals, export alignment and reload views check out.

### Structural Review

- **fastening**: Seven bindings grip the carrier. The end wraps also grip both hanging eyes, and the five inner wraps meet both the carrier and a drop cord. All 26 physical pairs register at both levels. The two outer cords break the back surfaces of the folded stock at the reduced level.
- **load_path**: The two painted plaques, pod and folded papers transfer weight through separate short cords to the sagging rope, then through the end bindings and open eyes to external hooks. Both loops retain clear through openings.
- **stability**: The two hang points near X +/-196 mm straddle the uniform-volume centroid near X 0.47 mm. Only the end of the pod touches Z 0, so floor support alone is inadequate. The nine convex proxies include four rope sections and five pendants. They simplify the openings and omit thin cords. The pod proxy shares about 3.82 square mm of contact with the visible tip at Z 0 in both meshes.
- **material_grain_direction**: The straw texture changes direction around the rope and eyes. The shorter bands run around the rope. Printed facial marks stay on the flat colored fronts. The pale paper changes shade with its actual bends. The bean lobes have a softer mottled finish. Color, normal and scalar maps are aligned at 1024 square.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Twisted straw carrier | PASS |
| P002 | Left suspension eye | PASS |
| P003 | Right suspension eye | PASS |
| P004 | Left eye binding | PASS |
| P005 | Left paper binding | PASS |
| P006 | Red face binding | PASS |
| P007 | Pod binding | PASS |
| P008 | Blue face binding | PASS |
| P009 | Right paper binding | PASS |
| P010 | Right eye binding | PASS |
| P011 | Left paper cord | FAIL |
| P012 | Red face cord | PASS |
| P013 | Pod cord | PASS |
| P014 | Blue face cord | PASS |
| P015 | Right paper cord | FAIL |
| P016 | Left folded paper | FAIL |
| P017 | Red plaque | PASS |
| P018 | Bean pod with stem | PASS |
| P019 | Blue plaque | PASS |
| P020 | Right folded paper | FAIL |
| P021 | Left inner span collision proxy | PASS |
| P022 | Left end span collision proxy | PASS |
| P023 | Red plaque collision proxy | PASS |
| P024 | Left paper collision proxy | PASS |
| P025 | Right inner span collision proxy | PASS |
| P026 | Right end span collision proxy | PASS |
| P027 | Blue plaque collision proxy | PASS |
| P028 | Right paper collision proxy | PASS |
| P029 | Pod collision proxy | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Left eye / carrier | Transfer tension | PASS | The lower side enters the end of the carrier while a 214.84 square mm through opening remains in both meshes. |
| J002 | Left eye / left end binding | Secure the return | PASS | The binding crosses the eye base above Z 175.6 mm and below the usable opening. |
| J003 | Right eye / carrier | Transfer tension | PASS | The lower side enters the end of the carrier while a 219.09 square mm through opening remains in both meshes. |
| J004 | Right eye / right end binding | Secure the return | PASS | The binding crosses the eye base above Z 175.6 mm and below the usable opening. |
| J005 | Left eye binding / carrier | Wrap the carrier | PASS | Closed wrap around the rope near X -188 mm with a positive seat in each mesh. |
| J006 | Left paper binding / carrier | Wrap the carrier | PASS | Closed wrap around the rope near X -150 mm with a positive seat in each mesh. |
| J007 | Red face binding / carrier | Wrap the carrier | PASS | Closed wrap around the rope near X -77 mm with a positive seat in each mesh. |
| J008 | Pod binding / carrier | Wrap the carrier | PASS | Closed wrap around the rope near X 0 mm with a positive seat in each mesh. |
| J009 | Blue face binding / carrier | Wrap the carrier | PASS | Closed wrap around the rope near X 77 mm with a positive seat in each mesh. |
| J010 | Right paper binding / carrier | Wrap the carrier | PASS | Closed wrap around the rope near X 150 mm with a positive seat in each mesh. |
| J011 | Right eye binding / carrier | Wrap the carrier | PASS | Closed wrap around the rope near X 188 mm with a positive seat in each mesh. |
| J012 | Left paper cord / carrier | Carry the hanging load | PASS | The upper end reaches Z 149.113 mm, engaging the carrier at both levels. |
| J013 | Left paper cord / left paper binding | Locate the drop | PASS | The binding also encloses the upper cord with no gap at either level. |
| J014 | Red face cord / carrier | Carry the hanging load | PASS | The upper end reaches Z 128.408 mm, engaging the carrier at both levels. |
| J015 | Red face cord / red face binding | Locate the drop | PASS | The binding also encloses the upper cord with no gap at either level. |
| J016 | Pod cord / carrier | Carry the hanging load | PASS | The upper end reaches Z 121 mm, engaging the carrier at both levels. |
| J017 | Pod cord / pod binding | Locate the drop | PASS | The binding also encloses the upper cord with no gap at either level. |
| J018 | Blue face cord / carrier | Carry the hanging load | PASS | The upper end reaches Z 128.408 mm, engaging the carrier at both levels. |
| J019 | Blue face cord / blue face binding | Locate the drop | PASS | The binding also encloses the upper cord with no gap at either level. |
| J020 | Right paper cord / carrier | Carry the hanging load | PASS | The upper end reaches Z 149.113 mm, engaging the carrier at both levels. |
| J021 | Right paper cord / right paper binding | Locate the drop | PASS | The binding also encloses the upper cord with no gap at either level. |
| J022 | Left cord / folded paper | Fasten the paper inside the sloped top edge | FAIL | The center end is seated from Z 132.57 to 130.8 mm in 2.5 mm thick paper. A reduced corner exits the rear face at Z 131.312 mm. See S1-01. |
| J023 | Left paper / four alternating bends | Retain thickness at folds | PASS | The 2.5 mm face separation continues around the four depth reversals between Z 107 and 54 mm. The side edges are closed. |
| J024 | Right cord / folded paper | Fasten the paper inside the sloped top edge | FAIL | The center end is seated from Z 132.57 to 130.8 mm in 2.5 mm thick paper. A reduced corner exits the rear face at Z 131.312 mm. See S1-01. |
| J025 | Right paper / four alternating bends | Retain thickness at folds | PASS | The 2.5 mm face separation continues around the four depth reversals between Z 107 and 54 mm. The side edges are closed. |
| J026 | Red cord / plaque | Seat the painted plaque | PASS | Cord reaches Z 90.5 mm in a top seat at Z 93 mm. The plaque is 5.8 mm thick and the colored faces remain clear. |
| J027 | Blue cord / plaque | Seat the painted plaque | PASS | Cord reaches Z 90.5 mm in a top seat at Z 93 mm. The plaque is 5.8 mm thick and the colored faces remain clear. |
| J028 | Central cord / pod stem | Support the long pod | PASS | The cord enters the 115 mm high stem by 1.8 mm and stops inside. |
| J029 | Rope proxies meeting at X -100 mm | Keep a continuous collision span | PASS | The measured common end face is 342 square mm. |
| J030 | Rope proxies meeting at X 0 mm | Keep a continuous collision span | PASS | The measured common end face is 342 square mm. |
| J031 | Rope proxies meeting at X 100 mm | Keep a continuous collision span | PASS | The measured common end face is 342 square mm. |
| J032 | Pendant proxies / display shapes | Approximate independent hanging solids | PASS | The papers and plaques each have one matching proxy. Narrow strings are omitted. The central hull reaches the actual pod tip. |
| J033 | Pod tip / datum | Check lower limit | PASS | The tip is at Z 0 with an actual footprint of 5.70 and 5.49 square mm. It shares about 3.82 square mm with the collision proxy. |

### Findings

- **S1-01 [S1]** — `Reduced FBX, both white paper backs at X +/-150 mm and Z 131.31 to 132.57 mm`
  - *Observed*: On each reduced drop cord the rear corner passes through the folded paper. At Z 132.55 mm the cord reaches Y 1.2652 mm while the rear paper skin ends at Y 1.2488 mm. The exit begins at Z 131.312 mm and runs up to the sloping top edge. Both full meshes keep the cords inside.
  - *Impact*: A brown hairline follows each cord about 1.26 mm down the light back face in a 6 mm wide rear detail view. The maximum excess is only about 0.017 mm and is hard to see at a distance. The close view and sections both confirm a real surface crossing.
  - *Fix*: Taper the depth of the two reduced cord ends slightly or rotate their four-sided sections so the corners clear both paper faces below the sloped edge. Keep the 1.77 mm insertion at the center. Recheck both backs and fronts at X +/-150 mm on both mesh levels.

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T07:33:37.963305+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A hanging Setsubun garland with a sagging twisted straw rope, two hanging loops, red and dark blue oni faces, a central bean pod and two zigzag paper streamers.
- **Summary**: The twisted hanging rope, two open eyes, folded paper, red and blue oni and a curved central pod remain distinct in the full set of views. The two thin hangers now enter only the top edges of the folded paper. Close views from both sides agree with the sections at both levels. FBX and GLB have 1972 triangles and LOD1 has 1508. All have 20 closed solids with outward faces and 26 interacting pairs. Both UV channels pass the area and overlap tests. The six maps, packed material, previews and reimported dimensions agree.

### Structural Review

- **fastening**: Both end loops are sunk into the main braid and held by wide wraps. Five smaller ties each capture one drop and also meet the main rope. The two tapered outer cords seat inside the 2.50 mm thick paper. The two inner cords enter the 5.8 mm thick faces between their horns. The centre drop is rooted in the neck of the pod.
- **load_path**: Each of the five ornaments transfers to a separate cord, then to its own wrap and the common sagging rope. The end loops take support at either side. The smallest gap between ornaments is at the pod and blue face, 19.83 mm on the full model and 19.03 mm on LOD1.
- **stability**: This is suspended from both ends. The projected uniform-density centre is within 0.48 mm of midspan. Only the tapered pod reaches Z0 and its base is offset from the centre of mass. The nine convex proxies share the same low point. Their broad rope segments fill part of the small loop openings and the slender cords have no separate proxy.
- **material_grain_direction**: Golden helical fibres turn with the rope and continue around the loops. Short wraps turn across the main braid. The folded, matte paper is distinct from the speckled pod and the two painted faces. The enlarged eyes are soft at the paint edges, with aligned highlights, eyebrows and horns at viewing scale. The reverse sides are plain and consistently coloured.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Sagging main rope | PASS |
| P002 | Left loop | PASS |
| P003 | Right loop | PASS |
| P004 | Left end wrap | PASS |
| P005 | Left paper wrap | PASS |
| P006 | Red face wrap | PASS |
| P007 | Pod wrap | PASS |
| P008 | Blue face wrap | PASS |
| P009 | Right paper wrap | PASS |
| P010 | Right end wrap | PASS |
| P011 | Left paper cord | PASS |
| P012 | Red face cord | PASS |
| P013 | Pod cord | PASS |
| P014 | Blue face cord | PASS |
| P015 | Right paper cord | PASS |
| P016 | Red oni face | PASS |
| P017 | Left paper | PASS |
| P018 | Blue oni face | PASS |
| P019 | Right paper | PASS |
| P020 | Bean pod | PASS |
| P021 | Left inner rope convex proxy | PASS |
| P022 | Left outer rope and loop convex proxy | PASS |
| P023 | Red face convex proxy | PASS |
| P024 | Left paper convex proxy | PASS |
| P025 | Right inner rope convex proxy | PASS |
| P026 | Right outer rope and loop convex proxy | PASS |
| P027 | Blue face convex proxy | PASS |
| P028 | Right paper convex proxy | PASS |
| P029 | Bean pod convex proxy | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Sagging main rope / Left loop | Support through a hanging eye | PASS | The root enters the rope above Z174 mm. The clear front opening remains 12.8 mm wide, with an area of 214.84 and 219.09 square mm at the two levels. |
| J002 | Left loop / Left end wrap | Bind the loop root | PASS | The loop meets its wrap from Z175.64 to 187.67 mm on the full model and to 186.30 mm on LOD1. |
| J003 | Sagging main rope / Right loop | Support through a hanging eye | PASS | The root enters the rope above Z174 mm. The clear front opening remains 12.8 mm wide, with an area of 214.84 and 219.09 square mm at the two levels. |
| J004 | Right loop / Right end wrap | Bind the loop root | PASS | The loop meets its wrap from Z175.64 to 187.67 mm on the full model and to 186.30 mm on LOD1. |
| J005 | Sagging main rope / Left end wrap | Seat the wrap across the braid | PASS | At the wrap near X-193 mm, a horizontal slice through the joint shares about 186.1 and 180.4 square mm at the two levels. |
| J006 | Sagging main rope / Left paper wrap | Seat the wrap across the braid | PASS | At the wrap near X-150 mm, a horizontal slice through the joint shares about 140.3 and 138.5 square mm at the two levels. |
| J007 | Sagging main rope / Red face wrap | Seat the wrap across the braid | PASS | At the wrap near X-77 mm, a horizontal slice through the joint shares about 136.1 and 134.9 square mm at the two levels. |
| J008 | Sagging main rope / Pod wrap | Seat the wrap across the braid | PASS | At the wrap near X0 mm, a horizontal slice through the joint shares about 135.5 and 135.3 square mm at the two levels. |
| J009 | Sagging main rope / Blue face wrap | Seat the wrap across the braid | PASS | At the wrap near X77 mm, a horizontal slice through the joint shares about 135.8 and 134.9 square mm at the two levels. |
| J010 | Sagging main rope / Right paper wrap | Seat the wrap across the braid | PASS | At the wrap near X150 mm, a horizontal slice through the joint shares about 140.3 and 138.4 square mm at the two levels. |
| J011 | Sagging main rope / Right end wrap | Seat the wrap across the braid | PASS | At the wrap near X193 mm, a horizontal slice through the joint shares about 193.2 and 184.0 square mm at the two levels. |
| J012 | Sagging main rope / Left paper cord | Anchor the drop to the main rope | PASS | Intersections span Z146.75 to 148.92 mm on the full mesh and 147.97 to 149.11 mm on LOD1. |
| J013 | Left paper wrap / Left paper cord | Catch the cord at its wrap | PASS | The drop emerges from the lower face of the wrap and seats within the rope at both levels, with no daylight at the root. |
| J014 | Sagging main rope / Red face cord | Anchor the drop to the main rope | PASS | Intersections span Z126.38 to 127.82 mm on the full mesh and 127.85 to 128.41 mm on LOD1. |
| J015 | Red face wrap / Red face cord | Catch the cord at its wrap | PASS | The drop emerges from the lower face of the wrap and seats within the rope at both levels, with no daylight at the root. |
| J016 | Sagging main rope / Pod cord | Anchor the drop to the main rope | PASS | Intersections span Z119.67 to 120.74 mm on the full mesh and 120.66 to 121.00 mm on LOD1. |
| J017 | Pod wrap / Pod cord | Catch the cord at its wrap | PASS | A Z119.2 mm section shares 13.58 and 11.42 square mm on the full and reduced levels. |
| J018 | Sagging main rope / Blue face cord | Anchor the drop to the main rope | PASS | Intersections span Z126.73 to 128.41 mm on the full mesh and 127.69 to 128.41 mm on LOD1. |
| J019 | Blue face wrap / Blue face cord | Catch the cord at its wrap | PASS | The drop emerges from the lower face of the wrap and seats within the rope at both levels, with no daylight at the root. |
| J020 | Sagging main rope / Right paper cord | Anchor the drop to the main rope | PASS | Intersections span Z146.10 to 148.43 mm on the full mesh and 147.72 to 149.02 mm on LOD1. |
| J021 | Right paper wrap / Right paper cord | Catch the cord at its wrap | PASS | The drop emerges from the lower face of the wrap and seats within the rope at both levels, with no daylight at the root. |
| J022 | Left paper cord / Left paper | Embed the tapered drop without crossing either face | PASS | Only the two top rim triangles intersect the cord. At X-150 and Z132.55 mm the paper back lies at Y1.2488 mm and the cord reaches Y1.0070 mm on the full mesh and Y0.8371 mm on LOD1. Neither side shows a line below the rim. |
| J023 | Right paper cord / Right paper | Embed the tapered drop without crossing either face | PASS | Only the two top rim triangles intersect the cord. At X150 and Z132.55 mm the paper back lies at Y1.2488 mm and the cord reaches Y1.0070 mm on the full mesh and Y0.8371 mm on LOD1. Neither side shows a line below the rim. |
| J024 | Red face cord / Red oni face | Seat the cord between the horns | PASS | The drop passes through the Z93 mm upper edge and ends inside at 90.5 mm, clear of the painted and plain surfaces. |
| J025 | Blue face cord / Blue oni face | Seat the cord between the horns | PASS | The drop passes through the Z93 mm upper edge and ends inside at 90.5 mm, clear of the painted and plain surfaces. |
| J026 | Pod cord / Bean pod | Suspend the pod at the neck | PASS | The cord enters at Z115 mm and extends to Z113.2 mm. The pod covers the lower cap at both levels. |
| J027 | Left outer rope proxy / left inner rope proxy | Join adjacent rope hulls | PASS | The matching end faces share 342 square mm with zero separation. |
| J028 | Left inner rope proxy / right inner rope proxy | Join adjacent rope hulls | PASS | The matching end faces share 342 square mm with zero separation. |
| J029 | Right inner rope proxy / right outer rope proxy | Join adjacent rope hulls | PASS | The matching end faces share 342 square mm with zero separation. |
| J030 | Red face / convex proxy | Register the ornament | PASS | The hull intersects the corresponding visible part and covers 94.47% of its full front projection. The simplified contour stays apart from the neighbouring ornaments. |
| J031 | Blue face / convex proxy | Register the ornament | PASS | The hull intersects the corresponding visible part and covers 94.47% of its full front projection. The simplified contour stays apart from the neighbouring ornaments. |
| J032 | Left paper / convex proxy | Register the ornament | PASS | The hull intersects the corresponding visible part and covers 83.68% of its full front projection. The simplified contour stays apart from the neighbouring ornaments. |
| J033 | Right paper / convex proxy | Register the ornament | PASS | The hull intersects the corresponding visible part and covers 83.68% of its full front projection. The simplified contour stays apart from the neighbouring ornaments. |
| J034 | Pod / convex proxy at Z0 | Align the lowest point | PASS | Only the pod hull reaches Z0. Its 3.825 square mm end shares 3.816 square mm with the full tip and 3.825 square mm with LOD1. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

白い紙垂の輪郭を確認できる背景に変更。紙垂の背に紐が露出しないよう、紐の端を絞り、軽量版で断面の向きを変えた。
