from layout import B, GH
from content.notes import REVIVE_NOTE

PROJECT = dict(
    order=30,
    featured=30,
    color="#ef8a6f",
    cat=("老项目翻新 · 编程对战", "Revival · Programming game"),
    status=("可玩 · v3.0", "Playable · v3.0"),
    live=True,
    date="2026-12-02",
    name=("CROBOTS 网页版", "CROBOTS for the web"),
    sub=("1985 → WebAssembly", "CROBOTS 网页版"),
    desc=(
        "把 1985 年的编程对战游戏 CROBOTS 修到现代编译器 0 警告，再编成 WebAssembly：在网页里用 C 写机器人的大脑，看它们在战场上扫描、开炮。网页版和 Linux 版打出的对战逐帧相同。",
        "The 1985 programming game CROBOTS, fixed to build warning-free on modern compilers and compiled to WebAssembly: write a robot’s brain in C in your browser and watch it scan and fire. The web version plays the exact same battles as the Linux build, frame by frame.",
    ),
    play="https://rose-mys.github.io/crobots-web/",
    repo=f"{GH}/crobots-web",
    accent="#ef8a6f",
    tt=(("CROBOTS ", "网页版"), ("CRO", "BOTS")),
    short=(
        "1985 年的编程对战游戏，翻新后搬进浏览器：用 C 写机器人，看它们对打。",
        "A 1985 programming game revived for the browser: write a robot in C and watch it fight.",
    ),
    demo=("在下面直接开一局", "Start a battle right here"),
    facts=[
        (("原版", "Original"), ("Tom Poindexter · 1985", "Tom Poindexter · 1985")),
        (("技术", "Stack"), "C17 · Emscripten · WebAssembly"),
        (("测试", "Tests"), ("回归测试 + 网页/Linux 逐帧对照", "Regression + web-vs-Linux frame diff")),
        (("许可", "License"), "GPL-2.0"),
    ],
    sections=f"""<h2>{B('是什么', 'What it is')}</h2>
<p>{B('CROBOTS 是一个「编程对战」游戏：比赛开始前，你用 C 语言写好机器人的全部策略——怎么扫描、怎么开炮、怎么躲——开打之后就只能看着它们自己打。原版是 1985 年写的，在今天的编译器上一编译就报 200 个错。',
      'CROBOTS is a programming game: before the battle starts you write your robot’s entire strategy in C — how to scan, fire and dodge — and then you can only watch. The original dates from 1985 and throws 200 errors on today’s compilers.')}</p>
<h2>{B('翻新做了什么', 'What the revival did')}</h2>
<ul>
<li>{B('<b>考古</b>：200 个错误里，加 <code>-std=gnu89</code> 后只剩 5 个：1 个 1985 年就有的真 bug，4 个 lex→flex 不兼容。还修了一个 64 位电脑上一开战就崩溃的问题。', '<b>Archaeology</b>: with <code>-std=gnu89</code> the 200 errors shrink to 5 — one genuine bug from 1985 and four lex→flex incompatibilities. Also fixed a crash at battle start on 64-bit machines.')}</li>
<li>{B('<b>现代化</b>：全部改写成 ANSI C，gcc / clang 在 C17、C23 下 0 警告；引擎自带随机数，机器人数值统一为 32 位。', '<b>Modernisation</b>: rewritten as ANSI C, warning-free with gcc / clang under C17 and C23; the engine has its own RNG and robot numbers are 32-bit everywhere.')}</li>
<li>{B('<b>拆层</b>：把「编译器 → 虚拟 CPU → 运动与伤害 → 显示」拆开，显示层可以替换，于是同一套引擎既能在终端跑，也能在网页里画。', '<b>Layering</b>: split compiler → virtual CPU → motion and damage → display, so the display can be swapped and the same engine runs in a terminal or draws in a web page.')}</li>
<li>{B('<b>网页版</b>：编成 WebAssembly，网页里直接写机器人、看对战，可以暂停、单步（每步 30 个 CPU 周期），扫描和炮弹都画出来。每次发布前，GitHub Actions 都会把网页版和 Linux 版的对战逐帧对照。', '<b>Web version</b>: compiled to WebAssembly — write robots and watch battles in the page, pause and single-step (30 CPU cycles a step), with scans and shells drawn. Before every release, GitHub Actions diffs the web battles against the Linux build frame by frame.')}</li>
<li>{B('<b>v3.0 语言扩展</b>：机器人语言支持 <code>//</code> 注释、<code>bool</code>、<code>true/false</code>、<code>for (int i = 0; …)</code> 和 <code>break</code>。', '<b>v3.0 language extras</b>: robots can use <code>//</code> comments, <code>bool</code>, <code>true/false</code>, <code>for (int i = 0; …)</code> and <code>break</code>.')}</li>
</ul>
<p class="note">{REVIVE_NOTE} {B('原版代码和说明都原样保留在仓库里。', 'The original code and readme are kept untouched in the repository.')}</p>""",
)
