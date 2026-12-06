"""Tests of the layer's `.nanofactory/check.py`, on small work/ folders built in a temporary directory."""

import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

CHECK = Path(__file__).resolve().parent.parent / "layer" / "files" / ".nanofactory" / "check.py"

REPORT = """+++
mission = "MIS-0001"
date = "2026-12-06"
minutes = 30
budget = 60
budget_exceeded = false
review = []
verdict = ""
blocking = 0
cause = "none"
verified = ["unit tests"]
not_verified = []
deviations = []
tickets_created = ["work/tickets/triage/MIS-0001-slow-test.md"]
+++
"""

VALID = {
    "decisions/DEC-0001-use-files.md": 'id = "DEC-0001"\nstatus = "accepted"',
    "decisions/DEC-0002-maybe.md": 'id = "DEC-0002"\nstatus = "proposed"',
    "deliveries/DLV-0001-first.md": 'id = "DLV-0001"\nstatus = "active"\ndecided = ["DEC-0001"]',
    "missions/MIS-0001-first/mission.md": 'id = "MIS-0001"\nstatus = "done"\ndelivery = "DLV-0001"\ndecided = ["DEC-0001"]\ncloses = ["DEF-0001"]\nbudget = 60',
    "missions/MIS-0002-second/mission.md": 'id = "MIS-0002"\nstatus = "ready"\ndelivery = "DLV-0001"\ndepends_on = ["MIS-0001"]\nbudget = 90',
    "tickets/DEF-0001-crash.md": 'id = "DEF-0001"\ntype = "DEF"\nstatus = "done"\nclosed_by = "MIS-0001"',
    "tickets/QST-0001-which.md": 'id = "QST-0001"\ntype = "QST"\nstatus = "open"\nblocking = true',
    "tickets/triage/MIS-0001-slow-test.md": 'id = ""\ntype = "TSK"\nstatus = "triage"',
}


def write(root: Path, files: dict) -> Path:
    work = root / "work"
    for rel, body in files.items():
        p = work / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        if body is None:
            continue
        text = body if body.startswith("+++") or not rel.endswith(".md") else f"+++\n{body}\n+++\n\nBody.\n"
        p.write_text(text, encoding="utf-8")
    (work / "missions/MIS-0001-first/report.md").write_text(REPORT, encoding="utf-8")
    return work


class CheckTest(unittest.TestCase):
    def run_check(self, changes: dict) -> tuple[int, str]:
        files = {**VALID, **changes}
        files = {k: v for k, v in files.items() if v != "DELETE"}
        with tempfile.TemporaryDirectory() as tmp:
            work = write(Path(tmp), files)
            if changes.get("missions/MIS-0001-first/report.md") == "DELETE":
                (work / "missions/MIS-0001-first/report.md").unlink()
            elif "missions/MIS-0001-first/report.md" in changes:
                (work / "missions/MIS-0001-first/report.md").write_text(changes["missions/MIS-0001-first/report.md"], encoding="utf-8")
            out = subprocess.run([sys.executable, str(CHECK), str(work)], capture_output=True, text=True, check=False)
            return out.returncode, out.stdout

    def assertFails(self, changes: dict, needle: str) -> None:
        code, out = self.run_check(changes)
        self.assertEqual(code, 1, out)
        self.assertIn(needle, out)

    def test_valid_folder_passes(self):
        code, out = self.run_check({})
        self.assertEqual((code, out), (0, ""))

    def test_unknown_mission_state(self):
        self.assertFails({"missions/MIS-0002-second/mission.md": 'id = "MIS-0002"\nstatus = "checks"'}, "status 'checks'")

    def test_duplicate_id(self):
        self.assertFails({"decisions/DEC-0001-again.md": 'id = "DEC-0001"\nstatus = "accepted"'}, "also used by")

    def test_file_name_must_start_with_id(self):
        self.assertFails({"decisions/DEC-0009-x.md": 'id = "DEC-0010"\nstatus = "accepted"'}, "file name does not start")

    def test_unknown_delivery(self):
        self.assertFails({"missions/MIS-0002-second/mission.md": 'id = "MIS-0002"\nstatus = "ready"\ndelivery = "DLV-0009"'}, "delivery DLV-0009 does not exist")

    def test_decided_must_be_accepted(self):
        self.assertFails({"missions/MIS-0002-second/mission.md": 'id = "MIS-0002"\nstatus = "ready"\ndecided = ["DEC-0002"]'}, "not accepted")

    def test_unknown_dependency(self):
        self.assertFails({"missions/MIS-0002-second/mission.md": 'id = "MIS-0002"\nstatus = "ready"\ndepends_on = ["MIS-0042"]'}, "MIS-0042, which does not exist")

    def test_triage_ticket_has_no_number(self):
        self.assertFails({"tickets/triage/MIS-0001-slow-test.md": 'id = "TSK-0004"\ntype = "TSK"\nstatus = "triage"'}, "no number yet")

    def test_numbered_ticket_needs_id(self):
        self.assertFails({"tickets/TSK-0002-x.md": 'id = ""\ntype = "TSK"\nstatus = "backlog"'}, "needs an id")

    def test_ticket_type_matches_id(self):
        self.assertFails({"tickets/DEF-0002-x.md": 'id = "DEF-0002"\ntype = "RSK"\nstatus = "backlog"'}, "does not match type")

    def test_question_states(self):
        self.assertFails({"tickets/QST-0001-which.md": 'id = "QST-0001"\ntype = "QST"\nstatus = "backlog"'}, "question state")

    def test_closes_numbered_ticket(self):
        self.assertFails({"missions/MIS-0002-second/mission.md": 'id = "MIS-0002"\nstatus = "ready"\ncloses = ["TSK-0099"]'}, "not a numbered ticket")

    def test_done_mission_needs_report(self):
        self.assertFails({"missions/MIS-0001-first/report.md": "DELETE"}, "needs report.md")

    def test_report_fields(self):
        self.assertFails({"missions/MIS-0001-first/report.md": '+++\nmission = "MIS-0001"\nminutes = 3\n+++\n'}, "front matter lacks")

    def test_budget_positive(self):
        self.assertFails({"missions/MIS-0002-second/mission.md": 'id = "MIS-0002"\nstatus = "ready"\nbudget = 0'}, "budget must be")

    def test_no_front_matter(self):
        self.assertFails({"decisions/DEC-0003-bare.md": "+++"}, "front matter")

    def legacy_run(self, toml: str) -> tuple[int, str]:
        changes = {
            "decisions/DEC-0003-old.md": 'id = "DEC-0003"\nstatus = "withdrawn"',
            "missions/MIS-0003-old/mission.md": 'id = "MIS-0003"\nstatus = "done"\ndecided = ["DEC-0002"]\ncloses = ["NB-0007"]',
            "missions/MIS-0004-older/mission.md": 'id = "MIS-0004"\nstatus = "done"',
            "missions/MIS-0004-older/report.md": '+++\nmission = "MIS-0004"\nminutes = 5\n+++\n',
        }
        with tempfile.TemporaryDirectory() as tmp:
            work = write(Path(tmp), {**VALID, **changes})
            (work / "missions/MIS-0004-older/report.md").write_text(changes["missions/MIS-0004-older/report.md"], encoding="utf-8")
            (work / "nanofactory.toml").write_text(toml, encoding="utf-8")
            (work / "archive").mkdir()
            (work / "archive" / "junk.md").write_text("not front matter", encoding="utf-8")
            out = subprocess.run([sys.executable, str(CHECK), str(work)], capture_output=True, text=True, check=False)
            return out.returncode, out.stdout

    def test_legacy_history_is_exempt(self):
        self.assertEqual(self.legacy_run("[legacy]\nMIS = 4\nDEC = 3\n"), (0, ""))

    def test_without_legacy_history_fails(self):
        code, out = self.legacy_run("")
        self.assertEqual(code, 1)
        for needle in ("'withdrawn'", "needs report.md", "not accepted", "front matter lacks", "NB-0007"):
            self.assertIn(needle, out)

    def test_legacy_stops_at_its_number(self):
        code, out = self.legacy_run("[legacy]\nMIS = 3\nDEC = 3\n")
        self.assertEqual(code, 1)
        self.assertIn("MIS-0004-older/report.md: front matter lacks", out)
        self.assertNotIn("MIS-0003", out)

    def test_legacy_keeps_unique_ids_and_front_matter(self):
        with tempfile.TemporaryDirectory() as tmp:
            work = write(Path(tmp), {**VALID, "decisions/DEC-0001-dup.md": 'id = "DEC-0001"\nstatus = "accepted"', "decisions/DEC-0002-bare.md": "+++"})
            (work / "nanofactory.toml").write_text("[legacy]\nDEC = 9\n", encoding="utf-8")
            out = subprocess.run([sys.executable, str(CHECK), str(work)], capture_output=True, text=True, check=False)
        self.assertEqual(out.returncode, 1)
        self.assertIn("also used by", out.stdout)
        self.assertIn("front matter is not closed", out.stdout)


if __name__ == "__main__":
    unittest.main()
