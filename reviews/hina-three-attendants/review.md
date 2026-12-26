# Independent Adversarial 3D Review — `hina-three-attendants`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T15:49:31+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A three-piece set of Japanese court lady dolls for a Hina display, with a seated figure holding a black cup stand between two standing figures with golden serving vessels.
- **Summary**: All three dolls stand independently with solid supports for the serving pieces. The tied hair on all three backs stops short of the scalp. A visible strip of ivory robe separates the two sections in both detail levels.

### Structural Review

- **fastening**: Each figure is a closed sculpted miniature. Head, cap, robe, cuffs, hand block and vessel share edges. The two-ended pitcher handle preserves a real aperture. The center stand and right ladle are fixed ornaments. The back locks emerge directly from the robe.
- **load_path**: From each solid serving piece the support passes through a short hand and a wider cuff into the torso, then into its own skirt seat. At Y -21 the supporting thickness along Z is 4.55, 4.30 and 4.17 mm from left to right. Hiding the vessels exposes the continuous support rings.
- **stability**: Each skirt reaches Z 0 at 17 vertices, 13 reduced. Left, center and right contact hull areas are 1396.03, 2250.18 and 1396.03 square mm, reduced to 1342.90, 2164.54 and 1342.90. Individual uniform-volume center projections lie 17.37, 19.55 and 17.60 mm inside their own outlines, 17.60, 19.79 and 17.85 at reduced detail.
- **material_grain_direction**: Oriented collar lines, vertical red pleats and repeated flowers read as painted details on a matching set. The dark hair and lacquer contrast with the gold vessels and cream garments under grayscale and changed light. Faces and the banding remain legible at reduced detail. The hair transition is interrupted at the nape.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0-4 | Left base, robe, head and red crown | PASS |
| 5-6 | Left tied hair at nape | FAIL F01 |
| 7-8,12 | Left cuff and grip | PASS |
| 9-11,13 | Pitcher with raised spout and bridge handle | PASS |
| 14-18 | Seated base, spread robe, face and crown | PASS |
| 19-20 | Center tied hair at nape | FAIL F01 |
| 21-22,26 | Center cuff and grip | PASS |
| 23-25 | Black and gold pedestal with level top | PASS |
| 27-31 | Right base, robe, head and crown | PASS |
| 32-33 | Right tied hair at nape | FAIL F01 |
| 34-35,39 | Right cuff and grip | PASS |
| 36-38,40-41 | Gold ladle with projecting handle and closed tip | PASS |
| C0-C2 | Three individual collision volumes | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0 Left seat to 1 Left robe | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 16/12 edges, length 134.68/133.44 mm. Full Z 0.00 to 0.00 mm. |
| J02 | 1 Left robe to 7 Left sleeve | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 72.81/72.81 mm. Full Z 46.70 to 61.08 mm. |
| J03 | 1 Left robe to 5 Left tied lock | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 71.68/71.68 mm. Full Z 54.03 to 69.96 mm. |
| J04 | 1 Left robe to 2 Left head | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 16/12 edges, length 56.19/55.65 mm. Full Z 73.00 to 73.00 mm. |
| J05 | 2 Left head to 3 Left crown | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 16/12 edges, length 45.27/44.84 mm. Full Z 106.50 to 106.50 mm. |
| J06 | 3 Left crown to 4 Left crown top | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 16/12 edges, length 38.35/37.99 mm. Full Z 108.50 to 110.00 mm. |
| J07 | 5 Left tied lock to 6 Left ribbon face | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 79.08/79.08 mm. Full Z 46.00 to 74.40 mm. |
| J08 | 7 Left sleeve to 8 Left cuff | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 61.35/61.35 mm. Full Z 46.68 to 55.32 mm. |
| J09 | 8 Left cuff to 12 Left grip | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 33.23/33.23 mm. Full Z 48.66 to 53.34 mm. |
| J10 | 9 Left vessel foot to 10 Left vessel wall | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 38.60/38.60 mm. Full Z 42.00 to 42.00 mm. |
| J11 | 10 Left vessel wall to 12 Left grip | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 54.19/54.19 mm. Full Z 46.00 to 55.00 mm. |
| J12 | 10 Left vessel wall to 13 Left arched handle | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 30.42/30.42 mm. Full Z 55.00 to 57.00 mm. |
| J13 | 10 Left vessel wall to 11 Left vessel top | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 18.37/18.37 mm. Full Z 63.00 to 63.00 mm. |
| J14 | 14 Center seat to 15 Center robe | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 16/12 edges, length 177.54/176.18 mm. Full Z 0.00 to 0.00 mm. |
| J15 | 15 Center robe to 21 Center sleeve | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 81.22/81.22 mm. Full Z 22.39 to 36.78 mm. |
| J16 | 15 Center robe to 19 Center tied lock | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 68.08/68.08 mm. Full Z 31.14 to 42.36 mm. |
| J17 | 15 Center robe to 16 Center head | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 16/12 edges, length 56.19/55.65 mm. Full Z 45.00 to 45.00 mm. |
| J18 | 16 Center head to 17 Center crown | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 16/12 edges, length 45.27/44.84 mm. Full Z 78.50 to 78.50 mm. |
| J19 | 17 Center crown to 18 Center crown top | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 16/12 edges, length 38.35/37.99 mm. Full Z 80.50 to 82.00 mm. |
| J20 | 19 Center tied lock to 20 Center ribbon face | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 67.94/67.94 mm. Full Z 26.00 to 46.40 mm. |
| J21 | 21 Center sleeve to 22 Center cuff | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 61.35/61.35 mm. Full Z 25.68 to 34.32 mm. |
| J22 | 22 Center cuff to 26 Center grip | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 33.23/33.23 mm. Full Z 27.66 to 32.34 mm. |
| J23 | 23 Center vessel foot to 24 Center vessel wall | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 49.77/49.77 mm. Full Z 22.70 to 22.70 mm. |
| J24 | 24 Center vessel wall to 26 Center grip | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 51.55/51.55 mm. Full Z 26.00 to 33.00 mm. |
| J25 | 24 Center vessel wall to 25 Center vessel top | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 75.60/75.60 mm. Full Z 36.00 to 36.00 mm. |
| J26 | 27 Right seat to 28 Right robe | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 16/12 edges, length 134.68/133.44 mm. Full Z 0.00 to 0.00 mm. |
| J27 | 28 Right robe to 34 Right sleeve | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 72.81/72.81 mm. Full Z 46.70 to 61.08 mm. |
| J28 | 28 Right robe to 32 Right tied lock | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 71.68/71.68 mm. Full Z 54.03 to 69.96 mm. |
| J29 | 28 Right robe to 29 Right head | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 16/12 edges, length 56.19/55.65 mm. Full Z 73.00 to 73.00 mm. |
| J30 | 29 Right head to 30 Right crown | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 16/12 edges, length 45.27/44.84 mm. Full Z 106.50 to 106.50 mm. |
| J31 | 30 Right crown to 31 Right crown top | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 16/12 edges, length 38.35/37.99 mm. Full Z 108.50 to 110.00 mm. |
| J32 | 32 Right tied lock to 33 Right ribbon face | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 79.08/79.08 mm. Full Z 46.00 to 74.40 mm. |
| J33 | 34 Right sleeve to 35 Right cuff | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 61.35/61.35 mm. Full Z 46.68 to 55.32 mm. |
| J34 | 35 Right cuff to 39 Right grip | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 33.23/33.23 mm. Full Z 48.66 to 53.34 mm. |
| J35 | 36 Right vessel foot to 37 Right vessel wall | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 36.80/36.80 mm. Full Z 43.00 to 43.00 mm. |
| J36 | 37 Right vessel wall to 39 Right grip | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 39.94/39.94 mm. Full Z 47.00 to 54.00 mm. |
| J37 | 37 Right vessel wall to 40 Right long handle | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 4/4 edges, length 16.32/16.32 mm. Full Z 54.00 to 56.40 mm. |
| J38 | 37 Right vessel wall to 38 Right vessel top | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 8/8 edges, length 24.49/24.49 mm. Full Z 57.90 to 57.90 mm. |
| J39 | 40 Right long handle to 41 Right end cap | Maintain the sculpted join | PASS | Shared boundary, full and reduced. 4/4 edges, length 11.60/11.60 mm. Full Z 56.70 to 59.30 mm. |
| J40 | 10 to 13 to 10 | Leave a visible arch over the gold lid | PASS | Vertical section X -92, Y -27 crosses Z 42 to 63, then 66 to 68. Thus 3 mm of air and a 2 mm bridge. Both feet integrated in the sidewall. |
| J41 | 24 and 25 | Support the flat offering surface | PASS | At X 0, Y -27 the pedestal spans Z 22.7 to 36. A black top needs no cavity on this solid display stand. |
| J42 | 37 to 40 to 41 | Retain the ladle silhouette | PASS | The solid handle has a four-edge socket and a sealed 3.2 by 2.6 mm end at X 120. Both gold spouts keep their peaks, 2.8 and 3.0 mm thick vertically. |
| J43 | Left hair to tied lock | Show a continuous hairstyle | FAIL F01 | Closest head-to-lock surface distance 4.887 mm across the nape. The cream robe occupies the connecting strip in both LODs. |
| J44 | Left seat to matching collider | Keep the figure on the floor | PASS | Skirt and four proxy corners reach the same Z 0 floor with center inside each support polygon. |
| J45 | Center hair to tied lock | Show a continuous hairstyle | FAIL F01 | Closest head-to-lock surface distance 4.798 mm across the nape. The cream robe occupies the connecting strip in both LODs. |
| J46 | Center seat to matching collider | Keep the figure on the floor | PASS | Skirt and four proxy corners reach the same Z 0 floor with center inside each support polygon. |
| J47 | Right hair to tied lock | Show a continuous hairstyle | FAIL F01 | Closest head-to-lock surface distance 4.887 mm across the nape. The cream robe occupies the connecting strip in both LODs. |
| J48 | Right seat to matching collider | Keep the figure on the floor | PASS | Skirt and four proxy corners reach the same Z 0 floor with center inside each support polygon. |

### Findings

- **F01 [S2]** — `Napes on all three dolls, charts 2/5, 16/19 and 29/32 in isolated side and rear oblique views`
  - *Observed*: The black lock with a red bow starts on the cream shoulder. It is physically joined to the robe but separated from the black head by 4.89, 4.80 and 4.89 mm at the closest surfaces. The central shoulder strip from Y 15.5 to 21.5 samples ivory RGB 252-253, 234-236, 200-201 in both detail levels.
  - *Impact*: A side view of each doll shows daylight between the head and the tied hair above a cream band. The tied ends appear to grow from the clothing, visibly breaking the hairstyle.
  - *Fix*: Continue a narrow dark tapered lock from the back hairline across the nape to each bow. Preserve the visible collar on either side. Recheck each doll separately in profile and rear three-quarter views in both detail levels.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T07:14:49.885572+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A trio of Japanese festival court dolls, two standing attendants flanking a seated attendant, in cream floral robes and red skirts. They carry a gold pouring vessel, a black tray or stand and a long-handled gold cup.
- **Summary**: The two standing figures and the shorter seated one retain distinct vessels, readable collars and ribbons, and separate flat seats. Both 1996-triangle exports and the 1612-triangle reduction resolve into three outward closed shells. No local self-crossing, inverted surface, collapsed UV triangle or positive-area UV overlap was found in either channel. Reloaded shapes and painted details agree with the six evidence panels and public views.

### Structural Review

- **fastening**: Each figurine is a single continuous solid. Rear views show a dark nape running to the raised tied lock. Each folded cuff extends into the actual vessel with a short, solid bridge. Side, underside and transverse sections show no loose hand, plate, handle or tie.
- **load_path**: The projecting gold vessels and central stand return through the folded fronts to the broad torso and bell-shaped robe. The head and rear relief also bear on that torso. Each separate robe ends in its own closed horizontal sole.
- **stability**: At Z 0 both standing bases measure 1396.03 square mm each and the seated base 2250.18. LOD1 retains 1342.90 and 2164.54 respectively. The smallest projected uniform-density centroid margin is 17.39 mm. The three convex collision solids touch that plane and contain all three sole patches. They simplify small vessel overhangs and recesses.
- **material_grain_direction**: The glazed cream floral field wraps the shoulders, gold bands follow the pouring vessels and red folds descend into the hem. Dark hair, small painted bows and facial marks align at both levels. No directional timber grain is implied. The six 1024-square source maps and embedded color, normals and packed channels agree.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Left standing closed foot and red pleated skirt | PASS |
| P002 | Left standing flowered robe and crossed collar | PASS |
| P003 | Left standing head with painted face | PASS |
| P004 | Left standing red crown cap | PASS |
| P005 | Left standing rear tied lock and bow | PASS |
| P006 | Left standing folded cuff | PASS |
| P007 | Left standing vessel support | PASS |
| P008 | Left standing convex collision body | PASS |
| P009 | Center seated closed foot and red pleated skirt | PASS |
| P010 | Center seated flowered robe and crossed collar | PASS |
| P011 | Center seated head with painted face | PASS |
| P012 | Center seated red crown cap | PASS |
| P013 | Center seated rear tied lock and bow | PASS |
| P014 | Center seated folded cuff | PASS |
| P015 | Center seated vessel support | PASS |
| P016 | Center seated convex collision body | PASS |
| P017 | Right standing closed foot and red pleated skirt | PASS |
| P018 | Right standing flowered robe and crossed collar | PASS |
| P019 | Right standing head with painted face | PASS |
| P020 | Right standing red crown cap | PASS |
| P021 | Right standing rear tied lock and bow | PASS |
| P022 | Right standing folded cuff | PASS |
| P023 | Right standing vessel support | PASS |
| P024 | Right standing convex collision body | PASS |
| P025 | Left ewer body and lid | PASS |
| P026 | Left ewer spout | PASS |
| P027 | Left arch handle | PASS |
| P028 | Center pedestal | PASS |
| P029 | Center offering tray | PASS |
| P030 | Right cup and cover | PASS |
| P031 | Right pouring lip | PASS |
| P032 | Right long handle | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Left standing sole / floor | Bear independently | PASS | Flat triangles from X -116 to -68 mm at Z 0. Full and reduced contact areas are 1396.03 and 1342.90 square mm. Center of volume stays at least 17.39 mm inside the edge. |
| J002 | Left standing skirt / robe | Transmit torso load | PASS | Continuous flare and painted pleats all around. The underside is capped without a second overlapping skirt. |
| J003 | Left standing collar / head | Seat head on shoulders | PASS | The axial ray stays in solid material from the foot through the crown. The Z 75.4 mm slice has finite neck width at both resolutions. |
| J004 | Left standing head / cap | Keep the crown seated | PASS | The red cap follows the top profile and the dark hairline wraps the face without a second skin. |
| J005 | Left standing nape / ribbon and rear lock | Join the hair relief to the back | PASS | The notch above the bow opens away from a continuous dark base. Rear and side views confirm the lock returns to the robe. |
| J006 | Left standing torso / cuff | Support the front projection | PASS | A continuous solid reaches through the projecting cuff. At Y -18.9 mm the section exceeds 182 square mm at both resolutions. |
| J007 | Left standing cuff / grip | Transfer the carried load | PASS | At Y -20.55 mm the bridge section measures 58.09 square mm in each mesh and remains solid to the vessel. |
| J008 | Left standing collision / sole | Match the support plane | PASS | Closed convex proxy has 2000 square mm at Z 0 including the full contact area at both detail levels. |
| J009 | Center seated sole / floor | Bear independently | PASS | Flat triangles from X -35 to 35 mm at Z 0. Full and reduced contact areas are 2250.18 and 2164.54 square mm. Center of volume stays at least 19.57 mm inside the edge. |
| J010 | Center seated skirt / robe | Transmit torso load | PASS | Continuous flare and painted pleats all around. The underside is capped without a second overlapping skirt. |
| J011 | Center seated collar / head | Seat head on shoulders | PASS | The axial ray stays in solid material from the foot through the crown. The Z 48.8 mm slice has finite neck width at both resolutions. |
| J012 | Center seated head / cap | Keep the crown seated | PASS | The red cap follows the top profile and the dark hairline wraps the face without a second skin. |
| J013 | Center seated nape / ribbon and rear lock | Join the hair relief to the back | PASS | The notch above the bow opens away from a continuous dark base. Rear and side views confirm the lock returns to the robe. |
| J014 | Center seated torso / cuff | Support the front projection | PASS | A continuous solid reaches through the projecting cuff. At Y -18.9 mm the section exceeds 182 square mm at both resolutions. |
| J015 | Center seated cuff / grip | Transfer the carried load | PASS | At Y -20.55 mm the bridge section measures 58.09 square mm in each mesh and remains solid to the vessel. |
| J016 | Center seated collision / sole | Match the support plane | PASS | Closed convex proxy has 3588 square mm at Z 0 including the full contact area at both detail levels. |
| J017 | Right standing sole / floor | Bear independently | PASS | Flat triangles from X 68 to 116 mm at Z 0. Full and reduced contact areas are 1396.03 and 1342.90 square mm. Center of volume stays at least 17.62 mm inside the edge. |
| J018 | Right standing skirt / robe | Transmit torso load | PASS | Continuous flare and painted pleats all around. The underside is capped without a second overlapping skirt. |
| J019 | Right standing collar / head | Seat head on shoulders | PASS | The axial ray stays in solid material from the foot through the crown. The Z 75.4 mm slice has finite neck width at both resolutions. |
| J020 | Right standing head / cap | Keep the crown seated | PASS | The red cap follows the top profile and the dark hairline wraps the face without a second skin. |
| J021 | Right standing nape / ribbon and rear lock | Join the hair relief to the back | PASS | The notch above the bow opens away from a continuous dark base. Rear and side views confirm the lock returns to the robe. |
| J022 | Right standing torso / cuff | Support the front projection | PASS | A continuous solid reaches through the projecting cuff. At Y -18.9 mm the section exceeds 182 square mm at both resolutions. |
| J023 | Right standing cuff / grip | Transfer the carried load | PASS | At Y -20.55 mm the bridge section measures 58.09 square mm in each mesh and remains solid to the vessel. |
| J024 | Right standing collision / sole | Match the support plane | PASS | Closed convex proxy has 2000 square mm at Z 0 including the full contact area at both detail levels. |
| J025 | Left grip / ewer belly | Carry the pitcher | PASS | At Y -21.05 mm the bridge has expanded to 61.84 square mm. Center ray crosses the vessel and grip into the body without a gap. |
| J026 | Left belly / spout | Form a raised pouring edge | PASS | The spout merges into the outer wall with a 4.37 mm vertical chord at X -104.2 and Y -33.95 mm. |
| J027 | Left ewer / lid | Support the top knob | PASS | Closed raised lid reaches Z 63 mm below the arch, with a distinct exposed top. |
| J028 | Left handle foot / ewer shoulder | Anchor the raised loop | PASS | The arch returns to the shoulder on this side. Both resolutions retain the 59.93 square mm open section at Y -26.21 mm. |
| J029 | Right handle foot / ewer shoulder | Anchor the raised loop | PASS | The arch returns to the shoulder on this side. Both resolutions retain the 59.93 square mm open section at Y -26.21 mm. |
| J030 | Center grip / pedestal | Anchor the black stand | PASS | 58.74 square mm at Y -21.05 mm. The central material continues back through the cuff. |
| J031 | Center pedestal / tray | Support the flared rim | PASS | The center of the stand spans Z 22.7 to 36 mm. At X 12 and Y -29.1 mm the outer dish retains 4.61 mm of depth. |
| J032 | Right grip / covered cup | Carry the long-handled vessel | PASS | 56.78 square mm at Y -21.05 mm and no separation through the center. |
| J033 | Right cup / lip and cover | Continue the upper rim | PASS | The pointed lip and raised cover are features of the same closed shell. The lip has a 3 mm end height. |
| J034 | Right cover / handle | Anchor the narrow extension | PASS | A continuous root leads to a 3.2 by 2.6 mm shaft. The end holds that section near X 120 mm in both meshes. |
| J035 | Left figure / center figure | Keep individual pieces separate | PASS | The nearest surface gap is 18.63 mm in both meshes. The collision pair keeps a 19.09 mm gap. |
| J036 | Right figure / center figure | Keep individual pieces separate | PASS | The nearest surface gap is 18.63 mm in both meshes. The collision pair keeps a 19.09 mm gap. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

3人とも襟元で髪の根元と後ろ髪の間が約4.8 mm途切れていた。髪の付け根の形状と配色を修正し、両LODで連続させた。
