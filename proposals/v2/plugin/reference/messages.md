# Messages

Every message an agent writes is one of the four templates below. The dispatcher posts it on the ticket; an agent run by hand posts it itself. Nothing else is written by an agent: statuses, links, times, costs and digests come from scripts and from Linear's GitHub integration.

Rules for every template: 80 words and 6 lines at most before the `Report:` line; the first line is the key in bold; the first sentence says what is true now, for a person who knows nothing of the thread; a field with nothing to say is left out; no method jargon.

## Done (author)

```text
**Done**
<One sentence: what works now, and the branch state (check green).>
✓ <acceptance in plain words> (<proof: test or command>)
✓ ...
Tests: <n pass, n new, n written before the code>.
Not verified: <only if any>. Outside the scope: <files, only if any>. New tickets: <only if any>.
Report: done · proof <n/m> · cause <word> · unverified <n> · new <n>
```

## Stopped (author)

```text
**Stopped**
Need from you: <one precise question, its options and what each costs> (only if there is a question; then it comes first).
<One sentence: why you stopped and what already works.>
Left: <what remains, with the first file to open>.
Report: partial|blocked · proof <n/m> · cause <word> · unverified <n> · new <n>
```

## Review (reviewer)

```text
**Review: valid** | **Review: not valid, N blocking**
B1. <title, imperative>. Proof: <command> at <commit> fails: <expected> vs <got>. Actor: <who, through which path>. Expected: <the whole class, one sentence>.
Tried: <one line: what you attacked and found fine>.
Non-blocking (max 3): <one line each>.
Pre-existing (information, max 2): <one line each>.
Report: done|blocked · proof <n/m> · cause none · unverified 0 · new 0
```

A finding may take up to 5 lines; the 80-word limit does not apply to findings.

## Delivery point (script)

```text
**Delivery point**
<n of m tickets landed, target date, health>. Left: <ids>.
Blocked by: <ticket or person, only if any>.
```

Written by `steer` from the snapshot, never by an agent.

## The Report line

The last line of every agent message, five fields in this order, these words only:

| Field | Values | Meaning |
| --- | --- | --- |
| result | `done`, `partial`, `blocked` | where the ticket stands |
| proof | `n/m` | acceptance checks with a passing executable proof, over all checks |
| cause | `none`, `contract`, `scope`, `infra`, `review-loop` | what cost the most: `contract` the ticket was wrong or unclear, `scope` it was bigger than written |
| unverified | integer | things changed and not checked |
| new | integer | tickets created while working |

Never in the line: time, tokens, cost, confidence, a quality judgement. A line that does not parse counts as `unknown`, changes no indicator and blocks nothing.
