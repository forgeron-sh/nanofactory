"""Tests of the planning text of the method (NF-81): the Calibration and Allocation templates, and the rules
that planned points, the Planning system project and the audit of a missing estimate are written where agents read.

The calibration template is run through plugin/scripts/ticket-points, the one reader of its JSON block.
"""

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLUGIN = ROOT / "plugin"
REFERENCE = PLUGIN / "reference"
SCRIPT = PLUGIN / "scripts" / "ticket-points"
CALIBRATION = REFERENCE / "templates" / "calibration.md"
ALLOCATION = REFERENCE / "templates" / "allocation.md"

HEADER = (
    "| Start | Role | Ticket | Model | Duration | Active | Calls | Generated | Cache | Errors | Refusals "
    "| Compactions | Red CI | Unknown | Fingerprint |\n"
    "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |\n"
)
# 13 min 24 s of active time, no round after the first, no red CI, no error: E = 13.4, so 3 points at 5 min.
ROW = ("| 2026-12-10 10:00 | coder | NF-77 | model-a | 20 min 00 s | 13 min 24 s | 10 | 500 | 90% | 0 | 0 | 0 "
       "| 0 | 0 | abcdef012345 |\n")


def read(path):
    return Path(path).read_text(encoding="utf-8")


def json_blocks(text):
    return re.findall(r"```json\s*\n(.*?)```", text, re.S)


class CalibrationTemplate(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)
        (self.dir / "rows.md").write_text(HEADER + ROW, encoding="utf-8")

    def run_script(self, calibration_path):
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--rows", str(self.dir / "rows.md"), "--calibration", str(calibration_path),
             "--format", "json"],
            capture_output=True, text=True, check=False)

    def test_the_template_has_a_json_block_for_version_v1_of_nf75(self):
        blocks = json_blocks(read(CALIBRATION))
        self.assertGreaterEqual(len(blocks), 1)
        v1 = json.loads(blocks[-1])
        self.assertEqual(
            v1,
            {"version": "v1", "minutes_per_point": 5, "k_review": 0.25, "k_ci": 0.15, "k_error": 0.5,
             "cap_error": 20, "idle_cap": 300})

    def test_ticket_points_accepts_the_block_extracted_from_the_template(self):
        for number, block in enumerate(json_blocks(read(CALIBRATION))):
            path = self.dir / f"block{number}.json"
            path.write_text(block, encoding="utf-8")
            done = self.run_script(path)
            self.assertEqual(done.returncode, 0, done.stderr)
            figures = json.loads(done.stdout)
            self.assertEqual(figures["measured"], 3)

    def test_ticket_points_reads_the_template_itself(self):
        done = self.run_script(CALIBRATION)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(json.loads(done.stdout)["formula"], "v1")

    def test_the_template_has_the_anchors_table_and_the_estimation_quality(self):
        text = read(CALIBRATION)
        self.assertRegex(text, r"(?m)^\| Scale value \| Anchor \| Planned \| Measured \|")
        self.assertRegex(text, r"(?m)^## Estimation quality")
        self.assertIn("not enough data", text)


class AllocationTemplate(unittest.TestCase):
    def setUp(self):
        self.text = read(ALLOCATION)

    def test_the_calendar_names_weekdays_days_off_skipped_days_and_time_zone(self):
        for label in ("Working weekdays:", "Days off:", "Skipped days:", "Time zone:"):
            self.assertRegex(self.text, rf"(?m)^- {re.escape(label)}")
        self.assertRegex(self.text, r"(?m)^## Calendar")

    def test_the_shares_table_has_its_six_columns_in_order(self):
        self.assertRegex(
            self.text, r"(?m)^\| Week or day \| Project \| Share \| Total \| Set by \| Why \|$")
        self.assertRegex(self.text, r"(?m)^## Shares")

    def test_the_applied_orders_are_kept_under_their_target_day(self):
        self.assertRegex(self.text, r"(?m)^## Applied orders")
        self.assertRegex(self.text, r"(?m)^### YYYY-MM-DD")


class MethodText(unittest.TestCase):
    def test_the_planned_points_rule_is_in_method_nf_next_and_the_checklist(self):
        for path in (REFERENCE / "METHOD.md", PLUGIN / "skills" / "nf-next" / "SKILL.md", REFERENCE / "checklist.md"):
            text = read(path)
            self.assertIn("planned points", text, path.name)
            self.assertRegex(text, r"(?i)by analogy", path.name)
            self.assertRegex(text, r"(?i)anchor", path.name)
            self.assertIn("21", text, path.name)
        self.assertRegex(read(REFERENCE / "METHOD.md"), r"never the (agent|coder)")

    def test_method_names_the_planning_system_project_and_its_two_documents(self):
        text = read(REFERENCE / "METHOD.md")
        for word in ("`Planning`", "`Calibration`", "`Allocation`"):
            self.assertIn(word, text)

    def test_setup_and_audit_name_planning(self):
        for skill in ("nf-setup", "nf-audit"):
            text = read(PLUGIN / "skills" / skill / "SKILL.md")
            self.assertIn("`Planning`", text, skill)
        setup = read(PLUGIN / "skills" / "nf-setup" / "SKILL.md")
        self.assertIn("`Calibration`", setup)
        self.assertIn("`Allocation`", setup)
        self.assertIn("calibration.md", setup)

    def test_protocol_section_7_audits_planning_and_a_missing_estimate(self):
        protocol = read(REFERENCE / "protocol.md")
        section = protocol.split("## 7. What `nf-audit` checks")[1].split("## 8.")[0]
        p9 = [line for line in section.splitlines() if line.startswith("| P9 ")]
        self.assertEqual(len(p9), 1)
        self.assertIn("Planning", p9[0])
        estimate = [line for line in section.splitlines() if re.match(r"\| T16 ", line)]
        self.assertEqual(len(estimate), 1)
        self.assertRegex(estimate[0], r"Estimate")
        self.assertRegex(estimate[0], r"21")

    def test_the_ticket_template_has_the_points_line_in_its_details(self):
        self.assertRegex(read(REFERENCE / "templates" / "ticket.md"), r"(?m)^- Points: \d+, like ")


class CommittedDatesText(unittest.TestCase):
    """NF-84: planning dates an undated delivery once, never moves a date for slippage, and reports the position."""

    def setUp(self):
        self.skill = read(PLUGIN / "skills" / "nf-plan" / "SKILL.md")
        self.method = read(REFERENCE / "METHOD.md")
        self.updates = read(REFERENCE / "templates" / "updates.md")
        self.summary = read(REFERENCE / "templates" / "delivery-summary.md")

    def test_nf_plan_dates_the_undated_once_with_an_update_saying_it_is_a_commitment(self):
        dates = [line for line in self.skill.splitlines() if line.startswith("7. **Dates**")]
        self.assertEqual(len(dates), 1)
        self.assertIn("--date-undated", dates[0])
        self.assertRegex(dates[0], r"(?i)once")
        self.assertRegex(dates[0], r"(?i)commitment")
        self.assertIn("nf-pilot", dates[0])

    def test_no_rule_moves_a_target_date_for_slippage(self):
        self.assertNotIn("A date that moves is written", self.skill)
        self.assertNotIn("a date passed or moved", self.method)
        self.assertNotRegex(self.method, r"(?i)target date moves.{0,40}slippage")
        for text in (self.method, self.skill):
            for line in text.splitlines():
                if "moves only" in line:
                    self.assertRegex(line, r"nf-pilot|pilot order")
                    self.assertNotRegex(line, r"(?i)\bwhen (a|the) (delivery|project|date).{0,30}(late|slips|slipp)")

    def test_the_updates_table_has_the_row_of_a_verdict_change_with_its_health(self):
        rows = [line for line in self.method.splitlines() if line.startswith("| A project's verdict changes")]
        self.assertEqual(len(rows), 1)
        self.assertIn("At risk", rows[0])
        self.assertIn("Off track", rows[0])
        self.assertIn("schedule", rows[0])

    def test_nf_plan_writes_the_position_update_when_the_verdict_changes(self):
        self.assertRegex(self.skill, r"(?i)verdict changes")
        self.assertIn("`At risk` when behind", self.skill)
        self.assertIn("`Off track`", self.skill)

    def test_the_update_shape_carries_the_position_line_printed_by_schedule(self):
        self.assertRegex(self.updates, r"(?m)^### Verdict changed")
        shape = self.updates.split("### Verdict changed")[1].split("###")[0]
        self.assertRegex(shape, r"(?m)^Position: .*variance .* pts = .*verdict (BEHIND|AHEAD)")
        self.assertIn("Off track", self.updates)

    def test_the_completed_update_and_the_summary_give_points_beside_the_dates(self):
        completed = self.updates.split("## Initiative updates")[0].split("### Completed")[1]
        self.assertRegex(completed, r"(?m)^Points: planned \d+, measured \d+")
        self.assertRegex(self.summary, r"(?m)^- Points: planned \d+, measured \d+")
        self.assertIn("velocity", self.summary)
        self.assertRegex(self.skill, r"(?s)End a delivery.*velocity")


if __name__ == "__main__":
    unittest.main()
