"""Unit tests for Cinnamon applet and desklet bundles."""

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestExtensions(unittest.TestCase):
    def test_hud_applet_bundle_is_valid(self) -> None:
        base = ROOT / "applets" / "spheradian-hud@spheradian.org"
        meta = json.loads((base / "metadata.json").read_text(encoding="utf-8"))
        self.assertEqual(meta["uuid"], "spheradian-hud@spheradian.org")
        self.assertTrue((base / "applet.js").is_file())
        self.assertTrue((base / "stylesheet.css").is_file())

    def test_telemetry_desklet_bundle_is_valid(self) -> None:
        base = ROOT / "desklets" / "workstation-telemetry@spheradian.org"
        meta = json.loads((base / "metadata.json").read_text(encoding="utf-8"))
        self.assertEqual(meta["uuid"], "workstation-telemetry@spheradian.org")
        self.assertTrue((base / "desklet.js").is_file())
        self.assertTrue((base / "stylesheet.css").is_file())


if __name__ == "__main__":
    unittest.main()
