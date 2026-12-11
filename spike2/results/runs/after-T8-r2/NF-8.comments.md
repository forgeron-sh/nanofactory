# comments of NF-8 (append only)

**Done**
The cart report command works on branch nf-8; PR ready, check passes locally.
✓ Several skus, one sku and empty cart print the designed table (tests.test_report RenderTest, CliTest.test_report)
✓ Invalid input gives "error: invalid cart" on stderr, nothing on stdout, exit 2; bad or missing subcommand gives usage, exit 2 (MainTest.test_invalid, test_usage)
✓ Check passes (./scripts/check)
Not verified: CI. Negative price and zero quantity are also rejected as invalid.
PR RUN/linear/NF-8.PR.md

REVIEW REQUESTED
