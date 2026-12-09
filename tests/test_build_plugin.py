"""Tests of `tools/build_plugin.py`: the plugin is what the layer gives, without `.nanofactory/` paths."""

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "tools" / "build_plugin.py"


class BuildPluginTest(unittest.TestCase):
    def test_the_committed_plugin_is_built_from_the_layer(self):
        run = subprocess.run([sys.executable, str(BUILD), "--check"], capture_output=True, text=True, check=False)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)

    def test_skills_read_the_method_from_the_plugin(self):
        skills = sorted((ROOT / "plugin" / "skills").glob("nf-*/SKILL.md"))
        layer = sorted((ROOT / "layer" / "files" / ".claude" / "skills").glob("nf-*/SKILL.md"))
        self.assertEqual([p.parent.name for p in skills], [p.parent.name for p in layer])
        run = (ROOT / "plugin" / "skills" / "nf-run" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("${CLAUDE_PLUGIN_ROOT}/reference/METHOD.md", run)
        self.assertIn('python3 "${CLAUDE_PLUGIN_ROOT}/reference/check.py"', run)

    def test_no_file_of_the_plugin_names_the_copied_folder(self):
        for path in (ROOT / "plugin").rglob("*"):
            if path.is_file():
                self.assertNotIn(".nanofactory/", path.read_text(encoding="utf-8"), path)


if __name__ == "__main__":
    unittest.main()
