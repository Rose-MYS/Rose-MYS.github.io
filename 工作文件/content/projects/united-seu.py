from layout import B

PROJECT = dict(
    order=130,
    ongoing=True,
    color="#9fd3e8",
    cat=("校园工具 · 浏览器扩展", "Campus tool · Browser extension"),
    status=("合作项目 · 进行中", "Team · Ongoing"),
    live=False,
    date="2026-12-03",
    name=("United SEU", "United SEU"),
    sub=("东南大学常用网站目录", "United SEU · SEU campus directory"),
    desc=(
        "和同学一起做的东南大学常用网站目录，配一个「校园登录后自动回到目录」的浏览器扩展。我负责修自动返回的判断（PR 已合并），并补充了一批劳动教育、竞赛平台等难找的校内网站。",
        "A directory of Southeast University’s everyday websites, built with a classmate, plus a browser extension that brings you back to the directory after campus login. I fixed the return logic (PR merged) and added a batch of hard-to-find campus sites such as labour-education and competition platforms.",
    ),
    play=None,
    repo=None,
    accent="#9fd3e8",
    tt=(("United ", "SEU"), ("United ", "SEU")),
    short=(
        "和同学一起做的东大常用网站目录，登录校园账号后自动回到目录。",
        "A SEU campus directory built with a classmate — campus login brings you right back.",
    ),
    facts=[
        (("类型", "Type"), ("网站目录 + 浏览器扩展", "Directory site + browser extension")),
        (("技术", "Stack"), ("Node.js 22 · 原生 JS，无依赖", "Node.js 22 · vanilla JS, no deps")),
        (("角色", "Role"), ("协作者", "Collaborator")),
        (("状态", "Status"), ("进行中", "Ongoing")),
    ],
    sections=f"""<h2>{B('是什么', 'What it is')}</h2>
<p>{B('东南大学的网站又多又散：门户、教务、物理实验、各种平台，入口经常找不到，登录完还会被扔到别的页面。United SEU 是同学发起的项目，把常用网站整理成一个目录，再配一个浏览器扩展：用校园账号登录后，自动把你带回目录。',
      'Southeast University’s websites are many and scattered — portal, academic affairs, physics labs, assorted platforms — entrances are hard to find, and logging in often drops you somewhere else. United SEU, started by a classmate, gathers the everyday sites into one directory with a browser extension that brings you back to it after campus login.')}</p>
<h2>{B('我做了什么', 'What I did')}</h2>
<ul>
<li>{B('<b>修自动返回</b>（PR #2，已合并）：如果浏览器里学校已经登录过，门户会落在 <code>/index.html#/</code>，原来的扩展认不出这个地址，就不会返回。修好后补了测试。', '<b>Fixed the return</b> (PR #2, merged): when the browser is already logged in, the portal lands on <code>/index.html#/</code>, which the extension did not recognise, so it never returned. Fixed with a test.')}</li>
<li>{B('<b>扩充目录</b>：补充了一批常用又难找的校内网站，以及劳动教育、竞赛平台等入口，并在目录里加上直达链接。', '<b>Grew the directory</b>: added a batch of useful but hard-to-find campus sites, including labour-education and competition platforms, with direct links.')}</li>
<li>{B('<b>测试</b>：在本机把不需要账号的部分（未登录跳转、接口权限、扩展下载）逐项跑通，整理了真实账号测试清单。', '<b>Testing</b>: verified everything that works without an account (login redirects, API permissions, extension download) and wrote a checklist for testing with a real campus account.')}</li>
</ul>
<h2>{B('隐私设计', 'Privacy by design')}</h2>
<p>{B('扩展只管当前标签页的返回，不读取校园密码或 Cookie；个人记录接口始终要求经过验证的身份。', 'The extension only manages returning the current tab; it never reads campus passwords or cookies, and personal-record APIs always require a verified identity.')}</p>
<p class="note">{B('这是同学的仓库，我以协作者身份参与；仓库暂未公开。', 'This is a classmate’s repository, where I contribute as a collaborator; it is not public yet.')}</p>""",
)
