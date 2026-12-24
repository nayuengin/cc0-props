# Independent Adversarial 3D Review — `beach-parasol-striped`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=4`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=3`
- **Blind Identification**: A free-standing striped beach/patio parasol: terracotta and cream canopy with a scalloped valance, dark turned-wood finial, slim pale wooden pole with a brass coupler, and a brass collar on a round stone or concrete base. The purpose (portable shade for a beach, terrace or cafe) was obvious immediately. Ribs and runner were not visible from this angle.
- **Summary**: REJECT: the parasol is instantly recognisable, grounded and consistent across exports, but its signature stripes have saw-tooth edges at close range and the stretchers enter a runner that has no slots or pivots (two S2). Fix the canopy UV and bake along the stripe edges, model the runner joint within the triangle budget, and re-render Macros 3 and 4.

### Structural Review

- **fastening**: FAIL - Bolted flange, thumbscrew, sleeve, stop pin and rib hinge pins are all modelled, but the eight stretcher-to-runner joints have no slot or pivot (F02).
- **load_path**: PASS - Canopy to pockets and ribs, to crown hub and stretchers, to runner, stop pin, pole, collar and base. The path is continuous in both section panels.
- **stability**: PASS - Grounded at z=0, centre of mass horizontally centred, reported margin 0.249 m on a 0.25 m radius base.
- **material_grain_direction**: PASS - Grain runs along the pole and stretchers and vertically on the runner.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | stone_base | PASS |
| P02 | base_collar with flange_bolt_0-3 | PASS |
| P03 | collar_boss, thumbscrew_shaft and thumbscrew_wing | PASS |
| P04 | pole_lower and pole_upper | PASS |
| P05 | coupler_sleeve | PASS |
| P06 | runner_hub (stretcher entry, see F02) | FAIL |
| P07 | runner_stop_pin | PASS |
| P08 | stretcher_0-7 with hinge_pin_0-7 | PASS |
| P09 | rib_0-7 with rib_pocket_0-7 | PASS |
| P10 | crown_hub | PASS |
| P11 | canvas_canopy (stripe edges, see F01) | FAIL |
| P12 | finial | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | stone_base <-> ground | grounding | PASS | Bounding box starts at z=0.000 and the four elevations show the full disc on the floor line. Macro 1 crops out the rim, so contact is confirmed from elevations and metrics only. |
| J02 | base_collar flange <-> stone_base | fastener | PASS | Flange sits flat on the base. Bolts span z 0.0697-0.0939, about 14 mm below the base top at 0.084. |
| J03 | pole_lower <-> stone_base / base_collar | socket | PASS | Pole starts at z=0.030, 54 mm inside the 84 mm base, and is sleeved by the collar up to z=0.2225. |
| J04 | thumbscrew_shaft <-> collar_boss / pole_lower | fastener | PASS | Shaft runs through the boss to y=-0.018, about 7 mm past the 25 mm pole radius, so it clamps the pole. |
| J05 | pole_lower <-> pole_upper via coupler_sleeve | sleeve | PASS | Pole halves overlap over z 1.140-1.180 and the sleeve covers z 1.108-1.252. |
| J06 | runner_stop_pin <-> runner_hub | bearing pin | PASS | Pin top z=1.4652 meets hub bottom z=1.465. Both pin ends are visible in Macro 3. |
| J07 | stretcher_0-7 <-> runner_hub | slotted pivot | FAIL | Bars are embedded roughly 15-24 mm, but they enter a smooth, unbroken hub wall with no slot, notch or pivot pin. See F02. |
| J08 | stretcher_0-7 <-> rib_0-7 via hinge_pin_0-7 | hinge | PASS | Pin at radius 0.474-0.480 and z 1.925-1.931 lies within the stretcher end, and the section shows the strut reaching the rib. No macro was supplied. |
| J09 | rib_0-7 <-> crown_hub | mortise | PASS | Rib inner end at radius 0.021 lies well inside the 0.0495 hub radius. |
| J10 | rib_0-7 tip <-> rib_pocket_0-7 / canopy corner | pocket | PASS | Rib tip at radius 0.894 lies inside the pocket range 0.851-0.920. No macro was supplied. |
| J11 | finial <-> pole_upper / canopy apex | cap over spigot | PASS | Pole top z=2.121 runs about 22 mm into the finial. The skirt sits tight on the canopy in Macro 4. |

### Findings

- **F01 [S2]** — `canvas_canopy stripe boundaries: Macro 4 around the finial, Macro 3 on the underside panels right of the pole and at top right`
  - *Observed*: The terracotta/cream boundaries are visibly stair-stepped. In Macro 4 nearly every stripe leaving the finial has a zig-zag edge with steps of roughly 8-12 px, about 3-5 mm using the 108 mm finial skirt as scale. Macro 3 shows the same saw-tooth on the underside. The UV checker shows clearly larger checks on the canopy than on the base, so the largest and most important part has the lower texel density.
  - *Impact*: The stripes are the defining feature of this asset, and the underside is what a seated VRChat user looks up at. The stepping reads as a low-resolution texture instead of sewn canvas stripes.
  - *Fix*: Split the canopy UV islands along all 24 stripe boundaries on both skins and the valance, so every colour change falls on a mesh edge, and bake with at least 16 px of margin in each stripe's own colour. Alternatively straighten the panels so stripe edges are axis-aligned in UV and raise canopy texel density to at least that of the base. The 768 canopy vertices are consistent with 48 spokes x 8 rings x 2 skins, so edges on the stripe boundaries probably exist already and no extra triangles should be needed. Re-render Macros 3 and 4 to prove clean edges.
- **F02 [S2]** — `stretcher_0-7 into runner_hub: Macro 3`
  - *Observed*: Every visible stretcher end runs straight into the smooth hub wall. There is no slot, notch, cheek or pivot pin, although the opposite ends do have modelled hinge pins. Metrics place the stretcher inner end at radius 24.5 mm inside a 48.5 mm hub, so the bars are embedded and not merely surface-glued, but the joint reads as bars fused through a solid.
  - *Impact*: The runner is the sliding, pivoting part of the mechanism and sits at about 1.5 m, close to standing eye level. A joint that could not pivot looks like a primitive intersection in the most closely viewed area.
  - *Fix*: Cut eight radial slots, about 13 mm wide and 18-20 mm deep, into the widest band of the runner and seat each stretcher with 0.5-1 mm side clearance. Add a brass pivot pin per stretcher or one retaining wire ring through all ends. The model is at 7944 of 8000 triangles, so recover the cost from the finial (1016) and hidden faces.
- **F03 [S3]** — `stone_base rim in Macro 1 and canopy scallops in Macro 3`
  - *Observed*: The far rim of the 0.5 m base shows straight chords; 320 vertices are consistent with 32 sides of about 49 mm each. The scallops in Macro 3 show roughly five or six straight segments each.
  - *Impact*: Slight low-poly look at close range. Both curves read as smooth in the hero and elevation views.
  - *Fix*: If the budget allows, use 48 sides on the outer rim and about eight segments per scallop.
- **F04 [S3]** — `coupler_sleeve in Macro 2 and finial skirt in Macro 4`
  - *Observed*: The sleeve is a plain, evenly lit yellow cylinder without a set screw, pin or button, and reads close to painted plastic, while the same brass on the collar in Macro 1 reads correctly. The finial skirt has a blurred ripple pattern that does not look like turned wood.
  - *Impact*: Weaker material reading on two visible accents.
  - *Fix*: Add one cross pin or push button and a shallow groove ring to the sleeve with slight roughness variation, and reduce the wood normal strength on the finial skirt.
- **F05 [S3]** — `Evidence framing: 04_closeup_joints.png and 05_cross_section.png`
  - *Observed*: Macro 1 is titled ground contact but does not show the base rim or the floor. No macro shows the rib hinge pins, rib pockets or crown hub. Both sections frame the full 2.2 m height, so canopy thickness and the sleeve bore cannot be measured.
  - *Impact*: These joints were accepted from metrics and small-scale views, not from close visual proof.
  - *Fix*: Aim one macro at the base rim on the floor and one at a rib with its hinge pin and pocket, and crop one section to the runner and crown.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=4`
- **Blind Identification**: A free-standing striped parasol for a beach, terrace or cafe: terracotta and cream canopy with a scalloped valance, dark wooden finial, slim pale pole with a brass coupler, and a brass collar on a round stone base. Recognised at once. The ribs and runner are hidden from this angle.
- **Summary**: PASS: both round 1 S2 findings are fixed - stripe edges are clean on the top and the underside of the canopy, and the stretchers sit in real runner slots held by a brass wire ring. The four remaining S3 notes are optional, the most visible being the coarse finial and a coupler pin that looks like a nick.

### Structural Review

- **fastening**: PASS - Bolted flange, thumbscrew, sleeve with cross pin, stop pin, hinge pins and slotted runner with a retaining wire are all modelled.
- **load_path**: PASS - Canopy to pockets and ribs, to crown hub and stretchers, to runner, stop pin, pole, collar and base. The path is continuous in both section panels.
- **stability**: PASS - Grounded at z=0 with the centre of mass on the pole axis and a 0.249 m margin on a 0.25 m radius base.
- **material_grain_direction**: PASS - Grain runs along the pole and stretchers and vertically on the runner. On the finial it is only a blotchy pattern (F01).

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | stone_base | PASS |
| P02 | base_collar with flange_bolt_0-3 | PASS |
| P03 | collar_boss, thumbscrew_shaft and thumbscrew_wing | PASS |
| P04 | pole_lower and pole_upper | PASS |
| P05 | coupler_sleeve and coupler_pin | PASS |
| P06 | runner_hub | PASS |
| P07 | runner_wire | PASS |
| P08 | runner_stop_pin | PASS |
| P09 | stretcher_0-7 with hinge_pin_0-7 | PASS |
| P10 | rib_0-7 with rib_pocket_0-7 | PASS |
| P11 | crown_hub | PASS |
| P12 | canvas_gore_0-7 | PASS |
| P13 | finial | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | stone_base <-> ground | grounding | PASS | The bounding box starts at z=0.000 and all four elevations show the full disc on the floor line. Macro 1 does not show the contact edge (F04). |
| J02 | base_collar flange <-> stone_base | fastener | PASS | The flange sits flat on the base in Macro 1. The bolts reach z=0.0697, about 14 mm below the base top at z=0.084. |
| J03 | pole_lower <-> stone_base / base_collar | socket | PASS | The pole starts at z=0.030, 54 mm inside the base, and the collar sleeves it up to z=0.2225. |
| J04 | thumbscrew_shaft <-> collar_boss / pole_lower | fastener | PASS | The shaft runs through the boss to y=-0.018, about 7 mm past the 25 mm pole radius, so it clamps the pole. |
| J05 | pole_lower <-> pole_upper via coupler_sleeve | sleeve | PASS | The pole halves overlap over z 1.140-1.180, and the sleeve covers z 1.108-1.252. |
| J06 | coupler_pin <-> coupler_sleeve / poles | cross pin | PASS | The pin runs through the whole joint at z=1.16. Its ends are almost level with the sleeve, so it is hard to read as a pin (F02). |
| J07 | runner_stop_pin <-> runner_hub | bearing pin | PASS | The pin top at z=1.4652 meets the hub bottom at z=1.465. Both ends are visible in Macro 3. |
| J08 | stretcher_0-7 <-> runner_hub | slotted pivot | PASS | The runner now has real radial slots. The stretchers start at radius 30.8 mm in a 48.1 mm hub, so they sit about 17 mm deep, and Macro 3 shows the slot walls on both sides. |
| J09 | runner_wire <-> stretcher_0-7 | retaining ring | PASS | The brass wire is half sunk into the hub blocks and passes through the stretcher ends near their centre line. |
| J10 | stretcher_0-7 <-> rib_0-7 via hinge_pin_0-7 | hinge | PASS | The pin at radius 0.474-0.480 lies on the stretcher centre line, and the section shows the stretcher reaching the rib. No macro was supplied (F04). |
| J11 | rib_0-7 <-> crown_hub | mortise | PASS | The rib starts at radius 0.021, well inside the 0.0495 hub radius. |
| J12 | rib_0-7 tip <-> rib_pocket_0-7 / canopy corner | pocket | PASS | The rib tip at radius 0.894 lies inside the pocket range of 0.851-0.920. |
| J13 | canvas_gore_0-7 <-> neighbouring gores | sewn seam | PASS | The canopy is now eight closed panels. No gap or light leak shows along the seams in Macro 3, Macro 4 or the Top view. |
| J14 | finial <-> pole_upper / canopy apex | cap over spigot | PASS | The pole top at z=2.121 runs about 22 mm into the finial, and the skirt sits tight on the canopy in Macro 4. |

### Findings

- **F01 [S3]** — `finial - 04 Macro 4`
  - *Observed*: The finial went from 1016 to 668 triangles, and the outline of its bud is now a chain of straight chords with corners of roughly 15-25 degrees. The surface is blotchy and bumpy, and a vertical texture seam shows on the visible side.
  - *Impact*: Up close it looks more like rough clay than turned wood. It sits above the canopy at 2.1-2.2 m, where nobody stands next to it, and it reads as smooth in the hero, so this does not block acceptance.
  - *Fix*: Add three or four rings to the bud, run the grain vertically, lower the normal strength and move the UV seam to the back. The model is at 7984 of 8000 triangles, so take the cost from pole_lower (596).
- **F02 [S3]** — `coupler_sleeve and coupler_pin - 04 Macro 2`
  - *Observed*: The new cross pin ends almost level with the sleeve surface, so only a small dark crescent shows and it looks like a nick in the metal. The sleeve itself is still an evenly lit yellow cylinder that reads close to painted plastic.
  - *Impact*: Weak detail at about 1.2 m height, where people can look at it closely.
  - *Fix*: Let the pin stand 1.5-2 mm proud on both sides with a small domed head, and add slight roughness variation or a shallow groove ring to the sleeve.
- **F03 [S3]** — `Valance scallops in 04 Macro 3 and stone_base rim in 04 Macro 1`
  - *Observed*: Each scallop is still made of about five or six straight segments. The base still has 320 vertices, and faint chords show on its far rim.
  - *Impact*: A slight low-poly look at close range. Both curves read as smooth in the hero and elevation views.
  - *Fix*: If triangles can be freed, use about eight segments per scallop and 48 sides on the base rim.
- **F04 [S3]** — `Evidence framing - 04_closeup_joints.png and 05_cross_section.png`
  - *Observed*: Macro 1 is titled ground contact but shows neither the base touching the floor nor its front edge. No macro covers a rib hinge pin, a rib pocket or the crown hub, and both sections frame the full 2.2 m height.
  - *Impact*: These joints were accepted from metrics and small-scale views, not from close visual proof. Canopy thickness could not be measured.
  - *Fix*: Aim one macro at the base rim on the floor and one at a rib with its hinge pin and pocket, and crop one section to the runner and crown.
