"""Small animated scenes shared by the home carousel, catalogue and project pages."""
from math import cos, sin, pi
from random import Random

from scenes import backdrop, dots, gradient, halo, lattice, plate


def conducting_hand(side):
    # Wrist and four joints per digit, in camera landmark order.
    pts = [(1, 52), (26, 27), (46, 14), (64, -3), (77, -12),
           (23, -16), (29, -49), (37, -68), (46, -85),
           (3, -20), (2, -55), (4, -79), (8, -99),
           (-17, -15), (-23, -45), (-27, -66), (-26, -82),
           (-33, -6), (-46, -25), (-54, -42), (-55, -56)]
    segments = [(i, i+1) for i in range(1,21) if i%4] + [(0,1),(0,5),(5,9),(9,13),(13,17),(17,0)]
    skeleton = ''.join(f'M{pts[i][0]} {pts[i][1]}L{pts[j][0]} {pts[j][1]}' for i,j in segments)
    nodes = ''.join(f'<circle cx="{x}" cy="{y}" r="{3.6 if i%4==0 else 2.2}"/>' for i,(x,y) in enumerate(pts))
    x, y, tilt, colour, swing = ((146,214,-18,"#72ffe7",1) if side==1 else (455,192,-9,"#ffcb74",-1))
    return f"""<g transform="translate({x} {y}) scale({side} 1)">
<g style="transform:translateY(calc({14*swing}px * sin(12.566rad * var(--phase,0)))) rotate(calc({tilt}deg + {9*swing}deg * sin(6.28rad * var(--phase,0))));transform-origin:1px 52px">
<path d="M-23 50L25 48L56 335H-144Z" fill="url(#band-coat)" stroke="#74669e" stroke-width="2"/>
<path d="M-30 86L-46 130L-27 137L-58 239L-102 304Z" fill="#323250"/>
<path d="M-27 54L24 49L28 72L-34 79Z" fill="#e6dff5"/><path d="M-30 64L25 60V67L-32 73Z" fill="#b9aed2"/>
<path d="M-22 58Q-21 45-36 16L-43-7L-61-51Q-64-61-55-62Q-50-63-45-51L-27-20L-35-76Q-37-87-28-89Q-19-90-17-77L-7-31L-2-96Q-1-108 9-106Q18-105 16-93L13-31L36-86Q41-97 50-92Q57-88 52-77L32-20Q29 2 43 2L62-13Q77-26 85-15Q88-9 79-3L48 26Q29 39 23 55Z" fill="url(#band-palm)" stroke="{colour}" stroke-linejoin="round" stroke-width="2"/>
<path d="M-29 1L0 50L22-16ZM24 0L1 50L46 14Z" fill="{colour}" opacity=".15"/>
<path d="{skeleton}" stroke="{colour}" fill="none" stroke-width="1.7" opacity=".84"/>
<g fill="#ffffea" stroke="{colour}" stroke-width="1.5">{nodes}</g>
<circle cx="1" cy="52" r="8" fill="none" stroke="{colour}" opacity=".7"/>
</g></g>"""


def ensemble():
    lamps = ''.join(f'<circle cx="{i}" cy="{y}" r="3.3" fill="#ffdb9d"/><circle cx="{i}" cy="{y}" r="16" fill="url(#band-light)" opacity=".62"/>'
                    for i,y in [(82,87),(173,60),(251,48),(349,48),(427,60),(518,87)])
    players = []
    for i,x in enumerate([36,85,155,200,248,348,395,455,509,560]):
        s = 1 if x < 300 else -1
        y = 184 + (i%3)*13
        players.append(f"""<g transform="translate({x} {y}) scale({s} 1)">
<circle cy="-16" r="10.7" fill="#251a39" stroke="#ed946d" stroke-width="1.3"/>
<path d="M-15 52V10Q-14-7 0-7Q10-7 17 6L28-11L35-7L21 19L12 15V52Z" fill="#16132d"/>
<path d="M7-11H36V-14L46-20V-3L36-9H7Z" fill="#ffc65d"/><path d="M20-11v7h12v-7" fill="none" stroke="#fc8e56" stroke-width="2"/>
<path d="M-21 13H18L13 56H-15Z" fill="#422c51" stroke="#95628d"/>
<path d="M-10 25L-1 34L8 25M-10 32L-1 41L8 32" fill="none" stroke="#f0ac6c" stroke-width="2"/></g>""")
    tiers = ''.join(f'<path d="M-400 {y+60}Q300 {y-60} 1000 {y+60}" fill="none" stroke="{c}" stroke-width="{w}"/>'
                    for y,c,w in [(275,"#14132a",90),(247,"#efa464",2),(270,"#724e7b",3),(297,"#f2a060",2),(323,"#875d85",2)])
    curtain = ''.join(f'<path d="M{x} -220Q{x+30} 13 {x-67} 227H{x-128}L{x-65}-220Z" fill="url(#band-fold)"/>'
                      for x in range(-259,119,47))
    staff = ''.join(f'M211 {100+j*6}C240 {62+j*6} 307 {145+j*6} 386 {73+j*6}' for j in range(5))
    notes = ''.join(f'<g transform="translate({x} {y}) rotate(10)"><ellipse rx="6.4" ry="4.5" transform="rotate(-28)"/><path d="M4 0V-23H6V1Z"/></g>' for x,y in ((235,110),(268,105),(310,122),(348,116),(371,92)))
    return plate(f"""
{backdrop("band",("#191333","#704478","#1c1738"),"#ff9864",300,181)}
<defs>{gradient("band-fold","#281336","#863258","#451237",horizontal=True)}
{gradient("band-coat","#11142c","#393058","#0f1025",horizontal=True)}
{gradient("band-palm","#64508e","#302b57","#171e40")}
{halo("band-light","#ffce7d")}</defs>
{dots(18,148,-110,247,"#fff4ce")}
<g fill="#ffe4ac" opacity=".13"><path d="M173 60L155 244H338ZM427 60L280 244H469ZM251 48L217 227H320ZM349 48L270 227H385Z"/></g>
<path d="M-296 122Q300-110 896 122L896-350H-296Z" fill="#18112b" stroke="#e49865" stroke-width="3"/>
<path d="M-160 201Q300-124 760 201M-126 205Q300-109 726 205" fill="none" stroke="#da9066" stroke-width="2" opacity=".66"/>
{lamps}<g>{curtain}</g><g transform="translate(600 0) scale(-1 1)">{curtain}</g>
<g fill="none" stroke="#ffdfa2" opacity=".5" stroke-width="1.2"><path d="{staff}"/></g>
<g fill="#fff2bc" style="transform:translateY(calc(4px * sin(12.56rad * var(--phase,.5))))">{notes}</g>
{''.join(players)}
<g transform="translate(300 208)" stroke="#ffc47d" stroke-width="2">
<circle cy="-47" r="11" fill="#2a1834"/><path d="M-17 0V-20Q-17-38 0-38T17-20V0Z" fill="#221737"/>
<path d="M-28-30L-10-13M27-38L6-13M-35-23V34M35-21V34"/>
<path d="M-47-23H-20M20-21H48" stroke-width="4"/><circle r="26" fill="#5a273e"/><circle r="21" fill="#251e3a"/>
<path d="M-8 2Q0-13 9 2Q0 15-8 2Z" fill="#f6bd75"/></g>
<path d="M-840 237H1554V860H-840Z" fill="#100e24"/>{tiers}
<path d="M216 335L246 266L300 273L355 266L388 335L300 350Z" fill="#f6dab2" stroke="#482c46" stroke-width="6" stroke-linejoin="round"/>
<path d="M300 273V348M235 310L290 318M240 297L290 305M244 284L290 292M310 318L365 310M310 305L361 297M310 292L355 284" stroke="#896376" stroke-width="2" stroke-dasharray="7 3"/>
{conducting_hand(1)}{conducting_hand(-1)}
""","Two tracked hands conducting a jazz ensemble under stage lights", "舞台灯光下，双手通过手势识别指挥爵士大乐队")


def university():
    cols = ''.join(f'<path d="M{x} 192h12v82h-12z" fill="url(#hall-pillar)"/><path d="M{x-3} 192h18M{x-2} 198h16M{x-2} 270h16M{x-3} 276h18" stroke="#ebc998" stroke-width="4"/>' for x in range(200,408,27))
    windows = ''.join(f'<rect x="{x}" y="{y}" width="11" height="21" fill="#f9ba6f"/><path d="M{x+5} {y}v21M{x} {y+9}h11" stroke="#b0785d"/>' for x in [94,119,144,445,470,495] for y in [208,244])
    icons = ["M-13-9H-4L0-6L4-9H13V9H4L0 12L-4 9H-13ZM0-6V11",
             "M-13-8H13V10H-13ZM-12-7L0 3L12-7", "M-12-10H12V12H-12ZM-12-3H12M-6-14V-7M6-14V-7M-6 4H0",
             "M-13-10H13V7H-13ZM0 7V12M-6 12H6", "M0 12C-21-9-4-12 0-12C4-12 21-9 0 12ZM-3-3A3 3 0 1 1 3-3A3 3 0 0 1-3-3",
             "M-12 0A12 12 0 0 1 11-5M11-12V-4H4M12 0A12 12 0 0 1-11 5M-11 12V4H-4"]
    apps = []
    for i,(x,y,c) in enumerate([(111,79,"#ffce82"),(60,158,"#b5f8ea"),(108,232,"#efadce"),(487,80,"#b6d7ff"),(543,156,"#ffdca0"),(490,235,"#a2f4d1")]):
        apps.append(f"""<g transform="translate({x} {y})"><g style="transform:translateY(calc(7px * sin(6.28rad * var(--phase,0) + {i}rad)))">
<rect x="-24" y="-24" width="48" height="48" rx="13" stroke="{c}" stroke-width="2" fill="#17253e"/>
<path d="{icons[i]}" stroke="{c}" stroke-linejoin="round" stroke-linecap="round" stroke-width="2.2" fill="none"/></g></g>""")
    return plate(f"""
{backdrop('hall',('#142648','#675d89','#fa9c76'),'#ffab77',300,200)}
<defs>{gradient("hall-pillar","#fcedbf","#b67762",horizontal=True)}
{gradient("hall-dome","#3e7f8b","#213750")}</defs>
{dots(34,117,-40,180,"#f8e7a5")}
<circle cx="300" cy="175" r="126" fill="#ffc476" opacity=".56"/>
<path d="M-600 227L41 195L166 214L463 200L596 212L1190 160V650H-600Z" fill="#252941"/>
<path d="M82 186H518V283H82Z" fill="#6e4450"/><path d="M75 184H525M79 190H522" stroke="#ffcc96" stroke-width="4"/>
{windows}
<path d="M216 147C209 96 249 72 300 65Q390 83 384 147Z" fill="url(#hall-dome)" stroke="#eccf93" stroke-width="2"/>
<g stroke="#98bfc4" stroke-width="2" fill="none">
{''.join(f'<path d="M300 66Q{300+i*1.24} 85 {300+i} 140"/>' for i in range(-70,71,23))}</g>
<path d="M284 72V55H316V72ZM300 56V37" fill="#233654" stroke="#f6d395" stroke-width="2"/>
<path d="M281 54Q300 36 319 54Z" fill="#ffce93"/>
<rect x="171" y="175" width="258" height="104" fill="#713e45"/>
<rect x="248" y="205" width="104" height="74" fill="#ffb46e"/>
<path d="M146 181L300 119L454 181V192H146Z" fill="#ce8c65" stroke="#ffde9c" stroke-width="3"/>
<path d="M170 177L300 129L430 177Z" fill="#583440" stroke="#dda36d" stroke-width="3"/>
<text x="301" y="169" font-family="Georgia,serif" text-anchor="middle" font-size="18" letter-spacing="5" fill="#ffddb1">SEU</text>
{cols}<path d="M175 280H425L464 312H136Z" fill="#8f605e"/>
<path d="M166 283H434M159 291H441M150 299H450M140 307H460" stroke="#edb485" stroke-width="2.4"/>
<g stroke="#ffe0b1" stroke-width="1.6" stroke-dasharray="4 6" fill="none" style="stroke-dashoffset:calc(-120 * var(--phase,.5))">
<path d="M111 79Q9 143 108 232M487 80Q600 154 490 235"/></g>{''.join(apps)}
<path d="M-400 285L171 316L244 337H356L445 312L1000 275V700H-400Z" fill="#141f38"/>
""","United SEU, campus shortcuts around the domed auditorium", "东南大学大礼堂与校园常用网站入口")


def usage():
    series = [18,24,31,18,26,13,41,32,22,36,52,43,61,33,38,59,67,42,45,74,89,72,97,69,86,107]
    bars = []
    for i,h in enumerate(series):
        x = 94+i*11
        bars.append(f'<g style="transform-origin:{x}px 272px;transform:scaleY(calc(.46 + var(--phase,.5) * .54))">'
                    f'<rect x="{x}" y="{272-h}" width="7" height="{h}" rx="2" fill="#5f82f4"/>'
                    f'<rect x="{x}" y="{272-h}" width="7" height="{h//3}" rx="2" fill="#66e5c0"/></g>')
    arc = ''.join(f'<path d="M0-95v{8 if i%6==0 else 4}" transform="rotate({i*5})"/>' for i in range(72))
    return plate(f"""
{backdrop('ag',('#111936','#263867','#14182e'),'#4553ab',454,160)}
{dots(327,161,-65,395,'#cee7ff')}
<defs>{gradient('ag-frame','#425682','#161d38','#192443')}{gradient('ag-track','#9deade','#8391ff','#eea0cc',horizontal=True)}</defs>
<g fill="none" stroke="#819fec" stroke-opacity=".4">
<ellipse cx="300" cy="180" rx="406" ry="116" transform="rotate(-19 300 180)"/>
<ellipse cx="300" cy="180" rx="429" ry="123" transform="rotate(-19 300 180)"/></g>
<g transform="rotate(-4 300 180)">
<rect x="62" y="46" width="445" height="271" rx="19" fill="#080f22" opacity=".5"/>
<rect x="62" y="38" width="445" height="270" rx="19" fill="url(#ag-frame)" stroke="#8caae2" stroke-width="1.6"/>
<path d="M83 73H487" stroke="#7086c1"/>
<g fill="#f7999b"><circle cx="86" cy="56" r="4"/><circle cx="100" cy="56" r="4" fill="#f7cb89"/><circle cx="114" cy="56" r="4" fill="#73dcc6"/></g>
<g font-family="Consolas,monospace" fill="#dbebff" font-size="12" letter-spacing="2">
<text x="145" y="61">ANTIGRAVITY</text><text x="92" y="105">TOTAL TOKENS</text></g>
<text class="count" x="89" y="153" font-size="52" font-family="Georgia,serif" fill="#fff6e6" data-from="42.1" data-to="92.0" data-unit="M">42.1M</text>
<path d="M90 184H367M90 218H367M90 252H367M90 278H367" stroke="#323d68"/>
{''.join(bars)}
<path d="M94 243L106 236L123 245L143 218L155 231L176 214L195 200L217 208L245 185L260 198L278 176L302 192L333 148L351 165L374 128" fill="none" stroke="#fbcb85" stroke-width="2.6" pathLength="100" stroke-dasharray="100" style="stroke-dashoffset:calc(55 - 55 * var(--phase,.5))"/>
</g>
<g transform="translate(455 164)">
<circle r="103" fill="#0c1833" stroke="#617ab3" stroke-width="2"/>
<g stroke="#91acd6">{arc}</g>
<circle r="73" fill="#182640" stroke="#314866" stroke-width="12"/>
<circle r="73" fill="none" stroke="url(#ag-track)" stroke-width="12" stroke-linecap="round" pathLength="100" stroke-dasharray="100" transform="rotate(-90)" style="stroke-dashoffset:calc(60 - 44 * var(--phase,.5))"/>
<text y="13" class="count" font-family="Georgia,serif" font-size="41" fill="#ecf7ff" text-anchor="middle" data-from="40" data-to="84" data-dec="0" data-unit="%">40%</text></g>
""","Antigravity usage dashboard, illustrative token counts and daily activity", "Antigravity 用量面板，每日用量与示例读数")


def ecosystem():
    rng = Random(34)
    cells = ''.join(f'<circle cx="{rng.randrange(-150,750)}" cy="{rng.randrange(-100,475)}" r="{rng.randint(2,16)}" fill="#73f2bc" opacity="{rng.uniform(.02,.18):.2f}"/>' for i in range(110))
    def bot(x,y,r,a,kind):
        c = "#ff8369" if kind else "#85f597"
        return f"""<g transform="translate({x} {y}) rotate({a}) scale({r})">
<g style="transform:translateX(calc(27px * var(--phase,0)))">
<path d="M26 0L113-54Q130 0 113 54Z" fill="{c}" opacity=".09"/>
<path d="M26 0L113-54M26 0L113 54" stroke="{c}" stroke-dasharray="4 5" stroke-width="2" opacity=".56"/>
<g stroke="{c}" fill="none" stroke-width="5" stroke-linecap="round">
<path d="M-20-26l-16-19-15 7M0-25l-10-27-16-4M-20 26l-16 19-15-7M0 25l-10 27-16 4"/>
<path d="M21-13Q26-40 46-42M21 13Q26 40 46 42" stroke-width="3"/></g>
<path d="M-57 0Q-45-48 1-30Q18-24 20 0Q18 24 1 30Q-45 48-57 0" fill="{c}" stroke="#08282d" stroke-width="3"/>
<path d="M-20-29Q-39-5-20 29M-34-26Q-52-3-34 26M-50 0H4" stroke="#123842" stroke-width="3" fill="none" opacity=".64"/>
<circle cx="14" r="28" fill="#12293a" stroke="{c}" stroke-width="3"/>
<g fill="#f7fbdf"><circle cx="25" cy="-11" r="9"/><circle cx="25" cy="11" r="9"/></g>
<g fill="#072438"><circle cx="29" cy="-11" r="5"/><circle cx="29" cy="11" r="5"/></g>
</g></g>"""
    insects = ''.join(bot(*row) for row in [(104,111,.52,31,0),(115,228,.9,-26,0),(366,151,1.16,154,1),(492,258,.53,-104,0),(266,285,.56,-60,0),(474,70,.39,167,0),(229,73,.36,19,0)])
    return plate(f"""
{backdrop('bots',('#082333','#144855','#132e33'),'#1e8d78',182,114)}
{cells}<g fill="none" stroke="#8ec6a0" stroke-opacity=".25">
<circle cx="352" cy="157" r="91" stroke-dasharray="5 6"/>
<circle cx="352" cy="157" r="99"/><path d="M398 68L450 24H527"/>
</g>
{insects}
<g fill="#f1d989" stroke="#da9761" stroke-width="2">{''.join(f'<path transform="translate({x} {y})" d="M-6 0L0-7L7 0L0 7Z"/>' for x,y in [(71,174),(227,151),(242,137),(255,164),(498,143),(78,288),(396,274),(354,264)])}</g>
<g transform="translate(380 305)" fill="none" stroke-width="2">
<path d="M-26 6Q-14-31 0-6T35-1T62-4T100 0T133-12T167-22" stroke="#9df5ac"/>
<path d="M-26 12Q-5 2 14 12T50 9T89 10T127 1T167 4" stroke="#ff886c"/></g>
""","ScriptBots, a predator follows a swarm of plant eaters", "ScriptBots，捕食者与草食小虫的感知视野")


def turbine():
    blades = ''.join(f'<path transform="rotate({i*18})" d="M0-17Q-27-50-14-98L8-100Q-4-60 9-17Z" fill="url(#jet-blade)" stroke="#1d3549" stroke-width="1.1"/>' for i in range(20))
    coil = ''.join(f'<ellipse cx="{298+i*7}" cy="181" rx="34" ry="68" fill="none" stroke="url(#jet-coil)" stroke-width="5"/>' for i in range(13))
    bolts = ''.join(f'<circle cx="{110*cos(i*pi/8):.2f}" cy="{110*sin(i*pi/8):.2f}" r="2.7" fill="#101f34" stroke="#a7c8d6"/>' for i in range(16))
    waves = ''.join(f'<path d="M494 {144+j*5}q12-22 24 0t24 0t24 0t24 0" stroke="{col}" opacity="{1-j*.25}"/>' for j,col in enumerate(["#69ebef","#5599e8","#5c81d1"]))
    return plate(f"""
{backdrop("jet",("#0b1b31","#174363","#091829"),"#2875ac",171,186)}
{lattice("jet-blue","#b4f7ff")}
<defs>
{gradient("jet-body","#d8f0f5","#6885a3","#283c58","#192339","#7393a4")}
{gradient("jet-blade","#39475d","#bad4db","#4d6578",horizontal=True)}
{gradient("jet-coil","#ffe690","#ff9a47","#ea5f23","#722937","#febc6c")}
{halo("jet-flare","#ff9448")}
<clipPath id="jet-scope"><rect x="485" y="117" width="87" height="65" rx="6"/></clipPath>
</defs>
<g stroke="#abdcef" opacity=".6" stroke-width="1.2" fill="none">
<path d="M30 180H588M165 35V325M264 73V300M382 54V298M102 54H412M102 308H412" stroke-dasharray="2 5"/>
<path d="M242 93L290 37H375M58 143L25 120V85M382 264L420 302H524"/>
<circle cx="375" cy="37" r="3"/><circle cx="25" cy="85" r="3"/><circle cx="524" cy="302" r="3"/></g>
<g stroke="#88d1db" stroke-width="1.3">
<path d="M342 96H405Q461 106 461 181T405 265H342Z" fill="url(#jet-body)"/>
<ellipse cx="352" cy="180" rx="43" ry="83" fill="#0e2536"/>
<path d="M209 164H394V198H209Z" fill="url(#jet-body)"/></g>
<ellipse cx="343" cy="184" rx="114" ry="116" fill="url(#jet-flare)" opacity=".46"/>
{coil}
<path d="M137 58H220Q290 63 290 180T220 302H137Z" fill="url(#jet-body)" stroke="#b6e6f1" stroke-width="2"/>
<path d="M229 65Q273 101 272 180T229 295M206 60Q257 101 256 180T206 301" fill="none" stroke="#253854" stroke-width="2"/>
<g transform="translate(144 180) scale(.8 1)">
<circle r="122" fill="url(#jet-body)" stroke="#b2deed" stroke-width="3"/>{bolts}
<circle r="103" fill="#0d1729" stroke="#13263b" stroke-width="5"/>
<g style="transform:rotate(calc(360deg * var(--phase,.5)))">{blades}
<circle r="23" fill="#162d4a" stroke="#98c4d3" stroke-width="2"/>
<path d="M0 0c10-12 23 9 6 13Q-13 17-18-1" stroke="#ffe28b" stroke-width="4" fill="none" stroke-linecap="round"/></g></g>
<path d="M389 114L430 74H528V96M432 199H460M487 254V273H419" stroke="#7aebec" stroke-width="2" fill="none" stroke-dasharray="4 6" style="stroke-dashoffset:calc(-80 * var(--phase,0))"/>
<rect x="460" y="97" width="125" height="159" rx="10" fill="#0c1d33" stroke="#73b4cf" stroke-width="2"/>
<g fill="none" stroke="#315674"><path d="M470 122H575M470 148H575M470 174H575M470 201H575M470 229H575M489 108V242M514 108V242M539 108V242M564 108V242"/></g>
<g font-family="Consolas,monospace" font-size="11" fill="#b4dded"><text x="468" y="117">AC</text><text x="468" y="196">DC</text></g>
<g stroke-width="2.7" fill="none" clip-path="url(#jet-scope)"><g style="transform:translateX(calc(-20px * var(--phase,.5)))">{waves}</g></g>
<path d="M487 212H573M487 223H573" stroke="#ffc361" stroke-width="3" stroke-dasharray="86 6 6 4 6 4 6 4"/>
<path d="M345 116L309 187H334L314 243L377 164H346L366 116Z" fill="#ffdf85" stroke="#57304a" stroke-width="3" style="opacity:calc(.84 + .16 * cos(12.56rad * var(--phase,0)))"/>
""","Aircraft starter and generator with rotating blades, copper windings and AC and DC traces", "航空起动发电系统，旋转叶片、铜线绕组和交直流波形")


def melon():
    wave = ''.join(f'<path d="M{x} 315v-{10+int(20*(.5+.5*cos(n*1.4)))}" stroke="#86e1c3" stroke-width="7" stroke-linecap="round" opacity=".52"/>' for n,x in enumerate(range(105,505,13)))
    return plate(f"""
{backdrop('gu',('#0c2c3b','#166062','#10263d'),'#4abb94',300,196)}
{dots(26,116,-60,381,'#ffe1a8')}
<defs>{gradient("gu-juice","#feafa2","#f57576","#d64259")}{gradient("gu-band","#d0fff1","#71dbc8","#376381")}</defs>
<g fill="none" stroke="#aaffec" opacity=".26"><circle cx="300" cy="200" r="140" stroke-dasharray="4 6"/><circle cx="300" cy="200" r="184"/><circle cx="300" cy="200" r="211"/></g>
<g style="transform:scaleY(calc(.66 + .24 * cos(25.13rad * var(--phase,.5))));transform-origin:300px 316px">{wave}</g>
<g transform="translate(300 166)"><g style="transform:translateY(calc(6px * sin(6.28rad * var(--phase,.5)))) rotate(calc(4deg * sin(6.28rad * var(--phase,.5))))">
<path d="M-130 25C-130-119 130-119 130 25" fill="none" stroke="#10243f" stroke-width="18"/>
<path d="M-130 25C-130-119 130-119 130 25" fill="none" stroke="url(#gu-band)" stroke-width="9"/>
<path d="M-123-2A123 123 0 0 0 123-2Z" fill="#24584d" stroke="#a8f6ae" stroke-width="6"/>
<path d="M-111 0A111 111 0 0 0 111 0Z" fill="#e4fbb0"/>
<path d="M-101 0A101 101 0 0 0 101 0Z" fill="url(#gu-juice)"/>
<path d="M-95 6H95" stroke="#ffd0a7" stroke-width="6"/>
<path d="M-9-4Q-52-8-59-44Q-17-50-9-4ZM-4-4Q-3-66 50-57Q49-14-4-4Z" fill="#b7ea7a"/>
<path d="M-30 40Q0 20 30 40" stroke="#ed7168" stroke-width="3" fill="none"/>
<g fill="#261c39"><ellipse cx="-37" cy="37" rx="10" ry="13"/><ellipse cx="37" cy="37" rx="10" ry="13"/>
<path d="M-15 56Q0 62 15 56Q0 88-15 56Z"/></g>
<g fill="#fff4d5"><circle cx="-34" cy="33" r="4"/><circle cx="40" cy="33" r="4"/></g>
<path d="M-71 48H-59M59 48H71" stroke="#ffd0ac" stroke-width="9" stroke-linecap="round"/>
<g fill="#552d44"><ellipse cx="-74" cy="25" rx="3" ry="5"/><ellipse cx="74" cy="25" rx="3" ry="5"/><ellipse cx="42" cy="74" rx="3" ry="5"/><ellipse cx="-42" cy="74" rx="3" ry="5"/></g>
<g fill="url(#gu-band)" stroke="#112942" stroke-width="4"><rect x="-147" y="-5" width="35" height="66" rx="15"/><rect x="112" y="-5" width="35" height="66" rx="15"/></g>
<path d="M133 54Q130 111 46 97" fill="none" stroke="#18283e" stroke-width="5"/>
<rect x="32" y="87" width="40" height="18" rx="9" fill="#222d46" stroke="#88dbd5" stroke-width="2"/>
</g></g>
<g style="transform:translateY(calc(-14px * var(--phase,.5)))">
<path d="M62 83H137Q151 83 151 99V136Q151 150 137 150H128L139 170L108 150H62Q45 150 45 135V99Q45 83 62 83Z" fill="#fff3d7"/>
<g fill="#174655">{''.join(f'<circle cx="{77+i*21}" cy="117" r="6" style="opacity:calc(.64 + .36 * cos(12.56rad * var(--phase,.5) - {i}rad))"/>' for i in range(3))}</g></g>
<g style="transform:translateY(calc(13px * sin(6.28rad * var(--phase,.5))))"><path d="M455 60H537Q553 60 553 83V116Q553 135 536 135H495L461 152L468 135H455Q438 135 438 118V82Q438 60 455 60Z" fill="#a9f1bc"/>
<path d="M496 85C480 65 450 90 496 118C542 90 512 65 496 85" fill="#ef6270"/></g>
<path d="M102 193l4 17 17 4-17 4-4 17-4-17-17-4 17-4ZM490 200l6 22 22 5-22 6-6 22-6-22-22-6 22-5Z" fill="#ffdd92"/>
""","Xiaogua, a smiling watermelon with a headset and chat bubbles", "戴耳麦的小瓜在群聊里接话")
