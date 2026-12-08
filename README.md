<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-banner-light.svg">
    <img src="assets/hero-banner-light.svg" alt="Academic Visual Craft — Publication-Grade Figures, Booktabs Tables &amp; Academic UIs" width="100%">
  </picture>
</p>

<p align="center"><strong>A publication-grade Agent Skill and executable toolkit for Matplotlib figures, zero-vline booktabs LaTeX tables, restrained schematics, and Apple × Linear academic web UIs.</strong></p>

<p align="center"><em>Stop letting AI generate neon default charts and broken tables. Ship camera-ready scientific visuals on the first pass.</em></p>

<div align="center">

**English** &nbsp;/&nbsp; [简体中文](README.zh-CN.md)

</div>

<p align="center">
  <a href="https://github.com/XingXingYuoos/academic-visual-craft/actions/workflows/tests.yml"><img alt="Tests" src="https://img.shields.io/github/actions/workflow/status/XingXingYuoos/academic-visual-craft/tests.yml?style=flat&label=Tests&labelColor=1D1D1F&color=0071E3"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/License-MIT-3A3A3C?style=flat&labelColor=1D1D1F"></a>
  <img alt="Agent Skill" src="https://img.shields.io/badge/Agent-Skill-0071E3?style=flat&labelColor=1D1D1F">
  <img alt="7 Archetypes" src="https://img.shields.io/badge/Charts-7%20Archetypes-3A3A3C?style=flat&labelColor=1D1D1F">
  <img alt="English and Chinese" src="https://img.shields.io/badge/Docs-EN%20%7C%20ZH-3A3A3C?style=flat&labelColor=1D1D1F">
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/divider-light.svg">
    <img src="assets/divider-light.svg" width="100%" alt="">
  </picture>
</p>

Default AI-generated scientific plots fail peer-review scrutiny immediately: jarring RGB primaries, sans-serif fonts clashing with LaTeX prose, overlapping legends, hand-transcribed tables with vertical borders, and cluttered rainbow diagrams. **Academic Visual Craft** encodes a complete, battle-tested visual system—plus importable Python libraries and automated collision auditing—so any coding agent produces cohesive, venue-ready outputs automatically.

## Rendered Gallery (Synthetic Demo Data)

Every preview below was generated directly by [generate_demo_gallery.py](skills/academic-visual-craft/scripts/generate_demo_gallery.py) using [academic_plot_kit.py](skills/academic-visual-craft/scripts/academic_plot_kit.py), [latex_table_builder.py](skills/academic-visual-craft/scripts/latex_table_builder.py), and `pdflatex`, passing `audit_figure()` with zero clipping or overlap warnings.

### 1. Multi-Panel CI Sensitivity Curve & Jittered Node Strip

<p align="center">
  <img src="assets/demo_multipanel_sensitivity.png" alt="Multi-panel sensitivity curve with 95% CI bands and jittered target-node strip" width="96%">
</p>

### 2. Square-Panel Paired `y = x` Identity Scatter & Single-Column Log-Param Jump Scatter

<table>
  <tr>
    <td width="58%" align="center">
      <img src="assets/demo_paired_identity_scatter.png" alt="Square-panel paired y=x identity scatter across five cohorts" width="100%"><br/>
      <sub><b>Paired <code>y = x</code> Identity Scatter</b> · Disjoint 5-cohort color+shape map, bold <code>(a)/(b)</code> tags</sub>
    </td>
    <td width="42%" align="center">
      <img src="assets/demo_param_performance_jump.png" alt="Single-column log-parameter vs performance paired jump scatter" width="100%"><br/>
      <sub><b>Log-Param Paired Jump</b> · 13 WCAG &ge; 4.5:1 colors, hatched <code>+Ours</code>, boundary ring</sub>
    </td>
  </tr>
</table>

### 3. Diverging Heatmap with Marginals, 100% Stacked Composition, & Log-Y Spectral Quantiles

<table>
  <tr>
    <td width="48%" align="center">
      <img src="assets/demo_diverging_heatmap.png" alt="Blue-white-crimson diverging heatmap with marginal means" width="100%"><br/>
      <sub><b>Diverging Heatmap</b> · Blue–White–Crimson centered at 0 + marginal <code>Mean</code></sub>
    </td>
    <td width="52%" align="center">
      <img src="assets/demo_stacked_composition.png" alt="100% horizontal stacked composition bars with sample counts" width="100%"><br/>
      <sub><b>100% Stacked Composition</b> · Right-aligned <code>n</code> counts + auto-suppressed micro-labels</sub><br/><br/>
      <img src="assets/demo_spectral_quantile_curve.png" alt="Log-Y spectral power density median and 35-65th percentile ribbons" width="100%"><br/>
      <sub><b>Log-Y Spectral Quantiles</b> · Median curves + 35–65th pct. ribbons + band guides</sub>
    </td>
  </tr>
</table>

### 4. Script-Generated Zero-Vline `booktabs` LaTeX Tables

<p align="center">
  <img src="assets/demo_tables_preview.png" alt="Compiled booktabs LaTeX table showcase: CI mode, green dagger plug-and-play, inline deltas, and checkmark ablation matrix" width="92%">
</p>

## Installation: 1-Line Quick Start

Clone and install into your agent's skill directory (works with **Codex**, **Claude Code**, **Antigravity**, and **Orca**):

**macOS / Linux**

```bash
git clone https://github.com/XingXingYuoos/academic-visual-craft.git && cp -R academic-visual-craft/skills/academic-visual-craft ~/.codex/skills/academic-visual-craft
```

**Windows (PowerShell)**

```powershell
git clone https://github.com/XingXingYuoos/academic-visual-craft.git; Copy-Item -Recurse -Force .\academic-visual-craft\skills\academic-visual-craft "$HOME\.codex\skills\academic-visual-craft"
```

> For Claude Code or Orca bots, copy `skills/academic-visual-craft` into `~/.claude/skills/academic-visual-craft` or `<bot-home>/skills/academic-visual-craft`.

Then ask your agent:

```text
Use $academic-visual-craft to plot our 5-fold sensitivity results from results.json,
run audit_figure() to verify zero overlap, and generate the booktabs CI table in LaTeX.
```

## What It Includes

| Capability | Specification | Executable Tool |
|---|---|---|
| **Muted Scientific Palettes** | Primary jewel/Morandi lines & fills, 5-cohort disjoint shapes, 13 WCAG >= 4.5:1 categorical colors, diverging Blue–White–Crimson, pastel schematic tones | [palettes-and-typography.md](skills/academic-visual-craft/references/palettes-and-typography.md) |
| **7 Publication Chart Archetypes** | Sensitivity + node strip, `y = x` square scatter, log-param paired jump, diverging heatmap + marginals, 100% stacked bars, log-Y spectral ribbons, horizontal CI control bars | [academic_plot_kit.py](skills/academic-visual-craft/scripts/academic_plot_kit.py) |
| **Automated Visual Auditing** | `audit_figure()` checks canvas clipping, text/legend bounding-box collisions, square panel tolerances, font minimums, and WCAG >= 4.5:1 marker contrast | `audit_figure()` in [academic_plot_kit.py](skills/academic-visual-craft/scripts/academic_plot_kit.py) |
| **Zero-Vline `booktabs` Tables** | Table I (CI mode), Table II (Journal CI + green `†` OR compact inline `\pgup`/`\pgdown`), Table III (`✓`/`✗` progressive ablation matrix), pure stdlib generator | [latex_table_builder.py](skills/academic-visual-craft/scripts/latex_table_builder.py), [latex_tables_template.tex](skills/academic-visual-craft/templates/latex_tables_template.tex) |
| **Schematic Guardrails** | Fig 1 motivation teaser & Fig 2 double-column swimlane: `<= 4` semantic colors, strictly horizontal math, explicit `Path A vs. Path B` fork boxes | [schematic-diagrams.md](skills/academic-visual-craft/references/schematic-diagrams.md) |
| **Apple × Linear Academic UI** | Porcelain `#FFFFFF` canvas, borderless `#F5F5F7` zones, `#1D1D1F` titanium ink, `#0071E3` accent, concentric radii, SIL OFL-1.1 fonts, zero AI 3D clip-art | [academic-ui-taste.md](skills/academic-visual-craft/references/academic-ui-taste.md) |

## Programmatic Usage

### Plotting with `academic_plot_kit.py`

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

### Generating `booktabs` Tables from JSON (Zero Hand Transcription)

```bash
python skills/academic-visual-craft/scripts/latex_table_builder.py \
  --input eval_summary.json \
  --kind plug_and_play \
  --mode ci_dagger \
  --output tables/table2_plug_and_play.tex
```

### Regenerating the Full Synthetic Gallery

```bash
python skills/academic-visual-craft/scripts/generate_demo_gallery.py \
  --output-dir assets \
  --formats png \
  --dpi 300 \
  --write-tex skills/academic-visual-craft/templates/latex_tables_template.tex
```

## Core Visual Contract

| Dimension | Enforced Standard |
|---|---|
| **Canvas & Grid** | Pure `#FFFFFF` background, `#404040` spines (`0.75 pt`), `#E2E2E2` grid (`0.55 pt`) behind data, `#666666` dashed `y = 0` / `y = x` line |
| **Typography** | Times New Roman / Nimbus Roman / STIX Serif (`mathtext.fontset = "stix"`), regular weight on axes/ticks/legends, bold **only** on inner `(a)–(d)` tags |
| **Vector Export** | `pdf.fonttype = 42`, `ps.fonttype = 42`, `svg.fonttype = "none"`, exact venue widths (`3.3125 in` single-column, `7.00–7.16 in` double-column) |
| **LaTeX Tables** | Zero vertical rules (`|`), `#ECF5FC` row tint, `#006450` gain/checkmark/dagger, `#9B1C1C` loss, script-generated directly from saved metrics |
| **Schematics** | `<= 4` pastel semantic colors, horizontal-only equations, explicit mutually exclusive Path A / Path B fork boxes, generous whitespace |
| **Web UIs** | `#FFFFFF` / `#F5F5F7` borderless surface hierarchy, `#1D1D1F` ink (16.8:1), `#0071E3` accent, `1.7 px` monochrome SVG icons, zero emojis/3D art |

## Repository Map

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

## Validation

```bash
python -m unittest discover -s tests -v
```

The test suite verifies Skill structure, YAML frontmatter, local Markdown links, WCAG >= 4.5:1 palette contrast ratios, programmatic LaTeX table generation and zero-vline integrity, Matplotlib chart rendering and collision auditing, and public redaction hygiene.

## License

Released under the [MIT License](LICENSE).
