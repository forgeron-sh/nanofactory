"""Tests of plugin/scripts/design-brief on a synthetic design document: no Linear, no real record."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "plugin" / "scripts" / "design-brief"

GOOD = """## Brief

- Goal: a person can sign in.
- Surface: `app login` asks for an email and prints a session id.
- Structure: one auth module, no change to storage.
- Must: exit code 1 on a wrong password.
- Must not: add a dependency.

## Surface

`app login --email a@b.c` prints `session: s-1`.

## Structure

`auth/` owns sessions.

## Out of scope

Sign-up.

## Open questions

## Sources

- Claude chat, 2026-12-11.

## Details

- Status: STATUS
- Attached to: P-FOR-3
"""


def run(mode, text):
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "design.md"
        f.write_text(text, encoding="utf-8")
        return subprocess.run([sys.executable, "-I", str(SCRIPT), mode, str(f)], capture_output=True, text=True)


class DesignBrief(unittest.TestCase):
    def test_good_draft_passes(self):
        r = run("check", GOOD.replace("STATUS", "draft"))
        self.assertEqual((r.returncode, r.stdout), (0, ""))

    def test_agreed_with_open_question_fails(self):
        text = GOOD.replace("STATUS", "agreed").replace("## Open questions\n", "## Open questions\n\n- Which hash? FOR-9\n")
        r = run("check", text)
        self.assertEqual(r.returncode, 1)
        self.assertIn("open questions", r.stdout)

    def test_missing_section_and_long_brief_fail(self):
        r = run("check", GOOD.replace("STATUS", "draft").replace("## Structure\n\n`auth/` owns sessions.\n\n", ""))
        self.assertIn("missing section: Structure", r.stdout)
        long = GOOD.replace("STATUS", "draft").replace("- Must not: add a dependency.", "\n".join(f"- Must: m{i}" for i in range(12)))
        self.assertIn("Brief has", run("check", long).stdout)

    def test_brief_prints_only_brief_and_out_of_scope(self):
        r = run("brief", GOOD.replace("STATUS", "agreed"))
        self.assertEqual(r.returncode, 0)
        self.assertIn("status agreed, attached to P-FOR-3", r.stdout)
        self.assertIn("Must not: add a dependency.", r.stdout)
        self.assertIn("Sign-up.", r.stdout)
        self.assertNotIn("auth/", r.stdout)

    def test_unreadable_file(self):
        r = subprocess.run([sys.executable, "-I", str(SCRIPT), "check", "/nonexistent"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    unittest.main()
