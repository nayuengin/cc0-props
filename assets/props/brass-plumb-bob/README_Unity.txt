# Brass Plumb Bob (真鍮の下げ振り)

- **License**: CC0 1.0 Universal (Public Domain) — Commercial use OK, modification OK, no attribution required.
- **Category**: tools
- **Dimensions**: 0.082 m (W) x 0.031 m (D) x 0.031 m (H)
- **Triangles (LOD0)**: 1,944 tris
- **Origin / Pivot**: Bottom-center (0, 0, 0) — drop directly onto floors/tables
- **Scale & Axis**: 1.0 meter scale, Unity Y-up, +Z forward

## Unity Quick Setup

### Option A: Ready-to-Use UnityPackage (Recommended)
1. Drag `brass-plumb-bob.unitypackage` into your Unity 2022.3+ project.
2. Drag the Prefab from `Assets/CC0Props/tools/brass-plumb-bob/` directly into your scene.
   - Standard PBR Material, Normal Map, MetallicSmoothness, AO, Collider, and LODGroup are pre-configured.

### Option B: Manual FBX + PBR Setup
1. Import `brass-plumb-bob.fbx`, `brass-plumb-bob_lod1.fbx`, `brass-plumb-bob_collider.fbx`, and `textures/`.
2. Texture import settings:
   - `albedo.png`: sRGB ON
   - `normal.png`: Texture Type = **Normal map**
   - `metallic_smoothness.png`: sRGB **OFF** (RGB = Metallic, Alpha = Smoothness)
   - `ao.png`: sRGB **OFF**
   
3. Create a **Standard** (or **URP / HDRP / custom PBR**) material:
   - Albedo -> `albedo.png`
   - Metallic -> `metallic_smoothness.png` (Smoothness Source: Metallic Alpha, Smoothness = 1.0)
   - Normal Map -> `normal.png`
   - Occlusion -> `ao.png`
   
4. Collider: Attach `brass-plumb-bob_collider.fbx` as a Convex `MeshCollider` (or add BoxColliders matching its sub-parts) and disable its MeshRenderer.
