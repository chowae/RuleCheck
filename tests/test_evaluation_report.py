import unittest
import tempfile

from core.evaluator import evaluate, confusion_matrix
from core.evaluation_report import save_evaluation_html


class TestEvaluationReport(unittest.TestCase):

    def test_confusion_matrix(self):
        expected = ["정상", "개선 필요", "판단 보류"]
        predicted = ["정상", "판단 보류", "개선 필요"]

        matrix = confusion_matrix(expected, predicted)

        self.assertEqual(matrix["정상"]["정상"], 1)
        self.assertEqual(matrix["개선 필요"]["판단 보류"], 1)
        self.assertEqual(matrix["판단 보류"]["개선 필요"], 1)

    def test_html_report(self):
        expected = ["정상", "개선 필요", "판단 보류"]

        metrics = evaluate(expected, expected)
        metrics["repeat"] = 100
        metrics["average_time_ms"] = 0.5

        report = {
            "metrics": metrics,
            "confusion_matrix": confusion_matrix(
                expected, expected
            )
        }

        with tempfile.TemporaryDirectory() as folder:
            path = save_evaluation_html(report, folder)

            self.assertTrue(path.is_file())

            content = path.read_text(encoding="utf-8")

            self.assertIn("혼동행렬", content)
            self.assertIn("분류 정확도", content)
            self.assertIn("실험 범위 및 한계", content)


if __name__ == "__main__":
    unittest.main()
