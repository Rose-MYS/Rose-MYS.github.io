# Rose-MYS.github.io

[Rose 的个人网站](https://rose-mys.github.io/)用 Python 生成双语静态页面，在 GitHub Pages 上运行。默认英文、深色，浏览器记住语言、主题和星图静音选择。

## 本地构建与预览

在仓库根目录使用 Python 3.12 或更高版本。生成网站只需要标准库。

```powershell
python -B 工作文件/generator/gen.py
python -B 工作文件/generator/gen.py --check
python -m http.server 8000 --bind 127.0.0.1
```

打开 [本地首页](http://127.0.0.1:8000/)。双击 `index.html` 也能看页面、导航和弹琴。本地文件用浏览器直接播放采样，HTTP 模式使用 Web Audio 混响。

`--check` 只检查，产物缺失或过期时返回非零退出码。设置 `SITE_ROOT` 可以指定写入目录，生成器只输出自己负责的页面、合并资源和网站地图。图片、钢琴采样、分享卡片和独立试玩需要使用仓库里的原文件。

## 从哪里改

| 要改的内容 | 源文件 |
|---|---|
| 项目介绍、排序、精选和试玩 | [工作文件/content/projects/](工作文件/content/projects/) |
| 文章正文、列表摘要、日期 | [工作文件/content/articles/](工作文件/content/articles/) |
| 星位、连线和分组 | [工作文件/content/constellations.py](工作文件/content/constellations.py) |
| 开源星图、团队归类、双语标题和修复手记 | [contributions.py](工作文件/content/contributions.py) |
| 协作记录、日历、筛选 | [open_source.py](工作文件/generator/open_source.py)、[activity.js](assets/js/activity.js) |
| 公共模板、导航、分享信息 | [layout.py](工作文件/generator/layout.py) |
| 首页、关于、开源贡献 | [home.py](工作文件/generator/home.py)、[about.py](工作文件/generator/about.py)、[projects.py](工作文件/generator/projects.py) |
| SVG 场景、基础插画、扒谱训练章节 | [covers.py](工作文件/generator/covers.py)、[scenes.py](工作文件/generator/scenes.py)、[art.py](工作文件/generator/art.py)、[art2.py](工作文件/generator/art2.py)、[training.py](工作文件/generator/training.py) |
| 浏览器交互、样式 | [assets/js/](assets/js/)、[assets/css/](assets/css/) |
| 构建顺序、内容与链接检查 | [build.py](工作文件/generator/build.py)、[validate.py](工作文件/generator/validate.py) |

改完源文件后重新构建，连同产物一起提交。**不要手改**主站和 Writing 的 `index.html`、`assets/site.js`、`assets/style.css`、`sitemap.xml`。缓存版本来自资源内容，无需手动改日期。独立试玩 `projects/shapesound/play/index.html` 继续使用 ShapeSound 的 `build.py --pages` 产物。

### 新增项目

1. 参照 [gesture-conductor.py](工作文件/content/projects/gesture-conductor.py)，在 `工作文件/content/projects/` 新建一个文件。文件名如 `my-project.py`，自动生成 `projects/my-project/`。内容文件是可信 Python 源码，只运行自己审核过的代码。
2. 填写 `PROJECT` 中的双语名称、标题分段 `tt`、分类、状态、日期、简介、强调色、关键事实和正文。`order` 决定列表顺序，数字越小越靠前。可选 `featured` 决定精选顺序，两个排序字段各自不能重复。进行中的项目设 `ongoing=True`。
3. 没有公开仓库或试玩时使用 `repo=None`、`play=None`。有试玩时可用绝对网址或站点相对路径，`demo` 提供嵌入区双语说明。
4. 插画和星位都可选。没有自定义 SVG 时显示首字母。需要上星图时，在 `constellations.py` 把空星的 `None` 换成文件名去掉扩展名的部分。项目数量不受星图容量限制。

### 新增文章

在 `工作文件/content/articles/` 创建 `my-article.html`。文件开头为 TOML，正文使用双语 HTML。日期较新的文章自动排在前面。

```html
+++
date = "2026-12-12"
cover = "my-article.jpg"
title = ["我的文章", "My article"]
summary = ["文章摘要", "A short summary"]
category = ["笔记", "Notes"]
+++

<p><span class="zh">正文。</span><span class="en">Article text.</span></p>
```

可选字段 `heading`、`subtitle`、`browser_title` 分别覆盖正文标题、副标题、标签页标题，均为中英两项。`description` 为中文页面描述。

将每篇文章自己的 1200 × 675 JPEG 封面保存到 [assets/writing/](assets/writing/)，在 `cover` 中填写文件名。文件名使用小写英文字母、数字和短横线。文章目录与该篇的分享预览共用这张图。首页保留文字列表，文章正文不重复展示封面。发布程序只打包文章明确引用的封面。

## 交互与测试

- 星图支持单击弹奏、双击进入、触摸再点进入、拖拽和静音。键盘聚焦后用方向键选星、空格弹奏、回车进入。
- 精选作品展示区内直接滚动鼠标滚轮，向下播放、向上倒放。第一项回到开头后继续向上滚，或最后一项播完后继续向下滚，页面会正常滚动。也可以点列表、用方向键、左右滑动或暂停。开启系统减少动态效果后停用自动轮播。
- 静态测试只用标准库。完整测试需另外安装 Playwright 和 Chromium。浏览器测试用本地文件模拟网站，拦截外部请求。

```powershell
python -B -m unittest discover -s 工作文件/tests -p test_site.py -v
python -m pip install playwright
python -m playwright install chromium
python -B -m unittest discover -s 工作文件/tests -v
```

## GitHub 数据更新

普通构建只读 [github.json](工作文件/content/github.json)，不联网。需要刷新时，在根目录依次运行以下命令。

```powershell
python -B 工作文件/generator/sync_github.py
python -B 工作文件/generator/gen.py
python -B 工作文件/generator/gen.py --check
```

同步程序以未登录访客身份读取公开 GitHub 数据。记录只保留仓库、编号、标题、状态、类型和日期，不读取评论、图片和附件。搜索范围是 Rose-MYS 在其他所有者的公开仓库里创建的 PR 和 Issue。团队仓库在 `TEAM` 中登记，其他仓库计入社区。年度日历来自个人公开主页，统计整个账号，和外部 PR 数量口径不同。仓库星数来自自己的公开非 Fork 仓库，非零时显示在对应项目按钮中。

新记录自动进入时间线，默认保留原题。编辑 `CAPTIONS` 可以补充中英短标题。新增星位编辑 `CLUSTERS`，精选案例编辑 `STORIES`。日期使用北京时间，日历沿用 GitHub 日期。同步遇到请求错误、日历结构变化或搜索结果截断时会报错并保留原快照。GitHub 搜索超过 1,000 条后，需分日期区间查询。

## 发布

[Pages 工作流](.github/workflows/open-source.yml)默认关闭。获准启用时，发布来源需设为 GitHub Actions，仓库变量 `ROSE_PAGES_SYNC` 设为 `true`。主分支更新、手动触发或每日北京时间 04:23 的计划任务会重新同步、验证和部署。同步失败时跳过部署，线上继续显示上次成功构建的版本。工作流不向主分支写提交，线上快照可能比仓库更新。

本地可用 `python -B 工作文件/generator/stage.py <空目录>` 核对发布内容。仅打包生成产物与 `stage.py` 中逐项列出的素材。增加图片、下载附件或独立试玩时，需要同步维护这份清单。

保留现有 GitHub Pages 网址。按协作约定从独立分支走 PR，发布前确认授权。仓库内容公开，`参考资料/` 仅供本地使用。更多细节见[架构说明](工作记录/架构说明.md)和[交接文档](工作记录/交接文档.md)。
