from layout import B, GH
from content.notes import PAPER_NOTE

PROJECT = dict(
    order=50,
    featured=40,
    color="#7ea6f6",
    cat=("论文复现 · 流体模拟", "Paper · Fluid simulation"),
    status=("可玩 · v1", "Playable · v1"),
    live=True,
    date="2026-12-02",
    name=("Stable Fluids 网页版", "Stable Fluids for the web"),
    sub=("Stam · SIGGRAPH 1999", "Stable Fluids 网页版"),
    desc=(
        "只看 Jos Stam 的经典论文《Stable Fluids》（SIGGRAPH 1999），从零写出流体求解器：用鼠标一拖就能搅出彩色烟雾，「单步模式」能一步步看论文的四个步骤在做什么。",
        "A fluid solver written from Jos Stam’s classic paper Stable Fluids (SIGGRAPH 1999) alone: drag to stir up coloured smoke, and use step mode to watch the paper’s four stages one at a time.",
    ),
    play="https://rose-mys.github.io/stable-fluids-web/",
    repo=f"{GH}/stable-fluids-web",
    accent="#7ea6f6",
    tt=(("Stable ", "Fluids"), ("Stable ", "Fluids")),
    short=(
        "只看 1999 年的经典论文写出流体模拟：拖一下就搅出彩色烟雾。",
        "A fluid solver written from the 1999 paper alone — drag to stir up coloured smoke.",
    ),
    demo=("在下面拖一拖鼠标", "Drag your mouse right here"),
    facts=[
        (("论文", "Paper"), "Jos Stam · SIGGRAPH 1999"),
        (("技术", "Stack"), ("纯 HTML + JS，无依赖", "Plain HTML + JS, no deps")),
        (("网格", "Grid"), "128 × 128"),
        (("测试", "Tests"), ("7 条求解器测试", "7 solver tests")),
    ],
    sections=f"""<h2>{B('论文在做什么', 'What the paper does')}</h2>
<p>{B('把画面切成 128×128 个格子，每格记两样东西：风往哪吹、有多少烟。每一帧按四步更新：', 'Cut the picture into 128×128 cells, each storing where the wind blows and how much smoke there is. Every frame updates in four steps:')}</p>
<ol>
<li>{B('<b>加力</b>：鼠标推了一把。', '<b>Add force</b>: the mouse gives it a push.')}</li>
<li>{B('<b>搬运</b>：烟和风顺着风走。论文的发明就在这一步——不是把烟往前推，而是「倒着找」这一格的烟上一步在哪，所以时间步再大也不会炸。', '<b>Advect</b>: smoke and wind ride along the flow. The paper’s key idea is here — instead of pushing smoke forward it traces each cell backwards, so even big time steps never blow up.')}</li>
<li>{B('<b>扩散</b>：变糊、变慢（隐式解法）。', '<b>Diffuse</b>: blur and slow down (solved implicitly).')}</li>
<li>{B('<b>去掉挤压</b>：流体不能被压缩，只好绕开、转出漩涡（解一个泊松方程）。', '<b>Project</b>: fluid cannot be compressed, so it swerves into swirls (a Poisson solve).')}</li>
</ol>
<figure class="fig"><img src="img/four-steps.png" alt="The four steps of Stable Fluids" loading="lazy" style="width:100%;height:auto;background:#fff">
<figcaption>{B('每一帧的四个步骤。网页上打开「单步模式」，每按一次「下一步」只走其中一步。', 'The four steps of each frame. Turn on step mode in the page and each “next” runs just one of them.')}</figcaption></figure>
<h2>{B('怎么核对', 'How it was checked')}</h2>
<p>{B('写代码时不看任何现成实现，只看 1999 年的论文；写完后再和 Stam 2003 年公开的 C 代码对照：数学核心一致，只是步骤顺序不同。', 'No existing implementation was consulted while writing — only the 1999 paper. Afterwards it was compared with Stam’s 2003 C code: the maths matches, only the step order differs.')}</p>
<p class="note">{PAPER_NOTE}</p>""",
)
