# lettering-logo · 字标与图文 logo

[← 回到系列首页](../README.md)

![案例：HONK、功夫、夜骑、摸鱼、OCTO、出圈、浪起来、干饭、醒狮、NAP](../showcase/lettering-logo/board.gif)

一个给 AI agent 用的 Skill：把一个词做成字体、字标、图文 logo 或字体动画，成品是可编辑的矢量 SVG。

核心想法：**好看主要来自参考和任务书。** agent 先找三张风格不同的参考图，各学一样（构思 / 字形 / 颜色质感），写成一份短任务书，再交给一个全新的 Claude Opus 5.6 一次画出三版。

## 案例

每个词写一份任务书，一次出三版，再挑着改一轮；每个词挑一版做成动画，也是写一份任务书、由模型直接写代码动起来。品牌都是虚构的。

### HONK

辣酱：一只冲你骂街的大鹅。字母拼成鹅、字塞满辣酱瓶、字就是咬紧的牙。SVG：[A](../showcase/lettering-logo/honk-a.svg) · [B](../showcase/lettering-logo/honk-b.svg) · [C](../showcase/lettering-logo/honk-c.svg)

<img src="../showcase/lettering-logo/honk.gif" alt="HONK动效" width="50%">

![HONK](../showcase/lettering-logo/honk.png)

### 功夫

功夫茶饮店：「夫」就是出招的人。扫堂腿、端茶腿、一字马。SVG：[A](../showcase/lettering-logo/gongfu-a.svg) · [B](../showcase/lettering-logo/gongfu-b.svg) · [C](../showcase/lettering-logo/gongfu-c.svg)

<img src="../showcase/lettering-logo/gongfu.gif" alt="功夫动效" width="50%">

![功夫](../showcase/lettering-logo/gongfu.png)

### 夜骑

夜间骑行社：夜里一束车灯劈开黑。车灯轨迹写成字、光照到的地方黑黄反转、两轮月亮变成一前一后的车轮。SVG：[A](../showcase/lettering-logo/yeqi-a.svg) · [B](../showcase/lettering-logo/yeqi-b.svg) · [C](../showcase/lettering-logo/yeqi-c.svg)

<img src="../showcase/lettering-logo/yeqi.gif" alt="夜骑动效" width="50%">

![夜骑](../showcase/lettering-logo/yeqi.png)

### 摸鱼

办公小物：「摸」的手已经伸到「鱼」身上。鱼从掌心溜出去、手指戳到鱼脸、四根手指挠鱼肚皮。SVG：[A](../showcase/lettering-logo/moyu-a.svg) · [B](../showcase/lettering-logo/moyu-b.svg) · [C](../showcase/lettering-logo/moyu-c.svg)

<img src="../showcase/lettering-logo/moyu.gif" alt="摸鱼动效" width="50%">

![摸鱼](../showcase/lettering-logo/moyu.png)

### OCTO

同城快递：一只章鱼八只手同时送货。八只手各干各的、两行字抱成一只章鱼、章鱼抱紧四件货。SVG：[A](../showcase/lettering-logo/octo-a.svg) · [B](../showcase/lettering-logo/octo-b.svg) · [C](../showcase/lettering-logo/octo-c.svg)

<img src="../showcase/lettering-logo/octo.gif" alt="OCTO动效" width="50%">

![OCTO](../showcase/lettering-logo/octo.png)

### 出圈

青年创作展：「圈」关不住里面的东西。小人举手顶穿框、一刀掀开盖子、方块从圆里顶出来。SVG：[A](../showcase/lettering-logo/chuquan-a.svg) · [B](../showcase/lettering-logo/chuquan-b.svg) · [C](../showcase/lettering-logo/chuquan-c.svg)

<img src="../showcase/lettering-logo/chuquan.gif" alt="出圈动效" width="50%">

![出圈](../showcase/lettering-logo/chuquan.png)

### 浪起来

海边音乐节：三个字共用一道浪，水花都是跳起来的人。SVG：[B](../showcase/lettering-logo/langqilai-b.svg)

<img src="../showcase/lettering-logo/langqilai.gif" alt="浪起来动效" width="49%"><img src="../showcase/lettering-logo/langqilai.png" alt="浪起来" width="49%">

### 干饭

盖饭小店：馋得顾不上说话。埋头扒饭、叼着虾还盯着饭、馋得吐舌头。SVG：[A](../showcase/lettering-logo/ganfan-a.svg) · [B](../showcase/lettering-logo/ganfan-b.svg) · [C](../showcase/lettering-logo/ganfan-c.svg)

<img src="../showcase/lettering-logo/ganfan.gif" alt="干饭动效" width="50%">

![干饭](../showcase/lettering-logo/ganfan.png)

### 醒狮

舞狮社：鼓声一响，两个字睁开眼就是一张狮脸。鼓面、刀劈、一口吼醒。SVG：[A](../showcase/lettering-logo/xingshi-a.svg) · [B](../showcase/lettering-logo/xingshi-b.svg) · [C](../showcase/lettering-logo/xingshi-c.svg)

<img src="../showcase/lettering-logo/xingshi.gif" alt="醒狮动效" width="50%">

![醒狮](../showcase/lettering-logo/xingshi.png)

### NAP

懒人沙发：一只熊睡成一个词。仰着睡、瘫着睡、撅着睡。SVG：[A](../showcase/lettering-logo/nap-a.svg) · [B](../showcase/lettering-logo/nap-b.svg) · [C](../showcase/lettering-logo/nap-c.svg)

<img src="../showcase/lettering-logo/nap.gif" alt="NAP动效" width="50%">

![NAP](../showcase/lettering-logo/nap.png)

最拿手的是粗壮的外形、两三个平色、字本身变成一个角色或一整块。细宋体、毛笔飞白这类也能做，但效果没这么稳。

## 安装

见 [首页](../README.md#安装)。

## 使用

直接说就行：

```text
帮我把「山中无事」设计成字标
用在茶馆招牌，给年轻人看，要安静一点
把 B 版做成动画，5 秒，不循环
```

只给一个词也可以，用途和气质它会自己判断，并告诉你它的假设。

成品在 `~/Downloads/字标_<词>_<日期>/`：三版 SVG、一张合集、一张和参考并排的对比图。

## 需要什么

| 需要 | 用来做什么 |
|---|---|
| [Claude Code](https://claude.com/claude-code)，已登录，能用 Opus 5.6 | 画图。用 Codex 时也要装，画图那一步会交给它 |
| Google Chrome | 把 SVG 渲染成图片 |
| [uv](https://docs.astral.sh/uv/) | 运行脚本，Python 依赖自动准备 |
| ffmpeg | 只有做动画时需要 |
| zsh | 运行脚本，macOS 自带 |

在 macOS 上测试过。Linux 没有测试，Windows 建议用 WSL。

找参考用 Pinterest MCP，安装见 [首页](../README.md#安装)。也可以自己给图。

## 用之前知道一下

- **用量**：一次三版大约 10 分钟、十几万 token，有哪版退回重画会再多一些，都算在你自己的 Claude 账号上。
- **权限**：`scripts/draw` 会让 Claude Code 在你的电脑上自动运行命令和写文件，不逐条询问。介意的话，先看一遍这个脚本。
- **版权**：参考图是别人的作品，只在内部对照。成品对外使用前，看看有没有哪版和参考太像。

## 文件

都在 [`skills/lettering-logo/`](../skills/lettering-logo)：

```text
SKILL.md                      流程
references/任务书模板.md        画字标的任务书
references/动画任务书模板.md     做动画的任务书
references/找图工具.md          Pinterest MCP 的安装和用法
scripts/draw                  从 Codex 等 agent 派给 Claude Code
scripts/run + svg.py          出图、对比图、自查
scripts/render.py             把动画网页渲成 mp4
scripts/strokes.py, anim.js   按笔画造字和写字动画的小工具
```
