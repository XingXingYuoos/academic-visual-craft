# Seven Publication Chart Archetypes

## Contents

- [Archetype Selection Matrix](#archetype-selection-matrix)
- [1. Multi-Panel Sensitivity Curve with 95% CI Band + Jittered Node Strip](#1-multi-panel-sensitivity-curve-with-95-ci-band--jittered-node-strip)
- [2. Paired y = x Identity Scatter (Multi-Cohort Square Panels)](#2-paired-y--x-identity-scatter-multi-cohort-square-panels)
- [3. Log-Parameter vs. Performance Paired Jump Scatter](#3-log-parameter-vs-performance-paired-jump-scatter)
- [4. Diverging Blue–White–Crimson Heatmap with Marginals](#4-diverging-bluewhitecrimson-heatmap-with-marginals)
- [5. 100% Horizontal Stacked Composition Bar Chart](#5-100-horizontal-stacked-composition-bar-chart)
- [6. Log-Y Spectral / Quantile Ribbon Curve](#6-log-y-spectral--quantile-ribbon-curve)
- [7. Horizontal Soft-Filled Control Bar with Mean ± 95% CI](#7-horizontal-soft-filled-control-bar-with-mean--95-ci)
- [Automated Layout and Collision Audit Protocol](#automated-layout-and-collision-audit-protocol)

---

## Archetype Selection Matrix

| Research Question | Archetype | Builder in `academic_plot_kit.py` |
|---|---|---|
| Sensitivity across hyperparameter `K` or tolerance + per-node contrast spread | **1. Multi-Panel Sensitivity + Node Strip** | `plot_multipanel_sensitivity()` |
| Paired before/after comparison on accuracy & error across cohorts | **2. Paired `y = x` Identity Scatter** | `plot_paired_identity_scatter()` |
| Zero- or near-zero-parameter performance jump across many baselines | **3. Log-Param Paired Jump Scatter** | `plot_param_performance_jump()` |
| Signed matrix of group-by-condition gains/losses with row/col averages | **4. Diverging Heatmap + Marginals** | `plot_diverging_heatmap()` |
| Proportional breakdown across cohorts or clusters with sample counts | **5. 100% Horizontal Stacked Bar** | `plot_stacked_composition()` |
| Frequency-domain power spectra or heavy-tailed distributions across groups | **6. Log-Y Quantile Curve** | `plot_spectral_quantile_curve()` |
| Ordered condition controls relative to a full-pipeline reference | **7. Horizontal CI Control Bar** | `plot_horizontal_ci_bars()` |

---

## 1. Multi-Panel Sensitivity Curve with 95% CI Band + Jittered Node Strip

- **Geometry**: Double-column `7.00 × 2.55 in` (1×2) or `7.00 × 2.00 in` (1×4 with square panels).
- **Panel (a) CI Curve**:
  - Layer order: `zorder=0` grid (`#E2E2E2`) → `zorder=1` shaded 95% CI band (`fill_between`, soft fill, `alpha=0.30–0.40`) → `zorder=1.5` dashed `y=0` reference line (`#666666`, `(0, (3.0, 2.2))`) → `zorder=2` capped errorbars (`elinewidth=0.85`, `capsize=2.0`, `alpha=0.78`) → `zorder=3` connecting lines (`linewidth=1.25`) with hollow white-filled markers (`markerfacecolor="#FFFFFF"`).
  - Top-centered frameless 3-column legend directly above panel (a).
- **Panel (b) Jittered Target-Node Strip + Mean ± CI**:
  - Deterministic uniform x-jitter (`rng = np.random.default_rng(seed + 1009 * i)`, width `±0.14`) so node scatter points are 100% reproducible across runs.
  - Soft semi-transparent node markers (`alpha=0.65`, crisp white edge `0.35 pt`) underneath a darker solid-filled `Mean ± 95% CI` errorbar (`zorder=4`).
  - Panel tags `(a)` and `(b)` placed inside top-left (`x=0.035, y=0.94`) in **bold** Times/Serif; ensure upper y-limit leaves comfortable headroom so `(a)`/`(b)` never touches a curve or whisker.

---

## 2. Paired `y = x` Identity Scatter (Multi-Cohort Square Panels)

- **Geometry**: Physically **square** panels (`set_box_aspect(1.0)` or exact equal physical inches in `add_axes`), equal `xlim == ylim`, identical major tick locators on both axes.
- **Visual Encoding**:
  - Dashed `y = x` identity diagonal (`#666666`, `(0, (2.6, 2.0))`, `zorder=1`).
  - Subtle corner annotation `y = x` at bottom-right (`x=0.95, y=0.05`, `#666666`).
  - Crisp summary callout directly beneath the top-left bold `(a)` / `(b)` tag (e.g., `15/16 improved`, `13/16 decreased`).
  - Disjoint 5-cohort color + shape map (`v, D, o, s, P`) with white edges (`0.35 pt`, `alpha=0.88`).
  - Single shared top-centered frameless 5-column legend spanning both square panels.

---

## 3. Log-Parameter vs. Performance Paired Jump Scatter

- **Geometry**: Exact single-column landscape (`3.3125 × 2.35 in` for AAAI, or `3.50 × 2.45 in` for IEEE) built directly at final print size so 9 pt text never shrinks.
- **Visual Encoding**:
  - Logarithmic x-axis (`Parameters (M, log)`) with clean fixed ticks (`0.5, 1, 5, 10, 50`) formatted via `f"{v:g}"` (`minorticks_off()`).
  - Each paired `(Base, +Ours)` method shares its exact `x` coordinate when `+Ours` is parameter-neutral, linked by a vertical dotted connector (`linestyle=(0, (1.4, 1.35))`, `linewidth=0.65`).
  - `Base`: light-tinted circle (`72%` blend toward white) with WCAG `>= 4.5:1` outline.
  - `+Ours`: same hue with dense vector diagonal hatching (`hatch="//////////"`) and matching outline.
  - **Structural negative control**: highlighted with an outer crimson ring (`#C51B29`, `linewidth=0.90`, extra diameter `+2.4 pt`) to visually call out the expected `Δ ≈ 0` boundary.
  - **Truncated y-axis mark**: diagonal double-slash breaks on the bottom-left spine whenever `ymin > 0`.
  - **Dual legend**: compact 2-row full-width frameless method color key above the axes + compact `Base` vs. `+Ours` circular-patch legend inside the top-left white space.

---

## 4. Diverging Blue–White–Crimson Heatmap with Marginals

- **Geometry**: Single or double column depending on column count; `aspect="auto"` with comfortable row height (`>= 0.24 in` per row) so inline signed values never crowd cell edges.
- **Visual Encoding**:
  - 5-stop diverging colormap `["#1F7AB2", "#D9EEF6", "#FFFFFF", "#F4D9DA", "#B2182B"]` with `TwoSlopeNorm(vmin=-vmax, vcenter=0.0, vmax=vmax)` strictly anchored at `0.0`.
  - Append a rightmost `Mean` (or `Total`) column and bottom `Mean` (or `Total`) row separated from the main matrix by crisp `#404040` / `#707070` divider lines (`linewidth=1.0`).
  - Separate logical row groups (e.g., cohorts or model families) with subtle `#AFAFAF` horizontal lines (`linewidth=0.65`).
  - Annotate every finite cell with signed values (`f"{val:+.1f}"`), dynamically switching text between `#FFFFFF` (when background luminance `L < 0.58`) and `#111111`.
  - Column labels placed at the top (`ax.xaxis.tick_top()`, `length=0`) paired with a compact horizontal colorbar underneath.

---

## 5. 100% Horizontal Stacked Composition Bar Chart

- **Geometry**: `5.6 – 7.0 in` wide × `2.6 – 3.4 in` tall depending on row count (typically 5–8 cohorts or clusters).
- **Visual Encoding**:
  - Horizontal bars summing to exactly `100%`, using the muted 5-cohort/5-class jewel palette with crisp `#FFFFFF` segment borders (`linewidth=0.8`).
  - Inline percentage text (`f"{pct:.0f}%"`) centered inside each segment **only when segment width >= 8.0%** (suppressing cramped labels automatically to prevent overlap), with luminance-adaptive white/black ink.
  - Right-aligned total sample counts (`n = 2,410`) positioned cleanly outside the right spine (`x = 101.8`, `clip_on=False`) with reserved right margin.
  - Top-centered frameless shared legend; remove y-tick marks (`length=0`), keep top/right spines subtle or clean full box `#404040`.

---

## 6. Log-Y Spectral / Quantile Ribbon Curve

- **Geometry**: `5.5 – 7.0 in` wide × `2.6 – 3.1 in` tall (single panel or 1×2 multi-channel comparison).
- **Visual Encoding**:
  - Logarithmic y-axis (`ax.set_yscale("log")`) with subtle major horizontal gridlines and clean frequency ticks (e.g., `0.5–30 Hz`).
  - Plot each cluster/group's **median** curve (`linewidth=1.35`) over a semi-transparent **35th–65th percentile** (or IQR) ribbon (`alpha=0.18–0.24`, `linewidth=0`) so 4–5 overlaid spectra stay visually separable without muddy fills.
  - Optional subtle vertical band dividers (e.g., canonical frequency band boundaries) in light dotted gray (`#C8C8C8`, `linewidth=0.65`) with quiet top-inside band tags (`#666666`, `7.5 pt`).
  - Top-centered frameless shared legend.

---

## 7. Horizontal Soft-Filled Control Bar with Mean ± 95% CI

- **Geometry**: Paired right-hand panel (`3.2–3.8 in` wide) or standalone single-column (`3.50 × 2.75 in`).
- **Visual Encoding**:
  - Soft-tinted horizontal bars (`height=0.60`, light fill + dark jewel `0.80 pt` outline) grouped semantically by color (e.g., single-stage controls in Steel Blue, full pipeline in Forest Sage, worst-case control in Crimson, baseline in Slate Gray).
  - Horizontal `Mean ± 95% CI` errorbars anchored at the bar end with hollow white-filled circle markers (`zorder=4`).
  - Vertical dashed reference line at the primary reference condition (`#418556`, `(0, (3.0, 2.2))`).
  - Exact numeric value printed just right of the upper CI cap (`hi + offset`), reserving sufficient `xlim` margin and extra top `ylim` headroom (`len(rows) + 0.45`) so the bold top-left `(b)` tag never touches the top bar.

---

## Automated Layout and Collision Audit Protocol

Every plotting script **must** run `audit_figure(fig)` from [academic_plot_kit.py](../scripts/academic_plot_kit.py) after `fig.canvas.draw()`:

1. **Canvas Boundary Check**: confirm all visible axis labels, ticks, legends, and annotations stay strictly inside `fig.bbox` (1 px tolerance).
2. **Text & Legend Collision Check**: compute display-coordinate bounding boxes for all visible text annotations and legends; flag any pairwise overlap exceeding a strict pixel margin.
3. **Square Panel Geometry Check** (optional `require_square=True`): verify `|width_in - height_in| <= 0.02 in` for every data panel in square-panel archetypes.
4. **Minimum Font Size Check** (optional `min_fontsize=7.0`): catch illegible micro-text before export.
5. **WCAG Outline Contrast Check**: verify `contrast_ratio(hex_color, "#FFFFFF") >= 4.5` for categorical scatter palettes.

Never silence an audit warning—adjust margins, y-headroom, legend columns, or label placement until `audit_figure(fig)` returns `[]`, then visually inspect the rendered PNG.
