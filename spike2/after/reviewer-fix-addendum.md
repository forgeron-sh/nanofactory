# Variant: the reviewer also fixes standard cases (B')

Add to the reviewer method. After step 4, for a blocking finding that meets ALL of: one cause, the fix is small (at most about 15 changed lines), inside the scope, no choice of design or contract, no other blocking finding open on the same lines, you may fix it yourself on the task's branch:
1. a test that fails at the reviewed commit, committed alone (`test(review): ...`);
2. the fix, committed alone (`fix(review): ...`); never change or delete an existing assertion;
3. run the repository check; push;
4. in the Review, write the finding as `fixed by me` with both commits; the verdict is `valid after N fix(es)` only when the check passes and the proof passes.
Anything outside these conditions stays a blocking finding for the author, without a fix from you. A person or CI reads the fix commits as any diff.
