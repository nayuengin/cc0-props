# Independent Adversarial 3D Review — `strawberry-shortcake-slice`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=4`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=1`, `S2=2`, `S3=3`
- **Blind Identification**: Slice of Japanese strawberry shortcake on a white plate: sponge and cream layers with strawberry slices, a whole strawberry with leaves on top, small cream dollops, and a metal cake fork lying across the front of the plate. Object and use are clear at once.
- **Summary**: Rejected on one S1 and two S2 findings: LOD1 warps the plate and blackens the cake, the piped cream looks like crumpled paper, and the strawberry slices stand proud of the cut face like stickers. The full-detail model is recognisable, stable and correctly seated.

### Structural Review

- **fastening**: PASS - Food and tableware need no fasteners. The rosettes and the berry are seated into the surface below them.
- **load_path**: PASS - Berry, cream and cake bear on the plate well, and the plate bears on its foot ring. The fork bears on the rim.
- **stability**: PASS - Centre of mass is within 1 mm of the plate axis at z = 19.3 mm, with a 53.8 mm stability margin.
- **material_grain_direction**: N/A - Sponge, cream, fruit, porcelain and steel have no directional grain.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | PorcelainPlate | PASS |
| P02 | CakeWedge | PASS |
| P03 | StrawberryCuts | FAIL |
| P04 | PipedRosettes | FAIL |
| P05 | WholeStrawberry and StrawberryCalyx | PASS |
| P06 | CakeFork | PASS |
| P07 | LOD1 export | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Plate foot ring <-> ground | grounding | PASS | min_z is 0.00 mm, and both sections show the foot ring touching the ground on each side. |
| J02 | CakeWedge <-> plate well | resting contact | PASS | The cake base at z = 6.6 mm is flush with the well in both sections. Macro 3 shows no gap. |
| J03 | StrawberryCuts <-> cut face of the cake | flush knife cut | FAIL | Slices are embedded in depth but stand 0.8 mm proud of the cut face. See F03. |
| J04 | PipedRosettes <-> cake top | seating | PASS | Rosette base at 60.6 mm sits 0.8 mm into the cake top at 61.4 mm. |
| J05 | WholeStrawberry <-> centre rosette | pressed seating | PASS | The berry is pressed into the cream in both sections, with no gap in Macro 1. |
| J06 | StrawberryCalyx <-> WholeStrawberry | attachment | PASS | The calyx starts at 86.3 mm, below the berry top at 90.8 mm, and its leaves spread from the crown. |
| J07 | CakeFork <-> plate rim | resting contact | PASS | The fork bears on the rim near the outer tine and at the handle, but both ends overhang. See F05. |

### Findings

- **F01 [S1]** — `LOD1 re-import; export comparison, middle panel`
  - *Observed*: In LOD1 (1486 triangles) the plate rim is bent and creased on the right side instead of circular. The left part of the cut face, including the cream layers, turns almost black. FBX and GLB show neither defect. LOD1 bounds also shrink from 190 x 190 mm to 189.8 x 189.4 mm.
  - *Impact*: The LOD1 export is visibly broken: a warped plate and black shading on the cake will pop in at the LOD switch.
  - *Fix*: Do not decimate the merged mesh. Rebuild LOD1 per part: a plate lathe with fewer radial segments, the cake wedge kept intact with its hard edges, and reductions taken from the berry, rosettes and fork. Re-apply sharp edges or custom normals after the reduction, then compare with LOD0 from the same camera.
- **F02 [S2]** — `PipedRosettes; Macro 1, hero view`
  - *Observed*: The cream under the berry looks like a crumpled napkin with sharp creases and pointed corners. The two small dollops look like faceted stones. None of them has the spiral ridges or soft peak of star-tip piping.
  - *Impact*: Whipped cream is a key part of this dessert, but at close range it reads as paper or rock and is not appetising.
  - *Fix*: Build each rosette from a star-shaped profile with 6-8 rounded lobes that twists as it rises and tapers to a soft peak, with smooth normals. Use the 240 triangles freed by F03 to pay for the extra detail.
- **F03 [S2]** — `StrawberryCuts on both cut faces; Macro 2, left and right views`
  - *Observed*: The slices bulge about 0.8 mm out of the cut face (slices reach y = -19.7 mm, the cake face is at y = -18.9 mm) and show as bumps on the side-view outlines. All of them use nearly the same pointed lens shape, and five of the six in Macro 2 point the same way.
  - *Impact*: A knife cuts berries flush with the sponge. Raised, repeated lenses look like stickers glued onto the cake.
  - *Fix*: Make the slices flush with the cut face. Because a knife cut is flat, they can be baked into the wedge texture, which frees 240 triangles. Vary them as round, heart-shaped and partial sections in different sizes and directions, with a pale core and a red rim.
- **F04 [S3]** — `Sponge and cream borders on the cut face; Macro 2`
  - *Observed*: The borders between sponge and cream break into small stair steps, and the sponge pores look like outlined pebbles.
  - *Impact*: Pixelation and a cartoon-like crumb are visible at close range, although the layers read well at normal distance.
  - *Fix*: Align the cut-face UV islands with the layer direction or raise their texel density, and reduce the size and outline contrast of the pores.
- **F05 [S3]** — `CakeFork placement; top view, Macro 3`
  - *Observed*: The fork bridges the plate about 60 mm in front of the centre. On its centre line, the tines pass the rim by about 3 mm and the handle by about 5 mm.
  - *Impact*: The fork looks precariously balanced on the edge of the plate.
  - *Fix*: Move the fork 10-15 mm towards the centre so that both ends stay over the plate, or rest the tines in the well with the handle over the rim.
- **F06 [S3]** — `WholeStrawberry outline and plate rim; Macro 1, Macro 3`
  - *Observed*: Both outlines show slight straight segments at close range.
  - *Impact*: Minor, because the berry is naturally irregular and the plate corners are shallow.
  - *Fix*: Add radial segments to the berry or the rim if triangles are left after F02 and F03.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=4`
- **Blind Identification**: Slice of Japanese strawberry shortcake on a white plate: three sponge layers with cream and sliced strawberries between them, a whole strawberry with its leaves on top, piped cream beside it, and a metal cake fork across the front of the plate. Object and use were clear at once.
- **Summary**: All round 1 S1 and S2 defects are fixed: LOD1 keeps a round plate and clean shading, the cream reads as piped cream, and the strawberry sections are flush with the cut faces. The slice is recognisable, stable and correctly seated, and only four optional S3 items remain.

### Structural Review

- **fastening**: PASS - Food and tableware need no fasteners. The rosettes are seated in the cake top and the berry is pressed into the cream.
- **load_path**: PASS - Berry, cream and cake bear on the plate well, and the plate bears on its foot ring. The fork bridges the front of the plate and bears on the rim slope.
- **stability**: PASS - The centre of mass is within 1 mm of the plate axis at z = 18.9 mm, with a 54.2 mm margin.
- **material_grain_direction**: N/A - Sponge, cream, fruit, porcelain and steel have no directional grain.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | PorcelainPlate | PASS |
| P02 | CakeWedge | PASS |
| P03 | Strawberry sections on the cut faces, now part of CakeWedge (round 1 F03) | PASS |
| P04 | PipedRosettes (round 1 F02) | PASS |
| P05 | WholeStrawberry and StrawberryCalyx | PASS |
| P06 | CakeFork | PASS |
| P07 | FBX, LOD1 and GLB re-imports (round 1 F01) | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Plate foot ring <-> ground | grounding | PASS | min_z is 0.00 mm, and both sections show the foot ring on the ground at each side. |
| J02 | CakeWedge <-> plate well | resting contact | PASS | The cake base is at z = 6.6 mm. Both sections and Macro 3 show it meeting the well with no gap. |
| J03 | Strawberry sections <-> cut faces of the cake | flush knife cut | PASS | The separate slice part is gone and the sections are baked into the wedge texture, so they are flush. The side-view outlines no longer show bumps. |
| J04 | PipedRosettes <-> cake top | seating | PASS | The rosette base at z = 60.6 mm sits 0.8 mm into the cake top at 61.4 mm. |
| J05 | WholeStrawberry <-> centre rosette | pressed seating | PASS | Both sections show the berry pressed into the cream, and Macro 1 shows no gap. |
| J06 | StrawberryCalyx <-> WholeStrawberry | attachment | PASS | The calyx starts 4.5 mm below the top of the berry, and its leaves spread from the crown. |
| J07 | CakeFork <-> plate rim | resting contact | PASS | The fork now lies 48 mm in front of the plate centre. On its centre line the tines end 5.5 mm and the handle 3.5 mm inside the rim; the front tine tip is about level with the rim edge. Macro 3 shows the front tine lying along the rim slope with no clear gap. |

### Findings

- **F01 [S3]** — `Two small cream dollops, 04_closeup_joints.png Macro 1 and hero view`
  - *Observed*: Round 1 F02 is resolved: the cream now has rounded lobes, soft ridges and peaks. The two small dollops still have nearly straight sides that meet the base at a hard corner, and their ridges barely twist.
  - *Impact*: From the hero camera they look a little like plain cones, but they still read as piped cream.
  - *Fix*: Optional: add one ring near the base so that the sides bulge before they taper, and increase the twist towards the peak.
- **F02 [S3]** — `Whole strawberry, 04_closeup_joints.png Macro 1; plate rim, Macro 3`
  - *Observed*: Both outlines still show short straight segments at close range (round 1 F06, unchanged).
  - *Impact*: Minor: both look round in the hero view and in the multiview sheet.
  - *Fix*: Optional: add radial segments to the plate rim first. The model already uses 1,984 of 2,000 triangles, so take them from the cut faces of the cake, which look flat but are still subdivided in the wireframe view.
- **F03 [S3]** — `Fork tines, 04_closeup_joints.png Macro 3`
  - *Observed*: The three tines end in square, blunt faces.
  - *Impact*: The tips look cut off at close range. A cake fork normally tapers to rounded points.
  - *Fix*: Optional: narrow the last 3-4 mm of each tine towards its tip.
- **F04 [S3]** — `Sponge layers, 04_closeup_joints.png Macro 2`
  - *Observed*: The stepped borders and outlined pores from round 1 F04 are gone. The crumb is now faint: small dots on an almost even tone.
  - *Impact*: The sponge looks slightly flat at close range, although the layers are clear at normal distance.
  - *Fix*: Optional: add low-contrast tone variation and a few larger, irregular pores to the albedo and normal maps.
