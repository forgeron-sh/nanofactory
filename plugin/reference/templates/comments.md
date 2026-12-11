<!-- Templates of an agent's comments (protocol.md section 2). Copy the shape of the kind you write, not the example values.
     Line 1: the kind, alone, in bold. Then an empty line and what happened, in plain sentences a person reads without
     context. Then the facts, one per line, each with its label, in the order shown. A fact with nothing to say is left out:
     no "none" lines, except where marked. Write the plain form: the service escapes it (protocol rule 9).
     Never put inline code in bold. -->

## Started

**Started**

I'm taking this ticket on the branch nf/FOR-12-parse-config.

Branch: nf/FOR-12-parse-config, from 3f2a9c1
Pull request: <https://github.com/forgeronsh/example/pull/42>, draft
Budget: 60 min

A ticket that changes only Linear records writes `Branch: none, Linear only` and no `Pull request` line, and later `Pull request: none, Linear only` in its **Done**.

## Resumed

**Resumed**

I'm picking this up where the last session stopped: the error messages are left.

From: 7d41e08
Spent so far: 35 of 60 min

## Progress

**Progress**

The parser tests are written and fail as expected, before any code.

Commit: 0b9c2d4
Command: cargo test -p parser (4 failed, as intended)

## Blocked

**Blocked**

I need a decision: should an unknown key be an error or a warning? An error breaks the three sample configurations; a warning lets typos through.

Needed from the owner: choose one, here or on FOR-19.

## Handed over

**Handed over**

The budget is spent. The parser works; the error messages are left for the next session.

Next: make ParseError carry its span, starting in crates/parser/src/error.rs.
Commit: 7d41e08
Time: 65 of 60 min

## Done

**Done**

Configurations can now include other files. The pull request is ready, CI is green.

✓ cargo test -p parser passes (16 tests, 4 new, failing before the code)
✓ The sample with an include loads: test parser::include::loads_sample

Pull request: <https://github.com/forgeronsh/example/pull/42>
Review: valid (fs)
Not verified: Windows paths. Outside the scope: the CLI help text, to show the new option. New tickets: FOR-31. Deliverables: Note: include syntax (FOR-12).
Updates: Product, row `config includes` set to finished (~), glossary term `include` (+). Proof owed: config includes.
Time: 42 of 60 min. Cause: none.

<!-- Done: the ✓ lines (✗ for a check that failed and was accepted by a person) cover every acceptance check, each naming the test or command that proves it.
     "Pull request" and the last line (Time, Cause) are always there; Review, Not verified, Outside the scope,
     New tickets, Deliverables and Updates only when they have something to say. Updates names the entries of the
     ticket's delta to Product or Architecture, owed until nf-land applies them after the merge, and "Proof owed: <feature>" when a feature was finished or changed. Write "2 sessions" after the minutes
     when there was more than one: "Time: 80 of 90 min, 2 sessions. Cause: infra." The sentence says CI green, red or pending. -->

A spike's **Done** has no pull request. It gives the verdict in the sentence, the criteria as ✓ and ✗ lines, then:

```text
**Done**

Signed verdicts let CI skip proved tasks, under two conditions: the trust policy is read from the base branch, and the lock is pruned per project.

✓ Key computed without tools, under 500 ms (221 to 315 ms on 36 keys)
✗ No defence catches every incomplete key (5 of 5 adversarial cases reproduce)

Branch: spike/FOR-14-signed-verdicts, at 9e1f0a2
Verdict: conditional. Conditions: FOR-31, FOR-32.
Research: Research: signed verdicts let CI skip proved tasks
Time: 85 of 90 min. Cause: none.
```

## Merged

**Merged**

The pull request is in main, merged by the orchestrator.

Pull request: <https://github.com/forgeronsh/example/pull/42>, merged as 5c8d0a2

A landing ticket's **Done** (`nf-land`) names the delivery's merge and always has its `Late finds` line, `none` when the heavy tier passed at once:

```text
**Done**

P-FOR-3 is on main: two conflicts with P-FOR-2 resolved (lockfile, changelog), the heavy tier green at the second run, the proofs made at the merge commit.

✓ Heavy tier green on the delivery pull request
✓ Every delivery ticket closed (Landing) and merged into delivery/P-FOR-3-sign-in

Pull request: <https://github.com/forgeronsh/example/pull/40>, merged as 8e2b7c1
Late finds: test (FOR-21, built on by FOR-23 and FOR-24), fixed in the landing.
Updates: Product, row `sign in` finished (~), applied for FOR-21 and FOR-23. Proof made: sign in. Landed: FOR-21 to FOR-24, now Done.
Time: 48 of 60 min. Cause: none.
```

## Landed

**Landed**

This ticket's work is on main with P-FOR-3, and the delta it owed is applied.

Landed with: P-FOR-3, merged as 8e2b7c1
Updates: Product, row `config includes` finished (~), glossary term `include` (+).

<!-- Written by nf-land on each ticket of a delivery after the delivery's merge, and on a standalone ticket after its own merge
     ("This ticket's work is on main, merged as 5c8d0a2; nothing was owed."). The landing ticket itself gets none.
     Updates only when a delta was applied. The ticket then moves from Landing to Done. -->

## Answered

**Answered**

An unknown key is an error, with the list of known keys in the message. The owner chose it on 2026-12-09.

Binds: FOR-24, and the conventions of the Architecture document.

<!-- Write "assumed" in the sentence when nobody answered and the agent assumed the answer. -->

## Amended

**Amended**

FOR-24 amends this decision: unknown keys are now an error.

## Delta applied

**Delta applied**

The Architecture document now carries what this decision changes: unknown configuration keys are an error.

<!-- Also written by nf-land, after the merge into the default branch, on each ticket whose delta it applied (each ticket of a landed delivery that owed one, or a landed standalone ticket), for the delta of that work: "Product now carries what this
     ticket changed: the feature `config includes` is finished; its proof is owed." -->

## Design delegated

Written by the owner only, on the project.

**Design delegated**

For this delivery, the agent that plans it may accept the design decisions of Size XS or S and of kind product or architecture. Process decisions and larger ones stay mine.

## Accepted under delegation

**Accepted under delegation**

I accepted this design decision of P-FOR-4 under the owner's delegation; the owner may supersede it like any decision.

Delegation: <https://linear.app/forgeronsh/project/p-for-4#comment-1a2b3c>

## Audit fix

**Audit fix**

The owner merged the pull request and the ticket did not say so; I recorded it.

Rule: T7

## Session

**Session**

Session: coder on FOR-12, round 1
Model: served claude-example (212 calls); requested claude-example
Time: 2026-12-10T09:00:00Z to 2026-12-10T09:42:10Z, 42 min 10 s, active 31 min 05 s (idle cap 300 s), budget 60 min
Activity: 212 model calls, 301 tool calls (140 Bash, 90 Read, 40 Edit)
Tokens: generated 52000, cache read 9100000 (96% re-read from cache), cache creation 410000, new input 12000
Friction: tool errors 7, identical retries 1, refusals 0, compactions 0
Outcome: merged
CI: 6 commits, 0 with a failed ci-ok
Checks: unknown
Fingerprint: 3f2a9c1d7b0e
Brief: Added the config includes; the parser is tested before the code. The review found nothing blocking.

The lines under the kind are those `session-facts --format comment` prints, in its order and unchanged; the values above only show the shape. In `Time:`, the duration runs from the first record to the last, waits included; the active time leaves out every interval longer than the idle cap. The agent adds the kind line and writes the text after `Brief:`, two or three lines, and nothing else: no figure, no sentence of its own, no judgement of its own work.

## Points

**Points**

Points: planned 3, measured 3, formula v1, effort 13.4 min (13.4 active, 0 rounds, 0 red CI, 0 errors, 1 sessions)

The line is the one `ticket-points` prints, unchanged; the values above only show the shape. It is posted by `nf-session` once, when a session closed the ticket and it is `Landing` or `Done`, after the row of that session. The agent adds the kind line and nothing else: no figure, no sentence. A ticket with a row whose `Active` is `unknown` has no **Points** comment, and its **Session** comment says why in its Brief.
