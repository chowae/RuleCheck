import unittest

from core.analyzer import analyze
from core.comparator import compare_targets
from core.reporter import build_report


class TestComparator(unittest.TestCase):

    def setUp(self):
        self.targets = [
            {
                "name": "혼합 환경",
                "results": analyze({
                    "audit_logging": True,
                    "backup_enabled": False
                })
            },
            {
                "name": "증거 부족 환경",
                "results": analyze({})
            }
        ]

    def test_comparison(self):
        result = compare_targets(self.targets)

        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["total"], 6)
        self.assertEqual(result[0]["normal"], 1)
        self.assertEqual(result[0]["warning"], 1)
        self.assertEqual(result[0]["unknown"], 4)

    def test_coverage(self):
        result = compare_targets(self.targets)

        self.assertEqual(result[0]["coverage"], 33.33)
        self.assertEqual(result[1]["coverage"], 0)

    def test_report_integration(self):
        report = build_report(self.targets)

        self.assertEqual(
            report["comparison"],
            compare_targets(self.targets)
        )


if __name__ == "__main__":
    unittest.main()
