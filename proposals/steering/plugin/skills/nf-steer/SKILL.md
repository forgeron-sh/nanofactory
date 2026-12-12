---
name: nf-steer
description: Steer the factory (Nanofactory method): read the steer digest, say where things stand in a few lines, and put the decisions that need the owner as questions. Use when the owner asks where things stand, what to bet on or cut, or when the dispatcher reports a delivery at risk, past its appetite or past its budget.
---

# Steer

The numbers are computed, never written by you: run `"${CLAUDE_PLUGIN_ROOT}/scripts/steer" SNAPSHOT --bets 3` on the planning snapshot (`reference/snapshot.md`). It prints the pace, the deliveries with their health, the tickets to start, the decisions and the watch list. Read only that output, and the `Pitch` or delivery description of a delivery you are asked about. Read no ticket you are not asked about.

1. **Say where things stand** in at most six lines: each delivery with its health and its one reason, what runs, what waits on a person. Copy the figures of the digest; compute none.
2. **Take the decisions of the digest one by one** and give each a recommendation of one sentence, with its cost in points or days:
   - a delivery past its appetite or its budget: cut (name the optional criterion or the tickets), re-shape (name what changes), or extend (name the new date); the default is cut, as in the circuit breaker of the method (principle 6);
   - a delivery off track: the same three, or move allocation from a delivery with slack;
   - a ticket `Human` or `Problem`: the question the person must answer, from its last comment;
   - a slot for a bet: the delivery the digest ranks first, and whether its pitch is shaped enough; say if it is not.
3. **Write nothing to Linear on your own.** The owner answers; an answer that moves a date, a priority, a status reserved to the owner or the scope is written by `nf-plan`, with its update (`dates-updates.md`). Output: the six lines, the decisions with their recommendation, and nothing else.

Never re-rank the tickets to start: the order is the script's. When you think the score is wrong, say which term (V, T, U, K or C) and why, so that the formula changes, not this run.
