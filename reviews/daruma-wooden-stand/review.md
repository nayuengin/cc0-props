# Independent Adversarial 3D Review — `daruma-wooden-stand`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=7`, `S3=3`
- **Blind Identification**: Recognised at once as a red Japanese daruma good-luck doll: recessed pale face, both pupils filled in, black brows and whiskers with gold accents, a gold character on the belly and gold side folds. It stands on a two-tier black plinth with cut corners and a gold band. Purpose read as a New Year or wish-making ornament. The belly character was foreshortened in this view and was only confirmed as 吉 in the front view.
- **Summary**: REJECT: recognition, structure, grounding, true recess geometry, normals and FBX/LOD1/GLB re-import all pass, but seven S2 quality defects remain. The blockers are the faceted body silhouette, notched pupils, angular face relief, box-primitive 吉 strokes, blotchy gilding, a featureless plastic-looking red shell, and a plinth whose corrugated pattern and hard corner seam do not read as black lacquer.

### Structural Review

- **fastening**: PASS - Relief parts are sunk into the face or belly, the face plate is held by the hood lip, and the inlay ring sits in the plinth waist. The figure rests by gravity, which is correct for a daruma.
- **load_path**: PASS - Body to a contact about 64 mm wide, to a solid plinth, to the floor. No unsupported part.
- **stability**: PASS - Grounded at min_z 0.0, centre of mass at (0, -7.2, 61.9) mm, stability margin 62.8 mm.
- **material_grain_direction**: PASS - Bands run along the plinth's long X axis on the top and cross the thickness on the X ends, which is a coherent solid-wood direction. Their scale, relief and corner break fail separately under F07.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Daruma body shell with rolled hood lip (F01, F03, F06) | FAIL |
| P02 | Recessed face plate and nose | PASS |
| P03 | Eye outline rings L/R (F02) | FAIL |
| P04 | Eye whites L/R (F02) | FAIL |
| P05 | Pupils L/R (F02) | FAIL |
| P06 | Brows L/R (F03) | FAIL |
| P07 | Brow gilt lines L/R (F03) | FAIL |
| P08 | Whiskers L/R (F03) | FAIL |
| P09 | Mouth (F03) | FAIL |
| P10 | Belly character 吉, seven strokes (F04, F05) | FAIL |
| P11 | Gilt belly folds L/R (F04, F05) | FAIL |
| P12 | Two-tier plinth with cut corners (F07) | FAIL |
| P13 | Gilt waist inlay ring | PASS |
| P14 | LOD1 re-import (optional note in F09) | PASS |
| P15 | Collider (metrics only: convex, 72 tris) | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | daruma_body <-> daruma_plinth | gravity seat | PASS | Body reaches 4.0 mm below the plinth top (z 26.0 vs 30.0 mm) over a contact about 64 mm wide, so there is no gap. The contact line itself is hidden by the belly in Macro 3. No socket is modelled, see F08. |
| J02 | daruma_face <-> daruma_body hood recess | inset | PASS | Real recess under a rolled lip, with the plate edge captured all round. 05 shows a dark enclosed wedge behind the plate that cannot be seen from outside. |
| J03 | daruma_eye_line L/R <-> daruma_face | embedded relief | PASS | Rings sit into the face with no visible gap in Macro 1. |
| J04 | daruma_eye_white L/R <-> daruma_eye_line L/R | embedded relief | PASS | Even black margin around both whites and no visible gap. |
| J05 | daruma_pupil L/R <-> daruma_eye_white L/R | embedded relief | FAIL | The two surfaces cut through each other at a shallow angle and leave a notched pupil outline, see F02. |
| J06 | daruma_brow L/R, daruma_whisker L/R, daruma_mouth <-> daruma_face | embedded relief | PASS | All seated with no visible gap. Outline quality fails separately under F03. |
| J07 | daruma_brow_gilt L/R <-> daruma_brow L/R | embedded relief | PASS | Gold strips follow the brow and stay attached along their length. |
| J08 | daruma_character_0 to _6 <-> daruma_body belly | embedded relief | PASS | No gap visible behind the strokes in Macro 2. Stroke shape fails separately under F04. |
| J09 | daruma_belly_fold L/R <-> daruma_body | embedded relief | PASS | Both folds follow the belly curve in the Left and Right views without lifting. |
| J10 | daruma_plinth_inlay <-> daruma_plinth waist | inlay in groove | PASS | Continuous ring in the waist on all visible sides. Thin gold flecks beside it in Macro 4 look like reflections, not breaks. |
| J11 | daruma_plinth <-> floor | grounding | PASS | min_z is 0.0 and the lower edge meets the floor evenly in Macro 4. |

### Findings

- **F01 [S2]** — `Body silhouette, mainly the crown / 01 hero, 02 Front, Back, Left and Right, 05, 06`
  - *Observed*: The outline is visibly polygonal in every side view. Crown flats are roughly 20 mm long on a 136 mm wide figure (about 40 px at 0.51 mm/px), and the same corners show in the hero, in the section outline and in all three re-imports. The body mesh is 394 vertices / 784 tris.
  - *Impact*: A daruma is read almost entirely from its plain rounded silhouette, so straight flats on the crown are noticeable at normal viewing distance. This is the visible-facets case on the most prominent curve of the prop.
  - *Fix*: Resample the body with more height rings (about 20 or more), spaced tighter over the crown and lower curve, until no straight flats are visible in the four side views. The asset is at 1,952 of 2,000 tris, so reallocate: the 128-tri face plate covers a hidden recess floor that already belongs to the body, so make that floor the visible face and drop the plate. If F01 to F04 still do not fit, request a higher budget tier.
- **F02 [S2]** — `Both eyes / 04 Macro 1`
  - *Observed*: Both pupils have a notched, gear-like outline (notches of roughly 0.5 mm) instead of a clean circle, and the black rings and whites are visibly many-sided polygons. Vertex counts (15 for the pupil, 21 for the white) are consistent with a 14-sided fan sunk at a shallow angle into a 20-sided fan.
  - *Impact*: The eyes are the focal point and the meaning of a daruma. A jagged pupil edge reads as a mesh intersection error as soon as the viewer comes close.
  - *Fix*: Build ring, white and pupil as one concentric stepped lathe with a shared segment count of 24 or more, so there are no independent surfaces to intersect. If they stay separate, match segment count and phase and keep the whole pupil rim at least 0.4 mm proud of the white.
- **F03 [S2]** — `Brows, brow gilt, whiskers, mouth and hood lip / 04 Macro 1, 02 Front`
  - *Observed*: Brow and whisker outlines consist of about 4 to 5 straight segments with hard corners, up to roughly 13 mm long. The mouth is an angular chevron. The hood lip is a polygon with straight runs of roughly 10 to 18 mm along its lower edge.
  - *Impact*: These shapes stand for fluid brush strokes and a moulded lip. In the focal area they read as cut cardboard, and the detail does not hold up at close range.
  - *Fix*: Use 10 to 12 path segments for each brow, gilt line and whisker with rounded, tapering tips, and 6 to 8 for the mouth. Add local loops at the hood lip so that no straight run exceeds about 5 mm.
- **F04 [S2]** — `Belly character 吉 and lower ends of the gilt folds / 04 Macro 2 and 3, 02 Left and Right`
  - *Observed*: Six of the seven strokes are plain boxes (daruma_character_1 to _6: 8 vertices and 12 tris each) with square, unbevelled ends. In the Left and Right views they stand off the belly as separate stepped blocks. The folds also end in a blunt square cut partway down the belly.
  - *Impact*: The lettering reads as stick-on bar stock instead of gilded brush lettering, which is a box-primitive look on a front-facing feature.
  - *Fix*: Rebuild 吉 as brush-style relief: about 4 path segments per stroke, flared entry and exit, crowned or 0.3 to 0.5 mm bevelled top edges, and a constant height of about 0.8 mm following the belly. Make 口 one closed outline instead of four overlapping boxes, and taper the lower fold tips to a point.
- **F05 [S2]** — `Gilding on the lower half of 吉 and the belly folds / 02 Front, 04 Macro 2 and 3`
  - *Observed*: In Macro 2 the upper strokes are flat, even yellow while the lower 口 is dark olive-brown with blotches. The fold in Macro 3 has the same dark blotches and pits. In the Front view the lower half of the character and the lower fold tips are speckled near-black.
  - *Impact*: The gilding looks like two different materials and reads as dirty or tarnished, which is wrong for a clean New Year charm. The pattern also has no wear cause, because the sheltered lower strokes look worst. Dark plinth reflections may contribute, but the speckle remains visible in the standard front view.
  - *Fix*: Use one clean gold for all relief: fully metallic, roughness around 0.35 to 0.45, with the albedo and roughness noise reduced until no dark speckle is visible. Limit any wear to proud edges. Re-render Front and Macro 2 and confirm that 士 and 口 match in tone.
- **F06 [S2]** — `Red body shell / 01 hero, 02 all side views, 04 Macro 2 and 3`
  - *Observed*: The red surface is completely even at macro distance, with no brush, paper or pigment variation. It is glossy enough to mirror the plinth as a hard-edged dark band around the lower body in all four side views.
  - *Impact*: The shell reads as moulded plastic or glazed ceramic. The metadata describes a papier-mache daruma, and nothing in the surface supports that.
  - *Fix*: Raise base roughness to about 0.35 to 0.45 with gentle variation from overlapping brush strokes, add a very shallow normal undulation for paper laps, and vary the vermilion slightly in value (about 4 to 6 percent). Keep it clean, with no grime.
- **F07 [S2]** — `Plinth top, X end faces and cut corner / 01 hero, 04 Macro 2, 3 and 4`
  - *Observed*: Broad wavy light and dark bands, a few millimetres wide, cover the plinth top and the end face and look like raised corrugation. In Macro 4 they stop dead at a vertical line where the cut corner meets the end face, on both slabs, leaving the corner and front face plain charcoal with cut-off blotches.
  - *Impact*: The plinth reads as shale or ribbed rubber instead of black lacquer on wood, and the hard break at the corner exposes the texture seam in a close view.
  - *Fix*: Replace the bands with a smooth near-black lacquer film: almost flat normals, roughness around 0.2 to 0.35, and at most faint fine pore lines along X. Map all faces, including the four cut corners, from one continuous projection so that nothing stops at the corner edge. Limit any rub-through to the proud bevels.
- **F08 [S3]** — `Body base to plinth top / 05 nose_belly_and_seat, 03 wireframe, metrics.json`
  - *Observed*: The body passes 4.0 mm through the plinth's top face (z 26.0 vs 30.0 mm). No socket loop is visible in the wireframe, and the centre section shows a dark lens at the overlap. Nothing is visible from outside.
  - *Impact*: The metadata says the figure is seated into the plinth, but the seat is an overlap of two solids and not modelled joinery. It is hidden, stable and free of gaps, so it does not block acceptance.
  - *Fix*: Either cut a shallow circular socket for the base, or flatten the base so that it rests on the plinth top with no more than about 0.3 mm of overlap.
- **F09 [S3]** — `LOD1 / metrics.json, 06`
  - *Observed*: LOD1 has 1,692 tris against 1,952 in LOD0, a 13 percent reduction. Shape, material and scale re-import intact and the face recess stays open.
  - *Impact*: It brings little rendering benefit at distance. Validity is not affected.
  - *Fix*: Aim for roughly half of LOD0 by simplifying the eye stack, relief strokes and plinth bevels while keeping the face recess open.
- **F10 [S3]** — `Body UVs / 03 UV0 Checker`
  - *Observed*: A sawtooth UV seam runs down the front-right flank from the hood to the base. Checker cells on the body show no severe stretch.
  - *Impact*: The seam is invisible on the current flat red, but it is likely to show once F06 adds paper or brush texture.
  - *Fix*: Move the seam to a straight edge loop on the back of the body when F06 is addressed.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T04:00:43.380081+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A red Daruma doll on a low dark square display stand with clipped corners and a gold stripe. The cream face has large painted eyes, arched brows and swept moustache strokes, and the red belly bears a gold character.
- **Summary**: The raised nose, recessed painted face, paired gold strokes and low clipped stand identify the Daruma from multiple angles. The dark marks beside the belly in the macro resolve into the beveled edges of the octagonal seat. Separate close views of the figure and stand support that reading. Main FBX and GLB contain 1,916 triangles each and the reduced FBX contains 1,340. Both shells are closed with outward winding and no self crossings. Both UV channels have positive triangle areas and no interior overlaps. I checked both quad diagonals and confirmed the reduced octagonal caps are planar and strictly convex in geometry and both UV sets.

### Structural Review

- **fastening**: The figure sits by gravity in a 2.3 mm deep recess. The flat contact patches lie wholly inside the seat at 27.7 mm, with no surface piercing the side bevel. The center section shows a solid plinth under the recess and a single continuous figure from belly to crown. No separate mechanical fixing is visible.
- **load_path**: The flat underside transmits weight over 972.23 square mm on the main figure and 748.10 square mm on the reduced one. The seat floor carries it through the solid narrow waist and lower step to a 19,798.86 square mm floor contact.
- **stability**: For uniform solids the figure projects 11.15 mm inside its own contact boundary at full detail and 5.95 mm inside at reduced detail. The whole assembly retains over 67.58 mm of margin. The 28-triangle stand proxy matches the floor polygon exactly. The 96-triangle upper proxy follows the rounded volume with a maximum sampled inward plane offset of 8.03 mm near the lower curve. Both are closed and convex.
- **material_grain_direction**: The dark finish subdues the wood pattern. Fine streaks follow the broad planes without conspicuous grain breaks at the stepped edges. The red coating has finer, irregular texture and the face marks follow the relief. The six 1,024-square texture maps match the embedded channels or their unpacked values. The metallic stripe remains continuous over all eight faces in both detail levels.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Red crown and back | PASS |
| P002 | Recessed cream face | PASS |
| P003 | Raised nose | PASS |
| P004 | Left eyebrow and eye | PASS |
| P005 | Right eyebrow and eye | PASS |
| P006 | Left moustache | PASS |
| P007 | Right moustache | PASS |
| P008 | Mouth | PASS |
| P009 | Gold belly character | PASS |
| P010 | Left gold flourishes | PASS |
| P011 | Right gold flourishes | PASS |
| P012 | Flattened figure foot | PASS |
| P013 | Octagonal seat floor | PASS |
| P014 | Seat bevel and top deck | PASS |
| P015 | Upper shoulder | PASS |
| P016 | Inset waist | PASS |
| P017 | Gold stripe | PASS |
| P018 | Lower shoulder and step | PASS |
| P019 | Floor bevel and underside | PASS |
| P020 | Stand collision hull | PASS |
| P021 | Figure collision hull | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Crown / back and lower body | continuous outer wall | PASS | A closed solid runs from the 173.717 mm crown through the rounded back to the foot. No inside faces show at the sides. |
| J002 | Red rim / cream face | recess | PASS | The lower lip projects to about Y = -64.09 mm. The inset face returns to about Y = -57.98 mm before the nose. The upper return closes cleanly. |
| J003 | Nose / face | modeled relief | PASS | The center section projects to Y = -61.99 mm near 115.6 mm height. Both oblique views show a continuous rise into the nose. |
| J004 | Left eyebrow and eye / cream face | paint registration | PASS | The arched gold accent, dark brow, pupil and single catchlight stay on the recessed face across both levels. |
| J005 | Left moustache / lower cheek | paint registration | PASS | The paired dark sweeps follow the cheek below the eye and taper without exposed background seams. |
| J006 | Left flourishes / red belly | paint registration | PASS | Both tapered strokes retain their gap and point toward the face without crossing the character. |
| J007 | Right eyebrow and eye / cream face | paint registration | PASS | The arched gold accent, dark brow, pupil and single catchlight stay on the recessed face across both levels. |
| J008 | Right moustache / lower cheek | paint registration | PASS | The paired dark sweeps follow the cheek below the eye and taper without exposed background seams. |
| J009 | Right flourishes / red belly | paint registration | PASS | Both tapered strokes retain their gap and point toward the face without crossing the character. |
| J010 | Mouth / lower face | paint registration | PASS | A single red arc sits under the nose and between the moustache tips. |
| J011 | Gold character / belly | paint registration | PASS | Both bars, vertical stem and the enclosed lower stroke remain clearly legible from the front and oblique angles. |
| J012 | Belly / figure foot | flattened bearing | PASS | The curved underside terminates in a finite planar patch on both levels. The underside normals face the seat. |
| J013 | Figure foot / seat floor | gravity contact | PASS | Identical minimum and floor heights of 27.7 mm. The contact patches fit completely inside the 4,084.25 square mm seat and remain at least 13.52 mm from its boundary. |
| J014 | Figure flank / seat rim | clearance | PASS | At deck height the figure radius is at most 31.84 mm on the main mesh and 31.70 mm on the reduced mesh. Even the narrower seat floor has an inradius of 35.11 mm. |
| J015 | Seat floor / deck | beveled transition | PASS | The floor rises via 28.9 mm to the 30 mm deck. The eight sloping facets account for the alternating highlights and dark edges around the figure. |
| J016 | Deck / upper shoulder | integral step | PASS | The flat top has vertical normals. A 3.2 mm bevel turns down to the upper wall and keeps the clipped corners intact. |
| J017 | Upper shoulder / waist | integral transition | PASS | The upper step contracts from 19.5 to 18 mm height into a continuous 5 mm tall inset waist. |
| J018 | Front gold stripe / inset waist | paint registration | PASS | The stripe spans about 2.4 mm vertically at this facet. At 15.5 mm height all 45 interior samples measured metallic 199 of 255 across both levels and both FBX diagonal choices. |
| J019 | Front right gold stripe / inset waist | paint registration | PASS | The stripe spans about 2.4 mm vertically at this facet. At 15.5 mm height all 45 interior samples measured metallic 199 of 255 across both levels and both FBX diagonal choices. |
| J020 | Right gold stripe / inset waist | paint registration | PASS | The stripe spans about 2.4 mm vertically at this facet. At 15.5 mm height all 45 interior samples measured metallic 199 of 255 across both levels and both FBX diagonal choices. |
| J021 | Rear right gold stripe / inset waist | paint registration | PASS | The stripe spans about 2.4 mm vertically at this facet. At 15.5 mm height all 45 interior samples measured metallic 199 of 255 across both levels and both FBX diagonal choices. |
| J022 | Rear gold stripe / inset waist | paint registration | PASS | The stripe spans about 2.4 mm vertically at this facet. At 15.5 mm height all 45 interior samples measured metallic 199 of 255 across both levels and both FBX diagonal choices. |
| J023 | Rear left gold stripe / inset waist | paint registration | PASS | The stripe spans about 2.4 mm vertically at this facet. At 15.5 mm height all 45 interior samples measured metallic 199 of 255 across both levels and both FBX diagonal choices. |
| J024 | Left gold stripe / inset waist | paint registration | PASS | The stripe spans about 2.4 mm vertically at this facet. At 15.5 mm height all 45 interior samples measured metallic 199 of 255 across both levels and both FBX diagonal choices. |
| J025 | Front left gold stripe / inset waist | paint registration | PASS | The stripe spans about 2.4 mm vertically at this facet. At 15.5 mm height all 45 interior samples measured metallic 199 of 255 across both levels and both FBX diagonal choices. |
| J026 | Waist / lower shoulder | integral transition | PASS | The waist widens below 13 mm height into the lower step. There is no disconnected spacer or hollow slot. |
| J027 | Lower step / floor bevel | edge break | PASS | The step reaches 152 by 140 mm above a 2 mm bevel returning to the 148 by 136 mm floor bounds. |
| J028 | Underside / floor | flat support | PASS | All eight clipped corners meet zero height. Bottom normals face directly downward and the center of volume projects well within the footprint. |
| J029 | Stand proxy / stand | outer support | PASS | The convex base spans 0 to 30 mm with the exact footprint and simplifies the shallow decorative steps. |
| J030 | Figure proxy / body | rounded envelope | PASS | The upper hull extends from 28 to 174 mm. It rounds over the shallow face recess and simplifies the belly. Its top is 0.283 mm above the visual crown. |
| J031 | Upper proxy / stand proxy | continuous collision | PASS | The two convex volumes overlap through the central seat from 28 to 30 mm without a gap between them. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

The eyes, calligraphy and gilded accents are painted on the continuous skin. The hood and recessed face meet along shared rings, and a clipped flat foot bears on a real inset seat in the lacquer stand.
