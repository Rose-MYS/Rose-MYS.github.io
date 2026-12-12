import json
from html import escape

from content.constellations import EDGES, GROUPS, POINTER, SKY
from layout import B, GH, Page
from projects import illustration, meta, play_url, title


def feat_slide(i, p):
    on = " is-active" if i == 0 else ""
    href = f"projects/{p['slug']}/"
    play = (f'<a class="btn solid" href="{play_url(p, "")}">{B("在线试玩", "Play")} <i>↗</i></a>') if p["play"] else ""
    return f"""<article class="fslide{on}" style="--accent:{p['accent']}" data-i="{i}" role="tabpanel" id="slide-{i}" aria-labelledby="tab-{i}" aria-hidden="{'false' if i == 0 else 'true'}">
  <a class="fslide-art" href="{href}" tabindex="-1" aria-label="{escape(p['name'][1])}">{illustration(p)}</a>
  <div class="fslide-body">
    {meta(p)}
    {title(p, 'h3')}
    <p>{B(*p['short'])}</p>
    <div class="actions">{play}<a class="btn{'' if p['play'] else ' solid'}" href="{href}">{B('项目介绍', 'Details')} <i>→</i></a></div>
  </div>
</article>"""


def feat_tab(i, p):
    on = " is-active" if i == 0 else ""
    (zm, ze), (em, ee) = p["tt"]
    return (f'<button class="ftab{on}" type="button" data-i="{i}" style="--accent:{p["accent"]}" role="tab" id="tab-{i}" aria-controls="slide-{i}" tabindex="{0 if i == 0 else -1}" aria-selected="{"true" if i == 0 else "false"}">'
            f'<span class="ftab-num">{i + 1:02d}</span><span class="ftab-txt"><b>{B(zm + ze, em + ee)}</b><small>{B(*p["cat"])}</small></span>'
            f'<span class="ftab-bar"><span class="fill"></span></span></button>')


def _star(projects, slug, sen, szh, mag, x, y):
    d = dict(star_en=sen, star_zh=szh, mag=mag, x=x, y=y)
    if slug == "about":
        d.update(slug="about", href="about/", zh="关于我", en="About me", czh="Rose", cen="Rose", color="#efebe1")
    elif slug:
        q = projects[slug]
        d.update(slug=slug, href=f"projects/{slug}/", zh=q["name"][0], en=q["name"][1], czh=q["cat"][0], cen=q["cat"][1], color=q["accent"])
    else:
        d.update(slug=None, href=None, zh="待点亮", en="Unlit", czh="下一个项目", cen="next project", color="#a7adc2", unlit=True)
    return d


def star_data(projects):
    by_slug = {p["slug"]: p for p in projects}
    stars = [_star(by_slug, *entry) for entry in SKY]
    data = dict(stars=stars, edges=EDGES, pointer=POINTER, groups=GROUPS)
    return json.dumps(data, ensure_ascii=False).replace("<", r"\u003c")


def home_page(projects):
    featured = sorted((p for p in projects if p.get("featured") is not None),
                      key=lambda p: p["featured"])
    home = f"""<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-inner">
      <p class="kicker"><i></i>{B('项目笔记本 · 2026', 'Project notebook · 2026')}</p>
      <h1>{B('你好，我是 <em>Rose</em>。', 'Hi, I’m <em>Rose</em>.')}</h1>
      <p class="lede">{B('东南大学计算机专业大一学生。我做能玩的东西：网页乐器、3D 小游戏，也把几十年前的老程序翻新进浏览器；我复现刚出的论文，研究提示词里的情绪会不会影响 AI Agent，也写让 AI 更好用、更安全的工具。这里收着我做过和正在做的东西。',
                       'A first-year CS student at Southeast University. I build things you can play with — web instruments, 3D games, decades-old programs revived for the browser. I reproduce brand-new papers, study whether the emotion in a prompt changes how AI agents work, and write tools that make AI safer and easier to use. This is where I keep what I build.')}</p>
      <div class="hero-cta"><a class="btn solid" href="#work">{B('看看项目', 'See my work')} <i>↓</i></a><a class="btn" href="{GH}">GitHub <i>↗</i></a></div>
      <dl class="stats">
        <div><dt>{B('项目', 'Projects')}</dt><dd>{len(projects):02d}</dd></div>
        <div><dt>{B('可在线玩', 'Playable')}</dt><dd>{sum(1 for p in projects if p['play']):02d}</dd></div>
        <div><dt>{B('进行中', 'In progress')}</dt><dd>{sum(1 for p in projects if p.get('ongoing')):02d}</dd></div>
      </dl>
    </div>
    <div class="sky" id="sky">
      <canvas tabindex="0" role="group" data-label-zh="项目星图。方向键选星，空格弹奏，回车进入。" aria-label="Project stars. Use arrows to select, Space to play and Enter to open." aria-describedby="sky-status"></canvas>
      <span id="sky-status" class="sky-status" role="status"></span>
      <div class="sky-ui">
        <span class="sky-hint"><span class="h-mouse">{B('北天星空 · 单击弹奏，双击进入，可拖动', 'Northern sky · click to play, double-click to open, drag to fling')}</span><span class="h-touch">{B('北天星空 · 点一下弹奏，再点进入，可拖动', 'Northern sky · tap to play, tap again to open, drag to fling')}</span></span>
        <button class="sky-mute" type="button" aria-pressed="false" data-label-zh="静音星图" aria-label="Mute or unmute star sounds" title="Sound"><svg class="on" viewBox="0 0 24 24"><path d="M4 9v6h4l5 4V5L8 9H4z"/><path d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12"/></svg><svg class="off" viewBox="0 0 24 24"><path d="M4 9v6h4l5 4V5L8 9H4z"/><path d="M17 9l5 6M22 9l-5 6"/></svg></button>
      </div>
      <noscript><ul>{''.join(f'<li><a href="projects/{p["slug"]}/">{p["name"][1]}</a></li>' for p in projects)}</ul></noscript>
      <script type="application/json" id="stars-data">{star_data(projects)}</script>
    </div>
  </div>
</section>

<section class="work" id="work">
  <div class="wrap">
    <div class="sec-head"><h2>{B('精选<em>作品</em>', 'Featured <em>work</em>')}</h2><span class="rule"></span><a class="kicker-s" href="projects/">{B('项目目录 →', 'Directory →')}</a></div>
    <div class="feature" id="feature">
      <div class="ftabs" role="tablist" data-label-zh="精选作品" aria-label="Featured projects">{''.join(feat_tab(i, p) for i, p in enumerate(featured))}</div>
      <div class="fstage" tabindex="0" data-label-zh="精选作品，滚轮播放，左右滑动或按方向键切换" aria-label="Featured projects — scroll, swipe or use arrow keys to switch">{''.join(feat_slide(i, p) for i, p in enumerate(featured))}
        <div class="fhint" aria-hidden="true"><span class="mouse"><i></i></span><span class="finger"><i></i></span><span class="h-mouse">{B('滚动播放', 'Scroll to animate')}</span><span class="h-touch">{B('左右拖动播放', 'Swipe to animate')}</span></div>
        <div class="fcount">
          <span aria-hidden="true"><b class="fcur">01</b> / {len(featured):02d}</span>
          <button type="button" class="auto-toggle" aria-pressed="false" aria-label="Pause slideshow" data-label-zh="暂停轮播">
            <svg viewBox="0 0 16 16" aria-hidden="true"><path class="pause" d="M3 2h3.5v12H3zM9.5 2H13v12H9.5z"/><path class="play" d="M4 2l10 6-10 6z"/></svg>
          </button>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="explore" id="explore">
  <div class="wrap">
    <div class="sec-head"><h2>{B('去别处<em>看看</em>', 'Elsewhere')}</h2><span class="rule"></span><span class="kicker-s">04 {B('个入口', 'links')}</span></div>
    <div class="dests">
      <a class="dest" href="about/" style="--accent:#f2b880">
        <span class="dest-top"><span class="ico"><svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/></svg></span><span class="num">01 / {B('关于', 'About')}</span><span class="arr">↗</span></span>
        <h3>{B('关于我', 'About me')}</h3><p>{B('我是谁、在学什么、对什么感兴趣。', 'Who I am, what I study and what I’m into.')}</p></a>
      <a class="dest" href="projects/" style="--accent:#9fd3e8">
        <span class="dest-top"><span class="ico"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="8" height="7" rx="1.5"/><rect x="13" y="4" width="8" height="7" rx="1.5"/><rect x="3" y="13" width="8" height="7" rx="1.5"/><rect x="13" y="13" width="8" height="7" rx="1.5"/></svg></span><span class="num">02 / {B('项目', 'Projects')}</span><span class="arr">↗</span></span>
        <h3>{B('项目目录', 'Project directory')}</h3><p>{B(f'{len(projects)}个项目的介绍、试玩入口和代码仓库。', f'Write-ups, live demos and repositories for all {len(projects)} projects.')}</p></a>
      <a class="dest" href="writing/" style="--accent:#f0d36b">
        <span class="dest-top"><span class="ico"><svg viewBox="0 0 24 24"><path d="M4 20h4L19 9l-4-4L4 16v4z"/><path d="M13 7l4 4"/></svg></span><span class="num">03 / {B('文章', 'Writing')}</span><span class="arr">↗</span></span>
        <h3>{B('文章', 'Writing')}</h3><p>{B('一些想法、尝试和踩过的坑。', 'Ideas, experiments and lessons learned.')}</p></a>
      <a class="dest" href="{GH}" style="--accent:#c9b2ff">
        <span class="dest-top"><span class="ico"><svg viewBox="0 0 24 24"><path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/></svg></span><span class="num">04 / GitHub</span><span class="arr">↗</span></span>
        <h3>{B('源代码', 'Source code')}</h3><p>{B('公开项目的代码都在这里。', 'Where the code for public projects lives.')}</p></a>
    </div>
  </div>
</section>"""
    return Page(
        "index.html", "Rose · 个人主页", "Rose · Personal site", home,
        "Rose 的个人主页：网页乐器、小游戏、老项目翻新、论文复现、AI Agent 研究与工具。",
        "Web instruments, games, revived software, paper reproductions and experiments with AI agents.",
        body_cls="is-home",
    )
