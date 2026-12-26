# Independent Adversarial 3D Review — `freestanding-whiteboard`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T03:13:24.957788+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A mobile whiteboard with two pivoting side supports, a marker ledge and four caster wheels on a pair of T-shaped feet.
- **Summary**: The double-sided writing surface, edge rail, tray, two support pivots and four rollers are identifiable from the six evidence sheets and six public images. Supplementary export views resolve the two collars, four wheel brackets and marker return at both detail levels. The 1,530 by 620 by 1,410 mm assembly is a single closed static surface. GLB and full FBX have 7,994 triangles and LOD1 has 5,242. Neither FBX diagonal creates a reversed face, self-intersection, collapsed UV triangle or area overlap on either channel. Reimport views agree on scale and the seated stance.

### Structural Review

- **fastening**: A continuous stepped edge captures both writing faces. Two aligned shouldered spindles bridge the gaps from the side frame to the uprights, with recessed hex retainers outside. The ledge has a full-width root fillet. The posts broaden into the bases, which carry single-sided wheel brackets on short mounting bosses. Each bracket reaches a central axle through the inner hub. Moving interfaces are represented in a fixed pose.
- **load_path**: The framed panel ties the posts through centered collars at 995 mm height. The T joints feed the two 620 mm base rails. Each rail bears through two stems, a cantilever bracket and hub into the tread. The tray returns its load directly into the lower rail.
- **stability**: Eight lowest vertices form four 18 mm longitudinal tread contacts at a common zero height, with a 528 mm wheelbase. A uniform-volume estimate projects less than 0.66 mm forward of center and at least 263.34 mm inside the contact hull on each mesh. Left-right symmetry holds for the entire vertex set and front-back symmetry for the running gear.
- **material_grain_direction**: No wood grain applies. The pale nonmetallic writing faces are visually distinct from the subtly brushed rails. Sampled roughness values on the faces and dark tread are about 62 and 159 of 255. The exposed steel brackets are strongly metallic. All six 2048 px texture outputs agree with the embedded channels and the inverted smoothness packing.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Front writing face | PASS |
| P002 | Back writing face | PASS |
| P003 | Perimeter rail and reveal | PASS |
| P004 | Marker ledge | PASS |
| P005 | Rolled tray lip | PASS |
| P006 | Twelve-piece collision set | PASS |
| P007 | Left upright | PASS |
| P008 | Left pivot and inner washers | PASS |
| P009 | Left outer collar with hex socket | PASS |
| P010 | Left cross foot | PASS |
| P011 | Left front mounting stem | PASS |
| P012 | Left front single-arm bracket | PASS |
| P013 | Left front axle and hub | PASS |
| P014 | Left front tire | PASS |
| P015 | Left back mounting stem | PASS |
| P016 | Left back single-arm bracket | PASS |
| P017 | Left back axle and hub | PASS |
| P018 | Left back tire | PASS |
| P019 | Right upright | PASS |
| P020 | Right pivot and inner washers | PASS |
| P021 | Right outer collar with hex socket | PASS |
| P022 | Right cross foot | PASS |
| P023 | Right front mounting stem | PASS |
| P024 | Right front single-arm bracket | PASS |
| P025 | Right front axle and hub | PASS |
| P026 | Right front tire | PASS |
| P027 | Right back mounting stem | PASS |
| P028 | Right back single-arm bracket | PASS |
| P029 | Right back axle and hub | PASS |
| P030 | Right back tire | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Front writing face / left rail | capture | PASS | The 28 mm core returns into a 35 mm thick surround. The inset and narrow reveal stay closed around this edge. |
| J002 | Front writing face / right rail | capture | PASS | The 28 mm core returns into a 35 mm thick surround. The inset and narrow reveal stay closed around this edge. |
| J003 | Front writing face / upper rail | capture | PASS | The 28 mm core returns into a 35 mm thick surround. The inset and narrow reveal stay closed around this edge. |
| J004 | Front writing face / lower rail | capture | PASS | The 28 mm core returns into a 35 mm thick surround. The inset and narrow reveal stay closed around this edge. |
| J005 | Back writing face / left rail | capture | PASS | The 28 mm core returns into a 35 mm thick surround. The inset and narrow reveal stay closed around this edge. |
| J006 | Back writing face / right rail | capture | PASS | The 28 mm core returns into a 35 mm thick surround. The inset and narrow reveal stay closed around this edge. |
| J007 | Back writing face / upper rail | capture | PASS | The 28 mm core returns into a 35 mm thick surround. The inset and narrow reveal stay closed around this edge. |
| J008 | Back writing face / lower rail | capture | PASS | The 28 mm core returns into a 35 mm thick surround. The inset and narrow reveal stay closed around this edge. |
| J009 | Left tray end / lower frame | attach | PASS | The 6 mm thick tray roots into a flared section between heights 591 and 601 mm, clear of the writing area. |
| J010 | Left tray end / retaining lip | return | PASS | A rounded transition turns upward to 613.5 mm. The free end is closed. |
| J011 | Left panel frame / spindle | anchor | PASS | A stepped boss projects from the side at height 995 mm and necks to an approximately 17 mm diameter pin. |
| J012 | Left spindle / post | support | PASS | The shoulder and inner seat span the 16.5 mm frame clearance up to the 37 mm post. |
| J013 | Left outer collar / post | retain | PASS | A short neck supports a projecting domed ring, clear of the side face outside its seat. |
| J014 | Left hex socket / collar | recess | PASS | The hex recess retains a closed back near lateral distance 761.3 mm. The outer collar reaches 765 mm. |
| J015 | Left upright / foot | brace | PASS | The post widens into the upper surface of the 53 by 48 mm rail at height 134 mm. |
| J016 | Left front base / mounting stem | seat | PASS | A round flange meets the underside at height 86 mm and narrows to a short mounting boss. |
| J017 | Left front stem / bracket | support | PASS | The boss joins the bracket top at height 81 mm. The bracket roof is 6 mm thick. |
| J018 | Left front bracket / axle | support | PASS | The 8 mm thick inboard arm descends past the 36 mm wheel axis. A solid central journal reaches the inner hub. |
| J019 | Left front axle / hub | join | PASS | The approximately 16.6 mm journal is continuous with the stepped hub. No unsupported disk. |
| J020 | Left front hub / tire | seat | PASS | The hub is concentric with the 72 mm outside diameter wheel, with a recessed outer seat. |
| J021 | Left front tire / bracket | clearance | PASS | Tire crown at 72 mm clears the roof underside at 75 mm. The inboard sidewall clears the arm outside the axle. |
| J022 | Left front tread / floor | support | PASS | Both ends of the tread contact edge reach zero at a fore or aft offset of 264 mm. |
| J023 | Left back base / mounting stem | seat | PASS | A round flange meets the underside at height 86 mm and narrows to a short mounting boss. |
| J024 | Left back stem / bracket | support | PASS | The boss joins the bracket top at height 81 mm. The bracket roof is 6 mm thick. |
| J025 | Left back bracket / axle | support | PASS | The 8 mm thick inboard arm descends past the 36 mm wheel axis. A solid central journal reaches the inner hub. |
| J026 | Left back axle / hub | join | PASS | The approximately 16.6 mm journal is continuous with the stepped hub. No unsupported disk. |
| J027 | Left back hub / tire | seat | PASS | The hub is concentric with the 72 mm outside diameter wheel, with a recessed outer seat. |
| J028 | Left back tire / bracket | clearance | PASS | Tire crown at 72 mm clears the roof underside at 75 mm. The inboard sidewall clears the arm outside the axle. |
| J029 | Left back tread / floor | support | PASS | Both ends of the tread contact edge reach zero at a fore or aft offset of 264 mm. |
| J030 | Right tray end / lower frame | attach | PASS | The 6 mm thick tray roots into a flared section between heights 591 and 601 mm, clear of the writing area. |
| J031 | Right tray end / retaining lip | return | PASS | A rounded transition turns upward to 613.5 mm. The free end is closed. |
| J032 | Right panel frame / spindle | anchor | PASS | A stepped boss projects from the side at height 995 mm and necks to an approximately 17 mm diameter pin. |
| J033 | Right spindle / post | support | PASS | The shoulder and inner seat span the 16.5 mm frame clearance up to the 37 mm post. |
| J034 | Right outer collar / post | retain | PASS | A short neck supports a projecting domed ring, clear of the side face outside its seat. |
| J035 | Right hex socket / collar | recess | PASS | The hex recess retains a closed back near lateral distance 761.3 mm. The outer collar reaches 765 mm. |
| J036 | Right upright / foot | brace | PASS | The post widens into the upper surface of the 53 by 48 mm rail at height 134 mm. |
| J037 | Right front base / mounting stem | seat | PASS | A round flange meets the underside at height 86 mm and narrows to a short mounting boss. |
| J038 | Right front stem / bracket | support | PASS | The boss joins the bracket top at height 81 mm. The bracket roof is 6 mm thick. |
| J039 | Right front bracket / axle | support | PASS | The 8 mm thick inboard arm descends past the 36 mm wheel axis. A solid central journal reaches the inner hub. |
| J040 | Right front axle / hub | join | PASS | The approximately 16.6 mm journal is continuous with the stepped hub. No unsupported disk. |
| J041 | Right front hub / tire | seat | PASS | The hub is concentric with the 72 mm outside diameter wheel, with a recessed outer seat. |
| J042 | Right front tire / bracket | clearance | PASS | Tire crown at 72 mm clears the roof underside at 75 mm. The inboard sidewall clears the arm outside the axle. |
| J043 | Right front tread / floor | support | PASS | Both ends of the tread contact edge reach zero at a fore or aft offset of 264 mm. |
| J044 | Right back base / mounting stem | seat | PASS | A round flange meets the underside at height 86 mm and narrows to a short mounting boss. |
| J045 | Right back stem / bracket | support | PASS | The boss joins the bracket top at height 81 mm. The bracket roof is 6 mm thick. |
| J046 | Right back bracket / axle | support | PASS | The 8 mm thick inboard arm descends past the 36 mm wheel axis. A solid central journal reaches the inner hub. |
| J047 | Right back axle / hub | join | PASS | The approximately 16.6 mm journal is continuous with the stepped hub. No unsupported disk. |
| J048 | Right back hub / tire | seat | PASS | The hub is concentric with the 72 mm outside diameter wheel, with a recessed outer seat. |
| J049 | Right back tire / bracket | clearance | PASS | Tire crown at 72 mm clears the roof underside at 75 mm. The inboard sidewall clears the arm outside the axle. |
| J050 | Right back tread / floor | support | PASS | Both ends of the tread contact edge reach zero at a fore or aft offset of 264 mm. |
| J051 | Collision pieces / assembly | approximate envelope | PASS | Twelve closed convex boxes with 144 triangles cover the panel, tray, two pivots, two posts, two feet and four wheel units. They keep the center below the panel open. The overall bounds match. Wheel boxes extend 33 mm fore and aft around each contact line, giving 88.0 percent ground-hull overlap. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
