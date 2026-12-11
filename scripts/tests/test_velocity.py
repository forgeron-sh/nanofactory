"""Tests of plugin/scripts/velocity on synthetic planning snapshots.

No Linear, no network, no real ticket: every identifier, team and date below is made up.
"""

import datetime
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

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "plugin" / "scripts" / "velocity"
PROTOCOL = ROOT / "plugin" / "reference" / "protocol.md"

AS_OF = "2026-12-10"


def load():
    loader = importlib.machinery.SourceFileLoader("velocity_script", str(SCRIPT))
    spec = importlib.util.spec_from_loader("velocity_script", loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


def workdays(count, start="2026-11-02"):
    day = datetime.date.fromisoformat(start)
    found = []
    while len(found) < count:
        if day.isoweekday() <= 5:
            found.append(day)
        day += datetime.timedelta(days=1)
    return found


def done(identifier, day, planned, measured=None, team="AAA", kind="Task", afterwards=False, hour=10):
    return {
        "identifier": identifier, "team": team, "kind": kind, "project": "P-AAA-1", "status": "Done",
        "planned_points": planned, "planned_afterwards": afterwards, "measured_points": measured,
        "completed_at": f"{day}T{hour:02d}:00:00Z",
    }


def snapshot(tickets=(), projects=None, weeks=(), days=(), **calendar):
    cal = {"working_weekdays": [1, 2, 3, 4, 5], "days_off": [], "skipped_days": [], "time_zone": "UTC"}
    cal.update(calendar)
    return {
        "version": 1, "as_of": AS_OF, "tickets": list(tickets),
        "projects": projects if projects is not None else [], "initiatives": [],
        "allocation": {"weeks": list(weeks), "days": list(days)}, "calendar": cal,
    }


def project(identifier, team="AAA", status="In Progress"):
    return {"identifier": identifier, "team": team, "status": status, "priority": 2, "start_date": None,
            "target_date": None, "initiative": None}


def one_per_day(values, **extra):
    return [done(f"AAA-{i}", day, value, **extra) for i, (day, value) in enumerate(zip(workdays(len(values)), values))]


class Compute(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.velocity = load()

    def run_(self, snap):
        return self.velocity.compute(snap)

    def test_only_work_kinds_count(self):
        tickets = [done("AAA-1", "2026-12-07", 3, kind="Task"), done("AAA-2", "2026-12-07", 2, kind="Defect"),
                   done("AAA-3", "2026-12-07", 1, kind="Debt"), done("AAA-4", "2026-12-07", 8, kind="Feature"),
                   done("AAA-5", "2026-12-07", 5, kind="Spike"), done("AAA-6", "2026-12-07", 13, kind="Decision")]
        result = self.run_(snapshot(tickets))
        self.assertEqual(result["factory"]["velocity"]["planned_points"], 6)
        self.assertEqual(result["factory"]["velocity"]["tickets"], 3)
        self.assertEqual(result["left_out"]["not a work kind"], 3)

    def test_only_done_tickets_with_planned_points_count(self):
        canceled = done("AAA-2", "2026-12-07", 5)
        canceled["status"] = "Canceled"
        open_ = done("AAA-3", "2026-12-07", 5)
        open_["completed_at"] = None
        unplanned = done("AAA-4", "2026-12-07", None)
        result = self.run_(snapshot([done("AAA-1", "2026-12-07", 2), canceled, open_, unplanned]))
        self.assertEqual(result["factory"]["velocity"]["planned_points"], 2)
        self.assertEqual(result["left_out"], {"not done": 2, "no planned points": 1})

    def test_a_ticket_landing_counts_as_done(self):
        # NF-105: Landing and Done are both completed; a ticket counts from its close, not from its landing.
        landing = done("AAA-2", "2026-12-07", 3)
        landing["status"] = "Landing"
        result = self.run_(snapshot([done("AAA-1", "2026-12-07", 2), landing]))
        self.assertEqual(result["factory"]["velocity"]["planned_points"], 5)
        self.assertEqual(result["left_out"], {})

    def test_a_day_not_worked_is_never_active(self):
        tickets = [done("AAA-1", "2026-12-07", 3),  # Monday, a day off below
                   done("AAA-2", "2026-12-08", 3),  # Tuesday, skipped by an order
                   done("AAA-3", "2026-12-06", 3),  # Sunday
                   done("AAA-4", "2026-12-09", 5)]  # Wednesday, worked
        result = self.run_(snapshot(tickets, days_off=["2026-12-07"], skipped_days=["2026-12-08"]))
        days = [d["day"] for d in result["factory"]["velocity"]["daily"]]
        self.assertEqual(days, ["2026-12-09"])
        self.assertEqual(result["left_out"]["completed on a day not worked"], 3)

    def test_the_day_is_the_day_in_the_calendar_time_zone(self):
        late = done("AAA-1", "2026-12-07", 3, hour=23)  # 00:00 on Tuesday in Paris
        result = self.run_(snapshot([late], time_zone="Europe/Paris"))
        self.assertEqual(result["factory"]["velocity"]["daily"][0]["day"], "2026-12-08")

    def test_nothing_after_as_of_counts(self):
        result = self.run_(snapshot([done("AAA-1", "2026-12-11", 3)]))
        self.assertEqual(result["factory"]["velocity"]["active_days"], 0)

    def test_planned_and_measured_per_team_and_factory(self):
        tickets = [done("AAA-1", "2026-12-07", 3, 5), done("AAA-2", "2026-12-08", 2, 2),
                   done("BBB-1", "2026-12-08", 8, None, team="BBB")]
        result = self.run_(snapshot(tickets))
        factory = result["factory"]["velocity"]
        self.assertEqual((factory["planned_points"], factory["measured_points"], factory["active_days"]), (13, 7, 2))
        self.assertAlmostEqual(factory["planned_per_active_day"], 6.5)
        team_a, team_b = result["teams"]["AAA"]["velocity"], result["teams"]["BBB"]["velocity"]
        self.assertEqual((team_a["planned_points"], team_a["measured_points"], team_a["active_days"]), (5, 7, 2))
        self.assertEqual((team_b["planned_points"], team_b["measured_points"], team_b["active_days"]), (8, None, 1))

    def test_a_day_with_a_total_allocation_under_half_is_left_out_of_vmax(self):
        values = [5, 5, 5, 5, 5, 5]
        weeks = [{"week": "2026-11-02", "total": 0.4, "shares": []}, {"week": "2026-11-09", "total": 1, "shares": []}]
        # Days of the week of 2 November (5 days) have 0.4; the 6th day is in the next week.
        result = self.run_(snapshot(one_per_day(values), weeks=weeks))
        factory = result["factory"]
        self.assertEqual(factory["vmax"]["days"], 1)
        self.assertEqual(factory["left_out_for_allocation"], 5)

    def test_four_qualifying_days_are_not_estimable_and_the_provisional_value_is_their_mean(self):
        result = self.run_(snapshot(one_per_day([2, 4, 6, 12])))
        factory = result["factory"]
        self.assertEqual(factory["vmax"], {"label": "not estimable", "value": None, "days": 4})
        self.assertEqual(factory["provisional"], {"label": "provisional", "value": 6.0, "days": 4})

    def test_the_mean_divides_by_the_days_total_allocation(self):
        weeks = [{"week": "2026-11-02", "total": 0.5, "shares": []}]
        result = self.run_(snapshot(one_per_day([2, 4]), weeks=weeks))
        self.assertEqual(result["factory"]["provisional"]["value"], 6.0)

    def test_ten_days_give_the_75th_percentile(self):
        result = self.run_(snapshot(one_per_day(list(range(1, 11)))))
        vmax = result["factory"]["vmax"]
        self.assertEqual((vmax["label"], vmax["days"]), ("measured", 10))
        self.assertAlmostEqual(vmax["value"], 7.75)
        self.assertIsNone(result["factory"]["provisional"])

    def test_five_days_are_enough_and_more_than_ten_use_the_last_ten(self):
        five = self.run_(snapshot(one_per_day([1, 2, 3, 4, 5])))["factory"]["vmax"]
        self.assertEqual((five["label"], five["days"], five["value"]), ("measured", 5, 4.0))
        values = [100, 100] + list(range(1, 11))  # the first two fall out of the window
        twelve = self.run_(snapshot(one_per_day(values)))["factory"]["vmax"]
        self.assertEqual(twelve["days"], 10)
        self.assertAlmostEqual(twelve["value"], 7.75)

    def test_no_active_day_is_not_estimable_without_a_provisional_value(self):
        factory = self.run_(snapshot())["factory"]
        self.assertEqual(factory["vmax"]["label"], "not estimable")
        self.assertIsNone(factory["provisional"])

    def test_a_project_without_a_share_gets_an_equal_part_of_the_total(self):
        projects = [project("P-AAA-1"), project("P-BBB-1", "BBB"), project("P-CCC-1", "CCC"),
                    project("P-AAA-2", status="Planned")]
        weeks = [{"week": "2026-12-07", "total": 0.6, "shares": []}]
        result = self.run_(snapshot(one_per_day([2, 4]), projects=projects, weeks=weeks))
        shares = {p["project"]: p for p in result["allocation"]["projects"]}
        self.assertEqual(set(shares), {"P-AAA-1", "P-BBB-1", "P-CCC-1"})
        for entry in shares.values():
            self.assertAlmostEqual(entry["share"], 0.2)
            self.assertEqual(entry["share_source"], "equal part")

    def test_without_any_allocation_the_total_is_one(self):
        result = self.run_(snapshot(projects=[project("P-AAA-1"), project("P-BBB-1", "BBB")]))
        self.assertEqual(result["allocation"]["total"], 1.0)
        self.assertEqual([p["share"] for p in result["allocation"]["projects"]], [0.5, 0.5])

    def test_set_shares_are_kept_and_the_rest_is_split_between_the_others(self):
        projects = [project("P-AAA-1"), project("P-BBB-1", "BBB"), project("P-CCC-1", "CCC")]
        weeks = [{"week": "2026-12-07", "total": 0.8, "shares": [{"project": "P-AAA-1", "share": 0.4}]}]
        shares = {p["project"]: p["share"]
                  for p in self.run_(snapshot(projects=projects, weeks=weeks))["allocation"]["projects"]}
        self.assertAlmostEqual(shares["P-AAA-1"], 0.4)
        self.assertAlmostEqual(shares["P-BBB-1"], 0.2)
        self.assertAlmostEqual(shares["P-CCC-1"], 0.2)

    def test_a_week_without_a_row_keeps_the_previous_week_and_a_day_order_holds_for_its_day(self):
        projects = [project("P-AAA-1"), project("P-BBB-1", "BBB")]
        weeks = [{"week": "2026-11-23", "total": 0.6, "shares": [{"project": "P-AAA-1", "share": 0.5}]}]
        carried = self.run_(snapshot(projects=projects, weeks=weeks))["allocation"]
        self.assertAlmostEqual(carried["total"], 0.6)
        self.assertAlmostEqual(carried["projects"][0]["share"], 0.5)
        order = [{"day": AS_OF, "total": 1, "shares": [{"project": "P-BBB-1", "share": 0.9}]}]
        ordered = self.run_(snapshot(projects=projects, weeks=weeks, days=order))["allocation"]
        self.assertAlmostEqual(ordered["total"], 1.0)
        self.assertAlmostEqual(ordered["projects"][0]["share"], 0.1)
        self.assertAlmostEqual(ordered["projects"][1]["share"], 0.9)

    def test_a_day_order_changes_the_total_of_its_day_for_vmax(self):
        day = workdays(1)[0].isoformat()
        order = [{"day": day, "total": 0.4, "shares": []}]
        result = self.run_(snapshot(one_per_day([5]), days=order))
        self.assertEqual(result["factory"]["left_out_for_allocation"], 1)

    def test_expected_throughput_is_the_share_times_vmax_with_its_label(self):
        weeks = [{"week": "2026-12-07", "total": 0.8, "shares": [{"project": "P-AAA-1", "share": 0.5}]}]
        proj = [project("P-AAA-1"), project("P-BBB-1", "BBB")]
        provisional = self.run_(snapshot(one_per_day([6, 6]), projects=proj, weeks=weeks))
        entry = provisional["allocation"]["projects"][0]["expected_throughput"]
        self.assertEqual((entry["label"], entry["days"]), ("provisional", 2))
        self.assertAlmostEqual(entry["value"], 0.5 * 6.0)
        measured = self.run_(snapshot(one_per_day([1, 2, 3, 4, 5]), projects=proj, weeks=weeks))
        entry = measured["allocation"]["projects"][0]["expected_throughput"]
        self.assertEqual(entry["label"], "measured")
        self.assertAlmostEqual(entry["value"], 0.5 * 4.0)
        team = measured["teams"]["AAA"]
        self.assertAlmostEqual(team["allocation"], 0.5)
        self.assertAlmostEqual(team["expected_throughput"]["value"], 2.0)

    def test_without_a_figure_the_throughput_is_not_estimable(self):
        result = self.run_(snapshot(projects=[project("P-AAA-1")]))
        entry = result["allocation"]["projects"][0]["expected_throughput"]
        self.assertEqual((entry["label"], entry["value"]), ("not estimable", None))


def prospective(count, planned=3, measured=3, **extra):
    return [done(f"AAA-{i}", "2026-12-07", planned, measured, **extra) for i in range(count)]


class Bias(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.velocity = load()

    def bias(self, tickets):
        return self.velocity.compute(snapshot(tickets))["estimation_bias"]

    def test_with_ten_prospective_tickets_the_bias_is_printed(self):
        pairs = [(3, 3), (3, 3), (5, 3), (3, 5), (8, 3), (2, 2), (13, 5), (1, 1), (5, 5), (21, 3)]
        tickets = [done(f"AAA-{i}", "2026-12-07", p, m) for i, (p, m) in enumerate(pairs)]
        bias = self.bias(tickets)
        self.assertEqual((bias["label"], bias["tickets"]), ("measured", 10))
        logs = sorted(math.log(p / m) for p, m in pairs)
        self.assertAlmostEqual(bias["median_log_ratio"], (logs[4] + logs[5]) / 2)
        self.assertAlmostEqual(bias["share_exact"], 0.5)
        # within one step: 3/3 3/3 5/3 3/5 2/2 1/1 5/5; 8/3, 13/5 and 21/3 are two steps or more apart
        self.assertAlmostEqual(bias["share_within_one_step"], 0.7)

    def test_with_nine_it_says_not_enough_data(self):
        bias = self.bias(prospective(9))
        self.assertEqual((bias["label"], bias["tickets"]), ("not enough data", 9))
        self.assertNotIn("median_log_ratio", bias)

    def test_tickets_planned_afterwards_are_excluded(self):
        tickets = prospective(9) + [done("AAA-90", "2026-12-07", 8, 3, afterwards=True)]
        bias = self.bias(tickets)
        self.assertEqual((bias["label"], bias["tickets"]), ("not enough data", 9))
        self.assertEqual(bias["left_out"], {"planned afterwards": 1})
        # but they count in velocity
        result = self.velocity.compute(snapshot(tickets))
        self.assertEqual(result["factory"]["velocity"]["tickets"], 10)

    def test_a_ticket_with_no_measured_points_or_off_the_scale_or_not_work_is_excluded(self):
        tickets = prospective(9) + [done("AAA-91", "2026-12-07", 3, None), done("AAA-92", "2026-12-07", 4, 3),
                                    done("AAA-93", "2026-12-07", 3, 3, kind="Feature")]
        bias = self.bias(tickets)
        self.assertEqual(bias["tickets"], 9)
        self.assertEqual(bias["left_out"], {"no planned or no measured points": 1, "points not on the scale": 1})

    def test_an_exact_plan_has_a_zero_bias(self):
        bias = self.bias(prospective(10))
        self.assertEqual(bias["median_log_ratio"], 0)
        self.assertEqual((bias["share_exact"], bias["share_within_one_step"]), (1, 1))


class Command(unittest.TestCase):
    def run_script(self, snap, *args):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "snapshot.json"
            path.write_text(snap if isinstance(snap, str) else json.dumps(snap), encoding="utf-8")
            return subprocess.run([sys.executable, str(SCRIPT), "--snapshot", str(path), *args],
                                  capture_output=True, text=True, check=False)

    def sample(self):
        tickets = one_per_day([1, 2, 3, 4, 5, 6], ) + [done("BBB-1", "2026-12-07", 8, 5, team="BBB")]
        return snapshot(tickets, projects=[project("P-AAA-1"), project("P-BBB-1", "BBB")])

    def test_text_names_every_figure_with_its_label_and_what_it_is_over(self):
        out = self.run_script(self.sample())
        self.assertEqual(out.returncode, 0, out.stderr)
        text = out.stdout
        for expected in ("Factory:", "Team AAA:", "Team BBB:", "Vmax:", "measured, over 7 days", "P-AAA-1", "P-BBB-1",
                         "share 0.5", "expected throughput", "Estimation bias: not enough data (1 of 10"):
            self.assertIn(expected, text)

    def test_json_prints_the_same_figures(self):
        snap = self.sample()
        out = self.run_script(snap, "--format", "json")
        self.assertEqual(out.returncode, 0, out.stderr)
        data = json.loads(out.stdout)
        self.assertEqual(set(data), {"as_of", "time_zone", "left_out", "factory", "teams", "allocation",
                                     "estimation_bias"})
        self.assertEqual(data["factory"]["vmax"]["label"], "measured")
        self.assertEqual(set(data["teams"]), {"AAA", "BBB"})
        text = self.run_script(snap).stdout
        self.assertIn(f"{data['factory']['vmax']['value']:g}", text)

    def test_the_same_snapshot_gives_the_same_output(self):
        snap = self.sample()
        self.assertEqual(self.run_script(snap).stdout, self.run_script(snap).stdout)

    def test_an_invalid_snapshot_exits_2_and_says_where(self):
        for mutate, where in ((lambda s: s.update(version=2), "version"),
                              (lambda s: s["calendar"].update(time_zone="Nowhere/Land"), "calendar.time_zone"),
                              (lambda s: s["tickets"][0].update(completed_at="2026-12-07T10:00:00"),
                               "tickets[0].completed_at"),
                              (lambda s: s["tickets"][0].update(planned_points=-1), "tickets[0].planned_points"),
                              (lambda s: s["allocation"]["weeks"].append({"week": "2026-12-08", "total": 1,
                                                                            "shares": []}),
                               "allocation.weeks[0].week")):
            snap = self.sample()
            mutate(snap)
            out = self.run_script(snap)
            self.assertEqual(out.returncode, 2, where)
            self.assertIn(where, out.stderr)
            self.assertEqual(out.stdout, "")

    def test_shares_above_the_total_are_refused(self):
        snap = self.sample()
        snap["allocation"]["weeks"].append({"week": "2026-12-07", "total": 0.5,
                                            "shares": [{"project": "P-AAA-1", "share": 0.6}]})
        out = self.run_script(snap)
        self.assertEqual(out.returncode, 2)
        self.assertIn("sum to more than the total", out.stderr)

    def test_a_file_that_is_not_json_or_missing(self):
        self.assertEqual(self.run_script("not json").returncode, 2)
        missing = subprocess.run([sys.executable, str(SCRIPT), "--snapshot", "/nonexistent/snap.json"],
                                 capture_output=True, text=True, check=False)
        self.assertEqual(missing.returncode, 1)


def listed_fields():
    """The fields the section The planning snapshot of protocol.md lists, as kind.field."""
    text = PROTOCOL.read_text(encoding="utf-8")
    match = re.search(r"^## 8\. The planning snapshot\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    if match is None:
        raise AssertionError("protocol.md has no section 8, The planning snapshot")
    kind, fields = None, set()
    for line in match.group(1).splitlines():
        heading = re.match(r"^### (.+)$", line)
        if heading:
            title = heading.group(1).strip()
            kind = "snapshot" if title == "The snapshot" else title
            continue
        cell = re.match(r"^\| `([a-z_]+)` \|", line)
        if cell and kind:
            fields.add(f"{kind}.{cell.group(1)}")
    return fields


class ProtocolSection(unittest.TestCase):
    def test_the_section_lists_every_field_the_script_reads(self):
        out = subprocess.run([sys.executable, str(SCRIPT), "--fields"], capture_output=True, text=True, check=True)
        read = set(out.stdout.split())
        self.assertTrue(read)
        self.assertEqual(sorted(read - listed_fields()), [],
                         "the script reads fields that protocol.md section 8 does not list")

    def test_every_field_actually_read_is_listed(self):
        velocity = load()
        velocity.ACCESSED.clear()
        full = {
            "version": 1, "as_of": AS_OF,
            "tickets": [done("AAA-1", "2026-12-07", 3, 3)],
            "projects": [project("P-AAA-1")],
            "allocation": {"weeks": [{"week": "2026-12-07", "total": 1,
                                      "shares": [{"project": "P-AAA-1", "share": 0.5}]}],
                           "days": [{"day": AS_OF, "total": 1, "shares": [{"project": "P-AAA-1", "share": 0.5}]}]},
            "calendar": {"working_weekdays": [1], "days_off": [], "skipped_days": [], "time_zone": "UTC"},
        }
        velocity.compute(full)
        self.assertEqual(sorted(set(velocity.ACCESSED) - listed_fields()), [])
        self.assertEqual(sorted(set(velocity.ACCESSED) - set(velocity.READS_FLAT())), [])

    def test_a_read_of_an_unlisted_field_fails(self):
        velocity = load()
        with self.assertRaises(AssertionError):
            velocity.get({"colour": "red"}, "tickets", "colour")

    def test_the_section_parser_finds_the_tables(self):
        fields = listed_fields()
        for name in ("snapshot.as_of", "tickets.planned_afterwards", "allocation.shares.share",
                     "calendar.time_zone", "initiatives.target_date"):
            self.assertIn(name, fields)


if __name__ == "__main__":
    unittest.main()
