#!/usr/bin/env python3
"""Verify a tagged R2 catalog and its release ZIPs without rebuilding any assets."""
from __future__ import annotations

import argparse
import hashlib
import http.client
import json
import re
import stat
import time
import zipfile
from pathlib import Path
from urllib.parse import urlsplit

from r2_publish import (
    BASE_URL,
    BUCKET,
    CATALOG_JSON,
    FILE_KEYS,
    LEDGER_JSON,
    composite_hash8,
    sha256_file,
)


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate key or catalog ID")
    return result


def check_object(info, filename, prefix):
    if (info["file"] != filename or info["url"] != f"{BASE_URL}/{prefix}/{filename}"
            or type(info["bytes"]) is not int or info["bytes"] <= 0
            or not re.fullmatch("[0-9a-f]{64}", info["sha256"])):
        raise ValueError(f"Invalid R2 object for {filename}")


def release_plan(catalog, ledger):
    if ledger["base_url"] != BASE_URL or ledger["bucket"] != BUCKET:
        raise ValueError("Unexpected R2 origin")
    props = unique([(p["id"], p) for p in catalog["props"]])
    cats = unique([(c["id"], c) for c in catalog["categories"]])
    if (not props or not cats or props.keys() != ledger["props"].keys()
            or cats.keys() != ledger["packs"].keys() or catalog["total_props"] != len(props)):
        raise ValueError("Empty or mismatched catalog and R2 ledger")
    if any(not re.fullmatch("[a-z0-9]+(?:-[a-z0-9]+)*", key) for key in (*props, *cats)):
        raise ValueError("Invalid catalog ID")

    groups = {cid: [] for cid in cats}
    archives = {}
    for pid, prop in props.items():
        groups[prop["category"]].append(prop)
        entry = ledger["props"][pid]
        prefix = f"props/{pid}/{entry['hash']}"
        files = entry["files"]
        names = {key: fmt.format(pid=pid) for key, fmt in FILE_KEYS
                 if key != "lod1" or prop["has_lod1"]}
        if names.keys() != files.keys() or files != prop["files"]:
            raise ValueError(f"Missing or inconsistent files for {pid}")
        hashes = []
        for key, name in names.items():
            check_object(files[key], name, prefix)
            hashes.append((name, files[key]["sha256"]))
        previews = entry["previews"]
        if (previews.keys() != {"hero", "front", "back", "side", "top", "closeup"}
                or previews.keys() != set(prop["previews"])
                or prop["preview_urls"] != {k: v["url"] for k, v in previews.items()}):
            raise ValueError(f"Inconsistent previews for {pid}")
        for key, image in previews.items():
            check_object(image, f"{key}.webp", f"{prefix}/previews")
            hashes.append((f"previews/{key}.webp", image["sha256"]))
        bundle = entry["bundle_zip"]
        name = f"{pid}.zip"
        check_object(bundle, name, prefix)
        hashes.append((name, bundle["sha256"]))
        if (entry["hash"] != composite_hash8(hashes)
                or any(prop[f"bundle_zip_{k}"] != bundle[k] for k in ("bytes", "sha256", "url"))):
            raise ValueError(f"Inconsistent bundle for {pid}")
        archives[name] = bundle

    for cid, cat in cats.items():
        pack = ledger["packs"][cid]
        name = f"cc0-props-{cid}.zip"
        check_object(pack, name, f"packs/{cid}/{pack['hash']}")
        if (name in archives or not groups[cid] or len(groups[cid]) != cat["count"]
                or pack["hash"] != composite_hash8([(name, pack["sha256"])])
                or cat["pack_zip_file"] != pack["url"] or cat["pack_zip_bytes"] != pack["bytes"]
                or cat["pack_zip_sha256"] != pack["sha256"]):
            raise ValueError(f"Inconsistent pack for {cid}")
        archives[name] = pack
    return archives, groups


def download(info, path):
    for attempt in range(4):
        delay = fetch(info, path, attempt)
        if delay is None:
            return
        print(f"{path.name}: HTTP 429, waiting {delay} seconds", flush=True)
        time.sleep(delay)


def fetch(info, path, attempt):
    # HTTPSConnection never follows redirects. The origin is fixed even for a bad ledger.
    conn = http.client.HTTPSConnection(urlsplit(BASE_URL).hostname, timeout=120)
    try:
        conn.request("GET", urlsplit(info["url"]).path)
        with conn.getresponse() as response:
            if response.status == 429 and attempt < 3:
                retry = (response.getheader("Retry-After") or "").strip()
                if not retry or (retry.isdecimal() and int(retry) <= 300):
                    return max(65 * (attempt + 1), int(retry or 0))
            if response.status != 200:
                raise ValueError(f"{path.name}: HTTP {response.status}")
            with path.open("xb") as out:
                while chunk := response.read(1024 * 1024):
                    if out.tell() + len(chunk) > info["bytes"]:
                        raise ValueError(f"{path.name}: oversized download")
                    out.write(chunk)
    finally:
        conn.close()


def check_zip(path, info, expected):
    if path.stat().st_size != info["bytes"] or sha256_file(path) != info["sha256"]:
        raise ValueError(f"{path.name}: size or SHA-256 mismatch")
    actual = {}
    with path.open("rb") as raw, zipfile.ZipFile(raw) as zf:
        if len(zf.infolist()) != len(expected) or set(zf.namelist()) != expected.keys():
            raise ValueError(f"{path.name}: missing, extra or duplicate ZIP members")
        for member in zf.infolist():
            name = member.filename
            if (not member.file_size or member.orig_filename != name
                    or stat.S_ISLNK(member.external_attr >> 16)):
                raise ValueError(f"{path.name}: invalid member {name}")
            # R2 writes matching headers. zipfile reads the method and sizes from the central directory.
            header = member.FileHeader()
            raw.seek(member.header_offset)
            if raw.read(len(header)) != header:
                raise ValueError(f"{path.name}: local header mismatch for {name}")
            # Reading to EOF also checks the ZIP CRC. Keep only signatures for pack comparison.
            actual[name] = (member.file_size, sha256_file(zipfile.Path(zf, name)))
            if expected[name] is not None and expected[name] != actual[name]:
                raise ValueError(f"{path.name}: content mismatch for {name}")
    return actual


def verify(catalog, ledger, *, stage=None, output=None):
    archives, groups = release_plan(catalog, ledger)
    if output is not None:
        output.mkdir()

    def inspect(name, expected):
        info = archives[name]
        if stage is not None:
            path = stage / info["url"].removeprefix(BASE_URL + "/")
        else:
            path = output / name
            time.sleep(1)  # Pace consecutive requests to the public CDN.
            download(info, path)
        return check_zip(path, info, expected)

    for cid, props in groups.items():
        # A catalog rename can leave the binaries unchanged but invalidate the pack listing.
        listing = (
            f"CC0 Props Library - Category Pack: {cid}\n"
            "License: CC0 1.0 Public Domain (commercial use OK, no attribution required)\n"
            f"Included Props ({len(props)}):\n\n"
            + "".join("- {id}: {name_en} ({name_ja}) | {triangles} tris\n".format(**p) for p in props)
        ).encode("utf-8")
        pack = {"LICENSE_CC0.txt": None,
                "PACK_CONTENTS.txt": (len(listing), hashlib.sha256(listing).hexdigest())}
        for prop in props:
            pid = prop["id"]
            expected = {f"{pid}/{v['file']}": (v["bytes"], v["sha256"])
                        for v in prop["files"].values()}
            expected[f"{pid}/README_Unity.txt"] = expected[f"{pid}/LICENSE_CC0.txt"] = None
            for texture in prop["pbr_maps"]:
                if not re.fullmatch("[a-z0-9_]+", texture):
                    raise ValueError(f"Invalid texture name for {pid}")
                expected[f"{pid}/textures/{texture}.png"] = None
            members = inspect(f"{pid}.zip", expected)
            pack.update({f"{cid}/{name}": signature for name, signature in members.items()})
        inspect(f"cc0-props-{cid}.zip", pack)
    if output is not None:
        (output / "manifest.json").write_text(json.dumps(archives), encoding="utf-8")
    print(f"Verified {len(catalog['props'])} props + {len(groups)} packs = {len(archives)} ZIPs, "
          f"{sum(x['bytes'] for x in archives.values())} bytes")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--stage", type=Path, help="Check an existing R2 staging tree offline, read-only")
    source.add_argument("--output", type=Path, help="Download to a new directory for release")
    args = parser.parse_args()
    catalog = json.loads(CATALOG_JSON.read_text(encoding="utf-8"), object_pairs_hook=unique)
    ledger = json.loads(LEDGER_JSON.read_text(encoding="utf-8"), object_pairs_hook=unique)
    verify(catalog, ledger, stage=args.stage, output=args.output)


if __name__ == "__main__":
    main()
