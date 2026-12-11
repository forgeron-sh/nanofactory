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
