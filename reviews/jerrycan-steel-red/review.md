# Independent Adversarial 3D Review — `jerrycan-steel-red`

- **Final Verdict**: **PASS** (Round 1)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=7`

## Round 1 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=7`
- **Blind Identification**: Before reading metadata: a red-painted pressed-steel jerrycan of the 20 L class, used to carry and pour fuel. Three parallel carry handles, X-pressed side panels, a centre seam flange, a 45-degree shoulder with a capped spout, and a bright metal cam latch with a pull ring made it unambiguous.
- **Summary**: PASS: the can is instantly recognisable, all handles, lugs, pins and cap parts are seated and traceable, normals are clean, and the FBX, LOD1 and GLB re-imports match within budget with no S0, S1 or S2 defects found. Seven S3 notes remain, mainly paint mottling, coarse orange-peel detail, a weak LOD1 reduction and inconsistent section capping.

### Structural Review

- **fastening**: PASS - Handle feet pass through the pads into the body, pads are seated 8 mm deep, and the cap yoke is pinned at the upper lugs and held by the cam lever and locking pin at the lower lugs.
- **load_path**: PASS - Grip to tube to pad and web to body shoulder to the two base strips is continuous. The cap bears on the gasket and neck and is held down by the yoke. No floating part found.
- **stability**: PASS - Grounded at z = 0, centre of mass at (-0.6, 0.0, 239.9) mm, stability margin 68.6 mm, about 16 degrees of tip angle on the narrow axis.
- **material_grain_direction**: N/A - Painted sheet steel, zinc-plated hardware and rubber; no grain-bearing material.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | pressed_body | PASS |
| P02 | seam_flange | PASS |
| P03 | carry_handle_0 | PASS |
| P04 | carry_handle_1 | PASS |
| P05 | carry_handle_2 | PASS |
| P06 | shoulder_gussets (2 pads and 6 webs) | PASS |
| P07 | spout_neck | PASS |
| P08 | cap_gasket | PASS |
| P09 | spout_cap | PASS |
| P10 | cap_yoke_and_lugs | PASS |
| P11 | cam_lever | PASS |
| P12 | latch_hardware (pins and pull ring) | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | pressed_body <-> ground | grounding | PASS | min z is 0.00 mm and Macro 4 shows a tight contact shadow. The can stands on two base strips either side of a real recessed seam channel; the flange clears the floor by 6 mm. |
| J02 | seam_flange <-> pressed_body | embedded rolled seam | PASS | The flange is one closed ring (V-E+F = 0) with its inner edge buried in the body. No light slit is visible at the corners in the front, back or section views. |
| J03 | shoulder pads <-> pressed_body | seated weld pad | PASS | Pad undersides reach z 0.406 m against a body top of 0.414 m, so they are seated 8 mm deep. No overhang gap on the rounded shoulder in Macro 2. |
| J04 | carry_handle_0/1/2 <-> shoulder pads and body (6 feet) | mortise | PASS | Tube feet reach z 0.400 m, passing through the pads and 14 mm below the body top. The handle-foot section reads as continuous solid. |
| J05 | gusset webs <-> handles and body | brace | PASS | Webs run from the inner side of each tube past the pad edge and land on the body top. No gap visible in Macro 2. |
| J06 | spout_neck <-> pressed_body chamfer | welded collar | PASS | The neck collar is real geometry entering the chamfer and passing between the lug plates. |
| J07 | spout_cap <-> cap_gasket <-> spout_neck | compression seal | PASS | The gasket shows as a thin dark line under the cap rim. Neck, gasket and cap are stacked in order along the 45-degree spout axis. |
| J08 | yoke strap <-> upper lugs | hinge pin | PASS | The pin spans both lugs and the curled strap end; pin heads are visible on the lug faces. |
| J09 | yoke strap <-> spout_cap | bearing contact | PASS | The strap lies over the cap crown with a tight shadow line in Macro 1. No gap is resolvable at 1.39 mm/px in the front and back profiles. |
| J10 | cam_lever <-> yoke strap and lower lugs | cam latch | PASS | The lever lip overlaps the free end of the strap and its lobe sits between the lower lugs. |
| J11 | locking pin and pull ring <-> lower lugs | fastener | PASS | The ring meets the pin end in the hero and right views. Confirmed at low magnification only, see F07. |

### Findings

- **F01 [S3]** — `pressed_body paint, all four sides (01 hero; 02 front, back, left, right)`
  - *Observed*: Low-contrast dark clouds cover every body face at a similar density. They do not follow panel corners, the spout, the base or upward-facing surfaces.
  - *Impact*: In flat light the paint hints at procedural noise. Contrast is low and the enamel still reads as clean painted steel, so this does not block acceptance.
  - *Fix*: Halve the cloud amplitude in the albedo, or drive it by cause: slight fade on the top and shoulder, thin soil in panel corners and below the spout.
- **F02 [S3]** — `Base perimeter (Macro 4), handle grips and pads (Macro 2)`
  - *Observed*: Chips are confined to the X-rib crests and the centre flange. The base edge that meets the ground and the hand grips show no chips or rubbing.
  - *Impact*: Wear is plausible where it exists, but two high-abrasion zones look new beside chipped ribs.
  - *Fix*: Add a few sparse primer and steel chips along the two base-strip edges and a light polish on the grips, at lower density than the rib chips.
- **F03 [S3]** — `Orange-peel normal detail: shoulder (Macro 2), lower-right rib bevel (Macro 3), base wall (Macro 4)`
  - *Observed*: Ripple length is comparable to the 5.6 mm flange thickness in Macro 4 and looks stretched along the wall, so highlights break up like hammered sheet.
  - *Impact*: At very close range the finish reads coarser than the fine sprayed enamel described in the metadata. It is not noticeable at normal viewing distance.
  - *Fix*: Reduce the ripple size to about 1 mm, make it isotropic, and lower the normal strength by roughly 40 percent.
- **F04 [S3]** — `LOD1 export (06 centre panel, metrics.json)`
  - *Observed*: LOD1 has 4092 triangles against 4990 in LOD0, or 82 percent. Shape, handle openings, latch and materials are all preserved.
  - *Impact*: Parity is correct, but an 18 percent reduction gives little rendering benefit at distance.
  - *Fix*: Target about 2000 to 2500 triangles by dissolving body-corner segments and rib bevels, while keeping the handle openings, pads and latch silhouette.
- **F05 [S3]** — `05_cross_section.png, handle_foot_section versus seam_and_spout_section`
  - *Observed*: The first section fills the body as solid, while the second leaves it uncapped and shows an interior inside the flange ring. The pads also render black in the second view.
  - *Impact*: The sheet does not demonstrate a sheet-metal wall thickness. The can is sealed and exported as one mesh, so the interior is never visible and the delivered asset is unaffected.
  - *Fix*: Make the section capping consistent for cuts at y = 0 and for overlapping cut faces. If the cap is ever made openable, model an inner wall and an open spout throat first.
- **F06 [S3]** — `Handle feet, pads and gusset webs (Macro 2)`
  - *Observed*: Tube-to-pad and web-to-body junctions end in a bare hard line with no weld bead or fillet, and the webs have sharp, unbevelled edges beside the bevelled pads.
  - *Impact*: The joints are properly seated, but at close range they read as intersecting solids instead of welded steel.
  - *Fix*: Bake a narrow weld-bead normal and AO ring at the six tube feet and soften the web edges in the same bake. Only 10 triangles of budget remain, so avoid new geometry.
- **F07 [S3]** — `Locking pin pull ring (04 Macro 1 framing)`
  - *Observed*: Macro 1 is cropped at the lower lug, so the pull ring is outside the frame. It appears only about 10 px wide in the hero and right views, where it meets the pin end.
  - *Impact*: The attachment looks correct but could not be checked at macro scale.
  - *Fix*: Shift the Macro 1 camera target about 20 mm down the chamfer so the lower lugs, pin and full ring are in frame.
