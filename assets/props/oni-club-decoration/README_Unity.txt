# Gilded Oni Club Ornament (鬼の金棒飾り)

- **License**: CC0 1.0 Universal (Public Domain) — Commercial use OK, modification OK, no attribution required.
- **Category**: setsubun
- **Dimensions**: 0.082 m (W) x 0.082 m (D) x 0.240 m (H)
- **Triangles (LOD0)**: 1,984 tris
- **Origin / Pivot**: Bottom-center (0, 0, 0) — drop directly onto floors/tables
- **Scale & Axis**: 1.0 meter scale, Unity Y-up, +Z forward

## Unity Quick Setup

### Option A: Ready-to-Use UnityPackage (Recommended)
1. Drag `oni-club-decoration.unitypackage` into your Unity 2022.3+ project.
2. Drag the Prefab from `Assets/CC0Props/setsubun/oni-club-decoration/` directly into your scene.
   - Standard PBR Material, Normal Map, MetallicSmoothness, AO, Collider, and LODGroup are pre-configured.

### Option B: Manual FBX + PBR Setup
1. Import `oni-club-decoration.fbx`, `oni-club-decoration_lod1.fbx`, `oni-club-decoration_collider.fbx`, and `textures/`.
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
   
4. Collider: Attach `oni-club-decoration_collider.fbx` as a Convex `MeshCollider` (or add BoxColliders matching its sub-parts) and disable its MeshRenderer.
