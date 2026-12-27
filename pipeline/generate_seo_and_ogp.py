#!/usr/bin/env python3
"""Deterministic SEO, LLMO (AIO), OGP Card, and Static Multi-Page Generator for CC0 Props Library.

Modes:
- `--prebuild`:
  1. Composes 1200x630 PNG OGP cards strictly from existing Cycles studio WebP renders (zero AI image gen):
     - `site/public/og.png` (tracked root showcase card)
     - `site/public/og/categories/<category>.png` (category showcase cards)
     - `site/public/og/props/<prop-id>.png` (individual prop spec & render cards)
  2. Emits `site/public/robots.txt`, `site/public/sitemap.xml` (with Google Image sitemap entries),
     `site/public/llms.txt`, and `site/public/llms-full.txt`.
- `--postbuild`:
  1. Pre-renders semantic HTML catalog cards, category filters, bulk packs, stats, and JSON-LD `@graph`
     (`WebSite`, `DataCatalog`, `ItemList`, `FAQPage`) directly into `site/dist/index.html`.
  2. Generates static category pages (`site/dist/category/<cat>/index.html`) with unique meta,
     canonical, category OGP/Twitter cards, and `BreadcrumbList` + `CollectionPage` + `Dataset` JSON-LD.
  3. Generates static prop pages (`site/dist/props/<id>/index.html`) with unique meta, canonical,
     prop OGP/Twitter cards, `BreadcrumbList` + `3DModel` JSON-LD, interactive Three.js 3D viewer,
     multi-angle `<figure>` gallery, bilingual descriptions, direct downloads, and related models.
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote
from xml.sax.saxutils import escape as xml_escape

from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageOps

REPO_ROOT = Path(__file__).resolve().parent.parent
CATALOG_JSON = REPO_ROOT / "site" / "src" / "data" / "catalog.json"
RELEASE_CONFIG = REPO_ROOT / "pipeline" / "release_config.json"
PUBLIC_DIR = REPO_ROOT / "site" / "public"
DIST_DIR = REPO_ROOT / "site" / "dist"
ASSETS_PROPS_DIR = REPO_ROOT / "assets" / "props"

SITE_ORIGIN = "https://nayuengin.github.io"
BASE_PATH = "/cc0-props/"
SITE_URL = f"{SITE_ORIGIN}{BASE_PATH}"
REPO_URL = "https://github.com/nayuengin/cc0-props"
AUTHOR_URL = "https://github.com/nayuengin"
CC0_URL = "https://creativecommons.org/publicdomain/zero/1.0/"
CC0_DEED_JA = "https://creativecommons.org/publicdomain/zero/1.0/deed.ja"

PREVIEW_LABELS_JA: dict[str, str] = {
    "hero": "斜め全体スタジオレンダー",
    "front": "正面スタジオレンダー",
    "back": "背面スタジオレンダー",
    "side": "側面スタジオレンダー",
    "top": "上面スタジオレンダー",
    "closeup": "ディテール接写レンダー",
}
PREVIEW_LABELS_EN: dict[str, str] = {
    "hero": "Three-quarter studio render",
    "front": "Front orthographic render",
    "back": "Rear render",
    "side": "Side profile render",
    "top": "Top view render",
    "closeup": "Close-up detail render",
}

FAQ_ITEMS: list[dict[str, str]] = [
    {
        "id": "faq-license",
        "q_ja": "商用利用できますか？　クレジット表記は必要ですか？",
        "a_ja": "全モデルの3Dメッシュ・PBRテクスチャ・Unity Prefabは CC0 1.0 Universal（パブリックドメイン提供）で公開しています。個人・法人を問わず、商用ゲーム・映像制作・建築ビジュアライゼーション・各種3Dアプリに無料で利用でき、クレジット表記（著作権表示や作者名の記載）は一切不要です。形状やテクスチャの改変・再配布も自由に行えます。",
        "q_en": "Are commercial use and zero attribution really allowed?",
        "a_en": "Yes. Every 3D mesh, baked PBR texture map, and Unity prefab is dedicated to the Public Domain under CC0 1.0 Universal. Individuals and studios may use, modify, and redistribute them freely in commercial or non-commercial games, films, architectural visualizations, and 3D apps with zero attribution required.",
    },
    {
        "id": "faq-formats",
        "q_ja": "各モデルにはどのファイル形式・テクスチャが同梱されていますか？",
        "a_ja": "1モデルあたり、標準メッシュ（.fbx）・輪郭保持の軽量LOD1（_lod1.fbx）・簡易当たり判定メッシュ（_collider.fbx）・glTF 2.0バイナリ（.glb）・Cyclesベイク済みPBRテクスチャ一式（albedo.png、normal.png [OpenGL +Y]、roughness.png、metallic.png、ao.png、Unity用 metallic_smoothness.png、発光対応品のみ emission.png）・設定済みPrefab入りの Unity 2022.3 .unitypackage・CC0ライセンス文書を同梱しています。",
        "q_en": "Which file formats and PBR texture maps are included with each model?",
        "a_en": "Each prop bundle includes the LOD0 mesh (.fbx), contour-preserving lightweight LOD1 (_lod1.fbx), simplified collision mesh (_collider.fbx), glTF 2.0 binary (.glb), Cycles-baked PBR PNG maps (albedo, OpenGL +Y normal, roughness, metallic, ao, Unity-packed metallic_smoothness, plus emission where applicable), a pre-wired Unity 2022.3 .unitypackage prefab, and the CC0 license text.",
    },
    {
        "id": "faq-scale",
        "q_ja": "スケール・原点（ピボット）・座標軸はどう設計されていますか？",
        "a_ja": "全点共通で実寸メートル設計（1 unit = 1.0 m）、トランスフォーム適用済み（Scale = 1, Rotation = 0）、底面中心原点（0, 0, 0）に統一しています。FBXは Unity 標準の Y-up / +Z前方、GLBは glTF 2.0 標準の Y-up 準拠のため、床や机のサーフェスへ配置するだけで浮きや沈み込みなく接地します。",
        "q_en": "How are scale, pivot origin, and coordinate axes standardized?",
        "a_en": "All models use real-world metric units (1 unit = 1.0 m) with frozen transforms (Scale = 1, Rotation = 0) and a bottom-center origin at (0, 0, 0). FBX files use Unity Y-up / +Z forward, and GLB files follow the glTF 2.0 Y-up standard for immediate drop-in placement on floors and tabletops.",
    },
    {
        "id": "faq-engines",
        "q_ja": "Unity（Built-in / URP / HDRP）以外のゲームエンジンや3DCGソフトでも使えますか？",
        "a_ja": "はい。Unity 2022.3以降では .unitypackage をインポートするだけで Standard マテリアル・LODGroup・Collider 設定済みの Prefab を利用でき、URP / HDRP へのマテリアル変換にも対応します。Unreal Engine 5、Godot Engine 4、Blender、Three.js / WebGL など主要3D環境では、標準の .glb または .fbx と PBR PNG テクスチャをそのまま読み込めます。",
        "q_en": "Can I use these props in Unity URP/HDRP, Unreal Engine, Godot, or Blender?",
        "a_en": "Yes. Unity 2022.3+ projects can import the .unitypackage directly (pre-wired with Standard PBR Material, LODGroup, and Collider, convertible to URP/HDRP), while Unreal Engine 5, Godot 4, Blender, Three.js, and other 3D tools can load the standard .glb or .fbx with baked PBR PNG maps.",
    },
    {
        "id": "faq-provenance",
        "q_ja": "外部アセットの混入や商標・著作権リスクはありませんか？",
        "a_ja": "外部配布メッシュ・写真素材・サードパーティの商標ロゴや固有デザインを一切使用せず、全モデルを Blender 4.5 の手続き型ジオメトリ生成スクリプトと Cycles 手続き型シェーダーベイクのみで100%オリジナル制作しています。各モデルの生成スクリプトパスと SHA-256 ハッシュを記録した来歴台帳（data/cc0-provenance.json）を公開しています。",
        "q_en": "How is clean CC0 provenance guaranteed against third-party IP or trademarks?",
        "a_en": "Zero third-party meshes, external photo textures, brand logos, or copyrighted designs are used. Every prop is 100% originally authored from reproducible Blender 4.5 Python geometry scripts and Cycles-baked procedural shader nodes, documented with SHA-256 hashes in data/cc0-provenance.json.",
    },
    {
        "id": "faq-bulk",
        "q_ja": "カテゴリ単位での一括ダウンロードやAI・プログラムからのカタログ参照は可能ですか？",
        "a_ja": "はい。各カテゴリの一括ZIPパック（cc0-props-<category>.zip）および個別モデルの全同梱ZIPを配布CDNから無料で取得できます。また、機械可読カタログ（data/catalog.json）、来歴台帳（data/cc0-provenance.json）、AI検索・LLM向け仕様要約（llms.txt / llms-full.txt）を同一ドメイン上で公開しています。",
        "q_en": "Are bulk category ZIP downloads and machine-readable catalogs available?",
        "a_en": "Yes. Category ZIP packs (cc0-props-<category>.zip) and individual prop bundles are freely downloadable from the distribution CDN, alongside machine-readable endpoints at data/catalog.json, data/cc0-provenance.json, llms.txt, and llms-full.txt.",
    },
]


# ---------------- FORMATTING HELPERS ----------------
def fmt_bytes(num_bytes: int | float | None) -> str:
    if not num_bytes or num_bytes <= 0:
        return ""
    if num_bytes < 1024 * 1024:
        return f"{max(1, round(num_bytes / 1024))} KB"
    return f"{num_bytes / (1024 * 1024):.1f} MB"


def fmt_dims(dims: list[float]) -> str:
    w, d, h = dims[0], dims[1], dims[2]
    if max(w, d, h) < 0.6:
        return "×".join(f"{int(n * 1000 + 0.5) / 10:g}" for n in dims) + " cm"
    return f"{w:.2f}×{d:.2f}×{h:.2f} m"


def resolve_public_url(path_or_url: str) -> str:
    if re.match(r"^https?://", path_or_url, flags=re.IGNORECASE):
        return path_or_url
    return f"{SITE_URL}{path_or_url.lstrip('/')}"


def resolve_base_href(path_or_url: str) -> str:
    if re.match(r"^https?://", path_or_url, flags=re.IGNORECASE):
        return path_or_url
    return f"{BASE_PATH}{path_or_url.lstrip('/')}"


def preview_url(prop: dict, key: str = "hero") -> str:
    """Public preview URL: R2 distribution URL when the catalog carries one."""
    url = (prop.get("preview_urls") or {}).get(key)
    if url:
        return url
    return f"{SITE_URL}assets/props/{prop['id']}/previews/{key}.webp"


_PREVIEW_URL_MAP: dict[str, dict[str, str]] | None = None


def preview_local_path(pid: str, key: str = "hero") -> Path | None:
    """Local preview file for OGP composition; downloads from R2 when the
    binary is not in the checkout (distribution files live outside Git)."""
    local = ASSETS_PROPS_DIR / pid / "previews" / f"{key}.webp"
    if local.is_file():
        return local
    global _PREVIEW_URL_MAP
    if _PREVIEW_URL_MAP is None:
        _PREVIEW_URL_MAP = {}
        if CATALOG_JSON.is_file():
            catalog = json.loads(CATALOG_JSON.read_text(encoding="utf-8"))
            for prop in catalog.get("props", []):
                _PREVIEW_URL_MAP[prop["id"]] = prop.get("preview_urls") or {}
    url = (_PREVIEW_URL_MAP.get(pid) or {}).get(key)
    if not url:
        return None
    cache = REPO_ROOT / ".tmp" / "preview-cache" / f"{pid}-{key}.webp"
    if not cache.is_file():
        cache.parent.mkdir(parents=True, exist_ok=True)
        import urllib.request
        req = urllib.request.Request(url, headers={"User-Agent": "cc0-props-pipeline/1.0"})
        with urllib.request.urlopen(req, timeout=60) as resp:
            cache.write_bytes(resp.read())
    return cache


def esc(text: object) -> str:
    return html.escape(str(text), quote=True)


# ---------------- FONT LOADER WITH FAIL-CLOSED CJK CHECK ----------------
class FontPack:
    def __init__(self) -> None:
        win_fonts = Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts"
        self.cjk_candidates: list[tuple[Path, bool]] = [
            (win_fonts / "NotoSansJP-VF.ttf", True),
            (Path("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"), False),
            (Path("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"), False),
            (Path("/usr/share/fonts/truetype/noto/NotoSansCJK-Bold.ttc"), False),
            (win_fonts / "YuGothB.ttc", False),
            (win_fonts / "meiryob.ttc", False),
        ]
        self.cjk_regular_candidates: list[tuple[Path, bool]] = [
            (win_fonts / "NotoSansJP-VF.ttf", True),
            (Path("/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc"), False),
            (Path("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"), False),
            (Path("/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc"), False),
            (win_fonts / "YuGothM.ttc", False),
            (win_fonts / "meiryo.ttc", False),
        ]
        self.mono_candidates: list[Path] = [
            Path("/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf"),
            Path("/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-SemiBold.ttf"),
            Path("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"),
            win_fonts / "consolab.ttf",
        ]
        self._verify_cjk()

    def cjk(self, size: int, weight: int = 700) -> ImageFont.FreeTypeFont:
        pool = self.cjk_candidates if weight >= 650 else self.cjk_regular_candidates
        for fp, is_var in pool:
            if fp.is_file():
                font = ImageFont.truetype(str(fp), size=size)
                if is_var:
                    try:
                        font.set_variation_by_axes([weight])
                    except Exception:
                        pass
                return font
        raise RuntimeError("No CJK font found for OGP rendering (install fonts-noto-cjk on Linux).")

    def mono(self, size: int) -> ImageFont.FreeTypeFont:
        for fp in self.mono_candidates:
            if fp.is_file():
                return ImageFont.truetype(str(fp), size=size)
        return self.cjk(size, weight=600)

    def _verify_cjk(self) -> None:
        f = self.cjk(36, weight=700)
        im_a = Image.new("L", (100, 60), 0)
        im_b = Image.new("L", (100, 60), 0)
        ImageDraw.Draw(im_a).text((4, 4), "家具", fill=255, font=f)
        ImageDraw.Draw(im_b).text((4, 4), "照明", fill=255, font=f)
        diff = ImageChops.difference(im_a, im_b).getbbox()
        if diff is None:
            raise RuntimeError("CJK glyph verification failed (rendered tofu boxes). Install fonts-noto-cjk.")


# ---------------- OGP CARD COMPOSITOR (2X SUPERSAMPLED, ZERO AI GEN) ----------------
PAL_BG = (245, 243, 238)
PAL_SURFACE = (255, 255, 255)
PAL_SURFACE_ALT = (232, 228, 220)
PAL_INK = (20, 19, 17)
PAL_MUTED = (86, 82, 76)
PAL_BORDER = (212, 208, 199)
PAL_BORDER_STRONG = (182, 177, 167)
PAL_ACCENT = (201, 58, 22)
PAL_WHITE = (255, 255, 255)


def wrap_text_px(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_w: int, max_lines: int = 2) -> list[str]:
    """Kinsoku-aware (Japanese opening/closing punctuation safe) pixel-width line wrapper."""
    if not text:
        return []
    lines: list[str] = []
    # Keep ASCII runs intact and bind Japanese opening/closing punctuation to adjacent characters
    tokens = re.findall(r"[（(「『【]?[A-Za-z0-9_./+-]+[）)」』】、。・]?|\s+|[（(「『【]+[^\s）)」』】]|[）)」』】、。・]+|.", text)
    cur = ""
    for tok in tokens:
        cand = cur + tok
        bbox = draw.textbbox((0, 0), cand.strip(), font=font)
        w = bbox[2] - bbox[0]
        if w <= max_w or not cur.strip():
            cur = cand
        else:
            lines.append(cur.strip())
            cur = tok.lstrip()
            if len(lines) >= max_lines:
                break
    if len(lines) < max_lines and cur.strip():
        lines.append(cur.strip())
    elif len(lines) == max_lines and cur.strip():
        last = lines[-1]
        while last and (draw.textbbox((0, 0), last + "…", font=font)[2] > max_w):
            last = last[:-1]
        lines[-1] = (last + "…") if last else "…"
    return lines


def paste_rounded_render(
    canvas: Image.Image,
    img_path: Path,
    box: tuple[int, int, int, int],
    radius: int = 28,
    border_px: int = 3,
) -> None:
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    with Image.open(img_path) as src:
        rgb = src.convert("RGB")
        fitted = ImageOps.fit(rgb, (w, h), method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))

    mask = Image.new("L", (w, h), 0)
    mdraw = ImageDraw.Draw(mask)
    mdraw.rounded_rectangle((0, 0, w - 1, h - 1), radius=radius, fill=255)

    # Subtle card shadow/backing
    canvas.paste(fitted, (x0, y0), mask)
    draw = ImageDraw.Draw(canvas)
    draw.rounded_rectangle((x0, y0, x1 - 1, y1 - 1), radius=radius, outline=PAL_BORDER_STRONG, width=border_px)


def draw_brand_cube(draw: ImageDraw.ImageDraw, cx: int, cy: int, r: int) -> None:
    """Draw the signature isometric cube emblem at 2x resolution."""
    import math

    pts = []
    for i in range(6):
        ang = math.radians(-90 + i * 60)
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(pts, outline=PAL_INK, width=5)
    draw.line([pts[0], (cx, cy)], fill=PAL_ACCENT, width=5)
    draw.line([(cx, cy), pts[1]], fill=PAL_ACCENT, width=5)
    draw.line([(cx, cy), pts[5]], fill=PAL_ACCENT, width=5)
    draw.line([(cx, cy), pts[3]], fill=PAL_INK, width=4)


def draw_pill(
    draw: ImageDraw.ImageDraw,
    x: int,
    y: int,
    text: str,
    font: ImageFont.FreeTypeFont,
    bg: tuple[int, int, int],
    fg: tuple[int, int, int],
    pad_x: int = 26,
    pad_y: int = 12,
    border: tuple[int, int, int] | None = None,
) -> int:
    tb = draw.textbbox((0, 0), text, font=font)
    tw = tb[2] - tb[0]
    th = tb[3] - tb[1]
    h = th + pad_y * 2
    w = tw + pad_x * 2
    draw.rounded_rectangle((x, y, x + w, y + h), radius=h // 2, fill=bg, outline=border, width=2 if border else 0)
    draw.text((x + pad_x - tb[0], y + pad_y - tb[1]), text, fill=fg, font=font)
    return w


def save_downsampled_ogp(canvas_2x: Image.Image, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    final = canvas_2x.resize((1200, 630), resample=Image.Resampling.LANCZOS)
    # Quantize to 256-color adaptive palette for crisp UI + compact ~90-170 KB PNG transfer on X/Discord/Slack
    quantized = final.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG)
    quantized.save(out_path, format="PNG", optimize=True)


def compose_root_ogp(catalog: dict, fonts: FontPack, out_path: Path) -> None:
    W, H = 2400, 1260
    im = Image.new("RGB", (W, H), PAL_BG)
    draw = ImageDraw.Draw(im)

    # Outer architectural frame
    draw.rounded_rectangle((28, 28, W - 29, H - 29), radius=36, outline=PAL_BORDER, width=3)
    draw.rectangle((28, 28, 44, H - 29), fill=PAL_ACCENT)

    lx = 104
    # Brand & CC0 badge row
    draw_brand_cube(draw, lx + 26, 126, 28)
    f_brand = fonts.cjk(34, weight=800)
    draw.text((lx + 72, 104), "CC0 PROPS", fill=PAL_INK, font=f_brand)
    f_pill = fonts.mono(25)
    draw_pill(draw, lx + 295, 100, "CC0 1.0 PUBLIC DOMAIN", f_pill, PAL_ACCENT, PAL_WHITE, pad_x=24, pad_y=11)

    # Main headline
    f_h1_en = fonts.cjk(86, weight=900)
    f_h1_ja = fonts.cjk(58, weight=800)
    draw.text((lx, 210), "CC0 PROPS", fill=PAL_INK, font=f_h1_en)
    draw.text((lx, 326), "完全CC0の3Dモデルライブラリ", fill=PAL_INK, font=f_h1_ja)

    # Subcopy
    f_lead = fonts.cjk(34, weight=600)
    total_props = catalog["total_props"]
    total_cats = sum(1 for c in catalog["categories"] if c["count"] > 0)
    draw.text((lx, 434), "商用利用可・クレジット表記不要・改変再配布自由", fill=PAL_ACCENT, font=f_lead)
    f_sub = fonts.cjk(31, weight=500)
    draw.text((lx, 494), "実寸1.0m設計 · 底面中心原点 · Cyclesベイク済みPBR", fill=PAL_MUTED, font=f_sub)
    draw.text((lx, 548), "Unity 2022.3 Prefab / FBX / LOD1 / Collider / GLB 同梱", fill=PAL_MUTED, font=f_sub)

    # Metric cards strip (left column)
    stats = [
        (f"{total_props}点", "収録モデル"),
        (f"{total_cats}種", "カテゴリ"),
        ("CC0 1.0", "権利放棄"),
        ("FBX / GLB", "Unity対応"),
    ]
    sx = lx
    sy = 656
    sw = 218
    sh = 144
    f_stat_val = fonts.cjk(34, weight=800)
    f_stat_lbl = fonts.cjk(23, weight=500)
    for idx, (val, lbl) in enumerate(stats):
        bx = sx + idx * (sw + 16)
        draw.rounded_rectangle((bx, sy, bx + sw, sy + sh), radius=22, fill=PAL_SURFACE, outline=PAL_BORDER_STRONG, width=3)
        draw.text((bx + 22, sy + 24), lbl, fill=PAL_MUTED, font=f_stat_lbl)
        draw.text((bx + 22, sy + 70), val, fill=PAL_INK, font=f_stat_val)

    # Footer bar
    draw.line((lx, 1056, 1030, 1056), fill=PAL_BORDER_STRONG, width=3)
    f_foot_kicker = fonts.mono(25)
    f_foot_url = fonts.mono(28)
    draw.text((lx, 1084), "FREE FOREVER · COMMERCIAL OK · NO CREDIT REQUIRED", fill=PAL_ACCENT, font=f_foot_kicker)
    draw.text((lx, 1132), "nayuengin.github.io/cc0-props  |  by nayuengin", fill=PAL_MUTED, font=f_foot_url)

    # Right column: 3x2 mosaic of 6 flagship studio renders
    showcase_ids = [
        "oak-cafe-chair",
        "brass-bankers-lamp",
        "andon-floor-lantern",
        "espresso-machine-compact",
        "iron-bound-treasure-chest",
        "matcha-tea-whisk-set",
    ]
    prop_ids_set = {p["id"] for p in catalog["props"]}
    chosen = [pid for pid in showcase_ids if pid in prop_ids_set]
    for p in catalog["props"]:
        if len(chosen) >= 6:
            break
        if p["id"] not in chosen:
            chosen.append(p["id"])

    gx0 = 1094
    gy0 = 88
    cols, rows = 2, 3
    gap = 26
    cw = (W - gx0 - 88 - gap * (cols - 1)) // cols
    ch = (H - gy0 * 2 - gap * (rows - 1)) // rows
    for i, pid in enumerate(chosen[:6]):
        r, c = divmod(i, cols)
        x0 = gx0 + c * (cw + gap)
        y0 = gy0 + r * (ch + gap)
        hero_p = preview_local_path(pid)
        if hero_p is not None:
            paste_rounded_render(im, hero_p, (x0, y0, x0 + cw, y0 + ch), radius=28, border_px=3)

    save_downsampled_ogp(im, out_path)


def compose_category_ogp(cat: dict, cat_props: list[dict], fonts: FontPack, out_path: Path) -> None:
    W, H = 2400, 1260
    im = Image.new("RGB", (W, H), PAL_BG)
    draw = ImageDraw.Draw(im)

    draw.rounded_rectangle((28, 28, W - 29, H - 29), radius=36, outline=PAL_BORDER, width=3)
    draw.rectangle((28, 28, 44, H - 29), fill=PAL_ACCENT)

    lx = 104
    draw_brand_cube(draw, lx + 26, 126, 28)
    draw.text((lx + 72, 104), "CC0 PROPS", fill=PAL_INK, font=fonts.cjk(34, weight=800))
    draw_pill(draw, lx + 295, 100, "CATEGORY ARCHIVE · CC0 1.0", fonts.mono(24), PAL_ACCENT, PAL_WHITE, pad_x=24, pad_y=11)

    # Category Japanese & English Titles
    f_ja = fonts.cjk(84, weight=900)
    ja_lines = wrap_text_px(draw, cat["name_ja"], f_ja, max_w=920, max_lines=2)
    cy = 228
    for ln in ja_lines:
        draw.text((lx, cy), ln, fill=PAL_INK, font=f_ja)
        cy += 104
    draw.text((lx, cy + 8), cat["name_en"], fill=PAL_MUTED, font=fonts.cjk(42, weight=600))

    # Summary bullets
    by = cy + 96
    pack_size = fmt_bytes(cat.get("pack_zip_bytes"))
    pack_note = f"（一括ZIP: {pack_size}）" if pack_size else ""
    draw.text(
        (lx, by),
        f"収録数: 全 {cat['count']} 点{pack_note}",
        fill=PAL_ACCENT,
        font=fonts.cjk(36, weight=700),
    )
    draw.text(
        (lx, by + 62),
        "商用利用可・クレジット表記不要・改変再配布自由",
        fill=PAL_INK,
        font=fonts.cjk(32, weight=600),
    )
    draw.text(
        (lx, by + 118),
        "実寸1.0m · 底面原点 · FBX / LOD1 / GLB / PBR / UnityPackage",
        fill=PAL_MUTED,
        font=fonts.cjk(29, weight=500),
    )

    # Included example names pill strip
    sample_names = " / ".join(p["name_ja"] for p in cat_props[:4])
    sample_lines = wrap_text_px(draw, f"収録例: {sample_names}", fonts.cjk(26, weight=500), max_w=920, max_lines=2)
    sy = min(900, by + 196)
    for sl in sample_lines:
        draw.text((lx, sy), sl, fill=PAL_MUTED, font=fonts.cjk(26, weight=500))
        sy += 40

    draw.line((lx, 1056, 1030, 1056), fill=PAL_BORDER_STRONG, width=3)
    draw.text((lx, 1084), "CC0 1.0 UNIVERSAL · NO ATTRIBUTION REQUIRED", fill=PAL_ACCENT, font=fonts.mono(25))
    draw.text((lx, 1132), f"nayuengin.github.io/cc0-props/category/{cat['id']}/", fill=PAL_MUTED, font=fonts.mono(26))

    # Right column: adaptive grid (2 items -> 1x2 stacked, 3 items -> 1 big top + 2 bottom, 4+ -> 2x2)
    gx0, gy0 = 1094, 88
    gw = W - gx0 - 88
    gh = H - gy0 * 2
    gap = 26
    picks = cat_props[:4]
    if len(picks) == 1:
        hp = preview_local_path(picks[0]["id"])
        if hp is not None:
            paste_rounded_render(im, hp, (gx0, gy0, gx0 + gw, gy0 + gh), radius=32)
    elif len(picks) == 2:
        ch = (gh - gap) // 2
        for idx, p in enumerate(picks):
            hp = preview_local_path(p["id"])
            if hp is not None:
                y0 = gy0 + idx * (ch + gap)
                paste_rounded_render(im, hp, (gx0, y0, gx0 + gw, y0 + ch), radius=30)
    elif len(picks) == 3:
        top_h = int((gh - gap) * 0.54)
        bot_h = gh - gap - top_h
        cw = (gw - gap) // 2
        hp0 = preview_local_path(picks[0]["id"])
        if hp0 is not None:
            paste_rounded_render(im, hp0, (gx0, gy0, gx0 + gw, gy0 + top_h), radius=30)
        for idx, p in enumerate(picks[1:3]):
            hp = preview_local_path(p["id"])
            if hp is not None:
                x0 = gx0 + idx * (cw + gap)
                paste_rounded_render(im, hp, (x0, gy0 + top_h + gap, x0 + cw, gy0 + gh), radius=28)
    else:
        cw = (gw - gap) // 2
        ch = (gh - gap) // 2
        for idx, p in enumerate(picks[:4]):
            r, c = divmod(idx, 2)
            hp = preview_local_path(p["id"])
            if hp is not None:
                x0 = gx0 + c * (cw + gap)
                y0 = gy0 + r * (ch + gap)
                paste_rounded_render(im, hp, (x0, y0, x0 + cw, y0 + ch), radius=28)

    save_downsampled_ogp(im, out_path)


def compose_prop_ogp(prop: dict, cat_map: dict[str, dict], fonts: FontPack, out_path: Path) -> None:
    W, H = 2400, 1260
    im = Image.new("RGB", (W, H), PAL_BG)
    draw = ImageDraw.Draw(im)

    draw.rounded_rectangle((28, 28, W - 29, H - 29), radius=36, outline=PAL_BORDER, width=3)
    draw.rectangle((28, 28, 44, H - 29), fill=PAL_ACCENT)

    lx = 104
    cat = cat_map.get(prop["category"], {"name_ja": prop["category"], "name_en": prop["category"]})

    draw_brand_cube(draw, lx + 26, 122, 26)
    draw.text((lx + 68, 101), "CC0 PROPS", fill=PAL_INK, font=fonts.cjk(32, weight=800))
    w_cc0 = draw_pill(draw, lx + 280, 97, "CC0 1.0", fonts.mono(24), PAL_ACCENT, PAL_WHITE, pad_x=22, pad_y=10)
    draw_pill(
        draw,
        lx + 280 + w_cc0 + 14,
        97,
        f"{cat['name_ja']} · {cat['name_en']}",
        fonts.cjk(24, weight=600),
        PAL_SURFACE,
        PAL_INK,
        pad_x=22,
        pad_y=10,
        border=PAL_BORDER_STRONG,
    )

    # Prop Title JA + EN
    title_size = 72 if len(prop["name_ja"]) <= 12 else 60
    f_title = fonts.cjk(title_size, weight=900)
    ja_lines = wrap_text_px(draw, prop["name_ja"], f_title, max_w=930, max_lines=2)
    cy = 212
    for ln in ja_lines:
        draw.text((lx, cy), ln, fill=PAL_INK, font=f_title)
        cy += int(title_size * 1.26)

    f_en = fonts.cjk(36, weight=600)
    en_lines = wrap_text_px(draw, prop["name_en"], f_en, max_w=930, max_lines=2)
    for ln in en_lines:
        draw.text((lx, cy + 4), ln, fill=PAL_MUTED, font=f_en)
        cy += 48

    # Short description excerpt
    desc_y = cy + 28
    f_desc = fonts.cjk(28, weight=500)
    desc_lines = wrap_text_px(draw, prop.get("description_ja", ""), f_desc, max_w=930, max_lines=2)
    for ln in desc_lines:
        draw.text((lx, desc_y), ln, fill=PAL_MUTED, font=f_desc)
        desc_y += 42

    # 2x2 Spec Grid
    specs = [
        ("POLYGONS (LOD0)", f"{prop['triangles']:,} tris"),
        ("REAL-WORLD SCALE", fmt_dims(prop["dimensions_m"])),
        ("PBR TEXTURES", f"{prop['texture_resolution']}px Cycles PBR"),
        ("INCLUDED FORMATS", "FBX · GLB · UnityPackage"),
    ]
    sy0 = 728
    cw = 452
    ch = 132
    gap_x, gap_y = 22, 20
    f_sk = fonts.mono(21)
    f_sv = fonts.cjk(31, weight=800)
    for idx, (k, v) in enumerate(specs):
        r, c = divmod(idx, 2)
        bx = lx + c * (cw + gap_x)
        by = sy0 + r * (ch + gap_y)
        draw.rounded_rectangle((bx, by, bx + cw, by + ch), radius=20, fill=PAL_SURFACE, outline=PAL_BORDER_STRONG, width=3)
        draw.text((bx + 24, by + 22), k, fill=PAL_MUTED, font=f_sk)
        draw.text((bx + 24, by + 62), v, fill=PAL_INK, font=f_sv)

    # Bottom license grant
    draw.line((lx, 1056, 1030, 1056), fill=PAL_BORDER_STRONG, width=3)
    draw.text((lx, 1084), "商用利用可 · クレジット表記不要 · 改変再配布自由 (CC0 1.0)", fill=PAL_ACCENT, font=fonts.cjk(26, weight=700))
    draw.text((lx, 1134), f"nayuengin.github.io/cc0-props/props/{prop['id']}/", fill=PAL_MUTED, font=fonts.mono(25))

    # Right column: Main hero studio render + inset closeup/front detail render
    pid = prop["id"]
    hero_p = preview_local_path(pid)
    detail_key = "closeup" if preview_local_path(pid, "closeup") else ("side" if preview_local_path(pid, "side") else "front")
    detail_p = preview_local_path(pid, detail_key)

    gx0, gy0 = 1094, 88
    gw = W - gx0 - 88
    gh = H - gy0 * 2
    if hero_p is not None and detail_p is not None and detail_p != hero_p:
        main_h = int((gh - 24) * 0.68)
        sub_h = gh - 24 - main_h
        sub_w = (gw - 24) // 2
        paste_rounded_render(im, hero_p, (gx0, gy0, gx0 + gw, gy0 + main_h), radius=32, border_px=3)
        paste_rounded_render(im, detail_p, (gx0, gy0 + main_h + 24, gx0 + sub_w, gy0 + gh), radius=26, border_px=3)
        alt_key = "front" if detail_key != "front" and preview_local_path(pid, "front") else "top"
        alt_p = preview_local_path(pid, alt_key)
        second_p = alt_p if alt_p is not None else detail_p
        paste_rounded_render(im, second_p, (gx0 + sub_w + 24, gy0 + main_h + 24, gx0 + gw, gy0 + gh), radius=26, border_px=3)
    elif hero_p is not None:
        paste_rounded_render(im, hero_p, (gx0, gy0, gx0 + gw, gy0 + gh), radius=32, border_px=3)

    save_downsampled_ogp(im, out_path)


# ---------------- ROBOTS.TXT, SITEMAP.XML, LLMS.TXT, LLMS-FULL.TXT ----------------
def generate_robots_txt(out_path: Path) -> None:
    lines = [
        "# CC0 Props Library — CC0 1.0 Public Domain 3D Assets",
        "# Search engines and AI/LLM retrieval crawlers are explicitly welcomed.",
        "User-agent: *",
        "Allow: /",
        "",
        "User-agent: Googlebot",
        "Allow: /",
        "",
        "User-agent: Bingbot",
        "Allow: /",
        "",
        "User-agent: OAI-SearchBot",
        "Allow: /",
        "",
        "User-agent: ChatGPT-User",
        "Allow: /",
        "",
        "User-agent: GPTBot",
        "Allow: /",
        "",
        "User-agent: ClaudeBot",
        "Allow: /",
        "",
        "User-agent: Claude-SearchBot",
        "Allow: /",
        "",
        "User-agent: PerplexityBot",
        "Allow: /",
        "",
        "User-agent: Google-Extended",
        "Allow: /",
        "",
        "User-agent: Applebot-Extended",
        "Allow: /",
        "",
        f"Sitemap: {SITE_URL}sitemap.xml",
        "",
    ]
    out_path.write_text("\n".join(lines), encoding="utf-8")


def generate_sitemap_xml(catalog: dict, out_path: Path) -> None:
    gen_date = (catalog.get("generated_at_utc") or datetime.now(timezone.utc).isoformat())[:10]
    cat_map = {c["id"]: c for c in catalog["categories"]}
    entries: list[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
        '        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">',
        "  <url>",
        f"    <loc>{xml_escape(SITE_URL)}</loc>",
        f"    <lastmod>{gen_date}</lastmod>",
        "    <changefreq>weekly</changefreq>",
        "    <priority>1.0</priority>",
        "    <image:image>",
        f"      <image:loc>{xml_escape(SITE_URL + 'og.png')}</image:loc>",
        f"      <image:title>{xml_escape('CC0 PROPS — 完全CC0 3Dモデルライブラリ（商用利用可・クレジット不要）')}</image:title>",
        "    </image:image>",
        "  </url>",
    ]

    for cat in catalog["categories"]:
        if cat["count"] <= 0:
            continue
        cid = cat["id"]
        cprops = [p for p in catalog["props"] if p["category"] == cid]
        cdate = max((p.get("provenance", {}).get("verified_date") or gen_date) for p in cprops) if cprops else gen_date
        cat_img_title = f"{cat['name_ja']}（{cat['name_en']}）— CC0 3Dモデル一覧（全{cat['count']}点）"
        entries.extend([
            "  <url>",
            f"    <loc>{xml_escape(f'{SITE_URL}category/{cid}/')}</loc>",
            f"    <lastmod>{cdate}</lastmod>",
            "    <changefreq>weekly</changefreq>",
            "    <priority>0.8</priority>",
            "    <image:image>",
            f"      <image:loc>{xml_escape(f'{SITE_URL}og/categories/{cid}.png')}</image:loc>",
            f"      <image:title>{xml_escape(cat_img_title)}</image:title>",
            "    </image:image>",
            "  </url>",
        ])

    for p in catalog["props"]:
        pid = p["id"]
        pdate = p.get("provenance", {}).get("verified_date") or gen_date
        cat = cat_map.get(p["category"], {"name_ja": p["category"], "name_en": p["category"]})
        prop_img_title = f"{p['name_ja']} ({p['name_en']}) — CC0 1.0 3D Model ({cat['name_ja']})"
        prop_img_caption = p.get("description_ja") or p.get("description_en") or ""
        entries.extend([
            "  <url>",
            f"    <loc>{xml_escape(f'{SITE_URL}props/{pid}/')}</loc>",
            f"    <lastmod>{pdate}</lastmod>",
            "    <changefreq>monthly</changefreq>",
            "    <priority>0.7</priority>",
            "    <image:image>",
            f"      <image:loc>{xml_escape(preview_url(p))}</image:loc>",
            f"      <image:title>{xml_escape(prop_img_title)}</image:title>",
            f"      <image:caption>{xml_escape(prop_img_caption)}</image:caption>",
            "    </image:image>",
            "  </url>",
        ])

    entries.append("</urlset>\n")
    out_path.write_text("\n".join(entries), encoding="utf-8")


def generate_llms_files(catalog: dict, llms_out: Path, llms_full_out: Path) -> None:
    total = catalog["total_props"]
    cats = [c for c in catalog["categories"] if c["count"] > 0]
    cat_map = {c["id"]: c for c in cats}
    release_tag = json.loads(RELEASE_CONFIG.read_text(encoding="utf-8"))["release_tag"].strip()

    # 1. Concise, high-signal llms.txt (llmstxt.org specification)
    lines: list[str] = [
        "# CC0 PROPS — Unity & Game Ready CC0 1.0 3D Props Library",
        "",
        f"> 完全CC0 1.0（パブリックドメイン提供・商用利用可・クレジット表記不要・改変および再配布自由）の3D小道具（Props）モデルライブラリ。全{total}点・{len(cats)}カテゴリ収録。すべて実寸メートル設計（1 unit = 1.0 m）・底面中心原点（0, 0, 0）・Cyclesベイク済みPBRテクスチャ・軽量LOD1・簡易コライダー・FBX / GLB / Unity 2022.3 UnityPackage 同梱。制作・公開: nayuengin。",
        "",
        "## ライセンス・利用条件の要点（Citation Facts）",
        "",
        f"- **ライセンス**: CC0 1.0 Universal (Public Domain Dedication) — {CC0_URL}",
        "- **商用利用**: 可（個人・法人、有料ゲーム、映像制作、建築ビジュアライゼーション、3Dアプリ、広告、教材など用途制限なし）",
        "- **クレジット表記（著作権表示）**: 不要（作者名 `nayuengin` の記載は任意であり必須ではありません）",
        "- **改変・再配布**: 自由（メッシュ変形、テクスチャ変更、エンジン向け再パッケージ可）",
        "- **来歴（Provenance）**: 全点 Blender 4.5 手続き型ジオメトリ生成スクリプト＋Cycles 手続き型シェーダーベイクによる100%オリジナル制作（外部メッシュ・外部画像・第三者商標ゼロ）",
        f"- **収録規模**: 全 {total} モデル / {len(cats)} カテゴリ（Release `{release_tag}`）",
        "- **共通技術仕様**: 実寸メートル（1.0 m）・底面中心原点 `(0,0,0)`・Unity Y-up / `+Z` 前方・重複ゼロのUV2ライトマップ座標展開済み・1,000 tris超は `_lod1.fbx` と `_collider.fbx` 同梱",
        "- **制作者（Curator）**: nayuengin (https://github.com/nayuengin)",
        "",
        "## 主要ページ・機械可読データ（Machine-Readable Endpoints）",
        "",
        f"- [インタラクティブ3Dカタログ トップページ]({SITE_URL}): 検索・ポリゴン数/形式フィルタ・リアルタイム3Dプレビュー対応の全{total}点一覧",
        f"- [全モデル詳細仕様テキスト (llms-full.txt)]({SITE_URL}llms-full.txt): 全{total}点の日英説明文・寸法・ポリゴン数・直リンク一覧（LLM・RAG全文参照用）",
        f"- [機械可読カタログ JSON (catalog.json)]({SITE_URL}data/catalog.json): 全モデルのメタデータ・ファイルサイズ・ダウンロードURL",
        f"- [CC0来歴・SHA-256台帳 JSON (cc0-provenance.json)]({SITE_URL}data/cc0-provenance.json): 全点のオリジナル手続き生成証明とSHA-256ハッシュ",
        f"- [XMLサイトマップ (sitemap.xml)]({SITE_URL}sitemap.xml): 全{1 + len(cats) + total}ページとプレビュー画像のインデックス",
        f"- [GitHub リポジトリ (nayuengin/cc0-props)]({REPO_URL}): Blender生成スクリプト・パイプライン・Release一括ZIP配布元",
        "",
        f"## カテゴリ別ページと一括ZIPパック（全{len(cats)}カテゴリ）",
        "",
    ]

    for c in cats:
        cid = c["id"]
        zurl = resolve_public_url(c["pack_zip_file"]) if c.get("pack_zip_file") else ""
        zsz = fmt_bytes(c.get("pack_zip_bytes"))
        zpart = f" — [一括ZIP ({zsz})]({zurl})" if zurl else ""
        lines.append(
            f"- [{c['name_ja']} / {c['name_en']}（{c['count']}点）]({SITE_URL}category/{cid}/): カテゴリ別3Dモデル一覧{zpart}"
        )

    lines.extend([
        "",
        f"## 収録CC0 3Dモデル一覧（全{total}点）",
        "",
    ])

    for p in catalog["props"]:
        pid = p["id"]
        cat = cat_map.get(p["category"], {"name_ja": p["category"], "name_en": p["category"]})
        dims = fmt_dims(p["dimensions_m"])
        zurl = resolve_public_url(p.get("bundle_zip_url") or f"downloads/props/{pid}.zip")
        lines.append(
            f"- [{p['name_ja']} ({p['name_en']})]({SITE_URL}props/{pid}/): "
            f"`{pid}` | {cat['name_ja']} ({cat['name_en']}) | {p['triangles']:,} tris | {dims} | "
            f"[全同梱ZIP ({fmt_bytes(p.get('bundle_zip_bytes'))})]({zurl})"
        )

    lines.append("")
    llms_out.write_text("\n".join(lines), encoding="utf-8")

    # 2. Comprehensive llms-full.txt with complete bilingual descriptions, exact files, and FAQs
    full: list[str] = [
        "# CC0 PROPS — Complete Machine-Readable Reference (llms-full.txt)",
        "",
        f"> Canonical URL: {SITE_URL}",
        f"> Repository: {REPO_URL}",
        f"> License: CC0 1.0 Universal ({CC0_URL}) — Commercial use OK, modification & redistribution OK, no credit/attribution required.",
        f"> Curator: nayuengin ({AUTHOR_URL})",
        f"> Total Models: {total} across {len(cats)} categories (Release {release_tag})",
        "",
        "## 1. Technical Standards Unified Across All Models",
        "",
        "- **Scale & Transform**: Real-world meters (`1 unit = 1.0 m`), transforms applied (`scale = 1`, `rotation = 0`).",
        "- **Origin / Pivot**: Bottom-center `(0, 0, 0)` (`min.y ≈ 0`) so models sit flush on floors and surfaces immediately on drop.",
        "- **Axes**: FBX exported for Unity (`Y-up`, `+Z forward`); GLB exported per glTF 2.0 (`Y-up`).",
        "- **UV Maps**: `UV0` non-overlapping textured atlas + `UV1` (Unity `uv2`) non-overlapping lightmap coordinates.",
        "- **PBR Maps**: Cycles-baked procedural PNG maps (`albedo.png` sRGB, `normal.png` OpenGL +Y, `roughness.png` Linear, `metallic.png` Linear, `ao.png` Linear, `metallic_smoothness.png` Linear with Alpha = Smoothness for Unity Standard/URP, and `emission.png` on emissive props).",
        "- **LOD & Collision**: Models exceeding 1,000 triangles include `_lod1.fbx` and simplified `_collider.fbx`. Unity `.unitypackage` prefabs pre-wire `MeshRenderer`, `LODGroup`, and `Collider`.",
        "",
        "## 2. Frequently Asked Questions (FAQ)",
        "",
    ]
    for item in FAQ_ITEMS:
        full.extend([
            f"### Q: {item['q_ja']} / {item['q_en']}",
            f"- **JA**: {item['a_ja']}",
            f"- **EN**: {item['a_en']}",
            "",
        ])

    full.extend([
        f"## 3. Category Bulk Packs ({len(cats)} Categories)",
        "",
    ])
    for c in cats:
        cid = c["id"]
        zurl = resolve_public_url(c["pack_zip_file"]) if c.get("pack_zip_file") else "N/A"
        full.append(
            f"- **{c['name_ja']} ({c['name_en']})** (`{cid}`): {c['count']} models | "
            f"Page: {SITE_URL}category/{cid}/ | Bulk ZIP ({fmt_bytes(c.get('pack_zip_bytes'))}): {zurl}"
        )

    full.extend([
        "",
        f"## 4. Complete 3D Props Specifications ({total} Models)",
        "",
    ])
    for p in catalog["props"]:
        pid = p["id"]
        cat = cat_map.get(p["category"], {"name_ja": p["category"], "name_en": p["category"]})
        w, d, h = p["dimensions_m"]
        zurl = resolve_public_url(p.get("bundle_zip_url") or f"downloads/props/{pid}.zip")
        glb_info = p.get("files", {}).get("glb", {})
        fbx_info = p.get("files", {}).get("fbx", {})
        upkg_info = p.get("files", {}).get("unitypackage", {})
        glb_url = resolve_public_url(glb_info.get("url") or f"assets/props/{pid}/{pid}.glb") if glb_info else ""
        fbx_url = resolve_public_url(fbx_info.get("url") or f"assets/props/{pid}/{pid}.fbx") if fbx_info else ""
        upkg_url = resolve_public_url(upkg_info.get("url") or f"assets/props/{pid}/{pid}.unitypackage") if upkg_info else ""

        full.extend([
            f"### {p['name_ja']} / {p['name_en']} (`{pid}`)",
            f"- **Canonical Page**: {SITE_URL}props/{pid}/",
            f"- **Category**: {cat['name_ja']} / {cat['name_en']} (`{p['category']}`)",
            f"- **License**: CC0 1.0 Public Domain (Commercial OK, No Attribution Required)",
            f"- **Description (JA)**: {p.get('description_ja', '')}",
            f"- **Description (EN)**: {p.get('description_en', '')}",
            f"- **Geometry**: LOD0 `{p['triangles']:,} tris` | LOD1 `{p.get('lod1_triangles', 0):,} tris` | Collider `{p.get('collider_triangles', 0):,} tris`",
            f"- **Dimensions (W × D × H)**: `{w:.3f} × {d:.3f} × {h:.3f} m` ({fmt_dims(p['dimensions_m'])})",
            f"- **PBR Textures**: `{p.get('texture_resolution', 1024)}px` ({', '.join(p.get('pbr_maps', []))})",
            f"- **Tags**: {', '.join(p.get('tags', []))}",
            f"- **Preview Image**: {preview_url(p)}",
            f"- **Download Complete ZIP ({fmt_bytes(p.get('bundle_zip_bytes'))})**: {zurl}",
        ])
        if upkg_url:
            full.append(f"- **Download UnityPackage ({fmt_bytes(upkg_info.get('bytes'))})**: {upkg_url}")
        if glb_url:
            full.append(f"- **Download GLB ({fmt_bytes(glb_info.get('bytes'))})**: {glb_url}")
        if fbx_url:
            full.append(f"- **Download FBX ({fmt_bytes(fbx_info.get('bytes'))})**: {fbx_url}")
        full.append("")

    llms_full_out.write_text("\n".join(full), encoding="utf-8")


# ---------------- JSON-LD BUILDERS ----------------
def json_ld_script(payload: dict) -> str:
    raw = json.dumps(payload, ensure_ascii=False, indent=2).replace("</", "<\\/")
    return f'<script type="application/ld+json">\n{raw}\n</script>'


def build_root_json_ld(catalog: dict) -> dict:
    cats = [c for c in catalog["categories"] if c["count"] > 0]
    cat_map = {c["id"]: c for c in cats}

    datasets = []
    for c in cats:
        cid = c["id"]
        ds: dict[str, object] = {
            "@type": "Dataset",
            "@id": f"{SITE_URL}category/{cid}/#dataset",
            "name": f"CC0 PROPS — {c['name_ja']} ({c['name_en']}) 3Dモデルパック",
            "description": f"完全CC0 1.0（商用利用可・クレジット表記不要）の{c['name_ja']}（{c['name_en']}）3Dモデル全{c['count']}点。実寸メートル設計・底面原点・PBRベイク済み・FBX / GLB / UnityPackage同梱。",
            "url": f"{SITE_URL}category/{cid}/",
            "license": CC0_URL,
            "isAccessibleForFree": True,
            "creator": {"@type": "Person", "name": "nayuengin", "url": AUTHOR_URL},
        }
        if c.get("pack_zip_file"):
            ds["distribution"] = [
                {
                    "@type": "DataDownload",
                    "encodingFormat": "application/zip",
                    "contentUrl": resolve_public_url(c["pack_zip_file"]),
                    "contentSize": str(c.get("pack_zip_bytes", "")),
                }
            ]
        datasets.append(ds)

    item_elements = []
    for idx, p in enumerate(catalog["props"], 1):
        pid = p["id"]
        cat = cat_map.get(p["category"], {"name_ja": p["category"], "name_en": p["category"]})
        item_elements.append({
            "@type": "ListItem",
            "position": idx,
            "url": f"{SITE_URL}props/{pid}/",
            "name": f"{p['name_ja']} ({p['name_en']})",
            "item": {
                "@type": "3DModel",
                "@id": f"{SITE_URL}props/{pid}/#model",
                "name": p["name_ja"],
                "alternateName": p["name_en"],
                "category": f"{cat['name_ja']} / {cat['name_en']}",
                "url": f"{SITE_URL}props/{pid}/",
                "image": preview_url(p),
                "license": CC0_URL,
                "isAccessibleForFree": True,
            },
        })

    faq_entities = [
        {
            "@type": "Question",
            "name": item["q_ja"],
            "acceptedAnswer": {"@type": "Answer", "text": item["a_ja"]},
        }
        for item in FAQ_ITEMS
    ]

    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "@id": f"{SITE_URL}#website",
                "url": SITE_URL,
                "name": "CC0 PROPS",
                "alternateName": "CC0 Props Library by nayuengin",
                "inLanguage": ["ja", "en"],
                "description": f"完全CC0 1.0（クレジット不要・商用利用可）のUnity・3Dゲーム開発向け3D Propsライブラリ。全{catalog['total_props']}点・{len(cats)}カテゴリ収録。",
                "license": CC0_URL,
                "publisher": {"@type": "Person", "@id": f"{AUTHOR_URL}#person", "name": "nayuengin", "url": AUTHOR_URL},
                "potentialAction": {
                    "@type": "SearchAction",
                    "target": {
                        "@type": "EntryPoint",
                        "urlTemplate": f"{SITE_URL}?q={{search_term_string}}#catalog",
                    },
                    "query-input": "required name=search_term_string",
                },
            },
            {
                "@type": "DataCatalog",
                "@id": f"{SITE_URL}#catalog-data",
                "name": "CC0 PROPS — Unity & Game Ready CC0 1.0 3D Props Library",
                "description": f"商用利用可・クレジット表記不要・改変再配布自由の完全CC0 1.0 3D小道具モデルライブラリ（全{catalog['total_props']}点・{len(cats)}カテゴリ）。実寸メートル・底面中心原点・Cyclesベイク済みPBR・FBX / GLB / Unity 2022.3 UnityPackage同梱。",
                "url": SITE_URL,
                "image": f"{SITE_URL}og.png",
                "license": CC0_URL,
                "isAccessibleForFree": True,
                "inLanguage": ["ja", "en"],
                "creator": {"@id": f"{AUTHOR_URL}#person"},
                "keywords": [
                    "CC0",
                    "3Dモデル",
                    "3D Props",
                    "Public Domain",
                    "Unity",
                    "UnityPackage",
                    "FBX",
                    "GLB",
                    "glTF",
                    "PBR",
                    "商用利用可",
                    "クレジット不要",
                ],
                "dataset": datasets,
            },
            {
                "@type": "ItemList",
                "@id": f"{SITE_URL}#model-list",
                "name": f"CC0 PROPS 収録3Dモデル全{catalog['total_props']}点一覧",
                "numberOfItems": catalog["total_props"],
                "itemListElement": item_elements,
            },
            {
                "@type": "FAQPage",
                "@id": f"{SITE_URL}#faq-schema",
                "mainEntity": faq_entities,
            },
        ],
    }


def build_category_json_ld(cat: dict, cat_props: list[dict]) -> dict:
    cid = cat["id"]
    cat_url = f"{SITE_URL}category/{cid}/"
    items = []
    for idx, p in enumerate(cat_props, 1):
        pid = p["id"]
        items.append({
            "@type": "ListItem",
            "position": idx,
            "url": f"{SITE_URL}props/{pid}/",
            "name": f"{p['name_ja']} ({p['name_en']})",
            "item": {
                "@type": "3DModel",
                "@id": f"{SITE_URL}props/{pid}/#model",
                "name": p["name_ja"],
                "alternateName": p["name_en"],
                "description": p.get("description_ja") or p.get("description_en") or "",
                "url": f"{SITE_URL}props/{pid}/",
                "image": preview_url(p),
                "license": CC0_URL,
                "isAccessibleForFree": True,
            },
        })

    ds_node: dict[str, object] = {
        "@type": "Dataset",
        "@id": f"{cat_url}#dataset",
        "name": f"{cat['name_ja']}（{cat['name_en']}）CC0 3Dモデルパック（全{cat['count']}点）",
        "description": f"商用利用可・クレジット表記不要の完全CC0 1.0「{cat['name_ja']}（{cat['name_en']}）」3Dモデル全{cat['count']}点パック。実寸メートル設計・底面原点・PBRテクスチャ・FBX / GLB / UnityPackage同梱。",
        "url": cat_url,
        "image": f"{SITE_URL}og/categories/{cid}.png",
        "license": CC0_URL,
        "isAccessibleForFree": True,
        "inLanguage": ["ja", "en"],
        "creator": {"@type": "Person", "name": "nayuengin", "url": AUTHOR_URL},
        "isPartOf": {"@id": f"{SITE_URL}#catalog-data"},
    }
    if cat.get("pack_zip_file"):
        ds_node["distribution"] = [
            {
                "@type": "DataDownload",
                "name": f"cc0-props-{cid}.zip",
                "encodingFormat": "application/zip",
                "contentUrl": resolve_public_url(cat["pack_zip_file"]),
                "contentSize": str(cat.get("pack_zip_bytes", "")),
            }
        ]

    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "BreadcrumbList",
                "@id": f"{cat_url}#breadcrumb",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "CC0 PROPS", "item": SITE_URL},
                    {"@type": "ListItem", "position": 2, "name": f"{cat['name_ja']} ({cat['name_en']})", "item": cat_url},
                ],
            },
            {
                "@type": "CollectionPage",
                "@id": cat_url,
                "url": cat_url,
                "name": f"{cat['name_ja']}（{cat['name_en']}）の無料CC0 3Dモデル一覧（全{cat['count']}点） | CC0 PROPS",
                "isPartOf": {"@id": f"{SITE_URL}#website"},
                "about": {"@id": f"{cat_url}#dataset"},
                "mainEntity": {
                    "@type": "ItemList",
                    "numberOfItems": len(cat_props),
                    "itemListElement": items,
                },
            },
            ds_node,
        ],
    }


def build_prop_json_ld(prop: dict, cat: dict) -> dict:
    pid = prop["id"]
    cid = cat["id"]
    prop_url = f"{SITE_URL}props/{pid}/"
    w, d, h = prop["dimensions_m"]

    encodings: list[dict[str, object]] = [
        {
            "@type": "MediaObject",
            "name": f"{pid}.zip (All-in-One Bundle)",
            "encodingFormat": "application/zip",
            "contentUrl": resolve_public_url(prop.get("bundle_zip_url") or f"downloads/props/{pid}.zip"),
            "contentSize": str(prop.get("bundle_zip_bytes", "")),
        }
    ]
    fmt_mimes = [
        ("glb", "model/gltf-binary"),
        ("fbx", "application/octet-stream"),
        ("unitypackage", "application/gzip"),
    ]
    for fkey, mime in fmt_mimes:
        finfo = prop.get("files", {}).get(fkey)
        if finfo:
            encodings.append({
                "@type": "MediaObject",
                "name": finfo["file"],
                "encodingFormat": mime,
                "contentUrl": resolve_public_url(finfo.get("url") or f"assets/props/{pid}/{finfo['file']}"),
                "contentSize": str(finfo.get("bytes", "")),
            })

    images = [preview_url(prop, pk) for pk in prop.get("previews", ["hero"])]

    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "BreadcrumbList",
                "@id": f"{prop_url}#breadcrumb",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "CC0 PROPS", "item": SITE_URL},
                    {"@type": "ListItem", "position": 2, "name": f"{cat['name_ja']} ({cat['name_en']})", "item": f"{SITE_URL}category/{cid}/"},
                    {"@type": "ListItem", "position": 3, "name": f"{prop['name_ja']} ({prop['name_en']})", "item": prop_url},
                ],
            },
            {
                "@type": "3DModel",
                "@id": f"{prop_url}#model",
                "url": prop_url,
                "name": prop["name_ja"],
                "alternateName": prop["name_en"],
                "description": f"{prop.get('description_ja', '')} {prop.get('description_en', '')}".strip(),
                "image": images,
                "license": CC0_URL,
                "acquireLicensePage": f"{SITE_URL}#license",
                "isAccessibleForFree": True,
                "inLanguage": ["ja", "en"],
                "creator": {"@type": "Person", "name": "nayuengin", "url": AUTHOR_URL},
                "category": f"{cat['name_ja']} / {cat['name_en']}",
                "keywords": prop.get("tags", []),
                "width": {"@type": "QuantitativeValue", "value": round(w, 4), "unitCode": "MTR"},
                "depth": {"@type": "QuantitativeValue", "value": round(d, 4), "unitCode": "MTR"},
                "height": {"@type": "QuantitativeValue", "value": round(h, 4), "unitCode": "MTR"},
                "additionalProperty": [
                    {"@type": "PropertyValue", "name": "Triangles (LOD0)", "value": prop["triangles"]},
                    {"@type": "PropertyValue", "name": "Triangles (LOD1)", "value": prop.get("lod1_triangles", 0)},
                    {"@type": "PropertyValue", "name": "Collider Triangles", "value": prop.get("collider_triangles", 0)},
                    {"@type": "PropertyValue", "name": "PBR Texture Resolution", "value": f"{prop.get('texture_resolution', 1024)}px"},
                    {"@type": "PropertyValue", "name": "Origin Pivot", "value": "Bottom-center (0, 0, 0), Y-up, +Z forward"},
                ],
                "encoding": encodings,
                "isPartOf": {"@id": f"{SITE_URL}category/{cid}/#dataset"},
            },
        ],
    }


# ---------------- STATIC HTML RENDERING HELPERS ----------------
FEATURED_ORDER = [
    "oak-cafe-chair",
    "brass-bankers-lamp",
    "stone-toro-lantern",
    "strawberry-shortcake-slice",
    "retro-crt-monitor",
    "vintage-globe-brass",
    "iron-bound-treasure-chest",
    "paper-chochin-lantern",
    "beach-parasol-striped",
    "spellbook-lectern",
    "espresso-machine-compact",
    "pour-over-kettle-copper",
]


def sorted_curated_props(props: list[dict]) -> list[dict]:
    rank = {pid: idx for idx, pid in enumerate(FEATURED_ORDER)}
    return sorted(props, key=lambda p: rank.get(p["id"], len(FEATURED_ORDER)))


def render_prop_card_html(prop: dict, cat_map: dict[str, dict], interactive_modal: bool = False) -> str:
    pid = prop["id"]
    cat = cat_map.get(prop["category"], {"name_ja": prop["category"], "name_en": prop["category"]})
    hero_src = preview_url(prop)
    previews = prop.get("previews", [])
    alt_key = "closeup" if "closeup" in previews else ("side" if "side" in previews else "")
    alt_src = preview_url(prop, alt_key) if alt_key else ""
    zip_href = resolve_base_href(prop.get("bundle_zip_url") or f"downloads/props/{pid}.zip")
    zip_size = fmt_bytes(prop.get("bundle_zip_bytes"))
    prop_href = f"{BASE_PATH}props/{pid}/"
    img_alt = f"{prop['name_ja']}（{prop['name_en']}）— {cat['name_ja']}のCC0 3Dモデル（{prop['triangles']:,} tris）"

    open_attr = f' data-open="{esc(pid)}"' if interactive_modal else ""
    link_open_attr = f' data-open-link="{esc(pid)}"' if interactive_modal else ""
    unity_badge = '<span class="micro-tag">UNITY</span>' if "unitypackage" in prop.get("formats", []) else ""
    alt_img_html = (
        f'<img class="img-alt" src="{esc(alt_src)}" alt="" aria-hidden="true" loading="lazy" decoding="async" width="480" height="360" />'
        if alt_src
        else ""
    )
    quick_ctrl = (
        f'<button type="button" class="quick-btn" data-open="{esc(pid)}" aria-label="3Dプレビュー: {esc(prop["name_ja"])}">3D</button>'
        if interactive_modal
        else f'<a class="quick-btn" href="{esc(prop_href)}" aria-label="3Dプレビューと詳細: {esc(prop["name_ja"])}">3D</a>'
    )
    media_open_tag = (
        f'<figure class="card-media"{open_attr}>'
        if interactive_modal
        else f'<figure class="card-media"><a class="card-media-link" href="{esc(prop_href)}" tabindex="-1" aria-hidden="true">'
    )
    media_close_img = "" if interactive_modal else "</a>"

    return f"""<article class="prop-card">
  {media_open_tag}
    <img src="{esc(hero_src)}" alt="{esc(img_alt)}" loading="lazy" decoding="async" width="480" height="360" />
    {alt_img_html}{media_close_img}
    <div class="card-badges">
      <span class="micro-tag">CC0</span>
      {unity_badge}
    </div>
    <div class="card-quick">
      {quick_ctrl}
    </div>
  </figure>
  <div class="card-info">
    <h3 class="card-heading"><a class="card-title-btn" href="{esc(prop_href)}"{link_open_attr}>{esc(prop["name_ja"])}</a></h3>
    <div class="card-sub">{esc(prop["name_en"])} · <a class="card-cat" href="{esc(BASE_PATH)}category/{esc(prop['category'])}/">{esc(cat["name_ja"])}</a></div>
    <div class="card-specs mono">
      <div class="card-metrics-pair">
        <span>{prop["triangles"]:,} tris</span>
        <span>{esc(fmt_dims(prop["dimensions_m"]))}</span>
      </div>
      <a class="quick-btn card-zip-btn" href="{esc(zip_href)}" download="{esc(pid)}.zip" aria-label="ZIP{f' {esc(zip_size)}' if zip_size else ''} ダウンロード: {esc(prop['name_ja'])}">ZIP{f' {esc(zip_size)}' if zip_size else ''}</a>
    </div>
  </div>
</article>"""


def render_pack_card_html(cat: dict, cat_props: list[dict]) -> str:
    cid = cat["id"]
    thumbs = "".join(
        f'<img src="{esc(preview_url(p))}" alt="" loading="lazy" decoding="async" width="120" height="90" />'
        for p in cat_props[:4]
    )
    pack_href = resolve_base_href(cat["pack_zip_file"])
    pack_size = fmt_bytes(cat.get("pack_zip_bytes"))
    return f"""<article class="pack-card">
  <div class="pack-card-top">
    <div>
      <h3><a class="pack-title-link" href="{esc(BASE_PATH)}category/{esc(cid)}/">{esc(cat["name_ja"])}</a></h3>
      <div class="pack-meta">{esc(cat["name_en"])}</div>
    </div>
    <span class="mono pack-meta">{cat["count"]} 点</span>
  </div>
  <div class="pack-thumbs" aria-hidden="true">{thumbs}</div>
  <a class="pack-dl-btn" href="{esc(pack_href)}" download="cc0-props-{esc(cid)}.zip" aria-label="パックZIPをダウンロード ({esc(pack_size)}) — {esc(cat['name_ja'])}">
    <span>パックZIPをダウンロード</span>
    <span class="mono">{esc(pack_size)}</span>
  </a>
</article>"""


def render_common_head(
    *,
    title: str,
    description: str,
    canonical_url: str,
    og_title: str,
    og_description: str,
    og_image_url: str,
    og_image_alt: str,
    json_ld: dict,
    asset_tags: str,
    preload_hero_href: str = "",
) -> str:
    preload_tag = (
        f'\n    <link rel="preload" as="image" href="{esc(preload_hero_href)}" fetchpriority="high" />'
        if preload_hero_href
        else ""
    )
    return f"""<!doctype html>
<html lang="ja">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <meta name="color-scheme" content="light dark" />
    <script>
      try {{
        var s = localStorage.getItem('cc0-color-scheme');
        if (s === 'light' || s === 'dark') {{
          document.querySelector('meta[name="color-scheme"]').content = s;
        }}
      }} catch (_) {{}}
    </script>
    <title>{esc(title)}</title>
    <meta name="description" content="{esc(description)}" />
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" />
    <meta name="author" content="nayuengin" />
    <link rel="canonical" href="{esc(canonical_url)}" />
    <link rel="sitemap" type="application/xml" title="Sitemap" href="{esc(SITE_URL)}sitemap.xml" />
    <link rel="alternate" type="text/markdown" title="LLMs.txt (AI-readable catalog)" href="{esc(SITE_URL)}llms.txt" />
    <meta property="og:type" content="website" />
    <meta property="og:site_name" content="CC0 PROPS" />
    <meta property="og:locale" content="ja_JP" />
    <meta property="og:locale:alternate" content="en_US" />
    <meta property="og:title" content="{esc(og_title)}" />
    <meta property="og:description" content="{esc(og_description)}" />
    <meta property="og:url" content="{esc(canonical_url)}" />
    <meta property="og:image" content="{esc(og_image_url)}" />
    <meta property="og:image:secure_url" content="{esc(og_image_url)}" />
    <meta property="og:image:type" content="image/png" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta property="og:image:alt" content="{esc(og_image_alt)}" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{esc(og_title)}" />
    <meta name="twitter:description" content="{esc(og_description)}" />
    <meta name="twitter:image" content="{esc(og_image_url)}" />
    <meta name="twitter:image:alt" content="{esc(og_image_alt)}" />
    <link
      rel="icon"
      type="image/svg+xml"
      href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='12' fill='%23141311'/%3E%3Cpath d='M32 10 52 21.5v21L32 54 12 42.5v-21L32 10Z' fill='none' stroke='%23F5F3EE' stroke-width='3'/%3E%3Cpath d='M32 10v22m0 0 20-10.5M32 32 12 21.5' stroke='%23E5461F' stroke-width='3'/%3E%3C/svg%3E"
    />{preload_tag}
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700;800&family=JetBrains+Mono:wght@400;500;600&family=Noto+Sans+JP:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap"
      rel="stylesheet"
    />
    {json_ld_script(json_ld)}
    {asset_tags}
  </head>"""


def render_common_header() -> str:
    return f"""    <header class="site-header">
      <div class="container header-inner">
        <a href="{esc(BASE_PATH)}" class="brand" aria-label="CC0 PROPS Home">
          <span class="brand-mark" aria-hidden="true">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
              <path d="M12 2.5 20.5 7.25v9.5L12 21.5 3.5 16.75v-9.5L12 2.5Z" stroke="currentColor" stroke-width="1.8" />
              <path d="M12 12 20.5 7.25M12 12 3.5 7.25M12 12v9.5" stroke="var(--accent)" stroke-width="1.8" />
            </svg>
          </span>
          <span class="brand-word">CC0 PROPS</span>
          <span class="brand-tag">PUBLIC DOMAIN ARCHIVE</span>
        </a>

        <nav class="header-nav" aria-label="Primary">
          <a href="{esc(BASE_PATH)}#catalog" data-i18n="navCatalog">カタログ</a>
          <a href="{esc(BASE_PATH)}#packs" data-i18n="navPacks">カテゴリパック</a>
          <a href="{esc(BASE_PATH)}#unity-guide" data-i18n="navUnity">Unity 導入</a>
          <a href="{esc(BASE_PATH)}#license" data-i18n="navLicense">CC0ライセンス</a>
          <a href="{esc(BASE_PATH)}#faq" data-i18n="navFaq">FAQ</a>
        </nav>

        <div class="header-actions">
          <button type="button" id="langToggle" class="icon-pill" aria-label="Toggle language">
            <span class="mono" id="langLabel">EN</span>
          </button>
          <button type="button" id="themeToggle" class="icon-pill" aria-label="Toggle color scheme">
            <svg class="icon-sun" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">
              <circle cx="12" cy="12" r="4" />
              <path d="M12 2v2m0 16v2M4.93 4.93l1.41 1.41m11.32 11.32 1.41 1.41M2 12h2m16 0h2M4.93 19.07l1.41-1.41m11.32-11.32 1.41-1.41" />
            </svg>
            <svg class="icon-moon" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">
              <path d="M21 12.79A9 9 0 1 1 11.21 3a7 7 0 0 0 9.79 9.79Z" />
            </svg>
          </button>
          <a
            href="{esc(REPO_URL)}"
            target="_blank"
            rel="noopener noreferrer"
            class="icon-pill"
            aria-label="GitHub Repository"
          >
            <svg width="17" height="17" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
              <path
                d="M12 .5C5.65.5.5 5.65.5 12a11.5 11.5 0 0 0 7.86 10.92c.58.1.79-.25.79-.55v-2.16c-3.2.7-3.87-1.36-3.87-1.36-.52-1.33-1.28-1.69-1.28-1.69-1.05-.72.08-.7.08-.7 1.16.08 1.77 1.2 1.77 1.2 1.03 1.76 2.7 1.25 3.36.96.1-.75.4-1.25.73-1.54-2.55-.29-5.24-1.28-5.24-5.68 0-1.26.45-2.29 1.19-3.1-.12-.29-.52-1.46.11-3.05 0 0 .97-.31 3.17 1.18a11 11 0 0 1 5.77 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.59.23 2.76.11 3.05.74.81 1.19 1.84 1.19 3.1 0 4.41-2.69 5.38-5.26 5.67.42.36.78 1.06.78 2.13v3.16c0 .31.21.66.8.55A11.5 11.5 0 0 0 23.5 12C23.5 5.65 18.35.5 12 .5Z"
              />
            </svg>
          </a>
        </div>
      </div>
    </header>"""


def render_common_footer() -> str:
    return f"""    <footer class="site-footer">
      <div class="container footer-inner">
        <p class="mono">CC0 PROPS LIBRARY — curated by <a href="{esc(AUTHOR_URL)}" target="_blank" rel="noopener noreferrer">nayuengin</a> · ALL ASSETS CC0 1.0 PUBLIC DOMAIN</p>
        <nav class="footer-links mono" aria-label="Machine-readable resources">
          <a href="{esc(BASE_PATH)}llms.txt">llms.txt</a>
          <a href="{esc(BASE_PATH)}llms-full.txt">llms-full.txt</a>
          <a href="{esc(BASE_PATH)}data/catalog.json">catalog.json</a>
          <a href="{esc(BASE_PATH)}data/cc0-provenance.json">cc0-provenance.json</a>
          <a href="{esc(BASE_PATH)}sitemap.xml">sitemap.xml</a>
        </nav>
      </div>
    </footer>"""


def extract_vite_asset_tags(built_html: str) -> str:
    tags: list[str] = []
    for m in re.finditer(
        r'<script\b[^>]*\btype="module"[^>]*>\s*</script>|<link\b[^>]*\brel="(?:stylesheet|modulepreload)"[^>]*/?>',
        built_html,
    ):
        tags.append(m.group(0))
    if not any("<script" in t for t in tags) or not any('rel="stylesheet"' in t for t in tags):
        raise RuntimeError(f"Failed to extract both module script and stylesheet from detail.html: {tags!r}")
    return "\n    ".join(tags)


def build_category_page_html(cat: dict, cat_props: list[dict], all_cats: list[dict], cat_map: dict[str, dict], asset_tags: str) -> str:
    cid = cat["id"]
    count = cat["count"]
    pack_size = fmt_bytes(cat.get("pack_zip_bytes"))
    pack_href = resolve_base_href(cat["pack_zip_file"]) if cat.get("pack_zip_file") else ""

    title = f"{cat['name_ja']}（{cat['name_en']}）の無料CC0 3Dモデル一覧（全{count}点・商用利用可） | CC0 PROPS"
    sample_ja = "・".join(p["name_ja"] for p in cat_props[:4])
    desc = (
        f"完全CC0 1.0（クレジット表記不要・商用利用可）の「{cat['name_ja']}（{cat['name_en']}）」3Dモデル全{count}点（{sample_ja}など）。"
        f"実寸メートル設計・底面原点・Cyclesベイク済みPBRテクスチャ・FBX / GLB / Unity 2022.3 UnityPackage同梱。"
    )
    canonical = f"{SITE_URL}category/{cid}/"
    og_title = f"{cat['name_ja']}（{cat['name_en']}）— 完全CC0 3Dモデルパック（全{count}点） | CC0 PROPS"
    og_desc = f"商用利用可・クレジット不要のCC0 1.0「{cat['name_ja']}」3Dモデル全{count}点。実寸スケール・PBRベイク済み・FBX / GLB / UnityPackage対応。"
    og_img = f"{SITE_URL}og/categories/{cid}.png"
    og_alt = f"{cat['name_ja']}（{cat['name_en']}）カテゴリのCC0 3Dモデル一覧プレビューカード（全{count}点）"

    head = render_common_head(
        title=title,
        description=desc,
        canonical_url=canonical,
        og_title=og_title,
        og_description=og_desc,
        og_image_url=og_img,
        og_image_alt=og_alt,
        json_ld=build_category_json_ld(cat, cat_props),
        asset_tags=asset_tags,
    )

    cat_nav_links = [
        f'<a class="cat-pill" href="{esc(BASE_PATH)}#catalog"><span>すべて</span><span class="pill-count">{sum(c["count"] for c in all_cats)}</span></a>'
    ]
    for c in all_cats:
        if c["count"] <= 0:
            continue
        active = c["id"] == cid
        cls = "cat-pill is-active" if active else "cat-pill"
        curr = ' aria-current="page"' if active else ""
        cat_nav_links.append(
            f'<a class="{cls}" href="{esc(BASE_PATH)}category/{esc(c["id"])}/"{curr}>'
            f'<span>{esc(c["name_ja"])}</span><span class="pill-count">{c["count"]}</span></a>'
        )

    cards_html = "\n".join(render_prop_card_html(p, cat_map, interactive_modal=False) for p in sorted_curated_props(cat_props))
    min_tris = min(p["triangles"] for p in cat_props)
    max_tris = max(p["triangles"] for p in cat_props)
    pack_cta = (
        f'<a class="btn btn-primary" href="{esc(pack_href)}" download="cc0-props-{esc(cid)}.zip">'
        f'カテゴリ一括ZIPをダウンロード（{esc(pack_size)}）</a>'
        if pack_href
        else ""
    )

    return f"""{head}
  <body>
    <a class="skip-link" href="#category-models">モデル一覧へスキップ</a>
{render_common_header()}
    <main>
      <nav class="breadcrumb-bar" aria-label="パンくずリスト">
        <div class="container">
          <ol class="breadcrumb-list mono">
            <li><a href="{esc(BASE_PATH)}">CC0 PROPS</a></li>
            <li aria-current="page">{esc(cat["name_ja"])}（{esc(cat["name_en"])}）</li>
          </ol>
        </div>
      </nav>

      <section class="subpage-hero">
        <div class="container subpage-hero-inner">
          <div>
            <div class="eyebrow-row">
              <span class="badge-cc0">CC0 1.0 PUBLIC DOMAIN</span>
              <span class="eyebrow-meta mono">CATEGORY ARCHIVE · {count} MODELS</span>
            </div>
            <h1 class="subpage-title">{esc(cat["name_ja"])}のCC0 3Dモデル <span class="subpage-title-en">{esc(cat["name_en"])}</span></h1>
            <p class="hero-lead">
              商用利用可・クレジット表記不要・改変再配布自由の「{esc(cat["name_ja"])}（{esc(cat["name_en"])}）」カテゴリ収録モデル全{count}点（{min_tris:,}〜{max_tris:,} tris）。
              全点実寸メートル（1.0 m）・底面中心原点（0,0,0）・Cyclesベイク済みPBRテクスチャ・FBX / LOD1 / Collider / GLB / Unity 2022.3 UnityPackage を同梱しています。
            </p>
            <div class="hero-cta-row">
              {pack_cta}
              <a class="btn btn-secondary" href="{esc(BASE_PATH)}?category={esc(cid)}#catalog">インタラクティブ検索で絞り込む</a>
            </div>
          </div>
        </div>
      </section>

      <nav class="category-nav-band" aria-label="カテゴリ一覧">
        <div class="container">
          <div class="category-strip">
            {"".join(cat_nav_links)}
          </div>
        </div>
      </nav>

      <section id="category-models" class="catalog-section" aria-labelledby="catModelsHeading">
        <div class="container catalog-body">
          <div class="results-bar">
            <h2 id="catModelsHeading" class="catalog-inline-heading">{esc(cat["name_ja"])} 収録モデル一覧（全 {count} 点・CC0 1.0）</h2>
          </div>
          <div class="prop-grid">
            {cards_html}
          </div>
        </div>
      </section>

      <section class="license-section">
        <div class="container license-grid">
          <div class="license-main">
            <span class="section-kicker mono">CC0 1.0 UNIVERSAL — NO RIGHTS RESERVED</span>
            <h2>商用利用可・クレジット表記不要・完全CC0</h2>
            <p>
              「{esc(cat["name_ja"])}」カテゴリの全3Dモデル・PBRテクスチャ・Unity Prefabは <strong>CC0 1.0 Universal（パブリックドメイン提供）</strong> です。
              有料ゲーム、映像制作、建築ビジュアライゼーション、3Dアプリへの組み込み、改変・再配布までクレジット表記なしで自由にご利用いただけます。
            </p>
            <div class="license-links">
              <a href="{esc(CC0_DEED_JA)}" target="_blank" rel="noopener noreferrer" class="btn btn-secondary">CC0 1.0 公式解説（日本語）</a>
              <a href="{esc(BASE_PATH)}data/cc0-provenance.json" class="btn btn-secondary mono">cc0-provenance.json</a>
            </div>
          </div>
          <div class="license-checklist">
            <h3 class="mono">共通技術仕様</h3>
            <ul>
              <li>実寸メートル単位（1 unit = 1.0 m）・底面中心原点（0, 0, 0）</li>
              <li>Unity Y-up / +Z前方 FBX ＋ glTF 2.0 標準 GLB</li>
              <li>Cyclesベイク済みPBRマップ＋重複ゼロのUV2ライトマップ座標</li>
              <li>Unity 2022.3 設定済み Prefab（.unitypackage）同梱</li>
            </ul>
          </div>
        </div>
      </section>
    </main>
{render_common_footer()}
  </body>
</html>
"""


def build_prop_page_html(prop: dict, cat: dict, sibling_props: list[dict], cat_map: dict[str, dict], asset_tags: str) -> str:
    pid = prop["id"]
    cid = cat["id"]
    w, d, h = prop["dimensions_m"]
    dims_str = fmt_dims(prop["dimensions_m"])
    hero_href = preview_url(prop)
    glb_info = prop.get("files", {}).get("glb", {})
    glb_href = resolve_base_href(glb_info.get("url") or f"assets/props/{pid}/{pid}.glb")

    title = f"{prop['name_ja']}（{prop['name_en']}）— 無料CC0 3Dモデル（FBX / GLB / Unity） | CC0 PROPS"
    short_desc_ja = (prop.get("description_ja") or "").strip()
    desc = (
        f"{prop['name_ja']}（{prop['name_en']}）の完全CC0 1.0（商用利用可・クレジット表記不要）3Dモデル。"
        f"{prop['triangles']:,} tris・実寸 {dims_str}・底面中心原点・{prop.get('texture_resolution', 1024)}px PBRテクスチャ・FBX / GLB / UnityPackage同梱。"
        f"{short_desc_ja}"
    )[:260]
    canonical = f"{SITE_URL}props/{pid}/"
    og_title = f"{prop['name_ja']} ({prop['name_en']}) — CC0 1.0 3Dモデル | CC0 PROPS"
    og_desc = (
        f"商用利用可・クレジット不要の完全CC0 3Dモデル。{prop['triangles']:,} tris · {dims_str} · "
        f"FBX / GLB / {prop.get('texture_resolution', 1024)}px PBR / UnityPackage同梱。"
    )
    og_img = f"{SITE_URL}og/props/{pid}.png"
    og_alt = f"{prop['name_ja']}（{prop['name_en']}）CC0 3Dモデルのスタジオレンダーと技術仕様カード"

    head = render_common_head(
        title=title,
        description=desc,
        canonical_url=canonical,
        og_title=og_title,
        og_description=og_desc,
        og_image_url=og_img,
        og_image_alt=og_alt,
        json_ld=build_prop_json_ld(prop, cat),
        asset_tags=asset_tags,
        preload_hero_href=hero_href,
    )

    # Download buttons stack
    dl_buttons = [
        (
            "全同梱ZIPをダウンロード",
            resolve_base_href(prop.get("bundle_zip_url") or f"downloads/props/{pid}.zip"),
            f"{pid}.zip",
            fmt_bytes(prop.get("bundle_zip_bytes")),
            True,
        )
    ]
    for fkey, label in (
        ("unitypackage", "UnityPackage (.unitypackage)"),
        ("glb", "GLB (glTF 2.0 3D標準)"),
        ("fbx", "FBX メッシュ単体"),
    ):
        finfo = prop.get("files", {}).get(fkey)
        if finfo:
            dl_buttons.append((
                label,
                resolve_base_href(finfo.get("url") or f"assets/props/{pid}/{finfo['file']}"),
                finfo["file"],
                fmt_bytes(finfo.get("bytes")),
                False,
            ))

    dl_html = "\n".join(
        f'<a class="dl-btn{" is-primary" if is_pri else ""}" href="{esc(href)}" download="{esc(dl_name)}">'
        f'<span>{esc(lbl)}</span><span class="dl-size">{esc(sz)}</span></a>'
        for lbl, href, dl_name, sz, is_pri in dl_buttons
    )

    # Multi-angle studio gallery thumbnails & figures
    previews = prop.get("previews", ["hero"])
    thumbs_html = "\n".join(
        f'<button type="button" class="thumb-btn{" is-active" if idx == 0 else ""}" '
        f'data-gallery-src="{esc(preview_url(prop, pk))}" '
        f'data-gallery-alt="{esc(prop["name_ja"])}（{esc(prop["name_en"])}）— {esc(PREVIEW_LABELS_JA.get(pk, pk))}" '
        f'data-gallery-caption="{esc(pk.upper())} — {esc(PREVIEW_LABELS_JA.get(pk, pk))} / {esc(PREVIEW_LABELS_EN.get(pk, pk))}">'
        f'<img src="{esc(preview_url(prop, pk))}" '
        f'alt="{esc(prop["name_ja"])} {esc(PREVIEW_LABELS_JA.get(pk, pk))}" loading="lazy" decoding="async" width="120" height="90" /></button>'
        for idx, pk in enumerate(previews)
    )

    lod_str = f"{prop['lod1_triangles']:,} tris" if prop.get("has_lod1") else "—"
    spec_rows = [
        ("ポリゴン数 (LOD0)", f"{prop['triangles']:,} tris"),
        ("LOD1 / コライダー", f"{lod_str} / {prop.get('collider_triangles', 0):,} tris"),
        ("実寸 幅 × 奥行 × 高さ", f"{w:.3f} × {d:.3f} × {h:.3f} m ({dims_str})"),
        ("原点 / 座標系", "底面中心 (0,0,0) · Y-up / +Z前方"),
        ("PBRテクスチャ解像度", f"{prop.get('texture_resolution', 1024)}px Cycles PBR"),
        ("収録PBRマップ", ", ".join(prop.get("pbr_maps", []))),
        ("Unity 2022.3 対応", ".unitypackage (Prefab + LOD + Collider)"),
        ("ライセンス", "CC0 1.0 Public Domain（商用可・表記不要）"),
    ]
    specs_html = "\n".join(
        f'<div class="spec-row"><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>'
        for k, v in spec_rows
    )

    tags_html = "\n".join(
        f'<a class="tag-chip" href="{esc(BASE_PATH)}?q=%23{quote(tag, safe="")}#catalog">#{esc(tag)}</a>'
        for tag in prop.get("tags", [])
    )

    related = [p for p in sorted_curated_props(sibling_props) if p["id"] != pid][:4]
    related_html = "\n".join(render_prop_card_html(p, cat_map, interactive_modal=False) for p in related)
    related_section = (
        f"""      <section class="related-section" aria-labelledby="relatedHeading">
        <div class="container">
          <div class="section-head">
            <div>
              <span class="section-kicker mono">MORE IN {esc(cat["name_en"].upper())}</span>
              <h2 id="relatedHeading">同じ「{esc(cat["name_ja"])}」カテゴリのCC0 3Dモデル</h2>
            </div>
            <a class="btn btn-secondary" href="{esc(BASE_PATH)}category/{esc(cid)}/">{esc(cat["name_ja"])}の全 {cat["count"]} 点を見る →</a>
          </div>
          <div class="prop-grid">
            {related_html}
          </div>
        </div>
      </section>"""
        if related
        else ""
    )

    first_pk = previews[0] if previews else "hero"
    first_alt = f"{prop['name_ja']}（{prop['name_en']}）— {PREVIEW_LABELS_JA.get(first_pk, first_pk)}"
    first_cap = f"{first_pk.upper()} — {PREVIEW_LABELS_JA.get(first_pk, first_pk)} / {PREVIEW_LABELS_EN.get(first_pk, first_pk)}"

    return f"""{head}
  <body>
    <a class="skip-link" href="#prop-main">モデル詳細へスキップ</a>
{render_common_header()}
    <main id="prop-main">
      <nav class="breadcrumb-bar" aria-label="パンくずリスト">
        <div class="container">
          <ol class="breadcrumb-list mono">
            <li><a href="{esc(BASE_PATH)}">CC0 PROPS</a></li>
            <li><a href="{esc(BASE_PATH)}category/{esc(cid)}/">{esc(cat["name_ja"])}（{esc(cat["name_en"])}）</a></li>
            <li aria-current="page">{esc(prop["name_ja"])}</li>
          </ol>
        </div>
      </nav>

      <article class="prop-detail-section" data-prop-detail="{esc(pid)}" data-glb-url="{esc(glb_href)}" data-tris="{prop['triangles']}" data-dims="{esc(dims_str)}">
        <div class="container">
          <header class="prop-detail-header">
            <div class="prop-detail-heading">
              <div class="eyebrow-row">
                <span class="badge-cc0">CC0 1.0 PUBLIC DOMAIN</span>
                <a class="detail-cat-link mono" href="{esc(BASE_PATH)}category/{esc(cid)}/">{esc(cat["name_ja"])} · {esc(cat["name_en"])}</a>
              </div>
              <h1 class="prop-detail-title">{esc(prop["name_ja"])} <span class="prop-detail-en" lang="en">{esc(prop["name_en"])}</span></h1>
            </div>
            <div class="prop-detail-actions">
              <button type="button" id="detailShareBtn" class="btn btn-secondary" data-share-url="{esc(canonical)}">リンクをコピー</button>
              <a class="btn btn-secondary" href="{esc(BASE_PATH)}#catalog">カタログ一覧へ</a>
            </div>
          </header>

          <div class="prop-detail-grid">
            <div class="detail-visual-card">
              <div class="visual-toolbar">
                <div class="stage-mode-group" role="tablist" aria-label="プレビュー表示切替">
                  <button type="button" class="stage-chip is-active" id="detailTab3d" role="tab" aria-selected="true" aria-controls="detail3dPane">3D VIEWER</button>
                  <button type="button" class="stage-chip" id="detailTabGallery" role="tab" aria-selected="false" aria-controls="detailGalleryPane">STUDIO RENDERS ({len(previews)})</button>
                </div>
                <div class="dlg-controls-wrap" id="detail3dControls">
                  <div class="stage-mode-group" role="group" aria-label="シェーディング切替">
                    <button type="button" class="stage-chip is-active" data-detail-mode="pbr" aria-pressed="true">PBR</button>
                    <button type="button" class="stage-chip" data-detail-mode="clay" aria-pressed="false">CLAY</button>
                    <button type="button" class="stage-chip" data-detail-mode="wire" aria-pressed="false">WIRE</button>
                  </div>
                  <div class="stage-mode-group" role="group" aria-label="グリッドとカメラリセット">
                    <button type="button" class="stage-chip is-active" id="detailGridBtn" aria-pressed="true">GRID</button>
                    <button type="button" class="stage-chip" id="detailResetCamBtn">RESET</button>
                  </div>
                </div>
              </div>

              <figure class="detail-stage" id="detail3dPane" role="tabpanel" aria-labelledby="detailTab3d">
                <img id="detailStill" class="hero-fallback-img" src="{esc(hero_href)}" alt="{esc(first_alt)}" fetchpriority="high" width="960" height="720" />
                <canvas id="detailCanvas" class="dlg-canvas" aria-label="{esc(prop['name_ja'])} インタラクティブ3Dプレビュー"></canvas>
                <figcaption class="viewer-status mono" id="detailViewerStatus">{prop['triangles']:,} tris · {esc(dims_str)} · 3Dモデルを読み込み中...</figcaption>
              </figure>

              <div class="dialog-gallery-pane" id="detailGalleryPane" role="tabpanel" aria-labelledby="detailTabGallery" hidden>
                <figure class="gallery-figure">
                  <div class="gallery-main-wrap">
                    <img id="detailMainImg" src="{esc(hero_href)}" alt="{esc(first_alt)}" width="960" height="720" />
                  </div>
                  <figcaption class="gallery-caption mono" id="detailGalleryCaption">{esc(first_cap)}</figcaption>
                </figure>
                <div class="gallery-thumbs" id="detailThumbs">{thumbs_html}</div>
              </div>
            </div>

            <div class="detail-sidebar-card">
              <div class="detail-descriptions">
                <p class="dialog-desc">{esc(prop.get("description_ja", ""))}</p>
                <p class="dialog-desc detail-desc-en" lang="en">{esc(prop.get("description_en", ""))}</p>
              </div>

              <div class="cc0-grant-box">
                <strong>CC0 1.0 Public Domain</strong>
                <span>商用利用可・クレジット表記不要・改変および再配布自由</span>
              </div>

              <div class="download-stack">
                {dl_html}
              </div>

              <section class="spec-panel" aria-labelledby="detailSpecHeading">
                <h2 id="detailSpecHeading" class="mono spec-panel-heading">TECHNICAL SPECIFICATIONS</h2>
                <dl class="spec-list">
                  {specs_html}
                </dl>
                <p class="provenance-note mono">
                  来歴証明: <a href="{esc(BASE_PATH)}data/cc0-provenance.json">cc0-provenance.json</a>（100%オリジナル Blender 4.5 手続き造形＋Cycles PBRベイク）
                </p>
              </section>

              <nav class="dialog-tags" aria-label="関連タグ">
                {tags_html}
              </nav>
            </div>
          </div>
        </div>
      </article>

{related_section}
    </main>
{render_common_footer()}
  </body>
</html>
"""


def replace_element_inner_by_id(doc: str, elem_id: str, new_inner: str) -> str:
    pat = re.compile(rf'(<([a-zA-Z0-9]+)\b[^>]*\bid="{re.escape(elem_id)}"[^>]*>)(.*?)(</\2>)', re.DOTALL)
    m = pat.search(doc)
    if not m:
        raise RuntimeError(f"Element #{elem_id} not found in built index.html")
    return doc[: m.start()] + m.group(1) + new_inner + m.group(4) + doc[m.end() :]


def postbuild_static_pages(catalog: dict) -> None:
    idx_path = DIST_DIR / "index.html"
    detail_tpl_path = DIST_DIR / "detail.html"
    if not idx_path.is_file() or not detail_tpl_path.is_file():
        raise RuntimeError("site/dist/index.html or site/dist/detail.html missing; run `vite build` first.")

    cats = [c for c in catalog["categories"] if c["count"] > 0]
    cat_map = {c["id"]: c for c in cats}
    by_cat: dict[str, list[dict]] = {c["id"]: [] for c in cats}
    for p in catalog["props"]:
        by_cat.setdefault(p["category"], []).append(p)

    # 1. Pre-render dist/index.html with all cards, category pills, pack cards, counts, and full JSON-LD
    doc = idx_path.read_text(encoding="utf-8")
    doc = doc.replace("{{total_props}}", str(catalog["total_props"])).replace("{{total_categories}}", str(len(cats)))
    curated = sorted_curated_props(catalog["props"])

    pills_html = [
        f'<button type="button" class="cat-pill is-active" aria-pressed="true"><span>すべて</span><span class="pill-count">{catalog["total_props"]}</span></button>'
    ]
    for c in cats:
        pills_html.append(
            f'<button type="button" class="cat-pill" aria-pressed="false"><span>{esc(c["name_ja"])}</span><span class="pill-count">{c["count"]}</span></button>'
        )

    cards_html = "\n".join(render_prop_card_html(p, cat_map, interactive_modal=True) for p in curated)
    packs_html = "\n".join(render_pack_card_html(c, by_cat.get(c["id"], [])) for c in cats if c.get("pack_zip_file"))

    doc = replace_element_inner_by_id(doc, "categoryStrip", "\n".join(pills_html))
    doc = replace_element_inner_by_id(doc, "propGrid", "\n" + cards_html + "\n")
    doc = replace_element_inner_by_id(doc, "packsGrid", "\n" + packs_html + "\n")

    # Replace placeholder JSON-LD block in index.html with full DataCatalog + FAQPage JSON-LD
    root_ld = json_ld_script(build_root_json_ld(catalog))
    if 'id="rootJsonLd"' in doc:
        doc = re.sub(
            r'<script type="application/ld\+json" id="rootJsonLd">.*?</script>',
            lambda _: root_ld,
            doc,
            count=1,
            flags=re.DOTALL,
        )
    else:
        doc = doc.replace("</head>", f"    {root_ld}\n  </head>", 1)

    idx_path.write_text(doc, encoding="utf-8")

    # 2. Extract compiled Vite CSS & detail JS tags and emit category and prop pages
    detail_asset_tags = extract_vite_asset_tags(detail_tpl_path.read_text(encoding="utf-8"))
    for c in cats:
        cdir = DIST_DIR / "category" / c["id"]
        cdir.mkdir(parents=True, exist_ok=True)
        (cdir / "index.html").write_text(
            build_category_page_html(c, by_cat.get(c["id"], []), cats, cat_map, detail_asset_tags),
            encoding="utf-8",
        )

    for p in catalog["props"]:
        pdir = DIST_DIR / "props" / p["id"]
        pdir.mkdir(parents=True, exist_ok=True)
        cat = cat_map[p["category"]]
        (pdir / "index.html").write_text(
            build_prop_page_html(p, cat, by_cat.get(p["category"], []), cat_map, detail_asset_tags),
            encoding="utf-8",
        )

    # Remove build-only detail template HTML
    detail_tpl_path.unlink(missing_ok=True)

    # 3. Built output hygiene gate (scan every generated HTML/XML/TXT in site/dist using check_leaks patterns)
    import sys

    if str(REPO_ROOT) not in sys.path:
        sys.path.insert(0, str(REPO_ROOT))
    from pipeline.check_leaks import FORBIDDEN_PATTERNS, FORBIDDEN_PLATFORM_PATTERNS

    pass_label_pat = re.compile("\u5408\u683c")
    forbidden = (
        [pat for pat, _ in FORBIDDEN_PATTERNS]
        + [pat for pat, _ in FORBIDDEN_PLATFORM_PATTERNS]
        + [pass_label_pat, re.compile(r"claude-opus", re.I)]
    )
    scanned = 0
    for f in DIST_DIR.rglob("*"):
        if not f.is_file() or f.suffix.lower() not in {".html", ".xml", ".txt"}:
            continue
        if f.name in {"README_Unity.txt", "review.md"}:
            continue
        txt = f.read_text(encoding="utf-8", errors="ignore")
        scanned += 1
        for pat in forbidden:
            m = pat.search(txt)
            if m:
                raise RuntimeError(f"Forbidden pattern {pat.pattern!r} found in built {f.relative_to(DIST_DIR)}: {m.group(0)!r}")

    print(
        f"Postbuild SSG complete: 1 root + {len(cats)} category pages + {len(catalog['props'])} prop pages "
        f"({scanned} built text files hygiene-verified, 0 forbidden hits)."
    )


def run_prebuild(catalog: dict) -> None:
    PUBLIC_DIR.mkdir(parents=True, exist_ok=True)
    fonts = FontPack()

    cats = [c for c in catalog["categories"] if c["count"] > 0]
    cat_map = {c["id"]: c for c in cats}
    by_cat: dict[str, list[dict]] = {c["id"]: [] for c in cats}
    for p in catalog["props"]:
        by_cat.setdefault(p["category"], []).append(p)

    compose_root_ogp(catalog, fonts, PUBLIC_DIR / "og.png")
    for c in cats:
        compose_category_ogp(c, sorted_curated_props(by_cat.get(c["id"], [])), fonts, PUBLIC_DIR / "og" / "categories" / f"{c['id']}.png")
    for p in catalog["props"]:
        compose_prop_ogp(p, cat_map, fonts, PUBLIC_DIR / "og" / "props" / f"{p['id']}.png")

    generate_robots_txt(PUBLIC_DIR / "robots.txt")
    generate_sitemap_xml(catalog, PUBLIC_DIR / "sitemap.xml")
    generate_llms_files(catalog, PUBLIC_DIR / "llms.txt", PUBLIC_DIR / "llms-full.txt")

    og_files = [PUBLIC_DIR / "og.png"] + list((PUBLIC_DIR / "og").rglob("*.png"))
    og_bytes = sum(f.stat().st_size for f in og_files if f.is_file())
    print(
        f"Prebuild SEO & OGP complete: {len(og_files)} OGP PNGs ({og_bytes / 1e6:.2f} MB), "
        f"robots.txt, sitemap.xml ({1 + len(cats) + len(catalog['props'])} URLs), llms.txt, llms-full.txt."
    )


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--prebuild", action="store_true", help="Generate OGP cards, robots.txt, sitemap.xml, llms.txt, llms-full.txt into site/public")
    ap.add_argument("--postbuild", action="store_true", help="Pre-render dist/index.html and emit static category & prop pages into site/dist")
    args = ap.parse_args()

    if not CATALOG_JSON.is_file():
        raise SystemExit("site/src/data/catalog.json not found.")
    catalog = json.loads(CATALOG_JSON.read_text(encoding="utf-8"))

    if not args.prebuild and not args.postbuild:
        run_prebuild(catalog)
    else:
        if args.prebuild:
            run_prebuild(catalog)
        if args.postbuild:
            postbuild_static_pages(catalog)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
