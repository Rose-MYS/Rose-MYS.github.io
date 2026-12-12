from layout import B, GH

PROJECT = dict(
    order=20,
    featured=20,
    color="var(--accent-2)",
    cat=("3D 网页游戏", "3D web game"),
    status=("可玩", "Playable"),
    live=True,
    date="2026-08-07",
    name=("郝哥快跑", "Run Haoge Run"),
    sub=("Run Haoge Run", "郝哥快跑"),
    desc=(
        "一款 3D 三车道追逃游戏：郝哥从菜市场一路跑过老街和后巷，完成每一段的目标、抵达出口。躲障碍、收西瓜，用「保熟」技能甩开追兵。",
        "A 3D three-lane chase game: Haoge runs from the market through an old street and a back alley, clearing each segment’s goal to reach the exit. Dodge obstacles, grab watermelons and use the “Baoshu” skill to shake off the chaser.",
    ),
    play="https://rose-mys.github.io/run-haoge-run/",
    repo=f"{GH}/run-haoge-run",
    accent="#ef8a7f",
    tt=(("郝哥", "快跑"), ("Run Haoge ", "Run")),
    short=(
        "3D 三车道追逃：从菜市场一路跑到出口，分段闯关。",
        "A 3D three-lane chase — from the market to the exit, one segment at a time.",
    ),
    demo=("点一下画面再用键盘操作", "Click the game, then use your keyboard"),
    facts=[
        (("类型", "Type"), ("3D 网页游戏", "3D web game")),
        (("引擎", "Engine"), "Three.js"),
        (("平台", "Platform"), ("电脑 / 手机浏览器", "Desktop & mobile browsers")),
        (("离线", "Offline"), ("可以", "Yes")),
    ],
    sections=f"""<h2>{B('操作', 'Controls')}</h2>
<ul>
<li>{B('换道：← → 或 A / D（手机左右滑）', 'Change lane: ← → or A / D (swipe on mobile)')}</li>
<li>{B('转弯：绿灯亮时按 ← 或 → 确认（手机上有专门的按钮）', 'Turn: press ← or → on a green light (dedicated buttons on mobile)')}</li>
<li>{B('跳跃 / 二段跳：↑ 或 W（上滑）', 'Jump / double jump: ↑ or W (swipe up)')}</li>
<li>{B('滑铲 / 快速落地：↓ 或 S（下滑）', 'Slide / fast drop: ↓ or S (swipe down)')}</li>
<li>{B('「保熟」技能：E；暂停：空格 / Esc / P；静音：M', '“Baoshu” skill: E · Pause: Space / Esc / P · Mute: M')}</li>
</ul>
<p class="note">{B('这里嵌入的是游戏在 GitHub Pages 上的在线版本：分段闯关，每段结束自动存档；音效为合成音效。', 'This is the live version hosted on GitHub Pages: a segmented campaign that saves after each segment, with synthesised sound effects.')}</p>""",
)
