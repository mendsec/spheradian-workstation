"""Unit tests for the Spheradian-Workstation Cinnamon theme builder."""

import tempfile
import unittest
from pathlib import Path

from scripts.build_theme import build_theme, load_tokens

ROOT = Path(__file__).resolve().parent.parent
TOKENS_PATH = ROOT / "tokens" / "spheradian-workstation.json"


class TestThemeBuilder(unittest.TestCase):
    def test_tokens_contain_required_spheradian_and_workstation_keys(self) -> None:
        tokens = load_tokens(TOKENS_PATH)
        palette = tokens["palette"]
        self.assertEqual(palette["bgCanvas"], "#0B1020")
        self.assertEqual(palette["bgPanel"], "#141B2D")
        self.assertEqual(palette["bgElevated"], "#16284C")
        self.assertEqual(palette["line"], "#23304D")
        self.assertEqual(palette["textPrimary"], "#E8EDF5")
        self.assertEqual(palette["textMuted"], "#9AA7BD")
        self.assertEqual(palette["accentCyan"], "#4FD1C5")
        self.assertEqual(palette["accentBlue"], "#4C8DFF")
        self.assertEqual(palette["warnAmber"], "#F6C445")

        domains = tokens["trustDomains"]
        for name in ("CoreVault", "TrustedWork", "IsolatedApp", "UntrustedNet", "DisposableRed"):
            self.assertIn(name, domains)
            self.assertIn("hex", domains[name])
            self.assertIn("motif", domains[name])

    def test_build_theme_generates_all_cinnamon_gtk_and_metacity_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "Spheradian-Workstation"
            build_theme(TOKENS_PATH, out_dir)

            expected_files = [
                out_dir / "index.theme",
                out_dir / "cinnamon" / "cinnamon.css",
                out_dir / "gtk-3.0" / "gtk.css",
                out_dir / "gtk-4.0" / "gtk.css",
                out_dir / "metacity-1" / "metacity-theme-3.xml",
            ]
            for path in expected_files:
                self.assertTrue(path.is_file(), f"Missing generated file: {path}")
                self.assertGreater(path.stat().st_size, 100, f"File too small: {path}")

            cinnamon_css = (out_dir / "cinnamon" / "cinnamon.css").read_text(encoding="utf-8")
            self.assertIn("#0B1020", cinnamon_css)
            self.assertIn("#141B2D", cinnamon_css)
            self.assertIn("#4FD1C5", cinnamon_css)
            self.assertIn(".panel-top", cinnamon_css)

            gtk3_css = (out_dir / "gtk-3.0" / "gtk.css").read_text(encoding="utf-8")
            self.assertIn("@define-color theme_bg_color #0B1020;", gtk3_css)
            self.assertIn("NemoWindow", gtk3_css)

            metacity_xml = (out_dir / "metacity-1" / "metacity-theme-3.xml").read_text(
                encoding="utf-8"
            )
            self.assertIn("<metacity_theme>", metacity_xml)
            self.assertIn("#4FD1C5", metacity_xml)

    def test_tokens_json_has_no_unsubstituted_placeholders_in_output(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "Spheradian-Workstation"
            build_theme(TOKENS_PATH, out_dir)
            for path in out_dir.rglob("*"):
                if path.is_file() and path.suffix != ".png":
                    text = path.read_text(encoding="utf-8")
                    self.assertNotIn("{{", text, f"Unsubstituted placeholder in {path}")
                    self.assertNotIn("}}", text, f"Unsubstituted placeholder in {path}")


if __name__ == "__main__":
    unittest.main()
