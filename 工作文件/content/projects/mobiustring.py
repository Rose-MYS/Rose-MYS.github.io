from layout import B, GH
from content.notes import PAPER_NOTE

PROJECT = dict(
    order=80,
    featured=50,
    color="#5fd1b6",
    cat=("论文复现 · 弦线画", "Paper · String art"),
    status=("可玩", "Playable"),
    live=True,
    date="2026-12-03",
    name=("MöbiuString 弦线画", "MöbiuString string art"),
    sub=("arXiv:2611.33918", "MöbiuString 弦线画"),
    desc=(
        "复现论文《MöbiuString》（作者没公开代码）：所有弦排成一张图，粘起来正好是一条莫比乌斯带，在上面画一小段「母线」就得到一整族整齐的弦。网页里能拖母线看弦，也能把图片变成多色弦线画，和贪心法比一比。",
        "A reproduction of MöbiuString with no public code: lay every chord out on a map and it glues into a Möbius strip, where one short “generatrix” yields a whole family of neat chords. Drag generatrices to see their chords, or turn a picture into multi-colour string art and compare it with the greedy method.",
    ),
    play="https://rose-mys.github.io/mobiustring-web/",
    repo=f"{GH}/mobiustring-web",
    accent="#5fd1b6",
    tt=(("Möbiu", "String"), ("Möbiu", "String")),
    short=(
        "复现弦线画论文：在莫比乌斯带上画母线，生成整齐的多色弦线画。",
        "String art from a new paper: draw generatrices on a Möbius strip to get neat multi-colour chords.",
    ),
    demo=("在下面拖动母线", "Drag a generatrix right here"),
    facts=[
        (("论文", "Paper"), "arXiv:2611.33918"),
        (("技术", "Stack"), ("纯 HTML + JS，无依赖", "Plain HTML + JS, no deps")),
        (("测试", "Tests"), ("16 条", "16 tests")),
        (("许可", "License"), "MIT"),
    ],
    sections=f"""<h2>{B('论文在做什么', 'What the paper does')}</h2>
<p>{B('弦线画就是在钉子之间绕线拼出一张图。一根弦就是「两根钉子」，不分先后。把所有可能的弦摆进一张三角形的针号图，图的上边和左边其实是同一批弦——粘起来正好是一条<b>莫比乌斯带</b>。在这张图上画一小段斜线（论文叫<b>母线</b>），就得到一整族排列整齐的弦，比传统的「一根一根贪心挑」整齐得多。',
      'String art builds a picture by winding thread between pins. A chord is just an unordered pair of pins. Lay every possible chord on a triangular map and its top and left edges turn out to be the same chords — glue them and you get a <b>Möbius strip</b>. A short line on this map (a <b>generatrix</b>) yields a whole family of neatly arranged chords, far tidier than picking chords one by one greedily.')}</p>
<figure class="fig"><img src="img/gallery-512.jpg" alt="512-thread results: full method, ablations and greedy baseline" loading="lazy" style="width:100%;height:auto;background:#fff">
<figcaption>{B('512 根线的成品：完整方法、四项消融和贪心法。完整方法在蝴蝶和帐篷上的 SSIM 都赢过贪心法（0.839 对 0.777，0.845 对 0.710）。', '512-thread results: the full method, four ablations and the greedy baseline. The full method beats greedy on SSIM for both the butterfly and the tent (0.839 vs 0.777, 0.845 vs 0.710).')}</figcaption></figure>
<h2>{B('和论文对照', 'Against the paper')}</h2>
<ul>
<li>{B('附录 A.5 的几何性质（斜率 +1 的弦切同心圆、−1 的弦平行）：对上，误差小于 10⁻⁹。', 'Appendix A.5 geometry (slope +1 chords are tangent to concentric circles, slope −1 chords are parallel): matches to within 10⁻⁹.')}</li>
<li>{B('512 根线时 SSIM 和颜色误差都赢贪心法；128 根时 SSIM 输。消融的方向都和论文一致。', 'At 512 threads it beats greedy on both SSIM and colour error; at 128 it loses on SSIM. Every ablation moves in the paper’s direction.')}</li>
<li>{B('附录 D（去掉数量损失）方向相反：论文线变少，我们线变多。共同点是没有这一项时线数都会偏离预算，原因写在了仓库里。', 'Appendix D (removing the count loss) goes the other way: the paper gets fewer threads, we get more. Either way the count drifts from the budget without it; the repository explains why.')}</li>
</ul>
<p>{B('和论文的差别：论文用 SAM 2 分区域、LPIPS / DINO 打分、显卡；这里全部在浏览器里跑，用前景轮廓当一个区域，用 SSIM 和颜色误差打分，所以数字只能看趋势、不能直接比大小。', 'Differences: the paper uses SAM 2 regions, LPIPS / DINO scores and a GPU; this version runs entirely in the browser with the foreground outline as one region, scored by SSIM and colour error — so compare trends, not raw numbers.')}</p>
<p class="note">{PAPER_NOTE} {B('作者没有公开代码，这不是官方实现。', 'The authors have not released code; this is not the official implementation.')}</p>""",
)
