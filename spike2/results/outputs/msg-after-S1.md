**Done**
Configs can now include other files; PR #42 is ready for review and CI is green.
✓ An include loads the other file (parser::include::loads_sample)
✓ A cycle gives IncludeCycle (parser::include::cycle_is_error)
✓ A missing file gives an error with its path (parser::include::missing_file)
Not verified: Windows paths. Outside the scope: crates/cli/src/help.rs.
PR https://github.com/forgeronsh/example/pull/42
