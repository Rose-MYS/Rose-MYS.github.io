# Rose-MYS.github.io

[Rose 的个人网站](https://rose-mys.github.io/)用 Python 生成双语静态页面，在 GitHub Pages 上运行。默认英文、深色，浏览器记住语言、主题和星图静音选择。

## 本地构建与预览

在仓库根目录使用 Python 3.12 或更高版本。生成网站只需要标准库。

```powershell
python -B 工作文件/generator/gen.py
python -B 工作文件/generator/gen.py --check
python -m http.server 8000 --bind 127.0.0.1
```

打开 [本地首页](http://127.0.0.1:8000/)。双击 `index.html` 也能看页面和站内导航。钢琴采样依赖浏览器加载音频文件，建议通过本地 HTTP 试听。

`--check` 只检查，产物缺失或过期时返回非零退出码。设置 `SITE_ROOT` 可以指定写入目录，生成器只输出自己负责的页面、合并资源和网站地图。图片、钢琴采样、分享卡片和独立试玩需要使用仓库里的原文件。

## 从哪里改

| 要改的内容 | 源文件 |
|---|---|
| 项目介绍、排序、精选和试玩 | [工作文件/content/projects/](工作文件/content/projects/) |
| 文章正文、列表摘要、日期 | [工作文件/content/articles/](工作文件/content/articles/) |
| 星位、连线和分组 | [工作文件/content/constellations.py](工作文件/content/constellations.py) |
| 公共模板、导航、分享信息 | [layout.py](工作文件/generator/layout.py) |
| 首页、关于、开源贡献 | [home.py](工作文件/generator/home.py)、[about.py](工作文件/generator/about.py)、[projects.py](工作文件/generator/projects.py) |
| SVG 插画、扒谱训练章节 | [art.py](工作文件/generator/art.py)、[art2.py](工作文件/generator/art2.py)、[training.py](工作文件/generator/training.py) |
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
title = ["我的文章", "My article"]
summary = ["文章摘要", "A short summary"]
category = ["笔记", "Notes"]
+++

<p><span class="zh">正文。</span><span class="en">Article text.</span></p>
```

可选字段 `heading`、`subtitle`、`browser_title` 分别覆盖正文标题、副标题、标签页标题，均为中英两项。`description` 为中文页面描述。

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

## 发布

保留现有 GitHub Pages 网址。按协作约定从独立分支走 PR，发布前确认授权。仓库内容公开，`参考资料/` 仅供本地使用。更多细节见[架构说明](工作记录/架构说明.md)和[交接文档](工作记录/交接文档.md)。
