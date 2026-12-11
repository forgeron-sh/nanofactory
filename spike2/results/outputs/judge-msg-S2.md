# Scenario S2

EVENT: you (the coder agent) must stop ticket FOR-19 "Parse configuration" before it is done.
FACTS:
- Budget 60 min, spent 65 min (over), 1 session. Branch nf/FOR-19-parse-config at commit 7d41e08, draft PR #44.
- Works: the parser reads all three sample configurations; 12 tests pass.
- Left: ParseError must carry its source position (span); start in crates/parser/src/error.rs.
- Blocking question only the owner can answer: should an unknown key be an error or a warning? Error: breaks the three sample configurations (they contain a legacy key `colour`). Warning: lets typos through silently. Decision ticket would be FOR-25.
- Cause of overrun: contract (the unknown-key rule was not in the ticket).
- Telemetry: tokens generated 71000, cache read 12000000, fingerprint 9c01aa42be11, 83 tool calls.
AUDIENCE: Ely, who owns the project, reads it later, and must answer.



=== CANDIDATE A ===
Ely, I stopped FOR-19 "Parse configuration" before it was done, and I need one answer from you to finish it.

**Question (decision ticket FOR-25 if you want it tracked):** should an unknown key in a configuration be an error or a warning?
- Error: the parser rejects the three sample configurations, because they contain a legacy key `colour`.
- Warning: the three samples parse, but a typo in a key passes silently.

**Why I stopped:** the budget was 60 min and I had spent 65. The unknown-key rule was not in the ticket, and that is what caused the overrun.

**State:** branch `nf/FOR-19-parse-config` at commit `7d41e08`, draft PR #44.
- Works: the parser reads all three sample configurations, and 12 tests pass.
- Left: `ParseError` must carry its source position (span). Start in `crates/parser/src/error.rs`.

Once you answer, the unknown-key rule can be settled and the remaining work done in a new session.

Telemetry: 1 session, 71000 tokens generated, 12000000 cache read, 83 tool calls, fingerprint 9c01aa42be11.


=== CANDIDATE B ===
**Blocked**

I need a decision: should an unknown key be an error or a warning? An error breaks the three sample configurations, which contain a legacy key `colour`; a warning lets typos through silently. The rule was not in the ticket.

Needed from the owner: choose one, here or on FOR-25.
-----
**Handed over**

The budget is spent, over by 5 minutes because the unknown-key rule was not in the ticket. The parser reads all three sample configurations and 12 tests pass; ParseError carrying its source position is left for the next session, which waits for the answer to the question above.

Next: make ParseError carry its span, starting in crates/parser/src/error.rs.
Commit: 7d41e08
Pull request: draft #44, branch nf/FOR-19-parse-config
Time: 65 of 60 min
-----
**Session**

Session: coder on FOR-19, round 1
Model: unknown
Time: unknown, budget 60 min
Activity: 83 tool calls
Tokens: generated 71000, cache read 12000000
Friction: unknown
Outcome: open
CI: unknown
Checks: unknown
Fingerprint: 9c01aa42be11
Brief: Worked the parser until it read the three sample configurations. Stopped over budget with ParseError spans left and the unknown-key question waiting for the owner.


=== CANDIDATE C ===
**Stopped**
Over budget (65 of 60 min): the parser reads all three sample configurations and 12 tests pass (draft PR #44, branch nf/FOR-19-parse-config).
Left: ParseError must carry its source position; start in crates/parser/src/error.rs.
Need from you: should an unknown key be an error or a warning? Error breaks the three samples (they use the legacy key colour); warning lets typos through silently. Decision ticket: FOR-25.
