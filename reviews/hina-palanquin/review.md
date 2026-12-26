# Independent Adversarial 3D Review — `hina-palanquin`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T07:03:24.851264+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A miniature Japanese ceremonial palanquin with a black lacquered enclosed cabin, gold plum branches and trim, bamboo blinds, a roof beam and red tassels.
- **Summary**: The 205 x 82 x 156 mm miniature has a solid decorated cabin, a convex roof profile with turned-up ends and two suspended tassels. Both bows clear the eaves despite apparent overlap in front view. The six evidence images, previews and reload agree with the geometry. The main FBX and GLB have 1760 triangles and the reduced FBX has 1072. Each has one closed outward surface after welding seams, four true bow openings, no nonadjacent intersections and zero collapsed or overlapping triangles on either UV set.

### Structural Review

- **fastening**: Four corner feet widen into the plinth. The side panels sit within raised posts and rails. The ridge has a broad saddle under the beam and a smaller foot under the finial. Each red cord is continuous from the underside of the beam through the knot into the tassel.
- **load_path**: The crest and suspended ornaments feed the beam. Its central seat bears on the curved roof, which rests on the top rail. The solid cabin distributes the load through the plinth to four feet.
- **stability**: All four 10.8 mm square pads meet Z=0 in each detail level. Their centers are at X=+/-41 and Y=+/-29 mm. The uniform-density center projects at the origin with 34.4 mm to the nearest edge of the support polygon. Each 11 mm square proxy foot covers its display pad.
- **material_grain_direction**: The lacquer has low roughness and subtle streaks along the roof. Gold ornament and caps carry a metallic response. The three inset blinds have horizontal weave and red vertical ties. The nonmetallic tassel fibers run down toward the hem. All six 1024-square maps and the embedded channel values agree.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Lower plinth and rim | PASS |
| P002 | Cabin sill | PASS |
| P003 | Front blind and trim | PASS |
| P004 | Rear plum panel | PASS |
| P005 | Left blind and trim | PASS |
| P006 | Right blind and trim | PASS |
| P007 | Upper rail | PASS |
| P008 | Roof and decorated gables | PASS |
| P009 | Ridge saddle | PASS |
| P010 | Carrying beam | PASS |
| P011 | Gold crest and neck | PASS |
| P012 | Left front foot | PASS |
| P013 | Left front corner post | PASS |
| P014 | Collision 07 for left front foot | PASS |
| P015 | Left rear foot | PASS |
| P016 | Left rear corner post | PASS |
| P017 | Collision 08 for left rear foot | PASS |
| P018 | Left turned eave | PASS |
| P019 | Left gilt beam cap | PASS |
| P020 | Left beam binding and cord | PASS |
| P021 | Left bow knot | PASS |
| P022 | Left inner bow loop | PASS |
| P023 | Left outer bow loop | PASS |
| P024 | Left tassel collar | PASS |
| P025 | Left tassel skirt | PASS |
| P026 | Left collision tassel | PASS |
| P027 | Right front foot | PASS |
| P028 | Right front corner post | PASS |
| P029 | Collision 10 for right front foot | PASS |
| P030 | Right rear foot | PASS |
| P031 | Right rear corner post | PASS |
| P032 | Collision 11 for right rear foot | PASS |
| P033 | Right turned eave | PASS |
| P034 | Right gilt beam cap | PASS |
| P035 | Right beam binding and cord | PASS |
| P036 | Right bow knot | PASS |
| P037 | Right inner bow loop | PASS |
| P038 | Right outer bow loop | PASS |
| P039 | Right tassel collar | PASS |
| P040 | Right tassel skirt | PASS |
| P041 | Right collision tassel | PASS |
| P042 | Collision body | PASS |
| P043 | Collision eaves | PASS |
| P044 | Collision ridge | PASS |
| P045 | Collision beam | PASS |
| P046 | Collision crest | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Left front foot / ground | Keep the plinth level | PASS | At X=-41 and Y=-29 mm the foot covers 116.64 square mm at Z=0 in both meshes. |
| J002 | Left front foot / plinth | Carry the base | PASS | The stem broadens to about 144 square mm at Z=11 mm. A vertical ray through the foot runs continuously to the roof. |
| J003 | Left front post / sill and upper rail | Tie the panels to the frame | PASS | The post projects 2.3 mm beyond the recessed panel surfaces in both directions and joins the rails without a gap. |
| J004 | Left front collision foot / ground | Match the visible pad | PASS | The 121 square mm flat proxy footprint covers the complete pad at the same elevation. |
| J005 | Left front collision foot / body | Keep the block supported | PASS | An 11 by 11 mm contact face meets the bottom of the body proxy at Z=11 mm. |
| J006 | Left rear foot / ground | Keep the plinth level | PASS | At X=-41 and Y=29 mm the foot covers 116.64 square mm at Z=0 in both meshes. |
| J007 | Left rear foot / plinth | Carry the base | PASS | The stem broadens to about 144 square mm at Z=11 mm. A vertical ray through the foot runs continuously to the roof. |
| J008 | Left rear post / sill and upper rail | Tie the panels to the frame | PASS | The post projects 2.3 mm beyond the recessed panel surfaces in both directions and joins the rails without a gap. |
| J009 | Left rear collision foot / ground | Match the visible pad | PASS | The 121 square mm flat proxy footprint covers the complete pad at the same elevation. |
| J010 | Left rear collision foot / body | Keep the block supported | PASS | An 11 by 11 mm contact face meets the bottom of the body proxy at Z=11 mm. |
| J011 | Left eave / gable | Keep the projecting roof solid | PASS | The eave has a continuous underside at Z=98 mm and rises toward the 65 mm outer extent. It retains at least 7 mm of depth. |
| J012 | Left cap / beam | Terminate the beam | PASS | The cap flares slightly around the 12 mm shaft and closes at 102.5 mm from center. |
| J013 | Left binding and cord / beam | Anchor the tassel | PASS | The 2.6 mm wide cord runs straight into the beam under the red band. A vertical ray 70 mm from center crosses a single interval from Z=50 to 137 mm. |
| J014 | Left cord / knot | Hold both loops | PASS | The neck is continuous into the solid center of the bow. The cord clears the outer roof edge by 3.7 mm. |
| J015 | Left inner loop / knot | Keep both returns seated and the loop open | PASS | The two branches reconnect around a real opening of 14.48 square mm at Y=0.2 mm. Reduced detail retains 12.93 square mm. |
| J016 | Left outer loop / knot | Keep both returns seated and the loop open | PASS | The two branches reconnect around a real opening of 14.48 square mm at Y=0.2 mm. Reduced detail retains 12.93 square mm. |
| J017 | Left bow / eave | Avoid penetration at the narrowest gap | PASS | The measured surface separation is 0.45 mm in the main mesh and 0.63 mm in the reduced mesh. |
| J018 | Left collar / knot | Transfer the hanging load | PASS | The lower cord is 2.6 mm across at Z=90 mm and enters the flared cap below the knot. |
| J019 | Left skirt / collar | Keep the fringe clear | PASS | The skirt widens from the neck to a closed hem at Z=50 mm outside the cabin profile. |
| J020 | Left collision tassel / roof | Connect the simplified pendant | PASS | The 13 mm wide pendant proxy meets the eave box over 19.5 square mm. The fine cord and loop openings are omitted from collision. |
| J021 | Right front foot / ground | Keep the plinth level | PASS | At X=41 and Y=-29 mm the foot covers 116.64 square mm at Z=0 in both meshes. |
| J022 | Right front foot / plinth | Carry the base | PASS | The stem broadens to about 144 square mm at Z=11 mm. A vertical ray through the foot runs continuously to the roof. |
| J023 | Right front post / sill and upper rail | Tie the panels to the frame | PASS | The post projects 2.3 mm beyond the recessed panel surfaces in both directions and joins the rails without a gap. |
| J024 | Right front collision foot / ground | Match the visible pad | PASS | The 121 square mm flat proxy footprint covers the complete pad at the same elevation. |
| J025 | Right front collision foot / body | Keep the block supported | PASS | An 11 by 11 mm contact face meets the bottom of the body proxy at Z=11 mm. |
| J026 | Right rear foot / ground | Keep the plinth level | PASS | At X=41 and Y=29 mm the foot covers 116.64 square mm at Z=0 in both meshes. |
| J027 | Right rear foot / plinth | Carry the base | PASS | The stem broadens to about 144 square mm at Z=11 mm. A vertical ray through the foot runs continuously to the roof. |
| J028 | Right rear post / sill and upper rail | Tie the panels to the frame | PASS | The post projects 2.3 mm beyond the recessed panel surfaces in both directions and joins the rails without a gap. |
| J029 | Right rear collision foot / ground | Match the visible pad | PASS | The 121 square mm flat proxy footprint covers the complete pad at the same elevation. |
| J030 | Right rear collision foot / body | Keep the block supported | PASS | An 11 by 11 mm contact face meets the bottom of the body proxy at Z=11 mm. |
| J031 | Right eave / gable | Keep the projecting roof solid | PASS | The eave has a continuous underside at Z=98 mm and rises toward the 65 mm outer extent. It retains at least 7 mm of depth. |
| J032 | Right cap / beam | Terminate the beam | PASS | The cap flares slightly around the 12 mm shaft and closes at 102.5 mm from center. |
| J033 | Right binding and cord / beam | Anchor the tassel | PASS | The 2.6 mm wide cord runs straight into the beam under the red band. A vertical ray 70 mm from center crosses a single interval from Z=50 to 137 mm. |
| J034 | Right cord / knot | Hold both loops | PASS | The neck is continuous into the solid center of the bow. The cord clears the outer roof edge by 3.7 mm. |
| J035 | Right inner loop / knot | Keep both returns seated and the loop open | PASS | The two branches reconnect around a real opening of 14.48 square mm at Y=0.2 mm. Reduced detail retains 12.93 square mm. |
| J036 | Right outer loop / knot | Keep both returns seated and the loop open | PASS | The two branches reconnect around a real opening of 14.48 square mm at Y=0.2 mm. Reduced detail retains 12.93 square mm. |
| J037 | Right bow / eave | Avoid penetration at the narrowest gap | PASS | The measured surface separation is 0.45 mm in the main mesh and 0.63 mm in the reduced mesh. |
| J038 | Right collar / knot | Transfer the hanging load | PASS | The lower cord is 2.6 mm across at Z=90 mm and enters the flared cap below the knot. |
| J039 | Right skirt / collar | Keep the fringe clear | PASS | The skirt widens from the neck to a closed hem at Z=50 mm outside the cabin profile. |
| J040 | Right collision tassel / roof | Connect the simplified pendant | PASS | The 13 mm wide pendant proxy meets the eave box over 19.5 square mm. The fine cord and loop openings are omitted from collision. |
| J041 | Plinth / cabin sill | Spread the four supports | PASS | The wide platform spans Z=11 to 17.5 mm and steps into a 98 by 73 mm sill section at Z=19 mm. |
| J042 | Front blind / frame | Seat the decorated face | PASS | The inset face belongs to the solid cabin between the posts. The pattern stays on the panel and the relief is closed at each edge. |
| J043 | Rear plum panel / frame | Seat the decorated face | PASS | The inset face belongs to the solid cabin between the posts. The pattern stays on the panel and the relief is closed at each edge. |
| J044 | Left blind / frame | Seat the decorated face | PASS | The inset face belongs to the solid cabin between the posts. The pattern stays on the panel and the relief is closed at each edge. |
| J045 | Right blind / frame | Seat the decorated face | PASS | The inset face belongs to the solid cabin between the posts. The pattern stays on the panel and the relief is closed at each edge. |
| J046 | Cabin / upper rail | Close the top of the inset panels | PASS | The middle section of 6789 square mm expands to 7468 square mm at Z=93 mm. |
| J047 | Rail / roof | Carry the roof overhang | PASS | The frame remains filled to the 130 by 82 mm underside of the roof at Z=98 mm. |
| J048 | Roof / saddle | Support the carrying bar | PASS | The ridge steps into a flared seat with 277 square mm of section at Z=124.6 mm. |
| J049 | Saddle / beam | Center the long span | PASS | The neck retains 174 square mm immediately below the 12 mm deep beam in both meshes. |
| J050 | Beam / crest | Secure the finial | PASS | The crest grows from a filled section exceeding 86 square mm at Z=137.02 mm. The center stays continuous to Z=156 mm. |
| J051 | Collision Body / eaves | Verify convex proxy support | PASS | The shared horizontal face measures 7752 square mm at Z=98 mm within export precision. |
| J052 | Collision Eaves / ridge | Verify convex proxy support | PASS | The shared horizontal face measures 4838 square mm at Z=110 mm within export precision. |
| J053 | Collision Ridge / beam | Verify convex proxy support | PASS | The shared horizontal face measures 708 square mm at Z=125 mm within export precision. |
| J054 | Collision Beam / crest | Verify convex proxy support | PASS | The shared horizontal face measures 160 square mm at Z=137 mm within export precision. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
