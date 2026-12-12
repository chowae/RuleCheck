import unittest
from core.evaluator import evaluate


class TestEvaluator(unittest.TestCase):

    def test_perfect(self):
        expected = ["정상", "개선 필요", "판단 보류"]
        result = evaluate(expected, expected)

        self.assertEqual(result["accuracy"], 100)
        self.assertEqual(result["fpr"], 0)
        self.assertEqual(result["fnr"], 0)

    def test_false_positive(self):
        result = evaluate(
            ["정상"],
            ["개선 필요"]
        )

        self.assertEqual(result["FP"], 1)
        self.assertEqual(result["fpr"], 100)

    def test_false_negative(self):
        result = evaluate(
            ["개선 필요"],
            ["정상"]
        )

        self.assertEqual(result["FN"], 1)
        self.assertEqual(result["fnr"], 100)

    def test_unknown(self):
        result = evaluate(
            ["판단 보류"],
            ["판단 보류"]
        )

        self.assertEqual(result["accuracy"], 100)
        self.assertEqual(result["coverage"], 0)
        self.assertIsNone(result["precision"])

    def test_known_deferred(self):
        result = evaluate(
            ["개선 필요"],
            ["판단 보류"]
        )

        self.assertEqual(result["accuracy"], 0)
        self.assertEqual(result["known_deferred"], 1)

    def test_invalid_length(self):
        with self.assertRaises(ValueError):
            evaluate(["정상"], [])


if __name__ == "__main__":
    unittest.main()
