# Research: Claude Code SessionEnd and other hooks for out-of-loop telemetry

Legend: [O] official, [T] third-party, [I] inferred.

## Question

Plan:
1. Question: does SessionEnd fire on resume, compaction, crash or kill; what input does it get; which other hooks can record token usage and duration after the fact?
2. Done when: yes/no per case, the input schema, and a list of usable hooks.
3. Scope: official Claude Code hooks docs as of 2026-12-11. Simple fact, so one searcher.
4. Source order: official docs first.
5. Known first: no team Research documents available (no Linear in this run).

## Findings

- [O] SessionEnd fires "When a session terminates". Its `reason` values are `clear`, `resume`, `logout`, `prompt_input_exit`, `other`. `bypass_permissions_disabled` was removed in v2.1.234. https://code.claude.com/docs/en/hooks
- [O] Resume: SessionEnd fires for the old session with `reason: "resume"`, and the timeout applies "when you exit, run /clear, or switch sessions with interactive /resume". The resumed session then fires SessionStart with `source: "resume"` (or "fork" with --fork-session).
- [O] Input is the common fields plus `reason`. The common fields are `session_id`, `prompt_id`, `transcript_path`, `cwd`, `scratchpad_dir`, `permission_mode`, `effort`, `hook_event_name`. So `transcript_path` is included.
- [O] Default timeout is 1.5 s, shared by all SessionEnd hooks. A per-hook `timeout` can go up to 60 s, and `CLAUDE_CODE_SESSIONEND_HOOKS_TIMEOUT_MS` overrides it. SessionEnd cannot block termination.
- [O] Compaction has its own events, PreCompact and PostCompact (matcher `manual` or `auto`), and SessionStart has `source: "compact"`. The docs I read do not say that SessionEnd fires on compaction. [I] It is not a session end, so it probably does not fire. Unverified.
- [O] The docs I read say nothing on crash, SIGKILL or SIGTERM. [I] A SIGKILL or crash cannot run any hook, so SessionEnd cannot be relied on for those cases.
- [O] No token, cost or session-duration field exists in the SessionEnd, Stop or StopFailure input.
- [O] Fields that do exist:
  - PostToolUse and PostToolUseFailure carry `duration_ms` (tool time).
  - Agent tool results carry `totalTokens`, `totalDurationMs` and `usage` for the subagent's final request only.
  - SessionStart on resume carries `seconds_since_last_response`, `context_tokens` and `estimated_cache_write_usd`.
- [O] Stop (after each turn) carries `last_assistant_message`, `stop_hook_active` and `transcript_path`. StopFailure carries `error`. Other events that may help: UserPromptSubmit, SubagentStop, PreCompact and PostCompact.
- [I] The transcript JSONL at `transcript_path` holds a timestamp on each entry and per-message `usage`. I did not read this in the docs I fetched. A hook can sum tokens and take first and last timestamps from it.

## Disagreements and gaps

- Compaction and kill/crash behaviour of SessionEnd is undocumented in the pages I read.
- The fetch of the hooks page was truncated at both ends (the last 5 KB were not read) and went through a summarizer, so the exact wording is second-hand.
- There is also a monitoring/OpenTelemetry doc, with token and cost counters, that I did not open.

## What I would test (hand to nf-spike)

- Register a SessionEnd, PreCompact, PostCompact, Stop and SessionStart hook that each append `date +%s` and stdin to a log. Then run `/compact`, `/clear`, `claude --resume`, `kill -TERM <pid>`, `kill -KILL <pid>`, and close the terminal. Check which lines appear.
- Parse the transcript with `jq` on a Stop hook (`select(.message.usage)`) and check that the token sums match `/cost` and that the timestamps give the duration.
- Use Stop (every turn) as the durable write point, and SessionEnd only to finalize.

## Sources

- https://code.claude.com/docs/en/hooks, read 2026-12-11 (via WebFetch, 3 chunks)

## Details

- Kind: study
- Checked: 2026-12-11
- Feeds: design for telemetry recorded by a hook, outside the agent loop
