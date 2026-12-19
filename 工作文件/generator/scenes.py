"""Full-bleed SVG scenes. Outside the 600 × 360 safe area only scenery is drawn."""
from math import cos, sin, pi, radians, atan2, degrees
import re
from random import Random
from html import escape

from art import _svg


def gradient(name, *colors, horizontal=False):
    axis = 'x2="1" y2="0"' if horizontal else 'x2="0" y2="1"'
    stops = ''.join(f'<stop offset="{i/(len(colors)-1):.3f}" stop-color="{c}"/>' for i, c in enumerate(colors))
    return f'<linearGradient id="{name}" {axis}>{stops}</linearGradient>'


def halo(name, color):
    return (f'<radialGradient id="{name}"><stop stop-color="{color}"/>'
            f'<stop offset=".38" stop-color="{color}" stop-opacity=".38"/>'
            f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>')


def dots(seed, count, top, bottom, color):
    rng = Random(seed)
    sky = []
    for i in range(count):
        x, y = rng.randint(-160, 760), rng.randint(top, bottom)
        if i % 10 == 0:
            sky.append(f'M{x} {y-4}l.7 3.3 3.3.7-3.3.7-.7 3.3-.7-3.3-3.3-.7 3.3-.7z')
        else:
            sky.append(f'M{x} {y}h1v1h-1z')
    return f'<path fill="{color}" opacity=".8" d="{"".join(sky)}"/>'


def backdrop(prefix, colors, glow, x=300, y=200):
    return f"""<defs>{gradient(prefix+'bg', *colors)}{halo(prefix+'a',glow)}</defs>
<rect x="-600" y="-300" width="1800" height="960" fill="{colors[0]}"/>
<rect x="-600" width="1800" height="360" fill="url(#{prefix}bg)"/>
<rect x="-600" y="359" width="1800" height="301" fill="{colors[-1]}"/>
<ellipse cx="{x}" cy="{y}" rx="390" ry="240" fill="url(#{prefix}a)" opacity=".6"/>"""


def plate(body, en, zh):
    return _svg(body, escape(en), escape(zh)).replace('class="art"', 'class="art plate"')


def pines(seed, y, amp, scale, color):
    rng = Random(seed)
    paths = []
    for x in range(-275, 884, 9):
        base = y - int(amp * min(1, abs(x-300)/320)**2)
        h = int(rng.uniform(.4, 1.2)*scale)
        paths.append(f'M{x} {base-h}l{-h//5} {h//2}h{h//10}l{-h//6} {h//3}h{h//8}l{-h//6} {h//3}h{2*h//3}l{-h//6} {-h//3}h{h//8}l{-h//6} {-h//3}h{h//10}z')
    return f'<path fill="{color}" d="{"".join(paths)}"/>'


def window(x, y, scale=1):
    return f"""<g transform="translate({x} {y}) scale({scale})">
<circle r="17" fill="url(#cit-lamp)" opacity=".65"/>
<path d="M-4 6V-1Q-4-6 0-8Q4-6 4-1V6Z" fill="#ffdc8f" stroke="#6b4a51" stroke-width="1.3"/>
<path d="M0-7V6M-4 0H4" stroke="#8b5046" stroke-width=".85"/></g>"""


def turret(x, base, height, width, pennant=True):
    # A slate drum with a copper roof, rim lighting, lancets and a flag.
    y = base-height
    flag = """<path d="M0-57V-85" stroke="#b9d4df" stroke-width="1.6"/>
<circle cy="-85" r="2.5" fill="#ffdf97"/>
<g style="transform:skewY(calc(5deg * sin(var(--phase,.5) * 18.85rad)))">
<path d="M1-83C14-90 22-75 38-82L28-74L37-69Q26-65 18-70T1-69Z" fill="#f07047"/>
<path d="M1-83Q8-87 19-81T38-82" fill="none" stroke="#ffcb7d" stroke-width="1.6"/></g>""" if pennant else ""
    depth = round(height * 60 / width)
    return f"""<g transform="translate({x} {y}) scale({width/60:.3f})">
<rect x="-27" width="54" height="{depth}" fill="url(#cit-stone)"/>
<path d="M-25 0V{depth}M23 0V{depth}" stroke="#172942" stroke-width="2" opacity=".5"/>
<rect x="-27" width="54" height="{depth}" fill="url(#cit-block)"/>
<path d="M-32 0H32V7L26 15H-26L-32 7Z" fill="url(#cit-band)"/>
<path d="M-31 6H31M-27 14H27M-27 55H27M-27 59H27" stroke="#13263c" stroke-width="2"/>
<path d="M-26 56H22M-28 8H23" stroke="#acd7e2" opacity=".65"/>
<path d="M-36 0Q-11-31 0-65Q12-29 36 0Z" fill="url(#cit-roof)"/>
<path d="M0-65Q-7-22-16-1H-35Q-12-30 0-65" fill="#ffd68c" opacity=".33"/>
<path d="M0-64Q8-24 11-1H35Q10-34 0-64" fill="#261d45" opacity=".4"/>
<path d="M-36 0H36M-20-22H19M-11-39H10" stroke="#ffd398" stroke-opacity=".7" stroke-width="1.5"/>
{flag}{window(-10,35,.82)}{window(7,35,.82)}
<path d="M-8 76v11M9 76v11" stroke="#11223c" stroke-width="3.5" stroke-linecap="round"/></g>"""


def intercept(x, y, angle, start):
    """The projectile tip reaches the shield as the expanding ring starts."""
    sx, sy = round(136*cos(radians(angle))), round(136*sin(radians(angle)))
    rays = ''.join(f'M{round(10*cos(a))} {round(10*sin(a))}L{round((29+i%4*3)*cos(a))} {round((29+i%4*3)*sin(a))}'
                   for i in range(15) for a in [i*2*pi/15])
    return f"""<g transform="translate({x} {y})" style="--travel:clamp(0, (var(--phase,0) - {start}) * 5, 1);--age:clamp(0, (var(--phase,0) - {start+.2:.2f}) * 6, 1)">
<g style="transform:translate(calc({sx}px * (1 - var(--travel))),calc({sy}px * (1 - var(--travel))));opacity:clamp(0, min(var(--travel) * 8, 1 - var(--age) * 12), 1)">
<g transform="rotate({angle})"><path d="M12 0L104 -4V3Z" fill="url(#cit-trail)"/>
<path d="M0 0L9-4H25V4H9Z" fill="#ecedeb"/><path d="M0 0L9-4V4ZM17-3L26-8V8L17 3Z" fill="#ff8759"/><path d="M25 0H48" stroke="#ffecad" stroke-width="3"/></g></g>
<g style="opacity:clamp(0,min(var(--age) * 17, (1 - var(--age)) * 1.5),1);transform:scale(calc(.32 + var(--age) * 1.14))">
<circle r="45" fill="url(#cit-lamp)"/><circle r="27" fill="none" stroke="#96f7f3" stroke-width="1.7"/>
<path d="{rays}" stroke="#ffe3a0" stroke-width="2.5"/><circle r="10" fill="#fff7dc"/></g></g>"""


def castle():
    rng = Random(72)
    lights = ''.join(window(x,232,.69) for x in (216,234,366,384))
    walls = ''.join(f'M{x} 206v-10h10v10' for x in range(180,420,16))
    crown = ''.join(f'M{x} 157v-11h9v11' for x in range(248,355,19))
    emblem = ''.join(f'<path d="M0-5V-{12+i%3}" transform="rotate({i*30})"/>' for i in range(12))
    ripples = []
    for i in range(62):
        x = rng.choice([104,178,300,300,422])
        y = rng.randint(301,359)
        dx = rng.randint(-18,18)
        width = rng.randint(3,19)
        color = "#ffd58e" if x!=104 else "#9fd9ff"
        ripples.append(f'<path d="M{x+dx} {y}h{width}" stroke="{color}" opacity="{rng.uniform(.15,.72):.2f}"/>')
    return plate(f"""
{backdrop('cit', ('#10162e','#204165','#e39074'), '#6688bc',140,174)}
<defs>
{gradient('cit-stone','#6793ad','#52678c','#353e62','#1b2744',horizontal=True)}
{gradient('cit-band','#97b5cf','#536184','#374164',horizontal=True)}
{gradient('cit-roof','#ffe096','#e97546','#ac3939','#482344',horizontal=True)}
{gradient('cit-water','#35708b','#19364e','#0c142d')}
{gradient('cit-trail','#ffc568','#eb754e00',horizontal=True)}
{halo('cit-lamp','#ffae42')}{halo('cit-moonlight','#c4ecff')}
<pattern id="cit-block" width="24" height="14" patternUnits="userSpaceOnUse"><path d="M0 .5h24M0 7h24M6 0v7M18 7v7" stroke="#141732" opacity=".27" stroke-width=".8"/></pattern>
<pattern id="cit-hex" width="36" height="20.78" patternUnits="userSpaceOnUse"><path d="M0 10.39H6L12 0H24L30 10.39H36M6 10.39L12 20.78H24L30 10.39" fill="none" stroke="#96f8ed" stroke-width=".74"/></pattern>
<radialGradient id="cit-shield" gradientUnits="userSpaceOnUse" cx="300" cy="280" r="225"><stop offset=".5" stop-color="#39d5ca" stop-opacity="0"/><stop offset=".95" stop-color="#5eead9" stop-opacity=".12"/><stop offset="1" stop-color="#7fffee" stop-opacity=".57"/></radialGradient>
</defs>
{dots(13,162,-100,190,'#e3f7ff')}
<circle cx="103" cy="83" r="85" fill="url(#cit-moonlight)" opacity=".48"/>
<path d="M112 56A29 29 0 1 0 131 98A25 25 0 0 1 112 56" fill="#fff4cc"/>
<g style="transform:translate(calc(-66px * var(--phase,.5)),calc(22px * var(--phase,.5)))">
<path d="M485 33L562 9L488 36Z" fill="#e6f0ff" opacity=".55"/><circle cx="485" cy="35" r="2" fill="#fff4d7"/></g>
<g fill="#e7d1be" opacity=".28" style="transform:translateX(calc(var(--phase,.5) * 24px))">
<path d="M-50 107Q10 100 45 105T110 107L180 109H-50M395 79Q435 75 446 77Q469 70 500 77L559 80Z"/>
<path d="M-167 148L80 143L20 139L-10 141L-92 136ZM400 126L554 118L650 121V126Z"/></g>
<path fill="#425988" d="M-500 82L-32 160L-3 134L44 169L70 151L136 196L203 133L320 181L467 126L510 150L572 90L626 133L1100 70V300H-500Z"/>
<path fill="#9cb9d4" opacity=".6" d="M572 90L510 150L555 120L567 124L579 111L626 133ZM203 133L135 196L191 153L195 161L207 147L225 142Z"/>
<path fill="#263e66" d="M-590 200L-5 151L96 225L166 175L300 230L423 158L495 211L548 164L564 177L649 123L1080 198V302H-590Z"/>
<path d="M-440 201L0 190L110 248L330 260L490 240L599 190L1150 215V300H-440Z" fill="#192c49"/>
{pines(7,265,58,27,'#192c49')}
<path d="M-600 278L12 265L88 279L300 257L509 277L625 250L1200 276V330H-600Z" fill="#10223a"/>
{pines(3,284,18,41,'#10223a')}
<path d="M75 280A225 225 0 0 1 525 280Z" fill="url(#cit-shield)"/>
<path d="M75 280A225 225 0 0 1 525 280Z" fill="url(#cit-hex)" opacity=".15"/>
<path d="M75 280A225 225 0 0 1 525 280" stroke="#6efde3" stroke-width="1.9" fill="none"/>
<path d="M70 280A230 230 0 0 1 530 280" stroke="#b5fff4" opacity=".6" stroke-dasharray="3 12" fill="none" style="stroke-dashoffset:calc(-48 * var(--phase,.5))"/>
<g id="cit-palace">
{turret(236,245,88,39,False)}{turret(364,245,88,39,False)}
{turret(300,208,67,56)}
<path d="M180 270V206H420V270Z{walls}" fill="#354363"/>
<path d="M180 206H420V215H180Z" fill="url(#cit-band)"/><path d="M180 215H420V270H180Z" fill="url(#cit-block)"/>{lights}
<path d="M247 272V156H353V272Z{crown}" fill="url(#cit-stone)"/>
<path d="M247 156H353V270H247Z" fill="url(#cit-block)"/>
<path d="M244 155H356V160L351 166H249L244 160Z" fill="url(#cit-band)" stroke="#223756"/>
<path d="M246 155H354M246 218H354" stroke="#afcee0" stroke-width="1.5"/>
<path d="M265 168H335V216H265Z" fill="#172744" opacity=".48"/>
<g transform="translate(300 191)">
<circle r="33" fill="url(#cit-lamp)" opacity=".36"/><circle r="20" fill="#242038" stroke="#edaf6b" stroke-width="1.4"/>
<g stroke="#ffab66" stroke-width="3.2" stroke-linecap="round">{emblem}</g><circle r="5" fill="#ffcd8b"/></g>
{window(258,195,.82)}{window(342,195,.82)}
{turret(180,269,84,56)}{turret(420,269,84,56)}
<path d="M275 273V250A25 25 0 0 1 325 250V273Z" fill="#18263e" stroke="#827787" stroke-width="3"/>
<path d="M282 273V250A18 18 0 0 1 318 250V273Z" fill="#ffd785"/>
<path d="M285 241V270M291 235V270M297 232V270M303 232V270M309 235V270M315 241V270M282 248H318M282 254H318" stroke="#7d4547" stroke-width="2"/>
{window(262,242,.64)}{window(338,242,.64)}
<rect x="264" y="211" width="72" height="15" rx="2" fill="#172944" stroke="#f2b376"/>
<text x="300" y="222" text-anchor="middle" font-family="Georgia,serif" font-size="10.5" letter-spacing="2" fill="#ffce93">CLAUDE</text>
</g>
<path d="M69 301L99 280L163 263L249 256L277 267L325 267L369 255L447 266L509 286L530 301Z" fill="#101c31"/>
<path d="M110 286L163 263L200 260L181 271L150 276L142 291ZM360 263L375 256L443 266L479 281L437 274L421 283Z" fill="#273957"/>
<g fill="#334264"><path d="M188 282L237 260L250 258L227 278L205 279L199 290ZM366 272L392 262L425 270L397 272L409 284Z"/></g>
<g stroke="#ffcf86" stroke-width="2"><path d="M268 288V278M332 288V278M250 299V287M350 299V287"/></g>
{''.join(f'<circle cx="{x}" cy="{y}" r="10" fill="url(#cit-lamp)"/><circle cx="{x}" cy="{y}" r="2.4" fill="#fff2bc"/>' for x,y in [(268,277),(332,277),(250,286),(350,286)])}
<path d="M282 267H318L344 300H256Z" fill="#765868"/><path d="M281 269H319M274 277H326M268 286H332M261 295H339" stroke="#dfa276" stroke-width="2"/>
<rect x="-600" y="299" width="1800" height="420" fill="#0c142d"/><rect x="-600" y="299" width="1800" height="63" fill="url(#cit-water)"/>
<use href="#cit-palace" transform="translate(0 395) scale(1 -.35)" opacity=".24"/>
<g style="transform:translateX(calc(4px * sin(var(--phase,.5) * 12.56rad)))">{''.join(ripples)}</g>
<path d="M-500 282L68 300L128 308L58 315L166 329L208 351L261 370H-500ZM1190 280L524 299L461 314L548 320L443 336L387 361H1190Z" fill="#0a1428"/>
{intercept(110,160,-144,.04)}{intercept(465,127,-40,.34)}{intercept(516,217,-23,.65)}
""", "Claude Fortress under a luminous shield by a mountain lake", "月光下，能量护盾保护着湖畔的 Claude 堡垒")


def framed(art, slug, ink, light, decoration="", *, size=1, x=300, y=180, foreground=""):
    """Give an existing interactive drawing a full-bleed setting; keep its accessible name."""
    tag, _, inner = art.partition(">")
    tag = tag.replace('class="art"', 'class="art plate"')
    prefix = "pc-" + slug
    field = backdrop(prefix, ("#101728", ink, "#0e1624"), light, x, y)
    return f"""{tag}>{field}{decoration}
<g transform="translate({x} {y}) scale({size}) translate(-300 -180)">
{inner.removesuffix('</svg>')}{foreground}</g></svg>"""


def lattice(prefix, color):
    return f"""<defs><pattern id="{prefix}-net" width="36" height="36" patternUnits="userSpaceOnUse">
<path d="M0 36V0H36" fill="none" stroke="{color}" opacity=".13"/>
<path d="M15 18H21M18 15V21" stroke="{color}" opacity=".19" stroke-width=".9"/></pattern></defs>
<rect x="-430" y="-250" width="1460" height="890" fill="url(#{prefix}-net)"/>"""


def dress(originals):
    # Keep paper-reproduction geometry independent of the surrounding artwork.
    math_net = lattice("knot", "#e6bd99")
    rings = ''.join(f'<circle cx="230" cy="176" r="{r}" fill="none" stroke="#d9ba83" opacity=".19" stroke-dasharray="1 5"/>'
                    for r in (157, 164, 200, 217, 269, 313))
    blue_grid = lattice("experiment", "#95c2de")
    panels = ''.join(f'<path d="M{-150+i*24} 405l169-422M{762-i*24} 370L492 -15" stroke="#e9ae7e" opacity=".08"/>'
                     for i in range(10))
    results = {
        "mobiustring": framed(originals["mobiustring"], "thread", "#302533", "#514a53",
                             math_net + rings, size=.96, x=283, y=183),
        "prompt-emotion": framed(originals["prompt-emotion"], "feedback", "#1a233b", "#233b50",
                                 blue_grid, size=.94),
        "sandpile": framed(originals["sandpile"], "sand", "#302533", "#994025",
                           panels + dots(32, 182, 0, 351, "#eac080"), x=264),
        "usage-dashboard": framed(originals["usage-dashboard"], "usage", "#203052", "#394a8b",
                                  lattice("usage","#a6c2f7") + dots(351,89,-24,387,"#e5ecee")),
    }
    # Draw repeating spline contours from the same closed path as the plotted curve.
    curves = "".join(f'<use href="#spline-line" transform="translate(300 158) scale({1+i*.092:.3f}) translate(-300 -158)" opacity="{.36-i*.017:.3f}"/>'
                     for i in range(1,18))
    results["bspline"] = framed(originals["bspline"], "spline", "#242141", "#4d3282", curves, size=.94)
    results["united-seu"] = framed(originals["united-seu"], "campus", "#1a4150","#336683",
         campus() + dots(101,103,-30,173,"#e9e3bd"), size=.84, x=274, y=201)
    results["gesture-conductor"] = framed(originals["gesture-conductor"], "camera", "#262646","#663986",
         stage_lights(), foreground=music_stand())
    results["qq-bot"] = framed(originals["qq-bot"], "melon", "#155250","#337265",
         chat() + dots(57,140,0,308,"#fff8b0"), size=.89, y=177)
    results["scriptbots"] = framed(originals["scriptbots"], "ecosystem", "#163232","#386545",
         leaves(), size=1.01)
    results["starter-generator"] = framed(originals["starter-generator"], "engine", "#15344a","#276186",
         lattice("engine","#9fc6ec") + engine_drawing(), x=261)
    return results


def campus():
    pillars = ''.join(f'<path d="M{x} 135v126m-6-123h12m-12 120h12" stroke="#759699" stroke-width="6"/>' for x in range(354,616,26))
    return f"""<circle cx="474" cy="124" r="95" fill="#eab47f" opacity=".43"/>
<path d="M-400 243H312V122L479 78L655 122V239H950V460H-400Z" fill="#102239"/>
<path d="M300 128L480 74L661 128ZM412 89Q408 40 476 30Q544 40 540 89" fill="#48647a" stroke="#accac4" stroke-width="2"/>
<path d="M425 84Q422 48 476 30Q524 48 527 84M456 79Q446 43 476 30Q495 44 495 79M476 30V15M315 134H622M285 269H680" stroke="#98bfc9" stroke-width="3" fill="none"/>
{pillars}<path d="M260 281H723M241 295H758M210 316H814" stroke="#75aebc" stroke-width="4" opacity=".38"/>"""


def stage_lights():
    beams = ''.join(f'<path d="M{x} -60L{x+delta} 380H{x+delta+135}Z" fill="{color}" opacity=".09"/>'
                    for x,delta,color in [(84,0,"#ffb986"),(162,180,"#cc95ff"),(403,-209,"#7edfff"),(510,-110,"#ffe175")])
    return beams + dots(87,160,-20,360,"#fff4dd") + keys(64,289,.94,36)


def music_stand():
    return """<g transform="translate(300 185)" fill="none" stroke="#d9bcff" stroke-width="2.4" stroke-linecap="round">
<path d="M-24 8V-23L19-30V0M-24-17L19-24"/>
<g fill="#e8d6ff"><ellipse cx="-31" cy="10" rx="7" ry="5"/><ellipse cx="12" cy="2" rx="7" ry="5"/></g></g>"""


def chat():
    return """<g fill="none" stroke="#90f9c3" opacity=".24" stroke-width="1.6">
<circle cx="300" cy="263" r="163"/><circle cx="300" cy="263" r="189" stroke-dasharray="3 7"/>
<path d="M108 231Q64 201 35 259T44 315M483 47Q552 44 563 90T608 130"/>
</g><g fill="#f4c97f">
<path d="M264 88l4 17 18 4-18 4-4 17-5-17-17-4 17-4ZM106 187l4 9 9 4-9 4-4 9-4-9-9-4 9-4Z"/>
</g><path d="M262 232Q240 213 234 176Q269 178 283 217Q284 171 315 157Q327 182 302 216" fill="#79c756"/>
<path d="M222 188Q190 176 182 212Q159 232 152 248M380 177Q405 159 417 188L423 242" stroke="#fcdcb4" stroke-width="3" stroke-dasharray="5 8" fill="none"/>"""


def leaves():
    rng = Random(28)
    return ''.join(f'<path d="M0 0Q22-50 78 0Q36 27 0 0" transform="translate({rng.randint(-144,680)} {rng.choice([14,44,315,356])}) rotate({rng.randint(-120,100)}) scale({rng.uniform(.5,1.8):.2f})" fill="{rng.choice(["#579a68","#54be98","#298676"])}" opacity=".23"/>'
                   for i in range(52))


def engine_drawing():
    return """<g fill="none" stroke="#bfeaf4" stroke-width="1.4" stroke-opacity=".53">
<path d="M137 86H449M137 274H449M150 69V296M403 67V292M186 92L129 31H66M390 110L454 52H555M334 273L385 321H522" stroke-dasharray="5 4"/>
<ellipse cx="155" cy="180" rx="58" ry="121"/><ellipse cx="155" cy="180" rx="51" ry="105"/>
<path d="M65 180H560M91 60V300" stroke-dasharray="8 6"/>
</g>"""


def scanner():
    def bot(x, y, angle, paint):
        return f"""<g transform="translate({x} {y}) rotate({angle})">
<circle r="29" fill="{paint}" opacity=".11"/><circle r="28" stroke="{paint}" stroke-dasharray="9 4" fill="none" opacity=".5"/>
<rect x="-20" y="-17" width="38" height="34" rx="6" fill="#07161f" stroke="#698790"/>
<path d="M-16-13H16M-16 13H16" stroke="#52727b" stroke-width="5" stroke-dasharray="3 2"/>
<path d="M-16-10H10L16-4V5L10 10H-16Z" fill="{paint}"/>
<path d="M-12-7V7M-8-7V7M0 0H24" stroke="#102331" stroke-width="2"/>
<path d="M6 0H27" stroke="#c4eced" stroke-width="4"/>
<circle r="9" fill="#0d293a" stroke="#c4eced"/><circle r="5" fill="{paint}"/></g>"""

    sweep = ''.join(f'<path d="M0 0L133 0" transform="rotate({-i})" stroke="#4affc7" stroke-width="3" opacity="{.44*(1-i/42):.2f}"/>' for i in range(42))
    ticks = ''.join(f'<path d="M0-141v{8 if a%30==0 else 3}" transform="rotate({a})"/>' for a in range(0,360,5))
    code = ['int d, r;', 'main() {','  d = 0;','  while (1) {','    r = scan(d,10);','    if (r)','      cannon(d,r);','    d += 10;', '  }','}']
    terminal = ''.join(f'<text x="376" y="{104+19*i}" fill="#607e8a">{i+1:02}</text>'
                       f'<text x="403" y="{104+19*i}" fill="{("#ffab78" if i in (4,6) else "#bfefda")}">{line.replace(" ","&#160;")}</text>'
                       for i,line in enumerate(code))
    return plate(f"""
{backdrop('rad',('#081522','#103541','#06101b'),'#177077',194,172)}
<defs><pattern id="rad-grid" width="28" height="28" patternUnits="userSpaceOnUse">
<path d="M0 28V0H28" stroke="#73d6c0" opacity=".23" fill="none"/></pattern>
{halo('rad-hit','#ffc157')}</defs>
<rect x="-300" y="-300" width="1200" height="960" fill="url(#rad-grid)"/>
<g transform="translate(193 182)">
<circle r="154" fill="#0c2934" stroke="#29988a" stroke-width="2"/>
<circle r="146" fill="#0d3439" stroke="#12665f"/>
<g stroke="#6be4bc" fill="none" opacity=".7">{ticks}<path d="M0-133V133M-133 0H133" opacity=".4"/>
{''.join(f'<circle r="{r}" stroke-width=".8" stroke-dasharray="3 3"/>' for r in (32,66,99,132))}</g>
<g style="transform:rotate(calc(var(--phase,0) * 360deg - 170deg))">{sweep}<path d="M0 0H133" stroke="#8fffd1" stroke-width="2"/></g>
<path d="M-4 0H4M0-4V4" stroke="#baffdd" stroke-width="2"/>
<g font-size="10.5" font-family="Consolas,monospace" fill="#7ce7d0" text-anchor="middle">
<text y="-115">N</text><text x="116" y="4">E</text><text y="123">S</text><text x="-116" y="4">W</text></g>
<path d="M-107 88L-80 58L-102 26M19-56L48-87L85-78" stroke="#a1edf4" stroke-dasharray="4 5" fill="none" opacity=".55"/>
</g>
{bot(122,136,27,'#ff8968')}{bot(264,114,134,'#80d1fa')}{bot(133,251,-25,'#ffe48a')}{bot(264,210,-131,'#aaffbc')}
<path d="M145 149L264 210" fill="none" stroke="#ffa976" stroke-width="1.8" stroke-dasharray="3 6"/>
<path d="M226 184v-9h12M288 175h12v9M300 236v9h-12M238 245h-12v-9" fill="none" stroke="#ffc474" stroke-width="2"/>
<g style="transform:translate(calc(119px * var(--phase,0)),calc(61px * var(--phase,0)))">
<circle cx="145" cy="149" r="20" fill="url(#rad-hit)"/><circle cx="145" cy="149" r="4" fill="#fff2cc"/></g>
<g style="opacity:clamp(0, (var(--phase,0) - .86) * 9, 1)"><circle cx="264" cy="210" r="36" fill="url(#rad-hit)"/><circle cx="264" cy="210" r="28" stroke="#ffe690" fill="none" stroke-width="2"/></g>
<rect x="362" y="55" width="206" height="256" rx="10" fill="#06131f" stroke="#448489" stroke-width="1.6"/>
<path d="M363 83H567M363 285H567" stroke="#295563"/>
<g font-family="Consolas,monospace" font-size="13">
<circle cx="380" cy="70" r="4" fill="#7de6c0"/><text x="393" y="74" fill="#8acabd">rook.r</text>
<rect x="365" y="166" width="199" height="20" fill="#e79257" opacity=".15" style="transform:translateY(calc(38px * round(down, var(--phase,0) * 1.9, 1)))"/>
{terminal}<text x="378" y="302" font-size="10" letter-spacing="1" fill="#9ddfd6">1985  →  WEBASSEMBLY</text></g>
""", "CROBOTS, a radar sweep and the program driving four robots", "CROBOTS，扫描中的四台机器人和控制程序")


def current():
    # Multiple streamlines braid around two vortices. Animate the dye along
    # the curves rather than spinning a single static spiral as a flat disc.
    rng = Random(448)
    curves = []
    for row,(palette, strand) in enumerate([
        (('#2b66cb','#4fb8e0','#8bffef'), 'M-180 260C-15 165 105 354 213 241S317 46 211 86S155 246 299 199S444 16 627 60S773 170 886 86'),
        (('#5e4ebe','#b58ee9','#ffd4fb'), 'M-175 210C94 412 205 177 335 147S502 236 438 274S301 221 382 131S577 82 746 232'),
        (('#dc466e','#ff8965','#ffd397'), 'M-180 32C-61 139 89 43 122 140S260 357 352 248S531 123 626 226S722 384 827 291'),
        (('#1688ae','#2fdabc','#b1f8ec'), 'M-168 348C39 341 94 258 152 208S292 135 339 201S467 378 595 282S711 150 815 177'),
    ]):
        paths = []
        for i in range(16):
            t = (i-7.5)/7.5
            coords = iter(int(v) for v in re.findall(r'-?\d+',strand))
            d = ''
            for j,command in enumerate(c for c in strand if c.isalpha()):
                d += command
                for k in range({"M": 1, "C": 3, "S": 2}[command]):
                    x, y = next(coords), next(coords)
                    shift = t * (15+20*cos(row+j*1.4+k))
                    d += f'{x+round(t*18*sin(j*3+k))} {y+round(shift+rng.uniform(-1,1))} '
            color = palette[0] if i<6 else palette[1] if i<12 else palette[2]
            if i in (3,9):
                paths.append(f'<path d="{d}" stroke="{color}" opacity=".34" stroke-width="22" filter="url(#fluid-soft)"/>')
            paths.append(f'<path d="{d}" stroke="{color}" opacity="{rng.uniform(.36,.88):.2f}" stroke-width="{rng.uniform(.6,2.9):.2f}"/>')
            if i in (2,7,13):
                paths.append(f'<path d="{d}" stroke="#d7fffa" opacity=".86" stroke-width="1.6" pathLength="900" stroke-dasharray="1 19 6 87" style="stroke-dashoffset:calc(-339 * var(--phase,.5))"/>')
        curves.append(f'<g style="transform:translateY(calc(10px * sin(6.283rad * var(--phase,.5) + {row}rad)))">{"".join(paths)}</g>')
    field = []
    for x in range(-100,740,45):
        for y in range(27,370,44):
            if 65 < y < 300 and 106 < x < 495:
                continue
            angle = degrees(atan2(y-180,x-300))+78
            field.append(f'<path transform="translate({x} {y}) rotate({angle:.0f})" d="M-6 0H6L2-3M6 0L2 3"/>')
    return plate(f"""
{backdrop('flow',('#08112b','#102443','#0b102b'),'#253d83')}
<defs><filter id="fluid-soft" x="-10%" y="-40%" width="120%" height="180%"><feGaussianBlur stdDeviation="8"/></filter></defs>
{dots(44,197,-60,424,'#b8c9df')}
<g fill="none" stroke="#81b8da" stroke-opacity=".38" stroke-width="1.2">{''.join(field)}</g>
<g fill="none" stroke-linecap="round">{''.join(curves)}</g>
<g style="transform:translate(calc(432px - var(--phase,.5) * 187px),calc(237px - var(--phase,.5) * 88px))">
<circle r="19" stroke="#fff" stroke-opacity=".7" fill="none" stroke-dasharray="2 3"/>
<circle r="35" stroke="#b6ebff" fill="none" style="transform:scale(calc(.5 + .65 * var(--phase,.5)));opacity:calc(.68 - .63 * var(--phase,.5))"/>
<path d="M0 0L5 24L10 17L17 27L21 24L14 14H22Z" fill="#fbf8f1" stroke="#1c2230" stroke-width="1.5"/></g>
""","Stable Fluids, flowing filaments of coloured ink", "稳定流体，彩色墨迹缠绕成流线")


def vinyl():
    rng = Random(729)
    grooves = ''.join(f'<circle r="{i}" stroke="{rng.choice(["#6d8caa","#8d759f","#196674"])}" opacity=".48" stroke-width=".75" fill="none"/>' for i in range(46,122,3))
    bars = []
    for i in range(65):
        h = int(5+abs(sin(i*.27)*sin(i*1.21)*39))
        bars.append(f'M{(i-32)*3} {-h}v{2*h}')
    staff = ''.join(f'M20 {i*8+base}H200' for base in [66,143] for i in range(5))
    notes = []
    for i, dy in enumerate((0,2,3,5,3,2,1,0,1,4,2,1)):
        x = 50+i%6*26
        y = 94+(i//6)*77-dy*4
        notes.append(f'<g style="opacity:clamp(.45, var(--phase,.5) * 13 - {i},1)"><ellipse cx="{x}" cy="{y}" rx="5" ry="3.8" transform="rotate(-24 {x} {y})"/><path d="M{x+4} {y}v-26" stroke="#232239" stroke-width="1.8"/></g>')
    return plate(f"""
{backdrop('vi',('#192138','#385269','#141b2c'),'#5da0b9',170,193)}
<defs>{gradient('vi-paper','#fff8dd','#e4d7bd')}{gradient('vi-disc','#456278','#162535','#0c1829','#3e5972','#101829',horizontal=True)}</defs>
<g transform="translate(176 179) rotate(-7)">
<rect x="-137" y="-124" width="294" height="276" rx="10" fill="#101627" stroke="#8c9ca4" stroke-width="2"/>
<circle r="129" fill="#121421" stroke="#a1b4c8" stroke-dasharray="2 4" stroke-width="4"/>
<g style="transform:rotate(calc(360deg * var(--phase,.5)))"><circle r="122" fill="url(#vi-disc)"/>{grooves}
<path d="M-80-89A120 120 0 0 1-29-116L29 116A120 120 0 0 1-29 116Z" fill="#e4f3fb" opacity=".07"/>
<circle r="44" fill="#ed8862"/><circle r="36" fill="none" stroke="#ffe5b0"/><circle r="6" fill="#101824" stroke="#fbe6ce"/></g>
<path d="{''.join(bars)}" fill="none" stroke="#b4f4ff" stroke-width="1.8" stroke-linecap="round"/>
<path d="M-92-50V50" stroke="#fffacc" stroke-width="2" style="transform:translateX(calc(184px * var(--phase,.5)))"/>
<path d="M119-90L129 27L80 77" stroke="#070d16" stroke-width="12" fill="none"/>
<path d="M119-90L129 27L80 77" stroke="#e4e2db" stroke-width="6" fill="none"/>
<circle cx="119" cy="-90" r="17" fill="#3e5570" stroke="#c6d5d8" stroke-width="3"/>
<rect x="63" y="63" width="26" height="19" rx="3" fill="#ffc58a" transform="rotate(-45 76 73)"/></g>
<g transform="translate(353 43) rotate(7)">
<rect x="8" y="6" width="218" height="223" rx="6" fill="#99866d"/>
<rect width="218" height="223" rx="6" fill="url(#vi-paper)"/>
<text x="109" y="34" fill="#463c41" font-family="Georgia,serif" font-size="17" letter-spacing="2" text-anchor="middle">MusicXML</text>
<path d="{staff}M20 66v32M200 66v32M20 143v32M200 143v32" stroke="#675c58" stroke-width="1"/>
<g fill="#232239">{''.join(notes)}</g>
<path d="M54 68l26-8M132 48l26 8M54 141l26 4M132 129l26 8" fill="none" stroke="#26253a" stroke-width="3.6"/></g>
{keys(308,252,1.12,16,4)}
<g transform="translate(308 252) rotate(4) scale(1.12)"><rect y="37" width="13" height="21" rx="2" fill="#fc9360" style="transform:translateX(calc(14px * round(down, var(--phase,.5) * 15.99, 1)))"/></g>
""","Auto Transcription, from the waveform on a record to playable sheet music", "全自动扒谱，从唱片上的波形到钢琴与五线谱")


def keys(x, y, size, count, rotate=0):
    white = ''.join(f'<rect x="{i*14}" width="13.3" height="59" rx="1.8" fill="#f5ead5"/>'
                    for i in range(count))
    black = ''.join(f'<path d="M{i*14-4} 0h8v34l-2 3h-5l-1-3Z" fill="#151e32"/>'
                    f'<path d="M{i*14-3} 31h6" stroke="#51617a"/>'
                    for i in range(1,count) if i % 7 not in (0,3))
    return f'<g transform="translate({x} {y}) rotate({rotate}) scale({size})"><rect x="-6" y="-11" width="{14*count+12}" height="77" rx="6" fill="#091323"/>{white}{black}</g>'


def notebook():
    rings = ''.join(f'<g transform="translate(-195 {i})"><circle cx="8" r="4.6" fill="#806342"/><path d="M-14 5Q-23-5-8-6Q7-7 8 0" stroke="#5d4634" stroke-width="5" fill="none"/><path d="M-15 3Q-21-4-8-5Q6-6 8 0" stroke="#fff0ad" stroke-width="2.6" fill="none"/></g>'
                    for i in range(-90,98,19))
    notes = ''.join(f'<g transform="translate({x} {y}) rotate({angle}) scale({s})"><path d="M0 0V-22L19-26V-4" fill="none" stroke="{col}" stroke-width="3"/><path d="M0-16L19-20" stroke="{col}" stroke-width="3"/><g fill="{col}"><ellipse cx="-4" rx="6" ry="4"/><ellipse cx="15" cy="-4" rx="6" ry="4"/></g></g>'
                    for x,y,s,angle,col in [(51,230,1.2,-18,"#ffbf80"),(105,79,.8,-9,"#83e5cd"),(490,307,.92,12,"#f8cf84"),(555,232,1.25,15,"#ed8587")])
    chords = ''.join(f'<path class="ss-chord" data-x="{x}" d="M{x} 75V{y}" stroke="#689448"/>' for x,y in [(95,25),(113,39),(131,15),(149,33)])
    score = ''.join(f'<path d="M-176 {y}H173" stroke="#c9b799" stroke-width=".65"/>' for y in range(-78,90,12))
    return plate(f"""
{backdrop('ss',('#102236','#22405a','#121f33'),'#508695')}
<defs>{gradient('ss-page','#fff7db','#f5e7c7','#dec59e')}{gradient('ss-pencil','#ffce7c','#f38849','#bc453d',horizontal=True)}
{gradient('ss-play','#dd743800','#e65a4566',horizontal=True)}
<pattern id="ss-studio" width="96" height="42" patternUnits="userSpaceOnUse">
<path d="M0 10Q25 0 52 10T100 10M0 15Q25 5 52 15T100 15" stroke="#b3e3e6" fill="none" opacity=".07"/></pattern></defs>
<rect x="-350" y="-180" width="1300" height="720" fill="url(#ss-studio)"/>
{keys(483,-14,1.14,17,24)}
<g transform="translate(-35 330) rotate(-19)"><rect width="175" height="116" rx="10" fill="#182238" stroke="#7390a4"/><path d="M13 18H153" stroke="#f5b56b" stroke-width="4" stroke-dasharray="6 4"/></g>
<g transform="translate(-35 330) rotate(-19)">{''.join(f'<rect x="{12+25*i}" y="30" width="18" height="18" rx="4" fill="{col}"/>' for i,col in enumerate(["#ffa775","#fa7775","#b5a2ef","#82c2e8","#75d9bd","#ffcf76"]))}</g>
<g transform="translate(294 181) rotate(-8) skewX(-12)">
<rect x="-212" y="-107" width="432" height="250" rx="13" fill="#040f1d" opacity=".44"/>
<rect x="-210" y="-118" width="424" height="247" rx="9" fill="#884235" stroke="#f6a877" stroke-width="2"/>
<rect x="-199" y="-106" width="405" height="226" rx="7" fill="#b39367"/>
<path d="M-193 116H200M-193 112H200M-193 108H200" stroke="#fce8b7" stroke-width="2"/>
<rect x="-199" y="-116" width="404" height="225" rx="6" fill="url(#ss-page)"/>
{score}<path d="M-155-87V92" stroke="#d77061" opacity=".7"/>
<path d="M-174-94H-72" stroke="#cd8350" stroke-width="4" stroke-linecap="round" stroke-dasharray="4 5"/>
<path d="M146-117H187L190-99L183-100L176-92L170-97L148-93Z" fill="#7dbfaa" opacity=".75"/>
{rings}
<g fill="none" stroke-linecap="round" stroke-width="6">
<path class="ss-line" d="M-169 51C-134 51-112-48-72-48S-14 44 34 9S107-74 163-64" stroke="#df5c39"/>
<path class="ss-line" d="M-165-57Q-131-82-107-68T-58-66" stroke="#208581"/>
<path class="ss-line" d="M-105 47Q-84 14-60 29T-20 36" stroke="#6586ba"/>
<path class="ss-line" d="M-26 77L49-33" stroke="#b94670"/>
{chords}</g>
<g fill="#de5b3b"><circle cx="-72" cy="-48" r="5"/><circle cx="34" cy="9" r="5"/></g>
<g class="ss-head" style="transform:translateX(calc(var(--phase,.5) * 340px - 170px))">
<rect x="-32" y="-88" width="32" height="178" fill="url(#ss-play)"/><path d="M0-93V94" stroke="#dc5d35" stroke-width="2"/>
<path d="M-6-95H6L0-86ZM-6 94H6L0 85Z" fill="#da5d38"/></g>
{'<circle class="ss-hit" r="7" fill="#fff6d9" stroke="#f17a42" stroke-width="3" style="display:none"/>'*4}
</g>
<g transform="translate(526 112) rotate(16)">
<path d="M-9-5H9V126L0 154L-9 126Z" fill="#0d1527" opacity=".6" transform="translate(5 4)"/>
<rect x="-9" y="-4" width="18" height="130" rx="2" fill="url(#ss-pencil)"/>
<rect x="-9" y="-17" width="18" height="17" rx="3" fill="#fe9b8c"/>
<path d="M-9-4H9V9H-9Z" fill="#efd098"/><path d="M-9-1H9M-9 5H9" stroke="#886757"/>
<path d="M-9 126L0 153L9 126L2 122L-3 126Z" fill="#ffd49c"/><path d="M-3 145L0 154L3 145Z" fill="#141933"/></g>
<g style="transform:translateY(calc(-10px * sin(var(--phase,.5) * 6.283rad)))">{notes}</g>
<path d="M51 132l3 10 10 3-10 3-3 10-3-10-10-3 10-3ZM528 288l3 10 10 3-10 3-3 10-3-10-10-3 10-3Z" fill="#ffde90"/>
""", "ShapeSound, a playhead follows ink across a music sketchbook", "形声，播放头扫过手绘旋律，画笔变成乐器")


def runner():
    rng = Random(80)
    city = []
    for i in range(-18,50):
        x = i*20
        h = rng.randint(12,48) + int(min(1,abs(300-x)/240)*32)
        city.append(f'<rect x="{x}" y="{160-h}" width="23" height="{h}" fill="#432746"/>')
        if i%5 == 0:
            city.append(f'<path d="M{x+9} {160-h}v-22" stroke="#502a48" stroke-width="2"/>')
        for j in range(3):
            city.append(f'<path d="M{x+4} {166-h+j*8}h12" stroke="{rng.choice(["#905079","#ffac78"])}" stroke-width="3" stroke-dasharray="4 3"/>')
    palm = """<g id="rr-palm" fill="#191833">
<path d="M-7 0Q7-91-22-160Q12-98 7 0Z"/>
<g transform="translate(-21 -157)">
<path d="M0 0Q-47-56-105-7L-67-18L-71-9L-48-18L-54-8L-33-12L-35-6Z"/>
<path d="M0 0Q-62-21-82 47L-59 25L-59 32L-39 12L-41 20Z"/>
<path d="M0 0Q48-45 86 13L55-1L58 7L40-3L41 3Z"/>
<path d="M0 0Q35-4 54 55L30 23L34 39L19 17L21 24Z"/>
<path d="M0 0Q5-47 51-55L31-39L39-40L22-25L29-27Z"/>
<path d="M0 0Q-1-39-53-58L-35-38L-45-40L-19-21L-28-23Z"/></g></g>"""
    rails = ''.join(f'<path d="M{300+x} 155L{300+x*14} 395" stroke="{c}" stroke-width="{w}" {dash}/>'
                    for x,c,w,dash in [(s*dist,col,sw,d) for s in (-1,1) for dist,col,sw,d in
                    [(28,"#ee7968",4,''),(25,"#fbbb88",2,''),(9,"#ffb8a1",3,'stroke-dasharray="14 12" style="stroke-dashoffset:calc(-130 * var(--phase,.5))"')]])
    palms = ''.join(f'<use href="#rr-palm" transform="translate({300+s*x} {y}) scale({s*z} {z})"/>' for s in (-1,1) for x,y,z in [(76,170,.19),(114,185,.32),(169,216,.55),(252,244,.89),(376,293,1.31)])
    return plate(f"""
{backdrop('rr',('#392457','#fb6964','#fa9668'),'#ffe597',300,140)}
<defs>{palm}{gradient('rr-road','#6a3754','#321e42','#141635')}{gradient('rr-sun','#fff7ab','#ffb851')}
<g id="rr-gate"><path d="M-22 0V-26M22 0V-26" stroke="#1c1532" stroke-width="6"/>
<rect x="-31" y="-29" width="62" height="19" rx="3" fill="#ff573e" stroke="#ffcf86"/>
<path d="M-26-11l9-17M-9-11l9-17M8-11l9-17M23-11l6-12" stroke="#ffedc2" stroke-width="7"/></g></defs>
{dots(4,105,-55,89,'#ffd0bd')}
<circle cx="300" cy="124" r="72" fill="url(#rr-sun)"/>
<path d="M226 104H374M226 113H374M225 123H375M225 134H375" stroke="#fe9770" stroke-width="3"/>
<path d="M-300 80L60 119L125 75L180 119L199 102L284 156L412 102L451 125L548 72L716 125L1200 10V170H-300Z" fill="#a44769"/>
{''.join(city)}
<path d="M-600 153H1200V790H-600Z" fill="#18162f"/>
<path d="M-400 153H1000M-400 162H1000M-400 181H1000M-400 206H1000M-400 241H1000M-400 302H1000" stroke="#824566" stroke-width="2.4"/>
<path d="M272 153H328L1120 800H-520Z" fill="#141635"/>
<path d="M272 153H328L604 360H-4Z" fill="url(#rr-road)"/>
{palms}{rails}
<g id="rr-stall">
<path d="M56 186L75 157H156L168 186Z" fill="#fa6d55" stroke="#3e2042" stroke-width="3"/>
<path d="M83 159L68 184M111 159L105 184M138 159L143 184" stroke="#ffdc9d" stroke-width="12"/>
<path d="M62 186V228H162V186" stroke="#f49a71" stroke-width="4" fill="none"/>
<path d="M51 185H172M55 207H168" stroke="#6f3452" stroke-width="7"/>
<path d="M69 211H157V229H69Z" fill="#aa4550"/>
<path d="M75 199H153" stroke="#ffcb6d" stroke-width="8" stroke-dasharray="2 10" stroke-linecap="round"/>
</g><use href="#rr-stall" transform="translate(600 0) scale(-1 1)"/>
<path d="M274 154H326M197 210H401M116 267H484M17 340H583" stroke="#f28287" opacity=".23"/>
<g style="transform:translate(calc(-44px * var(--phase,.5)),calc(34px * var(--phase,.5)))"><use href="#rr-gate" transform="translate(213 219) scale(.84)"/></g>
<g style="transform:translate(calc(59px * var(--phase,.5)),calc(47px * var(--phase,.5)))"><use href="#rr-gate" transform="translate(406 240) scale(1.2)"/></g>
<g fill="#ffdc71" stroke="#fff8b2" stroke-width="2">
<ellipse cx="300" cy="165" rx="4" ry="6"/><ellipse cx="300" cy="181" rx="6" ry="9"/><ellipse cx="300" cy="206" rx="9" ry="13"/></g>
<ellipse cx="300" cy="319" rx="72" ry="13" opacity=".38"/>
<g transform="translate(300 244)"><g style="transform:translateY(calc(-9px * sin(12.56rad * var(--phase,0)))) rotate(calc(7deg * sin(6.28rad * var(--phase,0))))">
<path d="M-76 0A76 76 0 0 0 76 0Z" fill="#197a62" stroke="#181630" stroke-width="4"/>
<path d="M-65 0A65 65 0 0 0 65 0Z" fill="#dafaad"/><path d="M-57 0A57 57 0 0 0 57 0Z" fill="#ff5658"/>
<path d="M-56 3H56" stroke="#ffaf71" stroke-width="6"/>
<g fill="#300f32">{''.join(f'<ellipse cx="{x}" cy="{y}" rx="3.5" ry="5.5" transform="rotate({-x*.9} {x} {y})"/>' for x,y in [(-41,15),(-19,18),(3,18),(25,15),(41,15),(-26,34),(-5,43),(20,36)])}</g>
<path d="M-55 38Q-35 64-12 65" stroke="#faffcf" stroke-width="2.8" fill="none"/></g></g>
""","Run Haoge Run, a watermelon races down a palm-lined road", "郝哥快跑，西瓜飞驰在落日下的三车道上")
