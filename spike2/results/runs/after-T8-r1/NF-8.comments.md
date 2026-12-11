# comments of NF-8 (append only)

**Done**
`python3 -m shop report` prints the cart report; PR ready, check passes locally (CI not run in this simulation).
✓ several skus, one sku and empty cart print the design's format (tests/test_report.py CliTest, RenderTest)
✓ invalid input gives `error: invalid cart`, empty stdout, exit 2; unknown or no subcommand gives usage, exit 2 (InvalidTest, UsageTest, ProcessTest)
✓ repository check passes (./scripts/check)
Not verified: negative price or zero quantity is treated as invalid, which the design does not state. Outside the scope: none.
PR branch nf-8 (body in NF-8.PR.md). REVIEW REQUESTED
