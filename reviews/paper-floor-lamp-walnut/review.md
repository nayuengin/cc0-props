# Independent Adversarial 3D Review — `paper-floor-lamp-walnut`

- **Final Verdict**: **PASS** (Round 1)
- **Reviewer**: `claude-opus-5-6 (effort:max, independent)`
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=3`

## Round 1 — PASS

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=3`
- **Blind Identification**: A Japanese andon-style floor lamp: a square dark-wood lattice around a lit paper cylinder, on a square wooden base with a cord and two-blade plug. Its purpose, soft ambient room light, was clear before reading any metadata.
- **Summary**: PASS: no S0, S1 or S2 defects were found, the lattice is properly jointed, the shade is carried and pinned, and the cord is continuous from socket to plug. Three optional S3 items remain: segmented cord and switch curves, soft texture up close, and a section render that fills the shade bore.

### Structural Review

- **fastening**: PASS - Frame joints are seated 4 to 14 mm and the post 18 mm. No load-bearing part is only stuck to a surface.
- **load_path**: PASS - The shade rests on carriers held in the lower ring. The stiles take that load into the plinth and pads, and the lamp post is anchored in the plinth separately.
- **stability**: PASS - The center of mass is 0.557 m high and stays over the base, with a 0.137 m margin in metrics.json.
- **material_grain_direction**: PASS - Grain follows the length of the stiles, rails and plinth, and the cut ends show an end-grain pattern.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Plinth | PASS |
| P02 | Floor pads (4) | PASS |
| P03 | Corner stiles (4) | PASS |
| P04 | Lower and upper ring rails (8) | PASS |
| P05 | Lattice crossbars (16) | PASS |
| P06 | Lattice uprights (8) | PASS |
| P07 | Washi shade | PASS |
| P08 | Shade carriers (2) | PASS |
| P09 | Shade pins (4) | PASS |
| P10 | Brass post and flange | PASS |
| P11 | Socket and bulb | PASS |
| P12 | Cord, grommet and strain-relief boots | PASS |
| P13 | Foot switch | PASS |
| P14 | Two-blade plug | PASS |
| P15 | Diagnostics: UV0 checker without severe stretch, no red faces in the normals view | PASS |
| P16 | Exports: FBX 4966, LOD1 3690, GLB 4966 triangles, matching size, shade still open in LOD1 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Floor pads <-> Plinth | grounding | PASS | The pads touch z = 0 and sit 3 mm into the underside of the plinth. |
| J02 | Stiles <-> Plinth | mortise | PASS | Each stile goes 12.5 mm into the plinth. |
| J03 | Face rails <-> Side rails <-> Stiles | cross-lap with through stile | PASS | The rails overlap 14 mm in height at each corner and the stile runs through both, standing 12 mm above the top ring. Only 2 mm of rail is left on each side of the stile, which is thin for real timber but does not show as a defect. |
| J04 | Crossbars <-> Stiles | stub tenon | PASS | Each end is seated 4 mm. |
| J05 | Uprights <-> Ring rails | stub tenon | PASS | Each end is seated 6 mm. |
| J06 | Shade carriers <-> Lower ring rails | stub tenon | PASS | Each carrier end sits 4 mm into a rail, and the two carriers cross at the center. |
| J07 | Shade <-> Carriers | resting seat | PASS | The bottom edge of the shade is at 108.5 mm and the carrier tops are at 109 and 111 mm, so the shade rests in them and does not float. |
| J08 | Shade <-> Upper ring rails | pinned | PASS | Four pins go 5 mm into the rails and pass through the shade wall. One pin end is visible inside the shade in Macro 2. |
| J09 | Post and flange <-> Plinth | socket with flange | PASS | The post goes 18 mm into the plinth and the flange sits 0.8 mm into its top face. |
| J10 | Bulb <-> Socket <-> Post | socket | PASS | The socket overlaps the post by 10 mm and the bulb sits 26.5 mm into the socket. |
| J11 | Cord <-> Socket, post, plinth, grommet | continuous cord run | PASS | The cord starts inside the socket, runs down the hollow post and through the plinth, and leaves by the grommet and boot at the back. The mesh counts of the post and plinth fit parts with a through-hole. |
| J12 | Cord <-> Foot switch <-> Plug | strain relief | PASS | Boots cover both switch entries and the plug entry. No cord end is loose. |

### Findings

- **F01 [S3]** — `Cord bend below the grommet, grommet and foot switch ends (04_closeup_joints, Macro 4)`
  - *Observed*: The cord turns a visible corner where it reaches the floor, and the grommet and switch ends show straight segments.
  - *Impact*: Noticeable only at close range on the floor behind the lamp. The main silhouette is not affected.
  - *Fix*: Add 3 to 4 rings at the floor bend and about double the segments on the switch ends. Only 34 triangles are free, so take the rest from the socket (280 triangles), which is seen only from above.
- **F02 [S3]** — `Wood grain and washi fibres (04_closeup_joints, Macro 2 and 3)`
  - *Observed*: Texture detail looks soft at this range. Estimated from the part sizes, the 2048 map gives about 1 pixel per mm.
  - *Impact*: Fine at normal viewing distance, slightly blurry when a user leans in.
  - *Fix*: Shrink the UV area of the shade's inner wall, which is seen only from above, and give that space to the frame and the outer shade.
- **F03 [S3]** — `05_cross_section, top_ring_joinery cut`
  - *Observed*: The cut fills the whole shade bore with orange, as if the shade were solid. The top view shows it open, and 512 triangles on 256 vertices with no boundary edges fits a tube with an inner and outer wall.
  - *Impact*: This is an evidence problem, not a model defect, but the shade wall thickness cannot be read from this cut.
  - *Fix*: Keep nested loops open when capping the section, then render this image again.
