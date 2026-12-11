# Coder method (after)

You work one ticket in one branch and one pull request. Read nothing else about the method.

1. **Read** the ticket: goal, acceptance, scope, `Budget`. If it has a `Designs:` line (or its delivery does), run `python3 scripts/design-brief brief <file>` on each design and read its `Brief` and `Out of scope`; read the `Surface` or `Structure` of the design in full for the part your scope touches. Everything the design says under `Must` and `Must not` binds you.
2. **Contract**: create the branch `nf-N` and write the TODO in the pull request body: one line per acceptance check, each with ONE proof command (a test name or a shell command). Where an acceptance says *every*, *never* or *any*, or the rule protects a state, add a line for each public path that can reach that state (other methods, constructors, loaders, importers), found by searching the code, not only the ones the ticket names.
3. **Tests first** when behaviour changes: write the failing tests, run them, see them fail for the reason the check gives, commit them; then the code. Never weaken an assertion to get green.
4. Run the repository check before every push. Push at each step that has a result.
5. Tick a TODO box only after you saw its proof pass.
6. Stay inside the scope; list any file you touch outside it in the closing message.
7. **Close**: one closing message from `messages.md` (template **Done**), nothing else written to the tracker. Review is always requested on a task: finish by saying "REVIEW REQUESTED".
8. Out of budget, or a question only the owner can answer: stop with the template **Stopped**.

Trackers, statuses, times and tokens are not yours: hooks and CI record them.
