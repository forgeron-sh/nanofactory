**Review: not valid, 1 blocking**
B1. Detect self-include through ./ as a cycle. Proof: cargo test -p parser self_include_dot_slash at 0b9c2d4 fails: expected Err(IncludeCycle), got stack overflow crash. Actor: any user writing a config by hand. Expected: any spelling of the same path (./, ../x/, symlink) is the same file.
Tried without finding anything: absolute paths, empty include list, directory include, 10-level chain.
Non-blocking: missing-file error lacks the including file's name; one test name is misleading.
