#!/usr/bin/env python3
"""
Javier Guisande — contact / let's-team-up banner as animated SVG (dark + light).

Same visual language as the cards: near-black (or paper) background, Airbus blue,
Inter + JetBrains Mono as vector paths, thin gradient-ish waves and one pulsing
"open to work" dot. Inspired by the closing banner on HeyDavid's profile.

Run:  python scripts/build_contact.py   ->  assets/contact-dark.svg + assets/contact-light.svg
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

W, H = 1280, 248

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
        bg0="#0b101c", bg1="#060608", bg2="#030406",
        ink="#e8e8ed", mist="#a7aebe", faint="#677089",
        accent="#0099ff", deep="#0066cc", line="#3d9bff",
        pill0="#0066cc", pill1="#0099ff", pill_ink="#ffffff",
        wave=0.30, glow=0.20, grain=0.05, dot="#36c28b",
    ),
    "light": dict(
        bg0="#fbfaf7", bg1="#f2efe9", bg2="#e7e3da",
        ink="#0c0f15", mist="#48505f", faint="#7a8292",
        accent="#0066cc", deep="#0059b3", line="#0066cc",
        pill0="#0066cc", pill1="#0b7fd6", pill_ink="#ffffff",
        wave=0.20, glow=0.09, grain=0.03, dot="#0f8a5f",
    ),
}


def wave_path(y, amp, periods, phase):
    pts = []
    x = -60
    while x <= W + 60:
        u = (x + 60) / (W + 120)
        yy = y + amp * math.sin(u * math.pi * 2 * periods + phase) + amp * 0.35 * math.sin(u * math.pi * 2 * periods * 2.3 + phase * 1.7)
        pts.append(f"{x:.0f},{yy:.1f}")
        x += 16
    return "M" + " L".join(pts)


def build(theme):
    t = THEMES[theme]
    c = CONFIG
    S = []
    S.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        f'font-family="Inter,Arial,sans-serif" role="img" aria-label="{html.escape(c["aria"], quote=True)}">'
    )
    S.append("<defs>")
    S.append(
        f'<linearGradient id="bg" x1="0" y1="0" x2="0.35" y2="1">'
        f'<stop offset="0" stop-color="{t["bg0"]}"/>'
        f'<stop offset="0.6" stop-color="{t["bg1"]}"/>'
        f'<stop offset="1" stop-color="{t["bg2"]}"/></linearGradient>'
    )
    S.append(
        f'<radialGradient id="glow" cx="0.86" cy="0.45" r="0.5">'
        f'<stop offset="0" stop-color="{t["deep"]}" stop-opacity="{t["glow"]}"/>'
        f'<stop offset="1" stop-color="{t["deep"]}" stop-opacity="0"/></radialGradient>'
    )
    S.append(
        f'<radialGradient id="glow2" cx="0.08" cy="0.9" r="0.45">'
        f'<stop offset="0" stop-color="{t["deep"]}" stop-opacity="{t["glow"] * 0.55:.3f}"/>'
        f'<stop offset="1" stop-color="{t["deep"]}" stop-opacity="0"/></radialGradient>'
    )
    S.append(
        f'<linearGradient id="pill" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{t["pill0"]}"/><stop offset="1" stop-color="{t["pill1"]}"/></linearGradient>'
    )
    S.append(
        '<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.9" octaves="2" '
        'stitchTiles="stitch" result="n"/>'
        '<feColorMatrix in="n" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.6 0"/></filter>'
    )
    S.append(
        f'<clipPath id="round"><rect width="{W}" height="{H}" rx="24"/></clipPath>'
    )
    S.append("</defs>")
    S.append(
        "<style>"
        "@keyframes drift{0%{transform:translateX(0)}100%{transform:translateX(-24px)}}"
        ".w1{animation:drift 18s ease-in-out infinite alternate}"
        ".w2{animation:drift 26s ease-in-out infinite alternate-reverse}"
        "@keyframes pulse{0%,100%{opacity:.45;transform:scale(.85)}50%{opacity:1;transform:scale(1.18)}}"
        ".dot{transform-origin:center;transform-box:fill-box;animation:pulse 2.6s ease-in-out infinite}"
        "@keyframes nudge{0%,62%,100%{transform:translateX(0)}74%{transform:translateX(5px)}86%{transform:translateX(0)}}"
        ".nudge{animation:nudge 3.6s ease-in-out infinite}"
        "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"
        "</style>"
    )
    S.append(f'<g clip-path="url(#round)">')
    S.append(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')
    S.append(f'<rect width="{W}" height="{H}" fill="url(#glow)"/>')
    S.append(f'<rect width="{W}" height="{H}" fill="url(#glow2)"/>')

    # Thin flowing blue waves (portfolio signature).
    S.append(f'<g class="w1" fill="none" stroke="{t["line"]}" stroke-width="1" opacity="{t["wave"]:.2f}">')
    for i, (yy, amp, per, ph) in enumerate([(46, 14, 2.2, 0.4), (104, 20, 1.7, 1.8), (168, 16, 2.6, 0.9), (222, 12, 2.0, 2.6)]):
        S.append(f'<path d="{wave_path(yy, amp, per, ph)}"/>')
    S.append("</g>")
    S.append(f'<g class="w2" fill="none" stroke="{t["deep"]}" stroke-width="1" opacity="{t["wave"]:.2f}">')
    for yy, amp, per, ph in [(72, 18, 1.9, 2.9), (136, 14, 2.4, 0.2), (202, 16, 1.8, 1.4)]:
        S.append(f'<path d="{wave_path(yy, amp, per, ph)}"/>')
    S.append("</g>")

    # Border
    S.append(
        f'<rect x="1.5" y="1.5" width="{W - 3}" height="{H - 3}" rx="22.5" fill="none" '
        f'stroke="{t["accent"]}" stroke-width="1.2" opacity="{0.42 if theme == "dark" else 0.38}"/>'
    )

    left = 64

    # Eyebrow + pulsing dot
    S.append(f'<circle class="dot" cx="{left - 14}" cy="87" r="4.5" fill="{t["dot"]}"/>')
    p, _ = text_paths(c["eyebrow"], MONO_B, 14.5, left, 92, t["accent"], letterspace_px=3.4)
    S.append(p)

    # Headline
    p, hw = text_paths(c["headline"], SANS_B, 58, left, 158, t["ink"], letterspace_px=-1.8)
    S.append(p)
    # Blue full stop after the headline, like the portfolio's section titles.
    S.append(f'<circle cx="{left + hw + 13:.1f}" cy="151" r="5.5" fill="{t["accent"]}"/>')

    # Subline
    p, _ = text_paths(c["subline"], SANS_R, 17, left, 200, t["mist"])
    S.append(p)

    # Pill CTA (right)
    _, tw = text_paths(c["cta"], MONO_B, 15, 0, 0, "#000", letterspace_px=1.0)
    pad_l, gap, arrow_w, pad_r = 28, 14, 13, 26
    pw = pad_l + tw + gap + arrow_w + pad_r
    px = W - 60 - pw
    py, ph = 121, 56
    S.append(f'<rect x="{px:.1f}" y="{py}" width="{pw:.1f}" height="{ph}" rx="{ph / 2}" fill="url(#pill)"/>')
    S.append(
        f'<rect x="{px:.1f}" y="{py}" width="{pw:.1f}" height="{ph}" rx="{ph / 2}" fill="none" '
        f'stroke="#ffffff" stroke-width="1" opacity="0.18"/>'
    )
    p, _ = text_paths(c["cta"], MONO_B, 15, px + pad_l, py + 33.5, t["pill_ink"], letterspace_px=1.0)
    S.append(p)
    ax = px + pad_l + tw + gap
    ay = py + ph / 2
    S.append(
        f'<g class="nudge"><path d="M{ax:.1f},{ay - 7} l8,7 l-8,7" fill="none" stroke="{t["pill_ink"]}" '
        f'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<line x1="{ax - 2:.1f}" y1="{ay}" x2="{ax + 6:.1f}" y2="{ay}" stroke="{t["pill_ink"]}" '
        f'stroke-width="2.2" stroke-linecap="round"/></g>'
    )

    # Small socials under the pill
    p, _ = text_paths(c["socials"], MONO_R, 11.5, W - 60, 204, t["faint"], letterspace_px=0.7, anchor="end")
    S.append(p)

    S.append(f'<rect width="{W}" height="{H}" filter="url(#grain)" opacity="{t["grain"]}"/>')
    S.append("</g>")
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
