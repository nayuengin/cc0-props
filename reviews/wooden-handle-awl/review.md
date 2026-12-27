# Independent Adversarial 3D Review — `wooden-handle-awl`

- **Final Verdict**: **PASS** (Round 5)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 4 — REJECT

- **Reviewed At**: `2026-12-27T19:28:37Z`
- **Severity**: `S0=0`, `S1=1`, `S2=1`, `S3=0`
- **Blind Identification**: f1594eb25a.png　千枚通しのような穴あけ道具に見える。丸く膨らんだ茶色の木目の柄を握り、金色の口金から伸びる銀灰色の細い金属の先で革や紙を突くものだと思う。柄の尻を下にして立っている。針先が背景に溶け込み気味で、口金と木の境に細い暗線がある。全景で明らかな折れや浮きは見えない。口金の固定と底の安定性はこの角度では分からない。
- **Summary**: Reject for a gap under the grip and point when the supplied collider supports the awl on its side. The lower shaft also changes finish between the full mesh and LOD1.

### Structural Review

- **fastening**: PASS - The integrated point, tang and sleeve can slide axially over the bored tenon and bear on the shoulder. The tang has 4.19 mm of circumferential wall contact as well as the shoulder seat. All 452 full and 324 LOD1 interpart SAT hits are opposed contact or boundary contact. No transverse crossings, duplicate triangles or positive-area intrusion in 15 axial cuts per mesh. This assesses geometry only.
- **load_path**: PASS - Palm to grip, annular shoulder, metal head and point. The seated tang also braces the shaft laterally. FBX and GLB agree on all 1,988 oriented triangles. LOD1 retains both solids in 1,420 triangles. Both levels fit the 2,000 limit. Indexed edges pair in both FBXs. Minimum corner normal dot face is 0.875 full and 0.671 LOD1. F02 concerns shading across the join.
- **stability**: FAIL - F01 affects side rest with the 5-piece collider. All three visible exports measure 0.037 × 0.037 × 0.137 m with bottom centre at the origin, +Y up in the files and +Z in inspection coordinates. Assuming wood 0.70 and metal 7.85 g/cm³, centre height is 43.205 / 43.122 mm. Upright margins are 11.726 / 11.655 mm with lean limits 15.18° / 15.12°. The 13.54 mm margin in metrics.json exceeds the 11.80 mm outer radius of the actual z=0 footprint. It was excluded from the stability decision.
- **material_grain_direction**: PASS - The visible grain runs along the grip. Mean absolute RGB change per mm along and across the exterior is 4.45 / 10.44 full and 4.55 / 10.12 LOD1. Both UV sets on all three exports have zero positive-area triangle overlaps, flips or collapses and a 16 px minimum disjoint island gap at 1024. Worst stretch ratios 2.55 / 2.66 occur on the hidden tenon end. All four 640 × 480 crops match 04 pixel for pixel with no clipped channels. The metal head and shaft have distinct albedos. GLB base colour, normal and packed channels match the supplied maps.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | Turned wooden grip including the blind bore and tenon | PASS |
| P02 | Metal tang and ferrule, continuous with the point | PASS |
| P03 | Exposed tapered point and its shading at the ferrule | FAIL |
| P04 | Collider 1, butt to z=21.65 mm | PASS |
| P05 | Collider 2, grip to z=50.32 mm | FAIL |
| P06 | Collider 3, waist to z=62.25 mm | PASS |
| P07 | Collider 4, neck to z=81 mm | PASS |
| P08 | Collider 5, point to z=137 mm | FAIL |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | P01 ↔ flat support | grounding | PASS | The full butt lies at z=0. Its 28 triangles cover 433.773 mm² in FBX/GLB and 20 cover 430.275 mm² in LOD1. The contact polygons are convex. The shadow floor at −0.2 mm in 02 is excluded. |
| J02 | P01 bore ↔ P02 tang | mortise | PASS | Blind bore z=54.68–76.65, tang end z=55.22. Insertion 21.43 mm, bottom clearance 0.54 mm. The matching radius 2.43 mm walls seat all around at z=56.07–60.26. Contact areas 63.438 / 62.926 mm² in full / LOD1. At z=67.46 the radial relief reaches 0.070 mm. |
| J03 | P01 shoulder ↔ P02 ferrule rim | axial seat | PASS | Opposed faces at z=71.00 touch over all 29.358 / 31.654 mm² of rim. The dark line at cu_01 (360,251), gray 22, follows the recessed bevel. No open gap through the seat. |
| J04 | P01 tenon ↔ P02 ferrule interior | clearance | PASS | The sleeve surrounds 5.65 mm of wood. At z=71.18 the radial gap is 0.235–0.241 mm full and 0.229–0.241 mm LOD1. At z=76.65 the wood ends 0.29 mm below the roof. Near that end its thinnest radial wall is 2.096 / 2.045 mm. The rim has 0.686 / 0.682 mm of radial metal just above its seat. |
| J05 | P02 ferrule ↔ P03 shaft | continuous solid | PASS | The cavity roof at z=76.94 and the shoulder at z=81 leave 4.06 mm of stock. The shaft shares a closed connected shell with the ferrule. No separate butt joint or painted recess. |
| J06 | P03 ↔ workpiece | axial contact | PASS | Reversing the axis brings the point to the plane first, with 56 mm clear to the ferrule. The closed tip of radius 0.055 mm has 0.00919 / 0.00889 mm² of end area. All 360 axial samples contact at the same height. The tool is hand supported in use. |
| J07 | P04 ↔ flat support | grounding | PASS | Same z=0 as P01. Contact area 448.229 mm² with support inradius 11.868 mm. |
| J08 | P04 ↔ P05 | compound boundary | PASS | Shared z=21.65, radius 18.99 mm. |
| J09 | P05 ↔ P06 | compound boundary | PASS | Shared z=50.32, radius 10.95 mm. |
| J10 | P06 ↔ P07 | compound boundary | PASS | Shared z=62.25, radius 7.54 mm. |
| J11 | P07 ↔ P08 | compound boundary | PASS | At z=81 the 2.81 mm point base is inside the 5.22 mm cap. Clipping visible edges at all slab boundaries gives no positive plane excess for 1,696 full and 1,212 LOD1 test points including cuts. |
| J12 | P08 ↔ workpiece | axial contact | PASS | The collider ends at z=137 with radius 0.120 mm. No early axial collision or axial runout. |
| J13 | P01 ↔ P05 ↔ plane | side rest | FAIL | F01. At z=32.32 the collider radius is 17.96 mm and the grip radius is 17.46 mm. The wood misses all 16 stable support planes. |
| J14 | P03 ↔ P08 ↔ plane | side rest | FAIL | F01. Even the closest point of the steel remains above each of those planes. Individual mesh support chords at z=32.32 and 137 were tested for a full turn in 1° steps, with zero intervening protrusions. |

### Findings

- **F01 [S1]** — `Side rest on the supplied compound collider, P05 at z=32.32 mm and P08 at z=137 mm. Local millimetres after conversion to Z up.`
  - *Observed*: All 16 stable side orientations separate both visible supports from the plane. Gaps at the grip and point are 0.15956–0.21372 and 0.06186–0.06288 mm for FBX/GLB, 0.16606–0.27215 and 0.06188–0.06387 mm for LOD1. At azimuth 33.75° the collider rests on 0.820092x + 0.547968y + 0.164862z = 22.702222. The closest FBX vertices (13.65078,10.88613,32.32) and (0.04300,0.03429,137) clear it by 0.21372 and 0.06203 mm. The projected centre lies inside the contact triangle with barycentric weights (0.43531,0.43617,0.12852).
  - *Impact*: When the tool lies on a flat surface supported by its collision shapes, a continuous gap remains under both ends. At 8 px/mm the example grip gap spans 1.71 px. This is a rigid geometry test without engine contact offsets. Upright and axial tip contact are unaffected.
  - *Fix*: Fit the bearing profiles of the grip and point colliders to common support planes on both visible meshes. Check the rings at z=32.32 and 137 mm together so one end cannot lever the other off the floor. Preserve the upright base and working reach. Retest each stable side orientation for clearance and intrusion.
- **F02 [S2]** — `Exposed steel shaft P03, z=81.32–112.23 mm, radius 2.40–1.66 mm. 06_export_reimport_compare.png at x=232, 684, 1136 and y=168–210 px.`
  - *Observed*: The lower shaft loses the narrow highlight in LOD1. The geometric face normals tilt only 1.337° and 1.304° above the transverse plane. At the first shaft ring the vertex normals tilt 24.465° in FBX and 2.093° in LOD1. At the next ring they tilt 1.928° and 1.609°. GLB matches the FBX normals to 0.000065 per component. Across the central three columns of the same shot the grayscale ranges are 137–189, 160–164 and 137–189 in FBX, LOD1 and GLB respectively. The sampled steel metallic value is 244/255 in both FBXs.
  - *Impact*: The reflection changes across the long straight taper at the same viewing angle. The point looks matte in the middle panel and the metal finish changes visibly between detail levels.
  - *Fix*: Keep the small shoulder bevel from tilting the shading normals across the 30.91 mm shaft span. Match the shaft-side normals at z=81.32 mm to the taper in both meshes, preserve the bevel shading and compare the three reimports again with the same camera and lighting.

## Round 5 — PASS

- **Reviewed At**: `2026-12-27T19:41:03Z`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: aa0ce9e560.png　洋梨形の木の柄を手のひらで押し、細い金属の先で革などに下穴をあける、目打ちか錐に見える。赤茶色の縦の木目、真鍮らしい金色の口金、灰色の鋼らしい針が区別できる。柄の底で立ち、針先は上を向いている。輪郭に大きな崩れや部品の浮きは見えない。口金の下縁の細い黒線が隙間か陰影か、針がどこまで刺さっているか、底の座りはこの一枚では判断できない。
- **Summary**: 初見で木柄の目打ちと用途を識別でき、通常版・GLB・LOD1のいずれも軸の差し込み、口金の座り、接地を確認した。実接地の余裕は記録値より小さい11.73 mmだが、重心投影は支持域の中央にあり、静的な実物審査で差し戻しに該当する欠陥はなかった。

### Structural Review

- **fastening**: PASS - 05および4.123°の縦断面を30 px/mmで照合。柄の止まり穴に金属部を軸方向から入れられる。軸の先細り部、14面のはめ合い、首を覆う口金、環状の肩を確認。三角形の接触候補は通常版・GLBで452組、LOD1で417組。肩は172／137組、残りは各280組で軸の当たりとその両端。中間のz=61.255 mmでは穴半径から軸半径を引くと全周で+0.00943～+0.00967 mm。穴側と軸側を区別して確認した。両部材の共存域16区間で上下端近傍と中央の断面に正面積の食い込みなし。自己交差、同一三角形、外に露出する同一平面の競合なし。
- **load_path**: PASS - 手のひらから柄底、木の肩、口金と連続する金属軸、針先へ押す力が伝わる。軸の細くなるz=67.46 mmの断面は16.916 mm²。針を抜く方向の保持力や実材の強度は静的形状から保証しない。置いた状態では木の平底が全体を支える。FBXの単位は100 cm、GLBはm、双方+Y上を(x,−z,y)に変換。全表示版の範囲は(−0.0185,−0.0185,0)～(0.0185,0.0185,0.137) m。小物上限2000に対してFBX／GLB 1988、LOD1 1652 tris。実ファイル4点のSHA-256はmetrics.jsonと一致。再読込頂点数998／1205／830。FBXとGLBは全1988面の向きと座標が一致、法線成分差最大0.0000642、UV差最大0.000000030。06の同一画角で各行の左端30 pxとの色差が27を超える最大連結域を比較し、FBX対LOD1のIoUは0.99835、対GLBは0.99976。影を含み得るため接地は実形状で判定。
- **stability**: PASS - 投影重心は全版で軸心。木と金属の体積46126.73／1738.01 mm³、均質なら重心高29.224 mm、密度を仮に0.70／8.0 g/cm³とすると43.418 mm、LOD1で43.189 mm。後者の密度条件で転倒開始角は最小約15.1°。各部の重心がそれぞれ軸上にあり、材質による重量差で投影点は外れない。metrics.jsonの重心高41.23 mmと安定余裕13.54 mmは採用しなかった。13.54 mmはz=1.56 mmの輪郭まで含めた値に一致し、実接地の縁までの最短距離は11.726 mm、コライダーは11.868 mm。
- **material_grain_direction**: PASS - 02の六方向と10方位の色・単色斜光で木目が柄の長手に沿い、腹から首へ回る。cu_02内部の明度勾配は横方向が縦の2.30倍。近接4枚は640×480の原寸で04の各枠と画素一致。灰度範囲は順に19～155、18～167、55～154、112～215、各RGBの0・255は0件。木／口金／針の面中心で金属度0／244／244、粗さ52～113／67～97／52～75（8 bit）。GLBの色・法線・ORM各チャンネルは実テクスチャと一致。03に外面の赤い反転なし。表示3版で面法線と頂点法線の内積最小0.875以上、GLBの法線と接線の内積絶対値最大0.0000851。UV0・UV1とも全三角形の2D交差で正面積重複、潰れ、反転は各0。7島、1024換算で島間最小16 px。伸縮比最大2.553は口金内のz=76.65付近。露出した木柄側面は最大2.046、LOD1で2.085。木目の断裂や素材の取り違えは見られない。

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P01 | 木柄、平底、段付き首、止まり穴（通常版・GLB 1176 tris、LOD1 1008 tris） | PASS |
| P02 | 金色の口金と肩の環状座面（通常版・GLB 476 tris、LOD1 308 tris） | PASS |
| P03 | 鋼色の差し込み軸から針先まで（各版336 tris、口金と同じ連結体） | PASS |
| P04 | 複合コライダー6体（柄底から針先へ188、220、220、60、188、136 tris） | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | P01 ↔ 置き面 | grounding | PASS | 02の撮影床は−0.2 mm。実物の底面中心を原点、鉛直を+Z、正面を−Yとした計測では、全表示版ともz=0 mmに外接半径11.80 mmの正28角形を構成する28面が接地。接地面積433.773 mm²、外周73.986 mm、下向きの突出なし。cu_00の底縁はx=330、y=371付近で床影に連続。 |
| J02 | P01 止まり穴 ↔ P03 差し込み軸 | mortise | PASS | 05左と実物の軸断面。中心(x,y)=(0,0) mm。穴口z=76.65、穴底54.68、軸端55.22。穴深さ21.97、差し込み21.43、底の逃げ0.54 mm。z=56.07～60.26の長さ4.19 mmで穴と軸は半径2.43 mmの同位相14角形。両端と穴壁の14点ずつのXYが完全一致し、全周の当たりは63.438 mm²。z=67.46で片側0.068～0.070 mmの逃げ、z=76.24で再び同径。木の口端の最小肉厚2.096 mm。 |
| J03 | P01 首の段 ↔ P02 口金の裾 | shoulder seating | PASS | cu_01のx=116～607で暗線の谷はy=222～252、灰度18～62。断面では両方の面取りの谷に当たる。z=71.000 mmの環状座面は半径5.86～6.55 mm、離隔0で全周が重なる。座面の全域29.358 mm²、LOD1も26.007 mm²を木が支持。最小幅0.686／0.673 mm。木の首が5.65 mm入り、内天井z=76.94まで0.29 mmの逃げがある。外面に開く隙間や重複面はない。 |
| J04 | P02 口金 ↔ P03 軸・針 | continuous metal section | PASS | 金属部は1個の閉じた連結体。下面z=76.94、半径2.65 mmと上面z=81.00、半径2.72 mmに各14本の共有辺があり、色境界をまたいで軸から口金に断面が続く。軸を隠しても口金だけで木の穴が埋まる構造ではない。金属の色分けから内部の材種や別部品の接合法は推定しない。 |
| J05 | P03 針先 ↔ 作業面・P04 先端 | working contact | PASS | cu_03の先端は中心x=320、y=99付近の約6 px。軸を反転して針を下に向けると、全表示版と当たり判定の先端z=137 mmが最初に接触。直径0.110 mm、端面0.0091875 mm²。口金まで56.00 mm、木柄まで60.35 mmあり、他部材が先に当たらない。単独で針先に立たせる用途は想定しない。 |
| J06 | P04 複合6体の隣接5面 ↔ 表示形状・床 | collider grounding | PASS | 各体の端面はz=14.01、32.32、50.32、62.25、81.00 mmで順に接し、共通面積1051.715、949.702、366.865、174.049、23.982 mm²。底はz=0、面積448.229 mm²で表示底面の欠け0。各凸体の面からの頂点突出は最大0.00000145 mm。高さ120断面×720方位を各版で比較し、半径方向の張り出しはz≈71で最大0.7795 mm、LOD1で0.9025 mm。横置きの支持平面も0.5°刻み720方向で比較し、支持位置はz=32.32と137 mm、軸の傾き9.38～9.44°、両版との平面差は表示精度0.0000001 mmで0。 |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
