import unittest
from core.analyzer import analyze


class TestAnalyzer(unittest.TestCase):

    def test_normal(self):
        data = {
            "audit_logging": True,
            "backup_enabled": True
        }
        results = analyze(data)
        self.assertEqual(results[0]["status"], "정상")
        self.assertEqual(results[1]["status"], "정상")

    def test_insecure(self):
        data = {
            "audit_logging": False,
            "backup_enabled": False
        }
        results = analyze(data)
        self.assertEqual(results[0]["status"], "개선 필요")
        self.assertEqual(results[1]["status"], "개선 필요")

    def test_missing(self):
        results = analyze({})
        self.assertEqual(results[0]["status"], "판단 보류")
        self.assertEqual(results[1]["status"], "판단 보류")

    def test_invalid(self):
        data = {
            "audit_logging": "unknown",
            "backup_enabled": 123
        }
        results = analyze(data)
        self.assertEqual(results[0]["status"], "판단 보류")
        self.assertEqual(results[1]["status"], "판단 보류")

    def test_mixed(self):
        data = {
            "audit_logging": True,
            "backup_enabled": False
        }
        results = analyze(data)
        self.assertEqual(results[0]["status"], "정상")
        self.assertEqual(results[1]["status"], "개선 필요")

    def test_consistency(self):
        data = {
            "audit_logging": True,
            "backup_enabled": False
        }
        self.assertEqual(analyze(data), analyze(data))


if __name__ == "__main__":
    unittest.main()
