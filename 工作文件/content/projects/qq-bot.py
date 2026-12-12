from layout import B

PROJECT = dict(
    order=120,
    color="#2f7d4f",
    cat=("AI 应用 · 聊天机器人", "AI app · Chatbot"),
    status=("长期运行", "Running"),
    live=False,
    date="2026-10-24",
    name=("QQ 机器人「小瓜」", "Xiaogua QQ Bot"),
    sub=("DeepSeek 接入 QQ", "小瓜 · DeepSeek on QQ"),
    desc=(
        "接入 DeepSeek 等大模型的 QQ 群聊机器人：有人格、有情绪、有长期记忆，会看图、会斗图，还能自己学新梗、写周记，掉线了能自愈。",
        "A QQ group-chat bot powered by DeepSeek and other LLMs — with personas, moods and long-term memory. It reads images, trades memes, picks up new slang, writes a weekly diary and recovers from disconnects on its own.",
    ),
    play=None,
    repo=None,
    accent="#a6e3a1",
    tt=(("QQ 机器人", "「小瓜」"), ("Xiaogua ", "QQ Bot")),
    short=(
        "有人格、有情绪、会记事、会斗图的 QQ 群聊 AI 机器人。",
        "A QQ group-chat AI with personas, moods, memory and a meme habit.",
    ),
    facts=[
        (("类型", "Type"), ("QQ 群聊 AI 机器人", "QQ group-chat AI bot")),
        (("架构", "Stack"), "NapCat · AstrBot · LLM API"),
        (("插件", "Plugins"), ("20 个自研插件", "20 custom plugins")),
        (("状态", "Status"), ("长期在线", "Always on")),
    ],
    sections=f"""<h2>{B('架构', 'Architecture')}</h2>
<p><code>QQ ⇄ NapCat {B('（协议端）', '(protocol)')} ⇄ AstrBot {B('（AI 框架）', '(AI framework)')} ⇄ DeepSeek {B('等大模型 API', 'and other LLM APIs')}</code></p>
<h2>{B('小瓜会做什么', 'What Xiaogua can do')}</h2>
<ul>
<li>{B('<b>人格系统</b>：本体人格加多套预设，可以模仿、切换人格。', '<b>Personas</b>: a core persona plus presets; it can switch or imitate styles.')}</li>
<li>{B('<b>情绪与节奏</b>：七种情绪，先判断该不该接话，再加冷却和每小时上限，不刷屏。', '<b>Mood & pacing</b>: seven moods and a “should I reply?” gate with cooldowns and hourly caps, so it never spams.')}</li>
<li>{B('<b>长期记忆</b>：按人、群、全局三层记忆，聊天中自动提炼。', '<b>Long-term memory</b>: per-person, per-group and global memories distilled from chats.')}</li>
<li>{B('<b>看图和斗图</b>：能看懂群友发的图片；两百多张带语义标签的表情包，可以自主斗图。', '<b>Images & memes</b>: understands pictures people send and picks from 200+ tagged memes on its own.')}</li>
<li>{B('<b>自我进化</b>：定时去 B 站学新梗，感知群里的氛围，调整说话口味。', '<b>Self-evolution</b>: periodically learns new slang from Bilibili and adapts to each group’s vibe.')}</li>
<li>{B('<b>约定追踪和周记</b>：记住聊天里的约定，到点提醒；每周日自动写一篇周记。', '<b>Follow-ups & diary</b>: remembers promises made in chat and checks back; writes a weekly diary every Sunday.')}</li>
<li>{B('<b>作息与自愈</b>：按作息睡觉、起床；看护脚本自动处理掉线、重连和扫码。', '<b>Routine & self-healing</b>: keeps a sleep schedule; a watchdog handles disconnects, reconnection and QR re-login.')}</li>
<li>{B('<b>控制台</b>：网页面板，查看各插件状态，一键暂停或恢复。', '<b>Dashboard</b>: a web panel showing every plugin’s status, with one-click pause and resume.')}</li>
</ul>
<p class="note">{B('机器人涉及账号和 API 密钥，代码不公开。', 'The bot involves account credentials and API keys, so the code is not public.')}</p>""",
)
