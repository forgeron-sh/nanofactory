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
