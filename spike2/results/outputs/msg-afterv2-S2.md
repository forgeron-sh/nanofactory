**Stopped**
Need from you: should an unknown key in a configuration be an error or a warning? Error breaks the three sample configurations (they use the old key colour); warning lets typos through silently. Decision ticket: FOR-25.
Over budget (65 of 60 min) because the unknown-key rule was not in the ticket. The parser reads all three samples, 12 tests pass (branch nf/FOR-19-parse-config, draft PR #44).
Left: ParseError must carry its source position; start in crates/parser/src/error.rs.
