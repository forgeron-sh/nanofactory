# comments of NF-5 (append only)

**Resumed**

I'm picking this up after the review (not valid, 1 blocking finding, B1): the stock must also hold through load_cart and Cart.from_dict. This is the second round, tests first.

From: 4a7a39a
Spent so far: unknown, the first session left no Started or Session comment
Status: In Progress

**Progress**

Round 2, B1: the tests for every path that builds a cart are written and fail before any code (5 of 7 new tests fail as intended; the 2 within-stock tests guard behaviour that must stay).

Commit: 7286227
Command: ./scripts/check (5 failed, as intended: load_cart apple 6, load_cart apple 3+3, load_cart kiwi, from_dict apple 6, from_dict kiwi)

**Progress**

Round 2, B1 fixed: from_dict and load_cart now build the cart through add, so every public path (add, merge, load_cart, from_dict) raises OutOfStock over stock and leaves no partial cart. The five tests that failed on 7286227 (checked in a worktree outside the repository) pass.

Commit: ca9ddac
Command: ./scripts/check (20 tests, OK)

**Progress**

I ask for the second round of review: the pull request is out of draft with its body rewritten, and the ticket is In Review. A fresh review session (nf-review, not the first reviewer) is asked of the orchestrator, given NF-5 and the diff 4a7a39a..ca9ddac. The reviewer writes only the Review document.

Commit: ca9ddac
Time: round 2 counts in Time, Cause review-loop
Status: In Review
