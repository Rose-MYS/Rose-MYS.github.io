from layout import B, GH, Page


def about_page():
    about = f"""<section class="phead"><div class="wrap">
  <a class="back" href="../" data-back><i>←</i> {B('首页', 'Home')}</a>
  <p class="crumb"><a href="../">{B('首页', 'Home')}</a> <span>/</span> {B('关于', 'About')}</p>
  <h1>{B('关于<em>我</em>', 'About <em>me</em>')}</h1>
  <p class="sub">{B('Rose，东南大学计算机专业大一学生。', 'Rose — a first-year computer science student at Southeast University, Nanjing.')}</p>
</div></section>
<section class="wrap"><div class="prose">
  <h2>{B('我在做什么', 'What I do')}</h2>
  <p>{B('我喜欢把抽象的东西变得能看、能听、能玩：把线条变成音乐，把录音变成乐谱，把论文里的公式变成能在浏览器里拖动的演示，把几十年前的老代码翻新到今天还能跑。',
        'I like making abstract things visible, audible and playable — lines into music, recordings into sheet music, the equations in a paper into demos you can drag around in a browser, and decades-old code into something that still runs today.')}</p>
  <p>{B('最近也在做 AI 方面的研究和工具：提示词里的情绪会不会影响 AI Agent 干活，怎么把 Agent 安全地关进隔离环境，以及怎么让几个 Agent 分工协作、不把项目写乱。',
        'Lately I also work on AI research and tools: whether the emotion in a prompt changes how an agent works, how to keep an agent safely sandboxed, and how to get several agents to share a project without turning it into a mess.')}</p>
  <h2>{B('感兴趣的方向', 'Interests')}</h2>
  <ul>
    <li>{B('Web 音频与创意编程：Web Audio API、实时合成、可视化', 'Web audio and creative coding: Web Audio API, real-time synthesis, visualisation')}</li>
    <li>{B('音频 AI：自动扒谱、节拍与调性分析', 'Audio AI: automatic transcription, beat and key analysis')}</li>
    <li>{B('人机交互：用摄像头和手势控制声音', 'Human–computer interaction: controlling sound with cameras and gestures')}</li>
    <li>{B('大模型应用：有记忆、有性格的聊天机器人', 'LLM apps: chatbots with memory and personality')}</li>
    <li>{B('电力电子与控制：MATLAB / Simulink 建模与仿真', 'Power electronics and control: modelling and simulation in MATLAB / Simulink')}</li>
    <li>{B('网页游戏：Three.js 3D 小游戏', 'Web games: small 3D games with Three.js')}</li>
    <li>{B('论文复现：把新论文做成可以动手玩的网页演示，逐个数字和论文对照', 'Paper reproductions: interactive web demos of new papers, checked number by number against the original')}</li>
    <li>{B('老项目翻新：C / C++ 老代码 → 现代编译器 → WebAssembly', 'Reviving old code: vintage C / C++ → modern compilers → WebAssembly')}</li>
    <li>{B('LLM Agent 研究：提示词情绪对 Agent 表现的影响', 'LLM agent research: how the emotion in a prompt affects agent performance')}</li>
  </ul>
  <h2>{B('开源贡献', 'Open source')}</h2>
  <p>{B('给 <a href="https://github.com/LiuMengxuan04/vibe-resume">Vibe-Resume</a> 提交了两个 PR（英文单页简历模板、GitHub Actions 自动测试），给 <a href="https://github.com/Lee-xeo/Claude-Cage">Claude-Cage</a> 提了桌面通知转发的贡献方案，United SEU 的自动返回修复已合并。详见<a href="../projects/#open-source">项目页</a>。', 'Two pull requests to <a href="https://github.com/LiuMengxuan04/vibe-resume">Vibe-Resume</a> (an English one-page résumé template and a GitHub Actions test workflow), a desktop-notification proposal for <a href="https://github.com/Lee-xeo/Claude-Cage">Claude-Cage</a>, and a merged login-return fix for United SEU. See the <a href="../projects/#open-source">Projects page</a>.')}</p>
  <h2>{B('联系', 'Contact')}</h2>
  <ul class="contact">
    <li><span>{B('邮箱', 'Email')}</span><a href="mailto:3152542774@163.com">3152542774@163.com</a></li>
    <li><span>GitHub</span><a href="{GH}">Rose-MYS</a></li>
  </ul>
  <p class="credit">{B('首页星图的钢琴音色来自 Salamander Grand Piano（Alexander Holm，CC BY 3.0）。', 'Homepage piano sound: Salamander Grand Piano by Alexander Holm (CC BY 3.0).')}</p>
</div></section>"""
    return Page("about/index.html", "关于 · Rose", "About · Rose", about,
                "关于 Rose。", "What I build, study and write about at Southeast University.")
