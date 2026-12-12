from layout import B, GH
from content.notes import PAPER_NOTE

PROJECT = dict(
    order=70,
    color="#c9b2ff",
    cat=("论文复现 · 计算几何", "Paper · Geometry"),
    status=("可玩", "Playable"),
    live=True,
    date="2026-12-03",
    name=("闭合 B 样条的交错节点", "Interlacing knots for closed B-splines"),
    sub=("arXiv:2611.30717", "闭合 B 样条的交错节点"),
    desc=(
        "复现一篇 B 样条插值新论文（作者没公开代码、没给数据）：从论文 PDF 的矢量图里读出数据点，48 组结果和论文最大差 0.011%，还找到论文里两处问题。网页里可以拖点、拖节点，看 BFGS 边优化边移动节点。",
        "A reproduction of a new B-spline interpolation paper with no public code or data: points were read straight from the PDF’s vector figures, all 48 results match the paper within 0.011%, and two errors in the paper turned up. Drag points and knots, and watch BFGS move the knots as it optimises.",
    ),
    play="https://rose-mys.github.io/periodic-bspline-interlacing-web/",
    repo=f"{GH}/periodic-bspline-interlacing-web",
    accent="#c9b2ff",
    tt=(("B 样条", "交错节点"), ("Interlacing ", "knots")),
    short=(
        "复现 B 样条新论文，48 组数字对上论文，还找出论文里两处问题。",
        "A B-spline paper reproduced: 48 numbers match, and two errors in the paper turned up.",
    ),
    demo=("在下面拖一拖点和节点", "Drag points and knots right here"),
    facts=[
        (("论文", "Paper"), "arXiv:2611.30717 · Tang &amp; Zhao"),
        (("技术", "Stack"), ("纯 HTML + JS，无依赖", "Plain HTML + JS, no deps")),
        (("对照", "Match"), ("48 组，能量最大差 0.011%", "48 cases, energy within 0.011%")),
        (("许可", "License"), "MIT"),
    ],
    sections=f"""<h2>{B('论文在做什么', 'What the paper does')}</h2>
<p>{B('给一圈点，要画一条光滑的闭合曲线把它们都穿起来。曲线由一段段拼成，接缝叫「节点」。论文证明：偶数次（2、4、6…）时，只要节点和数据点的参数一个隔一个地交错，方程组就一定有唯一解；再把每个节点在自己区间里的位置当旋钮，用 BFGS 优化让曲线更顺。',
      'Given a ring of points, draw a smooth closed curve through all of them. The curve is stitched from pieces whose seams are called knots. The paper proves that for even degree (2, 4, 6…), if knots and data parameters alternate, the system always has a unique solution — then treats each knot’s position in its interval as a dial and tunes them with BFGS for a fairer curve.')}</p>
<h2>{B('和论文对得上吗', 'Does it match the paper?')}</h2>
<p>{B('作者没公开代码，也没给数据坐标。好在论文的图是矢量图，于是直接从 PDF 里把数据点和节点位置读了出来。', 'The authors published neither code nor coordinates — but the figures are vector graphics, so the data points and knot positions were read straight out of the PDF.')}</p>
<figure class="fig"><img src="img/diff-vs-paper.png" alt="Relative difference of 48 results against the paper" loading="lazy" style="width:100%;height:auto;background:#fff">
<figcaption>{B('48 组结果和论文表 3–5 的相对差：能量 F 最大 0.011%，条件数最大 0.032%，节点位置最大差 2.7×10⁻⁵（图的读数精度）。', 'Relative difference of our 48 results against Tables 3–5: energy F within 0.011%, condition number within 0.032%, knot positions within 2.7×10⁻⁵ (the precision of reading the figures).')}</figcaption></figure>
<h2>{B('复现中发现的两处问题', 'Two problems found in the paper')}</h2>
<ul>
<li>{B('<b>表 5 平移法那一列少算了一截</b>：最后一段参数区间跨过 u = 1，论文只算到 u = 1。按定义完整算，兔子形状的指标高 14–20%；按论文的方式截断，则对到小数点后第 4 位。', '<b>Table 5’s shift-method column stops short</b>: the last parameter interval crosses u = 1, but the paper only integrates up to u = 1. Computed in full, the bunny’s metric is 14–20% higher; truncated the paper’s way, it matches to four decimal places.')}</li>
<li>{B('<b>正文对图 9 的描述和图不符</b>：正文说长颈鹿的 λ「几乎铺满 [0, 1]」，但图里它反而最集中。', '<b>The text contradicts Figure 9</b>: it says the giraffe’s λ “almost fills [0, 1]”, yet in the figure it is the most concentrated.')}</li>
</ul>
<h2>{B('网页上能玩什么', 'What you can do in the page')}</h2>
<ul>
<li>{B('<b>沙盒</b>：拖数据点、双击加删点，拖参数轴上的 ◇ 改节点，点「BFGS 优化」看节点边优化边移动；「自由节点」模式能打破交错条件，看曲线怎么变坏。', '<b>Sandbox</b>: drag or double-click points, drag the ◇ knots on the parameter axis, press “BFGS” to watch knots move as they optimise; “free knots” breaks the interlacing rule so you can watch the curve go wrong.')}</li>
<li>{B('<b>论文复现</b>：四个形状、和论文并排的数字表，还能在浏览器里重跑一组优化。', '<b>Reproduction</b>: four shapes, number tables side by side with the paper, and a rerun of one optimisation in your browser.')}</li>
<li>{B('<b>两个反例</b>：附录 B、C 的反例逐个复现，可以拖参数看条件数怎么变。', '<b>Two counterexamples</b>: Appendices B and C reproduced, with a slider to watch the condition number change.')}</li>
</ul>
<p class="note">{PAPER_NOTE}</p>""",
)
