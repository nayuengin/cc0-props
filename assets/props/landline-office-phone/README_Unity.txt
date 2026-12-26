# Office Desk Phone (オフィスの固定電話)

- **License**: CC0 1.0 Universal (Public Domain) — Commercial use OK, modification OK, no attribution required.
- **Category**: office
- **Dimensions**: 0.210 m (W) x 0.184 m (D) x 0.118 m (H)
- **Triangles (LOD0)**: 1,928 tris
- **Origin / Pivot**: Bottom-center (0, 0, 0) — drop directly onto floors/tables
- **Scale & Axis**: 1.0 meter scale, Unity Y-up, +Z forward

## Unity Quick Setup

### Option A: Ready-to-Use UnityPackage (Recommended)
1. Drag `landline-office-phone.unitypackage` into your Unity 2022.3+ project.
2. Drag the Prefab from `Assets/CC0Props/office/landline-office-phone/` directly into your scene.
   - Standard PBR Material, Normal Map, MetallicSmoothness, AO, Collider, and LODGroup are pre-configured.

### Option B: Manual FBX + PBR Setup
1. Import `landline-office-phone.fbx`, `landline-office-phone_lod1.fbx`, `landline-office-phone_collider.fbx`, and `textures/`.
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
   
4. Collider: Attach `landline-office-phone_collider.fbx` as a Convex `MeshCollider` (or add BoxColliders matching its sub-parts) and disable its MeshRenderer.
