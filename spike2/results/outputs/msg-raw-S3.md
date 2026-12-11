Review of FOR-12 (config includes), round 1: not valid. One blocking finding.

Reviewed commit 0b9c2d4 on PR #42. CI is green and all 16 tests pass.

**Blocking: a self-include written with `./` is not detected as a cycle.**
If `a.toml` includes `./a.toml`, the parser does not see the cycle. It loops until the stack overflows. Anyone who writes a config by hand can trigger this.

I wrote a test that shows it:
`cargo test -p parser self_include_dot_slash`
It expects `Err(IncludeCycle)` and gets a stack overflow crash.

Expected after the fix: every spelling of the same path (`./`, `../x/`, a symlink) is treated as the same file, so the cycle is detected.

**Non-blocking**
- The error for a missing include does not name the file that contains the include.
- One test name is misleading.

**Checked, nothing found**
- Absolute paths
- An empty include list
- Including a directory
- A 10-level deep chain

**History:** the tests came before the code, no assertion was weakened, and all changed files are within scope.

Next step: the coder fixes the path comparison and makes `self_include_dot_slash` pass. Then I review round 2.
