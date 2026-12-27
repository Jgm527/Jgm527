#!/usr/bin/env python3
"""Instantiate static TTFs from the variable Anybody / Inter / JetBrains Mono fonts.

Run once after downloading the variable fonts into assets/fonts/:
    python scripts/prepare_fonts.py
Outputs the static files used by build_hero.py, build_cards.py and build_contact.py.
"""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "fonts"

JOBS = [
    ("anybody-var.ttf", "Anybody-Bold.ttf", {"wdth": 100, "wght": 700}),
    ("inter-var.ttf", "Inter-Regular.ttf", {"opsz": 14, "wght": 400}),
    ("inter-var.ttf", "Inter-Bold.ttf", {"opsz": 14, "wght": 700}),
    ("jbmono-var.ttf", "JetBrainsMono-Regular.ttf", {"wght": 400}),
    ("jbmono-var.ttf", "JetBrainsMono-Bold.ttf", {"wght": 700}),
]

for src, dst, axes in JOBS:
    if not (FONTS / src).exists():
        print(f"{dst}: source {src} not in assets/fonts, skipped (static already present)")
        continue
    font = TTFont(FONTS / src)
    static = instantiateVariableFont(font, axes, inplace=False, updateFontNames=True)
    static.save(FONTS / dst)
    print(f"{dst}: {axes} -> {(FONTS / dst).stat().st_size // 1024} KB")
