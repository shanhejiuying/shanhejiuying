from __future__ import annotations

import subprocess
from pathlib import Path

VOICE = "zh-CN-YunjianNeural"
RATE = "-9%"
OUT = Path("tts_output")
OUT.mkdir(parents=True, exist_ok=True)

SCRIPTS = {
    "EP01_厦门思明": """今天厦门的中心城区，叫思明区。
但在这张馆藏暂定约一六八二年前后的福建海防图上，绘图者写下“同安县印”，水道旁还有“内通厦门”，却找不到“思明”。
为什么？
清初，郑成功把厦门岛上的中左所改为思明州，意思是思念明朝。郑经后来又改设思明县。
康熙十九年，也就是一六八零年，清军重新控制厦门，思明县被撤销，厦门岛再次归入同安县。
所以这张图绘制时，“思明”已经不再是清朝承认的行政名称。
三百多年后，这个一度消失的名字，被今天的思明区重新保留下来。
你以前知道，“思明”与郑成功有关吗？""",
    "EP02_泉州安平桥": """今天到泉州安海，很多人都会去看安平桥。
它俗称五里桥，是泉州世界遗产的重要组成部分，也是中国现存最长的跨海梁式石桥。
但在这张清代福建海防图上，桥边写的却是“安海桥”。
这是另一座桥吗？不是。
图中的长桥横跨安海与南安水头之间的海湾，桥头、塔和附近城镇的位置，都与今天的安平桥对应。
安平桥始建于南宋一一三八年，一一五二年建成，全长约二千二百五十五米。
五百多年后，清代绘图者仍把它清楚画进海防图。
因为军事地图不只关心炮台和战船，也必须知道军队、粮草和人员从哪里通过。
今天它是世界遗产；三百多年前，它已是福建沿海重要的交通节点。
你更习惯叫安平桥，还是五里桥？""",
    "EP03_金门金城": """今天来到金门，最热闹的地方之一，是金城镇的后浦老街。
但三百多年前，金门的军政中心并不在后浦，而在岛南的旧金门城。
明代，金门城是一座守御千户所城。
康熙十九年，也就是一六八零年，清廷设置金门镇，总兵署最初仍在旧金门城。
两年后，首任总兵陈龙把总兵署迁到后浦，并利用明代文人许獬的旧宅“丛青轩”改建。
这张地图上，旧金门城仍有完整城墙；不远处却出现了一组新建筑、两面旗帜，以及“总镇辕门”四个字。
奇怪的是，图中还没有写出“后浦”。
因此馆藏人员推测，它可能记录了总兵署刚迁移不久、旧城与新中心同时存在的阶段。
后来，后浦逐渐发展成今天的金城镇。
一座城的中心，就这样改变了。""",
}

for name, text in SCRIPTS.items():
    text_path = OUT / f"{name}.txt"
    media_path = OUT / f"{name}_YUNJIAN_MINUS9.mp3"
    srt_path = OUT / f"{name}_YUNJIAN_MINUS9.srt"
    text_path.write_text(text, encoding="utf-8")
    subprocess.run(
        [
            "edge-tts",
            "--voice", VOICE,
            f"--rate={RATE}",
            "--file", str(text_path),
            "--write-media", str(media_path),
            "--write-subtitles", str(srt_path),
        ],
        check=True,
    )
    print(f"generated: {media_path} | {srt_path}")
