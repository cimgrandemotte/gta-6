#!/usr/bin/env python3
"""Reconstruit le paquet publiable out/publish/ et son SHA256SUMS.txt.

Construction en deux temps : on assemble un dossier neuf (out/.publish_new),
on génère son manifeste, puis on remplace l'ancien paquet. Le manifeste est donc
toujours régénéré, jamais laissé dans un état intermédiaire.

Usage : python3 tools/repack.py
"""
from __future__ import annotations

import hashlib
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "out" / "publish"
STAGE = ROOT / "out" / ".publish_new"

INCLUDE_DIRS = ["pages", "assets"]
INCLUDE_FILES = ["index.html", "404.html", "CNAME", ".nojekyll", "robots.txt", "sitemap.xml", "manifest.json", "research_data.json"]
SKIP_SUFFIX = {".md", ".py", ".zip", ".png", ".svg", ".webp", ".avif", ".wav", ".ogg", ".flac"}
SKIP_NAMES = {"CREDITS.md"}


def should_copy(path: Path) -> bool:
    if path.name in SKIP_NAMES:
        return False
    if path.suffix.lower() in SKIP_SUFFIX:
        return False
    return True


def main() -> int:
    if STAGE.exists():
        shutil.rmtree(STAGE)
    STAGE.mkdir(parents=True)

    copied = 0
    for d in INCLUDE_DIRS:
        src = ROOT / d
        for item in src.rglob("*"):
            if not item.is_file() or not should_copy(item):
                continue
            target = STAGE / d / item.relative_to(src)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(item, target)
            copied += 1
    for f in INCLUDE_FILES:
        src = ROOT / f
        if src.exists():
            shutil.copy2(src, STAGE / f)
            copied += 1

    if copied < 400:
        print(f"ERREUR : seulement {copied} fichiers assemblés, paquet abandonné", file=sys.stderr)
        return 1

    files = sorted(p for p in STAGE.rglob("*") if p.is_file())
    lines = [f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(STAGE).as_posix()}" for p in files]
    (STAGE / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

    if OUT.exists():
        shutil.rmtree(OUT)
    STAGE.rename(OUT)

    total = len(list(OUT.rglob("*")))
    size = sum(p.stat().st_size for p in OUT.rglob("*") if p.is_file()) / 1048576
    print(f"paquet : {len(files)} fichiers + manifeste · {size:.1f} Mo")
    return 0


if __name__ == "__main__":
    sys.exit(main())
