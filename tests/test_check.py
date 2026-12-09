"""Tests of the layer's `.nanofactory/check.py` (0.5.0): `nanofactory.toml` and no leftover `work/`."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CHECK = Path(__file__).resolve().parent.parent / "layer" / "files" / ".nanofactory" / "check.py"
SEED = Path(__file__).resolve().parent.parent / "layer" / "files" / "nanofactory.toml"

VALID = """[linear]
workspace = "forgeronsh"
team = "FOR"

[git]
ticket_branch = "nf/{id}-{slug}"
bench_branch = "bench/{id}-{slug}"

[check]
command = "cargo xtask check"
"""


class CheckTest(unittest.TestCase):
    def run_check(self, toml: str | None, files: dict | None = None) -> tuple[int, str]:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            if toml is not None:
                (root / "nanofactory.toml").write_text(toml, encoding="utf-8")
            for rel, body in (files or {}).items():
                p = root / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(body, encoding="utf-8")
            out = subprocess.run([sys.executable, str(CHECK), str(root)], capture_output=True, text=True, check=False)
            return out.returncode, out.stdout

    def assertFails(self, toml: str | None, needle: str, files: dict | None = None) -> None:
        code, out = self.run_check(toml, files)
        self.assertEqual(code, 1, out)
        self.assertIn(needle, out)

    def test_valid_passes(self):
        self.assertEqual(self.run_check(VALID), (0, ""))

    def test_missing_file(self):
        self.assertFails(None, "nanofactory.toml: missing")

    def test_invalid_toml(self):
        self.assertFails("[linear\n", "not valid TOML")

    def test_seed_is_not_set_up(self):
        code, out = self.run_check(SEED.read_text(encoding="utf-8"))
        self.assertEqual(code, 1)
        self.assertIn("linear.workspace is empty", out)
        self.assertIn("linear.team is empty", out)
        self.assertIn("nf-setup", out)

    def test_team_key_shape(self):
        self.assertFails(VALID.replace('team = "FOR"', 'team = "forgeron sh"'), "linear.team")

    def test_branch_needs_id(self):
        self.assertFails(VALID.replace('"nf/{id}-{slug}"', '"nf/{slug}"'), "git.ticket_branch must contain {id}")

    def test_mission_branch_of_0_4_is_renamed(self):
        old = VALID.replace('ticket_branch = "nf/{id}-{slug}"', 'mission_branch = "mis/{id}-{slug}"')
        code, out = self.run_check(old)
        self.assertEqual(code, 1, out)
        self.assertIn("git.mission_branch is now git.ticket_branch", out)
        self.assertIn("git.ticket_branch is missing", out)

    def test_branch_unknown_placeholder(self):
        self.assertFails(VALID.replace('"nf/{id}-{slug}"', '"nf/{id}-{title}"'), "unknown placeholder {title}")

    def test_missing_table(self):
        self.assertFails(VALID.replace("[check]\ncommand = \"cargo xtask check\"\n", ""), "check.command is missing")

    def test_check_command_empty(self):
        self.assertFails(VALID.replace('"cargo xtask check"', '""'), "check.command is empty")

    def test_unknown_key(self):
        self.assertFails(VALID + 'extra = 1\n', "unknown key check.extra")

    def test_unknown_table(self):
        self.assertFails(VALID + '[legacy]\nMIS = 3\n', "unknown table legacy")

    def test_wrong_type(self):
        self.assertFails(VALID.replace('team = "FOR"', "team = 3"), "linear.team must be a string")

    def test_leftover_work_folder(self):
        self.assertFails(VALID, "work/: the work lives in Linear", {"work/plan.md": "# Plan\n"})

    def test_work_archive_only_is_allowed(self):
        self.assertEqual(self.run_check(VALID, {"work/archive/log.md": "old\n"}), (0, ""))


if __name__ == "__main__":
    unittest.main()
