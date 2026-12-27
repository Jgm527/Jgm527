#!/usr/bin/env python3
"""
Javier Guisande — contact / let's-team-up banner as animated SVG (dark + light).

Glass theme: white / black / blue only. Frosted slab, blurred blue orbs, thin
flowing waves, pulsing blue "open to work" dot and a blue pill CTA.

Inspired by the closing banner on HeyDavid's profile.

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
        outer="#030304", bg0="#1b202b", bg1="#0a0c11", bg2="#050608",
        ink="#f5f7fa", mist="#b8bec9", faint="#7d8494",
        accent="#4da3ff", deep="#0066cc", pill0="#0066cc", pill1="#2f8fff",
        pill_ink="#ffffff", wave1="#ffffff", wave2="#4da3ff",
        wave_op1=0.14, wave_op2=0.22, orb="#0066cc", orb2="#2f8fff",
        orb_op=0.55, orb2_op=0.28, sheen_op=0.10, rim_w=0.55,
        grain=0.03, dot="#4da3ff",
    ),
    "light": dict(
        outer="#e3e6ec", bg0="#ffffff", bg1="#f4f6fa", bg2="#e8ecf3",
        ink="#0a0c11", mist="#4b5260", faint="#7d8595",
        accent="#0066cc", deep="#0059b3", pill0="#0066cc", pill1="#2f8fff",
        pill_ink="#ffffff", wave1="#0066cc", wave2="#0066cc",
        wave_op1=0.20, wave_op2=0.12, orb="#0099ff", orb2="#0066cc",
        orb_op=0.22, orb2_op=0.10, sheen_op=0.45, rim_w=0.90,
        grain=0.015, dot="#0066cc",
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
        f'<linearGradient id="glassBg" x1="0" y1="0" x2="0.6" y2="1">'
        f'<stop offset="0" stop-color="{t["bg0"]}"/>'
        f'<stop offset="0.55" stop-color="{t["bg1"]}"/>'
        f'<stop offset="1" stop-color="{t["bg2"]}"/></linearGradient>'
    )
    S.append(
        f'<linearGradient id="sheen" x1="0" y1="0" x2="0.5" y2="1">'
        f'<stop offset="0" stop-color="#ffffff" stop-opacity="{t["sheen_op"]}"/>'
        f'<stop offset="0.45" stop-color="#ffffff" stop-opacity="0"/></linearGradient>'
    )
    S.append(
        f'<linearGradient id="rim" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="#ffffff" stop-opacity="{t["rim_w"]}"/>'
        f'<stop offset="0.45" stop-color="{t["accent"]}" stop-opacity="0.35"/>'
        f'<stop offset="1" stop-color="#ffffff" stop-opacity="{0.08 if theme == "dark" else 0.55}"/></linearGradient>'
    )
    S.append(
        f'<linearGradient id="pill" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{t["pill0"]}"/><stop offset="1" stop-color="{t["pill1"]}"/></linearGradient>'
    )
    S.append(
        '<filter id="blurOrb" x="-60%" y="-60%" width="220%" height="220%">'
        '<feGaussianBlur stdDeviation="52"/></filter>'
    )
    S.append(
        '<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.9" octaves="2" '
        'stitchTiles="stitch" result="n"/>'
        '<feColorMatrix in="n" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.6 0"/></filter>'
    )
    S.append('<clipPath id="round"><rect x="4" y="4" width="1272" height="240" rx="26"/></clipPath>')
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
    S.append(f'<rect width="{W}" height="{H}" fill="{t["outer"]}"/>')
    S.append('<g clip-path="url(#round)">')
    S.append(f'<rect x="4" y="4" width="{W - 8}" height="{H - 8}" fill="url(#glassBg)"/>')
    S.append('<g filter="url(#blurOrb)">')
    S.append(f'<circle cx="1020" cy="20" r="180" fill="{t["orb"]}" opacity="{t["orb_op"]}"/>')
    S.append(f'<circle cx="130" cy="260" r="150" fill="{t["orb2"]}" opacity="{t["orb2_op"]}"/>')
    S.append(f'<circle cx="620" cy="-30" r="120" fill="{t["orb2"]}" opacity="{t["orb2_op"] * 0.6:.3f}"/>')
    S.append("</g>")
    S.append(f'<rect x="4" y="4" width="{W - 8}" height="{H - 8}" fill="url(#sheen)"/>')

    # Thin flowing waves
    S.append(f'<g class="w1" fill="none" stroke="{t["wave1"]}" stroke-width="1" opacity="{t["wave_op1"]:.2f}">')
    for yy, amp, per, ph in [(46, 14, 2.2, 0.4), (104, 20, 1.7, 1.8), (168, 16, 2.6, 0.9), (222, 12, 2.0, 2.6)]:
        S.append(f'<path d="{wave_path(yy, amp, per, ph)}"/>')
    S.append("</g>")
    S.append(f'<g class="w2" fill="none" stroke="{t["wave2"]}" stroke-width="1" opacity="{t["wave_op2"]:.2f}">')
    for yy, amp, per, ph in [(72, 18, 1.9, 2.9), (136, 14, 2.4, 0.2), (202, 16, 1.8, 1.4)]:
        S.append(f'<path d="{wave_path(yy, amp, per, ph)}"/>')
    S.append("</g>")

    left = 64

    # Eyebrow + pulsing dot
    S.append(f'<circle class="dot" cx="{left - 14}" cy="87" r="4.5" fill="{t["dot"]}"/>')
    p, _ = text_paths(c["eyebrow"], MONO_B, 14.5, left, 92, t["accent"], letterspace_px=3.4)
    S.append(p)

    # Headline
    p, hw = text_paths(c["headline"], SANS_B, 58, left, 158, t["ink"], letterspace_px=-1.8)
    S.append(p)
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
        f'stroke="#ffffff" stroke-width="1" opacity="0.30"/>'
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
    S.append(
        f'<rect x="4" y="4" width="{W - 8}" height="{H - 8}" rx="26" fill="none" '
        f'stroke="url(#rim)" stroke-width="1.4"/>'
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
