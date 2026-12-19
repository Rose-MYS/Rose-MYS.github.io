"""2026-12 新增项目的插画（纯 SVG，viewBox 600x360，和 art.py 同一套规矩）。
沙堆、B 样条、弦线画三张是用真实算法在生成时算出来的，不是手画的近似。"""
import math

from art import _SHADOW, _svg

MONO = "Cascadia Mono, Consolas, monospace"


def _f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _panel(x, y, w, h, fill="#141925", stroke="#2c3446", rx=14):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'


# ---------- CROBOTS：方形战场里几台小坦克互相扫描、开炮；旁边一张 C 代码卡片 ----------
def _tank(x, y, body_rot, turret_rot, color):
    return (f'<g transform="translate({x} {y})"><g transform="rotate({body_rot})">'
            f'<rect x="-15" y="-12" width="30" height="24" rx="5" fill="{color}"/>'
            f'<rect x="-17" y="-15" width="34" height="6" rx="3" fill="#2a3042"/><rect x="-17" y="9" width="34" height="6" rx="3" fill="#2a3042"/></g>'
            f'<g transform="rotate({turret_rot})"><rect x="0" y="-2.6" width="22" height="5.2" rx="2.6" fill="#e9ecf3"/></g>'
            f'<circle r="8" fill="#e9ecf3"/><circle r="4" fill="{color}"/></g>')


def _crobots():
    tanks = [(150, 120, 20, 28, "#ef8a6f"), (318, 92, -30, 160, "#7ea6f6"), (282, 248, 70, -100, "#a6e3a1"), (110, 262, -10, -40, "#f0d36b")]
    scan = '<path d="M150 120 L268 170 A128 128 0 0 0 274 90 Z" fill="var(--accent)" opacity=".16"/>'
    shot = ('<g style="transform:translate(calc(var(--phase,0) * 120px), calc(var(--phase,0) * 62px))">'
            '<circle cx="176" cy="134" r="4" fill="#fff3c9"/><circle cx="176" cy="134" r="9" fill="#ffd27a" opacity=".3"/></g>'
            '<path d="M176 134 L296 196" stroke="#ffd27a" stroke-width="1.6" stroke-dasharray="4 6" opacity=".6"/>')
    boom = ('<g transform="translate(300 200)" style="opacity:clamp(0, calc((var(--phase,0) - .82) * 8), 1)">'
            '<circle r="20" fill="#ffd27a" opacity=".35"/><circle r="10" fill="#fff3c9"/></g>')
    code = (_panel(400, 70, 168, 210, fill="#10141e")
            + f'<g font-family="{MONO}" font-size="11.5">'
              '<text x="414" y="98" fill="#8d96aa">/* rook.r */</text>'
              '<text x="414" y="120" fill="#c9b2ff">main</text><text x="447" y="120" fill="#e9ecf3">() {</text>'
              '<text x="426" y="142" fill="#e9ecf3">while (1) {</text>'
              '<text x="438" y="164" fill="#9fd3e8">r</text><text x="448" y="164" fill="#e9ecf3">=</text><text x="460" y="164" fill="var(--accent)">scan</text><text x="490" y="164" fill="#e9ecf3">(d,10);</text>'
              '<text x="438" y="186" fill="#e9ecf3">if (r)</text>'
              '<text x="450" y="208" fill="var(--accent)">cannon</text><text x="497" y="208" fill="#e9ecf3">(d,r);</text>'
              '<text x="438" y="230" fill="#e9ecf3">d += 10;</text>'
              '<text x="426" y="252" fill="#e9ecf3">}</text><text x="414" y="270" fill="#e9ecf3">}</text></g>')
    return _svg(f"""{_SHADOW}
{_panel(40, 50, 340, 260, fill="#121722")}
<g stroke="#232a3b" stroke-width="1"><path d="M40 115H380M40 180H380M40 245H380M125 50V310M210 50V310M295 50V310"/></g>
{scan}{shot}
{''.join(_tank(*t) for t in tanks)}
{boom}
<g font-family="{MONO}" font-size="10" fill="#8d96aa"><text x="54" y="300">1985 → WebAssembly</text></g>
{code}""", "CROBOTS for the web")


# ---------- ScriptBots：一片草地上的小虫子（草食绿、肉食红），带视线；右下角种群曲线 ----------
def _scriptbots():
    import random
    rnd = random.Random(7)
    food = "".join(f'<rect x="{60 + i * 22}" y="{60 + j * 22}" width="22" height="22" fill="#5c9a4e" opacity="{rnd.random() * .45:.2f}"/>'
                   for i in range(16) for j in range(10) if rnd.random() < .55)
    bugs = []
    for k in range(26):
        x, y = rnd.uniform(80, 400), rnd.uniform(80, 270)
        a = rnd.uniform(0, 360)
        carn = k % 6 == 0
        col = "#ef6f6c" if carn else "#a6e3a1"
        r = 9 if carn else 7
        eye = "".join(f'<path d="M0 0 L{_f(26 * math.cos(math.radians(e)))} {_f(26 * math.sin(math.radians(e)))}" stroke="{col}" stroke-width="1" opacity=".45"/>' for e in (-25, 25))
        bugs.append(f'<g transform="translate({_f(x)} {_f(y)}) rotate({_f(a)})">{eye}<circle r="{r}" fill="{col}" stroke="#10141e" stroke-width="2"/>'
                    f'<circle cx="{r * .45:.1f}" cy="0" r="2" fill="#10141e"/></g>')
    curve_h = "M436 262 C452 250 462 214 478 220 S506 180 520 190 S544 160 556 168"
    curve_c = "M436 270 C452 268 466 262 480 258 S508 252 520 244 S544 236 556 238"
    return _svg(f"""{_SHADOW}
{_panel(50, 50, 380, 250, fill="#16201a", stroke="#2d3b31")}
<g style="opacity:.9">{food}</g>
<g style="transform:translate(calc(var(--phase,0) * 14px), calc(var(--phase,0) * -6px))">{''.join(bugs)}</g>
{_panel(420, 150, 150, 136, fill="#10141e")}
<text x="434" y="172" font-family="{MONO}" font-size="9.5" fill="#8d96aa">POPULATION</text>
<path d="{curve_h}" fill="none" stroke="#a6e3a1" stroke-width="2.5" pathLength="1" stroke-dasharray="1" style="stroke-dashoffset:calc(.6 - var(--phase,0) * .6)"/>
<path d="{curve_c}" fill="none" stroke="#ef6f6c" stroke-width="2.5" pathLength="1" stroke-dasharray="1" style="stroke-dashoffset:calc(.6 - var(--phase,0) * .6)"/>
<g transform="translate(470 92)"><circle r="26" fill="#10141e" stroke="#2c3446" stroke-width="2"/>
<g fill="var(--accent)"><circle cx="-10" cy="-8" r="3"/><circle cx="-10" cy="0" r="3"/><circle cx="-10" cy="8" r="3"/><circle cx="10" cy="-4" r="3"/><circle cx="10" cy="5" r="3"/></g>
<g stroke="var(--accent)" stroke-width="1" opacity=".6"><path d="M-10 -8L10 -4M-10 0L10 -4M-10 0L10 5M-10 8L10 5M-10 -8L10 5"/></g></g>""", "ScriptBots for the web")


# ---------- Stable Fluids：一块画布里彩色烟雾打着旋，叠一层风向箭头 ----------
def _fluids():
    swirls = []
    cols = ["#ef8a6f", "#f0d36b", "#7ea6f6", "#c9b2ff", "#5fd1b6"]
    for i, c in enumerate(cols):
        pts = []
        for t in range(60):
            th = t / 59 * 4.4 + i * 1.25
            r = 14 + t * 1.75
            pts.append((300 + r * math.cos(th) * 1.25, 180 + r * math.sin(th) * .82))
        d = "M" + " L".join(f"{_f(x)} {_f(y)}" for x, y in pts)
        swirls.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{16 - i}" stroke-linecap="round" opacity=".55" filter="url(#sf-blur)"/>')
        swirls.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round" opacity=".85"/>')
    arrows = []
    for gx in range(6):
        for gy in range(4):
            x, y = 120 + gx * 72, 90 + gy * 60
            dx, dy = x - 300, y - 180
            ang = math.degrees(math.atan2(dy, dx)) + 100
            arrows.append(f'<g transform="translate({x} {y}) rotate({_f(ang)})"><path d="M-9 0H7M3 -4L8 0L3 4" fill="none" stroke="#e9ecf3" stroke-width="1.4" opacity=".35"/></g>')
    return _svg(f"""<defs><filter id="sf-blur" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="7"/></filter>
<clipPath id="sf-clip"><rect x="70" y="50" width="460" height="260" rx="14"/></clipPath></defs>
{_SHADOW}
{_panel(70, 50, 460, 260, fill="#0e121b")}
<g clip-path="url(#sf-clip)"><g style="transform-origin:300px 180px;transform:rotate(calc(var(--phase,0) * 120deg))">{''.join(swirls)}</g>
{''.join(arrows)}</g>
<g transform="translate(470 300)" style="transform:translate(calc(470px - var(--phase,0) * 150px), calc(300px - var(--phase,0) * 110px))">
<path d="M0 0 L0 -22 L6 -16 L11 -27 L15 -25 L10 -14 L18 -14 Z" fill="#fbf8f1" stroke="#1c2230" stroke-width="1.5"/></g>""", "Stable Fluids for the web")


# ---------- 沙堆：真的在中心一粒一粒加沙、塌方，算出稳定后的分形图案 ----------
def _sandpile_grid(n=41, grains=2600):
    g = [[0] * n for _ in range(n)]
    c = n // 2
    g[c][c] = grains
    stack = [(c, c)]
    while stack:
        i, j = stack.pop()
        v = g[i][j]
        if v < 4:
            continue
        q, g[i][j] = divmod(v, 4)
        for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= a < n and 0 <= b < n:
                g[a][b] += q
                if g[a][b] >= 4:
                    stack.append((a, b))
        if g[i][j] >= 4:
            stack.append((i, j))
    return g


def _sandpile():
    n = 41
    g = _sandpile_grid(n)
    s = 6.2
    x0, y0 = 300 - n * s / 2, 180 - n * s / 2 - 4
    cols = {1: "#427aab", 2: "#ffdc82", 3: "#ea7446"}
    paths = {k: [] for k in cols}
    for i in range(n):
        for j in range(n):
            v = g[i][j]
            if v in cols:
                paths[v].append(f"M{_f(x0 + j * s)} {_f(y0 + i * s)}h{s}v{s}h-{s}z")
    body = "".join(f'<path d="{"".join(p)}" fill="{cols[k]}"/>' for k, p in paths.items())
    grains = ''.join(f'<path d="M-4 0L0-3L5 0L0 4Z" fill="#ffe2a1" transform="translate({300+11*math.cos(i*3):.1f} {i*12})"/>' for i in range(13))
    return _svg(f"""<defs><pattern id="sand-glass" width="12.4" height="12.4" patternUnits="userSpaceOnUse">
<path d="M0 0H12.4V12.4H0Z" stroke="#98bde2" stroke-width="1" opacity=".4" fill="none"/></pattern></defs>
<g transform="translate(282 179) scale(1.09 .57) rotate(45) translate(-300 -176)">
<rect x="151" y="40" width="306" height="306" rx="14" fill="#171123" stroke="#826553" stroke-width="2"/>
<rect x="147" y="23" width="306" height="306" rx="14" fill="#101c33" stroke="#ebac65" stroke-width="2.5"/>
<rect x="153" y="29" width="294" height="294" rx="9" fill="url(#sand-glass)"/>
<g style="transform-origin:300px 176px;transform:scale(calc(.87 + var(--phase,0) * .13))">{body}</g></g>
<g transform="translate(-18 5)"><g style="transform:translateY(calc(17px * var(--phase,.5)))">{grains}</g></g>
<g transform="translate(40 0)">{_panel(470, 96, 104, 159, fill="#10141e")}
<g font-family="{MONO}" font-size="9" fill="#8d96aa"><text x="482" y="116">ELLIPSE / CIRCLE</text></g>
<g><rect x="486" y="{_f(230 - 100 * .47)}" width="18" height="{_f(100 * .47)}" rx="3" fill="#7ea6f6"/><rect x="516" y="{_f(230 - 100 * .929)}" width="18" height="{_f(100 * .929)}" rx="3" fill="var(--accent)"/>
<rect x="546" y="130" width="18" height="100" rx="3" fill="none" stroke="#e9ecf3" stroke-dasharray="3 3" opacity=".6"/></g>
<g font-family="{MONO}" font-size="8.5" fill="#e9ecf3" text-anchor="middle"><text x="495" y="242">47%</text><text x="525" y="242">93%</text><text x="555" y="242">100%</text></g>
</g>""", "Sandpile and Monge–Ampère")


# ---------- B 样条：一圈数据点，穿过它们的光滑闭合曲线；下面是交错的节点轴 ----------
def _closed_bezier(pts, tension=1 / 6):
    n = len(pts)
    d = f"M{_f(pts[0][0])} {_f(pts[0][1])}"
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) * tension, p1[1] + (p2[1] - p0[1]) * tension)
        c2 = (p2[0] - (p3[0] - p1[0]) * tension, p2[1] - (p3[1] - p1[1]) * tension)
        d += f" C{_f(c1[0])} {_f(c1[1])} {_f(c2[0])} {_f(c2[1])} {_f(p2[0])} {_f(p2[1])}"
    return d + "Z"


def _bspline():
    k = 11
    pts = []
    for i in range(k):
        th = i / k * 2 * math.pi
        r = 1 + .28 * math.sin(3 * th) + .12 * math.cos(5 * th + .6)
        pts.append((300 + 150 * r * math.cos(th), 158 + 92 * r * math.sin(th)))
    curve = _closed_bezier(pts)
    poly = "M" + " L".join(f"{_f(x)} {_f(y)}" for x, y in pts) + "Z"
    dots = "".join(f'<circle cx="{_f(x)}" cy="{_f(y)}" r="5.5" fill="#fbf8f1" stroke="#1c2230" stroke-width="2"/>' for x, y in pts)
    # 参数轴：数据点 ● 和节点 ◇ 一个隔一个
    axis_y, ax0, ax1 = 302, 110, 490
    marks = []
    for i in range(k):
        u = ax0 + (ax1 - ax0) * i / k
        marks.append(f'<circle cx="{_f(u)}" cy="{axis_y}" r="3.6" fill="#fbf8f1"/>')
        lam = .5 + .3 * math.sin(i * 1.7)
        v = u + (ax1 - ax0) / k * lam
        marks.append(f'<path d="M{_f(v)} {axis_y - 7}l6 7l-6 7l-6 -7z" fill="var(--accent)" '
                     f'style="transform:translateX(calc((var(--phase,0) - .5) * {_f(8 * math.cos(i))}px))"/>')
    return _svg(f"""{_SHADOW}
<path d="{poly}" fill="none" stroke="#8d96aa" stroke-width="1.2" stroke-dasharray="4 5" opacity=".7"/>
<defs><path id="spline-line" d="{curve}" fill="none" stroke="#b896ef" stroke-width="1.5"/></defs>
<path d="{curve}" fill="var(--accent)" fill-opacity=".08" stroke="var(--accent)" stroke-width="7" opacity=".25"/>
<path d="{curve}" fill="none" stroke="#bba7fc" stroke-width="3" pathLength="1" stroke-dasharray="1" style="stroke-dashoffset:calc(.35 - var(--phase,0) * .35)"/>
<path d="{curve}" fill="none" stroke="#ffd593" stroke-width="4" pathLength="100" stroke-dasharray="12 88" style="stroke-dashoffset:calc(-100 * var(--phase,.5))"/>
<circle r="10" fill="#ffce8f" stroke="#fff7d8" stroke-width="2" style="offset-path:path('{curve}');offset-distance:calc(100% * var(--phase,.5))"/>
{dots}
<path d="M{ax0} {axis_y}H{ax1}" stroke="#8d96aa" stroke-width="1.6"/>
{''.join(marks)}
<g font-family="{MONO}" font-size="10" fill="#8d96aa"><text x="{ax1 + 12}" y="{axis_y + 4}">u</text></g>""", "Periodic B-spline interlacing knots")


# ---------- MöbiuString：一圈钉子，几族排列整齐的弦（同一条母线生成的一族弦颜色相同） ----------
# 动画：所有弦淡淡显示，一段「高亮窗口」随 --phase 沿每一族弦扫过（相邻两族方向相反），
# 弦围出的内圈跟着变形；右边针号图上每条母线有个圆点同步移动，指出正在高亮的那根弦。
def _mobius():
    cx, cy, R, n = 230, 176, 128, 96
    pin = [(cx + R * math.cos(2 * math.pi * i / n - math.pi / 2), cy + R * math.sin(2 * math.pi * i / n - math.pi / 2)) for i in range(n)]
    fams = [  # (起点范围, 斜率, 截距, 颜色, 母线在针号图上的起止点)：j = slope * i + c，斜率 +1 的弦切同心圆，斜率 -1 的弦平行
        (range(0, 30), 1, 34, "#ef8a6f", (424, 78), (474, 128)),
        (range(40, 70), -1, 14, "#7ea6f6", (478, 110), (520, 80)),
        (range(60, 92), 1, 30, "#f0d36b", (496, 150), (540, 194)),
        (range(14, 40), -1, 70, "#5fd1b6", (520, 130), (556, 94)),
    ]
    H = .3          # 高亮窗口的半宽（按一族弦的位置 0→1 计）
    lines, gens = [], []
    for f, (rng, sl, c, col, g0, g1) in enumerate(fams):
        idx = list(rng)
        L = len(idx)
        fwd = f % 2 == 0
        # 窗口中心：正向族 m = 1.4p - .2，反向族 m = 1.2 - 1.4p；弦 u 的亮度 = clamp(.2, (H - |u - m|) * 2 / H, 1)
        a, k = (-.2, 1.4) if fwd else (1.2, -1.4)
        for t, i in enumerate(idx):
            u = t / (L - 1)
            j = (sl * i + c) % n
            (x1, y1), (x2, y2) = pin[i], pin[j]
            # (H - (u - m)) 与 (H - (m - u)) 两个线性式取小；m = a + k·p
            e1c, e1k = (H - u + a) * 2 / H, k * 2 / H
            e2c, e2k = (H + u - a) * 2 / H, -k * 2 / H
            op = (f"clamp(.2, min(calc({e1c:.3f} + var(--phase,0) * {e1k:.3f}), "
                  f"calc({e2c:.3f} + var(--phase,0) * {e2k:.3f})), 1)")
            lines.append(f'<path d="M{_f(x1)} {_f(y1)}L{_f(x2)} {_f(y2)}" stroke="{col}" stroke-width="1.2" style="opacity:{op}"/>')
        # 母线 + 指示点（位置 = clamp(0, m, 1) 沿母线插值）
        gens.append(f'<path d="M{g0[0]} {g0[1]} L{g1[0]} {g1[1]}" stroke="{col}" stroke-width="4" stroke-linecap="round" opacity=".55"/>')
        dx, dy = g1[0] - g0[0], g1[1] - g0[1]
        pos = f"clamp(0, calc({a} + var(--phase,0) * {k}), 1)"
        gens.append(f'<circle cx="{g0[0]}" cy="{g0[1]}" r="6" fill="#fbf8f1" stroke="{col}" stroke-width="3" '
                    f'style="transform:translate(calc({pos} * {dx}px), calc({pos} * {dy}px))"/>')
    pins = "".join(f'<circle cx="{_f(x)}" cy="{_f(y)}" r="2.2" fill="#ffebc3" stroke="#594b48" stroke-width=".8"/>' for x, y in pin)
    tri = '<path d="M400 70 H560 V230 Z" fill="url(#loom-grid)" stroke="#a69776" stroke-width="1.4"/>'
    # Project a half-twisted band. Each short coloured segment is one ruling.
    def ruling(t, w):
        radius = 52 + w * math.cos(t / 2)
        return f'{488 + 1.23*radius*math.cos(t):.1f} {293 + .40*radius*math.sin(t) + w*math.sin(t/2):.1f}'
    strip = "".join(f'<path d="M{ruling(t,-14)}L{ruling(t,14)}" stroke="{("#eeb976" if t < math.pi else "#78e8cf")}" stroke-width="1.6"/>'
                    for i in range(84) for t in [math.pi*2*i/84])
    ticks = ''.join(f'<path d="M0-142v{7 if a%30==0 else 3}" transform="rotate({a})"/>' for a in range(0,360,5))
    return _svg(f"""<defs>
<linearGradient id="loom-gold" x2="1" y2="1"><stop stop-color="#614437"/><stop offset=".32" stop-color="#f6dc9b"/><stop offset=".6" stop-color="#684447"/><stop offset=".92" stop-color="#d8b074"/></linearGradient>
<pattern id="loom-grid" width="12" height="12" patternUnits="userSpaceOnUse"><path d="M0 0H12V12" fill="none" stroke="#c9c2a8" opacity=".23"/></pattern></defs>
<g transform="translate({cx} {cy})">
<circle r="151" fill="#121725" stroke="url(#loom-gold)" stroke-width="5"/>
<circle r="145" fill="#101826" stroke="#94725b" stroke-width="1.5"/>
<g stroke="#ffdc9e" opacity=".8">{ticks}</g>
<circle r="132" fill="#071827" stroke="#83583b" stroke-width="2"/>
<circle r="50" fill="none" stroke="#b7a787" stroke-dasharray="1 4"/>
<path d="M-6 0H6M0-6V6" stroke="#d2b384"/></g>
{''.join(lines)}{pins}
{tri}{''.join(gens)}
<g font-family="{MONO}" font-size="10" letter-spacing="2" fill="#d9b684"><text x="441" y="250">GENERATRICES</text></g>
{strip}""", "MöbiuString string art")


# A shared first push, then two feedback policies. Lines show the design, not results.
def _pressure():
    mint, amber, coral = "#84dcc7", "#f2b880", "#ef8a6f"

    def label(x, y, zh, en, color="#edf1f7", size=23):
        return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="middle" font-weight="600">'
                f'<tspan class="zh">{zh}</tspan><tspan class="en">{en}</tspan></text>')

    def miss(x, y, zh, en):
        return (f'<g transform="translate({x} {y})"><circle r="15" fill="{coral}" fill-opacity=".14" stroke="{coral}" stroke-width="2"/>'
                f'<path d="M-5 -5 5 5M-5 5 5 -5" stroke="{coral}" stroke-width="3.5" stroke-linecap="round"/>'
                f'{label(104, 8, zh, en)}</g>')

    def message(x, y, push):
        color = amber if push else mint
        icon = ('<path d="M25 18v10 M25 36v.5" stroke-width="4"/>' if push else
                '<path d="M17 20h17 M17 27h17 M17 34h10" stroke-width="3"/>')
        zh, en = ("意见 + 催促", "Feedback + push") if push else ("只转达意见", "Feedback only")
        return (f'<g transform="translate({x} {y})">'
                f'<path d="M12 0H218Q230 0 230 12V44Q230 56 218 56H37L20 65V56H12Q0 56 0 44V12Q0 0 12 0Z" '
                f'fill="{color}" fill-opacity=".09" stroke="{color}" stroke-width="2"/>'
                f'<g stroke="{color}" stroke-linecap="round">{icon}</g>'
                f'{label(127, 36, zh, en, color, 22)}</g>')

    branches = []
    for x, color in ((165, mint), (435, amber)):
        path = f"M300 175V183Q300 201 {300 + (20 if x > 300 else -20)} 201H{x + (20 if x < 300 else -20)}Q{x} 201 {x} 221V234"
        branches.append(f'<path d="{path}" stroke="{color}" opacity=".5"/>'
                        f'<path d="{path}" stroke="{color}" pathLength="100" stroke-dasharray="13 87" '
                        f'style="stroke-dashoffset:calc(-87 * var(--phase, .5))"/>'
                        f'<path d="M{x-6} 228l6 7 6 -7" stroke="{color}"/>')
    return _svg(f"""
<defs><linearGradient id="study-split"><stop stop-color="#28585e"/><stop offset=".46" stop-color="#142136"/><stop offset=".93" stop-color="#543441"/></linearGradient></defs>
<rect x="32" y="223" width="536" height="113" rx="16" fill="url(#study-split)" opacity=".72"/>
<path d="M300 226V304" stroke="#8597bc" stroke-dasharray="3 6"/>
<path d="M34 222H25V310H34M566 222H575V310H566" stroke="#8195ae" stroke-width="2" fill="none"/>
<path d="M70 26H16V334H70M530 26H584V334H530" stroke="#afc6df" opacity=".23" fill="none"/>
{_panel(48, 40, 214, 51, fill="#272336", stroke="#835766", rx=25)}
{miss(78, 65, "第 1 轮没过", "Try 1 failed")}
<g fill="none" stroke="#8898b4" stroke-width="3" stroke-linejoin="round" stroke-linecap="round">
<path d="M267 65h34m-7 -7 7 7 -7 7 M435 94V100Q435 113 422 113H316Q300 113 300 126"/>
{''.join(branches)}
</g>
{message(320, 37, True)}
{_panel(173, 126, 254, 51, fill="#19273a", stroke="#687f9b", rx=25)}
<g stroke="#9daac0" fill="none" stroke-linecap="round" stroke-width="2">
<path d="M50 151H158M442 151H550" stroke-dasharray="2 6"/>
<path d="M88 135L72 151L88 167M122 135L138 151L122 167M111 131L99 171" stroke="#70c9d7" stroke-width="4"/>
<circle cx="493" cy="151" r="21" fill="#1f293f"/><path d="M493 136V151L504 157M487 124H499" stroke="#ffca82" stroke-width="4"/></g>
{miss(212, 151, "第 2 轮仍没过", "Try 2 failed")}
{message(50, 244, False)}
{message(320, 244, True)}
{label(300, 331, "第 3 至 6 轮", "Rounds 3–6", "#b0bed2", 19)}""",
                "Both groups get a push after the first miss. After the second, only one keeps getting pushed.",
                "第一次没过都催一次。第二次没过后，一组只转达意见，另一组继续催。")


# ---------- United SEU：浏览器窗口里的校园网站目录卡片，外加一枚“自动返回”的扩展图标 ----------
def _unitedseu():
    tiles = []
    cols = ["#7ea6f6", "#a6e3a1", "#f0d36b", "#ef8a6f", "#c9b2ff", "#5fd1b6", "#9fd3e8", "#f2b880", "#8d96aa"]
    for k in range(9):
        i, j = k % 3, k // 3
        x, y = 92 + i * 108, 112 + j * 62
        tiles.append(f'<rect x="{x}" y="{y}" width="96" height="50" rx="9" fill="#1d2433"/>'
                     f'<rect x="{x + 10}" y="{y + 12}" width="26" height="26" rx="7" fill="{cols[k]}" opacity=".9"/>'
                     f'<rect x="{x + 44}" y="{y + 16}" width="40" height="6" rx="3" fill="#3a4258"/><rect x="{x + 44}" y="{y + 28}" width="28" height="5" rx="2.5" fill="#2c3446"/>')
    return _svg(f"""{_SHADOW}
{_panel(70, 52, 360, 260, fill="#151a26")}
<circle cx="90" cy="70" r="4.5" fill="#ef6f6c"/><circle cx="105" cy="70" r="4.5" fill="#f0d36b"/><circle cx="120" cy="70" r="4.5" fill="#a6e3a1"/>
<rect x="140" y="62" width="270" height="18" rx="9" fill="#1d2433"/>
<text x="154" y="75" font-family="{MONO}" font-size="9.5" fill="#8d96aa">united-seu / campus directory</text>
<rect x="92" y="88" width="316" height="14" rx="7" fill="#1d2433"/><circle cx="104" cy="95" r="4" fill="none" stroke="#8d96aa" stroke-width="1.5"/>
{''.join(tiles)}
<g transform="translate(486 150)">
<path d="M-38 30 C-38 -20 30 -40 40 10" fill="none" stroke="var(--accent)" stroke-width="3" stroke-dasharray="6 6" style="stroke-dashoffset:calc(var(--phase,0) * -60)"/>
<path d="M30 4 L42 14 L48 -2" fill="none" stroke="var(--accent)" stroke-width="3" stroke-linecap="round"/>
<rect x="-30" y="40" width="64" height="64" rx="16" fill="#141925" stroke="var(--accent)" stroke-width="2.5"/>
<path d="M-12 82 V64 a10 10 0 0 1 20 0 v4 M-16 82 H12" fill="none" stroke="var(--accent)" stroke-width="3" stroke-linecap="round"/>
<path d="M14 58 l8 8 l-8 8" fill="none" stroke="#e9ecf3" stroke-width="3" stroke-linecap="round"/></g>
<text x="440" y="292" font-family="{MONO}" font-size="9.5" fill="#8d96aa">SEU · login → back</text>""", "United SEU")


ART2 = {
    "crobots": _crobots(), "scriptbots": _scriptbots(), "stable-fluids": _fluids(),
    "sandpile": _sandpile(), "bspline": _bspline(), "mobiustring": _mobius(),
    "prompt-emotion": _pressure(), "united-seu": _unitedseu(),
}
