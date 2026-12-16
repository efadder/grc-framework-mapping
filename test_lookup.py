from lookup import find, load
import unittest


class Mapping(unittest.TestCase):
    def test_exact_only(self):
        self.assertFalse(find(load(), "PR.AA"))

    def test_multiple_objectives(self):
        self.assertEqual(len(find(load(), "pr.aa-05")), 2)

    def test_iso(self):
        self.assertEqual(find(load(), "8.15")[0]["id"], "LOG-01")
        self.assertEqual(len(load()), 10)
