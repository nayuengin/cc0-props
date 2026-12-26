# Independent Adversarial 3D Review — `oni-horn-headband`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 1 — REJECT

- **Reviewed At**: `2026-12-26T15:29:52+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=1`, `S3=0`
- **Blind Identification**: A costume headband with two striped yellow and charcoal oni horns on a curved dark open band.
- **Summary**: The two striped horns and open crescent band read well from the front, rear and at small scale. Both horns connect continuously to the band. A dark serrated line climbs the rear of one yellow horn along the UV cut.

### Structural Review

- **fastening**: Both horn bases share 20 edges apiece with the band shell at either resolution. Each tip closes over 20 edges and each rounded band end over 12. There is no floating trim or internal base disk.
- **load_path**: Each broad horn root flows into both sides of the curved band. The inside face rests against a head, with the narrower side arms carrying the load. Both arms are clear of the head opening.
- **stability**: Both curved ends have their lowest vertices at X +/-54.965 Y0 Z0. The volume center projects to the middle of the contact line on both meshes. This wearable needs support against rocking fore and aft. Collider C2 and C6 reach Z0 at the same X on lines spanning Y +/-8.586. The convex support polygon spans the axis with 8.586 mm margin and no offset in height.
- **material_grain_direction**: The band has a fine diagonal weave. The horn nap follows the rounded tips and the two irregular dark stripes read as textile decoration. A separate dark mark at the rear of the negative X horn follows the UV cut for just the first edge.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P0 | Wrapped dark open band and lining, 1152 / 720 triangles | PASS |
| P1 | -X rounded end, 12 / 12 triangles | PASS |
| P2 | -X striped horn, 320 / 200 triangles | FAIL F01 |
| P3 | -X soft tip, 20 / 20 triangles | PASS |
| P4 | +X rounded end, 12 / 12 triangles | PASS |
| P5 | +X striped horn, 320 / 200 triangles | PASS |
| P6 | +X soft tip, 20 / 20 triangles | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | P0 to P1 | Wrapped dark open band and lining to -X rounded end | PASS | Shared edges 12 / 12, length 36.06 / 36.06 mm. Height 0.00 to 4.69 mm. |
| J02 | P0 to P2 | Wrapped dark open band and lining to -X striped horn | FAIL F01 | Shared edges 20 / 20, length 151.82 / 151.82 mm. Height 91.68 to 121.49 mm. |
| J03 | P0 to P4 | Wrapped dark open band and lining to +X rounded end | PASS | Shared edges 12 / 12, length 36.06 / 36.06 mm. Height 0.00 to 4.69 mm. |
| J04 | P0 to P5 | Wrapped dark open band and lining to +X striped horn | PASS | Shared edges 20 / 20, length 151.82 / 151.82 mm. Height 91.68 to 121.49 mm. |
| J05 | P2 to P3 | -X striped horn to -X soft tip | PASS | Shared edges 20 / 20, length 18.26 / 18.26 mm. Height 156.46 to 160.18 mm. |
| J06 | P5 to P6 | +X striped horn to +X soft tip | PASS | Shared edges 20 / 20, length 18.26 / 18.26 mm. Height 156.46 to 160.18 mm. |
| J07 | P2 rear UV cut | Join yellow felt across the wrap | FAIL F01 | The first shared edge has black contamination on both texture margins. Geometry is continuous. |
| J08 | P5 rear UV cut | Join yellow felt across the wrap | PASS | The matching cut is yellow above the root. |
| J09 | C2 to C1 | Carry band contact | PASS | Adjacent convex pieces share a common end plane with zero separation. |
| J10 | C1 to C0 | Carry band contact | PASS | Adjacent convex pieces share a common end plane with zero separation. |
| J11 | C0 to C4 | Carry band contact | PASS | Adjacent convex pieces share a common end plane with zero separation. |
| J12 | C4 to C5 | Carry band contact | PASS | Adjacent convex pieces share a common end plane with zero separation. |
| J13 | C5 to C6 | Carry band contact | PASS | Adjacent convex pieces share a common end plane with zero separation. |
| J14 | C3 to C0 | Anchor horn proxy | PASS | Convex half spaces overlap at the base. |
| J15 | C3 to C1 | Anchor horn proxy | PASS | Convex half spaces overlap at the base. |
| J16 | C7 to C4 | Anchor horn proxy | PASS | Convex half spaces overlap at the base. |
| J17 | C7 to C5 | Anchor horn proxy | PASS | Convex half spaces overlap at the base. |
| J18 | P1 to C2 | Rest on the same ground plane | PASS | Both lower to Z0 at the same X. The simplified end widens contact along Y. |
| J19 | P4 to C6 | Rest on the same ground plane | PASS | Both lower to Z0 at the same X. The simplified end widens contact along Y. |

### Findings

- **F01 [S2]** — `-X horn rear base UV cut, P2, full FBX triangles 1165/1202 and LOD1 733/770. Inspect from (-0.45,1,0.44).`
  - *Observed*: A serrated dark streak runs 3.042 mm up the yellow fabric from (-48.760,20.384,107.109) to (-50.021,19.240,109.630). It survives hiding the band, disabling light and switching LODs. Bilinear albedo at the edge midpoint samples RGB 66/57/44 and 63/53/42 at top-origin (49.548,667.592) and (974.452,667.592). Moving about 0.15 mm into either face returns 220/164/45 and 218/163/44. The mirrored edge samples 241/181/46 and 234/175/44. Across 2,001 samples per side the red channel falls below 140 in 51.8 and 52.9 percent on P2, versus 2.1 and 2.2 percent on P5.
  - *Impact*: The rear close view shows a short dark tear in one horn where the diagonally cut texture samples the band color.
  - *Fix*: Dilate the yellow fabric color and roughness independently on both sides of the horn wrap seam down to its root. Keep the dark band separate and inspect the rear close up unlit and under side light on both LODs and the embedded GLB.

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T07:00:49.049373+00:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A black open hairband with two outward-leaning yellow horns, each wrapped in a pair of black stripes. It reads as an oni or tiger-striped costume accessory.
- **Summary**: The two striped horns share solid roots with the open band. Each side retains a rounded end, a clear opening and two continuous dark stripes in both detail levels. The six evidence views, previews and reload agree with the 158 x 48 x 160.18 mm geometry. The main FBX and GLB have 1856 triangles and the reduced FBX has 1184. Each has a single closed outward surface after welding export seams, no nonadjacent crossings and no zero-area triangles or positive-area overlap on either UV set.

### Structural Review

- **fastening**: The horn bases flare around the band with uninterrupted cross sections. The yellow border follows the outside of each shoulder. No detached ornament, embedded back face or separate stripe geometry appears at the join.
- **load_path**: The broad shoulders feed a 14.25 mm crown and two curved arms that taper into rounded end caps. The inner arc and sides distribute contact when worn. The horns stay outside the opening.
- **stability**: The lowest vertices are at X=+/-54.965 mm and Y=0 in both detail levels. The uniform-density center projects between them with zero fore-aft margin. Upright placement needs support. The collision tips each use a 17.17 mm contact edge centered on the corresponding display contact at Z=0.
- **material_grain_direction**: The dark band carries a fine diagonal weave around the arch. The yellow horns have a softer nap and median roughness near 200/255 against 130/255 on the sides. Both are nonmetallic. All six 1024-square maps match the embedded channels and their packing.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| P001 | Central crown and lining | PASS |
| P002 | Left arched shoulder | PASS |
| P003 | Left curved side | PASS |
| P004 | Left rounded temple end | PASS |
| P005 | Left flared yellow root | PASS |
| P006 | Left horn body | PASS |
| P007 | Left lower dark stripe | PASS |
| P008 | Left upper dark stripe | PASS |
| P009 | Left rounded horn tip | PASS |
| P010 | Collision hull 01 for left upper arc | PASS |
| P011 | Collision hull 02 for left side arc | PASS |
| P012 | Collision hull 03 for left end | PASS |
| P013 | Collision hull 04 for left horn | PASS |
| P014 | Right arched shoulder | PASS |
| P015 | Right curved side | PASS |
| P016 | Right rounded temple end | PASS |
| P017 | Right flared yellow root | PASS |
| P018 | Right horn body | PASS |
| P019 | Right lower dark stripe | PASS |
| P020 | Right upper dark stripe | PASS |
| P021 | Right rounded horn tip | PASS |
| P022 | Collision hull 05 for right upper arc | PASS |
| P023 | Collision hull 06 for right side arc | PASS |
| P024 | Collision hull 07 for right end | PASS |
| P025 | Collision hull 08 for right horn | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J001 | Crown / inner surface | Preserve the opening | PASS | Central rays meet only Z=112.70 and 126.95 mm. The inside remains smooth and closed in both levels. |
| J002 | Left shoulder / crown | Spread the ornament load | PASS | The shoulder merges with the crown in a continuous section at Z=116.5 mm. The span at 25 mm from center retains over 14 mm of thickness. |
| J003 | Left curved side / shoulder | Carry the arch | PASS | The body remains solid at Z=88.8 mm with more than 410 square mm of section. The side is 10 mm thick at Z=51.9 mm. |
| J004 | Left end / side | Avoid an open or sharp end | PASS | The rounded section grows from about 10.47 square mm at Z=0.41 mm to over 92 square mm at Z=2.1 mm. |
| J005 | Left end / ground | Check actual minimum height | PASS | One tip vertex lies at X=-54.965 mm and Z=0. The surrounding surface curves upward in both levels. |
| J006 | Left horn root / shoulder | Prevent a floating attachment | PASS | A single section through the base normal to the horn axis measures about 1318 square mm in the main mesh and 1275 in reduced detail. |
| J007 | Left horn / root | Carry the taper | PASS | The section remains filled through the outward slope and exceeds 940 square mm at Z=127.1 mm. |
| J008 | Left lower stripe / horn | Maintain the wrapped fabric pattern | PASS | Along 24 azimuths sampled every 0.25 mm up the horn, the stripe starts and ends once on every path in both meshes. The stripe boundary follows the nap. |
| J009 | Left upper stripe / horn | Maintain the wrapped fabric pattern | PASS | Along 24 azimuths sampled every 0.25 mm up the horn, the stripe starts and ends once on every path in both meshes. The stripe boundary follows the nap. |
| J010 | Left tip / horn | Round off the crest | PASS | The tip still has 21.64 square mm of section at Z=159.11 mm before closing at Z=160.18 mm. |
| J011 | Left collision upper arc / side arc | Join the proxy curves | PASS | The shared oblique face measures 424.28 square mm. |
| J012 | Left collision side / end | Keep the lower arc connected | PASS | The contact face spans 250.39 square mm at Z=51.90 mm. |
| J013 | Left collision horn / upper arc | Connect horn volume to the band | PASS | Overlapping sections reach about 204 square mm. The simplified horn ends 0.72 mm below the visible crest. |
| J014 | Left collision horn / side arc | Bridge the shoulder | PASS | Sampled horizontal sections share up to 151.5 square mm around the base. |
| J015 | Left collision end / floor | Align the contact edge | PASS | The edge at X=-54.965 mm and Z=0 runs between Y=-8.586 and +8.586 mm. |
| J016 | Right shoulder / crown | Spread the ornament load | PASS | The shoulder merges with the crown in a continuous section at Z=116.5 mm. The span at 25 mm from center retains over 14 mm of thickness. |
| J017 | Right curved side / shoulder | Carry the arch | PASS | The body remains solid at Z=88.8 mm with more than 410 square mm of section. The side is 10 mm thick at Z=51.9 mm. |
| J018 | Right end / side | Avoid an open or sharp end | PASS | The rounded section grows from about 10.47 square mm at Z=0.41 mm to over 92 square mm at Z=2.1 mm. |
| J019 | Right end / ground | Check actual minimum height | PASS | One tip vertex lies at X=54.965 mm and Z=0. The surrounding surface curves upward in both levels. |
| J020 | Right horn root / shoulder | Prevent a floating attachment | PASS | A single section through the base normal to the horn axis measures about 1318 square mm in the main mesh and 1275 in reduced detail. |
| J021 | Right horn / root | Carry the taper | PASS | The section remains filled through the outward slope and exceeds 940 square mm at Z=127.1 mm. |
| J022 | Right lower stripe / horn | Maintain the wrapped fabric pattern | PASS | Along 24 azimuths sampled every 0.25 mm up the horn, the stripe starts and ends once on every path in both meshes. The stripe boundary follows the nap. |
| J023 | Right upper stripe / horn | Maintain the wrapped fabric pattern | PASS | Along 24 azimuths sampled every 0.25 mm up the horn, the stripe starts and ends once on every path in both meshes. The stripe boundary follows the nap. |
| J024 | Right tip / horn | Round off the crest | PASS | The tip still has 21.64 square mm of section at Z=159.11 mm before closing at Z=160.18 mm. |
| J025 | Right collision upper arc / side arc | Join the proxy curves | PASS | The shared oblique face measures 424.28 square mm. |
| J026 | Right collision side / end | Keep the lower arc connected | PASS | The contact face spans 250.39 square mm at Z=51.90 mm. |
| J027 | Right collision horn / upper arc | Connect horn volume to the band | PASS | Overlapping sections reach about 204 square mm. The simplified horn ends 0.72 mm below the visible crest. |
| J028 | Right collision horn / side arc | Bridge the shoulder | PASS | Sampled horizontal sections share up to 151.5 square mm around the base. |
| J029 | Right collision end / floor | Align the contact edge | PASS | The edge at X=54.965 mm and Z=0 runs between Y=-8.586 and +8.586 mm. |
| J030 | Left / right collision halves | Preserve a single open arch | PASS | The two crown faces meet over 554.04 square mm. The gap matches the display mesh at 100.19 mm near the tips and 138 mm at mid-height. Flat proxy facets narrow it by about 5.2 mm per side at Z=85.2 mm without closing the arch. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).

## Changes verified

両角の裏側のUV境界で隣の色が漏れていたため、焼き込み余白をEXTEND方式に変更。3.042 mmの黒い線が消え、縞模様の連続を両LODで確認。
