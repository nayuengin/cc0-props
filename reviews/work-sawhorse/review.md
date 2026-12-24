# Independent Adversarial 3D Review — `work-sawhorse`

- **Final Verdict**: **PASS** (Round 2)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=3`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=1`
- **Blind Identification**: Wooden carpenter's sawhorse: a thick top beam held by galvanised metal brackets on four splayed legs, with side tie rails and a slatted lower shelf. Purpose: supporting timber while cutting.
- **Summary**: Rejected: the notched legs, through-bolted saddles, ties and shelf form a sound load path, but the leg wood grain runs diagonally across the members, and LOD1 tears the beam at the saw kerfs and darkens the brackets. Align the grain to each leg's axis and build LOD1 without the kerf cuts.

### Structural Review

- **fastening**: PASS - through-bolted saddles, bolted leg sockets, wing-nut ties and a screwed shelf
- **load_path**: PASS - beam to saddle plates to notched leg shoulders to splayed legs to floor
- **stability**: PASS - 0.26 m stability margin, COM centred
- **material_grain_direction**: FAIL - leg grain runs diagonally across the members instead of along them (F01)

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Top beam | PASS |
| P02 | Legs (x4) | FAIL |
| P03 | Saddle brackets (x2) | PASS |
| P04 | Bracket hinge barrels | PASS |
| P05 | Tie gussets (x2) | PASS |
| P06 | Shelf cleats (x2) | PASS |
| P07 | Shelf slats and battens | PASS |
| P08 | Bolts, wing nuts and screws | PASS |
| P09 | LOD1 mesh | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | leg head <-> saddle bracket | notched bearing + bolts | PASS | The section shows the notched leg head rising beside the beam with its shoulder under the saddle; two bolts hold the socket. |
| J02 | saddle bracket <-> top beam | fastener | PASS | Hex bolts pass through both side plates and the beam (Macro 1 and section). |
| J03 | bracket hinge barrel <-> saddle halves | hinge pin | PASS | Pinned knuckles sit under the saddle between the two leg sockets (Macro 2). |
| J04 | tie gusset <-> legs | fastener | PASS | Bolts outside and wing nuts inside, confirmed in the hero and side views; Macro 3 crops the wing nut (F03). |
| J05 | shelf cleat <-> legs | fastener | PASS | Cleats lap the inner leg faces and are screwed (hero view). |
| J06 | shelf slats <-> cleats | seating | PASS | Slat undersides at z=0.2027 m rest on cleat tops at 0.203 m. |
| J07 | shelf slats <-> battens | fastener | PASS | Screw heads sit flush in the slats over the battens (Macro 3). |
| J08 | legs <-> ground | grounding | PASS | Feet are cut level and touch z=0. |

### Findings

- **F01 [S2]** — `All four legs - 01 hero, 02 Front and Back views, 04 Macros 3 and 4`
  - *Observed*: Wood figure on the legs runs in wavy diagonal bands, roughly 30-45 degrees off the leg axis, like barber-pole stripes in the front view. In Macro 4 it looks like stair-stepped sand ripples. The beam and shelf slats correctly show lengthwise grain.
  - *Impact*: The legs are the main load members and cross-grain stock would split under load, so the construction reads wrong. The mismatch with the beam also makes the legs look like a different, non-wood material.
  - *Fix*: Generate the wood coordinates in each leg's local frame before applying the splay rotation, so the grain axis follows the leg's length. Match ring scale and contrast to the beam, and raise leg texel density to remove the stepping. Re-check in the front view and Macro 4.
- **F02 [S2]** — `LOD1 re-import (06 middle panel) - beam top at the saw kerfs and both saddle brackets`
  - *Observed*: The thin kerf slots collapse into a jagged dark gash with a light sliver along the beam's top edge, and the galvanised brackets render clearly darker with streaks. FBX and GLB are clean.
  - *Impact*: The beam looks broken and the metal changes tone at the LOD switch, so LOD1 does not match the authored shape and material.
  - *Fix*: Build LOD1 from a beam without the kerf cuts, or keep the beam out of decimation. Reduce only fasteners and small bracket folds, and re-apply weighted normals with sharp edges kept on the brackets before export.
- **F03 [S3]** — `Close-up coverage - 04 Macro 3 (wing_nut_tie_and_shelf_cleat)`
  - *Observed*: The wing nut is cropped at the top edge of the frame and the shelf cleat is not shown.
  - *Impact*: The tie and cleat joints can only be checked from wider views.
  - *Fix*: Re-aim Macro 3 at one leg where the wing nut, tie gusset and shelf cleat are all in frame.

## Round 2 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=3`
- **Blind Identification**: A wooden carpenter's sawhorse: a thick top beam held by galvanised metal brackets on four splayed legs, with side ties and a slatted lower shelf. Its use, supporting timber while cutting, is clear at first sight.
- **Summary**: Both S2 findings from round 1 are fixed: the leg grain now runs along each leg, and LOD1 shows an intact beam with brackets in the same tone as FBX and GLB. The bolted saddles, notched leg shoulders, ties and shelf form a sound load path, and only three optional S3 notes remain.

### Structural Review

- **fastening**: PASS - Through-bolted saddles, screwed leg sockets, wing-nut ties and a screwed shelf.
- **load_path**: PASS - Beam to saddle floor to notched leg shoulders to splayed legs to ground.
- **stability**: PASS - 0.26 m stability margin with the centre of mass over the middle of the footprint.
- **material_grain_direction**: PASS - Grain now follows the length of the legs and matches the beam, ties and slats.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Top beam with saw kerfs | PASS |
| P02 | Legs (x4) | PASS |
| P03 | Saddle brackets and leg sockets (x2) | PASS |
| P04 | Bracket hinge barrels and pins | PASS |
| P05 | Tie gussets (x2) | PASS |
| P06 | Shelf cleats (x2) | PASS |
| P07 | Shelf slats and battens | PASS |
| P08 | Bolts, wing nuts and screws | PASS |
| P09 | FBX, LOD1 and GLB re-imports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | leg head <-> saddle bracket | notched bearing + screws | PASS | Macro 2 shows the leg shoulders meeting the underside of the saddle. The leg head continues up inside the socket and is held by two screws (Macro 1 and section). |
| J02 | saddle bracket <-> top beam | fastener | PASS | Two through-bolts per bracket span y=-0.050 to 0.056 m, through both side plates and the 76 mm beam. |
| J03 | bracket hinge barrel <-> saddle halves | hinge pin | PASS | The knuckles sit under the saddle floor and the pin runs about 2 mm past each end of the barrel. |
| J04 | tie gusset <-> legs | fastener | PASS | Bolt heads outside and wing nuts inside. Macro 3 now shows the wing nuts in full, which resolves the round 1 framing note. |
| J05 | shelf cleat <-> legs | fastener | PASS | The cleat laps the inner leg face with two screws per leg, now visible in Macro 3. |
| J06 | shelf slats <-> cleats | seating | PASS | Slat undersides at z=0.2027 m rest on cleat tops at 0.203 m. |
| J07 | shelf slats <-> battens | fastener | PASS | Screw heads sit directly over the battens, which also locate the shelf between the two cleats. |
| J08 | legs <-> ground | grounding | PASS | Feet are cut level and touch z=0 (Macro 4). |

### Findings

- **F01 [S3]** — `Wood surface at close range (04 Macro 1 and Macro 4)`
  - *Observed*: The growth bands are soft-edged, evenly spaced and roughly 10 mm apart, with no fine fibre between them. On the foot in Macro 4 this looks a little like corrugation.
  - *Impact*: The wood reads correctly at normal viewing distance but looks simplified very close up.
  - *Fix*: Optional: vary the ring spacing, sharpen one edge of each dark band and add fine streaks along the grain.
- **F02 [S3]** — `Wing nuts on the tie gussets (04 Macro 3, 01)`
  - *Observed*: Each wing nut shows a long, thin wing that looks more like bent wire than a cast wing.
  - *Impact*: The fastener is still recognisable, but it is the weakest detail in the close-ups.
  - *Fix*: Optional: make the wings shorter and thicker. About 1070 triangles are left in the 8000 budget.
- **F03 [S3]** — `Saw kerfs on the beam (01, 02 Top view, 06)`
  - *Observed*: The kerfs appear only as thin dark lines from a distance. No macro covers them, and the 06 panels are too small to show whether LOD1 keeps them.
  - *Impact*: They are cut into the mesh (the beam has 268 triangles, a plain slat 44), but their depth and edge quality were not checked up close.
  - *Fix*: Optional: add a macro of one kerf on the full model and on LOD1 the next time evidence is rendered.
