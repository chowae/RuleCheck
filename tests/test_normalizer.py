import unittest
from core.normalizer import normalize, normalize_value


class TestNormalizer(unittest.TestCase):

    def test_boolean(self):
        self.assertIs(normalize_value(True), True)
        self.assertIs(normalize_value(False), False)

    def test_string(self):
        self.assertIs(normalize_value(" TRUE "), True)
        self.assertIs(normalize_value("FALSE"), False)

    def test_invalid(self):
        for value in ["unknown", None, 123, 1, 0]:
            self.assertIsNone(normalize_value(value))

    def test_normalize_data(self):
        original = {
            "name": "정규화 테스트",
            "audit_logging": "TRUE",
            "backup_enabled": "false"
        }

        result = normalize(original)

        self.assertEqual(result["name"], original["name"])
        self.assertIs(result["audit_logging"], True)
        self.assertIs(result["backup_enabled"], False)
        self.assertIsNone(result["access_review_completed"])
        self.assertEqual(original["audit_logging"], "TRUE")


if __name__ == "__main__":
    unittest.main()
