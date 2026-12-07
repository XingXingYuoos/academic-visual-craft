# Technical Schematic and Architecture Diagram Rules

## Contents

- [Two Canonical Paper Diagram Roles](#two-canonical-paper-diagram-roles)
- [Four Post-Review Aesthetic Guardrails](#four-post-review-aesthetic-guardrails)
- [Figure 1: Page-1 Motivation Teaser Blueprint](#figure-1-page-1-motivation-teaser-blueprint)
- [Figure 2: Double-Column Swimlane Overview Blueprint](#figure-2-double-column-swimlane-overview-blueprint)
- [Typography, Arrows, and Color Discipline](#typography-arrows-and-color-discipline)
- [Self-Contained Caption and Legend Audit](#self-contained-caption-and-legend-audit)

---

## Two Canonical Paper Diagram Roles

Strong empirical papers use exactly two high-leverage conceptual diagrams—each built around concrete physical/data metaphors rather than generic nested boxes:

1. **Figure 1 — Motivation Teaser (Page 1, Top-Right Single Column)**: lets a busy reviewer grasp the core empirical phenomenon and design principle in **5 seconds** before finishing the Introduction.
2. **Figure 2 — Method Overview Swimlane (Page 2/3, Full Double-Column Width)**: maps data flow, frozen vs. trainable modules, and explicit branching paths in **10 seconds** without forcing the reader to decode prose.

---

## Four Post-Review Aesthetic Guardrails

Distilled directly from rigorous peer-review audits of complex ML manuscripts, these four rules prevent information overload and protocol ambiguity:

### Guardrail 1: Hard Cap of <= 4 Core Semantic Colors + Generous Whitespace

- Never assign a distinct rainbow hue to every box. Limit the entire diagram to **at most 4 semantic pastel colors** (plus neutral slate gray `#F5F5F7` / `#6E6E6E` for shared infrastructure):
  - **Soft Sky** (`#EBF4FA` fill, `#1F7AB2` border): source inputs, primary data stream, or matched group A.
  - **Soft Mint** (`#E7F4EC` fill, `#418556` border): positive intervention, calibration, or target output.
  - **Soft Lavender** (`#EFE4F7` fill, `#8052B2` border): learned structure, prototypes, or latent representations.
  - **Soft Apricot** (`#FBF0E4` fill, `#B35D1F` border): alternate branch, mismatch, or boundary case.
- Leave **at least 25–30% open `#FFFFFF` breathing space** across the canvas; never pack paragraphs of prose into rounded rectangles.

### Guardrail 2: Strictly Horizontal Mathematics (Zero Vertical Equations)

- **Every mathematical symbol, formula, and operator must be typeset horizontally.**
- Never rotate equations `90°`, stack fraction glyphs vertically along narrow connector arrows, or squeeze superscripts inside tiny icon circles.
- If an equation cannot fit horizontally with clean padding inside a diagram box, move the formula to the Method text and label the box with a concise operational phrase plus a single symbol (e.g., `Phase-preserving scaling (α)`).

### Guardrail 3: Explicit Mutually Exclusive Fork Boxes (`Path A vs. Path B`)

- Whenever a framework supports two distinct integration modes or protocol regimes (for example, *Source-Only Environment Reorganization* vs. *Target-Conditioned Inference Calibration*), **never draw ambiguous parallel arrows that look like a single sequential pipeline**.
- Draw an explicit **fork container / decision badge** labeled clearly (e.g., `Select Integration Path: Path A (Source-Only) OR Path B (Unlabeled Target)`), and state the exact information-access boundary inside each lane header.
- Give the two paths distinct operational names (e.g., `Method-Env` vs. `Method-Cal`) rather than overloading one ambiguous label.

### Guardrail 4: Full Self-Containment and Zero Confounded Visual Metrics

- Expand every acronym on first appearance in the caption or diagram legend (`PSG`, `DG`, `LODO`, etc.) so cross-domain reviewers never guess domain jargon.
- Clearly distinguish **Training / Source-Only** vs. **Inference / Target-Side** stages (e.g., solid arrows for data flow, dashed arrows for frozen lookup, snowflake icon or `[Frozen]` pill for fixed parameters).
- Never illustrate a confounded dual-variable contrast (a metric that simultaneously varies two experimental factors) in the motivation teaser; keep each panel testing one clean comparison.

---

## Figure 1: Page-1 Motivation Teaser Blueprint

- **Placement & Size**: Top-right of Page 1 (`width = 0.98\columnwidth`, ~`3.3–3.5 in` wide × `2.2–2.6 in` tall).
- **3-Beat Visual Narrative** (`(a)` → `(b)` → `(c)` stacked or compact 3-column flow):
  1. **(a) Conventional Assumption Breaks**: show subjects inside the same dataset/cohort carrying visibly distinct physical signatures (mini waveforms, spectra, or feature glyphs) with **unequal transfer arrows** (thin vs. thick).
  2. **(b) Governing Structure Revealed**: re-link source and target subjects by signature similarity; arrow thickness visibly tracks similarity rather than dataset box color.
  3. **(c) Conditional Principle**: regroup similar subjects across datasets into coherent operational groups for conditional generalization.
- **Visual Encoding Rule**: encode quantitative strength intuitively via **arrow stroke width** (and state *"Arrow thickness denotes transfer gain"* in the caption).

---

## Figure 2: Double-Column Swimlane Overview Blueprint

- **Placement & Size**: Full double-column width (`width = 0.98\textwidth`, ~`7.0–7.16 in` wide × `2.6–3.4 in` tall).
- **Swimlane Anatomy**:
  - **Left Stage (Shared Source-Side Construction)**: compact physical imagery (mini signal/spectrum thumbnails → feature cluster cloud → fixed prototypes/groups).
  - **Center Explicit Fork**: prominent vertical/angled fork clearly splitting into **Path A** (upper swimlane) and **Path B** (lower swimlane) with explicit `Either / Or` indicator.
  - **Right Stage (Inference / Protocol Boundary)**: clearly shaded or framed inference zone stating exactly what is frozen and what unlabeled target input (if any) enters at test time.
  - **Bottom Unified Legend Bar**: a thin, centered horizontal strip decoding line styles (trainable update vs. frozen lookup), node colors, and symbols (`<= 5` compact entries).

---

## Typography, Arrows, and Color Discipline

| Element | Recommended Spec |
|---|---|
| Font family | Times New Roman / STIX Serif (matching paper body) or clean geometric sans only when building vector SVGs for slide decks |
| Minimum text size at print scale | `7.5 pt` for annotations; `8.5–9.0 pt` for box titles; `9.0 pt` bold for `(a)/(b)/(c)` tags |
| Container corners | Consistent rounded rectangles (`rx = 6–8 pt` at 7 in scale), crisp `0.80–1.0 pt` muted border |
| Connectors | Orthogonal or smooth cubic Bezier arrows (`0.85–1.1 pt`, `#555555` or semantic border hue), clean `-|>` heads (`mutation_scale = 7.5–9.0`), never crossing over text |
| Vector format | Author in clean vector (`SVG` / `PDF` via Matplotlib, TikZ, or Draw.io/Figma exported to vector PDF with embedded fonts); never paste low-DPI screenshots |

---

## Self-Contained Caption and Legend Audit

Before finalizing Figure 1 or Figure 2, run this 6-point check:

1. Can a reviewer outside your subfield identify the problem and both integration paths in **<= 10 seconds**?
2. Are there **<= 4 core semantic colors** across the entire figure?
3. Is **every mathematical expression strictly horizontal**?
4. Are **Path A and Path B** visibly marked as distinct/mutually exclusive choices with explicit information-access boundaries?
5. Are **frozen vs. trainable** components and **training vs. inference** stages unambiguously separated?
6. Does the caption expand every acronym and explain every visual encoding (arrow thickness, line dash, node color)?
