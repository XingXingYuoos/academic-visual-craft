# Publication LaTeX Tables Specification

## Contents

- [Core Booktabs Rules](#core-booktabs-rules)
- [Required Preamble Packages and Macros](#required-preamble-packages-and-macros)
- [Table I: Main Benchmark Comparison (CI Mode)](#table-i-main-benchmark-comparison-ci-mode)
- [Table II: Plug-and-Play Compatibility Verification](#table-ii-plug-and-play-compatibility-verification)
- [Table III: Progressive Component Ablation Matrix](#table-iii-progressive-component-ablation-matrix)
- [Script-Generation Integrity Rule](#script-generation-integrity-rule)
- [Pre-Submission Table Checklist](#pre-submission-table-checklist)

---

## Core Booktabs Rules

1. **Zero vertical rules (`|`)**: never use `|` in any column specifier. Separate columns with clean horizontal spacing and trimmed `\cmidrule(lr){a-b}` rules.
2. **Strict three-rule spine**: `\toprule`, `\midrule` (between major conceptual sections), and `\bottomrule` from the `booktabs` package.
3. **Italic group headers**: partition model classes or protocol boundaries with full-width left-aligned italic headers (`\multicolumn{N}{@{}l@{}}{\textit{...}} \\ \addlinespace[2pt]`).
4. **Light-blue visual pairing**: highlight proposed method rows or `+ Method` rows with `\rowcolor{MethodRowTint}` (`RGB 236,245,252`, `#ECF5FC`).
5. **Bold typography discipline**:
   - Bold the entire `Average` column (`>{\centering\arraybackslash\bfseries}X` or explicit `\textbf{...}` on mean values).
   - Bold the best value in each fold/metric column of **Table I** and the best `Avg.` row in **Table III**.
6. **Two-decimal precision**: report percentage metrics to 2 decimal places (`74.20`, `± 0.68`, `+4.12`).

---

## Required Preamble Packages and Macros

Copy this minimal, journal-safe preamble block (compatible with `IEEEtran`, `aaai`, `article`, and `standalone`):

```latex
\usepackage{amsmath,amssymb}
\usepackage{array}
\usepackage{booktabs}
\usepackage{multirow}
\usepackage{tabularx}
\usepackage{xcolor}
\usepackage{colortbl}
\usepackage{pifont}

% Verified muted academic table colors
\definecolor{MethodRowTint}{RGB}{236,245,252} % #ECF5FC
\definecolor{GainGreen}{RGB}{0,100,80}        % #006450
\definecolor{LossRed}{RGB}{155,28,28}         % #9B1C1C

% Row highlight shortcut
\newcommand{\methodrow}{\rowcolor{MethodRowTint}}

% Journal CI-mode significance dagger (paired bootstrap 95% CI strictly > 0, p < 0.05)
\newcommand{\sigdag}{\textsuperscript{\textcolor{GainGreen}{\dag}}}

% Compact conference-mode inline colored delta helpers
\newcommand{\pgup}[1]{\nobreak\hspace{0.15em}\textcolor{GainGreen}{\mbox{(#1)}}}
\newcommand{\pgdown}[1]{\nobreak\hspace{0.15em}\textcolor{LossRed}{\mbox{(#1)}}}

% Ablation matrix checkmark / cross symbols
\newcommand{\abyes}{\textcolor{GainGreen}{\ding{51}}}
\newcommand{\abno}{\textcolor{black!65}{\ding{55}}}
```

---

## Table I: Main Benchmark Comparison (CI Mode)

**Purpose**: Direct, apples-to-apples comparison of your final headline method (including distinct inference-budget variants such as `Online` vs. `Full-Context`) against all external competitive baselines.

- **Layout**: Double-column `table*` using `tabularx{\textwidth}` with `@{}` outer trim.
- **Columns**: `Method | Fold I (Target A) | ... | Fold V (Target E) | Average`.
- **Cell format (Primary Journal Standard)**: `XX.XX \pm X.XX` (mean ± 95% subject-level bootstrap CI half-width, e.g. `74.18 $\pm$ 0.72`). Do **not** crowd CI cells with red/green parenthesized deltas.
- **Grouping**: Divide external baselines into clear italic protocol regimes (e.g., *Standard Backbones (No Explicit DG)*, *Explicit Domain Generalization Methods*, *Test-Time Spectral Calibration Baselines*, *Proposed Method*).
- **Fairness rule**: Always compare against the strongest fair implementation of each external baseline under identical splits, preprocessing, and target-access protocols; state protocol boundaries explicitly in the caption.
- **Highlighting**: Bold the top score in each fold column and the `Average` column; apply `\rowcolor{MethodRowTint}` exclusively to the proposed method's rows.

---

## Table II: Plug-and-Play Compatibility Verification

**Purpose**: Demonstrate that your lightweight paradigm transfers orthogonally across heterogeneous external backbones and external domain-generalization algorithms.

> **Architectural Separation Rule**: Never mix your own headline model from Table I into Table II for horizontal ranking. Table II exclusively evaluates **paired before-vs.-after gains** on external methods (`Base` vs. `\quad + Method-Cal` / `\quad + Method-Env`).

### Variant A — Journal CI + Green Dagger Mode (Recommended Default)

- Every cell across all folds and `Average` reports `XX.XX $\pm$ X.XX`.
- Each `\quad + Ours-*` row receives `\rowcolor{MethodRowTint}`.
- Whenever the paired subject-level bootstrap 95% CI for `(+Ours − Base)` lies strictly above `0` ($p < 0.05$), append a deep-green dagger `\sigdag` (`\textsuperscript{\textcolor{GainGreen}{\dag}}`) to the cell.
- Bold the primary mean value in the `Average` column (keep the `± CI` part regular or compact so columns remain uncluttered).

### Variant B — Compact Conference Inline-Delta Mode (Optional)

When page limits or single-run conference tables omit per-fold CIs and readers need instant delta visibility:

- Report `XX.XX\,\pgup{+X.XX}` (in `GainGreen` `#006450`) for positive gains and `XX.XX\,\pgdown{-X.XX}` (in `LossRed` `#9B1C1C`) for degradations inside `\mbox{...}` so a cell never breaks across lines.
- Still keep zero vertical rules, italic family headers, `\addlinespace[1.5pt]` between method pairs, and `\rowcolor{MethodRowTint}` on `+ Ours` rows.

---

## Table III: Progressive Component Ablation Matrix

**Purpose**: Isolate each design factor along a monotonic conceptual staircase where consecutive rows change **one variable at a time** (plus optional structural negative controls or contraction checks).

- **Layout**: Single-column `table` using `tabularx{\columnwidth}{@{}l*{5}{>{\centering\arraybackslash}X}r@{}}` with compact `\tabcolsep` (`3.0pt`). Prefer `tabularx` over `tabular*` with `\extracolsep{\fill}` whenever `\rowcolor` tinting is applied so shaded rows span continuously without vertical white gaps.
- **Columns**: `Configuration | F1 | F2 | F3 | F4 | F5 | Avg.` (e.g. `B | G | D | P | M` for Batch / Global / Dataset / Profile / Matched selection).
- **Markers**: Use `\abyes` (`✓` in `#006450`) and `\abno` (`✗` in `black!65`)—never raw ASCII `Y/N` or `1/0`.
- **Highlighting**: Bold the best `Avg.` cell (and optionally tint the final selected configuration row with `\rowcolor{MethodRowTint}`).

---

## Script-Generation Integrity Rule

**Manual transcription of experimental tables is forbidden.** Every number in a submitted `.tex` table must flow programmatically from archived evaluation outputs (`summary.json`, per-subject `.npz` confusion matrices, or audited `.csv` tables):

1. Keep raw metrics in structured JSON/CSV files.
2. Call `build_main_benchmark_table()`, `build_plug_and_play_table()`, and `build_ablation_matrix_table()` from [latex_table_builder.py](../scripts/latex_table_builder.py).
3. Commit the generated `.tex` fragments (or regenerate them in CI) and verify compilation via `pdflatex` with zero overfull `\hbox` errors.
4. For appendix tables reporting parameter counts alongside `estimate ± 95% CI`, format parameter counts with exact comma separators (e.g. `2,642,438`) directly from model parameter sums.

---

## Pre-Submission Table Checklist

- [ ] Zero vertical lines (`|`) anywhere in the tabular environment.
- [ ] Every acronym in headers (`LODO`, `TD`, `CI`, `B/G/D/P/M`) is expanded in the caption.
- [ ] Caption explicitly defines the statistical uncertainty (`mean ± 95% bootstrap CI half-width`) and significance marker (`\dag`: paired 95% CI strictly `> 0`, $p < 0.05$).
- [ ] Table I (headline benchmark) and Table II (external plug-and-play pairing) are cleanly separated.
- [ ] Compiled with `pdflatex` and visually inspected as PNG to confirm balanced margins, crisp tint alignment, and zero line wraps inside numeric cells.
