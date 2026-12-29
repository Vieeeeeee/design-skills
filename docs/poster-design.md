# poster-design · 创意海报

[← 回到系列首页](../README.md)

![案例：在路上了、没寄出、还烫着、昨夜无事、先别扔](../showcase/poster-design/board.jpg)

一个给 AI agent 用的 Skill：给一句话或一个主题，做出一张主意犀利、主次分明的海报。主角用生图，标题字和版式用代码排，所以字是准的，也能接着改。

核心想法：**好看来自三样：一个犀利的主意、三张好参考、明确的主次。** 画面里只有一个老大，其他东西都给它让位。

## 案例

品牌、活动和数字都是虚构的。

### 在路上了 · 好笑

朋友催你到哪了，你回“在路上了”，其实人还在被窝里。同一句话做了两张：左边主角当家，右边标题当家，字长了鸽子脚，自己先上路了。

<img src="../showcase/poster-design/zailushang-pigeon.jpg" alt="在路上了，鸽子当家" width="49%"> <img src="../showcase/poster-design/zailushang-title.jpg" alt="在路上了，标题当家" width="49%">

### 没寄出 · 安静

手写书信展。信被挪开一点，露出底下没褪色的桌面：它在这里躺了很多年。

<img src="../showcase/poster-design/meijichu.jpg" alt="没寄出" width="60%">

### 还烫着 · 心动

保温壶在雪地里站了一夜，外面的雪没化，里面的水还烫。

<img src="../showcase/poster-design/haitangzhe.jpg" alt="还烫着" width="60%">

### 昨夜无事 · 可信

替企业通宵看机房的公司。三年值班日志，每一本都写着“无事”。

<img src="../showcase/poster-design/zuoyewushi.jpg" alt="昨夜无事" width="60%">

### 先别扔 · 着急

社区修理日。海报自己就是撕破又粘好的，每条胶带是一场修理。

<img src="../showcase/poster-design/xianbiereng.jpg" alt="先别扔" width="60%">

## 五种感觉

| 感觉 | 常见用途 | 谁当家 |
|---|---|---|
| 好笑（默认） | 餐饮、潮牌、话题、节日 | 主角或标题 |
| 安静 | 展览、音乐会、文旅、公益 | 主角或标题 |
| 心动 | 产品、美妆、数码 | 产品 |
| 可信 | 企业、金融、医疗 | 标题或主角 |
| 着急 | 日程、招聘、促销 | 信息 |

主意都要过两关：把名字换成同行，主意就不成立了；盖住标题，画面自己还在说这件事。

## 安装

见 [首页](../README.md#安装)。

## 使用

直接说就行：

```text
把「在路上了」做成海报
社区周六有个修理日，做张海报，贴在电梯里
做一张保温壶的产品海报，要干净、看着想买
```

只给一句话也可以，感觉、用处和画面它会自己判断，并告诉你它的假设。

成品在 `~/Downloads/海报_<标题>_<日期>/`：`成品.png`（3000×4000）、`源文件.html`、草图和素材。

## 用之前知道一下

- **找图工具**：参考图从 Pinterest MCP 来，安装见 [首页](../README.md#安装)。也可以自己给图。
- **生图工具**：主角靠它画，命令行或 MCP 都行，agent 会把用法写进任务书。案例用的是 GPT Image 和 Nano Banana。在 Codex 里用时，派出去的 Claude Code 只能用命令行工具，否则由 agent 先把主角图生好。
- **时间**：任务书里定的是一张 30 分钟左右，会多次调用生图。
- **测试情况**：五种感觉里，“好笑”反复调过，其他四种各测过一张。

## 文件

都在 [`skills/poster-design/`](../skills/poster-design)：

```text
SKILL.md                    流程
references/任务书模板.md      画海报的任务书
references/找图工具.md        Pinterest MCP 的安装和用法
scripts/draw                从 Codex 等 agent 派给 Claude Code
scripts/air.py              量干净留白，看画面偏满还是偏空
```
