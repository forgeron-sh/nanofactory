You are the author of the ticket, resumed after its review. Method: work only from the Review message below the line and the repository.
1. Read RUN/Review.md. For each BLOCKING finding: first add a test that fails at the current head (see it fail, commit it), then fix the code for the WHOLE class the finding names. If the finding carries a verified `Patch:`, apply it, then check it is right for the whole class and adapt it if not. Non-blocking items: do nothing.
2. Run `./check`, commit (Conventional Commits).
3. Final message: ONE short Done message (5 lines max) ending with `Report: done|partial|blocked · proof n/m`.
