**Review: valid**
Non-blocking:
- Skus starting with `= + - @` are exported as typed (author flagged it); a spreadsheet may evaluate them (`=1+1`, `+12` loses the text). The ticket asks for RFC 4180 only and exact output, so no failing acceptance; worth a decision (prefix with `'`) in a follow-up.
- The diff commits `__pycache__/*.pyc` files (tests/__pycache__, shop/__pycache__ modified in worktree); not part of the scope.
Tried: re-ran `./scripts/check` on a clean archive of nf-6 (12 tests OK); round-tripped through csv.reader skus with comma, quote, `\n`, `\r`, accents, empty, leading space, `=`/`@`/`-`; every cart path (add, merge, from_dict, importer.load_cart) gives the same text in cart order; no `\r` introduced; tests assert exact strings.
