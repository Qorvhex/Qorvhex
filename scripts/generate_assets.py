#!/usr/bin/env python3
"""Generate every profile asset locally as SVG files inside this repo.

No external image services are used at render time: the README only points
at files in assets/. A scheduled GitHub Action reruns this script with the
repo's own GITHUB_TOKEN and commits refreshed cards, so stars and stats
stay current without any third-party rate limits.
"""
import json
import os
import textwrap
import urllib.request
from collections import Counter
from xml.sax.saxutils import escape

USER = "Qorvhex"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")

BG = "#0D1117"
CARD = "#11161D"
BORDER = "#30363D"
TEXT = "#E6EDF3"
MUTED = "#9AA7B4"
ACCENT = "#0EA5A4"
NAVY = "#0E2A47"
DEEP = "#0B1026"
FONT = "Segoe UI, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

FEATURED = ["TWP", "Bifrost", "QobearVPN", "CloudPress"]
DESCRIPTIONS = {
    "TWP": "Telegram Worker Proxy core, actively maintained",
    "Bifrost": "Ultra-lightweight Android bridge routing Telegram traffic through Cloudflare Workers, without VpnService",
    "QobearVPN": "Android VPN client",
    "CloudPress": "Tooling for Cloudflare workflows",
}
STACK = [
    ("JS", "JavaScript", "#F7DF1E"), ("TS", "TypeScript", "#3178C6"),
    ("Py", "Python", "#3776AB"), ("Kt", "Kotlin", "#7F52FF"),
    ("CF", "Cloudflare", "#F38020"), ("SQL", "SQLite", "#0EA5A4"),
    ("Git", "Git", "#F05032"), ("GH", "GitHub", "#E6EDF3"),
    ("Doc", "Docker", "#2496ED"), ("Lin", "Linux", "#FCC624"),
]
LANG_COLORS = {
    "JavaScript": "#F1E05A", "Kotlin": "#A97BFF", "Java": "#B07219",
    "HTML": "#E34C26", "Python": "#3572A5", "TypeScript": "#3178C6",
    "CSS": "#663399", "Shell": "#89E051",
}


def api(path):
    req = urllib.request.Request(f"https://api.github.com{path}")
    req.add_header("Accept", "application/vnd.github+json")
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def save(name, svg):
    os.makedirs(ASSETS, exist_ok=True)
    with open(os.path.join(ASSETS, name), "w", encoding="utf-8") as f:
        f.write(svg)
    print("wrote", name)


def banner():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="240" viewBox="0 0 1000 240" role="img" aria-label="Qorvhex">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{DEEP}"/><stop offset=".55" stop-color="{NAVY}"/><stop offset="1" stop-color="{ACCENT}"/>
      <animate attributeName="x1" values="0;.25;0" dur="9s" repeatCount="indefinite"/>
      <animate attributeName="x2" values="1;.75;1" dur="9s" repeatCount="indefinite"/>
    </linearGradient>
  </defs>
  <rect width="1000" height="240" fill="url(#g)"/>
  <g fill="none" stroke="#FFFFFF" stroke-opacity=".14">
    <path d="M0 188 C 180 138, 320 228, 520 182 S 860 128, 1000 178" stroke-width="2">
      <animate attributeName="d" values="M0 188 C 180 138, 320 228, 520 182 S 860 128, 1000 178;M0 172 C 200 222, 340 132, 540 186 S 840 226, 1000 164;M0 188 C 180 138, 320 228, 520 182 S 860 128, 1000 178" dur="8s" repeatCount="indefinite"/>
    </path>
    <path d="M0 214 C 220 168, 380 244, 580 204 S 880 160, 1000 206" stroke-width="1.5"/>
  </g>
  <g fill="#FFFFFF" fill-opacity=".35">
    <circle cx="120" cy="52" r="2"/><circle cx="860" cy="44" r="2.5"/><circle cx="760" cy="92" r="1.6"/><circle cx="210" cy="96" r="1.6"/>
  </g>
  <text x="500" y="112" text-anchor="middle" font-family="{FONT}" font-size="66" font-weight="800" fill="#FFFFFF" letter-spacing="1">Qorvhex</text>
  <text x="500" y="152" text-anchor="middle" font-family="{FONT}" font-size="21" fill="#D7F5F3">Telegram Bots · Cloudflare Workers · AI Automation</text>
</svg>
'''


def typing():
    lines = [
        "I build Telegram bots that run in production",
        "Shops, payments and admin panels, end to end",
        "Edge services on Cloudflare Workers",
        "AI automation for real workflows",
    ]
    slot = 3.4
    total = slot * len(lines)
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="760" height="44" viewBox="0 0 760 44" role="img" aria-label="Intro">
  <style>
    .line {{ font-family: {MONO}; font-size: 20px; font-weight: 600; fill: {ACCENT}; opacity: 0; }}
    .caret {{ fill: {ACCENT}; animation: blink 1s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
''']
    for i in range(len(lines)):
        start = i * slot
        parts.append(
            f"    .l{i} {{ animation: show{i} {total}s linear infinite; }}\n"
            f"    @keyframes show{i} {{ 0%, {start/total*100:.2f}% {{ opacity: 0; }} "
            f"{(start+0.25)/total*100:.2f}%, {(start+slot-0.35)/total*100:.2f}% {{ opacity: 1; }} "
            f"{(start+slot)/total*100:.2f}%, 100% {{ opacity: 0; }} }}\n"
        )
    parts.append("  </style>\n")
    for i, line in enumerate(lines):
        parts.append(f'  <text class="line l{i}" x="380" y="29" text-anchor="middle">{escape(line)}</text>\n')
    parts.append("</svg>\n")
    return "".join(parts)


def badges(total_stars):
    items = [
        ("Open to", "Freelance", ACCENT),
        (f"{total_stars}+", "GitHub Stars", NAVY),
        ("Telegram", "Bots", "#229ED9"),
        ("Cloudflare", "Workers", "#F38020"),
    ]
    x = 8
    out = []
    for left, right, color in items:
        w = 34 + (len(left) + len(right)) * 8.2
        out.append(f'''  <g>
    <rect x="{x}" y="6" width="{w:.0f}" height="34" rx="6" fill="{color}"/>
    <text x="{x + w/2:.0f}" y="28" text-anchor="middle" font-family="{FONT}" font-size="14" font-weight="700" fill="#FFFFFF">{escape(left)} · {escape(right)}</text>
  </g>''')
        x += w + 12
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{x:.0f}" height="46" viewBox="0 0 {x:.0f} 46" role="img" aria-label="Highlights">
{chr(10).join(out)}
</svg>
'''


def project_cards(repos):
    by_name = {r["name"]: r for r in repos}
    card_w, card_h, gap = 452, 128, 16
    width = card_w * 2 + gap
    height = card_h * 2 + gap
    out = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="Selected work">''']
    for i, name in enumerate(FEATURED):
        repo = by_name.get(name, {})
        stars = repo.get("stargazers_count", 0)
        forks = repo.get("forks_count", 0)
        lang = repo.get("language") or ""
        desc = DESCRIPTIONS.get(name) or repo.get("description") or ""
        x = (i % 2) * (card_w + gap)
        y = (i // 2) * (card_h + gap)
        lines = textwrap.wrap(desc, width=58)[:2]
        desc_svg = "".join(
            f'<text x="{x+22}" y="{y+66+j*19}" font-family="{FONT}" font-size="13.5" fill="{MUTED}">{escape(line)}</text>'
            for j, line in enumerate(lines)
        )
        lang_color = LANG_COLORS.get(lang, ACCENT)
        out.append(f'''  <g>
    <rect x="{x}" y="{y}" width="{card_w}" height="{card_h}" rx="12" fill="{CARD}" stroke="{BORDER}"/>
    <rect x="{x}" y="{y}" width="5" height="{card_h}" rx="2.5" fill="{ACCENT}"/>
    <text x="{x+22}" y="{y+36}" font-family="{FONT}" font-size="19" font-weight="700" fill="{ACCENT}">{escape(name)}</text>
    <text x="{x+card_w-22}" y="{y+36}" text-anchor="end" font-family="{FONT}" font-size="15" font-weight="700" fill="{TEXT}">★ {stars}</text>
    {desc_svg}
    <circle cx="{x+28}" cy="{y+card_h-20}" r="6" fill="{lang_color}"/>
    <text x="{x+42}" y="{y+card_h-15}" font-family="{FONT}" font-size="13" fill="{MUTED}">{escape(lang)}</text>
    <text x="{x+150}" y="{y+card_h-15}" font-family="{FONT}" font-size="13" fill="{MUTED}">⑂ {forks} forks</text>
  </g>''')
    out.append("</svg>\n")
    return "\n".join(out)


def stack():
    tile, gap = 76, 12
    width = len(STACK) * tile + (len(STACK) - 1) * gap
    out = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="104" viewBox="0 0 {width} 104" role="img" aria-label="Tech stack">''']
    for i, (short, label, color) in enumerate(STACK):
        x = i * (tile + gap)
        out.append(f'''  <g>
    <rect x="{x}" y="2" width="{tile}" height="72" rx="16" fill="{CARD}" stroke="{BORDER}"/>
    <text x="{x+tile/2}" y="47" text-anchor="middle" font-family="{MONO}" font-size="19" font-weight="800" fill="{color}">{escape(short)}</text>
    <text x="{x+tile/2}" y="94" text-anchor="middle" font-family="{FONT}" font-size="11.5" fill="{MUTED}">{escape(label)}</text>
  </g>''')
    out.append("</svg>\n")
    return "\n".join(out)


def stats(user, repos):
    total_stars = sum(r["stargazers_count"] for r in repos)
    total_forks = sum(r["forks_count"] for r in repos)
    langs = Counter()
    for repo in repos:
        if repo.get("language"):
            langs[repo["language"]] += max(repo["stargazers_count"], 1)
    top = langs.most_common(5)
    total_weight = sum(v for _, v in top) or 1
    numbers = [
        (str(total_stars), "Total stars"),
        (str(len(repos)), "Public repos"),
        (str(total_forks), "Total forks"),
        (str(user.get("followers", 0)), "Followers"),
    ]
    out = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="920" height="196" viewBox="0 0 920 196" role="img" aria-label="GitHub in numbers">
  <rect width="920" height="196" rx="14" fill="{CARD}" stroke="{BORDER}"/>
  <text x="28" y="40" font-family="{FONT}" font-size="18" font-weight="700" fill="{ACCENT}">GitHub in numbers</text>''']
    for i, (value, label) in enumerate(numbers):
        x = 28 + i * 118
        out.append(f'''  <text x="{x}" y="102" font-family="{FONT}" font-size="34" font-weight="800" fill="{TEXT}">{value}</text>
  <text x="{x}" y="128" font-family="{FONT}" font-size="12.5" fill="{MUTED}">{label}</text>''')
    out.append(f'  <line x1="512" y1="24" x2="512" y2="172" stroke="{BORDER}"/>')
    out.append(f'  <text x="540" y="40" font-family="{FONT}" font-size="15" font-weight="700" fill="{TEXT}">Top languages</text>')
    for i, (lang, weight) in enumerate(top):
        y = 66 + i * 26
        pct = weight / total_weight * 100
        bar = max(pct / 100 * 210, 6)
        color = LANG_COLORS.get(lang, ACCENT)
        out.append(f'''  <text x="540" y="{y+4}" font-family="{FONT}" font-size="12.5" fill="{MUTED}">{escape(lang)}</text>
  <rect x="628" y="{y-8}" width="210" height="10" rx="5" fill="{BORDER}"/>
  <rect x="628" y="{y-8}" width="{bar:.0f}" height="10" rx="5" fill="{color}"/>
  <text x="850" y="{y+4}" font-family="{FONT}" font-size="12.5" fill="{MUTED}">{pct:.0f}%</text>''')
    out.append("</svg>\n")
    return "\n".join(out)


def footer():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="90" viewBox="0 0 1000 90" role="img" aria-label="">
  <defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{ACCENT}"/><stop offset=".55" stop-color="{NAVY}"/><stop offset="1" stop-color="{DEEP}"/>
  </linearGradient></defs>
  <path d="M0 34 C 200 84, 360 4, 560 40 S 860 84, 1000 30 L1000 90 L0 90 Z" fill="url(#g)"/>
</svg>
'''


def main():
    user = api(f"/users/{USER}")
    repos = api(f"/users/{USER}/repos?per_page=100&type=owner")
    repos = [r for r in repos if not r.get("fork")]
    total_stars = sum(r["stargazers_count"] for r in repos)
    save("banner.svg", banner())
    save("typing.svg", typing())
    save("badges.svg", badges(total_stars))
    save("projects.svg", project_cards(repos))
    save("stack.svg", stack())
    save("stats.svg", stats(user, repos))
    save("footer.svg", footer())
    print(f"done: {len(repos)} repos, {total_stars} stars")


if __name__ == "__main__":
    main()
