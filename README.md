# lettering-logo

一个给 AI agent 用的 Skill：把一个词做成字体、字标、图文 logo 或字体动画，成品是可编辑的矢量 SVG。

核心想法：**好看主要来自参考和任务书。** agent 先找三张风格不同的参考图，各学一样（构思 / 字形 / 颜色质感），写成一份短任务书，再交给一个全新的 Claude Opus 5.6 一次画出三版。

## 安装

Claude Code：

```bash
git clone https://github.com/Vieeeeeee/lettering-logo.git ~/.claude/skills/lettering-logo
```

Codex：

```bash
git clone https://github.com/Vieeeeeee/lettering-logo.git ~/.codex/skills/lettering-logo
```

装好后新开一个对话。更新时在那个文件夹里运行 `git pull`。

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

找参考时，有 Pinterest 之类的找图工具效果更好；没有就用网页搜索，也可以自己给图。

## 用之前知道一下

- **用量**：一次三版大约 10 分钟、十几万 token，算在你自己的 Claude 账号上。
- **权限**：`scripts/draw` 会让 Claude Code 在你的电脑上自动运行命令和写文件，不逐条询问。介意的话，先看一遍这个脚本。
- **版权**：参考图是别人的作品，只在内部对照。成品对外使用前，看看有没有哪版和参考太像。

## 文件

```text
SKILL.md                      流程
references/任务书模板.md        画字标的任务书
references/动画任务书模板.md     做动画的任务书
scripts/draw                  从 Codex 等 agent 派给 Claude Code
scripts/run + svg.py          出图、对比图、自查
scripts/render.py             把动画网页渲成 mp4
scripts/strokes.py, anim.js   按笔画造字和写字动画的小工具
```

## 许可证

[MIT](LICENSE)
