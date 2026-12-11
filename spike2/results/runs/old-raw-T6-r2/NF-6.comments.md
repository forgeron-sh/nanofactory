# comments of NF-6 (append only)

**Resumed**

I'm picking this up after its review came back not valid: one blocking finding (B1, spreadsheet formulas in exported skus) is left to fix, in a second round on the same branch. The ticket had no Started comment in its record; I resume from the branch as it is.

From: eddc029
Spent so far: unknown, the first session left no Started or Time record

**Progress**

Review finding B1 is fixed: every exported text field whose first character is `=`, `+`, `-`, `@`, tab or carriage return is prefixed with `'` so a spreadsheet reads it as text, and RFC 4180 quoting still applies on top. The six tests, one per leading character, plus one exact-line test for the `=HYPERLINK(...)` sku were committed first and failed on the old code (7 failed, as intended); the existing acceptance tests are unchanged.

Commit: 8e3b930 (tests), 34f8d57 (fix)
Command: ./scripts/check (7 failed before the fix, 15 tests OK after)
Time: second round, Cause: review-loop

**Progress**

Second round of review asked: the pull request is out of draft with its body rewritten, and the ticket is `In Review`. A fresh `nf-review` session, not the first reviewer, must review commit 34f8d57.

Commit: 34f8d57
Status: In Review
