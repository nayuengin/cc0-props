# Industrial Steel Bookshelf (アイアンフレーム4段本棚)

- **License**: CC0 1.0 Universal (Public Domain) — Commercial use OK, modification OK, no attribution required.
- **Category**: furniture
- **Dimensions**: 0.900 m (W) x 0.340 m (D) x 1.560 m (H)
- **Triangles (LOD0)**: 7,824 tris
- **Origin / Pivot**: Bottom-center (0, 0, 0) — drop directly onto floors/tables
- **Scale & Axis**: 1.0 meter scale, Unity Y-up, +Z forward

## Unity / VRChat Quick Setup

### Option A: Ready-to-Use UnityPackage (Recommended)
1. Drag `industrial-bookshelf.unitypackage` into your Unity 2022.3 / VRChat World project.
2. Drag the Prefab from `Assets/CC0Props/furniture/industrial-bookshelf/` directly into your scene.
   - Standard PBR Material, Normal Map, MetallicSmoothness, AO, Collider, and LODGroup are pre-configured.

### Option B: Manual FBX + PBR Setup
1. Import `industrial-bookshelf.fbx`, `industrial-bookshelf_lod1.fbx`, `industrial-bookshelf_collider.fbx`, and `textures/`.
2. Texture import settings:
   - `albedo.png`: sRGB ON
   - `normal.png`: Texture Type = **Normal map**
   - `metallic_smoothness.png`: sRGB **OFF** (RGB = Metallic, Alpha = Smoothness)
   - `ao.png`: sRGB **OFF**
   
3. Create a **Standard** (or **lilToon / Filamented**) material:
   - Albedo -> `albedo.png`
   - Metallic -> `metallic_smoothness.png` (Smoothness Source: Metallic Alpha, Smoothness = 1.0)
   - Normal Map -> `normal.png`
   - Occlusion -> `ao.png`
   
4. Collider: Attach `industrial-bookshelf_collider.fbx` as a Convex `MeshCollider` (or add BoxColliders matching its sub-parts) and disable its MeshRenderer.
