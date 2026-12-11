**Done**

Configurations can now include other files. The pull request is ready for review, CI is green.

✓ cargo test passes (16 tests, 4 new, written before the code and seen failing)
✓ A config with `include: other.toml` loads the other file: test parser::include::loads_sample
✓ A cycle (a includes b includes a) gives the error IncludeCycle: test parser::include::cycle_is_error
✓ A missing included file gives an error with its path: test parser::include::missing_file

Pull request: <https://github.com/forgeronsh/example/pull/42>
Review: valid (fs)
Not verified: Windows paths. Outside the scope: crates/cli/src/help.rs, to show the new option. New tickets: FOR-31.
Updates: Product, row `config includes` set to finished (~), glossary term `include` (+). Proof owed: config includes.
Time: 42 of 60 min. Cause: none.
-----
**Session**

Session: coder on FOR-12, round 1
Model: unknown
Time: unknown
Activity: unknown calls, 61 tool calls
Tokens: generated 52000, cache read 9100000 (96% re-read from cache), cache creation unknown, new input unknown
Friction: tool errors 0, identical retries unknown, refusals unknown, compactions 0
Outcome: unknown
CI: unknown
Checks: unknown
Fingerprint: 3f2a9c1d7b0e
Brief: Added the config includes: an included file loads, a cycle and a missing file are errors. The tests were written before the code and the pull request is ready for review.
-----
**Points**

Points: planned unknown, measured unknown, formula unknown, effort 13.4 min (13.4 active, 0 rounds, 0 red CI, 0 errors, 1 sessions)
