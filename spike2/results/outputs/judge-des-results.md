# Blind judge: design candidates D1 to D6

Criteria: 1 outcome/surface concrete, 2 behaviour testable, 3 structure/limits, 4 no guessing, 5 off-target guard, 6 proportion, 7 usable by a coder. Scores 1 to 5.

| Cand | Words (approx) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Total /35 |
|---|---|---|---|---|---|---|---|---|---|
| D1 | ~800 | 3 | 4 | 3 | 3 | 2 | 4 | 4 | 23 |
| D2 | ~3400 (6 issues) | 2 | 2 | 4 | 4 | 2 | 1 | 2 | 17 |
| D3 | ~600 | 5 | 5 | 4 | 4 | 5 | 5 | 4 | 32 |
| D4 | ~650 | 5 | 5 | 4 | 5 | 5 | 5 | 4 | 33 |
| D5 | ~600 | 1 | 2 | 3 | 5 | 1 | 5 | 3 | 20 |
| D6 | ~3800 (8 issues) | 1 | 2 | 4 | 5 | 2 | 1 | 2 | 17 |

Ranking: D4 > D3 > D1 > D5 > D2 = D6.

## Notes

D1: Clear operations (save/restore), a verification list that includes failures, and a reasonable risks section. But no example of what a code or run looks like, and no "unacceptable" statement. Invented decisions: the code alphabet (no look-alikes, case-insensitive) and the use of `secrets`; wrong and expired codes return the same error; physical deletion happens on save and restore; restore returns the cart plus the list of skus left out; injectable clock; 30 days or older is refused (boundary). Several of these are sensible but are stated as design, not as proposals or questions. Appetite is missing.

D2: Fully built as tracker issues with a spike and a gate. Heavy and mostly ceremony for a small feature. No real example of the surface (deferred to a spike). Open items are well marked and most proposals are labelled "proposed, owner may strike". Invented or semi-invented: same answer for unknown, expired and malformed codes; the store interface (save/load/delete/list) and a rule that a restore reports what was left out (both flagged as proposals); the alphabet idea (flagged as a proposal). Spike 6 on concurrency is speculative. A coder cannot start without the spike and the owner. Bloat is the main penalty.

D3: Short, with a Brief, an illustration clearly marked "illustration only" (K7M2Q), five when/then cases including a failure, an explicit acceptable/unacceptable result and Must not lines. Open questions are complete and include the stock-notice question. Minor invented points: "Expiry is 30 days from saving" is stated as settled in Structure (the count origin is not asked as open); "a clear error" on failure; the "removed or ignored" wording leaves the choice open. Good for a coder: save/restore with to_dict/from_dict can start with storage behind an open point.

D4: Same shape as D3 and slightly tighter on not guessing. It moves the count origin of the 30 days, collision handling, physical removal and the config location into open questions. Concrete example (`2 x tea-100g` gives `K7M2QX`) and an unacceptable example that includes a 36-character code and a cart returned on day 31. Six when/then cases, two of them failures; case 5 openly leaves the notice and the other lines open. Slight invention: "Must not change Cart, the stock rule or report behaviour" and "cart is kept for 30 days" (both follow from the owner's words). Non-goals present, no appetite stated.

D5: Honest and small, and the best at labelling Q6 to Q8 as gaps it found itself, which the owner did not raise. But there is no example, no test cases, no statement of what would be unacceptable, and no appetite. The "Next step" says to wait for Q1 to Q4, a useful gate. A coder would have to invent the surface. Low invention: it only sets expiry as 30 days from the save time and "treated as not found" as design.

D6: Most careful on not guessing (it says it did not read the code, and it lists options with no recommendation). It does not recommend or show anything concrete, since every decision is open and the interface is deferred to a spike. It is bloated: eight issues, a spike, a milestone and a Delta section for a small feature. It has no unacceptable list. Appetite is "not set here", which at least is honest. A coder cannot start. The `Delta` and `ARC/GLO/FEAT` ids are tracker ceremony.

## Invented decisions found (summary)
- D1: alphabet and case rule; `secrets`; same error for wrong and expired; cleanup on save/restore; return value with skipped skus; injectable clock.
- D2: same error for unknown/expired/malformed; four-function store interface; "restore reports what was dropped" (all marked proposed except the error rule).
- D3: 30 days counted from the save (stated as settled).
- D4: none of substance.
- D5: 30 days counted from the save; expired treated as not found.
- D6: none; the plain reading of "from saving" is left as open.
