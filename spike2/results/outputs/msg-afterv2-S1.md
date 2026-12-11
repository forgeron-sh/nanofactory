**Done**
Config files can now include other files; PR ready for review, CI green.
✓ `include: other.toml` loads the other file (parser::include::loads_sample); ✓ a cycle gives error IncludeCycle (parser::include::cycle_is_error); ✓ a missing file gives an error with its path (parser::include::missing_file)
Review: valid (review:fs). Tests: 16 pass, 4 new.
Not verified: Windows paths. Outside the scope: crates/cli/src/help.rs. New tickets: FOR-31.
PR https://github.com/forgeronsh/example/pull/42
