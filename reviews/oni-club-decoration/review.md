# Independent Adversarial 3D Review — `oni-club-decoration`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T01:58:32.993527+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A short Japanese kanabo or oni club, standing on its broad octagonal striking end, with a wooden handgrip and rows of gold studs.
- **Summary**: The body, grip, rounded knob and all 24 raised bosses form one stable carving. The full 1,984-triangle GLB and FBX and the 1,600-triangle LOD1 are closed with consistent orientation and no self-intersections. Both UV sets have no collapsed or overlapping triangles, including the alternate FBX diagonals. A repeated colour and metallic edge defect on the gilding prevents acceptance.

### Structural Review

- **fastening**: All three staggered rows are integral relief. Each boss returns through eight shared edges into the surrounding wood. The two sections and direct inspection of every face show no floating stud or concealed open end.
- **load_path**: The grip flares into an annular shoulder above the tapered solid octagonal head. The raised details feed their weight into the main body. A bevel distributes the load to the flat lower end.
- **stability**: The 240 mm tall carving bears on a level octagonal end at z = 0 with 17 vertices in the plane. The uniform-density centroid projects 22.17 mm inside its support polygon at a height of 78.24 mm, with negligible shift at LOD1.
- **material_grain_direction**: The grip and dark body carry longitudinal grain, with end grain visible underneath. The turned collars and dark knob follow the axis. The gold finish is distinct but its transition into the sides of the head has a regular toothed fringe.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Flat octagonal foot | PASS |
| P002 | Lower gilded band | PASS |
| P003 | Tapered carved head | PASS |
| P004 | Shoulder | PASS |
| P005 | Lower collar | PASS |
| P006 | Wooden grip | PASS |
| P007 | Upper collar | PASS |
| P008 | Rounded knob | PASS |
| P009 | Boss at 0 degrees and z = 33 mm | FAIL F1 |
| P010 | Boss at 0 degrees and z = 70 mm | FAIL F1 |
| P011 | Boss at 0 degrees and z = 107 mm | FAIL F1 |
| P012 | Boss at 45 degrees and z = 40 mm | FAIL F1 |
| P013 | Boss at 45 degrees and z = 77 mm | FAIL F1 |
| P014 | Boss at 45 degrees and z = 114 mm | FAIL F1 |
| P015 | Boss at 90 degrees and z = 33 mm | FAIL F1 |
| P016 | Boss at 90 degrees and z = 70 mm | FAIL F1 |
| P017 | Boss at 90 degrees and z = 107 mm | FAIL F1 |
| P018 | Boss at 135 degrees and z = 40 mm | FAIL F1 |
| P019 | Boss at 135 degrees and z = 77 mm | FAIL F1 |
| P020 | Boss at 135 degrees and z = 114 mm | FAIL F1 |
| P021 | Boss at 180 degrees and z = 33 mm | FAIL F1 |
| P022 | Boss at 180 degrees and z = 70 mm | FAIL F1 |
| P023 | Boss at 180 degrees and z = 107 mm | FAIL F1 |
| P024 | Boss at 225 degrees and z = 40 mm | FAIL F1 |
| P025 | Boss at 225 degrees and z = 77 mm | FAIL F1 |
| P026 | Boss at 225 degrees and z = 114 mm | FAIL F1 |
| P027 | Boss at 270 degrees and z = 33 mm | FAIL F1 |
| P028 | Boss at 270 degrees and z = 70 mm | FAIL F1 |
| P029 | Boss at 270 degrees and z = 107 mm | FAIL F1 |
| P030 | Boss at 315 degrees and z = 40 mm | FAIL F1 |
| P031 | Boss at 315 degrees and z = 77 mm | FAIL F1 |
| P032 | Boss at 315 degrees and z = 114 mm | FAIL F1 |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Foot / ground | Seat the ornament | PASS | The flat end terminates on the floor and the lower rounding slopes upward on every side. |
| J002 | Foot / band | Turn the lower edge | PASS | The bevel widens from an apothem of 22.17 mm through 28.64 mm at z = 3 mm without a detached band. |
| J003 | Band / head | Carry the tapered carving | PASS | The lower edge meets the broad side at a height of 9 mm and the surface expands to z = 18 mm. |
| J004 | Head / shoulder | Neck down to the handle | PASS | Above the top row the taper turns inward between z = 132 and 148 mm. The cross-section is solid. |
| J005 | Shoulder / lower collar | Provide an integral stop | PASS | The carved ring widens to radius 18.2 mm and returns towards the grip at z = 158 mm. |
| J006 | Lower collar / grip | Join the grip to the head | PASS | The grip enters the continuous shoulder at radius 12.7 mm. The close-up shows a narrow dark bevel above the gold. |
| J007 | Grip / upper collar | Keep the neck solid | PASS | The grip narrows to radius 10.1 mm at z = 210 mm and flares smoothly into the upper ring. |
| J008 | Upper collar / knob | Finish the handle | PASS | The cap broadens above z = 219 mm to radius 14 mm and closes at z = 240 mm. |
| J009 | Boss at 0 degrees and z = 33 mm / carved head | Join and gild the relief | FAIL F1 | All eight root edges are welded on the full and reduced meshes. The gold boundary is visibly serrated along those edges. |
| J010 | Boss at 0 degrees and z = 70 mm / carved head | Join and gild the relief | FAIL F1 | All eight root edges are welded on the full and reduced meshes. The gold boundary is visibly serrated along those edges. |
| J011 | Boss at 0 degrees and z = 107 mm / carved head | Join and gild the relief | FAIL F1 | All eight root edges are welded on the full and reduced meshes. The gold boundary is visibly serrated along those edges. |
| J012 | Boss at 45 degrees and z = 40 mm / carved head | Join and gild the relief | FAIL F1 | All eight root edges are welded on the full and reduced meshes. The gold boundary is visibly serrated along those edges. |
| J013 | Boss at 45 degrees and z = 77 mm / carved head | Join and gild the relief | FAIL F1 | All eight root edges are welded on the full and reduced meshes. The gold boundary is visibly serrated along those edges. |
| J014 | Boss at 45 degrees and z = 114 mm / carved head | Join and gild the relief | FAIL F1 | All eight root edges are welded on the full and reduced meshes. The gold boundary is visibly serrated along those edges. |
| J015 | Boss at 90 degrees and z = 33 mm / carved head | Join and gild the relief | FAIL F1 | All eight root edges are welded on the full and reduced meshes. The gold boundary is visibly serrated along those edges. |
| J016 | Boss at 90 degrees and z = 70 mm / carved head | Join and gild the relief | FAIL F1 | All eight root edges are welded on the full and reduced meshes. The gold boundary is visibly serrated along those edges. |
| J017 | Boss at 90 degrees and z = 107 mm / carved head | Join and gild the relief | FAIL F1 | All eight root edges are welded on the full and reduced meshes. The gold boundary is visibly serrated along those edges. |
| J018 | Boss at 135 degrees and z = 40 mm / carved head | Join and gild the relief | FAIL F1 | All eight root edges are welded on the full and reduced meshes. The gold boundary is visibly serrated along those edges. |
| J019 | Boss at 135 degrees and z = 77 mm / carved head | Join and gild the relief | FAIL F1 | All eight root edges are welded on the full and reduced meshes. The gold boundary is visibly serrated along those edges. |
| J020 | Boss at 135 degrees and z = 114 mm / carved head | Join and gild the relief | FAIL F1 | All eight root edges are welded on the full and reduced meshes. The gold boundary is visibly serrated along those edges. |
| J021 | Boss at 180 degrees and z = 33 mm / carved head | Join and gild the relief | FAIL F1 | All eight root edges are welded on the full and reduced meshes. The gold boundary is visibly serrated along those edges. |
| J022 | Boss at 180 degrees and z = 70 mm / carved head | Join and gild the relief | FAIL F1 | All eight root edges are welded on the full and reduced meshes. The gold boundary is visibly serrated along those edges. |
| J023 | Boss at 180 degrees and z = 107 mm / carved head | Join and gild the relief | FAIL F1 | All eight root edges are welded on the full and reduced meshes. The gold boundary is visibly serrated along those edges. |
| J024 | Boss at 225 degrees and z = 40 mm / carved head | Join and gild the relief | FAIL F1 | All eight root edges are welded on the full and reduced meshes. The gold boundary is visibly serrated along those edges. |
| J025 | Boss at 225 degrees and z = 77 mm / carved head | Join and gild the relief | FAIL F1 | All eight root edges are welded on the full and reduced meshes. The gold boundary is visibly serrated along those edges. |
| J026 | Boss at 225 degrees and z = 114 mm / carved head | Join and gild the relief | FAIL F1 | All eight root edges are welded on the full and reduced meshes. The gold boundary is visibly serrated along those edges. |
| J027 | Boss at 270 degrees and z = 33 mm / carved head | Join and gild the relief | FAIL F1 | All eight root edges are welded on the full and reduced meshes. The gold boundary is visibly serrated along those edges. |
| J028 | Boss at 270 degrees and z = 70 mm / carved head | Join and gild the relief | FAIL F1 | All eight root edges are welded on the full and reduced meshes. The gold boundary is visibly serrated along those edges. |
| J029 | Boss at 270 degrees and z = 107 mm / carved head | Join and gild the relief | FAIL F1 | All eight root edges are welded on the full and reduced meshes. The gold boundary is visibly serrated along those edges. |
| J030 | Boss at 315 degrees and z = 40 mm / carved head | Join and gild the relief | FAIL F1 | All eight root edges are welded on the full and reduced meshes. The gold boundary is visibly serrated along those edges. |
| J031 | Boss at 315 degrees and z = 77 mm / carved head | Join and gild the relief | FAIL F1 | All eight root edges are welded on the full and reduced meshes. The gold boundary is visibly serrated along those edges. |
| J032 | Boss at 315 degrees and z = 114 mm / carved head | Join and gild the relief | FAIL F1 | All eight root edges are welded on the full and reduced meshes. The gold boundary is visibly serrated along those edges. |

### Findings

- **F1 [S2]** — `Gilded boss roots on all eight faces, especially macros 1 to 3 of 04_closeup_joints.png`
  - *Observed*: The straight sides of the octagonal gilding turn into a row of alternating dark teeth and bright gold points. Oblique views make the teeth appear to run up the side of the relief. I traced all 192 root edges on 24 bosses. Each edge shares UV0 with the dark body. On every boss the median peak-to-peak variation of the metallic byte along its eight straight root edges is at least 213 of 255. The defect is present on both detail levels.
  - *Impact*: The repeated serration makes the smooth gilded relief look chipped and interrupts its highlights at close range. The geometry itself has continuous straight root edges.
  - *Fix*: Separate the boss and dark body UV0 charts at the octagonal root boundaries while keeping the mesh welded. Pad each side independently in the colour, metallic and roughness maps. Preserve the existing relief depth, check UV1 after repacking and inspect all faces again from straight and grazing angles in both detail levels.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T02:04:48.795418+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: An upright miniature oni club, with a studded octagonal head, gilded bands, a plain wooden grip and a dark rounded knob.
- **Summary**: The gilded relief has clean octagonal boundaries on every face, including oblique close-ups. All 192 root edges have separate UV0 coordinates for the two finishes. At 80 samples per edge, the metal channel on the gilded side is 255 throughout on both detail levels. The 1,984-triangle FBX and GLB and the 1,600-triangle LOD1 are closed, outward facing and free from nonadjacent intersections. Both UV channels have zero collapsed faces and zero area overlaps with either FBX diagonal.

### Structural Review

- **fastening**: The 24 bosses are integral raised details. All eight edges around each root are shared with the main shell. The shoulder and two collars form a continuous section up to the knob. The flat end closes beneath the lower band.
- **load_path**: Each boss returns to the solid tapered octagon. The neck widens beneath the grip into a collar and then a shoulder. Load travels through this continuous body to the broad bevel at the base.
- **stability**: At 240 mm tall the carving has a centred volume centroid 78.24 mm above the floor, with a 22.17 mm margin to the support edge. The 76-triangle convex proxy has seven floor vertices at zero and retains a 16.97 mm margin. It gives a coarse envelope around the narrower grip.
- **material_grain_direction**: Dark longitudinal streaks wrap the head. The end grain is visible below the foot. The grip has lighter grain oriented along its length. Gold bands turn around the axis, and all three rows of relief retain a continuous metallic finish over the facets.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Octagonal base | PASS |
| P002 | Gilded foot band | PASS |
| P003 | Carved octagonal head | PASS |
| P004 | Tapered shoulder | PASS |
| P005 | Lower collar | PASS |
| P006 | Wooden grip | PASS |
| P007 | Upper collar | PASS |
| P008 | Rounded cap | PASS |
| P009 | Convex collision hull | PASS |
| P010 | Gilded boss at 0 degrees and height 33 mm | PASS |
| P011 | Gilded boss at 0 degrees and height 70 mm | PASS |
| P012 | Gilded boss at 0 degrees and height 107 mm | PASS |
| P013 | Gilded boss at 45 degrees and height 40 mm | PASS |
| P014 | Gilded boss at 45 degrees and height 77 mm | PASS |
| P015 | Gilded boss at 45 degrees and height 114 mm | PASS |
| P016 | Gilded boss at 90 degrees and height 33 mm | PASS |
| P017 | Gilded boss at 90 degrees and height 70 mm | PASS |
| P018 | Gilded boss at 90 degrees and height 107 mm | PASS |
| P019 | Gilded boss at 135 degrees and height 40 mm | PASS |
| P020 | Gilded boss at 135 degrees and height 77 mm | PASS |
| P021 | Gilded boss at 135 degrees and height 114 mm | PASS |
| P022 | Gilded boss at 180 degrees and height 33 mm | PASS |
| P023 | Gilded boss at 180 degrees and height 70 mm | PASS |
| P024 | Gilded boss at 180 degrees and height 107 mm | PASS |
| P025 | Gilded boss at 225 degrees and height 40 mm | PASS |
| P026 | Gilded boss at 225 degrees and height 77 mm | PASS |
| P027 | Gilded boss at 225 degrees and height 114 mm | PASS |
| P028 | Gilded boss at 270 degrees and height 33 mm | PASS |
| P029 | Gilded boss at 270 degrees and height 70 mm | PASS |
| P030 | Gilded boss at 270 degrees and height 107 mm | PASS |
| P031 | Gilded boss at 315 degrees and height 40 mm | PASS |
| P032 | Gilded boss at 315 degrees and height 77 mm | PASS |
| P033 | Gilded boss at 315 degrees and height 114 mm | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Base / floor | Support the ornament | PASS | The flat at zero has 17 vertices including the centre. The surrounding bevel rises clear on every side. |
| J002 | Base / foot band | Close the lower bevel | PASS | The outer radius expands from 24 to 31 mm in the first 3 mm of height. The underside has no open cap. |
| J003 | Foot band / head | Blend into the tapered head | PASS | The radius increases through 36 mm at 9 mm height to 39 mm at 18 mm. The lower band follows this edge. |
| J004 | Head / shoulder | Return to a narrow neck | PASS | The radius falls from 33 to 19.7 mm between heights 132 and 148 mm without a break in the section. |
| J005 | Shoulder / lower collar | Form the stop below the grip | PASS | The collar rises to an 18.2 mm radius and returns to a dark upper bevel at 158 mm height. |
| J006 | Lower collar / grip | Seat the wooden shaft | PASS | The lower end of the grip meets the neck at radius 12.7 mm. The macro view shows a closed transition above the gold. |
| J007 | Grip / upper collar | Connect the handle to the top stop | PASS | The grip narrows to radius 10.1 mm at height 210 mm then flares into the upper ring. |
| J008 | Upper collar / cap | Close the upper end | PASS | The ring at 219 mm rises into the rounded knob with maximum radius 14 mm and closes at 240 mm. |
| J009 | Convex hull / ornament and ground | Provide a simplified collision envelope | PASS | The closed proxy matches the full 82 by 82 by 240 mm extents. Its ground patch covers 92.68 percent of the visible contact area. The single convex hull bridges the narrower neck. At 161 mm above the floor its half-width is 27.24 mm against 12 mm on the grip. |
| J010 | Gilded boss at 0 degrees and height 33 mm / octagonal head | Anchor the relief and keep the gold edge continuous | PASS | Eight welded edges, each with a separate gold UV boundary. The 40-triangle relief reduces to 24 triangles at LOD1. Neither level shows colour teeth at the root. |
| J011 | Gilded boss at 0 degrees and height 70 mm / octagonal head | Anchor the relief and keep the gold edge continuous | PASS | Eight welded edges, each with a separate gold UV boundary. The 40-triangle relief reduces to 24 triangles at LOD1. Neither level shows colour teeth at the root. |
| J012 | Gilded boss at 0 degrees and height 107 mm / octagonal head | Anchor the relief and keep the gold edge continuous | PASS | Eight welded edges, each with a separate gold UV boundary. The 40-triangle relief reduces to 24 triangles at LOD1. Neither level shows colour teeth at the root. |
| J013 | Gilded boss at 45 degrees and height 40 mm / octagonal head | Anchor the relief and keep the gold edge continuous | PASS | Eight welded edges, each with a separate gold UV boundary. The 40-triangle relief reduces to 24 triangles at LOD1. Neither level shows colour teeth at the root. |
| J014 | Gilded boss at 45 degrees and height 77 mm / octagonal head | Anchor the relief and keep the gold edge continuous | PASS | Eight welded edges, each with a separate gold UV boundary. The 40-triangle relief reduces to 24 triangles at LOD1. Neither level shows colour teeth at the root. |
| J015 | Gilded boss at 45 degrees and height 114 mm / octagonal head | Anchor the relief and keep the gold edge continuous | PASS | Eight welded edges, each with a separate gold UV boundary. The 40-triangle relief reduces to 24 triangles at LOD1. Neither level shows colour teeth at the root. |
| J016 | Gilded boss at 90 degrees and height 33 mm / octagonal head | Anchor the relief and keep the gold edge continuous | PASS | Eight welded edges, each with a separate gold UV boundary. The 40-triangle relief reduces to 24 triangles at LOD1. Neither level shows colour teeth at the root. |
| J017 | Gilded boss at 90 degrees and height 70 mm / octagonal head | Anchor the relief and keep the gold edge continuous | PASS | Eight welded edges, each with a separate gold UV boundary. The 40-triangle relief reduces to 24 triangles at LOD1. Neither level shows colour teeth at the root. |
| J018 | Gilded boss at 90 degrees and height 107 mm / octagonal head | Anchor the relief and keep the gold edge continuous | PASS | Eight welded edges, each with a separate gold UV boundary. The 40-triangle relief reduces to 24 triangles at LOD1. Neither level shows colour teeth at the root. |
| J019 | Gilded boss at 135 degrees and height 40 mm / octagonal head | Anchor the relief and keep the gold edge continuous | PASS | Eight welded edges, each with a separate gold UV boundary. The 40-triangle relief reduces to 24 triangles at LOD1. Neither level shows colour teeth at the root. |
| J020 | Gilded boss at 135 degrees and height 77 mm / octagonal head | Anchor the relief and keep the gold edge continuous | PASS | Eight welded edges, each with a separate gold UV boundary. The 40-triangle relief reduces to 24 triangles at LOD1. Neither level shows colour teeth at the root. |
| J021 | Gilded boss at 135 degrees and height 114 mm / octagonal head | Anchor the relief and keep the gold edge continuous | PASS | Eight welded edges, each with a separate gold UV boundary. The 40-triangle relief reduces to 24 triangles at LOD1. Neither level shows colour teeth at the root. |
| J022 | Gilded boss at 180 degrees and height 33 mm / octagonal head | Anchor the relief and keep the gold edge continuous | PASS | Eight welded edges, each with a separate gold UV boundary. The 40-triangle relief reduces to 24 triangles at LOD1. Neither level shows colour teeth at the root. |
| J023 | Gilded boss at 180 degrees and height 70 mm / octagonal head | Anchor the relief and keep the gold edge continuous | PASS | Eight welded edges, each with a separate gold UV boundary. The 40-triangle relief reduces to 24 triangles at LOD1. Neither level shows colour teeth at the root. |
| J024 | Gilded boss at 180 degrees and height 107 mm / octagonal head | Anchor the relief and keep the gold edge continuous | PASS | Eight welded edges, each with a separate gold UV boundary. The 40-triangle relief reduces to 24 triangles at LOD1. Neither level shows colour teeth at the root. |
| J025 | Gilded boss at 225 degrees and height 40 mm / octagonal head | Anchor the relief and keep the gold edge continuous | PASS | Eight welded edges, each with a separate gold UV boundary. The 40-triangle relief reduces to 24 triangles at LOD1. Neither level shows colour teeth at the root. |
| J026 | Gilded boss at 225 degrees and height 77 mm / octagonal head | Anchor the relief and keep the gold edge continuous | PASS | Eight welded edges, each with a separate gold UV boundary. The 40-triangle relief reduces to 24 triangles at LOD1. Neither level shows colour teeth at the root. |
| J027 | Gilded boss at 225 degrees and height 114 mm / octagonal head | Anchor the relief and keep the gold edge continuous | PASS | Eight welded edges, each with a separate gold UV boundary. The 40-triangle relief reduces to 24 triangles at LOD1. Neither level shows colour teeth at the root. |
| J028 | Gilded boss at 270 degrees and height 33 mm / octagonal head | Anchor the relief and keep the gold edge continuous | PASS | Eight welded edges, each with a separate gold UV boundary. The 40-triangle relief reduces to 24 triangles at LOD1. Neither level shows colour teeth at the root. |
| J029 | Gilded boss at 270 degrees and height 70 mm / octagonal head | Anchor the relief and keep the gold edge continuous | PASS | Eight welded edges, each with a separate gold UV boundary. The 40-triangle relief reduces to 24 triangles at LOD1. Neither level shows colour teeth at the root. |
| J030 | Gilded boss at 270 degrees and height 107 mm / octagonal head | Anchor the relief and keep the gold edge continuous | PASS | Eight welded edges, each with a separate gold UV boundary. The 40-triangle relief reduces to 24 triangles at LOD1. Neither level shows colour teeth at the root. |
| J031 | Gilded boss at 315 degrees and height 40 mm / octagonal head | Anchor the relief and keep the gold edge continuous | PASS | Eight welded edges, each with a separate gold UV boundary. The 40-triangle relief reduces to 24 triangles at LOD1. Neither level shows colour teeth at the root. |
| J032 | Gilded boss at 315 degrees and height 77 mm / octagonal head | Anchor the relief and keep the gold edge continuous | PASS | Eight welded edges, each with a separate gold UV boundary. The 40-triangle relief reduces to 24 triangles at LOD1. Neither level shows colour teeth at the root. |
| J033 | Gilded boss at 315 degrees and height 114 mm / octagonal head | Anchor the relief and keep the gold edge continuous | PASS | Eight welded edges, each with a separate gold UV boundary. The 40-triangle relief reduces to 24 triangles at LOD1. Neither level shows colour teeth at the root. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

Gave the 24 metal bosses separate texture charts. Checked all 192 boss edges for bleed from the dark wooden body.
