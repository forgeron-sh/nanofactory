+++
id = "DEC-0002"
title = "An independent review happens only when a mission touches a risky surface"
status = "accepted"
kind = "process"
date = "2026-12-05"
supersedes = []
superseded_by = ""
+++

## Context

In Codebase and Minifactory, a fresh reviewer found security and data-loss defects that the author's tests missed, always on risky surfaces (paths, archives, secrets, cache, concurrency). On low-risk work, light review rarely blocked. The cost came from open-ended review loops on hostile surfaces (`docs/analysis.md` §2, §3).

## Decision

A mission names its review triggers (`fs`, `secrets`, `input`, `concurrency`, `contract`, `data`). Without a trigger, there is no review: CI and the end-of-mission checklist suffice. With one, a fresh session reviews once, aimed at the riskiest invariant the contract names; a finding blocks only with a concrete failing scenario; one round of fixes; then a human decides.

Accepted by the owner on 2026-12-05.

## Options set aside

- A review of every mission: costs time where it rarely finds anything.
- No review at all: loses the defects the review found on risky surfaces.
- Lanes: replaced by the triggers, which say why a review exists.

## Consequences

`.nanofactory/review.md` and the skill `nf-review`. The contract lint checks that triggers are named.
