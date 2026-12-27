"""Refresh both profile READMEs with python3 scripts/update_profile.py.

Requires an authenticated GitHub CLI for public repository language counts.
The activity calendar uses only the signed-out view. No Git writes or uploads.
"""
import json
import re
import subprocess
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from html import escape
from html.parser import HTMLParser
from itertools import groupby
from pathlib import Path
from urllib.request import Request, urlopen

USER = "eightman999"
ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "profile"


def fetch(url):
    # Deliberately use the signed-out view, even when running on a developer's Mac.
    request = Request(url, headers={"Accept-Language": "en", "User-Agent": f"{USER}-profile"})
    with urlopen(request, timeout=30) as response:
        return response.read().decode()


class Calendar(HTMLParser):
    """Join each GitHub calendar cell to its English tooltip by ID."""

    def __init__(self):
        super().__init__()
        self.dates = {}
        self.counts = {}
        self.current = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "td" and "data-date" in attrs:
            self.dates[attrs["id"]] = date.fromisoformat(attrs["data-date"])
        if tag == "tool-tip":
            self.current = self.dates.get(attrs.get("for"))

    def handle_endtag(self, tag):
        if tag == "tool-tip":
            self.current = None

    def handle_data(self, data):
        if self.current is not None:
            match = re.match(r"(No|[0-9,]+) contributions? on ", data.strip())
            if match:
                number = match[1].replace(",", "")
                self.counts[self.current] = 0 if number == "No" else int(number)


def activity():
    calendar = Calendar()
    calendar.feed(fetch(f"https://github.com/users/{USER}/contributions"))
    # Exclude today's partial count. A column always covers seven complete days.
    today = datetime.now(timezone.utc).date()
    days = [today - timedelta(days=i) for i in range(364, 0, -1)]
    if not set(days).issubset(calendar.counts):
        raise ValueError("Incomplete public calendar. Keeping existing charts.")
    return days, [calendar.counts[day] for day in days]


# gh --paginate updates $endCursor after each page. Keep the public filter
# server-side as gh may be signed in to an account with private access.
QUERY = """
query($endCursor: String) {
  user(login: "eightman999") {
    repositories(first: 50, after: $endCursor, ownerAffiliations: [OWNER],
                 privacy: PUBLIC, orderBy: {field: NAME, direction: ASC}) {
      totalCount
      pageInfo { endCursor hasNextPage }
      nodes {
        name isFork isArchived isPrivate owner { login }
        diskUsage stargazerCount primaryLanguage { name }
        languages(first: 100, orderBy: {field: SIZE, direction: DESC}) {
          totalCount totalSize edges { size node { name } }
        }
      }
    }
  }
}
"""


def repositories(pages):
    """Validate the entire snapshot before making any changes."""
    result = {}
    for index, page in enumerate(pages):
        if page.get("errors"):
            raise ValueError("Incomplete GitHub response")
        connection = page["data"]["user"]["repositories"]
        if connection["pageInfo"]["hasNextPage"] != (index + 1 < len(pages)):
            raise ValueError("Pagination mismatch")
        for repo in connection["nodes"]:
            name = repo["name"]
            if (repo["isPrivate"] is not False or repo["owner"]["login"] != USER or
                    not re.fullmatch(r"[A-Za-z0-9_.-]+", name) or name in result):
                raise ValueError("Unexpected repository, refusing to publish")
            if repo["diskUsage"] is None or repo["diskUsage"] < 0:
                raise ValueError("Disk usage missing")
            langs = repo["languages"]
            sizes = {edge["node"]["name"]: edge["size"] for edge in langs["edges"]}
            if len(sizes) != langs["totalCount"] or sum(sizes.values()) != langs["totalSize"]:
                raise ValueError("Incomplete language breakdown")
            result[name] = repo
    if not result or any(p["data"]["user"]["repositories"]["totalCount"] != len(result)
                         for p in pages):
        raise ValueError("Public repository count changed. Retry with a fresh snapshot.")
    # A repository-scoped token must never replace the catalog with just this repo.
    if USER not in result or len(result) == 1:
        raise ValueError("The public repository list appears to be restricted")
    return sorted(result.values(), key=lambda r: (-r["diskUsage"], r["name"].lower()))


def language_totals(repos):
    totals = Counter()
    for repo in repos:
        for edge in repo["languages"]["edges"]:
            totals[edge["node"]["name"]] += edge["size"]
    return totals


MINT = "#78f6d0"
CREAM = "#fff0d5"
GOLD = "#ffb36b"
MUTED = "#d1c7e4"
PALETTE = [MINT, GOLD, "#ed91b3", "#ad99ff", "#7acaff",
           "#f5dc77", "#fd846e", "#51b6a9", "#988eaf"]


def panel(h, title):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="{2*h}" viewBox="0 0 520 {h}" role="img">',
        f'<title>{escape(title)}</title>',
        f'<rect width="520" height="{h}" rx="7" fill="#211b37"/>',
        '<g font-family="Arial, Helvetica, sans-serif">',
    ]


def label(x, y, value, size=13, color=CREAM, anchor="start", weight=500):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" fill="{color}">{escape(str(value))}</text>')


def rect(x, y, w, h, color):
    return f'<rect x="{x:.2f}" y="{y}" width="{w:.2f}" height="{h}" fill="{color}"/>'


def finish(svg):
    return "\n".join(svg + ["</g>", "</svg>", ""])


def chart(days, counts, language):
    ja = language == "ja"
    weeks = [sum(counts[i:i+7]) for i in range(0, len(counts), 7)]
    peak = max(weeks)
    streak = max((len(list(g)) for active, g in groupby(counts, bool) if active), default=0)
    period = f"{days[0]:%Y.%m.%d} – {days[-1]:%Y.%m.%d}"
    title = "52週間の活動" if ja else "52 weeks on GitHub"
    captions = (["貢献数", "活動日数", "最長連続日数", "直近90日の貢献数"] if ja else
                ["Contributions", "Active days", "Best streak (days)", "Last 90 days"])
    stats = [sum(counts), sum(map(bool, counts)), streak, sum(counts[-90:])]
    svg = panel(187, f"{title} · {period} · {stats[0]:,}")
    svg += [label(18, 25, title, 16, weight=700), label(502, 25, period, 13, MUTED, "end")]
    for i, value in enumerate(stats):
        x = 18 + 123 * i
        svg += [label(x, 58, f"{value:,}", 24, MINT if i == 0 else CREAM, weight=700),
                label(x, 76, captions[i], 12, MUTED)]
    for i, value in enumerate(weeks):
        x = 17 + i * 9.4
        height = max(1, round(58 * value / peak)) if value else 0
        svg += [f'<g><title>{days[7*i]} – {days[7*i+6]} · {value:,}</title>',
                rect(x, 93, 7, 58, "#3a3056"),
                rect(x, 151-height, 7, height, GOLD if value == peak else MINT), '</g>']
    svg.append('<path stroke="#211b37" d="M16 94h488' + 'm-488 4h488' * 13 + '"/>')
    peak_day = days[weeks.index(peak)*7]
    note = f"最多の週　{peak_day:%m/%d}〜　{peak:,} 件" if ja else f"Peak week   {peak_day:%b %d}   ·   {peak:,}"
    svg += [label(18, 173, "週別の貢献数" if ja else "Weekly contributions", 12, MUTED),
            label(502, 173, note, 12, GOLD, "end")]
    return finish(svg)


def language_chart(totals, language):
    ja = language == "ja"
    title = f"言語別のコード量　{len(totals)} 言語" if ja else f"Code by language · {len(totals)} languages"
    total = sum(totals.values())
    top = totals.most_common(8)
    if len(totals) > 8:
        top.append(("その他" if ja else "Other", total - sum(v for _, v in top)))
    svg = panel(151, title)
    svg += [label(18, 26, title, 16, weight=700), label(502, 26, f"{total:,} B", 14, MUTED, "end")]
    offset = 0
    for i, (name, size) in enumerate(top):
        color = PALETTE[i]
        width = 484 * size / (total or 1)
        svg.append(rect(18 + offset, 41, width, 17, color))
        offset += width
        x, y = 18 + 169 * (i % 3), 83 + 25 * (i // 3)
        percent = 100 * size / (total or 1)
        svg += [rect(x, y-10, 10, 10, color), label(x+16, y, name, 14),
                label(x+146, y, f"{percent:.1f}%", 14, color, "end", 700)]
    return finish(svg)


def size_chart(repos, language):
    title = "容量別のリポジトリ数" if language == "ja" else "Repositories by disk usage"
    bins = [10, 100, 1000, 10000, 100000]
    buckets = Counter(sum(r["diskUsage"] >= limit for limit in bins) for r in repos)
    names = ["0–9", "10–99", "100–999", "1,000–9,999", "10,000–99,999", "100,000+"]
    svg = panel(181, title)
    svg += [label(18, 26, title, 16, weight=700), label(502, 26, "KB", 14, MUTED, "end")]
    for i, name in enumerate(names):
        y = 51 + i * 23
        width = 323 * buckets[i] / max(buckets.values(), default=1)
        svg += [label(18, y, name, 14), rect(133, y-10, 323, 10, "#3a3056"),
                rect(133, y-10, width, 10, PALETTE[i]), label(502, y, buckets[i], 14, CREAM, "end")]
    return finish(svg)


def table(rows, ja, full=False):
    headers = ["リポジトリ", "主言語", "容量 (KB)"] if ja else ["Repository", "Primary", "Disk (KB)"]
    alignment = ["---", "---", "---:"]
    if full:
        headers.extend(["コード (B)" if ja else "Code (B)", "★"])
        alignment.extend(["---:", "---:"])
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join(alignment) + " |"]
    for repo in rows:
        name = repo["name"]
        main = (repo["primaryLanguage"] or {}).get("name", "—")
        link = f"[{name}](https://github.com/{USER}/{name})"
        values = [link, escape(main), f'{repo["diskUsage"]:,}']
        if full:
            values.extend([f'{repo["languages"]["totalSize"]:,}', str(repo["stargazerCount"])])
        lines.append("| " + " | ".join(values) + " |")
    return "\n".join(lines)


def breakdown(totals, ja):
    total = sum(totals.values())
    lines = [f"全{len(totals)}言語の内訳" if ja else f"All {len(totals)} languages",
             "| 言語 | コード (B) | 割合 |" if ja else "| Language | Code (B) | Share |"]
    summary = lines.pop(0)
    lines.append("| --- | ---: | ---: |")
    for name, size in totals.most_common():
        ratio = size * 100 / (total or 1)
        percent = "&lt;0.01%" if 0 < ratio < 0.01 else f"{ratio:.2f}%"
        lines.append(f"| {escape(name)} | {size:,} | {percent} |")
    return f"<details>\n<summary>{summary}</summary>\n\n" + "\n".join(lines) + "\n\n</details>"


def section(language, originals, forks, totals, stamp):
    ja = language == "ja"
    n = len(originals)
    classified = sum(bool(r["languages"]["totalSize"]) for r in originals)
    public = n + len(forks)
    stars = sum(r["stargazerCount"] for r in originals)
    top = originals[:8]
    if ja:
        activity_alt = "52週間の活動日数、最長連続日数と週別の貢献数"
        scope = f"**公開リポジトリ {n:,} 件**（フォーク除外）・ **★ {stars:,}** ・ {stamp} UTC"
        caption = f"GitHub が言語を判定できた {classified:,} 件のコードをバイト数で集計しました。"
        title = f"容量上位のリポジトリ {len(top)} 件"
        sizes = "容量ごとの件数"
        link = f"全{public:,}件のサイズ表（フォーク{len(forks):,}件含む）"
        target = "repositories.md"
    else:
        activity_alt = "Active days, longest streak and weekly contributions over 52 weeks"
        scope = f"**{n:,} public repositories** excluding forks · **★ {stars:,}** · {stamp} UTC"
        caption = f"Language shares use code bytes across the {classified:,} repositories GitHub could classify."
        title = f"Top {len(top)} repositories by disk usage"
        sizes = "Repository counts by disk usage"
        link = f"View sizes for all {public:,} public repositories, including {len(forks):,} forks"
        target = "repositories.en.md"
    return "\n\n".join([
        f"![{activity_alt}](profile/weeks-{language}.svg)", scope,
        f"![{caption}](profile/languages-{language}.svg)", caption,
        breakdown(totals, ja), "### " + title, table(top, ja),
        f"<details>\n<summary>{sizes}</summary>\n\n![{sizes}](profile/sizes-{language}.svg)\n\n</details>",
        f"[**{link} →**](./profile/{target})",
    ])


def catalog(ja, originals, forks, stamp):
    if ja:
        intro = f"""[← プロフィール](../README.md#github) · [English](./repositories.en.md)

# 公開リポジトリのサイズ表

{stamp} UTC · [フォーク一覧へ](#forks)

容量は GitHub が報告するディスク使用量（KB）、コードは言語判定されたファイルの合計（バイト）です。「—」は主言語の判定なしを表します。各表は容量の大きい順です。

## フォークを除く {len(originals):,} 件

![容量別のリポジトリ数](sizes-ja.svg)"""
    else:
        intro = f"""[← Profile](../README.en.md#github) · [日本語](./repositories.md)

# Public repository sizes

{stamp} UTC · [Jump to forks](#forks)

Disk shows the usage reported by GitHub in KB. Code counts bytes attributed to detected languages. A dash means GitHub did not identify a primary language. Both tables are sorted by disk usage.

## {len(originals):,} repositories excluding forks

![Repositories by disk usage](sizes-en.svg)"""
    return "\n\n".join([intro, table(originals, ja, True), "## Forks",
                        f"{len(forks):,} 件" if ja else f"{len(forks):,} repositories",
                        table(forks, ja, True)]) + "\n"


def generate(pages, days, counts, stamp):
    repos = repositories(pages)
    originals = [r for r in repos if not r["isFork"]]
    forks = [r for r in repos if r["isFork"]]
    totals = language_totals(originals)
    if not totals or len(days) != 364 or len(counts) != 364:
        raise ValueError("Incomplete statistics")
    files = {}
    start, end = "<!-- stats:start -->", "<!-- stats:end -->"
    for lang, filename in (("ja", "README.md"), ("en", "README.en.md")):
        files[OUTPUT / f"weeks-{lang}.svg"] = chart(days, counts, lang)
        files[OUTPUT / f"languages-{lang}.svg"] = language_chart(totals, lang)
        files[OUTPUT / f"sizes-{lang}.svg"] = size_chart(originals, lang)
        files[OUTPUT / filename.replace("README", "repositories")] = catalog(lang == "ja", originals, forks, stamp)
        readme = ROOT / filename
        text = readme.read_text(encoding="utf-8")
        if text.count(start) != 1 or text.count(end) != 1 or text.index(end) < text.index(start):
            raise ValueError(f"Invalid stats markers in {filename}")
        stats = section(lang, originals, forks, totals, stamp)
        files[readme] = text.split(start)[0] + start + "\n" + stats + "\n" + end + text.split(end)[1]
    # A failed request or validation above leaves the last complete snapshot in place.
    for path, content in files.items():
        path.write_text(content, encoding="utf-8")
    print(f"{len(repos)} public repositories, {len(forks)} forks, {len(totals)} languages, "
          f"{sum(totals.values()):,} code bytes excluding forks, {sum(counts):,} contributions")


if __name__ == "__main__":
    response = subprocess.check_output(["gh", "api", "graphql", "--paginate", "--slurp", "-f", f"query={QUERY}"])
    generate(json.loads(response), *activity(), datetime.now(timezone.utc).date())
