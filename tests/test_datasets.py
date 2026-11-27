import unittest
from email_dns_suite import results

class DatasetTests(unittest.TestCase):
    def test_all_datasets(self):
        rows = list(results())
        self.assertTrue(rows)
        for filename, case_id, actual, expected in rows:
            with self.subTest(dataset=filename, case=case_id):
                self.assertEqual(actual, expected)
