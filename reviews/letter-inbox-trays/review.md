# Independent Adversarial 3D Review — `letter-inbox-trays`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T03:17:17.702553+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A two-tier desk letter tray with dark blue pans, lowered front edges for removing paper, and brass-colored corner posts.
- **Summary**: Both pans have usable floors and a lowered central lip. The orange diagonal in the section sheet is absent from the exported solids. At z = 63.1 mm the only four contours are the corner posts. The 1,952-triangle GLB and FBX and 1,600-triangle LOD1 each form a closed, outward-facing shell. Both FBX quad splits retain positive corner normal agreement, with no nonincident triangle crossings, collapsed UV triangles or positive-area overlaps on either channel. The three export views, six previews and six maps agree on the construction and finish.

### Structural Review

- **fastening**: Each 13.8 mm diameter upright flares to a 17.4 mm seat at both ends. The flanges join the lower floor and upper underside along continuous edge loops. Both native FBX meshes have paired edges throughout. There are no visible unsupported fasteners or exposed pins.
- **load_path**: Both upper sidewalls and the back return feed into a 4.5 mm floor carried by four short posts at x = +/-161.2 mm, y = +/-115 mm. The posts seat on the lower pan and its broad flat underside.
- **stability**: The 360 by 268 by 139 mm assembly rests at zero. A uniform-volume estimate puts the center 9.3 mm behind the plan center and about 121 mm inside the nearest support edge at both levels of detail. The 18 individual convex boxes preserve the central openings and plane of support. Their square corners give about 95.4 percent overlap of the support hulls by area of union.
- **material_grain_direction**: The blue surfaces have a fine low-contrast texture and a darker inset border with no required wood direction. The gold tone follows the shafts and their collars. Metalness at every sampled post triangle center is 236/255 and the tray surfaces sample zero on both levels. The exported base color, normal and packed channels match the supplied maps.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Lower floor and underside | PASS |
| P002 | Lower inset surface detail | PASS |
| P003 | Lower left side | PASS |
| P004 | Lower right side | PASS |
| P005 | Lower back wall | PASS |
| P006 | Lower left front shoulder | PASS |
| P007 | Lower right front shoulder | PASS |
| P008 | Lower lowered front lip | PASS |
| P009 | Lower beveled rim | PASS |
| P010 | Upper floor and underside | PASS |
| P011 | Upper inset surface detail | PASS |
| P012 | Upper left side | PASS |
| P013 | Upper right side | PASS |
| P014 | Upper back wall | PASS |
| P015 | Upper left front shoulder | PASS |
| P016 | Upper right front shoulder | PASS |
| P017 | Upper lowered front lip | PASS |
| P018 | Upper beveled rim | PASS |
| P019 | Left front lower collar | PASS |
| P020 | Left front shaft | PASS |
| P021 | Left front upper collar | PASS |
| P022 | Right front lower collar | PASS |
| P023 | Right front shaft | PASS |
| P024 | Right front upper collar | PASS |
| P025 | Right rear lower collar | PASS |
| P026 | Right rear shaft | PASS |
| P027 | Right rear upper collar | PASS |
| P028 | Left rear lower collar | PASS |
| P029 | Left rear shaft | PASS |
| P030 | Left rear upper collar | PASS |
| P031 | Compound collision geometry | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Lower floor / inset border | surface treatment | PASS | The bed stays planar at 4.5 mm across the border. No superposed sheet appears in the center cuts. |
| J002 | Lower bed / left wall | rounded return | PASS | The flat bed rises through a fillet to a 4.1 mm wall. Outer and inner faces have separate edges. |
| J003 | Lower left wall / rear wall | wrap corner | PASS | The back corner follows the outside radius into the high back with a continuous inner return. |
| J004 | Lower left wall / front shoulder | wrap corner | PASS | The side slopes toward the 34 mm shoulder. The corner and bevel stay closed through the change in height. |
| J005 | Lower left shoulder / front lip | hand access | PASS | The transition between absolute x = 123 and 95 mm is preserved on the inner and outer faces at both mesh densities. |
| J006 | Lower bed / right wall | rounded return | PASS | The flat bed rises through a fillet to a 4.1 mm wall. Outer and inner faces have separate edges. |
| J007 | Lower right wall / rear wall | wrap corner | PASS | The back corner follows the outside radius into the high back with a continuous inner return. |
| J008 | Lower right wall / front shoulder | wrap corner | PASS | The side slopes toward the 34 mm shoulder. The corner and bevel stay closed through the change in height. |
| J009 | Lower right shoulder / front lip | hand access | PASS | The transition between absolute x = 123 and 95 mm is preserved on the inner and outer faces at both mesh densities. |
| J010 | Lower bed / back wall | high stop | PASS | The rear inner fillet rises from 4.5 mm and the cap reaches 46 mm. |
| J011 | Lower floor / front lip | low stop | PASS | The lip reaches 9.6 mm with 5.1 mm of rise above the paper bed. |
| J012 | Lower walls / rim | close thickness | PASS | Both the lowered front and high rear retain a 1.5 mm crest between the two bevels in the center section. |
| J013 | Upper floor / inset border | surface treatment | PASS | The bed stays planar at 97.5 mm across the border. No superposed sheet appears in the center cuts. |
| J014 | Upper bed / left wall | rounded return | PASS | The flat bed rises through a fillet to a 4.1 mm wall. Outer and inner faces have separate edges. |
| J015 | Upper left wall / rear wall | wrap corner | PASS | The back corner follows the outside radius into the high back with a continuous inner return. |
| J016 | Upper left wall / front shoulder | wrap corner | PASS | The side slopes toward the 127 mm shoulder. The corner and bevel stay closed through the change in height. |
| J017 | Upper left shoulder / front lip | hand access | PASS | The transition between absolute x = 123 and 95 mm is preserved on the inner and outer faces at both mesh densities. |
| J018 | Upper bed / right wall | rounded return | PASS | The flat bed rises through a fillet to a 4.1 mm wall. Outer and inner faces have separate edges. |
| J019 | Upper right wall / rear wall | wrap corner | PASS | The back corner follows the outside radius into the high back with a continuous inner return. |
| J020 | Upper right wall / front shoulder | wrap corner | PASS | The side slopes toward the 127 mm shoulder. The corner and bevel stay closed through the change in height. |
| J021 | Upper right shoulder / front lip | hand access | PASS | The transition between absolute x = 123 and 95 mm is preserved on the inner and outer faces at both mesh densities. |
| J022 | Upper bed / back wall | high stop | PASS | The rear inner fillet rises from 97.5 mm and the cap reaches 139 mm. |
| J023 | Upper floor / front lip | low stop | PASS | The lip reaches 102.6 mm with 5.1 mm of rise above the paper bed. |
| J024 | Upper walls / rim | close thickness | PASS | Both the lowered front and high rear retain a 1.5 mm crest between the two bevels in the center section. |
| J025 | Left front collar / lower floor | seat | PASS | At (-161.2, -115) mm the collar starts flush at z = 4.5 mm and remains clear of the side fillets. |
| J026 | Left front lower collar / shaft | flare | PASS | The collar runs to 7 mm and tapers to shaft width at 8.8 mm. The lower ring has no open edge. |
| J027 | Left front shaft / upper collar | flare | PASS | At 88.7 mm the shaft expands into the upper collar by 90.5 mm. The LOD changes the shaft from twelve to eight sides without displacing its center. |
| J028 | Left front upper collar / upper underside | seat | PASS | The shoulder terminates flush at 93 mm with no visible breakthrough into the paper bed. |
| J029 | Left front shaft / collision post | preserve separation | PASS | A 14 mm square box matches the upright center and both bearing planes. It leaves the passage clear. |
| J030 | Right front collar / lower floor | seat | PASS | At (161.2, -115) mm the collar starts flush at z = 4.5 mm and remains clear of the side fillets. |
| J031 | Right front lower collar / shaft | flare | PASS | The collar runs to 7 mm and tapers to shaft width at 8.8 mm. The lower ring has no open edge. |
| J032 | Right front shaft / upper collar | flare | PASS | At 88.7 mm the shaft expands into the upper collar by 90.5 mm. The LOD changes the shaft from twelve to eight sides without displacing its center. |
| J033 | Right front upper collar / upper underside | seat | PASS | The shoulder terminates flush at 93 mm with no visible breakthrough into the paper bed. |
| J034 | Right front shaft / collision post | preserve separation | PASS | A 14 mm square box matches the upright center and both bearing planes. It leaves the passage clear. |
| J035 | Right rear collar / lower floor | seat | PASS | At (161.2, 115) mm the collar starts flush at z = 4.5 mm and remains clear of the side fillets. |
| J036 | Right rear lower collar / shaft | flare | PASS | The collar runs to 7 mm and tapers to shaft width at 8.8 mm. The lower ring has no open edge. |
| J037 | Right rear shaft / upper collar | flare | PASS | At 88.7 mm the shaft expands into the upper collar by 90.5 mm. The LOD changes the shaft from twelve to eight sides without displacing its center. |
| J038 | Right rear upper collar / upper underside | seat | PASS | The shoulder terminates flush at 93 mm with no visible breakthrough into the paper bed. |
| J039 | Right rear shaft / collision post | preserve separation | PASS | A 14 mm square box matches the upright center and both bearing planes. It leaves the passage clear. |
| J040 | Left rear collar / lower floor | seat | PASS | At (-161.2, 115) mm the collar starts flush at z = 4.5 mm and remains clear of the side fillets. |
| J041 | Left rear lower collar / shaft | flare | PASS | The collar runs to 7 mm and tapers to shaft width at 8.8 mm. The lower ring has no open edge. |
| J042 | Left rear shaft / upper collar | flare | PASS | At 88.7 mm the shaft expands into the upper collar by 90.5 mm. The LOD changes the shaft from twelve to eight sides without displacing its center. |
| J043 | Left rear upper collar / upper underside | seat | PASS | The shoulder terminates flush at 93 mm with no visible breakthrough into the paper bed. |
| J044 | Left rear shaft / collision post | preserve separation | PASS | A 14 mm square box matches the upright center and both bearing planes. It leaves the passage clear. |
| J045 | Lower underside / support plane | stable contact | PASS | The lowest points sit at zero on a broad footprint with 35 base vertices on the main model and 31 on LOD1. |
| J046 | Lower bed / upper underside | paper access | PASS | The center has 88.5 mm of vertical clearance. A centered 297 by 210 mm rectangle clears all four lower collars by over 7.5 mm on both meshes. |
| J047 | Tray perimeters / collision floors and rails | retain cavity | PASS | Seven separate boxes per tray approximate the floor, sides, back and three front sections. The central front box is 220 mm wide. The simplified side rails fall 4.5 mm short of the high edge. |
| J048 | Collision boxes / shared boundaries | convex assembly | PASS | All 18 mesh and model pairs are distinct and each box has eight vertices, twelve triangles, paired edges and positive volume equal to its convex hull. Shared corner coordinates occur between separate objects. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
