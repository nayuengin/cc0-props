#!/usr/bin/env python3
"""Stage PASS-reviewed prop previews, GLBs, UnityPackages, single-prop ZIPs, and category-pack ZIPs.

Supports two modes:
- Local preview mode (default): stages everything including downloads/*.zip into site/public/
  so local `vite preview` has 100% self-contained downloads.
- Release-backed Pages mode (`--release-tag v1.0.0` or `--use-release-config`):
  stages previews, GLBs and optionally FBXs and UnityPackages into site/public/ (keeping
  GitHub Pages `site/dist/` safely under the 1 GB limit even at 100+ props), while writing
  exact ZIP sizes and GitHub Release download URLs into catalog.json. Optionally emits the
  release ZIPs into `--release-zips-dir` for GitHub Actions Release publishing.
"""
from __future__ import annotations

import argparse
import json
import shutil
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
CATALOG_JSON = REPO_ROOT / "site" / "src" / "data" / "catalog.json"
PUBLIC_DIR = REPO_ROOT / "site" / "public"
RELEASE_CONFIG = REPO_ROOT / "pipeline" / "release_config.json"
DEFAULT_REPO_SLUG = "nayuengin/cc0-props"


def zip_prop(prop: dict, out_zip: Path) -> int:
    pid = prop["id"]
    src_dir = REPO_ROOT / "assets" / "props" / pid
    out_zip.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for fname in (
            f"{pid}.fbx",
            f"{pid}_lod1.fbx",
            f"{pid}_collider.fbx",
            f"{pid}.glb",
            f"{pid}.unitypackage",
            "README_Unity.txt",
            "LICENSE_CC0.txt",
        ):
            fp = src_dir / fname
            if fp.is_file():
                zf.write(fp, arcname=f"{pid}/{fname}")
        tex_dir = src_dir / "textures"
        if tex_dir.is_dir():
            for tp in sorted(tex_dir.glob("*.png")):
                zf.write(tp, arcname=f"{pid}/textures/{tp.name}")
    return out_zip.stat().st_size


def zip_category_pack(cat_id: str, props: list[dict], out_zip: Path) -> int:
    out_zip.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        lic = REPO_ROOT / "LICENSE"
        if lic.is_file():
            zf.write(lic, arcname="LICENSE_CC0.txt")
        manifest_lines = [
            f"CC0 Props Library - Category Pack: {cat_id}",
            "License: CC0 1.0 Public Domain (commercial use OK, no attribution required)",
            f"Included Props ({len(props)}):",
            "",
        ]
        for prop in props:
            pid = prop["id"]
            src_dir = REPO_ROOT / "assets" / "props" / pid
            manifest_lines.append(f"- {pid}: {prop['name_en']} ({prop['name_ja']}) | {prop['triangles']} tris")
            for fname in (
                f"{pid}.fbx",
                f"{pid}_lod1.fbx",
                f"{pid}_collider.fbx",
                f"{pid}.glb",
                f"{pid}.unitypackage",
                "README_Unity.txt",
            ):
                fp = src_dir / fname
                if fp.is_file():
                    zf.write(fp, arcname=f"{cat_id}/{pid}/{fname}")
            tex_dir = src_dir / "textures"
            if tex_dir.is_dir():
                for tp in sorted(tex_dir.glob("*.png")):
                    zf.write(tp, arcname=f"{cat_id}/{pid}/textures/{tp.name}")
        zf.writestr("PACK_CONTENTS.txt", "\n".join(manifest_lines) + "\n")
    return out_zip.stat().st_size


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--release-tag", default="", help="GitHub Release tag hosting ZIP packs (e.g. v1.0.0)")
    ap.add_argument("--use-release-config", action="store_true", help="Read release_tag from pipeline/release_config.json if present")
    ap.add_argument("--release-zips-dir", default="", help="Directory to write release ZIP assets (e.g. dist-zips)")
    ap.add_argument("--zips-only", action="store_true", help="Only build release ZIP assets into --release-zips-dir (skip site/public staging)")
    ap.add_argument("--offload-direct-binaries", action="store_true", help="Point direct .fbx/.unitypackage links to raw GitHub when Pages approaches 1 GB")
    ap.add_argument("--offload-glb", action="store_true", help="Point .glb viewer/download links to CORS-enabled raw.githubusercontent.com for 100+ prop libraries")
    ap.add_argument("--use-r2-config", action="store_true", help="R2 distribution mode: stage only data/ and point every download/preview URL at the R2 ledger (pipeline/r2_assets.json). No binaries are staged into site/public.")
    args = ap.parse_args()

    if not CATALOG_JSON.is_file():
        print("catalog.json not found; run update_ledger_and_catalog.py first.")
        return 1

    if args.use_r2_config:
        import r2_publish
        rc = r2_publish.apply_catalog()
        if rc != 0:
            return rc
        for sub in ("assets", "downloads", "reviews"):
            d = PUBLIC_DIR / sub
            if d.exists():
                shutil.rmtree(d)
        data_pub = PUBLIC_DIR / "data"
        data_pub.mkdir(parents=True, exist_ok=True)
        ledger = json.loads((REPO_ROOT / "ledger" / "cc0-provenance.json").read_text(encoding="utf-8"))
        for entry in ledger["entries"]:
            for field in ("trademark_ip_check", "adversarial_review_verdict", "adversarial_review_rounds"):
                entry.pop(field, None)
        (data_pub / "cc0-provenance.json").write_text(json.dumps(ledger, indent=2, ensure_ascii=False), encoding="utf-8")
        shutil.copy2(REPO_ROOT / "docs" / "unity-verification.json", data_pub / "unity-verification.json")
        shutil.copy2(CATALOG_JSON, data_pub / "catalog.json")
        staged_bytes = sum(f.stat().st_size for f in PUBLIC_DIR.rglob("*") if f.is_file())
        print(f"Staged R2 mode | site/public={staged_bytes / 1e6:.1f} MB | downloads served from R2 ledger")
        return 0

    release_tag = args.release_tag.strip()
    offload_direct = args.offload_direct_binaries
    offload_glb = args.offload_glb
    pages_local_ids = set()
    repo_slug = DEFAULT_REPO_SLUG
    if args.use_release_config and RELEASE_CONFIG.is_file():
        cfg = json.loads(RELEASE_CONFIG.read_text(encoding="utf-8"))
        # Keep direct Pages URLs that were already distributed in earlier releases.
        pages_local_ids.update(cfg.get("pages_local_ids", []))
        if not release_tag:
            release_tag = str(cfg.get("release_tag", "")).strip()
        if not offload_direct:
            offload_direct = bool(cfg.get("offload_direct_binaries", False))
        if not offload_glb:
            offload_glb = bool(cfg.get("offload_glb", False))
        repo_slug = str(cfg.get("repo_slug", DEFAULT_REPO_SLUG)).strip() or DEFAULT_REPO_SLUG

    release_base = f"https://github.com/{repo_slug}/releases/download/{release_tag}" if release_tag else ""
    ref = f"refs/tags/{release_tag}" if release_tag else "main"
    raw_base = f"https://raw.githubusercontent.com/{repo_slug}/{ref}"

    catalog = json.loads(CATALOG_JSON.read_text(encoding="utf-8"))
    props = catalog.get("props", [])
    missing = pages_local_ids - {p["id"] for p in props}
    if missing:
        raise ValueError(f"Previously published downloads missing from catalog: {sorted(missing)}")

    if not args.zips_only:
        for sub in ("assets", "downloads", "reviews"):
            d = PUBLIC_DIR / sub
            if d.exists():
                shutil.rmtree(d)
            if sub != "reviews":
                d.mkdir(parents=True, exist_ok=True)

    release_zips_dir = Path(args.release_zips_dir) if args.release_zips_dir else None
    if release_zips_dir:
        release_zips_dir.mkdir(parents=True, exist_ok=True)

    by_cat: dict[str, list[dict]] = {}
    total_zip_bytes = 0
    temp_zip_root = REPO_ROOT / ".tmp" / "stage_zip_calc"
    if release_tag and not release_zips_dir:
        if temp_zip_root.exists():
            shutil.rmtree(temp_zip_root)
        temp_zip_root.mkdir(parents=True, exist_ok=True)

    for prop in props:
        pid = prop["id"]
        src_dir = REPO_ROOT / "assets" / "props" / pid

        if not args.zips_only:
            dst_prop = PUBLIC_DIR / "assets" / "props" / pid
            (dst_prop / "previews").mkdir(parents=True, exist_ok=True)

            # Stage WebP previews
            for wp in (src_dir / "previews").glob("*.webp"):
                shutil.copy2(wp, dst_prop / "previews" / wp.name)

            # Stage GLB locally or point to CORS-enabled raw.githubusercontent.com for 100+ prop scale
            glb_src = src_dir / f"{pid}.glb"
            if glb_src.is_file():
                if offload_glb and pid not in pages_local_ids and "glb" in prop.get("files", {}):
                    prop["files"]["glb"]["url"] = f"{raw_base}/assets/props/{pid}/{glb_src.name}"
                else:
                    shutil.copy2(glb_src, dst_prop / glb_src.name)
                    if "glb" in prop.get("files", {}):
                        prop["files"]["glb"].pop("url", None)

            # Stage FBX & unitypackage unless offloaded to raw GitHub
            for key, direct_name in (("fbx", f"{pid}.fbx"), ("unitypackage", f"{pid}.unitypackage")):
                fp = src_dir / direct_name
                if fp.is_file():
                    if offload_direct and pid not in pages_local_ids and key in prop.get("files", {}):
                        prop["files"][key]["url"] = f"{raw_base}/assets/props/{pid}/{direct_name}"
                    else:
                        shutil.copy2(fp, dst_prop / direct_name)
                        if key in prop.get("files", {}):
                            prop["files"][key].pop("url", None)

        # Build individual prop all-in-one ZIP
        if release_zips_dir:
            zip_path = release_zips_dir / f"{pid}.zip"
            zbytes = zip_prop(prop, zip_path)
        elif release_tag:
            zip_path = temp_zip_root / f"{pid}.zip"
            zbytes = zip_prop(prop, zip_path)
            zip_path.unlink(missing_ok=True)
        else:
            zip_path = PUBLIC_DIR / "downloads" / "props" / f"{pid}.zip"
            zbytes = zip_prop(prop, zip_path)

        prop["bundle_zip_bytes"] = zbytes
        prop["bundle_zip_url"] = f"{release_base}/{pid}.zip" if release_tag else f"downloads/props/{pid}.zip"
        total_zip_bytes += zbytes
        by_cat.setdefault(prop["category"], []).append(prop)

    # Build category pack ZIPs
    pack_meta = {}
    for cat in catalog.get("categories", []):
        cid = cat["id"]
        cprops = by_cat.get(cid, [])
        if cprops:
            fname = f"cc0-props-{cid}.zip"
            if release_zips_dir:
                pzip = release_zips_dir / fname
                pbytes = zip_category_pack(cid, cprops, pzip)
            elif release_tag:
                pzip = temp_zip_root / fname
                pbytes = zip_category_pack(cid, cprops, pzip)
                pzip.unlink(missing_ok=True)
            else:
                pzip = PUBLIC_DIR / "downloads" / "packs" / fname
                pbytes = zip_category_pack(cid, cprops, pzip)

            cat["pack_zip_file"] = f"{release_base}/{fname}" if release_tag else f"downloads/packs/{fname}"
            cat["pack_zip_bytes"] = pbytes
            pack_meta[cid] = pbytes
        else:
            cat["pack_zip_file"] = None
            cat["pack_zip_bytes"] = 0

    if temp_zip_root.exists():
        shutil.rmtree(temp_zip_root, ignore_errors=True)

    if not args.zips_only:
        data_pub = PUBLIC_DIR / "data"
        data_pub.mkdir(parents=True, exist_ok=True)
        ledger = json.loads((REPO_ROOT / "ledger" / "cc0-provenance.json").read_text(encoding="utf-8"))
        for entry in ledger["entries"]:
            for field in ("trademark_ip_check", "adversarial_review_verdict", "adversarial_review_rounds"):
                entry.pop(field, None)
        (data_pub / "cc0-provenance.json").write_text(json.dumps(ledger, indent=2, ensure_ascii=False), encoding="utf-8")
        shutil.copy2(REPO_ROOT / "docs" / "unity-verification.json", data_pub / "unity-verification.json")

        CATALOG_JSON.write_text(json.dumps(catalog, indent=2, ensure_ascii=False), encoding="utf-8")
        shutil.copy2(CATALOG_JSON, data_pub / "catalog.json")

        staged_bytes = sum(f.stat().st_size for f in PUBLIC_DIR.rglob("*") if f.is_file())
        print(
            f"Staged {len(props)} props | site/public={staged_bytes / 1e6:.1f} MB | "
            f"individual zips={total_zip_bytes / 1e6:.1f} MB | category packs={sum(pack_meta.values()) / 1e6:.1f} MB | "
            f"release_tag={release_tag or 'local'}"
        )
    else:
        print(
            f"Built release ZIPs for {len(props)} props into {release_zips_dir} "
            f"({(total_zip_bytes + sum(pack_meta.values())) / 1e6:.1f} MB total)."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
