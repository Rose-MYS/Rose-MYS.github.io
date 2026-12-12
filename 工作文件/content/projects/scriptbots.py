from layout import B, GH
from content.notes import REVIVE_NOTE

PROJECT = dict(
    order=40,
    color="#a6e3a1",
    cat=("老项目翻新 · 人工生命", "Revival · Artificial life"),
    status=("可玩 · v2.0", "Playable · v2.0"),
    live=True,
    date="2026-12-02",
    name=("ScriptBots 网页版", "ScriptBots for the web"),
    sub=("Karpathy 2012 → WebAssembly", "ScriptBots 网页版"),
    desc=(
        "Andrej Karpathy 2012 年停更的人工生命模拟，修好后编成 WebAssembly：看草食和肉食的小虫子靠神经网络大脑进化。可以撒食物、放虫子、给一只起名跟着它的后代，或快进 5 万步看结局。",
        "Andrej Karpathy’s 2012 artificial-life simulation, revived and compiled to WebAssembly: herbivores and carnivores evolve with neural-network brains. Drop food, add bugs, name one and follow its family, or skip 50,000 steps ahead.",
    ),
    play="https://rose-mys.github.io/scriptbots-web/",
    repo=f"{GH}/scriptbots-web",
    accent="#a6e3a1",
    tt=(("ScriptBots ", "网页版"), ("Script", "Bots")),
    short=(
        "Karpathy 的人工生命模拟搬进浏览器：看小虫子靠神经网络进化。",
        "Karpathy’s artificial-life sim in your browser — watch bugs evolve neural-network brains.",
    ),
    demo=("在下面看虫子进化", "Watch the bugs evolve right here"),
    facts=[
        (("原版", "Original"), "Andrej Karpathy · 2012"),
        (("技术", "Stack"), "C++ · Emscripten · WebAssembly"),
        (("测试", "Tests"), ("三端 3 种子 × 2000 步逐位一致", "Bit-identical on 3 platforms, 3 seeds × 2000 steps")),
        (("许可", "License"), "BSD"),
    ],
    sections=f"""<h2>{B('是什么', 'What it is')}</h2>
<p>{B('ScriptBots 是 Andrej Karpathy 2012 年写的人工生命模拟：一群小虫子在世界里找食物、互相捕食、繁殖，每只都有一个小神经网络当大脑（25 路感官输入、9 路动作输出），后代会继承并变异。原版是 C++ + OpenGL，早就停更了。',
      'ScriptBots is Andrej Karpathy’s 2012 artificial-life simulation: bugs forage, hunt and breed, each driven by a small neural-network brain (25 sensor inputs, 9 outputs) that offspring inherit with mutations. The original is C++ + OpenGL and long unmaintained.')}</p>
<h2>{B('翻新做了什么', 'What the revival did')}</h2>
<ul>
<li>{B('修了原版 3 处 bug（GLUT 探测顺序、窗口世界指针未初始化、鼠标按键越界）。', 'Fixed three bugs in the original (GLUT detection order, an uninitialised world pointer, mouse-button overflow).')}</li>
<li>{B('自带随机数和固定的数学函数（移植自 musl），Windows、Linux、网页三端用同样的种子跑出逐位相同的世界。', 'Its own RNG and fixed maths functions (ported from musl), so Windows, Linux and the web produce bit-identical worlds from the same seed.')}</li>
<li>{B('网页观察台：平移缩放、暂停 / 单步 / 调速，点一只虫子看它的大脑输入输出，下方是草食和肉食的种群曲线。', 'A web observatory: pan and zoom, pause / step / speed up, click a bug to see its brain’s inputs and outputs, with herbivore and carnivore population curves below.')}</li>
<li>{B('<b>v2.0「当上帝」</b>：撒食物、放草食或肉食者、清空一片区域、让选中的虫子生一窝；给虫子起名、跟着它和它的孩子；快进 1000 / 1 万 / 5 万步，对比种群的速度、感官等特征。', '<b>v2.0 “play god”</b>: drop food, place herbivores or carnivores, clear a patch, make the selected bug breed; name a bug and follow its family; skip 1,000 / 10,000 / 50,000 steps and compare traits such as speed and senses.')}</li>
</ul>
<p class="note">{REVIVE_NOTE}</p>""",
)
