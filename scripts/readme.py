#!/usr/bin/env python3
"""Regenerate the visual parts of README.md for one theme.

    python3 scripts/readme.py adaptive          # or: paper-adaptive

Renders the theme's SVGs, then rewrites everything above "## More projects"
and the stats block. The More projects table and Tech Proficiency stay as you
edited them.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from themes import ACHIEVEMENTS, CARDS, HERO_SUB, HERO_TITLE, RESEARCH, ROOT, build  # noqa: E402

LINKS = {
    "gale": "https://github.com/tashobi02/Gale-Surface-Ops",
    "fera": "https://github.com/tashobi02/Fera-AI",
    "odyssey": "https://github.com/Deatrax/ProjectOdyssey",
    "honeymesh": "https://github.com/Deatrax/HoneyMesh",
    "thyroai": "https://github.com/Deatrax/ThyroAI",
    "peerloop": "https://github.com/Deatrax/PeerLoop",
}
RESEARCH_LINKS = [
    ("TherapyLM", "https://github.com/Deatrax/TherapyLM-Design-Project"),
    ("ThyroAI", "https://github.com/Deatrax/ThyroAI"),
]
ACH_LINKS = [
    ("Gale Surface Ops", "https://github.com/tashobi02/Gale-Surface-Ops"),
    ("Fera AI", "https://github.com/tashobi02/Fera-AI"),
    ("AgriSense AI", "https://github.com/Deatrax/Anti-b2b-SaaS-Club_AgriSense"),
    ("MatriSense", "https://github.com/Prince02031/MatriSense"),
]


def pic(theme, name, alt, width="100%"):
    """<picture> that follows the viewer's GitHub theme (light/dark)."""
    d = f"assets/themes/{theme}"
    alt = alt.replace('"', "&quot;")
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="{d}/{name}-dark.svg" />'
            f'<source media="(prefers-color-scheme: light)" srcset="{d}/{name}-light.svg" />'
            f'<img src="{d}/{name}-dark.svg" alt="{alt}" width="{width}" /></picture>')


def themed(src_dark, src_light, alt, extra=""):
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="{src_dark}" />'
            f'<source media="(prefers-color-scheme: light)" srcset="{src_light}" />'
            f'<img src="{src_dark}" alt="{alt}" {extra}/></picture>')


def top(theme):
    cards = []
    for a, b in zip(CARDS[::2], CARDS[1::2]):
        cell = lambda c: f'<a href="{LINKS[c[0]]}">{pic(theme, "card-" + c[0], c[2] + ". " + c[4], "49%")}</a>'  # noqa: E731
        cards.append(f'<p align="center">\n  {cell(a)}&nbsp;\n  {cell(b)}\n</p>')
    return f'''<div align="center">
  {pic(theme, "hero", f"{HERO_TITLE}. {HERO_SUB}.")}
</div>

<div align="center">
  <a href="https://github.com/Deatrax">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=3000&pause=1000&color=2F81F7&center=true&vCenter=true&width=680&lines=Native+%26+Web+Application+Builder+%F0%9F%9B%A0%EF%B8%8F;AI%2FML+%26+Applied+AI+Enthusiast+%F0%9F%A4%96;Game+Dev+%26+Cybersecurity+Explorer+%F0%9F%8E%AE;Striving+to+create+the+next+best+thing+%F0%9F%9A%80" alt="Animated developer tagline" />
  </a>
</div>

<p align="center">
  <a href="https://github.com/Deatrax?tab=repositories">
    <img src="https://img.shields.io/badge/GitHub-Portfolio-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Portfolio" />
  </a>
  <a href="https://deatrax.hashnode.dev" target="_blank">
    <img src="https://img.shields.io/badge/Hashnode-2962FF?style=for-the-badge&logo=hashnode&logoColor=white" alt="Hashnode blog" />
  </a>
  <a href="mailto:sadmanshaharierm@gmail.com">
    <img src="https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" />
  </a>
  <br />
  <img src="https://komarev.com/ghpvc/?username=deatrax&label=Profile%20views&color=0e75b6&style=for-the-badge" alt="Profile views" />
</p>

<a id="about-me"></a>
<p align="center">
  {pic(theme, "about", "About Me")}
</p>

<a id="featured-projects"></a>
## Featured Projects

{chr(10).join(cards)}

<p align="center"><sub>Gale Surface Ops and Fera AI are team projects hosted on a teammate's account (<a href="https://github.com/tashobi02">@tashobi02</a>). · <a href="#more-projects"><b>More projects ↓</b></a></sub></p>

<a id="more-projects"></a>
'''


def middle(theme):
    # HTML, not Markdown: GitHub doesn't parse Markdown inside a <p>
    a = " · ".join(f'<a href="{u}">{n}</a>' for n, u in ACH_LINKS)
    r = " · ".join(f'<a href="{u}">{n}</a>' for n, u in RESEARCH_LINKS)
    return f'''
<a id="achievements"></a>
<p align="center">
  {pic(theme, "achievements", "Hackathons and achievements: " + "; ".join(f"{e[1]}, {e[3]}" for e in ACHIEVEMENTS))}
</p>
<p align="center"><sub>{a}</sub></p>

<a id="research"></a>
<p align="center">
  {pic(theme, "research", "Research: " + "; ".join(f"{t[1]} ({t[0]})" for t in RESEARCH))}
</p>
<p align="center"><sub>{r}</sub></p>

'''


TROPHY = ('## GitHub Trophies\n<p align="center">\n  <a href="https://github.com/ryo-ma/github-profile-trophy">\n    '
          + themed("https://github-profile-trophy-blush-xi.vercel.app/?username=deatrax&row=1&column=8&margin-w=15&margin-h=15&theme=darkhub&no-bg=true&no-frame=true",
                   "https://github-profile-trophy-blush-xi.vercel.app/?username=deatrax&row=1&column=8&margin-w=15&margin-h=15&theme=flat&no-bg=true&no-frame=true",
                   "GitHub trophies") + "\n  </a>\n</p>\n")

# Both cards are 495x190 so they scale to the same height side by side.
# top-langs compact + hide_progress height = 90 + round(n/2)*25 - 25 -> 10 langs = 190
LANGS = "https://github-stats-extended.vercel.app/api/top-langs?username=deatrax&layout=compact&hide_progress=true&langs_count=10&card_width=495"
STREAK = "https://github-readme-streak-stats.herokuapp.com/?user=deatrax&card_width=495&card_height=190"
GRAPH = "https://github-readme-activity-graph-lake-five.vercel.app/graph?username=deatrax&hide_border=true"
STATS = f'''## GitHub Stats

<p align="center">
  {themed(LANGS + "&theme=github_dark&border_color=30363d", LANGS + "&theme=default&border_color=d1d9e0", "Top languages", 'width="49%" ')}&nbsp;
  {themed(STREAK + "&theme=github-dark-blue&border=30363d", STREAK + "&theme=default&border=d1d9e0", "GitHub streak", 'width="49%" ')}
</p>

<p align="center">
  <a href="https://github.com/ashutosh00710/github-readme-activity-graph">
    {themed(GRAPH + "&theme=github-compact", GRAPH + "&theme=minimal", "Deatrax's GitHub activity graph", 'width="100%" ')}
  </a>
</p>
'''


def main(theme):
    build(theme)
    path = os.path.join(ROOT, "README.md")
    src = open(path).read()
    start = src.index("## More projects")
    end = src.index("</details>", start) + len("</details>")  # stop at the dropdown so reruns don't duplicate panels
    more = src[start:end]
    tech = src[src.index("## Tech Proficiency"):src.index("## GitHub Stats")]
    out = top(theme) + more.rstrip() + "\n" + middle(theme) + TROPHY + "\n" + tech.rstrip() + "\n\n" + STATS
    open(path, "w").write(out)
    print("README.md written with theme", theme)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "adaptive")
