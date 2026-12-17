"""Count public, non-fork repositories by primary language, excluding this profile."""
import json
import subprocess
from collections import Counter
from html import escape
from pathlib import Path

owner = "alikorogluts"
repos = []
for page in range(1, 51):
    url = f"https://api.github.com/users/{owner}/repos?type=owner&per_page=100&page={page}"
    batch = json.loads(subprocess.check_output(["curl", "-fsS", "--retry", "2", "--max-time", "25", url]))
    repos.extend(r for r in batch if not r["fork"] and not r["private"] and r["name"] != owner)
    if len(batch) < 100:
        break
assert repos, "Skip empty response"
langs = Counter(r["language"] for r in repos if r["language"])
top = sorted(langs.items(), key=lambda x: (-x[1], x[0]))[:4]
colors = ["#78ebcf", "#79b8f9", "#f9a785", "#bdadff"]
for tr in [False, True]:
    title = "AÇIK PROJELER" if tr else "PUBLIC PROJECTS"
    caption = "Ana dile göre ilk dört" if tr else "Top four by primary language"
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 160" font-family="Arial,sans-serif">',
           '<rect width="900" height="160" rx="16" fill="#081222"/>',
           f'<text x="30" y="40" font-size="16" letter-spacing="2" fill="#76dfd1">{title}</text>',
           f'<text x="28" y="105" font-size="62" font-weight="bold" fill="#f4f6fb">{len(repos)}</text>',
           f'<text x="30" y="134" font-size="16" fill="#c1ccdb">{caption}</text>']
    for i, (name, n) in enumerate(top):
        x = 292 + 150*i
        svg += [f'<text x="{x}" y="53" font-size="20" fill="#d7e5fa">{escape(name)}</text>',
                f'<text x="{x}" y="99" font-size="36" font-weight="bold" fill="{colors[i]}">{n}</text>',
                f'<rect x="{x}" y="120" width="116" height="7" rx="3" fill="#28354c"/>',
                f'<rect x="{x}" y="120" width="{116*n/top[0][1]:.1f}" height="7" rx="3" fill="{colors[i]}"/>']
    Path("assets/stats" + ("-tr" if tr else "") + ".svg").write_text("\n".join(svg + ["</svg>\n"]))
print(len(repos),top)
