"""Bilingual public GitHub activity, project map and editorial selections."""
from calendar import month_abbr
from datetime import date, timedelta
from html import escape
from itertools import groupby
import json
from urllib.parse import quote

from content.contributions import CAPTIONS, CLUSTERS, STORIES, TEAM, VIBE
from layout import B, GH, Page
from sync_github import SNAPSHOT


def load_snapshot():
    return json.loads(SNAPSHOT.read_text("utf-8"))


def merged(records):
    return sum(r["state"] == "merged" for r in records)


def github_href(r):
    kind = "pull" if r["kind"] == "pr" else "issues"
    return f'https://github.com/{escape(r["repo"])}/{kind}/{r["number"]}'


def archive_href(repo):
    return f'?repo={quote(repo, safe="")}#timeline'


def caption(r):
    pair = CAPTIONS.get(r["repo"], {}).get(r["number"])
    return B(*pair) if pair else escape(r["title"])


def project_records(snapshot, repo):
    story = next((s for s in STORIES if s["repo"] == repo), {})
    repos = (repo, *story.get("related", ()))
    return [r for r in snapshot["records"] if r["repo"] in repos]


def map_data(snapshot):
    stars, edges, groups = [], [], []
    for names, (gx, gy), color, nodes in CLUSTERS:
        start = len(stars)
        for repo, label, x, y in nodes:
            records = project_records(snapshot, repo)
            if not records:
                continue
            count = merged(records)
            n = len(stars)
            if n > start:
                edges.append([n-1, n])
            recent = max((r["date"] for r in records if r["state"] == "merged"), default=None)
            case = next((s for s in STORIES if s["repo"] == repo and s.get("related")), None)
            zh, en = case["name"] if case else (label, label)
            target = "#" + case["slug"] if case else archive_href(repo)
            stars.append(dict(
                slug=repo, star_zh=zh, star_en=en, zh=zh if case else repo, en=en if case else repo,
                czh=f"{count} 个合并 PR" if count else f"{len(records)} 条记录",
                cen=f"{count} merged" if count else f"{len(records)} records",
                href="open-source/" + target, color=color, x=x, y=y,
                mag=2.9 - .22 * min(count, 6), recent=recent))
        if len(stars) > start:
            groups.append(dict(zh=names[0], en=names[1], x=gx, y=gy))
    return dict(stars=stars, edges=edges, groups=groups)


def heatmap(snapshot, *, compact=False):
    chart = snapshot["calendar"]
    end = date.fromisoformat(chart["start"]) + timedelta(days=len(chart["days"]) - 1)
    days = chart["days"][-90:] if compact else chart["days"]
    first = end - timedelta(days=len(days)-1)
    offset = first.weekday()
    cols = (len(days)+offset+6)//7
    months, cells = [], []
    for i, value in enumerate(days):
        day = first + timedelta(days=i)
        col = (offset+i)//7+1
        if day.day == 1 and col <= cols-2:
            months.append(f'<span style="grid-column:{col}">{B(str(day.month)+"月",month_abbr[day.month])}</span>')
        level = sum(value >= step for step in (1, 4, 10, 20))
        label = f"{day} · {value}"
        cells.append(f'<button type="button" class="day lv{level}" tabindex="{0 if day == end else -1}" '
                     f'data-date="{day}" data-count="{value}" aria-label="{label}"></button>')
    duration = B("近 90 天", "Last 90 days") if compact else B("近 365 天", "Last 365 days")
    return f"""<figure class="activity{' compact' if compact else ''}" style="--cols:{cols};--offset:{offset+1}">
  <figcaption><a href="{GH}">GitHub ↗</a> <span>{duration} · {B(f'{sum(days)} 次贡献', f'{sum(days)} contributions')}</span></figcaption>
  <div class="chart-scroll"><div class="calendar-grid">
    <div class="months">{''.join(months)}</div>
    <div class="calendar" role="group" aria-label="GitHub activity by day. Use arrow keys to explore." data-label-zh="GitHub 每日贡献，方向键切换日期。">{''.join(cells)}</div>
  </div></div>
  <div class="legend"><output>{first} – {end}</output><span>{B('少','Less')}<i class="lv0"></i><i class="lv1"></i><i class="lv2"></i><i class="lv3"></i><i class="lv4"></i>{B('多','More')}</span></div>
</figure>"""


def section_head(title, href, label):
    return f'<div class="sec-head"><h2>{B(*title)}</h2><span class="rule"></span><a class="more" href="{href}">{B(*label)} →</a></div>'


def highlights(snapshot):
    rows = []
    for s in STORIES:
        count = merged(project_records(snapshot, s["repo"]))
        if count:
            rows.append(f"""<a class="highlight" style="--accent:{s['accent']}" href="open-source/#{s['slug']}">
  <span class="signal" aria-hidden="true">✦</span><span><strong>{B(*s['name'])}</strong>
  <small>{B(*s['short'])}</small></span><span class="tally">{B(f'{count} 个已合并', f'{count} merged')} ↗</span></a>""")
    return f"""<section class="wrap notebook" id="open-source">
  {section_head(("开源<em>协作</em>", "Open <em>source</em>"), "open-source/", ("全部贡献","All activity"))}
  <div class="open-preview"><div>{''.join(rows)}</div>{heatmap(snapshot, compact=True)}</div>
</section>"""


def journal(articles):
    ordered = sorted(articles, key=lambda a: (a["date"], a["slug"]), reverse=True)
    entries = "".join(f"""<a href="writing/{a['slug']}/" class="journal-row"><time>{a['date']}</time>
        <strong>{B(*a['title'])}</strong><small>{B(*a['category'])}</small><span>↗</span></a>""" for a in ordered[:3])
    return f"""<section class="wrap notebook">
    {section_head(("最近<em>写的</em>", "Recent <em>writing</em>"), "writing/", ("所有文章","All writing"))}
    {entries}</section>"""

# Illustrations for the selected contributions.
DIAGRAMS = {
    "windinput": """<rect x="6" y="13" width="158" height="54" rx="9"/>
        <rect x="16" y="22" width="36" height="36" rx="6" fill="currentColor" fill-opacity=".13"/>
        <path d="M24 40h20m17 0h15m-5-5 5 5-5 5"/><circle cx="102" cy="40" r="14"/>
        <path d="M98 37l5-4v14m-5 0h10m22-16q-8 9 0 18m17-18q8 9 0 18m-12-12 4-4v14m-4 0h8"/>""",
    "dolphinscheduler": """<path d="M12 40H43C74 40 70 13 101 13H153M43 40C74 40 70 67 101 67H153"/>
        <circle cx="14" cy="40" r="5"/><circle cx="48" cy="40" r="5"/><circle cx="152" cy="13" r="10"/>
        <path d="m147 13 4 4 6-8M146 61l12 12m-12 0 12-12"/>""",
    "msime": """<rect x="6" y="5" width="156" height="70" rx="7"/><g stroke-dasharray="3 5">
        <rect x="94" y="45" width="58" height="22" rx="4"/><path d="M107 55Q60 60 53 30"/></g>
        <rect x="16" y="14" width="58" height="22" rx="5"/><path d="M30 19v12m-5-9h10v6h-10zM43 25h4m6 0h3m6 0h2"/>
        <path d="M61 30l15 9-7 1-3 7z"/>""",
    "hertzbeat": """<path d="M5 19h158M5 60h158" stroke-opacity=".45"/>
        <path d="M8 15v8m76-8v8m76-8v8M8 54v12m25-12v12m25-12v12m26-12v12m25-12v12m25-12v12m26-12v12"/>
        <g fill="currentColor" stroke="none" font-size="12"><text x="34" y="12">30s</text><text x="11" y="50">10s</text></g>""",
}


def story(s, records):
    items = {(r["repo"], r["number"]): r for r in records if r["kind"] == "pr"}
    links = []
    for repo, pr, issue in s["links"]:
        if (repo, pr) not in items:
            continue
        r = items[repo, pr]
        ref = f'<a href="https://github.com/{repo}/issues/{issue}">Issue #{issue} ↗</a>' if issue else ""
        links.append(f'<li><a href="{github_href(r)}">#{pr} · {caption(r)} ↗</a>{ref}</li>')
    if not links:
        return ""
    article = (f'<a class="related" href="../writing/{s["article"]}/">{B("阅读评审手记", "Read the review notes")} →</a>'
               if s.get("article") else "")
    return f"""<article class="case" id="{s['slug']}" style="--accent:{s['accent']}">
  <div class="case-name"><a href="{archive_href(s['repo'])}">{B(*s['name'])} →</a>
  <svg viewBox="0 0 170 80" fill="var(--ink)" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{DIAGRAMS[s['slug']]}</svg></div>
  <div><h3>{B(*s['title'])}</h3><p>{B(*s['problem'])}</p>
  <details><summary>{B("我怎么改的", "How I worked on it")}</summary>
  <p>{B(*s['detail'])}</p><ul>{''.join(links)}</ul></details>{article}</div>
</article>"""


def entry(r):
    repo = escape(r["repo"])
    state = r["state"]
    kind = r["kind"]
    label = {"merged": ("已合并", "Merged"), "open": ("开放中", "Open"), "closed": ("已关闭", "Closed")}[state]
    group = "team" if r["repo"] in TEAM else "community"
    extra = ""
    if r["repo"] == VIBE and r["number"] == 7:
        extra = f'<a class="related" href="../writing/first-pr-closed/">{B("阅读复盘", "Read the story")} →</a>'
    return f"""<li data-group="{group}" data-repo="{repo}" data-state="{state}" data-kind="{kind}">
  <time datetime="{r['date']}">{r['date'][5:]}</time>
  <div><small>{repo} · {'PR' if kind == 'pr' else 'Issue'} #{r['number']} {B('· 团队','· Team') if group=='team' else ''}</small>
  <a class="subject" href="{github_href(r)}">{caption(r)}&nbsp;↗</a>{extra}</div>
  <span class="record-state">{B(*label)}</span></li>"""


def timeline(records):
    filters = [("all", "全部", "All"), ("merged", "已合并", "Merged"), ("open", "开放中", "Open"),
               ("closed", "已关闭", "Closed"), ("issue", "议题", "Issues")]
    buttons = "".join(f'<button type="button" data-filter="{key}" aria-pressed="{str(key=="all").lower()}">{B(zh,en)}</button>' for key, zh, en in filters)
    options = "".join(f'<option>{escape(repo)}</option>' for repo in sorted({r["repo"] for r in records}, key=str.lower))
    groups = []
    for month, rows in groupby(records, lambda r: r["date"][:7]):
        groups.append(f'<section class="record-month"><h3>{month}</h3><ol>{"".join(map(entry, rows))}</ol></section>')
    return f"""<section class="notebook" id="timeline">
    <div class="sec-head"><h2>{B("贡献<em>记录</em>", "Contribution <em>log</em>")}</h2><span class="rule"></span>
    <output class="record-count" aria-live="polite">{len(records)}</output></div>
    <div class="filters" hidden>
      <div role="group" aria-label="PR status or issues" data-label-zh="按 PR 状态或议题筛选">{buttons}</div>
      <select id="scope" aria-label="Collaboration" data-label-zh="协作类型">
        <option value="all" data-zh="全部协作" data-en="All work">All work</option>
        <option value="community" data-zh="社区贡献" data-en="Community">Community</option>
        <option value="team" data-zh="团队项目" data-en="Team">Team</option>
      </select>
      <select id="repository" aria-label="Repository" data-label-zh="按仓库筛选"><option value="" data-zh="全部仓库" data-en="All repositories">All repositories</option>{options}</select>
    </div>
    <p class="log-note">{B("合并或关闭的记录按操作日期排列，开放中的按创建日期排列。时间为北京时间。", "Merged and closed items use the date of that action. Open items use the creation date. Dates in UTC+8.")}</p>
    <p class="no-results" hidden>{B("没有匹配记录。","No matching records.")} <button type="button">{B("重置筛选", "Clear filters")}</button></p>
    {''.join(groups)}</section>"""


def open_source_page(snapshot):
    records = snapshot["records"]
    community = [r for r in records if r["repo"] not in TEAM]
    prs = [r for r in community if r["kind"] == "pr"]
    team = [r for r in records if r["repo"] in TEAM]
    numbers = [
        (merged(prs), "社区 PR 已合并", "Community PRs merged"),
        (len({r["repo"] for r in prs}), "提交过 PR 的社区仓库", "Repos with a PR"),
        (len(community)-len(prs), "社区议题", "Community issues"),
        (merged(team), "团队 PR 已合并", "Team PRs merged"),
    ]
    metrics = "".join(f'<div><dt>{B(zh,en)}</dt><dd>{n}</dd></div>' for n,zh,en in numbers)
    body = f"""<div class="wrap open-page">
  <section class="phead">
    <div class="os-title"><h1>{B("开源<em>协作</em>", "Open <em>source</em>")}</h1>
    <a class="more" href="#timeline">{B("浏览全部记录", "Browse the log")} ↓</a></div>
    <p class="sub">{B('从<a href="../writing/first-pr-closed/">第一个被关掉的 PR</a>，到和维护者一起排查工作流里一个引号引起的错误。', 'From <a href="../writing/first-pr-closed/">my first closed PR</a> to tracking down a stray quote with the DolphinScheduler maintainers.')}</p>
    <dl class="os-metrics">{metrics}</dl>
    <p class="log-note">{B('上方统计我在他人公开仓库里的贡献，<a href="../projects/gesture-conductor/">模拟指挥</a>单列为团队项目。下图是整个账号的贡献日历。','Counts cover other owners’ public repositories. I track the <a href="../projects/gesture-conductor/">SEU ensemble</a> separately as a team project. The calendar covers my whole profile.')} · {snapshot["updated"]}</p>
    {heatmap(snapshot)}
  </section>
  <section class="cases">
    <div class="sec-head"><h2>{B("修复<em>手记</em>", "Behind the <em>patches</em>")}</h2><span class="rule"></span></div>
    {''.join(story(s, records) for s in STORIES)}
  </section>
  {timeline(records)}
</div>"""
    return Page("open-source/index.html", "开源协作 · Rose", "Open source · Rose", body,
                "Rose 参与的开源项目、修复过程、GitHub 贡献日历和协作记录。",
                "My open-source patches, GitHub calendar and collaboration log.")
