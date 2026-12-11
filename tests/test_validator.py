import unittest
import json
import tempfile
from pathlib import Path
from core.validator import load_input


class TestValidator(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.path = Path(self.temp_dir.name) / "test.json"

    def tearDown(self):
        self.temp_dir.cleanup()

    def write_data(self, data):
        self.path.write_text(
            json.dumps(data),
            encoding="utf-8"
        )

    def test_valid_object(self):
        data = {"audit_logging": True}
        self.write_data(data)
        self.assertEqual(load_input(self.path), [data])

    def test_valid_list(self):
        data = [{"audit_logging": True}]
        self.write_data(data)
        self.assertEqual(load_input(self.path), data)

    def test_missing_file(self):
        with self.assertRaises(ValueError):
            load_input(self.path)

    def test_invalid_json(self):
        self.path.write_text("{invalid}", encoding="utf-8")
        with self.assertRaises(ValueError):
            load_input(self.path)

    def test_empty_list(self):
        self.write_data([])
        with self.assertRaises(ValueError):
            load_input(self.path)

    def test_invalid_item(self):
        self.write_data([123])
        with self.assertRaises(ValueError):
            load_input(self.path)


if __name__ == "__main__":
    unittest.main()
