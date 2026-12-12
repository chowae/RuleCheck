import unittest

from compare_llm import evaluate, index_results


class TestLLMComparison(unittest.TestCase):

    def setUp(self):
        self.expected = {
            ("CASE-001", "RC-001"): "정상",
            ("CASE-001", "RC-002"): "개선 필요",
            ("CASE-001", "RC-003"): "판단 보류"
        }

    def test_perfect_comparison(self):
        result = evaluate(
            "test", self.expected, self.expected.copy()
        )
        self.assertEqual(result["정확도(%)"], 100.0)
        self.assertEqual(result["오탐률(%)"], 0.0)
        self.assertEqual(result["미탐률(%)"], 0.0)

    def test_incorrect_classification(self):
        predicted = self.expected.copy()
        predicted[("CASE-001", "RC-001")] = "개선 필요"

        result = evaluate("test", self.expected, predicted)
        self.assertEqual(result["정확도(%)"], 66.67)
        self.assertEqual(result["오탐률(%)"], 100.0)

    def test_known_deferred(self):
        predicted = self.expected.copy()
        predicted[("CASE-001", "RC-002")] = "판단 보류"

        result = evaluate("test", self.expected, predicted)
        self.assertEqual(result["확정 항목의 판단 보류"], 1)

    def test_missing_result(self):
        predicted = self.expected.copy()
        predicted.pop(("CASE-001", "RC-001"))

        with self.assertRaises(ValueError):
            evaluate("test", self.expected, predicted)

    def test_duplicate_result(self):
        row = {
            "case_id": "CASE-001",
            "rule_id": "RC-001",
            "status": "정상"
        }

        with self.assertRaises(ValueError):
            index_results([row, row.copy()])

    def test_invalid_status(self):
        rows = [{
            "case_id": "CASE-001",
            "rule_id": "RC-001",
            "status": "잘못된 상태"
        }]

        with self.assertRaises(ValueError):
            index_results(rows)


if __name__ == "__main__":
    unittest.main()
