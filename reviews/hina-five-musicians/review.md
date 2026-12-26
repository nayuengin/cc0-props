# Independent Adversarial 3D Review — `hina-five-musicians`

- **Final Verdict**: **PASS** (Round 1)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — PASS

- **Reviewed At**: `2026-12-26T06:50:39.604540+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: Five seated Hina musician dolls in red floral robes and black court hats, with a large standing drum, two smaller drums, a flute and a gold fan.
- **Summary**: The five instruments and poses remain legible in the front and elevated views and after reimport. The 370 x 72.5 x 110 mm group contains five closed figures. I measured 1972 triangles in FBX and GLB and 1692 in LOD1. Neither UV set has collapsed or overlapping faces. I checked the six sheets against the previews, five individual backs, instrument undersides and side views of the grips. Two corner normals lean past the local facet at the flute and fan cuffs, but the face centers point out, winding is consistent and the magnified shaded views of both levels show intact folds without a black patch or opening.

### Structural Review

- **fastening**: Continuous shells carry hats, heads, robes and accessories. Four short molded grips each retain a 26.71 square mm section at Y = -17 mm. The raised sleeves cradle the flute across its middle. The drum and its plinth are one continuous piece.
- **load_path**: The tall drum bears on its own foot as well as the connection to the first robe. The other accessories transfer load through their formed grips and lower sleeves into the skirts. Neck sections remain solid even on the reduced backs.
- **stability**: All five skirt soles and the extra drum foot share the zero plane. Individual uniform-density centers project at least 16.74 mm inside their support hulls at full detail and 14.65 mm at LOD1. Five convex proxies also meet zero. The flute tips project beyond the simplified fourth hull.
- **material_grain_direction**: The 1024 px maps carry a painted finish, glossy black caps, red fabric with repeating cloud and blossom motifs, contrasting drum rims and radial fan ribs. The ornament follows the separate silhouettes on both levels. The six external maps match the GLB channels including the inverted smoothness alpha.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Standing drum player - hat and face | PASS |
| P002 | Standing drum player - collar and seated robe | PASS |
| P003 | Standing drum player - sleeves and grip | PASS |
| P004 | Standing drum player - accessory | PASS |
| P005 | Standing drum player - convex proxy | PASS |
| P006 | Round drum player - hat and face | PASS |
| P007 | Round drum player - collar and seated robe | PASS |
| P008 | Round drum player - sleeves and grip | PASS |
| P009 | Round drum player - accessory | PASS |
| P010 | Round drum player - convex proxy | PASS |
| P011 | Laced drum player - hat and face | PASS |
| P012 | Laced drum player - collar and seated robe | PASS |
| P013 | Laced drum player - sleeves and grip | PASS |
| P014 | Laced drum player - accessory | PASS |
| P015 | Laced drum player - convex proxy | PASS |
| P016 | Flute player - hat and face | PASS |
| P017 | Flute player - collar and seated robe | PASS |
| P018 | Flute player - sleeves and grip | PASS |
| P019 | Flute player - accessory | PASS |
| P020 | Flute player - convex proxy | PASS |
| P021 | Fan bearer - hat and face | PASS |
| P022 | Fan bearer - collar and seated robe | PASS |
| P023 | Fan bearer - sleeves and grip | PASS |
| P024 | Fan bearer - accessory | PASS |
| P025 | Fan bearer - convex proxy | PASS |
| P026 | Tall drum foot | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Standing drum player cap / head | retain headwear | PASS | The dark crown and painted band continue directly into the hair with a closed top. |
| J002 | Standing drum player head / collar | carry head | PASS | The center section retains an 18 mm front-to-back neck through the collar, with no separated inner shell. |
| J003 | Standing drum player sleeves / robe | support the grip | PASS | The cuffs emerge from the chest as one mesh. Side and underside inspection shows no disconnected cuff or exposed seam. |
| J004 | Standing drum player robe / floor | stand independently | PASS | Skirt contact at zero covers 1888 square mm to the nearest unit. The reduced skirt also has flat support. |
| J005 | Standing drum player proxy / floor | provide grounded collision | PASS | Convex hull 1 has 4347 square mm on the floor and covers over 98 percent of the corresponding support area. |
| J006 | Round drum player cap / head | retain headwear | PASS | The dark crown and painted band continue directly into the hair with a closed top. |
| J007 | Round drum player head / collar | carry head | PASS | The center section retains an 18 mm front-to-back neck through the collar, with no separated inner shell. |
| J008 | Round drum player sleeves / robe | support the grip | PASS | The cuffs emerge from the chest as one mesh. Side and underside inspection shows no disconnected cuff or exposed seam. |
| J009 | Round drum player robe / floor | stand independently | PASS | Skirt contact at zero covers 1800 square mm to the nearest unit. The reduced skirt also has flat support. |
| J010 | Round drum player proxy / floor | provide grounded collision | PASS | Convex hull 2 has 2944 square mm on the floor and covers over 98 percent of the corresponding support area. |
| J011 | Laced drum player cap / head | retain headwear | PASS | The dark crown and painted band continue directly into the hair with a closed top. |
| J012 | Laced drum player head / collar | carry head | PASS | The center section retains an 18 mm front-to-back neck through the collar, with no separated inner shell. |
| J013 | Laced drum player sleeves / robe | support the grip | PASS | The cuffs emerge from the chest as one mesh. Side and underside inspection shows no disconnected cuff or exposed seam. |
| J014 | Laced drum player robe / floor | stand independently | PASS | Skirt contact at zero covers 1800 square mm to the nearest unit. The reduced skirt also has flat support. |
| J015 | Laced drum player proxy / floor | provide grounded collision | PASS | Convex hull 3 has 2944 square mm on the floor and covers over 98 percent of the corresponding support area. |
| J016 | Flute player cap / head | retain headwear | PASS | The dark crown and painted band continue directly into the hair with a closed top. |
| J017 | Flute player head / collar | carry head | PASS | The center section retains an 18 mm front-to-back neck through the collar, with no separated inner shell. |
| J018 | Flute player sleeves / robe | support the grip | PASS | The cuffs emerge from the chest as one mesh. Side and underside inspection shows no disconnected cuff or exposed seam. |
| J019 | Flute player robe / floor | stand independently | PASS | Skirt contact at zero covers 1800 square mm to the nearest unit. The reduced skirt also has flat support. |
| J020 | Flute player proxy / floor | provide grounded collision | PASS | Convex hull 4 has 2944 square mm on the floor and covers over 98 percent of the corresponding support area. |
| J021 | Fan bearer cap / head | retain headwear | PASS | The dark crown and painted band continue directly into the hair with a closed top. |
| J022 | Fan bearer head / collar | carry head | PASS | The center section retains an 18 mm front-to-back neck through the collar, with no separated inner shell. |
| J023 | Fan bearer sleeves / robe | support the grip | PASS | The cuffs emerge from the chest as one mesh. Side and underside inspection shows no disconnected cuff or exposed seam. |
| J024 | Fan bearer robe / floor | stand independently | PASS | Skirt contact at zero covers 1888 square mm to the nearest unit. The reduced skirt also has flat support. |
| J025 | Fan bearer proxy / floor | provide grounded collision | PASS | Convex hull 5 has 3128 square mm on the floor and covers over 98 percent of the corresponding support area. |
| J026 | Tall drum / stand | support drum from below | PASS | The shell narrows into a 30 mm wide base without a gap under the rim. |
| J027 | Drum foot / floor | take vertical load | PASS | A separate 30 x 17.5 mm contact patch sits flush with the robe soles. |
| J028 | Tall drum / grip | retain accessory | PASS | The center cut at Z = 35 mm shows 18.5 mm of solid depth ahead of the rear attachment. A continuous 8.7 mm wide bridge joins the grip. |
| J029 | Round drum / grip | retain accessory | PASS | The center cut at Z = 31 mm shows 10.5 mm of solid depth ahead of the rear attachment. A continuous 8.7 mm wide bridge joins the grip. |
| J030 | Laced drum / grip | retain accessory | PASS | The center cut at Z = 31 mm shows 13.5 mm of solid depth ahead of the rear attachment. A continuous 8.7 mm wide bridge joins the grip. |
| J031 | Fan / grip | retain accessory | PASS | The center cut at Z = 37 mm shows 3.5 mm of solid depth ahead of the rear attachment. A continuous 8.7 mm wide bridge joins the grip. |
| J032 | Flute / hands | carry transverse pipe | PASS | The raised sleeves reach a continuous central grip on the 44 mm pipe. Both exposed ends are capped and clear of the cheeks. |
| J033 | Flute / mouth | leave facial clearance | PASS | The center ray through Z = 58 mm retains 0.81 mm of clearance to the face on both meshes. |
| J034 | Figures 1 / 2 | separate neighboring hems | PASS | The measured nearest surface gap is at least 4.82 mm on both detail levels. |
| J035 | Figures 2 / 3 | separate neighboring hems | PASS | The measured nearest surface gap is at least 5.38 mm on both detail levels. |
| J036 | Figures 3 / 4 | separate neighboring hems | PASS | The measured nearest surface gap is at least 5.38 mm on both detail levels. |
| J037 | Figures 4 / 5 | separate neighboring hems | PASS | The measured nearest surface gap is at least 4.82 mm on both detail levels. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
