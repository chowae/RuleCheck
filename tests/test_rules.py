import unittest
from core.analyzer import analyze, load_rules


class TestRules(unittest.TestCase):

    def test_rule_count(self):
        self.assertEqual(len(load_rules()), 6)

    def test_unique_rule_ids(self):
        ids = [rule["id"] for rule in load_rules()]
        self.assertEqual(len(ids), len(set(ids)))

    def test_all_normal(self):
        data = {
            rule["key"]: True
            for rule in load_rules()
        }

        self.assertTrue(all(
            item["status"] == "정상"
            for item in analyze(data)
        ))

    def test_all_warning(self):
        data = {
            rule["key"]: False
            for rule in load_rules()
        }

        self.assertTrue(all(
            item["status"] == "개선 필요"
            for item in analyze(data)
        ))

    def test_all_unknown(self):
        self.assertTrue(all(
            item["status"] == "판단 보류"
            for item in analyze({})
        ))


if __name__ == "__main__":
    unittest.main()
