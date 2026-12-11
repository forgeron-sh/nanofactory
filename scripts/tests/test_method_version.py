"""Tests of the Method version line of a team's Configuration (NF-137): its shape is written once, in setup.md,
nf-setup and nf-migrate write it, audit rule A3 reports it missing or older, and the exemptions of G1, L1 and T18
read its date (the team's cut-off) instead of a date only history gives.
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLUGIN = ROOT / "plugin"
REFERENCE = PLUGIN / "reference"
LINE = "`Method version: x.y.z (YYYY-MM-DD)`"


def read(path):
    return path.read_text(encoding="utf-8")


def rule(identifier):
    section = read(REFERENCE / "audit.md").split("## What `nf-audit` checks")[1].split("\n## ")[0]
    rows = [line for line in section.splitlines() if line.startswith(f"| {identifier} ")]
    if len(rows) != 1:
        raise AssertionError(f"{identifier}: {len(rows)} rows")
    return rows[0]


class MethodVersionLine(unittest.TestCase):
    def test_setup_md_defines_the_line_beside_the_proof_lines(self):
        text = read(REFERENCE / "setup.md")
        where = text.split("## Where things are")[1].split("\n## The checks")[0]
        self.assertIn("`Proof pages language:", where)
        self.assertIn(LINE, where)

    def test_the_shape_of_the_line_is_written_only_in_setup_md(self):
        for path in [*PLUGIN.rglob("*.md")]:
            if path.name in {"CHANGELOG.md", "setup.md"}:
                continue
            self.assertNotIn("Method version: x.y.z", read(path), path)

    def test_nf_setup_and_nf_migrate_write_the_line(self):
        for skill in ("nf-setup", "nf-migrate"):
            text = read(PLUGIN / "skills" / skill / "SKILL.md")
            self.assertRegex(text, r"(?i)\bwrite\b[^\n]*`Method version` line", skill)

    def test_rule_a3_reports_the_line_missing_or_older_with_nf_migrate(self):
        row = rule("A3")
        self.assertIn("`Method version`", row)
        self.assertIn("plugin.json", row)
        self.assertRegex(row, r"(?i)older")
        self.assertRegex(row, r"(?i)missing")
        self.assertIn("`nf-migrate`", row)

    def test_the_exemptions_read_the_cut_off_not_history(self):
        audit = read(REFERENCE / "audit.md")
        self.assertRegex(audit, r"\*\*cut-off\*\*[^\n]*`Method version`")
        for identifier in ("G1", "L1", "T18"):
            row = rule(identifier)
            self.assertIn("cut-off", row, identifier)
            self.assertNotRegex(row, r"(?i)took up", identifier)

    def test_nf_audit_reads_configuration_and_the_plugin_version(self):
        text = read(PLUGIN / "skills" / "nf-audit" / "SKILL.md")
        self.assertRegex(text, r"`Configuration`.*plugin\.json.*A3")


if __name__ == "__main__":
    unittest.main()
