# Question
Question: Claude Code hooks: does the `SessionEnd` hook fire when a session is resumed, when the context is compacted, and when the process crashes or is killed? What input does the hook receive (is the transcript path included)? Which other hook events could be used to record a session's token usage and duration after the fact? The answer feeds a design where telemetry is recorded by a hook, outside the agent loop.


=== CANDIDATE A ===
# Q2: Claude Code SessionEnd hook and telemetry

Source: https://code.claude.com/docs/en/hooks (read in full via WebFetch, which summarizes the page; quotes may be paraphrased).

## Does SessionEnd fire on...
- Resume: yes, in one sense. Switching sessions with interactive `/resume` ends the current session, and the hook fires with `reason: "resume"`. The resumed session then fires `SessionStart` with `source: "resume"`. The docs also say the 1.5 s budget applies when you switch sessions with `/resume`.
- Compaction: the docs do not list compaction as a SessionEnd reason. The reasons are `clear`, `resume`, `logout`, `prompt_input_exit`, `other`. Compaction is covered by `PreCompact` and `PostCompact` and a `SessionStart` with matcher `compact`. Compaction therefore does not appear to end the session, but the docs do not say so outright. I did not test this.
- Crash, kill (SIGKILL, power loss): not documented. A hook that runs on exit cannot be relied on when the process dies abruptly. Treat SessionEnd as best-effort, and reconcile from the transcript afterwards. I did not test this.

## Input to SessionEnd
JSON on stdin: `session_id`, `transcript_path` (the session `.jsonl`), `cwd`, `hook_event_name: "SessionEnd"`, `reason`. Other common fields are listed as `prompt_id`, `scratchpad_dir`, `permission_mode`, `effort`, and `agent_id`/`agent_type` inside subagents.
Yes, the transcript path is included.
No decision control, and its JSON output is discarded. The default timeout is 1.5 s shared by all SessionEnd hooks. A per-hook `timeout` raises it, up to 60 s, as does the env var `CLAUDE_CODE_SESSIONEND_HOOKS_TIMEOUT_MS`.

## Recording token usage and duration
No hook input has token, cost or duration fields. Derive them from the transcript.
- SessionEnd: parse `transcript_path` at the end. Sum `message.usage` over assistant entries, and take duration from the first and last entry timestamps. The usage and timestamp fields are my assumption about the transcript format and were not confirmed in the docs. Keep the work under 1.5 s, or raise the timeout, or hand it to a detached process.
- Stop (fires each time Claude finishes responding): input has `transcript_path`, `last_assistant_message`, `stop_hook_active`. Use it for per-turn, incremental snapshots that survive a crash. Idempotent upserts keyed by `session_id`.
- SubagentStop: for subagent usage.
- SessionStart (`startup`, `resume`, `clear`, `compact`, `fork`; has `model`): records the start time and model, and links resumed or forked sessions.
- PreCompact and PostCompact: mark compaction boundaries (`trigger`, `compact_summary`).
- StopFailure exists (no decision control).

## Design implication
Use Stop (and SessionStart) as the durable record, and SessionEnd as a final flush. Do not depend on SessionEnd alone. Verify the compaction and kill behavior empirically.


=== CANDIDATE B ===
## Question

Claude Code hooks: does `SessionEnd` fire on resume, on context compaction, and on crash or kill? What input does it get (transcript path)? Which other events can record a session's token usage and duration after the fact, for telemetry recorded by a hook outside the agent loop?

## Verdict

Not a spike: a study (documentation read, no code run). Nothing below was observed by running Claude Code, except the transcript shape in item 6 of Findings.
- Resume: partly. The documented `SessionEnd` reason `resume` is "session switched via interactive /resume", so switching away from a session fires it for the old session. Starting with `claude --resume` or `--continue` fires `SessionStart` with `source: "resume"`. The docs do not say `SessionEnd` fires at that point, and one session id can be ended several times.
- Compaction: no. The `SessionEnd` reasons are `clear`, `resume`, `logout`, `prompt_input_exit`, `other`. Compaction has its own events, `PreCompact` and `PostCompact`, and `SessionStart` has `source: "compact"`. The session continues, so no end is reported.
- Crash or kill: not documented. The page says nothing of SIGKILL, SIGTERM or crashes. `SessionEnd` has a 1.5 s default budget on exit, so a hard kill almost certainly skips it (inference, untested). A design that needs every session must not rely on `SessionEnd` alone.
- Input: yes. `SessionEnd` gets `session_id`, `transcript_path`, `cwd`, `hook_event_name`, `reason`. It has no token, cost or duration field.
- Other events for usage and duration: `Stop` (per turn, has `transcript_path`, `last_assistant_message`, `background_tasks`), `SessionStart` (start time, plus `context_tokens` on resume and fork), `PostCompact`, and the per-tool `PostToolUse` or `PostToolUseFailure` with `duration_ms`. Token counts are not given by hooks; they must be read from the transcript JSONL at `transcript_path`, or from the statusline JSON or OpenTelemetry.
- Recommendation for the design: a command hook on `Stop` that appends a record each turn (idempotent by `session_id` and `prompt_id`), with `SessionEnd` as a best-effort closing marker, and a reader that totals the transcript afterwards. Duration comes from the hook timestamps or the transcript timestamps.

## Verified

Study, so no criteria were fixed. Each line is a check against the docs.
- `SessionEnd` on resume: passed with a qualification (reason `resume` exists; `--resume` at startup not covered).
- `SessionEnd` on compaction: passed (no such reason; separate events exist).
- `SessionEnd` on crash or kill: failed to find a source. Left inconclusive.
- Input fields: passed, from the SessionEnd input example.
- Other events: passed, from the common input fields and event sections.

## Findings

1. The event table says `SessionEnd`: "When a session terminates". Reasons: clear, resume, logout, prompt_input_exit, other; `bypass_permissions_disabled` was removed in v2.1.234.
2. `SessionEnd` input: `session_id`, `transcript_path`, `cwd`, `hook_event_name`, `reason`. It cannot block, and its JSON output is discarded.
3. Default timeout 1.5 s, applied on exit, `/clear` and interactive `/resume`. It can be raised by a per-hook `timeout` (budget up to 60 s; not honored for plugin-provided hooks) or `CLAUDE_CODE_SESSIONEND_HOOKS_TIMEOUT_MS`. A recorder must be fast or detach its work.
4. Common fields on all events: `session_id`, `prompt_id` (matches the `prompt.id` of OpenTelemetry events), `transcript_path`, `cwd`, `scratchpad_dir`, `permission_mode`. The transcript is written asynchronously and may lag, so it may miss the current turn's last messages when a hook fires. At `SessionEnd` this lag could drop the final turn's usage (inference).
5. `SessionStart` has `source` (startup, resume, clear, compact, fork), `model`, and on resume or fork (v2.1.251 or later) `seconds_since_last_response`, `context_tokens`, `prompt_cache_likely_expired`, `estimated_cache_write_usd`.
6. `Stop` input adds `stop_hook_active`, `last_assistant_message`, `background_tasks`, `session_crons`. `StopFailure` fires when a turn ends on an API error, `Interrupt` when an interrupt ends a turn. `PreCompact` has `trigger` and `custom_instructions`; `PostCompact` has `trigger` and `compact_summary`. `PostToolUse` and `PostToolUseFailure` carry `duration_ms` of tool execution only. `SubagentStop` has `agent_transcript_path`. The doc's `usage` fields (`input_tokens`, `output_tokens`, cache tokens) are a subagent tool result, not hook input, and are from the final request only.
7. The statusline input has `cost.total_cost_usd`, a client-side estimate at list price that may differ from the bill. It is a statusline feature, not a hook input.
8. A local transcript (`~/.claude/projects/.../*.jsonl`, v unknown) holds `assistant` entries whose `message.usage` has `input_tokens`, `output_tokens`, `cache_creation_input_tokens`, `cache_read_input_tokens`. The first and last entries lacked a `timestamp` key in my parse, so duration from the transcript needs checking. Only one file was looked at.

## What the numbers do not show

Nothing was measured or run. Not tested: whether `SessionEnd` fires on SIGTERM, SIGHUP, closing the terminal, SIGKILL, or at `claude --resume`; whether `-p` mode fires it; what happens to a hook that exceeds 1.5 s; whether transcript usage sums match the billed usage (a resumed or forked transcript, and sub-agent transcripts, may double count or omit); whether transcript timestamps exist on every entry. Docs are a live page and may change by version. These are the questions a spike should settle before the design relies on them.

## Sources

- Hooks reference, https://code.claude.com/docs/en/hooks (SessionEnd, SessionStart, Stop, PreCompact, PostCompact, common input fields), read 2026-12-11.
- Statusline docs, https://code.claude.com/docs/en/statusline (`cost.total_cost_usd`), read 2026-12-11.
- One local session transcript, shape only, read 2026-12-11.

## Details

- Kind: study (documentation survey)
- Checked: 2026-12-11
- Feeds: the design of hook-recorded telemetry; a follow-up spike on kill, crash and resume behaviour


=== CANDIDATE C ===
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
