from layout import B, GH
from content.notes import PAPER_NOTE

PROJECT = dict(
    order=60,
    color="#f0d36b",
    cat=("论文复现 · 数学物理", "Paper · Math physics"),
    status=("可玩", "Playable"),
    live=True,
    date="2026-12-02",
    name=("沙堆与蒙日-安培方程", "Sandpiles & Monge–Ampère"),
    sub=("arXiv:2611.38299", "沙堆与蒙日-安培方程"),
    desc=(
        "复现一篇 2026 年 11 月的新论文（作者没公开代码）：沙堆塌方次数的分布服从蒙日-安培方程，而不是大家原以为的泊松方程。网页里有沙堆沙盒，也能在浏览器里重跑「圆压成椭圆」的判别实验。",
        "A reproduction of a November 2026 paper with no public code: sandpile toppling counts follow a Monge–Ampère equation, not the Poisson equation people expected. The page has a sandpile sandbox and lets you rerun the circle-to-ellipse experiment in your browser.",
    ),
    play="https://rose-mys.github.io/sandpile-monge-ampere-web/",
    repo=f"{GH}/sandpile-monge-ampere-web",
    accent="#f0d36b",
    tt=(("沙堆与", "蒙日-安培"), ("Sandpiles & ", "Monge–Ampère")),
    short=(
        "复现新论文：沙堆塌方的山形由蒙日-安培方程决定，在浏览器里重跑判别实验。",
        "A new paper reproduced: sandpile toppling follows Monge–Ampère — rerun the deciding experiment in your browser.",
    ),
    demo=("在下面点一点加沙", "Click to add sand right here"),
    facts=[
        (("论文", "Paper"), "arXiv:2611.38299 · 2026-11"),
        (("技术", "Stack"), ("纯 HTML + JS，无依赖", "Plain HTML + JS, no deps")),
        (("结果", "Result"), ("92.9% → 94.6% → 96.0%", "92.9% → 94.6% → 96.0%")),
        (("测试", "Tests"), ("14 条", "14 tests")),
    ],
    sections=f"""<h2>{B('论文在做什么', 'What the paper does')}</h2>
<p>{B('一块区域里每格先放 3 粒沙，再随机一粒一粒往里加。某格满 4 粒就塌：给上下左右各 1 粒，掉出边界的就没了，可能引发连锁雪崩。把每格一共塌了几次画出来，是一座小山。论文发现这座山的形状由<b>蒙日-安培方程</b>决定，而不是原以为的泊松方程。',
      'Fill a region with 3 grains per cell, then drop grains at random. A cell with 4 topples, giving one grain to each neighbour (grains falling off the edge are lost), which can set off avalanches. Plot how many times each cell toppled and you get a hill — and the paper finds its shape is set by a <b>Monge–Ampère equation</b>, not the expected Poisson equation.')}</p>
<h2>{B('判别实验', 'The deciding experiment')}</h2>
<p>{B('把圆形区域横向拉宽 2 倍、纵向压扁一半（面积不变），比较中心塌了多少次：泊松理论预测只剩 47%，蒙日-安培理论预测 100%，论文模拟 98.6%。我们在格距 1/100、1/200、1/400 下各跑 20 对，得到 92.9%、94.6%、96.0%——格子越细越接近 100%。',
      'Stretch the circle to twice the width and half the height (same area) and compare toppling at the centre: Poisson predicts 47%, Monge–Ampère 100%, and the paper’s simulation gives 98.6%. With 20 pairs each at grid spacing 1/100, 1/200 and 1/400 we get 92.9%, 94.6% and 96.0% — approaching 100% as the grid gets finer.')}</p>
<figure class="fig"><img src="img/deficit-vs-paper.png" alt="Our results against the paper's scaling law" loading="lazy" style="width:100%;height:auto;background:#fff">
<figcaption>{B('三个结果都落在论文给出的规律「缺口 ≈ 0.34·√(N h²)」上，顺着规律推到论文的格子是 98.7%（论文 98.6%）。圆心的绝对值也对得上：0.2825 对精确解 0.2821。', 'All three points sit on the paper’s law “gap ≈ 0.34·√(N h²)”; extrapolating to the paper’s grid gives 98.7% (paper: 98.6%). The absolute centre value matches too: 0.2825 vs the exact 0.2821.')}</figcaption></figure>
<h2>{B('网页上能玩什么', 'What you can do in the page')}</h2>
<ul>
<li>{B('<b>沙盒</b>：点击或拖动加沙，看雪崩一圈圈扩散；圆 / 椭圆 / 正方形区域，「沙粒」和「塌方次数」两种视图。', '<b>Sandbox</b>: click or drag to add sand and watch avalanches ripple out; circle / ellipse / square regions, with “grains” and “topplings” views.')}</li>
<li>{B('<b>圆→椭圆实验</b>：在浏览器里十几秒重跑一遍，和理论、论文、离线结果画在一张图里比。', '<b>Circle → ellipse</b>: rerun the experiment in your browser in about ten seconds and compare it with theory, the paper and the offline runs.')}</li>
</ul>
<p class="note">{PAPER_NOTE} {B('论文作者没有公开代码，补充材料也没公开。', 'The authors have not released code or supplementary material.')}</p>""",
)
