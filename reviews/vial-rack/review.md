# Independent Adversarial 3D Review — `vial-rack`

- **Final Verdict**: **PASS** (Round 5)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 2 — REJECT

- **Reviewed At**: `2026-12-26T05:06:39.109681+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: Four upright sample tubes with dark red contents or bodies, pale wrap labels and purple, blue, green and red ribbed caps, in a small white laboratory rack.
- **Summary**: All four labeled tubes stand on the tray and clear the retaining frame. The feet reach the common floor in the visible meshes and collision file. The collision compound omits the upper frame spans, leaving a measurable 44 mm error in first contact along both rails. GLB and FBX have 1,884 triangles and LOD1 has 1,180. All have fourteen closed outward shells, no unintended crossings and two UV sets with no collapsed or overlapping triangles. The 111 by 31 by 97 mm size and assigned material survive reimport.

### Structural Review

- **fastening**: Four slender uprights join flat seats in the upper ring and deck. The mating faces provide room for bonded joints. The dark feet seat under the rounded corners. Cap ridges and neck shoulders are continuous parts of the sealed tube exteriors.
- **load_path**: Each tube bears on its own flat end. The perimeter frame bears on four posts, which transfer load into the same 5 mm deck and the four feet. The separate collision assembly lacks the upper frame spans.
- **stability**: The projected center for uniform density has 14.30 mm clearance to the support boundary in both resolutions. Each tube center has at least 5.54 mm margin inside its own bottom face. All four collision feet meet the floor under the visible feet.
- **material_grain_direction**: The wrap edges stay level, with rounded label corners on the reverse and a less reflective finish than the dark red bodies. Normal detail follows the cap axis. The smooth pale frame and darker matte feet have no directional grain requirement. All six 1024 px maps agree with the embedded channels.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Purple capped tube with wrap | PASS |
| P002 | Blue capped tube with wrap | PASS |
| P003 | Green capped tube with wrap | PASS |
| P004 | Red capped tube with wrap | PASS |
| P005 | Upper retaining ring | PASS |
| P006 | Lower tray | PASS |
| P007 | Front left upright | PASS |
| P008 | Front left pad | PASS |
| P009 | Front right upright | PASS |
| P010 | Front right pad | PASS |
| P011 | Back left upright | PASS |
| P012 | Back left pad | PASS |
| P013 | Back right upright | PASS |
| P014 | Back right pad | PASS |
| P015 | Compound collision proxy | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Purple cap / neck | Continuous closure | PASS | The shoulder steps from radius 8.45 to 9.55 mm at 75 mm height and the cap reaches radius 10.70 mm. The lower relief remains closed. |
| J002 | Purple label / body | Flush surface wrap | PASS | The label follows the body. Its two vertical ends terminate on the rear without a separate coincident mesh. |
| J003 | Purple tube / tray | Stable base | PASS | The 9 mm seat supports the full 109.34 square mm flat bottom, or 101.82 at LOD1. |
| J004 | Purple body / upper frame | Withdrawal clearance | PASS | At mid rail height the tube clears the nearest inside edge by 1.85 mm in all exports. The wider cap stays above the ring. |
| J005 | Blue cap / neck | Continuous closure | PASS | The shoulder steps from radius 8.45 to 9.55 mm at 75 mm height and the cap reaches radius 10.70 mm. The lower relief remains closed. |
| J006 | Blue label / body | Flush surface wrap | PASS | The label follows the body. Its two vertical ends terminate on the rear without a separate coincident mesh. |
| J007 | Blue tube / tray | Stable base | PASS | The 9 mm seat supports the full 109.34 square mm flat bottom, or 101.82 at LOD1. |
| J008 | Blue body / upper frame | Withdrawal clearance | PASS | At mid rail height the tube clears the nearest inside edge by 1.85 mm in all exports. The wider cap stays above the ring. |
| J009 | Green cap / neck | Continuous closure | PASS | The shoulder steps from radius 8.45 to 9.55 mm at 75 mm height and the cap reaches radius 10.70 mm. The lower relief remains closed. |
| J010 | Green label / body | Flush surface wrap | PASS | The label follows the body. Its two vertical ends terminate on the rear without a separate coincident mesh. |
| J011 | Green tube / tray | Stable base | PASS | The 9 mm seat supports the full 109.34 square mm flat bottom, or 101.82 at LOD1. |
| J012 | Green body / upper frame | Withdrawal clearance | PASS | At mid rail height the tube clears the nearest inside edge by 1.85 mm in all exports. The wider cap stays above the ring. |
| J013 | Red cap / neck | Continuous closure | PASS | The shoulder steps from radius 8.45 to 9.55 mm at 75 mm height and the cap reaches radius 10.70 mm. The lower relief remains closed. |
| J014 | Red label / body | Flush surface wrap | PASS | The label follows the body. Its two vertical ends terminate on the rear without a separate coincident mesh. |
| J015 | Red tube / tray | Stable base | PASS | The 9 mm seat supports the full 109.34 square mm flat bottom, or 101.82 at LOD1. |
| J016 | Red body / upper frame | Withdrawal clearance | PASS | At mid rail height the tube clears the nearest inside edge by 1.85 mm in all exports. The wider cap stays above the ring. |
| J017 | Purple cap / Blue cap | Neighbor clearance | PASS | Clearance is 3.14 mm at full detail and 2.60 mm at LOD1. |
| J018 | Blue cap / Green cap | Neighbor clearance | PASS | Clearance is 3.14 mm at full detail and 2.60 mm at LOD1. |
| J019 | Green cap / Red cap | Neighbor clearance | PASS | Clearance is 3.14 mm at full detail and 2.60 mm at LOD1. |
| J020 | Front left post / tray | Lower bonded seat | PASS | At 9 mm, 7.68 of 7.70 square mm meet the deck. LOD1 retains 7.07 square mm. |
| J021 | Front left post / ring | Upper bonded seat | PASS | The whole tip meets the underside at 49 mm, 7.70 square mm in the full mesh and 7.07 at LOD1. |
| J022 | Front left pad / tray | Corner bearing | PASS | The beveled deck accepts 20.77 square mm at 4 mm height, or 18.47 at LOD1. The post axis lies inside the contact patch. |
| J023 | Front left pad / floor | Matched support | PASS | The flat sole meets zero with 17.40 square mm, or 15.98 at LOD1. Its collision foot shares 14.91 and 14.30 square mm respectively. |
| J024 | Front right post / tray | Lower bonded seat | PASS | At 9 mm, 7.68 of 7.70 square mm meet the deck. LOD1 retains 7.07 square mm. |
| J025 | Front right post / ring | Upper bonded seat | PASS | The whole tip meets the underside at 49 mm, 7.70 square mm in the full mesh and 7.07 at LOD1. |
| J026 | Front right pad / tray | Corner bearing | PASS | The beveled deck accepts 20.77 square mm at 4 mm height, or 18.47 at LOD1. The post axis lies inside the contact patch. |
| J027 | Front right pad / floor | Matched support | PASS | The flat sole meets zero with 17.40 square mm, or 15.98 at LOD1. Its collision foot shares 14.91 and 14.30 square mm respectively. |
| J028 | Back left post / tray | Lower bonded seat | PASS | At 9 mm, 7.68 of 7.70 square mm meet the deck. LOD1 retains 7.07 square mm. |
| J029 | Back left post / ring | Upper bonded seat | PASS | The whole tip meets the underside at 49 mm, 7.70 square mm in the full mesh and 7.07 at LOD1. |
| J030 | Back left pad / tray | Corner bearing | PASS | The beveled deck accepts 20.77 square mm at 4 mm height, or 18.47 at LOD1. The post axis lies inside the contact patch. |
| J031 | Back left pad / floor | Matched support | PASS | The flat sole meets zero with 17.40 square mm, or 15.98 at LOD1. Its collision foot shares 14.91 and 14.30 square mm respectively. |
| J032 | Back right post / tray | Lower bonded seat | PASS | At 9 mm, 7.68 of 7.70 square mm meet the deck. LOD1 retains 7.07 square mm. |
| J033 | Back right post / ring | Upper bonded seat | PASS | The whole tip meets the underside at 49 mm, 7.70 square mm in the full mesh and 7.07 at LOD1. |
| J034 | Back right pad / tray | Corner bearing | PASS | The beveled deck accepts 20.77 square mm at 4 mm height, or 18.47 at LOD1. The post axis lies inside the contact patch. |
| J035 | Back right pad / floor | Matched support | PASS | The flat sole meets zero with 17.40 square mm, or 15.98 at LOD1. Its collision foot shares 14.91 and 14.30 square mm respectively. |
| J036 | Collision tubes and posts / tray / pads | Aligned vertical stack | PASS | All four tube proxies and post proxies start on the 9 mm plane. The tray sits on all four pad proxies at 4 mm. Combined collision footprint is 59.86 square mm at zero. |
| J037 | Collision perimeter / upper frame | Represent the guard spans | FAIL | The corner post proxies reach 53 mm but leave both long runs uncovered over the central 90 mm. See S2-01. |

### Findings

- **S2-01 [S2]** — `Collision FBX, upper perimeter frame from 49 to 53 mm above the floor`
  - *Observed*: The thirteen convex pieces cover four tubes, four posts, four feet and one tray. On each long rail, a 90 by 3 mm strip centered at x = 0 and y = plus or minus 12.5 mm has 265.50 square mm of visible top contact at 53 mm in GLB and both FBXs. The proxy has zero coverage there above the tray. Its first downward contact is at 9 mm.
  - *Impact*: An object following either rail can cross the full visible retaining member and descend 44 mm before the collision shape stops it. Even a central horizontal ray at 51 mm goes through both long spans.
  - *Fix*: Add shallow convex bars between corner posts along the four perimeter runs, keeping the center open and preserving the feet. Recheck the two strips for first contact at the rail top and verify the central opening stays clear.

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T05:30:24.357267+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=1`
- **Blind Identification**: A white laboratory rack holding four labeled blood sample tubes with purple, blue, green and red screw caps.
- **Summary**: The four tubes stand independently in a stable open rack. All three visible files measure 111 by 31 by 97 mm. GLB and FBX have 1,884 triangles and the reduced FBX has 1,180. All 14 solids close with consistent winding, no self-crossings and no unintended penetrations. Both UV sets have zero collapsed triangles and zero positive-area overlaps across the tested triangulations. All 17 convex proxy solids are present, including four rails at the upper bearing height.

### Structural Review

- **fastening**: The white molded frame has four concentric post and foot positions. Each post bears fully under the rail and over 99 percent on the tray. The dark pads wrap slightly beyond the lower bevel with broad centered contact. Each tube and its stepped cap form one continuous shell. The tubes rest upright under gravity.
- **load_path**: The four flat tube bottoms load the 5 mm tray directly. The 4 mm upper rim bears on four 40 mm posts and then the tray. Four dark pads under these same corner positions take the floor reaction.
- **stability**: The uniform-density projection is at the center, 14.30 mm inside the floor support polygon at both resolutions. Each vial has at least 5.54 mm of margin on its own flat end. The four proxy feet share the z=0 support plane.
- **material_grain_direction**: The ribbed cap normals, glossy red contents, matte blank wraps and dark feet separate under changing light. No directional fiber is expected. White polymer is uniform in base color. All six 1024-square maps match the embedded channels and packing.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Five millimeter base tray | PASS |
| P002 | Continuous upper rail with four rounded corners | PASS |
| P003 | Purple tube at x=-36 mm body with flat foot | PASS |
| P004 | Purple tube at x=-36 mm label and fill band | PASS |
| P005 | Purple tube at x=-36 mm ribbed closure and collar | PASS |
| P006 | Blue tube at x=-12 mm body with flat foot | PASS |
| P007 | Blue tube at x=-12 mm label and fill band | PASS |
| P008 | Blue tube at x=-12 mm ribbed closure and collar | PASS |
| P009 | Green tube at x=12 mm body with flat foot | PASS |
| P010 | Green tube at x=12 mm label and fill band | PASS |
| P011 | Green tube at x=12 mm ribbed closure and collar | PASS |
| P012 | Red tube at x=36 mm body with flat foot | PASS |
| P013 | Red tube at x=36 mm label and fill band | PASS |
| P014 | Red tube at x=36 mm ribbed closure and collar | PASS |
| P015 | Corner (-51.82, -11.82) mm white post | PASS |
| P016 | Corner (-51.82, -11.82) mm dark foot | PASS |
| P017 | Corner (51.82, -11.82) mm white post | PASS |
| P018 | Corner (51.82, -11.82) mm dark foot | PASS |
| P019 | Corner (-51.82, 11.82) mm white post | PASS |
| P020 | Corner (-51.82, 11.82) mm dark foot | PASS |
| P021 | Corner (51.82, 11.82) mm white post | PASS |
| P022 | Corner (51.82, 11.82) mm dark foot | PASS |
| P023 | Seventeen convex collision pieces | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Purple tube at x=-36 mm / tray | Bear on the tray | PASS | At z=9 mm the entire 109.34 square mm foot lies on the tray. The reduced foot also has full contact over 101.82 square mm. |
| J002 | Purple tube at x=-36 mm / label | Conform to the body | PASS | The wrap is mapped to the continuous body with the opening at the rear. The lower fill band and the band below the neck remain distinct. |
| J003 | Purple tube at x=-36 mm / cap | Close the neck | PASS | The profile steps from 8.45 to 9.55 mm radius at z=75 mm. The 10.7 mm rim and 10.1 mm groove are in the same shell and retained at both levels. |
| J004 | Purple tube at x=-36 mm / front rail | Keep the body free | PASS | The 8.45 mm body radius leaves 1.85 mm to the inner wall at the rail in both meshes. |
| J005 | Purple tube at x=-36 mm / rear rail | Keep the body free | PASS | The 8.45 mm body radius leaves 1.85 mm to the inner wall at the rail in both meshes. |
| J006 | Purple tube at x=-36 mm / vial hull | Preserve the bearing plane and clearance | PASS | The upright hull begins on the tray at 9 mm, reaches z=97 mm and stays 1.05 mm clear of the rail hulls. |
| J007 | Blue tube at x=-12 mm / tray | Bear on the tray | PASS | At z=9 mm the entire 109.34 square mm foot lies on the tray. The reduced foot also has full contact over 101.82 square mm. |
| J008 | Blue tube at x=-12 mm / label | Conform to the body | PASS | The wrap is mapped to the continuous body with the opening at the rear. The lower fill band and the band below the neck remain distinct. |
| J009 | Blue tube at x=-12 mm / cap | Close the neck | PASS | The profile steps from 8.45 to 9.55 mm radius at z=75 mm. The 10.7 mm rim and 10.1 mm groove are in the same shell and retained at both levels. |
| J010 | Blue tube at x=-12 mm / front rail | Keep the body free | PASS | The 8.45 mm body radius leaves 1.85 mm to the inner wall at the rail in both meshes. |
| J011 | Blue tube at x=-12 mm / rear rail | Keep the body free | PASS | The 8.45 mm body radius leaves 1.85 mm to the inner wall at the rail in both meshes. |
| J012 | Blue tube at x=-12 mm / vial hull | Preserve the bearing plane and clearance | PASS | The upright hull begins on the tray at 9 mm, reaches z=97 mm and stays 1.05 mm clear of the rail hulls. |
| J013 | Purple cap / Blue cap | Separate adjacent closures | PASS | Across a 24 mm pitch the narrowest opening is 3.137 mm at full and 2.60 mm at reduced resolution. |
| J014 | Green tube at x=12 mm / tray | Bear on the tray | PASS | At z=9 mm the entire 109.34 square mm foot lies on the tray. The reduced foot also has full contact over 101.82 square mm. |
| J015 | Green tube at x=12 mm / label | Conform to the body | PASS | The wrap is mapped to the continuous body with the opening at the rear. The lower fill band and the band below the neck remain distinct. |
| J016 | Green tube at x=12 mm / cap | Close the neck | PASS | The profile steps from 8.45 to 9.55 mm radius at z=75 mm. The 10.7 mm rim and 10.1 mm groove are in the same shell and retained at both levels. |
| J017 | Green tube at x=12 mm / front rail | Keep the body free | PASS | The 8.45 mm body radius leaves 1.85 mm to the inner wall at the rail in both meshes. |
| J018 | Green tube at x=12 mm / rear rail | Keep the body free | PASS | The 8.45 mm body radius leaves 1.85 mm to the inner wall at the rail in both meshes. |
| J019 | Green tube at x=12 mm / vial hull | Preserve the bearing plane and clearance | PASS | The upright hull begins on the tray at 9 mm, reaches z=97 mm and stays 1.05 mm clear of the rail hulls. |
| J020 | Blue cap / Green cap | Separate adjacent closures | PASS | Across a 24 mm pitch the narrowest opening is 3.137 mm at full and 2.60 mm at reduced resolution. |
| J021 | Red tube at x=36 mm / tray | Bear on the tray | PASS | At z=9 mm the entire 109.34 square mm foot lies on the tray. The reduced foot also has full contact over 101.82 square mm. |
| J022 | Red tube at x=36 mm / label | Conform to the body | PASS | The wrap is mapped to the continuous body with the opening at the rear. The lower fill band and the band below the neck remain distinct. |
| J023 | Red tube at x=36 mm / cap | Close the neck | PASS | The profile steps from 8.45 to 9.55 mm radius at z=75 mm. The 10.7 mm rim and 10.1 mm groove are in the same shell and retained at both levels. |
| J024 | Red tube at x=36 mm / front rail | Keep the body free | PASS | The 8.45 mm body radius leaves 1.85 mm to the inner wall at the rail in both meshes. |
| J025 | Red tube at x=36 mm / rear rail | Keep the body free | PASS | The 8.45 mm body radius leaves 1.85 mm to the inner wall at the rail in both meshes. |
| J026 | Red tube at x=36 mm / vial hull | Preserve the bearing plane and clearance | PASS | The upright hull begins on the tray at 9 mm, reaches z=97 mm and stays 1.05 mm clear of the rail hulls. |
| J027 | Green cap / Red cap | Separate adjacent closures | PASS | Across a 24 mm pitch the narrowest opening is 3.137 mm at full and 2.60 mm at reduced resolution. |
| J028 | Corner (-51.82, -11.82) mm post / upper rail | Support the rim | PASS | The full 7.700 square mm section lands at z=49 mm. LOD1 retains 7.073 square mm in full contact. |
| J029 | Corner (-51.82, -11.82) mm post / tray | Transfer weight vertically | PASS | Contact at z=9 mm covers 7.676 of 7.700 square mm, and 7.069 of 7.073 at LOD1. The minute remainder is over the chamfer. |
| J030 | Corner (-51.82, -11.82) mm foot / tray | Seat the pad | PASS | The flat underside bears on 20.77 square mm at z=4 mm and 18.47 square mm at LOD1. The pad center remains under the post. |
| J031 | Corner (-51.82, -11.82) mm foot / ground | Maintain level support | PASS | Flat sole at z=0, area 17.40 square mm and 15.98 square mm respectively. |
| J032 | Corner (-51.82, -11.82) mm sole / floor proxy | Match the actual ground plane | PASS | The corresponding 14.965 square mm hexagonal pad is also at z=0 and overlaps 14.91 square mm of the full sole or 14.30 of the reduced sole. |
| J033 | Corner (-51.82, -11.82) mm collision post / tray and rails | Close the upper support chain | PASS | The 8.418 square mm post spans z=9 to 49 mm. At its top 7.742 square mm meet the long rail and 0.676 meet the end rail. |
| J034 | Corner (-51.82, -11.82) mm long rail hull / end rail hull | Close the corner | PASS | The two solid rail proxies meet along 12.20 square mm at the end of the long span without a gap. |
| J035 | Corner (51.82, -11.82) mm post / upper rail | Support the rim | PASS | The full 7.700 square mm section lands at z=49 mm. LOD1 retains 7.073 square mm in full contact. |
| J036 | Corner (51.82, -11.82) mm post / tray | Transfer weight vertically | PASS | Contact at z=9 mm covers 7.676 of 7.700 square mm, and 7.069 of 7.073 at LOD1. The minute remainder is over the chamfer. |
| J037 | Corner (51.82, -11.82) mm foot / tray | Seat the pad | PASS | The flat underside bears on 20.77 square mm at z=4 mm and 18.47 square mm at LOD1. The pad center remains under the post. |
| J038 | Corner (51.82, -11.82) mm foot / ground | Maintain level support | PASS | Flat sole at z=0, area 17.40 square mm and 15.98 square mm respectively. |
| J039 | Corner (51.82, -11.82) mm sole / floor proxy | Match the actual ground plane | PASS | The corresponding 14.965 square mm hexagonal pad is also at z=0 and overlaps 14.91 square mm of the full sole or 14.30 of the reduced sole. |
| J040 | Corner (51.82, -11.82) mm collision post / tray and rails | Close the upper support chain | PASS | The 8.418 square mm post spans z=9 to 49 mm. At its top 7.742 square mm meet the long rail and 0.676 meet the end rail. |
| J041 | Corner (51.82, -11.82) mm long rail hull / end rail hull | Close the corner | PASS | The two solid rail proxies meet along 12.20 square mm at the end of the long span without a gap. |
| J042 | Corner (-51.82, 11.82) mm post / upper rail | Support the rim | PASS | The full 7.700 square mm section lands at z=49 mm. LOD1 retains 7.073 square mm in full contact. |
| J043 | Corner (-51.82, 11.82) mm post / tray | Transfer weight vertically | PASS | Contact at z=9 mm covers 7.676 of 7.700 square mm, and 7.069 of 7.073 at LOD1. The minute remainder is over the chamfer. |
| J044 | Corner (-51.82, 11.82) mm foot / tray | Seat the pad | PASS | The flat underside bears on 20.77 square mm at z=4 mm and 18.47 square mm at LOD1. The pad center remains under the post. |
| J045 | Corner (-51.82, 11.82) mm foot / ground | Maintain level support | PASS | Flat sole at z=0, area 17.40 square mm and 15.98 square mm respectively. |
| J046 | Corner (-51.82, 11.82) mm sole / floor proxy | Match the actual ground plane | PASS | The corresponding 14.965 square mm hexagonal pad is also at z=0 and overlaps 14.91 square mm of the full sole or 14.30 of the reduced sole. |
| J047 | Corner (-51.82, 11.82) mm collision post / tray and rails | Close the upper support chain | PASS | The 8.418 square mm post spans z=9 to 49 mm. At its top 7.742 square mm meet the long rail and 0.676 meet the end rail. |
| J048 | Corner (-51.82, 11.82) mm long rail hull / end rail hull | Close the corner | PASS | The two solid rail proxies meet along 12.20 square mm at the end of the long span without a gap. |
| J049 | Corner (51.82, 11.82) mm post / upper rail | Support the rim | PASS | The full 7.700 square mm section lands at z=49 mm. LOD1 retains 7.073 square mm in full contact. |
| J050 | Corner (51.82, 11.82) mm post / tray | Transfer weight vertically | PASS | Contact at z=9 mm covers 7.676 of 7.700 square mm, and 7.069 of 7.073 at LOD1. The minute remainder is over the chamfer. |
| J051 | Corner (51.82, 11.82) mm foot / tray | Seat the pad | PASS | The flat underside bears on 20.77 square mm at z=4 mm and 18.47 square mm at LOD1. The pad center remains under the post. |
| J052 | Corner (51.82, 11.82) mm foot / ground | Maintain level support | PASS | Flat sole at z=0, area 17.40 square mm and 15.98 square mm respectively. |
| J053 | Corner (51.82, 11.82) mm sole / floor proxy | Match the actual ground plane | PASS | The corresponding 14.965 square mm hexagonal pad is also at z=0 and overlaps 14.91 square mm of the full sole or 14.30 of the reduced sole. |
| J054 | Corner (51.82, 11.82) mm collision post / tray and rails | Close the upper support chain | PASS | The 8.418 square mm post spans z=9 to 49 mm. At its top 7.742 square mm meet the long rail and 0.676 meet the end rail. |
| J055 | Corner (51.82, 11.82) mm long rail hull / end rail hull | Close the corner | PASS | The two solid rail proxies meet along 12.20 square mm at the end of the long span without a gap. |
| J056 | Long top rail y=-12.5 mm / collision strip | Support a crossing object at the rail height | PASS | Within a 90 by 3 mm test strip centered here, the entire 265.50 square mm flat bearing at z=53 mm coincides with the collision face. The proxy extends to z=49 mm. |
| J057 | Long top rail y=12.5 mm / collision strip | Support a crossing object at the rail height | PASS | Within a 90 by 3 mm test strip centered here, the entire 265.50 square mm flat bearing at z=53 mm coincides with the collision face. The proxy extends to z=49 mm. |
| J058 | End rail x=-52.6 mm / collision strip | Maintain end coverage | PASS | The complete 2.6 by 16 mm central strip of the top surface lies on the proxy at z=53 mm. |
| J059 | End rail x=52.6 mm / collision strip | Maintain end coverage | PASS | The complete 2.6 by 16 mm central strip of the top surface lies on the proxy at z=53 mm. |

### Findings

- **S3-01 [S3]** — `Outer face of the white rail and tray near the rounded corners`
  - *Observed*: At x=49.5, y=15.5 and z=49.76 mm, the corner and long wall normals differ by 31.24 degrees. A short straight edge in the highlight repeats below on the tray at z=5 mm. The base color remains constant.
  - *Impact*: The join in the reflection is visible in a close grazing view. The silhouette stays closed and the break is faint in the overall views.
  - *Fix*: For a smoother highlight, keep the long wall normal at the tangent of the bend and ease it into the next arc vertices. Retain the bevel breaks and check the four corners under a moving light.

## Round 4 — REJECT

- **Reviewed At**: `2026-12-26T15:12:33+09:00`
- **Severity**: `S0=0`, `S1=1`, `S2=0`, `S3=0`
- **Blind Identification**: Four labeled blood sample tubes with ribbed violet, blue, green and red caps arranged upright in a white laboratory rack.
- **Summary**: The four specimen tubes are recognizable and stable in their rack. The supplied base color paints identical bright, soft-edged vertical reflections into all four dark red bodies. They remain visible without lighting and stay attached to the tube under opposing lights on both detail levels.

### Structural Review

- **fastening**: The base has a 5 mm thickness and a 1 mm bevel. Four 3.30 mm diameter posts span Z 9 to 49 between the deck and the continuous upper rail. Their square-cut ends meet the flats at all four corners, consistent with bonded or molded joints. The four rubber pads have flat upper faces seated under the deck. The rounded corners leave part of each pad shoulder exposed, with the center and over three quarters of each top face bearing on the deck. Each capped vial is a separate closed shell with stepped heel, neck, collar and a recessed band at Z 78.4.
- **load_path**: The four vials stand on their own 12 mm diameter flat ends at Z 9. The 16.9 mm barrels pass through the common 20.6 mm rail opening, with 1.85 mm front and rear clearance. The 4 mm high rail guides the barrels. It carries no vial weight. The 24 mm pitch leaves a minimum cap separation of 3.14 / 2.60 mm. The full assembly transfers load through the deck and four aligned pads to Z 0.
- **stability**: Uniform-volume center (0,0,48.893) / (0,0,48.449). The ground support polygon has area 3098.75 / 3081.63 square mm, with 14.30 mm minimum margin. The corresponding collision polygon has area 3009.31 and margin 13.898 mm. Each tube center projects to the middle of its foot, with no lateral offset under simplification.
- **material_grain_direction**: Clean nonmetallic rack, darker matte pads, paper labels with fine grain, molded cap rings and axial grip ribs. The ribs have matching relief in the normal map. The repeated sharp glints below and above the labels instead lie in the color texture on a smooth wall. See F01.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0 | Violet capped vial at X -36, dark red body and stepped heel | FAIL F01 |
| 0a | Violet ribbed cap, lower band and molded top ring | PASS |
| 0b | Pale neck and paper label, front wrap with an open rear interval | PASS |
| C0 | Violet vial proxy | PASS |
| 1 | Blue capped vial at X -12, dark red body and stepped heel | FAIL F01 |
| 1a | Blue ribbed cap, lower band and molded top ring | PASS |
| 1b | Pale neck and paper label, front wrap with an open rear interval | PASS |
| C1 | Blue vial proxy | PASS |
| 2 | Green capped vial at X 12, dark red body and stepped heel | FAIL F01 |
| 2a | Green ribbed cap, lower band and molded top ring | PASS |
| 2b | Pale neck and paper label, front wrap with an open rear interval | PASS |
| C2 | Green vial proxy | PASS |
| 3 | Red capped vial at X 36, dark red body and stepped heel | FAIL F01 |
| 3a | Red ribbed cap, lower band and molded top ring | PASS |
| 3b | Pale neck and paper label, front wrap with an open rear interval | PASS |
| C3 | Red vial proxy | PASS |
| 4 | Four-sided open rail with inside and outside bevels | PASS |
| 5 | Lower deck and underside | PASS |
| C12 | Deck collision box | PASS |
| C13 | Front rail collision box | PASS |
| C14 | Rear rail collision box | PASS |
| C15 | Left rail collision box | PASS |
| C16 | Right rail collision box | PASS |
| 6 | Post at (-51.82,-11.82) | PASS |
| 7 | Rubber pad at (-51.82,-11.82) | PASS |
| C4 | Ground proxy at (-51.82,-11.82) | PASS |
| C5 | Post proxy at (-51.82,-11.82) | PASS |
| 8 | Post at (51.82,-11.82) | PASS |
| 9 | Rubber pad at (51.82,-11.82) | PASS |
| C8 | Ground proxy at (51.82,-11.82) | PASS |
| C9 | Post proxy at (51.82,-11.82) | PASS |
| 10 | Post at (-51.82,11.82) | PASS |
| 11 | Rubber pad at (-51.82,11.82) | PASS |
| C6 | Ground proxy at (-51.82,11.82) | PASS |
| C7 | Post proxy at (-51.82,11.82) | PASS |
| 12 | Post at (51.82,11.82) | PASS |
| 13 | Rubber pad at (51.82,11.82) | PASS |
| C10 | Ground proxy at (51.82,11.82) | PASS |
| C11 | Post proxy at (51.82,11.82) | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0 to 5 | Flat vial bearing | PASS | Zero gap at Z 9, opposed areas 109.339 / 101.823 square mm. |
| J02 | 0 to 4 | Free passage through rail | PASS | Diameter 16.90 at Z 49 to 53, 1.85 mm clearance per long side. |
| J03 | 0 to 0a | Capped shoulder | PASS | Continuous shell. Radius 8.45 to 9.55 at Z 75. Cap radius reaches 10.70 at Z 76.20, narrows to 10.10 at Z 78.40 and returns to 10.70 at Z 79. Crown tapers to radius 9.50 at Z 97. |
| J04 | 0 to 0b | Label perimeter | PASS | Surface wrap with rounded corners and relief in the normal map. No detached layer or neighboring cap color. |
| J05 | C0 to C12 | Proxy seat | PASS | Octagonal base at Z 9 on the upper deck surface. |
| J06 | 1 to 5 | Flat vial bearing | PASS | Zero gap at Z 9, opposed areas 109.339 / 101.823 square mm. |
| J07 | 1 to 4 | Free passage through rail | PASS | Diameter 16.90 at Z 49 to 53, 1.85 mm clearance per long side. |
| J08 | 1 to 1a | Capped shoulder | PASS | Continuous shell. Radius 8.45 to 9.55 at Z 75. Cap radius reaches 10.70 at Z 76.20, narrows to 10.10 at Z 78.40 and returns to 10.70 at Z 79. Crown tapers to radius 9.50 at Z 97. |
| J09 | 1 to 1b | Label perimeter | PASS | Surface wrap with rounded corners and relief in the normal map. No detached layer or neighboring cap color. |
| J10 | C1 to C12 | Proxy seat | PASS | Octagonal base at Z 9 on the upper deck surface. |
| J11 | 0 to 1 | Adjacent vial clearance | PASS | Cap edges remain separate by 3.14 / 2.60 mm. Collision barrels have a 4.90 mm gap. |
| J12 | 2 to 5 | Flat vial bearing | PASS | Zero gap at Z 9, opposed areas 109.339 / 101.823 square mm. |
| J13 | 2 to 4 | Free passage through rail | PASS | Diameter 16.90 at Z 49 to 53, 1.85 mm clearance per long side. |
| J14 | 2 to 2a | Capped shoulder | PASS | Continuous shell. Radius 8.45 to 9.55 at Z 75. Cap radius reaches 10.70 at Z 76.20, narrows to 10.10 at Z 78.40 and returns to 10.70 at Z 79. Crown tapers to radius 9.50 at Z 97. |
| J15 | 2 to 2b | Label perimeter | PASS | Surface wrap with rounded corners and relief in the normal map. No detached layer or neighboring cap color. |
| J16 | C2 to C12 | Proxy seat | PASS | Octagonal base at Z 9 on the upper deck surface. |
| J17 | 1 to 2 | Adjacent vial clearance | PASS | Cap edges remain separate by 3.14 / 2.60 mm. Collision barrels have a 4.90 mm gap. |
| J18 | 3 to 5 | Flat vial bearing | PASS | Zero gap at Z 9, opposed areas 109.339 / 101.823 square mm. |
| J19 | 3 to 4 | Free passage through rail | PASS | Diameter 16.90 at Z 49 to 53, 1.85 mm clearance per long side. |
| J20 | 3 to 3a | Capped shoulder | PASS | Continuous shell. Radius 8.45 to 9.55 at Z 75. Cap radius reaches 10.70 at Z 76.20, narrows to 10.10 at Z 78.40 and returns to 10.70 at Z 79. Crown tapers to radius 9.50 at Z 97. |
| J21 | 3 to 3b | Label perimeter | PASS | Surface wrap with rounded corners and relief in the normal map. No detached layer or neighboring cap color. |
| J22 | C3 to C12 | Proxy seat | PASS | Octagonal base at Z 9 on the upper deck surface. |
| J23 | 2 to 3 | Adjacent vial clearance | PASS | Cap edges remain separate by 3.14 / 2.60 mm. Collision barrels have a 4.90 mm gap. |
| J24 | 6 to 5 | Post lower end | PASS | Z 9, contact area 7.676 / 7.069 square mm. |
| J25 | 6 to 4 | Post upper end | PASS | Z 49, contact area 7.700 / 7.073 square mm. |
| J26 | 7 to 5 | Rubber shoulder under deck | PASS | Z 4, contact area 20.767 / 18.468 of 26.484 / 24.327 square mm. |
| J27 | 7 to floor | Flat sole | PASS | Z 0, individual area 17.396 / 15.979 square mm. |
| J28 | C4 to floor and C12 | Pad collision | PASS | Flat hexagon 14.965 square mm at Z 0, contacts the lower deck at Z 4. |
| J29 | C5 to C12 and C13 | Post collision | PASS | Hexagonal post from deck Z 9 to rail Z 49, aligned with pad. |
| J30 | 8 to 5 | Post lower end | PASS | Z 9, contact area 7.676 / 7.069 square mm. |
| J31 | 8 to 4 | Post upper end | PASS | Z 49, contact area 7.700 / 7.073 square mm. |
| J32 | 9 to 5 | Rubber shoulder under deck | PASS | Z 4, contact area 20.767 / 18.468 of 26.484 / 24.327 square mm. |
| J33 | 9 to floor | Flat sole | PASS | Z 0, individual area 17.396 / 15.979 square mm. |
| J34 | C8 to floor and C12 | Pad collision | PASS | Flat hexagon 14.965 square mm at Z 0, contacts the lower deck at Z 4. |
| J35 | C9 to C12 and C13 | Post collision | PASS | Hexagonal post from deck Z 9 to rail Z 49, aligned with pad. |
| J36 | 10 to 5 | Post lower end | PASS | Z 9, contact area 7.676 / 7.069 square mm. |
| J37 | 10 to 4 | Post upper end | PASS | Z 49, contact area 7.700 / 7.073 square mm. |
| J38 | 11 to 5 | Rubber shoulder under deck | PASS | Z 4, contact area 20.767 / 18.468 of 26.484 / 24.327 square mm. |
| J39 | 11 to floor | Flat sole | PASS | Z 0, individual area 17.396 / 15.979 square mm. |
| J40 | C6 to floor and C12 | Pad collision | PASS | Flat hexagon 14.965 square mm at Z 0, contacts the lower deck at Z 4. |
| J41 | C7 to C12 and C14 | Post collision | PASS | Hexagonal post from deck Z 9 to rail Z 49, aligned with pad. |
| J42 | 12 to 5 | Post lower end | PASS | Z 9, contact area 7.676 / 7.069 square mm. |
| J43 | 12 to 4 | Post upper end | PASS | Z 49, contact area 7.700 / 7.073 square mm. |
| J44 | 13 to 5 | Rubber shoulder under deck | PASS | Z 4, contact area 20.767 / 18.468 of 26.484 / 24.327 square mm. |
| J45 | 13 to floor | Flat sole | PASS | Z 0, individual area 17.396 / 15.979 square mm. |
| J46 | C10 to floor and C12 | Pad collision | PASS | Flat hexagon 14.965 square mm at Z 0, contacts the lower deck at Z 4. |
| J47 | C11 to C12 and C14 | Post collision | PASS | Hexagonal post from deck Z 9 to rail Z 49, aligned with pad. |
| J48 | C13 to C15 | Rail proxy corners | PASS | End faces meet at absolute Y 10.60 over Z 49 to 53. |
| J49 | C13 to C16 | Rail proxy corners | PASS | End faces meet at absolute Y 10.60 over Z 49 to 53. |
| J50 | C14 to C15 | Rail proxy corners | PASS | End faces meet at absolute Y 10.60 over Z 49 to 53. |
| J51 | C14 to C16 | Rail proxy corners | PASS | End faces meet at absolute Y 10.60 over Z 49 to 53. |

### Findings

- **F01 [S1]** — `All four red tube walls, albedo.png and embedded GLB base color, both display LODs`
  - *Observed*: Seven diffuse-edged vertical glints recur per tube at texture columns 33, 65, 96, 127, 159, 190 and 222 plus 256 times the tube index. The same peaks occur at rows 777, 960 and 1005. At row 960, RGB rises from 105,15,21 at column 24 to 120,60,62 at column 33 in all four strips. Both samples have tangent normal 128,128,255 and roughness 41. The glints persist in the unlit view and under opposing side lights.
  - *Impact*: The reflections follow the printed label and the taper of the heel as the tube turns. They repeat at identical positions on all four vials even on the shadow side, while the actual specular response moves independently.
  - *Fix*: Remove the bright reflection bands from the exposed vial base color above and below the labels, including the curved heels. Preserve the fill, labels and cap ribs. Let material roughness and view-dependent lighting produce the glints. Refresh the embedded texture and check both levels unlit and under opposing lights.

## Round 5 — PASS

- **Reviewed At**: `2026-12-26T06:46:40.115423+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: Four red-filled sample tubes with blank wrap labels and purple, blue, green and red ribbed caps in a white open-sided laboratory rack on dark feet.
- **Summary**: The four labeled tubes stand on flat ends within an open guard. The corner posts bear on the tray and the four feet reach the same plane. The 111 by 31 by 97 mm dimensions and 14 closed components survive reimport. Full FBX and GLB agree in positions and have 1884 triangles each. The reduced FBX has 1180. Both UV sets have zero collapsed or overlapping faces in each output. All measured contacts are bearing surfaces with no crossing faces.

### Structural Review

- **fastening**: Each cap and lower collar shares the tube profile, with a recessed band between them. Each tube is supported at its flat lower end. The upper rail is a continuous ring supported at the four corners by 40 mm posts. The post contacts are approximately 7.7 square mm at each end at full detail and 7.1 at reduced detail.
- **load_path**: The tube ends bear directly on the 5 mm tray. The 4 mm high guard rests on the posts independently of the tubes. Tray loads transfer through four feet beneath those posts. Their upper contacts measure 20.77 square mm at full detail and 18.47 at reduced detail.
- **stability**: Each tube center projects at least 5.54 mm inside its own support in either mesh. The assembly center projects 14.30 mm inside the floor support hull. The four soles each have 17.40 square mm at full detail and 15.98 at reduced detail. Four aligned collision feet contact the same zero plane over 14.96 square mm each, with at least 14.30 square mm overlapping the respective visible sole.
- **material_grain_direction**: The vertical ribbing follows all four cap axes and stops at the circumferential collar. The pale matte labels wrap cleanly and leave a red strip visible from behind. The tube finish is glossy and the rack and feet have different roughness. The materials have no directional wood grain. The six 1024-pixel maps match the embedded channels.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Beveled lower tray | PASS |
| P002 | Continuous upper guard | PASS |
| P003 | Tray and four rail collision shapes | PASS |
| P004 | Purple ribbed cap and collar | PASS |
| P005 | Purple tube and flat bearing end | PASS |
| P006 | Purple wrap label | PASS |
| P007 | Purple tube collision shape | PASS |
| P008 | Blue ribbed cap and collar | PASS |
| P009 | Blue tube and flat bearing end | PASS |
| P010 | Blue wrap label | PASS |
| P011 | Blue tube collision shape | PASS |
| P012 | Green ribbed cap and collar | PASS |
| P013 | Green tube and flat bearing end | PASS |
| P014 | Green wrap label | PASS |
| P015 | Green tube collision shape | PASS |
| P016 | Red ribbed cap and collar | PASS |
| P017 | Red tube and flat bearing end | PASS |
| P018 | Red wrap label | PASS |
| P019 | Red tube collision shape | PASS |
| P020 | Front left post | PASS |
| P021 | Front left foot | PASS |
| P022 | Front left post and foot collision shapes | PASS |
| P023 | Front right post | PASS |
| P024 | Front right foot | PASS |
| P025 | Front right post and foot collision shapes | PASS |
| P026 | Rear left post | PASS |
| P027 | Rear left foot | PASS |
| P028 | Rear left post and foot collision shapes | PASS |
| P029 | Rear right post | PASS |
| P030 | Rear right foot | PASS |
| P031 | Rear right post and foot collision shapes | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Purple cap / collar | Keep the cap detail continuous | PASS | The side radius drops from 10.7 to 10.1 mm at the ring near 78.4 mm height and returns to 10.7 above it. Both meshes preserve the groove. |
| J002 | Purple collar / tube | Seat the wider collar on the neck | PASS | At 75 mm height the profile steps from 8.45 to 9.55 mm radius. The section through the neck is closed. |
| J003 | Purple label / body | Conform to the cylindrical side | PASS | The label is carried by the surface texture with rounded corners and aligned rear edges. There is no loose label plane. |
| J004 | Purple tube / tray | Support the tube upright | PASS | The base at 9 mm height contacts the tray over 109.34 square mm at full detail and 101.82 at reduced detail. |
| J005 | Purple tube / guard | Limit lateral movement without clipping | PASS | The closest separation between the body and the inner rail is 1.85 mm in both meshes. |
| J006 | Purple tube proxy / tray proxy | Land on the tray | PASS | The convex approximation starts at 9 mm, shares 257.96 square mm with the tray proxy and ends at 97 mm. |
| J007 | Blue cap / collar | Keep the cap detail continuous | PASS | The side radius drops from 10.7 to 10.1 mm at the ring near 78.4 mm height and returns to 10.7 above it. Both meshes preserve the groove. |
| J008 | Blue collar / tube | Seat the wider collar on the neck | PASS | At 75 mm height the profile steps from 8.45 to 9.55 mm radius. The section through the neck is closed. |
| J009 | Blue label / body | Conform to the cylindrical side | PASS | The label is carried by the surface texture with rounded corners and aligned rear edges. There is no loose label plane. |
| J010 | Blue tube / tray | Support the tube upright | PASS | The base at 9 mm height contacts the tray over 109.34 square mm at full detail and 101.82 at reduced detail. |
| J011 | Blue tube / guard | Limit lateral movement without clipping | PASS | The closest separation between the body and the inner rail is 1.85 mm in both meshes. |
| J012 | Blue tube proxy / tray proxy | Land on the tray | PASS | The convex approximation starts at 9 mm, shares 257.96 square mm with the tray proxy and ends at 97 mm. |
| J013 | Green cap / collar | Keep the cap detail continuous | PASS | The side radius drops from 10.7 to 10.1 mm at the ring near 78.4 mm height and returns to 10.7 above it. Both meshes preserve the groove. |
| J014 | Green collar / tube | Seat the wider collar on the neck | PASS | At 75 mm height the profile steps from 8.45 to 9.55 mm radius. The section through the neck is closed. |
| J015 | Green label / body | Conform to the cylindrical side | PASS | The label is carried by the surface texture with rounded corners and aligned rear edges. There is no loose label plane. |
| J016 | Green tube / tray | Support the tube upright | PASS | The base at 9 mm height contacts the tray over 109.34 square mm at full detail and 101.82 at reduced detail. |
| J017 | Green tube / guard | Limit lateral movement without clipping | PASS | The closest separation between the body and the inner rail is 1.85 mm in both meshes. |
| J018 | Green tube proxy / tray proxy | Land on the tray | PASS | The convex approximation starts at 9 mm, shares 257.96 square mm with the tray proxy and ends at 97 mm. |
| J019 | Red cap / collar | Keep the cap detail continuous | PASS | The side radius drops from 10.7 to 10.1 mm at the ring near 78.4 mm height and returns to 10.7 above it. Both meshes preserve the groove. |
| J020 | Red collar / tube | Seat the wider collar on the neck | PASS | At 75 mm height the profile steps from 8.45 to 9.55 mm radius. The section through the neck is closed. |
| J021 | Red label / body | Conform to the cylindrical side | PASS | The label is carried by the surface texture with rounded corners and aligned rear edges. There is no loose label plane. |
| J022 | Red tube / tray | Support the tube upright | PASS | The base at 9 mm height contacts the tray over 109.34 square mm at full detail and 101.82 at reduced detail. |
| J023 | Red tube / guard | Limit lateral movement without clipping | PASS | The closest separation between the body and the inner rail is 1.85 mm in both meshes. |
| J024 | Red tube proxy / tray proxy | Land on the tray | PASS | The convex approximation starts at 9 mm, shares 257.96 square mm with the tray proxy and ends at 97 mm. |
| J025 | Purple cap / blue cap | Keep adjacent closures clear | PASS | The closest surfaces remain 3.14 mm apart at full detail and 2.60 mm apart at reduced detail. |
| J026 | Blue cap / green cap | Keep adjacent closures clear | PASS | The closest surfaces remain 3.14 mm apart at full detail and 2.60 mm apart at reduced detail. |
| J027 | Green cap / red cap | Keep adjacent closures clear | PASS | The closest surfaces remain 3.14 mm apart at full detail and 2.60 mm apart at reduced detail. |
| J028 | Front left post / guard | Support the guard | PASS | The post meets the underside at 49 mm height over 7.70 square mm at full detail and 7.07 at reduced detail. |
| J029 | Front left post / tray | Support the post | PASS | The lower joint at 9 mm has 7.68 square mm of planar contact at full detail and 7.07 at reduced detail. |
| J030 | Front left foot / tray | Bear on the tray underside | PASS | At 4 mm height the flat contact covers 20.77 square mm at full detail and 18.47 at reduced detail. The outer foot rim extends under the corner bevel. |
| J031 | Front left foot / floor | Keep a level stance | PASS | The flat underside reaches zero height with a 2.48 mm radial extent in both meshes. |
| J032 | Front left proxy foot / tray / post / rails | Reproduce the corner load path | PASS | The proxy foot and post contact opposite sides of the tray at 4 and 9 mm. The post meets the two rail pieces at 49 mm. The proxy foot reaches the visible floor plane. |
| J033 | Front right post / guard | Support the guard | PASS | The post meets the underside at 49 mm height over 7.70 square mm at full detail and 7.07 at reduced detail. |
| J034 | Front right post / tray | Support the post | PASS | The lower joint at 9 mm has 7.68 square mm of planar contact at full detail and 7.07 at reduced detail. |
| J035 | Front right foot / tray | Bear on the tray underside | PASS | At 4 mm height the flat contact covers 20.77 square mm at full detail and 18.47 at reduced detail. The outer foot rim extends under the corner bevel. |
| J036 | Front right foot / floor | Keep a level stance | PASS | The flat underside reaches zero height with a 2.48 mm radial extent in both meshes. |
| J037 | Front right proxy foot / tray / post / rails | Reproduce the corner load path | PASS | The proxy foot and post contact opposite sides of the tray at 4 and 9 mm. The post meets the two rail pieces at 49 mm. The proxy foot reaches the visible floor plane. |
| J038 | Rear left post / guard | Support the guard | PASS | The post meets the underside at 49 mm height over 7.70 square mm at full detail and 7.07 at reduced detail. |
| J039 | Rear left post / tray | Support the post | PASS | The lower joint at 9 mm has 7.68 square mm of planar contact at full detail and 7.07 at reduced detail. |
| J040 | Rear left foot / tray | Bear on the tray underside | PASS | At 4 mm height the flat contact covers 20.77 square mm at full detail and 18.47 at reduced detail. The outer foot rim extends under the corner bevel. |
| J041 | Rear left foot / floor | Keep a level stance | PASS | The flat underside reaches zero height with a 2.48 mm radial extent in both meshes. |
| J042 | Rear left proxy foot / tray / post / rails | Reproduce the corner load path | PASS | The proxy foot and post contact opposite sides of the tray at 4 and 9 mm. The post meets the two rail pieces at 49 mm. The proxy foot reaches the visible floor plane. |
| J043 | Rear right post / guard | Support the guard | PASS | The post meets the underside at 49 mm height over 7.70 square mm at full detail and 7.07 at reduced detail. |
| J044 | Rear right post / tray | Support the post | PASS | The lower joint at 9 mm has 7.68 square mm of planar contact at full detail and 7.07 at reduced detail. |
| J045 | Rear right foot / tray | Bear on the tray underside | PASS | At 4 mm height the flat contact covers 20.77 square mm at full detail and 18.47 at reduced detail. The outer foot rim extends under the corner bevel. |
| J046 | Rear right foot / floor | Keep a level stance | PASS | The flat underside reaches zero height with a 2.48 mm radial extent in both meshes. |
| J047 | Rear right proxy foot / tray / post / rails | Reproduce the corner load path | PASS | The proxy foot and post contact opposite sides of the tray at 4 and 9 mm. The post meets the two rail pieces at 49 mm. The proxy foot reaches the visible floor plane. |
| J048 | Long rails / end rails | Form a closed rectangular guard | PASS | The ring spans heights 49 to 53 mm. Its opening measures 100.6 by 20.6 mm at mid-height and the straight sides are 5.2 mm wide. |
| J049 | Collision rails / corner returns | Keep the rack opening clear | PASS | Each end rail meets the two long proxies over 12.2 square mm per corner. The 17 convex pieces use 332 triangles in total. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

上枠に4本分の凸型の衝突形状を追加し、17個の凸体で脚、支柱、底板と容器も覆った。枠と底板の角は曲率に従って側面法線を補正。容器に固定されていた7本の明線を各色面から取り除き、照明の向きに応じて映り込みが変わるようにした。
