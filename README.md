# CC0 Props Library

**CC0 1.0 Public Domain** — Free forever. Commercial use OK. No attribution required.

A curated, Unity & VRChat-ready 3D props library authored procedurally in Blender 4.5 with baked PBR textures, verified real-world metric scale, bottom-center origins, LODs, colliders, and strict independent adversarial 3D quality review.

- **Catalog Site**: https://nayuengin.github.io/cc0-props/
- **License**: [CC0 1.0 Universal (Public Domain Dedication)](./LICENSE)
- **Author**: nayuengin

## Technical Specification

| Property | Standard |
|---|---|
| License | CC0 1.0 Public Domain (commercial use OK, modification OK, redistribution OK, no credit required) |
| Units & Scale | Real-world meters (`1 unit = 1 m`), transforms applied (`scale = 1`, `rotation = 0`) |
| Origin / Pivot | Bottom-center `(0, 0, 0)` — drag and drop directly onto floors or surfaces |
| Coordinate System | FBX: Unity Y-up, `+Z` forward; GLB: glTF 2.0 Y-up standard |
| Materials & PBR | Cycles-baked PBR maps (`Albedo`, `Normal` OpenGL +Y, `Roughness`, `Metallic`, `AO`, plus Unity-packed `MetallicSmoothness` and optional `Emission`) |
| Polygon Budgets | Small props: `200–2,000 tris` / Medium: `1,000–5,000 tris` / Furniture: `1,500–8,000 tris` / Large: `≤ 15,000 tris` |
| Formats | `.fbx` (+ `_lod1.fbx` & `_collider.fbx`), `.glb`, PBR `.png` textures, Unity 2022.3 `.unitypackage` (Prefab + Standard Material + Collider + LOD) |
| Quality Gate | Independent adversarial review (`S0–S2 = 0`) including multi-angle, close-up joint, cross-section structural, and re-import inspection |

## Repository Structure

- `assets/props/<id>/` — Published CC0 prop deliverables (`.fbx`, `.glb`, `.unitypackage`, PBR textures, WebP previews, `meta.json`)
- `scripts/props/<category>/<id>.py` — Reproducible Blender 4.5 procedural generator scripts
- `reviews/<id>/` — Independent adversarial 3D review logs (parts, joints, structural findings, and final PASS verdicts)
- `ledger/cc0-provenance.json` — Complete CC0 provenance & license verification ledger
- `pipeline/` — Shared Blender craft, PBR baking, validation, rendering, and Unity packaging pipeline
- `site/` — Static web catalog with instant search, multi-filter, category ZIP downloads, and Three.js 3D viewer
- `docs/` — Unity import verification records and quality standards
