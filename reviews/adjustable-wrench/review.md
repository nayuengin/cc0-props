# Independent Adversarial 3D Review — `adjustable-wrench`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=3`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=3`, `S3=4`
- **Blind Identification**: Chrome adjustable (crescent) wrench lying flat with its jaw partly open, with a recessed handle marked 250, a hanging hole and an adjusting worm in the head. Object and use were clear at once.
- **Summary**: Recognised at once, with a real hanging hole, a recessed handle, a working rack channel and a pinned worm. It is rejected on three S2 defects: lumpy bevels on the movable jaw, a worm made of plain rings instead of a helix, and speckled shading in the left view.

### Structural Review

- **fastening**: PASS - The pin retains the worm, and the round rack in its channel retains the jaw.
- **load_path**: PASS - Jaw load passes through the rack neck and channel into a solid head and an I-section handle.
- **stability**: PASS - Stability margin is 26.8 mm and the wrench lies flat.
- **material_grain_direction**: N/A - Metal only.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Handle with recesses on both faces and a hanging hole | PASS |
| P02 | Head with fixed jaw, worm window and rack channel | PASS |
| P03 | Movable jaw with rack | FAIL |
| P04 | Adjusting worm | FAIL |
| P05 | Worm pin | PASS |
| P06 | Chrome surface | FAIL |
| P07 | FBX, LOD1 and GLB re-imports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Body <-> Floor | grounding | PASS | The body lies flat at z=0.000. The movable jaw clears the floor by 0.5 mm and is carried by its rack. |
| J02 | Movable jaw rack <-> Body channel | sliding fit | PASS | The round rack sits in a real channel with visible clearance, and its neck passes through the slot in the throat. |
| J03 | Movable jaw <-> Throat face | sliding contact | PASS | Macro 2 shows close contact with no wide gap. |
| J04 | Worm <-> Pin <-> Body | fastener | PASS | A slotted pin about 5 mm in diameter passes through the worm and is buried in the body at its far end. |
| J05 | Worm <-> Rack | drive engagement | FAIL | The worm has no helix, so turning it could not move the rack. The rack teeth are not visible in any supplied view. See F02. |

### Findings

- **F01 [S2]** — `Edges of the movable jaw, 01_hero_blind.png and 04_closeup_joints.png Macro 2 and 3`
  - *Observed*: The bevel along the jaw's top edge swells and narrows, which gives a wavy, lumpy highlight. Along the bottom edge the hero image shows broken dark dashes where an even bevel should be.
  - *Impact*: The jaw should read as forged and ground steel. It looks melted instead, and the fault is visible at hero distance on the focal part of the tool.
  - *Fix*: Rebuild the jaw's bevel with a constant width and segment count. Remove short edges and stray vertices from the jaw outline before bevelling, and use weighted normals so that the large faces stay flat. Re-check the hero image and Macro 2 and 3.
- **F02 [S2]** — `Worm in the head window, 04_closeup_joints.png Macro 1 and 2`
  - *Observed*: The worm is three separate parallel rings with V-shaped gaps between them. There is no continuous thread and no slant from a lead angle.
  - *Impact*: The worm is the feature that defines this tool. Plain rings cannot drive a rack, and the close-up makes this clear, although the description says that the worm drives the jaw.
  - *Fix*: Model one continuous helical ridge of about three turns with knurling on its crest, and match its pitch to the rack teeth. If the budget is too tight (1,984 of 2,000 used), slant the rings to the lead angle so that the part visible in the window reads as a helix. Add a macro view that shows the rack teeth engaged with the worm.
- **F03 [S2]** — `Movable jaw and rack area in the Left (-X) view, 02_multiview_sheet.png; milder on the top of the head in 01_hero_blind.png`
  - *Observed*: In the left view, an area of about 18 x 16 mm breaks up into black and white speckle. The hero image shows milder grain on the top face of the head. The same jaw area looks clean in Macro 3.
  - *Impact*: The chrome breaks up at some angles and is likely to shimmer in VR. The images do not show whether the cause is overlapping coplanar faces or fine normal-map noise. If it is coplanar faces, this finding becomes S1.
  - *Fix*: Check the jaw, rack and channel for coincident faces and separate any that are found. If there are none, reduce the strength of the fine normal and roughness noise on the chrome. Re-render the left view and confirm that it is clean.
- **F04 [S3]** — `Scale marks beside the worm window, 04_closeup_joints.png Macro 1`
  - *Observed*: The scale marks have saw-toothed edges.
  - *Impact*: They look like low-resolution print instead of engraved marks.
  - *Fix*: Optional: align that UV island with the marks or give the face more texture area.
- **F05 [S3]** — `Pin head in the side wall, 04_closeup_joints.png Macro 3`
  - *Observed*: The head is a dark disc flush with the wall, and its slot is brighter than the head.
  - *Impact*: It reads almost like a printed mark instead of a recessed screw slot.
  - *Fix*: Optional: chamfer or slightly recess the head, and make the slot darker than the head.
- **F06 [S3]** — `LOD1 panel, 06_export_reimport_compare.png`
  - *Observed*: The worm window reads as a flat black patch, and the top of the fixed jaw shades unevenly.
  - *Impact*: Minor at normal LOD1 viewing distance.
  - *Fix*: Optional: keep a few ridges on the LOD1 worm and transfer normals from the full-detail model.
- **F07 [S3]** — `05_cross_section.png, both panels`
  - *Observed*: The midplane section fills the hanging hole with a darker cap. The top view and Macro 4 show that the hole is open, so this is an error in the diagnostic image and not a model fault. The handle section is also too small in the frame to measure.
  - *Impact*: The panels give weaker proof of the handle's web thickness and of the worm and rack fit.
  - *Fix*: Make the section cap respect inner loops, and frame the handle and the worm area more closely.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=3`
- **Blind Identification**: Chrome adjustable (crescent) wrench lying flat with its jaws partly open, with a dark recessed handle panel marked 250, a hanging hole and an adjusting worm in the head window. Object and use were clear at once.
- **Summary**: PASS: the jaw bevel is now even, the worm reads as a knurled helix that meets the rack, and the left view is free of speckle, so all three S2 findings from round 1 are resolved. What remains is optional: coarse curves on the rack and handle ends, stray dashes on the worm, and section views that are framed too widely.

### Structural Review

- **fastening**: PASS - The pin holds the worm, and the rack in its keyhole channel holds the jaw.
- **load_path**: PASS - Jaw load passes through the rack and channel into a solid head and an I-section handle.
- **stability**: PASS - Stability margin is 26.8 mm and the wrench lies flat.
- **material_grain_direction**: N/A - Metal only.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Handle with recesses on both faces and a hanging hole | PASS |
| P02 | Head with fixed jaw, worm window and keyhole channel | PASS |
| P03 | Movable jaw with rack | PASS |
| P04 | Adjusting worm | PASS |
| P05 | Worm pin | PASS |
| P06 | Chrome surface | PASS |
| P07 | FBX, LOD1 and GLB re-imports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Body <-> Floor | grounding | PASS | min z = 0.000 m and the wrench lies flat. Macro 4 shows the handle end resting on the floor. |
| J02 | Movable jaw rack <-> Body channel | sliding fit | PASS | The rack sits in a real keyhole channel with visible clearance (Macro 3), and it can be seen through the throat slot beside the jaw (Macro 2). |
| J03 | Movable jaw <-> Throat face | sliding contact | PASS | Macro 2 and 3 show a close, even contact line. |
| J04 | Worm <-> Pin <-> Body | fastener | PASS | The slotted pin head is seated in the side wall next to the rack channel (Macro 3). The section is too small to trace the far end of the pin (F03). |
| J05 | Worm <-> Rack | drive engagement | PASS | The thread now slants like a helix and has a knurled crest, and the stepped edge of the rack shows beside the threads (Macro 1). |

### Findings

- **F01 [S3]** — `Rack end and its channel (Macro 3), outline of the handle end (Macro 4)`
  - *Observed*: The exposed rack end has roughly eight to ten sides, estimated from the image, and the channel around it is just as coarse. The rounded handle end also shows short straight segments.
  - *Impact*: These curves look angular when the tool is held close to the eye, but they are too small to notice at hero distance.
  - *Fix*: Optional: raise the curved side of the rack and its channel to about 14 sides, and simplify hidden faces to pay for it (1996 of 2000 triangles are used).
- **F02 [S3]** — `Worm thread flanks (Macro 1)`
  - *Observed*: A row of small dark dashes runs across each thread flank, away from the knurled crest.
  - *Impact*: It looks like stray texture at very close range.
  - *Fix*: Optional: limit the knurl pattern to the crest of the thread.
- **F03 [S3]** — `05_cross_section.png, both panels`
  - *Observed*: The midplane section still covers the hanging hole with a darker cap, although the top and underside views show it open. The handle and worm areas are too small in the frame to measure.
  - *Impact*: The web thickness, the worm and rack fit, and the far end of the pin cannot be checked in section.
  - *Fix*: Make the section cap respect inner loops, and frame the handle and the worm area more closely.
