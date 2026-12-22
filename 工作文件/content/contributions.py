"""Hand-picked stories, short bilingual captions and positions on the collaboration map."""

DS = "apache/dolphinscheduler"
HB = "apache/hertzbeat"
IME = "metasequoiaime/msime-windows"
WIND = "huanfeng/WindInput"
SETTING = "huanfeng/wind-setting"
VIBE = "LiuMengxuan04/vibe-resume"
TEAM = {"RuikAn-n/seu_race1"}

# Repository, short label and drawing position. The complete archive is independent of the map.
CLUSTERS = [
    (("Apache", "APACHE"), (.09, .15), "#9fd3e8", [
        (DS, "DolphinScheduler", .15, .28),
        (HB, "HertzBeat", .33, .17),
    ]),
    (("模型与数据", "MODELS & DATA"), (.56, .075), "#c9b2ff", [
        ("PaddlePaddle/Paddle", "Paddle", .56, .21),
        ("PaddlePaddle/docs", "Docs", .73, .17),
        ("maziyarpanahi/openmed", "OpenMed", .89, .32),
        ("Ebony-Vinyl/dsh-our-free-model", "DSH", .67, .44),
        ("awesome-dsh-plugin/awesome-dsh-plugin", "Plugins", .46, .36),
    ]),
    (("桌面与工具", "DESKTOP & TOOLS"), (.07, .91), "#f2b880", [
        (IME, "MSIME", .105, .61),
        ("Lee-xeo/Claude-Cage", "Claude Cage", .265, .50),
        (WIND, "WindInput", .46, .56),
        ("wrhllll/WebQuestionAssistant", "WQA", .36, .73),
        (VIBE, "Vibe Resume", .17, .775),
    ]),
    (("社区与校园", "COMMUNITY & CAMPUS"), (.58, .935), "#93d5ba", [
        ("up-for-grabs/up-for-grabs.net", "Up for Grabs", .59, .72),
        ("RuikAn-n/seu_race1", "SEU", .835, .66),
    ]),
]

STORIES = [
    dict(repo=WIND, related=(SETTING,), name=("清风输入法", "WindInput"), slug="windinput", accent="#f2b880",
         title=("给「一」加个 ①，为什么会影响别的词表？", "Why would adding ① to 一 affect other dictionaries?"),
         short=("给清风做了一个候选符号编辑器。", "Built an editor for custom symbol suggestions."),
         problem=("我在词条旁加了「允许单字」。作者提醒我，这一按会把所有词表的最少字数一起改掉。",
                  "I put an “Allow single characters” button next to one entry. The maintainer pointed out that it changed the minimum length for every dictionary."),
         detail=("现在编辑器会解释为什么看不到符号，带用户去全局设置，回来还能接着编辑。我也补上了单独的删除操作，避免把清空符号误当成删除词条。",
                 "The editor now explains why a symbol is missing and links to the global setting without losing the draft. I also made deletion explicit so clearing a field can’t accidentally erase an entry."),
         article="windinput-review", links=[(WIND, 503, 400), (SETTING, 5, None)]),
    dict(repo=DS, name=("Apache DolphinScheduler",)*2, slug="dolphinscheduler", accent="#9fd3e8",
         title=("任务成功了，为什么走错了分支？", "The job succeeded. Why did it take the wrong branch?"),
         short=("修复工作流遇到引号时选错分支的问题。", "Fixed a workflow that took the wrong branch on a quote."),
         problem=("把出版社填成 <code>ACME &quot;Books&quot;</code>，条件明明匹配，任务却走了默认分支。更麻烦的是，整个工作流仍会显示成功。",
                  "With <code>ACME &quot;Books&quot;</code> as the publisher, a matching condition sent the job down the default branch. The workflow still reported success."),
         detail=("我和 Codex 一起复现了这个问题，改用项目已有的 JSON 序列化工具处理字符串。评审时，维护者问起反斜杠和换行符。我把 Windows 路径、换行和混合引号补进测试，在本地跑通 18 个用例，还在中英文升级说明里写清了哪些手动转义需要调整。",
                 "With Codex, I reproduced the bug and used the existing JSON serializer for string values. Reviewers asked about backslashes and newlines. I added cases for Windows paths, line breaks and mixed escapes. All 18 tests passed locally, and I documented the change in both upgrade guides."),
         links=[(DS, 18910, 18909), (DS, 18897, 18894), (DS, 18912, 18911)]),
    dict(repo=IME, name=("水杉输入法", "Metasequoia IME"), slug="msime", accent="#f2b880",
         title=("下次打开，工具栏还在原来的地方", "A toolbar that remembers where you left it"),
         short=("让悬浮工具栏记住上次拖到的位置。", "Made the floating toolbar remember its position."),
         problem=("把工具栏拖到左上角，重启输入法后，它又回到了右下角。记住坐标还不够，换了分辨率，原来的位置可能已经在屏幕外。",
                  "I could drag the toolbar to the top left, only to see it back at the bottom right after a restart. Saving the coordinates would help, until the screen size changed."),
         detail=("我在拖动结束时保存一次坐标，重启时用已有的边界检查把工具栏拉回可见区域。在 Windows 11 上，我试过重启和超出屏幕的坐标。手头只有一块屏幕，多显示器还没实测。",
                 "I save the position once when a drag ends and reuse the screen bounds check on startup. I tested restarts and off-screen positions on Windows 11. I had one monitor, so multi-display behaviour is still unverified."),
         links=[(IME, 1711, 1418)]),
    dict(repo=HB, name=("Apache HertzBeat",)*2, slug="hertzbeat", accent="#93d5ba",
         title=("采集间隔最短是 30 秒，还是 10 秒？", "How short can a monitoring interval be?"),
         short=("核对前后端限制，修正中英文监控文档。", "Checked both ends of the app and corrected the monitoring guides."),
         problem=("帮助页写着最短 30 秒，监控编辑器却接受 10 秒。到底是哪边出了错？",
                  "The help pages said 30 seconds. The editor accepted 10. Which one was right?"),
         detail=("我核对了前端校验和后端服务。对固定间隔的非推送监控，两边都允许 10 秒。我只改了相关句子，中文和英文各 112 页。",
                 "I checked the editor and the backend. Both allowed 10 seconds for non-push monitors on a fixed interval. I corrected the relevant lines in 112 English and 112 Chinese pages."),
         links=[(HB, 4657, 4631)]),
]

CAPTIONS = {
    WIND: {503: ("核心 · 保存和重载用户符号表", "Core · Save and reload symbol tables")},
    SETTING: {5: ("设置 · 编辑候选符号", "Settings · Edit symbol suggestions")},
    DS: {
        18912: ("恢复子工作流后，找到正确的父任务", "Resolve the parent after sub-workflow recovery"),
        18911: ("子工作流恢复后查不到父任务", "Parent lookup fails after recovery"),
        18910: ("让 Switch 正确处理带双引号的参数", "Preserve double quotes in Switch parameters"),
        18909: ("参数带双引号时误走默认分支", "Double quotes send Switch down the default branch"),
        18897: ("保留字符串中的单引号", "Preserve apostrophes inside quoted strings"),
        18894: ("带单引号的字符串让判断失效", "Apostrophes break Switch conditions"),
        18884: ("参数化 Switch 集成测试", "Parameterise Switch integration tests"),
    },
    HB: {
        4657: ("更正中英文帮助页的最短采集间隔", "Correct minimum intervals in both help guides"),
        4631: ("文档写 30 秒，代码允许 10 秒", "The docs say 30 seconds but the code allows 10"),
        4630: ("交换机接口速率标明 Mbps", "Label switch interface speeds in Mbps"),
        4628: ("补充 H3C 交换机监控文档", "Document H3C switch monitoring"),
    },
    IME: {1711: ("悬浮工具栏记住上次的位置", "Remember the floating toolbar position")},
    VIBE: {
        9: ("映射路径下实时预览启动失败", "Preview fails through mapped paths"),
        7: ("尝试英文单页简历模板", "Try a one-page English résumé template"),
        8: ("用 GitHub Actions 自动跑浏览器测试", "Run browser tests in GitHub Actions"),
    },
    "RuikAn-n/seu_race1": {
        19: ("处理摄像头断开与手势录制停止", "Handle camera disconnects and stop gesture recording"),
        18: ("切换音源时保持播放和多人指挥状态", "Keep playback and duet state across audio changes"),
        16: ("第二位指挥加入管乐声部", "Let a second conductor lead the horns"),
        15: ("在乐句线上转调", "Change key at a phrase boundary"),
        14: ("增加萨克斯独奏", "Add a saxophone solo"),
        13: ("补上演奏录制说明", "Document performance recording"),
        11: ("把指挥演奏保存为 WAV 或 MIDI", "Export a performance as WAV or MIDI"),
        10: ("在 Windows 上指挥大乐队", "Conduct a big band with a Windows synth"),
        9: ("邀请组员导出大乐队分轨", "Ask teammates for the big band stems"),
        8: ("用 Logic 分轨指挥大乐队", "Conduct a big band using Logic stems"),
        7: ("加入浏览器内置音源", "Add an in-browser synthesiser"),
        6: ("按重构后的代码更新说明", "Update the guide after the refactor"),
        5: ("关闭摄像头时保持速度", "Keep tempo when the camera stops"),
        4: ("修复计时器误停并接入自动测试", "Fix a timer that cut performances short and add CI"),
        3: ("项目说明与代码不符", "README out of sync with the code"),
    },
    "Lee-xeo/Claude-Cage": {
        1544: ("把虚拟机里的通知送到宿主机", "Forward desktop notifications from the VM"),
        1529: ("让账号工具栏可以折叠", "Make the account toolbar collapsible"),
    },
    "wrhllll/WebQuestionAssistant": {
        9: ("紧凑界面、一键下载与横向滚动修复", "Compact popup, one-click downloads and a scroll fix"),
        8: ("本地下载、更新角标和浏览器说明", "Local downloads, update badges and browser guides"),
        7: ("版本号更新至 2.1.1", "Bump the version to 2.1.1"),
        6: ("恢复原弹窗，保留自动发布", "Restore the original popup and keep automated releases"),
        5: ("用 GitHub Actions 打包发布", "Package and publish releases with GitHub Actions"),
        4: ("多配置、自动框选与导出", "Multiple profiles, automatic selection and export"),
        1: ("自动框选并导出 PNG 和 PDF", "Select and export regions as PNG and PDF"),
    },
    "Ebony-Vinyl/dsh-our-free-model": {
        1132: ("识别模型的图片输入、上下文长度与推理档位", "Read image support, context limits and reasoning levels"),
        1010: ("只检查用户最近一轮的建议标记", "Read the suggestion marker from the last user turn"),
        1016: ("按队列返回的时间重试", "Respect the queue retry interval"),
    },
    "up-for-grabs/up-for-grabs.net": {6539: ("收录 Manim 社区", "Add the Manim Community project")},
    "PaddlePaddle/docs": {7936: ("修正余弦嵌入损失的中文公式", "Correct the Chinese CosineEmbeddingLoss formula")},
    "PaddlePaddle/Paddle": {80071: ("修正余弦嵌入损失的标签与公式", "Correct CosineEmbeddingLoss labels and formula")},
    "awesome-dsh-plugin/awesome-dsh-plugin": {22149: ("定时检查并缓存发行信息", "Schedule and cache release checks")},
    "maziyarpanahi/openmed": {5910: ("说明 scispaCy 链接器的 UMLS 使用边界", "Document the scispaCy linker and its UMLS boundary")},
}
