#!/usr/bin/env python3
"""Check a repository that follows the Nanofactory method (0.5.0).

Part of the `nanofactory` Claude Code plugin; a skill runs it from the repository's root. Python 3.11 or later, standard library only.

    python3 <plugin>/reference/check.py [repository-root]

The work lives in Linear; what this script can check offline is the repository's side:
`nanofactory.toml` (METHOD.md section 2) is complete and well formed, and no `work/` folder
of an earlier version is left (only `work/archive/` may stay). The comparison of Linear with
git is the skill nf-audit, which needs the agent's connector.

Prints one line per error, `path: message`, and exits 1 if there is any.
"""

from __future__ import annotations

import re
import sys
import tomllib
from pathlib import Path

SCHEMA = {
    "linear": ("workspace", "team"),
    "git": ("ticket_branch", "bench_branch"),
    "check": ("command",),
}
TEAM = re.compile(r"^[A-Z][A-Z0-9]{0,6}$")
WORKSPACE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
PLACEHOLDER = re.compile(r"\{([^{}]*)\}")
BRANCH_PLACEHOLDERS = {"id", "slug"}
SETUP = " (run the skill nf-setup)"
# Keys of earlier versions, with what replaced them.
RENAMED = {"git.mission_branch": "git.ticket_branch (missions are gone since Nanofactory 0.5.0)"}


def check(root: Path) -> list[str]:
    errors: list[str] = []
    path = root / "nanofactory.toml"
    if not path.is_file():
        errors.append(f"nanofactory.toml: missing{SETUP}")
    else:
        try:
            config = tomllib.loads(path.read_text(encoding="utf-8"))
        except (tomllib.TOMLDecodeError, OSError, UnicodeDecodeError) as e:
            errors.append(f"nanofactory.toml: not valid TOML: {e}")
        else:
            errors.extend(f"nanofactory.toml: {m}" for m in config_errors(config))
    work = root / "work"
    if work.is_dir():
        left = sorted(p.name for p in work.iterdir() if p.name != "archive")
        if left:
            errors.append(
                "work/: the work lives in Linear since Nanofactory 0.4.0; import "
                f"{', '.join(left)} with nf-setup, then delete them (only work/archive/ may stay)"
            )
    return errors


def config_errors(config: dict) -> list[str]:
    errors: list[str] = []
    for table in config:
        if table not in SCHEMA:
            errors.append(f"unknown table {table}")
    for table, keys in SCHEMA.items():
        values = config.get(table)
        if values is None:
            values = {}
        if not isinstance(values, dict):
            errors.append(f"{table} must be a table")
            continue
        for key in values:
            if key not in keys:
                name = f"{table}.{key}"
                if name in RENAMED:
                    errors.append(f"{name} is now {RENAMED[name]}")
                else:
                    errors.append(f"unknown key {name}")
        for key in keys:
            name = f"{table}.{key}"
            if key not in values:
                errors.append(f"{name} is missing")
                continue
            value = values[key]
            if not isinstance(value, str):
                errors.append(f"{name} must be a string")
            elif not value.strip():
                errors.append(f"{name} is empty{SETUP}")
            else:
                errors.extend(value_errors(table, key, value))
    return errors


def value_errors(table: str, key: str, value: str) -> list[str]:
    name = f"{table}.{key}"
    if name == "linear.team" and not TEAM.match(value):
        return [f"{name} {value!r} is not a Linear team key (upper-case letters and digits, 1 to 7)"]
    if name == "linear.workspace" and not WORKSPACE.match(value):
        return [f"{name} {value!r} is not a workspace URL key (lower-case letters, digits, hyphens)"]
    if table == "git":
        found = PLACEHOLDER.findall(value)
        errors = [f"{name} has an unknown placeholder {{{p}}}" for p in found if p not in BRANCH_PLACEHOLDERS]
        if "id" not in found:
            errors.append(f"{name} must contain {{id}}: the branch names its issue")
        if any(c in value for c in " ~^:?*[\\") or ".." in value:
            errors.append(f"{name} {value!r} is not a valid git branch name")
        return errors
    return []


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path(".")
    errors = check(root.resolve())
    for line in errors:
        print(line)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
