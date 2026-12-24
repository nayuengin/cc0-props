# Carved Halloween Jack-o-Lantern (彫刻ジャック・オー・ランタン)

- **License**: CC0 1.0 Universal (Public Domain) — Commercial use OK, modification OK, no attribution required.
- **Category**: seasonal
- **Dimensions**: 0.282 m (W) x 0.278 m (D) x 0.300 m (H)
- **Triangles (LOD0)**: 4,924 tris
- **Origin / Pivot**: Bottom-center (0, 0, 0) — drop directly onto floors/tables
- **Scale & Axis**: 1.0 meter scale, Unity Y-up, +Z forward

## Unity / VRChat Quick Setup

### Option A: Ready-to-Use UnityPackage (Recommended)
1. Drag `jack-o-lantern-carved.unitypackage` into your Unity 2022.3 / VRChat World project.
2. Drag the Prefab from `Assets/CC0Props/seasonal/jack-o-lantern-carved/` directly into your scene.
   - Standard PBR Material, Normal Map, MetallicSmoothness, AO, Collider, and LODGroup are pre-configured.

### Option B: Manual FBX + PBR Setup
1. Import `jack-o-lantern-carved.fbx`, `jack-o-lantern-carved_lod1.fbx`, `jack-o-lantern-carved_collider.fbx`, and `textures/`.
2. Texture import settings:
   - `albedo.png`: sRGB ON
   - `normal.png`: Texture Type = **Normal map**
   - `metallic_smoothness.png`: sRGB **OFF** (RGB = Metallic, Alpha = Smoothness)
   - `ao.png`: sRGB **OFF**
   - `emission.png`: sRGB ON
3. Create a **Standard** (or **lilToon / Filamented**) material:
   - Albedo -> `albedo.png`
   - Metallic -> `metallic_smoothness.png` (Smoothness Source: Metallic Alpha, Smoothness = 1.0)
   - Normal Map -> `normal.png`
   - Occlusion -> `ao.png`
   - Emission -> `emission.png` (enable Emission)
4. Collider: Attach `jack-o-lantern-carved_collider.fbx` as a Convex `MeshCollider` (or add BoxColliders matching its sub-parts) and disable its MeshRenderer.
