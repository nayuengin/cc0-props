# Independent Adversarial 3D Review — `hiiragi-iwashi`

- **Final Verdict**: **PASS** (Round 4)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T07:17:26.075261+00:00`
- **Severity**: `S0=0`, `S1=1`, `S2=0`, `S3=0`
- **Blind Identification**: A Japanese Setsubun holly and sardine-head charm. A fish head with open jaws tops a tied bundle of twigs with six serrated green leaves.
- **Summary**: The fish, open jaw and three tied branches read clearly. Two isolated brown patches on the upper leaf backs are the exposed ends of twigs. The same cap treatment crosses the other four blades. The 2000-triangle FBX and GLB and the 1656-triangle LOD1 have 23 closed shells each. Both UV channels are free of collapsed or overlapping triangles, normals face out and the reload and six maps agree.

### Structural Review

- **fastening**: The skewer is embedded to Z 175 mm and the jaw root is solidly buried. A loop and projecting knot surround the three stalks. The six twig ends pass through thin blades and leave exposed caps, most clearly on the rear of the upper pair.
- **load_path**: The fish and four upper leaves bear on the center stalk. The bottom two sprigs transfer through the wrap to the center. The bundle needs support at the stems or binding.
- **stability**: Only the center cut end meets Z 0. Its 70.71 square mm face shares 69.46 square mm with the 234 square mm proxy footprint. The side stems stop 2.64 mm above it. Projected volume centers fall 7.92 and 7.71 mm forward of the seat at the two resolutions. This narrow sprig cannot stand by itself.
- **material_grain_direction**: The yellow ribs track the blades, bark follows each twig and the directional straw follows the loop and knot. The painted eye, gill stripe and mottled fish material persist on reload. Brown marks on the leaf backs come from geometry.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Fish head and gill line | PASS |
| P002 | Open projecting jaw | PASS |
| P003 | Center skewer | PASS |
| P004 | Binding loop | PASS |
| P005 | Front knot | PASS |
| P006 | Stalk proxy | PASS |
| P007 | Head proxy | PASS |
| P008 | Lower left holly blade | PASS |
| P009 | Lower left twig tip | FAIL |
| P010 | Lower left blade proxy | PASS |
| P011 | Lower right holly blade | PASS |
| P012 | Lower right twig tip | FAIL |
| P013 | Lower right blade proxy | PASS |
| P014 | Middle left holly blade | PASS |
| P015 | Middle left twig tip | FAIL |
| P016 | Middle left blade proxy | PASS |
| P017 | Middle right holly blade | PASS |
| P018 | Middle right twig tip | FAIL |
| P019 | Middle right blade proxy | PASS |
| P020 | Upper left holly blade | PASS |
| P021 | Upper left twig tip | FAIL |
| P022 | Upper left blade proxy | PASS |
| P023 | Upper right holly blade | PASS |
| P024 | Upper right twig tip | FAIL |
| P025 | Upper right blade proxy | PASS |
| P026 | Left straw end 1 | PASS |
| P027 | Left straw end 2 | PASS |
| P028 | Left straw end 3 | PASS |
| P029 | Right straw end 1 | PASS |
| P030 | Right straw end 2 | PASS |
| P031 | Right straw end 3 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Skewer / fish | Anchor the fish above the fork | PASS | At Z 165 mm the full 40.33 square mm stalk section lies inside the head. The buried end at Z 175 mm does not exit it. |
| J002 | Jaw / head | Form an open mouth | PASS | At Z 211 mm the shared section is 48.72 and 44.08 square mm. The upper prong stays apart from the face. |
| J003 | Skewer / floor | Establish the placement height | PASS | The flat center end bears at Z 0 and the two shorter branches are held up by the tie. |
| J004 | Skewer / wrap | Bind center stalk | PASS | The wrap engages 1.97 and 2.16 square mm of the stalk at Z 46.8 mm. |
| J005 | Skewer / knot | Press the knot onto the bundle | PASS | The rear of the knot meets the center stalk within the wrap. The stalk does not break out through the front. |
| J006 | Knot / wrap | Secure loop at front | PASS | The knot spans the front seam and is embedded between Z 41.64 and 52.36 mm on the full mesh. Both meshes retain the joint. |
| J007 | Left bottom twig / skewer | Bring the stems together | PASS | Local contact near Z 49 mm lies inside the tie. Free ends separate below the tie. |
| J008 | Left bottom twig / wrap | Hold the side stem | PASS | The Z 46.8 mm wrap overlap is 7.46 and 4.79 square mm. |
| J009 | Left middle twig / skewer | Carry the middle leaf | PASS | Branch root enters the shaft near Z 91 to 101 mm and remains connected in the reduced mesh. |
| J010 | Left upper twig / skewer | Carry the top leaf | PASS | Embedded fork near Z 121 to 129 mm without an exposed end at the trunk. |
| J011 | Left upper leaf / fish | Avoid crossing the cheek | PASS | The upper blades clear the fish by over 4.6 mm on both meshes. |
| J012 | Left straw 1 / knot | Anchor the splayed end | PASS | The inner end enters the front knot in both exports and the reduction. |
| J013 | Left straw 1 / wrap | Capture the end | PASS | Root overlaps the wrapped volume. The free length projects away from the branch. |
| J014 | Left straw 2 / knot | Anchor the splayed end | PASS | The inner end enters the front knot in both exports and the reduction. |
| J015 | Left straw 2 / wrap | Capture the end | PASS | Root overlaps the wrapped volume. The free length projects away from the branch. |
| J016 | Left straw 3 / knot | Anchor the splayed end | PASS | The inner end enters the front knot in both exports and the reduction. |
| J017 | Left straw 3 / wrap | Capture the end | PASS | Root overlaps the wrapped volume. The free length projects away from the branch. |
| J018 | Left straw 1 / straw 2 | Group the straw near the knot | PASS | Shared root area tapers into distinct exposed tips. No loose fragment. |
| J019 | Left straw 1 / straw 3 | Group the straw near the knot | PASS | Shared root area tapers into distinct exposed tips. No loose fragment. |
| J020 | Left straw 2 / low twig | Tuck the inner strand under the loop | PASS | Contact is confined to the bound region and does not pierce the visible branch below the wrap. |
| J021 | Right bottom twig / skewer | Bring the stems together | PASS | Local contact near Z 49 mm lies inside the tie. Free ends separate below the tie. |
| J022 | Right bottom twig / wrap | Hold the side stem | PASS | The Z 46.8 mm wrap overlap is 7.46 and 4.79 square mm. |
| J023 | Right middle twig / skewer | Carry the middle leaf | PASS | Branch root enters the shaft near Z 91 to 101 mm and remains connected in the reduced mesh. |
| J024 | Right upper twig / skewer | Carry the top leaf | PASS | Embedded fork near Z 121 to 129 mm without an exposed end at the trunk. |
| J025 | Right upper leaf / fish | Avoid crossing the cheek | PASS | The upper blades clear the fish by over 4.6 mm on both meshes. |
| J026 | Right straw 1 / knot | Anchor the splayed end | PASS | The inner end enters the front knot in both exports and the reduction. |
| J027 | Right straw 1 / wrap | Capture the end | PASS | Root overlaps the wrapped volume. The free length projects away from the branch. |
| J028 | Right straw 2 / knot | Anchor the splayed end | PASS | The inner end enters the front knot in both exports and the reduction. |
| J029 | Right straw 2 / wrap | Capture the end | PASS | Root overlaps the wrapped volume. The free length projects away from the branch. |
| J030 | Right straw 3 / knot | Anchor the splayed end | PASS | The inner end enters the front knot in both exports and the reduction. |
| J031 | Right straw 3 / wrap | Capture the end | PASS | Root overlaps the wrapped volume. The free length projects away from the branch. |
| J032 | Right straw 1 / straw 2 | Group the straw near the knot | PASS | Shared root area tapers into distinct exposed tips. No loose fragment. |
| J033 | Right straw 1 / straw 3 | Group the straw near the knot | PASS | Shared root area tapers into distinct exposed tips. No loose fragment. |
| J034 | Right straw 2 / low twig | Tuck the inner strand under the loop | PASS | Contact is confined to the bound region and does not pierce the visible branch below the wrap. |
| J035 | Lower left twig / blade | Blend the stalk into the midrib | FAIL | Rear cap vertices extend 1.167 mm and 1.479 mm beyond the blade at full and reduced detail. See S1-01. |
| J036 | Lower left blade / convex proxy | Approximate the blade volume | PASS | Front projection covers at least 95.2 percent of the blade in both meshes. Fine teeth and twig necks are simplified. |
| J037 | Lower right twig / blade | Blend the stalk into the midrib | FAIL | Rear cap vertices extend 1.234 mm and 1.417 mm beyond the blade at full and reduced detail. See S1-01. |
| J038 | Lower right blade / convex proxy | Approximate the blade volume | PASS | Front projection covers at least 95.5 percent of the blade in both meshes. Fine teeth and twig necks are simplified. |
| J039 | Middle left twig / blade | Blend the stalk into the midrib | FAIL | Rear cap vertices extend 0.506 mm and 0.748 mm beyond the blade at full and reduced detail. See S1-01. |
| J040 | Middle left blade / convex proxy | Approximate the blade volume | PASS | Front projection covers at least 95.6 percent of the blade in both meshes. Fine teeth and twig necks are simplified. |
| J041 | Middle right twig / blade | Blend the stalk into the midrib | FAIL | Rear cap vertices extend 0.528 mm and 0.684 mm beyond the blade at full and reduced detail. See S1-01. |
| J042 | Middle right blade / convex proxy | Approximate the blade volume | PASS | Front projection covers at least 95.5 percent of the blade in both meshes. Fine teeth and twig necks are simplified. |
| J043 | Upper left twig / blade | Blend the stalk into the midrib | FAIL | Rear cap vertices extend 0.231 mm and 0.571 mm beyond the blade at full and reduced detail. See S1-01. |
| J044 | Upper left blade / convex proxy | Approximate the blade volume | PASS | Front projection covers at least 95.5 percent of the blade in both meshes. Fine teeth and twig necks are simplified. |
| J045 | Upper right twig / blade | Blend the stalk into the midrib | FAIL | Rear cap vertices extend 0.251 mm and 0.595 mm beyond the blade at full and reduced detail. See S1-01. |
| J046 | Upper right blade / convex proxy | Approximate the blade volume | PASS | Front projection covers at least 95.3 percent of the blade in both meshes. Fine teeth and twig necks are simplified. |
| J047 | Stalk proxy / ground | Match cut end elevation | PASS | The convex base reaches the same Z 0 and overlaps 69.46 square mm of the cut end. |
| J048 | Fish proxy / stalk proxy | Cover the central support | PASS | The two convex proxies meet through the head base between about Z 160 and 171 mm. The thin mouth is simplified. |

### Findings

- **S1-01 [S1]** — `Six leaf bases, especially the rear upper pair below the fish in 04_closeup_joints.png, Macro 4`
  - *Observed*: The upper twigs disappear into the green blades and break out again as isolated brown polygons over the yellow ribs. At X -16.223 and Z 145.575 mm, the rear leaf surface is at Y 27.626 mm and the twig reaches Y 27.857 mm. On the opposite blade the protrusion reaches 0.251 mm. The two LOD1 tips protrude by 0.571 and 0.595 mm. The remaining four bases also expose blunt ends on both faces.
  - *Impact*: The exposed upper caps read as holes or splinters. They change from broad spots to pointed slivers on the reduced mesh. The bases do not form continuous tapered petioles.
  - *Fix*: Taper the end rings into the center of each 1.25 mm blade or merge them into a raised rib. Keep positive attachment depth while enclosing every cap. Recheck the front and back of all six roots, especially the upper pair, at both resolutions and refresh the closeups.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T07:30:42.999965+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A tied bundle of spiny holly branches topped with an open-mouthed sardine head. It reads as a Setsubun hiiragi iwashi charm.
- **Summary**: The fish head, projecting lower jaw, six spiny leaves and straw binding read clearly at every scale. All six tapered branch ends finish inside the blades. Additional views from both sides of every insertion show continuous stems at the leaf edges without isolated brown points. FBX and GLB contain 2000 triangles and LOD1 has 1656. All keep 23 closed solids, the same 37 contacts, outward winding and a 237.33 x 68.30 x 246 mm envelope. Both UV sets are free of collapsed triangles and area overlaps. Reimport, the six maps and the six previews agree with the delivered geometry.

### Structural Review

- **fastening**: Three cut stems are bound by a continuous band and a central knot with six splayed ends. The middle and upper shoots enter the main stem. The lower pair rely on the wrap. The head receives the central stem underneath and holds a separate lower jaw.
- **load_path**: The jaw bears on the head and the head bears on the central stem. Each leaf transfers to its own tapered shoot. The lower pair connect through the wrap, with the other four in the main stem. The projecting ends of straw are decorative.
- **stability**: The central cut meets Z=0 over 70.71 square mm. Its proxy shares 69.46 square mm of that surface. The uniform-density mass projection falls about 8 mm forward of the footprint. The upright pose requires support. The eight convex proxies approximate the bundle, head and blades. The middle and high leaf proxies leave gaps up to 8.54 mm at the small shoots.
- **material_grain_direction**: Pale veins fan from a longitudinal midrib toward the spines on both faces. Fibres turn around the binding and follow the loose ends. The mottled head carries aligned eyes and curved gill markings. The maps retain the distinction between dry straw, bark, skin and smoother leaves with coherent tangent shading.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Lower left leaf | PASS |
| P002 | Lower right leaf | PASS |
| P003 | Middle left leaf | PASS |
| P004 | Middle right leaf | PASS |
| P005 | Upper left leaf | PASS |
| P006 | Upper right leaf | PASS |
| P007 | Sardine head | PASS |
| P008 | Lower jaw | PASS |
| P009 | Central stem | PASS |
| P010 | Lower left stem | PASS |
| P011 | Middle left shoot | PASS |
| P012 | Upper left shoot | PASS |
| P013 | Left straight straw | PASS |
| P014 | Left low straw | PASS |
| P015 | Left intermediate straw | PASS |
| P016 | Lower right stem | PASS |
| P017 | Middle right shoot | PASS |
| P018 | Upper right shoot | PASS |
| P019 | Right straight straw | PASS |
| P020 | Right high straw | PASS |
| P021 | Right intermediate straw | PASS |
| P022 | Straw band | PASS |
| P023 | Straw knot | PASS |
| P024 | Bundle convex proxy | PASS |
| P025 | Head convex proxy | PASS |
| P026 | Lower left leaf convex proxy | PASS |
| P027 | Lower right leaf convex proxy | PASS |
| P028 | Middle left leaf convex proxy | PASS |
| P029 | Middle right leaf convex proxy | PASS |
| P030 | Upper left leaf convex proxy | PASS |
| P031 | Upper right leaf convex proxy | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Lower left leaf / Lower left stem | Taper into a 1.25 mm thick blade | PASS | Minimum sampled front and back cover over the tip is 0.264 and 0.306 mm on the full model, 0.251 and 0.259 mm on LOD1. Both sides are free of detached protrusions. |
| J002 | Lower right leaf / Lower right stem | Taper into a 1.25 mm thick blade | PASS | Minimum sampled front and back cover over the tip is 0.246 and 0.307 mm on the full model, 0.245 and 0.265 mm on LOD1. Both sides are free of detached protrusions. |
| J003 | Middle left leaf / Middle left shoot | Taper into a 1.25 mm thick blade | PASS | Minimum sampled front and back cover over the tip is 0.257 and 0.305 mm on the full model, 0.252 and 0.258 mm on LOD1. Both sides are free of detached protrusions. |
| J004 | Middle right leaf / Middle right shoot | Taper into a 1.25 mm thick blade | PASS | Minimum sampled front and back cover over the tip is 0.252 and 0.307 mm on the full model, 0.247 and 0.263 mm on LOD1. Both sides are free of detached protrusions. |
| J005 | Upper left leaf / Upper left shoot | Taper into a 1.25 mm thick blade | PASS | Minimum sampled front and back cover over the tip is 0.258 and 0.305 mm on the full model, 0.253 and 0.257 mm on LOD1. Both sides are free of detached protrusions. |
| J006 | Upper right leaf / Upper right shoot | Taper into a 1.25 mm thick blade | PASS | Minimum sampled front and back cover over the tip is 0.254 and 0.306 mm on the full model, 0.249 and 0.261 mm on LOD1. Both sides are free of detached protrusions. |
| J007 | Sardine head / Lower jaw | Seat the jaw while keeping the mouth open | PASS | The joint spans about 22.6 mm across at the roots. Its upper edges diverge from the snout on both models. |
| J008 | Sardine head / Central stem | Impale the head through the underside | PASS | The entry spans Z159.6 to 163.1 mm and the stem ends inside at Z175 mm without surfacing through a cheek. |
| J009 | Central stem / Lower left stem | Meet inside the binding | PASS | The full model meets at Z48.36 to 50.30 mm. LOD1 preserves the contact. The band carries this slender junction. |
| J010 | Central stem / Middle left shoot | Root a lateral shoot | PASS | The full model meets at Z91.29 to 101.17 mm. LOD1 preserves the contact. No open split at the fork. |
| J011 | Central stem / Upper left shoot | Root a lateral shoot | PASS | The full model meets at Z121.12 to 128.68 mm. LOD1 preserves the contact. No open split at the fork. |
| J012 | Central stem / Lower right stem | Meet inside the binding | PASS | The full model meets at Z47.96 to 50.61 mm. LOD1 preserves the contact. The band carries this slender junction. |
| J013 | Central stem / Middle right shoot | Root a lateral shoot | PASS | The full model meets at Z91.38 to 102.74 mm. LOD1 preserves the contact. No open split at the fork. |
| J014 | Central stem / Upper right shoot | Root a lateral shoot | PASS | The full model meets at Z121.00 to 129.03 mm. LOD1 preserves the contact. No open split at the fork. |
| J015 | Central stem / Straw band | Tighten the back of the wrap | PASS | The rear inner wall seats against the central stem across Z41 to 53 mm. |
| J016 | Central stem / Straw knot | Set the knot in front | PASS | The central knot touches the wood at Y13.3 to 14.8 mm inside the binding. |
| J017 | Lower left stem / Left low straw | Tuck a loose end against the side stem | PASS | The end remains supported at the front of the band at both resolutions. |
| J018 | Lower left stem / Straw band | Capture the outer stem | PASS | The band seats across 12.4 mm of height. A horizontal slice through the crossing shares about 6.85 and 4.32 square mm at the two levels. |
| J019 | Left straight straw / Left low straw | Fan the outer straw at the knot | PASS | The overlap extends about 9.8 mm along X before the fibres separate. |
| J020 | Left straight straw / Left intermediate straw | Fan the intermediate straw | PASS | There is about 13.6 mm of shared X range at the crossing with separate outer tips. |
| J021 | Left straight straw / Straw band | Catch the loose end against the band | PASS | A horizontal slice at the crossing gives 11.60 and 10.79 square mm of common section at the two levels. |
| J022 | Left straight straw / Straw knot | Secure the straw in the knot | PASS | The root is embedded at the front of the knot and has a continuous exit through the side on both models. |
| J023 | Left low straw / Straw band | Catch the loose end against the band | PASS | A horizontal slice at the crossing gives 15.99 and 15.81 square mm of common section at the two levels. |
| J024 | Left low straw / Straw knot | Secure the straw in the knot | PASS | The root is embedded at the front of the knot and has a continuous exit through the side on both models. |
| J025 | Left intermediate straw / Straw band | Catch the loose end against the band | PASS | A horizontal slice at the crossing gives 2.24 and 1.74 square mm of common section at the two levels. |
| J026 | Left intermediate straw / Straw knot | Secure the straw in the knot | PASS | The root is embedded at the front of the knot and has a continuous exit through the side on both models. |
| J027 | Lower right stem / Right high straw | Tuck a loose end against the side stem | PASS | The end remains supported at the front of the band at both resolutions. |
| J028 | Lower right stem / Straw band | Capture the outer stem | PASS | The band seats across 12.4 mm of height. A horizontal slice through the crossing shares about 6.81 and 4.55 square mm at the two levels. |
| J029 | Right straight straw / Right high straw | Fan the outer straw at the knot | PASS | The overlap extends about 9.8 mm along X before the fibres separate. |
| J030 | Right straight straw / Right intermediate straw | Fan the intermediate straw | PASS | There is about 13.6 mm of shared X range at the crossing with separate outer tips. |
| J031 | Right straight straw / Straw band | Catch the loose end against the band | PASS | A horizontal slice at the crossing gives 11.60 and 10.79 square mm of common section at the two levels. |
| J032 | Right straight straw / Straw knot | Secure the straw in the knot | PASS | The root is embedded at the front of the knot and has a continuous exit through the side on both models. |
| J033 | Right high straw / Straw band | Catch the loose end against the band | PASS | A horizontal slice at the crossing gives 15.99 and 15.81 square mm of common section at the two levels. |
| J034 | Right high straw / Straw knot | Secure the straw in the knot | PASS | The root is embedded at the front of the knot and has a continuous exit through the side on both models. |
| J035 | Right intermediate straw / Straw band | Catch the loose end against the band | PASS | A horizontal slice at the crossing gives 2.24 and 1.74 square mm of common section at the two levels. |
| J036 | Right intermediate straw / Straw knot | Secure the straw in the knot | PASS | The root is embedded at the front of the knot and has a continuous exit through the side on both models. |
| J037 | Straw band / Straw knot | Close the wrap | PASS | The knot keys into the band over about 10.7 mm of height and stays clear of the rear surface. |
| J038 | Central stem / lower plane | Provide a cut end | PASS | The octagonal base is flush at Z0. Both tied outer ends finish about 2.64 mm higher. |
| J039 | Bundle proxy / lower plane | Register the lowest point | PASS | The 234 square mm base meets Z0 and overlaps the visible cut by 69.46 square mm. |
| J040 | Central stem / corresponding convex proxy | Align the broad collision surface | PASS | The proxy intersects the visible volume and covers 98.06% of its front projection. Fine detail remains simplified. |
| J041 | Head / corresponding convex proxy | Align the broad collision surface | PASS | The proxy intersects the visible volume and covers 89.67% of its front projection. Fine detail remains simplified. |
| J042 | Lower left leaf / corresponding convex proxy | Align the broad collision surface | PASS | The proxy intersects the visible volume and covers 95.55% of its front projection. Fine detail remains simplified. |
| J043 | Lower right leaf / corresponding convex proxy | Align the broad collision surface | PASS | The proxy intersects the visible volume and covers 95.92% of its front projection. Fine detail remains simplified. |
| J044 | Middle left leaf / corresponding convex proxy | Align the broad collision surface | PASS | The proxy intersects the visible volume and covers 95.93% of its front projection. Fine detail remains simplified. |
| J045 | Middle right leaf / corresponding convex proxy | Align the broad collision surface | PASS | The proxy intersects the visible volume and covers 95.88% of its front projection. Fine detail remains simplified. |
| J046 | Upper left leaf / corresponding convex proxy | Align the broad collision surface | PASS | The proxy intersects the visible volume and covers 95.87% of its front projection. Fine detail remains simplified. |
| J047 | Upper right leaf / corresponding convex proxy | Align the broad collision surface | PASS | The proxy intersects the visible volume and covers 95.58% of its front projection. Fine detail remains simplified. |
| J048 | Bundle proxy / head and leaf proxies | Maintain a simple collision envelope | PASS | The head and both low blades overlap the central hull. The middle pair stop 1.23 and 1.09 mm short of it. Gaps for the high pair are 8.30 and 8.54 mm. Each separately follows its blade. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Round 3 — REJECT

- **Reviewed At**: `2026-12-26T16:47:17+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=0`
- **Blind Identification**: A Setsubun holly-and-sardine charm. A speckled fish head with an open jaw is mounted on a twig above six saw-toothed leaves. A straw binding gathers the cut stems below.
- **Summary**: The six leaf blades, tied stems and skewered fish make a legible charm. Two finish problems survive rotation and LOD changes. A single eye sits on the throat directly under the mouth, and the two lip tips end in conspicuous pale discs.

### Structural Review

- **fastening**: The central stick enters the slanted neck cut. Its eight end vertices at Z175 are inside the head by ray parity at both levels. The lower jaw engages the head over a broad hinge. All six petioles taper into folded blades. An oval wrap, front hitch and six splayed straw ends bind the three low stems.
- **load_path**: Head and jaw feed into stem 8. The four upper sprigs join that shaft directly. The lower pair run through the wrap beside the shaft, with their own cut ends above its foot. All 23 pieces participate in the same contact graph.
- **stability**: Treated as a charm to be fixed by the stalk. The octagonal end of stem 8 lies at Z0 over 70.71 square mm. Ends 9 and 15 start at Z2.641. A uniform signed-volume estimate puts the centre near (0.89,4.87,167.7), or (0.88,5.09,167.9) at LOD1. It projects forward of the foot, so this is not a freestanding stand. The stem proxy also begins at Z0.
- **material_grain_direction**: All leaf midribs lead from the six roots to their tips. The two faces have distinct sheen. Bark follows the stalks. Fibres run around the wrap, across the knot and out along the tails. The brown mottling follows the fish skin. Eye placement and the abrupt pale faces interrupt the head pattern.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0 | Lower left blade | PASS |
| 1 | Lower right blade | PASS |
| 2 | Middle left blade | PASS |
| 3 | Middle right blade | PASS |
| 4 | Upper left blade | PASS |
| 5 | Upper right blade | PASS |
| 6 | Head, eye, gill line, neck cut and upper lip | FAIL F01 F02 |
| 7 | Lower jaw and lip | FAIL F02 |
| 8 | Central shaft and foot | PASS |
| 9 | Left lower stalk | PASS |
| 10 | Left middle sprig | PASS |
| 11 | Left upper sprig | PASS |
| 12 | Left straight straw | PASS |
| 13 | Left outer inclined straw | PASS |
| 14 | Left narrow straw | PASS |
| 15 | Right lower stalk | PASS |
| 16 | Right middle sprig | PASS |
| 17 | Right upper sprig | PASS |
| 18 | Right straight straw | PASS |
| 19 | Right outer inclined straw | PASS |
| 20 | Right narrow straw | PASS |
| 21 | Oval binding | PASS |
| 22 | Front knot | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0 to 9 | Petiole to folded blade | PASS | Root crosses near Z64.26 to 66.70. All six full and four reduced terminal vertices are inside the blade. No tip breaking through the back. |
| J02 | 1 to 15 | Petiole to folded blade | PASS | Root crosses near Z64.29 to 66.79. All six full and four reduced terminal vertices are inside the blade. No tip breaking through the back. |
| J03 | 2 to 10 | Petiole to folded blade | PASS | Root crosses near Z104.05 to 106.14. All six full and four reduced terminal vertices are inside the blade. No tip breaking through the back. |
| J04 | 3 to 16 | Petiole to folded blade | PASS | Root crosses near Z104.16 to 106.32. All six full and four reduced terminal vertices are inside the blade. No tip breaking through the back. |
| J05 | 4 to 11 | Petiole to folded blade | PASS | Root crosses near Z140.93 to 143.06. All six full and four reduced terminal vertices are inside the blade. No tip breaking through the back. |
| J06 | 5 to 17 | Petiole to folded blade | PASS | Root crosses near Z140.99 to 143.23. All six full and four reduced terminal vertices are inside the blade. No tip breaking through the back. |
| J07 | 6 to 7 | Jaw hinge | PASS | The overlap spans about X -10.62 to 12.03 and Z205.9 to 215.48. The free jaw opens toward negative Y with an air gap beyond the hinge. The root shadow stays local. |
| J08 | 6 to 8 | Fish on skewer | PASS | Entry at the neck around Z159.85 to 162.95. No exposed stick through the upper skin. |
| J09 | 8 to 9 | Bundled stalk contact | PASS | Solid contact around Z48.36 to 50.30. The bark meets at an angle with no gap or opposing stub. |
| J10 | 8 to 15 | Bundled stalk contact | PASS | Solid contact around Z47.96 to 50.61. The bark meets at an angle with no gap or opposing stub. |
| J11 | 8 to 10 | Fork to main stem | PASS | Solid contact around Z91.29 to 101.17. The bark meets at an angle with no gap or opposing stub. |
| J12 | 8 to 16 | Fork to main stem | PASS | Solid contact around Z91.38 to 102.74. The bark meets at an angle with no gap or opposing stub. |
| J13 | 8 to 11 | Fork to main stem | PASS | Solid contact around Z121.12 to 128.68. The bark meets at an angle with no gap or opposing stub. |
| J14 | 8 to 17 | Fork to main stem | PASS | Solid contact around Z121.00 to 129.03. The bark meets at an angle with no gap or opposing stub. |
| J15 | 8 to 21 | Central stem in wrap | PASS | Inner rear wrap engages the shaft around Y21.24 to 22.39. |
| J16 | 8 to 22 | Knot against shaft | PASS | Knot back enters the bundle around Y13.29 to 14.78, hidden behind the hitch. |
| J17 | 9 to 21 | Lower stalk captured by band | PASS | The side wall retains this stalk between Z40.8 and 53.2. Its end emerges below. |
| J18 | 9 to 13 | Straw end tucked into bundle | PASS | Local insertion at Z43.73 to 46.20 stays in the binding zone. |
| J19 | 15 to 21 | Lower stalk captured by band | PASS | The side wall retains this stalk between Z40.8 and 53.2. Its end emerges below. |
| J20 | 15 to 19 | Straw end tucked into bundle | PASS | Local insertion at Z47.77 to 50.09 stays in the binding zone. |
| J21 | 12 to 21 | Tail crossing band | PASS | Root seats in the front band. No cut tip emerges through the rear wall. |
| J22 | 12 to 22 | Tail in knot | PASS | The inner tip enters the knot. The free length fans away from it. |
| J23 | 13 to 21 | Tail crossing band | PASS | Root seats in the front band. No cut tip emerges through the rear wall. |
| J24 | 13 to 22 | Tail in knot | PASS | The inner tip enters the knot. The free length fans away from it. |
| J25 | 14 to 21 | Tail crossing band | PASS | Root seats in the front band. No cut tip emerges through the rear wall. |
| J26 | 14 to 22 | Tail in knot | PASS | The inner tip enters the knot. The free length fans away from it. |
| J27 | 12 to 13 | Overlapping straws | PASS | Splayed fibres cross near the hitch then separate into distinct free tips. No coplanar flicker surface. |
| J28 | 12 to 14 | Overlapping straws | PASS | Splayed fibres cross near the hitch then separate into distinct free tips. No coplanar flicker surface. |
| J29 | 18 to 21 | Tail crossing band | PASS | Root seats in the front band. No cut tip emerges through the rear wall. |
| J30 | 18 to 22 | Tail in knot | PASS | The inner tip enters the knot. The free length fans away from it. |
| J31 | 19 to 21 | Tail crossing band | PASS | Root seats in the front band. No cut tip emerges through the rear wall. |
| J32 | 19 to 22 | Tail in knot | PASS | The inner tip enters the knot. The free length fans away from it. |
| J33 | 20 to 21 | Tail crossing band | PASS | Root seats in the front band. No cut tip emerges through the rear wall. |
| J34 | 20 to 22 | Tail in knot | PASS | The inner tip enters the knot. The free length fans away from it. |
| J35 | 18 to 19 | Overlapping straws | PASS | Splayed fibres cross near the hitch then separate into distinct free tips. No coplanar flicker surface. |
| J36 | 18 to 20 | Overlapping straws | PASS | Splayed fibres cross near the hitch then separate into distinct free tips. No coplanar flicker surface. |
| J37 | 21 to 22 | Knot locks the wrap | PASS | Front contact around Y10.22 to 13.58 and Z41.64 to 52.36. The oval band remains continuous around the back. |

### Findings

- **F01 [S2]** — `Component 6, eye and gill layout below hinge 7, front and both side rotations in both LODs`
  - *Observed*: The jaw root is centred across X1.046 with its opening toward negative Y. The only iris lies below that opening on the same face. Dense roughness samples below 70 on the full head lie entirely inside X -0.38 to 11.70, Y -22.04 to -19.64, Z185.73 to 198.63. At LOD1 the same patch remains on negative Y. At X5 Z193 the near and far surfaces have roughness 55 and about 110. The two lateral cheeks and reverse carry mottling and a sweeping gill line without a second eye.
  - *Impact*: The front reads as one eye under the open mouth. Rotating to either true side leaves a blank cheek or an iris seen almost edge-on. This conflict is visible even with the foliage hidden.
  - *Fix*: Place paired eyes on opposing lateral cheeks relative to the real jaw hinge and align the gill markings with those cheeks. Move albedo and roughness together. Check the head alone from both sides and through a turn at both levels.
- **F02 [S2]** — `Lip tips of 6 and 7, oblique top and mouth close-up, both LODs`
  - *Observed*: A flat pale oval 6.4 by 3.6 seals the upper tip directly across the dark inner mouth. Its face area is 17.63 square mm full and 17.28 reduced. A second 6.0 by 3.2 oval closes the projecting lower tip. At X0.311 Z244.47 a front ray samples RGB 225/195/159 on the full cap and 53/35/24 on the reduced mouth edge. Both levels show abrupt discs even without lighting.
  - *Impact*: The lips read as two rods cut flat. The upper disc interrupts the mouth boundary and its sharp contrast shifts as detail changes.
  - *Fix*: Round or taper the lip ends into continuous edges and finish the tip charts so the inner mouth and mottled exterior meet around the rim. Check the two oblique top views with lighting disabled and at the LOD transition.

## Round 4 — PASS

- **Reviewed At**: `2026-12-26T16:59:04+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A Setsubun decoration with a fish head on a holly sprig. Six toothed leaves surround the head, and straw holds three stems together near their cut ends.
- **Summary**: The sardine head, six spiny holly leaves and bound cut stems form a recognizable Setsubun ornament. Both levels of detail keep the twig ends inside the leaves, the eyes on opposite cheeks and the dark tips on the open jaws. The cut stems need a slot or other external support for upright display.

### Structural Review

- **fastening**: A central stick enters the underside of the fish. Four branches grow from this shaft. A closed straw wrap and a front knot hold the two lower sprigs against it. Each twig tapers into a thickened leaf base. The six loose straw ends start inside the knot and wrap.
- **load_path**: The fish bears on the central shaft. The four upper and middle branches transfer their loads directly to the shaft. The two lower sprigs bear against the shaft under the wrap. The cut bundle transfers the load to the host fixture.
- **stability**: The center stick has a 70.71 square mm octagonal footprint at Y = 0. The two flanking cuts clear that plane by 2.64 mm and remain bound to the shaft. An equal-density estimate from the closed parts, including small joint overlaps, places the projected center of mass about 7.97 mm beyond the footprint in the full FBX, 7.98 mm in the GLB and 7.75 mm in LOD1. Upright use requires insertion or fastening to a support. No freestanding base is present.
- **material_grain_direction**: The central ribs follow each pointed blade from its root to its tip, with finer lateral veins on both faces. Stem grain follows the cut sticks. Straw fibers follow the wrap and the individual ends. The fish has mottled skin, a darker back, pale cheeks and a darker mouth interior.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Lower left leaf | A closed serrated blade with a visible return edge. The twig ends 2.203 mm from the midpoint of the blade's basal edge. Both surfaces cover the twig end in all three exports. |
| P02 | Lower right leaf | A closed serrated blade with a visible return edge. The twig ends 2.203 mm from the midpoint of the blade's basal edge. Both surfaces cover the twig end in all three exports. |
| P03 | Middle left leaf | A closed serrated blade with a visible return edge. The twig ends 2.759 mm from the midpoint of the blade's basal edge. Both surfaces cover the twig end in all three exports. |
| P04 | Middle right leaf | A closed serrated blade with a visible return edge. The twig ends 2.759 mm from the midpoint of the blade's basal edge. Both surfaces cover the twig end in all three exports. |
| P05 | Upper left leaf | A closed serrated blade with a visible return edge. The twig ends 2.790 mm from the midpoint of the blade's basal edge. Both surfaces cover the twig end in all three exports. |
| P06 | Upper right leaf | A closed serrated blade with a visible return edge. The twig ends 2.790 mm from the midpoint of the blade's basal edge. Both surfaces cover the twig end in all three exports. |
| P07 | Sardine head and upper lip | The tapered head has one eye and one gill arc per side. The center of the upper lip ends at (1.046, 246.000, 20.237) mm. The final ring narrows to a rounded dark point. |
| P08 | Lower jaw | The open jaw extends forward from the head. Its tip reaches (0.006, 227.188, 33.258) mm in both levels of detail. The shallow offset follows the jaw along its length. |
| P09 | Central shaft | The octagonal cut bottom and the eight vertices at the upper end remain intact. The tip reaches Y = 175 mm inside the fish. |
| P10 | Lower left sprig | The left bound stem tapers toward the leaf at Y = 67.15 mm. Its end has six vertices at full detail and four in LOD1. |
| P11 | Lower right sprig | The right bound stem tapers toward the leaf at Y = 67.24 mm. Its end has six vertices at full detail and four in LOD1. |
| P12 | Middle left sprig | The left branch at 92 mm tapers toward the leaf at Y = 106.38 mm. Its end has six vertices at full detail and four in LOD1. |
| P13 | Middle right sprig | The right branch at 92 mm tapers toward the leaf at Y = 106.50 mm. Its end has six vertices at full detail and four in LOD1. |
| P14 | Upper left sprig | The left branch at 122 mm tapers toward the leaf at Y = 143.44 mm. Its end has six vertices at full detail and four in LOD1. |
| P15 | Upper right sprig | The right branch at 122 mm tapers toward the leaf at Y = 143.50 mm. Its end has six vertices at full detail and four in LOD1. |
| P16 | Long left straw end | A closed strand runs from the knot to a cut end centered at (-34.95, 44.00, -11.25) mm. Its free end stays distinct in both meshes. |
| P17 | Downward left straw end | A closed strand runs from the knot to a cut end centered at (-31.95, 35.00, -13.25) mm. Its free end stays distinct in both meshes. |
| P18 | Forward left straw end | A closed strand runs from the knot to a cut end centered at (-31.95, 39.20, -9.29) mm. Its free end stays distinct in both meshes. |
| P19 | Long right straw end | A closed strand runs from the knot to a cut end centered at (37.05, 50.00, -11.25) mm. Its free end stays distinct in both meshes. |
| P20 | Upward right straw end | A closed strand runs from the knot to a cut end centered at (34.05, 59.00, -13.25) mm. Its free end stays distinct in both meshes. |
| P21 | Forward right straw end | A closed strand runs from the knot to a cut end centered at (34.05, 54.80, -9.29) mm. Its free end stays distinct in both meshes. |
| P22 | Straw wrap | The continuous band surrounds the three stems from Y = 40.8 to 53.2 mm. It retains a central opening and a rounded edge at reduced detail. |
| P23 | Front knot | The knot covers the ends of the binding and anchors all six loose strands. Its face sits forward of the wrap. |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Lower left sprig to lower left leaf | Carry the midrib into the leaf base. | Continuous | The center of the final ring lies 2.203 mm from the midpoint of the basal edge, inside a 1.25 mm section. Sampled minimum front / back cover in mm is 0.264 / 0.306 in the full FBX and GLB and 0.252 / 0.259 in LOD1. The tip remains concealed on both sides. |
| J02 | Lower right sprig to lower right leaf | Carry the midrib into the leaf base. | Continuous | The center of the final ring lies 2.203 mm from the midpoint of the basal edge, inside a 1.25 mm section. Sampled minimum front / back cover in mm is 0.245 / 0.306 in the full FBX and GLB and 0.246 / 0.264 in LOD1. The tip remains concealed on both sides. |
| J03 | Middle left sprig to middle left leaf | Carry the midrib into the leaf base. | Continuous | The center of the final ring lies 2.759 mm from the midpoint of the basal edge, inside a 1.25 mm section. Sampled minimum front / back cover in mm is 0.257 / 0.305 in the full FBX and GLB and 0.252 / 0.258 in LOD1. The tip remains concealed on both sides. |
| J04 | Middle right sprig to middle right leaf | Carry the midrib into the leaf base. | Continuous | The center of the final ring lies 2.759 mm from the midpoint of the basal edge, inside a 1.25 mm section. Sampled minimum front / back cover in mm is 0.252 / 0.307 in the full FBX and GLB and 0.247 / 0.263 in LOD1. The tip remains concealed on both sides. |
| J05 | Upper left sprig to upper left leaf | Carry the midrib into the leaf base. | Continuous | The center of the final ring lies 2.790 mm from the midpoint of the basal edge, inside a 1.25 mm section. Sampled minimum front / back cover in mm is 0.258 / 0.305 in the full FBX and GLB and 0.253 / 0.257 in LOD1. The tip remains concealed on both sides. |
| J06 | Upper right sprig to upper right leaf | Carry the midrib into the leaf base. | Continuous | The center of the final ring lies 2.790 mm from the midpoint of the basal edge, inside a 1.25 mm section. Sampled minimum front / back cover in mm is 0.254 / 0.306 in the full FBX and GLB and 0.249 / 0.261 in LOD1. The tip remains concealed on both sides. |
| J07 | Head to lower jaw | Form an open mouth about a transverse root. | Continuous | The centers share X = 1.046 mm at the jaw root. The lower tip shifts 1.04 mm sideways and 14.32 mm forward from this root. Fifteen lower jaw vertices sit inside the head at full detail and seven in LOD1. The two outer folds of the reduced root extend 0.062 mm forward at the natural start of the jaw. The side and underside views show a continuous cheek with a short crease and no loose cut edge. |
| J08 | Shaft to sardine head | Support the head from the underside. | Continuous | The entire eight-point upper ring lies inside the head at Y = 175 mm in all three exports. The shaft terminates well below the eyes and clears the open mouth. |
| J09 | Lower left sprig to central shaft | Bind the lower sprig against the center stick. | Continuous | The inner side of the stem bears against the shaft inside the binding. One stem vertex lies within the shaft at both detail levels. |
| J10 | Lower right sprig to central shaft | Bind the lower sprig against the center stick. | Continuous | The inner side of the stem bears against the shaft inside the binding. One stem vertex lies within the shaft at both detail levels. |
| J11 | Middle left sprig to central shaft | Seat the branch root in the center stick. | Continuous | The branch root reaches the shaft around Y = 92 mm. The shaft contains 3 branch vertices at full detail and 3 in LOD1. |
| J12 | Middle right sprig to central shaft | Seat the branch root in the center stick. | Continuous | The branch root reaches the shaft around Y = 92 mm. The shaft contains 7 branch vertices at full detail and 5 in LOD1. |
| J13 | Upper left sprig to central shaft | Seat the branch root in the center stick. | Continuous | The branch root reaches the shaft around Y = 122 mm. The shaft contains 4 branch vertices at full detail and 3 in LOD1. |
| J14 | Upper right sprig to central shaft | Seat the branch root in the center stick. | Continuous | The branch root reaches the shaft around Y = 122 mm. The shaft contains 5 branch vertices at full detail and 3 in LOD1. |
| J15 | Wrap to central shaft | Hold the center of the bundle. | Continuous | The closed band surrounds the shaft. Two vertices of the band lie inside the shaft and one shaft vertex sits in the band in each export. |
| J16 | Knot to central shaft | Tighten the binding across the front. | Continuous | The knot seats against the central stick beneath the crossing strands. Two knot vertices lie inside the stick in each mesh. |
| J17 | Lower left sprig to wrap | Secure the short stem above its cut end. | Continuous | Three stem vertices enter the band volume in each mesh. Ten band vertices lie within the stem at full detail and six in LOD1. |
| J18 | Lower right sprig to wrap | Secure the short stem above its cut end. | Continuous | Three stem vertices enter the band volume in each mesh. Ten band vertices lie within the stem at full detail and six in LOD1. |
| J19 | Wrap to knot | Close the wrap around all three stems. | Continuous | Eight knot vertices sit within the band. Five wrap vertices enter the knot at full detail and three at reduced detail. The front and underside show continuous binding. |
| J20 | Long left straw end to knot | Anchor the free strand. | Continuous | 4 strand vertices lie within the knot in each export. The free length leaves the knot without an exposed root. |
| J21 | Long left straw end to wrap | Lead the strand through the binding. | Continuous | The band encloses 3 strand vertices at full detail and 3 in LOD1. The strand emerges from the outer surface of the binding. |
| J22 | Downward left straw end to knot | Anchor the free strand. | Continuous | 3 strand vertices lie within the knot in each export. The free length leaves the knot without an exposed root. |
| J23 | Downward left straw end to wrap | Lead the strand through the binding. | Continuous | The band encloses 2 strand vertices at full detail and 3 in LOD1. The strand emerges from the outer surface of the binding. |
| J24 | Forward left straw end to knot | Anchor the free strand. | Continuous | 4 strand vertices lie within the knot in each export. The free length leaves the knot without an exposed root. |
| J25 | Forward left straw end to wrap | Lead the strand through the binding. | Continuous | The band encloses 1 strand vertex at full detail and 1 in LOD1. The strand emerges from the outer surface of the binding. |
| J26 | Long right straw end to knot | Anchor the free strand. | Continuous | 4 strand vertices lie within the knot in each export. The free length leaves the knot without an exposed root. |
| J27 | Long right straw end to wrap | Lead the strand through the binding. | Continuous | The band encloses 3 strand vertices at full detail and 3 in LOD1. The strand emerges from the outer surface of the binding. |
| J28 | Upward right straw end to knot | Anchor the free strand. | Continuous | 2 strand vertices lie within the knot in each export. The free length leaves the knot without an exposed root. |
| J29 | Upward right straw end to wrap | Lead the strand through the binding. | Continuous | The band encloses 2 strand vertices at full detail and 3 in LOD1. The strand emerges from the outer surface of the binding. |
| J30 | Forward right straw end to knot | Anchor the free strand. | Continuous | 4 strand vertices lie within the knot in each export. The free length leaves the knot without an exposed root. |
| J31 | Forward right straw end to wrap | Lead the strand through the binding. | Continuous | The band encloses 1 strand vertex at full detail and 1 in LOD1. The strand emerges from the outer surface of the binding. |
| J32 | Long left straw end to downward left straw end | Gather the fibers at the knot. | Continuous | The two strands overlap where they leave the left side of the knot. Their cut ends separate at Y = 44 and 35 mm. |
| J33 | Long left straw end to forward left straw end | Gather the fibers at the knot. | Continuous | The two strands overlap where they leave the left side of the knot. Their cut ends separate at Y = 44 and 39.2 mm. |
| J34 | Long right straw end to upward right straw end | Gather the fibers at the knot. | Continuous | The two strands overlap where they leave the right side of the knot. Their cut ends separate at Y = 50 and 59 mm. |
| J35 | Long right straw end to forward right straw end | Gather the fibers at the knot. | Continuous | The two strands overlap where they leave the right side of the knot. Their cut ends separate at Y = 50 and 54.8 mm. |
| J36 | Lower left sprig to downward left straw end | Route the strand across the bound stem. | Continuous | Triangle intersections place this crossing at the binding in both detail levels. The free length remains outside the wood and leads to a visible cut end. |
| J37 | Lower right sprig to upward right straw end | Route the strand across the bound stem. | Continuous | Triangle intersections place this crossing at the binding in both detail levels. The free length remains outside the wood and leads to a visible cut end. |
| J38 | Central shaft to placement plane | Place the lowest cut at zero height. | Seated when mounted | The octagon at Y = 0 is centered at X = 1.046 and Z = -17.846 mm. The lowest part of the simplified collision mesh meets the same plane. The supported display uses the bound bundle. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

6枚の葉を貫いていた枝端を細くし、葉の厚みの内側へ収めた。瞳の白い反射を塗りで固定せず、法線と粗さで照明に応じて変化させた。戸口に固定する使い方を明記した。左右の頬に目とえらを配置し、上下の口先は角を丸め、焼き色が連続するように修正した。
