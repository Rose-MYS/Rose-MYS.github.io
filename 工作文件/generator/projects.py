"""Project content loader, cards, directory and individual project pages."""

from html import escape
from runpy import run_path

from art import ART
from art2 import ART2
from covers import ecosystem, ensemble, melon, turbine, university, usage
from scenes import castle, current, dress, notebook, runner, scanner, vinyl
from layout import B, CONTENT, Page, prose

ORIGINALS = {**ART, **ART2}
ILLUSTRATIONS = {
    **ORIGINALS, **dress(ORIGINALS),
    "gesture-conductor": ensemble(), "qq-bot": melon(), "scriptbots": ecosystem(),
    "starter-generator": turbine(), "united-seu": university(), "usage-dashboard": usage(),
    "claude-fortress": castle(), "shapesound": notebook(), "run-haoge-run": runner(),
    "crobots": scanner(), "stable-fluids": current(), "auto-transcription": vinyl(),
}


def load_projects():
    projects = []
    for file in sorted((CONTENT / "projects").glob("*.py")):
        data = run_path(str(file))["PROJECT"]
        projects.append(dict(data, slug=file.stem))
    return sorted(projects, key=lambda p: p["order"])


def illustration(p):
    # New projects can go live before their custom SVG is ready.
    if p["slug"] in ILLUSTRATIONS:
        return ILLUSTRATIONS[p["slug"]]
    initial = escape(p["name"][1][:1])
    return (f'<svg class="art" viewBox="0 0 600 360" aria-hidden="true">'
            f'<circle cx="300" cy="180" r="112" fill="none" stroke="{p["accent"]}"/>'
            f'<text x="300" y="224" font-size="132" text-anchor="middle" '
            f'fill="{p["accent"]}">{initial}</text></svg>')


def title(p, tag="h2", cls=""):
    full = p.get("detail_tt") if tag == "h1" else None
    (zm, ze), (em, ee) = full or p["tt"]
    c = f' class="{cls}"' if cls else ""
    if full:
        c += ' style="text-wrap:balance"'
    return f'<{tag}{c}>{B(f"{zm}<em>{ze}</em>", f"{em}<em>{ee}</em>")}</{tag}>'


def meta(p):
    return (f'<p class="meta"><span>{B(*p["cat"])}</span><span class="sep"></span>'
            f'<span class="st">{B(*p["status"])}</span><span class="sep"></span>'
            f'<span class="st since">{B("始于", "Since")} {p["date"]}</span></p>')


def play_url(p, up, *, detail=False):
    u = p["play"]
    prefix = f"projects/{p['slug']}/"
    if detail and u.startswith(prefix):
        return u.removeprefix(prefix)
    return u if u.startswith("http") else up + u


def actions(p, up, detail_link=True):
    acts = []
    if p["play"]:
        url = play_url(p, up, detail=not detail_link)
        acts.append(f'<a class="btn solid" href="{url}">{B("在线试玩", "Play")} <i>↗</i></a>')
    if p.get("site"):
        acts.append(f'<a class="btn solid" href="{p["site"]}">{B("交互指南", "Guide")} <i>↗</i></a>')
    if detail_link:
        acts.append(f'<a class="btn" href="{up}projects/{p["slug"]}/">{B("项目介绍", "Details")} <i>→</i></a>')
    if p["repo"]:
        stars = f' · ★ {p["stars"]}' if p.get("stars") else ""
        acts.append(f'<a class="btn" href="{p["repo"]}">GitHub <i>↗</i>{stars}</a>')
    return '<div class="actions">' + "".join(acts) + "</div>"


def card(p, up):
    return f"""<article class="pcard" style="--accent:{p['accent']}">
  <a class="pcard-art" href="{up}projects/{p['slug']}/" aria-label="{escape(p['name'][1])}">{illustration(p)}</a>
  <div class="pcard-body">
    <div class="pcard-top">{meta(p)}</div>
    {title(p, 'h3')}
    <p class="desc">{B(*p['desc'])}</p>
    {actions(p, up)}
  </div>
</article>"""


def cards(projects, up):
    return '<div class="pgrid">' + "\n".join(card(p, up) for p in projects) + "</div>"



def directory_page(projects):
    plist = f"""<section class="phead"><div class="wrap">
  <a class="back" href="../" data-back><i>←</i> {B('首页', 'Home')}</a>
  <p class="crumb"><a href="../">{B('首页', 'Home')}</a> <span>/</span> {B('项目', 'Projects')}</p>
  <h1>{B('项目<em>目录</em>', 'Project <em>directory</em>')}</h1>
  <p class="sub">{B('工程作品、创意软件、研究和比赛项目。能在线玩的，点「在线试玩」直接在浏览器里打开。', 'Engineering projects, creative software, research and competition entries. Anything playable opens right in your browser.')}</p>
  <dl class="stats">
    <div><dt>{B("项目", "Projects")}</dt><dd>{len(projects):02d}</dd></div>
    <div><dt>{B("可在线玩", "Playable")}</dt><dd>{sum(bool(p["play"]) for p in projects):02d}</dd></div>
    <div><dt>{B("进行中", "In progress")}</dt><dd>{sum(bool(p.get("ongoing")) for p in projects):02d}</dd></div>
  </dl>
</div></section>
<section class="wrap">{cards(projects, '../')}</section>
<section class="wrap" id="open-source" style="margin-top:72px;padding-bottom:48px">
  <div class="sec-head"><h2>{B('开源<em>贡献</em>', 'Open-source <em>contributions</em>')}</h2><span class="rule"></span><a class="more" href="../open-source/">{B('查看完整记录','All activity')} →</a></div>
  <details><summary>{B("早期协作记录", "Early collaborations")}</summary><div class="prose">
    <p>{B('给别人的开源项目提交的代码。', 'Code I’ve contributed to other people’s open-source projects.')}</p>
    <p><b><a href="https://github.com/LiuMengxuan04/vibe-resume">Vibe-Resume</a></b> {B('— 面向 AI 协作的开源简历工作流：HTML/CSS 简历、实时预览、导出 PDF（GitHub 700+ ★）', '— an open-source, AI-friendly résumé workflow: HTML/CSS résumés, live preview and PDF export (700+ ★ on GitHub)')}</p>
    <ul>
      <li><a href="https://github.com/LiuMengxuan04/vibe-resume/pull/7">PR #7</a> · {B('新增英文单页简历模板（已被维护者关闭，复盘见<a href="../writing/first-pr-closed/">这篇文章</a>）', 'Add an English one-page résumé template (closed by the maintainer — see <a href="../writing/first-pr-closed/">what I learned</a>)')}</li>
      <li><a href="https://github.com/LiuMengxuan04/vibe-resume/pull/8">PR #8</a> · {B('新增 GitHub Actions 自动测试：在 Node 20 / 22 上运行，并配置 Chrome，让浏览器测试不再被跳过（35 / 35 通过）', 'Add a GitHub Actions test workflow on Node 20 / 22, with Chrome configured so browser tests are no longer skipped (35 / 35 passing)')}</li>
    </ul>
    <p><b><a href="https://github.com/Lee-xeo/Claude-Cage">Claude-Cage</a></b> {B('— 把 Claude 桌面版放进 Linux 虚拟机运行的隔离工具', '— a tool that runs the Claude desktop app inside an isolated Linux VM')}</p>
    <ul>
      <li><a href="https://github.com/Lee-xeo/Claude-Cage/issues/1544">Issue #1544</a> · {B('贡献方案：把虚拟机里 Claude 桌面版的系统通知转发到宿主机（Windows / macOS / Linux），窗口在前台时不打扰，点通知能跳回对应窗口。代码已在 Windows + Debian 13 上端到端实测，等维护者接受方案后发起正式 PR', 'Proposal: forward the Claude desktop app’s notifications from the VM to the host (Windows / macOS / Linux), stay quiet while the window is focused, and jump back to the right window on click. Tested end to end on Windows + Debian 13; the pull request follows once the maintainers accept the proposal')}</li>
    </ul>
    <p><b><a href="../projects/united-seu/">United SEU</a></b> {B('— 同学的东南大学常用网站目录（我是协作者，仓库暂未公开）', '— a classmate’s SEU campus directory, where I’m a collaborator (repository not public yet)')}</p>
    <ul>
      <li>PR #2 · {B('学校已经登录时，从门户首页 /index.html#/ 也能自动返回（已合并）', 'Return automatically from the portal home at /index.html#/ when you’re already logged in (merged)')}</li>
    </ul>
  </div></details>
</section>"""
    return Page("projects/index.html", "项目 · Rose", "Projects · Rose", plist,
                "Rose 的项目目录。", "Engineering projects, research, interactive demos and open-source contributions.")


def detail_page(p):
    facts, demo = p["facts"], p.get("demo")
    # Keep long research questions out of compact cards and the star chart.
    names = tuple("".join(pair) for pair in p["detail_tt"]) if "detail_tt" in p else p["name"]
    up = "../../"
    fx = "".join(f"<div><dt>{B(*k)}</dt><dd>{B(*v) if isinstance(v, tuple) else v}</dd></div>" for k, v in facts)
    demo_html = ""
    if demo:
        demo_src = play_url(p, up, detail=True)
        demo_html = f"""<div class="demo">
  <div class="demo-bar"><span><i class="dot"></i>{B(*demo)}</span><a href="{demo_src}" target="_blank" rel="noopener">{B('新窗口打开 ↗', 'Open in new tab ↗')}</a></div>
  <iframe src="{demo_src}" title="{escape(p['name'][1])}" loading="lazy" allow="autoplay; midi; fullscreen" allowfullscreen></iframe>
</div>"""
    acts = actions(p, up, detail_link=False)
    body = f"""<section class="phead detail-head" style="--accent:{p['accent']}"><div class="wrap dh-grid">
  <div>
    <a class="back" href="{up}projects/" data-back><i>←</i> {B('返回', 'Back')}</a>
    <p class="crumb"><a href="{up}">{B('首页', 'Home')}</a> <span>/</span> <a href="{up}projects/">{B('项目', 'Projects')}</a> <span>/</span> {B(*p['name'])}</p>
    {meta(p)}
    {title(p, 'h1')}
    <p class="sub">{B(*p['desc'])}</p>
    {acts}
  </div>
  <div class="dh-art">{illustration(p)}</div>
</div></section>
<section class="wrap" style="--accent:{p['accent']}">
  <dl class="facts">{fx}</dl>
  {demo_html}
  {prose(p["sections"])}
</section>"""
    return Page(f"projects/{p['slug']}/index.html", f"{names[0]} · Rose",
                f"{names[1]} · Rose", body, *p["desc"])
