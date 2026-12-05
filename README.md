# Rose-MYS.github.io

Rose 的个人网站：纯手写 HTML / CSS / JS，用 GitHub Pages 托管，中英双语，默认英文。

## 结构

```
index.html                 首页（项目卡片）
about/                     关于我
projects/                  项目目录
  shapesound/              形声：介绍页 + play/ 在线试玩（来自 Rose-MYS/ShapeSound 的单文件成品）
  run-haoge-run/           郝哥快跑：介绍页（试玩嵌入游戏自己的 GitHub Pages：rose-mys.github.io/run-haoge-run/）
  gesture-conductor/       模拟指挥（东南大学第一届新生 AI 创客大赛，团队项目）
  starter-generator/       航空起动/发电系统 Simulink 仿真
  crobots/、scriptbots/     翻新老项目：网页版介绍（嵌入各自 GitHub Pages 上的试玩）
  stable-fluids/、sandpile/、bspline/、mobiustring/   论文复现：网页版介绍
  prompt-emotion/          提示词情绪对 Agent 的影响（研究）
  united-seu/              United SEU（和同学合作）
  ……                       其余项目见 projects/ 目录
assets/style.css           全站样式
assets/site.js             中英文切换
```

## 怎么改

- 每段文字都写了两遍：`<span class="zh">中文</span><span class="en">English</span>`，改的时候两种语言一起改。
- ⚠️ 首页、关于、项目目录和项目详情页都是用 `工作文件/generator/gen.py` 生成的，改它们请改生成器再运行 `python 工作文件/generator/gen.py`，不要直接改 HTML。加新项目的步骤见 `工作记录/交接文档.md`。
- 本地预览：直接双击 `index.html` 就能看。

## 发布

把这个文件夹推送到 GitHub 上名为 `Rose-MYS.github.io` 的仓库，几分钟后就能在 https://rose-mys.github.io/ 访问。

`参考资料/` 只放在本地参考用，已在 `.gitignore` 里排除，不会推送上去。
