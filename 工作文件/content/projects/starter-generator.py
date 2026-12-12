from layout import B

AFE_SVG = """<svg viewBox="0 0 720 345" role="img" aria-label="AFE topology" xmlns="http://www.w3.org/2000/svg">
<g fill="none" stroke="#1c2230" stroke-width="2" stroke-linejoin="round">
  <path d="M20 200 V280"/>
  <path d="M20 200 H36 M64 200 H110 M170 200 H230 V120 H260"/>
  <path d="M20 240 H36 M64 240 H110 M170 240 H300 V120 H330"/>
  <path d="M20 280 H36 M64 280 H110 M170 280 H370 V120 H400"/>
  <circle cx="50" cy="200" r="14"/><circle cx="50" cy="240" r="14"/><circle cx="50" cy="280" r="14"/>
  <path d="M42 200 q4 -6 8 0 t8 0 M42 240 q4 -6 8 0 t8 0 M42 280 q4 -6 8 0 t8 0" stroke-width="1.6"/>
  <path d="M110 200 q7.5 -12 15 0 t15 0 t15 0 t15 0 M110 240 q7.5 -12 15 0 t15 0 t15 0 t15 0 M110 280 q7.5 -12 15 0 t15 0 t15 0 t15 0"/>
  <path d="M260 40 V310 M330 40 V310 M400 40 V310"/>
  <path d="M260 40 H600 M260 310 H600"/>
  <path d="M500 40 V168 M500 182 V310"/>
  <path d="M484 168 H516 M484 182 H516" stroke-width="3"/>
  <path d="M600 40 V135 M600 310 V215"/>
</g>
<g fill="#fbf8f1" stroke="#1c2230" stroke-width="2">
  <rect x="246" y="55" width="28" height="40" rx="3"/><rect x="316" y="55" width="28" height="40" rx="3"/><rect x="386" y="55" width="28" height="40" rx="3"/>
  <rect x="246" y="145" width="28" height="40" rx="3"/><rect x="316" y="145" width="28" height="40" rx="3"/><rect x="386" y="145" width="28" height="40" rx="3"/>
  <rect x="560" y="135" width="140" height="80" rx="6" stroke="#c4432b"/>
</g>
<g fill="#1c2230">
  <circle cx="260" cy="120" r="4"/><circle cx="330" cy="120" r="4"/><circle cx="400" cy="120" r="4"/>
  <circle cx="500" cy="40" r="4"/><circle cx="500" cy="310" r="4"/><circle cx="20" cy="240" r="4"/>
</g>
<g font-family="Consolas, monospace" font-size="13" fill="#1c2230" text-anchor="middle">
  <text x="260" y="80">S1</text><text x="330" y="80">S3</text><text x="400" y="80">S5</text>
  <text x="260" y="170">S4</text><text x="330" y="170">S6</text><text x="400" y="170">S2</text>
  <text x="140" y="186">L</text><text x="140" y="226">L</text><text x="140" y="266">L</text>
  <text x="86" y="193">e<tspan font-size="10" dy="3">a</tspan></text><text x="86" y="233">e<tspan font-size="10" dy="3">b</tspan></text><text x="86" y="273">e<tspan font-size="10" dy="3">c</tspan></text>
  <text x="524" y="179" text-anchor="start">C</text>
  <text x="472" y="115">+</text><text x="472" y="245">&#8722;</text>
  <text x="458" y="179">U<tspan font-size="10" dy="3">dc</tspan></text>
</g>
<g font-size="13" fill="#4a5263" text-anchor="middle">
  <text x="85" y="335" class="zh">三相交流侧</text><text x="85" y="335" class="en">3-phase AC side</text>
  <text x="330" y="335" class="zh">六开关三桥臂</text><text x="330" y="335" class="en">6-switch bridge</text>
  <text x="500" y="335" class="zh">直流母线</text><text x="500" y="335" class="en">DC link</text>
  <text x="630" y="170" fill="#c4432b" class="zh">机侧变流器</text><text x="630" y="170" fill="#c4432b" class="en">Machine-side</text>
  <text x="630" y="190" fill="#c4432b" class="zh">起动/发电机</text><text x="630" y="190" fill="#c4432b" class="en">converter + S/G</text>
</g>
</svg>"""


READING = [
    ("https://imperix.com/doc/TN166", "Active Front End (AFE)", "imperix · Technical note",
     ("AFE 的工作原理、典型拓扑和直流母线预充电。", "How an AFE works, its typical topology and DC-bus pre-charging.")),
    ("https://www.mathworks.com/help/sps/ug/grid-connected-rectifier.html", "Three-Phase Grid-Connected Rectifier Control", "MathWorks · Simscape example",
     ("用 PI 级联控制稳定直流母线电压的 Simulink 示例。", "A Simulink example that regulates the DC-link voltage with cascaded PI control.")),
    ("https://www.mathworks.com/help/sps/ref/pfcrectifiercontrollerthreephase.html", "PFC Rectifier Controller (Three-Phase)", "MathWorks · Block reference",
     ("三相 PFC 整流控制器模块：内置锁相环，dq 轴电流控制。", "Three-phase PFC rectifier controller block with a built-in PLL and dq-axis current control.")),
    ("https://doi.org/10.3384/ecp11063388", "Modeling a Mains Connected PWM Converter with Voltage-Oriented Control", "Haumer & Kral · Modelica Conference 2011",
     ("讲解电压定向控制（VOC）下 AFE 的建模与参数设计。", "Modelling and tuning an AFE under voltage-oriented control (VOC).")),
    ("https://doi.org/10.1109/ACCESS.2020.3007791", "High-Power Machines and Starter-Generator Topologies for More Electric Aircraft", "Nøland et al. · IEEE Access 2020 (open access)",
     ("多电飞机中大功率电机与起动/发电机拓扑的综述。", "A review of high-power machines and starter/generator topologies for more-electric aircraft.")),
    ("https://aperta.ulakbim.gov.tr/record/260281", "A Review of Conventional and New-Generation Aircraft Starter/Generators", "Oksuztepe, Kaya & Kurum · open access",
     ("从电驱动角度对比传统与新一代飞机起动/发电机。", "Compares conventional and new-generation aircraft starter/generators from an electric-drive perspective.")),
]


def reading_html():
    items = "".join(
        f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a> <span class="src">{src}</span><br>{B(*note)}</li>' for u, t, src, note in READING)
    return (f"<h2>{B('延伸阅读', 'Further reading')}</h2>"
            f"<p class=\"muted\">{B('以下是公开的外部资料，供了解相关背景，与本项目的模型无直接关联。', 'Public external resources for background; they are not part of this project’s model.')}</p>"
            f'<ul class="reading">{items}</ul>')

PROJECT = dict(
    order=140,
    color="#3b4f7a",
    cat=("电力电子仿真", "Power electronics"),
    status=("已完成", "Completed"),
    live=False,
    date="2026-11-17",
    name=("航空起动/发电系统仿真", "Aircraft Starter/Generator Simulation"),
    sub=("Aircraft starter/generator · Simulink", "航空起动/发电系统仿真 · Simulink"),
    desc=(
        "在 MATLAB/Simulink 中搭建的航空大功率起动/发电系统模型，网侧采用三相两电平六开关 AFE 变流器。项目已完成并交付。",
        "A MATLAB/Simulink model of a high-power aircraft starter/generator system, with a three-phase two-level six-switch active front end (AFE) on the grid side. Completed and delivered.",
    ),
    play=None,
    repo=None,
    accent="#f0d36b",
    tt=(("航空起动/", "发电系统"), ("Starter/", "Generator")),
    short=(
        "Simulink 中的航空大功率起动/发电系统模型，网侧为两电平 AFE。已完成。",
        "A Simulink model of a high-power aircraft starter/generator with a two-level AFE. Completed.",
    ),
    facts=[
        (("工具", "Tools"), "MATLAB / Simulink"),
        (("对象", "System"), ("航空大功率起动/发电系统", "High-power aircraft starter/generator")),
        (("网侧", "Grid side"), ("三相两电平六开关 AFE", "3-phase 2-level 6-switch AFE")),
        (("状态", "Status"), ("已完成并交付", "Completed & delivered")),
    ],
    sections=f"""<h2>{B('简介', 'Overview')}</h2>
<p>{B('飞机上的起动/发电机在发动机启动时作为电动机工作，启动完成后转为发电机为机上设备供电。这个项目在 Simulink 中搭建整套系统模型，网侧采用三相两电平六开关有源前端（AFE）变流器。',
      'An aircraft starter/generator runs as a motor to start the engine, then switches to generating power for on-board systems. This project builds the full system model in Simulink, with a three-phase two-level six-switch active front end (AFE) converter on the grid side.')}</p>
<h2>{B('网侧变流器拓扑', 'Grid-side converter topology')}</h2>
<figure class="fig">{AFE_SVG}<figcaption>{B('三相两电平六开关 AFE 原理示意：三相交流经滤波电感 L 接入六个开关管 S1–S6 组成的三桥臂，整流/逆变后在直流母线电容 C 上建立 U<sub>dc</sub>，再连接机侧变流器与起动/发电机。（原理示意图，非仿真结果）',
 'Three-phase two-level six-switch AFE: the AC side connects through filter inductors L to three bridge legs (S1–S6), which build the DC-link voltage U<sub>dc</sub> across capacitor C for the machine-side converter and the starter/generator. (Schematic only — not a simulation result.)')}</figcaption></figure>
{reading_html()}""",
)
