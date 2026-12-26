# Independent Adversarial 3D Review — `peach-blossom-sprig`

- **Final Verdict**: **PASS** (Round 3)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 2 — REJECT

- **Reviewed At**: `2026-12-26T07:25:59.933268+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=2`, `S3=0`
- **Blind Identification**: A cut flowering twig resting on its side, with two main forks, four open five-petaled pink spring blossoms with yellow stamens and several round pink buds. It resembles a peach or plum spray.
- **Summary**: Four open flowers and seven buds on a cut forked stem are recognizable from above and at three quarters. The stem, flower seats and buds form a connected assembly in both meshes. The supplied bud detail misses the bud entirely. The published flower detail also enlarges the stamen texture to conspicuous steps. FBX and GLB have 1906 triangles and the reduced FBX has 1394. Each has 20 closed outward shells. Testing the spatial triangles across both splits of the twisted FBX quads found no inverted face, self-intersection, collapsed UV face or UV overlap on either channel. The material maps and exported dimensions agree with the reload.

### Structural Review

- **fastening**: All eight woody forks and eleven flower or bud seats show positive section overlap on both meshes. Independent close views of each attachment from above, below and oblique angles show the bark meeting the calyx without a free end through a petal. Sampled outer petals retain about 1.41 to 1.74 mm of vertical thickness.
- **load_path**: Three blossom spurs and the main stem carry the open flowers. Four short bud spurs and three direct seats feed into the two long branches. The cut base and both branch bends carry the assembly on the floor.
- **stability**: The projected uniform-volume center stays inside the support polygon by 23.47 mm on the full mesh and 23.52 mm on the reduced one. The basal flat measures 276.02 and 315.86 square mm respectively. The two remote branch contacts are short edges, not broad pads. The 37 convex collision segments reproduce the same three support zones at Z 0 and overlap the basal flat by 276.02 and 275.61 square mm.
- **material_grain_direction**: Subtle bark grain follows the wood, with transverse flecks and concentric rings on the cut. Pink faces shade into darker calyces. The small gold marks resolve in the whole-flower views but show coarse stair steps in the published close crop. All six 1024 square maps agree with the packed material channels.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Main stem | PASS |
| P002 | Right fork | PASS |
| P003 | Far left flower spur | PASS |
| P004 | Near right flower spur | PASS |
| P005 | Upper flower spur | PASS |
| P006 | Lower left bud spur | PASS |
| P007 | Lower right bud spur | PASS |
| P008 | Upper right bud spur | PASS |
| P009 | Upper left bud spur | PASS |
| P010 | Central flower | PASS |
| P011 | Near right flower | PASS |
| P012 | Upper flower | PASS |
| P013 | Far left flower | PASS |
| P014 | Left terminal bud | PASS |
| P015 | Right terminal bud | PASS |
| P016 | Right fork side bud | PASS |
| P017 | Lower left bud | PASS |
| P018 | Lower right bud | PASS |
| P019 | Upper right bud | PASS |
| P020 | Upper left bud | PASS |
| P021 | Convex proxy 01 for main stem | PASS |
| P022 | Convex proxy 02 for main stem | PASS |
| P023 | Convex proxy 03 for main stem | PASS |
| P024 | Convex proxy 04 for main stem | PASS |
| P025 | Convex proxy 05 for main stem | PASS |
| P026 | Convex proxy 06 for main stem | PASS |
| P027 | Convex proxy 07 for main stem | PASS |
| P028 | Convex proxy 08 for main stem | PASS |
| P029 | Convex proxy 09 for main stem | PASS |
| P030 | Convex proxy 10 for main stem | PASS |
| P031 | Convex proxy 11 for right fork | PASS |
| P032 | Convex proxy 12 for right fork | PASS |
| P033 | Convex proxy 13 for right fork | PASS |
| P034 | Convex proxy 14 for right fork | PASS |
| P035 | Convex proxy 15 for right fork | PASS |
| P036 | Convex proxy 16 for right fork | PASS |
| P037 | Convex proxy 17 for far left flower spur | PASS |
| P038 | Convex proxy 18 for far left flower spur | PASS |
| P039 | Convex proxy 19 for near right flower spur | PASS |
| P040 | Convex proxy 20 for near right flower spur | PASS |
| P041 | Convex proxy 21 for upper flower spur | PASS |
| P042 | Convex proxy 22 for upper flower spur | PASS |
| P043 | Convex proxy 23 for lower left bud spur | PASS |
| P044 | Convex proxy 24 for lower right bud spur | PASS |
| P045 | Convex proxy 25 for upper right bud spur | PASS |
| P046 | Convex proxy 26 for upper left bud spur | PASS |
| P047 | Convex proxy 27 for central flower | PASS |
| P048 | Convex proxy 28 for near right flower | PASS |
| P049 | Convex proxy 29 for upper flower | PASS |
| P050 | Convex proxy 30 for far left flower | PASS |
| P051 | Convex proxy 31 for left terminal bud | PASS |
| P052 | Convex proxy 32 for right terminal bud | PASS |
| P053 | Convex proxy 33 for right fork side bud | PASS |
| P054 | Convex proxy 34 for lower left bud | PASS |
| P055 | Convex proxy 35 for lower right bud | PASS |
| P056 | Convex proxy 36 for upper right bud | PASS |
| P057 | Convex proxy 37 for upper left bud | PASS |
| P058 | Supplied bud inspection panel | FAIL |
| P059 | Stamen detail and public close view | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Main stem / Right fork | Connect the woody fork | PASS | Horizontal cuts at the mean crossing heights share 46.18 and 56.14 square mm on the full and reduced meshes respectively. |
| J002 | Main stem / Far left flower spur | Connect the woody fork | PASS | Horizontal cuts at the mean crossing heights share 46.65 and 51.61 square mm on the full and reduced meshes respectively. |
| J003 | Main stem / Near right flower spur | Connect the woody fork | PASS | Horizontal cuts at the mean crossing heights share 29.22 and 34.61 square mm on the full and reduced meshes respectively. |
| J004 | Main stem / Upper flower spur | Connect the woody fork | PASS | Horizontal cuts at the mean crossing heights share 20.94 and 24.52 square mm on the full and reduced meshes respectively. |
| J005 | Main stem / Lower left bud spur | Connect the woody fork | PASS | Horizontal cuts at the mean crossing heights share 17.54 and 20.59 square mm on the full and reduced meshes respectively. |
| J006 | Main stem / Upper left bud spur | Connect the woody fork | PASS | Horizontal cuts at the mean crossing heights share 6.21 and 7.42 square mm on the full and reduced meshes respectively. |
| J007 | Right fork / Lower right bud spur | Connect the woody fork | PASS | Horizontal cuts at the mean crossing heights share 13.99 and 16.38 square mm on the full and reduced meshes respectively. |
| J008 | Right fork / Upper right bud spur | Connect the woody fork | PASS | Horizontal cuts at the mean crossing heights share 9.21 and 10.45 square mm on the full and reduced meshes respectively. |
| J009 | Main stem / Central flower | Seat the calyx | PASS | Horizontal cuts at the mean crossing heights share 108.62 and 98.79 square mm on the full and reduced meshes respectively. |
| J010 | Near right flower spur / Near right flower | Seat the calyx | PASS | Horizontal cuts at the mean crossing heights share 23.06 and 24.06 square mm on the full and reduced meshes respectively. |
| J011 | Upper flower spur / Upper flower | Seat the calyx | PASS | Horizontal cuts at the mean crossing heights share 22.80 and 24.01 square mm on the full and reduced meshes respectively. |
| J012 | Far left flower spur / Far left flower | Seat the calyx | PASS | Horizontal cuts at the mean crossing heights share 12.10 and 12.75 square mm on the full and reduced meshes respectively. |
| J013 | Main stem / Left terminal bud | Seat the calyx | PASS | Horizontal cuts at the mean crossing heights share 9.97 and 10.16 square mm on the full and reduced meshes respectively. |
| J014 | Right fork / Right terminal bud | Seat the calyx | PASS | Horizontal cuts at the mean crossing heights share 11.77 and 12.14 square mm on the full and reduced meshes respectively. |
| J015 | Right fork / Right fork side bud | Seat the calyx | PASS | Horizontal cuts at the mean crossing heights share 41.99 and 34.52 square mm on the full and reduced meshes respectively. |
| J016 | Lower left bud spur / Lower left bud | Seat the calyx | PASS | Horizontal cuts at the mean crossing heights share 11.80 and 11.80 square mm on the full and reduced meshes respectively. |
| J017 | Lower right bud spur / Lower right bud | Seat the calyx | PASS | Horizontal cuts at the mean crossing heights share 11.36 and 11.17 square mm on the full and reduced meshes respectively. |
| J018 | Upper right bud spur / Upper right bud | Seat the calyx | PASS | Horizontal cuts at the mean crossing heights share 7.31 and 7.14 square mm on the full and reduced meshes respectively. |
| J019 | Upper left bud spur / Upper left bud | Seat the calyx | PASS | Horizontal cuts at the mean crossing heights share 7.27 and 7.04 square mm on the full and reduced meshes respectively. |
| J020 | Central flower / five petal roots | Preserve the open flower | PASS | All five petals share a closed cup. The underside meets the stem and the center remains unobstructed at both levels. |
| J021 | Near right flower / five petal roots | Preserve the open flower | PASS | All five petals share a closed cup. The underside meets the stem and the center remains unobstructed at both levels. |
| J022 | Upper flower / five petal roots | Preserve the open flower | PASS | All five petals share a closed cup. The underside meets the stem and the center remains unobstructed at both levels. |
| J023 | Far left flower / five petal roots | Preserve the open flower | PASS | All five petals share a closed cup. The underside meets the stem and the center remains unobstructed at both levels. |
| J024 | Proxies 01 / 02 | Continue the branch envelope | PASS | Common section measures 112.15 square mm. |
| J025 | Proxies 02 / 03 | Continue the branch envelope | PASS | Common section measures 88.22 square mm. |
| J026 | Proxies 03 / 04 | Continue the branch envelope | PASS | Common section measures 94.52 square mm. |
| J027 | Proxies 04 / 05 | Continue the branch envelope | PASS | Common section measures 72.37 square mm. |
| J028 | Proxies 05 / 06 | Continue the branch envelope | PASS | Common section measures 72.37 square mm. |
| J029 | Proxies 06 / 07 | Continue the branch envelope | PASS | Common section measures 45.84 square mm. |
| J030 | Proxies 07 / 08 | Continue the branch envelope | PASS | Common section measures 37.99 square mm. |
| J031 | Proxies 08 / 09 | Continue the branch envelope | PASS | Common section measures 34.84 square mm. |
| J032 | Proxies 09 / 10 | Continue the branch envelope | PASS | Common section measures 18.09 square mm. |
| J033 | Proxies 11 / 12 | Continue the branch envelope | PASS | Common section measures 50.67 square mm. |
| J034 | Proxies 12 / 13 | Continue the branch envelope | PASS | Common section measures 36.92 square mm. |
| J035 | Proxies 13 / 14 | Continue the branch envelope | PASS | Common section measures 36.92 square mm. |
| J036 | Proxies 14 / 15 | Continue the branch envelope | PASS | Common section measures 28.97 square mm. |
| J037 | Proxies 15 / 16 | Continue the branch envelope | PASS | Common section measures 18.84 square mm. |
| J038 | Proxies 17 / 18 | Continue the branch envelope | PASS | Common section measures 25.35 square mm. |
| J039 | Proxies 19 / 20 | Continue the branch envelope | PASS | Common section measures 28.97 square mm. |
| J040 | Proxies 21 / 22 | Continue the branch envelope | PASS | Common section measures 21.97 square mm. |
| J041 | Proxies 02 / 19 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J042 | Proxies 03 / 11 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J043 | Proxies 03 / 19 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J044 | Proxies 04 / 11 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J045 | Proxies 04 / 17 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J046 | Proxies 05 / 17 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J047 | Proxies 05 / 27 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J048 | Proxies 06 / 27 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J049 | Proxies 07 / 21 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J050 | Proxies 08 / 21 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J051 | Proxies 08 / 23 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J052 | Proxies 09 / 23 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J053 | Proxies 09 / 26 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J054 | Proxies 10 / 26 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J055 | Proxies 10 / 31 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J056 | Proxies 13 / 33 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J057 | Proxies 14 / 24 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J058 | Proxies 14 / 33 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J059 | Proxies 15 / 24 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J060 | Proxies 15 / 25 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J061 | Proxies 16 / 25 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J062 | Proxies 16 / 32 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J063 | Proxies 18 / 30 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J064 | Proxies 20 / 28 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J065 | Proxies 22 / 29 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J066 | Proxies 23 / 34 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J067 | Proxies 24 / 35 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J068 | Proxies 25 / 36 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J069 | Proxies 26 / 37 | Maintain connected coverage | PASS | Measured intersections at the fork or seat. The convex flower envelopes bridge the spaces between petals. |
| J070 | Cut base / support plane | Support the root | PASS | The basal flat and the first three collision sections reach Z 0 together. |
| J071 | Main stem / support plane | Balance the left branch | PASS | The lower edge near X -44.7 and Y 70.8 mm is shared with the collision bend. |
| J072 | Right fork / support plane | Balance the right branch | PASS | The lower edge near X 33.3 and Y 2.8 mm is shared with the collision bend. |

### Findings

- **S2-01 [S2]** — `04_closeup_joints.png, lower left panel labeled Bud`
  - *Observed*: The panel shows an empty background and a bare bend of brown stem at the right. No pink bud or calyx is in frame. All 307200 pixels have blue below green. Additional views of the seven actual bud seats confirmed their geometry.
  - *Impact*: The supplied inspection sheet cannot show whether the bud and stem join at the labeled location.
  - *Fix*: Aim the panel at the real side bud around X 72.29, Y 37.82, Z 10 mm with a width of about 27 mm. Include the whole bud, the calyx and the approach of the twig in a low three-quarter view. Verify the resulting pixels.
- **S2-02 [S2]** — `previews/closeup.webp and 04_closeup_joints.png, stamen detail`
  - *Observed*: At native 640 by 480 the thin diagonal filaments are visibly stair-stepped, with blocky outlines on the pollen tips. The crop excludes every petal tip. The large flower has about 3.68 source texels per mm across the center.
  - *Impact*: The highly enlarged painted marks distract from the modeled cup and petal edges in the public detail view.
  - *Fix*: Frame one complete bloom, for example the flower at X -35.71 and Y -13.18 mm in an approximately 78 mm wide view, so the petal edges and the yellow center are readable together. Verify the final preview and detail sheet at native size.

## Round 3 — PASS

- **Reviewed At**: `2026-12-26T07:39:16.896286+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A small cut branch lying flat, with four open five-petal pink peach or plum blossoms and seven darker rounded buds along the twigs.
- **Summary**: The bud view now includes its sepal, stem and silhouette. The public closeup and the flower panel show a full five-petal outline with a readable yellow center. The FBX and GLB have 1906 triangles each and the reduced FBX has 1394. All three resolve to 20 closed, consistently wound solids and the same 19 attachment pairs. Both UV sets retain positive, disjoint triangle areas on all three outputs. The normal directions, packed texture channels, dimensions and reimport records agree. I also inspected the fronts and backs of every flower, bud and fork on both levels.

### Structural Review

- **fastening**: Eight forked wood joints, four flower seats and seven bud seats form a connected tree. Each stem ends in a calyx or continues under a flower. The upper faces have no exposed branch ends. The four flower centers are about 10.0 mm thick at full detail and 9.56 to 9.75 mm at reduced detail.
- **load_path**: The left and middle flowers load the main stem directly or via short shoots. The lower right flower has its own shoot and the right fork carries three terminal buds and one side bud. Loads reach the broad cut-end section plus the left and right bearing edges.
- **stability**: The sprig rests flat. The projected uniform-density center lies 23.47 mm and 23.52 mm inside the support hull for the two levels. The 37 convex collision pieces reach the same zero-height plane and preserve the bearing edges. Filled areas between petal tips are visible in the simplified collision outline.
- **material_grain_direction**: The bark texture follows each branch with small crosswise marks. Rings face out at the cut end. The petals have a radial pink gradient around the yellow anthers, with darker sepal shapes beneath. All six 1024-square maps match the embedded image channels, including the roughness inversion used for smoothness.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Main stem to left tip | PASS |
| P002 | Right fork | PASS |
| P003 | Left flower shoot | PASS |
| P004 | Lower right flower shoot | PASS |
| P005 | Upper center flower shoot | PASS |
| P006 | Outer left bud shoot | PASS |
| P007 | Outer right bud shoot | PASS |
| P008 | Inner right bud shoot | PASS |
| P009 | Upper left bud shoot | PASS |
| P010 | Central flower | PASS |
| P011 | Lower right flower | PASS |
| P012 | Upper center flower | PASS |
| P013 | Small left flower | PASS |
| P014 | Left terminal bud | PASS |
| P015 | Right terminal bud | PASS |
| P016 | Right side bud | PASS |
| P017 | Outer left bud | PASS |
| P018 | Outer right bud | PASS |
| P019 | Inner right bud | PASS |
| P020 | Upper left bud | PASS |
| P021 | Collision proxy 01 for Main stem to left tip | PASS |
| P022 | Collision proxy 02 for Main stem to left tip | PASS |
| P023 | Collision proxy 03 for Main stem to left tip | PASS |
| P024 | Collision proxy 04 for Main stem to left tip | PASS |
| P025 | Collision proxy 05 for Main stem to left tip | PASS |
| P026 | Collision proxy 06 for Main stem to left tip | PASS |
| P027 | Collision proxy 07 for Main stem to left tip | PASS |
| P028 | Collision proxy 08 for Main stem to left tip | PASS |
| P029 | Collision proxy 09 for Main stem to left tip | PASS |
| P030 | Collision proxy 10 for Main stem to left tip | PASS |
| P031 | Collision proxy 11 for Right fork | PASS |
| P032 | Collision proxy 12 for Right fork | PASS |
| P033 | Collision proxy 13 for Right fork | PASS |
| P034 | Collision proxy 14 for Right fork | PASS |
| P035 | Collision proxy 15 for Right fork | PASS |
| P036 | Collision proxy 16 for Right fork | PASS |
| P037 | Collision proxy 17 for Left flower shoot | PASS |
| P038 | Collision proxy 18 for Left flower shoot | PASS |
| P039 | Collision proxy 19 for Lower right flower shoot | PASS |
| P040 | Collision proxy 20 for Lower right flower shoot | PASS |
| P041 | Collision proxy 21 for Upper center flower shoot | PASS |
| P042 | Collision proxy 22 for Upper center flower shoot | PASS |
| P043 | Collision proxy 23 for Outer left bud shoot | PASS |
| P044 | Collision proxy 24 for Outer right bud shoot | PASS |
| P045 | Collision proxy 25 for Inner right bud shoot | PASS |
| P046 | Collision proxy 26 for Upper left bud shoot | PASS |
| P047 | Collision proxy 27 for Central flower | PASS |
| P048 | Collision proxy 28 for Lower right flower | PASS |
| P049 | Collision proxy 29 for Upper center flower | PASS |
| P050 | Collision proxy 30 for Small left flower | PASS |
| P051 | Collision proxy 31 for Left terminal bud | PASS |
| P052 | Collision proxy 32 for Right terminal bud | PASS |
| P053 | Collision proxy 33 for Right side bud | PASS |
| P054 | Collision proxy 34 for Outer left bud | PASS |
| P055 | Collision proxy 35 for Outer right bud | PASS |
| P056 | Collision proxy 36 for Inner right bud | PASS |
| P057 | Collision proxy 37 for Upper left bud | PASS |
| P058 | Flower and stamen closeup | PASS |
| P059 | Bud and twig closeup | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Main stem to left tip / Right fork | Grow a fork | PASS | Horizontal slices at the mean intersection height give common areas of 46.18 and 56.14 square mm on the full mesh and LOD1. |
| J002 | Main stem to left tip / Left flower shoot | Grow a fork | PASS | Horizontal slices at the mean intersection height give common areas of 46.65 and 51.61 square mm on the full mesh and LOD1. |
| J003 | Main stem to left tip / Lower right flower shoot | Grow a fork | PASS | Horizontal slices at the mean intersection height give common areas of 29.22 and 34.61 square mm on the full mesh and LOD1. |
| J004 | Main stem to left tip / Upper center flower shoot | Grow a fork | PASS | Horizontal slices at the mean intersection height give common areas of 20.94 and 24.52 square mm on the full mesh and LOD1. |
| J005 | Main stem to left tip / Outer left bud shoot | Grow a fork | PASS | Horizontal slices at the mean intersection height give common areas of 17.54 and 20.59 square mm on the full mesh and LOD1. |
| J006 | Main stem to left tip / Upper left bud shoot | Grow a fork | PASS | Horizontal slices at the mean intersection height give common areas of 6.21 and 7.42 square mm on the full mesh and LOD1. |
| J007 | Main stem to left tip / Central flower | Seat blossom | PASS | Horizontal slices at the mean intersection height give common areas of 108.62 and 98.79 square mm on the full mesh and LOD1. |
| J008 | Main stem to left tip / Left terminal bud | Seat bud | PASS | Horizontal slices at the mean intersection height give common areas of 9.97 and 10.16 square mm on the full mesh and LOD1. |
| J009 | Right fork / Outer right bud shoot | Grow a fork | PASS | Horizontal slices at the mean intersection height give common areas of 13.99 and 16.38 square mm on the full mesh and LOD1. |
| J010 | Right fork / Inner right bud shoot | Grow a fork | PASS | Horizontal slices at the mean intersection height give common areas of 9.21 and 10.45 square mm on the full mesh and LOD1. |
| J011 | Right fork / Right terminal bud | Seat bud | PASS | Horizontal slices at the mean intersection height give common areas of 11.77 and 12.14 square mm on the full mesh and LOD1. |
| J012 | Right fork / Right side bud | Seat bud | PASS | Horizontal slices at the mean intersection height give common areas of 41.99 and 34.52 square mm on the full mesh and LOD1. |
| J013 | Left flower shoot / Small left flower | Seat blossom | PASS | Horizontal slices at the mean intersection height give common areas of 12.10 and 12.75 square mm on the full mesh and LOD1. |
| J014 | Lower right flower shoot / Lower right flower | Seat blossom | PASS | Horizontal slices at the mean intersection height give common areas of 23.06 and 24.06 square mm on the full mesh and LOD1. |
| J015 | Upper center flower shoot / Upper center flower | Seat blossom | PASS | Horizontal slices at the mean intersection height give common areas of 22.80 and 24.01 square mm on the full mesh and LOD1. |
| J016 | Outer left bud shoot / Outer left bud | Seat bud | PASS | Horizontal slices at the mean intersection height give common areas of 11.80 and 11.80 square mm on the full mesh and LOD1. |
| J017 | Outer right bud shoot / Outer right bud | Seat bud | PASS | Horizontal slices at the mean intersection height give common areas of 11.36 and 11.17 square mm on the full mesh and LOD1. |
| J018 | Inner right bud shoot / Inner right bud | Seat bud | PASS | Horizontal slices at the mean intersection height give common areas of 7.31 and 7.14 square mm on the full mesh and LOD1. |
| J019 | Upper left bud shoot / Upper left bud | Seat bud | PASS | Horizontal slices at the mean intersection height give common areas of 7.27 and 7.04 square mm on the full mesh and LOD1. |
| J020 | Proxy 01 / 02 | Share a convex end cap | PASS | 112.154 square mm in direct surface contact. |
| J021 | Proxy 02 / 03 | Share a convex end cap | PASS | 88.217 square mm in direct surface contact. |
| J022 | Proxy 03 / 04 | Share a convex end cap | PASS | 94.522 square mm in direct surface contact. |
| J023 | Proxy 04 / 05 | Share a convex end cap | PASS | 72.368 square mm in direct surface contact. |
| J024 | Proxy 05 / 06 | Share a convex end cap | PASS | 72.368 square mm in direct surface contact. |
| J025 | Proxy 06 / 07 | Share a convex end cap | PASS | 45.844 square mm in direct surface contact. |
| J026 | Proxy 07 / 08 | Share a convex end cap | PASS | 37.985 square mm in direct surface contact. |
| J027 | Proxy 08 / 09 | Share a convex end cap | PASS | 34.843 square mm in direct surface contact. |
| J028 | Proxy 09 / 10 | Share a convex end cap | PASS | 18.092 square mm in direct surface contact. |
| J029 | Proxy 11 / 12 | Share a convex end cap | PASS | 50.667 square mm in direct surface contact. |
| J030 | Proxy 12 / 13 | Share a convex end cap | PASS | 36.923 square mm in direct surface contact. |
| J031 | Proxy 13 / 14 | Share a convex end cap | PASS | 36.923 square mm in direct surface contact. |
| J032 | Proxy 14 / 15 | Share a convex end cap | PASS | 28.965 square mm in direct surface contact. |
| J033 | Proxy 15 / 16 | Share a convex end cap | PASS | 18.838 square mm in direct surface contact. |
| J034 | Proxy 17 / 18 | Share a convex end cap | PASS | 25.349 square mm in direct surface contact. |
| J035 | Proxy 19 / 20 | Share a convex end cap | PASS | 28.965 square mm in direct surface contact. |
| J036 | Proxy 21 / 22 | Share a convex end cap | PASS | 21.973 square mm in direct surface contact. |
| J037 | Proxy 03 / 11 | Overlap at a branch, blossom or bud seat | PASS | Found 20 distinct surface intersection samples in the collision FBX. |
| J038 | Proxy 04 / 11 | Overlap at a branch, blossom or bud seat | PASS | Found 30 distinct surface intersection samples in the collision FBX. |
| J039 | Proxy 04 / 17 | Overlap at a branch, blossom or bud seat | PASS | Found 15 distinct surface intersection samples in the collision FBX. |
| J040 | Proxy 05 / 17 | Overlap at a branch, blossom or bud seat | PASS | Found 35 distinct surface intersection samples in the collision FBX. |
| J041 | Proxy 02 / 19 | Overlap at a branch, blossom or bud seat | PASS | Found 18 distinct surface intersection samples in the collision FBX. |
| J042 | Proxy 03 / 19 | Overlap at a branch, blossom or bud seat | PASS | Found 23 distinct surface intersection samples in the collision FBX. |
| J043 | Proxy 07 / 21 | Overlap at a branch, blossom or bud seat | PASS | Found 25 distinct surface intersection samples in the collision FBX. |
| J044 | Proxy 08 / 21 | Overlap at a branch, blossom or bud seat | PASS | Found 21 distinct surface intersection samples in the collision FBX. |
| J045 | Proxy 08 / 23 | Overlap at a branch, blossom or bud seat | PASS | Found 18 distinct surface intersection samples in the collision FBX. |
| J046 | Proxy 09 / 23 | Overlap at a branch, blossom or bud seat | PASS | Found 32 distinct surface intersection samples in the collision FBX. |
| J047 | Proxy 14 / 24 | Overlap at a branch, blossom or bud seat | PASS | Found 15 distinct surface intersection samples in the collision FBX. |
| J048 | Proxy 15 / 24 | Overlap at a branch, blossom or bud seat | PASS | Found 37 distinct surface intersection samples in the collision FBX. |
| J049 | Proxy 15 / 25 | Overlap at a branch, blossom or bud seat | PASS | Found 22 distinct surface intersection samples in the collision FBX. |
| J050 | Proxy 16 / 25 | Overlap at a branch, blossom or bud seat | PASS | Found 28 distinct surface intersection samples in the collision FBX. |
| J051 | Proxy 09 / 26 | Overlap at a branch, blossom or bud seat | PASS | Found 19 distinct surface intersection samples in the collision FBX. |
| J052 | Proxy 10 / 26 | Overlap at a branch, blossom or bud seat | PASS | Found 27 distinct surface intersection samples in the collision FBX. |
| J053 | Proxy 05 / 27 | Overlap at a branch, blossom or bud seat | PASS | Found 37 distinct surface intersection samples in the collision FBX. |
| J054 | Proxy 06 / 27 | Overlap at a branch, blossom or bud seat | PASS | Found 37 distinct surface intersection samples in the collision FBX. |
| J055 | Proxy 20 / 28 | Overlap at a branch, blossom or bud seat | PASS | Found 38 distinct surface intersection samples in the collision FBX. |
| J056 | Proxy 22 / 29 | Overlap at a branch, blossom or bud seat | PASS | Found 39 distinct surface intersection samples in the collision FBX. |
| J057 | Proxy 18 / 30 | Overlap at a branch, blossom or bud seat | PASS | Found 44 distinct surface intersection samples in the collision FBX. |
| J058 | Proxy 10 / 31 | Overlap at a branch, blossom or bud seat | PASS | Found 26 distinct surface intersection samples in the collision FBX. |
| J059 | Proxy 16 / 32 | Overlap at a branch, blossom or bud seat | PASS | Found 22 distinct surface intersection samples in the collision FBX. |
| J060 | Proxy 13 / 33 | Overlap at a branch, blossom or bud seat | PASS | Found 20 distinct surface intersection samples in the collision FBX. |
| J061 | Proxy 14 / 33 | Overlap at a branch, blossom or bud seat | PASS | Found 22 distinct surface intersection samples in the collision FBX. |
| J062 | Proxy 23 / 34 | Overlap at a branch, blossom or bud seat | PASS | Found 25 distinct surface intersection samples in the collision FBX. |
| J063 | Proxy 24 / 35 | Overlap at a branch, blossom or bud seat | PASS | Found 24 distinct surface intersection samples in the collision FBX. |
| J064 | Proxy 25 / 36 | Overlap at a branch, blossom or bud seat | PASS | Found 22 distinct surface intersection samples in the collision FBX. |
| J065 | Proxy 26 / 37 | Overlap at a branch, blossom or bud seat | PASS | Found 25 distinct surface intersection samples in the collision FBX. |
| J066 | Main stem / support plane | Bear the cut end | PASS | The flat lower section shares 276.02 square mm with the collision footprint at full detail and 275.61 square mm at LOD1. |
| J067 | Left branch / support plane | Brace the long fork | PASS | Edge at X -44.71 and Y 70.82 mm coincides with proxies 08 and 09 at zero height. The LOD1 edge shifts less than 1 mm. |
| J068 | Right branch / support plane | Brace the right fork | PASS | Edge at X 33.29 and Y 2.82 mm coincides with proxies 13 and 14 at zero height. The LOD1 edge shifts less than 1 mm. |
| J069 | Central flower / small left flower | Keep neighboring petals separate | PASS | Minimum visible shell clearance 3.74 mm and 3.89 mm at the two levels. |
| J070 | Flower center / petal tips | Show the radial pattern and petal outline | PASS | The principal connected pink area in the public closeup spans 422 by 384 pixels. The five tips fit inside the frame and individual yellow dots and stems are readable. |
| J071 | Outer right bud / supporting twig | Show the attachment in macro panel 3 | PASS | A 296 by 311 pixel pink region sits above the darker base and the branch. Both the contour and attachment are visible. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

枝が花弁の表に出ないよう花を1.25 mm持ち上げ、花糸と花粉の縁を滑らかにした。接写は花全体、つぼみと萼の接合が見える位置に合わせた。
