"""Tests of plugin/scripts/factory-data on synthetic planning snapshots and a stub `gh`.

No Linear, no network, no real ticket: every identifier, model, price and date below is made up. The
snapshot is Thursday 2026-12-10. Seven working days have work closed and agent time (2, 3, 5, 1, 2, 2 and
1.5 points per agent hour): four in November, three in the 15-day window of the health report. GitHub is
faked by a stub `gh` serving closed pull requests and workflow runs.
"""

import hashlib
import importlib.machinery
import importlib.util
import json
import os
import statistics
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import test_schedule as ts
import test_velocity as tv

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "plugin" / "scripts" / "factory-data"
SCHEDULE = ROOT / "plugin" / "scripts" / "schedule"
PROTOCOL = ROOT / "plugin" / "reference" / "protocol.md"

REPO = "o/r"
P1, P2 = "P-AAA-1", "P-AAA-2"
# The sections of the output that hold figures; each must have its entry in `sources`.
SECTIONS = {"productivity", "milestones", "projects", "health", "positions", "calibration", "github"}


def pull(number, merged_at):
    return {"number": number, "state": "closed", "merged_at": merged_at, "updated_at": merged_at}


def run(identifier, conclusion, created_at):
    return {"id": identifier, "head_branch": "main", "conclusion": conclusion, "created_at": created_at}


PULLS = [pull(2, "2026-12-09T09:00:00Z"), pull(1, "2026-12-08T10:00:00Z")]
# Newest first, as the API sorts them. A cancelled run is neither a success nor a failure.
RUNS = [
    run(5, "success", "2026-12-10T08:00:00Z"),
    run(4, "failure", "2026-12-09T15:00:00Z"),
    run(3, "success", "2026-12-09T10:00:00Z"),
    run(2, "success", "2026-12-09T09:00:00Z"),
    run(1, "cancelled", "2026-12-08T09:00:00Z"),
    run(0, "success", "2026-10-01T09:00:00Z"),
]


def stub_gh(directory, pulls=None, runs=None, fail=False):
    """A `gh` that serves pages (lists of lists) of closed pull requests and of workflow runs of o/r."""
    (directory / "pulls.json").write_text(json.dumps([PULLS] if pulls is None else pulls))
    (directory / "runs.json").write_text(json.dumps([RUNS] if runs is None else runs))
    stub = directory / "gh"
    stub.write_text(f"""#!{sys.executable}
import json, re, sys
if {fail!r}:
    sys.stderr.write("gh: no network\\n")
    sys.exit(1)
path = [a for a in sys.argv[1:] if a.startswith("repos/")][0]
page = int(re.search(r"[?&]page=(\\d+)", path).group(1))
if path.startswith("repos/o/r/pulls?") and "state=closed" in path:
    pages = json.load(open({str(directory / 'pulls.json')!r}))
    print(json.dumps(pages[page - 1] if page <= len(pages) else []))
elif path.startswith("repos/o/r/actions/runs?") and "branch=main" in path:
    pages = json.load(open({str(directory / 'runs.json')!r}))
    print(json.dumps({{"workflow_runs": pages[page - 1] if page <= len(pages) else []}}))
else:
    sys.exit("unexpected " + path)
""")
    stub.chmod(stub.stat().st_mode | stat.S_IEXEC)
    return stub


def canonical(content):
    return json.dumps(content, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def fingerprint_of(document):
    content = {k: v for k, v in document.items() if k != "version"}
    return hashlib.sha256(canonical(content).encode("utf-8")).hexdigest()[:12]


# The synthetic snapshot -------------------------------------------------------------------------

def tk(identifier, status, points, done=None, project=None, kind="Task", blocked=(), rounds=None,
       created="2026-11-01T09:00:00Z"):
    ticket = ts.ticket(identifier, status, points, project=project)
    ticket.update(kind=kind, completed_at=done, blocked_by=list(blocked), created_at=created,
                  review_rounds=rounds)
    return ticket


def ses(start, hours, tokens=None, model="model-a"):
    return {"start": start, "model": model, "active_seconds": hours * 3600, "tokens": tokens}


def tokens(inp=0, out=0, read=0, create=0):
    return {"input": inp, "output": out, "cache_read": read, "cache_creation": create}


def milestone(name, order, tickets, target=None, outcome=None, criterion=None):
    """A milestone whose description holds the `- Outcome:` and `- Done when:` lines, as Linear's does."""
    lines = (["A few words of context."] if outcome or criterion else []) + \
        ([f"- Outcome: {outcome}"] if outcome else []) + ([f"- Done when: {criterion}"] if criterion else [])
    return {"name": name, "order": order, "tickets": list(tickets),
            "description": "\n".join(lines) or None, "target_date": target}


PRICES = {"currency": "EUR", "prices": [{"model": "model-a", "input": 3, "output": 15, "cache_read": 0.3,
                                          "cache_creation": 3.75}]}

# Planned points and agent hours of the four November days: 4/2, 6/2, 5/1, 3/3.
NOVEMBER = [(1, "2026-11-02", 4, 2), (2, "2026-11-03", 6, 2), (3, "2026-11-04", 5, 1), (4, "2026-11-05", 3, 3)]


def base():
    tickets = [
        # P1: M1 done, M2 waits for M1 by a relation, M3 is over the cap, M4 has a ticket to estimate and
        # waits for M3.
        tk("AAA-A1", "Done", 3, "2026-12-01T12:00:00Z", P1, rounds=1),
        tk("AAA-A2", "Done", 2, "2026-12-01T13:00:00Z", P1, rounds=2),
        tk("AAA-B1", "Todo", 5, None, P1, blocked=["AAA-A2"]),
        tk("AAA-B2", "Done", 3, "2026-12-10T10:00:00Z", P1, rounds=1),
        tk("AAA-C1", "Todo", 13, None, P1),
        tk("AAA-C2", "Todo", 8, None, P1),
        tk("AAA-D1", "Todo", None, None, P1, blocked=["AAA-C1"]),
        # P2 depends on P1; no relation in it, so its milestones go in their order.
        tk("AAA-E1", "Todo", 3, None, P2),
        tk("AAA-E2", "Todo", 2, None, P2),
        # Work closed outside any project.
        tk("AAA-61", "Done", 4, "2026-12-03T12:00:00Z", None, rounds=1),
        # Debt and Defect: two open, one closed in the window, without points.
        tk("AAA-91", "Todo", None, None, None, kind="Debt", created="2026-11-20T09:00:00Z"),
        tk("AAA-92", "Todo", None, None, None, kind="Defect", created="2026-12-05T09:00:00Z"),
        tk("AAA-93", "Done", None, "2026-12-04T12:00:00Z", None, kind="Defect", created="2026-12-01T09:00:00Z"),
    ]
    sessions = []
    for number, day, points, hours in NOVEMBER:
        tickets.append(tk(f"AAA-1{number}", "Done", points, f"{day}T12:00:00Z"))
        sessions.append(ses(f"{day}T10:00:00Z", hours))
    sessions += [
        ses("2026-12-01T10:00:00Z", 2.5, tokens(inp=1_000_000, out=500_000)),
        ses("2026-12-03T10:00:00Z", 2, tokens(inp=1_000_000)),
        ses("2026-12-10T09:00:00Z", 2),
    ]
    p1 = ts.dated(P1)
    # M1 is completed on 12-01, before its target; "Fixes" on 12-04, after its target; "Later" has no ticket yet.
    p1.update(depends_on=[], milestones=[
        milestone("M1", 1, ["AAA-A1", "AAA-A2"], "2026-12-05", "The first slice ships", "Its tests pass in CI"),
        milestone("M2", 2, ["AAA-B1", "AAA-B2"], "2026-12-16"),
        milestone("M3", 3, ["AAA-C1", "AAA-C2"]),
        milestone("M4", 4, ["AAA-D1"]),
        milestone("Fixes", 5, ["AAA-61", "AAA-93"], "2026-12-03"),
        milestone("Later", 6, [], None, "Something to be cut into tickets"),
    ])
    p2 = ts.dated(P2, start="2026-12-21", target="2027-01-15", status="Planned", priority=3)
    p2.update(depends_on=[P1], milestones=[milestone("N1", 1, ["AAA-E1"]), milestone("N2", 2, ["AAA-E2"])])
    snap = tv.snapshot(tickets, projects=[p1, p2], weeks=ts.share_of(P1, 0.5))
    snap.update(sessions=sessions, calibration={"version": 2, **PRICES})
    return snap


def copy(snap):
    return json.loads(json.dumps(snap))


# The days that have work and agent time, oldest first.
DAYS = ["2026-11-02", "2026-11-03", "2026-11-04", "2026-11-05", "2026-12-01", "2026-12-03", "2026-12-10"]


def with_days(count):
    """The base with agent time on its first `count` productive days only."""
    snap = base()
    kept = DAYS[:count]
    snap["sessions"] = [x for x in snap["sessions"] if x["start"][:10] in kept]
    return snap


class Base(unittest.TestCase):
    def assertAlmostEqual(self, first, second, places=3, **kw):
        # The document rounds every figure to 4 decimals.
        super().assertAlmostEqual(first, second, places=places, **kw)

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.gh = stub_gh(self.dir)

    def tearDown(self):
        self.tmp.cleanup()

    def run_script(self, snap, *args, gh=None, repo=REPO):
        path = self.dir / "snapshot.json"
        path.write_text(snap if isinstance(snap, str) else json.dumps(snap), encoding="utf-8")
        env = {**os.environ, "FACTORY_DATA_GH": str(gh or self.gh)}
        extra = ["--repo", repo] if repo else []
        return subprocess.run([sys.executable, str(SCRIPT), "--snapshot", str(path), *extra, *args],
                              capture_output=True, text=True, check=False, env=env)

    def build(self, snap=None, *args, **kw):
        out = self.run_script(base() if snap is None else snap, *args, **kw)
        self.assertEqual(out.returncode, 0, out.stderr)
        return json.loads(out.stdout)

    def milestones(self, data):
        return {(d["project"], m["name"]): m for d in data["milestones"]["deliveries"] for m in d["milestones"]}


class Version(Base):
    def test_the_version_holds_the_build_time_and_a_12_digit_fingerprint(self):
        data = self.build()
        self.assertRegex(data["version"]["built"], r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ$")
        self.assertRegex(data["version"]["fingerprint"], r"^[0-9a-f]{12}$")
        self.assertEqual(set(data["version"]), {"built", "fingerprint"})

    def test_the_fingerprint_is_the_sha256_of_the_canonical_content_without_the_version(self):
        data = self.build()
        self.assertEqual(data["version"]["fingerprint"], fingerprint_of(data))

    def test_the_same_inputs_give_the_same_fingerprint(self):
        self.assertEqual(self.build()["version"]["fingerprint"], self.build()["version"]["fingerprint"])

    def test_the_order_of_the_snapshot_does_not_change_the_fingerprint(self):
        snap = base()
        shuffled = copy(snap)
        for name in ("tickets", "projects", "sessions"):
            shuffled[name].reverse()
        self.assertEqual(self.build(snap)["version"]["fingerprint"], self.build(shuffled)["version"]["fingerprint"])

    def test_a_changed_ticket_gives_another_fingerprint(self):
        changed = copy(base())
        next(t for t in changed["tickets"] if t["identifier"] == "AAA-C1")["planned_points"] = 5
        self.assertNotEqual(self.build()["version"]["fingerprint"], self.build(changed)["version"]["fingerprint"])

    def test_changed_github_data_gives_another_fingerprint(self):
        first = self.build()["version"]["fingerprint"]
        stub_gh(self.dir, runs=[RUNS[1:]])
        self.assertNotEqual(first, self.build()["version"]["fingerprint"])

    def test_leaving_github_out_gives_another_fingerprint(self):
        self.assertNotEqual(self.build()["version"]["fingerprint"],
                            self.build(None, "--no-github", repo=None)["version"]["fingerprint"])

    def test_a_field_the_protocol_does_not_list_is_not_in_the_output(self):
        snap = base()
        snap["tickets"][0]["private_note"] = "PRIVATE-MARKER-1"
        snap["sessions"][0]["transcript_path"] = "PRIVATE-MARKER-2"
        out = self.run_script(snap)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertNotIn("PRIVATE-MARKER", out.stdout)


class Sources(Base):
    def test_every_figure_section_has_a_source_and_a_date(self):
        data = self.build()
        self.assertEqual(set(data["sources"]), SECTIONS)
        for section in SECTIONS:
            self.assertIn(section, data)
            entry = data["sources"][section]
            self.assertTrue(entry.get("source"), section)
            self.assertEqual(entry.get("date"), data["as_of"], section)

    def test_the_sections_of_the_output_are_all_accounted_for(self):
        data = self.build()
        self.assertEqual(set(data) - {"format", "version", "as_of", "time_zone", "sources"}, SECTIONS)

    def test_the_script_refuses_to_write_a_section_without_its_source(self):
        module = load()
        data = self.build()
        module.check_sources(data)
        for section in SECTIONS:
            for broken in ({}, {"source": "", "date": data["as_of"]}, {"source": "x"}):
                bad = copy(data)
                bad["sources"][section] = broken
                with self.assertRaises(module.Invalid, msg=section):
                    module.check_sources(bad)
            bad = copy(data)
            del bad["sources"][section]
            with self.assertRaises(module.Invalid):
                module.check_sources(bad)

    def test_the_github_source_names_the_repository_and_the_window(self):
        entry = self.build()["sources"]["github"]
        self.assertIn(REPO, entry["source"])
        self.assertTrue(entry["scope"])


class Productivity(Base):
    def daily(self, data):
        return {d["day"]: d for d in data["productivity"]["daily"]}

    def test_a_working_day_has_its_points_hours_and_productivity(self):
        days = self.daily(self.build())
        self.assertEqual(sorted(days), DAYS)
        self.assertEqual((days["2026-11-02"]["points"], days["2026-11-02"]["agent_hours"]), (4, 2))
        self.assertAlmostEqual(days["2026-11-02"]["productivity"], 2.0)
        self.assertAlmostEqual(days["2026-11-04"]["productivity"], 5.0)
        self.assertAlmostEqual(days["2026-11-05"]["productivity"], 1.0)
        self.assertEqual((days["2026-12-01"]["points"], days["2026-12-01"]["agent_hours"]), (5, 2.5))

    def test_only_work_closed_that_day_counts(self):
        snap = base()
        next(t for t in snap["tickets"] if t["identifier"] == "AAA-11")["completed_at"] = "2026-11-03T08:00:00Z"
        days = self.daily(self.build(snap))
        self.assertEqual((days["2026-11-02"]["points"], days["2026-11-02"]["productivity"]), (0, 0))
        self.assertEqual(days["2026-11-03"]["points"], 10)

    def test_a_ticket_landing_counts_on_the_day_it_closed(self):
        snap = base()
        next(t for t in snap["tickets"] if t["identifier"] == "AAA-11")["status"] = "Landing"
        days = self.daily(self.build(snap))
        self.assertEqual(days["2026-11-02"]["points"], 4)

    def test_a_day_is_a_day_of_the_calendars_time_zone(self):
        snap = base()
        snap["calendar"]["time_zone"] = "Pacific/Auckland"  # 2026-11-02T12:00Z is already the 3rd there
        days = self.daily(self.build(snap))
        self.assertEqual((days["2026-11-03"]["points"], days["2026-11-02"]["points"]), (4, 0))

    def test_a_day_not_worked_is_left_out(self):
        snap = base()
        snap["tickets"].append(tk("AAA-70", "Done", 8, "2026-12-06T12:00:00Z"))
        snap["sessions"].append(ses("2026-12-06T10:00:00Z", 1))
        self.assertNotIn("2026-12-06", self.daily(self.build(snap)))
        snap["calendar"]["days_off"] = ["2026-11-02"]
        self.assertNotIn("2026-11-02", self.daily(self.build(snap)))
        self.assertEqual(self.build(snap)["productivity"]["planning"]["days"], 6)

    def test_the_planning_productivity_is_the_median_with_its_interquartile_range(self):
        planning = self.build()["productivity"]["planning"]
        values = [2.0, 3.0, 5.0, 1.0, 2.0, 2.0, 1.5]
        q1, _, q3 = statistics.quantiles(values, n=4, method="inclusive")
        self.assertAlmostEqual(planning["value"], statistics.median(values))
        self.assertAlmostEqual(planning["q1"], q1)
        self.assertAlmostEqual(planning["q3"], q3)
        self.assertEqual(planning["days"], 7)
        self.assertFalse(planning["provisional"])

    def test_the_median_covers_the_last_15_working_days_only(self):
        snap = base()
        older = tv.workdays(20, start="2026-10-01")
        for n, day in enumerate(older):
            snap["tickets"].append(tk(f"AAA-2{n:02d}", "Done", 10, f"{day}T12:00:00Z"))
            snap["sessions"].append(ses(f"{day}T10:00:00Z", 1))
        planning = self.build(snap)["productivity"]["planning"]
        self.assertEqual(planning["days"], 15)
        self.assertEqual(planning["first_day"], older[12].isoformat())  # 7 recent days, then the 8 latest older

    def test_under_three_working_days_the_productivity_is_provisional(self):
        for count, provisional in ((2, True), (3, False)):
            planning = self.build(with_days(count))["productivity"]["planning"]
            self.assertEqual((planning["days"], planning["provisional"]), (count, provisional))
        self.assertAlmostEqual(self.build(with_days(2))["productivity"]["planning"]["value"], 2.5)
        self.assertEqual(self.build(with_days(2))["productivity"]["planning"]["label"], "provisional")

    def test_a_day_without_a_closed_ticket_does_not_count(self):
        snap = base()
        snap["tickets"] = [t for t in snap["tickets"] if t["identifier"] != "AAA-12"]
        data = self.build(snap)
        self.assertEqual(data["productivity"]["planning"]["days"], 6)
        self.assertEqual(self.daily(data)["2026-11-03"]["productivity"], 0)

    def test_a_day_with_points_and_no_agent_time_does_not_count(self):
        data = self.build(with_days(3))
        day = self.daily(data)["2026-12-10"]
        self.assertEqual((day["points"], day["agent_hours"], day["productivity"]), (3, 0, None))
        self.assertEqual(data["productivity"]["planning"]["days"], 3)

    def test_without_any_agent_time_the_productivity_is_not_estimable(self):
        planning = self.build(with_days(0))["productivity"]["planning"]
        self.assertIsNone(planning["value"])
        self.assertTrue(planning["provisional"])
        self.assertEqual((planning["days"], planning["label"]), (0, "not estimable"))
        self.assertIsNone(planning["first_day"])

    def test_the_document_has_no_cycle_section(self):
        data = self.build()
        for name in ("cycles", "current"):
            self.assertNotIn(name, data)
            self.assertNotIn(name, data["sources"])


class Milestones(Base):
    def test_a_milestone_has_its_points_tickets_and_order(self):
        m = self.milestones(self.build())[(P1, "M2")]
        self.assertEqual((m["order"], m["points"]), (2, 8))
        self.assertEqual([t["identifier"] for t in m["tickets"]], ["AAA-B1", "AAA-B2"])
        self.assertFalse(m["to_estimate"])
        self.assertFalse(m["over_cap"])

    def test_milestones_are_listed_per_delivery_in_their_order(self):
        data = self.build()
        deliveries = {d["project"]: [m["name"] for m in d["milestones"]] for d in data["milestones"]["deliveries"]}
        self.assertEqual(deliveries[P1], ["M1", "M2", "M3", "M4", "Fixes", "Later"])
        self.assertEqual(data["milestones"]["cap"], 20)

    def test_a_milestone_over_20_points_is_flagged(self):
        m = self.milestones(self.build())[(P1, "M3")]
        self.assertEqual(m["points"], 21)
        self.assertTrue(m["over_cap"])
        self.assertTrue(m["available"])

    def test_exactly_20_points_is_under_the_cap(self):
        snap = base()
        next(t for t in snap["tickets"] if t["identifier"] == "AAA-C1")["planned_points"] = 12
        self.assertFalse(self.milestones(self.build(snap))[(P1, "M3")]["over_cap"])

    def test_a_milestone_with_an_unestimated_ticket_is_to_estimate(self):
        m = self.milestones(self.build())[(P1, "M4")]
        self.assertTrue(m["to_estimate"])
        self.assertEqual(m["points"], 0)

    def test_a_milestone_carries_its_outcome_done_criterion_and_target_date(self):
        ms = self.milestones(self.build())
        self.assertEqual((ms[(P1, "M1")]["outcome"], ms[(P1, "M1")]["done_criterion"], ms[(P1, "M1")]["target_date"]),
                         ("The first slice ships", "Its tests pass in CI", "2026-12-05"))
        self.assertEqual((ms[(P1, "M3")]["outcome"], ms[(P1, "M3")]["done_criterion"], ms[(P1, "M3")]["target_date"]),
                         (None, None, None))

    def test_the_outcome_and_done_criterion_are_read_from_the_description_lines(self):
        snap = base()
        m1 = next(m for p in snap["projects"] for m in p["milestones"] if m["name"] == "M1")
        m1["description"] = "Intro\n\n- Done when:   it ships \n- Outcome: One sentence.\n- Other: ignored\nOutcome: no dash"
        got = self.milestones(self.build(snap))[(P1, "M1")]
        self.assertEqual((got["outcome"], got["done_criterion"]), ("One sentence.", "it ships"))
        m1["description"] = "Only prose."
        got = self.milestones(self.build(snap))[(P1, "M1")]
        self.assertEqual((got["outcome"], got["done_criterion"]), (None, None))

    def test_a_milestone_without_tickets_is_valid_and_not_to_estimate(self):
        m = self.milestones(self.build())[(P1, "Later")]
        self.assertEqual((m["points"], m["tickets"]), (0, []))
        self.assertFalse(m["to_estimate"])
        self.assertFalse(m["done"])
        self.assertTrue(m["available"])
        self.assertEqual(m["outcome"], "Something to be cut into tickets")

    def test_a_milestone_stands_against_its_target_date(self):
        m2 = self.milestones(self.build())[(P1, "M2")]
        # 5 points left, at 2 points an hour, over the 5 working days of 2026-12-10 to 2026-12-16.
        self.assertEqual((m2["remaining_points"], m2["working_days"]), (5, 5))
        self.assertAlmostEqual(m2["hours_needed"], 2.5)
        self.assertAlmostEqual(m2["hours_per_working_day"], 0.5)
        self.assertFalse(m2["overdue"])

    def test_a_milestone_past_its_target_date_and_not_done_is_overdue(self):
        snap = base()
        next(m for p in snap["projects"] for m in p["milestones"] if m["name"] == "M2")["target_date"] = "2026-12-09"
        ms = self.milestones(self.build(snap))
        self.assertTrue(ms[(P1, "M2")]["overdue"])
        self.assertIsNone(ms[(P1, "M2")]["hours_per_working_day"])
        self.assertFalse(ms[(P1, "Fixes")]["overdue"])  # done, whatever its date

    def test_without_a_planning_productivity_a_milestones_hours_are_not_estimable(self):
        m2 = self.milestones(self.build(with_days(0)))[(P1, "M2")]
        self.assertIsNone(m2["hours_needed"])

    def test_a_wait_is_derived_from_a_ticket_relation(self):
        data = self.build()
        m2 = self.milestones(data)[(P1, "M2")]
        self.assertEqual([(w["kind"], w["project"], w["milestone"]) for w in m2["waits_for"]],
                         [("milestone", P1, "M1")])
        self.assertTrue(m2["waits_for"][0]["met"])
        self.assertTrue(m2["available"])

    def test_a_wait_on_a_milestone_not_done_makes_it_unavailable(self):
        m4 = self.milestones(self.build())[(P1, "M4")]
        self.assertEqual([(w["milestone"], w["met"]) for w in m4["waits_for"]], [("M3", False)])
        self.assertFalse(m4["available"])

    def test_with_relations_in_a_project_milestones_without_one_are_independent(self):
        m3 = self.milestones(self.build())[(P1, "M3")]
        self.assertEqual(m3["waits_for"], [])

    def test_without_any_relation_milestones_go_in_their_order(self):
        ms = self.milestones(self.build())
        n2 = ms[(P2, "N2")]
        self.assertEqual([(w["kind"], w["milestone"], w["reason"]) for w in n2["waits_for"] if w["kind"] == "milestone"],
                         [("milestone", "N1", "order")])
        self.assertFalse(n2["available"])

    def test_a_project_dependency_is_a_wait_until_that_project_is_completed(self):
        n1 = self.milestones(self.build())[(P2, "N1")]
        self.assertEqual([(w["kind"], w["project"], w["met"]) for w in n1["waits_for"]], [("project", P1, False)])
        self.assertFalse(n1["available"])
        snap = base()
        next(p for p in snap["projects"] if p["identifier"] == P1)["status"] = "Completed"
        n1 = self.milestones(self.build(snap))[(P2, "N1")]
        self.assertTrue(n1["waits_for"][0]["met"])
        self.assertTrue(n1["available"])

    def test_a_milestone_whose_tickets_are_done_is_done_and_not_available(self):
        m1 = self.milestones(self.build())[(P1, "M1")]
        self.assertTrue(m1["done"])
        self.assertFalse(m1["available"])

    def test_a_milestone_whose_tickets_are_landing_is_done(self):
        snap = base()
        m1 = next(m for p in snap["projects"] if p["identifier"] == P1 for m in p["milestones"] if m["name"] == "M1")
        for ident in m1["tickets"]:
            next(t for t in snap["tickets"] if t["identifier"] == ident)["status"] = "Landing"
        self.assertTrue(self.milestones(self.build(snap))[(P1, "M1")]["done"])

    def test_a_relation_to_a_ticket_outside_any_milestone_is_not_a_wait(self):
        snap = base()
        next(t for t in snap["tickets"] if t["identifier"] == "AAA-C2")["blocked_by"] = ["AAA-92"]
        self.assertEqual(self.milestones(self.build(snap))[(P1, "M3")]["waits_for"], [])

    def test_a_completed_project_has_no_milestone_section(self):
        snap = base()
        next(p for p in snap["projects"] if p["identifier"] == P2)["status"] = "Completed"
        deliveries = {d["project"] for d in self.build(snap)["milestones"]["deliveries"]}
        self.assertEqual(deliveries, {P1})


class Projects(Base):
    def project(self, data, identifier=P1):
        return next(p for p in data["projects"] if p["identifier"] == identifier)

    def test_dependencies_and_target_dates(self):
        data = self.build()
        self.assertEqual(self.project(data, P2)["depends_on"], [P1])
        self.assertEqual(self.project(data)["target_date"], ts.TARGET)

    def test_hours_per_working_day_at_the_planning_productivity(self):
        project = self.project(self.build())
        # 5 + 13 + 8 points left (the ticket without an estimate is counted apart), at 2 points an hour,
        # over the 7 working days of 2026-12-10 to 2026-12-18.
        self.assertEqual(project["remaining_points"], 26)
        self.assertEqual(project["unestimated_tickets"], 1)
        self.assertEqual(project["working_days"], 7)
        self.assertAlmostEqual(project["hours_needed"], 13.0)
        self.assertAlmostEqual(project["hours_per_working_day"], 13 / 7, places=3)

    def test_the_working_calendar_counts(self):
        snap = base()
        snap["calendar"]["days_off"] = ["2026-12-14", "2026-12-15"]
        project = self.project(self.build(snap))
        self.assertEqual(project["working_days"], 5)
        self.assertAlmostEqual(project["hours_per_working_day"], 13 / 5, places=3)

    def test_a_project_without_a_date_has_no_hours_per_day(self):
        snap = base()
        next(p for p in snap["projects"] if p["identifier"] == P2)["target_date"] = None
        project = self.project(self.build(snap), P2)
        self.assertIsNone(project["hours_per_working_day"])
        self.assertIsNone(project["working_days"])

    def test_without_a_productivity_the_hours_are_not_estimable(self):
        project = self.project(self.build(with_days(0)))
        self.assertIsNone(project["hours_needed"])
        self.assertIsNone(project["hours_per_working_day"])

    def test_a_date_already_past_has_no_working_day_left(self):
        snap = base()
        next(p for p in snap["projects"] if p["identifier"] == P1)["target_date"] = "2026-12-09"
        project = self.project(self.build(snap))
        self.assertEqual(project["working_days"], 0)
        self.assertIsNone(project["hours_per_working_day"])


class Health(Base):
    def health(self, data=None):
        return (data or self.build())["health"]

    def vital(self, name, data=None):
        return self.health(data)["vitals"][name]

    def test_the_window_is_the_last_15_days(self):
        window = self.health()["window"]
        self.assertEqual((window["from"], window["to"], window["days"]), ("2026-11-26", "2026-12-10", 15))
        self.assertEqual(len(self.vital("productivity")["series"]), 15)

    def test_the_productivity_of_the_window_and_of_a_day(self):
        productivity = self.vital("productivity")
        self.assertAlmostEqual(productivity["value"], 12 / 6.5)
        days = {p["day"]: p["value"] for p in productivity["series"]}
        self.assertAlmostEqual(days["2026-12-01"], 5 / 2.5)
        self.assertIsNone(days["2026-12-02"])

    def set_target(self, snap, name, target):
        next(m for p in snap["projects"] for m in p["milestones"] if m["name"] == name)["target_date"] = target
        return snap

    def test_objectives_held_is_the_share_of_milestones_due_or_completed_in_the_window_that_were_on_time(self):
        held = self.vital("objectives_held")
        # M1 was completed on 12-01 for 12-05, "Fixes" on 12-04 for 12-03; M2 is due on 12-16.
        self.assertAlmostEqual(held["value"], 0.5)
        self.assertEqual((held["milestones"], held["on_time"], held["completed"], held["open_past_target"]),
                         (2, 1, 2, 0))
        days = {p["day"]: p["value"] for p in held["series"]}
        self.assertEqual((days["2026-11-30"], days["2026-12-01"]), (None, 1.0))
        self.assertAlmostEqual(days["2026-12-04"], 0.5)

    def test_a_milestone_completed_on_its_target_date_is_held(self):
        held = self.vital("objectives_held", self.build(self.set_target(base(), "Fixes", "2026-12-04")))
        self.assertAlmostEqual(held["value"], 1.0)

    def test_a_milestone_whose_target_fell_in_the_window_and_is_not_completed_is_missed(self):
        held = self.vital("objectives_held", self.build(self.set_target(base(), "M2", "2026-12-08")))
        self.assertAlmostEqual(held["value"], 1 / 3)
        self.assertEqual((held["milestones"], held["open_past_target"]), (3, 1))

    def test_a_target_date_after_the_window_end_is_not_yet_due(self):
        held = self.vital("objectives_held", self.build(self.set_target(base(), "M2", "2026-12-11")))
        self.assertEqual(held["milestones"], 2)

    def test_a_milestone_completed_before_the_window_is_not_counted(self):
        snap = base()
        for ident in ("AAA-A1", "AAA-A2"):
            ticket = next(t for t in snap["tickets"] if t["identifier"] == ident)
            ticket["completed_at"] = "2026-11-20T10:00:00Z"
        held = self.vital("objectives_held", self.build(snap))
        self.assertEqual((held["milestones"], held["value"]), (1, 0.0))

    def test_a_milestone_of_a_completed_project_counts(self):
        snap = base()
        next(p for p in snap["projects"] if p["identifier"] == P1)["status"] = "Completed"
        self.assertEqual(self.vital("objectives_held", self.build(snap))["milestones"], 2)

    def test_a_milestone_completed_without_a_target_date_counts_and_is_not_held(self):
        held = self.vital("objectives_held", self.build(self.set_target(base(), "M1", None)))
        self.assertEqual((held["milestones"], held["on_time"], held["value"]), (2, 0, 0.0))
        self.assertEqual(held["without_target_date"], 1)

    def test_a_milestone_without_tickets_is_never_completed(self):
        snap = base()
        for p in snap["projects"]:
            for m in p["milestones"]:
                m["tickets"] = []
        held = self.vital("objectives_held", self.build(snap))
        # M1 (12-05) and "Fixes" (12-03) fell in the window and nothing completed them.
        self.assertEqual((held["milestones"], held["completed"], held["value"]), (2, 0, 0.0))

    def test_without_a_milestone_completed_the_gauge_is_missing_and_health_leaves_it_out(self):
        snap = base()
        for p in snap["projects"]:
            p["milestones"] = []
        gauges = self.health(self.build(snap))["gauges"]
        self.assertIsNone(gauges["objectives_held"]["value"])
        self.assertEqual(gauges["health"]["missing"], ["objectives_held"])
        others = [gauges[n]["value"] for n in ("pace", "debt")] + [0.75]
        self.assertAlmostEqual(gauges["health"]["value"], sum(others) / 3)

    def test_the_ci_success_rate_on_main(self):
        ci = self.vital("ci_success")
        self.assertAlmostEqual(ci["value"], 3 / 4)  # a cancelled run and a run before the window are left out
        days = {p["day"]: p["value"] for p in ci["series"]}
        self.assertAlmostEqual(days["2026-12-09"], 2 / 3)
        self.assertIsNone(days["2026-12-08"])

    def test_the_debt_gauge_is_capped_at_1_and_reads_1_with_something_closed_and_nothing_created(self):
        snap = base()
        for ident in ("AAA-91", "AAA-92"):
            next(t for t in snap["tickets"] if t["identifier"] == ident).update(
                status="Done", completed_at="2026-12-06T10:00:00Z")
        self.assertEqual(self.health(self.build(snap))["gauges"]["debt"]["value"], 1.0)
        for t in snap["tickets"]:
            if t["identifier"] == "AAA-93":
                t["created_at"] = "2026-11-01T09:00:00Z"
            if t["identifier"] == "AAA-92":
                t["created_at"] = "2026-11-01T09:00:00Z"
        self.assertEqual(self.health(self.build(snap))["gauges"]["debt"]["value"], 1.0)

    def test_the_debt_gauge_is_missing_when_nothing_was_created_or_closed(self):
        snap = base()
        for t in snap["tickets"]:
            if t["kind"] in ("Debt", "Defect"):
                t["kind"] = "Task"
        gauges = self.health(self.build(snap))["gauges"]
        self.assertIsNone(gauges["debt"]["value"])
        self.assertIn("debt", gauges["health"]["missing"])

    def test_open_debt_and_defect_are_counted_each_day(self):
        debt = self.vital("open_debt_defect")
        self.assertEqual(debt["value"], 2)
        days = {p["day"]: p["value"] for p in debt["series"]}
        self.assertEqual((days["2026-11-26"], days["2026-12-02"], days["2026-12-04"], days["2026-12-10"]),
                         (1, 2, 1, 2))

    def test_reviews_stopped_at_round_1(self):
        reviews = self.vital("reviews_round1")
        self.assertAlmostEqual(reviews["value"], 3 / 4)
        self.assertEqual(reviews["tickets"], 4)

    def test_the_cost_per_point_with_prices(self):
        cost = self.vital("cost_per_point")
        self.assertAlmostEqual(cost["value"], (3 + 7.5 + 3) / 12)
        self.assertEqual(cost["currency"], "EUR")

    def test_without_prices_the_cost_per_point_is_not_measured_and_the_tokens_are_shown(self):
        snap = base()
        snap["calibration"] = {"version": 2}
        data = self.build(snap)
        cost = self.vital("cost_per_point", data)
        self.assertIsNone(cost["value"])
        self.assertEqual(cost["status"], "not measured")
        bill = data["health"]["bill"]
        self.assertEqual(bill["status"], "not measured")
        self.assertIsNone(bill["total"])
        model = bill["models"][0]
        self.assertEqual((model["model"], model["tokens"]["input"], model["tokens"]["output"]),
                         ("model-a", 2_000_000, 500_000))
        self.assertEqual((model["status"], model["cost"]), ("not measured", None))

    def test_the_bill_prices_the_tokens_of_each_model(self):
        bill = self.health()["bill"]
        self.assertEqual(bill["status"], "priced")
        self.assertEqual(bill["currency"], "EUR")
        self.assertAlmostEqual(bill["total"], 2 * 3 + 0.5 * 15)
        self.assertEqual(bill["sessions_without_tokens"], 1)
        self.assertEqual(bill["models"][0]["status"], "priced")

    def test_a_model_without_a_price_makes_the_total_not_measured_and_keeps_the_priced_ones(self):
        snap = base()
        snap["sessions"].append(ses("2026-12-09T10:00:00Z", 1, tokens(inp=10, out=10), model="model-b"))
        bill = self.build(snap)["health"]["bill"]
        by_model = {m["model"]: m for m in bill["models"]}
        self.assertEqual(by_model["model-b"]["status"], "not measured")
        self.assertAlmostEqual(by_model["model-a"]["cost"], 13.5)
        self.assertEqual(bill["status"], "partly measured")
        self.assertIsNone(bill["total"])

    def test_the_gauges_are_in_0_to_1_with_their_formula(self):
        gauges = self.health()["gauges"]
        self.assertEqual(set(gauges), {"health", "objectives_held", "pace", "debt"})
        for name, gauge in gauges.items():
            self.assertTrue(gauge["formula"], name)
            self.assertTrue(0 <= gauge["value"] <= 1, name)
        self.assertAlmostEqual(gauges["objectives_held"]["value"], 0.5)
        self.assertAlmostEqual(gauges["pace"]["value"], (12 / 6.5) / 2.0)
        # Defect and Debt closed in the window (AAA-93) over those created in it (AAA-92, AAA-93), as METHOD says.
        self.assertAlmostEqual(gauges["debt"]["value"], 1 / 2)

    def test_health_is_the_mean_of_the_other_gauges_and_of_the_ci_success_rate(self):
        gauges = self.health()["gauges"]
        parts = [gauges["objectives_held"]["value"], gauges["pace"]["value"], gauges["debt"]["value"], 0.75]
        self.assertAlmostEqual(gauges["health"]["value"], sum(parts) / 4)
        self.assertEqual(gauges["health"]["missing"], [])

    def test_pace_is_capped_at_1(self):
        snap = base()
        for session in snap["sessions"]:
            if session["start"] >= "2026-12-01":
                session["active_seconds"] = 600
        self.assertEqual(self.health(self.build(snap))["gauges"]["pace"]["value"], 1.0)

    def test_without_github_the_ci_rate_is_a_gap_and_health_says_what_it_lacks(self):
        data = self.build(None, "--no-github", repo=None)
        ci = self.vital("ci_success", data)
        self.assertIsNone(ci["value"])
        self.assertEqual(ci["status"], "gap")
        health = data["health"]["gauges"]["health"]
        self.assertEqual(health["missing"], ["ci_success"])
        others = [data["health"]["gauges"][n]["value"] for n in ("objectives_held", "pace", "debt")]
        self.assertAlmostEqual(health["value"], sum(others) / 3)

    def test_a_vital_sign_has_a_trend(self):
        productivity = self.vital("productivity")
        self.assertIn(productivity["trend"], ("up", "down", "flat"))
        self.assertIsNone(self.vital("ci_success", self.build(None, "--no-github", repo=None))["trend"])

    def test_without_a_planning_productivity_the_pace_gauge_is_missing(self):
        gauges = self.health(self.build(with_days(0)))["gauges"]
        self.assertIsNone(gauges["pace"]["value"])
        self.assertIn("pace", gauges["health"]["missing"])


class Positions(Base):
    def test_the_positions_equal_those_schedule_prints(self):
        snap = base()
        path = self.dir / "snap.json"
        path.write_text(json.dumps(snap))
        printed = json.loads(subprocess.run([sys.executable, str(SCHEDULE), "--snapshot", str(path), "--format", "json"],
                                            capture_output=True, text=True, check=True).stdout)
        self.assertEqual(self.build(snap)["positions"], printed["positions"])


class Inputs(Base):
    def test_the_calibration_version_is_carried_or_null(self):
        self.assertEqual(self.build()["calibration"]["version"], 2)
        snap = base()
        del snap["calibration"]
        self.assertEqual(self.build(snap)["calibration"]["version"], None)

    def test_a_snapshot_without_sessions_or_milestones_still_builds(self):
        snap = tv.snapshot([tk("AAA-1", "Done", 3, "2026-12-08T10:00:00Z")], projects=[ts.dated(P1)])
        data = self.build(snap, "--no-github", repo=None)
        self.assertEqual([d["productivity"] for d in data["productivity"]["daily"]], [None])  # points, no agent time
        self.assertIsNone(data["productivity"]["planning"]["value"])
        self.assertEqual(data["milestones"]["deliveries"], [])

    def test_an_invalid_snapshot_exits_2_and_says_where(self):
        cases = (
            (lambda s: s.update(version=2), "version"),
            (lambda s: s.update(calibration={"version": "x"}), "calibration.version"),
            (lambda s: s["calendar"].update(time_zone="Nowhere/Land"), "calendar.time_zone"),
            (lambda s: s["sessions"][0].update(start="yesterday"), "sessions[0].start"),
            (lambda s: s["projects"][0]["milestones"][0].update(target_date="soon"),
             "projects[0].milestones[0].target_date"),
            (lambda s: s["projects"][0]["milestones"][0].update(description=3),
             "projects[0].milestones[0].description"),
            (lambda s: s["sessions"][0].update(active_seconds="x"), "sessions[0].active_seconds"),
            (lambda s: s["projects"][0].update(milestones="M1"), "projects[0].milestones"),
            (lambda s: s["projects"][0]["milestones"][0].update(tickets=["AAA-NOPE"]), "AAA-NOPE"),
            (lambda s: s["tickets"][0].update(blocked_by="AAA-1"), "tickets[0].blocked_by"),
        )
        for mutate, where in cases:
            snap = base()
            mutate(snap)
            out = self.run_script(snap)
            self.assertEqual(out.returncode, 2, where)
            self.assertIn(where, out.stderr)
            self.assertEqual(out.stdout, "")

    def test_a_snapshot_that_is_missing_exits_1_and_one_that_is_not_json_exits_2(self):
        self.assertEqual(self.run_script("not json").returncode, 2)
        missing = subprocess.run([sys.executable, str(SCRIPT), "--snapshot", "/nonexistent/s.json", "--no-github"],
                                 capture_output=True, text=True, check=False)
        self.assertEqual(missing.returncode, 1)
        self.assertEqual(len(missing.stderr.strip().splitlines()), 1)


class GitHub(Base):
    def merged(self, data):
        return {d["day"]: d["merged"] for d in data["github"]["merged_pull_requests_per_day"]}

    def test_the_merged_pull_requests_are_counted_per_day(self):
        data = self.build()
        self.assertEqual(data["github"]["status"], "read")
        self.assertEqual(data["github"]["repo"], REPO)
        counts = self.merged(data)
        self.assertEqual((counts["2026-12-09"], counts["2026-12-08"], counts["2026-12-10"]), (1, 1, 0))

    def test_the_workflow_runs_on_main_are_counted_per_day(self):
        runs = {d["day"]: d for d in self.build()["github"]["ci_runs_on_main_per_day"]}
        self.assertEqual((runs["2026-12-09"]["success"], runs["2026-12-09"]["failure"]), (2, 1))
        self.assertEqual((runs["2026-12-08"]["success"], runs["2026-12-08"]["failure"]), (0, 0))

    def test_the_pages_are_followed(self):
        page = [run(n, "success", "2026-12-08T10:00:00Z") for n in range(100, 200)]
        stub_gh(self.dir, runs=[page, RUNS])
        runs = {d["day"]: d for d in self.build()["github"]["ci_runs_on_main_per_day"]}
        self.assertEqual(runs["2026-12-08"]["success"], 100)

    def test_without_network_it_exits_1_with_one_line_and_writes_nothing(self):
        out = self.run_script(base(), gh=stub_gh(self.dir, fail=True))
        self.assertEqual(out.returncode, 1)
        self.assertEqual(out.stdout, "")
        self.assertEqual(len(out.stderr.strip().splitlines()), 1)
        self.assertIn("--no-github", out.stderr)

    def test_a_missing_gh_exits_1_with_one_line(self):
        out = self.run_script(base(), gh=self.dir / "absent")
        self.assertEqual(out.returncode, 1)
        self.assertEqual(len(out.stderr.strip().splitlines()), 1)

    def test_no_github_marks_the_github_part_as_a_gap_and_calls_nothing(self):
        out = self.run_script(base(), "--no-github", gh=self.dir / "absent", repo=None)
        self.assertEqual(out.returncode, 0, out.stderr)
        data = json.loads(out.stdout)
        self.assertEqual(data["github"]["status"], "gap")
        self.assertIsNone(data["github"]["merged_pull_requests_per_day"])
        self.assertIsNone(data["github"]["ci_runs_on_main_per_day"])
        self.assertIn("--no-github", data["github"]["reason"])
        self.assertTrue(data["sources"]["github"]["source"])

    def test_without_a_repository_and_without_no_github_it_is_a_usage_error(self):
        self.assertEqual(self.run_script(base(), repo=None).returncode, 2)


class Output(Base):
    def test_output_writes_the_same_document_to_a_file(self):
        target = self.dir / "out" / "factory.json"
        out = self.run_script(base(), "--output", str(target))
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(out.stdout, "")
        written = json.loads(target.read_text(encoding="utf-8"))
        self.assertEqual(written["version"]["fingerprint"], fingerprint_of(written))


class ProtocolSection(unittest.TestCase):
    def test_the_protocol_lists_every_field_the_script_reads(self):
        module = load()
        self.assertEqual(sorted(set(module.READS_FLAT()) - tv.listed_fields()), [])

    def test_every_field_actually_read_is_listed(self):
        module = load()
        module.ACCESSED.clear()
        module.build(base(), REPO, 30, False, "2026-12-10T12:00:00Z")
        self.assertTrue(module.ACCESSED)
        self.assertEqual(sorted(module.ACCESSED - tv.listed_fields()), [])
        self.assertEqual(sorted(module.ACCESSED - set(module.READS_FLAT())), [])

    def test_a_read_of_an_unlisted_field_fails(self):
        with self.assertRaises(AssertionError):
            load().get({"colour": "red"}, "tickets", "colour")

    def test_the_protocol_says_what_factory_data_does_with_the_snapshot(self):
        text = PROTOCOL.read_text(encoding="utf-8")
        self.assertIn("scripts/factory-data", text)
        self.assertNotIn("cockpit-data", text)


def load():
    loader = importlib.machinery.SourceFileLoader("factory_data_script", str(SCRIPT))
    spec = importlib.util.spec_from_loader("factory_data_script", loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


if __name__ == "__main__":
    unittest.main()
