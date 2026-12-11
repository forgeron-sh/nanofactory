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
