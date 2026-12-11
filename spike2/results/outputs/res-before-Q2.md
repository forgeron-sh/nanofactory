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
