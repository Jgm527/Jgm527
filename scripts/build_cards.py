#!/usr/bin/env python3
"""
Javier Guisande — project cards as animated SVG (dark + light).

Adapted from HeyDavid/animated-profile-radar extras/cards.py (MIT).
Each card is one SVG, linked from README.md. Text is drawn as vector paths.

Run:  python scripts/build_cards.py   ->  assets/cards/*.svg
"""
import html
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from typeset import text_paths  # noqa: E402

FONTS = ROOT / "assets" / "fonts"
SANS_B = str(FONTS / "Inter-Bold.ttf")
SANS_R = str(FONTS / "Inter-Regular.ttf")
MONO_R = str(FONTS / "JetBrainsMono-Regular.ttf")
MONO_B = str(FONTS / "JetBrainsMono-Bold.ttf")

CW, CH = 600, 196
OUT = ROOT / "assets" / "cards"

THEMES = {
    "dark": dict(
        bg0="#111a2c", bg1="#07090f", ink="#e8e8ed", mist="#a7aebe",
        faint="#677089", ok="#36c28b", border=0.32,
    ),
    "light": dict(
        bg0="#ffffff", bg1="#eef2f7", ink="#0c0f15", mist="#4c5566",
        faint="#7a8292", ok="#0f8a5f", border=0.34,
    ),
}

# slug, name, tag, desc, domain, status, accent, url
PROJECTS = [
    dict(
        slug="maneva", name="Maneva", tag="01 · AI AGENTS",
        desc="AI agents that run a hair salon",
        domain="jgm-portfolio.vercel.app/work/maneva",
        status="1ST PLACE · 2026", accent="#0099ff",
        url="https://jgm-portfolio.vercel.app/work/maneva/",
    ),
    dict(
        slug="atc79", name="Terminal ATC-79", tag="02 · SIMULATOR",
        desc="A 1970s air-traffic terminal you run by typing",
        domain="github.com/Jgm527/Terminal-ATC-79",
        status="JAVA · POSTGRESQL", accent="#4db2ff",
        url="https://github.com/Jgm527/Terminal-ATC-79",
    ),
    dict(
        slug="atlantic", name="Atlantic Airlines", tag="03 · DATABASES",
        desc="PostgreSQL to MongoDB, every choice justified",
        domain="jgm-portfolio.vercel.app/work/atlantic-airlines",
        status="33,860 DOCUMENTS", accent="#5aa9ff",
        url="https://jgm-portfolio.vercel.app/work/atlantic-airlines/",
    ),
    dict(
        slug="impacthon", name="Impacthon Santiago", tag="04 · DATA VIZ",
        desc="Protein chains in 3D for biologists",
        domain="jgm-portfolio.vercel.app/work/impacthon-santiago",
        status="2ND PLACE · 2026", accent="#ffb454",
        url="https://jgm-portfolio.vercel.app/work/impacthon-santiago/",
    ),
]


def signal_glyph(cx, cy, accent, r=24):
    g = [
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{accent}" stroke-width="1.3" opacity="0.5"/>',
        f'<circle cx="{cx}" cy="{cy}" r="{r * 0.58:.1f}" fill="none" stroke="{accent}" stroke-width="1" opacity="0.3"/>',
        f'<line x1="{cx - r}" y1="{cy}" x2="{cx + r}" y2="{cy}" stroke="{accent}" stroke-width="1" opacity="0.16"/>',
        f'<line x1="{cx}" y1="{cy - r}" x2="{cx}" y2="{cy + r}" stroke="{accent}" stroke-width="1" opacity="0.16"/>',
        (
            f'<g><path d="M{cx},{cy} L{cx + r},{cy} A{r},{r} 0 0 1 {cx + r * 0.72:.1f},{cy + r * 0.72:.1f} Z" '
            f'fill="{accent}" opacity="0.20"/>'
            f'<line x1="{cx}" y1="{cy}" x2="{cx + r}" y2="{cy}" stroke="{accent}" stroke-width="1.5" opacity="0.7"/>'
            f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" '
            f'to="360 {cx} {cy}" dur="4.5s" repeatCount="indefinite"/></g>'
        ),
        (
            f'<circle cx="{cx + r * 0.5:.1f}" cy="{cy - r * 0.42:.1f}" r="2.6" fill="{accent}">'
            f'<animate attributeName="opacity" values="0.15;1;0.15" dur="4.5s" repeatCount="indefinite"/></circle>'
        ),
        f'<circle cx="{cx}" cy="{cy}" r="2" fill="{accent}"/>',
    ]
    return "".join(g)


def card(p, theme):
    t = THEMES[theme]
    slug, accent = p["slug"], p["accent"]
    aria = html.escape(f"{p['name']} — {p['desc']} ({p['status']})", quote=True)
    S = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{CW}" height="{CH}" viewBox="0 0 {CW} {CH}" '
        f'font-family="Inter,Arial,sans-serif" role="img" aria-label="{aria}">'
    ]
    S.append("<defs>")
    S.append(
        f'<linearGradient id="p{slug}" x1="0" y1="0" x2="0.4" y2="1">'
        f'<stop offset="0" stop-color="{t["bg0"]}"/><stop offset="1" stop-color="{t["bg1"]}"/></linearGradient>'
    )
    S.append(
        f'<radialGradient id="gl{slug}" cx="0.82" cy="0.5" r="0.5">'
        f'<stop offset="0" stop-color="{accent}" stop-opacity="0.20"/>'
        f'<stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient>'
    )
    S.append(
        f'<radialGradient id="sd{slug}" cx="0.5" cy="0.5" r="0.5">'
        f'<stop offset="0" stop-color="{t["ok"]}"/>'
        f'<stop offset="0.5" stop-color="{t["ok"]}" stop-opacity="0.45"/>'
        f'<stop offset="1" stop-color="{t["ok"]}" stop-opacity="0"/></radialGradient>'
    )
    S.append(f'<clipPath id="cl{slug}"><rect x="3" y="3" width="{CW - 6}" height="{CH - 6}" rx="20"/></clipPath>')
    S.append("</defs>")
    S.append(
        f"<style>@keyframes bl{slug}{{0%,100%{{opacity:1}}50%{{opacity:.45}}}}"
        f".sd{slug}{{animation:bl{slug} 3.2s ease-in-out infinite}}"
        f"@media(prefers-reduced-motion:reduce){{.sd{slug}{{animation:none}}}}"
        "</style>"
    )
    S.append(f'<g clip-path="url(#cl{slug})">')
    S.append(f'<rect x="3" y="3" width="{CW - 6}" height="{CH - 6}" rx="20" fill="url(#p{slug})"/>')
    S.append(f'<rect x="3" y="3" width="{CW - 6}" height="{CH - 6}" fill="url(#gl{slug})"/>')
    for j, yy in enumerate((150, 168, 186)):
        d = "M0,%d " % yy + " ".join(f"L{x},{yy + 8 * math.sin(x * 0.02 + j):.1f}" for x in range(0, CW + 1, 12))
        S.append(f'<path d="{d}" fill="none" stroke="{accent}" stroke-width="1" opacity="0.10"/>')
    S.append("</g>")
    S.append(
        f'<rect x="3" y="3" width="{CW - 6}" height="{CH - 6}" rx="20" fill="none" '
        f'stroke="{accent}" stroke-width="1.2" opacity="{t["border"]}"/>'
    )
    # Status + index tag
    S.append(
        f'<circle class="sd{slug}" cx="34" cy="40" r="11" fill="url(#sd{slug})"/>'
        f'<circle cx="34" cy="40" r="4.5" fill="{t["ok"]}"/>'
    )
    p_, _ = text_paths(p["status"], MONO_B, 12.5, 52, 45, t["ok"], letterspace_px=2)
    S.append(p_)
    p_, _ = text_paths(p["tag"], MONO_R, 12.5, CW - 30, 45, t["faint"], letterspace_px=2, anchor="end")
    S.append(p_)
    # Glyph
    S.append(signal_glyph(CW - 92, 104, accent))
    # Name, description, domain
    p_, _ = text_paths(p["name"], SANS_B, 33, 32, 112, t["ink"], letterspace_px=-1.2)
    S.append(p_)
    p_, _ = text_paths(p["desc"], SANS_R, 15.5, 32, 142, t["mist"])
    S.append(p_)
    S.append(f'<rect x="32" y="160" width="14" height="2" fill="{accent}"/>')
    p_, _ = text_paths(p["domain"], MONO_B, 13.5, 54, 166, accent, letterspace_px=0.6)
    S.append(p_)
    S.append("</svg>")
    return "".join(S)


if __name__ == "__main__":
    import xml.dom.minidom as m

    OUT.mkdir(parents=True, exist_ok=True)
    for theme in THEMES:
        for p in PROJECTS:
            svg = card(p, theme)
            m.parseString(svg.encode("utf-8"))
            path = OUT / f"card-{p['slug']}-{theme}.svg"
            path.write_text(svg, encoding="utf-8")
            print(f"{path.relative_to(ROOT)}  ({len(svg) // 1024} KB)")
