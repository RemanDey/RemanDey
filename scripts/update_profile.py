#!/usr/bin/env python3
"""Refresh the live parts of the profile README.

Reads public GitHub data, then rewrites:
  * assets/telemetry.svg      activity, streaks and language usage
  * README.md                 the RECENT (repositories) and VIDEOS (YouTube) blocks

Uses only the standard library. In GitHub Actions it authenticates with
GITHUB_TOKEN; locally, without that variable, it goes through the gh CLI:
    python3 scripts/update_profile.py
"""
import base64
import json
import os
import re
import subprocess
import sys
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import date
from html import escape
from pathlib import Path

USER = "RemanDey"
ROOT = Path(__file__).resolve().parent.parent
RECENT_COUNT = 5
YOUTUBE_CHANNEL = "UC_XbKMKaWCggIzCP-VDWm-w"  # youtube.com/@reman_dey
VIDEO_COUNT = 3
LANGUAGE_COUNT = 6
# GitHub reports these as languages, but they are build or config files.
NOT_LANGUAGES = {"Procfile", "Dockerfile", "Makefile", "CMake", "Batchfile"}

# Only public, non-fork repositories are ever requested.
QUERY = """
query($login: String!, $cursor: String) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
    repositories(first: 100, after: $cursor, ownerAffiliations: OWNER,
                 privacy: PUBLIC, isFork: false,
                 orderBy: {field: PUSHED_AT, direction: DESC}) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes {
        name url description pushedAt
        primaryLanguage { name }
        languages(first: 10) { nodes { name } }
      }
    }
  }
}
"""


def graphql(variables):
    """Run QUERY with GITHUB_TOKEN if it is set, otherwise through the gh CLI."""
    body = json.dumps({"query": QUERY, "variables": variables}).encode()
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        request = urllib.request.Request(
            "https://api.github.com/graphql",
            data=body,
            headers={
                "Authorization": f"Bearer {token}",
                "User-Agent": "profile-readme-updater",
            },
        )
        with urllib.request.urlopen(request, timeout=30) as response:
            payload = json.load(response)
    else:
        result = subprocess.run(["gh", "api", "graphql", "--input", "-"],
                                input=body, stdout=subprocess.PIPE, check=True)
        payload = json.loads(result.stdout)
    if payload.get("errors"):
        raise SystemExit(f"GitHub API error: {payload['errors']}")
    return payload["data"]["user"]


def fetch():
    """Return (contribution calendar, public repositories)."""
    repos, cursor = [], None
    while True:
        user = graphql({"login": USER, "cursor": cursor})
        repos += user["repositories"]["nodes"]
        page = user["repositories"]["pageInfo"]
        if not page["hasNextPage"]:
            return user["contributionsCollection"]["contributionCalendar"], repos
        cursor = page["endCursor"]


def streaks(days):
    """Return (current, longest) runs of active days. A quiet today is not a break."""
    longest = run = 0
    for count in days:
        run = run + 1 if count else 0
        longest = max(longest, run)
    if days and days[-1] == 0:
        days = days[:-1]
    current = 0
    for count in reversed(days):
        if not count:
            break
        current += 1
    return current, longest


def font_css():
    """JetBrains Mono as inline @font-face rules: images on GitHub cannot load web fonts."""
    rules = []
    for name, weight in (("Regular", "400"), ("Bold", "600 700")):
        data = (ROOT / "assets" / "fonts" / f"JetBrainsMono-{name}.woff2").read_bytes()
        rules.append("@font-face{font-family:'JBM Embedded';font-weight:" + weight
                     + ";src:url(data:font/woff2;base64,"
                     + base64.b64encode(data).decode() + ") format('woff2')}")
    return "\n".join(rules)


def render_svg(calendar, repos):
    weeks = [
        (week["contributionDays"][0]["date"],
         sum(day["contributionCount"] for day in week["contributionDays"]))
        for week in calendar["weeks"]
    ]
    days = [d["contributionCount"] for w in calendar["weeks"] for d in w["contributionDays"]]
    current, longest = streaks(days)
    languages = Counter(
        language["name"] for repo in repos for language in repo["languages"]["nodes"]
        if language["name"] not in NOT_LANGUAGES
    ).most_common(LANGUAGE_COUNT)

    out = []
    add = out.append
    add('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 400" role="img" '
        'aria-labelledby="t d">')
    add('<title id="t">GitHub telemetry for Reman Dey</title>')
    add(f'<desc id="d">{calendar["totalContributions"]} contributions in the last year, '
        f'current streak {current} days, longest streak {longest} days, '
        f'{len(repos)} public projects.</desc>')
    add("<style>\n" + font_css() + """
text{font-family:'JBM Embedded','JetBrains Mono',monospace;fill:#c9d1d9}
.n{font-size:34px;font-weight:700;fill:#f0f6fc}.l{font-size:13px;fill:#9da7b3}
.h{font-size:15px;font-weight:600;fill:#f0f6fc}.s{font-size:13px;fill:#9da7b3}
.b{fill:#e06c3b;transform-box:fill-box}
.v{transform-origin:bottom;animation:up .7s ease-out both}
.w{transform-origin:left;animation:out .8s ease-out both}
@keyframes up{from{transform:scaleY(0)}}@keyframes out{from{transform:scaleX(0)}}
@media(prefers-reduced-motion:reduce){.v,.w{animation:none}}
</style>""")
    add('<rect width="1000" height="400" rx="12" fill="#0d1117"/>')
    add('<rect x=".5" y=".5" width="999" height="399" rx="12" fill="none" stroke="#30363d"/>')

    tiles = [
        (calendar["totalContributions"], "contributions, last 12 months"),
        (current, "day current streak"),
        (longest, "day longest streak"),
        (len(repos), "public projects"),
    ]
    for i, (value, label) in enumerate(tiles):
        x = 40 + i * 240
        add(f'<text class="n" x="{x}" y="62">{value:,}</text>')
        add(f'<text class="l" x="{x}" y="86">{label}</text>')
    add('<path d="M40 112H960" stroke="#21262d"/>')

    # Weekly contributions: one series, one hue, peak labelled directly.
    left, base, height, width = 40, 350, 160, 540
    peak = max((count for _, count in weeks), default=0) or 1
    step = width / len(weeks)
    add('<text class="h" x="40" y="145">Contributions per week</text>')
    add(f'<path d="M{left} {base}H{left + width}" stroke="#30363d"/>')
    peak_index = max(range(len(weeks)), key=lambda i: weeks[i][1])
    seen_month, last_label = None, -99
    for i, (start, count) in enumerate(weeks):
        x = left + i * step
        day = date.fromisoformat(start)
        if day.month != seen_month:
            if seen_month is not None and i - last_label >= 8 and i < len(weeks) - 2:
                add(f'<text class="s" x="{x:.1f}" y="370">{day:%b}</text>')
                last_label = i
            seen_month = day.month
        if not count:
            continue
        bar = max(3, count / peak * height)
        radius = min(3, bar / 2)
        add(f'<path class="b v" style="animation-delay:{i * 12}ms" '
            f'd="M{x:.1f} {base}v{-(bar - radius):.1f}q0 {-radius:.1f} {radius:.1f} {-radius:.1f}'
            f'h{step - 2 - 2 * radius:.1f}q{radius:.1f} 0 {radius:.1f} {radius:.1f}'
            f'v{bar - radius:.1f}z"/>')
    peak_x = min(max(left + (peak_index + .5) * step, left + 40), left + width - 40)
    add(f'<text class="s" x="{peak_x:.1f}" y="{base - height - 8}" '
        f'text-anchor="middle">peak {peak}</text>')

    # Languages: how many public projects use each one.
    add('<text class="h" x="640" y="145">Projects using each language</text>')
    top = languages[0][1] if languages else 1
    for i, (name, count) in enumerate(languages):
        y = 172 + i * 33
        bar = max(6, count / top * 140)
        add(f'<text class="l" x="640" y="{y + 12}">{escape(name)}</text>')
        add(f'<rect class="b w" style="animation-delay:{i * 80}ms" x="785" y="{y}" '
            f'width="{bar:.1f}" height="15" rx="4"/>')
        add(f'<text class="l" x="{785 + bar + 9:.1f}" y="{y + 12}">{count}</text>')
    add("</svg>")
    return "\n".join(out) + "\n"


def render_recent(repos):
    """Latest projects. A repo with no description or no code yet is left out."""
    rows = ["| Project | What it is | Language | Last push |", "|:--|:--|:--|:--|"]
    picked = [r for r in repos
              if r["description"] and r["primaryLanguage"] and r["name"] != USER]
    for repo in picked[:RECENT_COUNT]:
        text = " ".join(repo["description"].split())
        if len(text) > 110:
            text = text[:110].rsplit(" ", 1)[0].rstrip(".,;:") + "…"
        text = escape(text, quote=False).replace("|", "\\|")
        language = repo["primaryLanguage"]["name"]
        pushed = date.fromisoformat(repo["pushedAt"][:10])
        rows.append(f"| [**{repo['name']}**]({repo['url']}) | {text} | {language} "
                    f"| {pushed.day}&nbsp;{pushed:%b}&nbsp;{pushed.year} |")
    return "\n".join(rows)


def render_videos():
    """Newest YouTube uploads, or None if the feed is unavailable."""
    url = f"https://www.youtube.com/feeds/videos.xml?channel_id={YOUTUBE_CHANNEL}"
    atom = "{http://www.w3.org/2005/Atom}"
    try:
        with urllib.request.urlopen(url, timeout=30) as response:
            entries = ET.fromstring(response.read()).findall(f"{atom}entry")
    except (OSError, ET.ParseError) as error:
        print(f"YouTube feed unavailable, keeping the old list: {error}", file=sys.stderr)
        return None
    rows = []
    for entry in entries[:VIDEO_COUNT]:
        video = entry.findtext("{http://www.youtube.com/xml/schemas/2015}videoId")
        title = " ".join(entry.findtext(f"{atom}title").split())
        title = re.sub(r"([\\\[\]*_`|])", r"\\\1", escape(title, quote=False))
        day = date.fromisoformat(entry.findtext(f"{atom}published")[:10])
        rows.append(f"- [{title}](https://youtu.be/{video}) ({day.day} {day:%b %Y})")
    return "\n".join(rows) or None


def replace_block(text, name, content):
    """Swap what sits between <!-- name:START --> and <!-- name:END -->."""
    block = f"<!-- {name}:START -->\n{content}\n<!-- {name}:END -->"
    text, found = re.subn(rf"<!-- {name}:START -->.*?<!-- {name}:END -->",
                          lambda _: block, text, flags=re.S)
    if found != 1:
        raise SystemExit(f"README.md must contain exactly one {name} marker pair")
    return text


def main():
    calendar, repos = fetch()
    (ROOT / "assets" / "telemetry.svg").write_text(render_svg(calendar, repos), "utf-8")

    readme = ROOT / "README.md"
    text = replace_block(readme.read_text("utf-8"), "RECENT", render_recent(repos))
    videos = render_videos()
    if videos:
        text = replace_block(text, "VIDEOS", videos)
    readme.write_text(text, "utf-8")


if __name__ == "__main__":
    main()
