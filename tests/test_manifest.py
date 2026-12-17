"""Verify the standalone manifest against the supported NotepadCP format."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ManifestTests(unittest.TestCase):
    def setUp(self):
        self.raw = (ROOT / "systemd-units.json").read_bytes()
        self.manifest = json.loads(self.raw)
        (self.lang,) = self.manifest["languages"]

    def test_identity_and_capability(self):
        self.assertEqual(set(self.manifest), {
            "format", "id", "name", "version", "permissions", "languages",
        })
        self.assertEqual(self.manifest["format"], "notepadcp-plugin")
        self.assertEqual(self.manifest["id"], "notepadcp.systemd-units")
        self.assertEqual(self.manifest["permissions"], ["syntax"])
        self.assertRegex(self.manifest["version"], r"^\d+\.\d+\.\d+$")
        self.assertLessEqual(len(self.raw), 256 * 1024)

    def test_unit_extensions_and_boundaries(self):
        self.assertEqual(self.lang["id"], "systemd-unit")
        self.assertEqual(self.lang["extensions"], sorted({
            "automount", "device", "mount", "path", "scope", "service",
            "slice", "socket", "swap", "target", "timer",
        }))
        self.assertEqual(set(self.lang), {
            "id", "extensions", "keywords", "line_comments", "quotes",
        })
        self.assertEqual(self.lang["line_comments"], ["#", ";"])
        self.assertEqual(self.lang["quotes"], ['"', "'"])

    def test_keywords_and_fixtures(self):
        keywords = self.lang["keywords"]
        self.assertEqual(keywords, sorted(set(keywords)))
        self.assertLess(len(keywords), 4096)
        for keyword in keywords:
            self.assertRegex(keyword, r"^[A-Za-z0-9_$]{1,64}$")
        for name in ["archive-report.service", "archive-report.timer"]:
            text = (ROOT / "examples" / name).read_text(encoding="utf-8")
            self.assertIn("[Unit]", text)
            self.assertIn("[Install]", text)
            for line in text.splitlines():
                if line.startswith("["):
                    self.assertIn(line.strip("[]"), keywords)
                if "=" in line and not line.startswith(("#", ";")):
                    self.assertIn(line.split("=", 1)[0], keywords)
        service = (ROOT / "examples/archive-report.service").read_text(encoding="utf-8")
        self.assertIn('"REPORT_TITLE=归档报告 # weekly; draft"', service)
        self.assertIn("TimeoutStartSec=30s", service)


if __name__ == "__main__":
    unittest.main()
