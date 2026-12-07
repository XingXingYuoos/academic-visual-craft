#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Academic Visual Craft — Publication-Grade Matplotlib Plotting Kit.

Provides exact low-saturation jewel/Morandi palettes, WCAG >= 4.5:1 categorical
colors, Times/STIX serif rcParams, 7 publication chart archetypes, automated
layout/collision auditing, and dual vector+raster export.

Pure palette constants and WCAG contrast utilities work without Matplotlib
installed; plotting builders lazily import Matplotlib when invoked.
"""

from __future__ import annotations

import math
import warnings
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Final, Mapping, Sequence


# =============================================================================
# 1. Verified Scientific Palettes (Zero Neon Primaries)
# =============================================================================
NEUTRALS: Final[dict[str, str]] = {
    "bg": "#FFFFFF",
    "paper": "#FFFFFF",
    "ink": "#000000",
    "ink_soft": "#111111",
    "spine": "#404040",
    "spine_light": "#707070",
    "grid": "#E2E2E2",
    "grid_light": "#D0D0D0",
    "zero": "#666666",
    "neutral_edge": "#6E6E6E",
    "neutral_fill": "#E6E6E6",
}

DIAGNOSTIC_PALETTE: Final[dict[str, dict[str, str]]] = {
    "within": {
        "line": "#0D7DBA",
        "fill": "#B3E8FB",
        "dark": "#0068A8",
        "scatter": "#6DA7CC",
    },
    "cross": {
        "line": "#BE5A08",
        "fill": "#FFCF9F",
        "dark": "#A94700",
        "scatter": "#C88E63",
    },
    "profile": {
        "line": "#A24AE5",
        "fill": "#D9B1F6",
        "dark": "#6F3AA8",
        "scatter": "#A789C6",
    },
    "positive": {
        "line": "#418556",
        "fill": "#D9ECDF",
        "dark": "#27743E",
        "scatter": "#6BA37A",
    },
    "teal": {
        "line": "#2B7A88",
        "fill": "#D6ECEF",
        "dark": "#006D77",
        "scatter": "#5E9EA8",
    },
    "crimson": {
        "line": "#B2182B",
        "fill": "#F3D3D8",
        "dark": "#B2182B",
        "scatter": "#C51B29",
    },
}

# 5-Cohort muted jewel palette with standard and disjoint (Panels c/d) markers
COHORT_PALETTE: Final[tuple[dict[str, str], ...]] = (
    {"name": "Steel Blue", "color": "#1F7AB2", "fill": "#D9ECF7", "marker": "o", "disjoint_marker": "v"},
    {"name": "Burnt Ochre", "color": "#B35D1F", "fill": "#F3DFCF", "marker": "s", "disjoint_marker": "D"},
    {"name": "Forest Sage", "color": "#418556", "fill": "#D9ECDF", "marker": "^", "disjoint_marker": "o"},
    {"name": "Berry Magenta", "color": "#AB3579", "fill": "#F3D6E6", "marker": "D", "disjoint_marker": "s"},
    {"name": "Amethyst Purple", "color": "#8052B2", "fill": "#E6DCF2", "marker": "v", "disjoint_marker": "P"},
)

# 13-Method categorical palette — EVERY color guaranteed WCAG >= 4.5:1 vs #FFFFFF
METHOD_PALETTE_13: Final[tuple[str, ...]] = (
    "#0068A8",  # Deep Steel Blue
    "#A94700",  # Burnt Sienna
    "#27743E",  # Deep Forest Green
    "#6F3AA8",  # Royal Plum
    "#B2182B",  # Crimson Burgundy
    "#006D77",  # Deep Petrol Teal
    "#A01966",  # Deep Mulberry
    "#765B00",  # Dark Olive Gold
    "#2F5597",  # Academic Cobalt
    "#8C6D31",  # Antique Bronze
    "#5C3D1F",  # Espresso Umber
    "#495057",  # Slate Charcoal
    "#003F5C",  # Midnight Navy
)

BOUNDARY_RING_COLOR: Final[str] = "#C51B29"
DIVERGING_STOPS: Final[tuple[str, ...]] = (
    "#1F7AB2",
    "#D9EEF6",
    "#FFFFFF",
    "#F4D9DA",
    "#B2182B",
)

PASTEL_DIAGRAM_PALETTE: Final[dict[str, dict[str, str]]] = {
    "sky": {"fill": "#EBF4FA", "border": "#1F7AB2"},
    "mint": {"fill": "#E7F4EC", "border": "#418556"},
    "lavender": {"fill": "#EFE4F7", "border": "#8052B2"},
    "apricot": {"fill": "#FBF0E4", "border": "#B35D1F"},
    "slate": {"fill": "#F5F5F7", "border": "#6E6E6E"},
}

TABLE_COLORS: Final[dict[str, str]] = {
    "method_row_tint": "#ECF5FC",
    "gain_green": "#006450",
    "loss_red": "#9B1C1C",
}

VENUE_WIDTHS_IN: Final[dict[str, float]] = {
    "aaai_single": 3.3125,
    "ieee_single": 3.50,
    "double_compact": 7.00,
    "double_full": 7.16,
}

HATCH_PATTERN: Final[str] = "//////////"
LIGHT_FILL_MIX: Final[float] = 0.72


# =============================================================================
# 2. Pure-Python Color & WCAG 2.1 Contrast Utilities
# =============================================================================
def hex_to_rgb(hex_color: str) -> tuple[float, float, float]:
    """Convert ``#RRGGBB`` to normalized ``(r, g, b)`` in ``[0, 1]``."""
    cleaned = hex_color.strip().lstrip("#")
    if len(cleaned) != 6:
        raise ValueError(f"Expected 6-digit hex color, got {hex_color!r}")
    r = int(cleaned[0:2], 16) / 255.0
    g = int(cleaned[2:4], 16) / 255.0
    b = int(cleaned[4:6], 16) / 255.0
    return (r, g, b)


def relative_luminance(hex_color: str) -> float:
    """Compute WCAG 2.1 relative luminance for ``#RRGGBB``."""
    channels: list[float] = []
    for channel in hex_to_rgb(hex_color):
        channels.append(
            channel / 12.92
            if channel <= 0.04045
            else ((channel + 0.055) / 1.055) ** 2.4
        )
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def contrast_ratio(first_hex: str, second_hex: str = "#FFFFFF") -> float:
    """Return WCAG 2.1 contrast ratio between two hex colors (1.0 to 21.0)."""
    lum1 = relative_luminance(first_hex)
    lum2 = relative_luminance(second_hex)
    lighter, darker = (lum1, lum2) if lum1 >= lum2 else (lum2, lum1)
    return (lighter + 0.05) / (darker + 0.05)


def blend_toward(
    hex_color: str,
    target_hex: str = "#FFFFFF",
    amount: float = LIGHT_FILL_MIX,
) -> tuple[float, float, float]:
    """Blend ``hex_color`` toward ``target_hex`` by ``amount`` in ``[0, 1]``."""
    if not 0.0 <= amount <= 1.0:
        raise ValueError(f"amount must be within [0, 1], got {amount}")
    src = hex_to_rgb(hex_color)
    dst = hex_to_rgb(target_hex)
    return tuple((1.0 - amount) * s + amount * d for s, d in zip(src, dst))  # type: ignore[return-value]


def adaptive_text_color(rgba: Sequence[float], threshold: float = 0.58) -> str:
    """Return crisp white or near-black ink for readable annotations on fills."""
    r, g, b = float(rgba[0]), float(rgba[1]), float(rgba[2])
    luminance = 0.2126 * r + 0.7152 * g + 0.0722 * b
    return "#FFFFFF" if luminance < threshold else NEUTRALS["ink_soft"]


# =============================================================================
# 3. Matplotlib Style & Low-Level Helpers (Lazy Import)
# =============================================================================
def _mpl():
    import matplotlib

    if matplotlib.get_backend().lower() != "agg":
        try:
            matplotlib.use("Agg", force=False)
        except Exception:
            pass
    import matplotlib.pyplot as plt
    import numpy as np

    return matplotlib, plt, np


def apply_academic_style(
    *,
    base_fontsize: float = 8.4,
    svg_fonttype: str = "none",
) -> None:
    """Configure Matplotlib rcParams for Times/STIX regular-weight print figures."""
    mpl, _, _ = _mpl()
    mpl.rcParams.update(
        {
            "font.family": "serif",
            "font.serif": [
                "Times New Roman",
                "Nimbus Roman",
                "STIXGeneral",
                "Liberation Serif",
                "DejaVu Serif",
            ],
            "mathtext.fontset": "stix",
            "axes.unicode_minus": False,
            "font.size": base_fontsize,
            "font.weight": "normal",
            "axes.labelweight": "normal",
            "axes.titleweight": "normal",
            "axes.labelsize": base_fontsize + 0.6,
            "xtick.labelsize": base_fontsize - 0.2,
            "ytick.labelsize": base_fontsize - 0.2,
            "legend.fontsize": base_fontsize - 0.2,
            "axes.edgecolor": NEUTRALS["spine"],
            "axes.linewidth": 0.75,
            "axes.facecolor": NEUTRALS["bg"],
            "figure.facecolor": NEUTRALS["bg"],
            "axes.labelcolor": NEUTRALS["ink"],
            "text.color": NEUTRALS["ink"],
            "xtick.color": NEUTRALS["ink"],
            "ytick.color": NEUTRALS["ink"],
            "xtick.major.width": 0.70,
            "ytick.major.width": 0.70,
            "xtick.major.size": 2.8,
            "ytick.major.size": 2.8,
            "xtick.direction": "out",
            "ytick.direction": "out",
            "legend.frameon": False,
            "hatch.linewidth": 0.55,
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
            "svg.fonttype": svg_fonttype,
            "savefig.facecolor": NEUTRALS["bg"],
            "savefig.edgecolor": "none",
        }
    )


def style_axis(
    ax: Any,
    *,
    xlabel: str = "",
    ylabel: str = "",
    grid_axis: str = "both",
    spine_color: str = NEUTRALS["spine"],
    spine_width: float = 0.75,
    labelsize: float = 9.0,
) -> None:
    """Apply clean gridlines behind data, crisp spines, and regular-weight labels."""
    if xlabel:
        ax.set_xlabel(xlabel, fontsize=labelsize, fontweight="normal", labelpad=3.0)
    if ylabel:
        ax.set_ylabel(ylabel, fontsize=labelsize, fontweight="normal", labelpad=3.0)
    if grid_axis:
        ax.grid(True, which="major", axis=grid_axis, color=NEUTRALS["grid"], linewidth=0.55, zorder=0)
    ax.set_axisbelow(True)
    for spine in ax.spines.values():
        spine.set_visible(True)
        spine.set_color(spine_color)
        spine.set_linewidth(spine_width)


def add_panel_tag(
    ax: Any,
    tag: str,
    *,
    x: float = 0.035,
    y: float = 0.945,
    fontsize: float = 9.0,
) -> Any:
    """Place a bold inner top-left panel identifier such as ``(a)``."""
    return ax.text(
        x,
        y,
        tag,
        transform=ax.transAxes,
        ha="left",
        va="top",
        fontsize=fontsize,
        fontweight="bold",
        color=NEUTRALS["ink"],
        zorder=8,
    )


def add_zero_line(ax: Any, *, value: float = 0.0, horizontal: bool = True) -> Any:
    """Draw the signature dashed neutral reference line."""
    kwargs = {
        "color": NEUTRALS["zero"],
        "linewidth": 0.80,
        "linestyle": (0, (3.0, 2.2)),
        "zorder": 1.5,
    }
    return ax.axhline(value, **kwargs) if horizontal else ax.axvline(value, **kwargs)


def add_truncated_y_mark(ax: Any, *, color: str = NEUTRALS["spine_light"]) -> None:
    """Mark a y-axis whose origin is intentionally above zero."""
    break_kwargs = {
        "transform": ax.transAxes,
        "color": color,
        "clip_on": False,
        "linewidth": 0.75,
        "solid_capstyle": "butt",
        "zorder": 12,
    }
    for y0 in (-0.006, 0.016):
        ax.plot((-0.012, 0.012), (y0 - 0.012, y0 + 0.012), **break_kwargs)


def make_diverging_cmap(name: str = "academic_blue_white_crimson") -> Any:
    """Return the calibrated Blue–White–Crimson diverging colormap."""
    from matplotlib.colors import LinearSegmentedColormap

    return LinearSegmentedColormap.from_list(name, list(DIVERGING_STOPS), N=256)


# =============================================================================
# 4. Data Contracts for Chart Builders
# =============================================================================
@dataclass(frozen=True)
class CurveSeries:
    label: str
    mean: Sequence[float]
    ci_low: Sequence[float]
    ci_high: Sequence[float]
    palette_key: str = "within"
    marker: str = "o"


@dataclass(frozen=True)
class NodeStripGroup:
    label: str
    values: Sequence[float]
    mean: float
    ci_low: float
    ci_high: float
    palette_key: str = "within"
    marker: str = "o"


@dataclass(frozen=True)
class PairedMethodPoint:
    name: str
    short_label: str
    params_m: float
    base_score: float
    ours_score: float
    is_boundary_control: bool = False


@dataclass(frozen=True)
class HorizontalCIBar:
    label: str
    mean: float
    ci_low: float
    ci_high: float
    edge_color: str
    fill_color: str


# =============================================================================
# 5. Seven Publication Chart Builders
# =============================================================================
def plot_multipanel_sensitivity(
    x_values: Sequence[float],
    x_tick_labels: Sequence[str],
    curve_series: Sequence[CurveSeries],
    node_groups: Sequence[NodeStripGroup],
    *,
    xlabel_a: str = "Granularity, K",
    ylabel_a: str = "Performance gain (pp)",
    xlabel_b: str = "Contrast (K = 5)",
    ylabel_b: str = "Performance gain (pp)",
    figsize: tuple[float, float] = (7.00, 2.55),
    jitter_seed: int = 20260719,
) -> Any:
    """Archetype 1: 1x2 Multi-panel CI Sensitivity Curve + Jittered Node Strip."""
    _, plt, np = _mpl()
    from matplotlib.lines import Line2D
    from matplotlib.ticker import MaxNLocator

    apply_academic_style()
    fig = plt.figure(figsize=figsize, dpi=200, facecolor=NEUTRALS["bg"])
    ax_a = fig.add_axes([0.080, 0.190, 0.390, 0.675])
    ax_b = fig.add_axes([0.575, 0.190, 0.395, 0.675])

    x = np.asarray(x_values, dtype=float)
    handles_a: list[Any] = []
    all_a_vals: list[float] = [0.0]

    for idx, item in enumerate(curve_series):
        pal = DIAGNOSTIC_PALETTE.get(item.palette_key, DIAGNOSTIC_PALETTE["within"])
        m = np.asarray(item.mean, dtype=float)
        lo = np.asarray(item.ci_low, dtype=float)
        hi = np.asarray(item.ci_high, dtype=float)
        all_a_vals.extend([float(lo.min()), float(hi.max())])

        ax_a.fill_between(x, lo, hi, color=pal["fill"], alpha=0.35, linewidth=0.0, zorder=1)
        ax_a.errorbar(
            x,
            m,
            yerr=np.vstack([m - lo, hi - m]),
            fmt="none",
            ecolor=pal["line"],
            elinewidth=0.85,
            capsize=2.0,
            capthick=0.80,
            alpha=0.78,
            zorder=2,
        )
        line = ax_a.plot(
            x,
            m,
            color=pal["line"],
            linestyle="-",
            linewidth=1.25,
            marker=item.marker,
            markersize=4.8,
            markerfacecolor=NEUTRALS["bg"],
            markeredgecolor=pal["line"],
            markeredgewidth=1.00,
            label=item.label,
            zorder=3.0 + 0.1 * idx,
        )[0]
        handles_a.append(line)

    add_zero_line(ax_a)
    ax_a.set_xticks(x)
    ax_a.set_xticklabels(list(x_tick_labels))
    x_span = max(float(x.max() - x.min()), 1.0)
    ax_a.set_xlim(float(x.min()) - 0.07 * x_span, float(x.max()) + 0.07 * x_span)
    a_lo, a_hi = min(all_a_vals), max(all_a_vals)
    a_pad = max(0.14 * (a_hi - a_lo), 0.6)
    ax_a.set_ylim(a_lo - a_pad, a_hi + 1.55 * a_pad)
    ax_a.yaxis.set_major_locator(MaxNLocator(nbins=5))
    style_axis(ax_a, xlabel=xlabel_a, ylabel=ylabel_a)
    add_panel_tag(ax_a, "(a)")
    ax_a.legend(
        handles=handles_a,
        loc="lower center",
        bbox_to_anchor=(0.50, 1.025),
        ncol=len(handles_a),
        frameon=False,
        fontsize=8.2,
        handlelength=1.40,
        handletextpad=0.32,
        columnspacing=0.90,
        borderaxespad=0.0,
    )

    # Panel (b): Jittered target-node scatter + solid dark Mean ± 95% CI
    all_b_vals: list[float] = [0.0]
    for i, grp in enumerate(node_groups):
        pal = DIAGNOSTIC_PALETTE.get(grp.palette_key, DIAGNOSTIC_PALETTE["within"])
        vals = np.asarray(grp.values, dtype=float)
        rng = np.random.default_rng(jitter_seed + 1009 * i)
        jit = rng.uniform(-0.14, 0.14, size=len(vals))
        all_b_vals.extend([float(vals.min()), float(vals.max()), grp.ci_low, grp.ci_high])

        ax_b.scatter(
            i + jit,
            vals,
            s=18.0,
            marker=grp.marker,
            facecolor=pal["scatter"],
            edgecolor=NEUTRALS["bg"],
            linewidth=0.40,
            alpha=0.72,
            zorder=2,
        )
        ax_b.errorbar(
            [i],
            [grp.mean],
            yerr=[[grp.mean - grp.ci_low], [grp.ci_high - grp.mean]],
            fmt=grp.marker,
            markersize=5.4,
            color=pal["dark"],
            ecolor=pal["dark"],
            elinewidth=1.05,
            capsize=2.3,
            capthick=1.00,
            markerfacecolor=pal["dark"],
            markeredgecolor=NEUTRALS["bg"],
            markeredgewidth=0.70,
            zorder=4,
        )

    add_zero_line(ax_b)
    ax_b.set_xticks(list(range(len(node_groups))))
    ax_b.set_xticklabels([g.label for g in node_groups])
    ax_b.set_xlim(-0.55, len(node_groups) - 0.45)
    b_lo, b_hi = min(all_b_vals), max(all_b_vals)
    b_pad = max(0.12 * (b_hi - b_lo), 0.8)
    ax_b.set_ylim(b_lo - b_pad, b_hi + 1.85 * b_pad)
    ax_b.yaxis.set_major_locator(MaxNLocator(nbins=5))
    style_axis(ax_b, xlabel=xlabel_b, ylabel=ylabel_b)
    add_panel_tag(ax_b, "(b)")

    leg_b = [
        Line2D(
            [],
            [],
            linestyle="none",
            marker="o",
            markersize=4.0,
            markerfacecolor="#8E8E8E",
            markeredgecolor=NEUTRALS["bg"],
            markeredgewidth=0.4,
            alpha=0.72,
            label="Target nodes",
        ),
        Line2D(
            [],
            [],
            linestyle="-",
            marker="o",
            markersize=4.4,
            linewidth=1.00,
            color="#404040",
            markerfacecolor="#404040",
            markeredgecolor=NEUTRALS["bg"],
            markeredgewidth=0.55,
            label="Mean ± 95% CI",
        ),
    ]
    ax_b.legend(
        handles=leg_b,
        loc="lower center",
        bbox_to_anchor=(0.50, 1.025),
        ncol=2,
        frameon=False,
        fontsize=8.2,
        handlelength=1.25,
        handletextpad=0.32,
        columnspacing=0.95,
        borderaxespad=0.0,
    )
    return fig


def plot_paired_identity_scatter(
    cohort_names: Sequence[str],
    panel_a_points: Mapping[str, tuple[Sequence[float], Sequence[float]]],
    panel_b_points: Mapping[str, tuple[Sequence[float], Sequence[float]]],
    *,
    limits_a: tuple[float, float] = (45.0, 85.0),
    limits_b: tuple[float, float] = (0.0, 5.5),
    xlabel_a: str = "Baseline Score (%)",
    ylabel_a: str = "Calibrated Score (%)",
    xlabel_b: str = "Baseline |E| (pp)",
    ylabel_b: str = "Calibrated |E| (pp)",
    callout_a: str | None = None,
    callout_b: str | None = None,
    figsize: tuple[float, float] = (6.60, 2.85),
) -> Any:
    """Archetype 2: 1x2 Square-Panel Paired ``y = x`` Identity Scatter."""
    _, plt, np = _mpl()
    from matplotlib.lines import Line2D
    from matplotlib.ticker import MaxNLocator

    apply_academic_style()
    fig = plt.figure(figsize=figsize, dpi=200, facecolor=NEUTRALS["bg"])
    side_in = 1.98
    w_ax = side_in / figsize[0]
    h_ax = side_in / figsize[1]
    y0 = 0.165
    ax_a = fig.add_axes([0.115, y0, w_ax, h_ax])
    ax_b = fig.add_axes([0.605, y0, w_ax, h_ax])

    handles: list[Any] = []
    imp_count, total_a = 0, 0
    dec_count, total_b = 0, 0

    for idx, cohort in enumerate(cohort_names):
        spec = COHORT_PALETTE[idx % len(COHORT_PALETTE)]
        color = spec["color"]
        marker = spec["disjoint_marker"]

        if cohort in panel_a_points:
            xa, ya = (np.asarray(v, dtype=float) for v in panel_a_points[cohort])
            ax_a.scatter(
                xa,
                ya,
                s=26.0,
                marker=marker,
                facecolor=color,
                edgecolor=NEUTRALS["bg"],
                linewidth=0.45,
                alpha=0.90,
                zorder=3,
            )
            imp_count += int(np.sum(ya > xa))
            total_a += int(len(xa))

        if cohort in panel_b_points:
            xb, yb = (np.asarray(v, dtype=float) for v in panel_b_points[cohort])
            ax_b.scatter(
                xb,
                yb,
                s=26.0,
                marker=marker,
                facecolor=color,
                edgecolor=NEUTRALS["bg"],
                linewidth=0.45,
                alpha=0.90,
                zorder=3,
            )
            dec_count += int(np.sum(yb < xb))
            total_b += int(len(xb))

        handles.append(
            Line2D(
                [],
                [],
                linestyle="none",
                marker=marker,
                markersize=5.2,
                markerfacecolor=color,
                markeredgecolor=NEUTRALS["bg"],
                markeredgewidth=0.45,
                label=cohort,
            )
        )

    for ax, lim, xl, yl, tag, note in (
        (ax_a, limits_a, xlabel_a, ylabel_a, "(a)", callout_a or f"{imp_count}/{total_a} improved"),
        (ax_b, limits_b, xlabel_b, ylabel_b, "(b)", callout_b or f"{dec_count}/{total_b} decreased"),
    ):
        ax.plot([lim[0], lim[1]], [lim[0], lim[1]], color=NEUTRALS["zero"], linewidth=0.80, linestyle=(0, (2.6, 2.0)), zorder=1)
        ax.set_xlim(*lim)
        ax.set_ylim(*lim)
        ax.xaxis.set_major_locator(MaxNLocator(nbins=5))
        ax.yaxis.set_major_locator(MaxNLocator(nbins=5))
        style_axis(ax, xlabel=xl, ylabel=yl)
        add_panel_tag(ax, tag, x=0.04, y=0.95)
        ax.text(0.04, 0.835, note, transform=ax.transAxes, ha="left", va="top", fontsize=8.0, color=NEUTRALS["ink_soft"])
        ax.text(0.955, 0.045, "y = x", transform=ax.transAxes, ha="right", va="bottom", fontsize=7.8, color=NEUTRALS["zero"])

    fig.legend(
        handles=handles,
        loc="upper center",
        bbox_to_anchor=(0.51, 0.985),
        ncol=len(handles),
        frameon=False,
        fontsize=8.4,
        handlelength=1.0,
        handletextpad=0.28,
        columnspacing=1.05,
        borderaxespad=0.0,
    )
    return fig


def plot_param_performance_jump(
    methods: Sequence[PairedMethodPoint],
    *,
    xlabel: str = "Parameters (M, log)",
    ylabel: str = "Macro-F1 (%)",
    x_ticks: Sequence[float] = (0.5, 1.0, 5.0, 10.0, 50.0),
    x_limits: tuple[float, float] = (0.45, 62.0),
    y_limits: tuple[float, float] = (50.0, 76.0),
    figsize: tuple[float, float] = (3.85, 2.70),
) -> Any:
    """Archetype 3: Single-Column Log-Param Paired Base -> +Ours Jump Scatter."""
    _, plt, _ = _mpl()
    from matplotlib.legend_handler import HandlerPatch
    from matplotlib.lines import Line2D
    from matplotlib.patches import Circle
    from matplotlib.ticker import FixedLocator, FuncFormatter, MaxNLocator

    apply_academic_style(base_fontsize=8.2)
    fig = plt.figure(figsize=figsize, dpi=200, facecolor=NEUTRALS["bg"])
    ax = fig.add_axes([0.135, 0.165, 0.835, 0.640])

    ax.set_xscale("log")
    ax.set_xlim(*x_limits)
    ax.set_ylim(*y_limits)
    ax.xaxis.set_major_locator(FixedLocator(list(x_ticks)))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
    ax.minorticks_off()
    ax.yaxis.set_major_locator(MaxNLocator(nbins=5))
    style_axis(ax, xlabel=xlabel, ylabel=ylabel, spine_color=NEUTRALS["spine_light"], labelsize=8.6)
    if y_limits[0] > 0:
        add_truncated_y_mark(ax)

    marker_pt = 6.0
    key_handles: list[Any] = []
    for idx, item in enumerate(methods):
        color = METHOD_PALETTE_13[idx % len(METHOD_PALETTE_13)]
        ax.plot(
            [item.params_m, item.params_m],
            [item.base_score, item.ours_score],
            color=blend_toward(color, NEUTRALS["bg"], 0.45),
            linewidth=0.70,
            linestyle=(0, (1.4, 1.35)),
            alpha=0.78,
            zorder=2,
        )
        ax.scatter(
            [item.params_m],
            [item.base_score],
            s=marker_pt**2,
            marker="o",
            facecolors=[blend_toward(color, NEUTRALS["bg"], LIGHT_FILL_MIX)],
            edgecolors=[color],
            linewidths=0.80,
            zorder=4,
        )
        ax.scatter(
            [item.params_m],
            [item.ours_score],
            s=marker_pt**2,
            marker="o",
            facecolors=[blend_toward(color, NEUTRALS["bg"], LIGHT_FILL_MIX)],
            edgecolors=[color],
            linewidths=0.80,
            hatch=HATCH_PATTERN,
            zorder=5,
        )
        if item.is_boundary_control:
            ys = sorted({item.base_score, item.ours_score})
            ax.scatter(
                [item.params_m] * len(ys),
                ys,
                s=(marker_pt + 2.5) ** 2,
                marker="o",
                facecolors="none",
                edgecolors=BOUNDARY_RING_COLOR,
                linewidths=0.95,
                zorder=7,
            )

        key_handles.append(
            Line2D(
                [0],
                [0],
                linestyle="none",
                marker="o",
                markersize=4.8 if item.is_boundary_control else 4.4,
                markerfacecolor=blend_toward(color, NEUTRALS["bg"], LIGHT_FILL_MIX),
                markeredgecolor=BOUNDARY_RING_COLOR if item.is_boundary_control else color,
                markeredgewidth=0.95 if item.is_boundary_control else 0.80,
                label=item.short_label,
            )
        )

    def _circle_handler(legend, orig_handle, xdescent, ydescent, width, height, fontsize):
        radius = 0.48 * min(width, height)
        return Circle((xdescent + 0.5 * width, ydescent + 0.5 * height), radius=radius)

    variant_handles = [
        Circle(
            (0.0, 0.0),
            radius=0.5,
            facecolor=blend_toward(NEUTRALS["spine_light"], NEUTRALS["bg"], LIGHT_FILL_MIX),
            edgecolor=NEUTRALS["spine_light"],
            linewidth=0.85,
            label="Base",
        ),
        Circle(
            (0.0, 0.0),
            radius=0.5,
            facecolor=blend_toward(NEUTRALS["spine_light"], NEUTRALS["bg"], LIGHT_FILL_MIX),
            edgecolor=NEUTRALS["spine_light"],
            linewidth=0.85,
            hatch=HATCH_PATTERN,
            label="+Ours",
        ),
    ]
    ax.legend(
        handles=variant_handles,
        loc="upper left",
        bbox_to_anchor=(0.015, 0.985),
        ncol=2,
        frameon=False,
        fontsize=8.0,
        handlelength=0.95,
        handletextpad=0.25,
        columnspacing=0.65,
        borderaxespad=0.0,
        handler_map={Circle: HandlerPatch(patch_func=_circle_handler)},
    )

    # Compact two-row method key spanning above axes
    split = (len(key_handles) + 1) // 2
    row_kwargs = {
        "loc": "upper center",
        "frameon": False,
        "fontsize": 7.4,
        "handlelength": 0.75,
        "handletextpad": 0.18,
        "columnspacing": 0.55,
        "borderaxespad": 0.0,
    }
    fig.legend(handles=key_handles[:split], ncol=split, bbox_to_anchor=(0.51, 0.985), **row_kwargs)
    if key_handles[split:]:
        fig.legend(
            handles=key_handles[split:],
            ncol=len(key_handles[split:]),
            bbox_to_anchor=(0.51, 0.905),
            **row_kwargs,
        )
    return fig


def plot_diverging_heatmap(
    matrix: Any,
    row_labels: Sequence[str],
    col_labels: Sequence[str],
    *,
    row_group_breaks: Sequence[int] = (),
    add_marginals: bool = True,
    marginal_label: str = "Mean",
    cbar_label: str = "Paired effect on Macro-F1 (pp)",
    vmax: float | None = None,
    figsize: tuple[float, float] = (5.80, 4.10),
) -> Any:
    """Archetype 4: Blue–White–Crimson Diverging Heatmap centered at 0 with marginals."""
    _, plt, np = _mpl()
    from matplotlib.colors import TwoSlopeNorm

    apply_academic_style(base_fontsize=8.0)
    data = np.asarray(matrix, dtype=float)
    r_labels = list(row_labels)
    c_labels = list(col_labels)

    if add_marginals:
        row_means = np.nanmean(data, axis=1, keepdims=True)
        with_col = np.hstack([data, row_means])
        col_means = np.nanmean(with_col, axis=0, keepdims=True)
        full = np.vstack([with_col, col_means])
        r_labels.append(marginal_label)
        c_labels.append(marginal_label)
    else:
        full = data

    finite = full[np.isfinite(full)]
    resolved_vmax = float(vmax) if vmax is not None else max(1.0, math.ceil(float(np.max(np.abs(finite))) * 2.0) / 2.0)

    cmap = make_diverging_cmap()
    norm = TwoSlopeNorm(vmin=-resolved_vmax, vcenter=0.0, vmax=resolved_vmax)

    fig = plt.figure(figsize=figsize, dpi=200, facecolor=NEUTRALS["bg"])
    ax = fig.add_axes([0.215, 0.205, 0.740, 0.655])
    cax = fig.add_axes([0.275, 0.095, 0.620, 0.032])

    img = ax.imshow(full, cmap=cmap, norm=norm, aspect="auto", interpolation="nearest")
    ax.set_yticks(np.arange(len(r_labels)))
    ax.set_yticklabels(r_labels, fontsize=7.8)
    ax.set_xticks(np.arange(len(c_labels)))
    ax.set_xticklabels(c_labels, fontsize=7.8)
    ax.xaxis.tick_top()
    ax.tick_params(axis="x", which="major", length=0, pad=4.5)
    ax.tick_params(axis="y", which="major", length=0, pad=3.5)

    for spine in ax.spines.values():
        spine.set_visible(True)
        spine.set_color(NEUTRALS["spine"])
        spine.set_linewidth(0.75)

    for r in range(full.shape[0]):
        for c in range(full.shape[1]):
            val = full[r, c]
            txt = "NA" if not np.isfinite(val) else f"{val:+.1f}"
            ink = NEUTRALS["zero"] if not np.isfinite(val) else adaptive_text_color(cmap(norm(val)))
            weight = "bold" if add_marginals and (r == full.shape[0] - 1 or c == full.shape[1] - 1) else "normal"
            ax.text(c, r, txt, ha="center", va="center", fontsize=7.4, fontweight=weight, color=ink)

    for brk in row_group_breaks:
        ax.axhline(brk - 0.5, color="#AFAFAF", linewidth=0.70, zorder=4)

    if add_marginals:
        ax.axhline(full.shape[0] - 1.5, color=NEUTRALS["spine"], linewidth=1.00, zorder=5)
        ax.axvline(full.shape[1] - 1.5, color=NEUTRALS["spine"], linewidth=1.00, zorder=5)

    cbar = fig.colorbar(img, cax=cax, orientation="horizontal")
    cbar.set_label(cbar_label, fontsize=8.2, labelpad=2.5)
    cbar.ax.tick_params(labelsize=7.6, length=2.2, width=0.65, pad=2.0)
    cbar.outline.set_edgecolor(NEUTRALS["spine"])
    cbar.outline.set_linewidth(0.65)
    return fig


def plot_stacked_composition(
    group_labels: Sequence[str],
    class_labels: Sequence[str],
    percentages: Any,
    sample_counts: Sequence[int],
    *,
    xlabel: str = "Composition (%)",
    min_inline_pct: float = 8.0,
    figsize: tuple[float, float] = (6.40, 2.85),
) -> Any:
    """Archetype 5: 100% Horizontal Stacked Composition Bar Chart with sample counts."""
    _, plt, np = _mpl()
    from matplotlib.patches import Patch

    apply_academic_style(base_fontsize=8.4)
    pct = np.asarray(percentages, dtype=float)
    row_sums = pct.sum(axis=1, keepdims=True)
    pct = np.where(row_sums > 0, 100.0 * pct / row_sums, 0.0)

    fig = plt.figure(figsize=figsize, dpi=200, facecolor=NEUTRALS["bg"])
    ax = fig.add_axes([0.155, 0.185, 0.695, 0.670])

    y_pos = np.arange(len(group_labels), dtype=float)[::-1]
    left = np.zeros(len(group_labels), dtype=float)
    legend_handles: list[Any] = []

    for c_idx, cls_name in enumerate(class_labels):
        color = COHORT_PALETTE[c_idx % len(COHORT_PALETTE)]["color"]
        vals = pct[:, c_idx]
        ax.barh(
            y_pos,
            vals,
            left=left,
            height=0.60,
            color=color,
            edgecolor=NEUTRALS["bg"],
            linewidth=0.85,
            zorder=2,
        )
        rgb = hex_to_rgb(color)
        txt_ink = adaptive_text_color((*rgb, 1.0))
        for r_idx, (yi, width, x0) in enumerate(zip(y_pos, vals, left)):
            if width >= min_inline_pct:
                ax.text(
                    x0 + 0.5 * width,
                    yi,
                    f"{width:.0f}%",
                    ha="center",
                    va="center",
                    fontsize=7.6,
                    color=txt_ink,
                    zorder=4,
                )
        left = left + vals
        legend_handles.append(Patch(facecolor=color, edgecolor=NEUTRALS["bg"], linewidth=0.6, label=cls_name))

    for yi, count in zip(y_pos, sample_counts):
        ax.text(
            101.8,
            yi,
            f"n = {count:,}",
            ha="left",
            va="center",
            fontsize=8.0,
            color=NEUTRALS["ink_soft"],
            clip_on=False,
        )

    ax.set_yticks(y_pos)
    ax.set_yticklabels(list(group_labels))
    ax.set_xlim(0.0, 100.0)
    ax.set_ylim(-0.60, len(group_labels) - 0.40)
    ax.set_xticks([0, 20, 40, 60, 80, 100])
    style_axis(ax, xlabel=xlabel, ylabel="", grid_axis="x")
    ax.tick_params(axis="y", length=0, pad=4.0)

    ax.legend(
        handles=legend_handles,
        loc="lower center",
        bbox_to_anchor=(0.50, 1.03),
        ncol=len(legend_handles),
        frameon=False,
        fontsize=8.2,
        handlelength=1.10,
        handletextpad=0.32,
        columnspacing=0.95,
        borderaxespad=0.0,
    )
    return fig


def plot_spectral_quantile_curve(
    freqs_hz: Sequence[float],
    cluster_curves: Mapping[str, tuple[Sequence[float], Sequence[float], Sequence[float]]],
    *,
    band_guides: Sequence[tuple[float, float, str]] = (
        (0.5, 4.0, r"$\delta$"),
        (4.0, 8.0, r"$\theta$"),
        (8.0, 12.0, r"$\alpha$"),
        (12.0, 16.0, r"$\sigma$"),
        (16.0, 30.0, r"$\beta$"),
    ),
    xlabel: str = "Frequency (Hz)",
    ylabel: str = r"Power spectral density ($\mu\mathrm{V}^2/\mathrm{Hz}$)",
    figsize: tuple[float, float] = (6.20, 2.85),
) -> Any:
    """Archetype 6: Log-Y Spectral / Frequency-Domain Median + 35-65th Quantile Ribbon."""
    _, plt, np = _mpl()

    apply_academic_style(base_fontsize=8.4)
    f = np.asarray(freqs_hz, dtype=float)
    fig = plt.figure(figsize=figsize, dpi=200, facecolor=NEUTRALS["bg"])
    ax = fig.add_axes([0.130, 0.185, 0.835, 0.675])

    handles: list[Any] = []
    ymin_seen, ymax_seen = math.inf, -math.inf

    for idx, (label, (med, q_lo, q_hi)) in enumerate(cluster_curves.items()):
        color = COHORT_PALETTE[idx % len(COHORT_PALETTE)]["color"]
        m_arr = np.asarray(med, dtype=float)
        lo_arr = np.asarray(q_lo, dtype=float)
        hi_arr = np.asarray(q_hi, dtype=float)
        ymin_seen = min(ymin_seen, float(lo_arr.min()))
        ymax_seen = max(ymax_seen, float(hi_arr.max()))

        ax.fill_between(f, lo_arr, hi_arr, color=color, alpha=0.19, linewidth=0.0, zorder=1)
        ln = ax.plot(f, m_arr, color=color, linewidth=1.35, label=label, zorder=3 + 0.1 * idx)[0]
        handles.append(ln)

    ax.set_yscale("log")
    ax.set_xlim(float(f.min()), float(f.max()))
    ax.set_ylim(ymin_seen * 0.30, ymax_seen * 2.50)
    style_axis(ax, xlabel=xlabel, ylabel=ylabel)

    seen_edges: set[float] = set()
    for lo_hz, hi_hz, band_label in band_guides:
        if lo_hz > float(f.min()) and lo_hz not in seen_edges:
            ax.axvline(lo_hz, color="#C8C8C8", linewidth=0.65, linestyle=":", zorder=1)
            seen_edges.add(lo_hz)
        mid_x = 0.5 * (lo_hz + hi_hz)
        ax.text(
            mid_x,
            ymax_seen * 1.85,
            band_label,
            ha="center",
            va="top",
            fontsize=8.0,
            color=NEUTRALS["zero"],
        )

    ax.text(
        0.985,
        0.045,
        "Median & 35–65th pct.",
        transform=ax.transAxes,
        ha="right",
        va="bottom",
        fontsize=7.6,
        color=NEUTRALS["zero"],
    )

    ax.legend(
        handles=handles,
        loc="lower center",
        bbox_to_anchor=(0.50, 1.025),
        ncol=len(handles),
        frameon=False,
        fontsize=8.2,
        handlelength=1.40,
        handletextpad=0.30,
        columnspacing=0.90,
        borderaxespad=0.0,
    )
    return fig


def plot_horizontal_ci_bars(
    bars: Sequence[HorizontalCIBar],
    *,
    reference_value: float | None = None,
    reference_label: str = "Full reference",
    xlabel: str = "Subject-mean Macro-F1 (%)",
    x_base: float | None = None,
    figsize: tuple[float, float] = (4.20, 2.85),
) -> Any:
    """Archetype 7: Soft-Filled Horizontal Control Bars + Mean ± 95% CI Errorbars."""
    _, plt, np = _mpl()
    from matplotlib.lines import Line2D
    from matplotlib.ticker import MaxNLocator

    apply_academic_style(base_fontsize=8.4)
    fig = plt.figure(figsize=figsize, dpi=200, facecolor=NEUTRALS["bg"])
    ax = fig.add_axes([0.270, 0.185, 0.690, 0.680])

    y_pos = np.arange(len(bars), dtype=float)[::-1]
    min_lo = min(b.ci_low for b in bars)
    max_hi = max(b.ci_high for b in bars)
    base = float(x_base) if x_base is not None else math.floor(min_lo - 1.5)
    span = max(max_hi - base, 1.0)

    for yi, bar in zip(y_pos, bars):
        ax.barh(
            yi,
            bar.mean - base,
            left=base,
            height=0.60,
            facecolor=bar.fill_color,
            edgecolor=bar.edge_color,
            linewidth=0.80,
            zorder=2,
        )
        ax.errorbar(
            bar.mean,
            yi,
            xerr=[[bar.mean - bar.ci_low], [bar.ci_high - bar.mean]],
            fmt="o",
            color=bar.edge_color,
            ecolor=bar.edge_color,
            elinewidth=0.90,
            capsize=1.8,
            capthick=0.85,
            markersize=3.6,
            markerfacecolor=NEUTRALS["bg"],
            markeredgecolor=bar.edge_color,
            markeredgewidth=0.90,
            zorder=4,
        )
        ax.text(
            bar.ci_high + 0.025 * span,
            yi,
            f"{bar.mean:.2f}",
            ha="left",
            va="center",
            fontsize=7.6,
            color=NEUTRALS["ink"],
            zorder=5,
        )

    leg_handles = [
        Line2D(
            [],
            [],
            linestyle="-",
            marker="o",
            markersize=3.8,
            linewidth=0.90,
            color=NEUTRALS["neutral_edge"],
            markerfacecolor=NEUTRALS["bg"],
            markeredgecolor=NEUTRALS["neutral_edge"],
            markeredgewidth=0.90,
            label="Mean ± 95% CI",
        )
    ]
    if reference_value is not None:
        ax.axvline(
            reference_value,
            color=DIAGNOSTIC_PALETTE["positive"]["line"],
            linewidth=0.90,
            linestyle=(0, (3.0, 2.2)),
            zorder=3,
        )
        leg_handles.append(
            Line2D(
                [],
                [],
                linestyle=(0, (3.0, 2.2)),
                linewidth=0.90,
                color=DIAGNOSTIC_PALETTE["positive"]["line"],
                label=reference_label,
            )
        )

    ax.set_yticks(y_pos)
    ax.set_yticklabels([b.label for b in bars])
    ax.set_xlim(base, max_hi + 0.16 * span)
    ax.set_ylim(-0.65, len(bars) - 0.15)
    ax.xaxis.set_major_locator(MaxNLocator(nbins=5))
    style_axis(ax, xlabel=xlabel, ylabel="", grid_axis="x")
    ax.tick_params(axis="y", length=0, pad=3.5)

    ax.legend(
        handles=leg_handles,
        loc="lower center",
        bbox_to_anchor=(0.50, 1.02),
        ncol=len(leg_handles),
        frameon=False,
        fontsize=8.0,
        handlelength=1.40,
        handletextpad=0.30,
        columnspacing=0.95,
        borderaxespad=0.0,
    )
    return fig


# =============================================================================
# 6. Automated Layout, Collision, and Contrast Auditor
# =============================================================================
def _bboxes_overlap(a: Any, b: Any, pad_px: float = 0.0) -> bool:
    return not (
        a.x1 <= b.x0 + pad_px
        or b.x1 <= a.x0 + pad_px
        or a.y1 <= b.y0 + pad_px
        or b.y1 <= a.y0 + pad_px
    )


def audit_figure(
    fig: Any,
    *,
    require_square: bool = False,
    min_fontsize: float | None = None,
    check_text_overlap: bool = True,
    palette_to_verify: Sequence[str] | None = None,
    warn: bool = False,
) -> list[str]:
    """Audit canvas clipping, text/legend overlap, square panels, fonts, and WCAG contrast."""
    from matplotlib.text import Text

    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_bbox = fig.bbox
    issues: list[str] = []

    if palette_to_verify:
        low = {
            c: round(contrast_ratio(c, NEUTRALS["bg"]), 2)
            for c in palette_to_verify
            if contrast_ratio(c, NEUTRALS["bg"]) < 4.5
        }
        if low:
            issues.append(f"colors below WCAG 4.5:1 contrast on white: {low}")

    if require_square:
        for idx, ax in enumerate(fig.axes, start=1):
            pos = ax.get_position()
            w_in = pos.width * fig.get_figwidth()
            h_in = pos.height * fig.get_figheight()
            if abs(w_in - h_in) > 0.025:
                issues.append(f"panel {idx} is not physically square ({w_in:.3f} x {h_in:.3f} in)")

    if min_fontsize is not None:
        undersized = sorted(
            {
                t.get_text()
                for t in fig.findobj(match=Text)
                if t.get_visible() and t.get_text().strip() and t.get_fontsize() < min_fontsize - 1e-6
            }
        )
        if undersized:
            issues.append(f"text below {min_fontsize:.1f} pt: {undersized}")

    # Collect visible boundary-checked artists
    checked_artists: list[tuple[str, Any]] = []
    for idx, ax in enumerate(fig.axes, start=1):
        for label_name, artist in (("xlabel", ax.xaxis.label), ("ylabel", ax.yaxis.label)):
            if artist.get_visible() and artist.get_text().strip():
                checked_artists.append((f"ax{idx}.{label_name}", artist))
        for t in ax.texts:
            if t.get_visible() and t.get_text().strip():
                checked_artists.append((f"ax{idx}.text({t.get_text()[:18]!r})", t))
        leg = ax.get_legend()
        if leg is not None and leg.get_visible():
            checked_artists.append((f"ax{idx}.legend", leg))

    for t in fig.texts:
        if t.get_visible() and t.get_text().strip():
            checked_artists.append((f"fig.text({t.get_text()[:18]!r})", t))
    for l_idx, leg in enumerate(fig.legends, start=1):
        if leg.get_visible():
            checked_artists.append((f"fig.legend{l_idx}", leg))

    bboxes: list[tuple[str, Any]] = []
    for name, artist in checked_artists:
        bb = artist.get_window_extent(renderer=renderer)
        if bb.width <= 0 or bb.height <= 0:
            continue
        if (
            bb.x0 < fig_bbox.x0 - 1.5
            or bb.y0 < fig_bbox.y0 - 1.5
            or bb.x1 > fig_bbox.x1 + 1.5
            or bb.y1 > fig_bbox.y1 + 1.5
        ):
            issues.append(f"artist clipped outside canvas: {name}")
        bboxes.append((name, bb))

    if check_text_overlap:
        for i in range(len(bboxes)):
            n1, b1 = bboxes[i]
            for j in range(i + 1, len(bboxes)):
                n2, b2 = bboxes[j]
                if _bboxes_overlap(b1, b2, pad_px=1.0):
                    issues.append(f"bounding-box collision between {n1} and {n2}")

    if issues and warn:
        warnings.warn("Academic figure audit issues:\n- " + "\n- ".join(issues), stacklevel=2)
    return issues


# =============================================================================
# 7. Dual Vector + Raster Publication Exporter
# =============================================================================
def save_publication_figure(
    fig: Any,
    output_dir: str | Path,
    stem: str,
    *,
    formats: Sequence[str] = ("pdf", "png"),
    png_dpi: int = 600,
    grayscale_preview: bool = False,
) -> dict[str, Path]:
    """Save figure cleanly in vector PDF/SVG and high-DPI raster PNG formats."""
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    saved: dict[str, Path] = {}

    for fmt in dict.fromkeys(f.lower() for f in formats):
        path = out_dir / f"{stem}.{fmt}"
        kwargs: dict[str, Any] = {
            "facecolor": NEUTRALS["bg"],
            "edgecolor": "none",
            "bbox_inches": None,
            "pad_inches": 0.0,
        }
        if fmt == "png":
            kwargs["dpi"] = png_dpi
        fig.savefig(path, format=fmt, **kwargs)
        saved[fmt] = path

    if grayscale_preview and "png" in saved:
        from PIL import Image

        gray_path = out_dir / f"{stem}_grayscale.png"
        with Image.open(saved["png"]) as img:
            img.convert("L").save(gray_path, dpi=(png_dpi, png_dpi))
        saved["grayscale"] = gray_path

    return saved
