#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Academic Visual Craft — Programmatic Booktabs LaTeX Table Builder.

Pure Python standard-library module that generates zero-vline publication LaTeX
tables directly from structured evaluation dictionaries or JSON files so numbers
are never hand-transcribed.

Supported schemas:
1. Main Benchmark Comparison (Table I, CI mode: ``XX.XX ± X.XX``)
2. Plug-and-Play Compatibility Verification (Table II: Journal CI + green dagger
   mode OR Compact Conference inline colored delta mode)
3. Progressive Component Ablation Matrix (Table III: ``✓`` / ``✗`` factor matrix)
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any, Mapping, Sequence


LATEX_PREAMBLE_MACROS = r"""% Academic Visual Craft — Booktabs Table Macros
\definecolor{MethodRowTint}{RGB}{236,245,252} % #ECF5FC
\definecolor{GainGreen}{RGB}{0,100,80}        % #006450
\definecolor{LossRed}{RGB}{155,28,28}         % #9B1C1C

\newcommand{\methodrow}{\rowcolor{MethodRowTint}}
\newcommand{\sigdag}{\textsuperscript{\textcolor{GainGreen}{\dag}}}
\newcommand{\pgup}[1]{\nobreak\hspace{0.15em}\textcolor{GainGreen}{\mbox{(#1)}}}
\newcommand{\pgdown}[1]{\nobreak\hspace{0.15em}\textcolor{LossRed}{\mbox{(#1)}}}
\newcommand{\abyes}{\textcolor{GainGreen}{\ding{51}}}
\newcommand{\abno}{\textcolor{black!65}{\ding{55}}}
"""


def _fmt_ci(mean: float, ci: float | None, *, bold_mean: bool = False, sig: bool = False, decimals: int = 2) -> str:
    m_str = f"{mean:.{decimals}f}"
    if bold_mean:
        m_str = rf"\textbf{{{m_str}}}"
    if ci is None:
        cell = m_str
    else:
        c_str = f"{ci:.{decimals}f}"
        cell = rf"{m_str}\,$\pm$\,{c_str}"
    if sig:
        cell = rf"{cell}\sigdag"
    return rf"\mbox{{{cell}}}"


def _fmt_delta(value: float, delta: float | None, *, bold_mean: bool = False, decimals: int = 2) -> str:
    v_str = f"{value:.{decimals}f}"
    if bold_mean:
        v_str = rf"\textbf{{{v_str}}}"
    if delta is None:
        return v_str
    sign = "+" if delta >= 0 else ""
    macro = r"\pgup" if delta >= 0 else r"\pgdown"
    return rf"\mbox{{{v_str}\,{macro}{{{sign}{delta:.{decimals}f}}}}}"


def _build_cmidrules(num_cols: int) -> list[str]:
    rules = [r"\cmidrule(r){1-1}"]
    for col in range(2, num_cols):
        rules.append(rf"\cmidrule(lr){{{col}-{col}}}")
    rules.append(rf"\cmidrule(l){{{num_cols}-{num_cols}}}")
    return rules


def build_main_benchmark_table(
    *,
    folds: Sequence[tuple[str, str]],
    groups: Sequence[Mapping[str, Any]],
    caption: str,
    label: str = "tab:main_benchmark",
    decimals: int = 2,
    double_column: bool = True,
    font_size_cmd: str = r"\footnotesize",
) -> str:
    """Build Table I (Main Benchmark Comparison in CI Mode).

    Each item in ``groups`` is a dict:
        {
            "header": "Standard Backbones (No Explicit DG)",
            "rows": [
                {
                    "method": "Backbone-A (2023)",
                    "means": [71.2, 68.4, ...],
                    "cis": [0.75, 0.82, ...],     # optional
                    "avg_mean": 70.10,            # optional (auto-computed if omitted)
                    "avg_ci": 0.45,               # optional
                    "highlight": False,
                },
            ]
        }
    """
    n_folds = len(folds)
    if n_folds == 0:
        raise ValueError("folds must contain at least one fold column")
    total_cols = n_folds + 2

    # Compute per-column maxima across all rows for automatic bolding
    col_max = [float("-inf")] * (n_folds + 1)
    for grp in groups:
        for row in grp["rows"]:
            means = [float(v) for v in row["means"]]
            if len(means) != n_folds:
                raise ValueError(f"Row {row['method']!r} expected {n_folds} folds, got {len(means)}")
            avg_m = float(row.get("avg_mean", sum(means) / n_folds))
            for idx, val in enumerate(means):
                col_max[idx] = max(col_max[idx], val)
            col_max[n_folds] = max(col_max[n_folds], avg_m)

    env = "table*" if double_column else "table"
    lines: list[str] = [
        rf"\begin{{{env}}}[t]",
        r"\centering",
        r"\begingroup",
        font_size_cmd,
        r"\setlength{\tabcolsep}{3.0pt}",
        rf"\begin{{tabularx}}{{\textwidth}}{{@{{}}l*{{{n_folds}}}{{>{{\centering\arraybackslash}}X}}>{{\centering\arraybackslash}}X@{{}}}}",
        r"\toprule",
    ]

    top_headers = [r"\multirow{2}{*}{\textbf{Method}}"]
    sub_headers = [""]
    for top_lbl, sub_lbl in folds:
        top_headers.append(rf"\textbf{{{top_lbl}}}")
        sub_headers.append(rf"\textbf{{{sub_lbl}}}")
    top_headers.append(r"\multirow{2}{*}{\textbf{Average}}")
    sub_headers.append("")

    lines.append(" & ".join(top_headers) + r" \\")
    lines.append(" & ".join(sub_headers) + r" \\")
    lines.extend(_build_cmidrules(total_cols))

    for g_idx, grp in enumerate(groups):
        if g_idx > 0:
            lines.append(r"\midrule")
        lines.append(rf"\multicolumn{{{total_cols}}}{{@{{}}l@{{}}}}{{\textit{{{grp['header']}}}}} \\")
        lines.append(r"\addlinespace[2pt]")

        for row in grp["rows"]:
            means = [float(v) for v in row["means"]]
            cis = row.get("cis")
            avg_m = float(row.get("avg_mean", sum(means) / n_folds))
            avg_ci = row.get("avg_ci")
            is_hi = bool(row.get("highlight", False))

            if is_hi:
                lines.append(r"\methodrow")

            cells = [str(row["method"])]
            for i, val in enumerate(means):
                ci_val = None if cis is None else float(cis[i])
                is_best = abs(val - col_max[i]) <= 1e-9
                cells.append(_fmt_ci(val, ci_val, bold_mean=is_best, decimals=decimals))

            cells.append(_fmt_ci(avg_m, None if avg_ci is None else float(avg_ci), bold_mean=True, decimals=decimals))
            lines.append(" & ".join(cells) + r" \\")

    lines.extend(
        [
            r"\bottomrule",
            r"\end{tabularx}",
            r"\endgroup",
            rf"\caption{{{caption}}}",
            rf"\label{{{label}}}",
            rf"\end{{{env}}}",
        ]
    )
    return "\n".join(lines) + "\n"


def build_plug_and_play_table(
    *,
    folds: Sequence[tuple[str, str]],
    groups: Sequence[Mapping[str, Any]],
    caption: str,
    label: str = "tab:plug_and_play",
    mode: str = "ci_dagger",
    decimals: int = 2,
    double_column: bool = True,
    font_size_cmd: str = r"\footnotesize",
) -> str:
    r"""Build Table II (External Plug-and-Play Compatibility Verification).

    ``mode``:
        - ``"ci_dagger"``: Journal standard ``XX.XX ± X.XX`` with green ``\sigdag``
          on paired cells where bootstrap 95% CI is strictly ``> 0``.
        - ``"inline_delta"``: Compact conference variant ``XX.XX (+Y.YY)`` using
          ``\pgup`` / ``\pgdown`` inline colored parentheses.

    Each group contains paired ``pairs`` dicts:
        {
            "base_name": "External-Net (2023)",
            "ours_name": "+ Ours-Cal",
            "base_means": [...],
            "base_cis": [...],          # used in ci_dagger mode
            "ours_means": [...],
            "ours_cis": [...],          # used in ci_dagger mode
            "sig_flags": [True, ...],   # optional per-fold booleans (ci_dagger)
            "avg_sig": True,            # optional average boolean (ci_dagger)
        }
    """
    if mode not in {"ci_dagger", "inline_delta"}:
        raise ValueError(f"Unsupported mode {mode!r}; expected 'ci_dagger' or 'inline_delta'")

    n_folds = len(folds)
    if n_folds == 0:
        raise ValueError("folds must contain at least one fold column")
    total_cols = n_folds + 2

    env = "table*" if double_column else "table"
    lines: list[str] = [
        rf"\begin{{{env}}}[t]",
        r"\centering",
        r"\begingroup",
        font_size_cmd,
        r"\setlength{\tabcolsep}{2.6pt}",
        rf"\begin{{tabularx}}{{\textwidth}}{{@{{}}l*{{{n_folds}}}{{>{{\centering\arraybackslash}}X}}>{{\centering\arraybackslash}}X@{{}}}}",
        r"\toprule",
    ]

    top_headers = [r"\multirow{2}{*}{\textbf{Method}}"]
    sub_headers = [""]
    for top_lbl, sub_lbl in folds:
        top_headers.append(rf"\textbf{{{top_lbl}}}")
        sub_headers.append(rf"\textbf{{{sub_lbl}}}")
    top_headers.append(r"\multirow{2}{*}{\textbf{Average}}")
    sub_headers.append("")

    lines.append(" & ".join(top_headers) + r" \\")
    lines.append(" & ".join(sub_headers) + r" \\")
    lines.extend(_build_cmidrules(total_cols))

    for g_idx, grp in enumerate(groups):
        if g_idx > 0:
            lines.append(r"\midrule")
        lines.append(rf"\multicolumn{{{total_cols}}}{{@{{}}l@{{}}}}{{\textit{{{grp['header']}}}}} \\")
        lines.append(r"\addlinespace[2pt]")

        pairs = grp["pairs"]
        for p_idx, pair in enumerate(pairs):
            if p_idx > 0:
                lines.append(r"\addlinespace[1.5pt]")

            b_means = [float(v) for v in pair["base_means"]]
            o_means = [float(v) for v in pair["ours_means"]]
            if len(b_means) != n_folds or len(o_means) != n_folds:
                raise ValueError(f"Pair {pair['base_name']!r} fold length mismatch")

            b_avg = float(pair.get("base_avg", sum(b_means) / n_folds))
            o_avg = float(pair.get("ours_avg", sum(o_means) / n_folds))

            if mode == "ci_dagger":
                b_cis = pair.get("base_cis")
                o_cis = pair.get("ours_cis")
                b_avg_ci = pair.get("base_avg_ci")
                o_avg_ci = pair.get("ours_avg_ci")
                sig_flags = pair.get("sig_flags", [False] * n_folds)
                avg_sig = bool(pair.get("avg_sig", False))

                base_cells = [str(pair["base_name"])]
                for i, val in enumerate(b_means):
                    ci_val = None if b_cis is None else float(b_cis[i])
                    base_cells.append(_fmt_ci(val, ci_val, bold_mean=False, decimals=decimals))
                base_cells.append(
                    _fmt_ci(b_avg, None if b_avg_ci is None else float(b_avg_ci), bold_mean=True, decimals=decimals)
                )
                lines.append(" & ".join(base_cells) + r" \\")

                lines.append(r"\methodrow")
                ours_cells = [rf"\quad {pair['ours_name']}"]
                for i, val in enumerate(o_means):
                    ci_val = None if o_cis is None else float(o_cis[i])
                    ours_cells.append(
                        _fmt_ci(val, ci_val, bold_mean=False, sig=bool(sig_flags[i]), decimals=decimals)
                    )
                ours_cells.append(
                    _fmt_ci(
                        o_avg,
                        None if o_avg_ci is None else float(o_avg_ci),
                        bold_mean=True,
                        sig=avg_sig,
                        decimals=decimals,
                    )
                )
                lines.append(" & ".join(ours_cells) + r" \\")
            else:
                base_cells = [str(pair["base_name"])]
                base_cells.extend(f"{v:.{decimals}f}" for v in b_means)
                base_cells.append(rf"\textbf{{{b_avg:.{decimals}f}}}")
                lines.append(" & ".join(base_cells) + r" \\")

                lines.append(r"\methodrow")
                ours_cells = [rf"\quad {pair['ours_name']}"]
                for bv, ov in zip(b_means, o_means):
                    ours_cells.append(_fmt_delta(ov, ov - bv, bold_mean=False, decimals=decimals))
                ours_cells.append(_fmt_delta(o_avg, o_avg - b_avg, bold_mean=True, decimals=decimals))
                lines.append(" & ".join(ours_cells) + r" \\")

    lines.extend(
        [
            r"\bottomrule",
            r"\end{tabularx}",
            r"\endgroup",
            rf"\caption{{{caption}}}",
            rf"\label{{{label}}}",
            rf"\end{{{env}}}",
        ]
    )
    return "\n".join(lines) + "\n"


def build_ablation_matrix_table(
    *,
    factor_headers: Sequence[str],
    rows: Sequence[Mapping[str, Any]],
    caption: str,
    label: str = "tab:ablation_matrix",
    metric_header: str = "Avg.",
    decimals: int = 2,
    width_cmd: str = r"\columnwidth",
) -> str:
    """Build Table III (Progressive ✓/✗ Component Ablation Matrix).

    Each item in ``rows``:
        {
            "config": "Proposed Soft Prototype",
            "flags": [False, False, False, True, True],
            "score": 74.18,
            "ci": 0.42,           # optional
            "highlight": True,    # optional tint row
        }
    """
    n_factors = len(factor_headers)
    if n_factors == 0:
        raise ValueError("factor_headers cannot be empty")
    best_score = max(float(r["score"]) for r in rows)

    col_spec = "@{}l" + ("*{" + str(n_factors) + "}{>{\\centering\\arraybackslash}X}") + "r@{}"
    lines: list[str] = [
        r"\begin{table}[t]",
        r"\centering",
        r"\footnotesize",
        r"\setlength{\tabcolsep}{3.0pt}",
        rf"\begin{{tabularx}}{{{width_cmd}}}{{{col_spec}}}",
        r"\toprule",
        " & ".join([r"\textbf{Configuration}", *[rf"\textbf{{{h}}}" for h in factor_headers], rf"\textbf{{{metric_header}}}"]) + r" \\",
        r"\midrule",
    ]

    for row in rows:
        flags = list(row["flags"])
        if len(flags) != n_factors:
            raise ValueError(f"Row {row['config']!r} expected {n_factors} flags, got {len(flags)}")
        score = float(row["score"])
        ci = row.get("ci")
        is_best = abs(score - best_score) <= 1e-9
        if row.get("highlight", False):
            lines.append(r"\methodrow")
        symbols = [r"\abyes" if bool(f) else r"\abno" for f in flags]
        score_cell = _fmt_ci(score, None if ci is None else float(ci), bold_mean=is_best, decimals=decimals)
        lines.append(" & ".join([str(row["config"]), *symbols, score_cell]) + r" \\")

    lines.extend(
        [
            r"\bottomrule",
            r"\end{tabularx}",
            rf"\caption{{{caption}}}",
            rf"\label{{{label}}}",
            r"\end{table}",
        ]
    )
    return "\n".join(lines) + "\n"


def validate_latex_table(tex: str) -> list[str]:
    """Run structural checks enforcing zero vertical rules and valid booktabs syntax."""
    issues: list[str] = []

    # Check column specs for vertical bars
    for match in re.finditer(r"\\begin\{tabular[x*]?\}(?:\{[^}]*\})?\{([^}]+)\}", tex):
        spec = match.group(1)
        if "|" in spec:
            issues.append(f"vertical rule '|' found in column specification: {spec!r}")

    for required in (r"\toprule", r"\bottomrule", r"\caption{", r"\label{"):
        if required not in tex:
            issues.append(f"missing required LaTeX command: {required}")

    if tex.count(r"\begin{table") != tex.count(r"\end{table"):
        issues.append("unbalanced table environment")

    for forbidden in ("TODO", "TBD", "FIXME"):
        if forbidden in tex:
            issues.append(f"unresolved placeholder token {forbidden!r}")

    return issues


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate zero-vline booktabs LaTeX tables from JSON evaluation data."
    )
    parser.add_argument("--input", type=Path, required=True, help="Path to structured JSON input.")
    parser.add_argument(
        "--kind",
        choices=("main", "plug_and_play", "ablation"),
        required=True,
        help="Table archetype to build.",
    )
    parser.add_argument(
        "--mode",
        choices=("ci_dagger", "inline_delta"),
        default="ci_dagger",
        help="Cell style for plug_and_play tables.",
    )
    parser.add_argument("--output", type=Path, help="Optional .tex destination path (defaults to stdout).")
    args = parser.parse_args()

    payload = json.loads(args.input.read_text(encoding="utf-8"))
    if args.kind == "main":
        tex = build_main_benchmark_table(**payload)
    elif args.kind == "plug_and_play":
        payload = {**payload, "mode": args.mode}
        tex = build_plug_and_play_table(**payload)
    else:
        tex = build_ablation_matrix_table(**payload)

    issues = validate_latex_table(tex)
    if issues:
        raise ValueError("Generated table failed validation: " + "; ".join(issues))

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(tex, encoding="utf-8")
    else:
        print(tex)


if __name__ == "__main__":
    main()
