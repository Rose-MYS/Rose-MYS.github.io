# 北天星空：大熊座（音乐、游戏与创作）→ 指极线 → 小熊座（AI 与工程）→ 仙后座（论文复现）。坐标是星图画布里的相对位置
SKY = [
    # slug / 英文星名 / 中文星名 / 星等 / x / y
    ("shapesound", "Dubhe", "天枢", 1.8, .585, .555), ("run-haoge-run", "Merak", "天璇", 2.3, .57, .775),
    ("gesture-conductor", "Phecda", "天玑", 2.4, .435, .82), ("about", "Megrez", "天权", 3.0, .41, .625),
    ("auto-transcription", "Alioth", "玉衡", 1.8, .31, .595), ("crobots", "Mizar", "开阳", 2.2, .21, .57),
    ("scriptbots", "Alkaid", "瑶光", 1.9, .105, .685),
    ("usage-dashboard", "Polaris", "北极星", 2.0, .62, .27), ("claude-fortress", "Yildun", "勾陈二", 2.6, .565, .30),
    ("prompt-emotion", "ε UMi", "勾陈三", 3.6, .505, .315), ("united-seu", "ζ UMi", "勾陈四", 3.4, .445, .345),
    ("qq-bot", "Kochab", "帝星", 2.1, .33, .30), ("starter-generator", "Pherkad", "太子", 2.4, .30, .405),
    (None, "η UMi", "少卫增", 3.6, .415, .43),
    ("stable-fluids", "Segin", "阁道二", 3.0, .68, .10), ("sandpile", "Ruchbah", "阁道三", 2.7, .74, .185),
    ("bspline", "Navi", "策", 2.4, .80, .12), ("mobiustring", "Schedar", "王良四", 2.3, .87, .20), (None, "Caph", "王良一", 2.4, .94, .11),
]
EDGES = [(6, 5), (5, 4), (4, 3), (3, 0), (0, 1), (1, 2), (2, 3),          # 北斗
          (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 10),  # 小北斗
          (14, 15), (15, 16), (16, 17), (17, 18)]                           # 仙后 W
POINTER = [(1, 0), (0, 7)]                                                  # 天璇→天枢→北极星 指极线
GROUPS = [dict(zh="大熊座 · 音乐、游戏与创作", en="URSA MAJOR · MUSIC, GAMES & MAKING", x=.06, y=.80, compact=(.04, .96)),
           dict(zh="小熊座 · AI 与工程", en="URSA MINOR · AI & ENGINEERING", x=.20, y=.235, compact=(.035, .20)),
           dict(zh="仙后座 · 论文复现", en="CASSIOPEIA · PAPER REPRODUCTIONS", x=.66, y=.035, compact=(.66, .05))]
