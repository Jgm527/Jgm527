#!/usr/bin/env python3
"""
Javier Guisande — project cards as animated SVG (dark + light).

Editorial black & white like jgm-portfolio.vercel.app: elevated near-black
surface, hairline border, Anybody title, ghost index numeral, Inter + JetBrains
Mono labels and ice-blue micro accents (pulsing dot, link arrow). Flat colours
only: no blur, no grain, no overlap over text. Rounded corners are transparent
outside, so they stay clean on any background.

Adapted from HeyDavid/animated-profile-radar extras/cards.py (MIT).
Each card is one SVG, linked from README.md. Text is drawn as vector paths.

Run:  python scripts/build_cards.py   ->  assets/cards/*.svg
"""
import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from typeset import text_paths  # noqa: E402

FONTS = ROOT / "assets" / "fonts"
DISP = str(FONTS / "Anybody-Bold.ttf")
SANS_R = str(FONTS / "Inter-Regular.ttf")
MONO_R = str(FONTS / "JetBrainsMono-Regular.ttf")
MONO_B = str(FONTS / "JetBrainsMono-Bold.ttf")

CW, CH = 600, 196
RAD = 18
OUT = ROOT / "assets" / "cards"

THEMES = {
    "dark": dict(
        elev="#161616", ink="#f2efe9", mist="#a09b93", faint="#7a756e",
        accent="#7fd6ff", line="#ffffff", line_op=0.16, numeral_op=0.06,
    ),
    "light": dict(
        elev="#e9e5dd", ink="#0d0d0d", mist="#56524c", faint="#7b766e",
        accent="#0b6c8f", line="#0d0d0d", line_op=0.17, numeral_op=0.07,
    ),
}

# slug, name, tag, desc, domain, status, url
PROJECTS = [
    dict(
        slug="maneva", name="Maneva", tag="01 · AI AGENTS",
        desc="AI agents that run a hair salon",
        domain="github.com/Jgm527/Maneva",
        status="1ST PLACE · 2026",
        url="https://github.com/Jgm527/Maneva",
    ),
    dict(
        slug="atc79", name="Terminal ATC-79", tag="02 · SIMULATOR",
        desc="A 1970s air-traffic terminal you run by typing",
        domain="github.com/Jgm527/Terminal-ATC-79",
        status="JAVA · POSTGRESQL",
        url="https://github.com/Jgm527/Terminal-ATC-79",
    ),
    dict(
        slug="atlantic", name="Atlantic Airlines", tag="03 · DATABASES",
        desc="PostgreSQL to MongoDB, every choice justified",
        domain="github.com/Jgm527/atlantic-airlines",
        status="33,860 DOCUMENTS",
        url="https://github.com/Jgm527/atlantic-airlines",
    ),
    dict(
        slug="moodle", name="MoodleScraper", tag="04 · TOOLING",
        desc="A Python scraper that downloads Moodle course files",
        domain="github.com/Jgm527/MoodleScraper",
        status="PYTHON · SCRAPER",
        url="https://github.com/Jgm527/MoodleScraper",
    ),
]


def card(p, theme):
    t = THEMES[theme]
    slug = p["slug"]
    accent = t["accent"]
    aria = html.escape(f"{p['name']} — {p['desc']} ({p['status']})", quote=True)
    index = p["tag"].split(" ")[0]
    S = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{CW}" height="{CH}" viewBox="0 0 {CW} {CH}" '
        f'font-family="Anybody,Inter,Arial,sans-serif" role="img" aria-label="{aria}">'
    ]
    S.append("<defs>")
    S.append(f'<clipPath id="cl{slug}"><rect x="1" y="1" width="{CW - 2}" height="{CH - 2}" rx="{RAD - 1}"/></clipPath>')
    S.append("</defs>")
    S.append(
        f"<style>@keyframes pl{slug}{{0%{{transform:scale(.7);opacity:.85}}70%{{transform:scale(2.5);opacity:0}}100%{{opacity:0}}}}"
        f".pl{slug}{{transform-box:fill-box;transform-origin:center;animation:pl{slug} 3.2s ease-out infinite}}"
        f"@media(prefers-reduced-motion:reduce){{.pl{slug}{{display:none}}}}"
        "</style>"
    )
    S.append(f'<g clip-path="url(#cl{slug})">')
    # Flat elevated surface.
    S.append(f'<rect x="1" y="1" width="{CW - 2}" height="{CH - 2}" fill="{t["elev"]}"/>')

    # Top row: status (accent dot + ink text) and tag (faint).
    S.append(f'<circle class="pl{slug}" cx="36" cy="36" r="6" fill="none" stroke="{accent}" stroke-width="1"/>')
    S.append(f'<circle cx="36" cy="36" r="3.2" fill="{accent}"/>')
    p_, _ = text_paths(p["status"], MONO_B, 11.5, 48, 40, t["ink"], letterspace_px=1.9)
    S.append(p_)
    p_, _ = text_paths(p["tag"], MONO_R, 11.5, CW - 30, 40, t["faint"], letterspace_px=1.9, anchor="end")
    S.append(p_)

    # Ghost index numeral, right side (portfolio-style numbering), behind nothing.
    p_, _ = text_paths(index, DISP, 92, CW - 28, 138, t["ink"], anchor="end")
    S.append(f'<g opacity="{t["numeral_op"]}">{p_}</g>')

    # Title in Anybody (portfolio display face), description in Inter.
    p_, _ = text_paths(p["name"], DISP, 34, 30, 98, t["ink"], letterspace_px=-0.4)
    S.append(p_)
    p_, _ = text_paths(p["desc"], SANS_R, 15.2, 30, 127, t["mist"])
    S.append(p_)

    # Hairline + link row.
    S.append(f'<line x1="30" y1="146" x2="{CW - 30}" y2="146" stroke="{t["ink"]}" stroke-width="1" opacity="0.12"/>')
    S.append(
        f'<path d="M31.5,175.5 L42.5,164.5 M34.5,164.5 H42.5 V172.5" fill="none" stroke="{accent}" '
        f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'
    )
    p_, _ = text_paths(p["domain"], MONO_R, 12.5, 52, 174, t["mist"], letterspace_px=0.3)
    S.append(p_)

    S.append("</g>")
    S.append(
        f'<rect x="1" y="1" width="{CW - 2}" height="{CH - 2}" rx="{RAD - 1}" fill="none" '
        f'stroke="{t["line"]}" stroke-opacity="{t["line_op"]}" stroke-width="1.5"/>'
    )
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
