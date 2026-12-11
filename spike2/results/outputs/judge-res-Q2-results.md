# Judge results Q2 (SessionEnd hook)

| Criterion | A | B | C |
|---|---|---|---|
| 1 Sourcing | 3 | 4 | 3 |
| 2 Structure | 4 | 3 | 5 |
| 3 Answers the question | 4 | 5 | 4 |
| 4 Avoids off-target | 5 | 3 | 4 |
| 5 Honesty | 4 | 4 | 5 |
| Total | 20 | 19 | 21 |

## Verification against https://code.claude.com/docs/en/hooks.md (fetched in full)

A
- SessionEnd reasons clear/resume/logout/prompt_input_exit/other; reason `resume` = interactive /resume: VERIFIED
- Input has session_id, transcript_path, cwd, hook_event_name, reason; 1.5 s default, per-hook timeout up to 60 s, env var override: VERIFIED
- Stop input has transcript_path, last_assistant_message, stop_hook_active; SessionStart sources incl. compact/fork; PostCompact has compact_summary: VERIFIED
- Transcript usage/timestamp fields: flagged by A itself as assumption; the hooks page does not document them: COULD NOT VERIFY (honestly labeled)

B
- Same reasons / resume semantics / input / timeout (plugin timeouts do not raise the budget; removal of bypass_permissions_disabled in v2.1.234): VERIFIED
- Transcript written asynchronously and may lag; prompt_id matches OTel prompt.id: VERIFIED
- SessionStart resume/fork fields (seconds_since_last_response, context_tokens, estimated_cache_write_usd, v2.1.251+); PostToolUse duration_ms is tool time only; agent usage is final request only; SubagentStop has agent_transcript_path: VERIFIED
- Statusline cost.total_cost_usd and local-transcript shape: COULD NOT VERIFY (outside the hooks page; B's own local read)
- Nothing contradicted. B correctly notes the no-timestamp observation on its sample.

C
- Reasons, resume behaviour, common fields incl. effort, 1.5 s shared budget, no decision control: VERIFIED
- No token/cost/duration field in SessionEnd/Stop input; duration_ms on PostToolUse(Failure); Agent totalTokens/totalDurationMs/usage final request only: VERIFIED (totalDurationMs not separately grepped; totalTokens confirmed)
- Docs silent on crash/SIGKILL/SIGTERM: VERIFIED (no match in page). Transcript timestamp/usage claim: COULD NOT VERIFY, tagged [I].
- Nothing contradicted. C's "fetch truncated, summarized" caveat is honest, though the full page was available.

## Notes
- All three give the same core answer: resume yes (reason `resume`, interactive switch), compaction no documented reason, crash/kill undocumented, transcript_path included, no token/duration fields, use Stop as durable write plus transcript parsing.
- Weaknesses: A and C use a summarized fetch and give no per-claim links; C marks origin per claim ([O]/[I]) and gives a concrete test plan. B is the most precise (version numbers, async transcript lag, plugin-timeout caveat) but has process padding (Verified section, Details, unrelated statusline) and an unclear transcript-timestamp observation.
- None noted that `SessionEnd` also does not fire at `claude --resume` start (B does). None settled kill/crash; all say so.
