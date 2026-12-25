# Independent Adversarial 3D Review — `matcha-tea-whisk-set`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=7`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=3`, `S3=5`
- **Blind Identification**: A Japanese matcha-making set: a dark raku-style tea bowl holding green matcha, a bamboo chasen (whisk) standing tines-down on a celadon whisk stand, and a curved bamboo chashaku (tea scoop), all on a corner-cut black lacquer tray with a vermilion rim. Object and purpose were clear at first look, before meta.json was opened.
- **Summary**: REJECT: the set is recognizable at first look, grounded, stable and clean on re-import, with no S0 or S1 defects, but three S2 defects remain. The title whisk has no separate tines and a solid, dowel-like culm, and the tea line and bowl lip are visibly polygonal in close-up.

### Structural Review

- **fastening**: PASS - The culm and tines overlap by 6 mm under the thread band, and the whisk head slips over the stand. No load-bearing part is surface-glued.
- **load_path**: PASS - The bowl foot ring, stand foot and scoop all bear directly on the tray floor, and the stand shoulder carries the whisk. The tray sits flat on the ground.
- **stability**: PASS - min_z is 0.0 and the center of mass is inside the footprint with a 93 mm margin.
- **material_grain_direction**: FAIL - The cut end of the bamboo culm shows long-grain streaks instead of end grain (F03). The tray ribs also turn vertical on the short end wall (F04).

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | lacquer_tray | PASS |
| P02 | raku_chawan | FAIL |
| P03 | matcha | FAIL |
| P04 | kusenaoshi | PASS |
| P05 | chasen_tines | FAIL |
| P06 | chasen_culm | FAIL |
| P07 | chashaku | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | lacquer_tray <-> ground | grounding | PASS | min_z is 0.0, and Macro 4 shows the bottom edge sitting on the floor with a contact shadow. |
| J02 | raku_chawan <-> lacquer_tray | resting contact | PASS | Macro 2 shows the unglazed foot ring meeting the tray floor with no visible gap. The foot starts at z 5.6 mm, level with the other parts standing on the tray. |
| J03 | matcha <-> raku_chawan | liquid contained by the bowl wall | PASS | The section shows the tea running into the bowl wall with no gap. The quality of the outline is covered by F02. |
| J04 | kusenaoshi <-> lacquer_tray | resting contact | PASS | Macro 4 and the section show the foot seated on the tray floor (z min 5.6 mm). |
| J05 | chasen_tines <-> kusenaoshi | slip-over seat | PASS | The section shows the whisk head closing on the widest shoulder of the stand, with the stand peak (z 80 mm) inside the head. No stand surface breaks through the outside of the head. |
| J06 | chasen_tines <-> chasen_culm | continuous bamboo under the thread band | PASS | The culm starts at z 90 mm and the tines end at z 96 mm, so they overlap by 6 mm beneath the black band. No gap is visible. |
| J07 | chashaku <-> lacquer_tray | resting contact | PASS | The scoop starts at z 5.7 mm and its curled tip rises to 19.1 mm. Macro 2 shows a contact shadow under the bend. |

### Findings

- **F01 [S2]** — `chasen_tines - Macro 3 (chasen_seated_on_stand), clay panel, chasen section`
  - *Observed*: The whisk head is one closed, pleated bell. About 18 broad teeth are separated only by V notches roughly 4-7 mm deep at the hem of a 57 mm tall head. Above the notches the surface is continuous: the tine lines are streaks in the texture, and in clay the upper half is a smooth cone. The section shows a solid wall roughly 9-10 mm thick.
  - *Impact*: The whisk is the title object, and dozens of fine split tines are what identify it. Up close it reads as a straw skirt or carved tassel, and the untextured clay does not read as split bamboo at all.
  - *Fix*: Model 28-32 separate closed tines, each at most 3 mm wide and about 1 mm thick, with real gaps from the thread line to the tip and the last 3-5 mm curled inward. Place them around a darker inner cone that stands for the inner tines. If the budget cannot carry this, at minimum run the notches up half the head and double the tooth count. Recover triangles from hidden geometry: the bowl interior below the tea line, the 38 mm deep matcha plug, and the stand cone inside the whisk.
- **F02 [S2]** — `matcha outline and raku_chawan lip - Macro 1 (raku_lip_and_froth)`
  - *Observed*: The edge of the tea is a chain of straight chords, each roughly 10-13 mm long, with a visible corner at every joint. The near edge of the bowl lip shows the same polygon. The green surface ends as a flat-cut edge against the dark glaze.
  - *Impact*: This is the brightest, highest-contrast edge in the set and the first place a viewer looks when leaning over the bowl. The faceting makes a hand-shaped bowl look low-poly at handling distance.
  - *Fix*: Raise the lip and the tea outline to about 40 segments with aligned vertices, keeping the five soft undulations. Add a thin raised froth rim so the tea does not end as a flat polygon. Take the triangles from the bowl interior below the tea line, which is never visible.
- **F03 [S2]** — `chasen_culm - chasen section, Top view, hero`
  - *Observed*: The culm is solid from the cut end down to the tines, with only a dish a few millimetres deep at the top. There is no bamboo wall or bore. In the Top view the cut end carries long-grain streaks like a plank face. In the hero, broad light and dark bands and a scalloped top edge make the grip look like a bundle of rods.
  - *Impact*: Because the whisk stands tines-down, this cut end is the highest surface of the whole set and faces the viewer. It reads as a wooden dowel, and the natural cavity of the bamboo is missing from the geometry.
  - *Fix*: Open the end as a bamboo tube: a wall about 4 mm thick around a bore at least 15 mm deep, closed at the bottom by a node diaphragm. Use fine end-grain dots on the cut ring. Tone down the vertical bands and the normal strength so the skin is smooth, with at most a faint node ring.
- **F04 [S3]** — `lacquer_tray - Macro 2, Macro 4, right end wall in the hero`
  - *Observed*: The floor has strong parallel ribs several millimetres apart that break up the reflections. On the short end wall the ribs run vertically, although the floor grain follows the long axis.
  - *Impact*: The lacquer drifts toward corrugated sheet or charred board. The end-wall direction does not match a tray carved from, or framed in, that wood.
  - *Fix*: Reduce the rib normal strength by at least half so the gloss reads as lacquer over fine grain. Rotate the end-wall UVs so the grain runs horizontally.
- **F05 [S3]** — `thread band on chasen_culm - hero and Front view`
  - *Observed*: The binding reads as a single soft black ring. No thread turns or weaving between the tines can be made out, and no macro covers the band.
  - *Impact*: The thread is what spreads and holds the tines of a real chasen, so a characteristic detail is missing at close range.
  - *Fix*: Show 2-3 stacked thread turns with a slight zigzag into the tine roots. Add a macro of the band to the next evidence set.
- **F06 [S3]** — `chashaku - Macro 2 and Macro 4`
  - *Observed*: The curled tip is a flat strap with angular bends and a square-cut end. The node shows as a small triangular peak.
  - *Impact*: The scoop is still recognizable, but it lacks the thin rounded blade that lifts tea powder.
  - *Fix*: Add 2-3 sections through the bend, thin and round the tip to about 1.5 mm with a shallow hollow, and soften the node into a low swelling.
- **F07 [S3]** — `matcha - bowl section, Macro 1, metrics.json`
  - *Observed*: The tea surface is at z 60.5 mm and the bowl lip at z 85.9 mm, so the bowl is about two-thirds full. The froth is one even cell pattern with no variation in bubble size and no foam line at the wall.
  - *Impact*: Thin tea is a small serving that sits low in the bowl, so the level looks wrong to anyone who knows tea. The color is clean and appetizing.
  - *Fix*: If the budget allows, lower the surface toward a third of the inner depth while keeping it visible in the hero. Vary the bubble size and add a slightly denser foam edge.
- **F08 [S3]** — `kusenaoshi - Macro 3`
  - *Observed*: The straight cylindrical neck meets the foot at a hard crease, the shoulder of the foot shows straight chords, and the celadon is one flat green with no glaze pooling.
  - *Impact*: The stand looks like two primitives joined together, not one thrown and glazed piece, although it still reads as ceramic.
  - *Fix*: Blend the neck into the foot with a small fillet ring. Darken the glaze slightly in the crease and lighten it on the edges.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=7`
- **Blind Identification**: A Japanese matcha set: a dark raku-style tea bowl holding green tea, a bamboo whisk (chasen) with separate tines standing tines-down on a celadon stand, and a bamboo scoop (chashaku), all on a corner-cut black lacquer tray with a vermilion rim. The hero image was opened before meta.json. The review request already named the prop, so this confirms that the picture is readable at first look rather than proving an unaided guess.
- **Summary**: PASS: all three S2 defects from round 1 are fixed, with 32 separate tines and real gaps on the whisk, an open bamboo tube with a bore of about 35 mm for the culm, and a bowl lip and tea line that read as smooth curves in close-up. No S0, S1 or S2 defect was found in the rest of the set or its exports, and the seven S3 items are optional polish.

### Structural Review

- **fastening**: PASS - The tines run 8.2 mm up inside the thread band and the core runs 16.7 mm up into the culm, so the whisk is held together by real overlap. The whisk is a loose item resting on its stand, and nothing load-bearing is surface-glued.
- **load_path**: PASS - The whisk bears on the flat top of the stand through its core, and the tine tips hook over the rim. The stand, bowl foot ring and scoop bear on the tray floor, and the tray sits flat on the ground.
- **stability**: PASS - min_z is 0.0 and the center of mass is inside the footprint with a 92 mm margin.
- **material_grain_direction**: PASS - Grain runs lengthwise on the tines, culm and scoop, and the cut end of the culm no longer shows long-grain streaks. The tray floor grain follows the long axis. One faint exception on a corner-cut tray face is listed in F03.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | lacquer_tray | PASS |
| P02 | chawan_with_matcha | PASS |
| P03 | kusenaoshi | PASS |
| P04 | chasen_core | PASS |
| P05 | chasen_tine_00 to chasen_tine_31 | PASS |
| P06 | chasen_culm (with thread band) | PASS |
| P07 | chashaku | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | lacquer_tray <-> ground | grounding | PASS | min_z is 0.0, and Macro 4 shows the bottom edge sitting on the floor with a contact shadow. |
| J02 | chawan_with_matcha <-> lacquer_tray | resting contact | PASS | Macro 2 shows the unglazed foot ring meeting the tray floor with no gap. The foot starts at z 5.6 mm, level with the stand. The section shows a real recess inside the foot ring. |
| J03 | matcha <-> chawan wall | liquid contained by the bowl wall | PASS | The section and Macro 1 show the tea meeting the wall with no gap. The tea line and lip now read as smooth curves, so round 1 F02 is resolved. |
| J04 | kusenaoshi <-> lacquer_tray | resting contact | PASS | Macro 4 and the section show the foot seated on the tray floor (z min 5.6 mm). |
| J05 | chasen_core <-> kusenaoshi | resting seat | PASS | The core base is at z 45.5 mm and the stand top at z 46.0 mm, a 0.5 mm overlap. The section shows no gap, and no z-fighting is visible in Macro 3. |
| J06 | chasen_tines <-> kusenaoshi | slip-over wrap | PASS | The tine tips end at z 40.6-41.6 mm, 4.4-5.4 mm below the stand top, so they hook over its rim and stop the whisk sliding sideways. No tine is seen cutting through the stand in Macro 3. |
| J07 | chasen_tines <-> chasen_culm thread band | embedded under the binding | PASS | The tines reach z 98.0 mm and the band starts at z 89.8 mm, so all 32 run 8.2 mm up inside it. Macro 3 shows clear gaps between them from the band to the tips, so round 1 F01 is resolved. |
| J08 | chasen_core <-> chasen_culm | embedded core | PASS | The core reaches z 106.5 mm, 16.7 mm above the bottom of the culm. In the section its tip ends very close to the bore floor, but nothing is seen breaking through it in the Top view. |
| J09 | chashaku <-> lacquer_tray | resting contact | PASS | The scoop starts at z 5.7 mm and its curled tip rises to 18.1 mm. Macro 2 shows the bend touching the floor, and the Top view shows clearance to the tray walls. |

### Findings

- **F01 [S3]** — `chasen_tines tips - Macro 3 (chasen_seated_on_stand)`
  - *Observed*: Each tine turns inward in one hard bend of roughly 30-35 degrees, about 5 mm above the tip.
  - *Impact*: In close-up the tips look like bent slats instead of a soft curl. At hero distance the whisk head reads correctly.
  - *Fix*: Add one more ring at the bend, 6 triangles per tine or 192 in total, if the budget allows. Building the tea surface as the cap of the bowl cavity would remove the hidden faces below the tea line and pay for part of it.
- **F02 [S3]** — `chawan foot ring - Macro 2 (bowl_foot_on_tray)`
  - *Observed*: The lower edge of the unglazed foot ring is a chain of short straight chords with visible corners. The wireframe shows the lower bowl with about half as many segments as the lip.
  - *Impact*: It is noticeable only in a low, very close view. In the hero the foot is a thin shaded crescent that reads as round, so it stays below S2.
  - *Fix*: Give the foot ring about 32 segments when triangles become available.
- **F03 [S3]** — `lacquer_tray floor and corner-cut face - hero, Macro 2, Macro 3, Macro 4`
  - *Observed*: The floor still has strong parallel ribs a few millimetres apart that break up the reflections, as noted in round 1 F04. The streaks on the right end wall now follow its length, but the corner-cut face in Macro 4 still shows faint vertical ripples.
  - *Impact*: The lacquer is recognizable, but the floor leans toward corrugated sheet in close-up.
  - *Fix*: Cut the rib normal strength by at least half, and rotate the corner-cut UVs so the grain runs along the wall.
- **F04 [S3]** — `chasen_culm cut end - Top view, hero`
  - *Observed*: The culm is now a real tube with a bore about 35 mm deep in the section, so round 1 F03 is resolved. The cut ring is salmon-brown, clearly redder than the straw-colored skin and close to the color of the clay foot ring. No macro covers the cut end, so the end-grain dots requested in round 1 could not be confirmed.
  - *Impact*: The color of the ring hints at fired clay instead of cut bamboo.
  - *Fix*: Shift the ring to a straw tone slightly darker than the skin, with fine brown fiber dots. Add a macro of the culm top to the next evidence set.
- **F05 [S3]** — `matcha surface - bowl section, Macro 1`
  - *Observed*: The tea still sits about 25 mm below the lip of an 80 mm tall bowl, so the bowl is roughly two-thirds full. The mix of fine and ring-shaped bubbles is more varied than the even pattern described in round 1.
  - *Impact*: Thin tea is normally a smaller serving, so the level looks high to anyone who knows tea. The tea itself looks clean and appetizing.
  - *Fix*: Lower the surface by 5-8 mm. A drop of about 15 mm would probably hide the tea behind the near lip from the hero camera.
- **F06 [S3]** — `kusenaoshi waist - Macro 3`
  - *Observed*: The outline of the waist still turns in two hard angles. The foot is now smoothly rounded, and the glaze is darker in the crease and lighter on the edges.
  - *Impact*: A small trace of low-poly modeling remains on an otherwise convincing celadon piece.
  - *Fix*: Add one ring at the waist so the outline curves through it.
- **F07 [S3]** — `LOD1 export - 06_export_reimport_compare.png, metrics.json`
  - *Observed*: LOD1 keeps 1718 of 1996 triangles, a reduction of only 14 percent. Shape, scale and materials match LOD0, and no opening or support is visibly lost in the comparison image.
  - *Impact*: The export is correct, but the lower level saves little at a distance.
  - *Fix*: Rebuild LOD1 at roughly 1000-1200 triangles, for example with 16 wider tines and a 20-segment lip, while keeping the bore and the tine gaps open.
