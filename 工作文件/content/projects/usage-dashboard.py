from layout import B, GH

PROJECT = dict(
    order=150,
    color="#4285f4",
    cat=("开发者工具 · 本地面板", "Dev tool · Local dashboard"),
    status=("可用 · v1.1", "Usable · v1.1"),
    live=False,
    date="2026-11-25",
    name=("Antigravity 用量面板", "Antigravity Usage Dashboard"),
    sub=("Antigravity Usage Dashboard", "Antigravity 用量面板"),
    desc=(
        "一个本地运行的网页面板，读取 Antigravity 留在电脑上的日志，统计每天、每个模型、每个会话用了多少 token、缓存命中率多少。无需安装依赖，可装成后台服务开机自启。",
        "A local web dashboard that reads the logs Antigravity leaves on your computer and shows token usage and cache hit rate by day, model and session. No dependencies to install, and it can run as a background service at login.",
    ),
    play=None,
    repo=f"{GH}/antigravity-usage-dashboard",
    accent="#7ea6f6",
    tt=(("Antigravity<br>", "用量面板"), ("Antigravity<br>", "Usage")),
    short=(
        "在本机看清 Antigravity 每天、每个模型、每个会话用了多少 token。",
        "See how many tokens Antigravity uses — per day, per model, per session — right on your machine.",
    ),
    facts=[
        (("类型", "Type"), ("本地网页面板", "Local web dashboard")),
        (("技术", "Stack"), ("Node.js 20 · 原生 JS，无依赖", "Node.js 20 · vanilla JS, no deps")),
        (("系统", "Platforms"), "Windows · macOS · Linux"),
        (("版本", "Version"), "v1.1.0"),
    ],
    sections=f"""<h2>{B('做什么', 'What it does')}</h2>
<p>{B('Antigravity 会把每次对话的记录写在本机日志里，但不会告诉你一共用了多少 token。这个面板读取这些日志，把用量按日期、模型和会话整理出来，打开浏览器就能看。',
      'Antigravity writes every conversation to local logs but never tells you how many tokens you have used. This dashboard reads those logs and organises usage by date, model and session in your browser.')}</p>
<figure class="fig"><img src="img/dashboard.jpg" alt="Antigravity Usage Dashboard showing totals, sessions grouped by model and a session detail panel" loading="lazy" style="width:100%;height:auto">
<figcaption>{B('面板全貌：顶部四张总览卡，左边按模型分组的会话列表，右边是选中会话的用量构成和累计走势。（截图使用示例数据）',
 'The full dashboard: four summary cards on top, sessions grouped by model on the left, and the selected session’s token mix and cumulative trend on the right. (Screenshot uses sample data.)')}</figcaption></figure>
<h2>{B('主要功能', 'Features')}</h2>
<ul>
<li>{B('<b>四张总览卡</b>：总用量、输出用量、会话数、缓存命中率，悬停可看具体数值。', '<b>Four summary cards</b>: total and output tokens, session count and cache hit rate, with hover details.')}</li>
<li>{B('<b>按模型查看</b>：点「总用量」卡片，其他卡片切换成各模型的用量和占比，边框按占比分段着色。', '<b>By model</b>: click the total card and the others turn into per-model usage and share, with borders coloured by share.')}</li>
<li>{B('<b>日历选区间</b>：日历格子里直接显示每天的用量，点两天就选出一段区间，底部有本月和今年合计。', '<b>Calendar range picker</b>: each day shows its usage; click two days to pick a range, with month and year totals below.')}</li>
<li>{B('<b>会话详情</b>：未缓存输入、缓存输入和输出的构成，累计走势图可以用方向键逐条看每次请求。', '<b>Session detail</b>: uncached input, cached input and output, plus a cumulative chart you can step through request by request with the arrow keys.')}</li>
<li>{B('<b>后台常驻</b>：一条命令装成后台服务，可选开机自启和异常退出后自动重启，Windows、macOS、Linux 都支持。', '<b>Background service</b>: one command installs it, with optional autostart and auto-restart on Windows, macOS and Linux.')}</li>
<li>{B('<b>新版本提醒</b>：有新版本时顶部出现提示条，运行 <code>npm run update</code> 即可更新，不会覆盖本地改动。', '<b>Update notice</b>: a banner appears when a new release is out; <code>npm run update</code> updates without overwriting local changes.')}</li>
</ul>
<figure class="fig"><img src="img/by-model.jpg" alt="Summary cards switched to per-model usage" loading="lazy" style="width:100%;height:auto">
<figcaption>{B('点开「按模型」后，概览卡变成每个模型的用量、占比和缓存命中率。（示例数据）', 'With “By model” open, the summary cards show each model’s usage, share and cache hit rate. (Sample data.)')}</figcaption></figure>
<h2>{B('统计口径与隐私', 'How it counts, and privacy')}</h2>
<ul>
<li>{B('每条有效的模型回复日志算一次请求；总用量 = 未缓存输入 + 缓存输入 + 输出；缓存命中率 = 缓存输入 ÷ 全部输入。', 'Each model response in the log counts as one request; total = uncached input + cached input + output; cache hit rate = cached input ÷ all input.')}</li>
<li>{B('服务只监听本机 <code>127.0.0.1</code>，只读本地日志，不需要任何 API 密钥。唯一的联网请求是检查新版本，可以关掉。', 'It only listens on <code>127.0.0.1</code>, only reads local logs and needs no API key. The one network request is the update check, which can be turned off.')}</li>
</ul>
<h2>{B('试一试', 'Try it')}</h2>
<p><code>git clone {GH}/antigravity-usage-dashboard.git &amp;&amp; cd antigravity-usage-dashboard &amp;&amp; npm start</code></p>
<p>{B('然后打开 <code>http://127.0.0.1:8768</code>。需要 Node.js 20 或更新版本。', 'Then open <code>http://127.0.0.1:8768</code>. Requires Node.js 20 or newer.')}</p>
<p class="note">{B('界面布局和交互参考了 luyh7/codex-usage-dashboard。Antigravity 名称和图标归 Google 所有，本项目为个人开发的非官方工具。',
 'Layout and interactions are modelled on luyh7/codex-usage-dashboard. The Antigravity name and icon belong to Google; this is an unofficial personal tool.')}</p>""",
)
