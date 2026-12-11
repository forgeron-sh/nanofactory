---
name: nf-migrate
description: Bring a repository and its Linear team up to the method version of the installed Nanofactory plugin, with the owner - read the team's Method version line in Configuration, or place the team by its markers when the line is missing; list the migration steps between that version and the plugin's; show the plan; apply the steps the owner approves and hand them the steps only they can do; read every record back; run nf-audit; write the new Method version line. Use when the owner asks to migrate or update Nanofactory, after the plugin was updated, when nf-setup finds an existing team, when nf-audit reports a missing or older Method version (rule A3), or when a skill finds a record in an old layout.
---

# Bring a team to the plugin's version

Moves a repository and its Linear team from the method version they follow to the version of the installed plugin, one migration step at a time, with the owner.

Inputs: the repository; the `Work method: Nanofactory` section of its `AGENTS.md`, which gives the workspace and the team; the owner's answers.

Read `${CLAUDE_PLUGIN_ROOT}/reference/core.md`, Owner-only moves, once, at the start: no other part of the core. Each step below names the files and sections it reads, at that step; read no other part of the reference. The migrations are `${CLAUDE_PLUGIN_ROOT}/skills/nf-migrate/migrations.md`, called the migrations below: one section per version, each named `From x to y`. A file named without a path is in `${CLAUDE_PLUGIN_ROOT}/reference/`; a name in parentheses inside a step says where its rule is written, and is not a reading instruction.

1. **The two versions.** Read `version` in `${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json`: the target. Read `setup.md`, Where things are, for the shape of the `Method version` line; read the team's document `Configuration` and that line: the team's version. If the line is missing, read the migrations, Markers of a version, probe each marker in Linear, read only, and take the lower bound they give; tell the owner that the version was inferred, and from which markers. A team with no `Configuration` and no marker is not set up: hand it to `nf-setup`, and stop. A repository or a team older than 0.6.0 (the first paragraph of the migrations) is handed to the plugin at tag `v0.6.0` as that paragraph says, and stop. When the two versions are equal, say there is nothing to migrate, and go to step 7 only if the line was missing.
2. **The steps.** Read the sections of the migrations from the team's version to the target, oldest first, and nothing else of the file. List each numbered step and each bolded change with what it asks. Leave out a step a later section says it supersedes, and a step that is moot for this team (it names a record the team never had).
3. **Check, read only.** For each step left, check in Linear and in the repository whether it already holds; a step that holds is listed as done, with what shows it. Read a template a step names, in `${CLAUDE_PLUGIN_ROOT}/reference/templates/`, only at this step and the next.
4. **The plan.** Show the owner three lists, then wait for their go:
   - **Automatic**: the steps the agent applies in Linear (labels, templates, statuses, views, renames, documents to create or restructure, read back after).
   - **For the owner**: every step that is an owner-only move (core.md, Owner-only moves), and every step that asks for an archive, a date, a calendar, a price, a judgement on content, or a change of live work in git.
   - **In the repository**: the steps that change files of the repository, made in one pull request.
5. **Apply** the automatic steps the owner approved, in the order of the migrations, one line of report per step. Rename or restructure a record, never create a second one beside it; read every record back. A text the service refuses is rewritten, never dropped (`records.md`, What the service keeps). Make the repository steps in one pull request whose description lists them. A step that fails is reported with what it needs, and the steps after it that depend on it wait.
6. **Audit.** Run `nf-audit` on the team. A drift a migration step causes, or leaves, is fixed now or handed to the owner with the step.
7. **The version line.** Once every automatic step holds, write the `Method version` line (`setup.md`, Where things are) in `Configuration`, with the target and today's date, replacing the old line; read it back. If steps for the owner are still open, write it all the same and list them in step 8: the line records what the agent applied.
8. **Hand over** to the owner: what was applied, what was already true, the steps that are theirs, each with what to do and where, and the pull request when there is one.
