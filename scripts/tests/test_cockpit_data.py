"""Tests of plugin/scripts/cockpit-data on a synthetic planning snapshot and a stub `gh`.

No Linear, no network, no real ticket: every identifier and date below is made up. The snapshot is the one
of the `schedule` tests (as_of Thursday 2026-12-10, a project from 2026-12-07 to 2026-12-18); GitHub is faked
by a stub `gh` that serves a list of closed pull requests, a page at a time.
"""

import hashlib
import importlib.machinery
import importlib.util
import json
import os
import re
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import test_schedule as ts
import test_velocity as tv

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "plugin" / "scripts" / "cockpit-data"
SCHEDULE = ROOT / "plugin" / "scripts" / "schedule"
VELOCITY = ROOT / "plugin" / "scripts" / "velocity"
PROTOCOL = ROOT / "plugin" / "reference" / "protocol.md"

REPO = "o/r"
# The sections of the output that hold figures; each must have its entry in `sources`.
SECTIONS = {"tickets", "projects", "initiatives", "allocation", "calendar", "calibration", "velocity", "vmax",
            "positions", "github"}


def pull(number, merged_at, updated_at=None):
    return {"number": number, "state": "closed", "merged_at": merged_at,
            "updated_at": updated_at or merged_at or "2026-12-01T00:00:00Z"}


# Closed pull requests, newest first as the API sorts them: two merged on the 9th, one closed without a
# merge, one merged on the 8th, one merged long before the window.
PULLS = [
    pull(5, "2026-12-09T15:00:00Z"),
    pull(4, "2026-12-09T09:00:00Z"),
    pull(3, None, "2026-12-09T08:00:00Z"),
    pull(2, "2026-12-08T10:00:00Z"),
    pull(1, "2026-10-01T10:00:00Z"),
]


def stub_gh(directory, pages=None, fail=False):
    """A `gh` that serves `pages` (a list of lists) for the closed pull requests of o/r, one list per page."""
    (directory / "pulls.json").write_text(json.dumps(PULLS_PAGES if pages is None else pages))
    stub = directory / "gh"
    stub.write_text(f"""#!{sys.executable}
import json, re, sys
if {fail!r}:
    sys.stderr.write("gh: no network\\n")
    sys.exit(1)
pages = json.load(open({str(directory / 'pulls.json')!r}))
path = [a for a in sys.argv[1:] if a.startswith("repos/")][0]
if not path.startswith("repos/o/r/pulls?") or "state=closed" not in path:
    sys.exit("unexpected " + path)
page = int(re.search(r"[?&]page=(\\d+)", path).group(1))
print(json.dumps(pages[page - 1] if page <= len(pages) else []))
""")
    stub.chmod(stub.stat().st_mode | stat.S_IEXEC)
    return stub


PULLS_PAGES = [PULLS]


def canonical(content):
    return json.dumps(content, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def fingerprint_of(document):
    content = {k: v for k, v in document.items() if k != "version"}
    return hashlib.sha256(canonical(content).encode("utf-8")).hexdigest()[:12]


def snapshot(**kw):
    snap = ts.make(ts.ten(3), initiatives=[{"identifier": "I-1", "start_date": None, "target_date": "2026-12-24"}],
                   **kw)
    snap["projects"][0]["initiative"] = "I-1"
    snap["calibration"] = {"version": 2}
    return snap


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.gh = stub_gh(self.dir)

    def tearDown(self):
        self.tmp.cleanup()

    def run_script(self, snap, *args, gh=None, repo=REPO):
        path = self.dir / "snapshot.json"
        path.write_text(snap if isinstance(snap, str) else json.dumps(snap), encoding="utf-8")
        env = {**os.environ, "COCKPIT_DATA_GH": str(gh or self.gh)}
        extra = ["--repo", repo] if repo else []
        return subprocess.run([sys.executable, str(SCRIPT), "--snapshot", str(path), *extra, *args],
                              capture_output=True, text=True, check=False, env=env)

    def build(self, snap=None, *args, **kw):
        out = self.run_script(snapshot() if snap is None else snap, *args, **kw)
        self.assertEqual(out.returncode, 0, out.stderr)
        return json.loads(out.stdout)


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
        snap = snapshot()
        shuffled = json.loads(json.dumps(snap))
        shuffled["tickets"].reverse()
        shuffled["projects"].reverse()
        self.assertEqual(self.build(snap)["version"]["fingerprint"], self.build(shuffled)["version"]["fingerprint"])

    def test_a_changed_ticket_gives_another_fingerprint(self):
        snap = snapshot()
        changed = json.loads(json.dumps(snap))
        next(t for t in changed["tickets"] if t["identifier"] == "AAA-Do")["planned_points"] = 2
        self.assertNotEqual(self.build(snap)["version"]["fingerprint"], self.build(changed)["version"]["fingerprint"])

    def test_changed_github_data_gives_another_fingerprint(self):
        first = self.build()["version"]["fingerprint"]
        stub_gh(self.dir, pages=[PULLS[1:]])
        self.assertNotEqual(first, self.build()["version"]["fingerprint"])

    def test_leaving_github_out_gives_another_fingerprint(self):
        self.assertNotEqual(self.build()["version"]["fingerprint"],
                            self.build(None, "--no-github", repo=None)["version"]["fingerprint"])

    def test_a_field_the_protocol_does_not_list_is_not_embedded(self):
        snap = snapshot()
        snap["tickets"][0]["private_note"] = "PRIVATE-MARKER-1"
        out = self.run_script(snap)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertNotIn("PRIVATE-MARKER-1", out.stdout)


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
        data = json.loads(self.run_script(snapshot()).stdout)
        module.check_sources(data)
        for section in SECTIONS:
            for broken in ({}, {"source": "", "date": data["as_of"]}, {"source": "x"}):
                bad = json.loads(json.dumps(data))
                bad["sources"][section] = broken
                with self.assertRaises(module.Invalid, msg=section):
                    module.check_sources(bad)
            bad = json.loads(json.dumps(data))
            del bad["sources"][section]
            with self.assertRaises(module.Invalid):
                module.check_sources(bad)

    def test_the_github_source_names_the_repository_and_the_window(self):
        entry = self.build()["sources"]["github"]
        self.assertIn(REPO, entry["source"])
        self.assertTrue(entry["scope"])


class Computations(Base):
    def test_the_positions_equal_those_schedule_prints(self):
        snap = snapshot()
        path = self.dir / "snap.json"
        path.write_text(json.dumps(snap))
        printed = json.loads(subprocess.run([sys.executable, str(SCHEDULE), "--snapshot", str(path), "--format", "json"],
                                            capture_output=True, text=True, check=True).stdout)
        data = self.build(snap)
        self.assertEqual(data["positions"], printed["positions"])
        self.assertEqual({p["kind"] for p in data["positions"]}, {"project", "initiative"})

    def test_the_velocity_equals_what_velocity_prints_and_vmax_is_its_basis(self):
        snap = snapshot()
        path = self.dir / "snap.json"
        path.write_text(json.dumps(snap))
        printed = json.loads(subprocess.run([sys.executable, str(VELOCITY), "--snapshot", str(path), "--format", "json"],
                                            capture_output=True, text=True, check=True).stdout)
        data = self.build(snap)
        self.assertEqual(data["velocity"], printed)
        self.assertEqual(data["vmax"], {"label": "measured", "value": 4.0, "days": 6})  # 5 history days and the 8th
        self.assertEqual(len(data["velocity"]["factory"]["velocity"]["daily"]), 6)

    def test_without_enough_days_vmax_is_the_provisional_value_with_its_label(self):
        data = self.build(ts.make(ts.ten(3), with_history=False))
        self.assertEqual(data["vmax"], {"label": "provisional", "value": 3.0, "days": 1})

    def test_the_snapshot_sections_are_embedded(self):
        snap = snapshot()
        data = self.build(snap)
        self.assertEqual({t["identifier"] for t in data["tickets"]}, {t["identifier"] for t in snap["tickets"]})
        self.assertEqual([p["identifier"] for p in data["projects"]], [ts.P])
        self.assertEqual(data["initiatives"][0]["identifier"], "I-1")
        self.assertEqual(data["calendar"]["working_weekdays"], [1, 2, 3, 4, 5])
        self.assertEqual(data["allocation"]["weeks"][0]["shares"], [{"project": ts.P, "share": 0.5}])
        self.assertEqual(data["as_of"], tv.AS_OF)

    def test_the_calibration_version_is_carried_or_null(self):
        self.assertEqual(self.build()["calibration"], {"version": 2})
        snap = snapshot()
        del snap["calibration"]
        self.assertEqual(self.build(snap)["calibration"], {"version": None})

    def test_an_invalid_snapshot_exits_2_and_says_where(self):
        for mutate, where in ((lambda s: s.update(version=2), "version"),
                              (lambda s: s.update(calibration={"version": "x"}), "calibration.version"),
                              (lambda s: s["calendar"].update(time_zone="Nowhere/Land"), "calendar.time_zone")):
            snap = snapshot()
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

    def test_the_merged_pull_requests_are_counted_per_day_and_the_unmerged_ones_are_not(self):
        data = self.build()
        self.assertEqual(data["github"]["status"], "read")
        self.assertEqual(data["github"]["repo"], REPO)
        counts = self.merged(data)
        self.assertEqual((counts["2026-12-09"], counts["2026-12-08"], counts["2026-12-10"]), (2, 1, 0))
        self.assertEqual(sum(counts.values()), 3)  # the one merged in October is outside the window
        self.assertEqual(data["github"]["window"]["to"], tv.AS_OF)

    def test_a_day_is_a_day_of_the_calendars_time_zone(self):
        snap = snapshot()
        snap["calendar"]["time_zone"] = "Europe/Paris"
        stub_gh(self.dir, pages=[[pull(9, "2026-12-09T23:30:00Z")]])
        self.assertEqual(self.merged(self.build(snap))["2026-12-10"], 1)

    def test_a_pull_request_merged_after_as_of_is_not_counted(self):
        stub_gh(self.dir, pages=[[pull(9, "2026-12-11T10:00:00Z"), *PULLS]])
        self.assertEqual(sum(self.merged(self.build()).values()), 3)

    def test_the_pages_are_followed(self):
        page = [pull(n, "2026-12-08T10:00:00Z") for n in range(100, 200)]
        stub_gh(self.dir, pages=[page, PULLS])
        counts = self.merged(self.build())
        self.assertEqual((counts["2026-12-08"], counts["2026-12-09"]), (101, 2))

    def test_without_network_it_exits_1_with_one_line_and_writes_nothing(self):
        out = self.run_script(snapshot(), gh=stub_gh(self.dir, fail=True))
        self.assertEqual(out.returncode, 1)
        self.assertEqual(out.stdout, "")
        self.assertEqual(len(out.stderr.strip().splitlines()), 1)
        self.assertIn("--no-github", out.stderr)

    def test_a_missing_gh_exits_1_with_one_line(self):
        out = self.run_script(snapshot(), gh=self.dir / "absent")
        self.assertEqual(out.returncode, 1)
        self.assertEqual(len(out.stderr.strip().splitlines()), 1)

    def test_no_github_marks_the_github_part_as_a_gap_and_calls_nothing(self):
        out = self.run_script(snapshot(), "--no-github", gh=self.dir / "absent", repo=None)
        self.assertEqual(out.returncode, 0, out.stderr)
        github = json.loads(out.stdout)["github"]
        self.assertEqual(github["status"], "gap")
        self.assertIsNone(github["merged_pull_requests_per_day"])
        self.assertIn("--no-github", github["reason"])
        self.assertTrue(json.loads(out.stdout)["sources"]["github"]["source"])

    def test_without_a_repository_and_without_no_github_it_is_a_usage_error(self):
        self.assertEqual(self.run_script(snapshot(), repo=None).returncode, 2)


class Output(Base):
    def test_output_writes_the_same_document_to_a_file(self):
        target = self.dir / "out" / "cockpit.json"
        out = self.run_script(snapshot(), "--output", str(target))
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(out.stdout, "")
        written = json.loads(target.read_text(encoding="utf-8"))
        self.assertEqual(written["version"]["fingerprint"], fingerprint_of(written))


class ProtocolSection(unittest.TestCase):
    def test_the_protocol_lists_the_calibration_the_script_reads(self):
        self.assertIn("calibration.version", tv.listed_fields())
        self.assertIn("snapshot.calibration", tv.listed_fields())

    def test_the_protocol_says_what_cockpit_data_does_with_the_snapshot(self):
        self.assertIn("scripts/cockpit-data", PROTOCOL.read_text(encoding="utf-8"))


def load():
    loader = importlib.machinery.SourceFileLoader("cockpit_data_script", str(SCRIPT))
    spec = importlib.util.spec_from_loader("cockpit_data_script", loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


if __name__ == "__main__":
    unittest.main()
