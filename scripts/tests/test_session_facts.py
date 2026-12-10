"""Tests of plugin/scripts/session-facts on synthetic transcripts.

No real transcript is read: a transcript may hold personal data. The fixtures hold recognisable
strings (a command, a prompt) that the output must never repeat. GitHub is faked by a stub `gh`.
"""

import json
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "plugin" / "scripts" / "session-facts"

COMMAND = "echo SECRET-COMMAND-4821"
PROMPT = "PROMPT-MARKER-7730"
OTHER_COMMAND = "ls SECRET-OTHER-5512"


def stamp(minute: int, second: int = 0) -> str:
    return f"2026-12-10T10:{minute:02d}:{second:02d}.000Z"


def user(text, when, **extra):
    return {"type": "user", "timestamp": when, "message": {"role": "user", "content": text}, **extra}


def assistant(request, when, content, usage, model="model-served-a", requested="model-requested-a"):
    return {
        "type": "assistant",
        "timestamp": when,
        "requestId": request,
        "requestedModel": requested,
        "message": {"id": "msg_" + request, "model": model, "role": "assistant", "content": content, "usage": usage},
    }


def tool_use(use_id, name, **inp):
    return {"type": "tool_use", "id": use_id, "name": name, "input": inp}


def result(use_id, when, error=False, decision=None):
    block = {"type": "tool_result", "tool_use_id": use_id, "content": "PROMPT-MARKER-RESULT", "is_error": error}
    extra = {"permissionDecision": {"decision": decision}} if decision else {}
    return {"type": "user", "timestamp": when, "message": {"role": "user", "content": [block]}, **extra}


def usage(out, read, create, new):
    return {
        "output_tokens": out,
        "cache_read_input_tokens": read,
        "cache_creation_input_tokens": create,
        "input_tokens": new,
    }


def rich_session(ticket="NF-99"):
    return [
        user(f"Run ticket {ticket}. {PROMPT}", stamp(0)),
        assistant("r1", stamp(1), [tool_use("t1", "Bash", command=COMMAND)], usage(100, 1000, 200, 5)),
        # the same request written a second time, as a streamed response is: counted once
        assistant("r1", stamp(1, 1), [{"type": "text", "text": "x"}], usage(100, 1000, 200, 5)),
        result("t1", stamp(2), error=True, decision="accept"),
        assistant("r2", stamp(3), [tool_use("t2", "Bash", command=COMMAND)], usage(50, 1200, 0, 3)),
        result("t2", stamp(4), error=True, decision="accept"),
        assistant("r3", stamp(5), [tool_use("t3", "Bash", command=OTHER_COMMAND)], usage(20, 1300, 0, 2)),
        result("t3", stamp(6), error=True, decision="reject"),
        assistant("r4", stamp(7), [tool_use("t4", "Read", file_path="/x")], usage(30, 1400, 0, 1), model="model-served-b"),
        result("t4", stamp(8), decision="accept"),
        {"type": "system", "subtype": "compact_boundary", "timestamp": stamp(9)},
        assistant("r5", stamp(10), [{"type": "text", "text": "done"}], usage(10, 1500, 0, 1)),
    ]


def bare_session(ticket="NF-99"):
    """No system record and no permission field: compactions and refusals cannot be established."""
    return [
        user(f"Run ticket {ticket}.", stamp(0)),
        assistant("r1", stamp(1), [tool_use("t1", "Bash", command=COMMAND)], usage(10, 0, 0, 1)),
        result("t1", stamp(2)),
    ]


def gap_session(ticket="NF-99"):
    """Two active minutes, a 20 minute wait (CI, a person), then one more active minute, 22 minutes in all."""
    return [
        user(f"Run ticket {ticket}.", stamp(0)),
        assistant("r1", stamp(1), [{"type": "text", "text": "a"}], usage(10, 0, 0, 1)),
        assistant("r2", stamp(21), [{"type": "text", "text": "b"}], usage(10, 0, 0, 1)),
        assistant("r3", stamp(22), [{"type": "text", "text": "c"}], usage(10, 0, 0, 1)),
    ]


def write(path: Path, records, mtime=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(r) + "\n" for r in records))
    if mtime:
        os.utime(path, (mtime, mtime))
    return path


def run(*args, env=None):
    full = {**os.environ, **(env or {})}
    return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True, env=full)


def line(out: str, label: str) -> str:
    for text in out.splitlines():
        if text.startswith(label + ":"):
            return text
    raise AssertionError(f"no {label} line in {out!r}")


class Facts(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.rich = write(self.dir / "rich.jsonl", rich_session())
        self.bare = write(self.dir / "bare.jsonl", bare_session())
        self.gap = write(self.dir / "gap.jsonl", gap_session())

    def tearDown(self):
        self.tmp.cleanup()

    def comment(self, path, *extra):
        proc = run("--transcript", str(path), "--ticket", "NF-99", "--role", "coder", "--round", "1",
                   "--budget", "90", *extra)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return proc.stdout

    def test_block_lines_in_order(self):
        lines = self.comment(self.rich).splitlines()
        labels = [t.split(":")[0] for t in lines]
        self.assertEqual(labels, ["Session", "Model", "Time", "Activity", "Tokens", "Friction", "Outcome", "CI",
                                  "Checks", "Fingerprint", "Brief"])
        self.assertEqual(lines[0], "Session: coder on NF-99, round 1")
        self.assertEqual(lines[-1], "Brief:")

    def test_counters(self):
        out = self.comment(self.rich)
        self.assertIn("model-served-a (4 calls)", line(out, "Model"))
        self.assertIn("model-served-b (1 calls)", line(out, "Model"))
        self.assertIn("model-requested-a", line(out, "Model"))
        self.assertIn("10 min", line(out, "Time"))
        self.assertIn("budget 90 min", line(out, "Time"))
        self.assertIn("5 model calls", line(out, "Activity"))
        self.assertIn("4 tool calls", line(out, "Activity"))
        self.assertIn("Bash 3", line(out, "Activity"))
        self.assertIn("Read 1", line(out, "Activity"))
        self.assertIn("generated 210", line(out, "Tokens"))
        self.assertIn("cache read 6400", line(out, "Tokens"))
        self.assertIn("cache creation 200", line(out, "Tokens"))
        self.assertIn("new input 12", line(out, "Tokens"))
        self.assertIn("97% re-read from cache", line(out, "Tokens"))
        friction = line(out, "Friction")
        self.assertIn("tool errors 3", friction)
        self.assertIn("identical retries 1", friction)
        self.assertIn("refusals 1", friction)
        self.assertIn("compactions 1", friction)

    def test_unknown_when_no_marker(self):
        out = self.comment(self.bare)
        friction = line(out, "Friction")
        self.assertIn("refusals unknown", friction)
        self.assertIn("compactions unknown", friction)
        self.assertIn("tool errors 0", friction)
        for label in ("Outcome", "CI", "Checks"):
            self.assertIn("unknown", line(out, label))

    def test_subagent_compactions_are_not_applicable_and_not_unknown(self):
        sub = write(self.dir / "projects" / "p" / "s" / "subagents" / "agent-x.jsonl", bare_session())
        out = run("--transcript", str(sub), "--ticket", "NF-99", "--role", "coder", "--format", "row").stdout
        cells = [c.strip() for c in out.strip().strip("|").split("|")]
        self.assertEqual(cells[11], "n/a")
        self.assertIn("compactions n/a", line(run("--transcript", str(sub), "--ticket", "NF-99").stdout, "Friction"))
        plain = write(self.dir / "plain.jsonl", bare_session())
        row = run("--transcript", str(plain), "--ticket", "NF-99", "--role", "coder", "--format", "row").stdout
        other = [c.strip() for c in row.strip().strip("|").split("|")]
        self.assertEqual(int(other[13]) - int(cells[13]), 1)

    def test_never_prints_command_or_prompt(self):
        for path in (self.rich, self.bare):
            for fmt in ("comment", "row"):
                proc = run("--transcript", str(path), "--ticket", "NF-99", "--format", fmt)
                self.assertEqual(proc.returncode, 0, proc.stderr)
                everything = proc.stdout + proc.stderr
                for secret in ("SECRET-COMMAND", "SECRET-OTHER", "PROMPT-MARKER"):
                    self.assertNotIn(secret, everything)

    def test_same_fingerprint_in_both_formats(self):
        args = ("--transcript", str(self.rich), "--ticket", "NF-99", "--role", "coder", "--round", "1")
        comment = run(*args).stdout
        row = run(*args, "--format", "row").stdout
        fingerprint = line(comment, "Fingerprint").split(":")[1].strip()
        self.assertRegex(fingerprint, r"^[0-9a-f]{12}$")
        self.assertIn(fingerprint, row)
        self.assertEqual(run(*args).stdout, comment)

    def test_row_is_one_table_row(self):
        row = run("--transcript", str(self.rich), "--ticket", "NF-99", "--role", "coder", "--format", "row").stdout
        self.assertEqual(len(row.strip().splitlines()), 1)
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        self.assertEqual(len(cells), 15)
        self.assertEqual(cells[0], "2026-12-10 10:00")
        self.assertEqual(cells[1:3], ["coder", "NF-99"])
        self.assertEqual(cells[4:6], ["10 min 00 s", "10 min 00 s"])
        self.assertEqual(cells[6], "5")
        self.assertEqual(cells[7], "210")
        self.assertEqual(cells[8], "97%")

    def test_active_time_excludes_a_wait_longer_than_the_cap(self):
        time = line(self.comment(self.gap), "Time")
        self.assertIn("22 min 00 s", time)
        self.assertIn("active 2 min 00 s", time)
        self.assertNotIn("active 22 min", time)

    def test_active_time_counts_all_of_a_session_without_a_wait(self):
        self.assertIn("active 10 min 00 s", line(self.comment(self.rich), "Time"))

    def test_idle_cap_changes_the_active_time(self):
        # an interval equal to the cap is counted: "at most the idle cap"
        self.assertIn("active 22 min 00 s", line(self.comment(self.gap, "--idle-cap", "1200"), "Time"))
        self.assertIn("active 2 min 00 s", line(self.comment(self.gap, "--idle-cap", "1199"), "Time"))
        self.assertIn("active 0 min 00 s", line(self.comment(self.gap, "--idle-cap", "59"), "Time"))
        self.assertIn("idle cap 59 s", line(self.comment(self.gap, "--idle-cap", "59"), "Time"))
        self.assertIn("idle cap 300 s", line(self.comment(self.gap), "Time"))

    def test_idle_cap_must_not_be_negative(self):
        proc = run("--transcript", str(self.gap), "--idle-cap", "-1")
        self.assertNotEqual(proc.returncode, 0)

    def test_active_time_is_unknown_without_timestamps(self):
        path = write(self.dir / "untimed.jsonl", [{"type": "user", "message": {"role": "user", "content": "x"}}])
        out = self.comment(path)
        self.assertIn("active unknown", line(out, "Time"))
        row = run("--transcript", str(path), "--format", "row").stdout
        self.assertEqual(len(row.strip().strip("|").split("|")), 15)

    def test_row_carries_the_active_time_and_the_comment_fingerprint(self):
        args = ("--transcript", str(self.gap), "--ticket", "NF-99", "--role", "coder", "--round", "1")
        cells = [c.strip() for c in run(*args, "--format", "row").stdout.strip().strip("|").split("|")]
        self.assertEqual(cells[4:6], ["22 min 00 s", "2 min 00 s"])
        self.assertEqual(cells[-1], line(run(*args).stdout, "Fingerprint").split(":")[1].strip())
        capped = [c.strip() for c in run(*args, "--idle-cap", "1200", "--format", "row").stdout.strip().strip("|").split("|")]
        self.assertEqual(capped[5], "22 min 00 s")
        self.assertNotEqual(capped[-1], cells[-1])

    def test_find_transcript_by_ticket(self):
        projects = self.dir / "projects"
        write(projects / "p" / "a.jsonl", rich_session("NF-98"), mtime=1000)
        write(projects / "p" / "sess" / "subagents" / "agent-b.jsonl", rich_session("NF-99"), mtime=2000)
        proc = run("--ticket", "NF-99", env={"SESSION_FACTS_PROJECTS": str(projects)})
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("NF-99", proc.stdout)

    def test_find_transcript_none_or_several_exits_2(self):
        projects = self.dir / "projects"
        write(projects / "p" / "a.jsonl", rich_session("NF-98"))
        none = run("--ticket", "NF-99", env={"SESSION_FACTS_PROJECTS": str(projects)})
        self.assertEqual(none.returncode, 2)
        write(projects / "p" / "b.jsonl", rich_session("NF-99"))
        write(projects / "p" / "c.jsonl", rich_session("NF-99"))
        several = run("--ticket", "NF-99", env={"SESSION_FACTS_PROJECTS": str(projects)})
        self.assertEqual(several.returncode, 2)
        self.assertNotIn("PROMPT-MARKER", several.stdout + several.stderr)

    def test_a_transcript_naming_the_ticket_as_a_dependency_is_set_aside(self):
        projects = self.dir / "projects"
        write(projects / "p" / "own.jsonl", rich_session("NF-99"), mtime=1000)
        dependent = rich_session("NF-100")
        dependent[0] = user("Run ticket NF-100, which depends on NF-99.", stamp(0))
        write(projects / "p" / "dep.jsonl", dependent, mtime=2000)
        proc = run("--ticket", "NF-99", env={"SESSION_FACTS_PROJECTS": str(projects)})
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("NF-99", proc.stdout)

    def test_ticket_number_is_not_a_prefix_match(self):
        projects = self.dir / "projects"
        write(projects / "p" / "a.jsonl", rich_session("NF-990"))
        proc = run("--ticket", "NF-99", env={"SESSION_FACTS_PROJECTS": str(projects)})
        self.assertEqual(proc.returncode, 2)


FILES = {
    "c1": [],
    "c2": [("scripts/tests/test_x.py", 40, 0)],
    "c3": [("plugin/scripts/session-facts", 120, 0), ("plugin/CHANGELOG.md", 5, 0)],
    "c4": [("scripts/tests/test_x.py", 3, 7), ("README.md", 1, 1)],
}


def stub_gh(directory: Path, merged=False, body=None, failed=("c3",)) -> Path:
    data = {
        "pull": {"number": 29, "state": "open", "draft": True, "merged": merged,
                 "merge_commit_sha": None, "head": {"sha": "c4"}, "title": "feat: x (NF-99)",
                 "body": body or ""},
        "commits": [{"sha": s} for s in FILES],
        "files": [{"filename": n, "additions": a, "deletions": d} for s in FILES.values() for n, a, d in s],
        "commit_files": {s: [{"filename": n} for n, _, _ in v] for s, v in FILES.items()},
        "checks": {s: [{"name": "ci-ok", "conclusion": "failure" if s in failed else "success"}] for s in FILES},
        "template": "## What\n\n## How it works\n\n## How it was checked\n\n## Breaking change\n",
    }
    (directory / "gh.json").write_text(json.dumps(data))
    stub = directory / "gh"
    stub.write_text(f"""#!{sys.executable}
import json, os, sys, base64
d = json.load(open({str(directory / 'gh.json')!r}))
path = [a for a in sys.argv[1:] if a.startswith("repos/")][0].split("?")[0]
if path.endswith("/pulls/29"): out = d["pull"]
elif path.endswith("/pulls/29/commits"): out = d["commits"]
elif path.endswith("/pulls/29/files"): out = d["files"]
elif "/check-runs" in path: out = {{"check_runs": d["checks"][path.split("/commits/")[1].split("/")[0]]}}
elif "/contents/" in path: out = {{"content": base64.b64encode(d["template"].encode()).decode(), "encoding": "base64"}}
elif "/commits/" in path: out = {{"files": d["commit_files"][path.rsplit("/", 1)[1]]}}
else: sys.exit("unexpected " + path)
text = json.dumps(out)
if os.environ.get("NO_PLAIN_JSON"): text = "not json"
elif os.environ.get("CLICOLOR_FORCE") and not os.environ.get("NO_COLOR"): text = "\\x1b[1;38m" + text + "\\x1b[m"
print(text)
""")
    stub.chmod(stub.stat().st_mode | stat.S_IEXEC)
    return stub


class PullRequest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.rich = write(self.dir / "rich.jsonl", rich_session())

    def tearDown(self):
        self.tmp.cleanup()

    def facts(self, body, **kw):
        stub_gh(self.dir, body=body, **kw)
        proc = run("--transcript", str(self.rich), "--ticket", "NF-99", "--pr", "29", "--repo", "o/r",
                   "--areas", "plugin/scripts/,scripts/,plugin/CHANGELOG.md", env={"SESSION_FACTS_GH": str(self.dir / "gh")})
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return proc.stdout

    def test_pr_facts(self):
        out = self.facts("## What\n\n## How it works\n\n## How it was checked\n")
        self.assertIn("open", line(out, "Outcome"))
        self.assertIn("draft", line(out, "Outcome"))
        self.assertIn("4 commits", line(out, "CI"))
        self.assertIn("1 with a failed ci-ok", line(out, "CI"))
        checks = line(out, "Checks")
        self.assertIn("tests before code yes", checks)
        self.assertIn("files outside areas 1 (README.md)", checks)
        self.assertIn("test lines removed 7", checks)
        self.assertIn("template headings 3 of 4", checks)

    def test_forced_colours_do_not_break_the_report(self):
        plain = self.facts("")
        with mock.patch.dict(os.environ, {"CLICOLOR_FORCE": "1", "FORCE_COLOR": "1"}):
            self.assertEqual(self.facts(""), plain)

    def test_gh_output_that_is_not_json_is_one_line_not_a_traceback(self):
        stub_gh(self.dir)
        proc = run("--transcript", str(self.rich), "--ticket", "NF-99", "--pr", "29", "--repo", "o/r",
                   env={"SESSION_FACTS_GH": str(self.dir / "gh"), "NO_PLAIN_JSON": "1"})
        self.assertEqual(proc.returncode, 1)
        self.assertNotIn("Traceback", proc.stderr)
        self.assertEqual(len(proc.stderr.strip().splitlines()), 1)
        self.assertTrue(proc.stderr.startswith("session-facts:"))

    def test_method_text_only_change_has_no_tests_before_code_signal(self):
        saved = dict(FILES)
        try:
            FILES.clear()
            FILES.update({"c1": [("plugin/reference/METHOD.md", 5, 0), ("plugin/reference/templates/daily.html", 9, 1)]})
            out = self.facts("", failed=())
        finally:
            FILES.clear()
            FILES.update(saved)
        self.assertIn("tests before code n/a", line(out, "Checks"))

    def test_tests_after_code(self):
        FILES_BACKUP = dict(FILES)
        try:
            FILES["c2"], FILES["c3"] = FILES["c3"], FILES["c2"]
            out = self.facts("")
        finally:
            FILES.clear()
            FILES.update(FILES_BACKUP)
        self.assertIn("tests before code no", line(out, "Checks"))


if __name__ == "__main__":
    unittest.main()
