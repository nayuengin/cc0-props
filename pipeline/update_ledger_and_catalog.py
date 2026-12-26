#!/usr/bin/env python3
"""Compile CC0 provenance ledger and site catalog strictly from Independent-Review-PASSED props."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

CATEGORY_META = {
    "furniture": {"ja": "家具", "en": "Furniture", "order": 1},
    "lighting": {"ja": "照明", "en": "Lighting", "order": 2},
    "kitchen": {"ja": "キッチン・食器", "en": "Kitchen & Tableware", "order": 3},
    "food": {"ja": "食品", "en": "Food & Drink", "order": 4},
    "books-stationery": {"ja": "本・文具", "en": "Books & Stationery", "order": 5},
    "plants": {"ja": "植物", "en": "Plants & Greenery", "order": 6},
    "tools": {"ja": "工具", "en": "Tools & Workshop", "order": 7},
    "electronics": {"ja": "家電", "en": "Electronics & Appliances", "order": 8},
    "vehicle-props": {"ja": "乗り物小物", "en": "Vehicle & Street Props", "order": 9},
    "fantasy": {"ja": "ファンタジー", "en": "Fantasy & RPG", "order": 10},
    "japanese": {"ja": "和風", "en": "Japanese & Traditional", "order": 11},
    "seasonal": {"ja": "季節物", "en": "Seasonal & Holiday", "order": 12},
    "office": {"ja": "オフィス", "en": "Office", "order": 13},
    "new-year": {"ja": "正月", "en": "Japanese New Year", "order": 14},
    "setsubun": {"ja": "節分", "en": "Setsubun", "order": 15},
    "hinamatsuri": {"ja": "ひな祭り", "en": "Hinamatsuri", "order": 16},
    "wellness": {"ja": "浴室・洗面", "en": "Bath & Vanity", "order": 17},
    "outdoors": {"ja": "アウトドア", "en": "Outdoors", "order": 18},
    "leisure": {"ja": "スポーツ・楽器", "en": "Sports & Music", "order": 19},
    "laboratory": {"ja": "実験器具", "en": "Laboratory", "order": 20},
    "unko": {"ja": "うんこ", "en": "Poop", "order": 21},
}


def main() -> int:
    props_dir = REPO_ROOT / "assets" / "props"
    reviews_dir = REPO_ROOT / "reviews"

    catalog_props = []
    ledger_entries = []
    cat_counts: dict[str, int] = {k: 0 for k in CATEGORY_META}
    skipped = []

    if props_dir.is_dir():
        for pdir in sorted(props_dir.iterdir()):
            if not pdir.is_dir():
                continue
            pid = pdir.name
            meta_p = pdir / "meta.json"
            metrics_p = pdir / "metrics.json"
            review_p = reviews_dir / pid / "review.json"
            if not (meta_p.is_file() and metrics_p.is_file() and review_p.is_file()):
                skipped.append((pid, "missing meta/metrics/review"))
                continue

            meta = json.loads(meta_p.read_text(encoding="utf-8"))
            metrics = json.loads(metrics_p.read_text(encoding="utf-8"))
            review = json.loads(review_p.read_text(encoding="utf-8"))

            counts = review.get("severity_counts", {})
            s0 = int(counts.get("S0", 99))
            s1 = int(counts.get("S1", 99))
            s2 = int(counts.get("S2", 99))
            if review.get("verdict") != "PASS" or (s0 + s1 + s2) != 0 or not metrics.get("hard_gate_pass"):
                skipped.append((pid, f"verdict={review.get('verdict')} S0={s0} S1={s1} S2={s2}"))
                continue

            # Check actual files present
            files = {}
            for key, fname in (
                ("fbx", f"{pid}.fbx"),
                ("lod1", f"{pid}_lod1.fbx"),
                ("collider", f"{pid}_collider.fbx"),
                ("glb", f"{pid}.glb"),
                ("unitypackage", f"{pid}.unitypackage"),
            ):
                fp = pdir / fname
                if fp.is_file():
                    files[key] = {"file": fname, "bytes": fp.stat().st_size}

            previews = []
            for pkey in ("hero", "front", "back", "side", "top", "closeup"):
                if (pdir / "previews" / f"{pkey}.webp").is_file():
                    previews.append(pkey)

            cat = meta["category"]
            required = {"fbx", "glb", "collider", "unitypackage"}
            if metrics["has_lod1"]:
                required.add("lod1")
            if (not required.issubset(files) or len(previews) != 6 or cat not in CATEGORY_META
                    or meta["license"] != "CC0-1.0" or not meta.get("unity_verified")
                    or not (REPO_ROOT / meta["script_path"]).is_file()):
                raise ValueError(f"{pid}: incomplete release files, license, source, category or Unity verification")
            cat_counts[cat] = cat_counts.get(cat, 0) + 1

            catalog_props.append({
                "id": pid,
                "name_ja": meta["name_ja"],
                "name_en": meta["name_en"],
                "category": cat,
                "budget_tier": meta["budget_tier"],
                "tags": meta.get("tags", []),
                "description_ja": meta.get("description_ja", ""),
                "description_en": meta.get("description_en", ""),
                "license": "CC0-1.0",
                "triangles": metrics["triangles"],
                "lod1_triangles": metrics.get("lod1_triangles", 0),
                "collider_triangles": metrics.get("collider_triangles", 0),
                "dimensions_m": metrics["dimensions_m"],
                "texture_resolution": metrics.get("texture_resolution", 1024),
                "pbr_maps": sorted((metrics.get("textures") or {}).keys()),
                "has_lod1": "lod1" in files,
                "has_glass": bool(metrics.get("has_glass", False)),
                "has_emission": bool(metrics.get("has_emission", False)),
                "formats": sorted(files.keys()),
                "files": files,
                "previews": previews,
                "provenance": {
                    "origin": "Original procedural geometry & Cycles-baked procedural PBR textures",
                    "license": "CC0-1.0",
                    "verified_date": (review.get("reviewed_at", "") or datetime.now(timezone.utc).strftime("%Y-%m-%d"))[:10],
                    "script": meta.get("script_path", ""),
                },
            })

            ledger_entries.append({
                "id": pid,
                "name_en": meta["name_en"],
                "category": cat,
                "license": "CC0-1.0",
                "geometry_source": "Original procedural Blender Python script (zero third-party meshes)",
                "texture_source": "Original procedural Blender shader nodes baked in Cycles (zero external images)",
                "source_url": f"https://github.com/nayuengin/cc0-props/blob/main/{meta['script_path']}",
                "license_verified_date": (review.get("reviewed_at", "") or datetime.now(timezone.utc).strftime("%Y-%m-%d"))[:10],
                "modifications": "Modeled from primitives, UV unwrapped, procedural shaders baked to PBR maps, exported as FBX and GLB. No third-party inputs.",
                "trademark_ip_check": "PASS (generic real-world / original design, no third-party trademarks or IP)",
                "script_path": meta.get("script_path", ""),
                "fbx_sha256": (metrics.get("files", {}).get("fbx") or {}).get("sha256", ""),
                "glb_sha256": (metrics.get("files", {}).get("glb") or {}).get("sha256", ""),
                "adversarial_review_verdict": "PASS",
                "adversarial_review_rounds": review.get("round", 1),
            })

    ledger = {
        "license": "CC0-1.0",
        "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        "updated_at_utc": datetime.now(timezone.utc).isoformat(),
        "total_verified_assets": len(ledger_entries),
        "policy": "All assets are 100% original procedural 3D geometry and procedural Cycles-baked PBR textures dedicated to CC0 1.0 Public Domain. No non-CC0 material, copyrighted designs, or trademarks are included.",
        "entries": ledger_entries,
    }
    ledger_path = REPO_ROOT / "ledger" / "cc0-provenance.json"
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    ledger_path.write_text(json.dumps(ledger, indent=2, ensure_ascii=False), encoding="utf-8")

    catalog = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "license": "CC0-1.0",
        "total_props": len(catalog_props),
        "categories": [
            {
                "id": cid,
                "name_ja": info["ja"],
                "name_en": info["en"],
                "order": info["order"],
                "count": cat_counts.get(cid, 0),
            }
            for cid, info in sorted(CATEGORY_META.items(), key=lambda kv: kv[1]["order"])
            if cat_counts[cid]
        ],
        "props": catalog_props,
    }
    cat_out = REPO_ROOT / "site" / "src" / "data" / "catalog.json"
    cat_out.parent.mkdir(parents=True, exist_ok=True)
    cat_out.write_text(json.dumps(catalog, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"Catalog compiled: {len(catalog_props)} PASSED props, {len(skipped)} skipped/unreviewed.")
    if skipped:
        for pid, reason in skipped[:15]:
            print(f"  - skipped {pid}: {reason}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
