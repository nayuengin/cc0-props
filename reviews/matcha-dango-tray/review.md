# Independent Adversarial 3D Review — `matcha-dango-tray`

- **Final Verdict**: **PASS** (Round 8)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=3`, `S3=1`
- **Blind Identification**: Three skewers of three-colour hanami dango (pink, white, green) lying on a white paper sheet in a shallow wooden tray with a raised rim. Object and use are clear at once: a Japanese sweet served for snacking.
- **Summary**: Rejected on three S2 findings: visibly polygonal dango, an LOD1 identical to LOD0, and smeared wood grain on the tray lips. Joinery, skewer support, grounding and recognition are sound.

### Structural Review

- **fastening**: PASS - Mitred lips are locked by spline keys, the board is captured 4 mm in the lips and the feet are housed 1 mm in the board.
- **load_path**: PASS - Dango bear on the paper, board and runner feet down to the ground. The skewer paddles bear on the lip.
- **stability**: PASS - Centre of mass is only 16.6 mm high, with a 58.0 mm stability margin.
- **material_grain_direction**: PASS - Grain follows the length of each lip and of the board. Its rendering quality fails separately in F03.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Tray board | PASS |
| P02 | Mitred lips x4 | FAIL |
| P03 | Walnut corner keys x4 | PASS |
| P04 | Runner feet x2 | PASS |
| P05 | Kaishi paper | PASS |
| P06 | Bamboo skewers x3 | PASS |
| P07 | Dango x9 | FAIL |
| P08 | LOD1 export | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Runner feet <-> ground | grounding | PASS | Both feet reach z = 0.0 mm. The lips stop at 6 mm, so the tray stands on its feet as intended. |
| J02 | Runner feet <-> tray board | housed joint | PASS | Feet rise to 9.5 mm and the board underside is at 8.5 mm, so they are housed 1 mm deep. The section shows no gap. |
| J03 | Tray board <-> lips | groove | PASS | The board edge at x = 115 mm runs 4 mm into the lip, whose inner face is at 111 mm. The section confirms the capture. |
| J04 | Lip <-> lip at the corners | mitre with spline key | PASS | Walnut keys with 11 mm legs cross the mitre and show on both outer faces in Macro 3. They are real geometry, not paint. |
| J05 | Skewer <-> three dango | piercing | PASS | The section shows the skewer running through all three balls. The tip leaves the pink ball by about 6 mm. |
| J06 | Skewer paddle <-> tray lip | resting contact | PASS | Paddle underside at 24.8 mm rests on the lip top at 25.0 mm. Macro 2 shows contact without a gap. |
| J07 | Dango <-> kaishi paper | resting contact | PASS | Balls reach down to 16.1 mm and the paper top is at 16.6 mm, which gives a slight soft-contact overlap and no floating. |
| J08 | Kaishi paper <-> tray board | resting contact | PASS | Paper underside at 15.4 mm lies on the board top at 15.5 mm and stays clear of the lips. |

### Findings

- **F01 [S2]** — `All nine dango; Macro 1 and Macro 4`
  - *Observed*: At close range each ball outline is a visible polygon made of straight segments (84 vertices / 164 triangles per ball). The corners are obvious on the pink ball in Macro 1 and on the underside of the white ball in Macro 4.
  - *Impact*: The dango are the main subject and should be soft, continuous curves. The facets break the mochi look when the tray is viewed up close.
  - *Fix*: Model the three balls on each skewer as one closed body of revolution around the skewer, so that no triangles are spent on hidden contact faces, and use about 18-20 radial segments. Simplify the skewers, whose middle section is hidden inside the balls. If this cannot stay under 2000 triangles, move the prop up one budget tier instead of keeping polygonal balls.
- **F02 [S2]** — `LOD1 FBX; metrics.json and export comparison, middle panel`
  - *Observed*: LOD1 has 1984 triangles and 1040 vertices, exactly the same as LOD0. No reduction took place, yet the metadata lists has_lod1 = true.
  - *Impact*: The LOD1 file adds download size and an LOD slot but gives no performance benefit.
  - *Fix*: Author a real LOD1 at roughly 50-65 % of LOD0, for example balls with about 10 radial segments, simpler skewers and no bevels on lips and feet. Confirm in metrics.json that lod1_triangles is lower than triangles.
- **F03 [S2]** — `Outer faces of the tray lips; Macro 3, Macro 4, front lip in the hero view`
  - *Observed*: The cedar grain turns into blurred blotches with ragged, stair-stepped edges along the lower half of the lips. It looks like peeling veneer or a smear rather than wood grain.
  - *Impact*: The front lip is the surface nearest to the viewer, and its material breaks down at close range. It also reads as damage on a tray that should look clean.
  - *Fix*: Replace the large distorted noise with fine, straight grain lines along each lip, remove the hard light/dark threshold, and raise the texel density of the lips with a larger UV share or a 1024 px map.
- **F04 [S3]** — `Kaishi paper; top view, Macro 1 to Macro 3`
  - *Observed*: Only the two corners on the +Y side are clipped and the sheet outline is uneven, so the fold reads as a cutting error. The paper edge also renders as a thin black line.
  - *Impact*: The folded-paper detail is not convincing, and the dark edge looks like a gap under the sheet.
  - *Fix*: Use square corners and offset the upper leaf by a few millimetres with a visible fold on one side. Bake the paper edge in the paper colour with lighter ambient occlusion.

## Round 2 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=1`
- **Blind Identification**: Three skewers of pink, white and green dango lying side by side on white paper in a shallow wooden tray, with the flat skewer handles resting on the rim. Recognised at once as hanami dango served for eating.
- **Summary**: Rejected because the dango, the main subject, still have visibly polygonal outlines at close range. The other two round-1 S2 findings are resolved (LOD1 now has 26 % fewer triangles than LOD0, and the lip grain is straight and clean), and joinery, support and grounding are sound.

### Structural Review

- **fastening**: PASS - Spline keys lock the mitred lips, the lips hold the board in a 4 mm groove, and the feet are housed 1 mm in the board.
- **load_path**: PASS - The dango bear on the paper, board and feet down to the ground, and the skewer paddles bear on the lip.
- **stability**: PASS - The centre of mass is 16.5 mm high, with a 57.8 mm margin.
- **material_grain_direction**: PASS - Fine, straight grain runs along each lip and along the board. The blotches from round-1 F03 are gone.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Tray board | PASS |
| P02 | Mitred lips x4 | PASS |
| P03 | Walnut corner keys x4 | PASS |
| P04 | Runner feet x2 | PASS |
| P05 | Kaishi paper | PASS |
| P06 | Bamboo skewers x3 | PASS |
| P07 | Dango x9 | FAIL |
| P08 | FBX, LOD1 and GLB exports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Runner feet <-> Ground | grounding | PASS | Both feet start at z = 0.0 mm. The lips stop at 6 mm, so the tray stands on its feet as intended. |
| J02 | Runner feet <-> Tray board | housed joint | PASS | The feet rise to 9.5 mm and the board underside is at 8.5 mm, so they are housed 1 mm deep. |
| J03 | Tray board <-> Lips | groove | PASS | The board edge at x = 115 mm sits 4 mm inside the lip, whose inner face is at 111 mm. The lengthwise section confirms it. |
| J04 | Lip <-> Lip at the corners | mitre with spline key | PASS | Keys with 11 mm legs cross each mitre and show on both outer faces in Macro 3. They are separate solid parts, not paint. |
| J05 | Skewers <-> Dango | piercing | PASS | The lengthwise section shows the skewer running through all three balls, and the tip leaves the pink ball by about 6 mm. One ball in the crosswise section has a small dark dot at the skewer; metrics report no open edges, so I treat it as an artefact of the cut view. |
| J06 | Skewer paddles <-> Lip | resting contact | PASS | The paddle underside at 24.8 mm meets the lip top at 25.0 mm. Macro 2 shows contact without a gap. |
| J07 | Dango <-> Kaishi paper | resting contact | PASS | The balls reach down to 16.4 mm and the paper top is at 16.6 mm, so they rest with slight soft contact and do not float. |
| J08 | Kaishi paper <-> Tray board | resting contact | PASS | The paper underside at 15.4 mm lies on the board top at 15.5 mm, clear of the lips. |

### Findings

- **F01 [S2]** — `All nine dango; outlines in Macro 1 and Macro 4`
  - *Observed*: Round-1 F01 is improved but not resolved. Each ball outline is still a polygon of roughly 18 straight sides with visible corners, clearest around the front pink ball in Macro 1 and along the underside of the white ball in Macro 4. A three-ball skewer has 520-528 triangles, against 3 x 164 = 492 in round 1.
  - *Impact*: The dango are the main subject and should look soft and round. When the tray is held up close, they still look like low-polygon spheres.
  - *Fix*: Use about 450-500 triangles per ball so that each outline corner turns by about 14 degrees instead of roughly 20, and keep the hidden contact faces removed. The 18-20 segments suggested in round 1 turn out to be too few at this distance. Nine balls at the new density do not fit under 2000 triangles, so move the prop to the medium tier (cap 5000); the tray, paper and skewers use only 418, so the total stays below 5000. Confirm the result in Macros 1 and 4.
- **F02 [S3]** — `Skewer paddles (Macro 2) and right half of the corner key (Macro 3)`
  - *Observed*: The pale strip on the upper face of each paddle has a ragged, torn-looking edge. The corner key shows a similar pale patch on its right half.
  - *Impact*: At close range the paddles look as if varnish were peeling, and the key can be mistaken for an open slot. Neither stands out at normal distance.
  - *Fix*: Use straight lengthwise bamboo fibres on the paddles without a hard light/dark edge, and give the key an even walnut tone.

## Round 3 — REJECT

- **Reviewed At**: `2026-12-25T00:00:00Z`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=1`
- **Blind Identification**: Three skewers of pink, white and green dango lying on white paper in a shallow wooden tray, with the flat ends of the skewers resting on the rim. Recognised at once as hanami dango served for eating.
- **Summary**: Rejected because the S2 finding from round 2 is still open: the dango, the main subject, have the same triangle counts and the same visibly polygonal outlines at close range. Joinery, support, grounding and all three exports are sound, and no regressions were found.

### Structural Review

- **fastening**: PASS - Spline keys lock the mitred corners, the lips hold the board in a 4 mm groove, and the feet are housed 1 mm in the board.
- **load_path**: PASS - The dango rest on the paper, board and feet, and the skewer paddles rest on the lip.
- **stability**: PASS - The centre of mass is 16.5 mm high, with a 57.8 mm stability margin.
- **material_grain_direction**: PASS - The grain runs along each lip and along the length of the board.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Tray board | PASS |
| P02 | Mitred lips x4 | PASS |
| P03 | Walnut corner keys x4 | PASS |
| P04 | Runner feet x2 | PASS |
| P05 | Kaishi paper | PASS |
| P06 | Bamboo skewers x3 | PASS |
| P07 | Dango x9 | FAIL |
| P08 | FBX, LOD1 and GLB exports | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | Runner feet <-> Ground | grounding | PASS | Both feet start at z = 0.0 mm and the lips stop at 6 mm, so the tray stands on its feet. |
| J02 | Runner feet <-> Tray board | housed joint | PASS | The feet rise to 9.5 mm and the board underside is at 8.5 mm, so they are housed 1 mm deep. The thin dark line between board and foot in the crosswise section falls in this overlap, so I read it as an artefact of the cut view and not as a gap. |
| J03 | Tray board <-> Lips | groove | PASS | The board edges run 4 mm into the lips on all four sides (board edge at x = 115 mm, inner lip face at 111 mm). |
| J04 | Lip <-> Lip at the corners | mitre with spline key | PASS | Separate solid keys with 11 mm legs cross each mitre and show on both outer faces in Macro 3. |
| J05 | Skewers <-> Dango | piercing | PASS | The lengthwise section shows the skewer running through all three balls, and the tip leaves the pink ball by about 6 mm. The small dark dot in one ball of the crosswise section is at the skewer; the mesh has no open edges, so I treat it as an artefact of the cut view. |
| J06 | Skewer paddles <-> Lip | resting contact | PASS | The paddle underside at 24.8 mm meets the lip top at 25.0 mm, and Macro 2 shows contact without a gap. |
| J07 | Dango <-> Kaishi paper | resting contact | PASS | The balls reach down to 16.4 mm and the paper top is at 16.6 mm, so they rest on the paper and do not float. |
| J08 | Kaishi paper <-> Tray board | resting contact | PASS | The paper underside at 15.4 mm lies on the board top at 15.5 mm, and the paper stays clear of the lips. |

### Findings

- **F01 [S2]** — `All nine dango; outlines in Macros 1 and 4 of 04_closeup_joints.png`
  - *Observed*: Round 2 F01 is not resolved. The ball outlines are still polygons with clearly visible corners, most obvious on the front pink ball in Macro 1 and along the underside of the white ball in Macro 4. The triangle counts are the same as in round 2: 528, 524 and 520 per three-ball skewer (about 175 per ball) and 1990 in total. The prop is also still in the small tier (cap 2000).
  - *Impact*: The dango are the main subject and should look soft and round. When the tray is held close, they look like low-polygon spheres.
  - *Fix*: Move the prop to the medium tier (cap 5000) and build each ball with 450-500 triangles, so that each outline corner turns by about 14 degrees instead of roughly 20. With the 418 triangles used by the tray, paper and skewers, the total comes to 4468-4918. Keep the three balls of each skewer merged so that no triangles are spent on hidden contact faces, and rebuild LOD1 from the new mesh. Then check that the outlines look round in Macros 1 and 4.
- **F02 [S3]** — `Skewer paddles (Macro 2) and right half of the corner key (Macro 3)`
  - *Observed*: Unchanged from round 2 F02. The pale strip on top of each paddle has a ragged edge, and the right half of the corner key has a pale patch.
  - *Impact*: At close range the paddles look as if varnish were peeling, and the key can be mistaken for an open slot. Neither stands out at normal distance.
  - *Fix*: Optional: give the paddles straight lengthwise fibres without a hard light/dark edge, and give the key an even walnut tone.

## Round 4 — REJECT

- **Reviewed At**: `2026-12-27T08:02:11Z`
- **Severity**: `S0=0`, `S1=4`, `S2=1`, `S3=0`
- **Blind Identification**: 5de08f9554.png　第一印象は、細長い木の盆に白い敷き紙を敷き、桃・白・若草色の三色団子を一串載せた和菓子。串の右端を持って食べる。団子はやや艶のある柔らかそうな餅、串は淡い竹か木、盆は明るい木目で四隅に濃い継ぎ目が見える。団子の下側が少し平たく、緑の球の縁にはわずかな角が見える。串の持ち手が右の縁に重なって見え、盆の下に影と隙間がある。串が縁に刺さっていないか、盆を何が支えているかはこの絵では分からない。明確な欠落や大きな形の崩れは見当たらない。
- **Summary**: 木盆に載せた三色団子と識別でき、両脚とコライダーは接地し、三角形数も上限内だった。底板と縁・脚・四隅の継ぎ材の干渉、LOD1での団子と紙の貫通、桃色の団子の輪郭の折れを確認したため、S1が4件、S2が1件でREJECTとする。

### Structural Review

- **fastening**: FAIL - 以下の実物座標は書き出しの(X,−Z,Y)をmmに換算。原点は底面中心、+Zは上、−Yは手前。05の切断色だけでは隠れた受け溝を判別できないため、書き出しの閉形状14個を分離し同じ平面で切断した。底板と四辺、脚と底板、四隅の継ぎ材と縁の内部が重なる。留め面に外から見えるちらつきは確認していない。
- **load_path**: FAIL - 通常版は餅の底の33三角形が計567.754 mm²で紙に載り、紙は底板に載る。串の持ち手は右縁で支えられる。底板を支える両脚の上端と四辺の縁には荷重を受ける段や溝がなく、材同士が食い込む。LOD1は紙と餅の水平な接触面を失う。
- **stability**: PASS - 静置時の支持範囲はX=±78.4、Y=±29 mm。各部を等密度とし重複体積を含めた重心は通常版で(−6.55,0.01,16.53) mm、LOD1で(−6.53,0.01,16.52) mm。投影点から支持範囲の端までいずれも最短28.99 mm。団子の密度を他の3倍と仮定しても通常版の重心Xは−13.86 mmで範囲内。動的な転倒や衝突は未検証。
- **material_grain_direction**: PASS - UV0で色画像の輝度勾配を実物の向きに戻すと、底板と前後の縁ではX、左右の縁と脚ではYに木目が通る。串の繊維は軸方向。02と03で角の留め、脚、紙の段、串の幅の変化を判別できる。04では淡い串、木目の濃い盆、白い紙、しっとりした三色の餅が区別でき、食品や紙に汚れは見えない。

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | 盆の底板（230 × 72 × 7 mm、F01・F02・F03） | FAIL |
| P02 | 手前縁（−Y、高さ19 mm、F01・F03） | FAIL |
| P03 | 右縁（+X、高さ19 mm、F01・F03） | FAIL |
| P04 | 奥縁（+Y、高さ19 mm、F01・F03） | FAIL |
| P05 | 左縁（−X、高さ19 mm、F01・F03） | FAIL |
| P06 | 左手前の継ぎ材（三角柱、厚さ1.3 mm、F03） | FAIL |
| P07 | 右手前の継ぎ材（三角柱、厚さ1.3 mm、F03） | FAIL |
| P08 | 右奥の継ぎ材（三角柱、厚さ1.3 mm、F03） | FAIL |
| P09 | 左奥の継ぎ材（三角柱、厚さ1.3 mm、F03） | FAIL |
| P10 | 左脚（12.8 × 58 × 9.5 mm、F02） | FAIL |
| P11 | 右脚（12.8 × 58 × 9.5 mm、F02） | FAIL |
| P12 | 折り重ねた敷き紙（Z=15.5、16.0、16.15、16.6 mmの段差） | PASS |
| P13 | 串（先端・軸・平たい持ち手は連続した閉形状） | PASS |
| P14 | 桃色の団子（3色で一続きの表面、F04・F05） | FAIL |
| P15 | 白色の団子（3色で一続きの表面、LOD1でF04） | FAIL |
| P16 | 若草色の団子（3色で一続きの表面、LOD1でF04） | FAIL |
| P17 | 凸コライダー（38頂点、72三角形、全頂点の面外への最大偏差1.5×10⁻¹⁴ mm未満） | PASS |
| P18 | 寸法・原点・軸（各形式の底面中心は原点、FBXのUnitScaleFactor=100、GLBもm単位で+Yが上） | PASS |
| P19 | 小物の三角形数（上限2,000。FBXとGLBは各1,796、LOD1は1,294） | PASS |
| P20 | 外面と法線（03の外面に赤なし。面法線と各頂点法線の内積の最小値はFBX 0.83174、GLB 0.83173、LOD1 0.83174、コライダー0.75685。各閉形状の符号付き体積は正） | PASS |
| P21 | UV0・UV1（全3形式で範囲外、反転、縮退、面積のある重複は各0。1024換算の最小島間距離は順に15.35、27.90 px。03と04で模様の著しい伸びなし） | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 底板 <-> 手前縁 | mortise | FAIL | (0,−34,10) mmは両材の内部。中央断面の共通面積27.912 mm²。底板の端を受ける溝がない。 |
| J02 | 底板 <-> 右縁 | mortise | FAIL | (113,0,10) mmは両材の内部。中央断面の共通面積27.912 mm²。底板の端を受ける溝がない。 |
| J03 | 底板 <-> 奥縁 | mortise | FAIL | (0,34,10) mmは両材の内部。中央断面の共通面積27.912 mm²。底板の端を受ける溝がない。 |
| J04 | 底板 <-> 左縁 | mortise | FAIL | (−113,0,10) mmは両材の内部。中央断面の共通面積27.912 mm²。底板の端を受ける溝がない。 |
| J05 | 手前縁 <-> 左縁 | miter | FAIL | 左手前の留め面は各側6三角形が逆向きに一致。接触面は内部に収まる。留め面をまたぐ継ぎ材の受けがなく、両縁の固定は成立しない。 |
| J06 | 左手前の継ぎ材 <-> 手前縁 | fastener | FAIL | (-117,-39,15.9) mmは両材の内部。Z=15.9 mmで29.7025 mm²が重なる。 |
| J07 | 左手前の継ぎ材 <-> 左縁 | fastener | FAIL | (-118,-38,15.9) mmは両材の内部。Z=15.9 mmで29.7025 mm²が重なる。 |
| J08 | 左手前の継ぎ材 <-> 底板 | clearance | FAIL | (-114.8,-35.8,15.2) mmは両材の内部。Z=15.2 mmで0.405 mm²が重なる。 |
| J09 | 手前縁 <-> 右縁 | miter | FAIL | 右手前の留め面は各側6三角形が逆向きに一致。接触面は内部に収まる。留め面をまたぐ継ぎ材の受けがなく、両縁の固定は成立しない。 |
| J10 | 右手前の継ぎ材 <-> 手前縁 | fastener | FAIL | (117,-39,15.9) mmは両材の内部。Z=15.9 mmで29.7025 mm²が重なる。 |
| J11 | 右手前の継ぎ材 <-> 右縁 | fastener | FAIL | (118,-38,15.9) mmは両材の内部。Z=15.9 mmで29.7025 mm²が重なる。 |
| J12 | 右手前の継ぎ材 <-> 底板 | clearance | FAIL | (114.8,-35.8,15.2) mmは両材の内部。Z=15.2 mmで0.405 mm²が重なる。 |
| J13 | 奥縁 <-> 右縁 | miter | FAIL | 右奥の留め面は各側6三角形が逆向きに一致。接触面は内部に収まる。留め面をまたぐ継ぎ材の受けがなく、両縁の固定は成立しない。 |
| J14 | 右奥の継ぎ材 <-> 奥縁 | fastener | FAIL | (117,39,15.9) mmは両材の内部。Z=15.9 mmで29.7025 mm²が重なる。 |
| J15 | 右奥の継ぎ材 <-> 右縁 | fastener | FAIL | (118,38,15.9) mmは両材の内部。Z=15.9 mmで29.7025 mm²が重なる。 |
| J16 | 右奥の継ぎ材 <-> 底板 | clearance | FAIL | (114.8,35.8,15.2) mmは両材の内部。Z=15.2 mmで0.405 mm²が重なる。 |
| J17 | 奥縁 <-> 左縁 | miter | FAIL | 左奥の留め面は各側6三角形が逆向きに一致。接触面は内部に収まる。留め面をまたぐ継ぎ材の受けがなく、両縁の固定は成立しない。 |
| J18 | 左奥の継ぎ材 <-> 奥縁 | fastener | FAIL | (-117,39,15.9) mmは両材の内部。Z=15.9 mmで29.7025 mm²が重なる。 |
| J19 | 左奥の継ぎ材 <-> 左縁 | fastener | FAIL | (-118,38,15.9) mmは両材の内部。Z=15.9 mmで29.7025 mm²が重なる。 |
| J20 | 左奥の継ぎ材 <-> 底板 | clearance | FAIL | (-114.8,35.8,15.2) mmは両材の内部。Z=15.2 mmで0.405 mm²が重なる。 |
| J21 | 左脚 <-> 底板 | mortise | FAIL | X=-72 mm。Z=8.5〜9.5 mmの1 mm分が底板内。脚の上端全面に対応する座ぐりがない。 |
| J22 | 左脚 <-> 床 | grounding | PASS | X=-78.4〜-65.6、Y=−29〜29 mm。下面2三角形がZ=0、接地面積742.4 mm²。 |
| J23 | 右脚 <-> 底板 | mortise | FAIL | X=72 mm。Z=8.5〜9.5 mmの1 mm分が底板内。脚の上端全面に対応する座ぐりがない。 |
| J24 | 右脚 <-> 床 | grounding | PASS | X=65.6〜78.4、Y=−29〜29 mm。下面2三角形がZ=0、接地面積742.4 mm²。 |
| J25 | 敷き紙 <-> 底板 | resting | PASS | Z=15.5 mmで下面8,034 mm²を全面支持。底板からのはみ出し0 mm²。Z=15.51 mmの縁内面と紙底面の投影の最短距離3.55 mm。 |
| J26 | 串の持ち手 <-> 右縁 | resting | PASS | 04右上。右縁の天端X=113.8〜118.6 mmに、(116.543,−0.468,25)〜(116.392,6.730,25) mmの線分7.2 mmが接する。Y=3 mm断面で距離0、共通面積0。 |
| J27 | 桃色の団子 <-> 串 | skewering | PASS | X=-65 mmで串の断面9.125 mm²全体が餅の中。通常版で串から餅の外周まで最短13.83 mm。LOD1も軸の露出なし。 |
| J28 | 桃色の団子 <-> 敷き紙（FBX・GLB） | resting | PASS | 04右下。Z=16.6 mmの水平面で99.244 mm²が紙面の内側に接し、紙面下の頂点は0。 |
| J29 | 桃色の団子 <-> 敷き紙（LOD1） | resting | FAIL | 紙面より下に4頂点。最大深さ0.022251 mm。紙面下の部分をXYに投影した面積は92.068 mm²。 |
| J30 | 白色の団子 <-> 串 | skewering | PASS | X=-33 mmで串の断面9.125 mm²全体が餅の中。通常版で串から餅の外周まで最短12.87 mm。LOD1も軸の露出なし。 |
| J31 | 白色の団子 <-> 敷き紙（FBX・GLB） | resting | PASS | 04右下。Z=16.6 mmの水平面で190.802 mm²が紙面の内側に接し、紙面下の頂点は0。 |
| J32 | 白色の団子 <-> 敷き紙（LOD1） | resting | FAIL | 紙面より下に5頂点。最大深さ0.017751 mm。紙面下の部分をXYに投影した面積は183.672 mm²。 |
| J33 | 若草色の団子 <-> 串 | skewering | PASS | X=-2 mmで串の断面9.125 mm²全体が餅の中。通常版で串から餅の外周まで最短11.94 mm。LOD1も軸の露出なし。 |
| J34 | 若草色の団子 <-> 敷き紙（FBX・GLB） | resting | PASS | 04右下。Z=16.6 mmの水平面で277.707 mm²が紙面の内側に接し、紙面下の頂点は0。 |
| J35 | 若草色の団子 <-> 敷き紙（LOD1） | resting | FAIL | 紙面より下に7頂点。最大深さ0.015719 mm。紙面下の部分をXYに投影した面積は268.793 mm²。 |
| J36 | 串先 <-> 桃色の団子の外側 | clearance | PASS | 先端は(−86.488,−1.120,32.473) mm。中心線が通常版の餅に入るまで5.834 mm、抜けるまで101.229 mm。くびれのX=−49、−17 mmでも軸は完全に内側にあり、外周まで各4.43、4.86 mm。 |
| J37 | コライダー <-> 床 | grounding | PASS | 底の4点は(±78.4,±29,0) mmで両脚外端と一致。凸包が脚の間を含むため床面の面積は9,094.4 mm²。最低点の高さは表示形状と同じ。 |
| J38 | FBX <-> GLB | export_parity | PASS | バイナリを独立に再読込。926頂点と1,686頂点で、向き込みの全1,796三角形の位置は一致。寸法0.2402 × 0.0822 × 0.047907 m。法線成分の最大差5.93×10⁻⁵、UV成分は2.99×10⁻⁸未満。GLBの法線と接線の内積の絶対値は最大0.000119で、0.0001を超える面頂点は37個。06のFBXとの最大画素差は8 bitで2。 |
| J39 | FBX <-> LOD1 | export_parity | FAIL | LOD1は675頂点、高さ0.048058 m。団子以外の頂点配置と面法線方向は維持。06の440 × 380 pxの再読込画像でFBXとの最大チャンネル差は18、10超は32画素。紙との接点の違いは実物の頂点と切断面で確認した（F04）。 |
| J40 | FBX・LOD1・GLB <-> 材質と画像 | material_binding | PASS | 3形式とも1材質。FBXとLOD1の相対画像参照を解決。GLB内のベースカラー、法線、AO・粗さ・金属度の各チャンネルは1024角の対応画像と画素一致。04の近接4枚は各640 × 480 pxで元タイルと画素一致し、等倍とOpenCVで確認。 |

### Findings

- **F01 [S1]** — `底板と前後左右の縁。05および通常版FBX・GLB、LOD1のX=0、Y=0断面。`
  - *Observed*: 底板は8頂点の直方体でX=±115、Y=±36、Z=8.5〜15.5 mm。Z=10 mmで前後の縁は|Y|=32〜41、左右の縁は|X|=111〜120 mmを占める。底板の端は各縁の内部に4 mm入り、上面でも約3.824 mm重なる。各断面の重複は27.912 mm²。両側の輪郭は途切れず、底板の厚さに合う受け溝がない。
  - *Impact*: 四辺とも底板と縁の木材が同じ体積を占める。底板を受け止める溝の底や肩が成立していない。
  - *Fix*: 板厚7 mmと縁の内側の傾きに合わせ、四辺の内面に底板の端を受ける溝を切る。留め部まで溝をつなぎ、角の継ぎ材と干渉させず、底板を支える下面を残す。
- **F02 [S1]** — `左右の脚と底板の下面。02の底面と05、3形式のY=0断面、X=±72 mm付近。`
  - *Observed*: 底板下面はZ=8.5 mm、両脚の上面はZ=9.5 mm。脚と底板はいずれも直方体で、(±72,0,9) mmは双方の内部。左右とも12.8 × 58 mmの上面全体が1 mm入り込み、共通体積は片脚742.4 mm³。底板側には凹みも固定具もない。
  - *Impact*: 脚は床に着いているが、荷重を受ける上端をその形のまま底板に組み付けられない。
  - *Fix*: 底板下面に両脚の上端が収まる深さ1 mmの座ぐりを設け、側壁と受け面を成形する。脚の下面はZ=0を保ち、受け面への着座と共通体積の解消を確認する。
- **F03 [S1]** — `四隅の留め継ぎと濃色の継ぎ材。04右上・左下、3形式のZ=15.9、15.2 mm断面。`
  - *Observed*: 各継ぎ材はZ=15〜16.3 mmの三角柱。右奥では(118,38,15.9) mmが右縁、(117,39,15.9) mmが奥縁と継ぎ材の双方に入る。他の3隅でもX・Yの符号を変えて同じ結果。Z=15.9 mmの共通面積は隣接する縁ごとに29.7025 mm²。Z=15.2 mmでは底板とも各隅0.405 mm²重なる。留めの端面は上下に連続し、切り欠きがない。
  - *Impact*: 外から見える継ぎ材を挿し込む空間が両方の縁にない。継ぎ材の内側は底板にも干渉する。
  - *Fix*: 両方の留め面をまたぐ厚さ1.3 mmの差し込み溝を成形する。底板に届く部分は継ぎ材の奥行きか位置を調整し、四隅とも縁の両側に掛かる形を残す。
- **F04 [S1]** — `LOD1の三色の団子と敷き紙上面。04右下、06中央に対応する_lod1.fbxのZ=16.600 mm付近。`
  - *Observed*: 紙の上面はZ=16.59999974 mm。LOD1の最低点は桃(−64.005166,5.377819,16.577749)、白(−25.116650,1.953577,16.582249)、若草(−11.504420,2.443862,16.584281) mm。紙面下の頂点は順に4、5、7個で、全て紙の上面の範囲内。水平に載る面は通常版の33三角形から0になる。
  - *Impact*: LOD1では3個とも紙を横切る。最大深さは0.022251 mmと微小で、06の比較画像から見た目の差は判定できない。実測で確認した貫通をS1とした。
  - *Fix*: LOD1生成時に紙面に載る底の輪郭と水平面を維持し、接地頂点の高さを紙上面と一致させる。3個ごとに紙面下の頂点がなく、接触面積が残ることを再読込後に確認する。
- **F05 [S2]** — `04左上、桃色の団子の右輪郭。シート左上原点で(506,293) px付近。等倍のcu_00.png内では(494,243) px付近。`
  - *Observed*: 等倍で桃色の輪郭に直線が連なり、白い団子の手前で角が見える。OpenCVで元タイルの色境界（R−2G+B=19）を水平に補間した。Y=145〜174、175〜205、206〜241、245〜275 pxで各直線へのX方向の最大残差は0.35 px未満。鉛直からの傾きが順に+24.43°、+12.59°、+1.28°、−14.60°となり、最後の折れは約15.9°。
  - *Impact*: 大写しの主役の丸い外形に、滑らかな陰影でも消えない多角形の角が見える。
  - *Fix*: 桃色の団子の外周で長い辺が続く箇所に分割を配分し、断面の丸みに沿って頂点を置き直す。小物上限2,000三角形と底の接触面を維持し、同一の近接画角で折れを確認する。

## Round 5 — REJECT

- **Reviewed At**: `2026-12-27T08:21:16Z`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: 細長い浅い木の盆に白い敷き紙を置き、桃色・白・よもぎ色の三色団子を一串載せた和菓子の盛り付けに見える。右へ伸びる淡い竹色の柄を持って食べる。枠と底板には木目、角には濃い継ぎ目があり、団子には柔らかな艶と少し平らな底が見える。全景で明白な破綻は見えない。串の先が右の縁に重なって見え、盆の下にも影の隙間がある。串と縁の干渉、団子と紙の接触、盆の支持はこの角度だけでは判別できない。
- **Summary**: REJECT。前後の内壁と底板溝がUVを共有し、配布AOにも両長辺を走る値0の帯があるため、S2を1件とした。

### Structural Review

- **fastening**: PASS - 底板の四辺を溝に入れて枠を閉じ、留めの外からかんざしを入れ、底面の二つの座に脚をはめる組み順が成立する。かんざしの厚さは1.6。外せば角をまたぐ拘束を失う。Z=17.401、18.123、18.999の全四隅で切り欠きと材の微小な断面重複は片側最大0.00001771 mm²。座標の丸め相当で、外に抜ける交差や露出面のちらつきは認めない。
- **load_path**: PASS - 三玉と串の合成体積中心の投影(−29.980,0.063)は紙に載る三面の支持範囲内。柄は右縁にも載る。紙と枠から底板、左右の脚、床へ荷重が伝わる。紙・食品・串は載せる部品として検査した。
- **stability**: PASS - 支持凸包はX=±78.4、Y=±29。元の多角形ごとの頂点平均を面積で重み付けすると中心(−5.284,0.176,15.302)、余裕28.824で記録と丸め一致。閉成分の等密度体積を合算すると中心(−6.965,0.011,16.840)、余裕28.989。串と食品の共有体積は両方に含む。LOD1は28.989、空盆29.000、団子だけ密度3倍で28.993。左脚を除くと残る支持面から70.86、右脚を除くと56.56外れる。
- **material_grain_direction**: PASS - 近接像とUV0から実寸に戻した明度勾配で確認。底板と前後枠の木目はX、左右枠と脚はY、串は傾いた軸に沿う。底板上面の平均絶対勾配は繊維方向0.41、横断10.71階調/mm。かんざし上面はX方向が緩やかで、短辺側に木口が見える。UVの重複はF01。

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | 底板 | PASS |
| P02 | 手前の長辺枠（−Y） | FAIL |
| P03 | 左手前のかんざし | PASS |
| P04 | 右の短辺枠（＋X） | FAIL |
| P05 | 右手前のかんざし | PASS |
| P06 | 奥の長辺枠（＋Y） | FAIL |
| P07 | 右奥のかんざし | PASS |
| P08 | 左の短辺枠（−X） | FAIL |
| P09 | 左奥のかんざし | PASS |
| P10 | 左の脚 | PASS |
| P11 | 右の脚 | PASS |
| P12 | 折った敷き紙 | PASS |
| P13 | 先端から平柄までの串 | PASS |
| P14 | 桃・白・緑の団子（三玉一体） | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | P01 <-> P02 | groove | PASS | Y=−36 で底板の端が溝の奥に届く。Z=8.5～15.5、差し込み4、背に残る木厚5。上下面の重なりは各約904 mm²、奥面は約1610 mm²。枠のUVはF01。 |
| J02 | P01 <-> P04 | groove | PASS | X=115 で底板の端が溝の奥に届く。Z=8.5～15.5、差し込み4、背に残る木厚5。上下面の重なりは各約272 mm²、奥面は約504 mm²。枠のUVはF01。 |
| J03 | P01 <-> P06 | groove | PASS | Y=36 で底板の端が溝の奥に届く。Z=8.5～15.5、差し込み4、背に残る木厚5。上下面の重なりは各約904 mm²、奥面は約1610 mm²。枠のUVはF01。 |
| J04 | P01 <-> P08 | groove | PASS | X=−115 で底板の端が溝の奥に届く。Z=8.5～15.5、差し込み4、背に残る木厚5。上下面の重なりは各約272 mm²、奥面は約504 mm²。枠のUVはF01。 |
| J05 | P02 <-> P08 / P03 | miter and spline | PASS | 角のXY=(−120,−41)。留め継ぎを横断する三角材が両方の切り欠きに入る。Z=17.4と19の両面で各枠との受け面積が約29.70 mm²。外側への出は各軸0.10。 |
| J06 | P02 <-> P04 / P05 | miter and spline | PASS | 角のXY=(120,−41)。留め継ぎを横断する三角材が両方の切り欠きに入る。Z=17.4と19の両面で各枠との受け面積が約29.70 mm²。外側への出は各軸0.10。 |
| J07 | P04 <-> P06 / P07 | miter and spline | PASS | 角のXY=(120,41)。留め継ぎを横断する三角材が両方の切り欠きに入る。Z=17.4と19の両面で各枠との受け面積が約29.70 mm²。外側への出は各軸0.10。 |
| J08 | P06 <-> P08 / P09 | miter and spline | PASS | 角のXY=(−120,41)。留め継ぎを横断する三角材が両方の切り欠きに入る。Z=17.4と19の両面で各枠との受け面積が約29.70 mm²。外側への出は各軸0.10。 |
| J09 | P01 <-> P10 | mortise | PASS | X=−72、Y=±29まで。Z=8.5～9.5の掘り込みに深さ1入り、天面742.40 mm²全域と四側面が受けに一致。残る板厚6。 |
| J10 | P10 <-> 床 | grounding | PASS | X=−72を中心に12.8×58。下端Z=0に底面742.40 mm²の全域が載る。 |
| J11 | P01 <-> P11 | mortise | PASS | X=72、Y=±29まで。Z=8.5～9.5の掘り込みに深さ1入り、天面742.40 mm²全域と四側面が受けに一致。残る板厚6。 |
| J12 | P11 <-> 床 | grounding | PASS | X=72を中心に12.8×58。下端Z=0に底面742.40 mm²の全域が載る。 |
| J13 | P01 <-> P12 | resting | PASS | Z=15.5。敷き紙の下面8034.00 mm²はすべて板上。上端Z=16.6までに16.0と16.15の折り返しがある。 |
| J14 | P12 <-> P14 | resting | PASS | Z=16.6の三つの平坦部は紙の上面内。桃・白・緑の順に中心XYは(−63.993,−0.649)、(−33,0)、(−2.007,0.649)。面積は本体97.68、190.80、276.71 mm²、LOD1は90.37、179.42、264.39 mm²。 |
| J15 | P13 <-> P14 | skewering | PASS | 串の先(−86.488,−1.120,32.473)から平柄まで閉じた一体形状。軸はX=−80.650～14.647で生地を通る。内部X=−79.51～13.51を95断面で検査し、本体とLOD1とも串断面のはみ出し面積0。X=−48.3、−17.4のくびれでも串から外皮まで最短4.28、4.12。食品に串を通す用途と整合。 |
| J16 | P13 <-> P04 | resting | PASS | 柄の最低稜線(116.543,−0.468,25)～(116.392,6.730,25)の全長7.20が幅4.8の縁上面内。高さ差0、最寄りの縁まで2.057。末端はZ=25.049に上がり、柄は取り上げられる。 |
| J17 | 凸コライダー <-> 床 | grounding | PASS | Z=0の底面9094.40 mm²と両脚の接地面の凸包との対称差0 mm²。脚間の空間は凸包内に含まれる。 |

### Findings

- **F01 [S2]** — `P02・P06の内壁下端と底板溝の奥。X=約−111～111、|Y|=32.000～32.171、Z=15.500～16.365。FBXの0起点三角形 #57–58 対 #61–62、#225–226 対 #229–230。P04・P08にも微小な重複がある。`
  - *Observed*: FBX・GLB・LOD1でそれぞれUV0に27組、UV1に28組の三角形内部の正面積交差。UV1の(0.588715062,0.226653379)は#58の露出面(0.905,−32.085,15.932)と#61の溝奥(0.905,−36.000,15.048)の内部に同時に入る。奥側も#226と#229が(0.653102324,0.226653296)を共有。UV0で内壁の各約195.81 mm²が溝奥と重複し、1024角のAOで共有域の画素中心は前後それぞれ993個すべてが0。直前の列の平均は前91.5、奥90.3。実物へ再投影したAOで両長辺に黒帯を確認した。
  - *Impact*: 露出した木肌と板に塞がれる溝に別々の遮蔽値を格納できず、GLBの埋め込みAOにもこの帯が残る。UV1をライトマップに使うと内壁と溝の照明も分離できない。最終シェーダーでの濃さや実機での光漏れは未検証。
  - *Fix*: 四辺の溝の折れ目で内壁・底板の受け・溝奥・留めの端面を切り分ける。UV0とUV1をそれぞれ余白付きで再配置し、AOとUV0に依存するマップを焼き直す。本体・GLB・LOD1で三角形内部の正面積交差が両層とも0になり、内壁のAOが溝奥と独立したことを確認する。

## Round 6 — REJECT

- **Reviewed At**: `2026-12-27T08:35:33Z`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: 3f5fbdcdc5.png　木目のある浅い長方形の盆に白い敷紙を置き、桃色・白・若草色の三色団子を一串盛ったものに見える。右に伸びる淡い竹色の柄を持って食べる。団子には少し艶があり、丸みの下が平らで柔らかそう。盆の手前の両隅に短い暗い筋があり、継ぎ目か隙間か気になる。右の串先と縁の接触、盆の下の影と接地はこの角度では判別できない。明らかな欠損や浮きは見えない。
- **Summary**: 近接4で白と桃の団子の側面に多角形の折れが見えるため、S2が1件で差し戻しとする。実物の再読込ではFBXとGLBの全1976三角形の位置と向きが一致し、LOD1を含め法線反転、UV0・UV1の正面積重複、支持の欠落は確認されなかった。

### Structural Review

- **fastening**: PASS - 以下はmm単位。出力の (X,−Z,Y) を1000倍した座標で、+Xが柄、−Yが手前、+Zが上。底板を四辺の溝で挟み、留めの外からかんざしを差し、底板の掘り込みに脚を収められる。かんざしと縁の水平断面には最大0.000017673 mm²の重なりがある。右前・右奥の溝内にも同方向の共面部分が各0.00000743、0.00000833 mm²あるが、いずれも座の内部で、外から見える隙間や二重面は確認されない。
- **load_path**: PASS - 三色の生地から敷紙、底板、左右の脚、床へ荷重が伝わる。串の柄は右縁にも載る。団子と串の等密度近似重心 (−29.980,0.063,30.931) の投影は接触点群の凸包内に約7.96 mm入る。敷紙と串は取り外して使うため固定は不要。支持・接合32箇所を確認した。
- **stability**: PASS - メートル単位、Y上、正面+Z、原点は底面中心。FBX・GLBは幅0.240200、奥行0.082200、高さ0.047878 m、各1976 trisで小物上限2000以内。LOD1は1490 tris、高さ0.048010 m。床の支持範囲x=±78.4、y=±29 mm、実接地1484.800 mm²。等密度の体積重心近似は (−6.965,0.011,16.840) mmで余裕28.989 mm。面積加重では28.824 mmとなりmetricsと一致。片脚を除くと投影は残る脚の外へ出る。
- **material_grain_direction**: PASS - 底板と長辺はX、短辺と脚はY、竹は串に沿う。かんざしの上下面はX方向で留めを横断。色を抜いても木目、折り重ね、団子の丸みが判別できる。粗さの中央値は木部91、敷紙219、竹158、団子82（8 bit）。食品に汚れや固定ハイライトは見えず、10個の反復でも目立つ汚れの転写はない。

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | 底板 | PASS |
| P02 | 前縁 −Y | PASS |
| P03 | 左前のかんざし | PASS |
| P04 | 右縁 +X | PASS |
| P05 | 右前のかんざし | PASS |
| P06 | 後縁 +Y | PASS |
| P07 | 右奥のかんざし | PASS |
| P08 | 左縁 −X | PASS |
| P09 | 左奥のかんざし | PASS |
| P10 | 左脚 | PASS |
| P11 | 右脚 | PASS |
| P12 | 折った敷紙 | PASS |
| P13 | 竹串の尖端・軸・平たい柄 | PASS |
| P14 | 団子の連続した生地（桃・白・緑） | FAIL |
| P15 | 凸コライダー | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | P10 <-> 床 | grounding | PASS | 中心 (-72,0,0)。12.8 × 58 mm、接地742.400 mm²。両脚以外に床を越える頂点はなく、最小zは全版で0。02下面、pilot6-below.png。 |
| J02 | P01 <-> P10 | mortise | PASS | x=-72、y=±29。底板下面z=8.5から9.5まで1 mm掘り込み。天端742.400 mm²全域が受け面と一致し、側面4枚の当たりは各58.000、58.000、12.800、12.800 mm²。残厚6 mm。pilot6-seats.png。 |
| J03 | P11 <-> 床 | grounding | PASS | 中心 (72,0,0)。12.8 × 58 mm、接地742.400 mm²。両脚以外に床を越える頂点はなく、最小zは全版で0。02下面、pilot6-below.png。 |
| J04 | P01 <-> P11 | mortise | PASS | x=72、y=±29。底板下面z=8.5から9.5まで1 mm掘り込み。天端742.400 mm²全域が受け面と一致し、側面4枚の当たりは各58.000、58.000、12.800、12.800 mm²。残厚6 mm。pilot6-seats.png。 |
| J05 | P01 <-> P02 | groove | PASS | y=−32 → −36。厚さ7 mmの板をz=8.5～15.5の溝で上下から4 mm受ける。上下各約904 mm²、奥壁約1610 mm²、外に残る厚み5 mm。05とFBX断面。 |
| J06 | P01 <-> P04 | groove | PASS | x=111 → 115。厚さ7 mmの板をz=8.5～15.5の溝で上下から4 mm受ける。上下各約272 mm²、奥壁約504 mm²、外に残る厚み5 mm。05とFBX断面。 |
| J07 | P01 <-> P06 | groove | PASS | y=32 → 36。厚さ7 mmの板をz=8.5～15.5の溝で上下から4 mm受ける。上下各約904 mm²、奥壁約1610 mm²、外に残る厚み5 mm。05とFBX断面。 |
| J08 | P01 <-> P08 | groove | PASS | x=−111 → −115。厚さ7 mmの板をz=8.5～15.5の溝で上下から4 mm受ける。上下各約272 mm²、奥壁約504 mm²、外に残る厚み5 mm。05とFBX断面。 |
| J09 | P02 <-> P08 | miter | PASS | 左前 (−120,−41)。45°の留めをP03がまたぐ。z=8.903～24.451の6断面すべてで端面間の最短距離0。04近接3、pilot6-corners.png。 |
| J10 | P03 <-> P02 | fastener | PASS | 左前。z=17.4～19.0の切り込みに厚さ1.6 mmの三角材が入る。P02側の上下の受けは各約29.7025 mm²。外面から約0.1 mm出ており暗い筋の位置と一致。pilot6-seats.pngと水平断面。 |
| J11 | P03 <-> P08 | fastener | PASS | 左前。z=17.4～19.0の切り込みに厚さ1.6 mmの三角材が入る。P08側の上下の受けは各約29.7025 mm²。外面から約0.1 mm出ており暗い筋の位置と一致。pilot6-seats.pngと水平断面。 |
| J12 | P02 <-> P04 | miter | PASS | 右前 (120,−41)。45°の留めをP05がまたぐ。z=8.903～24.451の6断面すべてで端面間の最短距離0。04近接3、pilot6-corners.png。 |
| J13 | P05 <-> P02 | fastener | PASS | 右前。z=17.4～19.0の切り込みに厚さ1.6 mmの三角材が入る。P02側の上下の受けは各約29.7025 mm²。外面から約0.1 mm出ており暗い筋の位置と一致。pilot6-seats.pngと水平断面。 |
| J14 | P05 <-> P04 | fastener | PASS | 右前。z=17.4～19.0の切り込みに厚さ1.6 mmの三角材が入る。P04側の上下の受けは各約29.7025 mm²。外面から約0.1 mm出ており暗い筋の位置と一致。pilot6-seats.pngと水平断面。 |
| J15 | P04 <-> P06 | miter | PASS | 右奥 (120,41)。45°の留めをP07がまたぐ。z=8.903～24.451の6断面すべてで端面間の最短距離0。04近接3、pilot6-corners.png。 |
| J16 | P07 <-> P04 | fastener | PASS | 右奥。z=17.4～19.0の切り込みに厚さ1.6 mmの三角材が入る。P04側の上下の受けは各約29.7025 mm²。外面から約0.1 mm出ており暗い筋の位置と一致。pilot6-seats.pngと水平断面。 |
| J17 | P07 <-> P06 | fastener | PASS | 右奥。z=17.4～19.0の切り込みに厚さ1.6 mmの三角材が入る。P06側の上下の受けは各約29.7025 mm²。外面から約0.1 mm出ており暗い筋の位置と一致。pilot6-seats.pngと水平断面。 |
| J18 | P06 <-> P08 | miter | PASS | 左奥 (−120,41)。45°の留めをP09がまたぐ。z=8.903～24.451の6断面すべてで端面間の最短距離0。04近接3、pilot6-corners.png。 |
| J19 | P09 <-> P06 | fastener | PASS | 左奥。z=17.4～19.0の切り込みに厚さ1.6 mmの三角材が入る。P06側の上下の受けは各約29.7025 mm²。外面から約0.1 mm出ており暗い筋の位置と一致。pilot6-seats.pngと水平断面。 |
| J20 | P09 <-> P08 | fastener | PASS | 左奥。z=17.4～19.0の切り込みに厚さ1.6 mmの三角材が入る。P08側の上下の受けは各約29.7025 mm²。外面から約0.1 mm出ており暗い筋の位置と一致。pilot6-seats.pngと水平断面。 |
| J21 | P01 <-> P12 | resting | PASS | z=15.5で底面8034.000 mm²を全面支持。板外へのはみ出し0。上端z=16.6まで途中に16.0と16.15の段差がある。04近接1・4。 |
| J22 | P12 <-> P14 桃 | resting | PASS | 接地面中心 (−63.993,−0.649,16.6)。面積97.678 mm²、敷紙上端の縁まで15.769 mm。LOD1も同じ高さで90.366 mm²接触。紙外0。04近接4、pilot6-axis.png。接地だけの判定。 |
| J23 | P12 <-> P14 白 | resting | PASS | 接地面中心 (−33.000,0.000,16.6)。面積190.802 mm²、敷紙上端の縁まで13.602 mm。LOD1も同じ高さで179.423 mm²接触。紙外0。04近接4、pilot6-axis.png。接地だけの判定。 |
| J24 | P12 <-> P14 緑 | resting | PASS | 接地面中心 (−2.007,0.649,16.6)。面積276.715 mm²、敷紙上端の縁まで11.979 mm。LOD1も同じ高さで264.386 mm²接触。紙外0。04近接4、pilot6-axis.png。接地だけの判定。 |
| J25 | P14 桃・白 | continuous | PASS | x=-48.5で閉じた生地の断面130.804 mm²、軸9.125 mm²。軸から外周まで最短3.889 mm。隣同士が押し合う首は連続面で、独立した球の交差はない。pilot6-axis.png。 |
| J26 | P14 白・緑 | continuous | PASS | x=-17.5で閉じた生地の断面131.519 mm²、軸9.125 mm²。軸から外周まで最短3.903 mm。隣同士が押し合う首は連続面で、独立した球の交差はない。pilot6-axis.png。 |
| J27 | P13 <-> P14 桃 | threaded | PASS | 尖端 (−86.488,−1.120,32.473) から中心線がx≈−80.650で生地へ入る。先の露出はX方向約5.84 mm。04近接1と軸断面で照合。 |
| J28 | P13 <-> P14 白 | threaded | PASS | 白の内部を軸が連続して通る。3色を通じx=−80.3～14.1の190断面で軸のはみ出し0 mm²。外周まで最小1.341 mm、LOD1で1.240 mm。刺し通す部分だけは用途上の重なり。 |
| J29 | P13 <-> P14 緑 | threaded | PASS | 軸中心の出口はx≈14.647、LOD1で約14.583。緑から柄まで同じ閉メッシュが続く。pilot6-exit.pngで裏側の外形も確認。 |
| J30 | P13 <-> P04 | resting | PASS | 柄の下面 (116.543,−0.468,25) ～ (116.392,6.730,25) が平らな縁に長さ7.200 mmで線接触。隙間0、接触線の縁外部分0、縁の端まで最短2.057 mm。04近接2とy=3.143の断面。 |
| J31 | P13 柄 <-> P01・P12・他の三辺 | clearance | PASS | x=100.1で幅約9.00 mm、厚さ約2.81 mm、底板上に約9.99 mmの隙間。串の最低点は敷紙の最高点より8.4 mm上、右以外の縁から平面上24.37 mm以上離れる。上と横からつまめる形状。 |
| J32 | P15 <-> 床・P10・P11 | grounding | PASS | 72 trisの凸体。最下部z=0の面は両脚の支持凸包9094.400 mm²と一致。対称差0 mm²。上側は近似で、面の外へ出る頂点の最大符号付き距離は本体0.1112 mm、LOD1で0.2482 mm。 |

### Findings

- **F01 [S2]** — `P14。04_closeup_joints.png 右下の近接4（左上を原点とする640×480、シート上の起点は664,568）。白の右下 (410,169)、(447,147)、桃の右下 (117,135)。白の最初の折れはシート全体では (1074,737)。`
  - *Observed*: 等倍で白の下側から右脇へ直線が連なり、角が見える。輪郭の傾きは局所x=334～370、371～409、410～446で順に−2.88°、−15.60°、−30.90°。直線からの残差の標準偏差は0.245、0.194、0.216 px。推定投影でFBXの辺755–747と747–721が約41、43 pxを占める。頂点747 (−24.479,−6.217,18.264) と721 (−21.037,−4.634,20.413) は敷紙から1.664、3.813 mm上にある。桃も頂点463 (−56.385,−6.090,18.343) で−12.70°から−26.49°に折れる。いずれも頂点番号は0始まり。pilot6-outline.pngの上段が原寸、下段が実物の輪郭を重ねたもの。
  - *Impact*: 全景では三色団子と読めるが、指定の近接では主役の生地の側面まで多角形に見える。敷紙に押されて平らになる底面より上で繰り返し生じ、陰影を滑らかにしても輪郭に角が残る。
  - *Fix*: 接地高さと三つの支持面、串の通り道を保ち、白の頂点755–747–721付近と桃の467–463–460付近を中心に、底面から脇へ丸みが連続するよう頂点を再配置する。必要な辺だけを分割し、追加点は曲面に沿わせる。2000 tris以内で同じ近接4と斜め反対側を等倍で確認し、UVと接地も再測定する。

## Round 7 — REJECT

- **Reviewed At**: `2026-12-27T08:50:57Z`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: 91cb751959.png　細長い木の盆に白い紙を敷き、桃・白・緑の三色団子を一串載せたものに見える。右の長い持ち手をつまんで食べる。盆には細い木目と角の濃い継ぎ目があり、串は淡い竹色。団子はやや艶のある柔らかそうな餅に見える。緑の玉の下側が少し角張り、串の右端と盆の縁が重なって見える。大きな破綻は目につかないが、串が縁を突き抜けていないか、盆の下の影が実際の接地と合うかはこの一枚では分からない。
- **Summary**: 三色団子を載せた木の盆とひと目で分かり、接合、接地、再読込時の形状、三角形数に問題はない。GLBのAOで団子と敷き紙に粒状の斑点が出るため、S2が1件残り差し戻し。

### Structural Review

- **fastening**: PASS - 底板を四辺の溝に納め、45°の留めを組んで外から四つのちぎりを差し込める。脚は裏の四周閉じた受けに掛かる。05と実物断面で確認。固定部の表面だけでの突き合わせなし。
- **load_path**: PASS - 団子から敷き紙、底板、二本の脚、床の順に荷重が伝わる。柄の先も右縁で支持。X−80.05〜14.01を193断面で調べ、本体・LOD1とも串断面の生地外への露出面積0。紙上の接地部から紙端までの最小余白は本体11.979、LOD1 11.848 mm。
- **stability**: PASS - Z0の接地面積は両脚計1,484.8 mm²、支持凸包はX±78.4、Y±29。面積加重で記録値の余裕28.82 mmを再現。部材を同密度とし串と生地を別々に積算した体積重心は(−6.954,0.012,16.834) mm、余裕28.988 mm。空の盆で29、団子だけ密度3倍で28.991 mm。片脚を除くと残る支持面の外へ左脚除去時70.844、右脚除去時56.570 mm外れる。
- **material_grain_direction**: PASS - 底板と長辺はX、短辺と脚はY、串は軸方向に木目が続く。底板の輝度勾配の絶対値中央値は繊維方向0.249、直交方向10.695階調/mm。ちぎりは濃色で木目の向きは断定しない。粗さ中央値は木91、紙219、串158、団子82。金属度0。10個の縮小並置で固定の強い光点や大きな汚れの反復なし。近接での遮蔽の問題はF01。

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | 底板 board。以下の位置は底面中央を原点とするmm表記。+Zが上、−Yが手前。底板はX±115、Y±36、Z8.5〜15.5。厚さ7、脚の受けの上にも6残る。 | PASS |
| P02 | 手前縁 lip_0。Y−41〜−32、Z6〜25。幅9、上端に面取り。 | PASS |
| P03 | 右縁 lip_1。X111〜120、Z6〜25。幅9、上端に面取り。 | PASS |
| P04 | 奥縁 lip_2。Y32〜41、Z6〜25。幅9、上端に面取り。 | PASS |
| P05 | 左縁 lip_3。X−120〜−111、Z6〜25。幅9、上端に面取り。 | PASS |
| P06 | 左手前のちぎり corner_key_0。外端(-120.1,-41.1)、Z17.4〜19。厚さ1.6の三角材。外端が両面から各0.10出る。 | PASS |
| P07 | 右手前のちぎり corner_key_1。外端(120.1,-41.1)、Z17.4〜19。厚さ1.6の三角材。外端が両面から各0.10出る。 | PASS |
| P08 | 右奥のちぎり corner_key_2。外端(120.1,41.1)、Z17.4〜19。厚さ1.6の三角材。外端が両面から各0.10出る。 | PASS |
| P09 | 左奥のちぎり corner_key_3。外端(-120.1,41.1)、Z17.4〜19。厚さ1.6の三角材。外端が両面から各0.10出る。 | PASS |
| P10 | 脚 runner_foot_0。X中心-72、Y±29、12.8×58×9.5。 | PASS |
| P11 | 脚 runner_foot_1。X中心72、Y±29、12.8×58×9.5。 | PASS |
| P12 | 敷き紙 kaishi。Z15.5、16.0、16.15、16.6の実体ある段。色と折りは読めるが、上面にF01の斑点。 | FAIL |
| P13 | 竹串 skewer。先端(−86.488,−1.120,32.473)から柄端X118.205まで連続。軸は約3.4×2.8。X77〜112で幅8.6〜9.2の平たいつまみになり、底板上に約9.6〜10.7の空き。 | PASS |
| P14 | 三色団子 dango。桃・白・緑を成形して串を通し、密着した生地を一続きの閉殻で表現。緑の底はX−11.323〜7.517が平ら。04の等倍では接地部を離れると丸みが戻る。三色とも下側にF01の粒状の陰影。 | FAIL |
| P15 | 凸コライダー。38頂点、72三角形の閉殻。床以外で表示頂点が凸面の外へ出る最大距離は本体0.110、LOD1 0.251。後者は(0.766,−1.724,45.876)付近。凹部や表皮までは追わない近似。 | PASS |
| P16 | 座標と再読込。FBXはUnitScaleFactor 100、+Y上、前軸+Z、GLBは単一ノードで変換なし。(X,−Z,Y)へ揃えた本体・GLB・LOD1の外寸は0.240200×0.082200×0.047906 m。底面中心は原点。 | PASS |
| P17 | 小物の上限2,000に対してFBXとGLBは1,984 tris。向き込みの全三角形座標が一致。FBXは1,020頂点、GLBは属性分割後2,015頂点。LOD1は776頂点、1,496 tris。団子だけ1,478から990 trisになり、他の13部材は同一。4ファイルのSHA-256と再読込記録を照合。 | PASS |
| P18 | 14閉殻の外面と法線。開境界・同一殻の自己交差・反転なし。面法線と頂点法線の内積の最小値は約0.832。03の裏面表示で赤優位画素0。逆向きの面の一致は受けや留めの内部。 | PASS |
| P19 | UV0とUV1。FBX・GLB・LOD1の各層で正面積の三角形重複、反転、潰れ各0。1024換算で島間はUV0最短13.40 px、UV1最短19.96 px以上。UV0の面58と61、226と229は各交差面積0かつ空集合。代表点のみ省略。03の格子に著しい伸びなし。 | PASS |
| P20 | 01と匿名画像はバイト一致。02の六方向、03の無彩色とワイヤー、05の縦横断面、配布プレビューも照合。04の各640×480は元の4画像と全画素一致。先端・柄・右手前角・紙の順にCanny(15,38)は3,398、5,176、5,926、3,381画素。RGB範囲19〜196。06でFBXに対する最大チャンネル差はGLB 1、LOD1 16。LOD1で差10超の4画素は団子に限られる。 | PASS |
| P21 | GLBのocclusionTextureと外部ao.png。両者の画素は一致し、どちらにもF01がある。 | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | board ↔ lip_0 | groove | PASS | Y=-36が溝の奥。Z8.5〜15.5に深さ4の受け。上下各904 mm²、奥1610 mm²が一致。外壁側に5、下に2.5残る。 |
| J02 | board ↔ lip_1 | groove | PASS | X=115が溝の奥。Z8.5〜15.5に深さ4の受け。上下各272 mm²、奥504 mm²が一致。外壁側に5、下に2.5残る。 |
| J03 | board ↔ lip_2 | groove | PASS | Y=36が溝の奥。Z8.5〜15.5に深さ4の受け。上下各904 mm²、奥1610 mm²が一致。外壁側に5、下に2.5残る。 |
| J04 | board ↔ lip_3 | groove | PASS | X=-115が溝の奥。Z8.5〜15.5に深さ4の受け。上下各272 mm²、奥504 mm²が一致。外壁側に5、下に2.5残る。 |
| J05 | lip_0 ↔ lip_3 | miter | PASS | 左手前の45°の留め。切り欠きを除いた両接合面は各173.779 mm²。留め面への投影の対称差0 mm²。corner_key_0が跨ぐ。 |
| J06 | corner_key_0 ↔ lip_0 | spline | PASS | 上下各29.7025 mm²が溝の面に載る。Z17.401、18.201、18.999で縁材との断面積の重なりは各0.000018 mm²未満。書き出し座標の丸め相当。 |
| J07 | corner_key_0 ↔ lip_3 | spline | PASS | 上下各29.7025 mm²が溝の面に載る。Z17.401、18.201、18.999で縁材との断面積の重なりは各0.000018 mm²未満。書き出し座標の丸め相当。 |
| J08 | lip_0 ↔ lip_1 | miter | PASS | 右手前の45°の留め。切り欠きを除いた両接合面は各173.779 mm²。留め面への投影の対称差0 mm²。corner_key_1が跨ぐ。 |
| J09 | corner_key_1 ↔ lip_0 | spline | PASS | 上下各29.7025 mm²が溝の面に載る。Z17.401、18.201、18.999で縁材との断面積の重なりは各0.000018 mm²未満。書き出し座標の丸め相当。 |
| J10 | corner_key_1 ↔ lip_1 | spline | PASS | 上下各29.7025 mm²が溝の面に載る。Z17.401、18.201、18.999で縁材との断面積の重なりは各0.000018 mm²未満。書き出し座標の丸め相当。 |
| J11 | lip_1 ↔ lip_2 | miter | PASS | 右奥の45°の留め。切り欠きを除いた両接合面は各173.779 mm²。留め面への投影の対称差0 mm²。corner_key_2が跨ぐ。 |
| J12 | corner_key_2 ↔ lip_1 | spline | PASS | 上下各29.7025 mm²が溝の面に載る。Z17.401、18.201、18.999で縁材との断面積の重なりは各0.000018 mm²未満。書き出し座標の丸め相当。 |
| J13 | corner_key_2 ↔ lip_2 | spline | PASS | 上下各29.7025 mm²が溝の面に載る。Z17.401、18.201、18.999で縁材との断面積の重なりは各0.000018 mm²未満。書き出し座標の丸め相当。 |
| J14 | lip_2 ↔ lip_3 | miter | PASS | 左奥の45°の留め。切り欠きを除いた両接合面は各173.779 mm²。留め面への投影の対称差0 mm²。corner_key_3が跨ぐ。 |
| J15 | corner_key_3 ↔ lip_2 | spline | PASS | 上下各29.7025 mm²が溝の面に載る。Z17.401、18.201、18.999で縁材との断面積の重なりは各0.000018 mm²未満。書き出し座標の丸め相当。 |
| J16 | corner_key_3 ↔ lip_3 | spline | PASS | 上下各29.7025 mm²が溝の面に載る。Z17.401、18.201、18.999で縁材との断面積の重なりは各0.000018 mm²未満。書き出し座標の丸め相当。 |
| J17 | runner_foot_0 ↔ board | mortise | PASS | X=-78.4〜-65.6。底面Z8.5からZ9.5まで深さ1の受け。上面742.4 mm²と四側面58、58、12.8、12.8 mm²が一致。 |
| J18 | runner_foot_0 ↔ 床 | grounding | PASS | Z0で底面全域742.4 mm²が接地。下面の欠け、浮き、床下への突出なし。 |
| J19 | runner_foot_1 ↔ board | mortise | PASS | X=65.6〜78.4。底面Z8.5からZ9.5まで深さ1の受け。上面742.4 mm²と四側面58、58、12.8、12.8 mm²が一致。 |
| J20 | runner_foot_1 ↔ 床 | grounding | PASS | Z0で底面全域742.4 mm²が接地。下面の欠け、浮き、床下への突出なし。 |
| J21 | kaishi ↔ board | resting | PASS | Z15.5で紙の底面8,034 mm²全体が支持される。はみ出し0 mm²。 |
| J22 | 桃 ↔ kaishi | resting | PASS | 接地中心(−63.993,−0.649,16.6)。接地面積は本体102.563、LOD1 95.844 mm²。いずれも全域が紙の上面内。 |
| J23 | skewer ↔ 桃 | skewering | PASS | 先の露出はX方向に5.873。X−80.615で生地に入り−48.5まで。串が通る軟質部。外から見える裂け、途中露出なし。 |
| J24 | 白 ↔ kaishi | resting | PASS | 接地中心(−33.000,0,16.6)。接地面積は本体191.843、LOD1 186.193 mm²。いずれも全域が紙の上面内。 |
| J25 | skewer ↔ 白 | skewering | PASS | X−48.5から−17.5まで。串が通る軟質部。外から見える裂け、途中露出なし。 |
| J26 | 緑 ↔ kaishi | resting | PASS | 接地中心(−2.007,0.649,16.6)。接地面積は本体276.715、LOD1 265.932 mm²。いずれも全域が紙の上面内。 |
| J27 | skewer ↔ 緑 | skewering | PASS | X−17.5から出口14.674まで。LOD1の出口は14.668。串が通る軟質部。外から見える裂け、途中露出なし。 |
| J28 | 桃 ↔ 白 | continuous | PASS | X-48.5で軸断面9.125 mm²を囲む生地が連続。串外周から生地表面まで最短で本体4.111、LOD1 3.957。 |
| J29 | 白 ↔ 緑 | continuous | PASS | X-17.5で軸断面9.125 mm²を囲む生地が連続。串外周から生地表面まで最短で本体4.111、LOD1 3.914。 |
| J30 | skewer ↔ lip_1 | resting | PASS | 右縁上端Z25に(116.543,−0.468)〜(116.392,6.730)の線で載る。長さ7.200、上端外周まで最短2.057。隙間0、木部への貫通なし。 |
| J31 | collider ↔ 床 | grounding | PASS | 最低Z0。底面9,094.400 mm²と両脚の接地凸包との対称差0 mm²。 |

### Findings

- **F01 [S2]** — `敷き紙の上面と三色団子の下半部。GLBのmaterial 0、occlusionTexture 1のR、UV0。外部textures/ao.pngも同じ。以下は左上原点の0始まり。紙は面434の(−47.479,−12.168,16.600) mm、白団子は面1324の(−31.249,−15.580,25.245) mm付近。`
  - *Observed*: 04の等倍と06の縮小像では目立たないが、実物のAOに接地影と異なる細かな明暗の斑がある。平らな紙のテクセル(x=865〜871,y=382)は0.499 mm間隔で128,80,143,96,64,96,80。実形状に対し各点から余弦重み付き8,192方向で求めた開放率は距離1 m・255換算で117,113,110,106,103,99,95と滑らか。各代表点を中心とする7×7領域のAOの標準偏差は紙(868,382)で20.14、白(198,94)で18.44。色画像は各チャンネルでそれぞれ0.68未満、1.74未満。三色の手前側と紙の島境界を除いた範囲で、AOと周囲3×3平均の絶対差の95パーセンタイルは桃24.89、白26.44、緑24.89、紙34.81階調。
  - *Impact*: GLBの位置・UV・埋め込み画像を使い、直射と環境光を各0.5、拡散のみ、9.5 px/mmで二方向から比較。環境光にAOを適用した右列だけ、団子の下側が黒く粒立ち、白い紙にも灰色の点が散って見える。比較画像pilot7-ao.pngの上段各コマの20×20 pxで、紙(168,386)の輝度範囲は230〜232から182〜210、白(316,331)は166〜180から88〜135に広がる。食品と紙の清潔感を損なう。CPUでの切り分けで、特定エンジンの画面ではない。
  - *Fix*: 団子と紙のAOを十分なサンプル数で再ベイクし、接地影とUV島境界を保ったまま残る粒を抑える。外部ao.pngとGLBの遮蔽チャンネルを同期し、色・粗さ・木目を変えず同一画角と照明で斑点の解消を確認する。

## Round 8 — PASS

- **Reviewed At**: `2026-12-27T10:15:40Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: cbf0e6ccae.png
薄い木の長方形の盆に白い敷紙を置き、桃色・白・若草色の三色団子を一串盛ったもの。右の竹串を持って食べる和菓子に見える。団子は少し艶のある柔らかな餅、盆は木目の通った明るい木で、手前の両角に濃い細い継ぎ目が見える。左端の団子が縁に近く、串の持ち手も右の縁に重なって見える。縁への食い込みや底の浮きはこの角度だけでは判断できない。明白な欠損や大きな形崩れは見当たらない。
- **Summary**: 匿名画像で三色団子を載せた木の盆と識別でき、初見で懸念した左の粒と縁の干渉、串の持ち手の食い込み、底の浮きは断面と接触面の実測で解消した。小物上限2000に対し1984 trisで、固定部のはめ合い、3粒の支持、両脚と凸コライダーの接地、再読込後の形状と近接表示にS0～S2の欠陥は確認されなかった。

### Structural Review

- **fastening**: PASS　底板の四辺を深さ4の溝で囲み、四隅は45°の留めを厚さ1.6のかんざしでつないでいる。かんざしは外角から差し込める。脚は下から底板の彫り込みに1入り、各4面が横ずれを受ける。固定木部に平面を当てただけの接合はない。
- **load_path**: PASS　串を通した3粒の平らな底から敷紙、底板、2本の脚、床へ荷重が伝わる。串の右端は右縁にも載り、右縁は溝で底板に掛かる。枠の最低点Z=6は脚より上にあり、枠を接地点に数えていない。
- **stability**: PASS　支持域はX=±78.4、Y=±29。各閉体を均質とし串と餅の重なりを両方に計上した概算重心は通常版(-6.954,0.012,16.834)、LOD1(-6.934,0.012,16.823)。投影から支持域端まで各約28.99。表面積で重み付けした中心(-5.289,0.177,15.299)でも内側。串と餅だけでも重心投影は3接触面の凸包内に通常版7.974、LOD1で7.924の余裕がある。
- **material_grain_direction**: PASS　UVから木目の明暗勾配を実寸に戻して比較。繊維を横切る方向と繊維に沿う方向の勾配の比は、底板18.58と前後の長辺16.97・17.28で木目がX方向、左右の短辺15.05・16.47と脚15.82・16.80でY方向。串は軸沿いで比8.98。四隅のかんざしはほぼX方向に木目が通り、斜めの留めを横切る。

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P00 | 盆の底板　幅230×奥行72。Z=8.5～15.5、厚さ7、脚の彫り込みの上にも厚さ6が残る | PASS |
| P01 | 手前の長辺　Y=-41～-32、Z=6～25。上端の平場幅4.8、内側は斜面 | PASS |
| P02 | 左手前の三角のかんざし　外端(-120.1,-41.1)、厚さ1.6 | PASS |
| P03 | 右の短辺　X=111～120、Z=6～25。串を受ける平場はX=113.8～118.6 | PASS |
| P04 | 右手前のかんざし　外端(120.1,-41.1)、厚さ1.6 | PASS |
| P05 | 奥の長辺　Y=32～41、Z=6～25。上端の平場幅4.8 | PASS |
| P06 | 右奥のかんざし　外端(120.1,41.1)、厚さ1.6 | PASS |
| P07 | 左の短辺　X=-120～-111、Z=6～25。串先の直下には入らない | PASS |
| P08 | 左奥のかんざし　外端(-120.1,41.1)、厚さ1.6 | PASS |
| P09 | 左脚　X=-78.4～-65.6、Y=±29、Z=0～9.5 | PASS |
| P10 | 右脚　X=65.6～78.4、Y=±29、Z=0～9.5 | PASS |
| P11 | 白い敷紙　段のある閉じた形。X=-100.548～56.496、Z=15.5～16.6、総厚1.1 | PASS |
| P12 | 先細の串と平たい持ち手　X=-86.488～118.205。軸の断面3.4×2.8、持ち手の最大幅9.2。一本の閉じた形 | PASS |
| P13 | 三色団子　3粒がくびれでつながる一体の形。X=-80.703～14.732、Z=16.6～47.906。通常1478、LOD1は990三角形 | PASS |
| P14 | 凸コライダー　38頂点、72三角形。Z=0～47.912。閉体積631018.496 mm³は凸包と一致 | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | P00 ↔ P01 | 底板を受ける溝 | PASS | Y=-36～-32。Z=8.5～15.5の間で底板が4入り込む。下の受け面904 mm²、溝の奥の面1610 mm²が合う。 |
| J02 | P00 ↔ P03 | 底板を受ける溝 | PASS | X=111～115。Z=8.5～15.5の間で底板が4入り込む。下の受け面272 mm²、溝の奥の面504 mm²が合う。 |
| J03 | P00 ↔ P05 | 底板を受ける溝 | PASS | Y=32～36。Z=8.5～15.5の間で底板が4入り込む。下の受け面904 mm²、溝の奥の面1610 mm²が合う。 |
| J04 | P00 ↔ P07 | 底板を受ける溝 | PASS | X=-115～-111。Z=8.5～15.5の間で底板が4入り込む。下の受け面272 mm²、溝の奥の面504 mm²が合う。 |
| J05 | P07 ↔ P01 | 留め継ぎ | PASS | 外角(-120,-41)から45°で両材が合う。留め面は /X/−/Y/=79。Z=18.2の断面でP02が継ぎ目を横切る。 |
| J06 | P02 ↔ P07 | かんざしの差し込み | PASS | 外角(-120,-41)の切り欠きにZ=17.4～19.0で収まる。P07と接する上下の面は各29.703 mm²前後。溝の奥は /X/+/Y/=150.1。 |
| J07 | P02 ↔ P01 | かんざしの差し込み | PASS | 外角(-120,-41)の切り欠きにZ=17.4～19.0で収まる。P01と接する上下の面は各29.703 mm²前後。溝の奥は /X/+/Y/=150.1。 |
| J08 | P01 ↔ P03 | 留め継ぎ | PASS | 外角(120,-41)から45°で両材が合う。留め面は /X/−/Y/=79。Z=18.2の断面でP04が継ぎ目を横切る。 |
| J09 | P04 ↔ P01 | かんざしの差し込み | PASS | 外角(120,-41)の切り欠きにZ=17.4～19.0で収まる。P01と接する上下の面は各29.703 mm²前後。溝の奥は /X/+/Y/=150.1。 |
| J10 | P04 ↔ P03 | かんざしの差し込み | PASS | 外角(120,-41)の切り欠きにZ=17.4～19.0で収まる。P03と接する上下の面は各29.703 mm²前後。溝の奥は /X/+/Y/=150.1。 |
| J11 | P03 ↔ P05 | 留め継ぎ | PASS | 外角(120,41)から45°で両材が合う。留め面は /X/−/Y/=79。Z=18.2の断面でP06が継ぎ目を横切る。 |
| J12 | P06 ↔ P03 | かんざしの差し込み | PASS | 外角(120,41)の切り欠きにZ=17.4～19.0で収まる。P03と接する上下の面は各29.703 mm²前後。溝の奥は /X/+/Y/=150.1。 |
| J13 | P06 ↔ P05 | かんざしの差し込み | PASS | 外角(120,41)の切り欠きにZ=17.4～19.0で収まる。P05と接する上下の面は各29.703 mm²前後。溝の奥は /X/+/Y/=150.1。 |
| J14 | P05 ↔ P07 | 留め継ぎ | PASS | 外角(-120,41)から45°で両材が合う。留め面は /X/−/Y/=79。Z=18.2の断面でP08が継ぎ目を横切る。 |
| J15 | P08 ↔ P05 | かんざしの差し込み | PASS | 外角(-120,41)の切り欠きにZ=17.4～19.0で収まる。P05と接する上下の面は各29.703 mm²前後。溝の奥は /X/+/Y/=150.1。 |
| J16 | P08 ↔ P07 | かんざしの差し込み | PASS | 外角(-120,41)の切り欠きにZ=17.4～19.0で収まる。P07と接する上下の面は各29.703 mm²前後。溝の奥は /X/+/Y/=150.1。 |
| J17 | P09 ↔ P00 | 脚のはめ込み | PASS | X=-72、Y=0を中心に12.8×58。Z=8.5～9.5の深さ1の彫り込みに入り、四方の壁と上面742.4 mm²が接する。受けから外れる面積0 mm²。 |
| J18 | P09 ↔ 床 | 平面への接地 | PASS | 中心(-72,0,0)。底の4頂点が全てZ=0。底面積742.4 mm²、浮きも床下への突出もない。 |
| J19 | P10 ↔ P00 | 脚のはめ込み | PASS | X=72、Y=0を中心に12.8×58。Z=8.5～9.5の深さ1の彫り込みに入り、四方の壁と上面742.4 mm²が接する。受けから外れる面積0 mm²。 |
| J20 | P10 ↔ 床 | 平面への接地 | PASS | 中心(72,0,0)。底の4頂点が全てZ=0。底面積742.4 mm²、浮きも床下への突出もない。 |
| J21 | P11 ↔ P00 | 敷紙を置く | PASS | Z=15.5で底面8034.0 mm²の全域を底板が受ける。枠との平面上の最短距離は3.372。固定具を要しない。 |
| J22 | P13（桃） ↔ P11 | 扁平な底を紙に載せる | PASS | 通常版の接触中心(-63.993,-0.649,16.6)。接触面積は通常版102.563 mm²、LOD1は95.844 mm²。いずれも全域が紙の上面内に収まる。 |
| J23 | P12 ↔ P13（桃） | 餅に串を通す | PASS | X=-64の断面で軸全体が餅の内側。軸の外周から餅の表皮まで最短13.799。LOD1でも同じ。 |
| J24 | P13（白） ↔ P11 | 扁平な底を紙に載せる | PASS | 通常版の接触中心(-33.000,0.000,16.6)。接触面積は通常版191.843 mm²、LOD1は186.193 mm²。いずれも全域が紙の上面内に収まる。 |
| J25 | P12 ↔ P13（白） | 餅に串を通す | PASS | X=-33の断面で軸全体が餅の内側。軸の外周から餅の表皮まで最短12.872。LOD1でも同じ。 |
| J26 | P13（若草） ↔ P11 | 扁平な底を紙に載せる | PASS | 通常版の接触中心(-2.007,0.649,16.6)。接触面積は通常版276.715 mm²、LOD1は265.932 mm²。いずれも全域が紙の上面内に収まる。 |
| J27 | P12 ↔ P13（若草） | 餅に串を通す | PASS | X=-2の断面で軸全体が餅の内側。軸の外周から餅の表皮まで最短11.944。LOD1でも同じ。 |
| J28 | P13（桃 ↔ 白） | 粒の境目 | PASS | X=-48.50で断面133.843 mm²、軸から表皮まで4.111。LOD1のくびれ付近X=-48.52でも129.824 mm²、3.914。粒間に穴や串の露出はない。 |
| J29 | P13（白 ↔ 若草） | 粒の境目 | PASS | X=-17.50で断面134.132 mm²、軸から表皮まで4.111。LOD1のくびれ付近X=-17.52でも129.031 mm²、3.871。上と下から輪郭の谷が読める。 |
| J30 | P12 ↔ P03 | 持ち手を縁に載せる | PASS | Z=25の下端線(116.543,-0.468)～(116.392,6.730)の長さ7.2全てが右縁の平場に接し、近い側の端まで2.057残る。内部に食い込まない。 |
| J31 | P14 ↔ 床・P09・P10 | 凸コライダーの接地 | PASS | 底はZ=0、X=±78.4、Y=±29。面積9094.4 mm²、両脚の底の凸包との対称差0 mm²。単一凸形のため脚と脚の間も含む。 |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
