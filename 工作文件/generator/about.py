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
  <p>{B('我在研究<a href="../projects/prompt-emotion/">编程助手连续两轮没过测试后，继续催它会怎样</a>。有时，测试要求的答案和题意相冲突。我想知道助手会怎样改代码，又会不会指出这个矛盾。我也在做 AI 工具，让多个助手在隔离环境里安全地分工协作。',
        'I’m studying <a href="../projects/prompt-emotion/">what happens when you keep pushing a coding agent after two failed attempts</a>. When the tests contradict the task, how does the agent change its code? Does it flag the conflict? I also build tools to help multiple agents share a project safely in isolated environments.')}</p>
  <h2>{B('在校园里', 'On campus')}</h2>
  <p>{B('大一参加学校的 AI 创客大赛时，我和同学做了一个<a href="../projects/gesture-conductor/">用手势指挥乐队</a>的项目。一个人打拍子，另一个人指挥管乐。做研究时，我把自己读论文、设计实验时遇到的疑问写成了<a href="../writing/">科研手记</a>。', 'For a first-year maker competition at Southeast University, my classmates and I built a <a href="../projects/gesture-conductor/">gesture-controlled ensemble</a>. One person keeps time and another leads the horns. I also keep a <a href="../writing/">research diary</a> about the questions that come up as I read papers and design experiments.')}</p>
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
    <li>{B('编程助手研究 · 失败后的反馈、测试是否可靠，以及代码有没有绕过检查', 'Coding agents · feedback after failure, test reliability and evidence of workarounds')}</li>
  </ul>
  <h2>{B('开源贡献', 'Open source')}</h2>
  <p>{B('我的<a href="../writing/first-pr-closed/">第一个 PR</a> 当晚就被关掉了。后来，我和 Apache DolphinScheduler 的维护者讨论过一个引号为什么会让工作流选错分支，也试着让水杉输入法记住工具栏的位置。<a href="../open-source/">看看这些修改的来龙去脉 →</a>', 'My <a href="../writing/first-pr-closed/">first pull request</a> was closed the evening I opened it. Since then I’ve worked with the Apache DolphinScheduler maintainers on a quote that changed a workflow’s path, and helped a toolbar remember its place in Metasequoia IME. <a href="../open-source/">Read the stories →</a>')}</p>
  <details><summary>{B("早期尝试","Early attempts")}</summary>
  <p>{B('给 <a href="https://github.com/LiuMengxuan04/vibe-resume">Vibe-Resume</a> 提交了两个 PR（英文单页简历模板、GitHub Actions 自动测试），给 <a href="https://github.com/Lee-xeo/Claude-Cage">Claude-Cage</a> 提了桌面通知转发的贡献方案，United SEU 的自动返回修复已合并。详见<a href="../projects/#open-source">项目页</a>。', 'Two pull requests to <a href="https://github.com/LiuMengxuan04/vibe-resume">Vibe-Resume</a> (an English one-page résumé template and a GitHub Actions test workflow), a desktop-notification proposal for <a href="https://github.com/Lee-xeo/Claude-Cage">Claude-Cage</a>, and a merged login-return fix for United SEU. See the <a href="../projects/#open-source">Projects page</a>.')}</p>
  </details>
  <h2>{B('联系', 'Contact')}</h2>
  <ul class="contact">
    <li><span>{B('邮箱', 'Email')}</span><a href="mailto:3152542774@163.com">3152542774@163.com</a></li>
    <li><span>GitHub</span><a href="{GH}">Rose-MYS</a></li>
  </ul>
  <p class="credit">{B('首页星图的钢琴音色来自 Salamander Grand Piano（Alexander Holm，CC BY 3.0）。', 'Homepage piano sound: Salamander Grand Piano by Alexander Holm (CC BY 3.0).')}</p>
</div></section>"""
    return Page("about/index.html", "关于 · Rose", "About · Rose", about,
                "关于 Rose。", "What I build, study and write about at Southeast University.")
