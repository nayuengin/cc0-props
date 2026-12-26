# Publishing a catalog version

Use Blender 4.5 LTS, Unity 2022.3.22f1, Python 3.11 with Pillow, Node 22 and pnpm 12. Run commands from the repository root. Keep raw inspection material and local logs in the working copy.

## Models

1. For each script, run the dry check, then the full build with a new round number. The guarded build reserves two Blender slots including the fresh process that reimports the exports. Queue work if either slot is busy.

```shell
python pipeline/run_blender_guarded.py --slots 1 -- --python pipeline/drycheck_prop.py -- --script scripts/props/office/wall-clock-office.py
python pipeline/run_blender_guarded.py --slots 2 -- --python pipeline/build_prop.py -- --script scripts/props/office/wall-clock-office.py --round 1
```

2. Have a separate reviewer inspect the anonymous render, all six evidence sheets, actual exports and simplified meshes. Check identity, contact and support surfaces, openings, normals, both UV sets and materials in close views and from the opposite side. Record findings in `reviews/<id>/review_rN.json`. Rebuild and repeat the inspection for any defect. Keep the summary, contact sheet and correction history with the model.
3. Run `python pipeline/finalize_review.py <id>` and `python pipeline/verify_publish_integrity.py` in the production workspace that holds the original evidence and timestamps. A fresh checkout contains the summaries. Rebuild to start a new inspection.
4. Check free memory and available editor slots across the host, including batch jobs. Wait if the verification project is open. Run `python pipeline/unity_verify.py --all-passed --incremental` from a non-elevated shell. Confirm the measured dimensions, material bindings, UV channels, colliders, prefab and package files against the records in this directory. Check each LOD against the FBX material names and the GLB transparency settings.

Staging a model recreates its Unity folder and can change asset GUIDs. For a material fix to an existing release, import the published package in an isolated project and keep its metadata. Open the prefab contents, restore the affected renderer's original FBX material slots, then apply `CC0PropVerifier.BindMaterials`. Record the overrides, save and reopen the prefab, check both LODs and export the model folder. Compare the unpacked files with the previous release. Preserve every existing GUID and verify that changes are confined to the intended references and materials.

## Site and downloads

Distribution files are served from Cloudflare R2 at `https://cc0-assets.nayuengin.dev/` under immutable per-model paths (`props/<id>/<hash>/<file>`, `packs/<category>/<hash>/cc0-props-<category>.zip`). Git keeps only scripts, the catalog, and the asset ledger (`pipeline/r2_assets.json`); model binaries are local masters and are gitignored. The GitHub Release `v1.5.0` and its tag are frozen for direct-link compatibility and are not updated.

Publish flow, from the master checkout that holds `assets/`:

```shell
python pipeline/update_ledger_and_catalog.py
python pipeline/r2_publish.py --stage
python pipeline/r2_publish.py --upload
python pipeline/r2_publish.py --apply-catalog
python pipeline/stage_site_assets.py --use-r2-config
python pipeline/generate_seo_and_ogp.py --prebuild
python pipeline/check_leaks.py
pnpm --dir site install --frozen-lockfile --config.strictDepBuilds=false
pnpm --dir site run build
python pipeline/generate_seo_and_ogp.py --postbuild
```

`--stage` builds the individual and category ZIPs, computes SHA-256 hashes, and writes the ledger. `--upload` copies the staging tree to the bucket with rclone (`--ignore-existing`; nothing is deleted). It uses the rclone remote named by `R2_RCLONE_REMOTE` (default `r2-cc0:cc0-props-assets`) and the binary named by `RCLONE_BIN`. Upload credentials must be scoped to the single bucket without delete permission: create a bucket-scoped object read/write R2 API token in the dashboard, mint temporary credentials limited to put/get/head/list actions, configure them as the rclone remote, and delete the parent token after the upload. Never commit credentials.

Verify representative URLs return 200 with `cf-cache-status: HIT`, CORS headers, Range support, and matching SHA-256, and check every catalog URL for reachability before pushing. Pushing `main` deploys GitHub Pages, which serves only HTML, catalog data, OGP cards, and text indexes; downloads and previews come from the CDN. After the deploy, verify the live catalog, filters, category links, individual pages, viewer, and all download links.
