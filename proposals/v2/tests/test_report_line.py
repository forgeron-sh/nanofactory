"""Tests of plugin/scripts/report-line on messages shaped like the ones agents wrote in the V2 trials."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "plugin" / "scripts" / "report-line"


def run(text):
    r = subprocess.run([sys.executable, "-I", str(SCRIPT)], input=text, capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


class ReportLine(unittest.TestCase):
    def test_done_message(self):
        out = run("**Done**\nSpending is checked.\n✓ a (test)\nReport: done · proof 4/4 · cause none · unverified 1 · new 0\n")
        self.assertEqual(out["template"], "done")
        self.assertTrue(out["parsed"])
        self.assertEqual((out["proof_ok"], out["proof_all"], out["unverified"]), (4, 4, 1))

    def test_review_not_valid(self):
        out = run("**Review: not valid, 1 blocking**\nB1. Fix.\nReport: blocked · proof 3/4 · cause none · unverified 0 · new 0")
        self.assertEqual(out["template"], "review-not-valid")
        self.assertEqual(out["result"], "blocked")

    def test_last_line_wins(self):
        out = run("Report: done · proof 1/1 · cause none · unverified 0 · new 0\nReport: partial · proof 1/3 · cause scope · unverified 0 · new 2")
        self.assertEqual((out["result"], out["cause"], out["new"]), ("partial", "scope", 2))

    def test_unknown_words_do_not_parse(self):
        self.assertFalse(run("Report: finished · proof 4/4 · cause none · unverified 0 · new 0")["parsed"])
        self.assertFalse(run("Report: done · proof 5/4 · cause none · unverified 0 · new 0")["parsed"])
        self.assertFalse(run("Report: done · proof 4/4 · cause budget · unverified 0 · new 0")["parsed"])

    def test_missing_line(self):
        out = run("CRM-88 is implemented and committed.")
        self.assertEqual(out, {"parsed": False, "template": "unknown"})


if __name__ == "__main__":
    unittest.main()
