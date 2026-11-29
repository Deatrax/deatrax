#!/usr/bin/env python3
"""Render the README visuals in several themes so they can be compared.

    python3 scripts/themes.py            # all themes -> assets/themes/<theme>/
    python3 scripts/themes.py paper      # one theme

Every SVG uses CSS classes for colour, so a theme is just a palette, a font,
a background and an icon-tile style. Content lives in the CONTENT section.
"""
import os
import re
import sys
from xml.dom import minidom
from xml.sax.saxutils import escape

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from panels import GLYPHS, wrap, text_w  # noqa: E402  (reuse icon set + wrapping)

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
W = 1200
SANS = "'Segoe UI', 'SF Pro Display', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, 'SF Mono', 'Cascadia Code', Menlo, Consolas, 'Liberation Mono', monospace"

# ============================== CONTENT ==============================
HERO_TITLE = "Hi, I'm Sadman Shaharier"
HERO_SUB = "aka Deatrax  ·  CSE @ IUT  ·  Dhaka, Bangladesh"
HERO_TILES = [("ai", "AI / ML"), ("web", "Web"), ("app", "Native Apps"), ("game", "Game"), ("lock", "Cybersecurity")]

ABOUT = [
    ("net",  "Interested in **new ideas involving AI**, **native apps on different platforms**, **web tech** and **cybersecurity**"),
    ("cap",  "Currently learning **Cybersecurity**, **System Development** and **applied AI/ML**"),
    ("team", "Looking to collaborate on **Web & AI projects**, and on **innovative ideas** like new platforms and native software"),
    ("code", "My best work is in **Featured Projects** below; everything else is on my repositories tab"),
    ("pen",  "I write on **Hashnode** at **deatrax.hashnode.dev**"),
    ("mail", "Reach me at **sadmanshaharierm@gmail.com**"),
]

# (slug, glyph, title, meta, description, tags)
CARDS = [
    ("gale", "game", "Gale Surface Ops", "Product lead · NASA Space Apps 2026",
     "Offline Mars habitat ops system: plan a suit-safe EVA on real terrain and replay the 2024 solar storm.",
     ["TypeScript", "React", "Python"]),
    ("fera", "team", "Fera AI", "Team lead · Hack for Humanity 2026",
     "Bangla-first tool for coordinating missing-child cases. AI ranks matches, a human always decides.",
     ["Next.js", "PostgreSQL", "pgvector"]),
    ("odyssey", "web", "ProjectOdyssey", "Project lead · Web · AI",
     "Travel companion with weekly Gemini itineraries, social trip planning and gamified check-ins.",
     ["Next.js", "Express", "Gemini"]),
    ("honeymesh", "lock", "HoneyMesh", "Project lead · Cybersecurity · Distributed systems",
     "Honeypot platform: decoys catch attackers, a rule engine scores threats, analysts get live alerts.",
     ["Spring Boot", "RabbitMQ", "React"]),
    ("thyroai", "ai", "ThyroAI", "Project lead · AI / ML research",
     "How much of a thyroid classifier's accuracy is real biochemistry? Macro-F1 falls from ≈0.88 to ≈0.75 without treatment flags.",
     ["Python", "scikit-learn", "SHAP"]),
    ("peerloop", "app", "PeerLoop", "Project lead · Mobile · Full-stack",
     "Course-community help desk: answers from existing knowledge or routes to the right few people, then escalates.",
     ["Expo", "Next.js", "PostgreSQL"]),
]

# (glyph, event, when, project, detail, badge)   badge = result chip; edit when results are known
ACHIEVEMENTS = [
    ("game", "NASA Space Apps Challenge", "Nov 2026 · Bangladesh", "Gale Surface Ops",
     "Product lead, team CheesySpace · Martian Map challenge", "Submitted"),
    ("team", "Hack for Humanity Bangladesh", "Oct 2026 · AIUB", "Fera AI",
     "Team lead · missing-child case coordination", "Round 2"),
    ("ai", "bdapps Agentic AI Hackathon", "Jul 2026 · IUT 12th ICT Fest", "AgriSense AI",
     "Agent infra, tools, RAG and deployment · team Anti-b2b SaaS Club", None),
    ("web", "SciBlitz AI Challenge", "2026 · Track A, Health & Society", "MatriSense",
     "Bangla maternal-health triage · team IUT_Epoch22", None),
]

RESEARCH_SCOPE = "NLP for mental health  ·  LLM evaluation & reliability  ·  Bangla NLP  ·  explainable ML in health"
# (status, title, description, tags)
RESEARCH = [
    ("Completed", "TherapyLM: classical ML vs LLMs for mental-health text",
     "6 LLMs (OpenAI, Gemini, local open-weight) against TF-IDF + SVM / RF / XGBoost on ~50.7k posts, 7 classes; read as agreement with proxy labels, not diagnosis.",
     ["CSE 4610 Design Project", "Python", "scikit-learn"]),
    ("In progress", "Systematic review: NLP & LLMs for mental-health analysis",
     "PRISMA 2020 review of original work, 2020 to 2026, on depression, anxiety and stress, suicide risk, PTSD, bipolar and more.",
     ["Survey", "PRISMA 2020"]),
    ("Completed", "ThyroAI: how much accuracy is real biochemistry?",
     "Ablating treatment flags drops macro-F1 from ≈0.88 to ≈0.75; SHAP shows what the classifier actually leans on.",
     ["Python", "SHAP"]),
    ("Proposal", "Thesis: LLMs as judges in ambiguous conflicts",
     "Do chatbots side with whoever asks, notice masked depression, or invent clinical advice? Bangla vignettes, psychiatrist-labelled.",
     ["Bangla NLP", "LLM evaluation"]),
]

# ============================== THEMES ==============================
# classes: t=title x=text b=bold m=muted a=accent  ig=icon glyph  cf/cs=card fill/stroke  pf/ps/pt=pill
THEMES = {
    "native": dict(
        name="Native", font=SANS,
        blurb="GitHub's own dark palette with a thin border, so the panels read as part of the page.",
        css=""".bg{fill:#0d1117}.frame{fill:none;stroke:#30363d}.t{fill:#f0f6fc}.x{fill:#9198a1}.b{fill:#f0f6fc}.m{fill:#9198a1}.a{fill:#4493f8}
.ig{color:#f0f6fc}.cf{fill:#151b23}.cs{stroke:#30363d}.pf{fill:#4493f8;fill-opacity:.12}.ps{stroke:#4493f8;stroke-opacity:.35}.pt{fill:#4493f8}
.tile{fill:#21262d;stroke:#3d444d}.rule{fill:#4493f8}""",
        tile="square", tiles=None),
    "adaptive": dict(
        name="Adaptive", font=SANS,
        blurb="No background at all. Text sits on the page and switches between light and dark mode.",
        css=""".bg{fill:none}.frame{fill:none;stroke:none}.t{fill:#1f2328}.x{fill:#59636e}.b{fill:#1f2328}.m{fill:#59636e}.a{fill:#0969da}
.ig{color:#ffffff}.cf{fill:#f6f8fa}.cs{stroke:#d1d9e0}.pf{fill:#0969da;fill-opacity:.08}.ps{stroke:#0969da;stroke-opacity:.3}.pt{fill:#0969da}.rule{fill:#0969da}
@media (prefers-color-scheme:dark){.t,.b{fill:#f0f6fc}.x,.m{fill:#9198a1}.a,.pt{fill:#4493f8}.cf{fill:#151b23}.cs{stroke:#30363d}.pf{fill:#4493f8}.ps{stroke:#4493f8}.rule{fill:#4493f8}}""",
        tile="color", tiles=["#0969da", "#1a7f37", "#8250df", "#bf3989", "#9a6700", "#cf222e"]),
    "terminal": dict(
        name="Terminal", font=MONO,
        blurb="Near-black window with a prompt, monospace type and green/cyan accents. Leans into the cyber side.",
        css=""".bg{fill:#0a0e14}.frame{fill:none;stroke:#1f2a37}.t{fill:#e6edf3}.x{fill:#8b98a9}.b{fill:#7ee787}.m{fill:#56657a}.a{fill:#39c5cf}
.ig{color:#7ee787}.cf{fill:#0d131b}.cs{stroke:#1f2a37}.pf{fill:#7ee787;fill-opacity:.08}.ps{stroke:#7ee787;stroke-opacity:.35}.pt{fill:#7ee787}
.tile{fill:#0f1a14;stroke:#7ee787;stroke-opacity:.45}.rule{fill:#7ee787}.grid{stroke:#ffffff;stroke-opacity:.035}""",
        tile="square", tiles=None),
    "aurora": dict(
        name="Aurora", font=SANS,
        blurb="Dark base with soft violet, teal and amber glows in the corners instead of a starfield.",
        css=""".bg{fill:#0b0b14}.frame{fill:none;stroke:#ffffff;stroke-opacity:.08}.t{fill:#ffffff}.x{fill:#b4b4c8}.b{fill:#ffffff}.m{fill:#8a8aa3}.a{fill:#c4b5fd}
.ig{color:#ffffff}.cf{fill:#ffffff;fill-opacity:.04}.cs{stroke:#ffffff;stroke-opacity:.1}.pf{fill:#ffffff;fill-opacity:.06}.ps{stroke:#ffffff;stroke-opacity:.16}.pt{fill:#e4e4f0}.rule{fill:#c4b5fd}""",
        tile="color", tiles=["#7c3aed", "#0d9488", "#db2777", "#d97706", "#2563eb", "#4f46e5"]),
    "paper": dict(
        name="Paper", font=SANS,
        blurb="Warm off-white card with ink text and one orange accent. Editorial, and stands out on both themes.",
        css=""".bg{fill:#f7f4ee}.frame{fill:none;stroke:#e3ddd2}.t{fill:#1c1917}.x{fill:#57534e}.b{fill:#1c1917}.m{fill:#78716c}.a{fill:#c2410c}
.ig{color:#1c1917}.cf{fill:#ffffff}.cs{stroke:#e7e1d6}.pf{fill:#c2410c;fill-opacity:.08}.ps{stroke:#c2410c;stroke-opacity:.3}.pt{fill:#c2410c}
.tile{fill:#efe9dd;stroke:#e0d8c8}.rule{fill:#c2410c}""",
        tile="square", tiles=None),
    "paper-adaptive": dict(
        name="Paper (adaptive)", font=SANS,
        blurb="Paper in light mode; a warm charcoal version of it in dark mode, so no white flash.",
        css=""".bg{fill:#f7f4ee}.frame{fill:none;stroke:#e3ddd2}.t{fill:#1c1917}.x{fill:#57534e}.b{fill:#1c1917}.m{fill:#78716c}.a{fill:#c2410c}
.ig{color:#1c1917}.cf{fill:#ffffff}.cs{stroke:#e7e1d6}.pf{fill:#c2410c;fill-opacity:.08}.ps{stroke:#c2410c;stroke-opacity:.3}.pt{fill:#c2410c}
.tile{fill:#efe9dd;stroke:#e0d8c8}.rule{fill:#c2410c}
@media (prefers-color-scheme:dark){.bg{fill:#1a1714}.frame{stroke:#38322b}.t,.b{fill:#f5efe6}.x{fill:#c9c0b3}.m{fill:#9a8f81}.a,.pt{fill:#fb923c}.ig{color:#f5efe6}.cf{fill:#221e1a}.cs{stroke:#38322b}.pf{fill:#fb923c;fill-opacity:.1}.ps{stroke:#fb923c;stroke-opacity:.35}.tile{fill:#2b2620;stroke:#3d362e}.rule{fill:#fb923c}}""",
        tile="square", tiles=None),
}


# ============================== DRAWING ==============================
class R:
    def __init__(self, theme):
        self.th = THEMES[theme]
        self.key = theme

    def size(self, s):
        # monospace runs wider
        return s * (1.26 if self.th["font"] == MONO else 1)

    def tw(self, s, size, bold=False):
        return text_w(s, self.size(size), bold)

    def text(self, x, y, s, size, cls, weight=None, anchor=None, ls=None):
        w = f';font-weight:{weight}' if weight else ''
        l = f';letter-spacing:{ls}' if ls else ''
        a = f' text-anchor="{anchor}"' if anchor else ''
        return f'<text x="{x:.0f}" y="{y:.0f}" class="{cls}"{a} style="font-size:{size}px{w}{l}">{escape(s)}</text>'

    def rich(self, x, y, runs, size):
        out = ""
        for i, (w, b) in enumerate(runs):
            gap = "" if i == 0 or w[0] in ",.;:)" else " "
            out += f'<tspan class="{"b" if b else "x"}"{" font-weight=\"600\"" if b else ""}>{gap}{escape(w)}</tspan>'
        return f'<text x="{x}" y="{y}" style="font-size:{size}px">{out}</text>'

    def wrapl(self, s, size, max_w):
        return wrap(s, self.size(size), max_w)

    def tile(self, x, y, s, glyph, k):
        g = GLYPHS[glyph].replace("#e6f0ff", "currentColor")
        sc = s / 84
        if self.th["tile"] == "color":
            c = self.th["tiles"][k % len(self.th["tiles"])]
            box = f'<rect width="{s}" height="{s}" rx="{s * .24:.0f}" fill="{c}"/>'
            ig = 'style="color:#fff"'
        else:
            box = f'<rect width="{s}" height="{s}" rx="{s * .24:.0f}" class="tile"/>'
            ig = 'class="ig"'
        return f'<g transform="translate({x:.0f} {y:.0f})">{box}<g {ig}><g transform="translate({s * .12:.1f} {s * .12:.1f}) scale({sc * .76:.3f})">{g}</g></g></g>'

    def pill(self, x, y, s, size=14, h=26):
        w = self.tw(s, size) + 22
        return (f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h}" rx="{h / 2}" class="pf"/>'
                f'<rect x="{x + .5:.1f}" y="{y + .5:.1f}" width="{w - 1:.0f}" height="{h - 1}" rx="{h / 2}" fill="none" class="ps"/>'
                + self.text(x + w / 2, y + h / 2 + size * .36, s, size, "pt", 600, "middle")), w

    def card(self, x, y, w, h, r=14):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" class="cf"/><rect x="{x + .5}" y="{y + .5}" width="{w - 1}" height="{h - 1}" rx="{r}" fill="none" class="cs"/>'

    def header(self, x, y, s):
        if self.key == "terminal":
            return self.text(x, y, "$ ", 26, "a", 600) + self.text(x + 34, y, s.lower().replace(" ", "_").replace("&", "and"), 26, "t", 600)
        return self.text(x, y, s, 28, "t", 700, ls="-.3px") + f'<rect x="{x}" y="{y + 14}" width="44" height="3" rx="1.5" class="rule"/>'

    def background(self, w, h):
        k, out = self.key, ""
        if k == "aurora":
            out += (f'<defs><radialGradient id="g1" cx=".08" cy=".05" r=".55"><stop offset="0" stop-color="#7c3aed" stop-opacity=".45"/><stop offset="1" stop-color="#7c3aed" stop-opacity="0"/></radialGradient>'
                    f'<radialGradient id="g2" cx=".95" cy=".15" r=".5"><stop offset="0" stop-color="#14b8a6" stop-opacity=".32"/><stop offset="1" stop-color="#14b8a6" stop-opacity="0"/></radialGradient>'
                    f'<radialGradient id="g3" cx=".75" cy="1.05" r=".55"><stop offset="0" stop-color="#f59e0b" stop-opacity=".22"/><stop offset="1" stop-color="#f59e0b" stop-opacity="0"/></radialGradient></defs>'
                    f'<rect width="{w}" height="{h}" class="bg"/><rect width="{w}" height="{h}" fill="url(#g1)"/><rect width="{w}" height="{h}" fill="url(#g2)"/><rect width="{w}" height="{h}" fill="url(#g3)"/>')
        else:
            out += f'<rect width="{w}" height="{h}" class="bg"/>'
        if k == "terminal":
            out += "".join(f'<path d="M{gx} 0V{h}" class="grid"/>' for gx in range(40, w, 40))
            out += "".join(f'<path d="M0 {gy}H{w}" class="grid"/>' for gy in range(40, h, 40))
        return out

    def frame(self, w, h, body, label, chrome=False):
        r = 0 if self.key == "adaptive" else 16
        top = ""
        if chrome and self.key == "terminal":
            top = ('<rect width="%d" height="36" fill="#111821"/>' % w +
                   '<circle cx="22" cy="18" r="6" fill="#ff5f57"/><circle cx="42" cy="18" r="6" fill="#febc2e"/><circle cx="62" cy="18" r="6" fill="#28c840"/>' +
                   self.text(w / 2, 23, "deatrax@github: ~", 13, "m", None, "middle"))
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label, {'"': '&quot;'})}">
<style>text{{font-family:{self.th["font"]}}}{self.th["css"]}</style>
<clipPath id="clip"><rect width="{w}" height="{h}" rx="{r}"/></clipPath>
<g clip-path="url(#clip)">{self.background(w, h)}{top}{body}</g>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{r}" class="frame"/>
</svg>'''


# ============================== PANELS ==============================
def hero(r):
    p, mono = [], r.key == "terminal"
    y0 = 36 if mono else 0
    if mono:
        p.append(r.text(64, y0 + 66, "$ whoami", 20, "a", 600))
    ty = y0 + (118 if mono else 112)
    p.append(r.text(64, ty, HERO_TITLE, 56 if not mono else 48, "t", 700, ls="-1px" if not mono else None))
    p.append(r.text(66, ty + 42, HERO_SUB, 21 if not mono else 18, "m"))
    x, y, s = 64, ty + 82, 44
    for k, (g, label) in enumerate(HERO_TILES):
        cw = s + 12 + r.tw(label, 17, True) + 22
        p.append(r.card(x, y, round(cw), s + 16, (s + 16) / 2 if r.key != "terminal" else 8))
        p.append(r.tile(x + 8, y + 8, s, g, k))
        p.append(r.text(x + 8 + s + 12, y + 8 + s / 2 + 6, label, 17, "t", 600))
        x += cw + 14
    h = y + s + 16 + 48
    return r.frame(W, h, "".join(p), f"{HERO_TITLE}. {HERO_SUB}.", chrome=True)


def about(r):
    p, y, size = [r.header(56, 72, "About Me")], 120, 19
    for k, (g, rich) in enumerate(ABOUT):
        lines = r.wrapl(rich, size, W - 56 - 124)
        p.append(r.tile(56, y, 44, g, k))
        ty = y + 29 - (len(lines) - 1) * 13
        p += [r.rich(124, ty + i * 26, ln, size) for i, ln in enumerate(lines)]
        y += max(60, 44 + len(lines) * 26 - 8)
    label = "About Me. " + " ".join(re.sub(r"\*\*", "", t) + "." for _, t in ABOUT)
    return r.frame(W, y + 28, "".join(p), label)


def project_card(r, c, k):
    slug, g, title, meta, desc, tags = c
    w, h = 590, 236
    p = [r.tile(28, 28, 48, g, k), r.text(92, 52, title, 23, "t", 700), r.text(92, 76, meta, 14.5, "m")]
    lines = r.wrapl(desc, 16.5, w - 56)
    p += [r.rich(28, 118 + i * 24, ln, 16.5) for i, ln in enumerate(lines[:3])]
    x = 28
    for t in tags:
        s, pw = r.pill(x, h - 48, t, 13)
        p.append(s)
        x += pw + 8
    return r.frame(w, h, "".join(p), f"{title}. {meta}. {desc}")


def achievements(r):
    p = [r.header(56, 72, "Hackathons & Achievements")]
    cw, ch, gx, gy, x0, y0 = 530, 150, 28, 24, 56, 116
    for k, (g, ev, when, proj, det, badge) in enumerate(ACHIEVEMENTS):
        x, y = x0 + (k % 2) * (cw + gx), y0 + (k // 2) * (ch + gy)
        p.append(r.card(x, y, cw, ch))
        p.append(r.tile(x + 22, y + 22, 44, g, k))
        p.append(r.text(x + 80, y + 42, ev, 19, "t", 700))
        if when:
            p.append(r.text(x + 80, y + 64, when, 14, "m"))
        p.append(r.text(x + 22, y + 100, proj, 17, "a", 600))
        dl = r.wrapl(det, 14.5, cw - 44)
        p.append(r.rich(x + 22, y + 126, dl[0] if dl else [], 14.5))
        if badge:
            bw = r.tw(badge, 13) + 22
            s, _ = r.pill(x + cw - 22 - bw, y + 24, badge, 13)
            p.append(s)
    h = y0 + ((len(ACHIEVEMENTS) + 1) // 2) * (ch + gy) - gy + 44
    label = "Hackathons and achievements. " + " ".join(f"{e[1]}: {e[3]} ({e[5] or ''})." for e in ACHIEVEMENTS)
    return r.frame(W, h, "".join(p), label)


def research(r):
    p = [r.header(56, 72, "Research")]
    p.append(r.text(56, 122, "Scope", 14, "m", 700, ls="1.5px"))
    p.append(r.text(120, 122, RESEARCH_SCOPE, 17, "t", 600))
    y = 156
    for k, (status, title, desc, tags) in enumerate(RESEARCH):
        lines = r.wrapl(desc, 16, W - 112 - 170)
        ch = 74 + len(lines) * 23 + 30
        p.append(r.card(56, y, W - 112, ch))
        s, _ = r.pill(80, y + 24, status, 12.5)
        p.append(s)
        p.append(r.text(80 + 120, y + 43, title, 19, "t", 700))
        p += [r.rich(200, y + 74 + i * 23, ln, 16) for i, ln in enumerate(lines)]
        p.append(r.text(200, y + ch - 22, "  ·  ".join(tags), 13, "m"))
        y += ch + 16
    label = "Research. Scope: " + RESEARCH_SCOPE + ". " + " ".join(f"{t[1]} ({t[0]}): {t[2]}" for t in RESEARCH)
    return r.frame(W, y + 28, "".join(p), label)


def build(theme):
    r = R(theme)
    out = os.path.join(ROOT, "assets", "themes", theme)
    os.makedirs(out, exist_ok=True)
    files = {"hero.svg": hero(r), "about.svg": about(r), "achievements.svg": achievements(r), "research.svg": research(r)}
    for k, c in enumerate(CARDS):
        files[f"card-{c[0]}.svg"] = project_card(r, c, k)
    for name, svg in list(files.items()):
        m = re.search(r"@media \(prefers-color-scheme:dark\)\{(.*)\}</style>", svg, re.S)
        if m:  # GitHub's <picture> follows the viewer's GitHub theme, so ship pinned copies too
            base = name[:-4]
            files[f"{base}-light.svg"] = svg.replace(m.group(0), "</style>")
            files[f"{base}-dark.svg"] = svg.replace(m.group(0), m.group(1) + "</style>")
    for name, svg in files.items():
        path = os.path.join(out, name)
        with open(path, "w") as f:
            f.write(svg)
        minidom.parse(path)  # valid XML
    return list(files)


if __name__ == "__main__":
    for t in (sys.argv[1:] or THEMES):
        print(t, build(t))
