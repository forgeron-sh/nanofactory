"""Tests of scripts/reference-inventory and scripts/reference-links (NF-122), on synthetic reference files.

Each test writes its old and new files, or its reference and the files that point to it, into a temporary folder
and runs the script. One test runs each script on the real tree: the inventory with the identity mapping must pass.
"""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INVENTORY = ROOT / "scripts" / "reference-inventory"
LINKS = ROOT / "scripts" / "reference-links"
MAP = ROOT / "scripts" / "reference-map.json"
# The last commit with the reference in its five old files, before the move into core.md and topic files.
BEFORE_MOVE = "aa2fbfed731dbd80addd67f4cd43b5bfec2a4368"

OLD = """# The method

## 1. Principles

The owner decides. An agent proposes, and never merges alone.

- A ticket has one concern.
- [ ] The acceptance is testable.

| Status | Meaning |
| --- | --- |
| `Todo` | ready |

```text
Time: 42 of 60 min.
```
"""

REFERENCE = """# The method

## 3. The entities

### Dates

**Findings** (NF-59). A finding is fixed in its ticket.

## 4. The cycle

### The proof: the end of a delivery
"""


def run(script, *args):
    return subprocess.run([sys.executable, str(script), *args], capture_output=True, text=True, check=False)


class Usage(unittest.TestCase):
    def test_both_scripts_are_executable_and_print_their_usage(self):
        for script in (INVENTORY, LINKS):
            with self.subTest(script=script.name):
                self.assertTrue(os.access(script, os.X_OK))
                done = run(script, "--help")
                self.assertEqual(done.returncode, 0, done.stderr)
                self.assertIn(f"usage: {script.name}", done.stdout)


class Inventory(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.old, self.new = Path(self.tmp.name) / "old", Path(self.tmp.name) / "new"
        self.old.mkdir()
        self.new.mkdir()
        (self.old / "METHOD.md").write_text(OLD, encoding="utf-8")

    def check(self, files, mapping):
        for name, text in files.items():
            (self.new / name).write_text(text, encoding="utf-8")
        map_path = Path(self.tmp.name) / "map.json"
        map_path.write_text(json.dumps(mapping), encoding="utf-8")
        return run(INVENTORY, "--old-dir", str(self.old), "--new-dir", str(self.new), "--map", str(map_path))

    def test_the_current_tree_passes_with_the_mapping_of_the_move(self):
        # The old files as they were before the move (NF-123), read from git; a shallow clone may not have them.
        found = subprocess.run(["git", "-C", str(ROOT), "cat-file", "-e", f"{BEFORE_MOVE}^{{commit}}"],
                               capture_output=True, check=False)
        if found.returncode:
            self.skipTest(f"commit {BEFORE_MOVE} is not in this clone")
        done = run(INVENTORY, "--old-ref", BEFORE_MOVE, "--map", str(MAP))
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        for name in ("METHOD.md", "protocol.md", "writing.md", "checklist.md", "review.md"):
            self.assertRegex(done.stdout, rf"(?m)^{name}: [1-9]\d* units$")

    def test_a_move_word_for_word_into_two_files_passes(self):
        core = ("# Core\n\nThe owner decides.\n\n| Status | Meaning |\n|---|---|\n|  `Todo`  |  ready |\n\n"
                "```text\nTime: 42 of 60 min.\n```\n")
        work = ("# Work\n\nAn agent proposes,\n  and never merges alone.\n\n3. A ticket has one concern.\n"
                "- [ ] The acceptance is testable.\n")
        done = self.check({"core.md": core, "work.md": work}, {"METHOD.md": ["core.md", "work.md"]})
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("METHOD.md: 7 units", done.stdout)

    def test_a_missing_unit_fails(self):
        core = "The owner decides.\n\n| Status | Meaning |\n| --- | --- |\n| `Todo` | ready |\n"
        work = ("An agent proposes, and never merges alone.\n\n- [ ] The acceptance is testable.\n\n"
                "```text\nTime: 42 of 60 min.\n```\n")
        done = self.check({"core.md": core, "work.md": work}, {"METHOD.md": ["core.md", "work.md"]})
        self.assertEqual(done.returncode, 1)
        self.assertIn("missing: METHOD.md:7 list item", done.stdout)
        self.assertIn("A ticket has one concern.", done.stdout)

    def test_a_duplicated_unit_fails(self):
        core = OLD + "\nThe owner decides.\n"
        done = self.check({"core.md": core}, {"METHOD.md": ["core.md"]})
        self.assertEqual(done.returncode, 1)
        self.assertIn("duplicated: METHOD.md:5 sentence", done.stdout)
        self.assertIn("The owner decides.", done.stdout)

    def test_a_unit_in_a_file_outside_the_mapping_fails(self):
        mapping = {"METHOD.md": ["core.md"], "protocol.md": ["records.md"]}
        (self.old / "protocol.md").write_text("A comment starts with its kind.\n", encoding="utf-8")
        done = self.check({"core.md": "A comment starts with its kind.\n", "records.md": OLD}, mapping)
        self.assertEqual(done.returncode, 1)
        self.assertIn("misplaced: protocol.md:1 sentence found in core.md:1", done.stdout)
        self.assertIn("misplaced: METHOD.md:5 sentence found in records.md:5", done.stdout)

    def test_an_unreadable_mapping_is_unusable_input(self):
        done = self.check({}, ["METHOD.md"])
        self.assertEqual(done.returncode, 2)


class Links(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.plugin = Path(self.tmp.name) / "plugin"
        self.reference = self.plugin / "reference"
        (self.reference / "templates").mkdir(parents=True)
        (self.reference / "METHOD.md").write_text(REFERENCE, encoding="utf-8")
        (self.reference / "templates" / "ticket.md").write_text("# Ticket\n", encoding="utf-8")

    def check(self, text):
        skill = self.plugin / "skills" / "nf-run" / "SKILL.md"
        skill.parent.mkdir(parents=True, exist_ok=True)
        skill.write_text(text, encoding="utf-8")
        return run(LINKS, "--reference-dir", str(self.reference), str(self.plugin))

    def test_live_references_pass(self):
        done = self.check(
            "Read `${CLAUDE_PLUGIN_ROOT}/reference/METHOD.md` section 3, Dates, and "
            "`${CLAUDE_PLUGIN_ROOT}/reference/templates/ticket.md`.\n"
            "See `METHOD.md` section 3, Findings, `METHOD.md` section 4, The proof, and `METHOD.md`, Dates.\n"
            "Keep `AGENTS.md`, Where things are, and `docs/reframing.md` section 5 of another repository.\n")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("reference-links: ok", done.stdout)

    def test_a_dead_file_reference_fails(self):
        done = self.check("Read `${CLAUDE_PLUGIN_ROOT}/reference/core.md` first.\n")
        self.assertEqual(done.returncode, 1)
        self.assertIn("SKILL.md:1: ${CLAUDE_PLUGIN_ROOT}/reference/core.md: no file core.md", done.stdout)

    def test_a_dead_file_in_a_section_reference_fails(self):
        done = self.check("As `work.md` section 2 says.\n")
        self.assertEqual(done.returncode, 1)
        self.assertIn("no file work.md in the reference", done.stdout)

    def test_a_dead_section_number_fails(self):
        done = self.check("As `METHOD.md` section 10 says.\n")
        self.assertEqual(done.returncode, 1)
        self.assertIn("METHOD.md has no section 10", done.stdout)

    def test_a_heading_outside_its_section_fails(self):
        done = self.check("As `METHOD.md` section 4, Dates, says.\n")
        self.assertEqual(done.returncode, 1)
        self.assertIn("section 4 of METHOD.md has no heading Dates", done.stdout)

    def test_a_dead_heading_reference_fails(self):
        done = self.check("As `METHOD.md`, The landing, says.\n")
        self.assertEqual(done.returncode, 1)
        self.assertIn("METHOD.md has no heading The landing", done.stdout)


if __name__ == "__main__":
    unittest.main()
