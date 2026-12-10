"""Tests of the two sections the daily gained (NF-83, decisions NF-75 point 17 and NF-78 point 7): Points and
position, after the deliveries, and the decisions for the next working day, after the state of the factory.

They read the text agents read: the page template, the document template, the skill and METHOD section 4.
The render in Chromium at 1280 and 400 px stays a step of the skill (a browser is not a dependency of CI).
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLUGIN = ROOT / "plugin"
REFERENCE = PLUGIN / "reference"
PAGE = REFERENCE / "templates" / "daily.html"
DOCUMENT = REFERENCE / "templates" / "daily-document.md"
SKILL = PLUGIN / "skills" / "nf-daily" / "SKILL.md"
METHOD = REFERENCE / "METHOD.md"
CHANGELOG = PLUGIN / "CHANGELOG.md"

FRENCH_TITLE = "Décisions pour le prochain jour ouvré"
ENGLISH_TITLE = "Decisions for the next working day"


def read(path):
    return Path(path).read_text(encoding="utf-8")


def section(text, start, end):
    """The text from the first `start` to the next `end` after it."""
    a = text.index(start)
    return text[a:text.index(end, a + len(start))]


def method_daily():
    text = read(METHOD)
    return section(text, "### Milestones, productivity, the wrap-up and Health", "\n## 5. ")


class PageTemplate(unittest.TestCase):
    def setUp(self):
        self.page = read(PAGE)

    def test_the_two_sections_exist_in_the_order_of_the_ticket(self):
        marks = ['id="deliveries"', 'id="points"', 'id="factory"', 'id="decisions"', 'id="remember"']
        positions = [self.page.index(m) for m in marks]
        self.assertEqual(positions, sorted(positions))

    def test_the_decisions_title_is_given_in_french_and_in_english(self):
        comment = section(self.page, "<!-- 5c.", "-->")
        self.assertIn(FRENCH_TITLE, comment)
        self.assertIn(ENGLISH_TITLE, comment)
        self.assertIn("language", comment)

    def test_the_points_section_says_what_each_label_and_gap_looks_like(self):
        comment = section(self.page, "<!-- 5a.", "-->")
        for word in ("provisional", "not estimable", "velocity", "schedule", "by hand"):
            self.assertIn(word, comment)

    def test_the_decisions_section_says_what_no_order_looks_like(self):
        comment = section(self.page, "<!-- 5c.", "-->")
        self.assertRegex(comment, r"(?i)no order")
        self.assertIn('class="gap"', self.page[self.page.index("<!-- 5c."):])

    def test_the_position_line_has_the_fields_of_schedule(self):
        body = section(self.page, 'id="points"', "</section>")
        for word in ("planned-to-date", "done-to-date", "variance", "required rate", "needed allocation", "verdict"):
            self.assertIn(word.lower().replace("-", " "), body.lower().replace("-", " "))

    def test_the_new_sections_stay_responsive_without_a_page_scroll(self):
        css = section(self.page, "<style>", "</style>")
        self.assertIn(".pos", css)
        for table in ('id="points"', 'id="decisions"'):
            body = section(self.page, table, "</section>")
            self.assertIn('class="tw"', body)

    def test_no_remote_resource_beyond_the_fonts(self):
        remote = re.findall(r'(?:src|href)="(https?://[^"]+)"', self.page)
        for url in remote:
            self.assertIn("fonts.g", url)


class DocumentTemplate(unittest.TestCase):
    def setUp(self):
        self.doc = read(DOCUMENT)

    def headings(self):
        return re.findall(r"^## (.+)$", self.doc, re.M)

    def test_the_two_sections_sit_where_the_page_puts_them(self):
        h = self.headings()
        self.assertEqual(
            [x for x in h if x in ("Deliveries", "Points and position", "State of the factory",
                                   ENGLISH_TITLE, "Highlights")],
            ["Deliveries", "Points and position", "State of the factory", ENGLISH_TITLE, "Highlights"])

    def test_the_title_of_the_decisions_is_in_the_page_language(self):
        self.assertIn(FRENCH_TITLE, section(self.doc, "<!--", "-->"))

    def test_points_and_position_hold_the_figures_with_their_labels_and_sources(self):
        body = section(self.doc, "## Points and position", "\n## State of the factory")
        for word in ("Vmax", "provisional", "not estimable", "allocation", "variance", "required rate", "verdict",
                     "velocity", "schedule"):
            self.assertIn(word.lower(), body.lower())

    def test_the_decisions_hold_the_order_and_the_case_of_no_order(self):
        body = section(self.doc, "## " + ENGLISH_TITLE, "\n## Highlights")
        for word in ("target day", "allocation", "priorities", "planned points", "decided", "done", "No order"):
            self.assertIn(word.lower(), body.lower())


class SkillText(unittest.TestCase):
    def setUp(self):
        self.skill = read(SKILL)

    def test_it_names_the_inputs_of_the_two_sections(self):
        for word in ("Allocation", "planning snapshot", "protocol.md", "Estimate", "Points comment"):
            self.assertIn(word, self.skill)

    def test_it_names_the_scripts_and_forbids_a_figure_by_hand(self):
        self.assertIn("scripts/velocity", self.skill)
        self.assertIn("scripts/schedule", self.skill)
        self.assertRegex(self.skill, r"(?i)no figure of (these|them|the two sections)[^.]*by hand|never by hand")

    def test_it_names_the_title_in_both_languages_through_the_template(self):
        self.assertIn(FRENCH_TITLE, self.skill)

    def test_it_changes_nothing_in_linear_still(self):
        self.assertIn("changes no ticket, project or status", self.skill)


class MethodSection(unittest.TestCase):
    """The daily is retired by NF-92: its content moved to the wrap-up of METHOD section 4."""

    def setUp(self):
        self.daily = method_daily()

    def test_the_wrap_up_lists_its_sections_in_their_place(self):
        self.assertRegex(
            self.daily,
            r"the deliveries; the milestones.*; the state of the factory.*; what blocks; the highlights")

    def test_the_decisions_of_the_next_working_day_are_gone_from_the_wrap_up(self):
        for word in ("Decisions for the next working day", "decided against done"):
            self.assertNotIn(word, self.daily)
        self.assertIn("decides nothing", self.daily)

    def test_the_figures_come_from_the_scripts(self):
        self.assertIn("scripts/velocity", self.daily)
        self.assertIn("never computed by hand", self.daily)


class Changelog(unittest.TestCase):
    def test_the_entry_of_0_19_0_names_the_change_and_no_new_version_was_made(self):
        text = read(CHANGELOG)
        entry = section(text, "## 0.19.0", "\n## 0.18.0")
        self.assertIn("NF-83", entry)
        self.assertNotIn("## 0.20.0", text)


if __name__ == "__main__":
    unittest.main()
