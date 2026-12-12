from layout import B, GH

PROJECT = dict(
    order=10,
    featured=10,
    color="var(--accent)",
    cat=("网页乐器", "Web instrument"),
    status=("可玩", "Playable"),
    live=True,
    date="2026-11-18",
    name=("形声 ShapeSound", "ShapeSound"),
    sub=("画出来的音乐", "形声 · Music you can draw"),
    desc=(
        "在纸上画线，播放头扫过就发声：线越高音越高，颜色就是乐器。16 种实时合成音色、11 首示例曲，还能导入谱子、把照片描成会响的画。",
        "Draw lines on paper and a playhead turns them into sound: height is pitch, colour is instrument. 16 synthesised instruments, 11 demo songs, score import and photo-to-line tracing.",
    ),
    play="projects/shapesound/play/",
    repo=f"{GH}/ShapeSound",
    accent="#f2b880",
    tt=(("形声 ", "ShapeSound"), ("Shape", "Sound")),
    short=(
        "画线即作曲的网页乐器，点开就能在浏览器里玩。",
        "A web instrument where drawing a line writes music — playable right in your browser.",
    ),
    demo=("可以直接在下面画线试试", "Try drawing right here"),
    facts=[
        (("类型", "Type"), ("网页乐器", "Web instrument")),
        (("平台", "Platform"), ("电脑 / 手机浏览器", "Desktop & mobile browsers")),
        (("技术", "Stack"), "HTML · CSS · JS · Web Audio"),
        (("依赖", "Dependencies"), ("无，单文件离线可用", "None — one offline file")),
    ],
    sections=f"""<h2>{B('怎么玩', 'How to play')}</h2>
<ul>
<li>{B('竖直位置就是音高：横线是长音，斜线是琶音，竖线是和弦。', 'Vertical position is pitch: horizontal lines hold, diagonals arpeggiate, verticals make chords.')}</li>
<li>{B('16 种颜色对应 16 种乐器，全部用 Web Audio 实时合成。', '16 colours map to 16 instruments, all synthesised live with the Web Audio API.')}</li>
<li>{B('12 个调 × 11 种音阶，选对音阶，怎么画都和谐。', '12 keys × 11 scales — pick a scale and anything you draw sounds right.')}</li>
<li>{B('支持导入简谱、MusicXML、MIDI，或者把照片自动描成线条。', 'Import numbered notation, MusicXML or MIDI, or trace a photo into lines.')}</li>
<li>{B('可以导出 WAV / MIDI，也能接 MIDI 键盘弹奏。', 'Export WAV / MIDI, or play along on a MIDI keyboard.')}</li>
</ul>
<p class="note">{B('玩法与界面布局参考了 playmusictheory.net/play（作者 Tala Rae Schlossberg），代码、文字、配色与图标均为独立编写。',
                  'Gameplay and layout are inspired by playmusictheory.net/play by Tala Rae Schlossberg; all code, text, colours and icons were written independently.')}</p>""",
)
