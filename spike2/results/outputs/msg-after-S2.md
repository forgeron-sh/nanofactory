**Stopped**
Over budget (65 of 60 min): the parser reads all three sample configurations and 12 tests pass (draft PR #44, branch nf/FOR-19-parse-config).
Left: ParseError must carry its source position; start in crates/parser/src/error.rs.
Need from you: should an unknown key be an error or a warning? Error breaks the three samples (they use the legacy key colour); warning lets typos through silently. Decision ticket: FOR-25.
