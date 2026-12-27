#!/usr/bin/env python3
"""
Javier Guisande — contact / let's-team-up banner as animated SVG (dark + light).

Editorial black & white like jgm-portfolio.vercel.app: elevated near-black
surface, hairline border, Anybody headline, Inter subline, JetBrains Mono
labels. Ice-blue only in the eyebrow, its square and the final period. Flat
colours only: no blur, no waves, no overlays over text.

Inspired by the closing banner on HeyDavid's profile.

Run:  python scripts/build_contact.py   ->  assets/contact-dark.svg + assets/contact-light.svg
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

W, H = 1280, 248
RAD = 18

CONFIG = dict(
    eyebrow="LET'S WORK TOGETHER",
    headline="big on ideas? let's team up.",
    subline="web, AI and automation — open to projects and opportunities worldwide.",
    cta="jgm-portfolio.vercel.app",
    socials="github.com/Jgm527  ·  linkedin.com/in/javier-guisande-moreira",
    url="https://jgm-portfolio.vercel.app/",
    aria=(
        "Big on ideas? Let's team up. Web, AI and automation — open to projects "
        "and opportunities worldwide. jgm-portfolio.vercel.app"
    ),
)

THEMES = {
    "dark": dict(
        elev="#161616", ink="#f2efe9", mist="#a09b93", faint="#7a756e",
        accent="#7fd6ff", line="#ffffff", line_op=0.16,
    ),
    "light": dict(
        elev="#e9e5dd", ink="#0d0d0d", mist="#56524c", faint="#7b766e",
        accent="#0b6c8f", line="#0d0d0d", line_op=0.17,
    ),
}


def fit_size(text, font, max_w, base=62):
    _, w = text_paths(text, font, 100, 0, 0, "#000")
    return min(base, max_w / w * 100)


def build(theme):
    t = THEMES[theme]
    c = CONFIG
    S = []
    S.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        f'font-family="Anybody,Inter,Arial,sans-serif" role="img" aria-label="{html.escape(c["aria"], quote=True)}">'
    )
    S.append("<defs>")
    S.append(f'<clipPath id="round"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="{RAD - 1}"/></clipPath>')
    S.append("</defs>")
    S.append(
        "<style>"
        "@keyframes pulse{0%,100%{opacity:.45;transform:scale(.85)}50%{opacity:1;transform:scale(1.2)}}"
        ".dot{transform-box:fill-box;transform-origin:center;animation:pulse 2.6s ease-in-out infinite}"
        "@keyframes nudge{0%,62%,100%{transform:translateX(0)}74%{transform:translateX(5px)}86%{transform:translateX(0)}}"
        ".nudge{animation:nudge 3.6s ease-in-out infinite}"
        "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"
        "</style>"
    )
    S.append('<g clip-path="url(#round)">')
    S.append(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" fill="{t["elev"]}"/>')

    left = 64

    # Eyebrow: blue micro accent (square + label).
    S.append(f'<rect x="{left}" y="66" width="6" height="6" fill="{t["accent"]}"/>')
    p, _ = text_paths(c["eyebrow"], MONO_B, 13, left + 18, 76, t["accent"], letterspace_px=3.2)
    S.append(p)

    # Pill geometry first, so the headline can be fitted with a real gap to it.
    _, tw = text_paths(c["cta"], MONO_B, 14.5, 0, 0, "#000", letterspace_px=0.8)
    pad_l, gap, arrow_w, pad_r = 26, 12, 13, 24
    pw = pad_l + tw + gap + arrow_w + pad_r
    px = W - 64 - pw
    py, ph = 102, 54

    # Headline in Anybody: leave room for the accent period, a 44px gap and the pill.
    hs = fit_size(c["headline"], DISP, min(840, px - left - 44 - 24), base=62)
    p, hw = text_paths(c["headline"], DISP, round(hs, 1), left, 146, t["ink"], letterspace_px=-0.6)
    S.append(p)
    S.append(f'<circle cx="{left + hw + 13:.1f}" cy="{146 - hs * 0.36:.1f}" r="5.5" fill="{t["accent"]}"/>')

    # Subline
    p, _ = text_paths(c["subline"], SANS_R, 16.5, left, 190, t["mist"])
    S.append(p)

    # Pill CTA (right): ink pill, bg-coloured label, same-width arrow.
    S.append(f'<rect x="{px:.1f}" y="{py}" width="{pw:.1f}" height="{ph}" rx="{ph / 2}" fill="{t["ink"]}"/>')
    p, _ = text_paths(c["cta"], MONO_B, 14.5, px + pad_l, py + 32.5, t["elev"], letterspace_px=0.8)
    S.append(p)
    ax = px + pad_l + tw + gap
    ay = py + ph / 2
    S.append(
        f'<g class="nudge"><path d="M{ax:.1f},{ay - 6.5} l7,6.5 l-7,6.5 M{ax - 1:.1f},{ay} h8" fill="none" '
        f'stroke="{t["elev"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></g>'
    )

    # Socials under the pill
    p, _ = text_paths(c["socials"], MONO_R, 11.5, W - 64, 192, t["faint"], letterspace_px=0.7, anchor="end")
    S.append(p)

    S.append("</g>")
    S.append(
        f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="{RAD - 1}" fill="none" '
        f'stroke="{t["line"]}" stroke-opacity="{t["line_op"]}" stroke-width="1.5"/>'
    )
    S.append("</svg>")
    return "".join(S)


if __name__ == "__main__":
    import xml.dom.minidom as m

    out = ROOT / "assets"
    for theme in THEMES:
        svg = build(theme)
        m.parseString(svg.encode("utf-8"))
        path = out / f"contact-{theme}.svg"
        path.write_text(svg, encoding="utf-8")
        print(f"{path.relative_to(ROOT)}  ({len(svg) // 1024} KB)")
