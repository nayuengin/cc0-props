# Independent Adversarial 3D Review — `nordic-dining-table`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=4`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=1`, `S2=3`, `S3=2`
- **Blind Identification**: Before reading metadata I saw a rectangular Scandinavian / mid-century dining table in oak, sized for about four people, with a recessed apron, splayed tapered legs, brass ferrules and small levelling feet. Object and purpose were clear at once. A hard black vertical line at the near apron corner was also noticeable at this distance.
- **Summary**: REJECT: the table is immediately recognisable and its brace, button and leveller construction is sound, but a hard black strip on the apron mitre is an S1 defect visible at hero distance. Three S2 issues also block acceptance: blurred oak at close range, mis-scaled grain on the front board, and dark texture streaks in LOD1.

### Structural Review

- **fastening**: PASS - Steel corner braces take two hex bolts into each leg post and one screw per flange into the rails; six screwed buttons hold the top. The mitre fails on appearance (F01).
- **load_path**: PASS - Top rests on the rails and leg posts at z 0.712, the leg shoulder bears on the rail underside, the leg seats in the ferrule, and the nut and pad carry load to the floor. Ferrule and leveller were judged from metrics and Macro 3 because the section misses them (F06).
- **stability**: PASS - Grounded at z 0, centre of mass central in plan at 0.675 m height, stability margin 0.386 m.
- **material_grain_direction**: PASS - Grain follows the length of the boards, rails and legs. The grain scale mismatch on board_0 is F03.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Tabletop boards (board_0 to board_5) | FAIL |
| P02 | Apron rails (2 long, 2 short) | FAIL |
| P03 | Centre rail | PASS |
| P04 | Legs with posts (4) | FAIL |
| P05 | Brass ferrules (4) | PASS |
| P06 | Levelling feet: pad, stem, nut (4 sets) | PASS |
| P07 | Steel corner braces (4) | PASS |
| P08 | Leg bolts and brace screws | PASS |
| P09 | Tabletop buttons and screws (6 sets) | PASS |
| P10 | LOD1 export | FAIL |
| P11 | FBX and GLB exports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Foot pads <-> floor | grounding | PASS | Pad z-min is 0.000 on all four feet; Macro 3 shows full contact. |
| J02 | Leveller stem and nut <-> ferrule | fastener | PASS | Nut top is flush with the ferrule underside at z 0.0215, so load is carried. The stem itself enters only 1.0 mm (F06). |
| J03 | Leg end <-> ferrule | socket | PASS | Leg runs 15 mm into the ferrule (leg z-min 0.045, ferrule top 0.060), with a visible lip in Macro 3. |
| J04 | Leg shoulder <-> apron underside | shoulder bearing | PASS | Shoulder closes against the rail underside in Macro 2 with no visible gap. |
| J05 | Leg post <-> corner brace | fastener | PASS | Two hex bolts pass through the plate into the post; the post reaches the tabletop underside at z 0.712. |
| J06 | Corner brace <-> apron rails | fastener | PASS | Flanges sit flush on the rail inner faces, one screw each, 13 mm into a 24 mm rail with no break-out. |
| J07 | Long rail <-> short rail (mitre) | mitre | FAIL | Hard black strip about 1.8 mm wide on the outer arris (F01). |
| J08 | Centre rail <-> long rails | mortise | PASS | Rail ends run 14 mm into each long rail; continuous in the plan section. |
| J09 | Tabletop <-> apron (buttons) | fastener | PASS | Six buttons run 6 mm into the rails; screws go 8 mm into the 28 mm top and do not break through. |
| J10 | Board <-> board | edge joint | PASS | Boards share exact boundaries; Macro 4 shows a closed, fine seam groove. |

### Findings

- **F01 [S1]** — `Apron mitre, outer arris between long and short rails (hero, Macro 2, Macro 4)`
  - *Observed*: A hard-edged, uniformly black vertical strip runs down the front-right mitre and stops just short of the bottom edge. It is visible at hero distance, and a strip with the same flat dark value appears under the top in Macro 4. Metrics show both rails ending 1.3 mm short of the nominal corner (long rail x-max 0.6537 vs 0.655, short rail y-min -0.3287 vs -0.330), which leaves a strip about 1.8 mm wide. The evidence does not settle whether this is an open slot or a chamfer facet that baked black; the clay view at the same camera shows no obvious line, which points to the bake.
  - *Impact*: The main visible corner joint reads as an open gap or a painted black line instead of a closed wooden mitre. Either cause is a mandatory fix.
  - *Fix*: Extend the rails so their outer arrises meet at the full (+/-0.655, +/-0.330) corner, and soften the finished corner as one wood-coloured arris instead of bevelling each mitre edge separately. Re-bake albedo and AO with enough UV width and margin on that arris. Confirm in hero, Macro 2 and Macro 4 that no dark line remains, and check all four corners.
- **F02 [S2]** — `Oak on the tabletop, apron and legs at close range (Macro 1, Macro 2, Macro 4)`
  - *Observed*: Wood grain is smeared and stair-stepped in every macro view. A single 1024 px atlas covers the whole 1.5 x 0.85 m table, which by surface area gives about 2 mm per texel at best (reviewer estimate).
  - *Impact*: People sit close to a dining table, and at that range the oak reads as blurred noise instead of pores and growth rings. Detail is insufficient for close-up VRChat inspection.
  - *Fix*: Bring the tabletop and outer apron to about 1 mm per texel or finer. Either overlap UVs for the four legs, matching rails and repeated hardware and shrink the islands of hidden faces, or move to a 2048 px atlas. Re-render Macro 2 and Macro 4 to confirm.
- **F03 [S2]** — `board_0 (front tabletop board) against board_1 to board_5 (hero, top view, Macro 4)`
  - *Observed*: The front board carries broad, high-contrast wavy bands, while the other five boards share fine, nearly uniform streaks. The change is abrupt at the seam, roughly three to four times coarser by eye in Macro 4. Seams between the other boards are almost invisible in the hero and top views.
  - *Impact*: The largest and most visible surface reads as one fine-grained slab with a mis-scaled strip along the front, not as six related oak planks.
  - *Fix*: Use the same grain scale on all six boards, then give each board a small independent offset, tone and figure variation so the planks read as separate but matched.
- **F04 [S2]** — `LOD1 (06_export_reimport_compare.png, centre panel)`
  - *Observed*: Dark streaks run down the legs, most clearly on the front-right leg, and along the rear boards of the top. The FBX and GLB panels at the same camera do not show them. LOD1 shape, bounds and supports are preserved at 4766 triangles.
  - *Impact*: LOD1 does not match the authored material, so the table visibly changes when the LOD switches.
  - *Fix*: Rebuild LOD1 without collapsing across UV seams, which is the likely cause. Remove hidden fasteners and redundant leg rings first, and protect UV borders during any further decimation. Re-render the comparison and confirm that legs and top match LOD0.
- **F05 [S3]** — `Brass ferrule and foot pad outlines (Macro 3)`
  - *Observed*: The pad outline and the lower rim of the ferrule are visibly polygonal at macro range. Meanwhile, 14 small brace and button screws use 1960 of the 7852 triangles (25%).
  - *Impact*: Minor at normal viewing distance because the feet are small and at floor level.
  - *Fix*: Simplify the screws and spend the saved triangles on more radial segments for the pads and ferrules.
- **F06 [S3]** — `Leveller stem in the ferrule, and evidence coverage (05_cross_section.png, 03_clay_wire_sheet.png)`
  - *Observed*: The stem top (z 0.0225) enters the ferrule (underside z 0.0215) by only 1.0 mm. The leg section plane leaves the splayed legs at mid-height, so the ferrule and leveller are never shown cut. The normals view covers only faces visible from above.
  - *Impact*: Load still passes through the nut, so this is not a confirmed structural failure. Thread engagement is only nominal, and the ferrule interior and underside normals remain unproven.
  - *Fix*: Extend the stem at least 12 mm into the ferrule and leg. Add a section plane that contains one leg's splayed axis down to the pad, and an underside normals view.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=4`
- **Blind Identification**: The task prompt had already named the prop, so this was a recognisability check and not a true blind test. From the hero image alone I see a rectangular Scandinavian / mid-century dining table in oak for about four people, with a recessed apron, splayed tapered legs, brass ferrules and small levelling feet. Object and purpose are clear at once, and the black line at the near apron corner from round 1 is no longer visible.
- **Summary**: PASS: all four blocking findings from round 1 are resolved, with no black strip on the apron mitre, sharper oak on a 2048 px atlas, one grain scale across the six boards, and an LOD1 that matches LOD0 without dark streaks. No S0, S1 or S2 defect was found in the evidence, and the four S3 notes cover grain serration at macro range, a small LOD1 saving, missing section and underside normals views, and a single-box collider.

### Structural Review

- **fastening**: PASS - Steel corner braces take two hex bolts into each leg post and one screw per flange into the rails, and six screwed buttons hold the top. The apron mitre now closes cleanly.
- **load_path**: PASS - The top rests on the rails and leg posts at z 0.712, the leg shoulder bears on the rail underside at z 0.634, the leg seats in the ferrule, and the stem, nut and pad carry load to the floor. The ferrule and leveller were judged from metrics and Macro 3 because the section does not cut them (F03).
- **stability**: PASS - Grounded at z 0, centre of mass central in plan at 0.670 m height, stability margin 0.386 m.
- **material_grain_direction**: PASS - Grain follows the length of the boards, rails and legs. Prior F03 is fixed: all six boards share one grain scale in the hero and top views, with small tone differences between boards.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Tabletop (one solid with six board seams) | PASS |
| P02 | Apron rails (2 long, 2 short) | PASS |
| P03 | Centre rail | PASS |
| P04 | Legs with posts (4) | PASS |
| P05 | Brass ferrules (4) | PASS |
| P06 | Levelling feet: pad, stem, nut (4 sets) | PASS |
| P07 | Steel corner braces (4) | PASS |
| P08 | Leg bolts and brace screws | PASS |
| P09 | Tabletop buttons and screws (6 sets) | PASS |
| P10 | LOD1 export | PASS |
| P11 | FBX and GLB exports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Foot pads <-> floor | grounding | PASS | Pad z-min is 0.000 on all four feet; Macro 3 shows the pad sitting on the floor with a contact shadow. |
| J02 | Leveller stem and nut <-> ferrule | fastener | PASS | The stem now reaches z 0.052, which is 30.5 mm into the ferrule and 7 mm into the leg end (round 1: 1.0 mm into the ferrule). The nut top is flush with the ferrule underside at z 0.0215. |
| J03 | Leg end <-> ferrule | socket | PASS | Leg runs 15 mm into the ferrule (leg z-min 0.045, ferrule top 0.060); Macro 3 shows a closed rim around the wood. |
| J04 | Leg shoulder <-> apron underside | shoulder bearing | PASS | Shoulder closes against the rail underside in Macro 2; only a thin contact shadow is visible. |
| J05 | Leg post <-> corner brace | fastener | PASS | Two hex bolts pass through the plate into the post, which reaches the tabletop underside at z 0.712. |
| J06 | Corner brace <-> apron rails | fastener | PASS | Flanges sit flush on the rail inner faces, one screw each, 13 mm into a 24 mm rail with no break-out. |
| J07 | Long rail <-> short rail (mitre) | mitre | PASS | Prior F01 is fixed. The black strip is gone in the hero, Macro 2 and Macro 4, and the corner is a narrow wood-coloured arris. Rail extents (long x-max 0.6534, short y-min -0.3284) are consistent with both rails ending at one shared point, and the plan section is closed at all four corners. |
| J08 | Centre rail <-> long rails | mortise | PASS | Rail ends run 14 mm into each long rail and stop 10 mm short of the outer face; continuous in the plan section. |
| J09 | Tabletop <-> apron (buttons) | fastener | PASS | Six buttons run 6 mm into the rails; their screws go 8 mm into the 28 mm top and do not break through. |
| J10 | Board <-> board | edge joint | PASS | The top is now one solid mesh. The wireframe shows edges along all five seams, and in Macro 4 the nearest seam reads as a thin darker line along the grain with no gap. |

### Findings

- **F01 [S3]** — `Oak on the tabletop, apron and legs at macro range (Macro 1, Macro 2, Macro 4)`
  - *Observed*: Prior F02 no longer blocks. The atlas is now 2048 px, roughly 1.0 to 1.2 mm per texel (reviewer estimate from surface area), which meets the target of about 1 mm set in round 1. Growth rings now have defined edges where round 1 was smeared. At macro range the band edges are still serrated, and no oak pores can be made out.
  - *Impact*: Minor. The surface reads as wood in the hero and in every macro. The texel steps show only at macro range, where the grain looks closer to softwood than oak.
  - *Fix*: Optional: overlap the UVs of the four legs and shrink the islands of hidden faces to free atlas space for the top, and add short, fine pore marks along the grain.
- **F02 [S3]** — `LOD1 (06_export_reimport_compare.png, centre panel, and metrics.json)`
  - *Observed*: Prior F04 is fixed: the LOD1 panel shows no dark streaks and matches the FBX and GLB panels in shape, supports and material. LOD1 keeps 5778 of 7808 triangles, a saving of 26%, compared with 39% in round 1 (4766 of 7852).
  - *Impact*: The LOD switch should look right, but it gives little performance benefit.
  - *Fix*: Optional: reduce the rings on the legs and feet and remove any hidden hardware still present in LOD1, keeping UV borders protected.
- **F03 [S3]** — `Evidence coverage (03_clay_wire_sheet.png, 04_closeup_joints.png, 05_cross_section.png)`
  - *Observed*: The leg section plane still leaves the splayed legs at mid-height, so the ferrule and leveller are never shown cut. The normals view still covers only faces visible from above, and only one of the four outer mitres has a macro.
  - *Impact*: No defect is indicated: metrics report no boundary, non-manifold or degenerate geometry, and the underside render looks complete. The ferrule interior and the underside normals are still not proven by an image.
  - *Fix*: Optional: add a section plane that contains one leg's splayed axis down to the pad, and an underside normals view.
- **F04 [S3]** — `Collider (metrics.json: collider_triangles 12, collider_mode boxes)`
  - *Observed*: Twelve triangles is a single box, which cannot describe both the top and the four legs. The evidence does not show its extents.
  - *Impact*: Either the legs have no collision, or the space under the top is blocked for chairs and avatars.
  - *Fix*: Optional: use one box for the top and apron plus one per leg, or confirm that the single box covers only the top.
