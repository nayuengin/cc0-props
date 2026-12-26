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
4. Check available memory and close any duplicate instance of the verification project before running `python pipeline/unity_verify.py --all-passed --incremental`. Use a non-elevated shell. Omit the final option for a full import. Confirm the measured dimensions, material bindings, UV channels, colliders, prefab and package files against the records in this directory.

## Site and downloads

Set the next unused version in `pipeline/release_config.json`. Keep the existing `pages_local_ids` to preserve earlier direct links. New direct downloads and the viewer use the same version tag as the ZIP files. Use a fresh local release directory for every version.

```shell
python pipeline/update_ledger_and_catalog.py
python pipeline/stage_site_assets.py --use-release-config --release-zips-dir .tmp/release-zips
python pipeline/generate_seo_and_ogp.py --prebuild
python pipeline/check_leaks.py
pnpm --dir site install --frozen-lockfile --config.strictDepBuilds=false
pnpm --dir site run build
python pipeline/generate_seo_and_ogp.py --postbuild
```

Check every file under `site/dist`, including metadata, page counts, preview images, embedded textures and download destinations. Open every model and category ZIP, compare each entry with the source and inspect the nested Unity archives. Scan filenames, file contents, image text and binary metadata for private information, internal labels and unrelated branding. Review each match. Reconcile the totals with the catalog, license ledger and Unity records.

Push an annotated version tag first. The release workflow packages the committed models. Download and inspect all individual and category ZIPs from that release before updating `main` to the same commit. Once Pages serves that version, verify the live catalog, filters, category links, individual pages, viewer and all download links.
