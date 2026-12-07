from __future__ import annotations

import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "academic-visual-craft"
SCRIPTS_DIR = SKILL_DIR / "scripts"
ASSETS_DIR = ROOT / "assets"

if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import academic_plot_kit as apk  # noqa: E402
import latex_table_builder as ltb  # noqa: E402
import generate_demo_gallery as gdg  # noqa: E402

HAS_MPL = importlib.util.find_spec("matplotlib") is not None and importlib.util.find_spec("numpy") is not None


class SkillStructureAndReadmeTests(unittest.TestCase):
    def test_required_files_exist(self) -> None:
        required = (
            ROOT / "README.md",
            ROOT / "README.zh-CN.md",
            ROOT / "LICENSE",
            ROOT / ".gitignore",
            SKILL_DIR / "SKILL.md",
            SKILL_DIR / "agents" / "openai.yaml",
            SKILL_DIR / "references" / "palettes-and-typography.md",
            SKILL_DIR / "references" / "chart-archetypes.md",
            SKILL_DIR / "references" / "latex-tables.md",
            SKILL_DIR / "references" / "schematic-diagrams.md",
            SKILL_DIR / "references" / "academic-ui-taste.md",
            SCRIPTS_DIR / "academic_plot_kit.py",
            SCRIPTS_DIR / "latex_table_builder.py",
            SCRIPTS_DIR / "generate_demo_gallery.py",
            SKILL_DIR / "templates" / "latex_tables_template.tex",
        )
        for path in required:
            self.assertTrue(path.is_file(), f"Missing required file: {path}")

    def test_demo_assets_exist_and_are_nonempty(self) -> None:
        expected_pngs = (
            "demo_multipanel_sensitivity.png",
            "demo_paired_identity_scatter.png",
            "demo_param_performance_jump.png",
            "demo_diverging_heatmap.png",
            "demo_stacked_composition.png",
            "demo_spectral_quantile_curve.png",
            "demo_tables_preview.png",
        )
        for name in expected_pngs:
            path = ASSETS_DIR / name
            self.assertTrue(path.is_file(), f"Missing rendered preview asset: {name}")
            self.assertGreater(path.stat().st_size, 5_000, f"Preview asset suspiciously small: {name}")

    def test_skill_frontmatter_and_openai_yaml(self) -> None:
        skill_text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        self.assertLessEqual(len(skill_text.splitlines()), 300)
        match = re.match(r"^---\n(.*?)\n---\n", skill_text, re.DOTALL)
        self.assertIsNotNone(match)
        fm = match.group(1)
        self.assertRegex(fm, r"(?m)^name:\s*academic-visual-craft\s*$")
        self.assertRegex(fm, r"(?m)^description:\s*\S.+$")

        yaml_text = (SKILL_DIR / "agents" / "openai.yaml").read_text(encoding="utf-8")
        self.assertIn('display_name: "Academic Visual Craft"', yaml_text)
        self.assertIn("$academic-visual-craft", yaml_text)

    def test_markdown_links_and_reference_toc(self) -> None:
        link_re = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
        failures: list[str] = []
        for md in ROOT.rglob("*.md"):
            text = md.read_text(encoding="utf-8")
            for target in link_re.findall(text):
                clean = target.strip("<>").split("#", 1)[0]
                if not clean or re.match(r"^[a-z]+://", clean):
                    continue
                if not (md.parent / clean).resolve().exists():
                    failures.append(f"{md.relative_to(ROOT)} -> {target}")
        self.assertEqual([], failures)

        for ref in (SKILL_DIR / "references").glob("*.md"):
            text = ref.read_text(encoding="utf-8")
            if len(text.splitlines()) > 100:
                self.assertIn("## Contents", text, f"Missing ## Contents in {ref.name}")

    def test_bilingual_readme_parity(self) -> None:
        en = (ROOT / "README.md").read_text(encoding="utf-8")
        zh = (ROOT / "README.zh-CN.md").read_text(encoding="utf-8")
        self.assertIn("[简体中文](README.zh-CN.md)", en)
        self.assertIn("[English](README.md)", zh)

        def structural_counts(text: str) -> tuple[int, int, int]:
            headings = len(re.findall(r"(?m)^#{2,3} ", text))
            fences = len(re.findall(r"(?m)^```", text))
            img_refs = len(re.findall(r'assets/demo_[a-z_]+\.png', text))
            return headings, fences, img_refs

        self.assertEqual(structural_counts(en), structural_counts(zh))
        self.assertEqual(structural_counts(en)[2], 7)

    def test_public_redaction_hygiene(self) -> None:
        forbidden_patterns = (
            re.compile(r"[A-Za-z]:\\Users\\[^\s\"']+"),
            re.compile(r"/data/[a-zA-Z0-9._-]+/"),
            re.compile(r"\b10\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"),
            re.compile(r"\b192\.168\.\d{1,3}\.\d{1,3}\b"),
        )
        violations: list[str] = []
        for path in ROOT.rglob("*"):
            if not path.is_file() or path.suffix.lower() in {".png", ".pdf", ".jpg", ".svg", ".pyc", ".pyo"}:
                continue
            if ".git" in path.parts or "__pycache__" in path.parts or path.name == "test_visual_craft.py":
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            for pat in forbidden_patterns:
                if pat.search(text):
                    violations.append(f"{path.relative_to(ROOT)} matched {pat.pattern}")
        self.assertEqual([], violations)


class PaletteAndContrastTests(unittest.TestCase):
    HEX_RE = re.compile(r"^#[0-9A-Fa-f]{6}$")

    def test_all_hex_codes_valid(self) -> None:
        all_colors: list[str] = []
        all_colors.extend(apk.NEUTRALS.values())
        for group in apk.DIAGNOSTIC_PALETTE.values():
            all_colors.extend(group.values())
        for cohort in apk.COHORT_PALETTE:
            all_colors.extend((cohort["color"], cohort["fill"]))
        all_colors.extend(apk.METHOD_PALETTE_13)
        all_colors.append(apk.BOUNDARY_RING_COLOR)
        all_colors.extend(apk.DIVERGING_STOPS)
        for group in apk.PASTEL_DIAGRAM_PALETTE.values():
            all_colors.extend(group.values())
        all_colors.extend(apk.TABLE_COLORS.values())

        for color in all_colors:
            self.assertRegex(color, self.HEX_RE, f"Invalid hex color: {color!r}")

    def test_method_palette_13_meets_wcag_aa(self) -> None:
        self.assertEqual(len(apk.METHOD_PALETTE_13), 13)
        self.assertEqual(len(set(apk.METHOD_PALETTE_13)), 13)
        for color in apk.METHOD_PALETTE_13:
            ratio = apk.contrast_ratio(color, "#FFFFFF")
            self.assertGreaterEqual(ratio, 4.5, f"{color} contrast {ratio:.2f} < 4.5")

    def test_table_semantic_text_colors_meet_wcag_aa(self) -> None:
        for key in ("gain_green", "loss_red"):
            ratio = apk.contrast_ratio(apk.TABLE_COLORS[key], "#FFFFFF")
            self.assertGreaterEqual(ratio, 4.5)

    def test_disjoint_cohort_shapes_and_blending(self) -> None:
        standard = [c["marker"] for c in apk.COHORT_PALETTE]
        disjoint = [c["disjoint_marker"] for c in apk.COHORT_PALETTE]
        self.assertEqual(len(set(standard)), 5)
        self.assertEqual(len(set(disjoint)), 5)
        self.assertNotEqual(standard[:3], disjoint[:3])

        blended = apk.blend_toward("#0068A8", "#FFFFFF", 0.72)
        self.assertTrue(all(0.0 <= ch <= 1.0 for ch in blended))
        self.assertEqual(apk.adaptive_text_color((0.1, 0.1, 0.1, 1.0)), "#FFFFFF")
        self.assertEqual(apk.adaptive_text_color((0.95, 0.95, 0.95, 1.0)), apk.NEUTRALS["ink_soft"])


class LatexTableBuilderTests(unittest.TestCase):
    FOLDS = (("Fold I", "TD: A"), ("Fold II", "TD: B"), ("Fold III", "TD: C"))

    def test_main_benchmark_table_ci_mode(self) -> None:
        tex = ltb.build_main_benchmark_table(
            folds=self.FOLDS,
            groups=[
                {
                    "header": "Baselines",
                    "rows": [{"method": "Base-A", "means": [70.0, 68.0, 72.0], "cis": [0.5, 0.6, 0.4], "avg_ci": 0.3}],
                },
                {
                    "header": "Ours",
                    "rows": [
                        {
                            "method": "Ours-Full",
                            "means": [74.0, 72.0, 75.0],
                            "cis": [0.4, 0.5, 0.3],
                            "avg_ci": 0.25,
                            "highlight": True,
                        }
                    ],
                },
            ],
            caption="Synthetic benchmark.",
            label="tab:test_main",
        )
        self.assertEqual([], ltb.validate_latex_table(tex))
        self.assertIn(r"\methodrow", tex)
        self.assertIn(r"\textbf{74.00}", tex)
        self.assertIn(r"$\pm$", tex)

    def test_plug_and_play_ci_dagger_and_inline_delta_modes(self) -> None:
        groups = [
            {
                "header": "External Backbones",
                "pairs": [
                    {
                        "base_name": "Net-A",
                        "ours_name": "+ Ours",
                        "base_means": [65.0, 66.0, 67.0],
                        "base_cis": [0.7, 0.8, 0.6],
                        "base_avg_ci": 0.4,
                        "ours_means": [71.0, 65.5, 72.5],
                        "ours_cis": [0.5, 0.7, 0.5],
                        "ours_avg_ci": 0.3,
                        "sig_flags": [True, False, True],
                        "avg_sig": True,
                    }
                ],
            }
        ]
        tex_ci = ltb.build_plug_and_play_table(
            folds=self.FOLDS, groups=groups, caption="CI dagger test.", mode="ci_dagger"
        )
        self.assertEqual([], ltb.validate_latex_table(tex_ci))
        self.assertIn(r"\sigdag", tex_ci)
        self.assertNotIn(r"\pgup", tex_ci)

        tex_delta = ltb.build_plug_and_play_table(
            folds=self.FOLDS, groups=groups, caption="Delta test.", mode="inline_delta"
        )
        self.assertEqual([], ltb.validate_latex_table(tex_delta))
        self.assertIn(r"\pgup{+6.00}", tex_delta)
        self.assertIn(r"\pgdown{-0.50}", tex_delta)

    def test_ablation_matrix_and_validator_guards(self) -> None:
        tex = ltb.build_ablation_matrix_table(
            factor_headers=("B", "G", "P", "M"),
            rows=[
                {"config": "Baseline", "flags": [False, False, False, False], "score": 68.0},
                {"config": "Full", "flags": [False, False, True, True], "score": 74.5, "highlight": True},
            ],
            caption="Ablation.",
        )
        self.assertEqual([], ltb.validate_latex_table(tex))
        self.assertIn(r"\abyes", tex)
        self.assertIn(r"\abno", tex)
        self.assertIn(r"\textbf{74.50}", tex)

        bad_tex = r"\begin{table}\begin{tabular}{|l|c|}\toprule A & B \\ \bottomrule\end{tabular}\caption{x}\label{y}\end{table}"
        issues = ltb.validate_latex_table(bad_tex)
        self.assertTrue(any("vertical rule" in msg for msg in issues))

    def test_standalone_template_matches_builder_and_is_valid(self) -> None:
        template_path = SKILL_DIR / "templates" / "latex_tables_template.tex"
        tex = template_path.read_text(encoding="utf-8")
        self.assertEqual([], ltb.validate_latex_table(tex))
        self.assertIn(r"\definecolor{MethodRowTint}{RGB}{236,245,252}", tex)
        self.assertIn(r"\definecolor{GainGreen}{RGB}{0,100,80}", tex)
        self.assertIn(r"\definecolor{LossRed}{RGB}{155,28,28}", tex)
        self.assertEqual(tex.strip(), gdg.build_synthetic_tables_tex().strip())

    def test_cli_generates_valid_table_from_json(self) -> None:
        payload = {
            "factor_headers": ["A", "B"],
            "rows": [
                {"config": "Base", "flags": [False, False], "score": 70.0},
                {"config": "Full", "flags": [True, True], "score": 75.0, "highlight": True},
            ],
            "caption": "CLI ablation test.",
        }
        with tempfile.TemporaryDirectory() as tmp:
            in_json = Path(tmp) / "ablation.json"
            out_tex = Path(tmp) / "ablation.tex"
            in_json.write_text(json.dumps(payload), encoding="utf-8")
            proc = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / "latex_table_builder.py"),
                    "--input",
                    str(in_json),
                    "--kind",
                    "ablation",
                    "--output",
                    str(out_tex),
                ],
                capture_output=True,
                text=True,
                check=True,
            )
            self.assertEqual(proc.returncode, 0)
            self.assertEqual([], ltb.validate_latex_table(out_tex.read_text(encoding="utf-8")))


@unittest.skipUnless(HAS_MPL, "Matplotlib and NumPy are required for plotting tests")
class MatplotlibPlotKitTests(unittest.TestCase):
    def test_generate_all_six_demo_charts_and_export_dual_pdf_png(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            generated = gdg.generate_figures(out, formats=("pdf", "png"), png_dpi=150)
            self.assertEqual(len(generated), 6)
            for stem in generated:
                self.assertTrue((out / f"{stem}.pdf").is_file())
                self.assertTrue((out / f"{stem}.png").is_file())

    def test_horizontal_ci_bars_builder_and_audit(self) -> None:
        import matplotlib.pyplot as plt

        bars = [
            apk.HorizontalCIBar("Full pipeline", 74.2, 73.7, 74.7, "#418556", "#D9ECDF"),
            apk.HorizontalCIBar("Online 15m", 73.9, 73.4, 74.4, "#2B7A88", "#D6ECEF"),
            apk.HorizontalCIBar("Baseline", 68.5, 67.9, 69.1, "#6E6E6E", "#E6E6E6"),
        ]
        fig = apk.plot_horizontal_ci_bars(bars, reference_value=74.2, reference_label="Full (74.2%)")
        issues = apk.audit_figure(fig)
        plt.close(fig)
        self.assertEqual([], issues)

    def test_audit_figure_catches_clipping_and_low_contrast(self) -> None:
        import matplotlib.pyplot as plt

        apk.apply_academic_style()
        fig = plt.figure(figsize=(3.0, 2.0), dpi=100)
        ax = fig.add_axes([0.1, 0.1, 0.8, 0.8])
        ax.text(1.35, 0.5, "Clipped outside", transform=ax.transAxes)
        issues = apk.audit_figure(fig, require_square=True, palette_to_verify=["#CCCCCC"])
        plt.close(fig)
        self.assertTrue(any("WCAG" in msg for msg in issues))
        self.assertTrue(any("not physically square" in msg for msg in issues))
        self.assertTrue(any("clipped outside canvas" in msg for msg in issues))


if __name__ == "__main__":
    unittest.main()
