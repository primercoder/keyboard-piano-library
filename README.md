# Pianora 曲库

[下载最新曲包](https://github.com/primercoder/keyboard-piano-library/releases/latest/download/pianora-library.zip) · [钢琴程序](https://github.com/primercoder/keyboard-piano)

适用于 Pianora 1.2.0 及以上版本。曲包独立更新，只包含按键事件与作品信息。演奏和导出 WAV 时，Pianora 使用本机钢琴采样，还原触键、力度和时间。键盘提示跟随你的键位设置。

## 安装

在「曲库」中点击「导入曲包」，选择下载的 `pianora-library.zip`。也可以单独导入一首 JSON。重复导入会更新同一 ID 的曲目，保留其他曲目和个人创作。

手动安装时，把 ZIP 中的 JSON 文件直接解压到下面的目录。打开「曲库」点击刷新，或重新启动软件。实际路径可在「曲库 → 存储位置」查看。取消安装时删除对应的 JSON 文件并刷新，即可恢复内置版本。

| 系统 | 默认目录 |
| --- | --- |
| Linux | `~/.config/com.primercoder.pianora/library/`，遵循 XDG_CONFIG_HOME |
| Windows | `%APPDATA%\com.primercoder.pianora\library\` |

## 收录曲目

### 1.3.0 双手谱改编

共 19 首。按两页钢琴谱逐小节整理以下三首，力度、踏板、装饰音及速度变化按演奏效果编配。

| 曲目 | 版本 | 时长 |
| --- | --- | --- |
| 致爱丽丝 | 贝多芬，6/8 拍，按谱面展开反复、D.S. 与尾声，更新原简易版 | 约 3 分 28 秒 |
| 友谊地久天长 | 苏格兰民谣，沈建国编曲，2/4 拍，保留前奏、转调与渐慢，更新原变奏版 | 约 2 分 |
| 城南花已开 | 三亩地，4/4 拍，66 BPM，40 小节，新收录 | 约 2 分 25 秒 |

Pianora 1.5.0 起在构建时集成独立仓库的曲谱。更新曲谱可以用可选字段 `supersedes` 列出被替换的旧版官方 JSON 的 SHA-256，以便程序识别未经修改的旧版导入文件。自定义曲谱不会被自动覆盖。

### 1.2.0 新增《菊次郎的夏天 · Summer》

久石让作曲，参考 [BiBiPiano 的钢琴演奏](https://www.bilibili.com/video/BV1Jt411u74J/)。这版双手改编约 2 分 16 秒，以分解和弦开场，主题再现后用渐弱的琶音收尾。按演奏时序重新编排了声部、力度和延音，不包含原视频或音频。

曲包共 18 首。已内置《Summer》练习版的本地安装包会优先显示新版，沿用曲目 ID `summer-local`。删除扩展目录中的 `summer-local.json` 并刷新，即可恢复内置练习版。

### 1.1.0 新增钢琴改编

| 曲目 | 时长 | 编配 |
| --- | --- | --- |
| 星际穿越 · Interstellar — Day One | 4 分 37 秒 | 反复的 E 音贯穿全曲，中段逐渐加入低音与分解和弦，结尾回到单音 |
| 友谊地久天长 · Auld Lang Syne | 3 分 01 秒 | 苏格兰民谣，含前奏、主歌、副歌、高八度变奏和尾声 |
| ❀ | 2 分 09 秒 | Xyisx 作品，按回响版改写为 A 小调双手钢琴，保留渐强和尾奏 |

三首均为练习编配，速度、音符和声部经过调整。曲包不含参考录音。

### 1.0.0 的 14 首曲目

- 《平安夜》琶音伴奏、《铃儿响叮当》双手副歌和《雅克兄弟》三声部轮奏。
- 贝多芬《月光奏鸣曲》第一、第二、第三乐章，均为完整乐章。
- 8 首简易练习曲包括《致爱丽丝》《D 大调卡农》《欢乐颂》《小星星》《绿袖子》《四季 · 春》《新世界交响曲 · 归家》《生日快乐》。

## 制作曲谱

每个文件使用 UTF-8，存为 `library/<id>.json`。ID 由 1 到 64 个小写英文字母、数字或短横线组成。更新已发布的曲谱时沿用原 ID。

```json
{
  "format": "pianora-1",
  "id": "example",
  "title": "和弦练习",
  "author": "Pianora",
  "kind": "练习",
  "length": 1500,
  "notes": [[60, 0, 400, 82, 900], [64, 0, 450, 73], [67, 500, 1200]]
}
```

`length` 是含尾部休止的总毫秒数。每个音按顺序给出 MIDI 音高（21–108）、按下毫秒、松开毫秒、可选的力度（1–127，默认 100）和可选的延音结束毫秒。按起音时间升序排列，同一时间可以有多个音。每首最多 1 小时、5 万个音、每秒 128 次起音、2 MiB。软件外部曲库上限为 256 首、16 MiB。

运行 `python3 pack.py` 校验数据并生成可直接导入的 `pianora-library.zip`。使用 GitHub Release 的同名附件，不要使用 GitHub 自动生成的源代码压缩包。曲库自行管理版本，无需修改钢琴程序。

## 署名

[《月光奏鸣曲》三个乐章](https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=276) 由 Stewart Holmes 编订，来自 Mutopia #276。根据 MIDI 转换成钢琴按键事件，调整了速度、力度和触键时长。这三份乐谱数据按 [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/) 共享。首版另外 11 首曲目由经典旋律编写成练习用按键序列。


《Day One》由 Hans Zimmer 作曲，参考 [BiBiPiano 编配和演奏的钢琴版](https://www.bilibili.com/video/BV1vi4y1K7oA/)，经音高识别后调整声部、起音时间、力度及延音。《❀》原作来自 [Xyisx](https://music.163.com/song?id=2127993976)，参考[回响版](https://www.bilibili.com/video/BV1mZ421N7Ww/)的旋律和和声编写钢琴变奏。两首作品的原作及参考编配权利归各自权利人所有。
