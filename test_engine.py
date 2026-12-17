import unittest
from test_contract import example
from engine import evaluate


class Decisions(unittest.TestCase):

    def test_other_service(self):
        d = example()
        d["scope"] = "another"
        self.assertTrue(all(r["status"] == "review" for r in evaluate(d)))

    def test_type_safety(self):
        d = example()
        d["evidence"]["IAM-01"]["value"] = 1
        self.assertEqual(evaluate(d)[0]["status"], "review")

    def test_threshold(self):
        d = example()
        d["evidence"]["LOG-01"]["value"] = 95
        self.assertEqual(evaluate(d)[2]["status"], "clear")

    def test_future_date(self):
        d = example()
        d["evidence"]["IAM-01"]["collected"] = "2027-01-01"
        self.assertEqual(evaluate(d)[0]["status"], "review")

    def test_explicit_expiry_overrides_age(self):
        d = example()
        proof = d["evidence"]["IAM-01"]
        proof["expires"] = d["as_of"]
        row = evaluate(d)[0]
        self.assertEqual((row["status"], row["evidence"]), ("review", "Evidence expired"))
        proof["expires"] = "2026-07-01"
        self.assertEqual(evaluate(d)[0]["status"], "clear")

    def test_blank_reference(self):
        d = example()
        d["evidence"]["IAM-01"]["reference"] = " "
        self.assertEqual(evaluate(d)[0]["status"], "review")

    def test_bad_operator_even_without_evidence(self):
        d = example()
        d["rules"][-1]["operator"] = "unsupported"
        with self.assertRaises(ValueError):
            evaluate(d)

    def test_logging_cannot_exceed_population(self):
        d = example()
        d["evidence"]["LOG-01"]["value"] = 101
        self.assertEqual(evaluate(d)[2]["status"], "review")

    def test_unattributed_rule_rejected(self):
        d = example()
        d["rules"][0]["owner"] = " "
        with self.assertRaises(ValueError):
            evaluate(d)
