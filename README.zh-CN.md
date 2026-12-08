<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-banner-light.svg">
    <img src="assets/hero-banner-light.svg" alt="Academic Visual Craft · 学术视觉工艺" width="100%">
  </picture>
</p>

<p align="center"><strong>面向顶刊顶会的 Agent Skill 与可执行工具箱：Matplotlib 科研统计图、零竖线 booktabs LaTeX 三线表、克制架构图与 Apple × Linear 学术工具界面。</strong></p>

<p align="center"><em>别再让 AI 吐出刺眼纯色默认图和破损表格。一次生成达到投稿标准的科研视觉产物。</em></p>

<div align="center">

[English](README.md) &nbsp;/&nbsp; **简体中文**

</div>

<p align="center">
  <a href="https://github.com/XingXingYuoos/academic-visual-craft/actions/workflows/tests.yml"><img alt="测试" src="https://img.shields.io/github/actions/workflow/status/XingXingYuoos/academic-visual-craft/tests.yml?style=flat&label=Tests&labelColor=1D1D1F&color=0071E3"></a>
  <a href="LICENSE"><img alt="MIT 许可证" src="https://img.shields.io/badge/License-MIT-3A3A3C?style=flat&labelColor=1D1D1F"></a>
  <img alt="Agent Skill" src="https://img.shields.io/badge/Agent-Skill-0071E3?style=flat&labelColor=1D1D1F">
  <img alt="7 类图表范式" src="https://img.shields.io/badge/Charts-7%20Archetypes-3A3A3C?style=flat&labelColor=1D1D1F">
  <img alt="中英文文档" src="https://img.shields.io/badge/Docs-EN%20%7C%20ZH-3A3A3C?style=flat&labelColor=1D1D1F">
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/divider-light.svg">
    <img src="assets/divider-light.svg" width="100%" alt="">
  </picture>
</p>

AI 默认生成的科研图表常在同行评审中直接露怯：刺眼的纯 RGB 原色、与正文割裂的无衬线字体、互相遮挡的图例、手工抄写且塞满竖线的表格、以及彩虹色信息过载的架构图。**Academic Visual Craft** 将一套经顶会顶刊实战校验的学术视觉体系沉淀为可直接导入的 Python 工具库与自动化碰撞审计流程，让任意编程助手首次输出即高度统一、清爽克制、可直接编译投稿。

## 渲染画廊（基于合成演示数据）

以下全部预览均由 [generate_demo_gallery.py](skills/academic-visual-craft/scripts/generate_demo_gallery.py) 调用 [academic_plot_kit.py](skills/academic-visual-craft/scripts/academic_plot_kit.py)、[latex_table_builder.py](skills/academic-visual-craft/scripts/latex_table_builder.py) 与 `pdflatex` 实机渲染生成，并全部通过 `audit_figure()` 零裁切、零重叠自动化审计。

### 1. 多子图 95% CI 敏感性曲线与目标节点抖动分布图

<p align="center">
  <img src="assets/demo_multipanel_sensitivity.png" alt="多子图 95% 置信区间敏感性曲线与目标节点抖动散点图" width="96%">
</p>

### 2. 正方形配对 `y = x` 散点图 & 单栏对数参数–性能配对跃升图

<table>
  <tr>
    <td width="58%" align="center">
      <img src="assets/demo_paired_identity_scatter.png" alt="跨五个队列的正方形配对 y=x 散点图" width="100%"><br/>
      <sub><b>配对 <code>y = x</code> 散点图</b> · 5 队列不重样色形映射、粗体内嵌 <code>(a)/(b)</code> 标签</sub>
    </td>
    <td width="42%" align="center">
      <img src="assets/demo_param_performance_jump.png" alt="单栏对数参数量与性能配对跃升图" width="100%"><br/>
      <sub><b>对数参数配对跃升图</b> · 13 色 WCAG &ge; 4.5:1、斜线填充 <code>+Ours</code>、边界红环</sub>
    </td>
  </tr>
</table>

### 3. 蓝–白–酒红发散热力图、100% 水平堆叠构成图 & 对数纵轴频谱分位带图

<table>
  <tr>
    <td width="48%" align="center">
      <img src="assets/demo_diverging_heatmap.png" alt="带行列边际均值的蓝白酒红发散热力图" width="100%"><br/>
      <sub><b>发散热力图</b> · 严格以 0 为中心的蓝–白–酒红配色 + 边际 <code>Mean</code></sub>
    </td>
    <td width="52%" align="center">
      <img src="assets/demo_stacked_composition.png" alt="带样本总量的 100% 水平堆叠条形图" width="100%"><br/>
      <sub><b>100% 水平堆叠图</b> · 右对齐样本总量 <code>n</code> + 自动隐藏过窄百分比</sub><br/><br/>
      <img src="assets/demo_spectral_quantile_curve.png" alt="对数纵轴频谱中位数与 35–65 分位带图" width="100%"><br/>
      <sub><b>对数纵轴频谱分位图</b> · 中位数曲线 + 35–65 分位阴影带 + 频段辅助标尺</sub>
    </td>
  </tr>
</table>

### 4. 脚本自动生成的零竖线 `booktabs` LaTeX 三线表

<p align="center">
  <img src="assets/demo_tables_preview.png" alt="编译后的 booktabs LaTeX 表格预览：CI 模式主表、绿匕首即插即用表、行内增量变体与勾选消融矩阵" width="92%">
</p>

## 安装：一行命令快速上手

克隆仓库并复制到对应助手的 Skills 目录（原生兼容 **Codex**、**Claude Code**、**Antigravity** 与 **Orca**）：

**macOS / Linux**

```bash
git clone https://github.com/XingXingYuoos/academic-visual-craft.git && cp -R academic-visual-craft/skills/academic-visual-craft ~/.codex/skills/academic-visual-craft
```

**Windows (PowerShell)**

```powershell
git clone https://github.com/XingXingYuoos/academic-visual-craft.git; Copy-Item -Recurse -Force .\academic-visual-craft\skills\academic-visual-craft "$HOME\.codex\skills\academic-visual-craft"
```

> 若用于 Claude Code 或 Orca 机器人，可将 `skills/academic-visual-craft` 复制到 `~/.claude/skills/academic-visual-craft` 或 `<bot-home>/skills/academic-visual-craft`。

随后直接对助手下达指令：

```text
使用 $academic-visual-craft 从 results.json 绘制 5 折敏感性曲线，
运行 audit_figure() 确认零重叠，并自动生成对应的 booktabs CI 模式 LaTeX 表格。
```

## 核心组成

| 能力模块 | 规范覆盖 | 可执行工具 |
|---|---|---|
| **低饱和科研配色体系** | 主复古宝石/莫兰迪色系、5 队列不重样形状映射、13 方法 WCAG >= 4.5:1 分类色、蓝–白–酒红发散色、粉彩模块框 | [palettes-and-typography.md](skills/academic-visual-craft/references/palettes-and-typography.md) |
| **7 类出版级图表原型** | 敏感性+节点抖动图、`y = x` 正方形配对散点、对数参数配对跃升图、带边际发散热力图、100% 堆叠图、对数频谱分位带、横向 CI 对照条形图 | [academic_plot_kit.py](skills/academic-visual-craft/scripts/academic_plot_kit.py) |
| **自动化视觉审计** | `audit_figure()` 自动检测画布裁切、文本/图例碰撞重叠、正方形子图几何误差、字号下限与 WCAG >= 4.5:1 对比度 | [academic_plot_kit.py](skills/academic-visual-craft/scripts/academic_plot_kit.py) 中的 `audit_figure()` |
| **零竖线 `booktabs` 表格** | Table I（CI 模式主表）、Table II（顶刊 CI + 深绿 `†` 或紧凑行内 `\pgup`/`\pgdown`）、Table III（`✓`/`✗` 阶梯消融矩阵），纯标准库零手工抄数 | [latex_table_builder.py](skills/academic-visual-craft/scripts/latex_table_builder.py)、[latex_tables_template.tex](skills/academic-visual-craft/templates/latex_tables_template.tex) |
| **架构图与概念图护栏** | Fig 1 动机先导图与 Fig 2 双栏泳道图：`<= 4` 核心语义色、公式全水平排版、显式 `Path A vs. Path B` 分叉框与充分留白 | [schematic-diagrams.md](skills/academic-visual-craft/references/schematic-diagrams.md) |
| **Apple × Linear 学术 UI** | 纯白瓷画布 `#FFFFFF`、无描边浅灰功能区 `#F5F5F7`、钛金炭墨 `#1D1D1F`、单电压蓝 `#0071E3`、同心圆角、自托管 SIL OFL-1.1 字体、零 AI 3D 贴纸 | [academic-ui-taste.md](skills/academic-visual-craft/references/academic-ui-taste.md) |

## 代码调用示例

### 使用 `academic_plot_kit.py` 绘图与自动审计

```python
from pathlib import Path
from academic_plot_kit import (
    METHOD_PALETTE_13,
    PairedMethodPoint,
    audit_figure,
    plot_param_performance_jump,
    save_publication_figure,
)

methods = [
    PairedMethodPoint("ConvNet-S", "ConvS", 0.68, 54.5, 65.2),
    PairedMethodPoint("NegCtrl", "NegC", 1.95, 64.2, 64.2, is_boundary_control=True),
]
fig = plot_param_performance_jump(methods)
issues = audit_figure(fig, palette_to_verify=METHOD_PALETTE_13)
assert not issues, issues
save_publication_figure(fig, Path("figures"), "fig_param_jump", formats=("pdf", "png"), png_dpi=600)
```

### 从 JSON 自动生成 `booktabs` 表格（杜绝手工抄数）

```bash
python skills/academic-visual-craft/scripts/latex_table_builder.py \
  --input eval_summary.json \
  --kind plug_and_play \
  --mode ci_dagger \
  --output tables/table2_plug_and_play.tex
```

### 一键重渲染全套合成画廊与表格模板

```bash
python skills/academic-visual-craft/scripts/generate_demo_gallery.py \
  --output-dir assets \
  --formats png \
  --dpi 300 \
  --write-tex skills/academic-visual-craft/templates/latex_tables_template.tex
```

## 核心视觉契约

| 维度 | 强制执行标准 |
|---|---|
| **画布与网格** | 纯白 `#FFFFFF` 底色、`#404040` 边框（`0.75 pt`）、底层 `#E2E2E2` 细网格（`0.55 pt`）、`#666666` 虚线基准（`y = 0` / `y = x`） |
| **字体层级** | Times New Roman / Nimbus Roman / STIX 衬线体（`mathtext.fontset = "stix"`）；坐标轴/刻度/图例常规字重，仅子图内标 `(a)–(d)` 加粗 |
| **矢量导出** | `pdf.fonttype = 42`、`ps.fonttype = 42`、`svg.fonttype = "none"`，按投稿栏宽直接成图（单栏 `3.3125 in`、双栏 `7.00–7.16 in`） |
| **LaTeX 表格** | 零竖线（`|`）、`#ECF5FC` 浅蓝底纹、`#006450` 深绿增益/勾选/匕首、`#9B1C1C` 暗红下降，一律由落盘指标脚本自动生成 |
| **概念架构图** | 单图 `<= 4` 种粉彩语义色、所有数学公式严格水平排版、双分支显式画出互斥分叉框（Path A vs. Path B）并留足呼吸感 |
| **学术 Web UI** | `#FFFFFF` / `#F5F5F7` 无描边层级、`#1D1D1F` 炭墨（16.8:1）、`#0071E3` 单点强调、`1.7 px` 单色线性图标、禁用表情与 3D 贴纸 |

## 仓库结构

```text
academic-visual-craft/
├── README.md
├── README.zh-CN.md
├── LICENSE
├── .gitignore
├── .github/workflows/tests.yml
├── assets/
│   ├── demo_multipanel_sensitivity.png
│   ├── demo_paired_identity_scatter.png
│   ├── demo_param_performance_jump.png
│   ├── demo_diverging_heatmap.png
│   ├── demo_stacked_composition.png
│   ├── demo_spectral_quantile_curve.png
│   └── demo_tables_preview.png
├── skills/
│   └── academic-visual-craft/
│       ├── SKILL.md
│       ├── agents/openai.yaml
│       ├── references/
│       │   ├── palettes-and-typography.md
│       │   ├── chart-archetypes.md
│       │   ├── latex-tables.md
│       │   ├── schematic-diagrams.md
│       │   └── academic-ui-taste.md
│       ├── scripts/
│       │   ├── academic_plot_kit.py
│       │   ├── latex_table_builder.py
│       │   └── generate_demo_gallery.py
│       └── templates/
│           └── latex_tables_template.tex
└── tests/
    └── test_visual_craft.py
```

## 自动化验证

```bash
python -m unittest discover -s tests -v
```

测试套件自动校验 Skill 文件结构、YAML frontmatter、本地 Markdown 链接、WCAG >= 4.5:1 配色对比度、脚本化 LaTeX 表格生成与零竖线约束、Matplotlib 图形生成与碰撞审计，以及公开仓库脱敏规范。

## 许可证

本项目基于 [MIT License](LICENSE) 开源发布。
