using System;
using System.Collections.Generic;
using System.IO;
using System.Text;
using UnityEditor;
using UnityEngine;

public static class CC0PropVerifier
{
    [Serializable]
    public class PropResult
    {
        public string propId;
        public string category;
        public bool ok;
        public string error;
        public int vertexCount;
        public int triangleCount;
        public int subMeshCount;
        public bool hasUV0;
        public bool hasUV2;
        public bool hasValidNormals;
        public float[] boundsMin;
        public float[] boundsMax;
        public float[] dimensionsM;
        public bool groundedOk;
        public bool hasLod1;
        public bool hasCollider;
        public int colliderCount;
        public float[] colliderMin;
        public float[] colliderMax;
        public bool materialsBound;
        public bool unityPackageExported;
        public long unityPackageBytes;
    }

    [Serializable]
    public class VerificationReport
    {
        public string unityVersion;
        public string verifiedAtUtc;
        public int totalProps;
        public int passedProps;
        public List<PropResult> results = new List<PropResult>();
    }

    public static void VerifyAndExportAll()
    {
        string manifestPath = GetArg("-manifest");
        string reportPath = GetArg("-report");
        if (string.IsNullOrEmpty(manifestPath) || !File.Exists(manifestPath))
        {
            Debug.LogError("[CC0PropVerifier] Missing -manifest file.");
            EditorApplication.Exit(2);
            return;
        }

        AssetDatabase.Refresh(ImportAssetOptions.ForceUpdate);

        var lines = File.ReadAllLines(manifestPath, Encoding.UTF8);
        var report = new VerificationReport
        {
            unityVersion = Application.unityVersion,
            verifiedAtUtc = DateTime.UtcNow.ToString("o"),
        };

        foreach (string rawLine in lines)
        {
            string line = rawLine.Trim();
            if (string.IsNullOrEmpty(line) || line.StartsWith("#")) continue;
            // Format: propId|category|outUnityPackagePath
            string[] parts = line.Split('|');
            if (parts.Length < 3) continue;
            string propId = parts[0].Trim();
            string category = parts[1].Trim();
            string outPkgPath = parts[2].Trim();

            PropResult res = ProcessOneProp(propId, category, outPkgPath);
            report.results.Add(res);
            report.totalProps++;
            if (res.ok) report.passedProps++;
        }

        string json = JsonUtility.ToJson(report, true);
        if (!string.IsNullOrEmpty(reportPath))
        {
            Directory.CreateDirectory(Path.GetDirectoryName(reportPath));
            File.WriteAllText(reportPath, json, new UTF8Encoding(false));
        }

        Debug.Log($"[CC0PropVerifier] Completed: {report.passedProps}/{report.totalProps} passed.");
        EditorApplication.Exit(report.passedProps == report.totalProps ? 0 : 1);
    }

    private static PropResult ProcessOneProp(string propId, string category, string outPkgPath)
    {
        var res = new PropResult { propId = propId, category = category, ok = false };
        try
        {
            string baseDir = $"Assets/CC0Props/{category}/{propId}";
            string fbxPath = $"{baseDir}/{propId}.fbx";
            string lod1Path = $"{baseDir}/{propId}_lod1.fbx";
            string colPath = $"{baseDir}/{propId}_collider.fbx";
            string texDir = $"{baseDir}/textures";

            if (!File.Exists(fbxPath))
            {
                res.error = $"Missing FBX at {fbxPath}";
                return res;
            }

            // 1. Configure TextureImporters accurately for Unity Standard PBR
            ConfigureTexture($"{texDir}/albedo.png", isNormal: false, isSrgb: true);
            ConfigureTexture($"{texDir}/normal.png", isNormal: true, isSrgb: false);
            ConfigureTexture($"{texDir}/metallic_smoothness.png", isNormal: false, isSrgb: false);
            ConfigureTexture($"{texDir}/ao.png", isNormal: false, isSrgb: false);
            ConfigureTexture($"{texDir}/emission.png", isNormal: false, isSrgb: true);

            // 2. Configure ModelImporters (scale 1.0, preserve authored UV1/UV2, import normals)
            ConfigureModel(fbxPath);
            bool hasLod1 = File.Exists(lod1Path);
            if (hasLod1) ConfigureModel(lod1Path);
            bool hasCol = File.Exists(colPath);
            if (hasCol) ConfigureModel(colPath);

            // 3. Create Standard PBR Material
            string matPath = $"{baseDir}/M_{propId}.mat";
            Material mainMat = new Material(Shader.Find("Standard"));
            mainMat.name = $"M_{propId}";

            var texAlbedo = AssetDatabase.LoadAssetAtPath<Texture2D>($"{texDir}/albedo.png");
            var texNormal = AssetDatabase.LoadAssetAtPath<Texture2D>($"{texDir}/normal.png");
            var texMetSmooth = AssetDatabase.LoadAssetAtPath<Texture2D>($"{texDir}/metallic_smoothness.png");
            var texAo = AssetDatabase.LoadAssetAtPath<Texture2D>($"{texDir}/ao.png");
            var texEmit = AssetDatabase.LoadAssetAtPath<Texture2D>($"{texDir}/emission.png");

            if (texAlbedo != null) mainMat.SetTexture("_MainTex", texAlbedo);
            if (texNormal != null)
            {
                mainMat.SetTexture("_BumpMap", texNormal);
                mainMat.SetFloat("_BumpScale", 1.0f);
                mainMat.EnableKeyword("_NORMALMAP");
            }
            if (texMetSmooth != null)
            {
                mainMat.SetTexture("_MetallicGlossMap", texMetSmooth);
                mainMat.SetFloat("_Metallic", 1.0f);
                mainMat.SetFloat("_GlossMapScale", 1.0f);
                mainMat.SetFloat("_SmoothnessTextureChannel", 0f);
                mainMat.EnableKeyword("_METALLICGLOSSMAP");
            }
            if (texAo != null)
            {
                mainMat.SetTexture("_OcclusionMap", texAo);
                mainMat.SetFloat("_OcclusionStrength", 0.75f);
            }
            if (texEmit != null)
            {
                mainMat.SetTexture("_EmissionMap", texEmit);
                mainMat.SetColor("_EmissionColor", Color.white * 1.5f);
                mainMat.EnableKeyword("_EMISSION");
                mainMat.globalIlluminationFlags = MaterialGlobalIlluminationFlags.BakedEmissive;
            }

            if (File.Exists(matPath)) AssetDatabase.DeleteAsset(matPath);
            AssetDatabase.CreateAsset(mainMat, matPath);

            // Optional Glass Material
            Material glassMat = null;
            string glassMatPath = $"{baseDir}/M_{propId}_Glass.mat";

            // 4. Instantiate FBX in memory to measure real Unity bounds, normals, UVs, and build Prefab
            GameObject fbxAsset = AssetDatabase.LoadAssetAtPath<GameObject>(fbxPath);
            if (fbxAsset == null)
            {
                res.error = "Failed to load imported FBX GameObject";
                return res;
            }

            GameObject root = new GameObject(propId);
            root.transform.position = Vector3.zero;
            root.transform.rotation = Quaternion.identity;
            root.transform.localScale = Vector3.one;

            GameObject lod0Inst = (GameObject)PrefabUtility.InstantiatePrefab(fbxAsset);
            lod0Inst.name = $"{propId}_LOD0";
            lod0Inst.transform.SetParent(root.transform, false);

            var renderers0 = lod0Inst.GetComponentsInChildren<MeshRenderer>(true);
            var filters0 = lod0Inst.GetComponentsInChildren<MeshFilter>(true);

            Bounds totalBounds = new Bounds();
            bool boundsInit = false;
            int totalVerts = 0;
            int totalTris = 0;
            int totalSub = 0;
            bool allUv0 = true;
            bool allUv2 = true;
            bool allNormValid = true;

            foreach (var mf in filters0)
            {
                Mesh m = mf.sharedMesh;
                if (m == null) continue;
                totalVerts += m.vertexCount;
                totalTris += m.triangles.Length / 3;
                totalSub += m.subMeshCount;
                if (m.uv == null || m.uv.Length == 0) allUv0 = false;
                if (m.uv2 == null || m.uv2.Length == 0) allUv2 = false;
                var norms = m.normals;
                if (norms == null || norms.Length != m.vertexCount)
                {
                    allNormValid = false;
                }
                else
                {
                    for (int i = 0; i < norms.Length; i++)
                    {
                        float sq = norms[i].sqrMagnitude;
                        if (float.IsNaN(sq) || sq < 0.01f)
                        {
                            allNormValid = false;
                            break;
                        }
                    }
                }
            }

            foreach (var mr in renderers0)
            {
                var origMats = mr.sharedMaterials;
                var newMats = new Material[origMats.Length];
                for (int i = 0; i < origMats.Length; i++)
                {
                    string mn = origMats[i] != null ? origMats[i].name.ToLowerInvariant() : "";
                    if (mn.Contains("glass") || mn.Contains("clear") || mn.Contains("lens"))
                    {
                        if (glassMat == null)
                        {
                            glassMat = CreateGlassMaterial(glassMatPath, propId);
                        }
                        newMats[i] = glassMat;
                    }
                    else
                    {
                        newMats[i] = mainMat;
                    }
                }
                mr.sharedMaterials = newMats;

                if (!boundsInit)
                {
                    totalBounds = mr.bounds;
                    boundsInit = true;
                }
                else
                {
                    totalBounds.Encapsulate(mr.bounds);
                }
            }

            // Optional LOD1 + LODGroup
            if (hasLod1)
            {
                GameObject lod1Asset = AssetDatabase.LoadAssetAtPath<GameObject>(lod1Path);
                if (lod1Asset != null)
                {
                    GameObject lod1Inst = (GameObject)PrefabUtility.InstantiatePrefab(lod1Asset);
                    lod1Inst.name = $"{propId}_LOD1";
                    lod1Inst.transform.SetParent(root.transform, false);
                    var renderers1 = lod1Inst.GetComponentsInChildren<MeshRenderer>(true);
                    foreach (var mr in renderers1)
                    {
                        var origMats = mr.sharedMaterials;
                        var newMats = new Material[origMats.Length];
                        for (int i = 0; i < origMats.Length; i++)
                        {
                            string mn = origMats[i] != null ? origMats[i].name.ToLowerInvariant() : "";
                            newMats[i] = (mn.Contains("glass") && glassMat != null) ? glassMat : mainMat;
                        }
                        mr.sharedMaterials = newMats;
                    }
                    LODGroup lg = root.AddComponent<LODGroup>();
                    lg.SetLODs(new[]
                    {
                        new LOD(0.22f, renderers0),
                        new LOD(0.03f, renderers1),
                    });
                    lg.RecalculateBounds();
                }
            }

            // Collider attachment from _collider.fbx sub-meshes
            if (hasCol)
            {
                GameObject colAsset = AssetDatabase.LoadAssetAtPath<GameObject>(colPath);
                if (colAsset != null)
                {
                    var colMeshes = colAsset.GetComponentsInChildren<MeshFilter>(true);
                    GameObject colHolder = new GameObject("Colliders");
                    colHolder.transform.SetParent(root.transform, false);
                    int ci = 0;
                    foreach (var cmf in colMeshes)
                    {
                        if (cmf.sharedMesh == null) continue;
                        GameObject cChild = new GameObject($"Collider_{++ci:D2}");
                        cChild.transform.SetParent(colHolder.transform, false);
                        var mc = cChild.AddComponent<MeshCollider>();
                        mc.sharedMesh = cmf.sharedMesh;
                        mc.convex = true;
                    }
                }
            }

            // Save Prefab
            string prefabPath = $"{baseDir}/{propId}.prefab";
            if (File.Exists(prefabPath)) AssetDatabase.DeleteAsset(prefabPath);
            PrefabUtility.SaveAsPrefabAsset(root, prefabPath);
            UnityEngine.Object.DestroyImmediate(root);

            AssetDatabase.SaveAssets();

            var saved = AssetDatabase.LoadAssetAtPath<GameObject>(prefabPath);
            var surface = AssetDatabase.LoadAssetAtPath<Material>(matPath);
            var renderers = saved.GetComponentsInChildren<MeshRenderer>(true);
            res.materialsBound = renderers.Length > 0 && surface != null &&
                surface.GetTexture("_MainTex") && surface.GetTexture("_BumpMap") &&
                surface.GetTexture("_MetallicGlossMap") && surface.GetTexture("_OcclusionMap");
            foreach (var renderer in renderers)
            {
                res.materialsBound &= renderer.sharedMaterials.Length > 0;
                foreach (var material in renderer.sharedMaterials)
                    res.materialsBound &= material != null && (material == surface || material == glassMat);
            }
            var lodGroup = saved.GetComponent<LODGroup>();
            res.hasLod1 = lodGroup != null && lodGroup.lodCount == 2 &&
                lodGroup.GetLODs()[1].renderers.Length > 0;
            Bounds collision = new Bounds();
            bool firstPoint = true;
            var colliders = saved.GetComponentsInChildren<MeshCollider>(true);
            foreach (var collider in colliders)
            {
                if (!collider.enabled || !collider.convex || collider.sharedMesh == null ||
                    collider.sharedMesh.vertexCount < 4) throw new InvalidDataException("Invalid collider mesh");
                foreach (var v in collider.sharedMesh.vertices)
                {
                    var point = collider.transform.TransformPoint(v);
                    if (firstPoint) collision = new Bounds(point, Vector3.zero);
                    else collision.Encapsulate(point);
                    firstPoint = false;
                }
            }
            res.colliderCount = colliders.Length;
            res.hasCollider = res.colliderCount > 0 && collision.Intersects(totalBounds);
            res.colliderMin = new[] { collision.min.x, collision.min.y, collision.min.z };
            res.colliderMax = new[] { collision.max.x, collision.max.y, collision.max.z };

            // Export .unitypackage containing the entire prop folder (FBX, textures, materials, prefab)
            Directory.CreateDirectory(Path.GetDirectoryName(outPkgPath));
            AssetDatabase.ExportPackage(baseDir, outPkgPath, ExportPackageOptions.Recurse);

            res.vertexCount = totalVerts;
            res.triangleCount = totalTris;
            res.subMeshCount = totalSub;
            res.hasUV0 = allUv0;
            res.hasUV2 = allUv2;
            res.hasValidNormals = allNormValid;
            res.boundsMin = new[] { Round5(totalBounds.min.x), Round5(totalBounds.min.y), Round5(totalBounds.min.z) };
            res.boundsMax = new[] { Round5(totalBounds.max.x), Round5(totalBounds.max.y), Round5(totalBounds.max.z) };
            res.dimensionsM = new[] { Round5(totalBounds.size.x), Round5(totalBounds.size.y), Round5(totalBounds.size.z) };
            res.groundedOk = boundsInit && Mathf.Abs(totalBounds.min.y) <= 0.005f;
            res.unityPackageExported = File.Exists(outPkgPath);
            res.unityPackageBytes = res.unityPackageExported ? new FileInfo(outPkgPath).Length : 0;
            res.ok = boundsInit && totalTris > 0 && allUv0 && allUv2 && allNormValid && res.groundedOk &&
                res.materialsBound && res.hasLod1 == hasLod1 && res.hasCollider && res.unityPackageExported;
            if (!res.ok && string.IsNullOrEmpty(res.error))
            {
                res.error = $"Check failed: grounded={res.groundedOk}, uv0={allUv0}, normals={allNormValid}, pkg={res.unityPackageExported}";
            }
        }
        catch (Exception ex)
        {
            res.ok = false;
            res.error = ex.Message;
        }
        return res;
    }

    private static Material CreateGlassMaterial(string path, string propId)
    {
        Material gm = new Material(Shader.Find("Standard"));
        gm.name = $"M_{propId}_Glass";
        gm.SetFloat("_Mode", 3f); // Transparent
        gm.SetInt("_SrcBlend", (int)UnityEngine.Rendering.BlendMode.One);
        gm.SetInt("_DstBlend", (int)UnityEngine.Rendering.BlendMode.OneMinusSrcAlpha);
        gm.SetInt("_ZWrite", 0);
        gm.DisableKeyword("_ALPHATEST_ON");
        gm.DisableKeyword("_ALPHABLEND_ON");
        gm.EnableKeyword("_ALPHAPREMULTIPLY_ON");
        gm.renderQueue = 3000;
        gm.color = new Color(0.88f, 0.95f, 0.94f, 0.28f);
        gm.SetFloat("_Metallic", 0.05f);
        gm.SetFloat("_Glossiness", 0.94f);
        if (File.Exists(path)) AssetDatabase.DeleteAsset(path);
        AssetDatabase.CreateAsset(gm, path);
        return gm;
    }

    private static void ConfigureTexture(string assetPath, bool isNormal, bool isSrgb)
    {
        if (!File.Exists(assetPath)) return;
        var ti = AssetImporter.GetAtPath(assetPath) as TextureImporter;
        if (ti == null) return;
        ti.textureType = isNormal ? TextureImporterType.NormalMap : TextureImporterType.Default;
        ti.sRGBTexture = isNormal ? false : isSrgb;
        ti.mipmapEnabled = true;
        ti.maxTextureSize = 2048;
        ti.SaveAndReimport();
    }

    private static void ConfigureModel(string assetPath)
    {
        if (!File.Exists(assetPath)) return;
        var mi = AssetImporter.GetAtPath(assetPath) as ModelImporter;
        if (mi == null) return;
        mi.globalScale = 1.0f;
        mi.useFileScale = true;
        mi.isReadable = true;
        mi.importNormals = ModelImporterNormals.Import;
        mi.importTangents = ModelImporterTangents.CalculateMikk;
        mi.generateSecondaryUV = false; // Use baked UV1
        mi.importAnimation = false;
        mi.importCameras = false;
        mi.importLights = false;
        mi.SaveAndReimport();
    }

    private static float Round5(float v) => (float)Math.Round(v, 5);

    private static string GetArg(string name)
    {
        var args = Environment.GetCommandLineArgs();
        for (int i = 0; i < args.Length - 1; i++)
        {
            if (args[i] == name) return args[i + 1];
        }
        return null;
    }
}
