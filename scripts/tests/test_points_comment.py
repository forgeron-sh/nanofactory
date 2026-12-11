"""Tests of the Points comment at a ticket's close (NF-82, decision NF-75 point 6): the skill text, the protocol,
the comment template and METHOD say when it is posted, what it reads and that it is the output of
plugin/scripts/ticket-points unchanged. The Points block of the template is run through the script.
"""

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


def read(*parts):
    return (PLUGIN.joinpath(*parts)).read_text(encoding="utf-8")


def section(text, heading):
    """The body of the `## heading` section of a Markdown text, up to the next `## ` heading."""
    match = re.search(rf"^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return match.group(1) if match else ""


class SessionSkill(unittest.TestCase):
    def setUp(self):
        self.text = read("skills", "nf-session", "SKILL.md")
        self.points = section(self.text, "5. Post the Points comment")

    def test_the_skill_has_a_points_step_after_the_row(self):
        self.assertTrue(self.points, "no step '5. Post the Points comment'")
        self.assertLess(self.text.index("## 4. Append the row"), self.text.index("## 5. Post the Points comment"))

    def test_the_step_says_when_the_comment_is_posted(self):
        self.assertIn("`Done`", self.points)
        self.assertIn("after", self.points)
        self.assertIn("at most one", self.points.lower())

    def test_the_step_names_what_it_reads(self):
        for needed in ("Sessions", "`Review`", "`Calibration`", "coder", "reviewer", "Estimate"):
            self.assertIn(needed, self.points)

    def test_the_step_runs_ticket_points_and_posts_its_line_unchanged(self):
        self.assertIn("ticket-points", self.points)
        self.assertIn("unchanged", self.points)
        self.assertIn("no figure", self.points)

    def test_an_unknown_active_cell_gives_no_comment_and_the_session_comment_says_why(self):
        self.assertIn("unknown", self.points)
        self.assertIn("exit 2", self.points.lower().replace("exits 2", "exit 2"))
        self.assertIn("Brief", self.points)

    def test_the_description_and_output_mention_the_points_comment(self):
        self.assertIn("Points", re.search(r"^description: .*$", self.text, re.M).group(0))
        self.assertIn("Points", section(self.text, "Output"))


class RunSkill(unittest.TestCase):
    def test_close_names_the_points_step_inside_nf_session(self):
        close = section(read("skills", "nf-run", "SKILL.md"), "Close")
        self.assertIn("Points", close)
        self.assertIn("nf-session", close)


class Protocol(unittest.TestCase):
    def setUp(self):
        self.text = read("reference", "records.md")
        self.telemetry = read("reference", "telemetry.md")

    def test_the_table_of_comment_kinds_lists_points(self):
        rows = [l for l in self.text.splitlines() if l.startswith("| **Points**")]
        self.assertEqual(len(rows), 1)
        self.assertIn("ticket-points", rows[0])

    def test_the_points_comment_is_described_once_per_ticket(self):
        self.assertIn("## The points comment", self.telemetry)
        body = self.telemetry.split("## The points comment", 1)[1].split("\n## ", 1)[0]
        self.assertIn("At most one **Points** comment per ticket", body)
        self.assertIn("unknown", body)


class CommentTemplate(unittest.TestCase):
    def setUp(self):
        self.text = read("reference", "templates", "comments.md")
        self.block = section(self.text, "Points")

    def test_the_template_has_a_points_block_with_the_kind_alone_in_bold(self):
        self.assertTrue(self.block)
        self.assertIn("\n**Points**\n", self.block)

    def test_the_example_line_is_the_shape_ticket_points_prints(self):
        line = next((l for l in self.block.splitlines() if l.startswith("Points: planned")), None)
        self.assertIsNotNone(line)
        with tempfile.TemporaryDirectory() as tmp:
            rows = Path(tmp) / "rows.md"
            rows.write_text(
                "| Start | Role | Ticket | Model | Duration | Active | Calls | Generated | Cache | Errors | Refusals "
                "| Compactions | Red CI | Unknown | Fingerprint |\n"
                "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |\n"
                "| 2026-12-10 10:00 | coder | NF-77 | m | 20 min 00 s | 13 min 24 s | 1 | 1 | 1% | 0 | 0 | 0 | 0 | 0 "
                "| abcdef012345 |\n", encoding="utf-8")
            calibration = Path(tmp) / "cal.json"
            calibration.write_text(
                '{"version": "v1", "minutes_per_point": 5, "k_review": 0.25, "k_ci": 0.15, "k_error": 0.5, '
                '"cap_error": 20, "idle_cap": 300}', encoding="utf-8")
            out = subprocess.run(
                [sys.executable, str(SCRIPT), "--rows", str(rows), "--calibration", str(calibration), "--planned", "3"],
                capture_output=True, text=True, check=True).stdout.strip()
        shape = lambda s: re.sub(r"\d+(\.\d+)?", "N", s)
        self.assertEqual(shape(line), shape(out))


class Method(unittest.TestCase):
    def test_telemetry_says_where_planned_and_measured_points_are(self):
        text = read("reference", "telemetry.md")
        telemetry = text.split("## Telemetry", 1)[1].split("\n## ", 1)[0]
        self.assertIn("### Planned and measured points", telemetry)
        self.assertIn("**Points** comment", telemetry)
        self.assertIn("Estimate", telemetry)


if __name__ == "__main__":
    unittest.main()
