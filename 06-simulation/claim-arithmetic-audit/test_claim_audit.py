import os, sys, unittest
sys.path.insert(0, os.path.dirname(__file__))
import claim_audit as ca


class T(unittest.TestCase):
    def eq(self, text):
        e, _ = ca.analyse([text])
        return e

    def test_correct_equation_ok(self):
        self.assertEqual(self.eq("40 × 1,380 = **55,200 h**")[0]["status"], "ok")

    def test_wrong_equation_hard(self):
        # would pass if the checker were a rubber stamp
        self.assertEqual(self.eq("2 × 3 = 7")[0]["status"], "hard")

    def test_rounding_ok(self):
        self.assertEqual(self.eq("0.330 × 14 × 365 = 1,686 hours")[0]["status"], "ok")

    def test_unit_and_division(self):
        self.assertEqual(self.eq("1,357 ÷ 103 = **13.2×**")[0]["status"], "ok")
        self.assertEqual(self.eq("1,357 ÷ 103 = **31.2×**")[0]["status"], "hard")

    def test_last_digit_soft(self):
        self.assertEqual(self.eq("1 ÷ 3 = 0.34")[0]["status"], "soft")

    def test_conclusion_counted_after_table(self):
        lines = ["| a | b |", "|--|--|", "| 5 h | 7 h |", "", "**In plain words: it adds to 12 h.**"]
        _, c = ca.analyse(lines)
        self.assertEqual(len(c), 1)

    def test_conclusion_not_counted_without_table(self):
        lines = ["Some prose.", "", "In plain words: it adds to 12 h."]
        _, c = ca.analyse(lines)
        self.assertEqual(len(c), 0)

    def test_ungrounded_number_flagged(self):
        lines = ["| a | b |", "| 55 h | 70 h |", "So the total is 999 h."]
        _, c = ca.analyse(lines)
        self.assertEqual(c[0]["ungrounded"], ["999"])

    def test_grounded_number_not_flagged(self):
        lines = ["| a | b |", "| 55 h | 70 h |", "So the larger is 70 h."]
        _, c = ca.analyse(lines)
        self.assertEqual(c[0]["ungrounded"], [])


class T2(unittest.TestCase):
    def test_percent_and_minus(self):
        e, _ = ca.analyse(["10% × 24,000 = 2,400 h", "1.2 × 146,000 − 55,200 = +120,000 h"])
        self.assertEqual([x["status"] for x in e], ["ok", "ok"])
        e, _ = ca.analyse(["10% × 24,000 = 2,500 h"])
        self.assertEqual(e[0]["status"], "hard")

    def test_follower_found_and_ungrounded(self):
        lines = ["| a | b |", "|--|--|", "| 10 h | 20 h |", "| 30 h | 40 h |", "", "The sum is 777 h."]
        f = ca.table_followers(lines)
        self.assertEqual(len(f), 1)
        self.assertEqual(f[0]["ungrounded"], ["777"])

    def test_follower_grounded(self):
        lines = ["| a | b |", "|--|--|", "| 10 h | 20 h |", "| 30 h | 40 h |", "", "The top is 40 h."]
        self.assertEqual(ca.table_followers(lines)[0]["ungrounded"], [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
