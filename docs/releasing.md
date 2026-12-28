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

Distribution files are served from Cloudflare R2 at `https://cc0-assets.nayuengin.dev/` under immutable paths (`props/<id>/<hash>/<file>`, `packs/<category>/<hash>/cc0-props-<category>.zip`). Git tracks the catalog and the asset ledger (`pipeline/r2_assets.json`). Model binaries stay in the local master checkout. Keep all releases and tags through `v1.5.0` frozen for direct-link compatibility.

Publish flow, from the master checkout that holds `assets/`:

```shell
python pipeline/update_ledger_and_catalog.py
python pipeline/r2_publish.py --stage
python pipeline/r2_publish.py --apply-catalog
python pipeline/release_packs.py --stage .tmp/r2-stage
python pipeline/r2_publish.py --upload
python pipeline/stage_site_assets.py --use-r2-config
python pipeline/generate_seo_and_ogp.py --prebuild
python pipeline/check_leaks.py
pnpm --dir site install --frozen-lockfile --config.strictDepBuilds=false
pnpm --dir site run build
python pipeline/generate_seo_and_ogp.py --postbuild
```

`r2_publish.py --stage` rebuilds the staging tree, computes SHA-256 hashes and writes the ledger. `--apply-catalog` updates the catalog with the new R2 paths and hashes. `--upload` copies the staging tree to the bucket with rclone (`--ignore-existing`). It uses the rclone remote named by `R2_RCLONE_REMOTE` (default `r2-cc0:cc0-props-assets`) and the binary named by `RCLONE_BIN`. Scope upload credentials to the single bucket without delete permission. Create a bucket-scoped object read/write R2 API token in the dashboard, mint temporary credentials limited to put/get/head/list actions, configure them as the rclone remote and delete the parent token after verification. Never commit credentials.

Verify representative URLs return 200 with `cf-cache-status: HIT`, CORS headers, Range support, and matching SHA-256, and check every catalog URL for reachability before pushing.

## GitHub Release

1. Run `python pipeline/test_release_packs.py` for the offline tests. The `release_packs.py --stage .tmp/r2-stage` step above reads the existing staging tree without changing it. It checks the exact model and category lists, category counts, immutable paths, sizes and SHA-256 values against `site/src/data/catalog.json` and `pipeline/r2_assets.json`. It checks each local ZIP header against the central directory, reads every member through its CRC check, compares each packed model with its individual ZIP and verifies `PACK_CONTENTS.txt` against the catalog.
2. Include both JSON files and the workflow in the release commit. After the R2 upload and URL checks, push a new version tag such as `v1.6.5` on that commit. Only canonical `vMAJOR.MINOR.PATCH` versions above `v1.5.0` qualify. For a manual run, select the current `release-packs.yml` on `main` and enter the existing new tag. Both triggers check out that tag. Never move a tag or run an older workflow revision. Downloads are spaced at least one second apart. HTTP 429 before a download allows up to three retries after 65, 130 and 195 seconds, extended for a longer numeric Retry-After up to 300 seconds. A failed verification stops publication.
3. The workflow runs `python pipeline/release_packs.py --output <new-directory>` against public R2 without upload credentials. Redirects, stale output directories and incomplete downloads fail the run. Only a fully verified set produces the upload manifest. The workflow refuses an existing release or draft for the tag, creates one new draft and attaches only the listed ZIPs. It checks all attachment names, counts, upload states, sizes and SHA-256 digests. After confirming the Git tag still points to the original object, it checks every page of attachments again and reloads the release by ID. It publishes only if the same release is still a draft for the requested tag. Leave the draft and tag untouched during the run. The final checks and publication are separate API calls. If an attachment upload reports HTTP 500 with `fetch failed`, the workflow waits 15 seconds, lists the attachments and checks the tag and draft again. It retries once only if the name is absent. An existing attachment must be unique and match the manifest, including the SHA-256 digest. If an upload fails, inspect the unpublished draft. Use a fresh version for a corrected release. A retry with the same tag is possible only while the tag is unchanged and no draft or release exists.
4. Verify the published release has one ZIP per catalog model and one per category. Download every attachment, compare its size and SHA-256 with the ledger and open each archive. Then advance `main` to the same commit to deploy GitHub Pages. Check the live catalog, filters, category links, individual pages, viewer and all download links. The site continues to serve downloads and previews from R2.
