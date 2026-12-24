"""Unit tests for Niri Planisphere configs, docs, and release versioning."""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?$")


class TestNiriAndRelease(unittest.TestCase):
    def test_niri_config_contains_planisphere_bindings_and_trust_domains(self) -> None:
        kdl = (ROOT / "niri" / "config.kdl").read_text(encoding="utf-8")
        for expected in (
            'layout "br"',
            'model "pc105"',
            "dbus-update-activation-environment",
            "F1 { show-hotkey-overlay; }",
            "F2 { toggle-overview; }",
            'Alt+Space { spawn "fuzzel"; }',
            "default-column-width { proportion 0.5; }",
            "#2EFF85",
            "#24C7FF",
            "#FFAD1F",
        ):
            self.assertIn(expected, kdl)

    def test_waybar_fuzzel_and_mako_configs_are_valid(self) -> None:
        waybar = json.loads((ROOT / "niri" / "waybar" / "config.jsonc").read_text(encoding="utf-8"))
        self.assertEqual(waybar["height"], 42)
        self.assertEqual(waybar["position"], "bottom")
        self.assertIn("custom/hotkeys", waybar["modules-right"])
        self.assertIn("custom/launcher", waybar["modules-left"])

        fuzzel = (ROOT / "niri" / "fuzzel" / "fuzzel.ini").read_text(encoding="utf-8")
        self.assertIn("4fd1c5ff", fuzzel)

        mako = (ROOT / "niri" / "mako" / "config").read_text(encoding="utf-8")
        self.assertIn("#141B2D", mako)
        self.assertIn("#FF2938", mako)

    def test_version_and_changelog_are_synchronized(self) -> None:
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        self.assertRegex(version, SEMVER_RE)
        changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertIn(f"[{version}]", changelog)

    def test_design_and_security_docs_exist(self) -> None:
        for doc in (
            "00-VISION-AND-ROADMAP.md",
            "01-ARCHITECTURE.md",
            "02-UI-UX-SPEC.md",
            "03-SECURITY-AND-LEAST-PRIVILEGE.md",
            "04-NIRI-SPHERADIAN-CONVERSION.md",
        ):
            path = ROOT / "docs" / doc
            self.assertTrue(path.is_file(), f"Missing doc: {doc}")
            self.assertGreater(path.stat().st_size, 200)

    def test_niri_hot_edge_patch_and_glsl_shader_exist(self) -> None:
        patch = ROOT / "patches" / "niri" / "0001-hot-edge-panning.patch"
        self.assertTrue(patch.is_file())
        self.assertIn("handle_hot_edge_pan", patch.read_text(encoding="utf-8"))
        kdl = (ROOT / "niri" / "config.kdl").read_text(encoding="utf-8")
        self.assertIn("custom-shader", kdl)


if __name__ == "__main__":
    unittest.main()
