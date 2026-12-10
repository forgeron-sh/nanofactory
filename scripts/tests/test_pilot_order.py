"""Tests of plugin/scripts/pilot-order on synthetic cockpit data and synthetic pilot orders.

No Linear, no network, no real ticket: the data is built by cockpit-data from the planning snapshot of the
`schedule` tests (as_of Thursday 2026-12-10, so the next working day is Friday 2026-12-11), without GitHub.
An order is a dict that `text` writes in the fixed subset of YAML the protocol defines, so that each test
changes one thing of a passing order and names the refusal it expects.
"""

import importlib.machinery
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import test_cockpit_data as tc
import test_schedule as ts

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "plugin" / "scripts" / "pilot-order"
PROTOCOL = ROOT / "plugin" / "reference" / "protocol.md"
METHOD = ROOT / "plugin" / "reference" / "METHOD.md"
SKILL = ROOT / "plugin" / "skills" / "nf-pilot" / "SKILL.md"

P1, P2 = "P-AAA-1", "P-AAA-2"
TARGET_DAY = "2026-12-11"


def build_data(**kw):
    """Cockpit data of a team with two active projects, built the way cockpit-data builds it."""
    tickets = [ts.ticket("AAA-Do", "Done", 3), ts.ticket("AAA-T1", "Todo", 5), ts.ticket("AAA-T2", "Todo", 3),
               ts.ticket("AAA-Bk", "Backlog", 2), ts.ticket("AAA-B1", "Todo", 8, project=P2)]
    weeks = [{"week": "2026-12-07", "total": 1, "shares": [{"project": P1, "share": 0.5},
                                                           {"project": P2, "share": 0.5}]}]
    snap = ts.make(tickets, extra_projects=[ts.dated(P2, target="2026-12-24", priority=3, start="2026-12-07")],
                   weeks=weeks, **kw)
    module = tc.load()
    return json.loads(json.dumps(module.build(snap, None, 30, False, "2026-12-10T21:00:00Z")))


def good_order(data):
    """An order that passes against `data`: its base values are those of the data."""
    position = {p["identifier"]: p for p in data["positions"] if p["kind"] == "project"}
    rows = []
    for project in sorted(data["projects"], key=lambda p: p["identifier"]):
        pid = project["identifier"]
        rows.append({"project": pid, "base_priority": project["priority"], "priority": project["priority"],
                     "base_target_date": project["target_date"], "target_date": project["target_date"],
                     "date_why": "", "base_remaining_points": position[pid]["points"]["remaining"],
                     "share": 0.5})
    return {
        "pilot_order": 1, "team": "AAA", "base_fingerprint": data["version"]["fingerprint"],
        "base_built": data["version"]["built"], "target_day": TARGET_DAY, "allocation_total": 1,
        "velocity_assumption": None, "note": "", "projects": rows, "cuts": [], "run": [], "expected": [],
        "skips": [],
    }


def scalar(value):
    if value is None:
        return "null"
    if isinstance(value, str):
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}(T[\d:]+Z)?", value) or re.fullmatch(r"[A-Za-z][\w.-]*", value):
            return value if value not in ("null", "true", "false") else json.dumps(value)
        return json.dumps(value)
    return json.dumps(value)


def text(order):
    lines = []
    for key, value in order.items():
        if isinstance(value, list):
            if not value:
                lines.append(f"{key}: []")
                continue
            lines.append(f"{key}:")
            for item in value:
                first = True
                for k, v in item.items():
                    lines.append(f"  {'- ' if first else '  '}{k}: {scalar(v)}")
                    first = False
        else:
            lines.append(f"{key}: {scalar(value)}")
    return "\n".join(lines) + "\n"


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.data = build_data()

    def tearDown(self):
        self.tmp.cleanup()

    def run_script(self, order, data=None, command="check", *args):
        order_path, data_path = self.dir / "order.yaml", self.dir / "data.json"
        order_path.write_text(order if isinstance(order, str) else text(order), encoding="utf-8")
        data_path.write_text(json.dumps(self.data if data is None else data), encoding="utf-8")
        return subprocess.run([sys.executable, str(SCRIPT), command, "--order", str(order_path), "--data",
                               str(data_path), *args], capture_output=True, text=True, check=False)

    def order(self):
        return good_order(self.data)

    def refused(self, order, data=None):
        out = self.run_script(order, data)
        self.assertEqual(out.returncode, 3, out.stdout + out.stderr)
        self.assertEqual(out.stdout, "")
        return [line for line in out.stderr.splitlines() if line]


class Passing(Base):
    def test_an_order_that_passes_prints_the_changes_and_exits_0(self):
        order = self.order()
        order["allocation_total"] = 0.8
        order["projects"][0].update(priority=1, share=0.5)
        order["projects"][1].update(share=0.3)
        order["cuts"] = [{"project": P1, "ticket": "AAA-T2", "points": 3}]
        order["run"] = [{"project": P1, "ticket": "AAA-T1", "points": 5}]
        order["projects"][1].update(target_date="2026-12-31", date_why="the owner moves it")
        order["velocity_assumption"] = 12
        out = self.run_script(order)
        self.assertEqual(out.returncode, 0, out.stderr)
        lines = out.stdout.splitlines()
        for expected in (f"allocation day {TARGET_DAY} total 0.8",
                         f"allocation day {TARGET_DAY} {P1} share 0.5",
                         f"allocation day {TARGET_DAY} {P2} share 0.3",
                         f"priority {P1} 2 -> 1",
                         f"backlog AAA-T2 ({P1}, 3 points) with a comment",
                         f"due AAA-T1 {TARGET_DAY} ({P1}, 5 points)",
                         f"target {P2} 2026-12-24 -> 2026-12-31 why: the owner moves it",
                         f"record the order under {TARGET_DAY} in Allocation",
                         "velocity assumption 12 points per day: recorded, applied nowhere"):
            self.assertIn(expected, lines)
        self.assertEqual(out.stderr, "")

    def test_a_priority_or_date_that_is_unchanged_prints_no_line(self):
        out = self.run_script(self.order())
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertNotIn("priority", out.stdout)
        self.assertNotIn("target ", out.stdout)
        self.assertNotIn("backlog", out.stdout)

    def test_a_changed_fingerprint_alone_is_not_a_refusal_but_is_said(self):
        order = self.order()
        order["base_fingerprint"] = "000000000000"
        out = self.run_script(order)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("base changed since 000000000000", out.stdout)
        self.assertIn("base unchanged", self.run_script(self.order()).stdout)

    def test_the_json_format_lists_the_same_changes(self):
        order = self.order()
        order["projects"][0]["priority"] = 1
        out = self.run_script(order, None, "check", "--format", "json")
        self.assertEqual(out.returncode, 0, out.stderr)
        result = json.loads(out.stdout)
        self.assertEqual(result["target_day"], TARGET_DAY)
        self.assertIn({"kind": "priority", "project": P1, "from": 2, "to": 1}, result["changes"])

    def test_one_ticket_of_difference_in_the_remaining_points_still_passes(self):
        order = self.order()
        order["projects"][0]["base_remaining_points"] += 5  # the largest ticket of the project
        self.assertEqual(self.run_script(order).returncode, 0)

    def test_a_skipped_day_after_the_target_day_is_a_change_of_the_calendar(self):
        order = self.order()
        order["skips"] = [{"day": "2026-12-14", "why": "bridge"}]
        out = self.run_script(order)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("skip 2026-12-14 why: bridge", out.stdout.splitlines())


class Refusals(Base):
    def test_a_project_that_is_no_longer_active_is_refused(self):
        data = build_data()
        for project in data["projects"]:
            if project["identifier"] == P2:
                project["status"] = "Completed"
        data["positions"] = [p for p in data["positions"] if p["identifier"] != P2]
        reasons = self.refused(self.order(), data)
        self.assertEqual(len(reasons), 1)
        self.assertIn(P2, reasons[0])
        self.assertIn("no longer active", reasons[0])

    def test_a_project_the_data_does_not_know_is_refused(self):
        order = self.order()
        order["projects"].append({**order["projects"][0], "project": "P-AAA-9"})
        self.assertIn("P-AAA-9", self.refused(order)[0])

    def test_a_target_date_changed_since_the_base_is_refused(self):
        order = self.order()
        order["projects"][0]["base_target_date"] = "2026-12-17"
        order["projects"][0]["target_date"] = "2026-12-17"
        reasons = self.refused(order)
        self.assertEqual(len(reasons), 1)
        self.assertIn(f"{P1}: target date changed since the base (2026-12-17 in the order, 2026-12-18 now)", reasons[0])

    def test_a_priority_changed_since_the_base_is_refused(self):
        order = self.order()
        order["projects"][1]["base_priority"] = 1
        reasons = self.refused(order)
        self.assertEqual(len(reasons), 1)
        self.assertIn(f"{P2}: priority changed since the base (1 in the order, 3 now)", reasons[0])

    def test_remaining_points_beyond_one_ticket_are_refused(self):
        order = self.order()
        order["projects"][0]["base_remaining_points"] += 5.5
        reasons = self.refused(order)
        self.assertEqual(len(reasons), 1)
        self.assertIn(f"{P1}: remaining planned points changed since the base", reasons[0])
        self.assertIn("more than one ticket (5 points)", reasons[0])

    def test_a_target_day_that_is_not_the_next_working_day_is_refused(self):
        for day in ("2026-12-10", "2026-12-12", "2026-12-14"):
            order = self.order()
            order["target_day"] = day
            reasons = self.refused(order)
            self.assertEqual(len(reasons), 1, day)
            self.assertIn(f"target day {day} is not the next working day (2026-12-11)", reasons[0])

    def test_the_next_working_day_follows_the_calendar(self):
        data = build_data(days_off=["2026-12-11"])
        order = good_order(data)
        order["target_day"] = "2026-12-14"
        self.assertEqual(self.run_script(order, data).returncode, 0)
        order["target_day"] = TARGET_DAY
        self.assertIn("next working day (2026-12-14)", self.refused(order, data)[0])

    def test_every_reason_has_its_own_line(self):
        order = self.order()
        order["target_day"] = "2026-12-14"
        order["projects"][0]["base_priority"] = 4
        order["projects"][1]["base_target_date"] = "2026-12-23"
        order["projects"][1]["target_date"] = "2026-12-23"
        self.assertEqual(len(self.refused(order)), 3)

    def test_an_unknown_format_version_is_refused_naming_it(self):
        order = self.order()
        order["pilot_order"] = 2
        reasons = self.refused(order)
        self.assertEqual(len(reasons), 1)
        self.assertIn("format version 2 is not known (known: 1)", reasons[0])

    def test_a_version_that_is_not_a_number_is_refused_naming_it(self):
        reasons = self.refused("pilot_order: v1\nteam: AAA\n")
        self.assertIn("format version v1 is not known", reasons[0])

    def test_a_ticket_to_cut_that_is_not_an_open_unstarted_ticket_of_its_project_is_refused(self):
        for ticket, project in (("AAA-Do", P1), ("AAA-B1", P1), ("AAA-Nope", P1)):
            order = self.order()
            order["cuts"] = [{"project": project, "ticket": ticket, "points": 3}]
            self.assertIn(ticket, self.refused(order)[0])

    def test_a_ticket_to_run_that_is_done_is_refused(self):
        order = self.order()
        order["run"] = [{"project": P1, "ticket": "AAA-Do", "points": 3}]
        self.assertIn("AAA-Do", self.refused(order)[0])

    def test_planned_points_that_differ_from_the_ticket_are_refused(self):
        order = self.order()
        order["cuts"] = [{"project": P1, "ticket": "AAA-T2", "points": 5}]
        self.assertIn("AAA-T2: planned 3 points now, 5 in the order", self.refused(order)[0])


class Invalid(Base):
    def invalid(self, order):
        out = self.run_script(order)
        self.assertEqual(out.returncode, 2, out.stdout + out.stderr)
        self.assertEqual(out.stdout, "")
        return [line for line in out.stderr.splitlines() if line]

    def test_shares_above_the_total_are_invalid(self):
        order = self.order()
        order["allocation_total"] = 0.8
        self.assertIn("shares", self.invalid(order)[0])

    def test_a_share_or_total_outside_0_to_1_is_invalid(self):
        order = self.order()
        order["projects"][0]["share"] = 1.5
        self.assertIn("share", self.invalid(order)[0])
        order = self.order()
        order["allocation_total"] = 2
        self.assertIn("allocation_total", self.invalid(order)[0])

    def test_a_target_date_moved_without_a_reason_is_invalid(self):
        order = self.order()
        order["projects"][0]["target_date"] = "2026-12-21"
        self.assertIn("date_why", self.invalid(order)[0])

    def test_a_missing_key_is_invalid(self):
        order = self.order()
        del order["target_day"]
        self.assertIn("target_day", self.invalid(order)[0])

    def test_a_skipped_day_that_is_not_after_the_target_day_is_invalid(self):
        order = self.order()
        order["skips"] = [{"day": TARGET_DAY, "why": "no"}]
        self.assertIn("skips", self.invalid(order)[0])

    def test_syntax_outside_the_subset_is_invalid_with_its_line(self):
        for bad in ("pilot_order: 1\nteam: {a: 1}\n", "pilot_order: 1\n\tteam: AAA\n",
                    "pilot_order: 1\nprojects:\n  - project: P\n    nested:\n      a: 1\n",
                    "pilot_order: 1\nteam: &a AAA\n", "pilot_order: 1\nteam: AAA\nteam: AAA\n",
                    "pilot_order: 1\nthis is not a key\n", "pilot_order: 1\nteam: [a, b]\n"):
            out = self.run_script(bad)
            self.assertEqual(out.returncode, 2, bad + out.stderr)
            self.assertRegex(out.stderr, r"line \d+")

    def test_data_that_is_not_cockpit_data_exits_2(self):
        out = self.run_script(self.order(), {"not": "data"})
        self.assertEqual(out.returncode, 2)
        self.assertEqual(out.stdout, "")

    def test_a_missing_file_exits_1(self):
        out = subprocess.run([sys.executable, str(SCRIPT), "check", "--order", str(self.dir / "none"),
                              "--data", str(self.dir / "none")], capture_output=True, text=True, check=False)
        self.assertEqual(out.returncode, 1)


class Parser(unittest.TestCase):
    def test_the_subset_parses_scalars_lists_of_maps_comments_and_empty_lists(self):
        module = load()
        parsed = module.parse("# an order\npilot_order: 1\nteam: AAA\nnote: \"a, b: c # not a comment\"\n"
                              "velocity_assumption: null\nallocation_total: 0.8\nprojects:\n"
                              "  - project: P-1\n    share: 0.5\n    date_why: \"\"\n  - project: P-2\n    share: 0.5\n"
                              "cuts: []\n")
        self.assertEqual(parsed["pilot_order"], 1)
        self.assertEqual(parsed["allocation_total"], 0.8)
        self.assertEqual(parsed["note"], "a, b: c # not a comment")
        self.assertIsNone(parsed["velocity_assumption"])
        self.assertEqual(parsed["projects"], [{"project": "P-1", "share": 0.5, "date_why": ""},
                                              {"project": "P-2", "share": 0.5}])
        self.assertEqual(parsed["cuts"], [])

    def test_a_date_stays_text(self):
        self.assertEqual(load().parse("target_day: 2026-12-11\n")["target_day"], "2026-12-11")

    def test_the_text_the_tests_write_parses_back(self):
        order = good_order(build_data())
        order["note"] = "keep, every: date"
        parsed = load().parse(text(order))
        self.assertEqual(parsed["projects"], order["projects"])
        self.assertEqual(parsed["note"], order["note"])


class Compare(Base):
    def expected(self, order, **changes):
        position = {p["identifier"]: p for p in self.data["positions"] if p["kind"] == "project"}
        order["expected"] = [{"project": pid, "verdict": p["verdict"], "variance_days": p["variance_days"],
                              "needed_allocation": p["needed_allocation"]["value"], **changes}
                             for pid, p in position.items()]
        return order

    def test_what_was_expected_and_found_is_printed_per_project(self):
        out = self.run_script(self.expected(self.order()), None, "compare")
        self.assertEqual(out.returncode, 0, out.stderr)
        for pid in (P1, P2):
            self.assertRegex(out.stdout, rf"{pid}: expected [^\n]*, found [^\n]*, as expected")

    def test_a_difference_is_said_and_exits_0(self):
        out = self.run_script(self.expected(self.order(), verdict="ahead"), None, "compare")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("differs", out.stdout)
        self.assertIn("verdict ahead expected", out.stdout)

    def test_a_project_that_has_left_the_data_is_said(self):
        order = self.expected(self.order())
        data = json.loads(json.dumps(self.data))
        data["positions"] = [p for p in data["positions"] if p["identifier"] != P1]
        out = self.run_script(order, data, "compare")
        self.assertIn(f"{P1}: no position in the data", out.stdout)

    def test_the_positions_are_said_to_be_as_of_the_data(self):
        out = self.run_script(self.expected(self.order()), None, "compare")
        self.assertIn("as of 2026-12-10", out.stdout)


class Documents(unittest.TestCase):
    def test_the_protocol_defines_every_key_of_the_order(self):
        module = load()
        text_ = PROTOCOL.read_text(encoding="utf-8")
        self.assertIn("## 9. The pilot order", text_)
        section = text_.split("## 9. The pilot order", 1)[1]
        keys = set(module.TOP_KEYS) | {k for fields in module.LISTS.values() for k in fields}
        for key in keys:
            self.assertIn(f"`{key}`", section, key)
        for list_name in module.LISTS:
            self.assertIn(f"`{list_name}`", section, list_name)
        self.assertIn("scripts/pilot-order", section)

    def test_the_protocol_names_the_refusals_of_the_decision(self):
        section = PROTOCOL.read_text(encoding="utf-8").split("## 9. The pilot order", 1)[1]
        for phrase in ("no longer active", "target date", "priority", "one ticket", "next working day",
                       "format version"):
            self.assertIn(phrase, section)

    def test_the_skill_says_where_each_change_is_written(self):
        skill = SKILL.read_text(encoding="utf-8")
        self.assertTrue(skill.startswith("---\nname: nf-pilot\ndescription: "))
        for phrase in ("Allocation", "Backlog", "due date", "applied nowhere", "cockpit-data", "pilot-order check",
                       "pilot-order compare", "old date", "go"):
            self.assertIn(phrase, skill)

    def test_the_method_has_the_ritual_and_names_nf_pilot_for_the_dates(self):
        method = METHOD.read_text(encoding="utf-8")
        self.assertIn("The end of a working day", method)
        self.assertRegex(method, r"(?s)pilot.{0,200}then the daily")
        lever = method.split("## 10. Orchestration and merging", 1)[1]
        self.assertIn("only way", lever)
        self.assertIn("`nf-pilot`", lever)


def load():
    loader = importlib.machinery.SourceFileLoader("pilot_order_script", str(SCRIPT))
    spec = importlib.util.spec_from_loader("pilot_order_script", loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


if __name__ == "__main__":
    unittest.main()
