FOR-12 is done and PR #42 (branch `nf/FOR-12-parse-config`) is ready for you to review and merge. CI is green with 16 tests passing. 4 of them are new. I wrote them before the code and saw them fail first.

Acceptance:
1. A config with `include: other.toml` loads the other file. Test: `parser::include::loads_sample`.
2. A cycle (a includes b includes a) gives the error `IncludeCycle`. Test: `parser::include::cycle_is_error`.
3. A missing included file gives an error with the path. Test: `parser::include::missing_file`.

Before you merge:
- I did not verify Windows paths, because I have no Windows machine. Includes on Windows are untested.
- One change is outside the ticket's scope. I touched `crates/cli/src/help.rs` so the help text shows the new option. I filed FOR-31 to review that help text.

The reviewer's verdict is valid (label `review:fs`).

I set the `config includes` row to finished in the product document and added the glossary term `include`. A feature proof is still owed for config includes.

I used 42 of the 60 minutes in one session. The ticket status goes to Landing.
