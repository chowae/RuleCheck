import unittest
from core.impact import evaluate_impact


class TestImpact(unittest.TestCase):

    def setUp(self):
        self.rule = {
            "priority": "HIGH",
            "impact": "잠재적 보안 영향",
            "recommendation": "보안 설정 개선"
        }

    def test_normal_impact(self):
        result = evaluate_impact(self.rule, "정상")
        self.assertEqual(result["priority"], "NONE")

    def test_warning_impact(self):
        result = evaluate_impact(self.rule, "개선 필요")
        self.assertEqual(result["priority"], "HIGH")
        self.assertEqual(result["impact"], self.rule["impact"])
        self.assertEqual(
            result["recommendation"],
            self.rule["recommendation"]
        )

    def test_unknown_impact(self):
        result = evaluate_impact(self.rule, "판단 보류")
        self.assertEqual(result["priority"], "UNKNOWN")


if __name__ == "__main__":
    unittest.main()
