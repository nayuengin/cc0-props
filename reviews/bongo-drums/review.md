# Independent Adversarial 3D Review — `bongo-drums`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T05:09:51.339280+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A connected pair of bongo drums, one larger and one smaller, with pale skins, tapered wooden shells and metal tension rods.
- **Summary**: Both drum cavities are open below. Each of the eight tension assemblies has full seating at both ends, and the bridge fits the two tapered shells. The bridge texture has a conspicuous broken stave line on both cheeks that changes direction at the triangle diagonal. GLB and FBX contain 1,916 triangles and LOD1 contains 1,180. All three retain eleven closed outward shells and a 338 by 168 by 169 mm envelope. The two UV sets have positive triangle area and no overlaps. All six 1024 px maps match their packed equivalents.

### Structural Review

- **fastening**: Each tension assembly joins the upper hoop to a lower shoe with a continuous metal bar. Mating areas fit the shell taper and leave space inside the wall for concealed fixings. The full 28 by 52 mm bridge ends conform to both drums.
- **load_path**: Both heads span their cavities. The hoops and tension hardware transfer load into the tapered walls and lower metal rings. The center block connects both walls above the ground without entering either cavity.
- **stability**: Both annular feet contact zero. Their combined contact area is 4,153 square mm at full detail and 4,032 at LOD1. The projected uniform density center has more than 52 mm clearance to the support hull edge. Both collision bodies meet the same plane.
- **material_grain_direction**: Upright stave lines suit the shells. The bridge repeats a dark stave joint across the span. It kinks on each side and ends at the edge, where the top changes to a line along the span. The metal, wood and membrane finishes remain distinct.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Large drum with open shell, lower ring, membrane and crown hoop | PASS |
| P002 | Large back right tension assembly | PASS |
| P003 | Large back left tension assembly | PASS |
| P004 | Large front left tension assembly | PASS |
| P005 | Large front right tension assembly | PASS |
| P006 | Small drum with open shell, lower ring, membrane and crown hoop | PASS |
| P007 | Small back right tension assembly | PASS |
| P008 | Small back left tension assembly | PASS |
| P009 | Small front left tension assembly | PASS |
| P010 | Small front right tension assembly | PASS |
| P011 | Wooden connecting block | FAIL |
| P012 | Three convex collision pieces | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Large skin / hoop | Supported skin | PASS | The closed skin has a 4 mm central section and an eased outer lip at the crown. Maximum height is 169 mm. |
| J002 | Large hoop / shell | Hoop seat | PASS | The hoop shoulder at 144 mm steps 9 mm outward beyond the tapered wall. No open edge or crossing occurs there. |
| J003 | Large shell / bottom ring | Open acoustic cavity | PASS | The lower wall is about 10 mm thick near the ring. Its open center extends to the skin without a false bottom. |
| J004 | Large ring / floor | Flat annular bearing | PASS | At zero the annulus carries 2444.32 square mm of contact, or 2373 at LOD1. |
| J005 | Large back right shoe / shell | Lower anchor | PASS | The 16 mm high foot has 233.18 square mm of flush contact, or 233.13 at LOD1. |
| J006 | Large back right bar / shoe and upper lug | Transfer tension | PASS | The continuous bar from 58 to 146 mm has a 34.56 square mm horizontal section, or 36 at LOD1. Sampled clearance from the drum remains at least 4 mm. |
| J007 | Large back right lug / hoop | Upper anchor | PASS | All 188.50 square mm of the back face seat against a matching hoop facet at both detail levels. |
| J008 | Large back left shoe / shell | Lower anchor | PASS | The 16 mm high foot has 233.18 square mm of flush contact, or 233.13 at LOD1. |
| J009 | Large back left bar / shoe and upper lug | Transfer tension | PASS | The continuous bar from 58 to 146 mm has a 34.56 square mm horizontal section, or 36 at LOD1. Sampled clearance from the drum remains at least 4 mm. |
| J010 | Large back left lug / hoop | Upper anchor | PASS | All 188.50 square mm of the back face seat against a matching hoop facet at both detail levels. |
| J011 | Large front left shoe / shell | Lower anchor | PASS | The 16 mm high foot has 233.18 square mm of flush contact, or 233.13 at LOD1. |
| J012 | Large front left bar / shoe and upper lug | Transfer tension | PASS | The continuous bar from 58 to 146 mm has a 34.56 square mm horizontal section, or 36 at LOD1. Sampled clearance from the drum remains at least 4 mm. |
| J013 | Large front left lug / hoop | Upper anchor | PASS | All 188.50 square mm of the back face seat against a matching hoop facet at both detail levels. |
| J014 | Large front right shoe / shell | Lower anchor | PASS | The 16 mm high foot has 233.18 square mm of flush contact, or 233.13 at LOD1. |
| J015 | Large front right bar / shoe and upper lug | Transfer tension | PASS | The continuous bar from 58 to 146 mm has a 34.56 square mm horizontal section, or 36 at LOD1. Sampled clearance from the drum remains at least 4 mm. |
| J016 | Large front right lug / hoop | Upper anchor | PASS | All 188.50 square mm of the back face seat against a matching hoop facet at both detail levels. |
| J017 | Large shell / connecting block | Fitted saddle | PASS | The end meets the shell over its entire area of 1481.66 square mm, or 1514.71 at LOD1. |
| J018 | Small skin / hoop | Supported skin | PASS | The closed skin has a 4 mm central section and an eased outer lip at the crown. Maximum height is 151 mm. |
| J019 | Small hoop / shell | Hoop seat | PASS | The hoop shoulder at 126 mm steps 9 mm outward beyond the tapered wall. No open edge or crossing occurs there. |
| J020 | Small shell / bottom ring | Open acoustic cavity | PASS | The lower wall is about 10 mm thick near the ring. Its open center extends to the skin without a false bottom. |
| J021 | Small ring / floor | Flat annular bearing | PASS | At zero the annulus carries 1708.86 square mm of contact, or 1659 at LOD1. |
| J022 | Small back right shoe / shell | Lower anchor | PASS | The 16 mm high foot has 233.60 square mm of flush contact, or 233.53 at LOD1. |
| J023 | Small back right bar / shoe and upper lug | Transfer tension | PASS | The continuous bar from 58 to 128 mm has a 34.56 square mm horizontal section, or 36 at LOD1. Sampled clearance from the drum remains at least 4 mm. |
| J024 | Small back right lug / hoop | Upper anchor | PASS | All 188.50 square mm of the back face seat against a matching hoop facet at both detail levels. |
| J025 | Small back left shoe / shell | Lower anchor | PASS | The 16 mm high foot has 233.60 square mm of flush contact, or 233.53 at LOD1. |
| J026 | Small back left bar / shoe and upper lug | Transfer tension | PASS | The continuous bar from 58 to 128 mm has a 34.56 square mm horizontal section, or 36 at LOD1. Sampled clearance from the drum remains at least 4 mm. |
| J027 | Small back left lug / hoop | Upper anchor | PASS | All 188.50 square mm of the back face seat against a matching hoop facet at both detail levels. |
| J028 | Small front left shoe / shell | Lower anchor | PASS | The 16 mm high foot has 233.60 square mm of flush contact, or 233.53 at LOD1. |
| J029 | Small front left bar / shoe and upper lug | Transfer tension | PASS | The continuous bar from 58 to 128 mm has a 34.56 square mm horizontal section, or 36 at LOD1. Sampled clearance from the drum remains at least 4 mm. |
| J030 | Small front left lug / hoop | Upper anchor | PASS | All 188.50 square mm of the back face seat against a matching hoop facet at both detail levels. |
| J031 | Small front right shoe / shell | Lower anchor | PASS | The 16 mm high foot has 233.60 square mm of flush contact, or 233.53 at LOD1. |
| J032 | Small front right bar / shoe and upper lug | Transfer tension | PASS | The continuous bar from 58 to 128 mm has a 34.56 square mm horizontal section, or 36 at LOD1. Sampled clearance from the drum remains at least 4 mm. |
| J033 | Small front right lug / hoop | Upper anchor | PASS | All 188.50 square mm of the back face seat against a matching hoop facet at both detail levels. |
| J034 | Small shell / connecting block | Fitted saddle | PASS | The end meets the shell over its entire area of 1484.34 square mm, or 1517.33 at LOD1. |
| J035 | Bridge cheeks / bridge top | Wood grain continuity | FAIL | The visible stripe turns on the diagonal and terminates at the edge. See S2-01. |
| J036 | Collision drums / floor | Shared datum | PASS | Both closed convex drums start at zero and cover the visible annular footprints to within 0.06 square mm in total. |
| J037 | Collision block / drum hulls | Connected bridge | PASS | The 28 mm wide block meets both drum hulls across its height from 51 to 103 mm. Projected overlap with the complete object exceeds 93 percent on all three axes. |

### Findings

- **S2-01 [S2]** — `Front and back faces of the wooden connecting block, especially near 80 mm above the floor`
  - *Observed*: Macro 4 and the front and back views show a bent, dark division down the center of the block. Sampling the mapped albedo on the front gives x = 22.28, 18.86 and 21.12 mm at heights 52, 80.6 and 102.9 mm. The reversal falls on the face diagonal. The back repeats it near 80 mm. The line stops at the top edge and the grain there runs across it. LOD1 repeats the kink. Changing the triangulation of the FBX quads in memory moves the line by about 5 mm.
  - *Impact*: The block appears split across the load path. The bend is a visible mapping artifact on an otherwise flat surface, and importers can move the apparent joint.
  - *Fix*: Give the bridge its own continuous wood mapping with grain along the span. Remove the shell stave stripe from the block faces, match grain across their visible edges, and check the front, reverse and top in both detail levels after export.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T14:33:56+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A pair of bongo drums, one large and one small, with tapered wooden shells, pale skins, metal hoops and tension rods, joined by a wooden bridge.
- **Summary**: The two unequal open shells, taut pale heads, hoops, separate tensioners and fitted crosspiece identify a bongo pair even at reduced size. Both levels stand on two unbroken rings. Close inspection of all sixteen lug seats, the open throats and both ends of the bridge found no exposed intersection or transfer of the wood onto the hardware.

### Structural Review

- **fastening**: Each tensioner has one continuous solid from its lower shoe through a sloping bar to a hoop block. The hex details are surface relief. Each end has a broad flat seat on an actual drum facet. The crosspiece terminates in two planes per side following the taper and the side break of the shell.
- **load_path**: The two membranes bear on continuous shoulders over the wooden walls. Hoop loads return through the four brackets on each shell. The broad wooden web couples the drums above their separate foot rings without blocking either mouth.
- **stability**: Two annular seats at Z0 give 2444.32 and 1708.86 square mm at full detail, 2373 and 1659 at reduced detail. Their support hulls enclose the projected uniform-solid centroids (-8.089,0) and (-7.975,0) with 52.790 and 52.780 mm clearance. Both proxy bases also land at Z0.
- **material_grain_direction**: Staves and their interior faces run vertically. The bridge has longitudinal grain along X. Both light heads show fine irregular texture while rims, shoe faces, hex relief and shafts carry the metallic response. The pair remains legible in grayscale and ten small views.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0 | Open tapered shell at X-85, upper and lower metal bands and 4 mm skin | PASS |
| 1 | Tensioner at 45 degrees on shell 0, both seats and shaft | PASS |
| 2 | Tensioner at 135 degrees on shell 0, both seats and shaft | PASS |
| 3 | Tensioner at 225 degrees on shell 0, both seats and shaft | PASS |
| 4 | Tensioner at 315 degrees on shell 0, both seats and shaft | PASS |
| 5 | Open tapered shell at X102, upper and lower metal bands and 4 mm skin | PASS |
| 6 | Tensioner at 45 degrees on shell 5, both seats and shaft | PASS |
| 7 | Tensioner at 135 degrees on shell 5, both seats and shaft | PASS |
| 8 | Tensioner at 225 degrees on shell 5, both seats and shaft | PASS |
| 9 | Tensioner at 315 degrees on shell 5, both seats and shaft | PASS |
| 10 | Longitudinally grained wooden connector between the two bodies, 28 wide by 52 high | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0 skin to upper shoulder | Continuous head seat | PASS | An axial ray at Y3.12 crosses the head from Z165 to 169. The recessed interior rises to the head without a loose disk. |
| J02 | 0 upper hoop to wall | Carry four tension points | PASS | The stepped rim flares from radius 74 to 84 around the shell. Side facets between Z146 and 159 receive all four upper blocks. |
| J03 | 0 lower band to floor | Reinforce the opening and support the shell | PASS | The continuous lip transitions into the wall by Z17 and lands between radii 53 and 60 at Z0, open in the middle. |
| J04 | 1 lower shoe to 0 wall | Fit tapered facet | PASS | Z42 to 58, 14.5 wide. Combined lower and upper seat areas per bracket measure 421.683 and 421.631 square mm across levels. No free edge lifting. |
| J05 | 1 shaft to both shoes | Connect hardware above the stave surface | PASS | The 6 mm shaft joins both shoulders in one manifold between Z58 and 146. Its inner edge is 4 mm clear of the adjacent seat plane at each end. |
| J06 | 1 upper block to 0 hoop | Seat against the rim | PASS | 13 mm high on the hoop at Z146. All four rear corners fitted in both meshes. Normal-mapped relief stays on the outward face. |
| J07 | 2 lower shoe to 0 wall | Fit tapered facet | PASS | Z42 to 58, 14.5 wide. Combined lower and upper seat areas per bracket measure 421.683 and 421.631 square mm across levels. No free edge lifting. |
| J08 | 2 shaft to both shoes | Connect hardware above the stave surface | PASS | The 6 mm shaft joins both shoulders in one manifold between Z58 and 146. Its inner edge is 4 mm clear of the adjacent seat plane at each end. |
| J09 | 2 upper block to 0 hoop | Seat against the rim | PASS | 13 mm high on the hoop at Z146. All four rear corners fitted in both meshes. Normal-mapped relief stays on the outward face. |
| J10 | 3 lower shoe to 0 wall | Fit tapered facet | PASS | Z42 to 58, 14.5 wide. Combined lower and upper seat areas per bracket measure 421.683 and 421.631 square mm across levels. No free edge lifting. |
| J11 | 3 shaft to both shoes | Connect hardware above the stave surface | PASS | The 6 mm shaft joins both shoulders in one manifold between Z58 and 146. Its inner edge is 4 mm clear of the adjacent seat plane at each end. |
| J12 | 3 upper block to 0 hoop | Seat against the rim | PASS | 13 mm high on the hoop at Z146. All four rear corners fitted in both meshes. Normal-mapped relief stays on the outward face. |
| J13 | 4 lower shoe to 0 wall | Fit tapered facet | PASS | Z42 to 58, 14.5 wide. Combined lower and upper seat areas per bracket measure 421.683 and 421.631 square mm across levels. No free edge lifting. |
| J14 | 4 shaft to both shoes | Connect hardware above the stave surface | PASS | The 6 mm shaft joins both shoulders in one manifold between Z58 and 146. Its inner edge is 4 mm clear of the adjacent seat plane at each end. |
| J15 | 4 upper block to 0 hoop | Seat against the rim | PASS | 13 mm high on the hoop at Z146. All four rear corners fitted in both meshes. Normal-mapped relief stays on the outward face. |
| J16 | 5 skin to upper shoulder | Continuous head seat | PASS | An axial ray at Y3.12 crosses the head from Z147 to 151. The recessed interior rises to the head without a loose disk. |
| J17 | 5 upper hoop to wall | Carry four tension points | PASS | The stepped rim flares from radius 57 to 67 around the shell. Side facets between Z128 and 141 receive all four upper blocks. |
| J18 | 5 lower band to floor | Reinforce the opening and support the shell | PASS | The continuous lip transitions into the wall by Z17 and lands between radii 36 and 43 at Z0, open in the middle. |
| J19 | 6 lower shoe to 5 wall | Fit tapered facet | PASS | Z42 to 58, 14.5 wide. Combined lower and upper seat areas per bracket measure 422.104 and 422.034 square mm across levels. No free edge lifting. |
| J20 | 6 shaft to both shoes | Connect hardware above the stave surface | PASS | The 6 mm shaft joins both shoulders in one manifold between Z58 and 128. Its inner edge is 4 mm clear of the adjacent seat plane at each end. |
| J21 | 6 upper block to 5 hoop | Seat against the rim | PASS | 13 mm high on the hoop at Z128. All four rear corners fitted in both meshes. Normal-mapped relief stays on the outward face. |
| J22 | 7 lower shoe to 5 wall | Fit tapered facet | PASS | Z42 to 58, 14.5 wide. Combined lower and upper seat areas per bracket measure 422.104 and 422.034 square mm across levels. No free edge lifting. |
| J23 | 7 shaft to both shoes | Connect hardware above the stave surface | PASS | The 6 mm shaft joins both shoulders in one manifold between Z58 and 128. Its inner edge is 4 mm clear of the adjacent seat plane at each end. |
| J24 | 7 upper block to 5 hoop | Seat against the rim | PASS | 13 mm high on the hoop at Z128. All four rear corners fitted in both meshes. Normal-mapped relief stays on the outward face. |
| J25 | 8 lower shoe to 5 wall | Fit tapered facet | PASS | Z42 to 58, 14.5 wide. Combined lower and upper seat areas per bracket measure 422.104 and 422.034 square mm across levels. No free edge lifting. |
| J26 | 8 shaft to both shoes | Connect hardware above the stave surface | PASS | The 6 mm shaft joins both shoulders in one manifold between Z58 and 128. Its inner edge is 4 mm clear of the adjacent seat plane at each end. |
| J27 | 8 upper block to 5 hoop | Seat against the rim | PASS | 13 mm high on the hoop at Z128. All four rear corners fitted in both meshes. Normal-mapped relief stays on the outward face. |
| J28 | 9 lower shoe to 5 wall | Fit tapered facet | PASS | Z42 to 58, 14.5 wide. Combined lower and upper seat areas per bracket measure 422.104 and 422.034 square mm across levels. No free edge lifting. |
| J29 | 9 shaft to both shoes | Connect hardware above the stave surface | PASS | The 6 mm shaft joins both shoulders in one manifold between Z58 and 128. Its inner edge is 4 mm clear of the adjacent seat plane at each end. |
| J30 | 9 upper block to 5 hoop | Seat against the rim | PASS | 13 mm high on the hoop at Z128. All four rear corners fitted in both meshes. Normal-mapped relief stays on the outward face. |
| J31 | 10 to 0 | Connect the larger shell | PASS | Faceted end on Z51 to 103 contacts 1481.66/1514.71 square mm on the two levels without entering the bore. |
| J32 | 10 to 5 | Connect the smaller shell | PASS | Opposite fitted end contacts 1484.34/1517.33 square mm. Both exterior edges meet the sloping shell. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

Unwrapped each cheek of the central wooden bridge as one continuous plane. The grain now follows the rail across the centre without a kink or dark line.
