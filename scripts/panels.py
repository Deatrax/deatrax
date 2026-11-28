#!/usr/bin/env python3
"""Render the README intro visuals (hero banner + About panel) as standalone SVGs.

Edit the content below, then run:  python3 scripts/panels.py
Writes assets/banner/hero.svg and assets/panels/about.svg (no network needed).
"""
import os
import random
import re
from xml.dom import minidom
from xml.sax.saxutils import escape

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
W = 1200
FONT = "'Segoe UI', 'SF Pro Display', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
TXT, MUTED, BOLD = "#c9d5ee", "#9fb3d9", "#ffffff"

# ---------- content (**bold** segments are highlighted) ----------
HERO_TITLE = "Hi, I'm Sadman Shaharier"
HERO_SUB = "aka Deatrax  •  Native & Web Apps  •  AI/ML  •  Game  •  Cybersecurity"
HERO_TILES = [("ai", "AI / ML"), ("web", "Web"), ("app", "Native Apps"), ("game", "Game"), ("lock", "Cybersecurity")]

ABOUT = [
    ("net",  "Interested in **new ideas involving AI**, **native apps on different platforms**, **web tech** and **cybersecurity**", None),
    ("cap",  "Currently learning **Cybersecurity**, **System Development** and **applied AI/ML**", None),
    ("team", "Looking to collaborate on **Web & AI projects**, and on **innovative ideas** like new platforms and native software", None),
    ("code", "My best work is in **Featured Projects** below; everything else is on my repositories tab", None),
    ("pen",  "I write on **Hashnode** at **deatrax.hashnode.dev**", "Blog"),
    ("mail", "Reach me at **sadmanshaharierm@gmail.com**", None),
]

# ---------- icon glyphs, drawn in a 0..84 box ----------
ST = 'stroke="#e6f0ff" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"'
DOT = 'fill="#e6f0ff"'
GLYPHS = {
    "net":  '<g stroke="#e6f0ff" stroke-width="3" fill="none"><path d="M20 24L42 42L64 24M20 60L42 42L64 60M20 24V60M64 24V60"/></g>'
            f'<g {DOT}><circle cx="20" cy="24" r="6"/><circle cx="20" cy="60" r="6"/><circle cx="42" cy="42" r="7"/><circle cx="64" cy="24" r="6"/><circle cx="64" cy="60" r="6"/></g>',
    "cap":  f'<g {ST}><path d="M10 34L42 20L74 34L42 48Z"/><path d="M24 41V56C32 64 52 64 60 56V41M74 34V52"/></g>',
    "team": f'<g {ST}><circle cx="42" cy="28" r="9"/><circle cx="18" cy="36" r="6"/><circle cx="66" cy="36" r="6"/><path d="M26 66C26 50 58 50 58 66"/><path d="M8 62C8 52 20 50 26 54M76 62C76 52 64 50 58 54"/></g>',
    "code": f'<g {ST}><path d="M30 28L14 42L30 56M54 28L70 42L54 56M47 22L37 62"/></g>',
    "pen":  f'<g {ST}><path d="M58 14L70 26L30 66L16 70L20 56Z"/><path d="M50 22L62 34"/></g>',
    "mail": f'<g {ST}><rect x="14" y="22" width="56" height="40" rx="6"/><path d="M16 26L42 46L68 26"/></g>',
    "ai":   f'<g {ST}><rect x="24" y="24" width="36" height="36" rx="6"/><rect x="34" y="34" width="16" height="16" rx="2"/><path d="M34 14V24M50 14V24M34 60V70M50 60V70M14 34H24M14 50H24M60 34H70M60 50H70"/></g>',
    "web":  f'<g {ST}><circle cx="42" cy="42" r="26"/><path d="M16 42H68M42 16C30 28 30 56 42 68M42 16C54 28 54 56 42 68"/></g>',
    "app":  f'<g {ST}><rect x="14" y="20" width="56" height="38" rx="5"/><path d="M30 68H54M42 58V68"/></g>',
    "game": f'<g {ST}><path d="M24 30H60C68 30 72 40 74 52C76 62 68 66 62 58L56 50H28L22 58C16 66 8 62 10 52C12 40 16 30 24 30Z"/><path d="M26 40V48M22 44H30"/></g>'
            f'<circle cx="56" cy="40" r="3" {DOT}/><circle cx="62" cy="46" r="3" {DOT}/>',
    "lock": f'<g {ST}><rect x="24" y="38" width="36" height="28" rx="6"/><path d="M31 38V29C31 16 53 16 53 29V38"/></g><circle cx="42" cy="51" r="4" {DOT}/>',
}
TILE_BG = [("#1e3a8a", "#0e7490"), ("#0f766e", "#134e4a"), ("#3730a3", "#1e1b4b"),
           ("#0369a1", "#082f49"), ("#334155", "#0f172a"), ("#1d4ed8", "#0b3a66")]


def text_w(s, size, bold=False):
    # rough width estimate for system sans; leaves slack because viewers' fonts differ
    return len(s) * size * (0.53 if bold else 0.49)


def wrap(rich, size, max_w):
    """Split '**bold** text' into lines of (word, bold) runs that fit max_w."""
    words = []
    for i, part in enumerate(re.split(r"\*\*", rich)):
        words += [(w, i % 2 == 1) for w in part.split()]
    lines, cur, cur_w = [], [], 0.0
    for w, b in words:
        ww = text_w(w + " ", size, b)
        if cur and cur_w + ww > max_w:
            lines.append(cur)
            cur, cur_w = [], 0.0
        cur.append((w, b))
        cur_w += ww
    return lines + [cur] if cur else lines


def line_svg(x, y, runs, size, color=TXT):
    spans = ""
    for i, (w, b) in enumerate(runs):
        gap = "" if i == 0 or w[0] in ",.;:)" else " "
        weight = ' font-weight="600"' if b else ""
        spans += f'<tspan fill="{BOLD if b else color}"{weight}>{gap}{escape(w)}</tspan>'
    return f'<text x="{x}" y="{y}" style="font-size:{size}px">{spans}</text>'


def tile(uid, x, y, size, glyph, k):
    a, b = TILE_BG[k % len(TILE_BG)]
    gid = f"tg{uid}"
    return (f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
            f'<g transform="translate({x} {y})"><rect width="{size}" height="{size}" rx="{size * .22:.0f}" fill="url(#{gid})"/>'
            f'<rect width="{size}" height="{size}" rx="{size * .22:.0f}" fill="none" stroke="#fff" stroke-opacity=".1"/>'
            f'<g transform="scale({size / 84:.3f})">{GLYPHS[glyph]}</g></g>')


def glass(x, y, w, h, r=16):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#ffffff" fill-opacity=".05" stroke="#ffffff" stroke-opacity=".12"/>'


def frame(h, body, label, seed):
    rnd = random.Random(seed)
    dots = "".join(
        f'<circle class="d" cx="{rnd.uniform(10, W - 10):.0f}" cy="{rnd.uniform(10, h - 10):.0f}" r="{rnd.choice([.8, 1.1, 1.5, 2])}" fill="#dbeafe" '
        f'style="--dx:{rnd.uniform(-20, 20):.0f}px;animation-duration:{rnd.uniform(6, 11):.1f}s;animation-delay:-{rnd.uniform(0, 9):.1f}s;opacity:{rnd.uniform(.2, .6):.2f}"/>'
        for _ in range(int(h / 14)))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-label="{escape(label, {'"': '&quot;'})}">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#040b1f"/><stop offset=".6" stop-color="#081a45"/><stop offset="1" stop-color="#0a2d6e"/></linearGradient>
<radialGradient id="halo" cx=".85" cy=".1" r=".7"><stop offset="0" stop-color="#3b82f6" stop-opacity=".28"/><stop offset="1" stop-color="#3b82f6" stop-opacity="0"/></radialGradient>
<linearGradient id="rib" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#93c5fd" stop-opacity="0"/><stop offset=".5" stop-color="#bfdbfe" stop-opacity=".4"/><stop offset="1" stop-color="#93c5fd" stop-opacity="0"/></linearGradient>
<clipPath id="card"><rect width="{W}" height="{h}" rx="20"/></clipPath>
<filter id="soft" x="-10%" y="-50%" width="120%" height="200%"><feGaussianBlur stdDeviation="5"/></filter>
<style>text{{font-family:{FONT}}}.d{{animation:drift ease-in-out infinite alternate}}.r{{animation:sway 16s ease-in-out infinite alternate}}
@keyframes drift{{from{{transform:translate(0,0)}}to{{transform:translate(var(--dx),-14px)}}}}@keyframes sway{{from{{transform:translateX(-50px)}}to{{transform:translateX(50px)}}}}
@media (prefers-reduced-motion:reduce){{.d,.r{{animation:none}}}}</style>
</defs>
<g clip-path="url(#card)">
<rect width="{W}" height="{h}" fill="url(#bg)"/><rect width="{W}" height="{h}" fill="url(#halo)"/>
<g filter="url(#soft)"><path class="r" d="M-100 {h - 30} C 250 {h - 90}, 550 {h + 10}, 850 {h - 50} S 1180 {h - 80}, 1300 {h - 40}" stroke="url(#rib)" stroke-width="3" fill="none"/></g>
{dots}
{body}
</g></svg>'''


def write(rel, svg):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(svg)


def hero():
    h, parts = 340, []
    parts.append(f'<text x="64" y="132" style="font-size:62px;font-weight:700;fill:#fff;letter-spacing:-1px">{escape(HERO_TITLE)}</text>')
    parts.append(f'<text x="66" y="176" style="font-size:22px;fill:{MUTED}">{escape(HERO_SUB)}</text>')
    x, size, gap = 64, 56, 18
    for k, (glyph, label) in enumerate(HERO_TILES):
        cw = 56 + 14 + text_w(label, 17, True) + 26
        parts.append(glass(x, 224, cw, 72, 36))
        parts.append(tile(f"h{k}", x + 8, 232, size, glyph, k))
        parts.append(f'<text x="{x + 8 + size + 12}" y="266" style="font-size:17px;font-weight:600;fill:#fff">{escape(label)}</text>')
        x += cw + gap
    label = f"{HERO_TITLE}. {HERO_SUB.replace(chr(8226), ',')}."
    write("assets/banner/hero.svg", frame(h, "".join(parts), label, 7))


def about():
    parts, y, size = [], 124, 19
    parts.append('<text x="56" y="72" style="font-size:30px;font-weight:600;fill:#fff">About Me</text>')
    parts.append('<rect x="56" y="86" width="130" height="3" rx="1.5" fill="#fff"/>')
    for k, (glyph, rich, chip) in enumerate(ABOUT):
        chip_w = text_w(chip, 15) + 28 if chip else 0
        lines = wrap(rich, size, 1144 - 128 - (chip_w + 24 if chip else 0))
        parts.append(tile(f"a{k}", 56, y, 48, glyph, k))
        ty = y + 24 + 7 - (len(lines) - 1) * 13
        parts += [line_svg(124, ty + i * 26, ln, size) for i, ln in enumerate(lines)]
        if chip:
            parts.append(f'<rect x="{1144 - chip_w:.0f}" y="{y + 10}" width="{chip_w:.0f}" height="28" rx="14" fill="#fff" fill-opacity=".1" stroke="#fff" stroke-opacity=".18"/>'
                         f'<text x="{1144 - chip_w / 2:.0f}" y="{y + 29}" text-anchor="middle" style="font-size:15px;fill:#e6f0ff">{escape(chip)}</text>')
        y += max(64, 48 + len(lines) * 26 - 10)
    label = "About Me. " + " ".join(re.sub(r"\*\*", "", r) + "." for _, r, _ in ABOUT)
    write("assets/panels/about.svg", frame(y + 36, "".join(parts), label, 1))


if __name__ == "__main__":
    hero()
    about()
    for rel in ("assets/banner/hero.svg", "assets/panels/about.svg"):
        minidom.parse(os.path.join(ROOT, rel))  # self-check: valid XML
    print("wrote hero.svg and about.svg")
