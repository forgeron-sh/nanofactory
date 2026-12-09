<!-- Templates of an agent's comments (protocol.md section 2). Copy the shape of the kind you write, not the example values.
     The first line is the kind in bold, a dash, and one sentence a person reads without context: what happened, not what you did.
     Then the facts, one per line, each with its label, in this order; leave out a line marked "if any" when there is nothing.
     Write the plain form: the service escapes it (protocol rule 9). Never put inline code in bold. -->

## Started

**Started** — I'm taking this ticket on the branch nf/FOR-12-parse-config.

Branch: nf/FOR-12-parse-config, from 3f2a9c1
Budget: 60 min
Agent: worker-2

## Resumed

**Resumed** — I'm picking this up where the last session stopped: the error messages are left.

From: 7d41e08, after the handover of 2026-12-09 14:20
Spent so far: 35 of 60 min
Agent: worker-4

## Progress

**Progress** — The parser tests are written and fail as expected, before any code.

Commit: 0b9c2d4
Command: cargo test -p parser (4 failed, as intended)

## Blocked

**Blocked** — I need a decision: should an unknown key be an error or a warning?

Options: an error, which breaks the three sample configurations; a warning, which lets typos through.
Needed from the owner: choose one, here or on FOR-19.
Question: FOR-19

## Handed over

**Handed over** — The budget is spent; the parser works, the error messages are left for the next session.

Done: the include directive, its tests, the check green.
Left: line numbers in the error messages.
Next: make ParseError carry its span, starting in crates/parser/src/error.rs.
Commit: 7d41e08
Time: 65 of 60 min, 1 session

## Done

**Done** — Configurations can now include other files; the pull request is ready.

Pull request: https://github.com/forgeron-sh/example/pull/42, at 9e1f3a7, CI green
✓ cargo test -p parser passes (16 tests, 4 new)
✓ The sample with an include loads: codebase check examples/include prints nothing
Review: valid, fs (if any)
Not verified: Windows paths. Outside the scope: none. New tickets: FOR-31. Deliverables: none.
Time: 42 of 60 min, 1 session. Cause: none.

## Merged

**Merged** — The pull request is in main.

Pull request: https://github.com/forgeron-sh/example/pull/42, merged as 5c8d0a2, by the orchestrator

## Answered

**Answered** — An unknown key is an error; the owner chose it on 2026-12-09.

Answer: an error, with the list of known keys in the message.
Binds: FOR-24 (decision), and the Architecture document, conventions.
How: answered

## Amended

**Amended** — FOR-24 amends this decision: unknown keys are now an error.

By: FOR-24

## Delta applied

**Delta applied** — The Architecture document now carries what this decision changes.

Documents: Architecture
Entries: + Unknown configuration keys are an error.

## Audit fix

**Audit fix** — The pull request was merged by the owner and the ticket did not say so; I recorded it.

Rule: T7
Found: pull request 42 merged on 2026-12-09, no Merged comment.
Fixed: Merged comment written, by the owner, merge commit 5c8d0a2.
