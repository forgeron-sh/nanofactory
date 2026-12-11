**Review: not valid, 1 blocking**
B1. Detect a config that includes itself through `./` as a cycle. Proof: `cargo test -p parser self_include_dot_slash` fails: expected Err(IncludeCycle), got a stack overflow crash. Expected: every spelling of the same path (./, ../x/, symlink) is detected as the same file.
Non-blocking: the error for a missing file lacks the including file's name; one test name is misleading.
