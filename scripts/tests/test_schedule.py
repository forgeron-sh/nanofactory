"""Tests of plugin/scripts/schedule on synthetic planning snapshots.

No Linear, no network, no real ticket: every identifier, team and date below is made up. The calendar
used throughout: as_of is Thursday 2026-12-10, and a project runs Monday 2026-12-07 to Friday
2026-12-18, which is 10 working days: 4 elapsed (Monday to Thursday, today included), 6 remaining.
"""

import importlib.machinery
import importlib.util
import json
import math
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import test_velocity as tv

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "plugin" / "scripts" / "schedule"

START, TARGET = "2026-12-07", "2026-12-18"
P = "P-AAA-1"


def load():
    loader = importlib.machinery.SourceFileLoader("schedule_script", str(SCRIPT))
    spec = importlib.util.spec_from_loader("schedule_script", loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


def ticket(identifier, status, planned, project=P, measured=None, team="AAA", day="2026-12-08"):
    done = status == "Done"
    return {
        "identifier": identifier, "team": team, "kind": "Task", "project": project, "status": status,
        "planned_points": planned, "planned_afterwards": False, "measured_points": measured,
        "completed_at": f"{day}T10:00:00Z" if done else None,
    }


def history(per_day=4):
    """Five worked days of `per_day` planned points done outside any project: Vmax is `per_day`, measured."""
    return [ticket(f"ZZZ-{i}", "Done", per_day, project="P-ZZZ-1", team="ZZZ", day=str(day))
            for i, day in enumerate(tv.workdays(5))]


def dated(identifier=P, start=START, target=TARGET, team="AAA", priority=2, status="In Progress",
          initiative=None):
    return {"identifier": identifier, "team": team, "status": status, "priority": priority,
            "start_date": start, "target_date": target, "initiative": initiative}


def share_of(project, share):
    return [{"week": "2026-12-07", "total": 1, "shares": [{"project": project, "share": share}]}]


def make(tickets, project=None, share=0.5, extra_projects=(), initiatives=(), weeks=None, with_history=True,
         **calendar):
    projects = [project or dated(), *extra_projects]
    snap = tv.snapshot(([*history()] if with_history else []) + list(tickets), projects=projects,
                       weeks=share_of((project or dated())["identifier"], share) if weeks is None else weeks,
                       **calendar)
    snap["initiatives"] = list(initiatives)
    return snap


def position(snap, identifier=P):
    result = load().compute(snap)
    return next(p for p in result["positions"] if p["identifier"] == identifier)


def ten(done_points, in_progress=0, todo=None):
    """A project of 10 planned points: `done_points` done, `in_progress` in progress, the rest to do."""
    todo = 10 - done_points - in_progress if todo is None else todo
    out = []
    for status, points in (("Done", done_points), ("In Progress", in_progress), ("Todo", todo)):
        if points:
            out.append(ticket(f"AAA-{status[:2]}", status, points))
    return out


class Verdicts(unittest.TestCase):
    """Planned-to-date is 4 of 10. With a share of 0.5 and Vmax 4 the expected throughput is 2 points a day."""

    def test_the_straight_line_and_the_working_days(self):
        pos = position(make(ten(3)))
        self.assertEqual((pos["working_days"]["total"], pos["working_days"]["elapsed"],
                          pos["working_days"]["remaining"]), (10, 4, 6))
        self.assertAlmostEqual(pos["planned_to_date"], 4.0)
        self.assertEqual(pos["done_to_date"], 3)
        self.assertAlmostEqual(pos["variance_points"], -1.0)
        self.assertAlmostEqual(pos["expected_throughput"]["value"], 2.0)

    def test_a_delay_of_exactly_half_a_day_is_on_track(self):
        pos = position(make(ten(3)))  # -1 point at 2 points a day
        self.assertAlmostEqual(pos["variance_days"], -0.5)
        self.assertEqual(pos["verdict"], "on track")

    def test_a_delay_of_more_than_half_a_day_is_behind(self):
        pos = position(make(ten(3), share=0.4))  # -1 point at 1.6 points a day = -0.625 day
        self.assertAlmostEqual(pos["variance_days"], -0.625)
        self.assertEqual(pos["verdict"], "behind")

    def test_an_advance_of_exactly_half_a_day_is_on_track(self):
        pos = position(make(ten(5)))  # +1 point at 2 points a day
        self.assertAlmostEqual(pos["variance_days"], 0.5)
        self.assertEqual(pos["verdict"], "on track")

    def test_an_advance_of_more_than_half_a_day_is_ahead(self):
        pos = position(make(ten(5), share=0.4))  # +0.625 day, needed allocation 5/6 per day over 4 = 21 %
        self.assertAlmostEqual(pos["variance_days"], 0.625)
        self.assertEqual(pos["verdict"], "ahead")

    def test_ahead_says_the_share_it_could_free(self):
        pos = position(make(ten(5), share=0.4))
        self.assertAlmostEqual(pos["needed_allocation"]["value"], (5 / 6) / 4)
        self.assertAlmostEqual(pos["could_free_share"], 0.4 - (5 / 6) / 4)
        self.assertIsNone(pos["needs_allocation"])

    def test_an_advance_is_not_ahead_when_the_needed_allocation_is_not_below_the_share(self):
        # +2 points, but 4 points left over 6 days is 1/6 of Vmax: above a share of 0.1
        pos = position(make(ten(6), share=0.1))
        self.assertGreater(pos["variance_days"], 0.5)
        self.assertEqual(pos["verdict"], "behind")  # the needed allocation is above its share
        # at exactly the share it is neither ahead nor behind
        pos = position(make(ten(6), share=(4 / 6) / 4))
        self.assertEqual(pos["verdict"], "on track")

    def test_the_needed_allocation_above_the_share_is_behind_even_without_a_delay(self):
        pos = position(make(ten(4), share=0.2))  # variance 0; 6 points over 6 days = 1/day = 25 % > 20 %
        self.assertAlmostEqual(pos["variance_points"], 0.0)
        self.assertEqual(pos["verdict"], "behind")
        self.assertAlmostEqual(pos["needs_allocation"], 0.25)

    def test_the_needed_allocation_equal_to_the_share_is_on_track(self):
        pos = position(make(ten(4), share=0.25))
        self.assertEqual(pos["verdict"], "on track")

    def test_a_ticket_in_progress_counts_three_quarters_of_its_points(self):
        pos = position(make(ten(2, in_progress=4)))  # remaining 4 todo + 4 * 0.75 = 7
        self.assertAlmostEqual(pos["points"]["remaining"], 7.0)
        self.assertAlmostEqual(pos["required_rate"]["value"], 7 / 6)
        self.assertEqual(pos["done_to_date"], 2)  # in progress is not done

    def test_points_to_cut_when_the_needed_allocation_is_above_full(self):
        # 10 points left over 1 working day: 10 per day against Vmax 4
        snap = make(ten(0), project=dated(start="2026-12-07", target="2026-12-11"))
        pos = position(snap)
        self.assertEqual(pos["working_days"]["remaining"], 1)
        self.assertAlmostEqual(pos["needed_allocation"]["value"], 2.5)
        self.assertAlmostEqual(pos["points_to_cut"], 10 - 4 * 1)
        self.assertEqual(pos["verdict"], "behind")

    def test_no_points_to_cut_at_or_below_full_allocation(self):
        pos = position(make(ten(3)))
        self.assertIsNone(pos["points_to_cut"])

    def test_a_day_off_and_a_skipped_day_leave_the_straight_line_and_the_remaining_days(self):
        # Friday 2026-12-11 off, Monday 2026-12-14 skipped: 8 working days, 4 elapsed, 4 remaining
        pos = position(make(ten(3), days_off=["2026-12-11"], skipped_days=["2026-12-14"]))
        self.assertEqual((pos["working_days"]["total"], pos["working_days"]["elapsed"],
                          pos["working_days"]["remaining"]), (8, 4, 4))
        self.assertAlmostEqual(pos["planned_to_date"], 10 * 4 / 8)
        self.assertAlmostEqual(pos["required_rate"]["value"], 7 / 4)

    def test_a_weekend_is_not_a_working_day_even_inside_the_range(self):
        pos = position(make(ten(3), project=dated(start="2026-12-04", target="2026-12-21")))
        self.assertEqual(pos["working_days"]["total"], 12)  # 4, 7-11, 14-18, 21 December

    def test_past_the_target_with_work_left_is_behind_with_an_infinite_required_rate_said_in_words(self):
        snap = make(ten(4), project=dated(start="2026-11-23", target="2026-12-04"))
        pos = position(snap)
        self.assertEqual(pos["working_days"]["remaining"], 0)
        self.assertEqual(pos["verdict"], "behind")
        self.assertIsNone(pos["required_rate"]["value"])
        self.assertTrue(pos["required_rate"]["infinite"])
        self.assertIn("no working day left", pos["required_rate"]["text"])
        self.assertTrue(pos["needed_allocation"]["infinite"])
        self.assertAlmostEqual(pos["points_to_cut"], 6.0)
        text = subprocess_text(snap)
        self.assertIn("infinite", text)
        self.assertNotIn("inf ", text)
        self.assertNotIn("Traceback", text)

    def test_past_the_target_with_nothing_left_is_not_behind(self):
        pos = position(make(ten(10), project=dated(start="2026-11-23", target="2026-12-04")))
        self.assertEqual(pos["required_rate"]["value"], 0)
        self.assertNotEqual(pos["verdict"], "behind")

    def test_before_the_start_nothing_is_planned_yet(self):
        pos = position(make(ten(0), project=dated(start="2026-12-14", target="2026-12-18")))
        self.assertEqual(pos["working_days"]["elapsed"], 0)
        self.assertEqual(pos["planned_to_date"], 0)

    def test_done_after_as_of_is_not_done_and_a_cancelled_ticket_is_out_of_scope(self):
        late = ticket("AAA-L", "Done", 3, day="2026-12-11")
        cancelled = ticket("AAA-C", "Canceled", 8)
        pos = position(make([ticket("AAA-D", "Done", 3), late, cancelled, ticket("AAA-T", "Todo", 4)]))
        self.assertEqual(pos["points"]["total"], 10)
        self.assertEqual(pos["done_to_date"], 3)

    def test_a_ticket_landing_is_done(self):
        pos = position(make([ticket("AAA-D", "Done", 3), ticket("AAA-L", "Landing", 2), ticket("AAA-T", "Todo", 4)]))
        self.assertEqual(pos["done_to_date"], 5)

    def test_measured_points_of_the_done_tickets_are_shown_beside(self):
        pos = position(make([ticket("AAA-1", "Done", 3, measured=5), ticket("AAA-2", "Done", 2),
                             ticket("AAA-3", "Todo", 5)]))
        self.assertEqual(pos["done_to_date"], 5)
        self.assertEqual(pos["measured_done_to_date"], 5)
        self.assertEqual(pos["measured_tickets"], 1)

    def test_a_ticket_with_no_planned_points_is_counted_aside(self):
        pos = position(make([ticket("AAA-1", "Done", 3), ticket("AAA-2", "Todo", None), ticket("AAA-3", "Todo", 7)]))
        self.assertEqual(pos["points"]["total"], 10)
        self.assertEqual(pos["points"]["unplanned_tickets"], 1)

    def test_other_kinds_and_other_projects_are_not_counted(self):
        spike = ticket("AAA-S", "Todo", 8)
        spike["kind"] = "Spike"
        other = ticket("AAA-O", "Todo", 8, project="P-AAA-9")
        pos = position(make([*ten(3), spike, other]))
        self.assertEqual(pos["points"]["total"], 10)

    def test_a_project_without_dates_says_so_and_has_no_verdict(self):
        pos = position(make(ten(3), project=dated(start=None, target=None)))
        self.assertIsNone(pos["verdict"])
        self.assertIn("no target date", pos["note"])
        pos = position(make(ten(3), project=dated(start=None)))
        self.assertIsNone(pos["verdict"])
        self.assertIn("no start date", pos["note"])

    def test_only_active_projects_have_a_line(self):
        planned = dated("P-AAA-2", status="Planned")
        result = load().compute(make(ten(3), extra_projects=[planned]))
        self.assertEqual([p["identifier"] for p in result["positions"]], [P])


class Provisional(unittest.TestCase):
    def snap(self, days):
        history_ = history()[:days]
        snap = make(ten(3), with_history=False)
        snap["tickets"] += history_
        return snap

    def test_when_vmax_is_not_estimable_the_line_says_it_uses_the_provisional_value(self):
        snap = self.snap(3)
        pos = position(snap)
        self.assertTrue(pos["uses_provisional"])
        self.assertEqual(pos["expected_throughput"]["label"], "provisional")
        text = subprocess_text(snap)
        for line in text.splitlines():
            if line.startswith("P-AAA-1"):
                self.assertIn("provisional", line)
        self.assertGreaterEqual(text.count("provisional"), 1)

    def test_with_vmax_estimable_the_line_does_not(self):
        pos = position(make(ten(3)))
        self.assertFalse(pos["uses_provisional"])
        self.assertNotIn("provisional", subprocess_text(make(ten(3))))

    def test_without_any_active_day_there_is_no_throughput_and_nothing_is_invented(self):
        pos = position(make(ten(0), with_history=False))
        self.assertIsNone(pos["expected_throughput"]["value"])
        self.assertIsNone(pos["variance_days"])
        self.assertIsNone(pos["needed_allocation"]["value"])
        self.assertEqual(pos["verdict"], "not estimable")
        self.assertIn("not estimable", subprocess_text(make(ten(0), with_history=False)))


def initiative_snap(initiative_target="2026-12-24", initiative_start="2026-12-07"):
    a = dated("P-AAA-1", initiative="I-1")
    b = dated("P-AAA-2", start="2026-12-14", target="2026-12-24", status="Planned", initiative="I-1")
    initiative = {"identifier": "I-1", "start_date": initiative_start, "target_date": initiative_target}
    tickets = [ticket("AAA-1", "Done", 6), ticket("AAA-2", "Todo", 4),
               ticket("AAA-3", "Todo", 10, project="P-AAA-2")]
    return make(tickets, project=a, extra_projects=[b], initiatives=[initiative])


class Initiatives(unittest.TestCase):
    snap = staticmethod(initiative_snap)

    def test_the_position_of_an_initiative_covers_all_its_deliveries(self):
        pos = position(self.snap(), "I-1")
        self.assertEqual(pos["kind"], "initiative")
        self.assertEqual(pos["points"]["total"], 20)
        self.assertEqual(pos["done_to_date"], 6)
        # 14 working days from 7 to 24 December (23 and 24 included, 25 is not worked here): 7-11, 14-18, 21-24
        self.assertEqual(pos["working_days"]["total"], 14)
        self.assertEqual(pos["working_days"]["elapsed"], 4)
        self.assertAlmostEqual(pos["planned_to_date"], 20 * 4 / 14)

    def test_the_share_of_an_initiative_is_that_of_its_active_projects(self):
        pos = position(self.snap(), "I-1")
        self.assertAlmostEqual(pos["share"], 0.5)

    def test_an_initiative_without_an_active_project_has_no_line(self):
        snap = self.snap()
        snap["projects"][0]["status"] = "Completed"
        result = load().compute(snap)
        self.assertEqual([p["identifier"] for p in result["positions"]], [])

    def test_the_start_of_an_initiative_without_one_is_the_earliest_start_of_its_projects(self):
        pos = position(self.snap(initiative_start=None), "I-1")
        self.assertEqual(pos["start_date"], "2026-12-07")

    def test_an_initiative_without_a_target_date_says_so(self):
        pos = position(self.snap(initiative_target=None), "I-1")
        self.assertIsNone(pos["verdict"])
        self.assertIn("no target date", pos["note"])


def undated_snap(**calendar):
    a = dated("P-AAA-1", start=None, target=None, priority=2)
    b = dated("P-AAA-2", start=None, target=None, priority=3)
    tickets = [ticket("AAA-1", "Todo", 8), ticket("AAA-2", "Todo", 6, project="P-AAA-2"),
               ticket("AAA-3", "Done", 5, project="P-AAA-2")]
    return make(tickets, project=a, extra_projects=[b], weeks=[], **calendar)


class DateUndated(unittest.TestCase):
    """Two active projects share the team's allocation 1 equally; Vmax 4: the team delivers 4 points a day."""

    snap = staticmethod(undated_snap)

    def dates(self, snap):
        return {d["identifier"]: d for d in load().compute_dates(snap)["dates"]}

    def test_two_projects_in_sequence_by_priority(self):
        dates = self.dates(self.snap())
        # P-AAA-1: 8 points at 4 a day = 2 days from today, Thursday 10 December: 10 and 11 December
        self.assertEqual((dates["P-AAA-1"]["start_date"], dates["P-AAA-1"]["target_date"]),
                         ("2026-12-10", "2026-12-11"))
        # P-AAA-2 starts the next working day, Monday 14 December: 6 points = 2 days, 14 and 15 December
        self.assertEqual((dates["P-AAA-2"]["start_date"], dates["P-AAA-2"]["target_date"]),
                         ("2026-12-14", "2026-12-15"))

    def test_the_order_follows_the_priority_not_the_identifier(self):
        snap = self.snap()
        snap["projects"][0]["priority"], snap["projects"][1]["priority"] = 3, 1
        dates = self.dates(snap)
        self.assertEqual(dates["P-AAA-2"]["start_date"], "2026-12-10")
        self.assertEqual(dates["P-AAA-1"]["start_date"], "2026-12-14")

    def test_no_priority_comes_after_every_priority(self):
        snap = self.snap()
        snap["projects"][0]["priority"] = 0
        dates = self.dates(snap)
        self.assertLess(dates["P-AAA-2"]["start_date"], dates["P-AAA-1"]["start_date"])

    def test_the_days_are_the_working_days_of_the_calendar(self):
        dates = self.dates(self.snap(days_off=["2026-12-11"], skipped_days=["2026-12-14"]))
        # 10 December, then 15 December (11 off, 12-13 weekend, 14 skipped)
        self.assertEqual(dates["P-AAA-1"]["target_date"], "2026-12-15")
        self.assertEqual(dates["P-AAA-2"]["start_date"], "2026-12-16")
        self.assertEqual(dates["P-AAA-2"]["target_date"], "2026-12-17")

    def test_a_part_of_a_day_is_rounded_up(self):
        snap = self.snap()
        snap["tickets"][-3]["planned_points"] = 9  # 9 / 4 = 2.25 days -> 3
        dates = self.dates(snap)
        self.assertEqual(dates["P-AAA-1"]["target_date"], "2026-12-14")

    def test_a_dated_project_before_an_undated_one_pushes_its_start(self):
        snap = self.snap()
        snap["projects"][0].update(start_date="2026-12-10", target_date="2026-12-16")
        dates = self.dates(snap)
        self.assertNotIn("P-AAA-1", dates)
        self.assertEqual(dates["P-AAA-2"]["start_date"], "2026-12-17")

    def test_a_dated_project_is_not_given_dates(self):
        snap = self.snap()
        snap["projects"][1].update(start_date="2026-12-14", target_date="2026-12-15")
        self.assertEqual(sorted(self.dates(snap)), ["P-AAA-1"])

    def test_an_initiative_spans_its_projects(self):
        snap = self.snap()
        for p in snap["projects"]:
            p["initiative"] = "I-1"
        snap["initiatives"] = [{"identifier": "I-1", "start_date": None, "target_date": None}]
        dates = self.dates(snap)
        self.assertEqual((dates["I-1"]["start_date"], dates["I-1"]["target_date"]), ("2026-12-10", "2026-12-15"))
        self.assertEqual(dates["I-1"]["kind"], "initiative")

    def test_no_throughput_figure_gives_no_date_and_says_why(self):
        snap = self.snap()
        snap["tickets"] = [t for t in snap["tickets"] if t["status"] != "Done"]
        result = load().compute_dates(snap)
        self.assertEqual([d["target_date"] for d in result["dates"]], [None, None])
        self.assertIn("no throughput", result["dates"][0]["note"])

    def test_a_completed_project_is_not_dated(self):
        snap = self.snap()
        snap["projects"][1]["status"] = "Completed"
        self.assertEqual(sorted(self.dates(snap)), ["P-AAA-1"])


class Ordering(unittest.TestCase):
    """Equal priorities by the number of the identifier, and never before a project it depends on."""

    def snap(self, identifiers, **depends):
        projects = [dated(i, start=None, target=None, priority=2) for i in identifiers]
        for project in projects:
            project["depends_on"] = depends.get(project["identifier"].replace("-", "_"), [])
        tickets = [ticket(f"AAA-{n}", "Todo", 4, project=i) for n, i in enumerate(identifiers, 1)]
        return make(tickets, project=projects[0], extra_projects=projects[1:], weeks=[])

    def starts(self, snap):
        return {d["identifier"]: d["start_date"] for d in load().compute_dates(snap)["dates"]}

    def test_equal_priorities_are_ordered_by_the_number_not_the_text(self):
        starts = self.starts(self.snap(["P-AAA-10", "P-AAA-11", "P-AAA-3"]))
        self.assertLess(starts["P-AAA-3"], starts["P-AAA-10"])
        self.assertLess(starts["P-AAA-10"], starts["P-AAA-11"])

    def test_a_project_is_not_dated_before_one_it_depends_on(self):
        starts = self.starts(self.snap(["P-AAA-1", "P-AAA-2"], P_AAA_1=["P-AAA-2"]))
        self.assertLess(starts["P-AAA-2"], starts["P-AAA-1"])

    def test_a_dependency_of_another_team_is_waited_for(self):
        snap = self.snap(["P-AAA-1", "P-BBB-1"], P_AAA_1=["P-BBB-1"])
        snap["projects"][1]["team"] = "BBB"
        snap["tickets"][1]["team"] = "BBB"
        dates = {d["identifier"]: d for d in load().compute_dates(snap)["dates"]}
        self.assertGreater(dates["P-AAA-1"]["start_date"], dates["P-BBB-1"]["target_date"])

    def test_a_dependency_cycle_is_refused(self):
        snap = self.snap(["P-AAA-1", "P-AAA-2"], P_AAA_1=["P-AAA-2"], P_AAA_2=["P-AAA-1"])
        schedule = load()
        with self.assertRaises(schedule.Invalid):
            schedule.compute_dates(snap)


def run_script(snap, *args):
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "snapshot.json"
        path.write_text(snap if isinstance(snap, str) else json.dumps(snap), encoding="utf-8")
        return subprocess.run([sys.executable, str(SCRIPT), "--snapshot", str(path), *args],
                              capture_output=True, text=True, check=False)


def subprocess_text(snap, *args):
    out = run_script(snap, *args)
    assert out.returncode == 0, out.stderr
    return out.stdout


class Command(unittest.TestCase):
    def test_one_line_per_project_and_initiative_with_every_figure(self):
        snap = initiative_snap()
        text = subprocess_text(snap)
        lines = [line for line in text.splitlines() if line.startswith(("P-", "I-"))]
        self.assertEqual([line.split(" ")[0] for line in lines], ["P-AAA-1", "I-1"])
        for line in lines:
            for expected in ("planned-to-date", "done-to-date", "measured", "variance", "required rate",
                             "needed allocation", "share"):
                self.assertIn(expected, line)
            self.assertRegex(line, r"(BEHIND|ON TRACK|AHEAD)")

    def test_a_behind_line_names_the_allocation_it_needs_and_an_ahead_one_the_share_it_could_free(self):
        behind = subprocess_text(make(ten(4), share=0.2))
        self.assertRegex(behind, r"BEHIND.*needs an allocation of 25 %")
        ahead = subprocess_text(make(ten(5), share=0.4))
        self.assertRegex(ahead, r"AHEAD.*could free")
        cut = subprocess_text(make(ten(0), project=dated(start="2026-12-07", target="2026-12-11")))
        self.assertRegex(cut, r"cut 6 points")

    def test_json_prints_the_same_figures(self):
        snap = make(ten(3), share=0.4)
        data = json.loads(subprocess_text(snap, "--format", "json"))
        self.assertEqual(set(data), {"as_of", "time_zone", "throughput_basis", "positions"})
        pos = data["positions"][0]
        self.assertEqual(pos["verdict"], "behind")
        self.assertIn("-0.62", subprocess_text(snap))
        self.assertEqual(data["throughput_basis"]["label"], "measured")

    def test_json_never_holds_infinity(self):
        snap = make(ten(4), project=dated(start="2026-11-23", target="2026-12-04"))
        raw = subprocess_text(snap, "--format", "json")
        self.assertNotIn("Infinity", raw)
        data = json.loads(raw)
        self.assertTrue(data["positions"][0]["required_rate"]["infinite"])

    def test_date_undated_prints_the_dates_in_text_and_json(self):
        snap = undated_snap()
        text = subprocess_text(snap, "--date-undated")
        self.assertIn("P-AAA-1: start 2026-12-10, target 2026-12-11", text)
        self.assertIn("P-AAA-2: start 2026-12-14, target 2026-12-15", text)
        data = json.loads(subprocess_text(snap, "--date-undated", "--format", "json"))
        self.assertEqual([d["identifier"] for d in data["dates"]], ["P-AAA-1", "P-AAA-2"])

    def test_date_undated_with_nothing_undated(self):
        text = subprocess_text(make(ten(3)), "--date-undated")
        self.assertIn("no project or initiative without a target date", text)

    def test_the_same_snapshot_gives_the_same_output(self):
        snap = make(ten(3))
        self.assertEqual(subprocess_text(snap), subprocess_text(snap))

    def test_an_invalid_snapshot_exits_2_and_says_where(self):
        for mutate, where in ((lambda s: s.update(version=2), "version"),
                              (lambda s: s["projects"][0].update(target_date="soon"), "projects[0].target_date"),
                              (lambda s: s["projects"][0].update(priority=9), "projects[0].priority"),
                              (lambda s: s["projects"][0].update(initiative=3), "projects[0].initiative"),
                              (lambda s: s.update(initiatives=[{"identifier": "I-1", "target_date": "x"}]),
                               "initiatives[0].target_date")):
            snap = make(ten(3))
            mutate(snap)
            out = run_script(snap)
            self.assertEqual(out.returncode, 2, where)
            self.assertIn(where, out.stderr)
            self.assertEqual(out.stdout, "")

    def test_a_target_before_the_start_is_refused(self):
        out = run_script(make(ten(3), project=dated(start="2026-12-18", target="2026-12-07")))
        self.assertEqual(out.returncode, 2)
        self.assertIn("projects[0].target_date", out.stderr)

    def test_a_file_that_is_not_json_or_missing(self):
        self.assertEqual(run_script("not json").returncode, 2)
        missing = subprocess.run([sys.executable, str(SCRIPT), "--snapshot", "/nonexistent/snap.json"],
                                 capture_output=True, text=True, check=False)
        self.assertEqual(missing.returncode, 1)


class ProtocolSection(unittest.TestCase):
    def listed(self, column):
        text = tv.PROTOCOL.read_text(encoding="utf-8")
        match = re.search(r"^## 8\. The planning snapshot\n(.*?)(?=^## |\Z)", text, re.S | re.M)
        self.assertIsNotNone(match)
        kind, fields, header = None, set(), []
        for line in match.group(1).splitlines():
            heading = re.match(r"^### (.+)$", line)
            if heading:
                title = heading.group(1).strip()
                kind = "snapshot" if title == "The snapshot" else title
                continue
            if line.startswith("| Field |"):
                header = [c.strip() for c in line.strip("|").split("|")]
                continue
            cell = re.match(r"^\| `([a-z_]+)` \|", line)
            if cell and kind and column in header:
                value = [c.strip() for c in line.strip("|").split("|")][header.index(column)]
                if value == "reads":
                    fields.add(f"{kind}.{cell.group(1)}")
        return fields

    def test_the_section_has_a_schedule_column_that_marks_what_schedule_reads(self):
        out = subprocess.run([sys.executable, str(SCRIPT), "--fields"], capture_output=True, text=True, check=True)
        read = set(out.stdout.split())
        self.assertTrue(read)
        self.assertEqual(sorted(read - self.listed("schedule")), [])
        self.assertEqual(sorted(self.listed("schedule") - read), [])

    def test_every_field_actually_read_is_listed(self):
        schedule = load()
        schedule.ACCESSED.clear()
        schedule.VELOCITY.ACCESSED.clear()
        snap = make(ten(3), initiatives=[{"identifier": "I-1", "start_date": None, "target_date": "2026-12-24"}])
        snap["projects"][0]["initiative"] = "I-1"
        snap["allocation"]["days"] = [{"day": tv.AS_OF, "total": 1, "shares": [{"project": P, "share": 0.5}]}]
        schedule.compute(snap)
        schedule.compute_dates(snap)
        seen = set(schedule.ACCESSED) | set(schedule.VELOCITY.ACCESSED)
        self.assertEqual(sorted(seen - self.listed("schedule")), [])
        self.assertEqual(sorted(seen - set(schedule.READS_FLAT())), [])
        self.assertEqual(sorted(set(schedule.READS_FLAT()) - seen), [])

    def test_a_read_of_an_unlisted_field_fails(self):
        with self.assertRaises(AssertionError):
            load().get({"colour": "red"}, "projects", "colour")

    def test_the_schedule_column_does_not_disturb_the_velocity_test(self):
        self.assertTrue(tv.listed_fields() >= self.listed("velocity"))


if __name__ == "__main__":
    unittest.main()
