# Messages written in the tracker (after)

Four templates, nothing else is written by an agent. Hard limits: 80 words, 6 lines, no method jargon, no inline code in bold, no empty fields (omit a fact with nothing to say). The first line is the key and the first sentence says what is true now, for a person who knows nothing of the thread.

**Done** (coder, at close)

```text
**Done**
<One sentence: what works now and its state (PR ready, CI green or pending).>
✓ <acceptance in plain words> (<proof: test or command>)
✓ ...
Review: <verdict and label, only if there was one>. Tests: <n pass, n new>.
Not verified: <only if something>. Outside the scope: <files, only if any>. New tickets: <ids, only if any>.
PR <link>
```

**Stopped** (budget, blocker or question)

```text
**Stopped**
<If there is a question, it comes FIRST: "Need from you: <one precise question, its options and what each costs>".>
<One sentence: why you stopped, and what already works (branch, PR).>
Left: <what remains, with the first file to open>.
```

**Review** (reviewer, the whole document in its first lines)

```text
**Review: valid** | **Review: not valid, N blocking**
B1. <title in the imperative>. Proof: <command> at <commit> fails: <expected vs got>. Actor: <who triggers it>. Expected: <the whole class, one sentence>.
Tried without finding anything: <one line>.
Non-blocking (max 3): <one line each>.
```

**Delivery point** (orchestrator, when asked or at a milestone)

```text
**Delivery point**
<n of m tickets done, target date>. Left: <ids>.
Blocked by: <decision or ticket, only if any>.
```
