# Independent Adversarial 3D Review — `conference-speakerphone`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T03:45:42.978387+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A tabletop conference speakerphone with a perforated top, a green perimeter light and three front buttons for microphone, call and speaker volume.
- **Summary**: The three front symbols and broad grille identify a conference speakerphone from the neutral view. Across the six evidence images, six public previews and independent close views, the symbols stay legible and the mint surround is continuous. The 1944 triangle main FBX and GLB and 1296 triangle lower FBX all have four closed outward shells. The only intersections are the three controlled switch seats. Both UV layers on both levels have zero collapsed triangles and zero positive-area overlaps. The 1024 square texture channels match the packed maps and the reimport data agrees with the exports.

### Structural Review

- **fastening**: The broad pad, two faceted housing bands, recessed seam, colored rim and raised grille form one closed profile. Each button is a closed insert with a 15.7 mm wide base. I projected the insert geometry onto its own local housing facet and checked the section at each site. All three seats enter the housing by 1.70 mm with a consistent 2.20 mm face projection.
- **load_path**: The three switches bear separately on adjacent inclined flats, clear of the lip and lower seam. The circular top ledge transfers into the full tapered shoulder. Below the narrow belt, the lower housing spreads the load onto the continuous rubber-like pad.
- **stability**: The 142.96 by 142.96 by 56 mm enclosure bears at zero over 8780 square mm in the main mesh and 8724 square mm at the lower level. The main equal-density centroid is about 27.36 mm high and offset only 0.16 mm toward the controls. The measured support margins are 52.64 and 52.40 mm. The simple convex hull reaches the same floor plane.
- **material_grain_direction**: The dark molded housing has a roughness near 125 of 255. The darker pad and seam are rougher at about 171. The grille bevel samples near 189 metallic, while the mint strip and case are nonmetallic. Texture and normal detail carry the repeat of grille holes on a solid face. Its UV scale and registration are the same at both levels. No directional grain is expected on the molded parts.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Bearing pad | PASS |
| P002 | Lower housing | PASS |
| P003 | Recessed seam | PASS |
| P004 | Upper housing | PASS |
| P005 | Rounded top shoulder | PASS |
| P006 | Mint surround | PASS |
| P007 | Metal grille lip | PASS |
| P008 | Grille face and perforation pattern | PASS |
| P009 | Microphone switch seat | PASS |
| P010 | Microphone beveled cap | PASS |
| P011 | Microphone face symbol | PASS |
| P012 | Call switch seat | PASS |
| P013 | Call beveled cap | PASS |
| P014 | Call face symbol | PASS |
| P015 | Volume switch seat | PASS |
| P016 | Volume beveled cap | PASS |
| P017 | Volume face symbol | PASS |
| P018 | Convex housing proxy | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Bearing pad / support | Flat contact | PASS | The base closes at zero on a 53 mm circumradius polygon and bevels to 54 mm at 0.65 mm height. Both levels keep the full contact surface. |
| J002 | Pad / lower housing | Continuous stepped transition | PASS | At 2.8 mm the pad meets a positive ledge all around. The next chamfer rises to 4.3 mm without an open seam. |
| J003 | Lower housing / seam | Define the lower edge | PASS | The lower taper reaches its shoulder at 21.8 mm and steps inward after 22.6 mm. The dark groove has a 0.5 mm high central wall. |
| J004 | Seam / upper housing | Close the belt | PASS | The inner belt at 23 to 23.5 mm steps out into the broadest ridge at 23.9 to 24.7 mm. I sampled all 72 main and 48 reduced inner belt triangles. They retain the dark finish. |
| J005 | Upper housing / top shoulder | Support the top assembly | PASS | The twelve facets taper to a 58 mm corner radius at 50.7 mm height, then turn into the circular shoulder. The control seats do not reach this edge. |
| J006 | Top shoulder / surround | Thin raised trim | PASS | The shoulder meets the colored strip at 53.5 mm height. Its top spans radii 52 to 53.5 mm with continuous mint samples on every one of the 72 main and 48 reduced triangles. |
| J007 | Surround / grille lip | Recessed separation | PASS | A small valley at 53.2 mm separates the colored ring and metallic rise. Both levels keep a clean material boundary. |
| J008 | Grille lip / face | Close the grille | PASS | The metallic bevel reaches a flat top at 56 mm with a radius of 49.9 mm, leaving a narrow clean edge around the texture. All face normals are vertical. The radial fans share the same planar texture projection to within 0.001 texel. |
| J009 | Microphone seat / case | Inset on matching facet | PASS | The radial section at -120 degrees from positive X shows a 1.70 mm insertion perpendicular to the face. There are 30 intersecting triangle pairs in the main mesh and 20 in the lower mesh, all at the seat. No adjacent switch contact occurs. |
| J010 | Microphone cap / seat | Continuous raised edge | PASS | The outer skirt rises 0.78 mm above the housing and turns inward at 1.32 mm to carry the upper face at 2.20 mm. Its center stays at height 38.82 mm in both levels. |
| J011 | Microphone icon / cap | Printed face detail | PASS | The U-shaped cradle and capsule remains centered and inside the bevel across the change from twelve sides to eight. No duplicate decal plane is present. |
| J012 | Call seat / case | Inset on matching facet | PASS | The radial section at -90 degrees from positive X shows a 1.70 mm insertion perpendicular to the face. There are 30 intersecting triangle pairs in the main mesh and 20 in the lower mesh, all at the seat. No adjacent switch contact occurs. |
| J013 | Call cap / seat | Continuous raised edge | PASS | The outer skirt rises 0.78 mm above the housing and turns inward at 1.32 mm to carry the upper face at 2.20 mm. Its center stays at height 38.82 mm in both levels. |
| J014 | Call icon / cap | Printed face detail | PASS | The diagonal handset remains centered and inside the bevel across the change from twelve sides to eight. No duplicate decal plane is present. |
| J015 | Volume seat / case | Inset on matching facet | PASS | The radial section at -60 degrees from positive X shows a 1.70 mm insertion perpendicular to the face. There are 30 intersecting triangle pairs in the main mesh and 20 in the lower mesh, all at the seat. No adjacent switch contact occurs. |
| J016 | Volume cap / seat | Continuous raised edge | PASS | The outer skirt rises 0.78 mm above the housing and turns inward at 1.32 mm to carry the upper face at 2.20 mm. Its center stays at height 38.82 mm in both levels. |
| J017 | Volume icon / cap | Printed face detail | PASS | The speaker and two arcs remains centered and inside the bevel across the change from twelve sides to eight. No duplicate decal plane is present. |
| J018 | Proxy / support | Match contact | PASS | The single closed convex proxy has 68 triangles. Its twelve sided base starts at zero, with a footprint intersection over union of 0.981 and a 1 mm boundary difference against the main support. |
| J019 | Proxy / housing | Follow two slopes | PASS | The hull reaches full width at 24 mm and closes at 56 mm. It matches the outer plan silhouette and bridges the fine seam and top bevel. |
| J020 | Microphone cap / proxy | Simplify the small projection | PASS | The underlying hull follows the inclined housing facet. The raised key is omitted from collision and its furthest offset from the plane is approximately 2.4 mm. |
| J021 | Call cap / proxy | Simplify the small projection | PASS | The underlying hull follows the inclined housing facet. The raised key is omitted from collision and its furthest offset from the plane is approximately 2.4 mm. |
| J022 | Volume cap / proxy | Simplify the small projection | PASS | The underlying hull follows the inclined housing facet. The raised key is omitted from collision and its furthest offset from the plane is approximately 2.4 mm. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
