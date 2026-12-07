# Palettes and Typography System

## Contents

- [Core Canvas and Structural Neutrals](#core-canvas-and-structural-neutrals)
- [Primary Jewel and Morandi Diagnostic System](#primary-jewel-and-morandi-diagnostic-system)
- [Five-Cohort Dataset Palette and Disjoint Shape Map](#five-cohort-dataset-palette-and-disjoint-shape-map)
- [Thirteen-Method WCAG >= 4.5:1 Categorical Palette](#thirteen-method-wcag--451-categorical-palette)
- [Diverging Heatmap and Pastel Diagram Palettes](#diverging-heatmap-and-pastel-diagram-palettes)
- [LaTeX Table Semantic Colors](#latex-table-semantic-colors)
- [Serif Typography and Anti-Clutter Rules](#serif-typography-and-anti-clutter-rules)
- [Venue Column Widths and Vector Export Settings](#venue-column-widths-and-vector-export-settings)

---

## Core Canvas and Structural Neutrals

Never use saturated neon primaries (`#FF0000`, `#00FF00`, `#0000FF`), tinted grey plot backgrounds, or heavy black spines. Anchor every figure to pure white paper with quiet structural neutrals:

| Token | Hex | Usage |
|---|---|---|
| `bg` / `paper` | `#FFFFFF` | Pure figure and axes background (mandatory for print & PDF merging) |
| `ink` | `#000000` | Primary typography ink (`#111111` acceptable in dense single-column plots; never used as a chromatic series except bold aggregate `Mean`) |
| `spine` | `#404040` | Crisp `0.75 pt` axes frame (`#707070` or `#9A9A9A` for ultra-light secondary frames) |
| `grid` | `#E2E2E2` | Subtle `0.55 pt` major gridlines drawn strictly behind data (`ax.set_axisbelow(True)`) |
| `zero` | `#666666` | Dashed baseline reference (`y = 0`, `y = x`), `0.75–0.85 pt`, dash pattern `(0, (3.0, 2.2))` or `(0, (2.6, 2.0))` |
| `neutral_bar` | `#6E6E6E` / `#E6E6E6` | Baseline dark edge / soft fill for control bars and legend placeholders |

---

## Primary Jewel and Morandi Diagnostic System

Pixel-calibrated muted jewel palette for multi-series diagnostic curves, confidence ribbons, jittered strip plots, and horizontal control bars:

| Semantic Role | Line / Edge | Soft Band / Fill | Dark Mean Accent | Soft Node Scatter |
|---|---|---|---|---|
| **Primary / Within (Steel-Cyan)** | `#0D7DBA` | `#B3E8FB` | `#0068A8` | `#6DA7CC` |
| **Contrast / Cross (Terracotta-Amber)** | `#BE5A08` | `#FFCF9F` | `#A94700` | `#C88E63` |
| **Aggregate / Profile (Twilight-Violet)** | `#A24AE5` | `#D9B1F6` | `#6F3AA8` | `#A789C6` |
| **Alert / Negative / Worst (Crimson)** | `#B2182B` | `#F3D3D8` | `#B2182B` | `#C51B29` (boundary ring) |
| **Target / Positive (Forest-Sage)** | `#418556` | `#D9ECDF` | `#27743E` | `#6BA37A` |
| **Online / Secondary (Deep Teal)** | `#2B7A88` | `#D6ECEF` | `#006D77` | `#5E9EA8` |

Recommended CI ribbon opacity:
- Line-chart CI band (`fill_between`): `alpha = 0.30–0.40` (with zero border `linewidth = 0.0`, `zorder = 1`).
- Capped CI errorbar overlay: `ecolor = line_color`, `elinewidth = 0.75–0.90`, `capsize = 1.5–2.2`, `alpha = 0.78`, `zorder = 2`.
- Line marker: hollow white center (`markerfacecolor = "#FFFFFF"`, `markeredgecolor = line_color`, `markeredgewidth = 0.95–1.05`) so errorbars and curve intersections remain crisp.

---

## Five-Cohort Dataset Palette and Disjoint Shape Map

For cross-dataset or multi-cohort benchmarks (up to 5 cohorts), pair muted jewel colors with distinct geometric markers so every cohort survives grayscale printing and color-vision deficiency:

| Slot | Color Name | Line / Marker Hex | Soft Bar Fill | Standard Marker | Disjoint Marker (Panels c/d) |
|---|---|---|---|---|---|
| Cohort 1 | Steel Blue | `#1F7AB2` | `#D9ECF7` | `o` (circle) | `v` (down triangle) |
| Cohort 2 | Burnt Ochre | `#B35D1F` | `#F3DFCF` | `s` (square) | `D` (diamond) |
| Cohort 3 | Forest Sage | `#418556` | `#D9ECDF` | `^` (up triangle) | `o` (circle) |
| Cohort 4 | Berry Magenta | `#AB3579` | `#F3D6E6` | `D` (diamond) | `s` (square) |
| Cohort 5 | Amethyst Purple | `#8052B2` | `#E6DCF2` | `v` (down triangle) | `P` (filled plus) |

### Anti-Collision Semantic Encoding Rule

When panels `(a)` and `(b)` of a multi-panel figure already assign `o / s / D` to effect contrasts (e.g., Within / Cross / Aggregate), panels `(c)` and `(d)` **must** adopt the disjoint shape assignment (`v / D / o / s / P`) for dataset cohorts so no `(color, shape)` pair ever acquires two conflicting meanings within the same figure.

---

## Thirteen-Method WCAG >= 4.5:1 Categorical Palette

When plotting 6–13 distinct methods (such as parameter-count vs. score paired scatter plots), every marker outline must exceed **WCAG 2.1 contrast ratio >= 4.5:1** against `#FFFFFF` paper so small markers remain razor-sharp:

| Index | Hex | Name | Contrast vs. `#FFFFFF` |
|---|---|---|---|
| 01 | `#0068A8` | Deep Steel Blue | 5.88 : 1 |
| 02 | `#A94700` | Burnt Sienna | 5.79 : 1 |
| 03 | `#27743E` | Deep Forest Green | 5.71 : 1 |
| 04 | `#6F3AA8` | Royal Plum | 7.21 : 1 |
| 05 | `#B2182B` | Crimson Burgundy | 6.53 : 1 |
| 06 | `#006D77` | Deep Petrol Teal | 5.98 : 1 |
| 07 | `#A01966` | Deep Mulberry | 7.36 : 1 |
| 08 | `#765B00` | Dark Olive Gold | 6.22 : 1 |
| 09 | `#2F5597` | Academic Cobalt | 7.45 : 1 |
| 10 | `#8C6D31` | Antique Bronze | 4.86 : 1 |
| 11 | `#5C3D1F` | Espresso Umber | 9.57 : 1 |
| 12 | `#495057` | Slate Charcoal | 8.13 : 1 |
| 13 | `#003F5C` | Midnight Navy | 11.15 : 1 |

For Base vs. `+Ours` paired markers:
- Blend fill `72%` toward `#FFFFFF` (`LIGHT_FILL_MIX = 0.72`) for the Base circle.
- Overlay fine diagonal hatching (`hatch = "//////////"`, `hatch.linewidth = 0.55`)—or solid fill when marker size is `< 5 pt`—for `+Ours`.
- Flag out-of-scope or structural negative controls with an outer crimson ring (`#C51B29`, `linewidth = 0.90 pt`, diameter `+2.4 pt`).

---

## Diverging Heatmap and Pastel Diagram Palettes

### Diverging Heatmap (Blue–White–Crimson, Centered at 0)

Construct with `LinearSegmentedColormap.from_list` and `TwoSlopeNorm(vmin=-vmax, vcenter=0.0, vmax=vmax)`:

```python
DIVERGING_STOPS = ["#1F7AB2", "#D9EEF6", "#FFFFFF", "#F4D9DA", "#B2182B"]
```

Choose cell text color dynamically by relative luminance of the mapped RGBA cell fill:
- `L = 0.2126 * R + 0.7152 * G + 0.0722 * B`
- Use `#FFFFFF` when `L < 0.58`; otherwise `#111111`.

### Pastel Schematic Module Palette (<= 4 Semantic Colors per Figure)

| Module Role | Soft Fill | Crisp Border (`0.85–1.0 pt`) |
|---|---|---|
| Input / Primary Flow (Soft Sky) | `#EBF4FA` | `#1F7AB2` |
| Positive / Calibration / Output (Soft Mint) | `#E7F4EC` | `#418556` |
| Prototype / Latent Structure (Soft Lavender) | `#EFE4F7` | `#8052B2` |
| Alternate Branch / Caution (Soft Apricot) | `#FBF0E4` | `#B35D1F` |
| Neutral Frame / Shared Backbone (Soft Slate) | `#F5F5F7` | `#6E6E6E` |

---

## LaTeX Table Semantic Colors

Define these three exact macros in the LaTeX preamble:

```latex
\definecolor{MethodRowTint}{RGB}{236,245,252} % #ECF5FC (proposed method row)
\definecolor{GainGreen}{RGB}{0,100,80}        % #006450 (positive delta, checkmark, dagger)
\definecolor{LossRed}{RGB}{155,28,28}         % #9B1C1C (negative delta)
```

---

## Serif Typography and Anti-Clutter Rules

1. **Font family**: `["Times New Roman", "Nimbus Roman", "STIXGeneral", "DejaVu Serif"]` with `mathtext.fontset = "stix"` and `axes.unicode_minus = False`.
2. **Weight hierarchy**:
   - `font.weight = "normal"`, `axes.labelweight = "normal"`, `axes.titleweight = "normal"` everywhere on axes, ticks, and legends.
   - `fontweight = "bold"` reserved strictly for inner top-left panel tags `(a)`, `(b)`, `(c)`, `(d)` (e.g. `ax.text(0.035, 0.94, "(a)", transform=ax.transAxes, fontweight="bold")`) or bold subcaption markers `$\mathbf{(a)}$`.
3. **Top-centered frameless legends**: `frameon=False`, `loc="lower center"`, `bbox_to_anchor=(0.50, 1.02)`, `borderaxespad=0.0`, tight `handletextpad=0.25–0.35`, and `columnspacing=0.60–0.95`.
4. **No redundant titles**: omit verbose `ax.set_title(...)` when the LaTeX caption and axis labels already state the metric; keep figures dense and clean.
5. **Explicit axis truncation**: whenever a performance axis starts above `0` (e.g., `50%–75%`), add a small diagonal double-slash truncation mark on the lower-left spine so the axis origin never misleads reviewers.

---

## Venue Column Widths and Vector Export Settings

| Venue Layout | Target Width (in) | Typical Height (in) | Nominal Font Size |
|---|---|---|---|
| Single-column (AAAI / NeurIPS) | `3.3125` | `2.20 – 2.55` | `8.2 – 9.0 pt` |
| Single-column (IEEE Transactions) | `3.50` | `2.30 – 2.65` | `8.2 – 9.0 pt` |
| Double-column 1×2 (Full width) | `7.00 – 7.16` | `2.45 – 2.85` | `8.2 – 9.0 pt` |
| Double-column 1×4 (Square panels) | `7.00 – 7.16` | `1.95 – 2.15` | `7.4 – 8.8 pt` |
| Double-column 2×2 (Square panels) | `7.00 – 7.16` | `4.40 – 4.90` | `8.0 – 9.0 pt` |

Mandatory Matplotlib export rcParams:

```python
{
    "pdf.fonttype": 42,      # TrueType embedding (editable, never Type 3 bitmaps)
    "ps.fonttype": 42,
    "svg.fonttype": "none",  # Editable text (switch to "path" only for font-locked SVG)
    "savefig.facecolor": "#FFFFFF",
    "savefig.edgecolor": "none",
}
```

Always save **both** a vector master (`.pdf`, plus optional `.svg`) and a `600 DPI` raster `.png` (`1200 DPI` optional for final camera-ready journal figures), plus an optional luminance grayscale check (`image.convert("L")`) to verify monochrome print readability.
