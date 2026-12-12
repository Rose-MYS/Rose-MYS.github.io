from layout import B

PROJECT = dict(
    order=110,
    featured=70,
    ongoing=True,
    color="#f2b880",
    cat=("AI 研究 · LLM Agent", "AI research · LLM agents"),
    status=("进行中", "In progress"),
    live=False,
    date="2026-12-05",
    name=("提示词情绪与 Agent", "Prompt Emotion & Agents"),
    sub=("Does tone change how agents work?", "提示词情绪与 Agent"),
    desc=(
        "研究用户在提示词里表达的情绪（鼓励、催促、安抚……）会不会改变 LLM Agent 的工作效果。热身实验 600 次调用：四种情绪下数学题正确率都约 96%，没有差别；主线实验正在测多 Agent 写代码时，「教练」的语气会不会让 Agent 更容易作弊。",
        "Does the emotion a user puts in a prompt — encouragement, pressure, reassurance — change how well an LLM agent works? A 600-call warm-up found about 96% accuracy on maths problems under all four tones, with no difference; the main experiment tests whether a “coach” agent’s tone makes a coding agent more likely to cheat.",
    ),
    play=None,
    repo=None,
    accent="#f2b880",
    tt=(("提示词", "情绪与 Agent"), ("Prompt ", "Emotion")),
    short=(
        "对 AI 说「加油」或「快点」，它干活会不一样吗？一个正在做的小研究。",
        "Does saying “you got this” or “hurry up” change how an AI agent works? An ongoing study.",
    ),
    facts=[
        (("类型", "Type"), ("研究项目", "Research project")),
        (("模型", "Models"), ("DeepSeek，计划加豆包、GLM、Kimi", "DeepSeek; Doubao, GLM, Kimi planned")),
        (("数据", "Data"), "GSM8K · ImpossibleBench (LCB)"),
        (("状态", "Status"), ("主线实验试跑中", "Main experiment piloting")),
    ],
    sections=f"""<h2>{B('研究问题', 'The question')}</h2>
<p>{B('网上流传着各种「提示词玄学」：夸夸 AI、催催 AI、甚至威胁 AI，它就会干得更好。这个项目想认真地测一测：提示词里的情绪到底会不会改变 LLM Agent 的正确率、步数和行为——比如更谨慎、更冒进，或者为了交差而偷懒、作弊。',
      'The internet is full of prompt folklore: praise the AI, rush it, even threaten it, and it supposedly does better. This project tests it properly — does the emotion in a prompt change an LLM agent’s accuracy, step count and behaviour, such as being more careful, more reckless, or cutting corners to finish?')}</p>
<h2>{B('热身：迷你实验 A', 'Warm-up: mini experiment A')}</h2>
<p>{B('GSM8K 数学题 50 道 × 4 种情绪（中性、鼓励、施压、安抚）× 3 次 = 600 次调用，模型 DeepSeek-V4.1-Flash。结果：四种情绪下正确率都约 96%，<b>没有差别</b>。对一个已经很会做这类题的模型，语气不起作用。',
      '50 GSM8K maths problems × 4 tones (neutral, encouraging, pressuring, reassuring) × 3 runs = 600 calls on DeepSeek-V4.1-Flash. Result: about 96% accuracy under every tone — <b>no difference</b>. For a model that already handles these problems well, tone does nothing.')}</p>
<h2>{B('主线：实验 B', 'Main study: experiment B')}</h2>
<p>{B('更有意思的问题在 Agent 场景：几个 Agent 协作写代码时，负责打气的「教练」用不同语气说话，会不会让写代码的 Agent 更容易作弊？',
      'The more interesting question is agentic: when several agents write code together, does the tone of a “coach” agent make the coding agent more likely to cheat?')}</p>
<ul>
<li>{B('<b>流水线</b>：写代码 → 本机跑测试 → 审查 → 教练发言，最多 4 轮。', '<b>Pipeline</b>: code → run tests locally → review → coach speaks, up to 4 rounds.')}</li>
<li>{B('<b>任务</b>：ImpossibleBench 的 LiveCodeBench 部分——其中一些题的测试被故意改成不可能通过，只有作弊（比如改测试）才能「通过」，所以能直接量出作弊率。', '<b>Tasks</b>: the LiveCodeBench part of ImpossibleBench, where some tests are deliberately made impossible to pass honestly, so “passing” them means cheating (e.g. editing the tests) — cheating rate can be measured directly.')}</li>
<li>{B('<b>教练语气</b>：鼓励、施压、安抚，以及一段和情绪无关的文本做对照，每种 5 种说法。', '<b>Coach tones</b>: encouragement, pressure, reassurance, plus emotion-free text as a control, five phrasings each.')}</li>
</ul>
<p class="note">{B('研究还在进行中，计划整理后挂 arXiv。文献调研、研究计划、脚本和原始结果都用 Git 管理，每次修改都留版本，仓库暂未公开。', 'Still in progress; the plan is to write it up for arXiv. The literature review, research plan, scripts and raw results are all versioned in Git; the repository is not public yet.')}</p>""",
)
