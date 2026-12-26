#!/usr/bin/env python3
"""Publish CC0 prop distribution files to Cloudflare R2 and record the asset ledger.

Distribution files live on R2 behind a custom domain; Git keeps only scripts,
the catalog, and this ledger (pipeline/r2_assets.json). Object keys are
immutable per model revision:

    props/<id>/<hash8>/<filename>
    props/<id>/<hash8>/previews/<name>.webp
    packs/<category>/<hash8>/cc0-props-<category>.zip

<hash8> is the first 8 hex chars of the SHA-256 over the sorted
"<filename>:<sha256>" lines of every distributed file of that model, so any
content change produces a new path and old paths keep working.

Usage (local master checkout with assets/ present):
    py pipeline/r2_publish.py --stage            # build zips + staging tree + ledger
    py pipeline/r2_publish.py --upload           # rclone copy staging tree to R2
    py pipeline/r2_publish.py --apply-catalog    # rewrite catalog URLs from ledger

Upload uses an existing rclone remote (default "r2-cc0:cc0-props-assets",
override with R2_RCLONE_REMOTE / RCLONE_BIN). Objects are copied with
--ignore-existing; nothing is ever deleted from the bucket.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
CATALOG_JSON = REPO_ROOT / "site" / "src" / "data" / "catalog.json"
LEDGER_JSON = REPO_ROOT / "pipeline" / "r2_assets.json"
STAGE_DIR = REPO_ROOT / ".tmp" / "r2-stage"
BASE_URL = "https://cc0-assets.nayuengin.dev"
BUCKET = "cc0-props-assets"
CACHE_CONTROL = "public, max-age=31536000, immutable"
ZIP_DATE = (1980, 1, 1, 0, 0, 0)

CONTENT_TYPES = {
    ".glb": "model/gltf-binary",
    ".fbx": "application/octet-stream",
    ".unitypackage": "application/octet-stream",
    ".zip": "application/zip",
    ".webp": "image/webp",
}

FILE_KEYS = (
    ("fbx", "{pid}.fbx"),
    ("lod1", "{pid}_lod1.fbx"),
    ("collider", "{pid}_collider.fbx"),
    ("glb", "{pid}.glb"),
    ("unitypackage", "{pid}.unitypackage"),
)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def composite_hash8(entries: list[tuple[str, str]]) -> str:
    lines = "\n".join(f"{name}:{digest}" for name, digest in sorted(entries))
    return hashlib.sha256(lines.encode("utf-8")).hexdigest()[:8]


def write_zip(out_zip: Path, members: list[tuple[Path, str]]) -> None:
    out_zip.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for src, arcname in members:
            info = zipfile.ZipInfo(arcname, date_time=ZIP_DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, src.read_bytes())


def prop_zip_members(pid: str, prefix: str) -> list[tuple[Path, str]]:
    src_dir = REPO_ROOT / "assets" / "props" / pid
    members: list[tuple[Path, str]] = []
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
            members.append((fp, f"{prefix}/{fname}"))
    tex_dir = src_dir / "textures"
    if tex_dir.is_dir():
        for tp in sorted(tex_dir.glob("*.png")):
            members.append((tp, f"{prefix}/textures/{tp.name}"))
    return members


def stage() -> dict:
    catalog = json.loads(CATALOG_JSON.read_text(encoding="utf-8"))
    props = catalog["props"]
    if STAGE_DIR.exists():
        shutil.rmtree(STAGE_DIR)
    zip_tmp = REPO_ROOT / ".tmp" / "r2-zips"
    if zip_tmp.exists():
        shutil.rmtree(zip_tmp)
    zip_tmp.mkdir(parents=True)

    ledger: dict = {"base_url": BASE_URL, "bucket": BUCKET, "props": {}, "packs": {}}
    by_cat: dict[str, list[dict]] = {}

    for prop in props:
        pid = prop["id"]
        src_dir = REPO_ROOT / "assets" / "props" / pid
        by_cat.setdefault(prop["category"], []).append(prop)

        # Build the individual all-in-one ZIP first; it is part of the hash.
        bundle_zip = zip_tmp / f"{pid}.zip"
        write_zip(bundle_zip, prop_zip_members(pid, pid))

        files: dict[str, dict] = {}
        hash_entries: list[tuple[str, str]] = []
        staged: list[tuple[Path, str]] = []  # (source, key-relative filename)
        for key, pattern in FILE_KEYS:
            fname = pattern.format(pid=pid)
            fp = src_dir / fname
            if not fp.is_file():
                continue
            digest = sha256_file(fp)
            files[key] = {"file": fname, "bytes": fp.stat().st_size, "sha256": digest}
            hash_entries.append((fname, digest))
            staged.append((fp, fname))

        previews: dict[str, dict] = {}
        for wp in sorted((src_dir / "previews").glob("*.webp")):
            digest = sha256_file(wp)
            previews[wp.stem] = {"file": wp.name, "bytes": wp.stat().st_size, "sha256": digest}
            hash_entries.append((f"previews/{wp.name}", digest))
            staged.append((wp, f"previews/{wp.name}"))

        bundle_digest = sha256_file(bundle_zip)
        hash_entries.append((f"{pid}.zip", bundle_digest))
        staged.append((bundle_zip, f"{pid}.zip"))

        hash8 = composite_hash8(hash_entries)
        prefix = f"props/{pid}/{hash8}"
        for src, rel in staged:
            dst = STAGE_DIR / prefix / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
        for info in files.values():
            info["url"] = f"{BASE_URL}/{prefix}/{info['file']}"
        for info in previews.values():
            info["url"] = f"{BASE_URL}/{prefix}/previews/{info['file']}"
        ledger["props"][pid] = {
            "hash": hash8,
            "files": files,
            "previews": previews,
            "bundle_zip": {
                "file": f"{pid}.zip",
                "bytes": bundle_zip.stat().st_size,
                "sha256": bundle_digest,
                "url": f"{BASE_URL}/{prefix}/{pid}.zip",
            },
        }
        print(f"staged {pid} {hash8}", flush=True)

    for cat in catalog["categories"]:
        cid = cat["id"]
        cprops = by_cat.get(cid, [])
        if not cprops:
            continue
        members: list[tuple[Path, str]] = []
        lic = REPO_ROOT / "LICENSE"
        manifest_lines = [
            f"CC0 Props Library - Category Pack: {cid}",
            "License: CC0 1.0 Public Domain (commercial use OK, no attribution required)",
            f"Included Props ({len(cprops)}):",
            "",
        ]
        for prop in cprops:
            manifest_lines.append(
                f"- {prop['id']}: {prop['name_en']} ({prop['name_ja']}) | {prop['triangles']} tris"
            )
            members.extend(prop_zip_members(prop["id"], f"{cid}/{prop['id']}"))
        pack_zip = zip_tmp / f"cc0-props-{cid}.zip"
        pack_zip.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(pack_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
            if lic.is_file():
                info = zipfile.ZipInfo("LICENSE_CC0.txt", date_time=ZIP_DATE)
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                zf.writestr(info, lic.read_bytes())
            for src, arcname in members:
                info = zipfile.ZipInfo(arcname, date_time=ZIP_DATE)
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                zf.writestr(info, src.read_bytes())
            info = zipfile.ZipInfo("PACK_CONTENTS.txt", date_time=ZIP_DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, "\n".join(manifest_lines) + "\n")
        digest = sha256_file(pack_zip)
        hash8 = composite_hash8([(pack_zip.name, digest)])
        prefix = f"packs/{cid}/{hash8}"
        dst = STAGE_DIR / prefix / pack_zip.name
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(pack_zip, dst)
        ledger["packs"][cid] = {
            "hash": hash8,
            "file": pack_zip.name,
            "bytes": pack_zip.stat().st_size,
            "sha256": digest,
            "url": f"{BASE_URL}/{prefix}/{pack_zip.name}",
        }
        print(f"staged pack {cid} {hash8}", flush=True)

    LEDGER_JSON.write_text(json.dumps(ledger, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    total = sum(f.stat().st_size for f in STAGE_DIR.rglob("*") if f.is_file())
    count = sum(1 for f in STAGE_DIR.rglob("*") if f.is_file())
    print(f"ledger written: {len(ledger['props'])} props, {len(ledger['packs'])} packs, "
          f"{count} objects, {total / 1e9:.3f} GB staged")
    return ledger


def upload() -> int:
    rclone = os.environ.get("RCLONE_BIN", "rclone")
    remote = os.environ.get("R2_RCLONE_REMOTE", f"r2-cc0:{BUCKET}")
    if not STAGE_DIR.is_dir():
        print("staging tree missing; run --stage first", file=sys.stderr)
        return 1
    for ext, ctype in CONTENT_TYPES.items():
        cmd = [
            rclone, "copy", str(STAGE_DIR), remote,
            "--ignore-existing",
            "--transfers", "16",
            "--checkers", "32",
            "--s3-no-check-bucket",
            "--include", f"*{ext}",
            "--header-upload", f"Cache-Control: {CACHE_CONTROL}",
            "--header-upload", f"Content-Type: {ctype}",
            "--stats", "30s",
            "--stats-one-line",
        ]
        print(f"upload {ext} -> {remote}", flush=True)
        result = subprocess.run(cmd)
        if result.returncode != 0:
            print(f"rclone failed for {ext}: exit {result.returncode}", file=sys.stderr)
            return result.returncode
    print("upload complete")
    return 0


def apply_catalog() -> int:
    ledger = json.loads(LEDGER_JSON.read_text(encoding="utf-8"))
    catalog = json.loads(CATALOG_JSON.read_text(encoding="utf-8"))
    for prop in catalog["props"]:
        entry = ledger["props"].get(prop["id"])
        if entry is None:
            print(f"ledger missing prop {prop['id']}", file=sys.stderr)
            return 1
        for key, info in entry["files"].items():
            if key in prop.get("files", {}):
                prop["files"][key]["bytes"] = info["bytes"]
                prop["files"][key]["sha256"] = info["sha256"]
                prop["files"][key]["url"] = info["url"]
        prop["preview_urls"] = {name: info["url"] for name, info in entry["previews"].items()}
        prop["bundle_zip_bytes"] = entry["bundle_zip"]["bytes"]
        prop["bundle_zip_sha256"] = entry["bundle_zip"]["sha256"]
        prop["bundle_zip_url"] = entry["bundle_zip"]["url"]
    for cat in catalog["categories"]:
        pack = ledger["packs"].get(cat["id"])
        if pack is None:
            cat["pack_zip_file"] = None
            cat["pack_zip_bytes"] = 0
        else:
            cat["pack_zip_file"] = pack["url"]
            cat["pack_zip_bytes"] = pack["bytes"]
            cat["pack_zip_sha256"] = pack["sha256"]
    CATALOG_JSON.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"catalog URLs rewritten to {ledger['base_url']} for {len(catalog['props'])} props")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", action="store_true", help="build ZIPs, staging tree, and ledger")
    ap.add_argument("--upload", action="store_true", help="rclone copy staging tree to R2")
    ap.add_argument("--apply-catalog", action="store_true", help="rewrite catalog URLs from ledger")
    args = ap.parse_args()
    if not (args.stage or args.upload or args.apply_catalog):
        ap.print_help()
        return 2
    if args.stage:
        stage()
    if args.upload:
        rc = upload()
        if rc != 0:
            return rc
    if args.apply_catalog:
        return apply_catalog()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
