# Independent Adversarial 3D Review — `dried-reed-ceramic-vase`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=3`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=4`, `S3=2`
- **Blind Identification**: A sand-coloured two-handled ceramic vase (amphora shape) with a bare reddish foot, holding dry leafy sprigs that look like eucalyptus and thin stems with small red-brown pods. Reads at once as dried-flower home decor. No reeds or plumes are visible.
- **Summary**: The vase is truly hollow and stands flat, and the stems reach the inner floor. It is rejected on four S2 findings: polygonal vase and handle outlines, blunt handle ends with no luting, a stair-stepped glaze line at the foot, and low-poly pods and leaves.

### Structural Review

- **fastening**: PASS - Handle ends overlap the vase wall in section, so they are seated. The poor finish of the joint is graded in F02.
- **load_path**: PASS - The vase is truly hollow with real wall and floor thickness, and the stems stand on the inner floor and lean on the lip.
- **stability**: PASS - Centre of mass at 149.8 mm height with a 42.6 mm stability margin, acceptable for a 520 mm arrangement.
- **material_grain_direction**: N/A - Ceramic body; stem streaks run lengthwise.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | vase_body | FAIL |
| P02 | handle_right | FAIL |
| P03 | handle_left | FAIL |
| P04 | stems (7) | PASS |
| P05 | leaves (14) | FAIL |
| P06 | seed_pods (8) | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | vase foot ring <-> ground | grounding | PASS | Foot reaches z 0.0 mm with an even contact line in Macro 1. |
| J02 | handle upper ends <-> neck | luting | FAIL | Ends merge with the neck wall in the Y=0 section, but finish as blunt cut ends with no luting. See F02. |
| J03 | handle lower ends <-> shoulder | luting | FAIL | Overlap with the wall is visible in the Y=0 section, but the ends stand proud with a dark ring. See F02. |
| J04 | stems <-> vase inner floor | resting contact | PASS | Stems run down through the cavity to the floor (lowest point z 12.7 mm) in both sections. |
| J05 | stems <-> lip | leaning contact | PASS | Outer stems lean on the inner lip in Macro 3. |
| J06 | leaves <-> stems | attachment | PASS | Leaf bases touch their stems in Macro 4; none float. |
| J07 | seed_pods <-> stems | attachment | PASS | Pods sit on stem tips or sides in Macros 3 and 4. |

### Findings

- **F01 [S2]** — `vase_body profile and both handles; 01_hero_blind, Front and Left views, Macro 2`
  - *Observed*: The shoulder, lower belly and handle arcs are made of long straight segments. Corners show on the lower body outline in the hero and Front views and along the whole handle arc in Macro 2. The wireframe has rings packed tightly at the neck but spaced widely on the belly.
  - *Impact*: A thrown vase is defined by one smooth curve. Here the main silhouette is visibly polygonal.
  - *Fix*: Re-space the existing body rings by curvature, moving 3 to 4 rings from the neck to the shoulder and lower belly, and give each handle arc about 16 segments. The prop is at 1990 of 2000 triangles; if the smoother outline does not fit, request the medium tier instead of cutting the silhouette.
- **F02 [S2]** — `handle_left and handle_right ends; 01_hero_blind, Macro 2, Macro 3`
  - *Observed*: The handle ends meet the vase as blunt cut ends with a hard edge and a dark ring around them. In the hero view the right handle looks like a pipe pressed against the vase. The section shows that the ends do overlap the wall, but there is no smeared clay, pad or fillet on the outside.
  - *Impact*: The joint reads as glued-on tubing instead of luted stoneware, and it is visible from the main viewing angle.
  - *Fix*: Flare the last 8 to 10 mm of each end into a thin pad that follows the wall curve and ends flush with it, with one extra ring for a soft fillet. Re-bake occlusion and confirm in the hero view that the dark ring is gone.
- **F03 [S2]** — `glaze line above the foot ring; Macro 1`
  - *Observed*: The border between the sand glaze and the bare red clay breaks into blocky stair-steps, with square notches at the front and a patch climbing the wall on the left.
  - *Impact*: With this strong colour contrast it reads as a low-resolution texture error on an otherwise clean ceramic piece.
  - *Fix*: Place an edge loop exactly at the glaze line and assign the clay colour by face or by a separate UV island, so the border follows the geometry.
- **F04 [S2]** — `seed_pods and leaves; Macro 3 and Macro 4`
  - *Observed*: The 8 pods are 20-triangle polyhedra with hard diamond outlines. The 14 leaves are 16-triangle lozenges with straight edges and no midrib, and their surface shows a regular woven dot grid like fabric.
  - *Impact*: The dried plants fill the upper half of the prop. Up close they read as low-poly gems and cut felt, not seed pods and eucalyptus.
  - *Fix*: Give the pods a rounded body with a small tip or calyx (about 40 triangles each). Give the leaves a curved outline of 10 to 12 points and a raised midrib, and replace the grid pattern with fine veins.
- **F05 [S3]** — `prop id compared with the visible content and meta.json`
  - *Observed*: The id says dried-reed, but there are no reeds. The metadata names and description correctly say eucalyptus and seed-pod stems.
  - *Impact*: Anyone looking for reeds by id gets a different plant. Geometry is not affected.
  - *Fix*: Add one or two reed plumes, or change the id if the library allows it.
- **F06 [S3]** — `vase_body surface; Macro 2 and all beauty views`
  - *Observed*: The glaze is an almost uniform beige with no speckle, throwing rings or tonal variation.
  - *Impact*: It reads as matte ceramic but looks plain at close range.
  - *Fix*: Add fine speckle and very faint horizontal throwing rings in the albedo and normal maps.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=3`
- **Blind Identification**: A sand-coloured ceramic vase with two loop handles, a narrow neck and a bare reddish foot. It holds thin dry stems with grey-green leaves that look like eucalyptus, and stems with small red-brown seed pods. It reads at once as dried-branch home decor. No reeds are visible.
- **Summary**: PASS: all four S2 findings from round 1 are fixed - the body and handles read as smooth curves, the handle ends blend into the wall, the glaze line follows the foot ring cleanly, and the pods and leaves now have tips, curved outlines and veins. The vase is truly hollow, stands flat and matches in FBX, LOD1 and GLB; three optional S3 notes remain.

### Structural Review

- **fastening**: PASS - Both handle ends overlap the vase wall in the Y=0 section and spread into pads, so they read as luted clay.
- **load_path**: PASS - The vase is hollow with a real wall and floor. The stems stand on the inner floor and lean on the lip. The wall is thicker at the belly than at the neck, which cannot be seen from outside.
- **stability**: PASS - Centre of mass at 148.9 mm height with a 42.7 mm stability margin, acceptable for a 520 mm arrangement.
- **material_grain_direction**: N/A - Ceramic body. Stem streaks run lengthwise and leaf veins branch from the midrib.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | vase_body | PASS |
| P02 | handle_right | PASS |
| P03 | handle_left | PASS |
| P04 | stems (7) | PASS |
| P05 | leaves (14) | PASS |
| P06 | seed_pods (8) | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | vase foot ring <-> ground | grounding | PASS | The lowest point is z 0.0 mm and the contact line in Macro 1 is even. |
| J02 | handle upper ends <-> neck | luting | PASS | Both ends run smoothly into the neck in Macros 2 and 3. The blunt cut end and dark ring from round 1 are gone. |
| J03 | handle lower ends <-> shoulder | luting | PASS | The end spreads into a pad on the shoulder in Macro 2 and merges with the wall in the Y=0 section. The handle part is now 25 mm wide in Y, much wider than the tube itself. |
| J04 | stems <-> vase inner floor | resting contact | PASS | Stems reach the floor (lowest point z 12.7 mm) in both sections. They cross near the vase axis at mid-height. The section is too small to show whether any of them overlap there, and the spot is hidden inside the vase. |
| J05 | stems <-> lip | leaning contact | PASS | The outer stems lean on the inner edge of the lip in Macro 3. |
| J06 | leaves <-> stems | attachment | PASS | Leaf bases touch their stems in Macro 4, and no leaf floats in the hero or side views. |
| J07 | seed_pods <-> stems | attachment | PASS | Pods sit on stem tips or sides in Macros 3 and 4. |

### Findings

- **F01 [S3]** — `handle arcs in Macro 2; seed_pods and stems in Macro 3; leaves and seed_pods in Macro 4`
  - *Observed*: This is what remains of round 1 F01 and F04. At macro range the handle outline still shows slight corners about every 8 mm, the pods (60 triangles each) have angular outlines, the leaf edges are short straight segments, and the stems look flat-sided with small kinks. In the hero and side views the vase and handles read as smooth curves, and only the pods still look slightly angular.
  - *Impact*: Someone holding the vase very close can notice low-poly edges. Shape and purpose stay clear at normal distance, so this does not block acceptance.
  - *Fix*: Optional: remove some inner-wall rings below the neck, where they cannot be seen, and spend those triangles on rounder pods (about 8 sides) and a few more handle segments. The prop is at 4896 of 5000 triangles, so this has to be a trade.
- **F02 [S3]** — `prop id compared with the visible content and meta.json`
  - *Observed*: The id says dried-reed, but the prop still contains no reeds. The descriptions in meta.json correctly say eucalyptus and seed-pod stems.
  - *Impact*: Anyone looking for reeds by id gets a different plant. Geometry is not affected.
  - *Fix*: Add one or two reed plumes, or change the id if the library allows it.
- **F03 [S3]** — `vase_body surface; Macros 1 and 2 and all beauty views`
  - *Observed*: The glaze is still an almost even beige with only faint mottling. No speckle or throwing rings are visible.
  - *Impact*: It reads as matte ceramic but looks plain at close range.
  - *Fix*: Add fine speckle and very faint horizontal throwing rings to the albedo and normal maps.
