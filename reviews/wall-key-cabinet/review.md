# Independent Adversarial 3D Review — `wall-key-cabinet`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T03:43:20.242140+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A shallow lockable metal cabinet or wall box with two brass hinges on the left, a keyhole at the lower right and four corner screws.
- **Summary**: The shallow enclosure reads as a closed lockable cabinet. The hinges, recessed keyway, eight cross drives and panel reveal survive reduction from 6826 triangles in the FBX and GLB to 3802 in the lower FBX. I verified all six evidence images and the six previews, then inspected the exports at grazing incidence and through each hardware seat. Each level is a single closed exterior, including the door. There is no separate interior or moving mechanism. No self-intersection, inverted surface, zero-area UV triangle or positive-area UV overlap appeared on either channel. The reimport measurements and the six texture channels agree with the files.

### Structural Review

- **fastening**: The frame, stepped door and rear pan form one enclosure. Both hinge barrels have a 3.2 mm wide web back to the hinge-side reveal. The lock is seated below the door face. Four front heads rise from the frame and four recessed rear heads sit clear of the mounting plane. They read as panel fasteners. Wall anchors and working lock internals are outside the visible assembly.
- **load_path**: The lock meets the door through its circular flange. The left edge ties into the frame along the full reveal with additional stock beneath both barrels. The side returns join the broad rear perimeter and bottom. The frame can sit flat against a vertical surface without balancing on a screw head.
- **stability**: The perimeter reaches the wall plane at Y 50 mm. The central back is recessed 1.05 mm and the rear heads are set back 0.32 mm. The 400 by 100 by 280 mm body also bears at Z zero over 30552 square mm. Its equal-density centroid falls 39.4 mm inside the support boundary in both levels. No installation hardware or load capacity was assumed.
- **material_grain_direction**: The warm gray enamel is smooth across the front and rear. The door has a median roughness near 99 of 255 and metallic value 19. Brass on both hinges and the lock is near 74 and 226 respectively. The cross cuts and keyway have visible depth. The subtle variation has no directional grain requirement or visible split at a seam.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Rounded enclosure and side walls | PASS |
| P002 | Front perimeter frame | PASS |
| P003 | Inset back panel and mounting rim | PASS |
| P004 | Lower bearing face | PASS |
| P005 | Closed door | PASS |
| P006 | Dark perimeter reveal | PASS |
| P007 | Lock escutcheon | PASS |
| P008 | Lock cylinder face | PASS |
| P009 | Keyway and back wall | PASS |
| P010 | Lower hinge supporting web | PASS |
| P011 | Lower hinge lower knuckle | PASS |
| P012 | Lower hinge middle knuckle | PASS |
| P013 | Lower hinge upper knuckle | PASS |
| P014 | Upper hinge supporting web | PASS |
| P015 | Upper hinge lower knuckle | PASS |
| P016 | Upper hinge middle knuckle | PASS |
| P017 | Upper hinge upper knuckle | PASS |
| P018 | Front screw at X -183, Z 14.7 mm | PASS |
| P019 | Front screw at X 183, Z 14.7 mm | PASS |
| P020 | Front screw at X -183, Z 265.3 mm | PASS |
| P021 | Front screw at X 183, Z 265.3 mm | PASS |
| P022 | Rear screw at X -183, Z 14.7 mm | PASS |
| P023 | Rear screw at X 183, Z 14.7 mm | PASS |
| P024 | Rear screw at X -183, Z 265.3 mm | PASS |
| P025 | Rear screw at X 183, Z 265.3 mm | PASS |
| P026 | Case convex proxy | PASS |
| P027 | Lock convex proxy | PASS |
| P028 | Lower hinge convex proxy | PASS |
| P029 | Upper hinge convex proxy | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Bearing face / support | Bottom datum | PASS | The flat at zero spans Y -34 to 46.4 mm between the bevels. No projection drops below it. |
| J002 | Bottom / side returns | Closed shell | PASS | The bottom turns through 3.6 mm at the front and rear edges. Both lateral edges round up to the full body width. |
| J003 | Top / side returns | Close upper corners | PASS | The full 280 mm height is maintained across a flat top. The curved shoulders meet each side without an open seam. |
| J004 | Frame / case | Continuous front flange | PASS | The two jambs and rails share the front plane at Y -37.6 mm and return to the case at the outside corners. |
| J005 | Back panel / rim | Form a shallow recess | PASS | The pan lies at Y 48.95 mm with a continuous stepped perimeter extending to 50 mm. |
| J006 | Mounting rim / wall plane | Planar contact | PASS | About 23000 square mm of rear rim reaches the outer plane on each level. All central relief and rear drive heads stay inside it. |
| J007 | Bottom door edge / frame | Shadow line | PASS | Z 18.4 to 21.6 mm bounds the recessed strip at Y -33 mm. The transition steps out to the door at -38.6 mm and to the frame at -37.6 mm without an open cut. |
| J008 | Top door edge / frame | Shadow line | PASS | Z 258.4 to 261.6 mm bounds the recessed strip at Y -33 mm. The transition steps out to the door at -38.6 mm and to the frame at -37.6 mm without an open cut. |
| J009 | Left door edge / frame | Shadow line | PASS | X -169.6 to -166.4 mm bounds the recessed strip at Y -33 mm. The transition steps out to the door at -38.6 mm and to the frame at -37.6 mm without an open cut. |
| J010 | Right door edge / frame | Shadow line | PASS | X 166.4 to 169.6 mm bounds the recessed strip at Y -33 mm. The transition steps out to the door at -38.6 mm and to the frame at -37.6 mm without an open cut. |
| J011 | Lower hinge web / reveal | Solid barrel support | PASS | The web spans X -169.6 to -166.4 mm and rises from the reveal between Z 50 and 106 mm. It is continuous at both ends. |
| J012 | Lower hinge barrel / web | Tangent seat | PASS | The transverse section at Z 78 mm joins the web at Y -39.44 mm to the barrel centered at X -168 and Y -44.6 mm. The 10.8 mm diameter clears the panel. |
| J013 | Lower lower / middle knuckle | Pin relief | PASS | The circumferential groove near Z 68.3 mm removes about 0.68 mm at the crest and retains a solid core. |
| J014 | Lower middle / upper knuckle | Pin relief | PASS | The second groove near Z 87.7 mm and the rounded closure at 106 mm remain aligned in both exports. |
| J015 | Upper hinge web / reveal | Solid barrel support | PASS | The web spans X -169.6 to -166.4 mm and rises from the reveal between Z 174 and 230 mm. It is continuous at both ends. |
| J016 | Upper hinge barrel / web | Tangent seat | PASS | The transverse section at Z 202 mm joins the web at Y -39.44 mm to the barrel centered at X -168 and Y -44.6 mm. The 10.8 mm diameter clears the panel. |
| J017 | Upper lower / middle knuckle | Pin relief | PASS | The circumferential groove near Z 192.3 mm removes about 0.68 mm at the crest and retains a solid core. |
| J018 | Upper middle / upper knuckle | Pin relief | PASS | The second groove near Z 211.7 mm and the rounded closure at 230 mm remain aligned in both exports. |
| J019 | Escutcheon / door | Recessed flange | PASS | The seat at Y -37.7 mm lies about 0.9 mm below the door surface around X 122 and Z 72 mm. Its stepped lip follows the panel with no open seam. |
| J020 | Cylinder / escutcheon | Concentric stepped boss | PASS | The recessed ring at Y -46.75 mm separates the flange from the smaller face projecting out to -50 mm. |
| J021 | Keyway / cylinder | Cut through the raised face | PASS | The mouth narrows to a 3.94 mm slot and opens into a roughly 10.3 mm round bore. Both parts end at Y -39.4 mm, 10.6 mm behind the face. A closed back prevents a through-hole. |
| J022 | Front screw at X -183, Z 14.7 mm / frame | Countersunk seat | PASS | The centered head reaches Y -40.12 mm. It steps up from an annular recess in the front frame. |
| J023 | Front screw at X -183, Z 14.7 mm / drive | Recessed cross | PASS | All four arms of the drive cut into the head with a closed floor at Y -38.31 mm, retaining 1.81 mm of visible relief. |
| J024 | Front screw at X 183, Z 14.7 mm / frame | Countersunk seat | PASS | The centered head reaches Y -40.12 mm. It steps up from an annular recess in the front frame. |
| J025 | Front screw at X 183, Z 14.7 mm / drive | Recessed cross | PASS | All four arms of the drive cut into the head with a closed floor at Y -38.31 mm, retaining 1.81 mm of visible relief. |
| J026 | Front screw at X -183, Z 265.3 mm / frame | Countersunk seat | PASS | The centered head reaches Y -40.12 mm. It steps up from an annular recess in the front frame. |
| J027 | Front screw at X -183, Z 265.3 mm / drive | Recessed cross | PASS | All four arms of the drive cut into the head with a closed floor at Y -38.31 mm, retaining 1.81 mm of visible relief. |
| J028 | Front screw at X 183, Z 265.3 mm / frame | Countersunk seat | PASS | The centered head reaches Y -40.12 mm. It steps up from an annular recess in the front frame. |
| J029 | Front screw at X 183, Z 265.3 mm / drive | Recessed cross | PASS | All four arms of the drive cut into the head with a closed floor at Y -38.31 mm, retaining 1.81 mm of visible relief. |
| J030 | Rear screw at X -183, Z 14.7 mm / frame | Countersunk seat | PASS | The centered head reaches Y 49.68 mm. It remains below the rear contact rim on both meshes. |
| J031 | Rear screw at X -183, Z 14.7 mm / drive | Recessed cross | PASS | All four arms of the drive cut into the head with a closed floor at Y 47.87 mm, retaining 1.81 mm of visible relief. |
| J032 | Rear screw at X 183, Z 14.7 mm / frame | Countersunk seat | PASS | The centered head reaches Y 49.68 mm. It remains below the rear contact rim on both meshes. |
| J033 | Rear screw at X 183, Z 14.7 mm / drive | Recessed cross | PASS | All four arms of the drive cut into the head with a closed floor at Y 47.87 mm, retaining 1.81 mm of visible relief. |
| J034 | Rear screw at X -183, Z 265.3 mm / frame | Countersunk seat | PASS | The centered head reaches Y 49.68 mm. It remains below the rear contact rim on both meshes. |
| J035 | Rear screw at X -183, Z 265.3 mm / drive | Recessed cross | PASS | All four arms of the drive cut into the head with a closed floor at Y 47.87 mm, retaining 1.81 mm of visible relief. |
| J036 | Rear screw at X 183, Z 265.3 mm / frame | Countersunk seat | PASS | The centered head reaches Y 49.68 mm. It remains below the rear contact rim on both meshes. |
| J037 | Rear screw at X 183, Z 265.3 mm / drive | Recessed cross | PASS | All four arms of the drive cut into the head with a closed floor at Y 47.87 mm, retaining 1.81 mm of visible relief. |
| J038 | Case proxy / cabinet | Simple body envelope | PASS | The closed box matches the floor, back plane and full width and height. Its flat base covers the rounded footprint with 0.867 intersection over union. The front plane at Y -38.1 mm splits the difference between door and frame. |
| J039 | Lock proxy / case proxy | Capture projecting boss | PASS | The 41 mm square box meets the body at Y -38.1 mm and reaches -50 mm. It fills the small key cut and understates the widest part of the trim by about 2.2 mm. |
| J040 | Lower hinge proxy / case proxy | Capture barrel projection | PASS | The box spans the full 10.8 mm barrel width and Z 50 to 106 mm. It meets the case at -38.1 mm without extending beyond the front datum. |
| J041 | Upper hinge proxy / case proxy | Capture barrel projection | PASS | The box spans the full 10.8 mm barrel width and Z 174 to 230 mm. It meets the case at -38.1 mm without extending beyond the front datum. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
