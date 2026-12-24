# Independent Adversarial 3D Review — `japanese-wind-chime-furin`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=5`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=4`
- **Blind Identification**: A tabletop Japanese wind chime (furin): a clear glass dome bell hanging on a red cord from a brass hook on an L-shaped wooden stand, with a pale blue paper strip (tanzaku) below and a dark round inset on a square wooden base. The purpose was obvious at once. The glass bell is the faintest element in the image, and the function of the dark disc was unclear.
- **Summary**: REJECT: the stand joinery and the full cord path from hook to tanzaku are sound, but the glass bell has a visibly polygonal outline and the knots read as faceted beads (two S2). Re-spend triangles on the bell profile and reshape the exposed knots within the 5000-triangle budget, then re-render Macros 2, 3 and 4.

### Structural Review

- **fastening**: PASS - Wedged and pegged tenon, screw-in hook with ferrule, stopper knots and a brass eyelet. No joint is merely surface-glued.
- **load_path**: PASS - Strip, clapper and bell hang from knots on one continuous cord to the hook, arm, pegged tenon, post and plinth. Both ends of every cord were traced.
- **stability**: PASS - Centre of mass 9.5 mm off centre at z=0.147 m, reported margin 0.0705 m.
- **material_grain_direction**: PASS - Grain follows the length of the post, arm and plinth, and ring lines continue onto the plinth end face.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | cedar_plinth | PASS |
| P02 | slate_weight | PASS |
| P03 | cedar_post | PASS |
| P04 | cedar_arm | PASS |
| P05 | tenon_wedge and draw_peg | PASS |
| P06 | hook_ferrule and brass_hook | PASS |
| P07 | cord_main, cord_loop_hook and cord_loop_strip | PASS |
| P08 | knot_hook, knot_crown, knot_bead and knot_strip (see F02) | FAIL |
| P09 | glass_bell (see F01) | FAIL |
| P10 | glass_clapper | PASS |
| P11 | strip_eyelet and washi_tanzaku | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | cedar_plinth <-> ground | grounding | PASS | Bounding box starts at z=0.000 and the underside view shows a flat bottom. |
| J02 | cedar_post <-> cedar_plinth | mortise | PASS | Post starts at z=0.0095, 14.5 mm deep in the 24 mm plinth. No gap is visible in Macro 1. |
| J03 | cedar_post <-> cedar_arm | wedged and pegged through tenon | PASS | Post top z=0.419 passes the arm top at 0.4175, the wedge reaches 0.420, and the peg stands proud on both faces of the arm. |
| J04 | slate_weight <-> cedar_plinth | inlay | PASS | Stone is set 10 mm deep and 1.6 mm proud, with no visible gap or z-fighting. Its volume is dark instead of orange in both sections, see F03. |
| J05 | brass_hook <-> hook_ferrule / cedar_arm | screw-in fastener | PASS | Hook shank runs through the ferrule to z=0.409, 9 mm inside the arm. |
| J06 | cord_loop_hook <-> brass_hook | hanging loop | PASS | The loop passes over the low point of the hook and closes at knot_hook in Macro 2. |
| J07 | cord_main / knot_crown <-> glass_bell crown | knot bearing under a real hole | PASS | The bell mesh has a real through-hole (828 vertices and 1656 triangles give Euler characteristic 0). The knot sits directly under the crown and carries the bell. |
| J08 | cord_main / knot_bead <-> glass_clapper | threaded bead on stopper knot | PASS | The clapper also has a real bore. Knot top z=0.2943 supports the clapper bottom at z=0.2941. |
| J09 | cord_loop_strip <-> strip_eyelet | threaded loop | PASS | Front and back strands and a real eyelet opening are visible in Macro 4. |
| J10 | strip_eyelet <-> washi_tanzaku | grommet | PASS | The 2.4 mm thick eyelet stands proud of the strip on both sides, and the strip has a real hole. |

### Findings

- **F01 [S2]** — `glass_bell profile from shoulder to rim: both sides of Macro 3`
  - *Observed*: The bell outline is a visible polygon. Straight chords of roughly 80-100 px, about 11-13 mm using the 77 mm bell width as scale, meet at clear corners on the shoulder, the widest point and the lower curve, and the inner wall line repeats them. The 828 vertices are consistent with 36 sides x 23 profile points, which leaves only about 11 points for the outer curve.
  - *Impact*: The blown-glass dome is the main subject and is normally viewed from less than half a metre. Edge highlights emphasise each corner, so it reads as low-poly plastic instead of blown glass.
  - *Fix*: Raise the outer profile to about 16-18 points, spaced by turn angle and concentrated on the shoulder and lower curve. The inner wall can stay near 11 points. Keep the crown hole and real wall thickness. The model is at 4924 of 5000 triangles, so recover the cost from washi_tanzaku (288), brass_hook (428), strip_eyelet (192), draw_peg (124) and hidden faces of slate_weight.
- **F02 [S2]** — `knot_hook in Macro 2, knot_strip in Macro 4, knot_crown and knot_bead in Macro 3`
  - *Observed*: Each knot is two stacked, hard-cornered beads with a roughly octagonal outline and visible facets. There are no cord wraps, crossings or tails.
  - *Impact*: The red knots are the strongest colour accent and mark the points that carry the weight. They read as plastic beads on a tube, so the tied silk cord is not believable at close range.
  - *Fix*: Reshape the two exposed knots (knot_hook and knot_strip) as two or three rounded, slightly tilted wraps of the same 1.6 mm cord with one crossing strand and a short tail. This can stay near the current 164 triangles each if the rings follow the wraps. Simplify the two knots seen through the glass, but round their outline.
- **F03 [S3]** — `slate_weight in cedar_plinth: both section panels, Macro 1 and hero`
  - *Observed*: The volume of the stone is dark instead of orange in both sections. The plinth has only 56 vertices and 108 triangles, which matches a plain bevelled block without a pocket, so the stone most likely overlaps solid wood. From outside it is a flat grey circle with a thin edge that looks a little like a rubber pad.
  - *Impact*: No gap or z-fighting is visible, so this does not block acceptance, but the evidence does not prove the inlay described in the metadata.
  - *Fix*: Cut a real pocket about 10 mm deep with a 0.3-0.5 mm shadow gap, give the stone a slightly larger chamfer and some natural surface variation, and re-render the section.
- **F04 [S3]** — `cedar_arm side in Macro 2, cedar_post edge and plinth top in Macro 1, plinth in the Back view`
  - *Observed*: Dark brown islands with hard, slightly pixelated borders look like peeling stain instead of cedar figure. The plinth top is ribbed strongly enough to resemble corrugated board.
  - *Impact*: The parts still read as wood, but the surface looks procedural at close range.
  - *Fix*: Turn the hard ring threshold into a gradient, reduce the normal strength on the plinth by about half, and use finer ring spacing.
- **F05 [S3]** — `glass_bell: hero compared with 06_export_reimport_compare.png`
  - *Observed*: FBX and LOD1 show a smooth pale-aqua translucent bell, while the hero and GLB show nearly colourless glass with grainy sparkle. In the hero the bell almost disappears against the background and the aqua tint is hard to see.
  - *Impact*: Shape and openings match in every export, so parity is not broken, but the main subject has the weakest contrast and its look depends on the file format.
  - *Fix*: Strengthen the aqua tint slightly and match the tint and opacity between formats. A simple painted motif, as on traditional Edo furin, would also make the bell easier to read.
- **F06 [S3]** — `LOD1 in metrics.json`
  - *Observed*: LOD1 has 4114 triangles, about 84 percent of the 4924 in LOD0. Its openings and supports are intact.
  - *Impact*: LOD1 is visually safe but saves little rendering cost.
  - *Fix*: Reduce the cord loops, hook, eyelet and knots further in LOD1 while keeping the bell opening and the cord path.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=5`
- **Blind Identification**: A tabletop Japanese wind chime (furin): a clear glass dome hanging on a red cord from a small brass hook on an L-shaped wooden stand, with a pale blue paper strip (tanzaku) below and a dark round disc set into the square wooden base. The purpose was obvious at once. The glass bell is easy to find but low in contrast, and the job of the dark disc was unclear.
- **Summary**: PASS: both S2 findings from round 1 are fixed - the glass bell now has a smooth dome outline, and the two exposed knots are wrapped cord with a crossing strand and a short tail. The joinery, the cord path from hook to tanzaku and all three exports are sound; five optional S3 notes remain.

### Structural Review

- **fastening**: PASS - Wedged and pegged tenon, screw-in hook with ferrule, tied knots and a brass eyelet. No joint is merely surface-glued.
- **load_path**: PASS - Strip, clapper and bell hang from knots on one cord that runs to the hook, arm, pegged tenon, post and plinth. Both ends of every cord were traced.
- **stability**: PASS - Centre of mass 9.5 mm off centre at z=0.148 m, reported margin 0.0706 m.
- **material_grain_direction**: PASS - Grain follows the length of the post and arm, and ring lines on the plinth top continue onto its end face.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | cedar_plinth | PASS |
| P02 | slate_weight | PASS |
| P03 | cedar_post | PASS |
| P04 | cedar_arm | PASS |
| P05 | tenon_wedge and draw_peg | PASS |
| P06 | hook_ferrule and brass_hook | PASS |
| P07 | cord_main, cord_loop_hook and cord_loop_strip | PASS |
| P08 | knot_hook, knot_crown, knot_bead and knot_strip | PASS |
| P09 | glass_bell | PASS |
| P10 | glass_clapper | PASS |
| P11 | strip_eyelet and washi_tanzaku | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | cedar_plinth <-> ground | grounding | PASS | Bounding box starts at z=0.000 and the underside view shows a flat bottom. |
| J02 | cedar_post <-> cedar_plinth | mortise | PASS | Post starts at z=0.0095, 14.5 mm deep in the 24 mm plinth. No gap is visible in Macro 1. |
| J03 | cedar_post <-> cedar_arm | wedged and pegged through tenon | PASS | Post top z=0.419 passes the arm top at 0.4175, the wedge reaches 0.420, and the peg stands 0.8 mm proud on both faces of the arm. |
| J04 | slate_weight <-> cedar_plinth | inlay | PASS | Stone is set 10 mm deep and 1.6 mm proud, with no visible gap or z-fighting. The section does not show a real pocket, see F01. |
| J05 | brass_hook <-> hook_ferrule / cedar_arm | screw-in fastener | PASS | Hook shank runs through the ferrule to z=0.409, 9 mm inside the arm. |
| J06 | cord_loop_hook <-> brass_hook | hanging loop | PASS | The loop passes over the low point of the hook and closes at knot_hook in Macro 2. |
| J07 | cord_main / knot_crown <-> glass_bell crown | knot bearing under a real hole | PASS | The bell mesh has a real through-hole (1098 vertices and 2196 triangles give Euler characteristic 0). The knot top at z=0.3512 sits directly under the crown and carries the bell. |
| J08 | cord_main / knot_bead <-> glass_clapper | threaded bead on stopper knot | PASS | The clapper also has a real bore. Knot top z=0.2945 supports the clapper bottom at z=0.2941. |
| J09 | cord_loop_strip <-> strip_eyelet | threaded loop | PASS | In Macro 4 the front strand enters the open eyelet ring and the back strand shows behind the strip. |
| J10 | strip_eyelet <-> washi_tanzaku | grommet | PASS | The 2.4 mm thick eyelet sits around a real hole in the strip. |

### Findings

- **F01 [S3]** — `slate_weight in cedar_plinth: both section panels, Macro 1 and hero`
  - *Observed*: The cut area of the stone is still dark instead of orange, and in the second panel it is broken up by orange wedges. The plinth still has 56 vertices and 108 triangles, which fits a plain bevelled block without a pocket, so the stone most likely overlaps solid wood. From outside it is a flat grey disc that looks a little like a rubber pad.
  - *Impact*: No gap or z-fighting is visible, so this does not block acceptance, but the evidence does not prove the inlay described in the metadata.
  - *Fix*: Cut a real pocket about 10 mm deep with a 0.3-0.5 mm shadow gap, give the stone some natural surface variation, and re-render the section.
- **F02 [S3]** — `cedar_plinth top and end face in Macro 1 and hero; cedar_arm side in hero; cedar_post edge in Macro 1; plinth in the Back view`
  - *Observed*: The plinth is still ribbed strongly enough to resemble corrugated board. Dark brown patches with ragged, hard borders remain on the arm, the post edge and the back of the plinth.
  - *Impact*: The parts read as wood, but the surface looks procedural at close range.
  - *Fix*: Reduce the normal strength on the plinth by about half, use finer ring spacing, and turn the hard dark threshold into a gradient.
- **F03 [S3]** — `glass_bell: hero compared with 06_export_reimport_compare.png, and the names in meta.json`
  - *Observed*: FBX and LOD1 show a pale aqua bell, while the hero and GLB show almost colourless glass. The bell is plain, although the name calls it an Edo furin, a style known for painted glass.
  - *Impact*: Shape and openings match in every export, so parity is not broken, but the main subject has the weakest contrast and its colour depends on the file format.
  - *Fix*: Match tint and opacity between formats and strengthen the aqua slightly. Add a simple painted motif, or remove Edo from the name.
- **F04 [S3]** — `brass_hook in Macro 2 and strip_eyelet in Macro 4`
  - *Observed*: The bend of the hook and the rim of the eyelet show short straight segments and broken highlights at macro range. The hook went from 428 to 316 triangles and the eyelet from 192 to 160 since round 1.
  - *Impact*: The parts are only about 14 mm and 8 mm wide, so the facets are not noticeable at normal viewing distance.
  - *Fix*: Optional: if triangles become free, add a few rings to the bend of the hook. The model is at 4992 of 5000 triangles.
- **F05 [S3]** — `LOD1 in metrics.json`
  - *Observed*: LOD1 has 4266 triangles, about 85 percent of the 4992 in LOD0. Its openings and supports are intact.
  - *Impact*: LOD1 is visually safe but saves little rendering cost.
  - *Fix*: Reduce the cord loops, hook, eyelet and knots further in LOD1 while keeping the bell opening and the cord path.
