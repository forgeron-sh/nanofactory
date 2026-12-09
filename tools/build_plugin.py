#!/usr/bin/env python3
"""Build the Claude Code plugin `plugin/` from the layer's files (DEC-0008, proposed).

`layer/files/` stays the single source of the method: this script copies its skills and the
files of `.nanofactory/` into `plugin/skills/` and `plugin/reference/`, and rewrites the paths,
since a repository that uses the plugin has no `.nanofactory/` folder. The rest of `plugin/`
(`.claude-plugin/plugin.json`, `README.md`) is written by hand. Python 3.11 or later.

    python3 tools/build_plugin.py           # write plugin/skills and plugin/reference
    python3 tools/build_plugin.py --check   # exit 1 if they are not what the layer gives

Prints one line per difference with --check.
"""

from __future__ import annotations

import json
import shutil
import sys
import tempfile
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LAYER = ROOT / "layer" / "files"
PLUGIN = ROOT / "plugin"
GENERATED = ("skills", "reference")
CHECK = '"${CLAUDE_PLUGIN_ROOT}/reference/check.py"'

# Skill bodies: Claude Code substitutes ${CLAUDE_PLUGIN_ROOT} in a plugin skill's text.
SKILL_REWRITES = [
    ("in a repository that has nanofactory.toml and .nanofactory/.", "in a repository that has nanofactory.toml."),
    ("python3 .nanofactory/check.py", f"python3 {CHECK}"),
    # A launched agent has the plugin too, but a prompt is not substituted.
    ('"use the skill nf-run and follow .nanofactory/protocol.md"', '"use the skill nf-run and follow the protocol it names"'),
    ("`.nanofactory/", "`${CLAUDE_PLUGIN_ROOT}/reference/"),
]

# Reference files are read as plain files, where nothing is substituted: their paths are
# relative to the folder they are in.
HERE = "Part of the `nanofactory` Claude Code plugin; the paths in this file are relative to its folder, the plugin's `reference/`."
REFERENCE_REWRITES = [
    (
        "Managed by the `nanofactory` layer: do not edit the files of `.nanofactory/` in a repository;"
        " change them in `forgeron-sh/nanofactory` and update the layer.",
        HERE + " A repository keeps none of these files, only `nanofactory.toml`; the method changes"
        " in `forgeronsh/nanofactory`, and a repository gets it by updating the plugin.",
    ),
    ("Managed by the `nanofactory` layer.", HERE),
    ("python3 .nanofactory/check.py", "python3 check.py"),
    ("(.nanofactory/METHOD.md section 2)", "(METHOD.md section 2 of the plugin)"),
    ("`.nanofactory/", "`"),
]

CHECK_REWRITES = [
    ("Managed by the `nanofactory` layer.", "Part of the `nanofactory` Claude Code plugin; a skill runs it from the repository's root."),
    ("python3 .nanofactory/check.py [repository-root]", "python3 <plugin>/reference/check.py [repository-root]"),
]


def rewrite(text: str, rules: list[tuple[str, str]]) -> str:
    for old, new in rules:
        text = text.replace(old, new)
    return text


def build(out: Path) -> list[str]:
    """Write the generated part of the plugin into `out`; return the leftovers of `.nanofactory`."""
    for skill in sorted((LAYER / ".claude" / "skills").glob("nf-*/SKILL.md")):
        dest = out / "skills" / skill.parent.name / "SKILL.md"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(rewrite(skill.read_text(encoding="utf-8"), SKILL_REWRITES), encoding="utf-8")
    source = LAYER / ".nanofactory"
    for path in sorted(p for p in source.rglob("*") if p.is_file()):
        dest = out / "reference" / path.relative_to(source)
        dest.parent.mkdir(parents=True, exist_ok=True)
        rules = CHECK_REWRITES if path.suffix == ".py" else REFERENCE_REWRITES
        dest.write_text(rewrite(path.read_text(encoding="utf-8"), rules), encoding="utf-8")
        if path.suffix == ".py":
            dest.chmod(0o755)
    seed = out / "reference" / "nanofactory.toml"
    seed.write_text(rewrite((LAYER / "nanofactory.toml").read_text(encoding="utf-8"), REFERENCE_REWRITES), encoding="utf-8")
    left = []
    for path in sorted(p for p in out.rglob("*") if p.is_file()):
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if ".nanofactory" in line:
                left.append(f"{path.relative_to(out)}:{number}: still names .nanofactory")
    return left


def files(root: Path) -> dict[str, bytes]:
    found = {}
    for part in GENERATED:
        for path in (root / part).rglob("*"):
            if path.is_file():
                found[str(path.relative_to(root))] = path.read_bytes()
    return found


def main(argv: list[str]) -> int:
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp)
        errors = build(out)
        if "--check" in argv:
            layer = tomllib.loads((ROOT / "layer" / "layer.toml").read_text(encoding="utf-8"))["version"]
            plugin = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"]
            if layer != plugin:
                errors.append(f"plugin/.claude-plugin/plugin.json: version {plugin} is not the layer's {layer}")
            want, have = files(out), files(PLUGIN)
            errors += [f"plugin/{p}: missing" for p in sorted(want.keys() - have.keys())]
            errors += [f"plugin/{p}: not built from the layer" for p in sorted(have.keys() - want.keys())]
            errors += [f"plugin/{p}: differs from the layer (run tools/build_plugin.py)" for p in sorted(want.keys() & have.keys()) if want[p] != have[p]]
        elif not errors:
            for part in GENERATED:
                shutil.rmtree(PLUGIN / part, ignore_errors=True)
                shutil.copytree(out / part, PLUGIN / part)
    for line in errors:
        print(line)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
