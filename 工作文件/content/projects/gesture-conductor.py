from layout import B

PROJECT = dict(
    order=90,
    ongoing=True,
    color="#8a5a2b",
    cat=("数字交互 · 比赛", "Interaction · Competition"),
    status=("团队项目 · 进行中", "Team · Ongoing"),
    live=False,
    date="2026-10-29",
    name=("模拟指挥", "Gesture Driven Ensemble"),
    sub=("Gesture Driven Ensemble", "模拟指挥"),
    desc=(
        "东南大学第一届新生 AI 创客大赛参赛作品。站在摄像头前，用双手像指挥家一样控制一支乐队的速度与音量。",
        "Our entry for the 1st SEU Freshman AI Maker Competition. Stand in front of a camera and conduct a band with your hands — tempo and volume follow your gestures.",
    ),
    play=None,
    repo=None,
    accent="#c9b2ff",
    tt=(("模拟", "指挥"), ("Gesture ", "Ensemble")),
    short=(
        "站在摄像头前，用双手指挥一支乐队。东南大学新生 AI 创客大赛参赛作品。",
        "Conduct a band with your hands in front of a camera. Our SEU Freshman AI Maker Competition entry.",
    ),
    facts=[
        (("比赛", "Competition"), ("东南大学第一届新生 AI 创客大赛", "1st SEU Freshman AI Maker Competition")),
        (("方向", "Track"), ("数字交互类", "Digital interaction")),
        (("形式", "Format"), ("团队项目", "Team project")),
        (("状态", "Status"), ("比赛进行中", "Ongoing")),
    ],
    sections=f"""<h2>{B('这是什么', 'What it is')}</h2>
<p>{B('参与者站在摄像头前，像指挥家一样挥动双手：一只手控制乐队的速度，另一只手控制整体音量。动作不是装饰，而是直接改变音乐的节奏和动态。',
      'Participants stand in front of a camera and conduct with both hands — one hand sets the tempo, the other the overall volume. The gestures are not decoration; they directly reshape the music.')}</p>
<p class="note">{B('比赛还在进行中，更多细节会在比赛结束后补充。', 'The competition is still running — more details will follow once it ends.')}</p>""",
)
