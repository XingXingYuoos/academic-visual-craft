# Academic Web-UI Taste: Apple × Linear Optical-Lacquer System

## Contents

- [Design Philosophy](#design-philosophy)
- [Complete CSS Design Tokens](#complete-css-design-tokens)
- [Surface Hierarchy and Borderless Depth](#surface-hierarchy-and-borderless-depth)
- [Typography Stack (Self-Hosted SIL OFL-1.1)](#typography-stack-self-hosted-sil-ofl-11)
- [Component Grammar](#component-grammar)
- [Revision and Diff Semantics](#revision-and-diff-semantics)
- [Anti-Patterns Strictly Forbidden](#anti-patterns-strictly-forbidden)

---

## Design Philosophy

Academic tools—manuscript revision workbenches, experiment inspection dashboards, interactive HTML reports, and paper companion demos—should feel like **precision optical instruments**, not marketing landing pages:

- **Pure white porcelain canvas (`#FFFFFF`)** with **borderless soft-gray functional zones (`#F5F5F7`)** and **nested white sub-cards (`#FFFFFF`)**.
- **Zero heavy drop shadows on static cards**; hierarchy comes from tonal surface contrast, concentric radii, and hairline dividers (`rgba(0, 0, 0, 0.068)`).
- **Single-voltage accent blue (`#0071E3`)**: keep chrome quiet so accent color and semantic diff marks carry immediate informational authority.
- **High-contrast titanium charcoal ink (`#1D1D1F`, 16.8:1)** paired with WCAG AA muted metadata (`#6E6E73`).

---

## Complete CSS Design Tokens

Drop this `:root` token block directly into any academic web workbench or inline HTML artifact:

```css
:root {
  /* Surfaces */
  --al-bg: #ffffff;
  --al-surface: #f5f5f7;
  --al-surface-2: #ebebf0;
  --al-surface-hover: #eaeaef;
  --al-elevated: #ffffff;
  --al-hairline: rgba(0, 0, 0, 0.068);
  --al-hairline-strong: rgba(0, 0, 0, 0.12);

  /* Ink Hierarchy */
  --al-ink-1: #1d1d1f;       /* 16.8:1 primary text */
  --al-ink-2: #515154;       /* secondary prose */
  --al-ink-3: #6e6e73;       /* WCAG AA captions & metadata */
  --al-ink-4: #86868b;       /* subtle separators & placeholders */

  /* Single-Voltage Accent */
  --al-accent: #0071e3;
  --al-accent-hover: #0077ed;
  --al-accent-soft: rgba(0, 113, 227, 0.085);
  --al-link: #0066cc;

  /* Semantic Status & Diff Tokens */
  --al-red: #d70015;
  --al-red-bg: rgba(215, 0, 21, 0.085);
  --al-red-border: rgba(215, 0, 21, 0.18);
  --al-green: #16794f;
  --al-green-bg: rgba(22, 121, 79, 0.09);
  --al-amber: #a85d00;
  --al-amber-bg: rgba(196, 118, 0, 0.10);

  /* Concentric Radii */
  --al-r-lg: 20px;           /* outer workspace panes */
  --al-r-md: 16px;           /* floating menus & primary cards */
  --al-r-sm: 12px;           /* nested sub-cards & inputs */
  --al-r-xs: 8px;            /* compact badges & code blocks */
  --al-r-pill: 999px;        /* buttons, tabs, status pills */

  /* Optical Motion & Typography */
  --al-ease: cubic-bezier(0.22, 1, 0.36, 1);
  --font-sans: 'Inter', 'Noto Sans SC', -apple-system, BlinkMacSystemFont, "PingFang SC", "Helvetica Neue", sans-serif;
  --font-serif: 'Noto Serif SC', Georgia, serif;
  --font-mono: 'Fragment Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;

  font-family: var(--font-sans);
  color: var(--al-ink-1);
  font-size: 14px;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  text-rendering: optimizeLegibility;
}
```

---

## Surface Hierarchy and Borderless Depth

Layer visual elements through subtle tonal contrast rather than dark outlines:

| Elevation Level | Background | Border | Shadow | Example |
|---|---|---|---|---|
| **0 · Canvas** | `#FFFFFF` | None | None | Document body, main scroll plane |
| **1 · Functional Zone** | `#F5F5F7` | None (borderless) | None | Sidebars, review drawers, stat trays |
| **2 · Nested Sub-Card** | `#FFFFFF` | None or `1px solid var(--al-hairline)` | None | Editable paragraph block, metric card |
| **3 · Frosted Bar** | `rgba(255, 255, 255, 0.86)` + `backdrop-filter: saturate(180%) blur(20px)` | Bottom `1px solid var(--al-hairline)` | None | Sticky top navigation (`62px` height) |
| **4 · Floating Popover** | `rgba(255, 255, 255, 0.96)` + `backdrop-filter: saturate(180%) blur(24px)` | `1px solid rgba(0, 0, 0, 0.075)` | `0 18px 48px rgba(0,0,0,0.11), 0 3px 10px rgba(0,0,0,0.04)` | Action menus, modals |

Maintain **concentric corner radii**: when a nested card (`12px`) sits inside an outer zone (`20px`) with `8px` padding, `r_inner + padding == r_outer`, producing visually seamless curvature.

---

## Typography Stack (Self-Hosted SIL OFL-1.1)

For reproducible, offline-safe academic tools (zero Google Fonts runtime requests that break in air-gapped lab networks):

- **UI Sans**: `Inter` (variable `100–900`) paired with `Noto Sans SC` for crisp CJK support.
- **Manuscript / Prose Preview**: `Noto Serif SC` + `Georgia` serif for long-form paper text inspection.
- **Metrics, IDs, Paths, & LaTeX Snippets**: `Fragment Mono` (`font-variant-numeric: tabular-nums` on every KPI and table column so digits align vertically without jitter).
- **Optical kerning**: tighten display headings slightly (`letter-spacing: -0.025em` on titles, `-0.01em` on pill controls).

---

## Component Grammar

- **Buttons (Pill Grammar)**: `border-radius: 999px`, `height: 34px` (`28px` compact), `font-weight: 550`, `active` micro-press `transform: scale(0.985)`:
  - *Primary*: `--al-accent` background, `#FFFFFF` ink (at most ONE primary action visible per view).
  - *Subtle*: `--al-surface` background, `--al-ink-1` ink, hover `--al-surface-hover`.
  - *Quiet*: transparent background, `--al-ink-2` ink, hover `--al-surface`.
- **Section Tabs**: pill chips (`32px` height); active tab switches to solid `--al-ink-1` (`#1D1D1F`) with `#FFFFFF` text and subtle translucent count badge (`rgba(255,255,255,0.18)`).
- **Icons**: crisp monochrome SVG line icons ONLY—`15×15 px` (`13×13 px` compact), `stroke: currentColor`, `fill: none`, `stroke-width: 1.7`, `stroke-linecap: round`, `stroke-linejoin: round`.
- **Focus Accessibility**: visible keyboard ring `outline: 2.5px solid rgba(0, 113, 227, 0.48); outline-offset: 2px;` on every interactive control (`:focus-visible`).

---

## Revision and Diff Semantics

For paper revision workbenches and peer-review trackers, enforce instant scannability:

- **Original text targeted for revision**: crimson `#D70015` (optionally on `--al-red-bg` subtle highlight), keeping strike-through or clean inline callouts uncluttered.
- **Revised replacement text**: high-contrast titanium charcoal `#1D1D1F` at `font-weight: 700` so every accepted edit pops immediately against surrounding regular-weight (`400`) prose.
- **Verification states**: Green (`#16794F` on `--al-green-bg`) for verified/compiled, Amber (`#A85D00` on `--al-amber-bg`) for pending review, Red (`#D70015` on `--al-red-bg`) for failed/blocked.

---

## Anti-Patterns Strictly Forbidden

- **No AI 3D clip-art, glowing orbs, glossy glassmorphism blobs, or purple-pink SaaS hero gradients.**
- **No decorative emojis** in buttons, section headers, or table badges—use `1.7px` stroke monochrome SVGs or clean typographic labels.
- **No heavy box shadows (`0 8px 30px`) on static cards** or dark `1px solid #CCC` wireframe grids.
- **No multiple competing accent hues** in navigation chrome; reserve saturated accents strictly for data semantics and one primary CTA.
- **No unformatted variable-width numerals** in metric tables—always apply `font-family: var(--font-mono)` or `font-variant-numeric: tabular-nums`.
