#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate the complete Academic Visual Craft synthetic demo gallery.

Produces:
  1. Six audited publication figures in PNG (and optional PDF) format:
     - demo_multipanel_sensitivity.png
     - demo_paired_identity_scatter.png
     - demo_param_performance_jump.png
     - demo_diverging_heatmap.png
     - demo_stacked_composition.png
     - demo_spectral_quantile_curve.png
  2. A standalone compilable LaTeX table showcase (`latex_tables_template.tex`)
     generated programmatically via `latex_table_builder.py` on synthetic data.

All numerical values below are synthetic benchmark demonstrations created solely
to showcase visual geometry, palettes, typography, and layout auditing.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Sequence

from academic_plot_kit import (
    METHOD_PALETTE_13,
    CurveSeries,
    NodeStripGroup,
    PairedMethodPoint,
    audit_figure,
    plot_diverging_heatmap,
    plot_multipanel_sensitivity,
    plot_paired_identity_scatter,
    plot_param_performance_jump,
    plot_spectral_quantile_curve,
    plot_stacked_composition,
    save_publication_figure,
)
from latex_table_builder import (
    LATEX_PREAMBLE_MACROS,
    build_ablation_matrix_table,
    build_main_benchmark_table,
    build_plug_and_play_table,
    validate_latex_table,
)


def build_synthetic_tables_tex() -> str:
    """Programmatically assemble a standalone compilable LaTeX table showcase."""
    folds = (
        ("Fold I", "TD: Cohort-A"),
        ("Fold II", "TD: Cohort-B"),
        ("Fold III", "TD: Cohort-C"),
        ("Fold IV", "TD: Cohort-D"),
        ("Fold V", "TD: Cohort-E"),
    )

    tab1 = build_main_benchmark_table(
        folds=folds,
        groups=[
            {
                "header": "Standard Backbones (No Explicit Domain Generalization)",
                "rows": [
                    {
                        "method": "ConvNet-S (2022)",
                        "means": [68.40, 62.15, 70.85, 66.20, 58.90],
                        "cis": [0.74, 0.92, 0.68, 0.81, 0.96],
                        "avg_ci": 0.42,
                    },
                    {
                        "method": "WaveEnc-B (2024)",
                        "means": [70.12, 64.80, 72.30, 68.45, 61.35],
                        "cis": [0.69, 0.88, 0.64, 0.77, 0.91],
                        "avg_ci": 0.39,
                    },
                ],
            },
            {
                "header": "Explicit Domain Generalization and Spectral Normalization Baselines",
                "rows": [
                    {
                        "method": "CovMatch (2016)",
                        "means": [71.85, 66.40, 73.10, 69.25, 63.70],
                        "cis": [0.66, 0.85, 0.61, 0.74, 0.88],
                        "avg_ci": 0.37,
                    },
                    {
                        "method": "SpecAlign (2024)",
                        "means": [73.60, 69.10, 74.90, 71.80, 67.45],
                        "cis": [0.62, 0.79, 0.58, 0.70, 0.82],
                        "avg_ci": 0.35,
                    },
                    {
                        "method": "GlobalRef-Norm (2025)",
                        "means": [74.95, 70.85, 75.60, 73.10, 69.80],
                        "cis": [0.58, 0.74, 0.55, 0.66, 0.78],
                        "avg_ci": 0.33,
                    },
                ],
            },
            {
                "header": "Proposed Method (Synthetic Demo Benchmark)",
                "rows": [
                    {
                        "method": "ProtoCal (15-min Online)",
                        "means": [76.20, 72.35, 76.85, 74.55, 71.90],
                        "cis": [0.55, 0.70, 0.52, 0.63, 0.74],
                        "avg_ci": 0.31,
                        "highlight": True,
                    },
                    {
                        "method": "ProtoCal (Full Context)",
                        "means": [76.48, 72.70, 77.12, 74.82, 72.35],
                        "cis": [0.54, 0.69, 0.51, 0.62, 0.72],
                        "avg_ci": 0.30,
                        "highlight": True,
                    },
                ],
            },
        ],
        caption=(
            "Main benchmark comparison (CI Mode, synthetic demo): Five-fold leave-one-cohort-out Macro-F1 (\\%) "
            "reported as mean $\\pm$ 95\\% subject-level bootstrap CI half-width. "
            "Best per-column values and the Average column are bold; proposed rows use light-blue tint."
        ),
        label="tab:demo_main_ci",
        double_column=False,
        font_size_cmd=r"\scriptsize",
    )

    tab2_ci = build_plug_and_play_table(
        folds=folds,
        mode="ci_dagger",
        groups=[
            {
                "header": "External Backbones (+ ProtoCal: Prototype-Conditioned Calibration)",
                "pairs": [
                    {
                        "base_name": "ConvNet-S (2022)",
                        "ours_name": "+ ProtoCal",
                        "base_means": [68.40, 62.15, 70.85, 66.20, 58.90],
                        "base_cis": [0.74, 0.92, 0.68, 0.81, 0.96],
                        "base_avg_ci": 0.42,
                        "ours_means": [73.95, 69.40, 74.80, 71.65, 68.30],
                        "ours_cis": [0.61, 0.76, 0.58, 0.68, 0.79],
                        "ours_avg_ci": 0.34,
                        "sig_flags": [True, True, True, True, True],
                        "avg_sig": True,
                    },
                    {
                        "base_name": "WaveEnc-B (2024)",
                        "ours_name": "+ ProtoCal",
                        "base_means": [70.12, 64.80, 72.30, 68.45, 61.35],
                        "base_cis": [0.69, 0.88, 0.64, 0.77, 0.91],
                        "base_avg_ci": 0.39,
                        "ours_means": [75.10, 70.95, 75.75, 73.20, 70.10],
                        "ours_cis": [0.57, 0.72, 0.55, 0.65, 0.75],
                        "ours_avg_ci": 0.32,
                        "sig_flags": [True, True, True, True, True],
                        "avg_sig": True,
                    },
                ],
            },
            {
                "header": "External Explicit DG Methods (+ ProtoEnv: Source-Only Environment Reorganization)",
                "pairs": [
                    {
                        "base_name": "EnvAlign (2012)",
                        "ours_name": "+ ProtoEnv",
                        "base_means": [69.50, 67.20, 71.40, 68.10, 60.45],
                        "base_cis": [0.71, 0.83, 0.66, 0.76, 0.92],
                        "base_avg_ci": 0.40,
                        "ours_means": [73.25, 66.85, 74.05, 71.90, 66.80],
                        "ours_cis": [0.63, 0.81, 0.60, 0.69, 0.81],
                        "ours_avg_ci": 0.36,
                        "sig_flags": [True, False, True, True, True],
                        "avg_sig": True,
                    },
                ],
            },
        ],
        caption=(
            "Plug-and-play compatibility verification (Journal CI + Dagger Mode, synthetic demo). "
            "Green \\sigdag\\ indicates paired bootstrap 95\\% CI strictly $> 0$ ($p < 0.05$)."
        ),
        label="tab:demo_plug_ci",
        double_column=False,
        font_size_cmd=r"\scriptsize",
    )

    tab2_delta = build_plug_and_play_table(
        folds=folds,
        mode="inline_delta",
        groups=[
            {
                "header": "External Methods — Compact Conference Inline-Delta Variant",
                "pairs": [
                    {
                        "base_name": "ConvNet-S (2022)",
                        "ours_name": "+ ProtoCal",
                        "base_means": [68.40, 62.15, 70.85, 66.20, 58.90],
                        "ours_means": [73.95, 69.40, 74.80, 71.65, 68.30],
                    },
                    {
                        "base_name": "EnvAlign (2012)",
                        "ours_name": "+ ProtoEnv",
                        "base_means": [69.50, 67.20, 71.40, 68.10, 60.45],
                        "ours_means": [73.25, 66.85, 74.05, 71.90, 66.80],
                    },
                ],
            },
        ],
        caption=(
            "Plug-and-play compatibility (Compact Inline-Delta Variant, synthetic demo): "
            "Parenthesized percentage-point changes relative to each paired baseline "
            "(green: improvement; red: degradation)."
        ),
        label="tab:demo_plug_delta",
        double_column=False,
        font_size_cmd=r"\scriptsize",
    )

    tab3 = build_ablation_matrix_table(
        factor_headers=("B", "G", "D", "P", "M"),
        rows=[
            {"config": "Baseline (uncalibrated)", "flags": [False, False, False, False, False], "score": 68.90, "ci": 0.41},
            {"config": "Batch spectral norm", "flags": [True, False, False, False, False], "score": 70.45, "ci": 0.39},
            {"config": "Global reference", "flags": [False, True, False, False, False], "score": 72.10, "ci": 0.35},
            {"config": "Cohort-wise reference", "flags": [False, False, True, False, False], "score": 72.85, "ci": 0.34},
            {"config": "Matched cohort reference", "flags": [False, False, True, False, True], "score": 73.60, "ci": 0.33},
            {"config": "ProtoCal Hard Top-1", "flags": [False, False, False, True, True], "score": 74.18, "ci": 0.31},
            {"config": "ProtoCal Soft Barycenter", "flags": [False, False, False, True, True], "score": 74.69, "ci": 0.30, "highlight": True},
        ],
        caption=(
            "Progressive component ablation matrix (synthetic demo): Five-fold average Macro-F1 (\\%) across "
            "reference granularities (B: batch, G: global, D: cohort, P: profile) and target-conditioned matching (M)."
        ),
        label="tab:demo_ablation",
        width_cmd=r"0.72\textwidth",
    )

    for idx, tbl in enumerate((tab1, tab2_ci, tab2_delta, tab3), start=1):
        issues = validate_latex_table(tbl)
        if issues:
            raise RuntimeError(f"Synthetic Table {idx} failed validation: {issues}")

    # Convert floating [t] to [!ht] for crisp sequential single-page showcase rendering
    rendered_tables = "\n\\vspace{2pt}\n".join(
        t.replace(r"\begin{table}[t]", r"\begin{table}[!ht]") for t in (tab1, tab2_ci, tab2_delta, tab3)
    )

    return rf"""\documentclass[10pt]{{article}}
\usepackage[margin=0.45in,paperwidth=8.5in,paperheight=9.15in]{{geometry}}
\usepackage{{mathptmx}}
\usepackage{{amsmath,amssymb}}
\usepackage{{array}}
\usepackage{{booktabs}}
\usepackage{{multirow}}
\usepackage{{tabularx}}
\usepackage{{xcolor}}
\usepackage{{colortbl}}
\usepackage{{pifont}}
\usepackage[font=small,labelfont=bf,skip=4pt]{{caption}}
\renewcommand{{\thetable}}{{\Roman{{table}}}}

{LATEX_PREAMBLE_MACROS}
\pagestyle{{empty}}

\begin{{document}}
\begin{{center}}
\textbf{{\large Academic Visual Craft --- Booktabs LaTeX Table Showcase (Synthetic Data)}}
\end{{center}}
\vspace{{-6pt}}
{rendered_tables}
\end{{document}}
"""


def generate_figures(output_dir: Path, *, formats: Sequence[str] = ("png",), png_dpi: int = 300) -> dict[str, Path]:
    """Render all 6 synthetic benchmark showcase figures and audit each one."""
    import matplotlib.pyplot as plt
    import numpy as np

    output_dir.mkdir(parents=True, exist_ok=True)
    generated: dict[str, Path] = {}

    # 1. Multi-panel Sensitivity Curve + Jittered Target-Node Strip
    rng = np.random.default_rng(42)
    k_pos = [3, 5, 9, 14, 20, 25]
    k_labels = ["3", "5", "9", "14", "18", "25"]
    curves = [
        CurveSeries(
            label="Within",
            mean=[3.1, 4.4, 4.9, 4.6, 4.2, 3.8],
            ci_low=[1.9, 3.1, 3.5, 3.1, 2.7, 2.2],
            ci_high=[4.3, 5.7, 6.3, 6.1, 5.7, 5.4],
            palette_key="within",
            marker="o",
        ),
        CurveSeries(
            label="Cross",
            mean=[1.6, 2.5, 2.8, 2.6, 2.3, 1.9],
            ci_low=[0.5, 1.3, 1.5, 1.2, 0.9, 0.5],
            ci_high=[2.7, 3.7, 4.1, 4.0, 3.7, 3.3],
            palette_key="cross",
            marker="s",
        ),
        CurveSeries(
            label="Profile",
            mean=[2.35, 3.45, 3.85, 3.60, 3.25, 2.85],
            ci_low=[1.45, 2.45, 2.80, 2.45, 2.10, 1.65],
            ci_high=[3.25, 4.45, 4.90, 4.75, 4.40, 4.05],
            palette_key="profile",
            marker="D",
        ),
    ]
    w_nodes = rng.normal(4.4, 2.4, size=16)
    c_nodes = rng.normal(2.5, 2.0, size=16)
    p_nodes = 0.5 * (w_nodes + c_nodes)
    node_groups = [
        NodeStripGroup(r"$\Delta_{\mathrm{within}}$", w_nodes, float(w_nodes.mean()), float(w_nodes.mean() - 1.15), float(w_nodes.mean() + 1.15), "within", "o"),
        NodeStripGroup(r"$\Delta_{\mathrm{cross}}$", c_nodes, float(c_nodes.mean()), float(c_nodes.mean() - 0.95), float(c_nodes.mean() + 0.95), "cross", "s"),
        NodeStripGroup(r"$E_{\mathrm{profile}}$", p_nodes, float(p_nodes.mean()), float(p_nodes.mean() - 0.85), float(p_nodes.mean() + 0.85), "profile", "D"),
    ]
    fig1 = plot_multipanel_sensitivity(
        k_pos,
        k_labels,
        curves,
        node_groups,
        xlabel_a="Profile granularity, K",
        ylabel_a="Macro-F1 gain (pp)",
        xlabel_b="Contrast (K = 5)",
        ylabel_b="Macro-F1 gain (pp)",
    )
    issues = audit_figure(fig1)
    assert not issues, f"demo_multipanel_sensitivity audit failed: {issues}"
    saved1 = save_publication_figure(fig1, output_dir, "demo_multipanel_sensitivity", formats=formats, png_dpi=png_dpi)
    plt.close(fig1)
    generated["demo_multipanel_sensitivity"] = saved1["png"]

    # 2. Paired y = x Identity Scatter (Square Panels, Disjoint 5-Cohort Shapes)
    cohorts = ("Cohort-A", "Cohort-B", "Cohort-C", "Cohort-D", "Cohort-E")
    panel_a_pts = {
        "Cohort-A": ([58.2, 64.5, 70.1, 74.0], [64.1, 69.8, 73.6, 76.5]),
        "Cohort-B": ([51.4, 57.8, 63.2], [58.9, 64.0, 68.5]),
        "Cohort-C": ([62.0, 67.5, 72.8], [66.2, 71.9, 75.4]),
        "Cohort-D": ([54.6, 61.2, 68.4], [59.8, 65.7, 71.1]),
        "Cohort-E": ([56.0, 65.8, 73.2], [62.4, 70.5, 72.6]),
    }
    panel_b_pts = {
        "Cohort-A": ([2.4, 3.2, 4.1, 1.8], [1.5, 2.0, 2.7, 1.3]),
        "Cohort-B": ([3.8, 2.9, 4.4], [2.4, 1.9, 2.8]),
        "Cohort-C": ([2.1, 3.5, 1.6], [1.4, 2.2, 1.9]),
        "Cohort-D": ([3.0, 4.2, 2.5], [1.8, 2.6, 2.7]),
        "Cohort-E": ([3.6, 2.8, 1.9], [2.1, 1.7, 2.1]),
    }
    fig2 = plot_paired_identity_scatter(
        cohorts,
        panel_a_pts,
        panel_b_pts,
        limits_a=(48.0, 80.0),
        limits_b=(0.0, 5.0),
        xlabel_a="Baseline Macro-F1 (%)",
        ylabel_a="ProtoCal Macro-F1 (%)",
        xlabel_b="Baseline |E| (pp)",
        ylabel_b="ProtoCal |E| (pp)",
    )
    issues = audit_figure(fig2, require_square=True)
    assert not issues, f"demo_paired_identity_scatter audit failed: {issues}"
    saved2 = save_publication_figure(fig2, output_dir, "demo_paired_identity_scatter", formats=formats, png_dpi=png_dpi)
    plt.close(fig2)
    generated["demo_paired_identity_scatter"] = saved2["png"]

    # 3. Single-Column Log-Param vs. Performance Paired Jump Scatter (13 WCAG>=4.5:1 colors)
    methods = [
        PairedMethodPoint("ConvNet-S", "ConvS", 0.68, 54.5, 65.2),
        PairedMethodPoint("SeqNet-M", "SeqM", 2.40, 56.8, 67.9),
        PairedMethodPoint("WaveEnc-B", "WaveB", 3.35, 57.4, 66.5),
        PairedMethodPoint("StateNet", "State", 4.95, 55.2, 67.1),
        PairedMethodPoint("InvRisk", "IRM", 6.50, 54.0, 65.8),
        PairedMethodPoint("EnvAlign", "Align", 6.50, 56.4, 64.1),
        PairedMethodPoint("CovMatch", "CovM", 6.50, 55.1, 62.7),
        PairedMethodPoint("SpecDG", "SpDG", 6.50, 66.8, 68.9),
        PairedMethodPoint("DiffFormer", "DiffF", 46.0, 67.2, 69.1),
        PairedMethodPoint("InfoMin", "InfoM", 2.75, 65.1, 68.4),
        PairedMethodPoint("NegCtrl", "NegC", 1.95, 64.2, 64.2, is_boundary_control=True),
        PairedMethodPoint("FreqReg", "FreqR", 9.80, 63.9, 70.6),
        PairedMethodPoint("RefBase", "RefB", 14.5, 62.5, 71.4),
    ]
    fig3 = plot_param_performance_jump(
        methods,
        y_limits=(51.0, 74.5),
    )
    issues = audit_figure(fig3, palette_to_verify=METHOD_PALETTE_13)
    assert not issues, f"demo_param_performance_jump audit failed: {issues}"
    saved3 = save_publication_figure(fig3, output_dir, "demo_param_performance_jump", formats=formats, png_dpi=png_dpi)
    plt.close(fig3)
    generated["demo_param_performance_jump"] = saved3["png"]

    # 4. Diverging Blue-White-Crimson Heatmap with Marginals
    rows = [
        "Cohort-A / P1",
        "Cohort-A / P2",
        "Cohort-B / P1",
        "Cohort-B / P2",
        "Cohort-C / P1",
        "Cohort-C / P2",
        "Cohort-D / P1",
        "Cohort-D / P2",
        "Cohort-E / P1",
        "Cohort-E / P2",
    ]
    cols = [
        "Same-cohort\nWithin",
        "Cross-cohort\nCross",
        "Aggregate\nProfile",
        "Residual\nShift",
    ]
    mat = np.array(
        [
            [+4.8, +2.6, +3.7, -0.5],
            [+3.2, +1.4, +2.3, -1.2],
            [+5.1, +3.1, +4.1, +0.6],
            [+1.9, -0.4, +0.8, -2.3],
            [+4.3, +2.2, +3.3, -0.8],
            [+2.8, +0.9, +1.9, -1.6],
            [+3.9, +2.4, +3.2, +0.3],
            [+1.5, -0.7, +0.4, -2.6],
            [+4.6, +2.9, +3.8, +0.4],
            [+2.4, +0.6, +1.5, -1.9],
        ],
        dtype=float,
    )
    fig4 = plot_diverging_heatmap(
        mat,
        rows,
        cols,
        row_group_breaks=(2, 4, 6, 8),
        add_marginals=True,
        marginal_label="Mean",
        cbar_label="Signed node-level transfer effect (pp)",
    )
    issues = audit_figure(fig4)
    assert not issues, f"demo_diverging_heatmap audit failed: {issues}"
    saved4 = save_publication_figure(fig4, output_dir, "demo_diverging_heatmap", formats=formats, png_dpi=png_dpi)
    plt.close(fig4)
    generated["demo_diverging_heatmap"] = saved4["png"]

    # 5. 100% Horizontal Stacked Composition Bar Chart
    comp_pct = np.array(
        [
            [18.0, 9.0, 44.0, 14.0, 15.0],
            [24.0, 11.0, 38.0, 11.0, 16.0],
            [15.0, 8.0, 46.0, 15.0, 16.0],
            [21.0, 12.0, 41.0, 10.0, 16.0],
            [16.0, 7.0, 45.0, 16.0, 16.0],
        ],
        dtype=float,
    )
    fig5 = plot_stacked_composition(
        group_labels=("Cohort-A", "Cohort-B", "Cohort-C", "Cohort-D", "Cohort-E"),
        class_labels=("State 1", "State 2", "State 3", "State 4", "State 5"),
        percentages=comp_pct,
        sample_counts=(2410, 1850, 2190, 1420, 1980),
        xlabel="Class composition (%)",
    )
    issues = audit_figure(fig5)
    assert not issues, f"demo_stacked_composition audit failed: {issues}"
    saved5 = save_publication_figure(fig5, output_dir, "demo_stacked_composition", formats=formats, png_dpi=png_dpi)
    plt.close(fig5)
    generated["demo_stacked_composition"] = saved5["png"]

    # 6. Log-Y Spectral / Quantile Ribbon Curve
    freqs = np.linspace(0.5, 30.0, 180)
    base_decay = 18.0 / (freqs**1.55)
    cluster_params = (
        ("Profile P1", 1.25, 10.2, 2.8, 13.5, 0.9),
        ("Profile P2", 0.95, 9.6, 1.4, 13.2, 1.8),
        ("Profile P3", 0.72, 10.8, 0.8, 14.0, 0.7),
        ("Profile P4", 1.55, 9.2, 1.9, 12.8, 1.2),
        ("Profile P5", 0.58, 11.2, 0.6, 14.4, 0.5),
    )
    spectral_curves: dict[str, tuple[np.ndarray, np.ndarray, np.ndarray]] = {}
    for label, scale, a_mu, a_amp, s_mu, s_amp in cluster_params:
        med = (
            scale * base_decay
            + a_amp * np.exp(-0.5 * ((freqs - a_mu) / 1.15) ** 2)
            + s_amp * np.exp(-0.5 * ((freqs - s_mu) / 1.10) ** 2)
            + 0.035 * scale
        )
        q_lo = med * 0.76
        q_hi = med * 1.28
        spectral_curves[label] = (med, q_lo, q_hi)

    fig6 = plot_spectral_quantile_curve(freqs, spectral_curves)
    issues = audit_figure(fig6)
    assert not issues, f"demo_spectral_quantile_curve audit failed: {issues}"
    saved6 = save_publication_figure(fig6, output_dir, "demo_spectral_quantile_curve", formats=formats, png_dpi=png_dpi)
    plt.close(fig6)
    generated["demo_spectral_quantile_curve"] = saved6["png"]

    return generated


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Academic Visual Craft synthetic demo gallery.")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parents[3] / "assets",
        help="Destination folder for rendered PNG/PDF assets.",
    )
    parser.add_argument(
        "--formats",
        nargs="+",
        choices=("png", "pdf", "svg"),
        default=("png",),
        help="Output formats to save for each chart.",
    )
    parser.add_argument("--dpi", type=int, default=300, help="Raster DPI for PNG outputs.")
    parser.add_argument(
        "--write-tex",
        type=Path,
        default=None,
        help="Optional path to write the generated standalone LaTeX table showcase.",
    )
    parser.add_argument(
        "--tex-only",
        action="store_true",
        help="Only generate the standalone LaTeX table showcase (skip Matplotlib figures).",
    )
    args = parser.parse_args()

    if args.write_tex is not None:
        tex_content = build_synthetic_tables_tex()
        args.write_tex.parent.mkdir(parents=True, exist_ok=True)
        args.write_tex.write_text(tex_content, encoding="utf-8")
        print(f"[OK] Wrote LaTeX table showcase: {args.write_tex}")

    if not args.tex_only:
        generated = generate_figures(args.output_dir, formats=args.formats, png_dpi=args.dpi)
        for name, path in generated.items():
            print(f"[OK] Rendered & audited {name}: {path}")


if __name__ == "__main__":
    main()
