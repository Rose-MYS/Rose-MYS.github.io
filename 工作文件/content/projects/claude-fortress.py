from layout import B, GH

PROJECT = dict(
    order=160,
    featured=80,
    color="#5fd1b6",
    cat=("安全 · Agent Skill", "Security · Agent Skill"),
    status=("开源 · v1.2", "Open source · v1.2"),
    live=False,
    date="2026-11-26",
    name=("Claude 堡垒", "Claude Fortress"),
    sub=("Claude Fortress", "Claude 堡垒"),
    desc=(
        "一套开源 Agent Skill 加中英交互式路线图：一步步把 AI Agent 关进隔离环境——专用虚拟机、默认拒绝的出口网关、操作分级确认，并在自己机器上做冷启动、热启动和断网自检。",
        "An open-source Agent Skill with a bilingual interactive roadmap that walks you through putting an AI agent in an isolated environment — a dedicated VM, a default-deny egress gateway, tiered approvals — and self-testing it on your own machine.",
    ),
    play=None,
    site="https://rose-mys.github.io/claude-fortress/",
    repo=f"{GH}/claude-fortress",
    accent="#5fd1b6",
    tt=(("Claude ", "堡垒"), ("Claude ", "Fortress")),
    short=(
        "把 AI Agent 关进可验证的隔离环境：虚拟机、默认拒绝网关、分级确认。",
        "Put an AI agent in a verifiable sandbox: a VM, a default-deny gateway and tiered approvals.",
    ),
    facts=[
        (("类型", "Type"), ("Agent Skill + 交互式路线图", "Agent Skill + interactive roadmap")),
        (("语言", "Language"), ("中文 · English", "Chinese · English")),
        (("内容", "Contents"), ("SKILL.md · 9 篇参考 · 脚本 · 模板", "SKILL.md · 9 references · scripts · templates")),
        (("版本", "Version"), "v1.2.0 · MIT"),
    ],
    sections=f"""<h2>{B('是什么', 'What it is')}</h2>
<p>{B('让 AI Agent 帮你在电脑上干活很方便，但它能联网、能跑命令，一旦出错影响的是整台机器。Claude 堡垒把我自己搭隔离环境的经验整理成一套开源 Agent Skill：装好之后，Agent 会按规范一步步带你把它自己关进隔离环境，每一步先说清风险等级，高风险操作必须你本人确认。',
      'Letting an AI agent work on your computer is handy, but it can reach the network and run commands, so a mistake affects the whole machine. Claude Fortress turns my own isolation setup into an open-source Agent Skill: once installed, the agent walks you through sandboxing itself step by step, states the risk tier of each step, and needs your explicit approval for anything high-risk.')}</p>
<p><a class="btn solid" href="https://rose-mys.github.io/claude-fortress/">{B('打开交互式路线图', 'Open the interactive roadmap')} <i>↗</i></a></p>
<h2>{B('三档风险，按步走', 'Three risk tiers, one step at a time')}</h2>
<ul>
<li>{B('<b>A 档 · 纯只读</b>：离线盘点机器配置，不写文件、不联网、不改网卡。', '<b>Tier A · read-only</b>: an offline inventory of the machine — no writes, no network, no adapter changes.')}</li>
<li>{B('<b>B 档 · 可逆</b>：中性的功能探测，随时能撤回。', '<b>Tier B · reversible</b>: neutral functional probes that can be undone.')}</li>
<li>{B('<b>C 档 · 高风险</b>：改网关规则、可能断网的动作，必须你本人逐项确认。', '<b>Tier C · high-risk</b>: gateway rules and anything that might cut the network — each needs your own sign-off.')}</li>
</ul>
<h2>{B('几条路线', 'Routes')}</h2>
<ul>
<li>{B('<b>虚拟机堡垒</b>：Windows 虚拟机只接一个隔离网段，出口经过一台默认拒绝的 OpenWrt 网关，客机再加一层防火墙白名单。', '<b>VM fortress</b>: a Windows VM on a single isolated network, egress through a default-deny OpenWrt gateway, plus a firewall allow-list inside the guest.')}</li>
<li>{B('<b>本机轻量</b>：不开虚拟机，用独立浏览器配置和命令行做应用层隔离。', '<b>Lightweight local</b>: no VM; app-level isolation with separate browser profiles and the CLI.')}</li>
<li>{B('<b>远程开发机</b>：把 Agent 放在一台 Linux 服务器上，本机只连终端。', '<b>Remote dev box</b>: run the agent on a Linux server and only connect a terminal locally.')}</li>
<li>{B('<b>可选进阶：多 Agent 协作</b>：共享协作区、两层 Git、交接文档制度，和账号、网络无关，可以单独用。', '<b>Optional: multi-agent workflow</b>: a shared workspace, two-level Git and handoff documents — independent of accounts or networking.')}</li>
</ul>
<h2>{B('先自检，再上线', 'Self-test before going live')}</h2>
<p>{B('它不是"装了就安全"的黑盒。每台机器的系统、网卡和固件都不同，所以 Skill 会陪你在自己的机器上做四类实测：冷启动时网关默认不放行、重启或重载规则后边界依然闭合、主动断开上游时客机彻底断网不回退直连、DNS / IPv6 / UDP / WebRTC 没有泄漏。',
      'It is not a black box that makes you safe on install. Every machine differs, so the Skill has you run four checks on your own hardware: the gateway forwards nothing on a cold boot, the boundary stays closed after restarts and rule reloads, the guest goes fully offline (no fallback) when upstream is cut, and DNS / IPv6 / UDP / WebRTC do not leak.')}</p>
<h2>{B('怎么装', 'Install')}</h2>
<p>{B('Claude Code 里输入：', 'In Claude Code:')} <code>/plugin marketplace add Rose-MYS/claude-fortress</code> {B('再', 'then')} <code>/plugin install fortress@rose-mys</code>{B('。也可以 git clone 到 Skills 目录，或下载 Release 里的 zip 上传到 Claude 应用。', '. You can also git clone it into your Skills folder, or upload the release zip to the Claude app.')}</p>
<p class="note">{B('多个 Agent 协作完成：经过两轮独立红队审阅并修复全部高优先级问题；仓库只放脱敏后的模板和文档，不含任何真实配置或账号信息。',
 'Built with several agents and two rounds of independent red-team review, with every high-priority issue fixed; the repo holds only sanitised templates and docs, with no real configs or account data.')}</p>""",
)
