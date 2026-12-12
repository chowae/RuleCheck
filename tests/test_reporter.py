import unittest
import json
import tempfile

from core.analyzer import analyze
from core.reporter import build_report, generate_reports


class TestReporter(unittest.TestCase):

    def setUp(self):
        self.results = [
            {
                "name": "<테스트 환경>",
                "results": analyze({
                    "audit_logging": True,
                    "backup_enabled": False
                })
            }
        ]

    def test_summary(self):
        report = build_report(self.results)

        self.assertEqual(report["summary"]["targets"], 1)
        self.assertEqual(report["summary"]["total"], 6)
        self.assertEqual(report["summary"]["normal"], 1)
        self.assertEqual(report["summary"]["warning"], 1)
        self.assertEqual(report["summary"]["unknown"], 4)

    def test_report_files(self):
        with tempfile.TemporaryDirectory() as folder:
            json_path, html_path = generate_reports(
                self.results, folder
            )

            self.assertTrue(json_path.is_file())
            self.assertTrue(html_path.is_file())

            report = json.loads(
                json_path.read_text(encoding="utf-8")
            )

            self.assertFalse(report["ai_enabled"])

    def test_html_escape(self):
        with tempfile.TemporaryDirectory() as folder:
            _, html_path = generate_reports(
                self.results, folder
            )

            content = html_path.read_text(encoding="utf-8")

            self.assertIn("&lt;테스트 환경&gt;", content)
            self.assertNotIn("<테스트 환경>", content)


if __name__ == "__main__":
    unittest.main()
