# Independent Adversarial 3D Review — `office-writing-desk`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T03:08:50.445992+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A pale wooden writing desk with four tapered legs, side stretchers, a shallow drawer on the left and a dark hanging pull.
- **Summary**: The chamfered slab, splayed legs, rear bracing and offset pull drawer are identifiable at both scales. I inspected the six raw sheets, six WebPs, the texture set and the exported surfaces directly. The apparent diagonal fill in the section image is absent from the physical rear openings in perpendicular cuts and uncut views. GLB and FBX have 6,868 triangles, LOD1 has 3,652, with two closed shells in each. Both FBX quad diagonals retain positive normal agreement, and neither UV set has zero-area triangles or positive-area overlaps. Reimport evidence preserves the assembly.

### Structural Review

- **fastening**: Leg shoulders and the drawer housing blend into the underside. All eight rail ends meet full-width leg faces. Small domed caps sit in recessed seats on the outward faces. No through-shafts are modeled. Both leather returns join the drawer panel, with the front stud seated in the strap itself. The box slides on its housing floor.
- **load_path**: The 46 mm top spans four splayed uprights. The two side rails and two rear members link the legs against racking. The drawer bears on the housing at 577.3 mm, and the housing has a broad upper flange integrated with the slab.
- **stability**: All four pads reach the same zero plane in the 1,260 by 665 by 720 mm assembly. A uniform-volume mass estimate projects about 320 mm inside the support boundary at both detail levels. The nine convex collision pieces retain all four feet and the open front.
- **material_grain_direction**: Long grain runs across the top and drawer front, along the rails and down the legs. The pale oval figure is regular and subdued in the lit views. Dark stitched pull, dark foot pads and metallic heads remain distinct. The six 2048 px maps and embedded channel packing agree.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Rounded desktop | PASS |
| P002 | Left side stretcher | PASS |
| P003 | Right side stretcher | PASS |
| P004 | Rear stretcher | PASS |
| P005 | Raised rear apron | PASS |
| P006 | Drawer housing with flange | PASS |
| P007 | Drawer box and base | PASS |
| P008 | Drawer front | PASS |
| P009 | Folded stitched pull | PASS |
| P010 | Pull stud | PASS |
| P011 | Nine-piece collision assembly | PASS |
| P012 | Left front leg | PASS |
| P013 | Left front leg pad | PASS |
| P014 | Left front leg side-rail cap | PASS |
| P015 | Left rear leg | PASS |
| P016 | Left rear leg pad | PASS |
| P017 | Left rear leg side-rail cap | PASS |
| P018 | Left rear stretcher cap | PASS |
| P019 | Left raised rear apron cap | PASS |
| P020 | Right front leg | PASS |
| P021 | Right front leg pad | PASS |
| P022 | Right front leg side-rail cap | PASS |
| P023 | Right rear leg | PASS |
| P024 | Right rear leg pad | PASS |
| P025 | Right rear leg side-rail cap | PASS |
| P026 | Right rear stretcher cap | PASS |
| P027 | Right raised rear apron cap | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Left front leg / top | seat | PASS | A broadened shoulder blends into the underside at 674 mm, inside the slab perimeter. |
| J002 | Left front leg / pad | attach | PASS | The tapered leg ends in a smaller inset pad without an open seam. |
| J003 | Left front leg pad / ground | support | PASS | Flat base at zero, centered 604 mm laterally and 309 mm fore or aft of the origin. |
| J004 | Left side stretcher / Left front leg | brace | PASS | The 38 by 34 mm section runs into the leg between heights 498 and 532 mm. |
| J005 | Left front leg side-rail cap / leg | seat | PASS | The front or rear facing cap meets a recessed rim at the rail center height of 515 mm. |
| J006 | Left rear leg / top | seat | PASS | A broadened shoulder blends into the underside at 674 mm, inside the slab perimeter. |
| J007 | Left rear leg / pad | attach | PASS | The tapered leg ends in a smaller inset pad without an open seam. |
| J008 | Left rear leg pad / ground | support | PASS | Flat base at zero, centered 604 mm laterally and 309 mm fore or aft of the origin. |
| J009 | Left side stretcher / Left rear leg | brace | PASS | The 38 by 34 mm section runs into the leg between heights 498 and 532 mm. |
| J010 | Left rear leg side-rail cap / leg | seat | PASS | The front or rear facing cap meets a recessed rim at the rail center height of 515 mm. |
| J011 | Rear stretcher / Left rear leg | brace | PASS | 36 by 34 mm member joins the inside face. A longitudinal section and the uncut rear view agree. |
| J012 | Left rear stretcher cap / Left rear leg | seat | PASS | The outer cap is captured by a recess centered at 515 mm. Its dome has no exposed back. |
| J013 | Raised rear apron / Left rear leg | brace | PASS | 34 by 64 mm member joins the inside face. A longitudinal section and the uncut rear view agree. |
| J014 | Left raised rear apron cap / Left rear leg | seat | PASS | The outer cap is captured by a recess centered at 625 mm. Its dome has no exposed back. |
| J015 | Right front leg / top | seat | PASS | A broadened shoulder blends into the underside at 674 mm, inside the slab perimeter. |
| J016 | Right front leg / pad | attach | PASS | The tapered leg ends in a smaller inset pad without an open seam. |
| J017 | Right front leg pad / ground | support | PASS | Flat base at zero, centered 604 mm laterally and 309 mm fore or aft of the origin. |
| J018 | Right side stretcher / Right front leg | brace | PASS | The 38 by 34 mm section runs into the leg between heights 498 and 532 mm. |
| J019 | Right front leg side-rail cap / leg | seat | PASS | The front or rear facing cap meets a recessed rim at the rail center height of 515 mm. |
| J020 | Right rear leg / top | seat | PASS | A broadened shoulder blends into the underside at 674 mm, inside the slab perimeter. |
| J021 | Right rear leg / pad | attach | PASS | The tapered leg ends in a smaller inset pad without an open seam. |
| J022 | Right rear leg pad / ground | support | PASS | Flat base at zero, centered 604 mm laterally and 309 mm fore or aft of the origin. |
| J023 | Right side stretcher / Right rear leg | brace | PASS | The 38 by 34 mm section runs into the leg between heights 498 and 532 mm. |
| J024 | Right rear leg side-rail cap / leg | seat | PASS | The front or rear facing cap meets a recessed rim at the rail center height of 515 mm. |
| J025 | Rear stretcher / Right rear leg | brace | PASS | 36 by 34 mm member joins the inside face. A longitudinal section and the uncut rear view agree. |
| J026 | Right rear stretcher cap / Right rear leg | seat | PASS | The outer cap is captured by a recess centered at 515 mm. Its dome has no exposed back. |
| J027 | Raised rear apron / Right rear leg | brace | PASS | 34 by 64 mm member joins the inside face. A longitudinal section and the uncut rear view agree. |
| J028 | Right raised rear apron cap / Right rear leg | seat | PASS | The outer cap is captured by a recess centered at 625 mm. Its dome has no exposed back. |
| J029 | Raised rear apron / desktop | clearance | PASS | 17 mm clear above the apron. The two legs carry it at the ends. |
| J030 | Raised rear apron / rear stretcher | clearance | PASS | The central opening is 61 mm high without a diagonal face across it. |
| J031 | Drawer housing / slab | attach | PASS | The flange meets the underside at 674 mm across the width of the housing. |
| J032 | Housing floor / drawer bottom | support | PASS | Box floor thickness is 10.7 mm. The flat patch at 577.3 mm sits inside the housing floor. All touching triangle pairs resolve to the bearing plane. |
| J033 | Left drawer wall / housing | clearance | PASS | The 12 mm side wall clears the straight side of the housing by 7 mm and the roof by 6.4 mm. |
| J034 | Left drawer wall / floor and end walls | join | PASS | Continuous radiused inside corners join the base and both end walls. |
| J035 | Right drawer wall / housing | clearance | PASS | The 12 mm side wall clears the straight side of the housing by 7 mm and the roof by 6.4 mm. |
| J036 | Right drawer wall / floor and end walls | join | PASS | Continuous radiused inside corners join the base and both end walls. |
| J037 | Drawer back / housing | clearance | PASS | The back stops at 125 mm, with 7 mm to the inside rear wall. |
| J038 | Drawer front / box | join | PASS | The 21 mm panel joins the box at depth coordinate -284 mm and projects 3 mm past the housing. |
| J039 | Drawer front / opening | clearance | PASS | The face leaves 2.8 mm vertically and 3 mm at each side. Tested forward offsets of 5, 40, 150 and 300 mm on the two detail levels. Contact remains on the floor, including the chamfer edges. |
| J040 | Pull return at 621.75 to 626.25 mm / drawer front | anchor | PASS | A continuous 4.5 mm strap section connects to the front at depth coordinate -305 mm. |
| J041 | Pull return at 647.25 to 651.75 mm / drawer front | anchor | PASS | A continuous 4.5 mm strap section connects to the front at depth coordinate -305 mm. |
| J042 | Pull fold / lower edge | clearance | PASS | The bend descends to 568.25 mm in front of the case, with a visible open loop and no cut through the panel. |
| J043 | Pull stud / strap | seat | PASS | The domed stud meets the front leather at -329.75 mm. Its visible face is clear of the inner return. |
| J044 | Collision assembly / surface | approximate envelope | PASS | Nine closed convex pieces with 108 triangles cover the top, drawer, legs and rails. The rear proxy bridges the narrow rail slots and the drawer proxy omits the outer 2.4 mm of the stud. Footprint overlap is about 97.7 percent. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
