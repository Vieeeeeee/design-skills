# design-skills

给 AI agent 用的设计 Skill 系列，适用于 Claude Code 和 Codex。

| Skill | 做什么 | 成品 |
|---|---|---|
| [**lettering-logo**](docs/lettering-logo.md) | 把一个词做成字体、字标、图文 logo 或字体动画 | 一次三版矢量 SVG，可再做动画 |
| [**poster-design**](docs/poster-design.md) | 把一句话做成主意犀利、主次分明的海报 | 3000×4000 成品图 + HTML 源文件 |

两个用的是同一套方法：**好看主要来自参考和任务书。** agent 先找三张参考图，各学一样，写成一份短任务书，再交给一个全新的 Claude Opus 5.6 去画。

## lettering-logo

[![案例：HONK、功夫、夜骑、摸鱼、OCTO、出圈、浪起来、干饭、醒狮、NAP](showcase/lettering-logo/board.gif)](docs/lettering-logo.md)

[10 个案例的全部方案、动效和用法 →](docs/lettering-logo.md)

## poster-design

[![案例：在路上了、没寄出、还烫着、昨夜无事、先别扔](showcase/poster-design/board.jpg)](docs/poster-design.md)

[案例大图、五种感觉和用法 →](docs/poster-design.md)

## 安装

### 1. 先装找图工具

成品好不好，先看参考图找得准不准。两个 Skill 都靠 [Pinterest MCP](https://github.com/sunkimk/pinterest-mcp) 搜图、看图、下原图：开源，免登录，免密钥，需要 Node.js 20.18 以上。

```bash
# 预热：第一次要下载，先跑一遍，免得启动超时
npx -y @sunkimkk/pinterest-mcp </dev/null

# Claude Code
claude mcp add pinterest --scope user -- npx -y @sunkimkk/pinterest-mcp

# Codex
codex mcp add pinterest -- npx -y @sunkimkk/pinterest-mcp
```

打不开 Pinterest 的网络要加代理，写法见 [找图工具说明](skills/poster-design/references/找图工具.md#连不上时)。

### 2. 再装 Skill

两个一起装，会问你装到哪个 agent：

```bash
npx skills add Vieeeeeee/design-skills -g
```

只装一个，在后面加 `--skill poster-design` 或 `--skill lettering-logo`。

不想用 npx，就克隆下来，把需要的文件夹放进 skills 目录（Codex 换成 `~/.codex/skills/`）：

```bash
git clone --depth 1 https://github.com/Vieeeeeee/design-skills.git
mkdir -p ~/.claude/skills
cp -R design-skills/skills/* ~/.claude/skills/
```

### 3. 试一下

新开一个对话，先说“用 Pinterest 搜几张中文海报给我看看”，看得到图就是装好了。然后直接说“把「山中无事」设计成字标”或“把「在路上了」做成海报”。

**以前装过 `lettering-logo` 的**：这个仓库原来叫 `lettering-logo`，Skill 现在移到了 `skills/lettering-logo/`。在旧文件夹里 `git pull` 会找不到 Skill，请删掉旧文件夹，按上面重装一次。

## 需要什么

| 需要 | 哪个用 |
|---|---|
| [Claude Code](https://claude.com/claude-code)，已登录，能用 Opus 5.6 | 都要。在 Codex 里用也要装，画图那一步会交给它 |
| Google Chrome、[uv](https://docs.astral.sh/uv/)、zsh | 都要。macOS 自带 zsh |
| Node.js 20.18 以上、[Pinterest MCP](https://github.com/sunkimk/pinterest-mcp) | 都要，找参考图用。三张参考都自己给的话可以不装 |
| 生图工具（命令行或 MCP） | 只有 poster-design，画主角用。没有也能做纯图形的海报 |
| ffmpeg | 只有 lettering-logo 做动画时 |

在 macOS 上测试过。Linux 没有测试，Windows 建议用 WSL。

## 用之前知道一下

- **用量**：都算在你自己的 Claude 账号和生图额度上，具体见各自的说明。
- **权限**：两个 Skill 里的 `scripts/draw` 会让 Claude Code 在你的电脑上自动运行命令和写文件，不逐条询问。介意的话，先看一遍这个脚本。
- **版权**：参考图是别人的作品，只在内部对照。成品对外使用前，看看有没有和参考太像，再确认用到的字体可以商用。

## 致谢

找图靠 [sunkimk/pinterest-mcp](https://github.com/sunkimk/pinterest-mcp)（MIT）。它是独立的第三方项目，用的是 Pinterest 网页接口；Pinterest 改版时可能要等它更新。

## 许可证

[MIT](LICENSE)
