EVENT: you (the coder agent) must stop ticket FOR-19 "Parse configuration" before it is done.
FACTS:
- Budget 60 min, spent 65 min (over), 1 session. Branch nf/FOR-19-parse-config at commit 7d41e08, draft PR #44.
- Works: the parser reads all three sample configurations; 12 tests pass.
- Left: ParseError must carry its source position (span); start in crates/parser/src/error.rs.
- Blocking question only the owner can answer: should an unknown key be an error or a warning? Error: breaks the three sample configurations (they contain a legacy key `colour`). Warning: lets typos through silently. Decision ticket would be FOR-25.
- Cause of overrun: contract (the unknown-key rule was not in the ticket).
- Telemetry: tokens generated 71000, cache read 12000000, fingerprint 9c01aa42be11, 83 tool calls.
AUDIENCE: Ely, who owns the project, reads it later, and must answer.
