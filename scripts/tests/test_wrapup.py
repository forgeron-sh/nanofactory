"""Tests of the wrap-up (NF-97, decision NF-100): `nf-wrapup` replaces `nf-daily`, and what it writes decides nothing.

They read the text agents read (the page template, the document and index templates, the skill, METHOD section 4)
and check that the page reads the fields `factory-data` prints. The render in Chromium at 1280 and 400 px stays a step
of the skill (a browser is not a dependency of CI).
"""

import json
import re
import unittest
from pathlib import Path

import test_factory_data as tf

ROOT = Path(__file__).resolve().parents[2]
PLUGIN = ROOT / "plugin"
TEMPLATES = PLUGIN / "reference" / "templates"
PAGE = TEMPLATES / "wrapup.html"
DOCUMENT = TEMPLATES / "wrapup-document.md"
INDEX = TEMPLATES / "wrapups.md"
SKILL = PLUGIN / "skills" / "nf-wrapup" / "SKILL.md"
METHOD = PLUGIN / "reference" / "reports.md"
CHANGELOG = PLUGIN / "CHANGELOG.md"

# What a wrap-up never produces (NF-100): a decisions section, a cycle, a kick-off, a budget, points aimed.
FORBIDDEN = re.compile(r"decisions? for the next|d[ée]cisions pour le prochain|kick-?off|\bcycle|budget|aimed|\bpulse\b", re.I)


def read(path):
    return Path(path).read_text(encoding="utf-8")


def section(text, start, end):
    a = text.index(start)
    return text[a:text.index(end, a + len(start))]


def active_text(path):
    """The text of a template or skill without the sentences that say what it never does."""
    text = read(path)
    return re.sub(r"<!--.*?-->", "", text, flags=re.S) if path.suffix in (".html", ".md") else text


class Renames(unittest.TestCase):
    def test_the_skill_and_the_templates_have_their_new_names(self):
        for path in (PAGE, DOCUMENT, INDEX, SKILL):
            self.assertTrue(path.exists(), path)
        self.assertFalse((PLUGIN / "skills" / "nf-daily").exists())
        for old in ("daily.html", "daily-document.md", "dailies.md"):
            self.assertFalse((TEMPLATES / old).exists(), old)

    def test_nf_daily_is_named_only_by_the_migration_and_the_changelog(self):
        for path in PLUGIN.rglob("*"):
            if path.is_file() and path.suffix in (".md", ".html", ".json") and path.name not in ("migrations.md", "CHANGELOG.md"):
                self.assertNotIn("nf-daily", read(path), path)

    def test_dailies_is_named_only_by_the_migration_and_the_changelog(self):
        for path in PLUGIN.rglob("*"):
            if path.is_file() and path.suffix in (".md", ".html", ".json") and path.name not in ("migrations.md", "CHANGELOG.md"):
                self.assertNotIn("Dailies", read(path), path)

    def test_the_migration_says_that_dailies_is_renamed_wrap_ups(self):
        text = read(PLUGIN / "reference" / "migrations.md")
        self.assertRegex(text, r"`Dailies` is renamed `Wrap-ups`")

    def test_the_migration_says_that_nf_daily_is_renamed(self):
        text = read(PLUGIN / "reference" / "migrations.md")
        self.assertRegex(text, r"`nf-daily` is renamed `nf-wrapup`")

    def test_the_skill_is_named_after_its_folder(self):
        self.assertRegex(read(SKILL), r"(?m)^name: nf-wrapup$")


class NothingToDecide(unittest.TestCase):
    def test_no_template_or_skill_text_produces_a_decisions_section_a_kick_off_or_a_cycle(self):
        for path in (PAGE, DOCUMENT, INDEX):
            self.assertIsNone(FORBIDDEN.search(active_text(path)), path)

    def test_the_skill_says_it_decides_nothing_and_changes_no_record(self):
        skill = read(SKILL)
        self.assertIn("decides nothing", skill)
        self.assertIn("changes no ticket, project, milestone or status", skill)

    def test_the_skill_forbids_a_figure_by_hand_and_names_the_script(self):
        skill = read(SKILL)
        self.assertIn("scripts/factory-data", skill)
        self.assertIn("no figure is typed or computed by hand", skill)


class PageTemplate(unittest.TestCase):
    def setUp(self):
        self.page = read(PAGE)

    def test_it_holds_one_placeholder_for_each_data_block(self):
        self.assertEqual(self.page.count('id="fd">null</script>'), 1)
        self.assertEqual(self.page.count('id="day">null</script>'), 1)

    def test_no_remote_resource_beyond_the_fonts(self):
        for url in re.findall(r'(?:src|href)="(https?://[^"]+)"', self.page):
            self.assertIn("fonts.g", url)

    def test_it_writes_text_never_markup(self):
        script = section(self.page, "<script>", "</script>")
        self.assertNotIn("innerHTML", script)

    def test_it_reads_the_fields_factory_data_prints(self):
        base = tf.Base()
        base.setUp()
        try:
            data = base.build()
        finally:
            base.tearDown()
        milestone = data["milestones"]["deliveries"][0]["milestones"][0]
        for field in ("project", "name", "points", "remaining_points", "done", "target_date", "working_days",
                      "outcome", "done_criterion", "hours_needed", "waits_for", "tickets", "to_estimate"):
            self.assertIn(field, milestone)
            self.assertIn(field, self.page)
        for field in ("day", "points", "agent_hours", "productivity"):
            self.assertIn(field, data["productivity"]["daily"][0])
            self.assertIn(field, self.page)
        for field in ("value", "q1", "q3", "days", "provisional", "window_days"):
            self.assertIn(field, data["productivity"]["planning"])
            self.assertIn(field, self.page)
        for field in ("as_of", "time_zone", "sources", "version"):
            self.assertIn(field, data)
        json.dumps(data)


class DocumentAndIndex(unittest.TestCase):
    def test_the_document_sections_follow_the_page(self):
        headings = re.findall(r"^## (.+)$", read(DOCUMENT), re.M)
        self.assertEqual(headings, ["Headline", "The day in figures", "What was done",
                                    "Productivity in the history of working days", "Active milestones",
                                    "What blocks", "Highlights", "Sources"])

    def test_the_index_has_the_columns_of_the_wrap_up(self):
        header = [l for l in read(INDEX).splitlines() if l.startswith("| Date")][0]
        self.assertEqual([c.strip() for c in header.strip("|").split("|")],
                         ["Date", "Scope", "Window", "Points", "Hours", "Productivity", "Headline", "Page"])


class MethodSection(unittest.TestCase):
    def setUp(self):
        text = read(METHOD)
        self.method = section(text, "## Milestones, productivity, the wrap-up and Health", "\n### What is retired")

    def test_the_wrap_up_lists_its_sections_in_their_place(self):
        self.assertIn("what was done, by milestone; the productivity of the day in the history of working days; "
                      "the active milestones; what blocks; the highlights", self.method)

    def test_the_wrap_up_has_no_decisions_and_takes_its_figures_from_the_script(self):
        self.assertIn("decides nothing", self.method)
        self.assertIn("scripts/factory-data", self.method)
        self.assertNotIn("Decisions for the next working day", self.method)

    def test_the_wrap_up_is_stored_in_the_wrap_ups_system_project(self):
        self.assertRegex(self.method, r"`Wrap-ups`\*\* system project")


class Changelog(unittest.TestCase):
    def test_the_entry_of_0_19_0_names_the_change_and_the_plugin_version_has_an_entry(self):
        text = read(CHANGELOG)
        entry = section(text, "## 0.19.0", "\n## 0.18.0")
        self.assertIn("NF-97", entry)
        version = json.loads(read(PLUGIN / ".claude-plugin" / "plugin.json"))["version"]
        self.assertIn(f"\n## {version}\n", text)


if __name__ == "__main__":
    unittest.main()
