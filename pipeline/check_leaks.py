#!/usr/bin/env python3
"""Scan all tracked/candidate public repository files for identity, hostname, or path leaks."""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Forbidden patterns (never allowed in public repo)
FORBIDDEN_PATTERNS = [
    (re.compile(r"\bniaka3dayo\b", re.IGNORECASE), "forbidden alternate handle"),
    (re.compile(r"\bniaka\b", re.IGNORECASE), "forbidden alternate brand"),
    (re.compile(r"\b2aka\.io\b", re.IGNORECASE), "forbidden alternate domain"),
    (re.compile(r"\bmy-desk\b", re.IGNORECASE), "forbidden PC hostname"),
    (re.compile(r"\bnucbox\b", re.IGNORECASE), "forbidden mini-PC hostname"),
    (re.compile(r"\bm-notepc\b", re.IGNORECASE), "forbidden laptop hostname"),
    (re.compile(r"[A-Za-z]:[/\\]Users[/\\][^/\\\s\"']+"), "Windows personal user path"),
    (re.compile(r"/home/[a-zA-Z0-9_-]+/"), "Linux personal home path"),
    (re.compile(r"\bnayue\b", re.IGNORECASE), "Windows personal username"),
    (re.compile(r"Co-Authored-By:", re.IGNORECASE), "AI/co-author attribution"),
    (re.compile(r"Generated-by:", re.IGNORECASE), "AI attribution"),
]

# Forbidden VRChat/platform-specific branding in public deliverables, site, README, scripts, and package docs
FORBIDDEN_PLATFORM_PATTERNS = [
    (re.compile(r"vrchat", re.IGNORECASE), "forbidden VRChat wording"),
    (re.compile(r"\bvrc\b", re.IGNORECASE), "forbidden VRC wording"),
    (re.compile(r"creator\s*companion", re.IGNORECASE), "forbidden Creator Companion wording"),
    (re.compile(r"\bliltoon\b", re.IGNORECASE), "forbidden lilToon wording"),
    (re.compile(r"\bfilamented\b", re.IGNORECASE), "forbidden Filamented wording"),
    (re.compile(r"ワールド"), "forbidden VRChat-world wording"),
]
PLATFORM_CHECK_PREFIXES = (
    "site/",
    "README.md",
    "assets/props/",
    "scripts/props/",
    "pipeline/build_prop.py",
    "pipeline/prompts.py",
    "pipeline/generate_seo_and_ogp.py",
)

TEXT_EXTS = {
    ".py", ".md", ".txt", ".json", ".js", ".mjs", ".ts", ".tsx", ".jsx",
    ".css", ".html", ".yml", ".yaml", ".toml", ".sh", ".cs", ".svg", ".astro", ".xml",
}


def get_files_to_scan() -> list[Path]:
    res = subprocess.run(
        ["git", "-c", "core.quotepath=false", "ls-files", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    files = []
    for rel in res.stdout.splitlines():
        if not rel.strip():
            continue
        p = ROOT / rel
        if not p.is_file():
            continue
        if p.resolve() == Path(__file__).resolve():
            continue
        if p.suffix.lower() in TEXT_EXTS or p.name in {"LICENSE", "README"}:
            files.append(p)
    return files


def main() -> int:
    hits: list[str] = []
    for path in get_files_to_scan():
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        rel = path.relative_to(ROOT).as_posix()
        check_platform = (
            rel in PLATFORM_CHECK_PREFIXES
            or any(rel.startswith(pfx) for pfx in PLATFORM_CHECK_PREFIXES if pfx.endswith("/"))
        ) and not rel.startswith("site/src/data/catalog.json")
        check_site_pass = (
            rel.startswith("site/") and not rel.startswith("site/src/data/catalog.json")
        ) or rel == "pipeline/generate_seo_and_ogp.py"
        for lineno, line in enumerate(text.splitlines(), 1):
            for pat, reason in FORBIDDEN_PATTERNS:
                if pat.search(line):
                    hits.append(f"{rel}:{lineno}: [{reason}] {line.strip()[:120]}")
            if check_platform:
                for pat, reason in FORBIDDEN_PLATFORM_PATTERNS:
                    if pat.search(line):
                        hits.append(f"{rel}:{lineno}: [{reason}] {line.strip()[:120]}")
            if check_site_pass and "合格" in line:
                hits.append(f"{rel}:{lineno}: [forbidden visible 合格 label on site] {line.strip()[:120]}")
    if hits:
        print("LEAK CHECK FAILED:", file=sys.stderr)
        for h in hits:
            print("  " + h, file=sys.stderr)
        return 1
    print(f"LEAK CHECK PASSED ({len(get_files_to_scan())} files scanned, 0 leaks)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
