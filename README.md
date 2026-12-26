# CC0 Props Library

**CC0 1.0 Public Domain** — Free forever. Commercial use OK. No attribution required.

A curated, Unity-ready 3D props library of **171 models across 21 categories**, authored procedurally in Blender 4.5 with Cycles-baked PBR textures, real-world metric scale, bottom-center origins, LOD1s for higher-poly meshes, and simplified colliders. Convex colliders span cavities. For objects that need to fit inside a vessel, replace the proxy with compound colliders.

- **Live Interactive Catalog**: https://nayuengin.github.io/cc0-props/
- **Downloads (GLB / FBX / UnityPackage / ZIP / previews)**: served from the distribution CDN `https://cc0-assets.nayuengin.dev/` at immutable per-model paths (`props/<id>/<hash>/<file>`); the machine-readable index is [`data/catalog.json`](https://nayuengin.github.io/cc0-props/data/catalog.json) with a SHA-256 for every file
- **Archived Release v1.5.0 (frozen)**: https://github.com/nayuengin/cc0-props/releases/tag/v1.5.0
- **LLM / AI Retrieval Index (`llms.txt` / `llms-full.txt`)**: https://nayuengin.github.io/cc0-props/llms.txt / https://nayuengin.github.io/cc0-props/llms-full.txt
- **XML Sitemap**: https://nayuengin.github.io/cc0-props/sitemap.xml
- **Unity 2022.3 Import Record**: [`docs/unity-verification.md`](./docs/unity-verification.md) (**171 / 171**)
- **CC0 Provenance Ledger**: [`ledger/cc0-provenance.json`](./ledger/cc0-provenance.json)
- **License**: [CC0 1.0 Universal (Public Domain Dedication)](./LICENSE)
- **Curator**: nayuengin

## Included Categories (`v1.5.0` — 171 Props)

| Category | 日本語 | Props | Release Pack |
|---|---|---:|---|
| Furniture | 家具 | 10 | `cc0-props-furniture.zip` |
| Lighting | 照明 | 8 | `cc0-props-lighting.zip` |
| Kitchen & Tableware | キッチン・食器 | 8 | `cc0-props-kitchen.zip` |
| Food & Drink | 食品 | 3 | `cc0-props-food.zip` |
| Books & Stationery | 本・文具 | 5 | `cc0-props-books-stationery.zip` |
| Plants & Greenery | 植物 | 4 | `cc0-props-plants.zip` |
| Tools & Workshop | 工具 | 6 | `cc0-props-tools.zip` |
| Electronics & Appliances | 家電 | 7 | `cc0-props-electronics.zip` |
| Vehicle & Street Props | 乗り物小物 | 5 | `cc0-props-vehicle-props.zip` |
| Fantasy & RPG | ファンタジー | 4 | `cc0-props-fantasy.zip` |
| Japanese & Traditional | 和風 | 6 | `cc0-props-japanese.zip` |
| Seasonal & Holiday | 季節物 | 6 | `cc0-props-seasonal.zip` |
| Office | オフィス | 23 | `cc0-props-office.zip` |
| Japanese New Year | 正月 | 18 | `cc0-props-new-year.zip` |
| Setsubun | 節分 | 15 | `cc0-props-setsubun.zip` |
| Hinamatsuri | ひな祭り | 15 | `cc0-props-hinamatsuri.zip` |
| Bath & Vanity | 浴室・洗面 | 6 | `cc0-props-wellness.zip` |
| Outdoors | アウトドア | 6 | `cc0-props-outdoors.zip` |
| Sports & Music | スポーツ・楽器 | 7 | `cc0-props-leisure.zip` |
| Laboratory | 実験器具 | 4 | `cc0-props-laboratory.zip` |
| Poop | うんこ | 5 | `cc0-props-unko.zip` |

## Technical Specification

| Property | Standard |
|---|---|
| License | CC0 1.0 Public Domain (commercial use OK, modification OK, redistribution OK, no credit required) |
| Units & Scale | Real-world meters (`1 unit = 1 m`), transforms applied (`scale = 1`, `rotation = 0`) |
| Origin / Pivot | Bottom-center `(0, 0, 0)`. Mount hanging decorations and masks on a support. Lean the kite against a wall or attach it to a frame. |
| Coordinate System | FBX: Unity Y-up, `+Z` forward; GLB: glTF 2.0 Y-up standard |
| Materials & PBR | Cycles-baked procedural PBR maps (`Albedo`, `Normal` OpenGL +Y, `Roughness`, `Metallic`, `AO`, Unity-packed `MetallicSmoothness`, optional `Emission`) |
| Polygon Budgets | Small props: `200–2,000 tris` / Medium: `1,000–5,000 tris` / Furniture: `1,500–8,000 tris` / Large: `≤ 15,000 tris` |
| Formats | `.fbx` (+ `_collider.fbx` and `_lod1.fbx` when available), `.glb`, PBR `.png` textures, Unity 2022.3 `.unitypackage` (Prefab + Standard Material + Collider + optional LODGroup) |
| Inspection | Independent review of multiple angles, close-ups, joints and cross-sections, FBX/GLB re-import checks, and Unity 2022.3.22f1 verification |

When importing FBX files manually, import the authored normals and calculate tangents with MikkTSpace. Some LOD1 meshes omit tangents. The included Unity packages already use these settings.

## Repository Structure

- `assets/props/<id>/` — Per-model records (`meta.json`, `metrics.json`, license/readme texts). Distribution binaries (`.fbx`, `.glb`, `.unitypackage`, PBR textures, WebP previews) are published to the CDN and are not stored in Git; `pipeline/r2_assets.json` is the ledger of published URLs and SHA-256 hashes
- `scripts/props/<category>/<id>.py` — Reproducible Blender 4.5 procedural generator scripts
- `reviews/<id>/` — Independent adversarial 3D review records (`review.json`, `review.md`, `contact_sheet.webp`)
- `ledger/cc0-provenance.json` — Complete CC0 provenance & license verification ledger
- `docs/` — Unity 2022.3 import verification records (`unity-verification.json`, `unity-verification.md`)
- `pipeline/` — Shared Blender craft, PBR baking, validation, rendering, and Unity packaging pipeline
- `site/` — Static web catalog with instant search, multi-filter, category ZIP downloads, and interactive Three.js 3D viewer
