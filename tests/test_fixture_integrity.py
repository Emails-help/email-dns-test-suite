import json
import unittest
from pathlib import Path
from email_dns_suite import DATASETS

class FixtureIntegrityTests(unittest.TestCase):
    def test_dataset_integrity(self):
        root = Path(__file__).resolve().parents[1] / "fixtures"
        self.assertEqual(set(DATASETS), {p.name for p in root.glob("*.json")})
        for filename, (_, field) in DATASETS.items():
            with self.subTest(dataset=filename):
                data = json.loads((root / filename).read_text(encoding="utf-8"))
                self.assertEqual(data["schema_version"], 1)
                self.assertTrue(data["reference"].startswith("https://www.rfc-editor.org/"))
                self.assertTrue(data["cases"])
                ids = set()
                for case in data["cases"]:
                    self.assertIsInstance(case["id"], str)
                    self.assertNotIn(case["id"], ids)
                    ids.add(case["id"])
                    if filename == "spf-ip-syntax.json":
                        self.assertIn(case["family"], {4, 6})
                        self.assertIsInstance(case["value"], str)
                    elif field is None:
                        self.assertIn(case["rcode"], {"NOERROR", "NXDOMAIN", "SERVFAIL", "REFUSED", "TIMEOUT"})
                        self.assertIsInstance(case["txt"], list)
                    else:
                        self.assertIsInstance(case[field], dict if field == "tags" else str if field == "record" else list)
                    self.assertIsInstance(case["expected"], str)
