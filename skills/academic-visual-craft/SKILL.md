---
name: academic-visual-craft
description: Design, code, audit, and render publication-grade academic figures (Matplotlib), zero-vline booktabs LaTeX tables, restrained technical schematics, and Apple x Linear academic web workbenches. Use when generating scientific plots, refining visual palettes and Times/Serif typography, converting JSON/CSV evaluation artifacts into reproducible LaTeX tables, planning paper teaser or architecture diagrams, or styling research tools without visual clutter or manual data transcription.
---

# Academic Visual Craft

Produce publication-ready scientific visuals on the first pass: restrained low-saturation palettes, unified Times/Serif typography, exact final-size geometry, automated collision auditing, script-generated `booktabs` LaTeX tables, and quiet precision interfaces.

## Core Aesthetic Stance

1. **Restraint over decoration**: pure `#FFFFFF` canvas, muted jewel/Morandi tones, subtle `#E2E2E2` grids, crisp `#404040` spines, and zero neon RGB primaries (`#FF0000`, `#00FF00`, `#0000FF`).
2. **Typography matched to the manuscript**: regular-weight Times / STIX serif for all axes, ticks, and legends; bold weight reserved strictly for inner panel tags `(a)–(d)` and table highlights.
3. **Design at final print size**: author figures at exact venue column widths (`3.3125 in` single-column, `7.00–7.16 in` double-column) so LaTeX never shrinks axis text below legibility.
4. **Never hand-transcribe numbers**: generate LaTeX tables and figure series directly from saved JSON, CSV, or NPZ result files via code.
5. **Audit before export**: verify canvas bounds, text/legend non-overlap, square panel ratios, WCAG `>= 4.5:1` marker contrast, and dual vector+raster output (`PDF` with TrueType Type 42 fonts + `600 DPI PNG`).

## Route the Request

Load only the reference file and script needed for the active task.

| Route | Trigger | Load Reference | Executable Tool |
|---|---|---|---|
| `plot` | Statistical charts, multi-panel figures, ablation curves, heatmaps, PSDs | [palettes-and-typography.md](references/palettes-and-typography.md) and [chart-archetypes.md](references/chart-archetypes.md) | [academic_plot_kit.py](scripts/academic_plot_kit.py) |
| `table` | Main benchmark tables, plug-and-play paired tables, `✓/✗` ablation matrices | [latex-tables.md](references/latex-tables.md) | [latex_table_builder.py](scripts/latex_table_builder.py), [latex_tables_template.tex](templates/latex_tables_template.tex) |
| `schematic` | Page-1 motivation teaser (Fig 1), double-column method swimlane (Fig 2) | [schematic-diagrams.md](references/schematic-diagrams.md) and [palettes-and-typography.md](references/palettes-and-typography.md) | [academic_plot_kit.py](scripts/academic_plot_kit.py) palette constants |
| `ui` | Academic web tools, revision workbenches, paper dashboards, HTML reports | [academic-ui-taste.md](references/academic-ui-taste.md) | CSS tokens in [academic-ui-taste.md](references/academic-ui-taste.md) |
| `audit` | Reviewing or fixing an existing figure, table, or diagram | All matching route references above | `audit_figure()` in [academic_plot_kit.py](scripts/academic_plot_kit.py) |

## Non-Negotiable Visual Rules

### Figures (Matplotlib / Vector Master)

- Apply `apply_academic_style()` from [academic_plot_kit.py](scripts/academic_plot_kit.py) before creating any figure.
- Use **Times New Roman / Nimbus Roman / STIXGeneral / DejaVu Serif** with `mathtext.fontset = "stix"`, regular weight on axes/ticks/legends, and bold **only** on panel identifiers `(a)`, `(b)`, `(c)`, `(d)`.
- Place shared legends **top-centered and frameless** (`frameon=False`, `loc="lower center"`, `bbox_to_anchor=(0.5, 1.02)`).
- Never reuse the same `(color, shape)` pair for two distinct semantic entities within one multi-panel figure.
- Embed vector fonts cleanly: `pdf.fonttype = 42`, `ps.fonttype = 42`, `svg.fonttype = "none"`.
- Always call `audit_figure(fig)` after drawing and fix any reported clipping, overlap, or contrast warnings before saving with `save_publication_figure()`.

### LaTeX Tables (`booktabs` Standard)

- Zero vertical rules (`|`). Structure strictly with `\toprule`, `\cmidrule(lr){...}`, `\midrule`, and `\bottomrule`.
- Separate model families or protocol regimes with full-width italic group headers (`\multicolumn{N}{@{}l@{}}{\textit{...}}`).
- Tint proposed method rows with `\rowcolor{MethodRowTint}` (`RGB 236,245,252`, `#ECF5FC`); bold the `Average` column and best per-column values.
- Prefer **CI Mode** (`XX.XX ± X.XX`, with deep-green `\dag` superscript for paired bootstrap 95% CI strictly `> 0`) for journal main tables; use **Inline Delta Mode** (`\pgup{+X.XX}` in `#006450` / `\pgdown{-X.XX}` in `#9B1C1C`) only when a compact conference layout requires immediate paired deltas.
- Keep our headline model benchmark (**Table I**) strictly separate from external plug-and-play compatibility verification (**Table II**).
- Format component ablations (**Table III**) as a single-variable progressive staircase with `\abyes` (`✓` in `#006450`) and `\abno` (`✗` in `black!65`).
- Build tables via [latex_table_builder.py](scripts/latex_table_builder.py) directly from structured evaluation files—never copy numbers manually.

### Technical Schematics (Fig 1 & Fig 2 Guardrails)

- Limit every schematic to **at most 4 core semantic colors** (pastel fills `#EBF4FA / #E7F4EC / #EFE4F7 / #FBF0E4` with muted jewel borders).
- Typeset **all mathematical expressions horizontally**—never rotate or stack equations vertically.
- When a framework has two distinct or mutually exclusive branches, draw an explicit **Path A vs. Path B** fork box with clear protocol boundary labels (e.g., source-only vs. target-conditioned).
- Keep whitespace generous and ensure every acronym, line style, and symbol is decoded in the legend or caption.

### Academic Web Interfaces (Apple × Linear Light System)

- Pure porcelain canvas (`#FFFFFF`), borderless soft-gray containers (`#F5F5F7`), nested white cards (`#FFFFFF`), and hairline dividers (`rgba(0,0,0,0.068)`).
- High-contrast titanium charcoal ink (`#1D1D1F`, 16.8:1), WCAG AA muted gray (`#6E6E73`), and single-voltage accent blue (`#0071E3`).
- Concentric border radii (`20 / 16 / 12 / 8 / 999px`), zero heavy shadows on static cards, frosted translucent headers, and self-hosted SIL OFL-1.1 fonts (`Inter`, `Noto Sans SC`, `Noto Serif SC`, `Fragment Mono`).
- Zero AI 3D clip-art, zero decorative emojis, zero neon gradients; use `1.7px` monochrome line icons.

## Execution Workflow

1. **Select route and archetype**: match the scientific question to one of the 7 chart archetypes, 3 LaTeX table schemas, 2 schematic templates, or UI token kit.
2. **Validate data provenance**: inspect source JSON/CSV/NPZ inputs (or clearly mark demo data as synthetic). Never fabricate experimental results.
3. **Build with the kit**: import [academic_plot_kit.py](scripts/academic_plot_kit.py) or [latex_table_builder.py](scripts/latex_table_builder.py) rather than reinventing styling boilerplate.
4. **Run automated audit**: execute `audit_figure(fig)` for plots or compile LaTeX tables with `pdflatex` to catch overfull boxes, broken macros, clipped text, or legend collisions.
5. **Visually inspect raster previews**: convert final PDFs/PNGs and inspect the rendered image to confirm zero overlapping labels, aligned margins, crisp typography, and readable grayscale contrast.

## Completion Gates

Before finishing any visual deliverable, confirm:

- [ ] Palette uses verified low-saturation hex tokens (WCAG `>= 4.5:1` for outlines/text on `#FFFFFF`).
- [ ] All plot typography is Times/Serif regular weight, with bold limited to panel tags `(a)–(d)` or explicit emphasis.
- [ ] `audit_figure(fig)` returns zero clipping/overlap issues and visual inspection confirms clean whitespace.
- [ ] Outputs include both vector (`PDF` / `SVG` or `.tex`) and high-DPI preview (`PNG`).
- [ ] Tables have zero vertical rules, proper `booktabs` structure, and script-generated numbers matching source files.
- [ ] Schematics obey `<= 4` semantic colors, horizontal-only math, explicit fork boxes, and self-contained captions.
