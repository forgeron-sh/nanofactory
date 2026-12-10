"""Tests of plugin/scripts/ticket-points on synthetic Sessions rows and two calibration versions.

No real row is read. Each test writes its rows and its calibration into a temporary folder and runs the script.
"""

import json
import math
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "plugin" / "scripts" / "ticket-points"

HEADER = (
    "| Start | Role | Ticket | Model | Duration | Active | Calls | Generated | Cache | Errors | Refusals "
    "| Compactions | Red CI | Unknown | Fingerprint |\n"
    "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |\n"
)

V1 = {"version": "v1", "minutes_per_point": 5, "k_review": 0.25, "k_ci": 0.15, "k_error": 0.5, "cap_error": 20,
      "idle_cap": 300}
V2 = {**V1, "version": "v2", "minutes_per_point": 4, "k_review": 0.5}


def row(role="coder", active="13 min 24 s", errors="0", red="0", ticket="NF-77", start="2026-12-10 10:00"):
    return (f"| {start} | {role} | {ticket} | model-a | 20 min 00 s | {active} | 10 | 500 | 90% | {errors} | 0 | 0 "
            f"| {red} | 0 | abcdef012345 |\n")


class TicketPoints(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)

    def run_script(self, rows, calibration=V1, *extra, header=True):
        rows_path, calibration_path = self.dir / "rows.md", self.dir / "calibration.json"
        rows_path.write_text((HEADER if header else "") + "".join(rows), encoding="utf-8")
        calibration_path.write_text(json.dumps(calibration), encoding="utf-8")
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--rows", str(rows_path), "--calibration", str(calibration_path), *extra],
            capture_output=True, text=True, check=False)

    def figures(self, rows, calibration=V1, *extra):
        done = self.run_script(rows, calibration, *extra, "--format", "json")
        self.assertEqual(done.returncode, 0, done.stderr)
        return json.loads(done.stdout)

    def test_the_line_has_the_agreed_shape(self):
        done = self.run_script([row()], V1, "--rounds", "1", "--planned", "3")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(
            done.stdout.strip(),
            "Points: planned 3, measured 3, formula v1, effort 13.4 min (13.4 active, 0 rounds, 0 red CI, "
            "0 errors, 1 sessions)")

    def test_json_carries_the_same_figures(self):
        figures = self.figures([row(), row("reviewer", "2 min 00 s", errors="2")], V1, "--planned", "3")
        self.assertEqual(figures["planned"], 3)
        self.assertEqual(figures["formula"], "v1")
        self.assertEqual(figures["sessions"], 2)
        self.assertEqual(figures["errors"], 2)
        self.assertAlmostEqual(figures["active_minutes"], 15.4)
        self.assertAlmostEqual(figures["effort_minutes"], 16.4)

    def test_calibration_v1_of_nf75_gives_three_points_for_13_4_minutes(self):
        self.assertEqual(self.figures([row(active="13 min 24 s")])["measured"], 3)

    def test_planner_rows_are_ignored(self):
        with_planner = self.figures([row(), row("planner", "40 min 00 s", errors="9")])
        self.assertEqual(with_planner, self.figures([row()]))
        self.assertEqual(with_planner["sessions"], 1)

    def test_planner_row_with_unknown_active_does_not_stop_the_count(self):
        self.assertEqual(self.figures([row(), row("planner", "unknown")])["measured"], 3)

    def test_a_second_review_round_raises_effort_by_k_review(self):
        rows = [row(active="20 min 00 s"), row("reviewer", "10 min 00 s")]
        first = self.figures(rows, V1, "--rounds", "1")["effort_minutes"]
        second = self.figures(rows, V1, "--rounds", "2")["effort_minutes"]
        self.assertAlmostEqual(second - first, 30 * V1["k_review"])

    def test_tool_errors_are_capped(self):
        capped = self.figures([row(errors="500")])
        self.assertAlmostEqual(capped["effort_minutes"], 13.4 + V1["k_error"] * V1["cap_error"])
        self.assertEqual(capped["errors"], 500)
        self.assertEqual(self.figures([row(errors="20")])["effort_minutes"], capped["effort_minutes"])

    def test_red_ci_is_the_one_of_the_last_coder_session(self):
        rows = [row(start="2026-12-10 10:00", red="3"), row(start="2026-12-10 11:00", red="1"),
                row("reviewer", start="2026-12-10 12:00", red="7")]
        self.assertEqual(self.figures(rows)["red_ci"], 1)

    def test_a_tie_between_two_scale_values_goes_to_the_larger(self):
        # sqrt(2 x 3) is as far from 2 as from 3 in logarithmic distance.
        tie = 60 / math.sqrt(6)
        figures = self.figures([row(active="60 min 00 s")], {**V1, "minutes_per_point": tie})
        self.assertEqual(figures["measured"], 3)
        below = self.figures([row(active="59 min 00 s")], {**V1, "minutes_per_point": tie})
        self.assertEqual(below["measured"], 2)

    def test_the_nearest_is_logarithmic_not_linear(self):
        # 6.4 is nearer to 5 in line but nearer to 8 in logarithm.
        figures = self.figures([row(active="32 min 00 s")])
        self.assertEqual(figures["measured"], 8)

    def test_a_value_above_21_prints_21(self):
        self.assertEqual(self.figures([row(active="900 min 00 s")])["measured"], 21)

    def test_a_tiny_effort_prints_one_point(self):
        self.assertEqual(self.figures([row(active="0 min 10 s")])["measured"], 1)

    def test_the_same_rows_under_two_calibration_versions(self):
        rows = [row(active="20 min 00 s"), row("reviewer", "8 min 00 s")]
        first = self.figures(rows, V1, "--rounds", "2")
        second = self.figures(rows, V2, "--rounds", "2")
        self.assertEqual((first["formula"], second["formula"]), ("v1", "v2"))
        self.assertAlmostEqual(first["effort_minutes"], 28 * 1.25)
        self.assertAlmostEqual(second["effort_minutes"], 28 * 1.5)
        self.assertEqual((first["measured"], second["measured"]), (8, 13))
        line = self.run_script(rows, V2, "--rounds", "2").stdout
        self.assertIn("formula v2", line)

    def test_a_calibration_in_a_fenced_block_is_read(self):
        path = self.dir / "calibration.md"
        path.write_text("## v1\n\n```json\n" + json.dumps(V1) + "\n```\n", encoding="utf-8")
        rows = self.dir / "rows.md"
        rows.write_text(HEADER + row(), encoding="utf-8")
        done = subprocess.run([sys.executable, str(SCRIPT), "--rows", str(rows), "--calibration", str(path)],
                              capture_output=True, text=True, check=False)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("measured 3", done.stdout)

    def test_rows_without_a_header_read_the_fifteen_columns(self):
        done = self.run_script([row()], V1, "--format", "json", header=False)
        self.assertEqual(json.loads(done.stdout)["measured"], 3)

    def test_ticket_filter_keeps_only_that_ticket(self):
        rows = [row(), row(ticket="NF-70", active="100 min 00 s")]
        self.assertEqual(self.figures(rows, V1, "--ticket", "NF-77")["sessions"], 1)

    def test_unknown_active_exits_2_naming_the_row_and_prints_no_points(self):
        done = self.run_script([row(), row("reviewer", "unknown", start="2026-12-10 11:30")])
        self.assertEqual(done.returncode, 2)
        self.assertEqual(done.stdout, "")
        self.assertEqual(len(done.stderr.strip().splitlines()), 1)
        self.assertIn("2026-12-10 11:30", done.stderr)
        self.assertIn("reviewer", done.stderr)
        self.assertIsNone(re.search(r"Points:", done.stderr))

    def test_no_work_row_exits_2(self):
        done = self.run_script([row("planner")])
        self.assertEqual(done.returncode, 2)
        self.assertEqual(done.stdout, "")

    def test_an_incomplete_calibration_is_refused(self):
        bad = {k: v for k, v in V1.items() if k != "k_ci"}
        done = self.run_script([row()], bad)
        self.assertEqual(done.returncode, 1)
        self.assertIn("k_ci", done.stderr)


if __name__ == "__main__":
    unittest.main()
