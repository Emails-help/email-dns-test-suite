import json
import unittest
from pathlib import Path
from email_dns_suite import select_spf

class SPFSelectionTests(unittest.TestCase):
    def test_fixtures(self):
        data = json.loads((Path(__file__).resolve().parents[1] / "fixtures/spf.json").read_text(encoding="utf-8"))
        for case in data["cases"]:
            with self.subTest(case=case["id"]):
                self.assertEqual(select_spf(case["txt"]), case["expected"])

if __name__ == "__main__":
    unittest.main()
