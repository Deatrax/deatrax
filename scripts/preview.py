#!/usr/bin/env python3
"""Build preview/index.html: every theme laid out the way the README renders on GitHub."""
import base64
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from themes import THEMES as ALL, CARDS, ROOT, build  # noqa: E402

THEMES = {k: ALL[k] for k in (sys.argv[1:] or ALL)}
STATS = {"paper-adaptive": "default",   # stat-card theme that matches each panel theme
    "native": "github_dark", "adaptive": "transparent", "terminal": "chartreuse-dark",
    "aurora": "radical", "paper": "default",
}


def uri(svg):
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


def load(theme, name, mode):
    s = open(os.path.join(ROOT, "assets", "themes", theme, name)).read()
    m = re.search(r"@media \(prefers-color-scheme:dark\)\{(.*)\}</style>", s, re.S)
    if m:  # a data-URI <img> follows the OS, so pin the mode for the preview
        s = s.replace(m.group(0), (m.group(1) if mode == "dark" else "") + "</style>")
    return uri(s)


def section(theme, mode):
    i = lambda n: load(theme, n, mode)  # noqa: E731
    st = STATS[theme]
    cards = ""
    for a, b in zip(CARDS[::2], CARDS[1::2]):
        cards += (f'<p align="center"><img src="{i("card-" + a[0] + ".svg")}" width="49%"/>&nbsp;&nbsp;'
                  f'<img src="{i("card-" + b[0] + ".svg")}" width="49%"/></p>')
    return f'''
<p align="center"><img src="{i("hero.svg")}" width="100%"/></p>
<p align="center"><img src="{i("about.svg")}" width="100%"/></p>
<h2>Featured Projects</h2>
{cards}
<p align="center"><img src="{i("achievements.svg")}" width="100%"/></p>
<p align="center"><img src="{i("research.svg")}" width="100%"/></p>
<h2>GitHub Stats</h2>
<p align="center" class="stats"><span class="ph">Top languages card ({st} theme)<br><small>loads live on GitHub</small></span>&nbsp;&nbsp;<span class="ph">Streak card ({st} theme)<br><small>loads live on GitHub</small></span></p>'''


def main():
    for t in THEMES:
        build(t)
    tabs = "".join(f'<button data-t="{k}">{v["name"]}</button>' for k, v in THEMES.items())
    blurbs = {k: v["blurb"] for k, v in THEMES.items()}
    bodies = "".join(
        f'<article class="readme" data-t="{t}" data-m="{m}">{section(t, m)}</article>'
        for t in THEMES for m in ("dark", "light"))
    page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Deatrax profile README: theme options</title>
<style>
:root{{--bg:#0d1117;--fg:#f0f6fc;--mut:#9198a1;--bd:#30363d;--chip:#21262d}}
body.light{{--bg:#ffffff;--fg:#1f2328;--mut:#59636e;--bd:#d1d9e0;--chip:#f6f8fa}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--fg);font:15px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif;transition:background .2s}}
header{{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--bd);padding:14px 20px;display:flex;flex-wrap:wrap;gap:10px;align-items:center}}
header h1{{font-size:15px;margin:0 12px 0 0;font-weight:600}}
button{{font:inherit;font-size:13px;padding:6px 12px;border-radius:999px;border:1px solid var(--bd);background:var(--chip);color:var(--fg);cursor:pointer}}
button.on{{background:#1f6feb;border-color:#1f6feb;color:#fff}}
.sp{{flex:1}}#blurb{{width:100%;margin:2px 0 0;color:var(--mut);font-size:13px}}
main{{max-width:1012px;margin:24px auto;padding:0 16px}}
.box{{border:1px solid var(--bd);border-radius:6px;padding:24px}}
.readme{{display:none}}.readme.on{{display:block}}
.readme img{{max-width:100%;vertical-align:middle}}
.readme p{{margin:0 0 16px;text-align:center}}
.readme h2{{font-size:1.5em;border-bottom:1px solid var(--bd);padding-bottom:.3em;margin:24px 0 16px;text-align:left}}
.ph{{display:inline-flex;flex-direction:column;justify-content:center;width:47%;height:165px;border:1px dashed var(--bd);border-radius:8px;color:var(--mut);font-size:13px;vertical-align:middle}}
</style></head><body>
<header><h1>Profile README options</h1>{tabs}<span class="sp"></span>
<button id="mode">GitHub light mode</button><p id="blurb"></p></header>
<main><div class="box">{bodies}</div></main>
<script>
const B={blurbs!r};let t="native",m="dark";
function show(){{document.querySelectorAll("header button[data-t]").forEach(b=>b.classList.toggle("on",b.dataset.t===t));
document.querySelectorAll(".readme").forEach(a=>a.classList.toggle("on",a.dataset.t===t&&a.dataset.m===m));
document.body.classList.toggle("light",m==="light");document.getElementById("mode").textContent=m==="dark"?"Switch to GitHub light mode":"Switch to GitHub dark mode";
document.getElementById("blurb").textContent=B[t];}}
document.querySelectorAll("header button[data-t]").forEach(b=>b.onclick=()=>{{t=b.dataset.t;show();}});
document.getElementById("mode").onclick=()=>{{m=m==="dark"?"light":"dark";show();}};show();
</script></body></html>'''
    os.makedirs(os.path.join(ROOT, "preview"), exist_ok=True)
    with open(os.path.join(ROOT, "preview", "index.html"), "w") as f:
        f.write(page)
    print("preview/index.html", len(page) // 1024, "KB")


if __name__ == "__main__":
    main()
