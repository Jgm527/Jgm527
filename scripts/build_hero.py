#!/usr/bin/env python3
"""
Javier Guisande — GitHub profile hero ("approach radar").

Editorial black & white, aligned with jgm-portfolio.vercel.app: warm off-white
ink on near-black, hairline borders, Anybody display type, Inter body and
JetBrains Mono labels, with ice-blue micro accents only (eyebrow, sweep beam,
target lock, readout). Flat surfaces: no blurred glows, no grain, no overlays
over text. Radar is monochrome white; contact labels stay on clean background.

Adapted from HeyDavid/animated-profile-radar (MIT, https://github.com/HeyDavid/animated-profile-radar).
Changes: bundle Anybody + Inter + JetBrains Mono, portfolio palette and
Javier's data. Text is drawn as vector paths. Animations are CSS only and stop
under prefers-reduced-motion.

Run:  python scripts/build_hero.py   ->  assets/hero-dark.svg + assets/hero-light.svg
"""
import html
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from typeset import text_paths  # noqa: E402

FONTS = ROOT / "assets" / "fonts"
DISP = str(FONTS / "Anybody-Bold.ttf")
SANS_R = str(FONTS / "Inter-Regular.ttf")
MONO_R = str(FONTS / "JetBrainsMono-Regular.ttf")
MONO_B = str(FONTS / "JetBrainsMono-Bold.ttf")

# ─────────────────────────── CONFIG ───────────────────────────
CONFIG = dict(
    name="Javier Guisande",
    eyebrow="DEVELOPER   ·   VIGO, SPAIN",
    tagline=[
        "building with ai, not ai building —",
        "web, automation and systems, from idea to interface.",
    ],
    meta="MANEVA  ·  1ST INNOVATECH FP 2026  ·  OPEN TO WORK",
    hud_label="APPROACH RADAR",
    coords="42.24°N 8.72°W",                 # Vigo; set "" to hide
    contacts=["MANEVA", "MOODLE", "ATC-79", "ATLANTIC", "VAULT"],
    tracked="MANEVA",                        # contact under the persistent target lock
    themes=("dark", "light"),
    outdir=str(ROOT / "assets"),
)
# ──────────────────────────────────────────────────────────────

W, H = 1280, 440
RAD = 18
F = (1030, 238)                              # scope centre (right side, clear of copy)
R = 170

# Portfolio tokens (dark / light).
TH = {
    "dark": dict(
        bg="#0d0d0d", elev="#161616", ink="#f2efe9", mist="#a09b93",
        faint="#7a756e", accent="#7fd6ff", line="#ffffff", line_op=0.16,
        disc_op=0.035, sweep_op=0.17,
    ),
    "light": dict(
        bg="#f2efe9", elev="#e9e5dd", ink="#0d0d0d", mist="#56524c",
        faint="#7b766e", accent="#0b6c8f", line="#0d0d0d", line_op=0.17,
        disc_op=0.04, sweep_op=0.13,
    ),
}

# Contact offsets from the scope centre, plus label anchor and label offset.
# Chosen by hand so no label or dot touches the HUD, the rings' edge or copy.
CONTACT_POS = {
    "MANEVA":   (58, -78, "start", (14, -19)),
    "MOODLE":   (122, 16, "start", (20, 4)),
    "ATC-79":   (84, 102, "start", (20, 4)),
    "ATLANTIC": (-52, 128, "end", (-20, 4)),
    "VAULT":    (-118, -44, "end", (-20, 4)),
}


def P(r, a):
    a = math.radians(a)
    return (round(F[0] + r * math.cos(a), 1), round(F[1] + r * math.sin(a), 1))


def sector(r, a0, a1):
    p0 = P(r, a0)
    p1 = P(r, a1)
    lg = 1 if (a1 - a0) % 360 > 180 else 0
    return f"M{F[0]},{F[1]} L{p0[0]},{p0[1]} A{r},{r} 0 {lg} 1 {p1[0]},{p1[1]} Z"


def contacts(cfg):
    out = []
    for lab in cfg["contacts"]:
        dx, dy, anchor, (ox, oy) = CONTACT_POS[lab]
        x, y = F[0] + dx, F[1] + dy
        out.append((x, y, lab, lab == cfg["tracked"], anchor, ox, oy))
    return out


def fit_size(text, font, max_w, base=100):
    """Largest size <= base whose rendered width fits max_w."""
    _, w = text_paths(text, font, 100, 0, 0, "#000")
    return min(base, max_w / w * 100)


def build(theme, cfg):
    t = TH[theme]
    dark = theme == "dark"
    period = 7.0
    items = contacts(cfg)
    aria = html.escape(
        f"{cfg['name']} — {cfg['hud_label'].lower()} tracking: " + ", ".join(cfg["contacts"]),
        quote=True,
    )
    S = []
    S.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" font-family="Anybody,Inter,Arial,sans-serif" role="img" aria-label="{aria}">'
    )
    S.append("<defs>")
    S.append(
        f'<radialGradient id="tint" cx="0.5" cy="0.5" r="0.5">'
        f'<stop offset="0" stop-color="{t["accent"]}" stop-opacity="{0.11 if dark else 0.08}"/>'
        f'<stop offset="0.7" stop-color="{t["accent"]}" stop-opacity="{0.03 if dark else 0.02}"/>'
        f'<stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/></radialGradient>'
    )
    for gid, col, op in (("blipInk", t["ink"], 0.38 if dark else 0.28), ("blipAcc", t["accent"], 0.55)):
        S.append(
            f'<radialGradient id="{gid}" cx="0.5" cy="0.5" r="0.5">'
            f'<stop offset="0" stop-color="{col}" stop-opacity="{op}"/>'
            f'<stop offset="0.45" stop-color="{col}" stop-opacity="{op * 0.45:.3f}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>'
        )
    S.append(f'<clipPath id="frame"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="{RAD - 1}"/></clipPath>')
    S.append(f'<clipPath id="scope"><circle cx="{F[0]}" cy="{F[1]}" r="{R}"/></clipPath>')
    S.append("</defs>")
    S.append(
        "<style>"
        "@keyframes rise{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:translateY(0)}}"
        ".ty{animation:rise .6s cubic-bezier(.16,1,.3,1) both}"
        "@keyframes spin{to{transform:rotate(360deg)}}"
        f".sweep{{transform-box:view-box;transform-origin:{F[0]}px {F[1]}px;animation:spin {period}s linear infinite}}"
        ".lock{transform-box:fill-box;transform-origin:center;animation:spin 6s linear infinite}"
        "@keyframes ping{0%{opacity:0;transform:scale(.3)}6%{opacity:.75}55%{opacity:0;transform:scale(2.2)}100%{opacity:0}}"
        ".ping{transform-box:fill-box;transform-origin:center}"
        "@keyframes blip{0%{opacity:0}4%{opacity:1}26%{opacity:.5}100%{opacity:.2}}"
        "@keyframes acq{0%{opacity:0;transform:scale(1.5)}5%{opacity:1;transform:scale(1)}17%{opacity:1}27%{opacity:0}100%{opacity:0}}"
        ".acq{transform-box:fill-box;transform-origin:center}"
        "@media(prefers-reduced-motion:reduce){*{animation:none!important}.ty{opacity:1;transform:none}"
        ".acq{opacity:0}.sweep{transform:rotate(-38deg)}.ping{opacity:.45}}"
        "</style>"
    )

    # Rounded slab (transparent outside the corners) + clip so nothing spills.
    S.append('<g clip-path="url(#frame)">')
    S.append(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" fill="{t["bg"]}"/>')
    # Editorial column divider between copy and radar.
    S.append(f'<line x1="748" y1="44" x2="748" y2="{H - 44}" stroke="{t["ink"]}" stroke-width="1" opacity="0.10"/>')

    # Scope disc (flat tint, no blur) and everything inside it clipped to the circle.
    S.append(f'<circle cx="{F[0]}" cy="{F[1]}" r="{R}" fill="{t["ink"]}" opacity="{t["disc_op"]}"/>')
    S.append(f'<circle cx="{F[0]}" cy="{F[1]}" r="{R}" fill="url(#tint)"/>')
    S.append('<g clip-path="url(#scope)">')
    for frac in (0.34, 0.56, 0.78):
        S.append(
            f'<circle cx="{F[0]}" cy="{F[1]}" r="{round(R * frac)}" fill="none" '
            f'stroke="{t["ink"]}" stroke-width="1" opacity="0.20"/>'
        )
    for a in range(0, 360, 45):
        p = P(R, a)
        S.append(
            f'<line x1="{F[0]}" y1="{F[1]}" x2="{p[0]}" y2="{p[1]}" stroke="{t["ink"]}" '
            f'stroke-width="1" opacity="0.10"/>'
        )
    for a in range(0, 360, 15):
        big = a % 90 == 0
        p1 = P(R - (12 if big else 6), a)
        p2 = P(R - 1, a)
        S.append(
            f'<line x1="{p1[0]}" y1="{p1[1]}" x2="{p2[0]}" y2="{p2[1]}" stroke="{t["ink"]}" '
            f'stroke-width="{1.4 if big else 1}" opacity="{0.55 if big else 0.28}"/>'
        )
    # Sweep: blue micro accent. Trails back from the leading edge (0 degrees).
    S.append('<g class="sweep">')
    for k in range(9):
        S.append(
            f'<path d="{sector(R, -(k + 1) * 10, -k * 10)}" fill="{t["accent"]}" '
            f'opacity="{t["sweep_op"] * (1 - k / 9):.3f}"/>'
        )
    lead = P(R, 0)
    S.append(f'<line x1="{F[0]}" y1="{F[1]}" x2="{lead[0]}" y2="{lead[1]}" stroke="{t["accent"]}" stroke-width="5" opacity="0.14"/>')
    S.append(f'<line x1="{F[0]}" y1="{F[1]}" x2="{lead[0]}" y2="{lead[1]}" stroke="{t["accent"]}" stroke-width="1.5" opacity="0.9"/>')
    S.append("</g>")
    # Scope centre
    S.append(f'<circle cx="{F[0]}" cy="{F[1]}" r="2.6" fill="{t["ink"]}"/>')
    S.append(f'<circle cx="{F[0]}" cy="{F[1]}" r="7" fill="none" stroke="{t["ink"]}" stroke-width="1" opacity="0.4"/>')

    for sx, sy, lab, active, anchor, ox, oy in items:
        brg = math.degrees(math.atan2(sy - F[1], sx - F[0])) % 360
        delay = period * brg / 360
        c = t["accent"] if active else t["ink"]
        grad = "blipAcc" if active else "blipInk"
        S.append(
            f'<circle class="ping" style="animation:ping {period}s ease-out infinite;animation-delay:{delay:.2f}s" '
            f'cx="{sx}" cy="{sy}" r="9" fill="none" stroke="{c}" stroke-width="1.3" opacity="{0.9 if active else 0.55}"/>'
        )
        S.append(
            f'<circle cx="{sx}" cy="{sy}" r="13" fill="url(#{grad})" '
            f'style="animation:blip {period}s linear infinite;animation-delay:{delay:.2f}s"/>'
        )
        S.append(
            f'<path d="M{sx-8},{sy} h5 M{sx+3},{sy} h5 M{sx},{sy-8} v5 M{sx},{sy+3} v5" '
            f'stroke="{c}" stroke-width="1" opacity="0.75"/>'
        )
        S.append(f'<circle cx="{sx}" cy="{sy}" r="{3 if active else 2.4}" fill="{c}"/>')
        brk = (
            f"M{sx-14},{sy-14} h6 M{sx-14},{sy-14} v6 M{sx+14},{sy-14} h-6 M{sx+14},{sy-14} v6 "
            f"M{sx-14},{sy+14} h6 M{sx-14},{sy+14} v-6 M{sx+14},{sy+14} h-6 M{sx+14},{sy+14} v-6"
        )
        if active:
            S.append(
                f'<g class="lock"><path d="{brk}" stroke="{c}" stroke-width="1.5" fill="none"/></g>'
            )
        else:
            S.append(
                f'<g class="acq" opacity="0" style="animation:acq {period}s ease-out infinite;'
                f'animation-delay:{delay:.2f}s"><path d="{brk}" stroke="{c}" stroke-width="1.2" fill="none"/></g>'
            )

    S.append("</g>")

    # Outer ring on top of the clipping group (full crisp circle).
    S.append(
        f'<circle cx="{F[0]}" cy="{F[1]}" r="{R}" fill="none" stroke="{t["ink"]}" '
        f'stroke-width="1.4" opacity="0.50"/>'
    )

    # Contact labels on top and outside the scope clip, each on a small flat
    # background pad so rings, ticks or pings never cross the lettering.
    for sx, sy, lab, active, anchor, ox, oy in items:
        c = t["accent"] if active else t["mist"]
        lx, ly = sx + ox, sy + oy
        p, lw = text_paths(
            lab, MONO_B if active else MONO_R, 10, lx, ly, c,
            letterspace_px=1.4, anchor=anchor,
        )
        bx = lx - lw - 4 if anchor == "end" else lx - 4
        pad = (
            f'<rect x="{bx:.1f}" y="{ly - 11:.1f}" width="{lw + 8:.1f}" height="15" rx="3" '
            f'fill="{t["bg"]}" opacity="0.90"/>'
        )
        if active:
            S.append(pad + p)
        else:
            brg = math.degrees(math.atan2(sy - F[1], sx - F[0])) % 360
            S.append(
                f'<g style="animation:blip {period}s linear infinite;animation-delay:{period * brg / 360:.2f}s">{pad}{p}</g>'
            )

    # HUD, top-right, on clean background.
    rx = W - 48
    p, _ = text_paths(cfg["hud_label"], MONO_B, 12.5, rx, 42, t["accent"], letterspace_px=2.6, anchor="end")
    S.append(p)
    if cfg["coords"]:
        p, _ = text_paths(
            f"{cfg['coords']} · CONTACTS {len(items):02d}", MONO_R, 11, rx, 60,
            t["faint"], letterspace_px=1.1, anchor="end",
        )
        S.append(p)
    if cfg["tracked"]:
        _, w_t = text_paths("TRACKING", MONO_R, 11, 0, 0, "#000", letterspace_px=1.2)
        _, w_m = text_paths(cfg["tracked"], MONO_B, 11, 0, 0, "#000", letterspace_px=1.4)
        pad, gap = 14, 8
        pw = round(pad + w_t + gap + 8 + gap + w_m + pad)
        px, py, ph = rx - pw, 72, 26
        S.append(
            f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="{ph / 2}" fill="{t["elev"]}" '
            f'stroke="{t["line"]}" stroke-opacity="{t["line_op"]}" stroke-width="1"/>'
        )
        p, _ = text_paths("TRACKING", MONO_R, 11, px + pad, py + 17, t["faint"], letterspace_px=1.2)
        S.append(p)
        ax = px + pad + w_t + gap
        ay = py + ph / 2
        S.append(
            f'<path d="M{ax + 0.5:.1f},{ay - 4} l4.5,4 l-4.5,4" fill="none" stroke="{t["accent"]}" '
            f'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
        )
        p, _ = text_paths(cfg["tracked"], MONO_B, 11, ax + 8 + gap, py + 17, t["accent"], letterspace_px=1.4)
        S.append(p)

    # Copy block, left.
    x0 = 64
    p, _ = text_paths(cfg["eyebrow"], MONO_B, 13, x0, 132, t["accent"], letterspace_px=3.2)
    S.append(f'<g class="ty" style="animation-delay:.05s">{p}</g>')
    ns = fit_size(cfg["name"], DISP, 650, base=78)
    p, nw = text_paths(
        cfg["name"], DISP, round(ns, 1), x0, 238, t["ink"], letterspace_px=-1.0,
    )
    S.append(f'<g class="ty" style="animation-delay:.13s">{p}</g>')
    for i, line in enumerate(cfg["tagline"]):
        p, _ = text_paths(line, SANS_R, 19.5, x0, 288 + i * 26.5, t["mist"])
        S.append(f'<g class="ty" style="animation-delay:{0.24 + i * 0.06:.2f}s">{p}</g>')
    S.append(f'<g class="ty" style="animation-delay:.40s">')
    S.append(f'<rect x="{x0}" y="357" width="20" height="2.4" fill="{t["accent"]}"/>')
    p, _ = text_paths(cfg["meta"], MONO_B, 12.5, x0 + 30, 364, t["faint"], letterspace_px=1.9)
    S.append(p)
    S.append("</g>")

    S.append("</g>")
    # Hairline frame with the same rounded corners as the clip.
    S.append(
        f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="{RAD - 1}" fill="none" '
        f'stroke="{t["line"]}" stroke-opacity="{t["line_op"]}" stroke-width="1.5"/>'
    )
    S.append("</svg>")
    return "".join(S)


if __name__ == "__main__":
    import xml.dom.minidom as m

    out = Path(CONFIG["outdir"])
    out.mkdir(parents=True, exist_ok=True)
    for th in CONFIG["themes"]:
        svg = build(th, CONFIG)
        m.parseString(svg.encode("utf-8"))  # fail if the SVG is not well-formed
        path = out / f"hero-{th}.svg"
        path.write_text(svg, encoding="utf-8")
        print(f"{path.relative_to(ROOT)}  ({len(svg) // 1024} KB)")
